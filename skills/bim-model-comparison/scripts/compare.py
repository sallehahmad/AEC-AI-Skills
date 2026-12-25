"""Read validated BIM exports and write CSV to standard output."""
import argparse
import csv
import math
from pathlib import Path
import sys


def read_rows(path):
    template = Path(__file__).resolve().parents[1] / "assets" / "register.csv"
    header = template.read_text(encoding="utf-8-sig").strip().split(",")
    result = {}
    with open(path, encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        if next(rows, None) != header:
            raise ValueError(f"{path}: unexpected header")
        for row in rows:
            values = [v.strip() for v in row]
            if len(values) != len(header) or not all(values):
                raise ValueError(f"{path}:{rows.line_num}: missing or extra data")
            key = tuple(values[:2])
            if key in result:
                raise ValueError(f"{path}:{rows.line_num}: duplicate {key}")
            point = tuple(map(float, values[4:]))
            if not all(map(math.isfinite, point)):
                raise ValueError(f"{key}: invalid position")
            result[key] = values[2:4], point
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before")
    parser.add_argument("after")
    parser.add_argument("tolerance_mm", type=float)
    args = parser.parse_args()
    if not math.isfinite(args.tolerance_mm) or args.tolerance_mm < 0:
        parser.error("Expected a finite nonnegative tolerance")
    old, new = read_rows(args.before), read_rows(args.after)
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["model_instance", "uid", "status", "distance_mm",
                  "old_type", "old_level", "new_type", "new_level"])
    for key in sorted(old.keys() | new.keys()):
        left, p = old.get(key, (["", ""], None))
        right, q = new.get(key, (["", ""], None))
        distance = ""
        if p is None or q is None:
            status = "added" if p is None else "missing"
        else:
            distance = math.dist(p, q)
            changes = [name for name, a, b in zip(("type", "level"), left, right)
                       if a != b]
            if distance > args.tolerance_mm:
                changes.append("moved")
            status = "+".join(changes) or "within_scope_unchanged"
        out.writerow([*key, status, distance, *left, *right])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
