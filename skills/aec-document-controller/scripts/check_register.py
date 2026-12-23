import argparse
import csv

parser = argparse.ArgumentParser(description="Check a single issue CSV for missing fields and repeated drawing numbers.")
parser.add_argument("csv_file")
args = parser.parse_args()
seen = {}
held = set()
count = 0
with open(args.csv_file, encoding="utf-8-sig", newline="") as stream:
    rows = csv.DictReader(stream)
    fields = ("number", "title", "revision")
    if not all(key in (rows.fieldnames or []) for key in fields):
        parser.error("Expected number,title,revision headers")
    for row in rows:
        count += 1
        line = rows.line_num
        number, title, rev = ((row[key] or "").strip() for key in fields)
        if not all((number, title, rev)) or None in row:
            print(line, "missing field or extra column")
            held.add(line)
        if number:
            key = number.casefold()
            if key in seen:
                first, old_title, old_rev = seen[key]
                reason = "duplicate" if (title, rev) == (old_title, old_rev) else "conflict"
                print(first, line, reason)
                held.update((first, line))
            else:
                seen[key] = line, title, rev
print("rows", count, "held", len(held), "unflagged", count - len(held))
raise SystemExit(int(bool(held) or not count))
