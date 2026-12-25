"""Read validated BIM exports and write CSV to standard output."""
import argparse
import csv
from decimal import Decimal, getcontext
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
            key = tuple(values[:4])
            if key in result:
                raise ValueError(f"{path}:{rows.line_num}: duplicate {key}")
            amount = Decimal(values[5])
            if not amount.is_finite() or amount < 0:
                raise ValueError(f"{key}: invalid quantity")
            result[key] = values[4], amount
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("items")
    args = parser.parse_args()
    getcontext().prec = 50
    totals = {}
    units = {}
    for (_, _, item, zone), (unit, amount) in read_rows(args.items).items():
        if units.setdefault(item, unit) != unit:
            raise ValueError(f"{item}: inconsistent units")
        group = item, zone, unit
        totals[group] = totals.get(group, 0) + amount
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["item", "zone", "unit", "quantity"])
    for group in sorted(totals):
        out.writerow([*group, totals[group]])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
