"""Check that every drawing callout points to a sheet and detail that exist.

Exit code 0 means no findings, 1 means findings (or no callouts),
2 means the input could not be read.
"""
import argparse
import csv
import sys


def read_rows(path, required):
    with open(path, encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        if rows.fieldnames != list(required):
            raise ValueError(f"{path}: expected exactly {','.join(required)} headers")
        result = []
        for row in rows:
            if None in row or None in row.values():
                raise ValueError(f"{path}: line {rows.line_num}: wrong number of columns")
            result.append((rows.line_num, {key: value.strip() for key, value in row.items()}))
        return result


def check(index, callouts):
    """Return (findings, notes). A blank detail in the index is the sheet itself."""
    sheets, details, called = set(), {}, set()
    findings = []
    for line, row in index:
        sheet, detail = row["sheet"].casefold(), row["detail"].casefold()
        if not sheet:
            findings.append(f"index line {line}: no sheet number")
            continue
        sheets.add(sheet)
        if detail:
            if (sheet, detail) in details:
                findings.append(f"index line {line}: {row['detail']}/{row['sheet']} is listed twice")
            details[sheet, detail] = f"{row['detail']}/{row['sheet']}"
    for line, row in callouts:
        target = f"{row['target_detail'] or '-'}/{row['target_sheet'] or '-'}"
        place = f"callout line {line}: {row['source_sheet']} at {row['location']} -> {target}"
        sheet, detail = row["target_sheet"].casefold(), row["target_detail"].casefold()
        if row["source_sheet"].casefold() not in sheets:
            findings.append(f"{place}: source sheet not in index")
        if not sheet:
            findings.append(f"{place}: no target sheet")
        elif sheet not in sheets:
            findings.append(f"{place}: target sheet not in index")
        elif detail and (sheet, detail) not in details:
            findings.append(f"{place}: detail not found on target sheet")
        else:
            called.add((sheet, detail))
    notes = [f"note: {name} is never called up" for key, name in details.items() if key not in called]
    return findings, notes


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("index", help="CSV with sheet,detail,title,revision headers")
    parser.add_argument("callouts", help="CSV with source_sheet,location,target_detail,target_sheet headers")
    args = parser.parse_args()
    try:
        index = read_rows(args.index, ("sheet", "detail", "title", "revision"))
        callouts = read_rows(args.callouts, ("source_sheet", "location", "target_detail", "target_sheet"))
    except (OSError, UnicodeError, ValueError, csv.Error) as error:
        parser.error(str(error))
    findings, notes = check(index, callouts)
    for message in findings + notes:
        print(message)
    print(f"callouts {len(callouts)}, findings {len(findings)}, notes {len(notes)}")
    return int(bool(findings) or not callouts)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
