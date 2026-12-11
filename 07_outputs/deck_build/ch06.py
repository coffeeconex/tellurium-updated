"""Chapter 6 – Supply outlook and pipeline."""
import csv
from collections import Counter
from deck_lib import *
import flow
from deck_lib import _common
from data import *
from map_slide import build_map, STATUS_STYLE

SRC = "SFA (Oxford) tellurium model, 10 Dec 2026"
X, W = 3.24, 9.61
YF = [str(y) for y in range(2025, 2036)]


def by_group(s_):
    c = defaultdict(float)
    for r in SUP:
        if r["year"] in YF and r["scenario"] == sc(r["year"], s_):
            c[(group(r), r["year"])] += float(r["output_t"])
    return c


def build(d):
    divider(d, "Chapter 6", "Supply outlook and pipeline",
            "Supply cases to 2035, the project pipeline, approved capacity and where untapped tellurium sits",
            [("Supply by source, 2015–2035", "Supply outlook"), ("Copper, the host metal", "Copper outlook"), ("China", "China outlook"), ("Existing refiners outside China", "Outside China outlook"),
             ("New recovery circuits", "New circuits"), ("Pipeline firmness", "Pipeline firmness"), ("Pipeline register", "Pipeline register"),
             ("Approved Chinese capacity", "Approved Chinese capacity"), ("Sites worldwide", "Tellurium refineries worldwide"),
             ("Refineries by region", "Refineries by region"), ("Untapped tellurium by refinery", "Untapped tellurium"),
             ("Chapter summary", "Chapter 6 summary")])
    G = {s_: by_group(s_) for s_ in ("low", "base", "high")}

    # 6.1 supply by source (template 37, as in the pilot)
    s = d.clone(37, "content", "Supply outlook")
    Y = [str(y) for y in range(2015, 2036)]
    g = supply_by_group(Y)
    order = ["China", "Korea Zinc", "Other refiners", "Kankberg (Sweden)", "New circuits", "Recycling"]
    ch = shape(s, "Supply by country chart").chart
    drop_series(ch, ["Europe", "Other"])
    series = [(n, [round(g[n].get(y, 0)) or None for y in Y]) for n in order]
    series += [("Total supply", [round(total_supply(y)) for y in Y]),
               ("Demand, base case", [round(demand_total(y)) if demand_total(y) else None for y in Y])]
    replace_chart(ch, Y, series)
    auto_axis(ch)
    label_format(ch, '#,##0" t"')
    for i in range(1, 8):
        delete(shape(s, f"Chart marker {i}"))
    set_paras(shape(s, "Chart title"), ["World tellurium supply by source, 2015–2035, base case"])
    set_paras(shape(s, "Axis unit"), ["t Te"])
    drivers = [
        ("2015–20: ", "China's output doubles from about 285 t to 575 t as copper-refining capacity grows."),
        ("2021–24: ", "USGS revisions lift China to 650–750 t. Korea Zinc reports 133–215 t (2022–24), outside USGS."),
        ("2024–25: ", "First Solar's captive recycling loop (about 180 t) enters as secondary supply; it never reaches the open market."),
        ("2026–27: ", "Supply holds near 1,420–1,470 t: Kennecott's furnace outage and Chinese smelter cuts offset growth."),
        ("2028–30: ", "Better slime capture adds about 120 t in China; new circuits outside China start (Manyar from 2029)."),
        ("2031–35: ", "China reaches about 1,010 t and new circuits about 140 t; no new primary mine is needed."),
    ]
    for i, (yr, txt) in enumerate(drivers, 1):
        set_paras(shape(s, f"Key text {i}"), [[(yr, True), (txt, False)]])
    delete(shape(s, "Key marker 7")); delete(shape(s, "Key text 7"))
    _common(s, "Supply outlook", "Base supply grows to ~1,620 t in 2030 and ~1,800 t in 2035 without new mines",
            ["Identified supply rises from about 1,420 t in 2025 to about 1,620 t in 2030 and 1,800 t in 2035 in the base case.",
             "China's refiners add about 210 t by 2035, mostly by recovering more tellurium from their slimes; new circuits add 140 t.",
             f"The low case stays near {total_supply('2035', 'low'):,.0f}–{total_supply('2030', 'low'):,.0f} t; the high case reaches about "
             f"{total_supply('2035', 'high'):,.0f} t by 2035."],
            f"{SRC}; USGS Mineral Commodity Summaries 2010–2026; Korea Zinc, Boliden and Jiangxi Copper reports.")
    set_paras(shape(s, "Slide note"), ["Identified market, partial coverage. Korea Zinc enters in 2022 and the captive loop in 2024, the first years with "
                                       "sourced figures; both existed earlier, so earlier totals are understated. New circuits are 'possible' projects."])

    # 6.1b copper context
    s = canvas(d, "Copper outlook", "Primary copper, tellurium's source, grows ~15% to 2030 and then flattens (IEA)",
               ["Tellurium comes from the slimes of smelted, electro-refined copper, so primary copper output sets its ceiling.",
                "The IEA expects primary copper needs to rise from 22.5 Mt (2024) to 25.9 Mt (2030), then stay flat to 2040 as scrap grows.",
                "Our base case is close: Chinese copper volume +1.5% a year to 2030, +1% after (slightly above the IEA after 2030)."],
               "IEA Global Critical Minerals Outlook 2025, Copper (S9101) and 2026 executive summary (S9102); USGS MCS 2021, 2025 and 2026 "
               "(S9105, S9104, S9103); ICSG forecast, Oct 2026, via Reuters (S9106).",
               note="USGS refinery output includes SX-EW and secondary copper, which carry little tellurium. IEA demand includes scrap; 'primary supply "
                    "requirement' is the part that must come from mines. IEA STEPS = Stated Policies Scenario. 2021–2022 USGS values not shown.",
               chart_title="Refined copper output and IEA copper outlook, Mt Cu")
    cats = ["2019", "2020", "2023", "2024", "2025", "2030", "2040"]
    add_chart(s, "col", X, 1.6, 6.2, 4.7, cats,
              [("World refined output (USGS)", [24.5, 25.0, 27.0, 27.6, 29.0, None, None]),
               ("IEA STEPS: total copper demand", [None, None, None, 26.7, None, 31.3, 34.1]),
               ("IEA STEPS: primary supply requirement", [None, None, None, 22.5, None, 25.9, 25.4])],
              colors=[NAVY, "7FB3E6", "E0A100"], labels=True, fmt="0.0", legend=True, gap=50, overlap=-5, font_size=8, axis_fmt="0")
    stat_cards(s, 9.6, 1.6, 3.25, 4.7, [("+15%", "IEA primary copper requirement, 2024 to 2030; then flat to 2040"),
                                         ("~25%", "IEA's projected 2035 shortfall of mine supply from announced projects (2026 edition)"),
                                         ("48%", "China's share of world refined copper, 2025 (14.0 of 29.0 Mt, USGS)"),
                                         ("+0.4% / +3.4%", "ICSG forecast growth in world refined output, 2026 / 2027")], cols=1, big=16, gap=0.1)

    # 6.2 China
    s = canvas(d, "China outlook", "China adds about 210 t by 2035 from better slime capture at existing plants",
               ["China's refiners capture only about 20–60% of the tellurium in their slimes, so better recovery is the main lever.",
                "Projects under way: Daye's 4N line (36–45 t target for 2026), Jinguan's slime expansion (5,000 to 12,000 t a year).",
                "Smelter cuts (over 10% load reduction agreed for 2026) cap volume growth; the low case is flat at about 770 t."],
               "SFA (Oxford) refinery research: plant data (S4203, S4237, S4239, S4242), China Smelters Purchase Team and CNIA statements "
               f"(S4220, S4221), Daye targets (S4240); {SRC}.",
               note="Base: copper volume +1.5% a year to 2030 and +1% after, plus a recovery uplift. High: +2% a year and faster uplift. "
                    "Low: −3% in 2026, then flat.",
               chart_title="China refined tellurium output by case, t Te")
    add_chart(s, "line", X, 1.6, W, 4.7, YF, [("High", [G["high"].get(("China", y)) for y in YF]), ("Base", [G["base"].get(("China", y)) for y in YF]),
                                             ("Low", [G["low"].get(("China", y)) for y in YF])],
              colors=["7FB3E6", "D62D20", "C9D3E0"], legend=True, line_styles=["dash", None, "dash"], axis_min=0)

    # 6.3 outside China
    s = canvas(d, "Outside China outlook", "Outside China, existing refiners hold at 170–210 t; Korea and Kankberg are flat",
               ["Japan, Russia, Canada, Uzbekistan and others give about 180 t; Kennecott's 2026 furnace outage dips Canada's feed.",
                "Almalyk's new 300 kt smelter (Uzbekistan) lifts the base case to about 210 t by 2035.",
                "Korea Zinc is held at 215 t (175 t low); Kankberg slips to about 40 t as its ore runs out."],
               f"SFA (Oxford) refinery research; Rio Tinto operations reviews; Almalyk (S4227); Korea Zinc; Boliden; {SRC}.",
               note="The forecast does not split other refiners by country. Korea Zinc's Crucible smelter in Tennessee (110 t design, trial "
                    "operation 2029) counts only in the high case, at 50%.",
               chart_title="Supply from existing producers outside China, base case, t Te")
    add_chart(s, "colstack", X, 1.6, W, 4.7, YF, [("Other existing refiners", [G["base"].get(("Other refiners", y)) for y in YF]),
                                                 ("Korea Zinc", [G["base"].get(("Korea Zinc", y)) for y in YF]),
                                                 ("Kankberg (Sweden)", [G["base"].get(("Kankberg (Sweden)", y)) for y in YF])],
              colors=["6B7280", "1565C0", "7B4FA0"], labels=True, legend=True, gap=40)

    # 6.4 new circuits
    nc = {s_: {y: sum(float(r["output_t"]) for r in SUP if r["supply_source"] == "cu_refinery_new_circuit" and r["year"] == y and r["scenario"] == sc(y, s_)) for y in YF} for s_ in ("low", "base", "high")}
    man = {y: sum(float(r["output_t"]) for r in SUP if r["flow_id"].endswith("R0045") and r["year"] == y and r["scenario"] == "base") for y in YF}
    s = canvas(d, "New circuits", "New circuits outside China add about 70 t by 2030 and 140 t by 2035 (base)",
               ["Freeport's Manyar refinery in Indonesia holds the largest untapped pool outside China; we assume a circuit from 2029 (45 t by 2033).",
                "Other new circuits (Adani Kutch, Olympic Dam, toll refining in the West) add up to about 95 t by 2035.",
                "None has a public tellurium plan or capital budget, so all are 'possible', not committed."],
               "SFA (Oxford) refinery research and augmentation cases (Manyar, Kennecott, Daye, Chile); Freeport and Adani disclosures "
               f"(S4212, S4213, S4217); {SRC}.",
               note="Low case: almost no new circuits (15 t by 2035). High case includes Korea Zinc's Crucible at 50% (55 t) and faster ramp-ups.",
               chart_title="Tellurium from new recovery circuits outside China, t Te")
    add_chart(s, "colstack", X, 1.6, 6.3, 4.7, YF, [("Manyar (Indonesia)", [man[y] or None for y in YF]),
                                              ("Other new circuits", [(nc["base"][y] - man[y]) or None for y in YF])],
              colors=["E0A100", "F2A27A"], labels=True, legend=True, gap=40)
    add_table(s, 9.75, 1.7, [1.2, 0.6, 0.6, 0.6], [["Case", "2030", "2035", ""], ["Low", f"{nc['low']['2030']:,.0f}", f"{nc['low']['2035']:,.0f}", ""],
                                                   ["Base", f"{nc['base']['2030']:,.0f}", f"{nc['base']['2035']:,.0f}", ""],
                                                   ["High", f"{nc['high']['2030']:,.0f}", f"{nc['high']['2035']:,.0f}", ""]], size=9, row_h=0.3, bold_rows=(2,))
    add_text(s, 9.75, 3.2, 3.1, 2.5, ["Manyar: an estimated 40–170 t a year of tellurium in slimes; restarted August 2026; slimes now kept in Indonesia.",
                                      "Adani Kutch: 96 t a year design figure is a plan; the plant had not produced meaningful volumes by April 2026."], size=8.5)

    # 6.5 firmness
    pc = defaultdict(float)
    for r in SUP:
        if r["year"] in YF[1:] and r["scenario"] == "base":
            pc[(r["probability_class"], r["year"])] += float(r["output_t"])
    s = canvas(d, "Pipeline firmness", "No project is committed: growth after 2028 is 'probable' or 'possible' supply",
               ["Operating plants give about 1,270 t in 2035; the rest of the 1,800 t is probable or possible.",
                "'Probable' covers existing refiners outside China (no published plans) and recycling to 2030.",
                "'Possible' covers all new circuits and later recycling; Crucible and speculative projects are not in the base case."],
               f"{SRC}, base case by risk class (operating, committed, probable, possible).",
               note="Each line is classed by the evidence for that year, so a flow can change class over time. Speculative supply is never counted.",
               chart_title="Base-case supply by risk class, t Te")
    add_chart(s, "colstack", X, 1.6, W, 4.7, YF[1:], [(k.capitalize(), [pc.get((k, y)) or None for y in YF[1:]]) for k in ("operating", "committed", "probable", "possible")],
              colors=[NAVY, "1565C0", "7FB3E6", "F9C74F"], labels=True, legend=True, gap=40)

    # 6.6 pipeline register
    s = canvas(d, "Pipeline register", "Dated milestones for every project; none has a public tellurium budget",
               ["Recovery projects at Chinese refiners and Almalyk's smelter are the firmest additions.",
                "Manyar has no published tellurium plan; Adani and Crucible have design figures but no output, so all are 'possible' at best.",
                "Chinese approvals add refining capacity, not new feed."],
               "Company releases and filings; Chinese EIA notices (Chifeng, Henan, Guangdong); SFA (Oxford) refinery and participant research.",
               note="Capacity figures are design or permitted capacity, not output. Grades as in the evidence standard; D = single secondary source.")
    T = [["Project", "Country", "Type", "Capacity / size", "Latest milestone", "Class"],
         ["Daye 4N line", "China", "Recovery upgrade", "36–45 t target (2026)", "Targets in 2025 results", "Probable"],
         ["Jinguan slime expansion", "China", "More slime treated", "5,000 → 12,000 t/yr slime", "Under way", "Probable"],
         ["Almalyk smelter", "Uzbekistan", "New 300 kt smelter", "US$2.5bn; Te refinery 50 t cap.", "Construction started", "Probable"],
         ["Kennecott Te circuit", "United States", "Cu₂Te", "~20 t/yr Te design", "Furnace rebuilt Aug 2026", "Operating"],
         ["Manyar (PTFI)", "Indonesia", "New circuit (assumed)", "40–170 t contained", "Restarted Aug 2026; no Te plan", "Possible"],
         ["Adani Kutch", "India", "New circuit", "96 t/yr design (plan)", "Ramp-up target Mar 2027", "Speculative"],
         ["Korea Zinc Crucible (Tennessee)", "United States", "New smelter, 13 metals", "110 t Te design", "Construction 2027; trial 2029", "Possible (high)"],
         ["Chifeng Yunnan Copper", "China", "Cu₂Te / crude TeO₂", "16.8 t/yr crude TeO₂", "EIA approval proposed Feb 2026", "Capacity"],
         ["Henan Yuguang", "China", "Refined Te", "200 t/yr", "EIA accepted Aug 2026", "Capacity"],
         ["Guangdong Vital renovation", "China", "Refined Te", "1,000 t/yr (grade D)", "EIA approved May 2025 (unverified)", "Capacity"],
         ["Deer Horn", "Canada", "Gold–tellurium mine", "93 t contained", "Exploration; bulk sample planned", "Speculative"]]
    add_table(s, X, 1.35, [1.85, 1.0, 1.45, 1.9, 2.25, 1.15], T, size=8.5, row_h=0.39, align_right_from=99)

    # 6.7 approved Chinese capacity
    s = canvas(d, "Approved Chinese capacity", "Approved Chinese refining capacity points to overhang: capacity, not output",
               ["Recent approvals cover up to about 1,200 t a year of refining capacity, more than China's 2025 output (some may replace old plant).",
                "But refining needs feed: new capacity mostly competes for the same slimes and intermediates.",
                "It signals that Chinese refiners can process more feed if it appears, which caps prices outside China."],
               "Chifeng Ecology and Environment Bureau (27 Feb 2026); Henan EIA acceptance (Aug 2026, S9016); Guangdong Vital (Baidu Baike, "
               "S9017, grade D); USGS MCS 2026 (S0001).",
               note="Capacity is not output (SC-09). Vital's 1,000 t/yr rests on a single secondary source and could not be verified (gap G902).",
               chart_title="China: approved refining capacity against current output, t Te a year")
    add_chart(s, "bar", X, 1.6, W, 4.7, ["China output, 2025 (USGS)", "China capacity (USGS)", "Guangdong Vital renovation (approved, D)",
                                         "Henan Yuguang (EIA accepted)", "Chifeng Yunnan Copper (crude TeO₂)"],
              [("t", [800, 1000, 1000, 200, 13])], colors=[NAVY], labels=True, legend=False, gap=45)
    ser = s.shapes[-1].chart.plots[0].series[0]
    for j in (2, 3, 4):
        pt = ser.points[j]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string("E0A100")

    # 6.8 world map (template 58)
    s = d.clone(58, "content", "Tellurium refineries worldwide")
    refs = R("05_data/clean/refineries.csv")
    rmap = {r["refinery_id"]: r for r in refs}
    sites = []
    for st_ in csv.DictReader(open("sites.csv")):
        r = rmap[st_["id"]]
        stt = "mine" if st_["id"] == "R0030" else (r["te_recovery_status"] or "unknown")
        sites.append(dict(id=st_["id"], name=r["name"], lat=st_["lat"], lon=st_["lon"], status=stt))
    delete(shape(s, "Global site map (editable)"))
    grp, placed = build_map(s, refs, sites)
    sp = grp._element; parent = sp.getparent(); parent.remove(sp); parent.insert(2, sp)
    st = Counter(r["te_recovery_status"] for r in refs)
    recovering = st["refined_metal"] + st["partial"] + st["intermediate_only"]
    countries_metal = len({r["country"] for r in refs if r["te_recovery_status"] == "refined_metal"})
    set_paras(shape(s, "Title 7"), ["Tellurium refineries worldwide"])
    shape(s, "Text Placeholder 6").width = Inches(9.57); shape(s, "Text Placeholder 6").height = Inches(0.3)
    shape(s, "Title 7").width = Inches(9.57)
    set_paras(shape(s, "Text Placeholder 6"), [f"{recovering} of {len(refs)} refineries on record recover tellurium; {st['refined_metal']} make refined metal"])
    set_paras(shape(s, "Text Placeholder 1"), [[("Source", True), (": SFA (Oxford) refinery register, 10 Dec 2026. Locations are city-level and approximate. "
                                                                  "Country outlines: Natural Earth (public domain).", False)]])
    for a, b, v, lab in [("Map figure 127", "Map figure label 127", str(len(refs)), f"refinery and plant records in {len({r['country'] for r in refs})} countries"),
                         ("Map figure 111", "Map figure label 111", str(placed), "located on this map, at city level"),
                         ("Map figure 16", "Map figure label 16", str(len(refs) - placed), "not mapped: aggregate rows or no plant location")]:
        set_paras(shape(s, a), [v]); set_paras(shape(s, b), [lab])
    set_paras(shape(s, "Legend head STATUS (marker colour)"), ["TELLURIUM RECOVERY (marker)"])
    for code, key in zip(["OPER", "CONS", "PILOT", "STUDY", "HIST", "UNK"], ["refined_metal", "partial", "intermediate_only", "mine", "none", "unknown"]):
        set_paras(shape(s, f"Legend status label {code}"), [STATUS_STYLE[key][2]])
    for nm in ["Legend head ROLE (marker shape)", "Legend role REC", "Legend role label REC", "Legend role CONV", "Legend role label CONV",
               "Legend role DEP", "Legend role label DEP", "Legend role HOST", "Legend role label HOST", "Legend role CTX", "Legend role label CTX",
               "Legend head LINKS", "Legend link Confirmed material", "Legend link label Confirmed ma", "Legend link Historical test sh", "Legend link label Historical t"]:
        for sh in list(s.shapes):
            if sh.name.startswith(nm):
                delete(sh)
    set_paras(shape(s, "Legend head SITE RECORDS PER COUNTRY"), ["REFINERY RECORDS PER COUNTRY"])
    for sh in s.shapes:
        if sh.name.startswith(("Legend head REFINERY", "Shading swatch", "Shading label")) or sh.name == "Legend head SITE RECORDS PER COUNTRY":
            sh.top -= Inches(1.5)
    tk = [("Where metal is made", f"Refined tellurium comes from {st['refined_metal']} sites in {countries_metal} countries; 7 are in China, which produces about 80% of reported output."),
          ("Intermediates travel", "Many refiners make only copper telluride or TeO₂ and ship it for refining elsewhere, notably in the US, Indonesia, India, Spain and the Philippines."),
          ("Unknown status", f"{st['unknown']} refineries have no public evidence either way, across Europe, Central Asia, Chile, Iran and Africa; worldwide, only about 300 t a year of untapped tellurium is commercially accessible.")]
    for i, (h, t) in enumerate(tk, 1):
        set_paras(shape(s, f"Takeaway {i}"), [[(h, True)], t])

    # 6.9 refineries by region
    reg = {"China": "China", "Japan": "Japan and Korea", "Korea Republic of": "Japan and Korea", "United States of America": "Americas",
           "Canada": "Americas", "Mexico": "Americas", "Chile": "Americas", "Peru": "Americas", "Brazil": "Americas"}
    eu = {"Sweden", "Finland", "Germany", "Belgium", "Bulgaria", "Poland", "Spain", "Serbia", "Austria"}
    cis = {"Russian Federation", "Russia", "Kazakhstan", "Uzbekistan"}
    def region(c):
        if c in reg: return reg[c]
        if c in eu: return "Europe"
        if c in cis: return "Russia and Central Asia"
        if c in ("India", "Indonesia", "Philippines", "Australia", "Iran"): return "Rest of Asia and Australia"
        return "Africa"
    regions = ["China", "Japan and Korea", "Europe", "Russia and Central Asia", "Americas", "Rest of Asia and Australia", "Africa"]
    cnt = Counter((region(r["country"]), r["te_recovery_status"] or "unknown") for r in refs)
    stats = [("refined_metal", "Refined metal", "0A386A"), ("partial", "Partial recovery", "2E75B6"), ("intermediate_only", "Intermediate only", "5B9BD5"),
             ("none", "No recovery", "C9D3E0"), ("unknown", "Unknown", "EDEDED")]
    s = canvas(d, "Refineries by region", "China has the most tellurium-recovering refineries; many others are unknown",
               ["China has 19 recovering plants on record, 7 making refined metal; Japan and Korea have 7.",
                "In the Americas most plants make only intermediates or have unknown status; in Africa only South Africa recovers tellurium.",
                "Europe's refiners (Umicore, Aurubis, Boliden) refine tellurium but publish no tonnage."],
               "SFA (Oxford) refinery register, 10 Dec 2026 (company reports, USGS Minerals Yearbooks, technical literature).",
               note="Counts of refinery and plant records, including aggregate rows. 'Unknown' means no public evidence either way.",
               chart_title="Refinery records by region and tellurium recovery status")
    add_chart(s, "barstack", X, 1.6, W, 4.7, regions, [(lab, [cnt.get((rg, k)) or None for rg in regions]) for k, lab, c in stats],
              colors=[c for k, lab, c in stats], labels=True, legend=True, gap=40)

    # 6.10 untapped
    U = [("PTFI Manyar + PT Smelting (Indonesia)", 40, 170), ("Japan majors (three refiners)", 140, 220),
         ("Each Chinese partial recoverer (Jinguan, Daye and others)", 50, 180), ("Adani Kutch (India)", 21, 52),
         ("Almalyk (Uzbekistan), after expansion", 16, 62), ("Asarco El Paso (US)", 16, 22), ("Olympic Dam (Australia), per 100 kt cathode", 18, 18),
         ("CCR Montreal (Canada), per 100 kt cathode", 17, 17)]
    s = canvas(d, "Untapped tellurium", "Untapped recovery: the largest pool outside China and Japan is at Manyar",
               ["Manyar in Indonesia holds an estimated 40–170 t a year in slimes, with no tellurium circuit disclosed.",
                "Japan's refiners hold 140–220 t but already recover selenium and tellurium together; the gap is economics, not technology.",
                "Chinese plants could each add tens of tonnes by capturing more of what they already treat."],
               "SFA (Oxford) slime-pool estimates by refinery (cathode output × slime fall × Te in slime), confidence D; plant assays where published.",
               note="Contained tellurium in slimes, not recoverable output: best-practice circuits recover 60–90%. Ranges reflect slime grade.",
               chart_title="Tellurium contained in slimes by refinery, estimated range, t Te a year")
    gf = add_chart(s, "barstack", X, 1.6, W, 4.7, [f"{u[0]}: {u[1]}–{u[2]} t" if u[1] != u[2] else f"{u[0]}: ~{u[1]} t" for u in U], [("low", [u[1] for u in U]), ("range", [max(u[2] - u[1], 2) for u in U])],
                   colors=["7FB3E6", NAVY], legend=False, gap=45)
    ser = gf.chart.plots[0].series
    ser[0].format.fill.solid(); ser[0].format.fill.fore_color.rgb = RGBColor.from_string("DCE6F2")


    # 6.11 summary
    s = canvas(d, "Chapter 6 summary", "Supply can grow about 25% by 2035 without new mines, if refiners recover more",
               ["Base supply rises by about 380 t to 2035: over half from China, over a third from new circuits outside China.",
                "No project is committed, and the low case is flat, so growth depends on refiners' choices.",
                "Approved Chinese capacity means refining is not the bottleneck; feed is."],
               f"{SRC}; chapter 6 sources.", chart_title="Key figures")
    stat_cards(s, X, 1.6, W, 1.65, [(f"~{total_supply('2030'):,.0f} t", "Base supply, 2030"), (f"~{total_supply('2035'):,.0f} t", "Base supply, 2035"),
                                    ("+210 t", "China's addition to 2035 (base)"), ("+140 t", "New circuits outside China by 2035 (base)")], big=20)
    add_text(s, X, 3.5, W, 0.25, [[("What to watch", True)]], size=10)
    add_text(s, X, 3.8, W, 2.4, ["Freeport's decision on a tellurium circuit at Manyar.",
                                 "Daye and Jinguan recovery results; Chinese smelter load cuts.",
                                 "Korea Zinc's Crucible construction (2027) and trial operation (2029).",
                                 "Actual output from newly approved Chinese capacity (Vital, Yuguang)."], size=10)
