"""Executive summary (E1–E11)."""
from deck_lib import *
import flow
from deck_lib import _common
from data import *

SRC = "SFA (Oxford) tellurium model, 10 Dec 2026"
X, W = 3.24, 9.61
WP9 = "04_research/WP9_conclusions/"


def bal(y, s, k="balance_t"):
    r = BAL.get((y, sc(y, s)))
    return float(r[k]) if r and r[k] not in ("", None) else None


def build(d):
    s = d.clone(4, "divider", "Executive summary")
    set_paras(shape(s, "Text Placeholder 2"), ["Overview"])
    set_paras(shape(s, "Title 1"), ["Executive summary"])
    set_paras(shape(s, "Text Placeholder 3"), ["A small by-product market moving into surplus, with a scarce step in high-purity conversion outside China"])
    items = [("Highlights and market overview", "Highlights"), ("What the surplus rests on", "What the surplus rests on"),
             ("High solar demand", "High solar demand"), ("Demand segments", "Demand segments"), ("Supply estimates", "Supply estimates"),
             ("Attractiveness for a new supplier", "Market attractiveness"), ("Opportunity ranking", "Opportunity ranking"),
             ("Demand uncertainty", "Demand uncertainty"), ("Evidence gaps", "Evidence gaps"), ("Prices", "Prices"), ("Further work", "Further work")]
    for i in range(1, 17):
        for nm in (f"Chapter item {i}", f"Chapter item {i} page"):
            try:
                sh = shape(s, nm)
            except KeyError:
                continue
            if i > len(items):
                delete(sh)
    left = (len(items) + 1) // 2
    for i, (lab, tgt) in enumerate(items, 1):
        try:
            it, pg = shape(s, f"Chapter item {i}"), shape(s, f"Chapter item {i} page")
        except KeyError:
            it = copy_shape(s, "Chapter item 1", f"Chapter item {i}"); pg = copy_shape(s, "Chapter item 1 page", f"Chapter item {i} page")
        col, row = (0, i - 1) if i <= left else (1, i - 1 - left)
        it.left, pg.left = (Inches(2.00), Inches(5.44)) if col == 0 else (Inches(6.85), Inches(10.31))
        it.top = pg.top = Inches(4.01 + 0.375 * row)
        set_paras(it, [lab])
    shape(s, "Chapter panel").height = Inches(0.75 + 0.375 * left)
    d.dividers.append((s, [(lab, tgt) for lab, tgt in items]))

    # E1 highlights (template 5)
    s = d.clone(5, "content", "Highlights")
    d25, d35 = demand_total("2025"), demand_total("2035")
    s25, s35 = total_supply("2025"), total_supply("2035")
    ch25 = supply_by_group(["2025"])["China"]["2025"] / s25
    ch35 = supply_by_group(["2035"])["China"]["2035"] / s35
    a25, a35 = demand_by_app("2025"), demand_by_app("2035")
    _common(s, "Executive summary", "About 1,400 t a year, mostly by-product; balance in 2027, then a growing surplus",
            [f"Identified tellurium supply was about {s25:,.0f} t in 2025 and demand about {d25:,.0f} t; most supply is a by-product of copper refining.",
             f"The base case is balanced in 2027 (−8 t) and moves to a surplus of about {bal('2030', 'base'):,.0f} t in 2030 and {bal('2035', 'base'):,.0f} t in 2035.",
             "High solar demand would turn this into a deficit of about 190–280 t; low CdTe intensity would widen the surplus.",
             "The scarce step is not tonnage but qualified 5N–7N conversion outside China, where further work is justified."],
            f"{SRC}; chapters 1–12.")
    findings = {"Band 1": "1. Market today", "Finding 1.1": ("A small, by-product market", f"About {s25:,.0f} t of identified supply in 2025; ~70% from copper refineries, 15% Korea Zinc, 13% recycling."),
                "Finding 1.2": ("Disclosure is thin and inconsistent", "USGS leaves out Korea Zinc (215 t); only a handful of plants publish tonnages; prices are snippets."),
                "Band 2": "2. Outlook to 2035", "Finding 2.1": ("Supply grows ~25% without new mines", f"Base supply reaches ~{s35:,.0f} t by 2035 from better slime recovery in China and new circuits."),
                "Finding 2.2": ("Demand stays flat unless solar runs high", f"Base demand ~{d35:,.0f} t in 2035 as tellurium per GW falls; high case ~2,700 t."),
                "Band 3": "3. Opportunities", "Finding 3.1": ("High-purity conversion is the gap", "88% of demand needs 5N+; outside China only 5N Plus and Fenix are evidenced at 6N+."),
                "Finding 3.2": ("Mines and standalone plants do not pay", "Tellurium is 2–5% of ore revenue; new circuits outside China need ~US$74–80/kg.")}
    for nm, v in findings.items():
        if isinstance(v, str):
            set_paras(shape(s, nm), [v])
        else:
            set_paras(shape(s, nm), [[(v[0], True)], [(v[1], False)]])
    ov = [("World demand", f"{d25:,.0f} t", f"{d35:,.0f} t"), ("World supply (identified)", f"{s25:,.0f} t", f"{s35:,.0f} t"),
          ("China share of supply", f"{ch25:.0%}", f"{ch35:.0%}"), ("CdTe solar share of demand", f"{a25['cdte_pv'] / d25:.0%}", f"{a35['cdte_pv'] / d35:.0%}"),
          ("Demand needing 5N or better", "88%", "88%")]
    for i, (lab, v1, v2) in enumerate(ov, 1):
        set_paras(shape(s, f"Overview label {i}"), [lab]); set_paras(shape(s, f"Overview 2025 {i}"), [v1]); set_paras(shape(s, f"Overview 2035 {i}"), [v2])
    set_paras(shape(s, "Overview unit"), ["Base case"])
    set_paras(shape(s, "Gap title"), ["Balance, 2035 (base)"])
    set_paras(shape(s, "Gap figure"), [f"+{bal('2035', 'base'):,.0f} t"])
    set_paras(shape(s, "Gap label"), ["surplus; high-demand case −277 t"])
    set_paras(shape(s, "Price title"), ["Price, 2025 and 2035 (base path)"])
    set_paras(shape(s, "Price value 1"), ["US$120/kg"]); set_paras(shape(s, "Price label 1"), ["2025 average, US"])
    set_paras(shape(s, "Price value 2"), ["US$65/kg"]); set_paras(shape(s, "Price label 2"), ["2035, illustrative"])
    set_paras(shape(s, "Text Placeholder 4"), [[("Source", True), (f": {SRC}; USGS MCS 2026; price paths illustrative (grade D).", False)]])

    # E2 surplus rests on two producers
    yy = [str(y) for y in range(2025, 2036)]
    s = canvas(d, "What the surplus rests on", "The surplus rests on two producers no statistic counts: Korea Zinc and a loop",
               ["Without Korea Zinc (215 t, outside USGS), the base case is in deficit every year to 2030.",
                "If First Solar's loop is ~50 t (as its disclosures imply) rather than ~170 t, 2026–2028 are in deficit.",
                "Neither changes the long-run picture: by 2035 the surplus is 240–450 t in all three lines."],
               f"{SRC}, base case and stress cases.", chart_title="Supply–demand balance, base case and two stress cases, t Te")
    add_chart(s, "line", X, 1.6, W, 4.7, yy, [("Base", [bal(y, "base") for y in yy]), ("Korea Zinc left out", [bal(y, "stress_korea_excluded") for y in yy]),
                                             ("Small captive loop (~50 t)", [bal(y, "stress_captive_low") for y in yy])],
              colors=[NAVY, "E0A100", "F2A27A"], legend=True, line_styles=[None, "dash", "dash"])

    # E3 high solar demand
    s = canvas(d, "High solar demand", "High solar demand turns the surplus into a deficit of about 190–280 t",
               ["The high case (two more First Solar US plants, Chinese BIPV) gives −188 t in 2030 and −277 t in 2035.",
                "Combined with Korea at 100 t, lower scrap recovery and no new circuits, the deficit reaches about −640 t.",
                "The low case and low CdTe intensity give surpluses of 450–690 t by 2035."],
               f"{SRC}, low, base and high cases and stress cases.", chart_title="Supply–demand balance in 2030 and 2035 by case, t Te")
    cases = [("low", "Low"), ("base", "Base"), ("high", "High"), ("stress_low_cdte_intensity", "Low CdTe intensity"), ("stress_joint_tight", "Joint tight")]
    add_chart(s, "col", X, 1.6, W, 4.7, [n for k, n in cases], [("2030", [bal("2030", k) for k, n in cases]), ("2035", [bal("2035", k) for k, n in cases])],
              colors=["7FB3E6", NAVY], labels=True, fmt="+#,##0;−#,##0", legend=True, gap=60)

    # E4 demand segments
    s = canvas(d, "Demand segments", "Solar panels take three-quarters of tellurium; one company buys most of it",
               ["CdTe solar uses about 956 t (73%), almost all for First Solar.",
                "Thermoelectrics (~185 t) are the only use growing structurally, driven by AI optical modules.",
                "Metallurgy, rubber and detectors are small; detectors need the highest purity."],
               f"{SRC}; demand research.", note="2030 and 2035 base case. Growth rates are base-case assumptions.")
    T = [["End use", "2025 t", "Why tellurium", "Grade", "2030 t", "2035 t", "Driver to 2035"],
         ["CdTe solar", f"{a25['cdte_pv']:,.0f}", "CdTe absorbs sunlight in thin films", "5N–6N", f"{demand_by_app('2030')['cdte_pv']:,.0f}", f"{a35['cdte_pv']:,.0f}", "First Solar GW; falling t/GW"],
         ["Thermoelectric", f"{a25['thermoelectric']:,.0f}", "Bi₂Te₃ moves heat with current", "5N–7N", f"{demand_by_app('2030')['thermoelectric']:,.0f}", f"{a35['thermoelectric']:,.0f}", "AI optical modules, vehicles"],
         ["Metallurgy", f"{a25['metallurgical']:,.0f}", "Machinability of steel and copper", "2N–3N", f"{demand_by_app('2030')['metallurgical']:,.0f}", f"{a35['metallurgical']:,.0f}", "Flat; substitutable"],
         ["Infrared and detectors", f"{a25['semiconductor_ir']:,.0f}", "CdTe/CZT/HgCdTe sense X-rays and infrared", "6N–7N", f"{demand_by_app('2030')['semiconductor_ir']:,.0f}", f"{a35['semiconductor_ir']:,.0f}", "Photon-counting CT, defence"],
         ["Rubber and chemicals", f"{a25['rubber_chemical']:,.0f}", "Vulcanisation, catalysts", "2N–3N", f"{demand_by_app('2030')['rubber_chemical']:,.0f}", f"{a35['rubber_chemical']:,.0f}", "Flat; substitutable"],
         ["Other", f"{a25['other']:,.0f}", "Glass, pigments, blasting caps", "2N–3N", f"{demand_by_app('2030')['other']:,.0f}", f"{a35['other']:,.0f}", "Flat"],
         ["Total", f"{d25:,.0f}", "", "", f"{demand_total('2030'):,.0f}", f"{d35:,.0f}", "Low 757 t; high 2,698 t (2035)"]]
    add_table(s, X, 1.4, [1.55, 0.7, 2.6, 0.75, 0.7, 0.7, 2.6], T, size=9, row_h=0.5, align_right_from=99, bold_rows=(7,), center_cols=(1, 3, 4, 5))

    # E5 supply estimates
    s = canvas(d, "Supply estimates", "Supply so far: estimates, not statistics, each on its own basis",
               ["USGS put world refinery output at about 1,000 t in 2025, but revised China's 2023 figure from 430 t to 725 t.",
                "Other estimates differ by basis: Vital ~1,180 t (2024), 5N Plus 1,300–1,600 t, the EU SCRREEN 806 t processed.",
                "Our identified total (about 1,420 t) adds Korea Zinc and the recycling loop to USGS, counting each once."],
               "USGS MCS 2026 (S0001); Vital via Argus (S0035); 5N Plus AIF 2025; SCRREEN factsheet (S8524); SFA (Oxford) model.",
               note="Each estimate is on its own basis and is not averaged with the others. 5N Plus's range is a management estimate with no stated basis.",
               chart_title="World tellurium supply estimates by source, t Te")
    add_chart(s, "bar", X, 1.6, W, 4.7, ["EU SCRREEN, processed (undated)", "USGS world refinery output, 2025", "Vital Materials, 2024",
                                         "SFA identified supply, 2025", "5N Plus management estimate, 2026"],
              [("t Te", [806, 1000, 1179, round(s25), 1450])], colors=[NAVY], labels=True, legend=False, gap=45)
    point_labels(s.shapes[-1].chart.plots[0].series[0], ["806", "~1,000", "~1,180", f"~{s25:,.0f}", "1,300–1,600"], size=10)

    # E6 attractiveness
    SC = R(WP9 + "supporting_scorecard.csv")
    s = canvas(d, "Market attractiveness", "For a new supplier the market is mixed: only high purity and policy favour entry",
               ["Flat demand, rising Chinese supply, one dominant buyer and Chinese overcapacity count against new tonnage.",
                "The high-purity gap and policy support outside China favour qualified conversion.",
                "Prices, feed and substitution are mixed."],
               "SFA (Oxford) attractiveness scorecard, merchant view, base case to 2035.", note="Identified market, partial coverage. Ratings are judgements (confidence C–D).")
    T = [["Factor", "Key figure", "Rating"]]
    for r in SC:
        T.append([r["factor"], r["key_figure"], r["rating"].capitalize()])
    gf = add_table(s, X, 1.4, [2.4, 5.8, 1.4], T, size=9, row_h=0.46, align_right_from=99, center_cols=(2,))
    col = {"Favours": "D5E8D4", "Against": "F4B6AE", "Mixed": "FBE3A6"}
    for i in range(1, len(T)):
        c = gf.table.cell(i, 2); c.fill.solid(); c.fill.fore_color.rgb = RGBColor.from_string(col.get(T[i][2], "FFFFFF"))
        tcPr = c._tc.get_or_add_tcPr()
        for f_ in [e for e in tcPr if e.tag in (q(A, "solidFill"), q(A, "noFill"))]:
            tcPr.remove(f_); tcPr.append(f_)

    # E7 opportunity ranking
    ranked = [("High-purity conversion", 3.55), ("New circuits at refineries", 3.40), ("Existing slimes", 3.35), ("Hub for intermediates", 3.20),
              ("CdTe recycling", 2.75), ("Standalone processor", 2.55), ("Primary mines", 1.55)]
    s = canvas(d, "Opportunity ranking", "High-purity conversion, new circuits and slime recovery rank highest; mines last",
               ["High-purity conversion scores 3.55 of 5, ahead of new circuits (3.40) and existing slimes (3.35).",
                "Recycling (2.75) is captive and standalone processing (2.55) needs high prices.",
                "Primary mines score 1.55; tailings cannot be scored."],
               "SFA (Oxford) opportunity scoring (chapter 12).", chart_title="Weighted opportunity score, out of 5")
    add_chart(s, "bar", X, 1.6, W, 4.7, [n for n, v in ranked], [("Score", [v for n, v in ranked])], colors=[NAVY], labels=True, fmt="0.00", legend=False, gap=40, axis_max=5)

    # E8 demand uncertainty
    S = R("04_research/WP2_demand_v3/supporting_sensitivity.csv")[:6]
    s = canvas(d, "Demand uncertainty", "Demand uncertainty is mostly solar: CdTe GW and intensity drive the 2035 range",
               ["Total CdTe output moves 2035 demand from about 1,040 t to 2,100 t.",
                "First Solar's US output after 45X phases down is the single biggest decision.",
                "Tellurium per GW moves demand by about ±220 t; thermoelectric growth by −100/+140 t."],
               "SFA (Oxford) demand model, one input varied at a time around the 2035 base case.", chart_title="Change in 2035 demand, t Te")
    add_chart(s, "barstack", X, 1.6, W, 4.7, [f"{r['driver']} ({r['input_low_to_high']})" for r in S],
              [("Low input", [float(r["delta_low_t"]) for r in S]), ("High input", [float(r["delta_high_t"]) for r in S])],
              colors=["7FB3E6", NAVY], labels=True, fmt="0", legend=True, gap=40, overlap=100)
    tor = s.shapes[-1].chart.plots[0].series
    point_labels(tor[0], [f"−{abs(float(r['delta_low_t'])):,.0f}" for r in S], size=9, color="212745")
    point_labels(tor[1], [f"+{float(r['delta_high_t']):,.0f}" for r in S], size=9, color="FFFFFF")

    # E9 evidence gaps
    s = canvas(d, "Evidence gaps", "What we could not establish, where sources conflict, and why it matters",
               ["The largest unknowns are Chinese plant output, Korea Zinc's 2025 figure and the size of First Solar's loop.",
                "Where sources conflict, each value is shown and one is preferred, with the reason.",
                "None of the gaps reverses the main conclusions; several decide the 2026–2028 sign."],
               "SFA (Oxford) gap register (255 gaps, 194 open) and evidence ledger.")
    T = [["Conflict or gap", "Values", "Preferred / effect"],
         ["China refined output", "MCS first estimate 430 t vs revised 725 t (2023)", "Revised (Minerals Yearbook); older editions understate"],
         ["World supply", "USGS ~1,000 t; Vital ~1,180 t; 5N Plus 1,300–1,600 t", "USGS + Korea + loop, each counted once (~1,420 t)"],
         ["First Solar loop", "Process physics ~170 t vs disclosures ~50 t", "170 t base; 50 t stress case (G510)"],
         ["Korea Zinc 2025", "Not published; 215 t for 2024", "Held at 215 t; 175 t low (G853)"],
         ["Approved Chinese capacity", "Vital 1,000 t/yr (single source)", "Shown as capacity only (G902)"],
         ["Unreported refiners", "Umicore 150 t, LS MnM 50 t capacity; no output", "Left out; would widen the surplus (G703)"],
         ["Prices", "Free series conflict (US$110–132; RMB 810/kg)", "Each shown on its basis; paths illustrative (G905)"]]
    add_table(s, X, 1.4, [2.1, 3.8, 3.7], T, size=9, row_h=0.55, align_right_from=99)

    # E10 prices
    P = R("05_data/clean/prices.csv")
    us = {r["date"]: float(r["price"]) for r in P if r["period"] == "year" and r["purity"] == "99.95%" and "FOB US" in r["location_basis"] and r["price_type"] == "annual_average"}
    rot = {r["date"]: float(r["price"]) for r in P if r["period"] == "year" and r["purity"] == "99.99%" and "Rotterdam" in r["location_basis"] and r["price_type"] == "annual_average"}
    base = {r["date"]: float(r["price"]) for r in P if r["price_type"] == "forecast_base"}
    yy = [str(y) for y in range(2009, 2036)]
    s = canvas(d, "Prices", "Prices spiked on licensing, not shortage, and should ease toward Chinese cost",
               ["Prices peaked at about US$350/kg in 2011 and fell to ~US$31 in 2016; they held at US$55–80 until 2024.",
                "Licensing lifted 2025 averages to US$120 (US) and US$150 (Rotterdam); the premium had narrowed by late 2026.",
                "With a growing surplus, the illustrative base path eases to US$65/kg from 2032."],
               "USGS Minerals Yearbooks and MCS (Argus, Metal-Pages data); SFA (Oxford) price paths (illustrative, grade D).",
               chart_title="Tellurium price history and illustrative base path, US$/kg")
    add_chart(s, "line", X, 1.6, W, 4.7, yy, [("Rotterdam 99.99%", [rot.get(y) for y in yy]), ("US 99.95% FOB", [us.get(y) for y in yy]),
                                             ("Base path (illustrative)", [us.get("2025") if y == "2025" else base.get(y) for y in yy])],
              colors=[NAVY, "D62D20", "7FB3E6"], legend=True, line_styles=[None, None, "dash"], axis_min=0)

    # E11 further work
    s = canvas(d, "Further work", "Further work is justified for three opportunity types, on stated conditions",
               ["High-purity conversion outside China: qualify with CdTe, CZT and thermoelectric buyers and cost the 5N–7N step.",
                "New intermediate circuits: Manyar's slime assay and an Indonesian export ruling decide it.",
                "A North American hub: payables and Basel status of intermediates decide it."],
               "SFA (Oxford) conditions for proceeding (chapter 12).", chart_title="Answer and conditions")
    stat_cards(s, X, 1.6, W, 1.5, [("Yes", "High-purity conversion outside China"), ("Yes", "New intermediate circuits at refineries"),
                                    ("Yes", "North American hub"), ("No", "Mines; standalone processors in the base case")], big=22)
    T = [["Priority 1 condition", "Next step"],
         ["Manyar slime ≥1% tellurium; Cu₂Te/TeO₂ exportable", "Request PTFI assay; legal opinion in Jakarta"],
         ["Hub payables ≥25%; intermediates not Basel-hazardous", "Approach Kennecott, Freeport, Adani; regulator queries"],
         ["Qualification with CdTe/CZT makers", "Engage First Solar, 5N Plus, Redlen, Kromek"],
         ["Surplus robust to Korea Zinc", "Read Korea Zinc's FY2025 report appendix and DART filings"]]
    add_table(s, X, 3.35, [4.8, 4.8], T, size=9.5, row_h=0.48, align_right_from=99)


def copy_shape(slide, src_name, new_name):
    el = copy.deepcopy(shape(slide, src_name)._element)
    slide.shapes._spTree.append(el)
    sh = slide.shapes[-1]
    sh.name = new_name
    return sh
