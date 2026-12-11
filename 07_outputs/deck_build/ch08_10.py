"""Chapters 8 (grade and purity), 9 (prices) and 10 (policy and trade)."""
from deck_lib import *
import flow
from data import *

SRC = "SFA (Oxford) tellurium model, 10 Dec 2026"
X, W = 3.24, 9.61
YF = [str(y) for y in range(2024, 2036)]


def ch08(d):
    divider(d, "Chapter 8", "Grade and purity",
            "The grade ladder, demand by grade, who makes which grade, prices by purity and where conversion is short",
            [("The grade ladder", "Grade ladder"), ("Demand by grade", "Demand by grade needed"), ("Who makes which grade", "Supply by grade"),
             ("Prices by purity", "Prices by purity"), ("Where high purity is short", "High-purity evidence"), ("Chapter summary", "Chapter 8 summary")])

    s = canvas(d, "Grade ladder", "The grade ladder runs from copper telluride to 7N metal and compounds",
               ["Intermediates (copper telluride, TeO₂) are refined to 2N–4N metal under China's YS/T 222 standard.",
                "5N and above is set by supplier datasheets and certified by glow-discharge mass spectrometry (GDMS).",
                "Most tellurium is used as a compound: CdTe for solar, bismuth telluride for thermoelectrics."],
               "Chinese standards YS/T 222-2010 and YS/T 817-2012; supplier datasheets (Fenix, Vital, Sigma-Aldrich); SFA (Oxford) grade research.",
               note="Specifications are typical; buyers set their own limits. No ASTM or JIS tellurium product standard was found.")
    T = [["Form or grade", "Purity / Te content", "How made", "Typical buyers"],
         ["Anode slime", "1–4% Te", "Copper electrorefining residue", "Precious-metal and tellurium plants"],
         ["Copper telluride (Cu₂Te)", "50% Te", "Slime leach and cementation", "Refiners (5N Plus and others)"],
         ["Crude Te / Te99", "99% (2N)", "Reduction of TeO₂", "Metallurgy, re-refiners"],
         ["3N metal (Te999)", "99.9–99.95%", "Electrolysis or chemical refining", "Metallurgy, chemicals, rubber"],
         ["4N metal (Te9999)", "99.99%", "Electrorefining from sodium tellurite", "Feed for upgrading; thermoelectrics"],
         ["5N metal", "99.999%", "Vacuum distillation", "CdTe and Bi₂Te₃ makers"],
         ["6N–7N metal", "99.9999–99.99999%", "Distillation and zone refining", "CZT, HgCdTe, MBE, premium thermoelectrics"],
         ["TeO₂", "80% Te; technical to 5N", "Oxidation of Te or from slime", "Rubber, glass, acousto-optic crystals"],
         ["CdTe", "53% Te; 5N–6N", "Synthesis from 5N–6N Cd and Te", "First Solar and other CdTe makers"],
         ["Bi₂Te₃ alloys", "48% Te; 5N–7N feed", "Melting, zone-melting, crystal growth", "Peltier and generator makers"]]
    add_table(s, X, 1.35, [2.0, 2.0, 2.8, 2.8], T, size=9, row_h=0.43, align_right_from=99)

    G = R("04_research/WP8_integration/supporting_grade_demand_by_grade.csv")
    g = defaultdict(float)
    for r in G:
        if r["year"] in YF and r["scenario"] == sc(r["year"], "base"):
            g[(r["grade_needed"], r["year"])] += float(r["te_t"])
    s = canvas(d, "Demand by grade needed", "About 88% of demand needs 5N or better, almost all of it for CdTe",
               ["CdTe solar needs 5N–6N tellurium: about 956 t in 2025.",
                "Infrared and detector uses need 6N–7N (about 110 t); thermoelectrics 5N (about 90 t).",
                "Only about 157 t a year (metallurgy, rubber, other) can use 2N–4N."],
               f"{SRC}, base case; grade needed by end use from producer datasheets and technical literature.",
               note="Grade needed by the end use, not the grade first refined. Part of the CdTe tonnage circulates in First Solar's loop.",
               chart_title="Tellurium demand by grade needed, base case, t Te")
    keys = [("5N-6N", "5N–6N (CdTe)"), ("6N-7N", "6N–7N (detectors, infrared, premium TE)"), ("5N", "5N (thermoelectrics)"), ("up to 4N (2N-4N)", "Up to 4N (metallurgy, rubber, other)")]
    add_chart(s, "colstack", X, 1.6, W, 4.7, YF, [(n, [g.get((k, y)) or None for y in YF]) for k, n in keys],
              colors=[NAVY, "1565C0", "7FB3E6", "C9CED6"], labels=True, legend=True, gap=40)

    GS = R("04_research/WP8_integration/supporting_grade_supply_2025.csv")
    lab = {"mixed: 4N to 7N, split not disclosed": "China: 4N to 7N, split not disclosed", "grade not disclosed": "Grade not disclosed (Korea, Russia, others)",
           "4N evidenced": "4N evidenced (Japan, Jiangxi Copper)", "5N-6N (returned to First Solar as CdTe)": "5N–6N, returned to First Solar as CdTe",
           "intermediate (refined in China)": "Intermediate (Kankberg concentrate)", "6N capable": "6N capable (5N Plus, Canada)"}
    s = canvas(d, "Supply by grade", "Few producers publish grade; 2025 supply can only be grouped by capability",
               ["About 650 t of Chinese output comes from plants able to make 4N to 7N, but the split is not published.",
                "About 300 t (Korea Zinc, Russia, Uzbekistan and others) has no grade evidence at all.",
                "Outside China, only 5N Plus (and Fenix) are evidenced at 6N or better."],
               f"{SRC}, 2025 supply grouped by the highest grade evidenced at each producer.",
               note="Capability, not output by grade: a plant able to make 7N may sell most of its output at 4N. No public 5N+ supply statistic exists.",
               chart_title="Identified supply in 2025 by highest grade evidenced at the producer, t Te")
    add_chart(s, "bar", X, 1.6, W, 4.7, [lab.get(r["highest_grade_evidenced"], r["highest_grade_evidenced"]) for r in GS],
              [("t Te", [round(float(r["te_t_2025"])) for r in GS])], colors=[NAVY], labels=True, legend=False, gap=40)

    s = canvas(d, "Prices by purity", "Price rises steeply with purity: 5N is 13% above 4N, 7N about 3.8 times",
               ["In October 2026 Chinese 4N traded at about US$105/kg and 5N at about US$119/kg.",
                "7N traded at about US$395/kg (range US$355–434), reflecting slow zone refining and testing.",
                "Small lots cost far more: 5N laboratory quantities sell at over US$1,000/kg."],
               "SMM price page, 8 Oct 2026 (S0030, grade C); SMM weekly review (Nov 2026); lanthanides.io compilation (grade D); USGS MCS 2026.",
               note="China ex-works prices, mid-points of daily ranges, converted to US$. No free public price was found for TeO₂, CdTe, Bi₂Te₃ or 6N metal.",
               chart_title="Tellurium prices by purity, China, 8 October 2026, US$/kg")
    add_chart(s, "col", X, 1.6, W, 4.7, ["4N (99.99%)", "5N (99.999%)", "7N (99.99999%)"], [("US$/kg", [105.1, 118.8, 394.7])],
              colors=[NAVY], labels=True, fmt="0", legend=False, gap=80)
    point_labels(s.shapes[-1].chart.plots[0].series[0], ["US$105", "US$119 (+13%)", "US$395 (×3.8)"], size=10)

    s = canvas(d, "High-purity evidence", "5N is not scarce in China; 6N–7N is tight; conversion outside China is the gap",
               ["China's 5N premium is only 13%, and it exported CdTe containing about 650 t of tellurium in 2024: 5N capacity is ample.",
                "The 3.8× premium for 7N and claims of a ~32 t world 7N pool point to tightness for detectors and premium thermoelectrics.",
                "Outside China, only 5N Plus and Fenix are evidenced at 6N+; First Solar's Asian plants appear to rely partly on Chinese CdTe."],
               "SMM (S0030); Chinese customs via S0037, S0038; Eastmoney forum (7N pool claim, grade D); First Solar 10-K FY2025; 5N Plus AIF; Fenix datasheet.",
               note="No numeric 5N+ supply–demand balance is shown because no public statistic splits supply by grade.")
    stat_cards(s, X, 1.4, W, 1.4, [("+13%", "5N premium over 4N in China"), ("×3.8", "7N price relative to 4N"),
                                    ("~650 t", "Tellurium in China's 2024 CdTe exports"), ("~25–60 t", "Annual 6N–7N demand (detectors, PCM, premium TE)")], big=20)
    T = [["Step", "Assessment", "Evidence", "Confidence"],
         ["4N → 5N", "Ample in China", "Small premium; large CdTe exports", "B–C"],
         ["5N → 6N–7N", "Tight", "3.8× premium; ~32 t world 7N claim", "C–D"],
         ["5N+ outside China", "Short; a policy gap", "Only 5N Plus and Fenix evidenced; Crucible plan (grade undisclosed)", "B–C"],
         ["CdTe compound", "Concentrated", "Vital and 5N Plus; First Solar sources globally", "B"]]
    add_table(s, X, 3.1, [1.9, 2.0, 4.7, 1.0], T, size=9.5, row_h=0.45, align_right_from=99)

    s = canvas(d, "Chapter 8 summary", "Purity, not tonnage, is where tellurium is scarce",
               ["Nearly 90% of demand needs 5N or better, but 5N conversion is plentiful in China.",
                "The tight steps are 6N–7N and any 5N+ conversion outside China.",
                "Grade data are thin: no producer publishes output by grade."],
               f"{SRC}; chapter 8 sources.", chart_title="Key figures")
    stat_cards(s, X, 1.6, W, 1.65, [("88%", "Demand needing 5N or better, 2025"), ("~1,160 t", "5N+ demand, 2025"),
                                    ("×3.8", "7N price over 4N"), ("2", "Producers outside China evidenced at 6N+")], big=20)
    add_text(s, X, 3.5, W, 0.25, [[("Biggest unknowns", True)]], size=10)
    add_text(s, X, 3.8, W, 2.4, ["Output by grade at any producer.", "Where First Solar's non-US plants buy their CdTe.",
                                 "Costs and yields for 5N→7N conversion.", "Prices for TeO₂, CdTe, Bi₂Te₃ and 6N metal (not free to view)."], size=10)


def ch09(d):
    divider(d, "Chapter 9", "Prices",
            "Price history, the lack of a benchmark, the 2025 split, cost support and illustrative paths to 2035",
            [("Price history", "Price history"), ("No benchmark price", "Price visibility"), ("The 2025 split", "The 2025 price split"),
             ("Cost support", "Cost support"), ("Illustrative price paths", "Illustrative price paths"), ("Chapter summary", "Chapter 9 summary")])
    P = R("05_data/clean/prices.csv")
    ann = lambda purity, loc, typ="annual_average": {r["date"]: float(r["price"]) for r in P if r["period"] == "year" and r["purity"] == purity and loc in r["location_basis"] and r["price_type"] == typ}
    rot = ann("99.99%", "Rotterdam")
    us = ann("99.95%", "FOB US warehouse")
    yy = [str(y) for y in range(2009, 2026)]
    s = canvas(d, "Price history", "Prices peaked at US$349/kg in 2011, fell to ~US$31 in 2016, then held at US$55–80",
               ["The 2011 peak (about US$350/kg) followed a CdTe build-out and speculative buying; prices then fell for five years.",
                "From 2017 to 2024 prices held at about US$55–80/kg as Chinese output rose.",
                "In 2025 export licensing lifted annual averages to US$120 (US) and US$150 (Rotterdam)."],
               "Metal-Pages and Argus via USGS Minerals Yearbooks 2012 and 2017 (S0069, S0070); USGS MCS 2019–2026 (S0071, S0005, S0006, S0001).",
               note="Annual averages, nominal US$. Rotterdam 99.99% in warehouse (duties unpaid from 2013) and US 99.95% FOB warehouse are different "
                    "bases and are not averaged. 2014–2017 US values from MCS 2019.",
               chart_title="Tellurium annual average prices, US$/kg")
    add_chart(s, "line", X, 1.6, W, 4.7, yy, [("Rotterdam, 99.99%", [rot.get(y) for y in yy]), ("United States, 99.95% FOB", [us.get(y) for y in yy])],
              colors=[NAVY, "D62D20"], legend=True, axis_min=0)

    s = canvas(d, "Price visibility", "There is no benchmark price: series differ by purity, location and source",
               ["Tellurium has no exchange contract; prices come from price-reporting agencies whose full series are paywalled.",
                "Public figures are annual averages in USGS and snippets of Chinese daily prices.",
                "Each series is shown on its own basis in this report and never averaged with another."],
               "USGS MCS 2026 (S0001); SMM (S0030); Argus free news (S0035); Asian Metal; Fastmarkets (paywalled, not used).",
               note="Public = free to view. Paywalled series were not used for any figure (public-sources rule).")
    T = [["Series", "Purity and basis", "Frequency", "Public?", "Use in this report"],
         ["USGS / Argus, US", "99.95%, FOB US warehouse", "Annual average", "Yes (USGS)", "Main basis for price paths"],
         ["USGS / Argus, Rotterdam", "99.99%, in warehouse", "Annual average", "Yes (USGS)", "History"],
         ["SMM China", "4N, 5N, 7N ex-works", "Daily", "Snippets only", "Prices by purity; China tier"],
         ["SMM Rotterdam", "3N, 4N", "Daily", "Snippets only", "2026 premium check"],
         ["Argus, Fastmarkets, Asian Metal", "Various", "Daily or weekly", "No (paywalled)", "Not used"],
         ["Customs unit values", "HS 2804.50; CdTe", "Annual", "Partly", "Cross-checks only"],
         ["Retail and small lots", "4N–5N, grams to kg", "Listings", "Yes", "Not used (not market prices)"]]
    add_table(s, X, 1.4, [2.2, 2.1, 1.4, 1.4, 2.5], T, size=9.5, row_h=0.5, align_right_from=99)

    s = canvas(d, "The 2025 price split", "Export licensing split the market in 2025; by late 2026 the gap had narrowed",
               ["2025 averages rose 84% in Rotterdam and 60% in the US against 2024, from licensing friction, not shortage.",
                "Chinese domestic prices rose less, so a premium opened outside China.",
                "By October–November 2026 Rotterdam 4N (~US$110–114) had nearly converged with China 4N (~US$105)."],
               "USGS MCS 2026 (S0001); SMM (S0030, Nov 2026 weekly review); Argus via vester.si (S0056).",
               note="Annual averages for 2024–2025; 2026 points are single-day mid-points (grade C). China prices converted at prevailing rates; "
                    "VAT treatment differs between sources.",
               chart_title="Tellurium prices by location, US$/kg")
    add_chart(s, "col", X, 1.6, W, 4.7, ["2024 average", "2025 average", "May 2026", "Oct 2026"],
              [("Rotterdam 99.99%", [81.5, 150, 115, 113.5]), ("US 99.95% FOB", [74.8, 120, 107.5, None]), ("China 4N ex-works", [None, None, 111, 105.1])],
              colors=[NAVY, "D62D20", "E0A100"], labels=True, fmt="0", legend=True, gap=60)

    s = canvas(d, "Cost support", "Chinese full cost is ~US$37/kg; a new circuit outside China needs ~US$74–80",
               ["Daye's tellurium line is profitable at about US$37–39/kg; Chinese refiners set the floor.",
                "A new 4N circuit at Manyar would need about US$74–80/kg; Kennecott's copper telluride about US$67–70 full cost.",
                "A Chilean TeO₂ project (PRM) would need over US$100/kg."],
               "SFA (Oxford) augmentation case studies (Daye, Kennecott, Manyar, PRM), refitted to published points; confidence D.",
               note="Full cost or break-even per kg of tellurium, illustrative (grade D). Kennecott cash cost is about US$27/kg.",
               chart_title="Full cost or break-even by case, US$/kg Te")
    add_chart(s, "bar", X, 1.6, W, 4.7, ["Daye (China), 4N line", "Kennecott (US), Cu₂Te", "Manyar (Indonesia), new 4N circuit", "PRM (Chile), TeO₂"],
              [("US$/kg", [38, 68.5, 77, 111.5])], colors=[NAVY], labels=True, fmt="0", legend=False, gap=50)
    point_labels(s.shapes[-1].chart.plots[0].series[0], ["~37–39", "~67–70", "~74–80", "~103–120"], size=10)

    pp = {t: {r["date"]: float(r["price"]) for r in P if r["price_type"] == f"forecast_{t}"} for t in ("low", "base", "high")}
    yf = [str(y) for y in range(2024, 2036)]
    hist = {"2024": 74.77, "2025": 120}
    s = canvas(d, "Illustrative price paths", "Illustrative paths: base falls to US$65/kg by 2032; high reaches US$200",
               ["With a growing surplus, the base path eases from about US$105/kg in 2026 to US$75 in 2030 and US$65 from 2032.",
                "The low path falls to US$40/kg, near Chinese cash costs, as in the 2016–17 surplus.",
                "The high path (solar-led deficit) rises to about US$180–200/kg; only there do new circuits outside China pay."],
               "SFA (Oxford) price paths, revised Dec 2026 for the model balance; basis 99.95% FOB US warehouse, real 2025 US$ (grade D).",
               note="Illustrative paths, not forecasts. A China-domestic tier would sit lower (about US$45–55/kg), with prices outside China 20–40% above it.",
               chart_title="Tellurium price: history and illustrative paths, US$/kg, 99.95% FOB US")
    add_chart(s, "line", X, 1.6, W, 4.7, yf, [("History", [hist.get(y) for y in yf]),
                                             ("High", [hist.get(y) or pp["high"].get(y) if y >= "2025" else hist.get(y) for y in yf]),
                                             ("Base", [hist.get(y) or pp["base"].get(y) if y >= "2025" else hist.get(y) for y in yf]),
                                             ("Low", [hist.get(y) or pp["low"].get(y) if y >= "2025" else hist.get(y) for y in yf])],
              colors=["000000", "D62D20", NAVY, "7FB3E6"], legend=True, line_styles=[None, "dash", None, "dash"], axis_min=0)

    s = canvas(d, "Chapter 9 summary", "Prices spiked on licensing, not shortage, and should ease toward Chinese cost",
               ["Public prices are annual averages and snippets; there is no benchmark.",
                "The 2025 spike came from export licensing and has largely unwound for 4N metal.",
                "In the base case prices ease to about US$65/kg, too low for new circuits outside China without support."],
               f"{SRC}; chapter 9 sources.", chart_title="Key figures")
    stat_cards(s, X, 1.6, W, 1.65, [("US$120", "US 99.95% average, 2025"), ("~US$37", "Chinese full cost (Daye)"),
                                    ("~US$74–80", "Break-even for a new circuit outside China"), ("US$65", "Base path from 2032")], big=20)
    add_text(s, X, 3.5, W, 0.25, [[("Biggest unknowns", True)]], size=10)
    add_text(s, X, 3.8, W, 2.4, ["Paywalled daily price series (Argus, Fastmarkets, Asian Metal).", "Chinese refiners' actual costs beyond Daye.",
                                 "Prices for CdTe, TeO₂ and 6N metal.", "How licensing will be applied after the 2027 US–China truce dates."], size=10)


def ch10(d):
    divider(d, "Chapter 10", "Policy and trade",
            "Chinese export controls, critical-mineral listings, US incentives and what they mean for access",
            [("Chinese export controls", "Chinese export controls"), ("Critical-mineral listings", "Critical-mineral listings"),
             ("US incentives and tariffs", "US incentives"), ("What the rules mean for access", "Access outside China"), ("Chapter summary", "Chapter 10 summary")])

    s = canvas(d, "Chinese export controls", "China has licensed tellurium and CdTe exports since Feb 2025, with no suspension",
               ["Announcement No. 10 of 2025 made tellurium metal, CdTe, CZT and HgCdTe dual-use items needing a licence for export.",
                "Licences take about 45 days and must be renewed for any change of buyer or use; US military end users are barred.",
                "Later suspensions of other controls do not cover tellurium; it has stayed outside every US–China concession."],
               "MOFCOM/GAC Announcement No. 10 of 2025 (S6001); Announcements No. 46 of 2024, 58 and 59 of 2026; 2026 dual-use licence catalogue (S6003); "
               "USGS MCS 2026 (S0001).",
               note="Status as of 9 December 2026. The technology control number for tellurium was not confirmed from the primary text (gap G601).")
    chain(s, X, 1.4, W, 1.6, timeline=True, numbers=False, steps=[("Dec 2024", "Ann. No. 46", ["Dual-use exports to US military users banned (clause 1, in force)"]),
                              ("4 Feb 2025", "Ann. No. 10", ["Te metal, CdTe, CZT, HgCdTe and technology need export licences"]),
                              ("Jan–May 2025", "CdTe exports −81%", ["88 t vs 468 t a year earlier; none to the US"]),
                              ("1 Jan 2026", "New licence catalogue", ["Tellurium items carried over; codes 'for reference'"]),
                              ("Nov 2026", "Truce extended", ["Other controls suspended to Jan 2027; tellurium not included"])], head_h=0.45)
    stat_cards(s, X, 3.3, W, 1.4, [("~45 days", "Typical licence issuance time"), ("No sunset", "Announcement No. 10 has no end date"),
                                    ("10 / 27 Jan 2027", "Expiry of current truce instruments")], big=18)

    s = canvas(d, "Critical-mineral listings", "Tellurium is critical in the US, UK, Canada, Australia and India, not the EU",
               ["The US kept tellurium on its 2025 critical-minerals list after defence objections to removing it.",
                "The UK, Canada, Australia and India list it; India cut its import duty to zero in 2024.",
                "The EU's Critical Raw Materials Act does not list it; the list is reviewed by May 2027."],
               "US Final 2025 List (90 FR 50494); UK Critical Minerals Strategy 2025; NRCan 2024; Australia Critical Minerals List; India Ministry of Mines 2023; "
               "Regulation (EU) 2024/1252; Indonesia MOT Reg 22/2023.",
               note="Japan, Korea, Russia, Central Asia and Latin America were not checked (gap G604).")
    T = [["Jurisdiction", "Tellurium listed?", "Instrument", "Practical effect"],
         ["United States", "Yes", "Final 2025 List (Nov 2025)", "Eligible for DPA, DOE and stockpile programmes; §45X credit"],
         ["United Kingdom", "Yes", "Criticality assessment 2024; strategy 2025", "Listed with HS 28045090"],
         ["Canada", "Yes", "Critical Minerals List 2024", "Programme eligibility not verified"],
         ["Australia", "Yes", "Critical Minerals List (by-product group)", "Incentive eligibility not verified"],
         ["India", "Yes", "30 critical minerals (2023)", "Basic customs duty cut to zero (2024)"],
         ["European Union", "No", "CRMA, Regulation (EU) 2024/1252", "No fast-track permitting; review by May 2027"],
         ["Indonesia", "Feed rule", "Export ban on concentrate and anode slime (2025)", "Slimes must be treated in Indonesia"],
         ["China", "Controlled", "Dual-use export controls (2025)", "Exports need case-by-case licences"]]
    add_table(s, X, 1.4, [1.6, 1.4, 3.0, 3.6], T, size=9.5, row_h=0.46, align_right_from=99, center_cols=(1,))

    s = canvas(d, "US incentives", "US policy favours domestic CdTe: the §45X credit and new tariffs",
               ["§45X gives a 10% credit on production costs for tellurium converted to CdTe or purified to 99%, stepping down from 2031 to zero after 2033.",
                "A 15% tariff and minimum import prices on polysilicon products (from 4 December 2026) favour First Solar's CdTe.",
                "Project Vault and the National Defense Stockpile make tellurium eligible, but no purchases are known."],
               "26 USC 45X and 26 CFR 1.45X-4; OBBBA (P.L. 119-21); Proclamations 11001 and 11052 (2026); EXIM Project Vault (Feb 2026); "
               "First Solar 8-K Q3 2026.",
               note="Whether the polysilicon minimum import prices apply to imported CdTe modules is unresolved (gap G608).")
    T = [["Measure", "Status (Dec 2026)", "Effect on tellurium"],
         ["§45X critical minerals credit", "10% of production cost; 75% in 2031, 50% 2032, 25% 2033, 0 after", "Supports US refining and CdTe conversion to 2030"],
         ["§45X solar components", "First Solar expects US$2.07–2.19bn in 2026", "Keeps US CdTe output high to about 2030"],
         ["Foreign-entity (FEOC) rules", "From 2026; final guidance pending", "Favours non-Chinese tellurium supply chains"],
         ["Section 232 polysilicon", "15% tariff and minimum prices from 4 Dec 2026", "Raises c-Si costs; helps CdTe"],
         ["Section 232 critical minerals", "No tariff on tellurium (Jan 2026)", "No direct effect"],
         ["45Y/48E project credits", "End for new solar (2026–27)", "Caps US solar demand after 2027"],
         ["Project Vault / stockpile", "US$10bn EXIM facility; CZT on stockpile plan", "Optional demand; none modelled"]]
    add_table(s, X, 1.4, [2.4, 3.6, 3.6], T, size=9.5, row_h=0.5, align_right_from=99)

    s = canvas(d, "Access outside China", "The rules make non-Chinese tellurium more valuable, but only for some buyers",
               ["Chinese licensing keeps a premium outside China (about 8% in October 2026, up to ~40% in 2025).",
                "US buyers gain most from non-Chinese supply: §45X, FEOC rules and defence demand all reward it to 2030.",
                "Feed is the constraint: Indonesia keeps slimes at home, and the EU gives tellurium no special status."],
               "SFA (Oxford) policy research; USGS MCS 2026; SMM; Indonesia MOT Reg 22/2023.",
               note="Ratings are SFA (Oxford) judgements (confidence C).")
    T = [["Buyer or producer", "Effect of the rules", "Direction"],
         ["US CdTe and refining (First Solar, 5N Plus)", "§45X, FEOC and tariffs reward non-Chinese supply to 2030", "Positive"],
         ["First Solar's Asian plants", "Exposed to licensing of Chinese CdTe", "Negative"],
         ["Japanese and Korean refiners", "Alternative suppliers; Japan exposed to Chinese counter-measures", "Mixed"],
         ["European refiners (Umicore, Aurubis)", "No CRMA status; slime and scrap shipments tightening", "Neutral to negative"],
         ["New circuits in Indonesia", "Slimes must stay in country; product exports allowed", "Mixed"],
         ["Chinese refiners", "Domestic sales unaffected; exports need licences", "Neutral"]]
    add_table(s, X, 1.4, [3.2, 4.7, 1.7], T, size=10, row_h=0.55, align_right_from=99)

    s = canvas(d, "Chapter 10 summary", "Policy splits the tellurium market in two, with no sign of easing",
               ["China's licensing of tellurium and CdTe is permanent until shown otherwise.",
                "US incentives favour domestic CdTe and refining to 2030, then step down.",
                "The EU and most producer countries give tellurium no special support."],
               "SFA (Oxford) policy research; chapter 10 sources.", chart_title="Key dates")
    stat_cards(s, X, 1.6, W, 1.65, [("Feb 2025", "China licenses tellurium and CdTe exports"), ("Dec 2026", "US polysilicon tariff takes effect"),
                                    ("May 2027", "EU critical-raw-materials list review"), ("2031–33", "§45X critical-minerals credit steps down")], big=20)
    add_text(s, X, 3.5, W, 0.25, [[("What to watch", True)]], size=10)
    add_text(s, X, 3.8, W, 2.4, ["Renewal or lapse of the US–China truce instruments (10 and 27 January 2027).", "US FEOC guidance and tellurium thresholds (due by end-2027).",
                                 "The EU's 2027 list review.", "Any other producer country copying Indonesia's slime export ban."], size=10)
