"""Work out gross and net quantities from a dimension sheet and write CSV.

Units: nr (count only), m (one dimension), m2 (two), m3 (three).
Exit code 2 means the input was rejected and any output must be discarded.
"""
import argparse
import csv
from decimal import Decimal, InvalidOperation
import sys

HEADER = ["item", "location", "description", "unit", "count",
          "length_m", "width_m", "height_m", "deduction", "source"]
DIMENSIONS = {"nr": 0, "m": 1, "m2": 2, "m3": 3}


def number(text, where):
    try:
        value = Decimal(text)
    except InvalidOperation:
        raise ValueError(f"{where}: '{text}' is not a number") from None
    if not value.is_finite() or value < 0:
        raise ValueError(f"{where}: expected a finite value of zero or more")
    return value


def measure(path):
    """Return one dict per row with calculation, gross and net added."""
    result = []
    with open(path, encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        if rows.fieldnames != HEADER:
            raise ValueError(f"{path}: expected exactly {','.join(HEADER)} headers")
        for raw in rows:
            where = f"line {rows.line_num}"
            if None in raw or None in raw.values():
                raise ValueError(f"{where}: wrong number of columns")
            row = {key: value.strip() for key, value in raw.items()}
            for key in ("item", "location", "description", "unit", "count", "source"):
                if not row[key]:
                    raise ValueError(f"{where}: {key} is blank")
            if row["unit"] not in DIMENSIONS:
                raise ValueError(f"{where}: unit must be one of {', '.join(DIMENSIONS)}")
            sizes = [row[key] for key in ("length_m", "width_m", "height_m") if row[key]]
            if len(sizes) != DIMENSIONS[row["unit"]]:
                raise ValueError(f"{where}: {row['unit']} needs {DIMENSIONS[row['unit']]} "
                                 f"dimension(s), found {len(sizes)}")
            gross = Decimal(1)
            for text in [row["count"], *sizes]:
                gross *= number(text, where)
            deduction = number(row["deduction"] or "0", where)
            if deduction > gross:
                raise ValueError(f"{where}: deduction is larger than the gross quantity")
            row.update(calculation=" x ".join([row["count"], *sizes]),
                       deduction=deduction, gross=gross, net=gross - deduction)
            result.append(row)
    if not result:
        raise ValueError(f"{path}: no items")
    return result


def totals(rows):
    """Add net quantities by item. One item may not mix units or descriptions."""
    result = {}
    for row in rows:
        identity = row["description"], row["unit"]
        known, amount = result.get(row["item"], (identity, Decimal(0)))
        if known != identity:
            raise ValueError(f"{row['item']}: description or unit differs between rows")
        result[row["item"]] = identity, amount + row["net"]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("dimensions", help="dimension sheet, see assets/example.csv")
    parser.add_argument("--totals", action="store_true",
                        help="one line per item, rounded to 2 decimals after adding up")
    args = parser.parse_args()
    try:
        rows = measure(args.dimensions)
        summary = totals(rows)
    except (OSError, UnicodeError, ValueError, csv.Error) as error:
        parser.error(str(error))
    out = csv.writer(sys.stdout, lineterminator="\n")
    if args.totals:
        out.writerow(["item", "description", "unit", "net"])
        for item, ((description, unit), amount) in summary.items():
            out.writerow([item, description, unit, f"{amount:.0f}" if unit == "nr" and
                          amount == amount.to_integral_value() else f"{amount:.2f}"])
    else:
        columns = ["item", "location", "description", "unit", "calculation",
                   "gross", "deduction", "net", "source"]
        out.writerow(columns)
        for row in rows:
            out.writerow([f"{row[key]:f}" if isinstance(row[key], Decimal) else row[key]
                          for key in columns])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
