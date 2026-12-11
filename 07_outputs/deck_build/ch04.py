"""Chapter 4 – Demand outlook to 2035."""
from deck_lib import *
import flow
from data import *
from ch03 import APPS, COLS

SRC = "SFA (Oxford) tellurium model, 10 Dec 2026"
X, W = 3.24, 9.61
YF = [str(y) for y in range(2024, 2036)]


def build(d):
    divider(d, "Chapter 4", "Demand outlook to 2035",
            "Low, base and high demand cases, what drives them and how they compare with other forecasts",
            [("Demand by case, 2024–2035", "Demand outlook"), ("Change by end use", "Change by end use"),
             ("How much is evidence, how much assumption", "Evidence behind the forecast"),
             ("First Solar's plans and the forecast", "Capacity and the forecast"), ("Other forecasts", "Other forecasts"),
             ("Sensitivities", "Demand sensitivities"), ("Substitution", "Substitution"),
             ("Barriers and risks by use", "Barriers and risks"), ("Chapter summary", "Chapter 4 summary")])
    low = [demand_total(y, "low") for y in YF]
    base = [demand_total(y, "base") for y in YF]
    high = [demand_total(y, "high") for y in YF]

    # 4.1 outlook by case
    s = canvas(d, "Demand outlook", "Base demand peaks near 1,470 t in 2027, then eases; high reaches 2,700 t",
               ["In the base case, more CdTe output is cancelled out by less tellurium per GW, so demand stays near 1,350–1,470 t.",
                "The high case (two more First Solar US plants, Chinese BIPV) reaches about 2,200 t in 2030 and 2,700 t in 2035.",
                "The low case (US output erodes after the 45X credit ends) falls to about 760 t by 2035."],
               f"{SRC}, demand by end use, low, base and high cases.",
               note="2024–2025 estimated; forecast from 2026. Columns show the base case by end use; the small chart shows total demand in each case.",
               chart_title="World tellurium demand, base case by end use with low and high totals, t Te")
    ser = [(n, [demand_by_app(y).get(k) or None for y in YF]) for k, n in APPS]
    add_chart(s, "colstack", X, 1.6, 6.3, 4.7, YF, ser, colors=COLS, legend=True, gap=35)
    add_text(s, 9.75, 1.3, 3.1, 0.25, [[("Total demand by case", True), ("   t Te", False)]], size=9)
    add_chart(s, "line", 9.75, 1.55, 3.1, 3.0, YF, [("High", high), ("Base", base), ("Low", low)],
              colors=["7FB3E6", NAVY, "C9D3E0"], legend=True, line_styles=["dash", None, "dash"], axis_min=0, font_size=7)
    add_table(s, 9.75, 4.75, [0.85, 0.75, 0.75, 0.75], [["Case", "2027", "2030", "2035"],
                                                      ["Low", f"{low[3]:,.0f}", f"{low[6]:,.0f}", f"{low[-1]:,.0f}"],
                                                      ["Base", f"{base[3]:,.0f}", f"{base[6]:,.0f}", f"{base[-1]:,.0f}"],
                                                      ["High", f"{high[3]:,.0f}", f"{high[6]:,.0f}", f"{high[-1]:,.0f}"]],
              size=8.5, row_h=0.26, bold_rows=(2,))

    # 4.2 change by use
    a25, a35 = demand_by_app("2025"), demand_by_app("2035")
    s = canvas(d, "Change by end use", "Thermoelectrics add about 115 t by 2035; CdTe solar falls by about 110 t",
               ["CdTe tellurium falls from about 956 t to 844 t as intensity drops faster than module output rises.",
                "Thermoelectrics add about 116 t and detectors about 18 t; metallurgy is broadly flat.",
                "The base-case total is almost unchanged: about 1,320 t in 2025 and 1,350 t in 2035."],
               f"{SRC}, base case.", chart_title="Change in tellurium demand by end use, 2025 to 2035, base case, t Te")
    ch = [(n, (a35.get(k, 0) - a25.get(k, 0))) for k, n in APPS]
    add_chart(s, "bar", X, 1.6, 5.4, 4.7, [n for n, v in ch], [("Change", [round(v) for n, v in ch])], colors=[NAVY], labels=True,
              fmt="+#,##0;−#,##0;0", legend=False, gap=45)
    add_table(s, 8.95, 1.7, [1.75, 0.65, 0.65, 0.85], [["End use", "2025", "2035", "Share 2035"]] +
              [[n, f"{a25.get(k, 0):,.0f}", f"{a35.get(k, 0):,.0f}", f"{a35.get(k, 0) / sum(a35.values()):.0%}"] for k, n in APPS] +
              [["Total", f"{sum(a25.values()):,.0f}", f"{sum(a35.values()):,.0f}", "100%"]], size=8.5, row_h=0.3, bold_rows=(7,))

    # 4.3 evidence classes
    vt = defaultdict(float)
    for r in DEM:
        if r["scenario"] == sc(r["year"], "base") and r["year"] in YF:
            k = {"reported": "Reported", "estimate": "Estimate", "derived": "Derived from drivers", "assumption": "Assumption"}.get(r["value_type"], r["value_type"])
            vt[(k, r["year"])] += float(r["te_t"])
    keys = ["Reported", "Estimate", "Derived from drivers", "Assumption"]
    s = canvas(d, "Evidence behind the forecast", "Little of the demand forecast is reported; it rests on stated assumptions",
               ["Only one 2024 figure (thermoelectrics, 175 t) comes directly from a published source; the rest are estimates.",
                "Forecast years are built from drivers (GW × t/GW; growth rates), each an assumption we state.",
                "Readers should treat demand as a range: the low–high spread by 2035 is 760–2,700 t."],
               f"{SRC}, value type of each demand line (reported, estimate, derived, assumption) per the evidence standard.",
               note="Derived = calculated from stated drivers (for example CdTe GW × tellurium per GW). Years where CdTe is split by region "
                    "are tagged as assumptions because the regional split is assumed.",
               chart_title="Base-case demand by evidence type, t Te")
    add_chart(s, "colstack", X, 1.6, W, 4.7, YF, [(k, [vt.get((k, y)) or None for y in YF]) for k in keys],
              colors=[NAVY, "7FB3E6", "E0A100", "C9CED6"], legend=True, gap=40)

    # 4.4 First Solar capacity vs modelled GW
    s = canvas(d, "Capacity and the forecast", "Our CdTe output cases sit well below announced capacity and research targets",
               ["First Solar had about 23 GW of nameplate at end-2025 (13 GW US, 10 GW abroad) and made 16 GW.",
                "Our base case assumes about 21 GW of CdTe output in 2030 and 22 GW in 2035; the high case 32 and 42 GW.",
                "The 60–100 GW 'pathways' in the 2026 Joule paper are research scenarios for capacity, not forecasts."],
               "First Solar 10-K FY2025 (S2001, S0046); Sartor et al., Joule (2026) (S2014); SFA (Oxford) demand model assumptions.",
               note="Capacity and research targets are shown for comparison only and are not used as output. Our cases are output (GW made).",
               chart_title="CdTe module output in our cases against capacity and published pathways, GW")
    cats = ["2025 output (actual)", "2025 nameplate", "2030 low", "2030 base", "2030 high", "2030 Joule moderate", "2030 Joule upper", "2035 low", "2035 base", "2035 high"]
    vals = [16.1, 23.2, 16.6, 21.2, 31.6, 60, 100, 13.8, 22.2, 41.9]
    gf = add_chart(s, "col", X, 1.6, W, 4.7, cats, [("GW", vals)], colors=[NAVY], labels=True, fmt="0", legend=False, gap=40)
    ser = gf.chart.plots[0].series[0]
    for j in (1, 5, 6):
        pt = ser.points[j]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string("C9D3E0")
    for j in (2, 4, 7, 9):
        pt = ser.points[j]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string("7FB3E6")

    # 4.5 other forecasts
    s = canvas(d, "Other forecasts", "Few public forecasts exist; ours sits in the middle of them",
               ["A 2023 system-dynamics study puts peak demand at about 1,340 t around 2030, close to our base case.",
                "The IEA's 2021 high-CdTe scenario reaches 1,400 t only by 2040.",
                "Market-research reports give only value growth rates (5–7% a year) and are not usable as volumes."],
               "System-dynamics study, 2023 (S8857); IEA, Role of Critical Minerals in Clean Energy Transitions (2021) (S2523); "
               "Dataintelo, IndexBox, Pro Market Reports (S8858–S8860, grade D); SFA (Oxford) demand model.",
               note="Each forecast is on its own basis and year. Market-value forecasts are left out because they do not give tonnages.",
               chart_title="Tellurium demand forecasts, t Te")
    cats = ["Ours 2030 low", "Ours 2030 base", "Ours 2030 high", "System-dynamics study, 2030 peak", "Ours 2035 low", "Ours 2035 base",
            "Ours 2035 high", "IEA 2021, 2040 (high CdTe)"]
    vals = [low[6], base[6], high[6], 1343, low[-1], base[-1], high[-1], 1400]
    gf = add_chart(s, "bar", X, 1.6, W, 4.7, cats, [("t Te", [round(v) for v in vals])], colors=[NAVY], labels=True, legend=False, gap=40)
    ser = gf.chart.plots[0].series[0]
    for j in (3, 7):
        pt = ser.points[j]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string("E0A100")

    # 4.6 tornado
    S = R("04_research/WP8_integration/supporting_sensitivity.csv")
    S = [r for r in S if r["driver"]][:9] if "driver" in S[0] else []
    if not S:
        S = R("04_research/WP2_demand_v3/supporting_sensitivity.csv")[:9]
    names = [f"{r['driver']} ({r['input_low_to_high']})" for r in S]
    s = canvas(d, "Demand sensitivities", "CdTe output and First Solar's US build-out move 2035 demand the most",
               ["Total CdTe GW swings 2035 demand from about 1,040 t to 2,100 t, more than any other input.",
                "First Solar's US output after the 45X credit phases down (2030–2032) is the single biggest decision.",
                "Tellurium per GW moves demand by about ±220 t; thermoelectric growth by −100/+140 t."],
               "SFA (Oxford) demand model, one input varied at a time around the 2035 base case of 1,356 t.",
               note="Each bar changes one input from its low to its high value, holding the rest at base. Not additive.",
               chart_title="Change in 2035 tellurium demand when one input moves from low to high, t Te")
    add_chart(s, "barstack", X, 1.6, W, 4.7, names, [("Low input", [float(r["delta_low_t"]) for r in S]),
                                                    ("High input", [float(r["delta_high_t"]) for r in S])],
              colors=["7FB3E6", NAVY], labels=True, fmt="0", legend=True, gap=40, overlap=100)
    tor = s.shapes[-1].chart.plots[0].series
    point_labels(tor[0], [f"−{abs(float(r['delta_low_t'])):,.0f}" for r in S], size=8, color="212745")
    point_labels(tor[1], [f"+{float(r['delta_high_t']):,.0f}" for r in S], size=8, color="FFFFFF")

    # 4.7 substitution
    SB = R("04_research/WP8b_grade_profiles/supporting_substitutes.csv")
    s = canvas(d, "Substitution", "Perovskites are the main long-run risk to CdTe, mostly by cutting Te per watt",
               ["Crystalline silicon already dominates solar; CdTe survives on US policy and its own cost and energy profile.",
                "Perovskite-on-CdTe tandems (First Solar licensed Oxford PV patents in 2026) would cut tellurium per watt.",
                "In metallurgy, rubber and catalysts tellurium is already easy to replace, so those uses respond to price."],
               "USGS MCS 2026 substitutes (S0001); First Solar and Oxford PV (S8837); SFA (Oxford) assessment.",
               note="Likelihood by 2035 is SFA (Oxford)'s view (assumption), not a published estimate.")
    T = [["End use", "Incumbent", "Substitute", "What matters", "Likelihood by 2035"]]
    lab = {"cdte_pv": "CdTe solar", "thermoelectric": "Thermoelectric", "metallurgical": "Metallurgy", "rubber_chemical": "Rubber",
           "other": "Catalysts, lubricants", "semiconductor_ir": "Detectors"}
    for r in SB:
        up = lambda t: t[:1].upper() + t[1:]
        T.append([lab.get(r["application"], r["application"]), r["incumbent"], up(r["substitute"]), up(r["property_that_matters"]), up(r["switching_likelihood_2035"])])
    add_table(s, X, 1.4, [1.35, 1.6, 2.9, 1.75, 2.0], T, size=8.5, row_h=0.5, align_right_from=99)

    # 4.8 barriers heatmap
    s = canvas(d, "Barriers and risks", "Policy and intensity are the risks for solar; export controls for thermoelectrics",
               ["CdTe demand depends on US policy (45X, foreign-entity rules, tariffs) and on how fast tellurium per GW falls.",
                "Thermoelectric and detector makers depend on 5N–7N tellurium and bismuth that China now licenses.",
                "Mature uses face substitution if prices rise, but little else."],
               "SFA (Oxford) assessment from the demand, policy and industry-participant research.",
               note="Ratings are SFA (Oxford) judgements (assumption): High = could move the use's 2035 demand by more than 20%.")
    hdr = ["End use", "Substitution", "Policy", "Intensity / thrifting", "Export controls", "Price"]
    rows = [["CdTe solar", "Medium", "High", "High", "Medium", "Low"],
            ["Thermoelectric", "Low", "Low", "Medium", "High", "Medium"],
            ["Metallurgy", "High", "Low", "Low", "Low", "High"],
            ["Detectors and infrared", "Low", "Medium", "Low", "High", "Low"],
            ["Rubber and chemicals", "High", "Low", "Low", "Low", "High"]]
    gf = add_table(s, X, 1.5, [2.2, 1.45, 1.45, 1.6, 1.45, 1.45], [hdr] + rows, size=10, row_h=0.6, align_right_from=99,
                   center_cols=(1, 2, 3, 4, 5))
    col = {"High": "F4B6AE", "Medium": "FBE3A6", "Low": "D5E8D4"}
    for i, rw in enumerate(rows, 1):
        for j in range(1, 6):
            cell = gf.table.cell(i, j); cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor.from_string(col[rw[j]])
            tcPr = cell._tc.get_or_add_tcPr()
            fills = [e for e in tcPr if e.tag in (q(A, "solidFill"), q(A, "noFill"))]
            for f in fills:
                tcPr.remove(f); tcPr.append(f)

    # 4.9 summary
    s = canvas(d, "Chapter 4 summary", "Demand is likely flat in the base case, but the range to 2035 is wide",
               ["Base demand stays near 1,350–1,470 t because falling intensity offsets more CdTe output.",
                "First Solar's US decisions after 2029 decide whether demand stays flat or doubles.",
                "Thermoelectrics are the steady growth segment; mature uses are flat."],
               f"{SRC}; chapter 4 sources.", chart_title="Key figures")
    stat_cards(s, X, 1.6, W, 1.65, [(f"~{base[6]:,.0f} t", "Base demand, 2030"), (f"~{base[-1]:,.0f} t", "Base demand, 2035"),
                                    (f"{low[-1]:,.0f}–{high[-1]:,.0f} t", "Low to high range, 2035"), ("~300 t", "Thermoelectric demand, 2035 (base)")], big=19)
    add_text(s, X, 3.5, W, 0.25, [[("What to watch", True)]], size=10)
    add_text(s, X, 3.8, W, 2.4, ["First Solar capital spending announcements and the Malaysia run-or-shut decision (H1 2027).",
                                 "CuRe performance in India (Q1 2027) and published cell efficiencies, which drive tellurium per GW.",
                                 "China's monthly CdTe exports and the next USGS end-use split.",
                                 "AI optical-module shipments (800G and 1.6T), the main driver of thermoelectric demand."], size=10)
