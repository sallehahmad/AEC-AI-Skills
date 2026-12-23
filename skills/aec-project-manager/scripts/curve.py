"""Create a standalone S-curve from cumulative percentage snapshots."""
import csv
import sys
from datetime import date
from pathlib import Path


def render(source, cutoff):
    rows = []
    gap = None
    previous = [0.0] * 3
    with open(source, encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        if next(reader, []) != ["date", "plan", "actual", "forecast"]:
            raise ValueError("Expected date,plan,actual,forecast")
        for number, row in enumerate(reader, 2):
            day, plan, actual, forecast = row
            day = date.fromisoformat(day)
            if rows and day <= rows[-1][0]:
                raise ValueError(f"Row {number}: dates must increase")
            if not plan or bool(actual) != (day <= cutoff) or bool(forecast) != (day >= cutoff):
                raise ValueError(f"Row {number}: check missing values and cut-off")
            values = [float(x) if x else None for x in (plan, actual, forecast)]
            for i, value in enumerate(values):
                if value is not None:
                    if not previous[i] <= value <= 100:
                        raise ValueError(f"Row {number}: expected cumulative 0 to 100")
                    previous[i] = value
            if day == cutoff:
                if values[1] != values[2]:
                    raise ValueError("Forecast must start at actual")
                gap = values[1] - values[0]
            rows.append((day, *values))
    if gap is None or len(rows) < 2:
        raise ValueError("Include the cut-off and at least one other date")

    first, last = rows[0][0], rows[-1][0]
    html = f"""<!doctype html><meta charset="utf-8"><title>Progress S-curve</title>
    <style>body{{font:16px system-ui;color:#19334b;max-width:900px;margin:4% auto;padding:1em}}
    table{{width:100%;text-align:right;border-collapse:collapse}}td,th{{padding:8px}}
    tr:nth-child(even){{background:#eef5f8}}svg{{width:100%}}</style>
    <h1>Progress S-curve</h1><p>{cutoff} &nbsp; Actual minus plan
    <strong>{gap:+.2f} percentage points</strong></p>
    <svg viewBox="0 0 900 405" role="img" aria-label="Cumulative progress by date">"""

    def x(day):
        return 65 + 770 * (day - first).days / (last - first).days

    for p in range(0, 101, 20):
        y = 350 - 3*p
        html += f'<path d="M65 {y}H835" stroke="#ccd9df"/><text x="10" y="{y+5}">{p}%</text>'
    html += f'<path d="M{x(cutoff)} 50V350" stroke="#789" stroke-dasharray="3 4"/>'
    for j in range(min(6, len(rows))):
        day = rows[round(j*(len(rows)-1)/min(5, len(rows)-1))][0]
        html += f'<text text-anchor="middle" x="{x(day)}" y="382">{day}</text>'
    for i, (label, color, dash) in enumerate([
            ("Baseline", "#3658ac", "9 5"), ("Actual", "#007465", "none"),
            ("Forecast", "#b34a09", "4 4")], 1):
        points = " ".join(f"{x(r[0])},{350-3*r[i]}" for r in rows if r[i] is not None)
        html += f'<text x="{180*i}" y="23" fill="{color}">{label}</text>'
        html += f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="4" stroke-dasharray="{dash}"/>'
    html += '</svg><table><tr><th>Date</th><th>Plan %</th><th>Actual %</th><th>Forecast %</th></tr>'
    for day, *values in rows:
        html += f'<tr><td>{day}</td>' + ''.join(
            '<td>—</td>' if v is None else f'<td>{v:g}</td>' for v in values) + '</tr>'
    return html + '</table>'


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("Usage: python curve.py input.csv YYYY-MM-DD output.html")
    try:
        report = render(sys.argv[1], date.fromisoformat(sys.argv[2]))
        with Path(sys.argv[3]).open("x", encoding="utf-8") as output:
            output.write(report)
    except (OSError, ValueError, csv.Error) as error:
        sys.exit(str(error))
