"""WP8 gap-fill merge: review staged external findings and stage the accepted rows for the model.

usage: python 05_data/scripts/gapfill_merge.py <Tellurium_2035 root> <mcs_tables.csv>

Inputs (04_research/_staging/):
  WP8_gapfill/P1_findings.csv, P2_findings.csv, P3_findings.csv   (Perplexity gap-fill)
  perplexity_valule_chain/Tellurium_value_chain_figures.csv, Tellurium_China_plant_tonnages.csv,
  Tellurium_value_chain_participants.csv, Tellurium_value_chain_links.csv
  mcs_tables.csv: USGS MCS 2010-2026 production tables parsed from 03_sources/raw PDFs (checked against P5)
Outputs (04_research/WP8_integration/):
  WP8_observations.csv, WP8_sources.csv, WP8_refineries.csv, WP8_mines.csv, WP8_participants.csv,
  WP8_relationships.csv, WP8_gaps.csv, supporting_gapfill_review.csv (every input row: decision + reason),
  supporting_decisions.csv (rules D10+ replaced)
Review rules (applied in order, first match wins) are listed in REJECT and in review(); each row's
decision and reason are written to supporting_gapfill_review.csv.
"""
import csv, os, re, sys
from collections import defaultdict, Counter

root, mcs_path = sys.argv[1], sys.argv[2]
ST = os.path.join(root, "04_research", "_staging")
OUT = os.path.join(root, "04_research", "WP8_integration")
rows = lambda p: list(csv.DictReader(open(p, encoding="utf-8-sig")))
def num(v):
    try: return float(str(v).replace(",", "").strip())
    except ValueError: return None
def yr(v):
    m = re.fullmatch(r"\s*(19|20)\d\d\s*", v or "")
    return v.strip() if m else ""

# ---------------- sources ----------------
reg = rows(os.path.join(root, "03_sources", "source_register.csv"))
by_url = {r["url"].strip().rstrip("/"): r["source_id"] for r in reg if r["url"].strip()}
SRC_F = "source_id title publisher author publication_date url source_type default_grade paywalled access_date local_file notes".split()
new_src = [
    dict(source_id="S8501", title="Mineral Commodity Summaries 2010 - Tellurium", publisher="U.S. Geological Survey",
         publication_date="2010-01", url="https://minerals.usgs.gov/minerals/pubs/mcs/2010/mcs2010.pdf", source_type="gov_stats",
         default_grade="A", paywalled="no", access_date="2026-12-10", local_file="S8501_USGS_MCS2010_tellurium.pdf",
         notes="Tellurium pages supplied by user; table parsed 2026-12-10"),
    dict(source_id="S8502", title="Mineral Commodity Summaries 2018 - Tellurium", publisher="U.S. Geological Survey",
         publication_date="2018-01", url="https://minerals.usgs.gov/minerals/pubs/mcs/2018/mcs2018.pdf", source_type="gov_stats",
         default_grade="A", paywalled="no", access_date="2026-12-10", local_file="S8502_USGS_MCS2018_tellurium.pdf",
         notes="Tellurium pages supplied by user; table parsed 2026-12-10"),
]
next_id = [8504]
def stype(url, title):
    u, t = url.lower(), title.lower()
    if any(k in u for k in ("usgs.gov", "d9-wret", "energy.gov", "osti.gov", "jrc", "europa.eu", "nic.in", "gov.", ".gov", "nlr.gov")): return "gov_stats"
    if "sec.gov" in u or "annual report" in t or "hkexnews" in u or "cninfo" in u or "10-k" in t: return "company_filing"
    if any(k in u for k in ("cell.com", "wiley", "sciencedirect", "springer", "mdpi", "rsc.org", "doi.org", "tu-berlin")): return "peer_reviewed"
    if any(k in t for k in ("presentation", "investor")): return "company_presentation"
    return "trade_press" if u else "other"
def source_for(r):
    url = (r.get("url") or "").strip().rstrip("/")
    if not url.startswith("http"): return None
    if url in by_url: return by_url[url]
    sid = f"S{next_id[0]}"; next_id[0] += 1
    by_url[url] = sid
    new_src.append(dict(source_id=sid, title=(r.get("source_title") or "")[:200], publisher=r.get("publisher", ""),
                        publication_date=r.get("publication_date", ""), url=url, source_type=stype(url, r.get("source_title", "")),
                        default_grade=r.get("confidence") if r.get("confidence") in ("A", "B", "C", "D") else "C",
                        paywalled="no", access_date="2026-12-10", notes="WP8 gap-fill (Perplexity), staged 2026-12-10"))
    return sid
MCS_SRC = {"2010": "S8501", "2011": "S0075", "2012": "S0072", "2013": "S0073", "2014": "S0074", "2015": "S0011",
           "2016": "S0010", "2017": "S0009", "2018": "S8502", "2019": "S0071", "2020": "S0008", "2021": "S0007",
           "2022": "S0006", "2023": "S0005", "2024": "S0004", "2025": "S0003", "2026": "S0001"}

# ---------------- observations ----------------
OBS_F = ("obs_id wp stage metric entity country region year scenario value value_low value_high unit te_basis "
         "product_form purity value_type source_ids page_ref confidence notes").split()
obs, review = [], []
oid = [85001]
def add_obs(r, src, metric=None, note="", stage=""):
    unit = r.get("unit", "")
    basis = "gross" if "gross" in (unit + r.get("metric", "")).lower() else ("contained" if "te" in unit.lower() else "")
    o = dict(obs_id=f"O{oid[0]}", wp="WP8", stage=stage, metric=(metric or r["metric"])[:120], entity=r.get("entity", "")[:120],
             country=r.get("country", ""), region="", year=yr(r.get("year", "")), scenario="actual",
             value=r.get("value", "") if num(r.get("value")) is not None else "",
             value_low=r.get("value_low", "") if num(r.get("value_low")) is not None else "",
             value_high=r.get("value_high", "") if num(r.get("value_high")) is not None else "",
             unit=unit[:40], te_basis=basis, product_form="", purity="",
             value_type=r.get("value_type") if r.get("value_type") in ("reported", "derived") else "reported",
             source_ids=src, page_ref=(r.get("page_or_table", "") + " | " + (r.get("quote_or_locator", "") or ""))[:240].strip(" |"),
             confidence=r.get("confidence") if r.get("confidence") in ("A", "B", "C", "D") else "D",
             notes=(note + ("; period: " + r["year"] if r.get("year") and not yr(r.get("year")) else "") + ("; " + r.get("notes", "") if r.get("notes") else ""))[:400].strip("; "))
    oid[0] += 1; obs.append(o); return o["obs_id"]

# 1) USGS MCS tables (verified parse)
for r in rows(mcs_path):
    v = r["value"]
    c = r["country"].replace(" total (rounded)", "").strip()
    src = MCS_SRC[r["edition"]]
    rr = dict(metric="refinery production", entity=f"USGS MCS {r['edition']} table", country=c, year=r["year"], unit="t Te",
              value=v if num(v) is not None else ("0" if v == "—" else ""), value_type="reported", confidence="A",
              page_or_table="World refinery production table", notes="")
    if v in ("W", "NA"): rr["notes"] = f"printed {v} ({'withheld' if v == 'W' else 'not available'})"
    if v == "—": rr["notes"] = "printed — (zero)"
    o = add_obs(rr, src, stage="REF", note=f"MCS {r['edition']} edition; parsed from PDF, checked against P5")
    review.append(dict(input_file="03_sources/raw (MCS PDFs)", input_id=f"MCS{r['edition']}-{c}-{r['year']}", decision="accept",
                       reason="verified USGS table value", target=o))

REJECT_TEXT = [
    (r"hunan silver.*320|320.*county", "county total attributed to one company (D); not company output"),
]
CAP_COUNTRY = {"China": "1000", "Japan": "75", "Russia": "80", "World": "1300", "Canada": "30", "Uzbekistan": "50",
               "South Africa": "10", "Bulgaria": "5", "Sweden": "50"}
seen = set()
def review_row(fname, r, idcol="finding_id"):
    rid = r.get(idcol, "")
    m, val, url = r.get("metric", ""), r.get("value", ""), (r.get("url") or "").strip()
    text = " ".join(str(r.get(k, "")) for k in ("entity", "metric", "value", "notes")).lower()
    def rec(dec, why, target=""):
        review.append(dict(input_file=fname, input_id=rid, decision=dec, reason=why, target=target))
    if "not found" in (val + m).lower() or (not val and not r.get("value_low")):
        return rec("reject", "no value (search reported nothing found); kept as gap evidence only")
    if not url.startswith("http"):
        return rec("reject", "no URL for the number (evidence standard)")
    for pat, why in REJECT_TEXT:
        if re.search(pat, text): return rec("reject", why)
    if r.get("topic") == "country_or_world_total" and "Mineral Commodity" in r.get("source_title", ""):
        c = {"Russian Federation": "Russia", "United States of America": "United States"}.get(r.get("country", ""), r.get("country", ""))
        if r.get("year") == "2025" and CAP_COUNTRY.get(c.split(" (")[0].replace("World (excl. US)", "World")) == val:
            return rec("relabel-reject", "USGS 2026 capacity column recorded as 2025 production; capacity already staged from MCS 2026 (report as capacity, not production)")
        if c.startswith("United States") and "production" in m.lower():
            return rec("reject", "US trade figure (imports/exports) labelled as production; USGS withholds US production")
        return rec("duplicate", "USGS MCS value already staged from the verified PDF tables")
    key = (r.get("entity", "").lower()[:40], r.get("year", ""), m.lower()[:60], val, url)
    if key in seen:
        return rec("duplicate", "same entity, year, metric, value and URL already staged")
    seen.add(key)
    src = source_for(r)
    note = ""
    ml = m.lower()
    if "target" in ml or "plan" in ml or "planned" in ml: note = "PLAN/TARGET - not output"
    if "capacity" in ml: note = (note + "; " if note else "") + "CAPACITY - not output"
    if "context only" in ml: return rec("reject", "context only, not tellurium")
    if "vital" in text and "600" in val: note = "group total incl. recycling/trading; overlaps smelter output - do not add (C)"
    stage = "REF" if re.search(r"refin|tellurium produced|output|production", ml) and "consum" not in ml else ""
    o = add_obs(r, src, note=note, stage=stage if not ("capacity" in ml or "target" in ml) else "")
    rec("accept", "sourced number" + (f" ({note})" if note else ""), o)

for f in ("P1_findings.csv", "P2_findings.csv", "P3_findings.csv"):
    for r in rows(os.path.join(ST, "WP8_gapfill", f)): review_row("WP8_gapfill/" + f, r)
for f in ("Tellurium_value_chain_figures.csv", "Tellurium_China_plant_tonnages.csv"):
    for r in rows(os.path.join(ST, "perplexity_valule_chain", f)): review_row("perplexity_valule_chain/" + f, r)
# P5: keep its capacity and text-statement rows (the table rows are covered by the PDF parse)
for r in rows(os.path.join(ST, "WP8_gapfill", "P5_findings.csv")):
    t = r.get("topic", "")
    if t in ("World refinery capacity", "Text statement") and num(r.get("value")) is not None:
        ed = re.search(r"(20[12]\d)", r.get("source_title", ""))
        src = MCS_SRC.get(ed.group(1)) if ed else None
        if src:
            o = add_obs(r, src, note=("CAPACITY - not output; " if "capacity" in t.lower() else "chapter text; ") + "from P5 (PDF read)")
            review.append(dict(input_file="WP8_gapfill/P5_findings.csv", input_id=r["finding_id"], decision="accept", reason=t, target=o))
            continue
    review.append(dict(input_file="WP8_gapfill/P5_findings.csv", input_id=r.get("finding_id", ""), decision="covered",
                       reason="table value/price/revision row: covered by the verified PDF parse or WP1 prices", target=""))

# ---------------- registers ----------------
def pre_wp8(layout, idcol):
    """Register as it stands before WP8: each WP's latest folder (highest _vN), later WPs replacing rows by ID.
    Reading 05_data/clean instead would include this script's own earlier output (not idempotent)."""
    base = os.path.join(root, "04_research"); latest = {}
    for d in os.listdir(base):
        m = re.match(r"(WP\d+[a-z]?)_.*?(?:_v(\d+))?$", d)
        if not m or d.startswith("_") or m.group(1) == "WP8": continue
        v = int(m.group(2) or 1)
        if v > latest.get(m.group(1), (0, ""))[0]: latest[m.group(1)] = (v, d)
    out = {}
    for wp in sorted(latest, key=lambda w: (int(re.sub(r"\D", "", w)), w)):
        f = os.path.join(base, latest[wp][1], f"{wp}_{layout}.csv")
        if os.path.exists(f):
            for r in rows(f): out[r[idcol]] = r
    return out

ref = pre_wp8("refineries", "refinery_id")
REF_F = ("refinery_id name owner operator country city process_route cu_refining_capacity_kt cu_cathode_output_kt output_year "
         "anode_slime_t te_in_slime_pct contained_te_t te_recovery_status te_product te_capacity_t te_output_t te_output_year "
         "se_recovery pm_circuit slimes_destination value_type source_ids confidence notes").split()
vcp = {p["entity_id"]: p for p in rows(os.path.join(ST, "perplexity_valule_chain", "Tellurium_value_chain_participants.csv"))}
def psrc(p): return source_for(p) or ""
# status changes: verified by hand (name match + evidence); user decisions for R0045 and R0051
UPGRADE = {  # refinery_id: (entity search text, new status, reason)
    "R0011": ("korea zinc", "refined_metal", "USGS 2024 Minerals Yearbook - Republic of Korea facilities table (A)"),
    "R0020": ("zhuzhou smelter", "partial", "recovery evidenced; form/extent not public"),
    "R0021": ("xiangguang", "refined_metal", "EIA lists refined tellurium product (B)"),
    "R0022": ("dongying fangyuan", "intermediate_only", "copper telluride product (A)"),
    "R0042": ("kutch", "intermediate_only", "copper telluride product page (B)"),
    "R0045": ("manyar", "intermediate_only", "copper telluride (B/D); user decision 2026-12-10 to use Perplexity over WP4a"),
    "R0051": ("ilo", "partial", "Te recovery evidenced (A), form/extent not public; user decision 2026-12-10"),
    "R0204": ("kazzinc", "partial", "Te recovery evidenced (A), form not public"),
    "R0003": ("amarillo", "intermediate_only", "semirefined tellurium (USGS MYB 2019, A); US output withheld"),
}
out_ref = []
for rid, (needle, status, why) in UPGRADE.items():
    base = dict(ref[rid])
    ps = [p for p in vcp.values() if needle in (p["entity_name"] + " " + p.get("site", "") + " " + p.get("local_name_or_aliases", "")).lower()]
    srcs = [psrc(p) for p in ps if psrc(p)]
    base.update(te_recovery_status=status, te_product=(ps[0]["te_form_handled"][:80] if ps else base.get("te_product", "")),
                source_ids=";".join(sorted(set(filter(None, base.get("source_ids", "").split(";") + srcs)))),
                notes=f"WP8 gap-fill: status {ref[rid]['te_recovery_status']} -> {status}: {why}. " + base.get("notes", ""))
    out_ref.append({k: base.get(k, "") for k in REF_F})
    review.append(dict(input_file="perplexity_valule_chain/participants", input_id=";".join(p["entity_id"] for p in ps),
                       decision="accept", reason=f"refinery status upgrade {rid}: {why}", target=rid))
NEW_REF = ["ENT-003", "ENT-005", "ENT-006", "ENT-014", "ENT-015", "ENT-018", "ENT-023", "ENT-024", "ENT-033", "ENT-038",
           "ENT-051", "ENT-054", "ENT-063", "ENT-068"]
def status_of(p):
    t = p["te_recovered"]; f = p["te_form_handled"].lower()
    if t == "no": return "none"
    if t != "yes": return "unknown"
    if re.search(r"telluride|crude|concentrate|mud|solution|cement", f): return "intermediate_only"
    if re.search(r"refined|metal|high-purity|ingot|tellurium$", f): return "refined_metal"
    return "partial"
for i, e in enumerate(NEW_REF, 301):
    p = vcp[e]
    out_ref.append({k: "" for k in REF_F} | dict(refinery_id=f"R0{i}", name=p["entity_name"][:120], owner=p.get("parent_company", ""),
                   operator="", country=p["country"], city=p.get("site", "")[:80],
                   process_route="sx_ew" if "SX-EW" in p["entity_name"] else "",
                   te_recovery_status=status_of(p), te_product=p["te_form_handled"][:80], value_type="reported",
                   source_ids=psrc(p), confidence=p["confidence"] if p["confidence"] in "ABCD" and p["confidence"] else "C",
                   notes=f"WP8 gap-fill ({e}); host: {p.get('feed_or_host_metal','')}; status {p['status']}. {p.get('notes','')}"[:400]))
    review.append(dict(input_file="perplexity_valule_chain/participants", input_id=e, decision="accept", reason="new recovery plant", target=f"R0{i}"))

MINE_F = ("asset_id name owner operator country location status deposit_type principal_commodities te_minerals te_grade_ppm "
          "resource_code resource_category resource_mt contained_te_t ore_capacity_mtpa te_fate te_production_t te_production_year "
          "mine_life_end recovery_upside value_type source_ids confidence notes").split()
PART_F = "company_id name hq_country roles assets te_activity est_te_volume_t listed_exchange status source_ids notes".split()
known = {"refinery": {(r["name"] + " " + r.get("owner", "") + " " + r.get("city", "")).lower() for r in ref.values()},
         "mine": {(r["name"] + " " + r.get("owner", "") + " " + r.get("location", "")).lower() for r in pre_wp8("mines", "asset_id").values()},
         "company": {r["name"].lower() for r in pre_wp8("participants", "company_id").values()}}
STOP = {"co", "ltd", "limited", "inc", "corp", "group", "the", "plc", "sa", "ag", "jsc", "mining", "metals", "copper",
        "smelter", "refinery", "nonferrous", "resources", "materials", "company", "co.,", "llc", "gmbh"}
def toks(s): return {t for t in re.findall(r"[a-z0-9]+", s.lower()) if t not in STOP and len(t) > 2}
def is_new(name, pools):
    nt = toks(name)
    if not nt: return False
    return not any(len(nt & toks(k)) / max(1, min(len(nt), len(toks(k)) or 1)) >= 0.5 for pool in pools for k in known[pool])
out_mines, out_parts = [], []
mi, ci = 301, 8501
MSTAT = {"operating": "operating", "planned": "development", "closed": "historical", "idled": "care_maintenance"}
ROLE = {"specialist_refiner": "te_refiner;hpt_producer", "trader_or_stockholder": "trader", "end_user": "consumer",
        "recycler": "recycler", "project": "miner", "recovery_refinery": "cu_refiner"}
for e, p in vcp.items():
    if e in NEW_REF or p["stage"] == "recovery_refinery": continue
    if p["stage"] == "source_mine":
        if not is_new(p["entity_name"], ("mine",)): continue
        out_mines.append({k: "" for k in MINE_F} | dict(asset_id=f"M0{mi}", name=p["entity_name"][:120], owner=p.get("parent_company", ""),
                         country=p["country"], location=p.get("site", "")[:80], status=MSTAT.get(p["status"], ""),
                         principal_commodities=p.get("feed_or_host_metal", "")[:80], te_fate="unknown",
                         value_type="reported", source_ids=psrc(p), confidence=p["confidence"] if p["confidence"] in ("A", "B", "C", "D") else "C",
                         notes=f"WP8 gap-fill ({e}); Te form: {p['te_form_handled']}; recovered: {p['te_recovered']}. {p.get('notes','')}"[:400]))
        review.append(dict(input_file="perplexity_valule_chain/participants", input_id=e, decision="accept", reason="new mine/deposit", target=f"M0{mi}"))
        mi += 1
    else:
        if not is_new(p["entity_name"], ("company", "refinery")):
            review.append(dict(input_file="perplexity_valule_chain/participants", input_id=e, decision="duplicate", reason="already in registers", target=""))
            continue
        out_parts.append({k: "" for k in PART_F} | dict(company_id=f"C{ci}", name=p["entity_name"][:120], hq_country=p["country"],
                         roles=ROLE.get(p["stage"], "other"), te_activity=(p["role"] + "; " + p["te_form_handled"])[:200],
                         status=p["status"], source_ids=psrc(p), notes=f"WP8 gap-fill ({e}); parent: {p.get('parent_company','')}. {p.get('notes','')}"[:400]))
        review.append(dict(input_file="perplexity_valule_chain/participants", input_id=e, decision="accept", reason=f"new participant ({p['stage']})", target=f"C{ci}"))
        ci += 1

REL_F = "relationship_id supplier buyer product agreement binding volume_t qualification evidence_date source_ids notes".split()
out_rel = []
names = {e: p["entity_name"] for e, p in vcp.items()}
for i, l in enumerate(rows(os.path.join(ST, "perplexity_valule_chain", "Tellurium_value_chain_links.csv")), 1):
    if l["link_type"] == "country_trade":
        if num(l["volume"]) is not None and (l.get("url") or "").startswith("http"):
            o = add_obs(dict(metric=f"trade {l['material']}"[:120], entity=f"{names.get(l['from_entity'], l['from_entity'])} -> {names.get(l['to_entity'], l['to_entity'])}",
                             country="", year=l.get("end_year") or l.get("start_year"), value=l["volume"], unit=l["unit"],
                             value_type="reported", confidence=l["confidence"], page_or_table="", quote_or_locator=l.get("quote_or_locator", ""),
                             notes=l.get("notes", ""), url=l["url"], source_title=l["source_title"], publisher=l["publisher"],
                             publication_date=l["publication_date"]), source_for(l), note=f"country trade flow ({l['basis']})")
            review.append(dict(input_file="perplexity_valule_chain/links", input_id=l["link_id"], decision="accept", reason="country trade flow -> observation", target=o))
        else:
            review.append(dict(input_file="perplexity_valule_chain/links", input_id=l["link_id"], decision="reject", reason="trade row without volume or URL", target=""))
        continue
    src = source_for(l) or ""
    out_rel.append(dict(relationship_id=f"RL85{i:02d}", supplier=names.get(l["from_entity"], l["from_entity"])[:120],
                        buyer=names.get(l["to_entity"], l["to_entity"])[:120], product=l["material"][:80], agreement=l["link_type"],
                        binding="unknown", volume_t=l["volume"] if num(l["volume"]) is not None and l["unit"].startswith("t") else "",
                        qualification="unknown", evidence_date=l.get("publication_date", ""), source_ids=src,
                        notes=f"{l['basis']}; {l['start_year']}-{l['end_year']}; unit {l['unit']}; {l.get('notes','')}"[:300]))
    review.append(dict(input_file="perplexity_valule_chain/links", input_id=l["link_id"], decision="accept", reason="company-level link", target=f"RL85{i:02d}"))

# ---------------- user-supplied extracts (read by Claude 2026-12-10) ----------------
new_src += [
    dict(source_id="S8796", title="Kamoa-Kakula MRMR Update Technical Report (31 March 2026), sections 13.2.14, 13.3, 19",
         publisher="Kamoa Copper SA / AMC Consultants (for Ivanhoe Mines)", publication_date="2026-03-31", url="",
         source_type="company_filing", default_grade="A", paywalled="no", access_date="2026-12-10",
         local_file="KK_TR_13.2.14.pdf; KK_TR_13.3.pdf; KK_TR_19.pdf", notes="Extracts supplied by user; public report URL not recorded"),
    dict(source_id="S8797", title="Kamoa-Kakula Integrated Development Plan 2023 (IDP23), sections 13.3.2, 17.4.2",
         publisher="Ivanhoe Mines", publication_date="2023-01", url="", source_type="company_filing", default_grade="A",
         paywalled="no", access_date="2026-12-10", local_file="KK_ID_13.3.2.pdf; KK_ID_17.4.2.pdf",
         notes="Extracts supplied by user; no Te, Se or Bi data in these sections"),
]
for el, lim in (("Te", "6"), ("Se", "0.8")):
    o = add_obs(dict(metric=f"{el} in copper concentrate", entity="Kakula PFS composite (high-grade, recleaner, combined concentrates)",
                     country="Democratic Republic of the Congo", year="", value="", value_high=lim, unit="ppm", value_type="reported",
                     confidence="A", page_or_table="Table 13.31, p.126-127", quote_or_locator=f"{el} <{lim} ppm in all three concentrates"),
                "S8796", stage="CON", note="below detection limit (value_high = detection limit); test-work composite, not production assays")
    review.append(dict(input_file="03_sources/raw/KK_TR_13.2.14.pdf", input_id=f"Table13.31-{el}", decision="accept",
                       reason="Kamoa-Kakula concentrate assay", target=o))

# Korea Zinc cross-checks found by Claude (2026-12-10)
new_src += [
    dict(source_id="S8798", title="Korea Zinc Onsan smelter site visit (Korean; annual product portfolio incl. tellurium 215 t)",
         publisher="Daum News (article by Kim Jae-min)", publication_date="2026-04-29", url="https://v.daum.net/v/pgjz3WV7jr",
         source_type="trade_press", default_grade="C", paywalled="no", access_date="2026-12-10",
         notes="Figures stated as an annual production portfolio; unclear whether output or capacity"),
    dict(source_id="S8799", title="South Korea: Boron, tellurium (HS 280450) bilateral trade profile", publisher="OEC (Observatory of Economic Complexity; BACI data)",
         publication_date="", url="https://oec.world/profile/bilateral-product/boron-tellurium/reporter/kor", source_type="gov_stats",
         default_grade="C", paywalled="no", access_date="2026-12-10", notes="Values only (no quantities); HS 280450 mixes boron and tellurium"),
]
for rr, src, note in (
    (dict(metric="refined Te annual production portfolio (output or capacity unclear)", entity="Korea Zinc Onsan", country="Republic of Korea",
          year="", value="215", unit="t Te", value_type="reported", confidence="C", page_or_table="", quote_or_locator="tellurium 215 t (annual basis)"),
     "S8798", "basis unclear: not used as output; period: 2026 article"),
    (dict(metric="exports of HS 280450 (boron and tellurium, mixed)", entity="Republic of Korea", country="Republic of Korea", year="2022",
          value="8.11", unit="US$ million", value_type="reported", confidence="C", page_or_table="", quote_or_locator="exported $8.11M in Boron, tellurium (2022)"),
     "S8799", "value only; at US$70.34/kg (S0001) at most ~115 t if all tellurium"),
):
    o = add_obs(rr, src, note=note)
    review.append(dict(input_file="Claude check 2026-12-10", input_id=src, decision="accept", reason="Korea cross-check", target=o))

# ---------------- write ----------------
def write(name, flds, data):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=flds, extrasaction="ignore"); w.writeheader(); w.writerows(data)
write("WP8_observations.csv", OBS_F, obs)
# keep sources written by WP8 step 2a (S8001-S8499) - this script owns S8501+ only
_prev = os.path.join(OUT, "WP8_sources.csv")
kept = [r for r in rows(_prev) if re.fullmatch(r"S8[0-4]\d\d", r["source_id"])] if os.path.exists(_prev) else []
write("WP8_sources.csv", SRC_F, kept + new_src)
write("WP8_refineries.csv", REF_F, out_ref)
write("WP8_mines.csv", MINE_F, out_mines)
write("WP8_participants.csv", PART_F, out_parts)
write("WP8_relationships.csv", REL_F, out_rel)
write("supporting_gapfill_review.csv", "input_file input_id decision reason target".split(), review)
by_url_rev = {v: k for k, v in by_url.items()}
def sid_for(pattern):
    for s in new_src:
        if re.search(pattern, s["title"], re.I): return s["source_id"]
    return ""
print(Counter(r["decision"] for r in review))
print(f"observations {len(obs)}, new sources {len(new_src)}, refinery rows {len(out_ref)}, mines {len(out_mines)}, participants {len(out_parts)}, relationships {len(out_rel)}")
open(os.path.join(OUT, "_ids.txt"), "w").write("\n".join(f"{s['source_id']}\t{s['title'][:90]}" for s in new_src))
