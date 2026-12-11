"""Chapter 7 – Supply–demand balance and sensitivities."""
from deck_lib import *
import flow
from deck_lib import _common
from data import *

SRC = "SFA (Oxford) tellurium model, 10 Dec 2026"
X, W = 3.24, 9.61
YF = [str(y) for y in range(2024, 2036)]


def bal(y, s, k="balance_t"):
    r = BAL.get((y, sc(y, s)))
    return float(r[k]) if r and r[k] not in ("", None) else None


def build(d):
    divider(d, "Chapter 7", "Supply–demand balance and sensitivities",
            "The base-case balance, physical and merchant views, stress cases and what the answer depends on",
            [("Base-case balance", "Supply and demand"), ("Physical and merchant views", "Physical and merchant views"),
             ("All cases and stress cases", "Balance by case"), ("Korea Zinc and the recycling loop", "Two producers decide the near term"),
             ("What coverage leaves out", "Coverage and the balance"), ("Supply concentration", "Supply concentration"),
             ("Sensitivities", "Balance sensitivities"), ("The 2025 reconciliation", "2025 reconciliation"),
             ("Can supply keep up without new mines?", "Keeping up without new mines"), ("Chapter summary", "Chapter 7 summary")])

    # 7.1 fan chart (template 45, as in the pilot)
    s = d.clone(45, "content", "Supply and demand")
    Y2 = [str(y) for y in range(2013, 2036)]
    g2 = supply_by_group(Y2)
    tot = {y: total_supply(y) for y in Y2}
    hi = {y: total_supply(y, "high") for y in Y2}
    lo = {y: total_supply(y, "low") for y in Y2}
    fc = lambda y: int(y) >= 2025
    z = lambda y, v: 0 if y == "2025" else v
    operating = {y: g2["China"].get(y, 0) + g2["Other refiners"].get(y, 0) + g2["Kankberg (Sweden)"].get(y, 0) for y in Y2}
    ser2 = [("Supply history", [round(tot[y]) if int(y) <= 2025 else None for y in Y2]),
            ("Operating refiners and mine", [z(y, round(operating[y])) if fc(y) else None for y in Y2]),
            ("Korea Zinc", [z(y, round(g2["Korea Zinc"].get(y, 0))) if fc(y) else None for y in Y2]),
            ("Recycling (mostly captive)", [z(y, round(g2["Recycling"].get(y, 0))) if fc(y) else None for y in Y2]),
            ("New circuits (possible)", [z(y, round(g2["New circuits"].get(y, 0))) if fc(y) else None for y in Y2]),
            ("Upside in the high case", [z(y, max(0, round(hi[y] - tot[y]))) if fc(y) else None for y in Y2]),
            ("Supply: history, then base case", [round(tot[y]) for y in Y2]),
            ("Supply: low case", [round(lo[y]) if fc(y) else None for y in Y2]),
            ("Supply: high case", [round(hi[y]) if fc(y) else None for y in Y2]),
            ("Demand: base case", [round(demand_total(y)) if demand_total(y) else None for y in Y2])]
    chs = shape(s, "Supply and demand fan chart")
    replace_chart(chs.chart, Y2, ser2)
    auto_axis(chs.chart)
    for nm in [f"Callout {i}" for i in range(1, 8)] + [f"Callout {i} leader" for i in range(1, 8)] + [f"Gap bracket {i}" for i in (1, 2, 3)]:
        delete(shape(s, nm))
    frac = 0.0151 + 0.8675 * (12.5 / 22)
    xdiv = chs.left + int(chs.width * frac)
    shape(s, "Line 25").left = xdiv
    shape(s, "Forecast label").left = xdiv + Inches(0.05)
    shape(s, "History label").left = xdiv - Inches(0.89)
    set_paras(shape(s, "Chart title"), ["World tellurium supply and demand, 2013–2035: base-case supply by status, with low and high supply cases"])
    set_paras(shape(s, "Axis unit"), ["t Te"])
    _common(s, "Supply and demand", "Base case: balanced in 2027, then a surplus of ~200 t in 2030 and ~450 t in 2035",
            ["Base-case supply of about 1,620 t in 2030 exceeds demand of about 1,420 t; the surplus grows to about 450 t by 2035 as solar demand eases.",
             "2027 is close to balance (−8 t) while new circuits and Chinese recovery ramp up.",
             "In the high-demand case the market is short by about 190 t in 2030 and 280 t in 2035; without Korea Zinc, the base case is short until 2030."],
            f"{SRC}; supply cases low, base and high; base-case demand.")
    set_paras(shape(s, "Slide note"), ["Identified market, partial coverage. Coloured bands split base-case supply and sum to the base-case line; the pale band "
                                       "is the extra supply in the high case. Demand starts in 2024 (no continuous public series before). Supply before 2022 "
                                       "excludes Korea Zinc; before 2024, the captive loop."])

    # 7.2 physical vs merchant
    yrs = ["2025", "2030", "2035"]
    s = canvas(d, "Physical and merchant views", "Physical and merchant views give the same surplus but a smaller market",
               ["The physical view counts all supply and gross demand: about 1,420 t against 1,320 t in 2025.",
                "The merchant view removes First Solar's captive loop from both sides: about 1,240 t against 1,140 t.",
                "The surplus is the same in both views; market size and opportunity figures in this report use the merchant view."],
               f"{SRC}, base case, captive and merchant views.",
               note="Captive supply = First Solar's scrap loop and end-of-life panels returned to it (about 180 t a year). It is removed from "
                    "supply and from demand in the merchant view.",
               chart_title="Supply and demand in the physical and merchant views, base case, t Te")
    add_chart(s, "col", X, 1.6, W, 4.7, yrs, [("Supply, physical", [bal(y, "base", "supply_t") for y in yrs]),
                                             ("Demand, physical", [bal(y, "base", "demand_t") for y in yrs]),
                                             ("Supply, merchant", [bal(y, "base", "merchant_supply_t") for y in yrs]),
                                             ("Demand, merchant", [bal(y, "base", "merchant_demand_t") for y in yrs])],
              colors=[NAVY, "D62D20", "7FB3E6", "F2A27A"], labels=True, legend=True, gap=60)

    # 7.3 all cases
    cases = [("base", "Base"), ("low", "Low demand"), ("high", "High demand"), ("stress_korea_excluded", "Korea Zinc left out"),
             ("stress_captive_low", "Small captive loop (~50 t)"), ("stress_low_scrap_recovery", "Low scrap recovery"),
             ("stress_low_cdte_intensity", "Low CdTe intensity"), ("stress_crucible_full", "Crucible at full 110 t"),
             ("stress_joint_tight", "Joint tight case")]
    yy = [str(y) for y in range(2025, 2036)]
    s = canvas(d, "Balance by case", "High demand and joint tightness give deficits; low intensity a large surplus",
               ["Only the high-demand and joint tight cases stay in deficit to 2035 (joint: about −640 t); without Korea Zinc, to 2030.",
                "Low CdTe intensity (a third less tellurium per GW) gives the largest surplus, about +690 t by 2035.",
                "Every other case is in surplus from 2031; Korea and the loop matter mainly before 2030."],
               f"{SRC}, low, base and high cases and stress cases (each changes one input from the base case, except the joint case).",
               note="Joint tight case: high demand, Korea Zinc at 100 t, scrap recovery 0.65 and no Manyar, other new circuits or Crucible.",
               chart_title="Supply–demand balance by case, t Te (+ surplus, − deficit)")
    cols = [NAVY, "7FB3E6", "D62D20", "E0A100", "F2A27A", "6B7280", "2E9E5B", "7B4FA0", "000000"]
    add_chart(s, "line", X, 1.6, W, 4.7, yy, [(n, [bal(y, k) for y in yy]) for k, n in cases], colors=cols, legend=True,
              line_styles=[None, "dash", "dash", None, None, "dot", "dot", "dot", "dash"], fmt="#,##0")

    # 7.4 Korea and loop
    yy2 = [str(y) for y in range(2025, 2031)]
    s = canvas(d, "Two producers decide the near term", "Korea Zinc and First Solar's loop, both uncounted, decide the near-term sign",
               ["With Korea Zinc left out, the base case is in deficit every year to 2030.",
                "With a ~50 t loop, 2026–2028 are in deficit, by up to about 135 t in 2027.",
                "Both are company-specific facts, so a buyer can check them directly; neither changes the 2035 surplus."],
               f"{SRC}, base case and stress cases.",
               note="Korea Zinc output from company reports (215 t); loop size from process physics (~170 t) or disclosures (~50 t).",
               chart_title="Balance in the base case and with Korea Zinc or the loop changed, t Te")
    add_chart(s, "col", X, 1.6, W, 4.7, yy2, [("Base", [bal(y, "base") for y in yy2]), ("Korea Zinc left out", [bal(y, "stress_korea_excluded") for y in yy2]),
                                             ("Small loop (~50 t)", [bal(y, "stress_captive_low") for y in yy2])],
              colors=[NAVY, "E0A100", "F2A27A"], labels=True, fmt="+#,##0;−#,##0", legend=True, gap=60)

    # 7.5 coverage and balance
    s = canvas(d, "Coverage and the balance", "Missing producers would widen the surplus, not narrow it",
               ["Unreported refiners (Umicore 150 t, LS MnM 50 t and US copper telluride ~20 t of capacity) sit on the supply side.",
                "Missing demand is small: phase-change memory (about 4 t) and a one-off US stockpile request (up to 37 t).",
                "So the identified surplus is more likely understated than overstated."],
               f"{SRC}, coverage table; company reports (S8544, S8554, S8572); US DLA request (S8016).",
               note="Upper bounds are capacities or one-off requests, not output, and are never added to the modelled totals. Some of the "
                    "missing refiners' feed may already be counted elsewhere.",
               chart_title="2030 base-case balance and what coverage leaves out (upper bounds), t Te")
    cats = ["2030 balance (base)", "Umicore capacity", "LS MnM capacity", "US Cu₂Te capacity", "Phase-change memory", "US stockpile request (one-off)"]
    inv = [0, 204, 354, 404, 420, 383]
    val = [204, 150, 50, 20, 4, 37]
    gf = add_chart(s, "colstack", X, 1.6, W, 4.7, cats, [("base", inv), ("t Te", val)], colors=["FFFFFF", NAVY], legend=False, gap=40)
    ser = gf.chart.plots[0].series
    ser[0].format.fill.background()
    for j in (1, 2, 3):
        pt = ser[1].points[j]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string("7FB3E6")
    for j in (4, 5):
        pt = ser[1].points[j]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string("F2A27A")
    point_labels(ser[1], ["+204", "up to +150", "up to +50", "up to +20", "about −4", "up to −37"], size=9, color=["FFFFFF", "212745", "212745", "212745", "212745", "212745"])

    # 7.6 concentration
    shares = {}
    for y in ("2025", "2030", "2035"):
        gg = supply_by_group([y])
        t = total_supply(y)
        shares[y] = {k: gg[k].get(y, 0) / t * 100 for k in ("China", "Korea Zinc", "Other refiners", "Kankberg (Sweden)", "New circuits", "Recycling")}
    s = canvas(d, "Supply concentration", "China supplies about 56–57% of identified tellurium through 2035",
               ["China's share stays at about 56% in 2025, 57% in 2030 and 56% in 2035.",
                "Korea Zinc's share falls from 15% to 12% as others grow; new circuits reach about 8% by 2035.",
                "On the USGS basis (without Korea and recycling) China's share is about 78%."],
               f"{SRC}, base case.", chart_title="Shares of identified supply, base case, %")
    keys = ["China", "Korea Zinc", "Other refiners", "Kankberg (Sweden)", "New circuits", "Recycling"]
    add_chart(s, "barstack", X, 1.6, W, 4.7, ["2025", "2030", "2035"], [(k, [round(shares[y][k], 1) for y in ("2025", "2030", "2035")]) for k in keys],
              colors=["D62D20", "1565C0", "6B7280", "7B4FA0", "E0A100", "2E9E5B"], labels=True, fmt='0"%"', legend=True, gap=50)

    # 7.7 balance sensitivities
    SS = [r for r in R("04_research/WP8_integration/supporting_sensitivity.csv") if r["balance_change_2035_t"] not in ("", None)
          and r["balance_change_2030_t"] not in ("", None) and r["variable"] not in ("Joint tightness",) and float(r["balance_change_2035_t"]) != 0]
    SS = [r for r in SS if not r["variable"].startswith("Korea Zinc")]  # Korea rows predate the 215 t base; recomputed below
    SS.append({"variable": "Korea Zinc excluded", "balance_change_2030_t": bal("2030", "stress_korea_excluded") - bal("2030", "base"),
               "balance_change_2035_t": bal("2035", "stress_korea_excluded") - bal("2035", "base")})
    SS.append({"variable": "Korea Zinc at 175 t (low case level)", "balance_change_2030_t": -40, "balance_change_2035_t": -40})
    for r in SS:
        for code in (" L1", " L2", " L3", " L4"):
            r["variable"] = r["variable"].replace(code, "")
    SS = sorted(SS, key=lambda r: -abs(float(r["balance_change_2035_t"])))[:12]
    s = canvas(d, "Balance sensitivities", "China's recovery path, CdTe deployment and intensity move the balance most",
               ["China's slime recovery (low or high path) moves the 2035 balance by about ±250 t.",
                "CdTe deployment and tellurium per GW are the main demand-side levers.",
                "Leaving Korea Zinc out moves the balance by 215 t, the same amount in every year."],
               f"{SRC}, one-at-a-time sensitivities on the base-case balance.",
               note="Each bar changes one input from the base case. The joint tight case (−669 t in 2030, −1,174 t in 2035 against base) "
                    "is left off the chart for scale.",
               chart_title="Change in the base-case balance from one change, t Te")
    add_chart(s, "bar", X, 1.6, W, 4.7, [r["variable"] for r in SS], [("2030", [float(r["balance_change_2030_t"]) for r in SS]),
                                                                    ("2035", [float(r["balance_change_2035_t"]) for r in SS])],
              colors=["7FB3E6", NAVY], labels=True, fmt="+#,##0;−#,##0", legend=True, gap=40, font_size=7)

    # 7.8 2025 reconciliation
    s = canvas(d, "2025 reconciliation", "2025: about 1,030 t on the USGS basis, plus Korea and the loop, vs 1,317 t",
               ["The USGS world total (about 1,000 t, rounded) covers country refinery output only.",
                "Adding Korea Zinc (215 t) and First Solar's captive loop (178 t) gives identified supply of about 1,420 t.",
                "Against identified demand of about 1,320 t, that leaves an unallocated 100 t: stock build, unreported use or overstated supply."],
               f"{SRC}, 2025 estimates; USGS MCS 2026 (S0001); Korea Zinc (S8002, S8004); First Solar and recycling research.",
               note="The model's USGS-basis lines sum to 1,026 t because it uses unrounded country figures and the Jiangxi Copper report.",
               chart_title="From USGS refinery output to identified supply and demand, 2025, t Te")
    cats = ["USGS-basis refinery output", "Korea Zinc", "Captive recycling loop", "Identified supply", "Identified demand", "Unallocated"]
    usgs = total_supply("2025") - 215 - 178.0
    inv = [0, usgs, usgs + 215, 0, 0, bal("2025", "base", "demand_t")]
    val = [usgs, 215, 178, total_supply("2025"), bal("2025", "base", "demand_t"), bal("2025", "base")]
    gf = add_chart(s, "colstack", X, 1.6, W, 4.7, cats, [("base", [round(v) for v in inv]), ("t Te", [round(v) for v in val])],
                   colors=["FFFFFF", NAVY], legend=False, gap=40)
    ser = gf.chart.plots[0].series
    ser[0].format.fill.background()
    for j, c in ((1, "1565C0"), (2, "2E9E5B"), (4, "D62D20"), (5, "C9D3E0")):
        pt = ser[1].points[j]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string(c)
    point_labels(ser[1], [f"{v:,.0f}" for v in val], size=10, color=["FFFFFF", "FFFFFF", "FFFFFF", "FFFFFF", "FFFFFF", "212745"])

    # 7.9 keeping up
    s = canvas(d, "Keeping up without new mines", "Can supply keep up without new mines? Yes in base and low cases; no in high",
               ["In the base and low cases, supply from existing refiners, new circuits and recycling exceeds demand from 2028.",
                "In the high case, demand outruns supply by about 190 t in 2030 and 280 t in 2035; new mines could not close that gap in time.",
                "The fastest extra supply would come from better slime recovery and new circuits, not from mines."],
               f"{SRC}; mine economics (chapter 1).", chart_title="The answer by case")
    stat_cards(s, X, 1.6, W, 1.6, [("Base: yes", f"Surplus of about {bal('2030', 'base'):+,.0f} t in 2030 and {bal('2035', 'base'):+,.0f} t in 2035"),
                                    ("Low: yes", f"Surplus of about {bal('2030', 'low'):+,.0f} t in 2030 and {bal('2035', 'low'):+,.0f} t in 2035"),
                                    ("High: no", f"Deficit of about {abs(bal('2030', 'high')):,.0f} t in 2030 and {abs(bal('2035', 'high')):,.0f} t in 2035")], big=22)
    add_text(s, X, 3.5, W, 0.25, [[("What would close a high-case gap", True)]], size=10)
    add_text(s, X, 3.8, W, 1.8, ["Higher capture at Chinese refiners (high path adds about 250 t by 2035).",
                                 "Circuits at Manyar, Adani and Crucible running at design (about 100–200 t).",
                                 "Lower CdTe intensity, which would cut demand by up to a third.",
                                 "Not new mines: tellurium is 2–5% of ore revenue even in telluride ores, and Deer Horn holds only 93 t."], size=10)

    # 7.10 summary
    s = canvas(d, "Chapter 7 summary", "A surplus in the base case, a deficit only if solar demand runs high",
               ["The base case is in surplus except for 2027, and the surplus grows to about 450 t by 2035.",
                "Korea Zinc and First Solar's loop decide the sign before 2030; solar demand decides it after.",
                "Coverage gaps point to a larger surplus, not a smaller one."],
               f"{SRC}; chapter 7 sources.", chart_title="Key figures")
    stat_cards(s, X, 1.6, W, 1.65, [(f"{bal('2030', 'base'):+,.0f} t", "Base balance, 2030"), (f"{bal('2035', 'base'):+,.0f} t", "Base balance, 2035"),
                                    (f"{bal('2035', 'high'):+,.0f} t".replace("-", "−"), "High-demand balance, 2035"),
                                    (f"{bal('2035', 'stress_joint_tight'):+,.0f} t".replace("-", "−"), "Joint tight case, 2035")], big=20)
    add_text(s, X, 3.5, W, 0.25, [[("Biggest unknowns", True)]], size=10)
    add_text(s, X, 3.8, W, 2.4, ["Stock changes: the 2025 unallocated 100 t could be stock build ahead of export licensing.",
                                 "The true size of First Solar's loop and of Korea Zinc's future output.",
                                 "Output of refiners that publish nothing (Umicore, Aurubis, LS MnM).",
                                 "First Solar's US build-out after 2029, which decides high versus base demand."], size=10)
