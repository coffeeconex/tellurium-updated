"""Chapter 3 – Demand today."""
from deck_lib import *
import flow
from data import *

SRC = "SFA (Oxford) tellurium model, 10 Dec 2026"
X, W = 3.24, 9.61
APPS = [("cdte_pv", "CdTe solar"), ("thermoelectric", "Thermoelectric"), ("metallurgical", "Metallurgy"),
        ("semiconductor_ir", "Infrared and detectors"), ("rubber_chemical", "Rubber and chemicals"), ("other", "Other")]
COLS = [NAVY, "1565C0", "7FB3E6", "E0A100", "C9CED6", "6B7280"]


def build(d):
    divider(d, "Chapter 3", "Demand today",
            "How much tellurium is used, where, by whom and at what intensity",
            [("Demand at a glance", "Demand at a glance"), ("Demand by region", "Demand by region"),
             ("CdTe solar: First Solar", "CdTe solar"), ("Tellurium per gigawatt", "Tellurium per gigawatt"),
             ("Thermoelectrics", "Thermoelectrics"), ("Metallurgy, rubber and chemicals", "Mature uses"),
             ("Infrared detectors and memory", "Specialist uses"), ("Demand history", "Demand history"),
             ("Tellurium cost in a solar module", "Tellurium cost per kilowatt"), ("Chapter summary", "Chapter 3 summary")])
    a25 = demand_by_app("2025")

    # 3.1 at a glance
    s = canvas(d, "Demand at a glance", "Demand was about 1,320 t in 2025; CdTe solar panels took 73%",
               ["Identified demand was about 1,310 t in 2024 and 1,320 t in 2025.",
                "CdTe solar panels used about 956 t, almost all of it for one company, First Solar.",
                "USGS's 2025 split (solar 70%, thermoelectric 15%, metallurgy 10%, other 5%) agrees with ours."],
               f"{SRC}, 2025 estimate; Vital Materials via Argus free news (S0035, 1,308 t in 2024, grade C); USGS MCS 2026 (S0001); "
               "First Solar 2025 results (S8828, S8838).",
               note="Bottom-up estimate (confidence C–D): CdTe from module output × tellurium per GW; other uses from shares and trade "
                    "evidence. Phase-change memory (~4 t) is left out of the model total.",
               chart_title="Tellurium demand by end use, 2025, t Te")
    add_chart(s, "doughnut", X, 1.55, 4.8, 4.75, [n for k, n in APPS], [("2025", [round(a25[k]) for k, n in APPS])],
              colors=COLS, labels=True, legend=True, legend_pos=XL_LEGEND_POSITION.BOTTOM)
    stat_cards(s, 8.3, 1.55, 4.55, 2.6, [("~1,320 t", "Identified demand, 2025"), ("73%", "Share taken by CdTe solar panels"),
                                           ("16.1 GW", "First Solar CdTe module output, 2025"),
                                           ("88%", "Share of demand needing 5N purity or better")], cols=2, big=20)

    # 3.2 by region
    reg = [("North America", 608), ("China", 250), ("Other Asia", 201), ("India", 167), ("Japan", 38), ("Europe", 37),
           ("South Korea", 11), ("Russia and CIS", 8), ("Middle East", 1)]
    s = canvas(d, "Demand by region", "North America uses almost half of all tellurium, nearly all in solar panels",
               ["Demand sits where tellurium is first used: where CdTe is deposited or the device is made.",
                "First Solar's US plants made North America the largest user (about 610 t) in 2025.",
                "Use in Malaysia and Vietnam halved from 2024 as First Solar moved output to the US."],
               "SFA (Oxford) demand research, 2025 estimate, from First Solar plant output, Chinese use data (CNIA) and end-use shares.",
               note="Estimates (confidence D). Non-solar regional figures use fixed shares. Total 1,321 t, slightly above the model's 1,317 t "
                    "because phase-change memory is included here.",
               chart_title="Tellurium demand by region, 2025, t Te")
    add_chart(s, "bar", X, 1.6, W, 4.7, [r for r, v in reg], [("2025", [v for r, v in reg])], colors=[NAVY], labels=True, legend=False, gap=45)

    # 3.3 CdTe First Solar
    s = canvas(d, "CdTe solar", "CdTe solar is First Solar: about 16 GW made in 2025 in the US, India and Asia",
               ["First Solar made 16.1 GW in 2025: 10.0 GW in the US and 6.1 GW abroad.",
                "At about 58 t per GW, that output needed roughly 930–960 t of tellurium.",
                "Chinese CdTe makers produced only about 0.3–0.5 GW; the South Carolina plant only finishes modules."],
               "First Solar 10-K FY2025 and 2025 results (S2001, S0046, S8828, S8838); First Solar Q3 2026 release (S2502); USGS MCS 2026; "
               "Advanced Solar Power (S2519); CNIA via S2515.",
               note="Nameplate is capacity, not output. Tellurium is deposited where modules are made; the South Carolina site finishes "
                    "modules started in Vietnam and Malaysia, so it adds no tellurium use.")
    T = [["Plant", "Country", "Nameplate (GW)", "Output 2025 (GW)", "Status"],
         ["Ohio, Alabama, Louisiana", "United States", "~13 (14 at full ramp)", "10.0", "Operating; Louisiana ramps to H1 2027"],
         ["Chennai", "India", "3.2", "2.8", "Operating; CuRe conversion Q1 2027"],
         ["Ho Chi Minh City", "Vietnam", "~5.2", "3.3 (with Malaysia)", "Operating"],
         ["Kulim", "Malaysia", "1.8", "", "Low throughput; run-or-shut decision H1 2027"],
         ["Gaffney (finishing only)", "United States", "3.7", "", "No tellurium deposited"],
         ["Advanced Solar Power and others", "China", "~0.5 (operating)", "~0.3–0.5", "Ramping; BIPV projects announced"],
         ["World", "", "~20", "~16.5", ""]]
    add_table(s, X, 1.4, [2.3, 1.2, 1.7, 1.55, 2.85], T, size=9, row_h=0.36, align_right_from=99, bold_rows=(7,), shade_rows=(7,))
    add_text(s, X, 4.5, W, 0.25, [[("First Solar module output, GW", True)]], size=9)
    add_chart(s, "colstack", X, 4.7, W, 1.65, ["2022", "2023", "2024", "2025"],
              [("United States", [None, 4.4, None, 10.0]), ("International", [None, 7.7, None, 6.1]), ("Total (split not shown)", [9.1, None, 15.5, None])],
              colors=[NAVY, "7FB3E6", "C9D3E0"], labels=True, fmt="0.0", legend=True, legend_pos=XL_LEGEND_POSITION.RIGHT, gap=60, font_size=8, axis_fmt="0")

    # 3.4 intensity
    s = canvas(d, "Tellurium per gigawatt", "Tellurium per gigawatt is falling as absorbers thin: 58 → 47 → 38 t/GW",
               ["Gross use fell from about 90–130 t/GW around 2000 to about 60–69 t/GW in 2024.",
                "Only about 49 t/GW ends up in the module; the rest is overspray that First Solar recovers and sends for refining.",
                "We assume 58 t/GW in 2025, 47 in 2030 and 38 in 2035, as efficiency rises and layers thin."],
               "NREL (1999) via S2529; Sartor et al., Joule (2026) (S2014); Vital via S2515 and Argus (S0035), derived; SFA (Oxford) demand model.",
               note="Gross tellurium consumed per GW of modules made, before credit for recycled scrap (net would be 10–25% lower). "
                    "Forecast ranges: 2030 40–54 t/GW; 2035 28–48 t/GW.",
               chart_title="CdTe tellurium intensity, published values and forecast, t Te per GW")
    cats = ["NREL, ~1999", "2008", "2010", "2024 (Argus-derived)", "2024 (Vital-derived)", "Deposited only (Joule)", "2025 (model)", "2030 (model)", "2035 (model)"]
    gf = add_chart(s, "col", X, 1.6, W, 4.7, cats, [("t/GW", [110, 100, 91, 69, 61.5, 49, 58, 47, 38])], colors=["C9D3E0"], labels=True,
                   fmt="0", legend=False, gap=45)
    ser = gf.chart.plots[0].series[0]
    for j in (6, 7, 8):
        pt = ser.points[j]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string(NAVY)
    pt = ser.points[5]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string("7FB3E6")
    point_labels(ser, ["90–130", "100", "91", "69", "60–63", "49", "58", "47", "38"], size=9)

    # 3.5 thermoelectrics
    te = {sc_: [sum(float(r["te_t"]) for r in DEM if r["application"] == "thermoelectric" and r["year"] == str(y) and r["scenario"] == sc(str(y), sc_))
                for y in range(2024, 2036)] for sc_ in ("low", "base", "high")}
    yy = [str(y) for y in range(2024, 2036)]
    s = canvas(d, "Thermoelectrics", "Thermoelectrics are the second use and the only one growing structurally",
               ["Bismuth telluride coolers used about 185 t of tellurium in 2025, about 14% of demand.",
                "Growth comes from lasers in AI data-centre optical modules (800G and 1.6T), plus vehicles and medical devices.",
                "We assume 5% a year (1–9%), giving about 300 t by 2035 in the base case."],
               "SFA (Oxford) demand model; Vital via S2515 (175 t in 2024, grade D); Chinese trade sources (S2526, S2527, grade D); USGS MCS 2026.",
               note="Application split from one Chinese industry blog (grade D), shown for orientation only. Thermoelectric grades: 5N–7N.",
               chart_title="Thermoelectric tellurium demand, t Te")
    add_chart(s, "line", X, 1.6, 6.0, 4.7, yy, [("High", te["high"]), ("Base", te["base"]), ("Low", te["low"])],
              colors=["7FB3E6", NAVY, "C9D3E0"], legend=True, line_styles=["dash", None, "dash"], axis_min=0)
    add_text(s, 9.45, 1.3, 3.4, 0.25, [[("Bismuth telluride uses (indicative)", True)]], size=9)
    add_chart(s, "bar", 9.45, 1.6, 3.4, 4.7, ["Optical communications", "Infrared", "Industrial", "Waste heat", "Consumer"],
              [("%", [42, 27, 15, 9, 7])], colors=["1565C0"], labels=True, fmt='0"%"', legend=False, gap=40)

    # 3.6 mature uses
    s = canvas(d, "Mature uses", "Metallurgy, rubber and chemicals are mature, 2N–4N and easily substituted",
               ["Free-machining steel, tellurium copper and cast iron use about 130 t a year.",
                "Rubber vulcanisation and chemicals use about 15 t; glass, pigments and other uses about 12 t.",
                "All can switch to bismuth, selenium, sulphur or lead if tellurium becomes expensive."],
               "SFA (Oxford) demand research; USGS MCS 2026 substitutes (S0001).",
               note="Tonnages are allocations (confidence D): USGS gives only shares. Growth rates are low / base / high per year.")
    T = [["Use", "2025 t", "Grade", "Growth L / B / H", "Substitutes", "Risk"],
         ["Metallurgy: free-machining steel, Te-copper (C14500), cast-iron chill, lead alloys", "130", "2N–3N, TeO₂", "−1 / 0.5 / 2%", "Bi, Ca, Pb, P, Se, S", "High"],
         ["Rubber vulcanisation and chemical catalysts", "15", "2N–3N, TeO₂", "−2 / 0 / 1%", "Se, S", "High"],
         ["Glass and ceramic pigments, blasting caps, photodetectors", "12", "2N–3N", "−1 / 0 / 2%", "Various", "Medium"]]
    add_table(s, X, 1.5, [3.4, 0.7, 1.2, 1.3, 1.9, 0.8], T, size=9.5, row_h=0.55, align_right_from=99, center_cols=(1, 5))
    stat_cards(s, X, 4.0, W, 1.4, [("~157 t", "All 2N–4N uses together, 2025"), ("~12%", "Share of demand"),
                                    ("Flat", "Base-case outlook to 2035 (137 t metallurgy in 2035)")], big=20)

    # 3.7 specialist uses
    s = canvas(d, "Specialist uses", "Infrared detectors and memory use little tellurium but need the highest purity",
               ["CdTe and CZT detectors for photon-counting CT, SPECT and security, and HgCdTe infrared sensors, use about 19 t.",
                "They need 6N–7N tellurium, made by only a handful of producers; China controls CZT and HgCdTe exports.",
                "Phase-change memory uses about 4 t; new uses (tellurium batteries, tellurene) are still in the laboratory."],
               "SFA (Oxford) demand research; RWTH Aachen review; Siemens Healthineers (Forchheim fab, Sept 2026); Canon (Redlen); "
               "MOFCOM Announcement No. 10 of 2025.",
               note="Tonnages are allocations (confidence D); no company publishes tellurium use for detectors.")
    stat_cards(s, X, 1.4, W, 1.4, [("~19 t", "Infrared, X-ray and gamma detectors, 2025"), ("6N–7N", "Purity required"),
                                    ("~37 t", "Base case 2035 (7% a year)"), ("~4 t", "Phase-change memory, 2025")], big=20)
    T = [["Use", "Material", "Who", "Growth L / B / H", "Note"],
         ["Photon-counting CT, SPECT", "CdTe, CZT", "Siemens (Forchheim), Canon (Redlen)", "3 / 7 / 12%", "Silicon photon counting is a partial alternative"],
         ["Infrared sensors", "HgCdTe", "Defence and space suppliers", "in the above", "Export-controlled in China"],
         ["Phase-change memory", "GeSbTe", "Memory makers", "0 / 3 / 8%", "Optane exited 2022; not in model total"],
         ["Emerging", "Te batteries, tellurene", "Research (e.g. UBC with Fenix)", "0 → 5–30 t by 2035", "Speculative"]]
    add_table(s, X, 3.1, [2.1, 1.5, 2.4, 1.4, 2.2], T, size=9, row_h=0.45, align_right_from=99)

    # 3.8 demand history
    H = R("04_research/WP8_integration/supporting_demand_history.csv")
    hy = [str(y) for y in range(2013, 2024)]
    hv = defaultdict(float)
    for r in H:
        v = float(r["te_t"]) if r["te_t"] else (float(r["te_t_low"]) + float(r["te_t_high"])) / 2
        hv[(r["application"], r["year"])] += v
    ally = hy + ["2024", "2025"]
    ser = []
    for k, n in APPS:
        vals = [hv.get((k, y)) or None for y in hy] + [demand_by_app(y).get(k) or None for y in ("2024", "2025")]
        ser.append((n, vals))
    s = canvas(d, "Demand history", "No public demand series exists; a reconstruction shows use rising since 2018",
               ["No agency publishes tellurium demand. Before 2024 we can only multiply refined output by USGS end-use shares.",
                "That reconstruction shows use rising from about 370–420 t in 2013–16 to about 940 t in 2023.",
                "It understates solar: First Solar's output implies about 550 t (2022) and 730 t (2023) for CdTe alone."],
               "Reconstruction: identified refined output × USGS end-use shares (USGS MCS 2014–2024), confidence D; 2024–2025: SFA (Oxford) "
               "demand model; First Solar output (S0096) × 60 t/GW (derived).",
               note="Apparent use, not measured demand: it ignores stock changes and recycling, and USGS shares were not updated every year. "
                    "Right: CdTe tellurium implied by First Solar's reported GW at 60 t/GW (derived).",
               chart_title="Tellurium demand by end use, 2013–2025, t Te (2013–2023 reconstructed)")
    gf = add_chart(s, "colstack", X, 1.6, 6.9, 4.7, ally, ser, colors=COLS, legend=True, gap=40)
    add_text(s, 10.3, 1.6, 2.55, 0.5, [[("Check: CdTe tellurium implied by First Solar output", True)]], size=9)
    add_table(s, 10.3, 2.15, [0.65, 0.9, 1.0], [["Year", "First Solar GW", "Te at 60 t/GW"],
                                               ["2022", "9.1", "~550 t"], ["2023", "12.1", "~730 t"],
                                               ["2024", "15.5", "~930 t"], ["2025", "16.1", "~970 t"]], size=8.5, row_h=0.3)
    add_text(s, 10.3, 3.8, 2.55, 2.0, ["The reconstruction gives CdTe only 350–380 t in 2022–23, so it understates solar use; "
                                       "USGS's end-use shares were set when solar took about 40% of tellurium."], size=8.5)

    # 3.9 cost per kW
    prices = [50, 75, 100, 150, 250]
    s = canvas(d, "Tellurium cost per kilowatt", "Tellurium costs about US$3–6 per kW of CdTe module at recent prices",
               ["At 58 t/GW, each kilowatt of module needs about 58 g of tellurium.",
                "At US$75–100/kg that is about US$4–6 per kW; by 2035, at 38 t/GW, it falls to about US$3–4.",
                "Even at US$250/kg, about twice the 2025 averages outside China, tellurium costs about US$15 per kW."],
               "SFA (Oxford) calculation: intensity (t/GW = g/kW) × price; intensities from the demand model; prices from the price chapter.",
               note="Illustrative arithmetic on gross tellurium use. Tellurium bought as CdTe compound carries a conversion premium not shown here.",
               chart_title="Tellurium cost per kW of CdTe module by price and intensity, US$/kW")
    add_chart(s, "col", X, 1.6, W, 4.7, [f"US${p}/kg" for p in prices],
              [("58 t/GW (2025)", [round(58 * p / 1000, 1) for p in prices]), ("47 t/GW (2030)", [round(47 * p / 1000, 1) for p in prices]),
               ("38 t/GW (2035)", [round(38 * p / 1000, 1) for p in prices])],
              colors=[NAVY, "1565C0", "7FB3E6"], labels=True, fmt="0.0", legend=True, gap=60)

    # 3.10 summary
    s = canvas(d, "Chapter 3 summary", "Demand is about 1,320 t and rests on one company and one technology",
               ["First Solar's choices on where and how much CdTe to make drive three-quarters of tellurium demand.",
                "Intensity per GW is falling, which offsets growth in module output.",
                "Thermoelectrics are the only use with structural growth; mature uses are flat and substitutable."],
               f"{SRC}; chapter 3 sources.", chart_title="Key figures, 2025")
    stat_cards(s, X, 1.6, W, 1.65, [("~1,320 t", "Identified demand"), ("~956 t", "CdTe solar, mostly First Solar"),
                                    ("58 t/GW", "Gross tellurium per GW of CdTe modules"), ("~185 t", "Thermoelectrics, growing ~5% a year")], big=20)
    add_text(s, X, 3.5, W, 0.25, [[("Biggest unknowns", True)]], size=10)
    add_text(s, X, 3.8, W, 2.4, ["Actual tellurium use per GW, net of recycled overspray, which First Solar does not publish.",
                                 "Thermoelectric tonnage, which rests on one producer's estimate and Chinese trade blogs.",
                                 "Tonnages for metallurgy, detectors and memory: USGS gives only shares.",
                                 "Stock changes, including stock-building ahead of China's 2025 export licensing."], size=10)
