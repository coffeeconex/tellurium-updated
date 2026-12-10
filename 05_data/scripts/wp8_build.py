"""WP8 step 2b: build the canonical model rows from candidate evidence plus WP8 decisions.

usage: python 05_data/scripts/wp8_build.py <Tellurium_2035 root> [--decisions PATH]

Reads
  04_research/WP3..WP7 latest folders, WPx_supply.csv   candidate supply rows (never WP8's own output)
  04_research/WP2_*/supporting_demand_annual.csv  annual demand (latest WP2 folder)
  04_research/WP1_*/supporting_production_preferred.csv  preferred historical world output
  04_research/WP8_integration/supporting_decisions.csv   WP8 rules (step 2a; see WP8 prompt)
Writes (04_research/WP8_integration/)
  WP8_demand.csv, WP8_supply.csv, WP8_coverage.csv, supporting_demand_history.csv, supporting_build_report.md

Built-in rules (each can be overridden by a decision):
  * Demand: one demand_id per application x region (D-<application>-<region>). Rows WP2 marked
    derived (interpolated) take their source_ids from the same application's sourced rows.
  * History 2010-2024 (scenario actual): one line per country from WP1 observations (WP1's preferred series
    for China; WP3 actuals for Sweden/Kankberg), plus a derived "other countries" line up to WP1's preferred
    world total. Multiple values per country-year: WP1 preferred/latest revision, then best grade, then
    document over snippet; remaining ties are flagged. Candidate pre-2025 mine/refinery rows are replaced.
    Recycling rows (stage SEC) are kept: they are outside the USGS series.
  * End-use history 2010-2023: written to supporting_demand_history.csv for exhibits only (not model demand).
  * 2025 onward: candidate supply rows by country/asset. Missing flow_id -> F8-<source>-<asset|country|region>;
    missing stage -> SEC for recycling, otherwise REF; missing count_in_balance -> yes;
    missing access -> unknown; missing qualification -> unknown.
  * A counted row with a blank value stays blank: the cell's coverage is then partial (SC-07).
  * Coverage: default partial where any counted value exists, unknown where none. A decision may set
    complete (needs source_ids and a note) or override.

Decision file columns (supporting_decisions.csv):
  rule_id, action, side, match_field, match_value, years, scenarios, value, set_field, set_value,
  value_type, source_ids, confidence, notes
  action  = set | exclude | fill | add | scale | copy_scenario | coverage
  years   = "2026-2035", "2025", "2026;2028" or "all";  scenarios = "low;base;high", "actual" or "all"
  set           set set_field = set_value on matching rows
  exclude       drop matching rows from the model
  fill          for each matching flow, create rows for missing years x scenarios: value = number,
                or "carry" (nearest earlier year in the same scenario, else base, else actual)
  add           new row: match_value is the flow_id/demand_id, set_field/set_value optional extra
                field (e.g. supply_source=cu_refinery_new_circuit); value may be blank
  scale         multiply matching values by value (e.g. risking factor 0.5)
  copy_scenario copy all rows of match_value scenario into each scenario in `scenarios` (stress cases)
  coverage      coverage_status = set_value for side/years/scenarios, with source_ids and notes
Rules run in file order. Every applied rule is listed in the build report with the rows it touched.
"""
import argparse, csv, glob, os, re
from collections import defaultdict, OrderedDict

DEMAND_F = ("year scenario application region product_form purity te_t intensity_value intensity_unit driver_value "
            "driver_unit value_type source_ids confidence notes demand_id match_key qualification access page_ref gap_id").split()
SUPPLY_F = ("year scenario supply_source country region asset_id capacity_t output_t probability_class value_type "
            "source_ids confidence notes flow_id stage count_in_balance product_form purity qualification access "
            "match_key feed_origin page_ref gap_id").split()
COVER_F = "year scenario side coverage_status source_ids gap_id notes".split()
FORECAST = ("low", "base", "high")


def rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [dict(r) for r in csv.DictReader(f)]


def latest(root, wp, name):
    def ver(d):
        m = re.search(r"_v(\d+)$", d)
        return int(m.group(1)) if m else 1
    for d in sorted(glob.glob(os.path.join(root, "04_research", f"{wp}_*")), key=ver, reverse=True):
        p = os.path.join(d, name)
        if os.path.exists(p):
            return p
    return None


def slug(*parts):
    s = "-".join(p for p in parts if p)
    return re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")[:40] or "NA"


def num(v):
    try:
        return float(str(v).replace(",", ""))
    except (TypeError, ValueError):
        return None


def fmt(x):
    return "" if x is None else (str(int(x)) if float(x).is_integer() else f"{x:.2f}".rstrip("0").rstrip("."))


def years(spec, allowed):
    if spec in ("", "all"):
        return set(allowed)
    out = set()
    for part in spec.split(";"):
        if "-" in part:
            a, b = part.split("-")
            out |= {str(y) for y in range(int(a), int(b) + 1)}
        else:
            out.add(part.strip())
    return out


def scenarios(spec, allowed):
    return set(allowed) if spec in ("", "all") else {s.strip() for s in spec.split(";")}


def candidate_supply(root):
    """Supply rows from each WP's latest folder (WP3-WP7), never from WP8's own output."""
    best = {}
    for d in glob.glob(os.path.join(root, "04_research", "WP*_*")):
        name = os.path.basename(d)
        wp = name.split("_")[0]
        if wp == "WP8" or not os.path.isdir(d):
            continue
        m = re.search(r"_v(\d+)$", name)
        v = int(m.group(1)) if m else 1
        if wp not in best or v > best[wp][0]:
            best[wp] = (v, d)
    out = []
    for wp, (v, d) in sorted(best.items()):
        p = os.path.join(d, f"{wp}_supply.csv")
        if os.path.exists(p):
            out += rows(p)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root")
    ap.add_argument("--decisions")
    a = ap.parse_args()
    root = a.root
    out = os.path.join(root, "04_research", "WP8_integration")
    os.makedirs(out, exist_ok=True)
    dec_path = a.decisions or os.path.join(out, "supporting_decisions.csv")
    log = []

    # ---------- demand ----------
    dem_path = latest(root, "WP2", "supporting_demand_annual.csv")
    demand = []
    src_by_app = defaultdict(set)
    raw = rows(dem_path)
    for r in raw:
        for s in r.get("source_ids", "").split(";"):
            if s.strip():
                src_by_app[r["application"]].add(s.strip())
    asm_path = latest(root, "WP2", "WP2_assumptions.csv")
    src_by_asm = defaultdict(set)
    for r in rows(asm_path) if asm_path else []:
        for s in r.get("basis_source_ids", "").split(";"):
            if s.strip():
                src_by_asm[r.get("applies", "")].add(s.strip())
    unsourced = defaultdict(float)
    for r in raw:
        d = {f: r.get(f, "") for f in DEMAND_F}
        d["demand_id"] = d["demand_id"] or "D-" + slug(r["application"], r["region"])
        d["qualification"] = d["qualification"] or "unknown"
        d["access"] = d["access"] or "unknown"
        if num(d["te_t"]) is not None and not d["source_ids"]:
            app = r["application"]
            if src_by_app[app]:
                d["source_ids"] = ";".join(sorted(src_by_app[app]))
                why = "source_ids = the application's sourced anchor rows"
            elif src_by_asm[app]:
                d["source_ids"] = ";".join(sorted(src_by_asm[app]))
                why = "source_ids = WP2 assumption basis for this application"
            else:
                unsourced[(app, d["scenario"], d["year"])] += num(d["te_t"])
                why = f"WP2 value {d['te_t']} t withheld: no source for this application (evidence standard; gap-fill)"
                d["te_t"] = ""
            d["notes"] = (d["notes"] + "; " if d["notes"] else "") + why + " (wp8_build)"
        demand.append(d)
    log.append(f"Demand: {len(demand)} rows from {os.path.relpath(dem_path, root)}")
    if unsourced:
        apps = sorted({k[0] for k in unsourced})
        b25 = sum(v for k, v in unsourced.items() if k[1] in ("actual", "base") and k[2] == "2025")
        log.append(f"Demand values withheld (no source in WP2): {', '.join(apps)}; {b25:.0f} t in 2025 - coverage stays partial until sourced")

    # ---------- supply ----------
    supply = []
    # History before 2025: WP1 country series + residual to WP1's preferred world total (A2)
    hist = rows(latest(root, "WP1", "supporting_production_preferred.csv"))
    pref = {(r["country"], r["year"]): r for r in hist}
    obs = [r for r in rows(os.path.join(root, "05_data", "clean", "observations.csv"))
           if r.get("wp") == "WP1"  # SC-08 item 7: WP1's observations only (other WPs' USGS rows would add duplicate country lines)
           and r.get("metric") == "refinery production" and r.get("country") not in ("", "World")
           and r.get("scenario", "actual") == "actual" and r["year"].isdigit() and int(r["year"]) < 2025]
    rank = {"A": 0, "B": 1, "C": 2, "D": 3, "": 4}
    def canon(c):  # one spelling per country, so a country cannot appear as two lines
        c = re.sub(r"\s*\(concentrates?\)", "", c).strip()
        return {"Russia": "Russian Federation", "Korea, Republic of": "Republic of Korea", "Korea Republic of": "Republic of Korea",
                "United States": "United States of America"}.get(c, c)
    pref = {(canon(c), y): r for (c, y), r in pref.items()}
    by_cy = defaultdict(list)
    for r in obs:
        r["country"] = canon(r["country"])
        by_cy[(r["country"], r["year"])].append(r)
    mines_hist = {}  # Sweden (Kankberg) is in the USGS refinery table: use WP3's actual rows as its country line
    for r in candidate_supply(root):
        if r["supply_source"] == "mine_primary" and r["scenario"] == "actual" and int(r["year"]) < 2025 and num(r["output_t"]) is not None:
            mines_hist[(canon(r["country"]), r["year"])] = r
    ties = 0
    for y in range(2010, 2025):
        y = str(y); total = 0.0; parts = []
        countries = sorted({c for c, yy in by_cy if yy == y} | {c for c, yy in pref if yy == y and c != "World"}
                           | {c for c, yy in mines_hist if yy == y})
        for c in countries:
            if (c, y) in pref and pref[(c, y)]["preferred_t"]:
                r = pref[(c, y)]
                val, vt, src, conf, why = r["preferred_t"], r["value_type"] or "reported", r["source_ids"], r["confidence"], f"WP1 preferred ({r['preferred_source']})"
            elif (c, y) in mines_hist:
                r = mines_hist[(c, y)]
                val, vt, src, conf, why = r["output_t"], r["value_type"] or "reported", r["source_ids"], r["confidence"], "WP3 mine actual (in USGS refinery table)"
            else:
                cands = by_cy.get((c, y), [])
                if not cands:
                    continue
                key = lambda r: (0 if re.search(r"pref|latest USGS revision", r["notes"], re.I) else 1,
                                 rank.get(r["confidence"], 4), 1 if "snippet" in r["notes"] else 0)
                cands = sorted(cands, key=key)
                best = cands[0]
                others = sorted({x["value"] for x in cands[1:] if x["value"] != best["value"]})
                tie = len(cands) > 1 and key(cands[1]) == key(best) and cands[1]["value"] != best["value"]
                ties += tie
                val, vt, src, conf = best["value"], best["value_type"] or "reported", best["source_ids"], best["confidence"]
                why = f"WP1 observation {best['obs_id']}" + (f"; alternatives {', '.join(others)}" if others else "") + ("; TIE - review in 2a" if tie else "")
            if num(val) is None:
                continue
            total += num(val); parts.append(c)
            supply.append(dict(year=y, scenario="actual", supply_source="cu_refinery_existing", country=c,
                               output_t=val, value_type=vt, source_ids=src, confidence=conf,
                               notes=f"history: {why} (wp8_build)", flow_id="F1-" + slug(c), stage="REF",
                               count_in_balance="yes", qualification="unknown", access="unknown"))
        w = pref.get(("World", y))
        if w and w["preferred_t"]:
            resid = num(w["preferred_t"]) - total
            if resid > 0.5:
                supply.append(dict(year=y, scenario="actual", supply_source="cu_refinery_existing", region="Rest of world",
                                   output_t=fmt(resid), value_type="derived", source_ids=w["source_ids"], confidence="D",
                                   notes=f"history: WP1 preferred world {w['preferred_t']} t minus {len(parts)} country lines; unattributed countries (wp8_build)",
                                   flow_id="F1-OTHER", stage="REF", count_in_balance="yes", qualification="unknown", access="unknown"))
            elif resid < -0.5:
                log.append(f"History {y}: country lines exceed WP1 world total by {-resid:.0f} t - review in 2a")
        elif w:
            log.append(f"History {y}: WP1 world total is a range ({w['value_low']}-{w['value_high']} t); country lines only, coverage partial")
    log.append(f"History 2010-2024: country lines from WP1/WP3 plus residual to WP1 world total; {ties} ties flagged for 2a")
    dropped = 0
    for r in candidate_supply(root):
        s = {f: r.get(f, "") for f in SUPPLY_F}
        recycling = s["supply_source"].startswith("recycling")
        if s["scenario"] == "actual" and int(s["year"]) < 2025 and not recycling:
            dropped += 1
            continue
        key = s["asset_id"] or s["country"] or s["region"]
        s["flow_id"] = s["flow_id"] or "F8-" + slug(s["supply_source"], key)
        s["stage"] = s["stage"] or ("SEC" if recycling else "REF")
        s["count_in_balance"] = s["count_in_balance"] or "yes"
        s["access"] = s["access"] or "unknown"
        s["qualification"] = s["qualification"] or "unknown"
        supply.append(s)
    log.append(f"Supply: {len(supply)} rows ({sum(1 for s in supply if s['flow_id'].startswith('F1-'))} history rows; "
               f"{dropped} pre-2025 candidate rows replaced by the history lines)")

    # A1: end-use history 2010-2023 for exhibits only (NOT model demand: it is built from production, so a
    # balance against it would be ~0 by construction). Replaced by independent consumption data when sourced.
    SHARES = {  # USGS end-use split; stale after 2012 (published unchanged to 2023)
        "2010": ("O0336;O0337;O0338;O0339", "S0070", {"cdte_pv": 40, "thermoelectric": 30, "metallurgical": 15, "other": 15}),
        "2012": ("O0331;O0332;O0333;O0334;O0335", "S0069", {"cdte_pv": 40, "thermoelectric": 30, "metallurgical": 15, "rubber_chemical": 5, "other": 10}),
    }
    hist_tot = defaultdict(float)
    for r in supply:
        if r["flow_id"].startswith("F1-") and num(r["output_t"]) is not None:
            hist_tot[r["year"]] += num(r["output_t"])
    eu = []
    for y in sorted(hist_tot):
        if int(y) > 2023:
            continue
        obs_ids, src, shares = SHARES["2010"] if int(y) < 2012 else SHARES["2012"]
        w = pref.get(("World", y), {})
        lo, hi = num(w.get("value_low")), num(w.get("value_high"))
        ranged = not w.get("preferred_t") and lo is not None and hi is not None
        for app, sh in shares.items():
            eu.append(dict(year=y, application=app,
                           te_t="" if ranged else fmt(round(hist_tot[y] * sh / 100, 1)),
                           te_t_low=fmt(round(lo * sh / 100, 1)) if ranged else "",
                           te_t_high=fmt(round(hi * sh / 100, 1)) if ranged else "", share_pct=sh,
                           refined_output_basis=(f"WP1 world range {w['value_low']}-{w['value_high']} t" if ranged
                                                 else f"{fmt(hist_tot[y])} t identified refined output"),
                           share_obs_ids=obs_ids, source_ids=src if not ranged else f"{src};{w.get('source_ids', '')}",
                           value_type="estimate", confidence="D",
                           notes="apparent use = identified refined output x USGS end-use share; excludes captive recycling and stock change"
                                 + ("; 2023 alternative: solar ~50% (O0342, C)" if y == "2023" else "")
                                 + ("; share split stale after 2012 (USGS)" if int(y) > 2012 else "")))
    with open(os.path.join(out, "supporting_demand_history.csv"), "w", encoding="utf-8", newline="") as f:
        flds = "year application te_t te_t_low te_t_high share_pct refined_output_basis share_obs_ids source_ids value_type confidence notes".split()
        w = csv.DictWriter(f, fieldnames=flds); w.writeheader(); w.writerows(eu)
    log.append(f"End-use history 2010-2023 (exhibits only, not in Balance): {len(eu)} rows -> supporting_demand_history.csv")

    coverage = OrderedDict()
    allowed_years = [str(y) for y in range(2010, 2036)]

    # ---------- decisions ----------
    decisions = rows(dec_path) if os.path.exists(dec_path) else []
    if not decisions:
        log.append(f"No decisions file at {os.path.relpath(dec_path, root)}: built-in rules only")
    for d in decisions:
        act, side = d["action"].strip(), d.get("side", "supply").strip() or "supply"
        data = supply if side == "supply" else demand
        idf = "flow_id" if side == "supply" else "demand_id"
        yrs = years(d.get("years", ""), allowed_years)
        scs = scenarios(d.get("scenarios", ""), ("actual",) + FORECAST)
        mf, mv = d.get("match_field", "").strip(), d.get("match_value", "").strip()
        metric = "output_t" if side == "supply" else "te_t"
        sel = lambda r: r["year"] in yrs and r["scenario"] in scs and (not mf or r.get(mf, "") == mv)
        n = 0
        if act == "set":
            for r in data:
                if sel(r):
                    r[d["set_field"]] = d["set_value"]; n += 1
        elif act == "exclude":
            keep = [r for r in data if not sel(r)]
            n = len(data) - len(keep); data[:] = keep
        elif act == "scale":
            for r in data:
                if sel(r) and num(r[metric]) is not None:
                    r[metric] = fmt(num(r[metric]) * float(d["value"]))
                    r["notes"] = (r["notes"] + "; " if r["notes"] else "") + f"scaled x{d['value']} ({d['rule_id']})"
                    n += 1
        elif act == "fill":
            flows = defaultdict(list)
            for r in data:
                if not mf or r.get(mf, "") == mv:
                    flows[r[idf]].append(r)
            for fid, rs in flows.items():
                have = {(r["year"], r["scenario"]) for r in rs}
                template = sorted(rs, key=lambda r: r["year"])[-1]
                for sc in scs:
                    for y in sorted(yrs):
                        if (y, sc) in have:
                            continue
                        if d["value"].strip() == "carry":
                            cands = [r for r in rs if num(r[metric]) is not None and r["year"] <= y]
                            pick = (max((r for r in cands if r["scenario"] == sc), key=lambda r: r["year"], default=None)
                                    or max((r for r in cands if r["scenario"] == "base"), key=lambda r: r["year"], default=None)
                                    or max((r for r in cands if r["scenario"] == "actual"), key=lambda r: r["year"], default=None))
                            val = pick[metric] if pick else ""
                        else:
                            val = d["value"]
                        new = dict(template, year=y, scenario=sc, value_type=d["value_type"] or "assumption",
                                   source_ids=d["source_ids"] or template.get("source_ids", ""),
                                   confidence=d.get("confidence", "") or "D",
                                   notes=f"filled by {d['rule_id']}: {d.get('notes', '')}")
                        new[metric] = val
                        data.append(new); rs.append(new); have.add((y, sc)); n += 1
        elif act == "add":
            for sc in scs:
                for y in sorted(yrs):
                    base = dict.fromkeys(SUPPLY_F if side == "supply" else DEMAND_F, "")
                    base.update(year=y, scenario=sc, value_type=d["value_type"], source_ids=d["source_ids"],
                                confidence=d.get("confidence", ""), notes=f"{d['rule_id']}: {d.get('notes', '')}")
                    base[idf] = mv
                    base[metric] = d["value"]
                    if side == "supply":
                        base.update(stage="REF", count_in_balance="yes", access="unknown", qualification="unknown")
                    else:
                        base.update(access="unknown", qualification="unknown")
                    for pair in d.get("set_field", "").split(";"):
                        if "=" in pair:
                            k, v = pair.split("=", 1); base[k.strip()] = v.strip()
                    data.append(base); n += 1
        elif act == "copy_scenario":
            for tgt in scs:
                for lst in (supply, demand):
                    src = [r for r in lst if r["scenario"] == mv]
                    lst.extend(dict(r, scenario=tgt) for r in src); n += len(src)
        elif act == "coverage":
            for sc in scs:
                for y in yrs:
                    coverage[(y, sc, side)] = dict(year=y, scenario=sc, side=side, coverage_status=d["set_value"],
                                                   source_ids=d["source_ids"], gap_id=d.get("gap_id", ""),
                                                   notes=d.get("notes", ""))
                    n += 1
        else:
            raise SystemExit(f"{d['rule_id']}: unknown action {act}")
        log.append(f"{d['rule_id']} {act} {side} {mf}={mv} years={d.get('years','')} scenarios={d.get('scenarios','')}: {n} rows")

    # ---------- duplicates and default coverage ----------
    for lst, idf in ((supply, "flow_id"), (demand, "demand_id")):
        seen = {}
        for r in lst:
            k = (r["year"], r["scenario"], r[idf])
            if k in seen and not (lst is supply and r["count_in_balance"] != "yes"):
                raise SystemExit(f"Duplicate counted {idf} {k}: add a decision to split or exclude one row")
            seen[k] = r
    cells = defaultdict(list)
    for side, lst, metric in (("supply", supply, "output_t"), ("demand", demand, "te_t")):
        for r in lst:
            if side == "demand" or r["count_in_balance"] == "yes":
                cells[(r["year"], r["scenario"], side)].append(r[metric])
    for k, vals in cells.items():
        if k not in coverage:
            blanks = sum(1 for v in vals if num(v) is None)
            coverage[k] = dict(year=k[0], scenario=k[1], side=k[2],
                               coverage_status="partial" if any(num(v) is not None for v in vals) else "unknown",
                               source_ids="", gap_id="",
                               notes=f"default (wp8_build): {len(vals)} counted rows, {blanks} without a value")

    for name, flds, data in (("WP8_demand.csv", DEMAND_F, demand), ("WP8_supply.csv", SUPPLY_F, supply),
                             ("WP8_coverage.csv", COVER_F, list(coverage.values()))):
        with open(os.path.join(out, name), "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=flds, extrasaction="ignore"); w.writeheader(); w.writerows(data)
    totals = defaultdict(float)
    for r in supply:
        if r["count_in_balance"] == "yes" and num(r["output_t"]) is not None:
            totals[(r["year"], r["scenario"], "S")] += num(r["output_t"])
    for r in demand:
        if num(r["te_t"]) is not None:
            totals[(r["year"], r["scenario"], "D")] += num(r["te_t"])
    lines = ["# WP8 build report", "", *[f"- {x}" for x in log], "",
             "| year | scenario | demand_t | supply_t | coverage D/S |", "|---|---|---|---|---|"]
    for (y, sc) in sorted({(k[0], k[1]) for k in totals}):
        if y in ("2010", "2015", "2020", "2024", "2025", "2026", "2030", "2035"):
            cd = coverage.get((y, sc, "demand"), {}).get("coverage_status", "unknown")
            cs = coverage.get((y, sc, "supply"), {}).get("coverage_status", "unknown")
            lines.append(f"| {y} | {sc} | {fmt(totals.get((y, sc, 'D')))} | {fmt(totals.get((y, sc, 'S')))} | {cd}/{cs} |")
    open(os.path.join(out, "supporting_build_report.md"), "w").write("\n".join(lines) + "\n")
    print("\n".join(log))
    print(f"wrote {len(demand)} demand, {len(supply)} supply, {len(coverage)} coverage rows to {os.path.relpath(out, root)}")


if __name__ == "__main__":
    main()
