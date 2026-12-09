"""Build a complete annual demand table from a WP demand CSV plus its annual totals table.

usage: python annualise_demand.py <WPx_demand.csv> <WPx_totals.csv> <out WPx_demand_annual.csv>

1. Per (year, scenario, application): if regional rows sum to the World row (within 1%), keep the
   regions and drop the World row; otherwise keep the World row and drop the partial regions.
2. Scenario series: 'actual' years apply to low/base/high alike. Missing years 2026-2035 are filled per
   application by linear interpolation between that scenario's known points (rows marked derived).
3. Filled years are scaled so each scenario-year total equals the WP's own totals table.
Original rows are kept unchanged; added rows have value_type=derived, confidence=D and a note.
"""
import csv, sys
from collections import defaultdict

SRC, TOT, OUT = sys.argv[1:4]
rows = list(csv.DictReader(open(SRC, encoding="utf-8-sig")))
cols = list(rows[0].keys())
tot = {(r["year"], s): float(r[s]) for r in csv.DictReader(open(TOT, encoding="utf-8-sig")) for s in ("low", "base", "high")}
v = lambda x: float(x["te_t"] or 0)

# 1. resolve world vs regional
grp = defaultdict(list)
for r in rows: grp[(r["year"], r["scenario"], r["application"])].append(r)
keep = []
for k, rs in grp.items():
    world = [r for r in rs if r["region"] == "World"]; reg = [r for r in rs if r["region"] != "World"]
    if world and reg:
        if abs(sum(map(v, reg)) - sum(map(v, world))) <= 0.01 * max(1, sum(map(v, world))): keep += reg
        else: keep += world
    else: keep += rs

# 2. interpolate per scenario/application on world totals
known = defaultdict(dict)  # (scen, app) -> {year: total}
for r in keep:
    scs = ("low", "base", "high") if r["scenario"] == "actual" else (r["scenario"],)
    for s in scs:
        known[(s, r["application"])][int(r["year"])] = known[(s, r["application"])].get(int(r["year"]), 0) + v(r)
# actual rows were added to each scenario above; make sure scenario rows don't double with actual rows in same year
have = {(r["scenario"], int(r["year"]), r["application"]) for r in keep}
added = []
for (s, app), pts in known.items():
    ys = sorted(pts)
    for y in range(2026, 2036):
        if (s, y, app) in have or ("actual", y, app) in have or y in pts and y <= 2025: continue
        lo = max([p for p in ys if p < y], default=None); hi = min([p for p in ys if p > y], default=None)
        if lo is None: continue
        val = pts[lo] if hi is None else pts[lo] + (pts[hi] - pts[lo]) * (y - lo) / (hi - lo)
        added.append({c: "" for c in cols} | {"year": str(y), "scenario": s, "application": app, "region": "World",
                     "te_t": val, "value_type": "derived", "confidence": "D",
                     "notes": f"interpolated by Claude between {lo} and {hi if hi else lo}; scaled to WP totals table"})

# 3. scale added rows to totals
for s in ("low", "base", "high"):
    for y in range(2026, 2036):
        fixed = sum(v(r) for r in keep if r["scenario"] in (s,) and r["year"] == str(y))
        add = [a for a in added if a["scenario"] == s and a["year"] == str(y)]
        t = tot.get((str(y), s))
        if add and t is not None:
            sub = sum(a["te_t"] for a in add)
            f = (t - fixed) / sub if sub else 1
            for a in add: a["te_t"] = a["te_t"] * f
for a in added: a["te_t"] = f"{a['te_t']:.1f}"

out = keep + added
w = csv.DictWriter(open(OUT, "w", encoding="utf-8", newline=""), fieldnames=cols); w.writeheader(); w.writerows(out)
# report
chk = defaultdict(float)
for r in out:
    for s in (("low", "base", "high") if r["scenario"] == "actual" else (r["scenario"],)): chk[(r["year"], s)] += float(r["te_t"] or 0)
bad = [(k, round(chk[k]), tot[k]) for k in tot if abs(chk.get(k, 0) - tot[k]) > 2]
print(f"kept {len(keep)} original rows, added {len(added)} derived rows; years off from totals table: {bad}")
