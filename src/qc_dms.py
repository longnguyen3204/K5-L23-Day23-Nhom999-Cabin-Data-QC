"""Quality checks for the DMS frame, event, and facial landmark annotations."""
from collections import defaultdict
from statistics import median

from cabin_chuan import GIA_TRI, SKELETON, ear_mat, runs


def todo3_su_kien_vs_frame(L, flag, gop_frame):
    """Compare event intervals with frame labels in both directions."""
    frames_by_clip = L["frames"]
    events_by_clip = L["events"]
    event_types = {"eyes_closed": "eye", "yawn": "mouth", "phone": "gaze"}
    wanted_value = {"eyes_closed": "closed", "yawn": "yawn", "phone": "phone"}
    valid = {key: set(values) for key, values in GIA_TRI.items()}

    for clip, rows in frames_by_clip.items():
        by_number = {int(row["frame"]): row for row in rows}
        invalid_by_field = defaultdict(list)
        for row in rows:
            frame = int(row["frame"])
            for field, allowed in valid.items():
                if row.get(field, "") not in allowed:
                    invalid_by_field[field].append((frame, row.get(field, "")))
        for field, bad_values in invalid_by_field.items():
            for first, last in gop_frame([frame for frame, _ in bad_values]):
                values = sorted({value or "<trong>" for frame, value in bad_values if first <= frame <= last})
                pos = str(first) if first == last else f"{first}-{last}"
                flag("dms", clip, pos, "gia_tri_khong_hop_le", "cao", "DMS",
                     f"{field} khong hop le tai {pos}: {','.join(values)}")

        # Events with invalid/backwards ranges are handled by the basic checker.
        valid_events = []
        for event in events_by_clip.get(clip, []):
            kind = event["event"]
            if kind not in event_types:
                continue
            raw_start, raw_end = int(event["start"]), int(event["end"])
            start, end = sorted((raw_start, raw_end))
            valid_events.append((kind, start, end, event))
            segment = [by_number[f] for f in range(start, end + 1) if f in by_number]
            field, value = event_types[kind], wanted_value[kind]
            # The basic checker already flags an event shorter than its minimum;
            # avoid producing a second, misleading event/frame mismatch for it.
            if segment and end - start + 1 >= {"eyes_closed": 16, "yawn": 30, "phone": 30}[kind]:
                matching = sum(r.get(field) == value for r in segment)
                conflict = kind == "eyes_closed" and any(r.get("eye") == "open" for r in segment)
                if conflict or (kind != "eyes_closed" and matching * 2 < len(segment)):
                    flag("dms", clip, f"{start}-{end}", "su_kien_vs_frame", "cao", "DMS",
                         f"row {event.get('row', '')}: {kind} khong khop nhan {field}")

        # Long labeled runs must be represented by an event covering at least half
        # of the run. Missing frame numbers break a run.
        for kind, field, value, minimum in (
            ("eyes_closed", "eye", "closed", 16),
            ("yawn", "mouth", "yawn", 30),
            ("phone", "gaze", "phone", 30),
        ):
            ordered = sorted(by_number)
            if not ordered:
                continue
            segments, segment = [], []
            for number in ordered:
                if segment and number != segment[-1] + 1:
                    segments.append(segment); segment = []
                segment.append(number)
            if segment:
                segments.append(segment)
            for numbers in segments:
                mask = [by_number[n].get(field) == value for n in numbers]
                for left, right in runs(mask):
                    if right - left + 1 < minimum:
                        continue
                    start, end = numbers[left], numbers[right]
                    length = end - start + 1
                    covered = sum(max(0, min(end, e) - max(start, s) + 1)
                                  for k, s, e, _ in valid_events if k == kind)
                    if covered * 2 < length:
                        flag("dms", clip, f"{start}-{end}", "frame_thieu_su_kien", "cao", "DMS",
                             f"{field}={value} lien tuc {length} frame, thieu {kind}")

        # Duplicate/overlapping intervals for the same event type are suspicious.
        for i, (kind_a, start_a, end_a, row_a) in enumerate(valid_events):
            for kind_b, start_b, end_b, row_b in valid_events[i + 1:]:
                if kind_a == kind_b and max(start_a, start_b) <= min(end_a, end_b):
                    lo, hi = max(start_a, start_b), min(end_a, end_b)
                    flag("dms", clip, f"{lo}-{hi}", "chong_lan", "tb", "DMS",
                         f"event rows {row_a.get('row', '')}/{row_b.get('row', '')}: {kind_a}/{kind_b}")


def todo4_ear(L, flag):
    """Use per-clip open-eye EAR baselines, separately for left and right eyes."""
    for clip, rows in L["frames"].items():
        open_values = {eye: [] for eye in ("mattrai", "matphai")}
        measured = {}
        for row in rows:
            frame = int(row["frame"])
            points = L["diem"].get((clip, frame), [])
            # Build the point map without assuming every annotation is usable.
            grouped = defaultdict(dict)
            for point in points:
                if point.get("x", "") != "" and point.get("y", "") != "" and point.get("outside") == "0":
                    try:
                        grouped[point.get("group", "")][int(point["point_id"])] = (float(point["x"]), float(point["y"]))
                    except (ValueError, TypeError):
                        continue
            # EAR points may span group labels, so use the complete frame map.
            all_points = {}
            for mapping in grouped.values():
                all_points.update(mapping)
            for eye in open_values:
                value = ear_mat(all_points, eye)
                if value is not None:
                    measured[(frame, eye)] = value
                    if row.get("eye") == "open":
                        open_values[eye].append(value)
        baselines = {eye: median(values) for eye, values in open_values.items() if values}
        eye_labels = {int(row["frame"]): row.get("eye", "") for row in rows}
        for eye, baseline in baselines.items():
            candidates = sorted(frame for (frame, e), value in measured.items()
                                if e == eye and eye_labels.get(frame) == "open"
                                and value < baseline * 0.45)
            spans, current = [], []
            for frame in candidates:
                if current and frame != current[-1] + 1:
                    spans.append(current); current = []
                current.append(frame)
            if current:
                spans.append(current)
            for span in spans:
                if len(span) >= 5:
                    flag("dms", clip, f"{span[0]}-{span[-1]}", "ear_vs_nhan", "tb", "DMS x Bai 3",
                         f"{eye}: EAR duoi 45% baseline open cua clip ({baseline:.3f})")


def todo5_bai3_cau_truc(L, flag, gop_frame):
    """Validate point IDs, skeleton completeness, visibility states and image-side order."""
    by_frame = defaultdict(list)
    for (clip, frame), points in L["diem"].items():
        by_frame[clip].append((frame, points))
    for clip, groups in by_frame.items():
        duplicate_frames = defaultdict(list)
        missing_frames = defaultdict(list)
        contradictory = defaultdict(list)
        reversed_lr = defaultdict(list)
        for frame, points in groups:
            seen = defaultdict(list)
            present_skeletons = set()
            for point in points:
                try:
                    pid = int(point["point_id"])
                except (ValueError, KeyError):
                    continue
                group = point.get("group", "")
                seen[(group, pid)].append(point)
                skeleton = point.get("skeleton", "")
                if skeleton:
                    present_skeletons.add(skeleton)
                if point.get("occluded") == "1" and point.get("outside") == "1":
                    contradictory[frame].append(pid)
            for (_, pid), entries in seen.items():
                if len(entries) > 1:
                    duplicate_frames[frame].append(pid)
            for skeleton in SKELETON:
                if skeleton not in present_skeletons:
                    missing_frames[frame].append(skeleton)
            means = {}
            for skeleton in ("mattrai", "matphai", "longmaytrai", "longmayphai"):
                xs = [float(p["x"]) for p in points if p.get("skeleton") == skeleton and p.get("x", "") != ""]
                if xs:
                    means[skeleton] = sum(xs) / len(xs)
            if ("mattrai" in means and "matphai" in means and means["mattrai"] >= means["matphai"]):
                reversed_lr[frame].append("mat")
            if ("longmaytrai" in means and "longmayphai" in means and means["longmaytrai"] >= means["longmayphai"]):
                reversed_lr[frame].append("longmay")
        def emit_ranges(by_frame, code, detail):
            # Coalesce adjacent bad frames with the shared report helper.
            bad = sorted(by_frame)
            for start, end in gop_frame(bad):
                values = sorted({value for frame in range(start, end + 1) for value in by_frame.get(frame, [])})
                flag("dms", clip, str(start) if start == end else f"{start}-{end}", code,
                     "cao", "Bai 3", detail(values))

        emit_ranges(duplicate_frames, "trung_point_id", lambda v: f"point_id lap: {v}")
        emit_ranges(missing_frames, "thieu_skeleton", lambda v: f"skeleton khong co diem: {','.join(v)}")
        emit_ranges(contradictory, "occ_va_out", lambda v: f"point {v}: occluded va outside")
        emit_ranges(reversed_lr, "dao_trai_phai", lambda v: f"dao theo anh: {','.join(v)}")
