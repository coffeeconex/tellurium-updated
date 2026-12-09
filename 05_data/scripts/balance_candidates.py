"""Un-reviewed candidate balance for WP8 to start from (not a publishable balance).

usage: python balance_candidates.py <Tellurium_2035 root>
Writes 05_data/clean/balance_candidates.csv: year, scenario, line, te_t, rows, note.
Demand: WP2's annualised table (supporting_demand_annual.csv in the latest WP2 folder) if present, else clean demand.csv.
Supply: clean supply.csv. 'actual' rows apply to every scenario for that year.
Totals here are candidate sums of earlier WPs' rows: coverage is not asserted and double counting is not checked.
"""
import csv, glob, os, re, sys
from collections import defaultdict

root = sys.argv[1]
def rows(p): return list(csv.DictReader(open(p, encoding="utf-8-sig")))
def num(v):
    try: return float(str(v).replace(",", ""))
    except ValueError: return None
wp2 = sorted(glob.glob(os.path.join(root, "04_research", "WP2_*")), key=lambda d: int((re.search(r"_v(\d+)$", d) or [0, 1])[1]))
annual = os.path.join(wp2[-1], "supporting_demand_annual.csv") if wp2 else ""
dem = rows(annual) if annual and os.path.exists(annual) else rows(os.path.join(root, "05_data/clean/demand.csv"))
sup = rows(os.path.join(root, "05_data/clean/supply.csv"))
agg = defaultdict(lambda: [0.0, 0])
for side, data, val, line in (("demand", dem, "te_t", "application"), ("supply", sup, "output_t", "supply_source")):
    for r in data:
        v = num(r.get(val, ""))
        if v is None or not r.get("year"): continue
        for s in (("low", "base", "high") if r["scenario"] == "actual" else (r["scenario"],)):
            for key in ((r["year"], s, f"{side}:{r[line]}"), (r["year"], s, f"{side}:TOTAL")):
                agg[key][0] += v; agg[key][1] += 1
out = os.path.join(root, "05_data/clean/balance_candidates.csv")
with open(out, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["year", "scenario", "line", "te_t", "rows", "note"])
    for (y, s, l), (v, n) in sorted(agg.items()):
        w.writerow([y, s, l, round(v, 1), n, "candidate sum, not reviewed; coverage not asserted"])
print("wrote", out, len(agg), "lines; demand from", os.path.basename(annual) if dem and annual and os.path.exists(annual) else "demand.csv")
