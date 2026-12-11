"""Chapters 11 (industry participants) and 12 (commercial opportunities and conclusions)."""
from deck_lib import *
import flow
from data import *

SRC = "SFA (Oxford) tellurium model, 10 Dec 2026"
X, W = 3.24, 9.61
WP9 = "04_research/WP9_conclusions/"


def ch11(d):
    divider(d, "Chapter 11", "Industry participants",
            "Who refines, converts, buys and recycles tellurium, and how they are linked",
            [("The chain outside China", "The chain outside China"), ("Chinese producers", "Chinese producers"),
             ("Refiners and high-purity producers outside China", "Refiners outside China"), ("Recyclers and compound makers", "Recyclers and compound makers"),
             ("Supply relationships", "Supply relationships"), ("Chapter summary", "Chapter 11 summary")])

    s = canvas(d, "The chain outside China", "Outside China the chain is a thin loop: Kennecott → 5N Plus → First Solar",
               ["Rio Tinto's Kennecott makes copper telluride, which 5N Plus refines in Canada and turns into CdTe for First Solar.",
                "5N Plus's First Solar contracts were renewed in 2022 and 2024 and expanded in 2025 (CdTe +33% for 2025–26, +25% for 2027–28).",
                "First Solar's scrap goes to an unnamed refiner and back; Korea Zinc's Crucible plans to add US tellurium from 2029."],
               "Rio Tinto releases (2022, Jan 2026); 5N Plus releases and AIF 2025; First Solar CR Reports; Korea Zinc US smelter investment (S8005).",
               note="Contract volumes are published only as percentage changes; no tonnages are public.")
    chain(s, X, 1.5, W, 1.5, stages=["recovery", "purify", "market", "recovery"], steps=[("Rio Tinto Kennecott (Utah)", "Cu₂Te, ~20 t/yr design", ["Circuit built 2022 for US$2.9m"]),
                              ("5N Plus (Montreal, Canada)", "Refined Te; 5N–6N; CdTe", ["Also refines recyclables; competitors Umicore, Vital"]),
                              ("First Solar (US, India, Asia)", "CdTe modules, 16.1 GW in 2025", ["Supply contracts in two-year blocks to 2028"]),
                              ("Unnamed refiner", "Recovered semiconductor material", ["Refined and returned to First Solar (captive loop)"])], head_h=0.5)
    import flow
    flow.stage_legend(s, X, 3.15, ["recovery", "purify", "market"])
    T = [["Other links outside China", "What is known"],
         ["Fenix Advanced Materials → PyroDelta / First Tellurium", "6N–7N tellurium supply agreement (Oct 2025) for thermoelectric generators"],
         ["Korea Zinc Crucible (Tennessee)", "110 t/yr tellurium planned; US government equity; phased operation from 2029"],
         ["Freeport El Paso, Asarco Amarillo", "Copper telluride or semi-refined tellurium exported to unnamed buyers (Amarillo idle)"],
         ["PT Smelting → Mitsubishi Materials", "Slime sales (~150 t a year) ended when slimes stayed in Indonesia (2024–25)"]]
    add_table(s, X, 3.6, [3.8, 5.8], T, size=9, row_h=0.38, align_right_from=99)

    s = canvas(d, "Chinese producers", "Chinese producers are by-product refiners plus high-purity specialists",
               ["Copper groups (Jiangxi, Tongling, Yunnan, Daye, Jinchuan, Zijin) recover tellurium from their own slimes.",
                "Lead–zinc and residue processors in Hunan (Yongxing, Chenzhou) toll-refine sludges and crude oxide.",
                "Specialists (Vital, Hengbang, Shimian, Jinrun) purify to 5N–7N and make CdTe and other compounds."],
               "SFA (Oxford) participant register; company reports; Chinese EIA notices and local press (grades B–D).",
               note="Capacities are company claims or permits, not output. Output figures are the latest published (see 'Supply by named producer').")
    T = [["Company", "Role", "Tellurium activity", "Latest figure"],
         ["Jiangxi Copper (Guixi)", "Copper refiner", "4N 'JCC' brand; parent of Hengbang (36.5%)", "148 t (2025, A)"],
         ["Shandong Humon (Hengbang)", "Refiner, high purity", "7N tellurium and bismuth for thermoelectrics", "70 t (2024, C); 7N 20 t/yr claim"],
         ["Tongling Nonferrous", "Copper refiner", "Refined tellurium incl. 6N; Jinguan Cu₂Te", "59 t (2023, C)"],
         ["Yunnan Copper (Chinalco)", "Copper refiner", "Tellurium powder; Southwest Copper Kaldo circuit", "61 t (2024, B)"],
         ["Daye Nonferrous", "Copper refiner", "4N line; 36–45 t target 2026", "34 t (2025, B–C)"],
         ["Hunan Silver", "Lead–silver refiner", "Refined tellurium", "61 t (2023, B)"],
         ["Vital Materials", "High-purity, compounds", "Te 99.5% to 7N; CdTe 5N/6N; 1,000 t/yr renovation approval (D)", "300–350 t (c.2015, D)"],
         ["Baiyin, Jinlong, Shimian Kuoshan, Yongxing firms", "Refiners and toll processors", "New 4N lines and plans (50–100 t/yr each)", "Capacity only"]]
    add_table(s, X, 1.4, [2.3, 1.6, 3.6, 2.1], T, size=9, row_h=0.5, align_right_from=99)

    s = canvas(d, "Refiners outside China", "Outside China, only a few refiners make metal and fewer still make high purity",
               ["Japan's copper majors (Mitsubishi, JX, Sumitomo) and Russia's UMMC make refined tellurium or TeO₂.",
                "5N Plus and Fenix (Canada) are the only producers outside China evidenced at 6N or better.",
                "Umicore, Aurubis and LS MnM refine tellurium but publish no tonnage; Korea Zinc publishes only totals."],
               "SFA (Oxford) participant register; company reports; USGS MCS 2026 country figures.",
               note="Country output from USGS where companies publish nothing (Japan 61 t, Russia 67 t, Uzbekistan 18 t, Canada 28 t, South Africa 5 t, 2025).")
    T = [["Company", "Country", "Tellurium activity", "Highest grade", "Output basis"],
         ["Korea Zinc (Onsan)", "Korea", "By-product of lead–zinc smelting", "Not disclosed", "215 t (company, 2024)"],
         ["Mitsubishi, JX, Sumitomo, Dowa", "Japan", "Refined Te, TeO₂; Se+Te combined at JX", "4N", "Japan 61 t (USGS)"],
         ["UMMC (Uralelektromed)", "Russia", "Refined tellurium", "Not known", "Russia 67 t (USGS)"],
         ["5N Plus", "Canada", "Refines Kennecott Cu₂Te and recyclables", "5N–6N+", "Canada 28 t (USGS)"],
         ["Fenix Advanced Materials", "Canada", "Purification to 6N–7N (GDMS)", "7N", "Not disclosed"],
         ["Umicore (Hoboken)", "Belgium", "Refines purchased slimes and residues", "Not known", "150 t capacity; no output"],
         ["Aurubis", "Germany", "Tellurium listed as a product", "Not known", "Not disclosed"],
         ["LS MnM (Onsan)", "Korea", "Refined granules 99.99%; 66% of PRM Chile", "4N", "50 t capacity; no output"],
         ["Almalyk MMC", "Uzbekistan", "Refined tellurium; new smelter", "Not known", "Uzbekistan 18 t (USGS)"],
         ["Boliden (Kankberg)", "Sweden", "Tellurium in concentrate", "Intermediate", "48 t (company, 2025)"]]
    add_table(s, X, 1.35, [2.2, 1.0, 3.0, 1.2, 2.2], T, size=8.5, row_h=0.43, align_right_from=99)

    s = canvas(d, "Recyclers and compound makers", "Compound makers and recyclers are few, and the largest serve one customer",
               ["5N Plus and Vital make most CdTe for solar; both also recycle CdTe-bearing scrap.",
                "First Solar runs its own module and scrap recycling, with third-party refining of the recovered material.",
                "Other recyclers (SOLARCYCLE, LuxChemtech) are at pilot scale."],
               "First Solar CR Reports; 5N Plus AIF; Vital Thin Film Materials datasheet; IEA-PVPS T12-32:2026; company websites.",
               note="Thermoelectric module makers (Ferrotec, Coherent, Laird, KELK, Fuxin) and detector makers (Redlen/Canon, Kromek, Siemens) are buyers of 5N–7N tellurium.")
    T = [["Company", "Country", "Role", "Status"],
         ["5N Plus", "Canada, Germany", "CdTe synthesis; refining of CdTe-bearing residues", "Commercial"],
         ["Vital Materials / Vital Thin Film", "China, Belgium", "CdTe 5N/6N; closed-loop recycling of Cd and Te wastes", "Commercial"],
         ["First Solar", "US, India, Malaysia, Vietnam, Germany", "Module and scrap recycling to unrefined semiconductor material", "Commercial"],
         ["SOLARCYCLE", "United States", "Thin-film CdTe recycling", "Pilot"],
         ["LuxChemtech (PHOTORAMA)", "Germany", "Delamination, leaching, electrowinning", "Pilot (ended Apr 2025)"],
         ["Yongxing Hesheng, Hunan Jinrun", "China", "Recycling and refining of tellurium residues", "Commercial (claims)"]]
    add_table(s, X, 1.4, [2.6, 2.3, 3.4, 1.3], T, size=9.5, row_h=0.5, align_right_from=99)

    REL = R("05_data/clean/relationships.csv")
    nb = sum(1 for r in REL if r["binding"] == "yes")
    nv = sum(1 for r in REL if r["volume_t"])
    s = canvas(d, "Supply relationships", "Almost no binding offtake volumes are public",
               [f"Of {len(REL)} supply relationships on record, {nb} are known to be binding and only {nv} gives a tonnage.",
                "Contracts are disclosed as percentage changes (5N Plus–First Solar) or not at all.",
                "Chinese tolling links (sludges, crude oxide) show how residues move between Chinese processors."],
               "SFA (Oxford) relationships register (company releases, filings, EIA notices, press).",
               note="Binding = a disclosed contract. 'Unknown' means the nature of the agreement is not public.")
    T = [["Supplier", "Buyer", "Product", "Agreement", "Binding"]]
    pick = [r for r in REL if r["relationship_id"] in ("RL7001", "RL7002", "RL7004", "RL7005", "RL4A01", "RL4A03", "RL8501", "RL8503", "RL8504", "RL4A05", "RL7012")]
    for r in pick:
        T.append([r["supplier"].split("(")[0].strip()[:34], r["buyer"].split("(")[0].strip()[:34], r["product"][:34], r["agreement"][:40], r["binding"].capitalize()])
    add_table(s, X, 1.35, [2.2, 2.2, 2.1, 2.4, 0.7], T, size=8.5, row_h=0.4, align_right_from=99)

    s = canvas(d, "Chapter 11 summary", "A few firms control the tellurium chain outside China, and they publish little",
               ["The non-Chinese chain runs through 5N Plus to First Solar; Korea Zinc stands apart and sells to unnamed buyers.",
                "China has many refiners and specialists, with new capacity approved.",
                "Partners for new projects are mostly copper refiners with untreated slimes and high-purity converters."],
               "SFA (Oxford) participant and relationship registers; chapter 11 sources.", chart_title="Key figures")
    stat_cards(s, X, 1.6, W, 1.65, [("147", "Companies and organisations on record"), (f"{len(REL)}", "Supply relationships on record"),
                                    (f"{nv}", "Relationship with a published tonnage"), ("2", "Producers outside China at 6N or better")], big=20)
    add_text(s, X, 3.5, W, 0.25, [[("Biggest unknowns", True)]], size=10)
    add_text(s, X, 3.8, W, 2.4, ["Who refines First Solar's recovered material.", "Korea Zinc's tellurium customers and product grade.",
                                 "Tonnages under any supply contract.", "Output of Umicore, Aurubis, LS MnM and the Japanese majors by company."], size=10)


def ch12(d):
    divider(d, "Chapter 12", "Commercial opportunities and conclusions",
            "Eight ways to add tellurium supply, four refinery cases, regions and partners, conclusions and next steps",
            [("Eight opportunities", "Eight opportunities"), ("Scores", "Opportunity scores"), ("Four refinery cases", "Four refinery cases"),
             ("Case 1: Manyar", "Case 1: Manyar"), ("Case 2: Kennecott", "Case 2: Kennecott"), ("Case 3: Daye", "Case 3: Daye"),
             ("Case 4: PRM Chile", "Case 4: PRM Chile"), ("Margins by price", "Margins by price"), ("High-purity conversion", "High-purity conversion"),
             ("A refining hub", "A refining hub"), ("Why the others rank lower", "Lower-ranked opportunities"), ("Regions and partners", "Regions and partners"),
             ("Conclusions", "Conclusions"), ("Next steps", "Next steps")])
    ops = [("High-purity", "High-purity conversion and compounds"), ("New circuits", "New circuits at refineries"), ("Existing slimes", "More recovery from existing slimes"),
           ("Hub", "Hub refining intermediates"), ("CdTe recycling", "CdTe recycling (toll refining)"), ("Standalone", "Standalone slime processor"),
           ("Primary mines", "Primary tellurium mines"), ("Tailings", "Tailings and mine waste")]
    S = R(WP9 + "WP9_opportunity_scores.csv")
    sc_ = defaultdict(dict)
    for r in S:
        sc_[r["opportunity"]][r["criterion"]] = r["score"]
    wts = {"technical_feasibility": 0.2, "commercial_attractiveness": 0.3, "time_to_market": 0.15, "scalability": 0.15, "strategic_importance": 0.2}
    def wscore(o):
        v = sc_[o]
        if any(v.get(k) in ("", None) for k in wts):
            return None
        return sum(float(v[k]) * w for k, w in wts.items())

    s = canvas(d, "Eight opportunities", "Eight ways to add tellurium supply, assessed against the same gates",
               ["Each opportunity was tested for feed, permits, product eligibility, capacity, technology, cost, margin, offtake, financing and timing.",
                "Margins are shown at US$40, 75, 105 and 200/kg so readers can apply their own price view.",
                "Only three types pass the gates in the base case, and only on stated conditions."],
               "SFA (Oxford) opportunity assessment, Dec 2026 (confidence D for costs and margins).",
               note="Verdicts are for a new entrant or investor outside China, merchant view, base case unless stated.")
    T = [["Opportunity", "What it is", "Verdict"],
         ["High-purity conversion and compounds", "Purify 4N to 5N–7N or make CdTe/CZT outside China", "Yes, if qualified with buyers"],
         ["New circuits at refineries", "Add copper telluride or TeO₂ recovery where none exists (Manyar, Adani)", "Yes, intermediate-only; conditions"],
         ["More recovery from existing slimes", "Raise capture where tellurium is already recovered (mostly China)", "For incumbents; little access"],
         ["Hub refining intermediates", "Refine Cu₂Te/TeO₂ from several refineries in North America", "Yes, if payables and permits work"],
         ["CdTe recycling (toll refining)", "Refine First Solar's recovered material", "Only if First Solar re-tenders"],
         ["Standalone slime processor", "Buy and treat slimes without a refinery host", "Needs the high case"],
         ["Primary tellurium mines", "Mine tellurium-rich ores (Deer Horn and others)", "Not supported"],
         ["Tailings and mine waste", "Recover tellurium from tailings", "Not assessable (no data)"]]
    add_table(s, X, 1.4, [2.9, 4.4, 2.3], T, size=9.5, row_h=0.5, align_right_from=99)

    ranked = sorted([(o, n, wscore(o)) for o, n in ops], key=lambda t: -(t[2] or 0))
    s = canvas(d, "Opportunity scores", "High-purity conversion, new circuits and slime recovery rank top; mines last",
               ["High-purity conversion scores 3.55 out of 5, mainly on strategic importance and margin.",
                "New circuits (3.40) and existing slimes (3.35) follow; a hub scores 3.20.",
                "Primary mines score 1.55; tailings cannot be scored without grade or tonnage data."],
               "SFA (Oxford) opportunity scoring. Weights: technical 0.20, commercial 0.30, time to market 0.15, scalability 0.15, strategic 0.20.",
               note="Scores 1 (poor) to 5 (strong); judgement-based (confidence C–D). Commercial weight is highest because a surplus market makes margin the binding test.",
               chart_title="Weighted opportunity score, out of 5")
    add_chart(s, "bar", X, 1.6, 4.6, 4.7, [n for o, n, v in ranked if v], [("Score", [round(v, 2) for o, n, v in ranked if v])],
              colors=[NAVY], labels=True, fmt="0.00", legend=False, gap=40, axis_max=5)
    hdr = ["Opportunity", "Tech.", "Comm.", "Time", "Scale", "Strat."]
    short = {"High-purity": "High-purity conversion", "New circuits": "New circuits", "Existing slimes": "Existing slimes", "Hub": "Hub",
             "CdTe recycling": "CdTe recycling", "Standalone": "Standalone processor", "Primary mines": "Primary mines", "Tailings": "Tailings"}
    rows = [[short[o]] + [sc_[o].get(k) or "–" for k in wts] for o, n in ops]
    gf = add_table(s, 8.0, 1.6, [2.15, 0.53, 0.53, 0.53, 0.53, 0.53], [hdr] + rows, size=8, row_h=0.42, align_right_from=99, center_cols=(1, 2, 3, 4, 5))
    shade = {"5": "0A386A", "4": "2E75B6", "3": "9DC3E6", "2": "DCE6F2", "1": "F2F2F2"}
    for i, rw in enumerate(rows, 1):
        for j in range(1, 6):
            v = rw[j]
            if v in shade:
                cell = gf.table.cell(i, j); cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor.from_string(shade[v])
                tcPr = cell._tc.get_or_add_tcPr()
                for f_ in [e for e in tcPr if e.tag in (q(A, "solidFill"), q(A, "noFill"))]:
                    tcPr.remove(f_); tcPr.append(f_)
                if v in ("5", "4"):
                    for r_ in cell.text_frame.paragraphs[0].runs:
                        r_.font.color.rgb = RGBColor(255, 255, 255)

    cases = [("Manyar (Indonesia)", "New 4N circuit at PTFI's refinery", "50 t 4N (16–130)", "US$12m", "~US$74–80", [-1.9, -0.3, 1.0, 5.3]),
             ("Kennecott (US)", "Copper telluride intermediate circuit", "10–20 t Te as Cu₂Te", "US$2.9m (built)", "~US$67–70 (cash ~27)", [-0.29, 0.09, 0.42, 1.45]),
             ("Daye (China)", "Expanding an existing circuit", "34 t (2025) +11 t", "US$1.5m", "~US$37–39", [-0.01, 0.39, 0.72, 1.75]),
             ("PRM (Chile)", "Standalone slime processor making TeO₂", "18–20 t design", "US$7m", "~US$103–120", [-1.25, -0.70, -0.24, 1.23])]
    s = canvas(d, "Four refinery cases", "At base prices only Daye and Kennecott's intermediate circuit make money",
               ["At US$75/kg, Daye earns about US$0.4m a year and Kennecott about US$0.1m; Manyar and PRM lose money.",
                "At US$105/kg Manyar turns positive (about US$1m a year); PRM needs about US$200/kg.",
                "All four pay in the high case; capex is small (US$1.5–12m), so price, feed and access decide."],
               "SFA (Oxford) augmentation case studies; Freeport, Rio Tinto, Daye and PRM disclosures; confidence D.",
               note="Margin = output × (0.9 × price − full cost), US$m a year, refitted to published points. Prices on the 99.95% US basis.")
    T = [["Case", "Type", "Output", "Capex", "Full cost / kg", "Margin at US$40", "US$75", "US$105", "US$200"]]
    for c in cases:
        T.append([c[0], c[1], c[2], c[3], c[4]] + [f"{v:+.2f}".replace("-", "−") for v in c[5]])
    gf = add_table(s, X, 1.45, [1.4, 2.0, 1.35, 0.95, 1.3, 0.85, 0.6, 0.6, 0.6], T, size=8.5, row_h=0.55, align_right_from=5)
    for i, c in enumerate(cases, 1):
        for j, v in enumerate(c[5], 5):
            cell = gf.table.cell(i, j); cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor.from_string("D5E8D4" if v > 0 else "F4B6AE")
            tcPr = cell._tc.get_or_add_tcPr()
            for f_ in [e for e in tcPr if e.tag in (q(A, "solidFill"), q(A, "noFill"))]:
                tcPr.remove(f_); tcPr.append(f_)
    add_text(s, X, 4.5, W, 1.5, ["Green = positive margin; red = loss. US$m a year.",
                                 "Case selection covers the main routes: a new circuit at a large refinery without one (Manyar), an intermediate-only circuit "
                                 "at an integrated US refinery (Kennecott), an upgrade at a Chinese incumbent (Daye) and a standalone processor (PRM)."], size=9)

    case_pages = [
        ("Case 1: Manyar", "Case 1 – Manyar: the largest untapped pool; a 4N circuit needs US$105/kg+",
         ["PTFI's Manyar refinery treats slimes from Gresik; an estimated 40–170 t a year of tellurium, with no circuit disclosed.",
          "A 4N circuit (about 50 t a year, US$12m) breaks even at about US$74–80/kg.",
          "Gates: slime assay ≥1% tellurium, an export ruling for Cu₂Te/TeO₂ and an AMDAL permit amendment."],
         [("40–170 t", "Tellurium in slimes a year (estimate)"), ("US$12m", "Capex, 4N circuit"), ("~US$74–80", "Break-even per kg"), ("2027", "Slime at ~52% of full rates")],
         "Restarted feed in Aug 2026; Reuters (Nov 2026) expects ~250 kt cathode in 2027 of 480 kt capacity. Indonesia bans export of anode slime."),
        ("Case 2: Kennecott", "Case 2 – Kennecott: an intermediate-only circuit that pays at base prices",
         ["Kennecott's US$2.9m circuit makes copper telluride (about 20 t a year design), refined by 5N Plus for First Solar.",
          "Full cost about US$67–70/kg (cash about US$27): positive at US$75/kg, strongly so in the high case.",
          "A furnace breach in June 2026 cut output; Rio Tinto had the furnace back at normal capacity by the end of August."],
         [("~20 t/yr", "Design tellurium in Cu₂Te"), ("US$2.9m", "Capex (built 2022)"), ("~US$67–70", "Full cost per kg"), ("~US$27", "Cash cost per kg")],
         "The model for other integrated refiners: low capex, intermediate product, an existing refiner as buyer."),
        ("Case 3: Daye", "Case 3 – Daye: Chinese incumbents expand cheaply, and the tonnes stay in China",
         ["Daye made 34 t of tellurium in 2025 and targets 36–45 t; an upgrade adds about 11 t for about US$1.5m.",
          "At full cost of about US$37–39/kg it is profitable even at US$40/kg.",
          "Its output is export-licensed, so it adds to Chinese supply rather than to supply open to outside buyers."],
         [("34 t", "Output 2025"), ("+11 t", "Upgrade"), ("US$1.5m", "Capex"), ("~US$37–39", "Full cost per kg")],
         "Shows why Chinese capacity keeps growing and why prices outside China are capped."),
        ("Case 4: PRM Chile", "Case 4 – PRM Chile: a standalone processor needs the high case",
         ["PRM (LS MnM 66%, Codelco 34%) treats Codelco slimes at Mejillones; a 20 t a year tellurium circuit was designed.",
          "No tellurium product has been evidenced; full cost about US$103–120/kg.",
          "It pays only at about US$200/kg, so standalone processing needs the high case or policy support."],
         [("~20 t/yr", "Design (no product evidenced)"), ("US$7m", "Capex"), ("~US$103–120", "Full cost per kg"), ("US$200", "Price needed to pay")],
         "Lesson for any standalone or hub plant: feed contracts and payables decide viability.")]
    for title, sub, bul, cards, note in case_pages:
        s = canvas(d, title, sub, bul, "SFA (Oxford) augmentation case studies and opportunity assessment; company disclosures; confidence D.",
                   note=note)
        stat_cards(s, X, 1.4, W, 1.5, cards, big=19)
        c = [x for x in cases if x[0].split(" ")[0] in title][0]
        add_text(s, X, 3.15, W, 0.25, [[("Margin by price, US$m a year", True)]], size=10)
        add_chart(s, "col", X, 3.4, W, 2.85, ["US$40/kg", "US$75/kg", "US$105/kg", "US$200/kg"], [("Margin", c[5])], colors=[NAVY], labels=True,
                  fmt="+0.00;−0.00", legend=False, gap=80)

    s = canvas(d, "Margins by price", "Intermediate-only circuits pay at base prices; 4N circuits need the high case",
               ["At the base path's US$75/kg, only the Chinese upgrade and Kennecott's intermediate circuit make money.",
                "A new 4N circuit outside China needs about US$105/kg; a standalone processor about US$200.",
                "With the base path falling to US$65/kg, new ex-China tonnage needs policy support or the high case."],
               "SFA (Oxford) augmentation case studies; price paths (chapter 9).", chart_title="Annual margin by case and price, US$m")
    add_chart(s, "col", X, 1.6, W, 4.7, ["US$40/kg", "US$75/kg (base 2030)", "US$105/kg", "US$200/kg (high)"],
              [(c[0], c[5]) for c in cases], colors=["E0A100", NAVY, "D62D20", "6B7280"], labels=True, fmt="+0.0;−0.0", legend=True, gap=60)

    s = canvas(d, "High-purity conversion", "High-purity conversion outside China is the most attractive opportunity",
               ["Almost 90% of demand needs 5N+, and outside China only 5N Plus and Fenix are evidenced at 6N or better.",
                "7N sells at about 3.8× the 4N price; 5N at a 13% premium. US §45X pays 10% of production cost for purified tellurium to 2030.",
                "Gates: qualification with CdTe, CZT and thermoelectric makers, and a known 5N–7N conversion cost."],
               "SFA (Oxford) opportunity assessment; SMM prices (S0030); 26 USC 45X; buyer lists (Redlen/Canon, Kromek, Coherent, Ferrotec).",
               note="Margins before conversion cost: 5N adds about US$5–26/kg over 4N across the price range; 7N adds far more but in small tonnage (25–60 t a year).")
    stat_cards(s, X, 1.4, W, 1.4, [("3.55", "Weighted score, rank 1"), ("~1,160 t", "5N+ demand, 2025"), ("25–60 t", "6N–7N demand a year"), ("+10%", "§45X credit to 2030")], big=20)
    T = [["Gate", "Status", "Next step"],
         ["Qualification with buyers", "Not started; buyers name approved suppliers", "Engage First Solar, 5N Plus, Redlen, Kromek"],
         ["Conversion cost (5N→7N)", "Not published", "Commission an engineering cost study"],
         ["Feed (4N metal or intermediates)", "Kennecott, Manyar, Japanese 4N", "Feed agreements tied to hub or circuit"],
         ["Location", "North America or allied countries", "§45X and FEOC rules favour the US"]]
    add_table(s, X, 3.1, [3.0, 3.4, 3.2], T, size=9.5, row_h=0.48, align_right_from=99)

    s = canvas(d, "A refining hub", "A North American hub refining intermediates from several sources ranks fourth",
               ["A hub would refine copper telluride and TeO₂ from Kennecott, Freeport (El Paso, Manyar), Adani and others.",
                "It scores well on scale and strategic value (4 each) but needs several feed contracts at once.",
                "Gates: payables of at least 25% retained by the hub, and Basel and permit rulings for the intermediates."],
               "SFA (Oxford) opportunity assessment; capex benchmarks US$36–78k per t/yr (Chinese plants); opex US$10–25/kg (confidence D).",
               note="At 100 t a year, capex would be about US$3.6–7.8m on Chinese benchmarks; western costs would be higher.")
    chain(s, X, 1.5, W, 1.5, stages=["feed", "recovery", "purify", "market"], steps=[("Feed sources", "Cu₂Te, TeO₂, slimes", ["Kennecott, El Paso, Manyar, Adani, Japanese refiners"]),
                              ("Hub refinery", "Refined 4N metal", ["North America; 50–100 t/yr scale"]),
                              ("Purification", "5N–7N metal", ["In-house or partner (5N Plus, Fenix)"]),
                              ("Customers", "CdTe, CZT, thermoelectrics", ["First Solar suppliers, detector and TEC makers"])], head_h=0.5)
    flow.stage_legend(s, X, 3.15, ["feed", "recovery", "purify", "market"])
    stat_cards(s, X, 3.6, W, 1.3, [("3.20", "Weighted score, rank 4"), ("≥25%", "Payables the hub must retain"), ("US$3.6–7.8m", "Capex at 100 t/yr (Chinese benchmark)")], big=18)

    s = canvas(d, "Lower-ranked opportunities", "Recycling, standalone plants, mines and tailings rank lower, for varied reasons",
               ["CdTe recycling is captive: First Solar controls the material, and merchant end-of-life supply is under 3 t a year.",
                "A standalone processor needs about US$200/kg (PRM case); mines need US$300–700/kg.",
                "Tailings have no published tellurium grade, tonnage or cost, so they cannot be assessed."],
               "SFA (Oxford) opportunity assessment; recycling research; mine economics (chapter 1).")
    T = [["Opportunity", "Score", "Main reason it ranks lower", "What would change it"],
         ["CdTe recycling (toll refining)", "2.75", "Captive loop; merchant volume ≤3 t/yr", "First Solar re-tendering its refining"],
         ["Standalone slime processor", "2.55", "Break-even ~US$103–120/kg", "High-case prices; secure slime supply"],
         ["Primary tellurium mines", "1.55", "Te is 2–5% of ore revenue; >10 years", "Prices of US$300–700/kg"],
         ["Tailings and mine waste", "–", "No grade, tonnage or cost data", "A tailings resource estimate"]]
    add_table(s, X, 1.4, [2.6, 0.8, 3.2, 3.0], T, size=10, row_h=0.6, align_right_from=99, center_cols=(1,))

    s = canvas(d, "Regions and partners", "North America and Indonesia are most promising; Europe is least supported",
               ["North America has the only operating chain outside China, §45X support and the largest buyers.",
                "Indonesia has the largest untapped pool (Manyar), if export rules allow intermediates out.",
                "India, Chile, Japan and Korea have hosts or spare capacity; Europe lacks policy pull until the EU list review."],
               "SFA (Oxford) opportunity assessment; participant register.")
    T = [["Region", "Possible partners", "Why", "Main unknown"],
         ["North America", "Rio Tinto Kennecott, 5N Plus, First Solar, Korea Zinc/Crucible, Freeport El Paso, Fenix", "Only operating ex-China chain; §45X; buyers", "5N Plus capacity; El Paso tonnage"],
         ["Indonesia", "PTFI Manyar, Amman Mineral", "Largest untapped pool outside China", "Slime assay; export ruling"],
         ["India", "Hindalco, Adani Kutch, Vedanta; CSIR-IMMT", "New smelters; zero import duty on Te", "Tellurium output unknown"],
         ["Chile", "PRM (LS MnM, Codelco)", "Designed circuit; Codelco slimes", "No product evidenced"],
         ["Japan and Korea", "JX, Sumitomo, Mitsubishi, Dowa, LS MnM", "Spare capacity on paper (61 of 75 t)", "Company-level output"],
         ["Europe", "Boliden, Aurubis, Umicore, KGHM", "Existing refiners", "No CRMA status until 2027 review"],
         ["High-purity buyers", "Redlen/Canon, Kromek, Coherent, Ferrotec", "6N–7N demand", "Qualification timelines"]]
    add_table(s, X, 1.35, [1.4, 3.6, 2.5, 2.1], T, size=8.5, row_h=0.55, align_right_from=99)

    s = canvas(d, "Conclusions", "Further work is justified for three opportunity types, on stated conditions",
               ["Mining: no. Tellurium does not pay for a mine, and supply grows without one.",
                "Refinery augmentation: yes, intermediate-only, at integrated hosts and at Manyar if its gates clear.",
                "High-purity conversion and a North American hub: yes, conditional on qualification, feed and payables."],
               "SFA (Oxford) opportunity assessment and model; chapters 1–11.", chart_title="Answer to the study question")
    stat_cards(s, X, 1.6, W, 1.5, [("Yes", "High-purity conversion outside China (rank 1)"), ("Yes", "New intermediate circuits at refineries (rank 2)"),
                                    ("Yes", "North American hub for intermediates (rank 4)"), ("No", "Primary mines; standalone processors in the base case")], big=22)
    add_text(s, X, 3.35, W, 0.25, [[("What the conclusions depend on", True)]], size=10)
    add_text(s, X, 3.65, W, 2.6, ["The base surplus depends on Korea Zinc: without it, 2030 is about balanced (−11 t).",
                                  "Tellurium per GW: a third lower intensity would add about 280 t to the 2030 surplus.",
                                  "New circuits and standalone plants outside China need the high case (US$180–200/kg) or policy support.",
                                  "In every case, supply agreements tied to qualified conversion outside China matter more than new tonnage."], size=10)

    C = R(WP9 + "supporting_conditions.csv")
    s = canvas(d, "Next steps", "Next diligence steps, in priority order",
               ["Priority 1: Manyar slime assay and export ruling; hub payables and Basel status; buyer qualification; Korea Zinc's 2025 output.",
                "Priority 2: permit pathway, conversion cost study, First Solar loop re-tender, monthly price tracking.",
                "Each step closes a named evidence gap."],
               "SFA (Oxford) conditions for proceeding; gap register.", note="Gap IDs refer to the evidence-gap ledger in the appendix.")
    T = [["#", "Opportunity", "Condition", "Next step", "Gaps"]]
    for i, r in enumerate(sorted(C, key=lambda r: int(r["priority"])), 1):
        T.append([str(i), r["opportunity"], r["condition"], r["next_step"], r["gap_ids"].replace(";", ", ")])
    add_table(s, X, 1.35, [0.35, 1.4, 3.2, 3.4, 1.25], T, size=8.5, row_h=0.43, align_right_from=99)
