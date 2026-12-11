"""Chapter 5 – Recycling."""
from deck_lib import *
from data import *

SRC = "SFA (Oxford) tellurium model, 10 Dec 2026"
X, W = 3.24, 9.61
YF = [str(y) for y in range(2024, 2036)]


def flow(fid, y, s="base"):
    return sum(float(r["output_t"]) for r in SUP if r["flow_id"] == fid and r["year"] == y and r["scenario"] == sc(y, s))


def build(d):
    divider(d, "Chapter 5", "Recycling",
            "Captive and merchant recycling, the size of First Solar's loop, and end-of-life panels",
            [("Captive and merchant recycling", "Captive and merchant recycling"), ("How big is the loop?", "Size of the loop"),
             ("End-of-life panels", "End-of-life panels"), ("Merchant recycled tellurium", "Merchant recycled tellurium"),
             ("Chapter summary", "Chapter 5 summary")])

    # 5.1 captive vs merchant
    ns = [flow("F5-001", y) for y in YF]
    eolc = [flow("F5-002", y) for y in YF]
    eolm = [flow("F5-004", y) for y in YF]
    if not any(eolc):
        eolc = [sum(float(r["output_t"]) for r in SUP if r["supply_source"] == "recycling_eol" and r["year"] == y and r["scenario"] == sc(y, "base")) for y in YF]
    s = canvas(d, "Captive and merchant recycling", "Recycling is almost all captive: First Solar's ~170 t loop never reaches market",
               ["First Solar recovers CdTe overspray and scrap, sends it to a third party for refining and gets it back as CdTe.",
                "We estimate that loop at about 170 t of tellurium a year (120–230 t); it is counted once, on both sides of the balance.",
                "End-of-life recycling adds about 8 t today; merchant recycled tellurium sold on the open market is close to zero."],
               "First Solar Corporate Responsibility Reports 2025 and 2026; IEA-PVPS T12-32:2026; 5N Plus Annual Information Forms; "
               f"SFA (Oxford) recycling research; {SRC}.",
               note="Captive = returned to First Solar, not sold. Because demand is measured gross (before scrap), the loop appears as supply; "
                    "it nets to zero physically. The refiner of First Solar's material is not named (5N Plus is the likely one).",
               chart_title="Recycled tellurium by stream, base case, t Te")
    add_chart(s, "colstack", X, 1.6, W, 4.7, YF, [("Manufacturing scrap (captive loop)", [round(v) or None for v in ns]),
                                                  ("End-of-life, returned to First Solar", [round(v) or None for v in eolc]),
                                                  ("End-of-life, sold on the market", [round(v, 1) or None for v in eolm])],
              colors=[NAVY, "7FB3E6", "E0A100"], labels=True, fmt="0", legend=True, gap=40)

    # 5.2 loop size
    yrs = ["2026", "2027", "2030", "2035"]
    s = canvas(d, "Size of the loop", "Loop size is the big unknown: disclosures imply ~50 t, process physics ~170 t",
               ["Process physics (about 22% of CdTe tellurium lost as overspray, 80% recovered) gives about 170 t a year.",
                "First Solar's disclosed 7% recycled semiconductor input implies only about 42–55 t.",
                "With a 50 t loop, 2026–2027 move into deficit (−72 t and −135 t), but the 2030–35 surplus remains."],
               "First Solar EPEAT disclosure 2022 (7% recycled semiconductor input); First Solar CR Reports; IEA-PVPS T12-32:2026; "
               f"{SRC}, base and captive-loop stress case.",
               note="The two estimates may both be right if First Solar does not count in-house scrap recirculation as 'recycled input' under "
                    "EPEAT rules; this is unconfirmed (gap G510). The stress case scales the loop by 0.294 (to about 50 t).",
               chart_title="Loop size: two estimates, and the effect on the supply–demand balance")
    add_text(s, X, 1.55, 3.0, 0.25, [[("Loop estimate, 2025", True), ("   t Te", False)]], size=9)
    add_chart(s, "col", X, 1.8, 3.0, 4.5, ["Process physics", "Disclosure-based"], [("t Te", [170, 50])], colors=[NAVY],
              labels=True, legend=False, gap=60)
    s.shapes[-1].chart.plots[0].series[0].points[1].format.fill.solid()
    s.shapes[-1].chart.plots[0].series[0].points[1].format.fill.fore_color.rgb = RGBColor.from_string("E0A100")
    point_labels(s.shapes[-1].chart.plots[0].series[0], ["~170 (120–230)", "~50 (42–55)"], size=9)
    add_text(s, 6.6, 1.55, 6.2, 0.25, [[("Balance with each loop size", True), ("   t Te, + surplus / − deficit", False)]], size=9)
    add_chart(s, "col", 6.6, 1.8, 6.25, 4.5, yrs, [("Base (loop ~170–180 t)", [bal(y, "base") for y in yrs]),
                                                ("Small loop (~50 t)", [bal(y, "stress_captive_low") for y in yrs])],
              colors=[NAVY, "E0A100"], labels=True, fmt="+#,##0;−#,##0", legend=True, gap=60)

    # 5.3 end of life
    s = canvas(d, "End-of-life panels", "End-of-life panels return little before the 2030s: ~8 t now, ~60 t by 2035",
               ["About 92 GW of CdTe panels were installed in 2002–2025; few have reached end of life yet.",
                "Tellurium in retiring panels rises from about 14 t (2025) to about 40 t (2030) and 100 t (2035).",
                "With collection and recovery losses, about 8, 23 and 61 t are actually recovered, mostly returned to First Solar."],
               "SFA (Oxford) recycling research: CdTe installation cohorts, Weibull retirement and recovery factors; First Solar recycling data "
               "(collected module tonnage, ≥90% semiconductor recovery).",
               note="Base case; ranges: contained 5–28 t (2025), 18–73 t (2030), 55–160 t (2035). Recovered = contained × collection × recovery.",
               chart_title="Tellurium in end-of-life CdTe panels, t Te")
    add_chart(s, "col", X, 1.6, 6.3, 4.7, ["2025", "2030", "2035"], [("Contained in retiring panels", [14, 40, 98]), ("Recovered", [8, 23, 61])],
              colors=["C9D3E0", NAVY], labels=True, legend=True, gap=60)
    stat_cards(s, 9.75, 1.6, 3.1, 4.7, [("~92 GW", "CdTe installed 2002–2025"), ("≥90%", "First Solar semiconductor recovery rate"),
                                         ("136 kt/yr", "First Solar recycling capacity target, end-2026 (modules)")], cols=1, big=18)

    # 5.4 merchant
    s = canvas(d, "Merchant recycled tellurium", "Merchant recycled tellurium stays at a few tonnes a year to 2035",
               ["Of about 220–250 t a year of tellurium in scrap and retiring panels, about 180 t is recovered.",
                "Almost all of it goes back to First Solar; merchant sales are 1 t in 2030 and 3 t in 2035 (base).",
                "Other streams are internal (thermoelectric scrap, ~48 t arising), dissipative (steel, chemicals) or already in refinery output (e-scrap)."],
               "SFA (Oxford) recycling research; IOP 2026 roadmap toward sustainable thermoelectrics; USGS MCS 2026.",
               note="Three volumes: theoretically available (in scrap and retiring panels), realistically recovered, and commercially available "
                    "to buyers other than First Solar. Base case.",
               chart_title="Recycled tellurium: available, recovered and sold on the market, t Te")
    add_chart(s, "col", X, 1.6, 5.9, 4.7, ["2025", "2030", "2035"], [("Theoretically available", [220, 240, 250]), ("Recovered", [180, 180, 180]),
                                                                    ("Sold on the market", [0, 1, 3])],
              colors=["C9D3E0", NAVY, "E0A100"], labels=True, legend=True, gap=50, fmt="0")
    add_table(s, 9.35, 1.6, [1.6, 0.9, 1.0], [["Other stream", "Tellurium", "Status"],
                                              ["Thermoelectric scrap", "~48 t/yr arising", "Mostly recycled in-house"],
                                              ["End-of-life thermoelectrics", "Small", "Lab or pilot"],
                                              ["E-scrap", "Very small", "Already in refinery output"],
                                              ["Steel, chemicals", "Dissipative", "Not recoverable"],
                                              ["Detector scrap", "<10 t?", "Tolled by 5N Plus"]], size=8, row_h=0.42, align_right_from=99)

    # 5.5 summary
    s = canvas(d, "Chapter 5 summary", "Recycling supports First Solar, not the open market",
               ["The captive loop is about 13% of identified supply, but it only offsets First Solar's own gross demand.",
                "Its size is uncertain (50–170 t), which matters for 2026–2027 but not for 2030–2035.",
                "End-of-life volumes grow after 2030 and could become a merchant opportunity only if First Solar does not take them."],
               f"{SRC}; chapter 5 sources.", chart_title="Key figures")
    stat_cards(s, X, 1.6, W, 1.65, [("~170 t", "First Solar's captive loop, 2025 (process estimate)"), ("~50 t", "Loop size implied by disclosures"),
                                    ("~61 t", "End-of-life tellurium recovered, 2035 (base)"), ("≤3 t", "Merchant recycled tellurium, 2035 (base)")], big=20)
    add_text(s, X, 3.5, W, 0.25, [[("Biggest unknowns", True)]], size=10)
    add_text(s, X, 3.8, W, 2.4, ["Who refines First Solar's recovered material, and at what yield.",
                                 "Whether in-house scrap recirculation is included in First Solar's 7% recycled-input figure.",
                                 "Chinese and European recyclers' tellurium volumes (not researched in public sources).",
                                 "Retirement timing of early CdTe fleets, which drives end-of-life volumes after 2030."], size=10)


def bal(y, s, k="balance_t"):
    r = BAL.get((y, sc(y, s)))
    return float(r[k]) if r and r[k] not in ("", None) else None
