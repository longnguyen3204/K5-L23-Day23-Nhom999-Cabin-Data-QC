"""qc_hoso.py — TODO-1, TODO-2 và (+) danh tính nâng cao (phần hồ sơ). Phụ trách: Nguyễn Nhân Thành Long.

Mỗi hàm nhận L (lô đã nạp bằng nap_lo) và flag (hàm ghi cờ của kiem_cabin).
"""
import re
from collections import Counter, defaultdict

O_TICK = ("muc_dich", "du_lieu", "thoi_han", "rut_lai", "lien_he", "don_vi")


def la_that(r):
    """Chỉ dữ liệu có người thật mới cần phiếu. Synthetic không có người thật."""
    return r["source"] != "synth"


def phieu_loi(p):
    """Trả lý do phiếu không hợp lệ, hoặc None nếu phiếu hợp lệ."""
    thieu = [o for o in O_TICK if p.get(o) != "1"]
    if thieu:
        return "thiếu tick " + ",".join(thieu)
    if p.get("nguoi_tick") != "nguoi_tham_gia":
        return f"người tick là {p.get('nguoi_tick')!r}, không phải người tham gia"
    if p.get("trang_thai") == "da_rut":
        return f"phiếu đã rút ngày {p.get('ngay_rut') or '?'}"
    return None


def todo1_phieu(L, flag):
    for r in L["manifest"]:
        if not la_that(r):
            continue
        f, cid, pid = r["file"], r["consent_id"], r["person_id"]
        if not cid:
            flag("hoso", f, "consent_id", "thieu_phieu", "cao", "Ô 2",
                 f"clip thật của {pid} không có consent_id (ghi_chu: {r['ghi_chu'] or '-'})")
            continue
        p = L["phieu"].get(cid)
        if p is None:
            flag("hoso", f, "consent_id", "phieu_khong_ton_tai", "cao", "Ô 2",
                 f"{cid} không có trong phieu_dong_y.csv")
            continue
        if p["person_id"] != pid:
            flag("hoso", f, "consent_id", "phieu_sai_nguoi", "cao", "Ô 2",
                 f"{cid} là phiếu của {p['person_id']}, clip là của {pid}")
            continue
        loi = phieu_loi(p)
        if loi:
            flag("hoso", f, "consent_id", "phieu_khong_hop_le", "cao", "Ô 2", f"{cid}: {loi}")


def todo2_chia_tap_ma_tran(L, flag):
    dong = {r["file"]: r for r in L["manifest"]}

    # a1) synthetic nằm ở tập test
    for f, split in L["chia_tap"].items():
        r = dong.get(f)
        if r and not la_that(r) and split == "test":
            flag("hoso", f, "split", "synth_trong_test", "cao", "Ô 3",
                 "dữ liệu synthetic nằm trong tập test")

    # a2) một người có clip ở cả train và test
    tap = defaultdict(lambda: defaultdict(list))
    for f, split in L["chia_tap"].items():
        r = dong.get(f)
        if r:
            tap[r["person_id"]][split].append(f)
    for pid, theo_tap in sorted(tap.items()):
        if "train" in theo_tap and "test" in theo_tap:
            flag("hoso", pid, "split", "ro_ri_nguoi", "cao", "Ô 3",
                 f"train: {len(theo_tap['train'])} clip, test: {','.join(sorted(theo_tap['test']))}")

    # b) ma trận phủ: đếm clip THẬT theo (phụ kiện của người, light)
    mt = L["muc_tieu"]
    dem = Counter()
    for r in L["manifest"]:
        if la_that(r):
            pk = L["nguoi"].get(r["person_id"], {}).get("phu_kien", "?")
            dem[pk, r["light"]] += 1
    for pk in mt["hang"]:
        for light in mt["cot"]:
            n = dem[pk, light]
            if n < mt["muc_tieu_moi_o"]:
                flag("hoso", "ma_tran", f"{pk}|{light}", "o_thieu", "tb", "Ô 1",
                     f"{n} clip thật < mục tiêu {mt['muc_tieu_moi_o']}")


# ---------- (+) danh tính nâng cao ----------
# Checker cơ bản đã bắt "Ho_Ten" viết hoa và ghi chú có chữ GPS. Phần này chỉ bắt
# những gì checker cơ bản bỏ lọt, để không cờ hai lần cùng một lỗi.
HO_PHO_BIEN = ("nguyen|tran|le|pham|hoang|huynh|phan|vu|vo|dang|bui|do|ho|ngo|duong|ly|"
               "dinh|truong|lam|mai|trinh|ta|cao|luong")
# họ đứng đầu tên file + 1–2 tên đệm/tên, rồi hết tên hoặc gặp "_" (vd tran.thi.binh_dms03)
TEN_THUONG = re.compile(rf"^(?:{HO_PHO_BIEN})[._-][a-z]+(?:[._-][a-z]+)?(?=_|$)")
TEN_CO_BAN = re.compile(r"[A-Z][a-z]+_[A-Z][a-z]+")
TOA_DO = re.compile(r"-?\d{1,3}\.\d{3,}\s*,\s*-?\d{1,3}\.\d{3,}")
BIEN_SO = re.compile(r"(?<![0-9A-Za-z])\d{2}[A-Z]{1,2}\d?-\d{3}\.?\d{2}(?![0-9])")


def tuychon_danh_tinh_nang_cao(L, flag):
    for r in L["manifest"]:
        f, gc = r["file"], r["ghi_chu"]
        ten_file = f.rsplit(".", 1)[0]
        # tên thật viết thường kiểu tran.thi.binh_... (bản viết hoa đã có cờ danh_tinh)
        if not TEN_CO_BAN.search(ten_file):
            m = TEN_THUONG.search(ten_file)
            if m:
                flag("hoso", f, "file", "danh_tinh_ten_nang_cao", "cao", "Ô 2",
                     f"tên file có dạng họ tên viết thường: {m.group(0)!r}")
        # toạ độ không kèm chữ GPS. "GPS tắt" không có toạ độ thì không lộ vị trí.
        m = TOA_DO.search(gc)
        if m and "gps" not in gc.lower():
            flag("hoso", f, "ghi_chu", "danh_tinh_gps_nang_cao", "cao", "Ô 2",
                 f"ghi chú có toạ độ không kèm chữ GPS: {m.group(0)!r}")
        # biển số xe (định dạng VN, ví dụ 30A-512.34)
        for cot, txt in (("file", ten_file), ("ghi_chu", gc)):
            m = BIEN_SO.search(txt)
            if m:
                flag("hoso", f, cot, "danh_tinh_bien_so", "cao", "Ô 2",
                     f"{cot} có biển số xe: {m.group(0)!r}")
