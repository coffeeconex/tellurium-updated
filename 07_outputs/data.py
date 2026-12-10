"""Pull report series from the tellurium model (repo checkout given by REPO)."""
import csv, os
from collections import defaultdict
REPO = os.environ.get("REPO", "/home/claude/coffeeconex/tu_s2")
R = lambda p: list(csv.DictReader(open(os.path.join(REPO, p), encoding="utf-8-sig")))
SUP = [r for r in R("04_research/WP8_integration/WP8_supply.csv") if r["count_in_balance"] == "yes" and r["output_t"]]
DEM = [r for r in R("04_research/WP8_integration/WP8_demand.csv") if r["te_t"]]
BAL = {(r["year"], r["scenario"]): r for r in R("05_data/clean/balance.csv")}
f = lambda v: float(v) if v not in ("", None) else None

def sc(year, scenario):  # history years use actual
    return "actual" if int(year) <= 2025 else scenario

def group(r):
    s, c = r["supply_source"], (r["country"] or r["region"])
    if r["flow_id"] == "F8-KOREA_ZINC": return "Korea Zinc"
    if s.startswith("recycling"): return "Recycling"
    if s == "mine_primary" or c == "Sweden": return "Kankberg (Sweden)"
    if s == "cu_refinery_new_circuit": return "New circuits"
    if c == "China": return "China"
    return "Other refiners"

def supply_by_group(years, scenario="base"):
    out = defaultdict(lambda: defaultdict(float))
    for r in SUP:
        if r["year"] in years and r["scenario"] == sc(r["year"], scenario):
            out[group(r)][r["year"]] += float(r["output_t"])
    return out

def total_supply(year, scenario="base"):
    return sum(float(r["output_t"]) for r in SUP if r["year"] == year and r["scenario"] == sc(year, scenario))

def demand_total(year, scenario="base"):
    v = [float(r["te_t"]) for r in DEM if r["year"] == year and r["scenario"] == sc(year, scenario)]
    return sum(v) if v else None

def demand_by_app(year, scenario="base"):
    d = defaultdict(float)
    for r in DEM:
        if r["year"] == year and r["scenario"] == sc(year, scenario): d[r["application"]] += float(r["te_t"])
    return d
