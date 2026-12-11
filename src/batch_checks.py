"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

# Nhóm 36 · ngưỡng lấy từ ket-qua/audit_plan.md, mục 2.
# Mọi chỉ số tính theo từng class trong từng lô; class dưới MIN_N box chỉ ghi "it_mau", không cảnh báo.
# Mỗi cảnh báo cần hai điều: vượt ngưỡng tuyệt đối VÀ lệch rõ so với trung vị các lô còn lại
# (nếu cả 6 lô cùng lệch thì là lỗi model, không phải lỗi cả lô).
MIN_N = 8
GAP_Z = 0.20          # m, |đáy box − mặt đất| và độ lệch so với các lô khác
NEAR_RANGE = 30.0     # m, box dùng để đo đáy − mặt đất (audit_plan mục 3: box gần ≤ 30 m, ≥ 20 điểm)
NEAR_PTS = 20
SIZE_RATIO = 0.10     # tỉ số trung vị kích thước so với các lô khác
TABLE_DROP = 0.25     # tỉ lệ box trong Bảng 4.3 thấp hơn các lô khác
XY_SHIFT = 0.20       # m, vector (tâm điểm − tâm box) so với các lô khác
MIN_PTS = 20          # số điểm tối thiểu quanh box để tính tâm điểm
XY_MARGIN = 0.5       # m, nới khung box khi lấy điểm (box lệch thì điểm rơi ra ngoài khung gốc)
YAW_RATE = 0.30       # tỉ lệ ngược đầu (> 135°) so với Car gần nhất trong 8 m
YAW_EXCESS = 0.20     # cao hơn trung vị các lô khác
MIN_PAIRS = 10        # số cặp có Car hàng xóm tối thiểu
E_FACTOR = 2.0        # tỉ lệ cờ E gấp mấy lần các lô khác
E_MIN_RATE = 0.20     # và ít nhất 20% box của class
E_TYPES = {"E2": "L-Z", "E3": "L-SIZE"}

_STATS = {}           # tên lô -> {class: chỉ số}; run() điền cho cả 6 lô trước khi chạy batch_rule_*


def angle_diff(a, b):
    d = abs(a - b) % math.tau
    return min(d, math.tau - d)


def points_around(box, ctx, margin=XY_MARGIN):
    """Điểm trong khung box nới `margin` m theo dài/rộng, bỏ 0,3 m sát đáy (mặt đường) để tâm điểm không bị kéo xuống."""
    pts, u, v = ctx.footprint(box)
    z = pts[:, 2]
    keep = ((u <= box["l"] / 2 + margin) & (v <= box["w"] / 2 + margin)
            & (z > base(box) + 0.3) & (z < box["z"] + box["h"] / 2 + 0.3))
    return pts[keep]


def class_metrics(boxes, ctx):
    """Chỉ số của từng class trong một lô; dùng chung cho mọi batch_rule_*."""
    out = {}
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        m = {"n": len(group)}
        for k in "lwh":
            m[k] = statistics.median(b[k] for b in group)
        m["in_table"] = sum(all(lo <= b[k] <= hi for k, (lo, hi) in zip("lwh", SIZES[cls]))
                            for b in group) / len(group)
        m["base"] = statistics.median(base(b) for b in group)
        # Mặt đất quanh box xa hoặc thưa điểm kém tin cậy và kéo trung vị về 0 (lo1 Cyclist: mọi box +0,21 m,
        # box gần +0,48 m; P1 mở 3/3 box thấy hở ~0,4 m). Dùng box gần, đủ điểm khi có ≥ MIN_N box như vậy.
        gaps, near = [], []
        for b in group:
            g = ctx.ground_z(b)
            if g is None:
                continue
            gaps.append(base(b) - g)
            if math.hypot(b["x"], b["y"]) <= NEAR_RANGE and len(ctx.points_in(b)) >= NEAR_PTS:
                near.append(base(b) - g)
        use = near if len(near) >= MIN_N else gaps
        m["ground_set"] = "gan" if use is near else "tat_ca"
        m["n_ground"] = len(use)
        m["ground_gap"] = statistics.median(use) if use else None
        vecs = []
        for b in group:
            pts = points_around(b, ctx)
            if len(pts) >= MIN_PTS:
                vecs.append((float(pts[:, 0].mean()) - b["x"], float(pts[:, 1].mean()) - b["y"]))
        m["n_pts"] = len(vecs)
        m["dx"] = statistics.fmean(v[0] for v in vecs) if vecs else None
        m["dy"] = statistics.fmean(v[1] for v in vecs) if vecs else None
        pairs = rev = 0
        for b in group:
            cars = [o for o in ctx.neighbors(b, 8.0) if o["label"] == "Car"]
            if cars:
                near = min(cars, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
                pairs += 1
                rev += angle_diff(b["yaw"], near["yaw"]) > math.radians(135)
        m["n_pairs"] = pairs
        m["rev_rate"] = rev / pairs if pairs else None
        for code, rule in (("E2", rule_base), ("E3", rule_size), ("E6", rule_points)):
            m[f"rate_{code}"] = sum(code in rule(b, ctx) for b in group) / len(group)
        out[cls] = m
    return out


def peer(name, cls, key, need="n"):
    """Trung vị chỉ số `key` của cùng class ở các lô khác (chỉ lô có ≥ MIN_N mẫu); None nếu < 2 lô."""
    values = [s[cls][key] for lot, s in _STATS.items() if lot != name and cls in s
              and s[cls][key] is not None and s[cls][need] >= MIN_N]
    return statistics.median(values) if len(values) >= 2 else None


def _result(flag, kind, evidence):
    return {"flag": flag, "type": kind if flag else "L-NONE", "evidence": evidence}


def _stats(ctx, lot):
    name = ctx.lot_dir.name
    if name not in _STATS:          # gọi rule lẻ ngoài run()
        _STATS[name] = class_metrics(lot, ctx)
    return name, _STATS[name]


def batch_rule_ecode(lot, ctx):
    """Tỉ lệ box bị cờ E2/E3/E6 theo class, so với các lô khác. E2 -> L-Z, E3 -> L-SIZE; E6 chỉ ghi số (lỗi lẻ)."""
    name, stats = _stats(ctx, lot)
    evidence, kinds = {}, []
    for cls, m in stats.items():
        if m["n"] < MIN_N:
            continue
        key = cls.lower()
        for code in ("E2", "E3", "E6"):
            rate, other = m[f"rate_{code}"], peer(name, cls, f"rate_{code}")
            evidence[f"{key}_{code}"] = round(rate, 3)
            evidence[f"{key}_{code}_cac_lo_khac"] = None if other is None else round(other, 3)
            if (code in E_TYPES and other is not None and rate >= E_MIN_RATE
                    and rate >= E_FACTOR * max(other, 0.02)):
                kinds.append(E_TYPES[code])
                evidence.setdefault("class_canh_bao", []).append(f"{cls}:{code}")
    kind = max(set(kinds), key=kinds.count) if kinds else "L-NONE"
    return _result(bool(kinds), kind, evidence)


def batch_rule_base(lot, ctx):
    """L-Z: trung vị (đáy box − mặt đất quanh box) theo class, so với 0 và với các lô khác.

    Không so đáy tuyệt đối với REF_BASE vì mặt đường mỗi frame cao thấp khác nhau (đáy tuyệt đối chỉ để tham khảo)."""
    name, stats = _stats(ctx, lot)
    evidence, flagged = {}, []
    for cls, m in stats.items():
        key = cls.lower()
        if m["n_ground"] < MIN_N or m["ground_gap"] is None:
            evidence[f"it_mau_{key}"] = m["n_ground"]
            continue
        other = peer(name, cls, "ground_gap", "n_ground")
        evidence[f"{key}_n"] = m["n_ground"]
        evidence[f"{key}_tap_box"] = m["ground_set"]
        evidence[f"{key}_day_tru_mat_dat"] = round(m["ground_gap"], 3)
        evidence[f"{key}_cac_lo_khac"] = None if other is None else round(other, 3)
        evidence[f"median_base_{key}"] = round(m["base"], 3)
        evidence[f"{key}_day_tham_chieu"] = REF_BASE[cls]
        if abs(m["ground_gap"]) > GAP_Z and other is not None and abs(m["ground_gap"] - other) > GAP_Z:
            flagged.append(cls)
            evidence[f"{key}_dz_goi_y"] = round(other - m["ground_gap"], 3)
    evidence["class_canh_bao"] = flagged
    return _result(bool(flagged), "L-Z", evidence)


def batch_rule_size(lot, ctx):
    """L-SIZE: trung vị dài/rộng/cao so với cùng class ở các lô khác, kèm tỉ lệ box trong Bảng 4.3.

    Co giãn cả lô làm cả ba tỉ số cùng chiều (H2); tỉ số lẫn chiều là sai số lẻ, không cảnh báo."""
    name, stats = _stats(ctx, lot)
    evidence, flagged = {}, []
    for cls, m in stats.items():
        key = cls.lower()
        if m["n"] < MIN_N:
            evidence[f"it_mau_{key}"] = m["n"]
            continue
        others = {k: peer(name, cls, k) for k in ("l", "w", "h", "in_table")}
        if None in others.values():
            evidence[f"{key}_khong_co_lo_de_so"] = m["n"]
            continue
        ratios = {k: m[k] / others[k] for k in "lwh"}
        drop = others["in_table"] - m["in_table"]
        evidence[f"{key}_n"] = m["n"]
        evidence[f"{key}_lwh"] = [round(m[k], 2) for k in "lwh"]
        evidence[f"{key}_lwh_cac_lo_khac"] = [round(others[k], 2) for k in "lwh"]
        evidence[f"{key}_ti_so"] = [round(ratios[k], 3) for k in "lwh"]
        evidence[f"{key}_trong_bang_4_3"] = round(m["in_table"], 2)
        evidence[f"{key}_trong_bang_4_3_cac_lo_khac"] = round(others["in_table"], 2)
        same_way = all(r < 1 for r in ratios.values()) or all(r > 1 for r in ratios.values())
        evidence[f"{key}_cung_chieu"] = same_way
        if same_way and max(abs(r - 1) for r in ratios.values()) > SIZE_RATIO and drop > TABLE_DROP:
            flagged.append(cls)
            evidence[f"{key}_he_so_sua_goi_y"] = round(1 / statistics.fmean(ratios.values()), 3)
    evidence["class_canh_bao"] = flagged
    return _result(bool(flagged), "L-SIZE", evidence)


def batch_rule_xy(lot, ctx):
    """L-XY: vector trung bình (tâm điểm LiDAR quanh box − tâm box) so với các lô khác.

    Car chỉ thấy một mặt nên vector này lệch sẵn ở mọi lô; vì vậy so hiệu với các lô khác, không so với 0.
    Chỉ cảnh báo khi ≥ 2 class cùng lệch quá ngưỡng (một phép dịch cả lô làm lệch mọi class)."""
    name, stats = _stats(ctx, lot)
    evidence, flagged, deltas = {}, [], []
    for cls, m in stats.items():
        key = cls.lower()
        if m["n_pts"] < MIN_N:
            evidence[f"it_mau_{key}"] = m["n_pts"]
            continue
        ox, oy = peer(name, cls, "dx", "n_pts"), peer(name, cls, "dy", "n_pts")
        if ox is None or oy is None:
            continue
        ddx, ddy = m["dx"] - ox, m["dy"] - oy
        evidence[f"{key}_n"] = m["n_pts"]
        evidence[f"{key}_vector"] = [round(m["dx"], 3), round(m["dy"], 3)]
        evidence[f"{key}_vector_cac_lo_khac"] = [round(ox, 3), round(oy, 3)]
        evidence[f"{key}_lech"] = round(math.hypot(ddx, ddy), 3)
        if math.hypot(ddx, ddy) > XY_SHIFT:
            flagged.append(cls)
            deltas.append((ddx, ddy))
    flag = len(flagged) >= 2
    if flag:
        evidence["dx_dy_goi_y"] = [round(statistics.fmean(d[0] for d in deltas), 3),
                                   round(statistics.fmean(d[1] for d in deltas), 3)]
    evidence["class_vuot_nguong"] = flagged
    return _result(flag, "L-XY", evidence)


def batch_rule_yaw(lot, ctx):
    """L-YAW: tỉ lệ Car/Cyclist ngược đầu > 135° so với Car gần nhất trong 8 m.

    Xe ngược chiều làm tỉ lệ này ~20–40% ở lô sạch, nên phải cao hơn hẳn các lô khác. Chỉ là dấu hiệu: xem camera để xác nhận."""
    name, stats = _stats(ctx, lot)
    evidence, flagged = {}, []
    for cls in ("Car", "Cyclist"):
        m = stats.get(cls)
        if not m:
            continue
        key = cls.lower()
        if m["n_pairs"] < MIN_PAIRS:
            evidence[f"it_mau_{key}"] = m["n_pairs"]
            continue
        values = [s[cls]["rev_rate"] for lot_name, s in _STATS.items() if lot_name != name and cls in s
                  and s[cls]["n_pairs"] >= MIN_PAIRS]
        other = statistics.median(values) if len(values) >= 2 else None
        evidence[f"{key}_so_cap"] = m["n_pairs"]
        evidence[f"{key}_ti_le_nguoc"] = round(m["rev_rate"], 3)
        evidence[f"{key}_cac_lo_khac"] = None if other is None else round(other, 3)
        if m["rev_rate"] > YAW_RATE and other is not None and m["rev_rate"] - other > YAW_EXCESS:
            flagged.append(cls)
    evidence["class_canh_bao"] = flagged
    return _result(bool(flagged), "L-YAW", evidence)


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    loaded = {}
    _STATS.clear()
    for name, (lot_dir, path) in lots.items():   # lượt 1: chỉ số của cả 6 lô để các rule so chéo
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        loaded[name] = (boxes, ctx)
        _STATS[name] = class_metrics(boxes, ctx)
    for name, (boxes, ctx) in loaded.items():
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {}}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
