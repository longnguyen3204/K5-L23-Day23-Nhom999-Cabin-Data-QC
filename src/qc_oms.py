"""Kiểm tra mặt nạ dây an toàn và pose OMS cho Day 23."""
from collections import defaultdict
from itertools import combinations

from PIL import Image, ImageChops, ImageDraw

from cabin_chuan import GHE, MOC_DAU, NGUONG_POSE_VISIBLE


def _flag(flag, img, ids, rule, level, lesson, detail):
    position = "ann=" + ";".join(map(str, sorted(set(ids))))
    flag("oms", img, position, rule, level, lesson, detail)


def _people(annotations, names):
    return (ann for ann in annotations if names[ann["category_id"]] == "person")


def _visible(point):
    return (
        point is not None
        and point["occluded"] == point["outside"] == "0"
        and point["x"] != "" and point["y"] != ""
    )


def _shoulders_unseen(pose):
    return bool(pose) and not any(_visible(pose.get(n)) for n in (6, 7))


def _ratio_inside(inner, outer):
    """Tỷ lệ diện tích bbox COCO inner nằm trong bbox outer."""
    x, y, w, h = inner
    ox, oy, ow, oh = outer
    if w <= 0 or h <= 0:
        return 0.0
    width = max(0, min(x + w, ox + ow) - max(x, ox))
    height = max(0, min(y + h, oy + oh) - max(y, oy))
    return width * height / (w * h)


def _mask(ann, size):
    mask = Image.new("1", size)
    draw = ImageDraw.Draw(mask)
    for poly in ann.get("segmentation", []):
        if len(poly) >= 6:
            draw.polygon(list(zip(poly[::2], poly[1::2])), fill=1)
    return mask


def todo6_bai2_mat_na(L, flag):
    sizes = {im["id"]: (im["width"], im["height"]) for im in L["coco"]["images"]}
    names = L["ten_lop"]
    for img, anns in L["anh"].items():
        people = list(_people(anns, names))
        occupied_seats = {person.get("attributes", {}).get("seat") for person in people}
        masks = []
        diagonals = defaultdict(list)
        unassigned_diagonal_boxes = []
        for ann in anns:
            if names[ann["category_id"]] != "seatbelt":
                continue
            mask = _mask(ann, sizes[img])
            area = mask.width * mask.height - mask.histogram()[0]
            if not area:
                continue
            masks.append((ann["id"], mask, area))
            attrs = ann.get("attributes", {})
            if attrs.get("part") == "diagonal":
                seat = attrs.get("seat")
                diagonals[seat].append((ann["id"], mask))
                if seat in GHE and seat not in occupied_seats:
                    unassigned_diagonal_boxes.append(ann["bbox"])

        for person in people:
            attrs = person.get("attributes", {})
            seat = attrs.get("seat")
            if seat not in GHE:
                continue
            pid = person["id"]
            pose = L["pose"].get(pid, {})
            if attrs.get("belt") == "fastened" and not diagonals.get(seat):
                if _shoulders_unseen(pose):
                    continue
                # Dây ở ghế chưa có person nhưng nằm trong box gợi ý lệch nhãn ghế.
                if any(_ratio_inside(box, person["bbox"]) >= 0.5 for box in unassigned_diagonal_boxes):
                    continue
                _flag(flag, img, [pid], "thieu_mat_na", "cao", "Bài 2",
                      f"{seat}: belt=fastened, thiếu mặt nạ dây chéo")
            for mid, mask in diagonals.get(seat, ()):
                covered = []
                for point in (10, 11):
                    wrist = pose.get(point)
                    if _visible(wrist):
                        x, y = float(wrist["x"]), float(wrist["y"])
                        if 0 <= x < mask.width and 0 <= y < mask.height and mask.getpixel((int(x), int(y))):
                            covered.append(point)
                if covered:
                    _flag(flag, img, [pid, mid], "mat_na_phu_tay", "tb", "Bài 2",
                          f"{seat}: mặt nạ {mid} phủ điểm cổ tay {covered} của person {pid}")

        for (id_a, mask_a, area_a), (id_b, mask_b, area_b) in combinations(masks, 2):
            overlap = ImageChops.logical_and(mask_a, mask_b).histogram()[255]
            smaller = min(area_a, area_b)
            if 10 * overlap > 3 * smaller:
                _flag(flag, img, [id_a, id_b], "mat_na_trung", "tb", "Bài 2",
                      f"Phần giao chiếm {overlap / smaller:.1%} mặt nạ nhỏ hơn")


def _kiem_scope(pose):
    return (
        any(_visible(pose.get(point)) for point in MOC_DAU)
        and sum(_visible(point) for point in pose.values()) < NGUONG_POSE_VISIBLE
        and any(point["scope"] != "UNCERTAIN_SCOPE" for point in pose.values())
    )


def todo7_bai4_pose(L, flag):
    for img, anns in L["anh"].items():
        for person in _people(anns, L["ten_lop"]):
            pid = person["id"]
            pose = L["pose"].get(pid, {})
            if not pose:
                _flag(flag, img, [pid], "thieu_pose", "cao", "Bài 4", "Person thiếu toàn bộ skeleton")
                continue
            both = [n for n, p in pose.items() if p["occluded"] == p["outside"] == "1"]
            if both:
                _flag(flag, img, [pid], "pose_occ_out", "cao", "Bài 4",
                      f"Điểm vừa Occluded vừa Outside: {sorted(both)}")
            if _kiem_scope(pose):
                _flag(flag, img, [pid], "pose_thieu_scope", "tb", "Bài 4",
                      f"Còn mốc đầu, dưới {NGUONG_POSE_VISIBLE} điểm Visible nhưng thiếu UNCERTAIN_SCOPE")
            reversed_pairs = []
            for right, left in ((6, 7), (12, 13)):
                p_r, p_l = pose.get(right), pose.get(left)
                if _visible(p_r) and _visible(p_l) and float(p_l["x"]) >= float(p_r["x"]):
                    reversed_pairs.append(f"{right}/{left}")
            if reversed_pairs:
                _flag(flag, img, [pid], "pose_dao_lr", "tb", "Bài 4",
                      "Thứ tự trái/phải trên ảnh sai ở cặp " + ", ".join(reversed_pairs))


def _inside(point, bbox):
    x, y = point
    x1, y1, x2, y2 = bbox
    return x1 <= x <= x2 and y1 <= y <= y2


def tuychon_oms_nang_cao(L, flag):
    names = L["ten_lop"]
    for img, anns in L["anh"].items():
        people = list(_people(anns, names))
        children = [p for p in people if p.get("attributes", {}).get("age") == "child"]
        for p in people:
            attrs = p.get("attributes", {})
            pid = p["id"]
            pose = L["pose"].get(pid, {})
            r, l = pose.get(12), pose.get(13)
            if _visible(r) and _visible(l) and attrs.get("seat") in GHE:
                hip = tuple((float(r[axis]) + float(l[axis])) / 2 for axis in ("x", "y"))
                seats = [seat for seat, zone in L["vung_ghe"].items() if _inside(hip, zone)]
                if len(seats) == 1 and seats[0] != attrs["seat"]:
                    _flag(flag, img, [pid], "seat_theo_hong", "tb", "Bài 1",
                          f"Nhãn {attrs['seat']}, trung điểm hông nằm trong vùng {seats[0]}")
            if attrs.get("belt") == "fastened" and _shoulders_unseen(pose):
                _flag(flag, img, [pid], "belt_khong_can_cu", "tb", "Bài 1",
                      "Hai vai không Visible; mở ảnh để xác minh căn cứ belt=fastened")

        for child_seat in anns:
            if names[child_seat["category_id"]] != "child_seat":
                continue
            sid = child_seat["id"]
            seat = child_seat.get("attributes", {}).get("seat")
            x, y, w, h = child_seat["bbox"]
            occupants = []
            for child in children:
                px, py, pw, ph = child["bbox"]
                if _inside((px + pw / 2, py + ph / 2), (x, y, x + w, y + h)):
                    occupants.append(child)
                    assigned = child.get("attributes", {}).get("seat")
                    if seat in GHE and assigned in GHE and seat != assigned:
                        _flag(flag, img, [sid, child["id"]], "ghe_tre_lech", "tb", "Bài 1",
                              f"Trẻ có tâm box ở child_seat {seat}, nhãn person là {assigned}")
            if not occupants:
                _flag(flag, img, [sid], "ghe_tre_khong_tre", "thap", "Bài 1",
                      "Chưa thấy tâm box trẻ trong ghế; xem ảnh phân biệt ghế trống và thiếu nhãn")
