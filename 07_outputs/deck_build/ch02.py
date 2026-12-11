"""Chapter 2 – Supply today and its history."""
from deck_lib import *
import flow
from data import *

SRC = "SFA (Oxford) tellurium model, 10 Dec 2026"
X, W = 3.24, 9.61
YH = [str(y) for y in range(2011, 2026)]


def hist():
    c = defaultdict(float)
    for r in SUP:
        if r["scenario"] == "actual":
            k = r["country"] or r["region"]
            c[(k, r["year"])] += float(r["output_t"])
    return c


def build(d):
    divider(d, "Chapter 2", "Supply today and its history",
            "Refined tellurium output by country and producer, 2011–2025, and what the official statistics leave out",
            [("World supply, 2011–2025", "World supply history"), ("USGS revisions", "USGS revisions"),
             ("Output is not capacity", "Output and capacity"), ("China's share", "China's share"),
             ("China by producer", "China by producer"), ("Producers outside China", "Producers outside China"),
             ("Korea Zinc: the evidence", "Korea Zinc evidence"), ("Why USGS leaves Korea out", "Why USGS leaves Korea out"),
             ("Which conclusions depend on Korea", "Korea sensitivity"), ("United States", "United States"),
             ("Unquantified producers", "Unquantified producers"), ("China's exports", "China's exports"),
             ("Chapter summary", "Chapter 2 summary")])
    c = hist()
    g = lambda k: [c.get((k, y)) or None for y in YH]

    # 2.1 world supply history
    oth = [sum(c.get((k, y), 0) for k in ("Rest of world", "Bulgaria", "South Africa", "Uzbekistan", "Peru")) or None for y in YH]
    ser = [("China", g("China")), ("Japan", g("Japan")), ("Russia", g("Russian Federation")), ("Canada", g("Canada")),
           ("Sweden (Kankberg)", g("Sweden")), ("Other and unattributed", oth), ("Korea Zinc", g("Republic of Korea")),
           ("Recycling (captive loop)", g("World"))]
    s = canvas(d, "World supply history", "Refined output nearly doubled since 2018 to about 1,000 t; China made the rise",
               ["On the USGS basis, refined output rose from about 300–550 t a year in 2011–18 to about 1,000 t in 2025.",
                "Almost all of the rise came from China, whose estimate grew from about 300 t to 800 t.",
                "Adding Korea Zinc (from 2022) and First Solar's recycling loop (from 2024) gives about 1,420 t in 2025."],
               f"{SRC}, history; USGS Minerals Yearbooks (China 2023 volume) and Mineral Commodity Summaries 2012–2026; Korea Zinc reports; "
               "First Solar filings.",
               note="Gaps are years with no published figure: USGS withholds or omits some countries in some years (Canada 2021–24, Japan "
                    "2023–24), so those tonnes sit in 'other and unattributed' or are missing. Korea Zinc and recycling have no sourced "
                    "figure before 2022 and 2024.",
               chart_title="Identified tellurium supply by country, 2011–2025, t Te")
    add_chart(s, "colstack", X, 1.6, W, 4.7, YH, ser, colors=["D62D20", "E0A100", "6B7280", "7FB3E6", "7B4FA0", "C9CED6", "1565C0", "2E9E5B"],
              legend=True, gap=40)

    # 2.2 USGS revisions
    first = {"2016": 280, "2017": 280, "2018": 300, "2019": 290, "2020": 300, "2021": 340, "2022": 340, "2023": 430, "2024": 750, "2025": 800}
    last = {"2016": 280, "2017": 290, "2018": 280, "2019": 325, "2020": 330, "2021": 330, "2022": 380, "2023": 725, "2024": 750, "2025": 800}
    yy = list(first)
    s = canvas(d, "USGS revisions", "USGS has revised China upward: each edition tells a different history",
               ["USGS first estimated China's 2023 output at 430 t, then revised it to 725 t a year later.",
                "The 2023 USGS Minerals Yearbook for China lifted 2019–2022 by 130–310 t a year; the model uses this revision.",
                "Older editions therefore understate both China's output and its share; never mix editions in one series."],
               "USGS Mineral Commodity Summaries 2018–2026 (S8501–S8509, S0001); USGS Minerals Yearbook vol. III, China 2023 (S0079); "
               f"{SRC}.",
               note="First estimate = the value in the first edition that reports that year; latest MCS = the most recent edition. "
                    "Minerals Yearbook values are the model's history from 2019. 2024–2025 are from MCS 2026 only.",
               chart_title="China refined tellurium output by source and edition, t Te")
    myb = {y: c.get(("China", y)) for y in yy}
    add_chart(s, "col", X, 1.6, W, 4.7, yy, [("First MCS estimate", [first[y] for y in yy]), ("Latest MCS estimate", [last[y] for y in yy]),
                                             ("Model history (Minerals Yearbook revision)", [myb[y] for y in yy])],
              colors=["C9D3E0", "7FB3E6", NAVY], labels=True, legend=True, gap=60, overlap=-5, font_size=8)

    # 2.3 output vs capacity
    cap = [("China", 800, 1000), ("Japan", 61, 75), ("Russia", 67, 80), ("Sweden", 48, 50), ("Canada", 28, 30),
           ("Uzbekistan", 18, 50), ("South Africa", 5, 10), ("Bulgaria", 1, 5)]
    s = canvas(d, "Output and capacity", "Production is not capacity: about 1,000 t of output against 1,300 t of capacity",
               ["USGS puts 2025 refinery capacity at about 1,300 t against output of about 1,000 t (77% use).",
                "China runs at about 80% of its 1,000 t; Uzbekistan uses only about a third of its 50 t.",
                "Some published compilations report capacity as output; this report never does."],
               "USGS Mineral Commodity Summaries 2026, World Refinery Production and Capacity table (S0001).",
               note="Capacity is USGS's estimate of refinery capacity, not a company figure. Korea Zinc (215 t output; 200 t capacity in USGS "
                    "Minerals Yearbook) and the United States (withheld) are not in the USGS table.",
               chart_title="Refined tellurium output and capacity by country, 2025, t Te")
    add_chart(s, "bar", X, 1.6, 6.2, 4.7, [k for k, o, cp in cap], [("Output 2025", [o for k, o, cp in cap]), ("Capacity", [cp for k, o, cp in cap])],
              colors=[NAVY, "C9D3E0"], labels=True, legend=True, gap=50, overlap=-10)
    stat_cards(s, 9.65, 1.6, 3.2, 4.7, [("~1,000 t", "World refinery output, 2025 (USGS, rounded)"),
                                         ("~1,300 t", "World refinery capacity (USGS)"), ("77%", "Implied capacity use")], cols=1, big=20)

    # 2.4 China share
    share = []
    for y in YH:
        usgs = sum(v for (k, yr), v in c.items() if yr == y and k not in ("Republic of Korea", "World"))
        share.append(round(100 * c.get(("China", y), 0) / usgs, 1) if usgs and c.get(("China", y)) else None)
    s = canvas(d, "China's share", "China's share rose to about 80% of reported refined output",
               ["China's share of reported refined output fell to about 56% in 2018, then rose to about 78% by 2025.",
                "Including Korea Zinc and recycling, China's share of identified supply is about 56%.",
                "Whichever basis is used, one country decides how much tellurium the world refines."],
               f"{SRC}, history; USGS MCS 2026 (China 80% of estimated global production, 2025).",
               note="USGS basis = country lines in the USGS refinery table (excluding Korea and recycling). Years with withheld countries "
                    "(2021–2024) slightly overstate China's share.",
               chart_title="China's share of refined tellurium output, %")
    idshare = [round(100 * c.get(("China", y), 0) / sum(v for (k, yr), v in c.items() if yr == y), 1) if c.get(("China", y)) else None for y in YH]
    add_chart(s, "line", X, 1.6, W, 4.7, YH, [("Share of USGS-basis output", share), ("Share of identified supply (incl. Korea, recycling)", idshare)],
              colors=["D62D20", NAVY], labels=False, legend=True, fmt='0"%"', axis_min=0, axis_max=100, line_styles=[None, "dash"])

    # 2.5 China by producer
    s = canvas(d, "China by producer", "Copper refiners make nearly all of China's ~800 t; one group reports 148 t",
               ["Jiangxi Copper reported 148 t in 2025, about 19% of USGS's China estimate.",
                "Four named plants reported about 290 t in 2024; the other ~460 t has no named producer.",
                "Most named producers are copper groups; Hunan Silver and Zhuzhou treat lead and zinc residues."],
               "Company annual and interim reports (S3030, S8737, S8723); press and local reports (S8628, S8740, S8734, S8731, grade B–C); USGS MCS 2026 (S0001).",
               note="2024, the latest year with several named figures. Humon (Hengbang) 2024 figure is from a press feature (grade C). Hunan Silver "
                    "(61 t in 2023) and Tongling (59 t in 2023) did not publish 2024 figures, so they sit in the remainder.",
               chart_title="China refined tellurium output by named producer, 2024, t Te")
    cats = ["Jiangxi Copper", "Shandong Humon", "Yunnan Copper", "Daye Nonferrous", "Not attributed to a named plant"]
    vals = [125, 70, 61, 33, 461]
    add_chart(s, "bar", X, 1.6, W, 4.7, cats, [("2024", vals)], colors=[NAVY], labels=True, legend=False, gap=45)

    # 2.6 outside China
    s = canvas(d, "Producers outside China", "Outside China and Korea, output rose from ~100 t a year to about 230 t in 2025",
               ["Japan (about 60–75 t) and Russia (about 65–70 t) are the largest refiners outside China and Korea.",
                "Canada (5N Plus, refining US copper telluride) and Uzbekistan add 20–50 t each; Kankberg adds about 45 t in concentrate.",
                "None of these countries has announced a large expansion; their output tracks copper refining."],
               f"{SRC}, history (USGS MCS and Minerals Yearbooks); Boliden reports.",
               note="Gaps are withheld or unpublished years. Sweden is tellurium in concentrate from Kankberg, refined elsewhere.",
               chart_title="Refined tellurium output outside China and Korea, t Te")
    add_chart(s, "line", X, 1.6, W, 4.7, YH, [("Japan", g("Japan")), ("Russia", g("Russian Federation")), ("Sweden (Kankberg)", g("Sweden")),
                                             ("Canada", g("Canada")), ("Uzbekistan", g("Uzbekistan"))],
              colors=["E0A100", "6B7280", "7B4FA0", "7FB3E6", "2E9E5B"], legend=True)

    # 2.7 Korea evidence
    s = canvas(d, "Korea Zinc evidence", "Korea Zinc makes 133–215 t a year, outside every official world total",
               ["Korea Zinc's own reports give 133 t (2022), 176 t (2023) and 215 t (2024) of tellurium.",
                "Earlier press and company statements gave 100–200 t a year; we use the company-reported annual figures.",
                "That makes Korea the second-largest producer, about as large as all other non-Chinese producers combined."],
               "Korea Zinc Sustainability Report 2022 (S8001), Company Profile 2024 (S8003) and 2025 (S8002, S8004); Korea Zinc releases (S8559, S8560); "
               "press (S8557, S8558, S8561, S8556); USGS (S0001, S8554); SCRREEN factsheet (S8524); trade data (S8799).",
               note="Grades: B = company document; C = press or secondary. The model uses 215 t for 2024 and 2025 and holds it in the base case.")
    T = [["Ref.", "Source", "Date", "What it says", "Value, t Te", "Basis", "Conf."],
         ["K13", "Sustainability Report 2022", "Jun 2023", "Production volume 2022", "133", "Company report", "B"],
         ["K14", "Company Profile 2024", "Sep 2024", "Tellurium, 2023 basis", "176", "Company report", "B"],
         ["K15", "Company Profile 2025", "Jul 2025", "Production volume as of 2024", "215", "Company report", "B"],
         ["K01–K02", "Company releases", "Feb 2025", "Onsan produces 100–200 t a year", "100–200", "Company statement", "B"],
         ["K03–K06", "Press reports", "2024–25", "120–170, 176 or 200 t a year", "120–200", "Press", "C"],
         ["K07", "Press (product portfolio)", "Apr 2026", "Onsan portfolio includes 215 t", "215", "Press", "C"],
         ["K08", "USGS Minerals Yearbook", "2024 data", "Refinery capacity", "200 (capacity)", "Capacity", "A–C"],
         ["K09", "EU SCRREEN factsheet", "undated", "South Korea ~27% of 806 t processed", "~218", "Derived share", "C"],
         ["K10", "Trade data (OEC)", "2022", "HS 280450 exports US$8.1m", "≤115", "Upper bound", "C"],
         ["K12", "LS MnM (Onsan Cu)", "2024–25", "Separate 50 t capacity, no output", "50 (capacity)", "Capacity", "A/C"]]
    add_table(s, X, 1.4, [0.7, 1.9, 0.8, 2.75, 1.1, 1.35, 0.5], T, size=8.5, row_h=0.42, align_right_from=99, center_cols=(6,),
              bold_rows=(1, 2, 3), shade_rows=(3,))

    # 2.8 why USGS leaves Korea out
    s = canvas(d, "Why USGS leaves Korea out", "USGS leaves Korea out because it cannot estimate it, not because it is small",
               ["USGS MCS 2026 lists Korea among eight countries that 'may have produced' refined tellurium but were not estimated.",
                "Korea Zinc reports tellurium only in profiles and sustainability reports, not in its production tables.",
                "Independent checks agree on scale: an EU factsheet implies ~218 t; trade data cap 2022 exports near 115 t."],
               "USGS MCS 2026 footnote 8 (S0001); Korea Zinc reports (S8001–S8004); SCRREEN (S8524); OEC trade data (S8799).",
               note="Bars show each estimate on its own basis. Capacity and trade figures are bounds, not output. The trade bound uses "
                    "the 2022 average export value (US$70/kg) and covers exports only, not domestic use.",
               chart_title="Korean tellurium output by evidence type, t Te")
    cats = ["Company report 2022", "Company report 2023", "Company report 2024", "Company statement (range high)",
            "USGS capacity", "EU SCRREEN share (derived)", "Trade data bound, 2022 exports"]
    add_chart(s, "bar", X, 1.6, W, 4.7, cats, [("t Te", [133, 176, 215, 200, 200, 218, 115])],
              colors=[NAVY], labels=True, legend=False, gap=45)

    # 2.9 Korea sensitivity
    K = R("04_research/WP8_integration/supporting_korea_sensitivity.csv")
    kv = {(r["year"], r["scenario"], r["korea_t"]): float(r["balance_t"]) for r in K}
    lev = ["0", "133", "150", "175", "200", "215"]
    labs = ["Left out (0 t)", "133 t (2022)", "150 t", "175 t (low case)", "200 t (capacity)", "215 t (base)"]
    s = canvas(d, "Korea sensitivity", "Korea Zinc decides whether 2025–2030 is in surplus or deficit",
               ["Without Korea, 2025 shows a deficit of about 110 t; with 215 t, a surplus of about 100 t.",
                "In 2027 the balance is negative at every Korea level; by 2030 any level above zero gives a surplus.",
                "By 2035 the surplus holds even with Korea left out (+236 t), so long-run conclusions do not depend on it."],
               f"{SRC}, Korea sensitivity (balance with Korea Zinc output set to each level, all else base case).",
               note="Balance = identified supply minus identified demand. 2025 is the estimated actual; later years are the base case.",
               chart_title="Supply–demand balance at different Korea Zinc output levels, t Te")
    yrs = [("2025", "actual"), ("2027", "base"), ("2030", "base"), ("2035", "base")]
    add_chart(s, "col", X, 1.6, W, 4.7, [y for y, _ in yrs], [(labs[i], [kv[(y, sc_, l)] for y, sc_ in yrs]) for i, l in enumerate(lev)],
              colors=["D62D20", "F2A27A", "F9C74F", "7FB3E6", "1565C0", NAVY], labels=True, fmt="+#,##0;−#,##0", legend=True, gap=50)

    # 2.10 United States
    s = canvas(d, "United States", "The United States produces copper telluride, but its output is withheld",
               ["Rio Tinto's Kennecott built a US$2.9m circuit in 2022 to make about 20 t a year of tellurium as copper telluride.",
                "Asarco's Amarillo refinery also made copper telluride but has been idle since 2019; USGS withholds US output.",
                "Kennecott's copper telluride goes to 5N Plus for refining, so its tonnes may already sit in Canada's line."],
               "Rio Tinto releases (May 2022, Apr 2023, Jan 2026); Rio Tinto Q4 2025 operations review; USGS MCS 2026 (S0001); "
               "5N Plus Annual Information Form 2025; S8572.",
               note="Design figures are capacity, not output, and are not added to supply. Kennecott's refined copper fell 31% in 2025, "
                    "so tellurium output was probably below design.")
    stat_cards(s, X, 1.4, W, 1.4, [("~20 t/yr", "Kennecott copper telluride circuit design (Te content), commissioned 2022"),
                                    ("~3%", "Rio Tinto's own estimate of its share of global supply (2023)"),
                                    ("W", "USGS: US output withheld to avoid disclosing company data"),
                                    ("Idle", "Asarco Amarillo copper refinery since 2019")], big=18)
    add_text(s, X, 3.1, W, 0.25, [[("How US tellurium moves", True)]], size=10)
    chain(s, X, 3.45, W, 1.55, stages=["host", "recovery", "purify", "market"], steps=[("Kennecott smelter and refinery (Utah)", "Anode slime", ["Rio Tinto; copper output down 31% in 2025"]),
                              ("Tellurium circuit", "Cu₂Te cake (~50% Te)", ["US$2.9m circuit; ~20 t/yr Te design"]),
                              ("Refining (Canada)", "Refined Te, 5N–6N", ["5N Plus, Montreal and Trail"]),
                              ("Customers", "CdTe and other compounds", ["Rio Tinto: Kennecott tellurium is primarily supplied to First Solar, via 5N Plus"])], head_h=0.5)
    import flow
    flow.stage_legend(s, X, 5.2, ["host", "recovery", "purify", "market"])

    # 2.11 unquantified producers
    BR = R("04_research/WP8_integration/supporting_coverage_bridge.csv")
    s = canvas(d, "Unquantified producers", "Belgium, Germany, the Philippines and others make tellurium no one counts",
               ["USGS names eight countries that may refine tellurium but gives no estimate: Australia, Belgium, Chile, Germany, India, Indonesia, Korea and the Philippines.",
                "Umicore (Belgium) has 150 t of stated capacity and LS MnM (Korea) 50 t; neither publishes output.",
                "Missing producers mean identified supply is a floor, not a ceiling."],
               "USGS MCS 2026 footnote 8 (S0001); Umicore (S8544, S8543); Aurubis (S8549); LS MnM (S8554, S8555); PASAR (S8565); Rio Tinto (S8572).",
               note="Capacities are upper bounds, not output, and are not added to any total. Some of their feed (slimes, Cu₂Te) may "
                    "come from refineries already counted elsewhere.")
    T = [["Producer or country", "What is known", "Upper bound", "Conf."]]
    for r in BR:
        if r["side"] == "supply":
            ub = f"{float(r['upper_t']):,.0f} t ({r['upper_basis']})" if r["upper_t"] else "not known"
            T.append([r["item"], r["what_is_known"], ub, r["confidence"]])
    add_table(s, X, 1.4, [2.6, 4.9, 1.5, 0.6], T, size=9, row_h=0.6, align_right_from=99, center_cols=(3,))

    # 2.12 China's exports
    s = canvas(d, "China's exports", "China's tellurium leaves as CdTe; exports fell 81% under licensing in 2025",
               ["China exported about 1,215 t of CdTe in 2024 (about 650 t of contained tellurium), mostly to Malaysia, Vietnam and India.",
                "Export licensing from February 2025 cut January–May exports to 88 t, from 468 t a year earlier, and none went to the US.",
                "By early 2026 exports had recovered to 48–80 t a month, still below the 2024 rate of about 100 t a month."],
               "Chinese customs data via Jiemian, Gelonghui (S0037, S0038), Argus free news (S0035), SMM (S0039); MOFCOM Announcement No. 10 of 2025.",
               note="Gross weight of CdTe (53.2% Te). Data are customs figures reported by news outlets (grade C); the full customs series "
                    "is paywalled. China's tellurium metal exports were not found in free sources (gap G006).",
               chart_title="China's CdTe exports, t gross")
    add_chart(s, "col", X, 1.6, 4.6, 4.6, ["2022", "2023", "2024"], [("CdTe exports", [685, 1201, 1215])], colors=[NAVY], labels=True, legend=False, gap=50)
    add_text(s, 8.1, 1.3, 4.7, 0.25, [[("Effect of export licensing", True), ("   t gross", False)]], size=9)
    add_chart(s, "col", 8.1, 1.6, 4.7, 4.6, ["Jan–May 2024", "Jan–May 2025", "Feb 2026", "Mar 2026", "Apr 2026"],
              [("CdTe exports", [468, 88, 48, 64, 80])], colors=["7FB3E6"], labels=True, legend=False, gap=50)

    # 2.13 summary
    s = canvas(d, "Chapter 2 summary", "Supply is about 1,420 t with Korea and recycling; most of it is estimated",
               ["China dominates refined output, but its figures are estimates that USGS has revised by up to 300 t.",
                "Korea Zinc is the largest producer outside China and sits outside every official total.",
                "Several refiners publish nothing, so identified supply is a floor."],
               f"{SRC}; chapter 2 sources.", chart_title="Key figures, 2025")
    stat_cards(s, X, 1.6, W, 1.65, [("~1,000 t", "USGS world refinery output (rounded)"), ("~800 t", "China (USGS estimate), ~80% of the USGS total"),
                                    ("215 t", "Korea Zinc, company-reported (2024), outside USGS"), ("~180 t", "Recycling, almost all First Solar's own loop")], big=20)
    add_text(s, X, 3.5, W, 0.25, [[("Biggest unknowns", True)]], size=10)
    add_text(s, X, 3.8, W, 2.4, ["Which Chinese plants make the ~460 t not attributed to a named producer.",
                                 "Output of Umicore, Aurubis, LS MnM and US copper telluride circuits.",
                                 "Whether Korea Zinc's 215 t includes tellurium refined from purchased residues already counted elsewhere.",
                                 "China's tellurium metal exports, which are not available from free sources."], size=10)
