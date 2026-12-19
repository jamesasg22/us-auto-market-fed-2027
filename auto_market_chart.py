"""
U.S. Auto Market vs. the Fed (2019-2026) - Tableau-style charts in Python.
Reads monthly_auto_market.csv, draws two line charts with axes, gridlines,
legends and peak labels, and saves them as one HTML file.
Only Python's built-in csv module. Data: FRED FEDFUNDS, TERMCBAUTO48NS, TOTALSA.
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, "monthly_auto_market.csv"))))
print(f"Rows loaded: {len(rows)}")
print(f"First month: {rows[0]['month']}  Last month: {rows[-1]['month']}")

def series(key):
    return [(i, float(r[key])) for i, r in enumerate(rows) if r[key].strip()]

fed, apr, sales = series("fed_funds_rate"), series("auto_loan_apr_48m"), series("vehicle_sales_saar")
print(f"Fed peak: {max(v for _, v in fed):.2f}%")
print(f"Auto APR peak: {max(v for _, v in apr):.2f}%")
print(f"Sales low: {min(v for _, v in sales):.1f}M  Sales latest: {sales[-1][1]:.1f}M")

W, H, L, R, T, B = 860, 380, 60, 60, 45, 45
BLUE, ORANGE, GRAY = "#4e79a7", "#f28e2b", "#bab0ac"  # Tableau palette

def chart(title, lines, ymax, yunit, ymin=0):
    """lines: list of (points, color, label). Tableau look: white, grid, legend."""
    n = len(rows) - 1
    X = lambda i: L + i / n * (W - L - R)
    Y = lambda v: H - B - (v - ymin) / (ymax - ymin) * (H - T - B)
    out = [f'<svg viewBox="0 0 {W} {H}" style="width:100%;background:#fff">']
    out.append(f'<text x="{L}" y="24" font-size="17" font-weight="bold" fill="#333">{title}</text>')
    step = (ymax - ymin) / 5
    for k in range(6):
        v, y = ymin + k * step, Y(ymin + k * step)
        out.append(f'<line x1="{L}" y1="{y:.0f}" x2="{W-R}" y2="{y:.0f}" stroke="#e5e5e5"/>')
        out.append(f'<text x="{L-8}" y="{y+4:.0f}" font-size="12" fill="#666" text-anchor="end">{v:.0f}{yunit}</text>')
    for yr in range(2019, 2027):
        i = (yr - 2019) * 12
        if i <= n:
            out.append(f'<text x="{X(i):.0f}" y="{H-18}" font-size="12" fill="#666" text-anchor="middle">{yr}</text>')
            out.append(f'<line x1="{X(i):.0f}" y1="{T}" x2="{X(i):.0f}" y2="{H-B}" stroke="#f0f0f0"/>')
    for pts, color, label in lines:
        coords = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in pts)
        out.append(f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="2.5"/>')
        pi, pv = max(pts, key=lambda p: p[1])
        out.append(f'<circle cx="{X(pi):.0f}" cy="{Y(pv):.0f}" r="4" fill="{color}"/>')
        out.append(f'<text x="{X(pi):.0f}" y="{Y(pv)-10:.0f}" font-size="13" font-weight="bold" fill="{color}" text-anchor="middle">{pv:.2f}{yunit}</text>')
        li, lv = pts[-1]
        out.append(f'<text x="{X(li)+6:.0f}" y="{Y(lv)+4:.0f}" font-size="12" fill="{color}">{lv:.2f}{yunit}</text>')
    lx = W - R - 150 * len(lines)
    for pts, color, label in lines:
        out.append(f'<rect x="{lx}" y="12" width="18" height="4" fill="{color}"/>')
        out.append(f'<text x="{lx+24}" y="18" font-size="13" fill="#333">{label}</text>')
        lx += 150
    out.append("</svg>")
    return "\n".join(out)

html = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<title>U.S. Auto Market vs. the Fed</title></head>
<body style="font-family:Arial,sans-serif;max-width:920px;margin:30px auto;padding:0 16px;color:#333">
<h1>U.S. Auto Market vs. the Fed (2019-2026)</h1>
<p>By James Silva. SQL + Python. Data: FRED (FEDFUNDS, TERMCBAUTO48NS, TOTALSA).</p><div style="display:flex;gap:12px;flex-wrap:wrap"><div style="border-top:4px solid #4e79a7;padding:8px 14px;background:#f5f5f5"><b style="font-size:24px">8.65%</b><br>peak loan APR</div><div style="border-top:4px solid #f28e2b;padding:8px 14px;background:#f5f5f5"><b style="font-size:24px">~16M</b><br>sales recovered</div><div style="border-top:4px solid #e15759;padding:8px 14px;background:#f5f5f5"><b style="font-size:24px">5.66%</b><br>late payments, record</div></div><p><b>Key finding:</b> Sales survive. Payments rise. Weak-credit buyers lose.</p>
{chart("Car loan rates follow the Fed late, and fall slower", [(fed, BLUE, "Fed Funds Rate"), (apr, ORANGE, "Auto Loan APR 48M")], 10, "%")}
<p>Car loan rates follow the Fed with a lag, and come down slower:
Fed fell to 3.88%, loans stayed at 7.47%.</p>
{chart("Sales recovered to ~16M despite peak loan rates", [(sales, BLUE, "Vehicle Sales")], 20, "M")}
<p>Sales crashed in 2020 (COVID) and 2022 (chip shortage), then recovered
to about 16M even with the most expensive loans.</p>
<p style="color:#888;font-size:13px">Sources: Federal Reserve Bank of St. Louis (FRED);
Federal Reserve Bank of New York, Household Debt and Credit 2026 Q3;
Experian Automotive Finance Market Q3 2026. Correlation is not causation.</p>
</body></html>"""

out = os.path.join(HERE, "auto_market_python_chart.html")
open(out, "w").write(html)
print(f"Chart saved: {out}")
