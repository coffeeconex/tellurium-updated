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
    ("K01", "S8559", "Korea Zinc (PR Newswire release)", "2025-02-06", "Onsan smelter produces 100-200 t of tellurium a year", 100, 200, "t/yr Te", "output (company statement, typical year)", "recent years", "B", "superseded by company-reported annual figures K13-K15 (was the basis of the earlier 100/150/200 t range)"),
    ("K02", "S8560", "Korea Zinc website (Korean release)", "2025-02-11", "Company has produced 100-200 t of tellurium a year", 100, 200, "t/yr Te", "output (company statement)", "recent years", "B", "confirms K01"),
    ("K03", "S8557", "The Commodities News", "2025-02", "Korea Zinc produced 176 t of tellurium in 2023", 176, 176, "t Te", "output (press)", "2023", "B", "confirmed by company profile (K14); 2023 actual"),
    ("K04", "S8558", "Hankyung (Korea Economic Daily)", "2024-10-16", "Korea Zinc produces 176 t of tellurium a year", 176, 176, "t/yr Te", "output (press; year not stated; may repeat K03)", "not stated", "C", "alternative"),
    ("K05", "S8561", "Chosun Biz", "2025-02-07", "Korea Zinc produces 120-170 t of tellurium a year", 120, 170, "t/yr Te", "output (press)", "not stated", "C", "within K01 range"),
    ("K06", "S8556", "Chosun Biz", "2025-03-13", "Korea Zinc produces 200 t of tellurium a year", 200, 200, "t/yr Te", "unclear (equals USGS capacity)", "not stated", "C", "treated as capacity"),
    ("K07", "S8798", "Daum News (site visit)", "2026-04-29", "Onsan annual product portfolio includes 215 t of tellurium", 215, 215, "t/yr Te", "output (matches K15)", "2024", "C", "consistent with 2024 company figure"),
    ("K08", "S8554", "USGS Minerals Yearbook 2024 - Republic of Korea", "2024 data", "Onsan refinery tellurium capacity 200 t/yr (facilities table; per gap-fill extract, not re-read by Claude)", 200, 200, "t/yr Te", "capacity", "2024", "A", "below 2024 output (K15); capacity figure probably dated"),
    ("K09", "S8524", "SCRREEN3 factsheet (EU, temporary version)", "undated (cites 2025 sources)", "South Korea 27% of 806 t processed Te (~218 t); its 621 t 2019-23 total omits Korea", 185, 218, "t Te", "share of world processed output", "not stated", "C", "independent check that Korea sits outside USGS-based totals"),
    ("K10", "S8799", "OEC (BACI trade data)", "2022 data", "Korea exported $8.11M of HS 280450 (boron and tellurium mixed) in 2022; imports about $2M", None, 115, "t Te (max, at $70.34/kg)", "trade value", "2022", "C", "suggests lower half of range in 2022; Korea a net exporter"),
    ("K11", "S0001", "USGS Mineral Commodity Summaries 2026", "2026-01", "World refinery production table lists 'Other countries' as NA; Korea not listed", None, None, "", "coverage of world total", "2024-2025", "A", "Korea line is additional to the USGS world total"),
    ("K12", "S8554;S8555", "USGS MYB 2024; Meritz Securities", "2024-2025", "LS MnM (Onsan copper refinery) tellurium capacity 50 t/yr; no output published", None, 50, "t/yr Te", "capacity", "2024-2025", "A/C", "not in supply (R0010 blank); possible feed to Korea Zinc unknown"),
    ("K13", "S8001", "Korea Zinc 2022 Sustainability Report", "2023-06", "2022 production performance table: tellurium 133 t (production volume in 2022)", 133, 133, "t Te", "output (company report)", "2022", "B", "2022 actual (D24)"),
    ("K14", "S8003", "Korea Zinc Company Profile 2024 (Korean)", "2024-09", "Tellurium 176 t, 2023 basis", 176, 176, "t Te", "output (company profile)", "2023", "B", "2023 actual (D25)"),
    ("K15", "S8002;S8004", "Korea Zinc 2025 Company Profile; CEO letter 16 Aug 2025", "2025-07", "Rare metals table 'Production Volume as of 2024': tellurium 215 t", 215, 215, "t Te", "output (company profile)", "2024", "B", "2024 actual (D26); carried to 2025 actual and base/high forecast; low = 2022-24 average 175 t"),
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
LEVELS = [(0, "left out (USGS-only view)"), (133, "2022 company-reported"), (150, "earlier base (company range midpoint)"),
          (175, "model low (2022-24 average)"), (200, "USGS capacity"), (215, "model base/high (2024 company-reported)")]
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
