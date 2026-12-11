"""Appendix: company profiles, methods, units, glossary, assumptions, gap ledger and references."""
import re
from deck_lib import *
import flow
from data import *

X, W = 3.24, 9.61
P8B = "04_research/WP8b_grade_profiles/"
EXTRA_SOURCES = {  # sources added at the deck stage (staged in new_sources_deck.csv)
    "S9101": {"title": "Global Critical Minerals Outlook 2025 – Copper", "publisher": "IEA", "publication_date": "2025-05", "default_grade": "A",
              "url": "https://www.iea.org/reports/copper-2"},
    "S9102": {"title": "Global Critical Minerals Outlook 2026 – Executive summary", "publisher": "IEA", "publication_date": "2026-05", "default_grade": "A",
              "url": "https://www.iea.org/reports/global-critical-minerals-outlook-2026/executive-summary"},
    "S9103": {"title": "Mineral Commodity Summaries 2026 – Copper", "publisher": "USGS", "publication_date": "2026-02", "default_grade": "A",
              "url": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-copper.pdf"},
    "S9104": {"title": "Mineral Commodity Summaries 2025 – Copper", "publisher": "USGS", "publication_date": "2025-01", "default_grade": "A",
              "url": "https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-copper.pdf"},
    "S9105": {"title": "Mineral Commodity Summaries 2021 – Copper", "publisher": "USGS", "publication_date": "2021-01", "default_grade": "A",
              "url": "https://pubs.usgs.gov/periodicals/mcs2021/mcs2021-copper.pdf"},
    "S9106": {"title": "ICSG sees global refined copper surplus widening in 2027 (Reuters)", "publisher": "Mining Weekly / Reuters",
              "publication_date": "2026-10-14", "default_grade": "C",
              "url": "https://www.miningweekly.com/article/icsg-sees-global-refined-copper-surplus-widening-in-2027-2026-10-14"},
}

BUL = {
    "C2001": ["First Solar makes almost all CdTe modules: 16.1 GW in 2025 in the US, India, Malaysia and Vietnam.",
              "It buys CdTe from 5N Plus (and probably Vital) and publishes no tellurium tonnage.",
              "The model puts its scrap loop at about 170 t; its 7% recycled-input disclosure implies 42–55 t."],
    "C5008": ["Kankberg is the only mine reporting tellurium: 48.4 t in concentrate in 2025.",
              "Boliden sells the concentrate, mainly to China, and plans on US$35/kg.",
              "The model uses about 48 t, matching Boliden and USGS, falling to about 40 t by 2035."],
    "C7003": ["Korea Zinc's Onsan smelter makes tellurium from zinc and lead residues: 133–215 t a year in 2022–24.",
              "It publishes no 2025 figure and no grade; USGS leaves it out.",
              "The model holds 215 t (175 t low); the Crucible smelter in Tennessee (110 t planned) counts only in the high case."],
    "C2004": ["5N Plus refines Kennecott copper telluride and recyclables in Montreal and makes CdTe for First Solar.",
              "Its First Solar contracts were expanded in 2025 (+33% for 2025–26, +25% for 2027–28).",
              "It publishes no tellurium tonnage; the model attributes Canada's 28 t to it (an assumption)."],
    "C7016": ["Jiangxi Copper reported 148 t of tellurium in 2025 (125 t in 2024), the largest named Chinese producer.",
              "It sells 4N 'JCC' brand metal; its subsidiary Hengbang claims 20 t a year of 7N capacity.",
              "The model counts it inside China's USGS total; the split by plant is not published."]}
COMPANIES = [("First Solar", "C2001"), ("Boliden (Kankberg)", "C5008"), ("Korea Zinc", "C7003"), ("5N Plus", "C2004"), ("Jiangxi Copper", "C7016")]
FIELD_LABELS = {"ownership": "Listing", "te_role": "Role in tellurium", "cdte_market_share": "Share of CdTe solar", "suppliers": "Tellurium suppliers",
                "te_disclosure": "Tellurium disclosure", "production_2025": "Output 2025", "supply_risk": "Supply risk", "site": "Site", "product": "Product",
                "output_2025": "Tellurium output 2025", "capacity": "Capacity", "customers": "Customers", "planning_price": "Planning price",
                "output_latest": "Latest tellurium output", "grade": "Grade", "latest_status": "Latest status", "sites": "Sites", "products": "Products",
                "segment_share": "Segment share", "competitors": "Competitors", "patents": "Patents", "firebird": "History", "te_volume": "Tellurium volume",
                "subsidiary": "Subsidiary"}


def build(d):
    divider(d, "Appendix", "Appendix",
            "Company profiles, methodology, units, glossary, assumptions, evidence gaps and references",
            [("Company profiles: First Solar", "First Solar profile"), ("Boliden (Kankberg)", "Boliden (Kankberg) profile"),
             ("Korea Zinc", "Korea Zinc profile"), ("5N Plus", "5N Plus profile"), ("Jiangxi Copper", "Jiangxi Copper profile"),
             ("Methodology", "Methodology"), ("Units and definitions", "Units and definitions"), ("Glossary", "Glossary"),
             ("Scenario assumptions", "Scenario assumptions"), ("Evidence-gap ledger", "Evidence-gap ledger"), ("References", "References (1)"),
             ("Plain-English definitions", "Plain-English definitions (1)")],
            heading="In this section")
    PR = R(P8B + "supporting_company_profiles.csv")
    MI = R(P8B + "supporting_company_milestones.csv")
    for name, cid in COMPANIES:
        rows = [r for r in PR if r["company_id"] == cid]
        hl = [r for r in rows if r["section"] == "highlights"]
        mc = [r for r in rows if r["section"] == "model_comparison"]
        wc = [r for r in rows if r["section"] == "what_would_change"]
        route = [r for r in rows if r["section"] == "process_route"]
        srcs = sorted({s_ for r in rows for s_ in r["source_ids"].split(";") if s_})
        s = canvas(d, f"{name} profile", f"{name}: highlights, process route and how the model treats it",
                   BUL[cid],
                   f"Company reports and filings ({', '.join(srcs[:8])}{'…' if len(srcs) > 8 else ''}); SFA (Oxford) company research.",
                   note="Capacity is never shown as output. Grades: A audited, B company document, C press, D unverified.")
        T = [["Item", "Value", "Date", "Conf."]] + [[FIELD_LABELS.get(r["field"], r["field"].replace("_", " ").capitalize()), r["value"], r["date"], r["confidence"]] for r in hl[:9]]
        add_table(s, X, 1.35, [1.9, 5.6, 1.2, 0.9], T, size=8.5, row_h=0.33, align_right_from=99, center_cols=(3,))
        add_text(s, X, 4.75, W, 0.25, [[("Process route", True)]], size=9.5)
        bmap = {"commercial": "COM", "unconfirmed": "UNCONF", "planned": "PLAN", "pilot": "PILOT"}
        chain(s, X, 5.0, W, 1.25, steps=[(r["value"][:1].upper() + r["value"][1:95], "", []) for r in route],
              badges=[bmap.get((r["basis"] or "").lower().split()[0] if r["basis"] else "", (r["basis"] or "")[:6].upper()) for r in route])
        ms = [r for r in MI if r["company_id"] == cid]
        s = canvas(d, f"{name} milestones", f"{name}: dated milestones with reported figures",
                   BUL[cid],
                   f"Company reports and filings; SFA (Oxford) company research.",
                   note="'What would change the view': " + (wc[0]["value"] if wc else "–"))
        T = [["Date", "Event", "Figure", "Basis", "Conf."]] + [[r["date"], r["event"], f"{r['figure']} {r['unit']}".strip(), r["basis"], r["confidence"]] for r in ms[:14]]
        add_table(s, X, 1.35, [1.0, 4.6, 1.5, 1.9, 0.6], T, size=8.5, row_h=0.33, align_right_from=99, center_cols=(4,))

    s = canvas(d, "Methodology", "How the model counts tellurium once, and what 'partial' means",
               ["Every tonne is counted once, at the stage where it becomes refined or recovered tellurium.",
                "Totals are the identified market: they include only producers and uses with a sourced figure, and say what is missing.",
                "Every number carries a source, a value type and a confidence grade."],
               "SFA (Oxford) model contract, evidence standard and scope changes (SC-06, SC-07, SC-09).")
    T = [["Rule", "What it means"],
         ["Count once", "Korea Zinc and the recycling loop are added to the USGS country total because USGS leaves them out; Kankberg is kept once."],
         ["Identified market, partial", "Totals cover producers and uses with sourced figures; missing items are listed in the coverage table, never estimated in."],
         ["Physical and merchant views", "Physical counts all supply and gross demand; merchant removes First Solar's captive loop from both sides."],
         ["Production is not capacity", "Capacity, permits and plans are shown separately and never added to supply."],
         ["Value types", "Reported, derived, estimate, assumption, illustrative: each number is tagged."],
         ["Confidence grades", "A official or audited; B company or government document; C press or secondary; D single unverified source."],
         ["Scenarios", "Low, base and high cases plus stress cases that change one input at a time (except the joint tight case)."],
         ["Public sources only", "No proprietary or paywalled data; where a figure exists only behind a paywall it is logged as a gap."]]
    add_table(s, X, 1.4, [2.3, 7.3], T, size=9.5, row_h=0.52, align_right_from=99)

    s = canvas(d, "Units and definitions", "Units, conversions and definitions used in this report",
               ["Tonnes are metric tonnes of contained tellurium (t Te) unless stated.",
                "Prices are US$/kg with purity and location stated.",
                "Purity grades use the N convention (5N = 99.999%)."],
               "SFA (Oxford) units and conventions; definitions.")
    T = [["Term", "Definition"],
         ["t Te", "Metric tonnes of contained tellurium"], ["Gross weight", "Weight of a compound or intermediate (e.g. CdTe), not its tellurium content"],
         ["Te content", "Cu₂Te 50.1%; TeO₂ 79.9%; CdTe 53.2%; Bi₂Te₃ 47.8%; ZnTe 66.1% (by mass)"],
         ["2N … 7N", "99% … 99.99999% purity"], ["t/GW", "Tonnes of tellurium per gigawatt of CdTe modules made (equal to g/kW)"],
         ["Refined output", "Tellurium metal or compound produced by a refinery in a year"],
         ["Capacity", "Stated or permitted annual capacity; not output"],
         ["Captive", "Material returned to its owner (First Solar's loop), not sold on the market"],
         ["Merchant", "Material sold to third parties"],
         ["Base, low, high", "Scenario cases; stress cases change one input from the base case"]]
    add_table(s, X, 1.4, [2.2, 7.4], T, size=9.5, row_h=0.44, align_right_from=99)

    s = canvas(d, "Glossary", "Glossary of terms and companies",
               ["Technical terms are explained where they first appear.", "Companies are listed with their role in tellurium.", "Abbreviations follow the source documents."],
               "SFA (Oxford).")
    T = [["Term", "Meaning", "Term", "Meaning"],
         ["Anode slime", "Residue from copper electrorefining that holds Te, Se and precious metals", "CdTe", "Cadmium telluride, the absorber in First Solar's modules"],
         ["Cu₂Te", "Copper telluride, an intermediate cake from slime treatment", "CZT", "Cadmium zinc telluride, used in X-ray and gamma detectors"],
         ["HgCdTe", "Mercury cadmium telluride, used in infrared sensors", "Bi₂Te₃", "Bismuth telluride, used in thermoelectric coolers"],
         ["Kaldo / TBRC", "Top-blown rotary converter used to smelt slimes", "GDMS", "Glow-discharge mass spectrometry, used to certify 6N–7N"],
         ["§45X", "US advanced manufacturing production tax credit", "FEOC", "US 'foreign entity of concern' rules"],
         ["MOFCOM", "China's Ministry of Commerce", "USGS MCS", "US Geological Survey Mineral Commodity Summaries"],
         ["PCM", "Phase-change memory (GeSbTe)", "BIPV", "Building-integrated photovoltaics"],
         ["5N Plus", "Canadian refiner and CdTe maker", "Vital Materials", "Chinese high-purity and compound producer"],
         ["PTFI", "PT Freeport Indonesia (Manyar refinery)", "PRM", "Planta Recuperadora de Metales, Chile"]]
    add_table(s, X, 1.4, [1.3, 3.5, 1.3, 3.5], T, size=8.5, row_h=0.5, align_right_from=99)

    s = canvas(d, "Scenario assumptions", "Scenario and stress-case assumptions",
               ["Cases differ in CdTe output, intensity, Chinese recovery, new circuits, Korea Zinc and recycling.",
                "Stress cases test the inputs the conclusions depend on.", "All settings are recorded in the model's decision log."],
               "SFA (Oxford) tellurium model assumptions and decisions, 10 Dec 2026.")
    T = [["Input", "Low", "Base", "High"],
         ["CdTe output, 2030 / 2035 (GW)", "16.6 / 13.8", "21.2 / 22.2", "31.6 / 41.9"],
         ["Tellurium per GW, 2030 / 2035 (t)", "same path", "47 / 38", "same path"],
         ["Thermoelectric growth (a year)", "1%", "5%", "9%"],
         ["China refinery output, 2035 (t)", "760", "1,010", "1,260"],
         ["New circuits outside China, 2035 (t)", "15", "140", "235 (incl. Crucible at 50%)"],
         ["Korea Zinc (t a year)", "175", "215", "215"],
         ["Price path, 2030 / 2035 (US$/kg)", "45 / 40", "75 / 65", "180 / 200"]]
    add_table(s, X, 1.4, [3.6, 2.0, 2.0, 2.0], T, size=9.5, row_h=0.42, align_right_from=99)
    T = [["Stress case", "Change from base"],
         ["Korea Zinc left out", "Korea Zinc set to zero"], ["Small captive loop", "Loop scaled to ~50 t (×0.294)"],
         ["Low scrap recovery", "Recovery 0.65 instead of 0.80"], ["Low CdTe intensity", "Tellurium per GW × 0.667"],
         ["Crucible full", "Korea Zinc Crucible at 110 t from 2030"], ["Joint tight", "High demand, Korea 100 t, recovery 0.65, no new circuits or Crucible"]]
    add_table(s, X, 4.95, [3.6, 6.0], T, size=8.5, row_h=0.2, align_right_from=99)

    G = {r["gap_id"]: r for r in R("05_data/clean/gaps.csv")}
    top = [("G001", "China refined output and capacity by plant", "Most of China's ~800 t has no named producer"),
           ("G853", "Korea Zinc 2025 tellurium output", "Decides the 2026–2030 sign"),
           ("G510", "Size and refiner of First Solar's loop", "50 t vs 170 t moves 2026–2028 into deficit"),
           ("G703", "Output of Umicore, Aurubis, LS MnM and others", "Missing supply; surplus likely understated"),
           ("G902", "Chinese approved capacity vs output", "Overhang and price outlook"),
           ("G421", "Tellurium assay of Manyar slimes", "Gate for the largest untapped pool"),
           ("G455", "Indonesian export of Cu₂Te/TeO₂", "Gate for Manyar"),
           ("G444", "Qualification time with CdTe/CZT buyers", "Gate for high-purity conversion"),
           ("G441", "Opex of any tellurium circuit; 5N–7N cost", "Margins rest on estimates"),
           ("G006", "China tellurium metal exports", "Trade flows outside CdTe unknown"),
           ("G905", "Conflicting free price series", "Price paths are illustrative"),
           ("G870", "Reference property values not re-verified", "Some properties left out")]
    s = canvas(d, "Evidence-gap ledger", "Evidence-gap ledger: the gaps that matter most",
               [f"The register holds {len(G)} gaps: {sum(1 for r in G.values() if r['status'] == 'open')} open, "
                f"{sum(1 for r in G.values() if r['status'] == 'partly_closed')} partly closed.",
                "These twelve affect the conclusions or the opportunity gates.", "Each has a search record and a stated effect in the register."],
               "SFA (Oxford) gap register, 10 Dec 2026.")
    T = [["Gap", "What is missing", "Why it matters", "Status"]] + [[g, a, b, (G.get(g, {}).get("status") or "open").replace("_", " ")] for g, a, b in top]
    add_table(s, X, 1.35, [0.7, 4.0, 3.9, 1.0], T, size=8.5, row_h=0.36, align_right_from=99)


def references(d):
    """Reference pages built from every source ID cited in the deck's text."""
    SRCS = {r["source_id"]: r for r in R("05_data/clean/sources.csv")}
    SRCS.update(EXTRA_SOURCES)
    ids = set()
    for sl in d.prs.slides:
        for sh in sl.shapes:
            txt = ""
            if sh.has_text_frame:
                txt = sh.text_frame.text
            elif sh.has_table:
                txt = " ".join(c.text for row in sh.table.rows for c in row.cells)
            for m in re.findall(r"S\d{4}(?:[–-]S?\d{4})?", txt):
                if "–" in m or "-" in m:
                    a, b = re.findall(r"\d{4}", m)
                    if int(b) - int(a) < 12:
                        ids.update(f"S{n:04d}" for n in range(int(a), int(b) + 1))
                    else:
                        ids.update((f"S{a}", f"S{b}"))
                else:
                    ids.add(m)
    ids = sorted(i for i in ids if i in SRCS)
    per = 16
    pages = [ids[i:i + per] for i in range(0, len(ids), per)]
    for k, chunk in enumerate(pages, 1):
        s = wide_canvas(d, f"References ({k})", f"Sources cited in this report ({k} of {len(pages)})",
                        "SFA (Oxford) source register; links as recorded in the register (accessed Dec 2026). Links open in a browser.")
        d.index[-1] = ("content", f"References ({k})")
        T = [["ID", "Title", "Publisher", "Date", "Conf.", "Link"]]
        urls = []
        for i in chunk:
            r = SRCS[i]
            u = (r.get("url") or "").strip()
            urls.append(u if u.startswith("http") else "")
            shown = u.split("://", 1)[-1] if u.startswith("http") else "No public link recorded"
            if len(shown) > 78:
                shown = shown[:77] + "…"
            T.append([i, r["title"][:70], (r.get("publisher") or "")[:30], (r.get("publication_date") or "")[:10], r.get("default_grade") or "", shown])
        gf = add_table(s, 0.55, 1.25, [0.55, 4.25, 1.75, 0.8, 0.4, 4.45], T, size=7, row_h=0.27, align_right_from=99, center_cols=(4,))
        for row, u in enumerate(urls, 1):
            if u:
                run = gf.table.cell(row, 5).text_frame.paragraphs[0].runs[0]
                run.hyperlink.address = u
                run.font.color.rgb = RGBColor.from_string("1565C0")


DEFS = [
    ("Tellurium (Te)", "A rare, brittle, silvery element, about eight times scarcer than gold in the Earth's crust. Used mainly in solar panels and small cooling chips."),
    ("By-product", "Something recovered while producing something else. Almost all tellurium is a by-product of copper refining, so its supply follows copper, not tellurium prices."),
    ("Anode slime", "The sludge left behind when copper is purified by electricity. It collects tellurium, selenium, gold and silver, and is where most tellurium comes from."),
    ("Copper telluride, TeO₂ (intermediates)", "Half-finished tellurium products made from slime. They are shipped to a refiner that turns them into tellurium metal."),
    ("Refining and purification", "Refining turns intermediates into tellurium metal (usually 99.9–99.99% pure). Purification is the extra, slower step to ultra-pure grades."),
    ("Purity grades (2N to 7N)", "The number of nines in the purity. 4N = 99.99% pure; 5N = 99.999%; 7N = 99.99999%. Solar panels need 5N–6N; detectors 6N–7N."),
    ("CdTe (cadmium telluride)", "The compound that absorbs sunlight in First Solar's thin-film panels. It is about 53% tellurium and takes three-quarters of world tellurium demand."),
    ("Thermoelectric", "A small chip (made with bismuth telluride) that moves heat when electricity flows through it. Used to cool lasers in data centres, car seats and medical devices."),
    ("Intensity (t/GW)", "Tonnes of tellurium used for each gigawatt of solar panels made. It is falling as the light-absorbing layer gets thinner, which holds demand down."),
    ("Capacity vs production", "Capacity is what a plant could make; production (output) is what it actually makes. This report never counts capacity as supply."),
    ("Identified market", "The supply and demand we can actually trace to a source. Producers and uses that publish nothing are listed as missing rather than guessed."),
    ("Partial coverage", "A label meaning a total leaves some things out. Here, the missing producers are larger than the missing uses, so the true surplus is probably bigger."),
    ("Captive", "Material a company keeps for its own use and never sells. First Solar's recycled factory scrap is captive: it goes to a refiner and comes straight back."),
    ("Merchant", "Material sold between separate companies on the open market. A standard commodity-industry term, the opposite of captive."),
    ("Physical and merchant views", "The physical view counts all tellurium. The merchant view takes First Solar's captive loop out of both supply and demand, to show the market an outsider can sell into."),
    ("Balance, surplus, deficit", "Balance = supply minus demand in a year. A surplus (+) means more was supplied than used; a deficit (−) means less."),
    ("Tight / tightness", "Market shorthand for supply only just covering demand, or falling short. Buyers struggle to get material, wait longer and pay more."),
    ("Base, low and high cases", "Three versions of the future. Base is our central view; low and high use weaker or stronger demand and supply assumptions."),
    ("Stress case", "A test that changes one assumption from the base case (for example, leaving Korea Zinc out) to see how much the answer depends on it."),
    ("Joint tight case", "Our worst-case test: high demand plus several supply problems at once (less from Korea Zinc, poorer scrap recovery, no new projects)."),
    ("Recovery circuit", "Extra equipment at a copper refinery that captures tellurium from its slime. A 'new circuit' is one added where tellurium is not yet recovered."),
    ("Hub", "A single refinery that buys tellurium intermediates from several copper refineries and turns them into metal."),
    ("Toll refining", "Processing someone else's material for a fee, then returning the product to them, as with First Solar's recycled scrap."),
    ("Payables", "The share of a metal's value that a refinery pays the supplier of its feed. The rest is the refinery's margin."),
    ("Qualification", "The testing a buyer such as a solar or detector maker does before it will accept a new supplier's material. It can take months or years."),
    ("Export licensing", "China's rule, since February 2025, that tellurium and CdTe exports need a government licence for each buyer and use."),
    ("USGS", "The US Geological Survey, a US government agency that publishes the main world statistics for minerals, including tellurium."),
    ("Confidence grades (A–D)", "How much to trust a figure. A = official or audited; B = company or government document; C = press or secondary report; D = single unverified source."),
    ("Value types", "How a figure was made: reported (published), derived (calculated from reported figures), estimate, assumption, or illustrative (an example, not a forecast)."),
    ("Illustrative price path", "A possible price trend that fits the supply–demand picture. It shows a direction, not a forecast, because the full price history is paywalled."),
]


def definitions(d):
    per = 10
    pages = [DEFS[i:i + per] for i in range(0, len(DEFS), per)]
    for k, chunk in enumerate(pages, 1):
        s = wide_canvas(d, f"Plain-English definitions ({k})", f"What the terms in this report mean ({k} of {len(pages)})",
                        "SFA (Oxford).")
        d.index[-1] = ("content", f"Plain-English definitions ({k})")
        T = [["Term", "What it means"]] + [[a, b] for a, b in chunk]
        gf = add_table(s, 0.55, 1.3, [2.9, 9.3], T, size=10, row_h=0.46, align_right_from=99)
        for i in range(1, len(T)):
            for r_ in gf.table.cell(i, 0).text_frame.paragraphs[0].runs:
                r_.font.bold = True
