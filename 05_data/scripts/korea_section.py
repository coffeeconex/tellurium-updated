"""Korea Zinc report section: evidence table and balance sensitivity (SC-09 item 4).

usage: python 05_data/scripts/korea_section.py <Tellurium_2035 root>
Run after merge_load.py. Writes to 04_research/WP8_integration/:
  supporting_korea_evidence.csv     every public statement on Korean Te output, with basis and grade
  supporting_korea_sensitivity.csv  balance with the Korea line at 0/100/150/176/200/215 t, per year and scenario
The sensitivity replaces only the Korea line's value; all other rows are the staged model (05_data/clean/balance.csv).
"""
import csv, os, sys

root = sys.argv[1]
OUT = os.path.join(root, "04_research", "WP8_integration")

EVIDENCE = [  # evidence_id, source_id, publisher, date, statement (paraphrased), low, high, unit, basis, refers_to, grade, model_use
    ("K01", "S8559", "Korea Zinc (PR Newswire release)", "2025-02-06", "Onsan smelter produces 100-200 t of tellurium a year", 100, 200, "t/yr Te", "output (company statement, typical year)", "recent years", "B", "sets low 100 / base 150 / high 200"),
    ("K02", "S8560", "Korea Zinc website (Korean release)", "2025-02-11", "Company has produced 100-200 t of tellurium a year", 100, 200, "t/yr Te", "output (company statement)", "recent years", "B", "confirms K01"),
    ("K03", "S8557", "The Commodities News", "2025-02", "Korea Zinc produced 176 t of tellurium in 2023", 176, 176, "t Te", "output (press; source of figure not stated)", "2023", "C", "alternative to 150 t for 2023 actual"),
    ("K04", "S8558", "Hankyung (Korea Economic Daily)", "2024-10-16", "Korea Zinc produces 176 t of tellurium a year", 176, 176, "t/yr Te", "output (press; year not stated; may repeat K03)", "not stated", "C", "alternative"),
    ("K05", "S8561", "Chosun Biz", "2025-02-07", "Korea Zinc produces 120-170 t of tellurium a year", 120, 170, "t/yr Te", "output (press)", "not stated", "C", "within K01 range"),
    ("K06", "S8556", "Chosun Biz", "2025-03-13", "Korea Zinc produces 200 t of tellurium a year", 200, 200, "t/yr Te", "unclear (equals USGS capacity)", "not stated", "C", "treated as capacity"),
    ("K07", "S8798", "Daum News (site visit)", "2026-04-29", "Onsan annual product portfolio includes 215 t of tellurium", 215, 215, "t/yr Te", "unclear (output or capacity)", "2025-26", "C", "upper check only"),
    ("K08", "S8554", "USGS Minerals Yearbook 2024 - Republic of Korea", "2024 data", "Onsan refinery tellurium capacity 200 t/yr (facilities table; per gap-fill extract, not re-read by Claude)", 200, 200, "t/yr Te", "capacity", "2024", "A", "high case"),
    ("K09", "S8524", "SCRREEN3 factsheet (EU, temporary version)", "undated (cites 2025 sources)", "South Korea 27% of 806 t processed Te (~218 t); its 621 t 2019-23 total omits Korea", 185, 218, "t Te", "share of world processed output", "not stated", "C", "independent check that Korea sits outside USGS-based totals"),
    ("K10", "S8799", "OEC (BACI trade data)", "2022 data", "Korea exported $8.11M of HS 280450 (boron and tellurium mixed) in 2022; imports about $2M", None, 115, "t Te (max, at $70.34/kg)", "trade value", "2022", "C", "suggests lower half of range in 2022; Korea a net exporter"),
    ("K11", "S0001", "USGS Mineral Commodity Summaries 2026", "2026-01", "World refinery production table lists 'Other countries' as NA; Korea not listed", None, None, "", "coverage of world total", "2024-2025", "A", "Korea line is additional to the USGS world total"),
    ("K12", "S8554;S8555", "USGS MYB 2024; Meritz Securities", "2024-2025", "LS MnM (Onsan copper refinery) tellurium capacity 50 t/yr; no output published", None, 50, "t/yr Te", "capacity", "2024-2025", "A/C", "not in supply (R0010 blank); possible feed to Korea Zinc unknown"),
]
EF = "evidence_id source_id publisher date statement value_low value_high unit basis refers_to grade model_use".split()
with open(os.path.join(OUT, "supporting_korea_evidence.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(EF)
    for e in EVIDENCE: w.writerow(["" if v is None else v for v in e])

bal = {(r["year"], r["scenario"]): r for r in csv.DictReader(open(os.path.join(root, "05_data", "clean", "balance.csv")))}
korea = {}
for r in csv.DictReader(open(os.path.join(OUT, "WP8_supply.csv"))):
    if r["flow_id"] == "F8-KOREA_ZINC" and r["count_in_balance"] == "yes" and r["output_t"]:
        korea[(r["year"], r["scenario"])] = float(r["output_t"])
LEVELS = [(0, "left out (USGS-only view)"), (100, "company range low"), (150, "company range midpoint (model base)"),
          (176, "press figure (2023)"), (200, "company range high = USGS capacity"), (215, "2026 site-visit figure")]
SF = "year scenario korea_t korea_label demand_t supply_t balance_t model_korea_t balance_status".split()
out = []
for (y, s), r in sorted(bal.items()):
    if s.startswith("stress") or not r["supply_t"] or not r["demand_t"] or int(y) < 2023:
        continue
    k0 = korea.get((y, s), 0.0); sup, dem = float(r["supply_t"]), float(r["demand_t"])
    for k, label in LEVELS:
        out.append(dict(year=y, scenario=s, korea_t=k, korea_label=label, demand_t=round(dem, 1), supply_t=round(sup - k0 + k, 1),
                        balance_t=round(sup - k0 + k - dem, 1), model_korea_t=k0, balance_status=r["balance_status"]))
with open(os.path.join(OUT, "supporting_korea_sensitivity.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=SF); w.writeheader(); w.writerows(out)
print(f"evidence {len(EVIDENCE)} rows; sensitivity {len(out)} rows")
for r in out:
    if (r["year"], r["scenario"]) in (("2025", "actual"), ("2030", "base"), ("2035", "base")):
        print(r["year"], r["scenario"], r["korea_t"], r["balance_t"])
