"""Grade and purity section (SC-11): demand by grade needed, and 2025 supply by highest grade evidenced.

usage: python 05_data/scripts/grade_section.py <Tellurium_2035 root>   (run after merge_load.py)
Inputs : 04_research/WP8_integration/WP8_demand.csv and WP8_supply.csv (counted model rows),
         04_research/WP8b_grade_profiles/supporting_grade_demand.csv and supporting_grade_supply.csv
Outputs: 04_research/WP8_integration/supporting_grade_demand_by_grade.csv
         04_research/WP8_integration/supporting_grade_supply_2025.csv
Demand: model tonnes x WP8b share of each use bought at each grade (low/base/high shares follow the scenario;
stress cases use base shares). Supply: no producer reports output by grade, so 2025 counted tonnes are
classed by the highest grade each line is evidenced to make. That is capability evidence, not output by grade.
"""
import csv, os, sys
from collections import defaultdict

root = sys.argv[1]
W8 = os.path.join(root, "04_research", "WP8_integration")
W8B = os.path.join(root, "04_research", "WP8b_grade_profiles")
rows = lambda p: list(csv.DictReader(open(p, encoding="utf-8-sig")))
num = lambda v: float(v) if v not in ("", None) else None

shares = defaultdict(list)  # application -> [(grade, low, base, high, conf, sources)]
for r in rows(os.path.join(W8B, "supporting_grade_demand.csv")):
    shares[r["application"]].append((r["grade_needed"], num(r["share_low"]), num(r["share_base"]), num(r["share_high"]), r["confidence"], r["source_ids"]))
GROUP = {"2N-3N": "up to 4N (2N-4N)", "5N": "5N", "5N-6N": "5N-6N", "6N-7N": "6N-7N"}

agg = defaultdict(float); unassigned = defaultdict(float)
for r in rows(os.path.join(W8, "WP8_demand.csv")):
    t = num(r["te_t"])
    if t is None or r["scenario"] == "actual" and int(r["year"]) < 2024:
        continue
    col = {"low": 1, "high": 3}.get(r["scenario"], 2)
    if r["application"] not in shares:
        unassigned[(r["year"], r["scenario"])] += t
        continue
    for g in shares[r["application"]]:
        agg[(r["year"], r["scenario"], GROUP.get(g[0], g[0]))] += t * (g[col] or 0)
out = []
for (y, s, g), t in sorted(agg.items()):
    out.append(dict(year=y, scenario=s, grade_needed=g, te_t=round(t, 1)))
for (y, s), t in sorted(unassigned.items()):
    out.append(dict(year=y, scenario=s, grade_needed="not assigned (other_emerging)", te_t=round(t, 1)))
with open(os.path.join(W8, "supporting_grade_demand_by_grade.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["year", "scenario", "grade_needed", "te_t"]); w.writeheader(); w.writerows(out)

# 2025 supply by highest grade evidenced (capability, not output by grade)
CLASS = {  # flow_id or asset -> (class, evidence)
    "F5-001": ("5N-6N (returned to First Solar as CdTe)", "captive loop re-refined to 5N-6N (WP5, WP8b First Solar profile)"),
    "F5-002": ("5N-6N (returned to First Solar as CdTe)", "end-of-life recovery, re-refined (WP5)"),
    "R0004": ("6N capable", "5N Plus, Canada: 6N metal and CdTe (WP8b; attribution of Canada line to 5N Plus D)"),
    "R0012": ("4N evidenced", "Jiangxi Copper Te9999 4N ingot brand (WP8b, A)"),
    "Japan": ("4N evidenced", "Japanese refiners report 4N metal and TeO2 (WP8b)"),
    "R0011": ("grade not disclosed", "Korea Zinc: grade not disclosed (WP8b)"),
    "M0001": ("intermediate (refined in China)", "Kankberg concentrate sold mainly to China; refined grade unknown (G801)"),
    "China": ("mixed: 4N to 7N, split not disclosed", "includes Vital (to 7N), Hengbang (7N claim), others; no grade split (WP8b, D)"),
}
supply = defaultdict(lambda: [0.0, set()])
for r in rows(os.path.join(W8, "WP8_supply.csv")):
    if r["year"] != "2025" or r["scenario"] != "actual" or r["count_in_balance"] != "yes" or not r["output_t"]:
        continue
    key = r["flow_id"] if r["flow_id"] in CLASS else r["asset_id"] if r["asset_id"] in CLASS else r["country"] if r["country"] in CLASS else None
    cls, ev = CLASS.get(key, ("grade not disclosed", f"{r['country'] or r['region']}: no grade evidence"))
    supply[cls][0] += float(r["output_t"]); supply[cls][1].add(ev)
with open(os.path.join(W8, "supporting_grade_supply_2025.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["highest_grade_evidenced", "te_t_2025", "evidence", "note"])
    for cls, (t, ev) in sorted(supply.items(), key=lambda x: -x[1][0]):
        w.writerow([cls, round(t, 1), "; ".join(sorted(ev)), "capability evidence, not output by grade"])
tot = defaultdict(float)
for r in out:
    if r["year"] in ("2025", "2030", "2035") and r["scenario"] in ("actual", "base"): tot[(r["year"], r["grade_needed"])] += r["te_t"]
for k in sorted(tot): print(k, round(tot[k]))
for cls, (t, _) in sorted(supply.items(), key=lambda x: -x[1][0]): print("2025 supply", cls, round(t))
