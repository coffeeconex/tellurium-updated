"""Chapter 1 – Tellurium: a small, opaque by-product market."""
from deck_lib import *
import flow
from data import *

SRC = "SFA (Oxford) tellurium model, 10 Dec 2026"
X, W = 3.24, 9.61


def build(d):
    divider(d, "Chapter 1", "Tellurium: a small, opaque by-product market",
            "What tellurium is, where it occurs, how it is recovered and refined, and where it goes",
            [("Properties and traded forms", "Properties and forms"), ("Material flow", "The tellurium value chain"), ("Processing routes", "Processing routes"),
             ("Occurrence and grades", "Occurrence and grades"), ("The only reporting mine", "Kankberg"),
             ("Resources and reserves", "Resources and reserves"), ("Mine economics", "Mine economics"),
             ("Tellurium in copper anode slimes", "Anode slime pool"), ("Recovery routes", "Recovery routes"),
             ("Purification to 5N–7N", "Purification"), ("Flows in 2025", "Tellurium flows, 2025"),
             ("Chapter summary", "Chapter 1 summary")])

    # 1.1 properties
    s = canvas(d, "Properties and forms", "Tellurium is used for what it does in semiconductors and alloys, not its mass",
               ["Tellurium (Te, element 52) is a brittle, silvery semi-metal that melts at about 450 °C.",
                "Its value lies in compounds: cadmium telluride absorbs sunlight, bismuth telluride turns heat into electricity.",
                "It is traded as intermediates (Cu2Te, TeO2), as 2N–4N metal and as 5N–7N metal and compounds."],
               "Fenix Advanced Materials datasheet (S7016); Sigma-Aldrich (S8810); stoichiometric Te shares calculated by SFA (Oxford); "
               "USGS Mineral Commodity Summaries 2026 (S0001).",
               note="Boiling point, band gaps and exposure limits are standard reference values that were not re-verified from a primary "
                    "source for this study, so they are not shown (gap G870). Te share is by mass in the pure compound.")
    add_text(s, X, 1.3, 4.3, 0.25, [[("Physical properties of tellurium", True)]], size=10)
    add_table(s, X, 1.65, [2.4, 1.9], [["Property", "Value"], ["Atomic number", "52"], ["Atomic weight", "127.60 g/mol"],
                                       ["Density, solid at room temperature", "6.24 g/cm³"], ["Density, liquid at melting point", "5.70 g/cm³"],
                                       ["Melting point", "449.5 °C"], ["Group in periodic table", "16 (chalcogens, with S and Se)"],
                                       ["Upper-crust abundance", "about 3 ppb"]], size=9, row_h=0.32, align_right_from=99)
    add_text(s, X, 4.6, 4.3, 1.5, ["Crustal abundance from USGS Professional Paper 1802-R (Goldfarb et al., 2017), which puts tellurium "
                                    "at roughly one-eighth the abundance of gold."], size=8.5, italic=True, color="595959")
    add_text(s, 7.9, 1.3, 4.9, 0.25, [[("Tellurium content of traded forms", True), ("   % Te by mass", False)]], size=10)
    add_chart(s, "bar", 7.9, 1.65, 4.9, 4.5, ["TeO₂ (oxide)", "ZnTe", "CdTe (solar)", "Cu₂Te (intermediate)", "Bi₂Te₃ (thermoelectric)"],
              [("Te share", [79.9, 66.1, 53.2, 50.1, 47.8])], colors=[NAVY], labels=True, fmt='0.0"%"', legend=False, gap=50, axis_max=100)

    # 1.2 material flow (scandium-deck style)
    s = canvas(d, "The tellurium value chain", "Tellurium flows one way, from copper slimes to solar panels, with one loop",
               ["Tellurium enters the chain almost only through copper refining, so supply follows copper, not tellurium prices.",
                "Most tellurium in copper ore is lost to tailings, and refiners recover only about half of what reaches the slime.",
                "Recycling is a closed loop for First Solar's scrap; end-of-life panels are not yet recovered at scale."],
               "SFA (Oxford) material-flow analysis; tellurium model 2025 estimates; slime-pool estimate; "
               "First Solar CR Reports; USGS MCS 2026 (S0001).",
               note="Illustrative; boxes and arrows are not to scale. Uses are 2025 estimates (total about 1,317 t). Losses are typical ranges from plant "
                    "data and studies; no producer reports a whole-route recovery.")
    import flow
    add_text(s, X, 1.28, 6.0, 0.25, [[("Tellurium material flow, from host stream to end use", True)]], size=10)
    add_text(s, X, 1.5, 2.0, 0.2, [[("Host streams (Te as by-product)", True)]], size=7.5)
    hosts = [("Copper ore and concentrate", "porphyry, VMS; ~1 ppm Te", "plain"), ("Lead–zinc residues", "Korea Zinc, Hunan", "plain"),
             ("Gold–telluride ore", "Kankberg (Sweden)", "plain"), ("Bismuth–tellurium veins", "Sichuan, no output published", "pilot"),
             ("Deer Horn and other deposits", "exploration only", "pilot")]
    hy = 1.75
    for i, (t, dsc, k) in enumerate(hosts):
        flow.box(s, X, hy + i * 0.5, 1.42, 0.42, t, dsc, kind=k, size=7.5)
    # trunk from hosts into recovery
    flow.arrow(s, X + 1.45, hy + 0.21, X + 1.68, hy + 0.21, head=False)
    for i in range(1, 5):
        flow.arrow(s, X + 1.45, hy + i * 0.5 + 0.21, X + 1.6, hy + i * 0.5 + 0.21, head=False, dashed=(i >= 3))
    flow.arrow(s, X + 1.6, hy + 0.21, X + 1.6, hy + 4 * 0.5 + 0.21, head=False)
    my, mh, bw, g = 2.2, 0.72, 0.78, 0.14
    xs = [X + 1.7 + i * (bw + g) for i in range(7)]
    steps = [("Smelting and electro-refining", ">98% of anode Te to slime", "process"), ("Anode slime", "1–4% Te", "material"),
             ("Slime treatment", "leach, cementation", "process"), ("Cu₂Te, TeO₂", "50% / 80% Te", "material"),
             ("Refining", "electrowinning, reduction", "process"), ("Te metal", "2N–4N", "material"),
             ("Purification, compounds", "distillation, zone refining; CdTe, Bi₂Te₃", "process")]
    for i, (t, dsc, k) in enumerate(steps):
        flow.box(s, xs[i], my, bw, mh, t, dsc, kind=k, size=7.5)
        if i:
            flow.arrow(s, xs[i - 1] + bw + 0.01, my + mh / 2, xs[i] - 0.01, my + mh / 2)
    flow.arrow(s, X + 1.6, my + mh / 2, xs[0] - 0.01, my + mh / 2)
    # uses column
    ux = xs[6] + bw + 0.18
    uw = X + W - ux
    add_text(s, ux, 1.5, uw, 0.2, [[("Uses, 2025 (t Te)", True)]], size=7.5)
    uses = [("CdTe solar: ~956 t", "5N–6N; panel life ~30 years"), ("Thermoelectrics: ~185 t", "5N–7N"),
            ("Steel, copper alloys: ~130 t", "2N–3N; dissipated"), ("Rubber, other: ~27 t", "2N–3N; dissipated"),
            ("Infrared, detectors: ~19 t", "6N–7N")]
    for i, (t, dsc) in enumerate(uses):
        flow.box(s, ux, 1.75 + i * 0.44, uw, 0.38, t, dsc, kind="material", size=7.5)
    flow.box(s, ux, 1.75 + 5 * 0.44, uw, 0.24, "In-use stock", None, kind="process", size=7.5)
    flow.arrow(s, xs[6] + bw + 0.01, my + mh / 2, ux - 0.01, my + mh / 2)
    # recycling loop
    rx, ry = xs[4] + 0.1, 3.45
    flow.box(s, rx, ry, 1.6, 0.34, "Recycling", "First Solar scrap ~170 t (captive)", kind="plain", size=7.5)
    flow.arrow(s, ux, 1.75 + 0.19, ux - 0.12, 1.75 + 0.19, head=False, color=NAVY)
    flow.arrow(s, ux - 0.12, 1.94, ux - 0.12, ry + 0.17, head=False, color=NAVY)
    flow.arrow(s, ux - 0.12, ry + 0.17, rx + 1.6, ry + 0.17, color=NAVY)
    flow.arrow(s, rx, ry + 0.17, xs[4] + bw / 2 - 0.25, ry + 0.17, head=False, color=NAVY)
    flow.arrow(s, xs[4] + bw / 2 - 0.25, ry + 0.17, xs[4] + bw / 2 - 0.25, my + mh + 0.01, color=NAVY)
    flow.arrow(s, ux + uw / 2, 1.75 + 5 * 0.44 + 0.24, ux + uw / 2, 4.35, color=NAVY, dashed=True, head=False)
    flow.arrow(s, ux + uw / 2, 4.35, rx + 0.8, 4.35, color=NAVY, dashed=True, head=False)
    flow.arrow(s, rx + 0.8, 4.35, rx + 0.8, ry + 0.35, color=NAVY, dashed=True)
    add_text(s, rx + 0.85, 4.12, 2.0, 0.2, ["end-of-life panels: ~8 t (not at scale)"], size=6.5, italic=True, color="595959")
    # losses
    ly = 4.75
    losses = [(X + 0.05, 1.35, "~90% of ore Te to tailings", "before smelting"),
              (xs[1] - 0.25, 1.35, "Te left in untreated slime", "~1,100 t of ~2,100 t (2025)"),
              (xs[3] + 0.1, 1.3, "Refining losses", "slag 10–30%; yield 93–97.5%"),
              (ux, uw, "Dissipated in use", "alloys, rubber, chemicals")]
    for lx, lw, t, dsc in losses:
        flow.box(s, lx, ly, lw, 0.4, t, dsc, kind="loss", size=7)
    flow.arrow(s, X + 0.72, hy + 4 * 0.5 + 0.42, X + 0.72, ly - 0.01)
    flow.arrow(s, xs[1] + bw / 2, my + mh + 0.01, xs[1] + bw / 2, ly - 0.01)
    flow.arrow(s, xs[3] + bw / 2 + 0.2, my + mh + 0.01, xs[3] + bw / 2 + 0.2, ly - 0.01)
    # sink bar
    flow.bar(s, X, 5.42, 1.45, 0.3, "Earth's crust, ~3 ppb Te", fill="0A386A", color="FFFFFF", size=7.5)
    flow.bar(s, X + 1.55, 5.42, W - 1.55, 0.3, "Tailings, slag, untreated slime and dissipated tellurium", size=7.5)
    for lx, lw, t, dsc in losses:
        flow.arrow(s, lx + lw / 2, ly + 0.41, lx + lw / 2, 5.41)
    flow.legend(s, X, 5.9, [("process", "Process step"), ("material", "Material or product"), ("pilot", "Not producing or exploration"),
                            ("loss", "Loss"), ("recycle", "Recycling (dashed = not at scale)")])

    # 1.2b processing routes grid (scandium-deck style)
    s = canvas(d, "Processing routes", "Tellurium comes from copper, lead–zinc and gold streams, plus recycled CdTe",
               ["All commercial tellurium is a by-product: of copper refining, lead–zinc smelting or one gold mine, or recycled CdTe scrap.",
                "Every route yields an intermediate (Cu₂Te, TeO₂ or sodium tellurite) refined to 2N–4N metal.",
                "Purity above 4N is a separate step, done by a few specialists."],
               "SFA (Oxford) refinery, technology and company research; company reports (Jiangxi Copper, Korea Zinc, Boliden, Rio Tinto, "
               "First Solar, 5N Plus); USGS MCS 2026.",
               note="Recoveries are plant or study figures; no producer reports a whole-route recovery.")
    TX, TW = X, 3.95
    sec = [("Copper anode slimes (about 70% of supply):", [
              "Refiners leach copper from the slime, cement tellurium as copper telluride (Cu₂Te), then leach and electrowin it. "
              "Recovery runs from about 30% (slime smelting) to 75–90% (full leach routes).",
              "Examples: Jiangxi Copper, Daye and Yunnan (China); Japanese majors; Kennecott (US) makes Cu₂Te only."]),
           ("Lead–zinc residues (about 15%):", [
              "Korea Zinc's Onsan smelter recovers 133–215 t a year from zinc and lead residues; Hunan Silver and Zhuzhou do so in China."]),
           ("Gold–telluride ore (about 3%):", [
              "Kankberg (Sweden) leaches tellurium from its concentrate and sells it for refining, mainly in China. Other telluride gold mines leave it in tailings."]),
           ("Recycled CdTe (about 13%, captive):", [
              "First Solar's scrap is refined by a third party and returned as CdTe; end-of-life panels add about 8 t."]),
           ("Refining to end products:", [
              "Intermediates are reduced or electrowon to 2N–4N metal. Vacuum distillation gives 5N; zone refining 6N–7N, certified by GDMS."])]
    ty = 1.35
    for h, buls in sec:
        add_text(s, TX, ty, TW, 0.22, [[(h, True)]], size=8.5, color=NAVY)
        ty += 0.22
        tb = add_text(s, TX, ty, TW, 0.6, [f"• {b_}" for b_ in buls], size=8)
        ty += 0.17 * sum(1 + len(b_) // 72 for b_ in buls) + 0.08
    add_text(s, 7.35, 1.28, 5.5, 0.25, [[("Tellurium processing routes, from host stream to product", True)]], size=10)
    cols = [("Copper ore", "Smelter and electro-refinery", "Anode slime", "Leach, cementation", "plain"),
            ("Zinc–lead ore", "Zinc–lead smelter", "Residues, dusts", "Leach, precipitation", "plain"),
            ("Gold–telluride ore", "Flotation (Kankberg)", "Te in concentrate", "Hot leach, cementation", "plain"),
            ("CdTe scrap and panels", "Shredding, leaching", "Semiconductor material", "Third-party refining", "plain"),
            ("Bi–Te veins, tailings", "Sichuan veins; tailings studies", "No output published", "Studies only", "pilot")]
    cx0, cw, cg = 7.35, 0.98, 0.1
    for j, col in enumerate(cols):
        cx = cx0 + j * (cw + cg)
        kind = col[4]
        for i, t in enumerate(col[:4]):
            yy = 1.6 + i * 0.62
            flow.box(s, cx, yy, cw, 0.5, t, None, kind=kind, size=7.5)
            if i:
                flow.arrow(s, cx + cw / 2, yy - 0.11, cx + cw / 2, yy - 0.01, dashed=(kind == "pilot"))
        flow.arrow(s, cx + cw / 2, 1.6 + 3 * 0.62 + 0.51, cx + cw / 2, 4.05, dashed=(kind == "pilot"))
    flow.box(s, cx0, 4.06, 5 * cw + 4 * cg, 0.36, "Tellurium intermediate: Cu₂Te, TeO₂ or sodium tellurite", None, kind="material", size=8)
    flow.arrow(s, cx0 + 2.6, 4.43, cx0 + 2.6, 4.6)
    flow.box(s, cx0 + 1.3, 4.6, 2.6, 0.36, "Refined tellurium 2N–4N", None, kind="process", size=8.5)
    add_text(s, cx0, 5.88, 5.4, 0.3, ["Most volume is 3N–4N; 5N–7N is made by a few specialists (5N Plus, Fenix, Vital, Hengbang)."],
             size=7, italic=True, color="595959", align=PP_ALIGN.CENTER)
    prods = [("TeO₂ and 2N–4N metal", "steel, alloys, rubber"), ("5N–7N metal", "distillation, zone refining"), ("Compounds", "CdTe, Bi₂Te₃, CZT")]
    for k, (t, dsc) in enumerate(prods):
        px = cx0 + k * 1.86
        flow.box(s, px, 5.35, 1.72, 0.5, t, dsc, kind="material", size=8)
        flow.arrow(s, cx0 + 2.6, 4.97, px + 0.86, 5.34)
    flow.legend(s, 7.35, 6.15, [("plain", "Commercial"), ("pilot", "Studies or no output")])

    # 1.3 occurrence and grades
    s = canvas(d, "Occurrence and grades", "Tellurium is about 3 ppb in the crust and is almost never mined for itself",
               ["Tellurium is roughly eight times rarer than gold in the upper crust.",
                "Copper refining concentrates it about 10,000-fold, from ~1 ppm in ore to 1–4% in anode slime.",
                "Only small bismuth–tellurium veins in Sichuan are true primary deposits; gold–telluride ores carry 100–200 ppm."],
               "USGS Professional Paper 1802-R (Goldfarb et al., 2017); Boliden resource and interim reports (S3002, S3004, S3010); "
               "Nassar et al. 2022 (S0017); Missouri S&T tailings study (S3045); SFA (Oxford) slime research.",
               note="Bar length is on a logarithmic scale (each step is ten times the last). Mid-points of published ranges; ranges in labels. Kankberg: lifetime ore 164 g/t (resource reports) and quarterly "
                    "head grades of 44–71 g/t in 2023–25 (interim reports) – the two bases differ. Dashuigou grade is a 2009 estimate.",
               chart_title="Typical tellurium grade by material, ppm Te (log scale)")
    cats = ["Upper crust", "Copper tailings", "Porphyry copper ore", "Gold–telluride ore", "Kankberg ore",
            "Dashuigou vein ore", "Copper anode slime", "Copper telluride (Cu₂Te)"]
    import math
    raw = [0.003, 0.4, 1, 150, 164, 14000, 20000, 501000]
    gf = add_chart(s, "bar", X, 1.6, W, 4.65, cats, [("log scale", [round(math.log10(v) + 3, 3) for v in raw])],
                   colors=[NAVY], labels=True, fmt="0.0", legend=False, gap=45, label_pos=XL_LABEL_POSITION.OUTSIDE_END)
    point_labels(gf.chart.plots[0].series[0], ["~3 ppb", "0.4 ppm", "~1 ppm", "100–200 ppm", "44–188 g/t", "1.4%", "1–4%", "50%"], size=9)
    gf.chart.value_axis.minimum_scale = 0

    # 1.4 Kankberg
    s = canvas(d, "Kankberg", "Only one mine reports tellurium output: Kankberg, 48 t in 2025 (~5% of world)",
               ["Boliden's Kankberg gold mine in Sweden recovered 48.4 t of tellurium in 2025, its highest reported year.",
                "The tellurium leaves as a cement or concentrate, sold mainly to China for refining.",
                "Boliden plans on a long-term price of only US$35/kg, so tellurium does not drive mine decisions."],
               "Boliden interim reports Q4 2024 and Q4 2025 (S3010, S3011); Boliden annual reports 2015–2020 (S8617, S8671, S0076, S0077); "
               "Boliden Mineral Resources and Reserves 2024; Ya'an Natural Resources Bureau notices (2024–2026).",
               note="2021–2022 output was not found in the reports reviewed (shown blank). Kankberg's share is 48 t against the USGS world total "
                    "of 1,028 t; Sweden's tonnes appear in the USGS refinery table although the metal is refined elsewhere.",
               chart_title="Kankberg tellurium output, t Te in concentrate")
    yrs = [str(y) for y in range(2015, 2026)]
    kb = [33.0, 38.7, 35.0, 44.6, 41.0, 41.7, None, None, 35.5, 45.8, 48.4]
    add_chart(s, "col", X, 1.6, 5.6, 4.6, yrs, [("Kankberg", kb)], colors=[NAVY], labels=True, fmt="0", legend=False, gap=45)
    add_text(s, 9.15, 1.6, 3.7, 0.25, [[("The Chinese 'primary' deposits", True)]], size=10)
    add_table(s, 9.15, 1.9, [1.15, 2.55], [["Deposit", "Status (Sichuan)"],
                                          ["Majiagou", "Licensed to 2029 for 2,000 t ore a year; no output published"],
                                          ["Dashuigou", "Mining licence lapsed 2014 and being cancelled; exploration licence to 2030"]],
              size=8.5, row_h=0.55, align_right_from=99)
    add_text(s, 9.15, 3.75, 3.7, 2.3, ["These bismuth–tellurium veins are the only known deposits mined for tellurium itself. "
                                        "They are small (a few hundred tonnes of contained Te) and under 'protective' mining rules. "
                                        "No other mine is shown to recover tellurium: Golden Mile, Cripple Creek, Emperor and Tuvatu "
                                        "leave it in residues and tailings."], size=9)

    # 1.5 resources and reserves
    s = canvas(d, "Resources and reserves", "One code-compliant tellurium resource outside operating mines: Deer Horn, 93 t",
               ["Deer Horn (British Columbia) is the only tellurium resource reported under NI 43-101, JORC or S-K 1300 outside a mine.",
                "The Sichuan deposits hold a few hundred tonnes under Chinese classes, with no public output.",
                "USGS's old 24,000 t 'reserve' was Te inside copper reserves, not tellurium deposits, and USGS no longer publishes it."],
               "Deer Horn NI 43-101 PEA, 2018 (S3017) and First Tellurium (S3018); USGS PP 1802-R (S3001); Chinese press 2014 and Asian Metal "
               "(grade D); Boliden Mineral Resources and Reserves 2024; USGS MCS 2026 (S0001).",
               note="Each figure is on its own basis and they must not be added up. Chinese resource classes (332/333/334) are not "
                    "equivalent to international codes. Contained Te is not mineable output.",
               chart_title="Tellurium resources by deposit, each on its own basis")
    T = [["Deposit", "Owner", "Stage", "Basis", "Ore and grade", "Contained Te", "Conf."],
         ["Deer Horn, Canada", "First Tellurium (50%, option to 75%)", "Exploration; PEA 2018", "NI 43-101 Indicated",
          "414 kt at 160 ppm", "66 t", "B"],
         ["", "", "", "NI 43-101 Inferred", "197 kt at 137 ppm", "27 t", "B"],
         ["Majiagou, China", "Sichuan Xinju", "Licensed mine", "Chinese classes 332–334 (district)", "25,190 t ore", "274 t (alt. 272–437 t)", "C–D"],
         ["Dashuigou, China", "Sichuan Xinju", "Exploration licence", "Behre Dolbear 2009 via USGS", "30.2 kt at 0.5–1.4%", "240 t (alt. 328 t)", "C"],
         ["Kankberg, Sweden", "Boliden", "Operating", "PERC reserves", "5.5 Mt at 2.7–3.0 g/t Au", "not published", "A"],
         ["World (USGS, 2017)", "–", "–", "Te in copper reserves at 50% slime recovery", "–", "24,000 t (construct)", "B"]]
    add_table(s, X, 1.6, [1.45, 1.75, 1.35, 1.75, 1.35, 1.3, 0.5], T, size=8.5, row_h=0.5, align_right_from=99, center_cols=(6,))

    # 1.6 mine economics
    s = canvas(d, "Mine economics", "Mines ignore tellurium prices: it is 2–5% of ore revenue even in telluride ores",
               ["In gold–telluride ore at 100–200 ppm, tellurium earns about US$7–12 a tonne of ore at US$100–120/kg.",
                "That is 2–5% of revenue; the price would need to reach US$300–700/kg before it affected mine decisions.",
                "Porphyry copper ore at ~1 ppm never responds; extra supply comes from refineries, not new mines."],
               "SFA (Oxford) illustrative arithmetic on USGS PP 1802-R grades and Boliden data; Boliden Mineral Resources and Reserves 2024 (planning price).",
               note="Illustrative arithmetic, not a mine model: assumes typical recoveries and current prices. The thresholds are where "
                    "tellurium would reach roughly a fifth of ore revenue.",
               chart_title="Why mines ignore tellurium: illustrative economics")
    stat_cards(s, X, 1.65, W, 1.45, [("US$7–12", "Tellurium value per tonne of gold–telluride ore (100–200 ppm) at US$100–120/kg"),
                                    ("2–5%", "Tellurium's share of ore revenue in gold–telluride ores, including Kankberg (~4%)"),
                                    ("US$300–700/kg", "Tellurium price at which it would start to influence mine decisions"),
                                    ("US$35/kg", "Boliden's long-term planning price for tellurium at Kankberg")], big=17)
    add_text(s, X, 3.4, W, 0.25, [[("What would change this", True)]], size=10)
    add_text(s, X, 3.7, W, 2.0, [
        "Price: even 2025's higher prices (annual averages of US$120–150/kg outside China) stayed far below the range where mines respond.",
        "Circuits: grade alone does not make tellurium recoverable; a dedicated circuit is needed, and Kankberg is the only public example at a mine.",
        "Policy: grants for by-product recovery (for example the US DOE 2026 accelerator) target refinery slimes, not mines.",
    ], size=10)

    # 1.7 slime pool waterfall
    s = canvas(d, "Anode slime pool", "Copper slimes hold about 2,100 t of tellurium; refiners already capture half",
               ["Anode slimes held an estimated 2,100 t of tellurium in 2025 (range 1,700–2,700 t).",
                "About 1,600 t is technically recoverable and refiners already recover about 980 t.",
                "After plants with prohibitive constraints, only about 300 t a year (50–800 t) is commercially accessible."],
               "SFA (Oxford) slime-pool estimate (refinery research, Dec 2026); Nassar et al., Resources, Conservation & Recycling 184 (2022) (S0017); "
               "plant data S4203, S4237, S4239, S4242.",
               note="Estimates, confidence D. 2018 comparison: Nassar et al. put slime Te at 1,930 t (95% interval 1,500–2,700 t) with about "
                    "one-quarter recovered; capture has since risen to about 45%, mostly through Chinese capacity.",
               chart_title="Tellurium in copper anode slimes, 2025, t Te (base case)")
    cats = ["Contained in slimes", "Beyond best-practice recovery", "Technically recoverable", "Already recovered",
            "Constrained plants", "Commercially accessible"]
    inv = [0, 1600, 0, 623, 300, 0]
    val = [2100, 500, 1600, 977, 323, 300]
    gf = add_chart(s, "colstack", X, 1.6, W, 4.65, cats, [("base", inv), ("t Te", val)], colors=["FFFFFF", NAVY], labels=False,
                   legend=False, gap=40)
    ch = gf.chart
    ser = ch.plots[0].series
    ser[0].format.fill.background()
    for i in (1, 3, 4):
        pt = ser[1].points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string("C9D3E0")
    pt = ser[1].points[5]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string("E0A100")
    ser[1].data_labels.show_value = True
    ser[1].data_labels.number_format = "#,##0"; ser[1].data_labels.number_format_is_linked = False
    ser[1].data_labels.font.size = Pt(9)
    ser[1].data_labels.position = XL_LABEL_POSITION.INSIDE_END
    point_labels(ser[1], ["2,100", "−500", "1,600", "−977", "−323", "300"], size=10,
                 color=["FFFFFF", "212745", "FFFFFF", "212745", "212745", "212745"])

    # 1.8 recovery routes
    s = canvas(d, "Recovery routes", "Slime routes to Cu₂Te, TeO₂ and 4N metal are commercial; recovery is 30–90%",
               ["Most plants leach copper and tellurium from slime, cement tellurium as Cu2Te, then leach and electrowin it.",
                "Pyrometallurgical routes (Kaldo, roasting) lose much of the tellurium to slag; full hydrometallurgy recovers ~75%.",
                "The technology is known; whether a refinery recovers tellurium is a question of economics and flowsheet."],
               "SFA (Oxford) technology review: plant data and literature (S4203–S4205, S4236, S0017, S0050); Moats et al. LCA 2026 (S4204).",
               note="Recovery = share of slime tellurium reaching product. Plant data are from Chinese refineries and published studies; "
                    "a commercial route can still recover little tellurium if the flowsheet sends it to slag.",
               chart_title="Main recovery and refining steps, maturity and tellurium recovery")
    T = [["Step", "Route", "Maturity", "Te result"],
         ["Slime decopperising", "Oxidative pressure acid leach", "Commercial", "Cu >95% and Te 70–80% dissolved"],
         ["", "Atmospheric acid leach", "Commercial", "Te ~10% dissolved (stays in slime)"],
         ["Slime smelting", "Sulfation roast + leach", "Commercial", "10–30% Te lost; ~30% to Te slag"],
         ["", "Kaldo furnace (TBRC)", "Commercial", "~60% Te recovery"],
         ["Intermediate", "Cementation to Cu₂Te", "Commercial", "Te to copper telluride"],
         ["", "Alkaline leach of Cu₂Te → TeO₂", "Commercial / pilot", ">95% dissolved; ~90% to TeO₂"],
         ["Refined metal", "Caustic electrowinning", "Commercial", ">99.9% Te"],
         ["", "SO₂ reduction of TeO₂", "Commercial", "97.5% direct yield to 4N"],
         ["Whole routes", "Kaldo / semi-wet / full-wet", "Commercial", "~60% / >70% / ~75%"],
         ["", "Hydromet route (CSIR-IMMT)", "Pilot", "85–90% extraction"]]
    add_table(s, X, 1.6, [1.6, 3.0, 1.5, 3.5], T, size=9, row_h=0.4, align_right_from=99)

    # 1.9 purification
    s = canvas(d, "Purification", "Purification to 5N–7N is limited by equipment time and testing, not yield",
               ["Vacuum distillation takes 4N metal to 5N with 93–95% direct yield; residues go back to the refinery.",
                "Zone refining to 6N–7N is slow, at up to 200 hours a pass, and needs GDMS-certified quality control.",
                "This fits prices: 5N sits close to 4N, while 7N carries a large premium."],
               "Patent CN112390231B; Separation and Purification Technology (2026); Zaiour et al. (2006); Munirathnam et al.; Prasad et al. (2005); "
               "Fenix Advanced Materials datasheet; Chinese technical summaries (grade C).",
               note="Lab and patent yields; plant yields are not published. No public energy or cost-per-kg figures for 5N→7N conversion were found (gap).",
               chart_title="Purification steps, typical purity and yield")
    chain(s, X, 1.65, W, 1.45, stages=["recovery", "product", "purify", "purify", "purify"], steps=[
        ("Crude Te / TeO₂", "99% (2N)", ["Reduction of TeO₂ or sodium tellurite"]),
        ("4N metal", "99.99%", ["Electrolysis or SO₂ reduction; direct yield 95–97.5%"]),
        ("5N metal", "99.999%", ["Vacuum distillation, 460–500 °C; yield 93–95% per stage"]),
        ("6N metal", "99.9999%", ["Distillation plus zone refining under H₂; up to 200 h a pass"]),
        ("7N metal", "99.99999%", ["Multi-pass zone refining, crystal pulling; GDMS-certified"]),
    ], head_h=0.4)
    import flow
    flow.stage_legend(s, X, 3.3, ["recovery", "product", "purify"])
    add_text(s, X, 3.7, W, 0.25, [[("Who buys which grade", True)]], size=10)
    add_table(s, X, 4.0, [2.3, 2.3, 5.0], [["Grade", "Main buyers", "Specification basis"],
                                          ["2N–3N, TeO₂", "Steel, copper alloys, rubber", "YS/T 222-2010 (China); Argus US basis min 99.95%"],
                                          ["4N", "Feed for upgrading; thermoelectric", "YS/T 222-2010 Te9999"],
                                          ["5N–6N", "CdTe and Bi₂Te₃ makers", "YS/T 817-2012; supplier datasheets"],
                                          ["6N–7N", "CZT, HgCdTe detectors; MBE", "Company datasheets (GDMS)"]], size=8.5, row_h=0.3, align_right_from=99)

    # 1.10 flows 2025
    s = canvas(d, "Tellurium flows, 2025", "Where tellurium came from and went in 2025: copper in, solar panels out",
               ["About 70% of identified supply came from copper refining; Korea Zinc's lead–zinc circuit added 15%.",
                "China refined about 56% of the total; First Solar's own scrap loop returned about 13%.",
                "On the demand side, 88% needed 5N or better, and CdTe panels took 73%."],
               f"{SRC}, 2025 estimates.",
               note="Supply 1,419 t; demand 1,317 t. The difference (about 100 t) is shown as unallocated: it may be stock build, unreported "
                    "use or overstated supply. Kankberg's tonnes are shown with other countries.",
               chart_title="Tellurium in 2025 by source, refining location, grade needed and end use, t Te")
    cats = ["Source", "Where refined", "Grade needed", "End use"]
    segs = [  # (name, values per column, colour)
        ("Copper refinery slimes", [978, 0, 0, 0], "D62D20"), ("Lead–zinc (Korea Zinc)", [215, 0, 0, 0], "E0A100"),
        ("Gold–telluride mine", [48, 0, 0, 0], "7B4FA0"), ("Recycling", [178, 0, 0, 0], "2E9E5B"),
        ("China", [0, 798, 0, 0], "D62D20"), ("Korea", [0, 215, 0, 0], "E0A100"), ("Other countries", [0, 228, 0, 0], "1565C0"),
        ("Recycled in loop", [0, 178, 0, 0], "2E9E5B"),
        ("5N–6N", [0, 0, 956, 0], NAVY), ("6N–7N", [0, 0, 112, 0], "1565C0"), ("5N", [0, 0, 92, 0], "7FB3E6"), ("Up to 4N", [0, 0, 157, 0], "C9CED6"),
        ("CdTe solar", [0, 0, 0, 956], NAVY), ("Thermoelectric", [0, 0, 0, 185], "1565C0"), ("Metallurgy", [0, 0, 0, 130], "7FB3E6"),
        ("Infrared, rubber, other", [0, 0, 0, 46], "C9CED6"),
        ("Unallocated", [0, 0, 102, 102], "F2F2F2")]
    gf = add_chart(s, "colstack", X, 1.6, W, 4.7, cats, [(n, [v or None for v in vals]) for n, vals, c in segs],
                   colors=[c for n, vals, c in segs], legend=False, gap=35)
    for i, ser in enumerate(gf.chart.plots[0].series):
        ser.format.line.color.rgb = RGBColor(255, 255, 255); ser.format.line.width = Pt(0.75)
        dl = ser.data_labels
        dl.show_value = False; dl.show_series_name = True
        dl.font.size = Pt(8)
        dl.font.color.rgb = RGBColor(255, 255, 255) if segs[i][2] in (NAVY, "D62D20", "1565C0", "7B4FA0", "2E9E5B") else RGBColor.from_string("212745")
    # data labels: series name + value via text frames
    for i, ser in enumerate(gf.chart.plots[0].series):
        for j, v in enumerate(segs[i][1]):
            if v:
                tf = ser.points[j].data_label.text_frame
                tf.text = f"{segs[i][0]} {v:,}"
                for p in tf.paragraphs:
                    for r in p.runs:
                        r.font.size = Pt(8)
                        r.font.color.rgb = RGBColor(255, 255, 255) if segs[i][2] in (NAVY, "D62D20", "1565C0", "7B4FA0", "2E9E5B") else RGBColor.from_string("212745")

    # 1.11 summary
    s = canvas(d, "Chapter 1 summary", "A small, opaque market of about 1,300–1,400 t a year, fed by copper refining",
               ["Tellurium is a by-product: supply follows copper refining and refiners' flowsheets, not tellurium prices.",
                "The slime pool is finite: refiners already capture about half, leaving about 300 t a year accessible.",
                "Most of the market's information comes from a few company reports; most producers publish nothing."],
               f"{SRC}; chapter 1 sources.", chart_title="Key figures")
    stat_cards(s, X, 1.6, W, 1.65, [("~1,420 t", "Identified supply in 2025, including Korea Zinc and recycling"),
                                    ("~1,320 t", "Identified demand in 2025"),
                                    ("~2,100 t", "Tellurium in copper anode slimes, 2025"),
                                    ("48 t", "Output of the only reporting mine, Kankberg")], big=20)
    add_text(s, X, 3.5, W, 0.25, [[("Biggest unknowns", True)]], size=10)
    add_text(s, X, 3.8, W, 2.4, [
        "Output of most Chinese refiners: named plants report about 290 t of China's estimated 800 t (2024).",
        "How much tellurium refiners outside China recover from their slimes, and where intermediates (Cu₂Te) are refined.",
        "Actual purification yields and costs for 5N–7N, which no producer publishes.",
        "Grades of Kankberg reserves and whether any other mine could install a tellurium circuit."], size=10)
