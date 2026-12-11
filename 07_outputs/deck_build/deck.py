"""Build the tellurium report deck in the SFA template. Sections are added as they are written."""
import sys
from deck_lib import *
import flow
from data import *

SRC = "SFA (Oxford) tellurium model, 10 Dec 2026"
YT = [str(y) for y in range(2020, 2036)]
COV = "Identified market, partial coverage (see Coverage table)."

CHAPTERS = [  # (kicker, divider title) in report order; used by the contents page
    ("Overview", "Executive summary"),
    ("Data tables", "Supply and demand data"),
    ("Chapter 1", "Tellurium: a small, opaque by-product market"),
    ("Chapter 2", "Supply today and its history"),
    ("Chapter 3", "Demand today"),
    ("Chapter 4", "Demand outlook to 2035"),
    ("Chapter 5", "Recycling"),
    ("Chapter 6", "Supply outlook and pipeline"),
    ("Chapter 7", "Supply–demand balance and sensitivities"),
    ("Chapter 8", "Grade and purity"),
    ("Chapter 9", "Prices"),
    ("Chapter 10", "Policy and trade"),
    ("Chapter 11", "Industry participants"),
    ("Chapter 12", "Commercial opportunities and conclusions"),
    ("Appendix", "Appendix"),
]


def bal(y, s, k="balance_t"):
    r = BAL.get((y, sc(y, s)))
    return float(r[k]) if r and r[k] not in ("", None) else None


# ======================= FRONT =======================
def front(d):
    d.clone(1, "front", "Cover")
    d.clone(2, "front", "Disclaimer")
    s = d.clone(3, "front", "Scope of work")
    set_paras(shape(s, "Text Placeholder 4"), ["Whether the tellurium outlook to 2035 justifies further investment work"])
    H = lambda t: [(t, True)]
    B = lambda t: [(t, False)]
    set_paras(shape(s, "Text Placeholder 3"), tmpl_idx=[0, 1] * 4, paras=[
        H("Project background"),
        B("Tellurium is a rare by-product metal, recovered mostly from the anode slimes of copper refineries. Most of it goes into "
          "cadmium telluride (CdTe) thin-film solar panels; the rest into thermoelectric devices, steel and copper alloys, infrared "
          "detectors and rubber chemicals. There is no exchange price and few producers publish output."),
        H("The question"),
        B("SFA (Oxford) was asked whether the outlook for tellurium supply, demand and prices to 2035 justifies further technical, "
          "commercial and investment work on mining, recovery, processing and refining, and if so on which opportunities."),
        H("What the study covers"),
        B("Demand by end use, region and grade, 2024–2035, with low, base and high cases; supply by country, producer, source and risk "
          "class, including recycling; the supply–demand balance and stress cases; grade and purity; prices; policy and trade; industry "
          "participants and company profiles; and a ranking of commercial opportunities with the conditions for proceeding."),
        H("How it was done"),
        B("Public sources only: government statistics (USGS, BGS, EU), company reports and filings, technical studies, trade data and "
          "free trade-press reports. No proprietary or paywalled data was used. Every figure carries a source, a value type and a "
          "confidence grade (A–D). Totals are the identified market: they leave out producers that publish nothing, and say so."),
    ])
    div = divider(d, "Contents", "Tellurium to 2035", "High-Level Market Document, December 2026",
                  [(t if k in ("Overview", "Data tables", "Appendix") else f"{k.split()[1]}. {t}", t) for k, t in CHAPTERS], heading="Sections", target_kind="divider")
    d.index[-1] = ("front", "Contents")


# ======================= DATA TABLES =======================
def tables(d):
    divider(d, "Data tables", "Supply and demand data",
            "Base-case tellurium supply and demand, 2020–2035, from the SFA (Oxford) tellurium model",
            [("Supply by country", "Supply by country"), ("Supply by source type", "Supply by source type"),
             ("Supply by named producer", "Supply by named producer"), ("Supply by risk class", "Supply by risk class"),
             ("Demand by end use and region", "Demand by end use and region"), ("Demand by grade", "Demand by grade"),
             ("Balance by scenario", "Balance by scenario"), ("Coverage", "Coverage of the totals")], heading="In this section")
    base = lambda y: sc(y, "base")
    tot = {y: total_supply(y) for y in YT}
    dem = {y: demand_total(y) for y in YT}

    # ---- T2 supply by country ----
    c = defaultdict(float)
    for r in SUP:
        if r["year"] in YT and r["scenario"] == base(r["year"]):
            c[(r["country"] or r["region"], r["year"])] += float(r["output_t"])
    row = lambda k: [c.get((k, y)) for y in YT]
    other = [(c.get(("Rest of world", y), 0) + sum(c.get((k, y), 0) for k in ("Japan", "Russian Federation", "Canada", "Uzbekistan", "South Africa", "Bulgaria"))) for y in YT]
    sh = lambda v: f"{v / tot['2035']:.0%}" if v else ""
    rows = [("group", "Refined in China", row("China"), sh(c[("China", "2035")])),
            ("group", "Republic of Korea (Korea Zinc)", row("Republic of Korea"), sh(215)),
            ("group", "Other countries", other, sh(other[-1])),
            ("item", "Japan", row("Japan"), ""), ("item", "Russia", row("Russian Federation"), ""),
            ("item", "Canada", row("Canada"), ""), ("item", "Uzbekistan", row("Uzbekistan"), ""),
            ("item", "Bulgaria and South Africa", [(c.get(("Bulgaria", y), 0) + c.get(("South Africa", y), 0)) for y in YT], ""),
            ("item", "Unattributed / not split", row("Rest of world"), ""),
            ("group", "Sweden (Kankberg mine)", row("Sweden"), sh(c[("Sweden", "2035")])),
            ("group", "Indonesia (new circuit)", row("Indonesia"), sh(c[("Indonesia", "2035")])),
            ("group", "Recycling (not by country)", row("World"), sh(c[("World", "2035")])),
            ("total", "World supply, identified", [tot[y] for y in YT], "100%"),
            ("sub", "of which in the USGS world total", [tot[y] - c.get(("Republic of Korea", y), 0) - c.get(("World", y), 0) for y in YT], ""),
            ("italic", "Supply, low case", [total_supply(y, "low") if int(y) > 2025 else None for y in YT], ""),
            ("italic", "Supply, high case", [total_supply(y, "high") if int(y) > 2025 else None for y in YT], "")]
    data_table(d, "Supply by country",
               "China refines about 56% of identified supply; Korea adds 215 t outside USGS",
               ["China refined about 800 t in 2025, about 80% of the USGS world total of 1,028 t.",
                "Korea Zinc reports 215 t, which USGS cannot estimate; with recycling, identified supply was about 1,420 t.",
                "In the base case China rises to about 1,010 t by 2035; the forecast does not split other refiners by country."],
               f"{SRC}, base case; USGS Mineral Commodity Summaries 2021–2026; Korea Zinc company profiles 2022–2025; Boliden interim reports.",
               "Tellurium supply by country", "t Te per year; history to 2025, base case after",
               "Dashes are years with no published figure (USGS withholds Canada and Japan in some years); those tonnes sit in the "
               "unattributed line. Kankberg is a mine: its Te leaves Sweden in concentrate and is refined elsewhere. " + COV,
               "Country", rows)

    # ---- T3 supply by source type ----
    t = defaultdict(float)
    for r in SUP:
        if r["year"] in YT and r["scenario"] == base(r["year"]):
            k = "kz" if r["flow_id"] == "F8-KOREA_ZINC" else r["supply_source"]
            t[(k, r["year"])] += float(r["output_t"])
    rr = lambda k: [t.get((k, y)) for y in YT]
    cu = [t.get(("cu_refinery_existing", y), 0) + t.get(("cu_refinery_new_circuit", y), 0) + t.get(("other_byproduct", y), 0) for y in YT]
    rec = [t.get(("recycling_new_scrap", y), 0) + t.get(("recycling_eol", y), 0) for y in YT]
    rows = [("group", "Copper refinery by-product", cu, sh(cu[-1])),
            ("item", "Existing refineries", rr("cu_refinery_existing"), ""),
            ("item", "New recovery circuits", rr("cu_refinery_new_circuit"), ""),
            ("item", "Other by-product (Bulgaria)", rr("other_byproduct"), ""),
            ("group", "Lead–zinc by-product (Korea Zinc)", rr("kz"), sh(215)),
            ("group", "Primary mine (Kankberg)", rr("mine_primary"), sh(t[("mine_primary", "2035")])),
            ("group", "Recycling", rec, sh(rec[-1])),
            ("item", "Captive scrap (First Solar loop)", rr("recycling_new_scrap"), ""),
            ("item", "End-of-life, merchant", rr("recycling_eol"), ""),
            ("total", "World supply, identified", [tot[y] for y in YT], "100%"),
            ("sub", "Merchant supply (excl. captive loop)", [bal(y, "base", "merchant_supply_t") for y in YT], "")]
    data_table(d, "Supply by source type",
               "Copper refineries supply about 70%, Korea Zinc 15% and recycling 13% (2025)",
               ["In 2025 copper refineries gave about 980 t, Korea Zinc's lead–zinc circuit 215 t and recycling about 180 t.",
                "Almost all recycling is First Solar's own scrap loop (about 170 t), which never reaches the open market.",
                "New circuits add about 140 t by 2035 and end-of-life recycling about 60 t; Kankberg is the only primary mine."],
               f"{SRC}, base case; recycling flows from First Solar 10-K and sustainability reports; new-circuit case studies.",
               "Tellurium supply by source type", "t Te per year; history to 2025, base case after",
               "Shares are of 2035 identified supply. Shares quoted in the headline are for 2025. Recycling has no sourced figure before 2024 and "
               "Kankberg is inside the Swedish USGS line before 2025, so both read '–' in earlier years. Merchant supply leaves out the captive loop. " + COV,
               "Source", rows)

    # ---- T4 named producers (own table) ----
    s = canvas(d, "Supply by named producer", "Few plants report output; named Chinese plants cover about 40% of China's total",
               ["Nine producers publish a tellurium tonnage in at least one recent year; most publish nothing.",
                "Named Chinese plants reported about 290 t in 2024 against China's 750 t; the rest is unattributed.",
                "Korea Zinc, Kankberg and Jiangxi Copper report every year; other Chinese figures come from press or local reports."],
               "Company annual and interim reports and sustainability reports (S3010, S3011, S3030, S8001–S8004, S8615, S8628, S8717, S8720, "
               "S8723, S8737); press and local reports (S4239, S8627, S8731, S8734, S8740); USGS MCS 2026 (S0001).",
               note="Reported output in t Te. Blank = not published. Confidence A = audited company report; B = company or government document; "
                    "C = press or secondary report; D = uncorroborated. Jiangxi Copper reports group output; Daye 2025 from its results announcement.",
               chart_title="Reported tellurium output by named producer, t Te")
    T = [["Producer", "Country", "Feed", "2021", "2022", "2023", "2024", "2025", "Conf."],
         ["Korea Zinc (Onsan)", "Korea", "Lead–zinc", "", "133", "176", "215", "", "B"],
         ["Jiangxi Copper (group)", "China", "Copper", "", "", "", "125", "148", "A"],
         ["Shandong Humon", "China", "Copper–gold", "22", "", "", "70", "", "C"],
         ["Yunnan Copper", "China", "Copper", "", "30", "60", "61", "", "B–C"],
         ["Hunan Silver", "China", "Lead–silver", "", "48", "61", "", "", "B"],
         ["Tongling Nonferrous", "China", "Copper", "", "", "59", "", "", "C"],
         ["Kankberg (Boliden)", "Sweden", "Gold–tellurium mine", "", "", "36", "46", "48", "A"],
         ["Daye Nonferrous", "China", "Copper", "34", "30", "22", "33", "34", "B–C"],
         ["Zhuzhou Smelter", "China", "Lead–zinc", "", "", "", "", "11", "D"],
         ["Named Chinese plants, total", "China", "", "", "", "", "289", "", ""],
         ["China, USGS estimate", "China", "", "", "", "", "750", "798", "A"]]
    add_table(s, 3.24, 1.55, [2.3, 0.9, 1.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7], T, size=9, bold_rows=(10, 11), shade_rows=(10,), row_h=0.3, center_cols=(8,))

    # ---- T5 risk class ----
    p = defaultdict(float)
    for r in SUP:
        if r["year"] in YT and r["scenario"] == base(r["year"]):
            p[(r["probability_class"] if int(r["year"]) > 2025 else "hist", r["year"])] += float(r["output_t"])
    pr = lambda k: [p.get((k, y)) for y in YT]
    rows = [("group", "History (reported and estimated)", pr("hist"), ""),
            ("group", "Operating", pr("operating"), sh(p[("operating", "2035")])),
            ("group", "Committed", pr("committed"), sh(p[("committed", "2035")])),
            ("group", "Probable", pr("probable"), sh(p[("probable", "2035")])),
            ("group", "Possible", pr("possible"), sh(p[("possible", "2035")])),
            ("total", "World supply, identified", [tot[y] for y in YT], "100%"),
            ("italic", "Speculative (not counted)", [None] * 16, "")]
    data_table(d, "Supply by risk class",
               "Operating plants carry about 70% of 2035 supply; new circuits are 'possible'",
               ["Operating plants give about 1,270 t in 2035, about 70% of base-case supply.",
                "Other refiners outside China become 'probable' from 2029 because none publishes a plan.",
                "Recycling is classed by horizon: committed for 2027, probable to 2030, possible after; new circuits are possible."],
               f"{SRC}, base case; risk classes as defined in the Methods appendix (operating, committed, probable, possible, speculative).",
               "Tellurium supply by risk class", "t Te per year; history to 2025, base case after",
               "Each line is classed by the evidence for that year, so the same flow can move class over time. Speculative supply "
               "(for example Adani Kutch, end-of-life volumes above the possible case) is listed in the pipeline but not counted. " + COV,
               "Risk class", rows)

    # ---- T6 demand by end use and region ----
    dd = defaultdict(float)
    for r in DEM:
        if r["year"] in YT and r["scenario"] == base(r["year"]):
            dd[(r["application"], r["region"], r["year"])] += float(r["te_t"])
    app = lambda a: [sum(v for k, v in dd.items() if k[0] == a and k[2] == y) or None for y in YT]
    reg = lambda g: [dd.get(("cdte_pv", g, y)) for y in YT]
    rows = [("group", "CdTe solar panels", app("cdte_pv"), sh2(app("cdte_pv"), dem)),
            ("item", "North America", reg("North America"), ""), ("item", "India", reg("India"), ""),
            ("item", "Other Asia", reg("Other Asia"), ""), ("item", "China", reg("China"), ""),
            ("item", "World, not split by region", reg("World"), ""),
            ("group", "Thermoelectric devices", app("thermoelectric"), sh2(app("thermoelectric"), dem)),
            ("group", "Metallurgy (steel, copper alloys)", app("metallurgical"), sh2(app("metallurgical"), dem)),
            ("group", "Infrared and other semiconductors", app("semiconductor_ir"), sh2(app("semiconductor_ir"), dem)),
            ("group", "Rubber chemicals", app("rubber_chemical"), sh2(app("rubber_chemical"), dem)),
            ("group", "Other uses", app("other"), sh2(app("other"), dem)),
            ("total", "World demand, identified", [dem[y] for y in YT], "100%"),
            ("italic", "Demand, low case", [demand_total(y, "low") if int(y) > 2025 else None for y in YT], ""),
            ("italic", "Demand, high case", [demand_total(y, "high") if int(y) > 2025 else None for y in YT], "")]
    data_table(d, "Demand by end use and region",
               "CdTe takes about 73% of demand; base demand peaks near 1,470 t in 2027",
               ["Demand was about 1,320 t in 2025: CdTe panels about 960 t, thermoelectrics about 185 t, metallurgy 130 t.",
                "In the base case CdTe demand eases after 2027 as tellurium per gigawatt falls faster than output grows.",
                "Thermoelectric and infrared uses grow steadily but stay below 25% of demand; low and high cases span 760–2,700 t by 2035."],
               f"{SRC}, base, low and high cases; demand built from First Solar filings, NREL, IEA PVPS and end-use studies.",
               "Tellurium demand by end use and region", "t Te per year; 2024–2025 estimated, base case after",
               "The model starts in 2024. Earlier demand is apparent use (refined output × USGS end-use shares, confidence D) and is shown in "
               "chapter 3. CdTe is split by region in 2024–2026, 2030 and 2035 only. Phase-change memory (about 4 t) and stockpiling are left out. " + COV,
               "End use", rows, share_head="Share 2035", hist_label="Estimated")

    # ---- T7 demand by grade ----
    G = R("04_research/WP8_integration/supporting_grade_demand_by_grade.csv")
    g = defaultdict(float)
    for r in G:
        if r["year"] in YT and r["scenario"] == base(r["year"]):
            g[(r["grade_needed"], r["year"])] += float(r["te_t"])
    gr = lambda k: [g.get((k, y)) for y in YT]
    hp = [sum(g.get((k, y), 0) for k in ("5N", "5N-6N", "6N-7N")) or None for y in YT]
    rows = [("group", "5N or better (99.999%+)", hp, sh2(hp, dem)),
            ("item", "5N–6N: CdTe semiconductor", gr("5N-6N"), ""),
            ("item", "5N: thermoelectrics", gr("5N"), ""),
            ("item", "6N–7N: infrared, other semis", gr("6N-7N"), ""),
            ("group", "Up to 4N (99.99%)", gr("up to 4N (2N-4N)"), sh2(gr("up to 4N (2N-4N)"), dem)),
            ("item", "Metallurgy, rubber and other uses", gr("up to 4N (2N-4N)"), ""),
            ("total", "World demand, identified", [dem[y] for y in YT], "100%"),
            ("sub", "Share needing 5N or better", [f"{h / dem[y]:.0%}" if h and dem[y] else None for h, y in zip(hp, YT)], "")]
    data_table(d, "Demand by grade",
               "About 88% of tellurium demand needs 5N purity or better, mostly for CdTe panels",
               ["In 2025 about 1,160 t of the 1,317 t demanded needed 5N (99.999%) or better.",
                "CdTe panels need 5N–6N tellurium, mostly bought as CdTe compound or 5N metal from a few qualified converters.",
                "Only metallurgy, rubber and some chemical uses take 2N–4N; their share stays near 12%."],
               f"{SRC}, base case; grade needed by end use, from producer data sheets and technical literature.",
               "Tellurium demand by grade needed", "t Te per year; 2024–2025 estimated, base case after",
               "Grade is the purity the end use needs, not the purity at which tellurium is first refined; most refiners sell 2N–4N metal "
               "that converters purify further. There is no public 5N+ supply statistic, so no grade-level balance is shown. " + COV,
               "Grade", rows, hist_label="Estimated")

    # ---- T8 balance ----
    B = lambda s: [bal(y, s) for y in YT]
    rows = [("group", "Physical balance", None, ""),
            ("item", "Base case", B("base"), "", True), ("item", "Low demand case", B("low"), "", True),
            ("item", "High demand case", B("high"), "", True),
            ("spacer", "", None, ""),
            ("group", "Stress cases (one change each)", None, ""),
            ("item", "Korea Zinc left out", B("stress_korea_excluded"), "", True),
            ("item", "Captive loop smaller (50 t)", B("stress_captive_low"), "", True),
            ("item", "Low scrap recovery", B("stress_low_scrap_recovery"), "", True),
            ("item", "Low CdTe intensity", B("stress_low_cdte_intensity"), "", True),
            ("item", "Chinese crucible fully used", B("stress_crucible_full"), "", True),
            ("item", "Joint tight case", B("stress_joint_tight"), "", True),
            ("spacer", "", None, ""),
            ("group", "Merchant view, base case", None, ""),
            ("item", "Merchant supply", [bal(y, "base", "merchant_supply_t") for y in YT], ""),
            ("item", "Merchant demand", [bal(y, "base", "merchant_demand_t") for y in YT], ""),
            ("total", "Merchant balance", [(bal(y, "base", "merchant_supply_t") - bal(y, "base", "merchant_demand_t")) if bal(y, "base", "merchant_supply_t") is not None and bal(y, "base", "merchant_demand_t") is not None else None for y in YT], "", True)]
    data_table(d, "Balance by scenario",
               "Base case: balance in 2027, then a surplus; high solar demand gives a deficit",
               ["Identified supply exceeded demand by about 100 t in 2025; the base case dips to −8 t in 2027, then the surplus grows.",
                "High solar demand turns 2030 to −190 t and 2035 to −280 t; the joint tight case reaches −640 t.",
                "Leaving Korea Zinc out removes the 2030 surplus; the merchant balance equals the physical one because the captive loop cancels out."],
               f"{SRC}, balance by scenario and stress cases (see the Assumptions appendix).",
               "Tellurium supply–demand balance by scenario", "t Te per year; + surplus, − deficit",
               "Balances are identified supply minus identified demand; both sides have partial coverage, and missing producers would widen "
               "the surplus (see Coverage). Stress cases change one input from the base case, except the joint tight case. No stock changes "
               "are modelled.", "Case", rows, share_head="", hist_label="Estimated")

    # ---- T9 coverage ----
    s = canvas(d, "Coverage of the totals", "Totals are partial; missing producers mean the surplus is likely understated",
               ["Supply leaves out plants that publish nothing: Umicore (150 t capacity), LS MnM, Aurubis and US copper telluride.",
                "Demand leaves out phase-change memory (about 4 t) and one-off stockpiling (up to 37 t requested by the US DLA).",
                "Missing supply is larger than missing demand, so coverage gaps point to a larger surplus, not a smaller one."],
               f"{SRC}, coverage table; company reports S8544, S8549, S8554, S8565, S8572; "
               "USGS MCS 2026 footnote 8 (S0001); US DLA request for information (S8016).",
               note="Upper bounds are capacities or requests, not output, and are not added to any total (capacity is never shown as production). "
                    "Some of this feed may already be counted in another country's refined output.",
               chart_title="What the identified totals leave out")
    BR = R("04_research/WP8_integration/supporting_coverage_bridge.csv")
    T = [["Side", "Missing item", "What is known", "Upper bound", "Effect on balance"]]
    for r in BR:
        ub = (f"{float(r['upper_t']):,.0f} t ({r['upper_basis']})" if r["upper_t"] else (f"about {float(r['lower_t']):,.0f} t" if r["lower_t"] else "not known"))
        T.append([r["side"].capitalize(), r["item"], r["what_is_known"].replace("no WP2 source for the value", "an estimate without a published source"), ub, r["effect_on_balance"].capitalize()])
    add_table(s, 3.24, 1.55, [0.7, 2.3, 3.9, 1.35, 1.35], T, size=8, row_h=0.42, align_right_from=99)


def sh2(vals, dem):
    v = vals[-1]
    return f"{v / dem['2035']:.0%}" if v else ""


import ch01, ch02, ch03, ch04, ch05, ch06, ch07, ch08_10, ch11_12, exec_summary, appendix
SECTIONS = {"front": front, "exec": exec_summary.build, "tables": tables, "ch01": ch01.build, "ch02": ch02.build, "ch03": ch03.build, "ch04": ch04.build, "ch05": ch05.build, "ch06": ch06.build, "ch07": ch07.build, "ch08": ch08_10.ch08, "ch09": ch08_10.ch09, "ch10": ch08_10.ch10, "ch11": ch11_12.ch11, "ch12": ch11_12.ch12, "appendix": appendix.build, "refs": appendix.references, "defs": appendix.definitions}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "SFA_Tellurium_draft.pptx"
    parts = sys.argv[2].split(",") if len(sys.argv) > 2 else list(SECTIONS)
    d = Deck()
    for p in parts:
        SECTIONS[p](d)
    d.save(out)
    print("slides", len(d.prs.slides))
