# WP8 step 2a – Tellurium supply–demand integration, price outlook and scenarios to 2035 (SFA Oxford)

In the base case, more copper-refinery recovery and recycling, with no new primary tellurium mines, turn a small identified deficit in 2026–27 (−10 t, −73 t) into a growing surplus (+139 t in 2030, +386 t in 2035). This fails under high demand (−203 t in 2030, −362 t in 2035 after the L4 fix) and under the joint tightness case (−530 t, −788 t). It also fails up to 2030 if Korea Zinc's output is left out (−160 t to −11 t). The surplus or deficit is the same in the merchant and physical views.

**TL;DR**
- **Base: yes, no new mines are needed.** Four sources cover gross demand: Chinese refinery recovery (+210 t from 2025 to 2035), new circuits (~140 t by 2035), Korea Zinc, and First Solar's captive loop. The 2026–27 shortfall is a timing gap, not a structural one. All totals are identified subtotals (partial coverage), not complete balances.
- **New company evidence changes the history, not the forecast levels.** Korea Zinc's own documents report Te output of 133 t (2022), 176 t (2023) and 215 t (2024), and the actuals rules now use these. The 100/150/200 t forecast range (SC-09) is kept, but looks conservative. The 2022 demand anchor (851 t) moves to exhibits only, because there is no sourced captive-loop history for 2022.
- **Price: the 2025 spike came from export controls splitting the market, not from a global deficit.** 99.95% Te averaged US$75/kg in US warehouses in 2024 and an estimated US$120 in 2025, then eased in 2026. The illustrative paths (real 2025 US$) are:
  - base: falls to ~US$75/kg by 2031, the incentive cost of a new circuit;
  - high: reaches US$200/kg, paired with the high-demand deficit;
  - low: falls to US$40/kg.

## Research cut-off date

2026-12-10.
- Web evidence runs up to early December 2026. It includes price snippets dated 9 November and 1 December 2026 and First Solar's Q3 2026 guidance.
- Project files were not opened. Project data come from the handoff digest (Parts 3–4).
- Numbers marked "recomputed by hand – to be confirmed by the build" come from my rule changes applied to the build figures in the digest.

## Decisions summary

**Korea level used: 150 t (SC-09), not 176 t.**
- The prompt's "Korea Zinc line 176 t (200 t high)" and "identified 2025 supply ~1,380 t" are the superseded version.
- The current build gives 1,354.4 t identified 2025 supply (incl. 178 t captive) against 1,317 t gross demand, a balance of +37.4 t.
- The forecast levels (low 100 / base 150 / high 200 t) are unchanged.
- The actuals for 2022–2024 now use company-reported figures (D24–D26; D10 amended). Gap G853 is updated.

| Rule | Action | Status | One-line reason |
|---|---|---|---|
| D01 | Fill Kankberg M0001, 2026–35 | Kept | Reserves at 31 Dec 2025 (proved 2.1 Mt + probable 3.4 Mt, S8011), mined at ~0.455 Mt/yr (S8007), support operation beyond 2035 |
| D28 | Set L4 high → possible | **New** (runs before D02) | Removes the inconsistency where high had less new-circuit supply than base |
| D29 | Scale L4 high ×0.5 | **New** | Risks the high L4 path at 50%, as for Crucible: 40 t (2030), 105 t (2035). High ≥ base from 2031 |
| D02 | Exclude speculative | Kept | L5 tailings stays out |
| D03 | Add Crucible 55 t, high, 2030–35 | Kept | Jan 2026 company deck: Te 110 t, trial operations 2029 (S8005)[1][2] |
| D24 | Add Korea 2022 actual, 133 t | **New** | Korea Zinc 2022 Sustainability Report: "Tellurium 133tonnes … Production Volume in 2022" (S8001, B)[3] |
| D25 | Add Korea 2023 actual, 176 t | **New** | Korea Zinc Company Profile 2024: 176 Tons, "2023년 기준" ("as of 2023") (S8003, B); confirms press figure K03[4][5][6] |
| D26 | Add Korea 2024 actual, 215 t | **New** | 2025 Company Profile "Tellurium 215t – Production Volume"; CEO letter "2024년 기준 … 텔루륨 215톤" ("as of 2024 … 215 t of tellurium") (S8002, S8004, B)[7][8][9][10] |
| D10 | Add Korea actual, 150 t | **Amended** (2023–25 → 2025 only) | No 2025 figure in the FY2025 sustainability report, Q4 2025 IR deck or 2026 EGM deck |
| D11–D13 | Korea forecast 100/150/200 t | Kept | SC-09 levels; the 2024 actual of 215 t is above the high case (G804) |
| D15–D20 | 2022 demand anchor, 851.2 t | Kept as data | D23 removes them from the balance |
| D23 | Exclude 2022 actual demand | **New** | No sourced captive-loop history for 2022; the anchor's basis is unverified; the 2022 balance stays blank |
| D27 | Set Kankberg low 2031–35 = 35 t | **New** | A path to zero contradicts reserve life. 35 t = 455 kt × ~130 g/t × 58% recovery (derived) |
| D30 | Set Manyar R0045 count basis | **New** | Counted at Manyar as a proxy for the buyer's refined output; that output is not counted elsewhere |
| D31 | Resolve history ties 2013–15, 2019 | **New** | The latest Minerals Yearbook revision beats the MCS preliminary figure; the build's values stand |
| D32 | 2018 country lines exceed world total | **New** | Accept the 555.6 t sum of lines (residual 0); the +2.6 t comes from Boliden's actual vs the USGS Sweden estimate |
| D04–D07 | Stress: low scrap recovery / low CdTe intensity | Kept | SC-06 / SC-08 |
| D33 | Scale F5-001 ×0.667 in stress_low_cdte_intensity | **New** | Captive scrap is proportional to gross CdTe Te use |
| D08–D09, D21–D22 | Stress: Crucible full / Korea excluded | Kept | Unchanged |
| D34–D39 | stress_joint_tight | **New** | The joint tightness case required by the model contract |
| D40–D45 | Coverage | **New** | Every cell is partial or unknown |

**Task 4b checks**

- **Korea narrative.** See "Korea Zinc" under The 2025 gap.
- **2022 comparability.** Decided: exclude the anchor (D23).
  - 2022 supply gains Korea at 133 t, so identified supply becomes 1,012 t.
  - No captive-loop history is added (G803).
- **Manyar.** Decided: keep it counted at Manyar (D30).
  - Freeport says the precious metals refinery (PMR) "has a design capacity to refine anode slimes from PTFI's smelter as well as from PT Smelting". It has run on a limited basis since the September 2025 mud rush (S8012).[11][12]
  - No Te or Cu₂Te product or buyer is disclosed (G408).
  - PT Smelting historically exported "anode slime and copper telluride" (S8013),[13] to Japan until December 2024 (S4219).
  - Japan's output fell from 70 t to 61 t in 2025 (S0001),[14] which fits with that feed already being gone. So the current L2 Japan line carries no Indonesian Te and there is no double count.
- **Price cross-check.**
  - The 2024 surplus of +68 t (with Korea at 215 t) fits a flat US price (US$74.77/kg).[14]
  - The 2025 surplus of +37 t fits a market split by licensing, not a global deficit (see Price outlook).
- **L4 inconsistency.** Fixed by D28/D29. The high balance becomes −202.8 t in 2030 (was −242.8) and −361.6 t in 2035 (was −466.6). *Recomputed by hand – to be confirmed by the build.*
- **2017 and 2018.**
  - 2017 does not exceed the world total: lines plus the 6.7 t residual equal 467 t. USGS lists Sweden in its own tables (e.g. MCS 2022), so its world total includes Sweden. No rule is needed.
  - 2018 exceeds the world total by 2.6 t (D32).

## Coverage by year and side

No cell is "complete". USGS itself excludes the US (withheld) and eight countries for which "available information was inadequate" (S0001, fn 8).[14]

| Years | Scenario | Supply | Missing (supply) | Demand | Missing (demand) |
|---|---|---|---|---|---|
| 2010–2012 | actual | partial | Country lines only; world totals are ranges | unknown | No consumption series (G852) |
| 2013–2021 | actual | partial | US Cu₂Te, Germany, Belgium, Korea, Philippines, India, Indonesia, Chile, Australia; no captive loop | unknown | G852; G016 |
| 2022 | actual | partial | As above; Korea now 133 t; no captive loop (G803) | unknown (anchor in exhibits only, D23) | Anchor basis unverified (G805) |
| 2023 | actual | partial | As above; Korea 176 t; no captive loop | unknown | No WP2 figure |
| 2024 | actual | partial | US Cu₂Te, Germany, Belgium, LS MnM, Japan Onahama split, Philippines, others in fn 8 | partial | Phase-change and other-emerging lines withheld (~4 t) |
| 2025 | actual | partial | As 2024; Korea is an estimate (150 t) | partial | As 2024 |
| 2026–2035 | low / base / high | partial | Blank counted rows F4A-002, F4A-003, R0001, R0002, R0006, R0010, M0002 | partial | Withheld lines; stockpile purchases (G809) |
| 2026–2035 | stress cases | partial | As the parent scenario | partial | As the parent scenario |

## Supply forecast

Capacity is never production. Rows that keep a capacity carry "CAPACITY – not output": Umicore 150 t/yr, LS MnM 50 t/yr, Adani Kutch 96 t/yr design.

**Identified supply by source category, t (low / base / high)**

| Category (probability class) | 2026 | 2030 | 2035 |
|---|---|---|---|
| Mine primary – Kankberg (operating) | 48.4 / 48.4 / 48.4 | 48.4 / 45 / 48.4 | **35**\* / 40 / 48.4 |
| Copper refinery existing – China L1 (operating) | 780 / 800 / 820 | 780 / 920 / 1,030 | 760 / 1,010 / 1,260 |
| Copper refinery existing – rest of world L2 (operating; probable from 2029 base / 2028 high) | 170 / 170 / 180 | 160 / 190 / 240 | 160 / 210 / 260 |
| Zinc–lead by-product – Korea Zinc (operating) | 100 / 150 / 200 | 100 / 150 / 200 | 100 / 150 / 200 |
| New circuit – Manyar L3 (possible) | 0 / 0 / 0 | 0 / 25 / 60 | 0 / 45 / 75 |
| New circuits – L4 (possible) | 0 / 0 / 0 | 5 / 45 / **40**\* | 15 / 95 / **105**\* |
| New circuit – Crucible (possible, high only) | 0 / 0 / 0 | 0 / 0 / 55 | 0 / 0 / 55 |
| Other by-product – Bulgaria | 1 / 1 / 3 | 1 / 1 / 3 | 1 / 1 / 3 |
| Secondary captive (F5-001 + F5-002) | 142 / 188.5 / 222 | 97 / 182 / 312 | 68 / 178 / 316–330† |
| Secondary merchant (F5-004) | 0 / 0.5 / 2.5 | 0 / 1.2 / 5.8 | 0 / 3.1 / 14 |
| **Identified total (partial coverage)** | 1,241.4 / 1,358.4 / 1,475.9 | 1,191.4 / 1,559.2 / **1,994.2**\* | **1,139**\* / 1,732.1 / **2,336.4**\* |

\* Recomputed by hand – to be confirmed by the build. † The build reports 330 t, but the listed lines sum to 316 t (G808).

**Probability classes**
- No line is "committed". Crucible construction starts in 2027 (S8006).[15]
- Excluded from all scenarios: L5 tailings, Adani Kutch and M0002 Dashuigou.

**Double-counting checks**
- **China.** Jiangxi Guixi 148 t (S3030) plus "China other" 650 t = 798 t, against USGS 800 t. "Other" is the USGS total minus Guixi, so nothing is counted twice.
- **L2 scope.** L2 covers Japan, Russia, Uzbekistan, Canada and South Africa. It excludes Bulgaria and Sweden.
- **Kennecott.** Its Cu₂Te is refined by 5N Plus Montreal, whose 28 t is already in Canada. The Kennecott row must stay blank or be netted.
- **Kankberg concentrate.** It is sold "mainly to China" (S8008), and USGS lists Sweden as "(concentrate)".[16][17][14] Up to ~45–48 t may also sit inside China's total (G801); this is shown as a sensitivity.
- **Captive loop.** Counted once, as secondary supply.

## Supply–demand balance (physical and merchant, SC-06)

All totals are **identified (partial coverage)**. The merchant balance equals the physical balance (SC-08).

**History, t**

| Year | Gross demand | Identified supply | Captive | Korea | Balance |
|---|---|---|---|---|---|
| 2022 | — (exhibits: 851.2) | 1,012\* | 0 | 133 | blank (D23) |
| 2023 | — | 1,116\* | 0 | 176 | blank |
| 2024 | 1,304 | 1,372\* | 176 | 215 | **+68**\* |
| 2025 | 1,317 | 1,354.4 | 178 | 150 | **+37.4** |

\* Recomputed by hand – to be confirmed by the build.

**Forecast balance, t**

| Year | Low | Base | High\* |
|---|---|---|---|
| 2026 | −29.5 | −10.0 | −18.8 |
| 2027 | −23.7 | −72.8 | −171.4 |
| 2028 | +43.3 | +28.9 | −221.0 |
| 2029 | +94.4 | +83.7 | −230.3 |
| 2030 | +162.4 | +139.2 | −202.8 |
| 2031 | to confirm | +204.0 | −208.1 |
| 2032 | to confirm | +247.9 | −206.3 |
| 2033 | to confirm | +311.8 | −199.5 |
| 2034 | to confirm | +337.0 | −232.1 |
| 2035 | +382.0\* | +386.1 | −361.6 |

\* Recomputed by hand – to be confirmed by the build. High includes D28/D29; low 2035 includes D27.

**Physical vs merchant view**

| Case | Physical demand / supply | Merchant demand / supply | Balance (both views) | Captive share of physical demand |
|---|---|---|---|---|
| Base 2030 | 1,420 / 1,559.2 | 1,238 / 1,377.2 | +139.2 | 12.8% |
| Base 2035 | 1,346 / 1,732.1 | 1,168 / 1,554.1 | +386.1 | 13.2% |
| High 2030 | 2,197 / 1,994.2 | 1,885 / 1,682.2 | −202.8 | 14.2% |
| High 2035 | 2,698 / 2,336.4 | 2,368 / 2,006.4 | −361.6 | 12.2% |
| Low 2030 | 1,029 / 1,191.4 | 932 / 1,094.4 | +162.4 | 9.4% |
| Low 2035 | 757 / 1,139 | 689 / 1,071 | +382.0 | 9.0% |

The two views differ only in market size and in the volume open to new entrants:
- **Base:** merchant demand grows from 1,139 t (2025) to 1,238 t (2030), then falls to 1,168 t (2035).
- **High:** merchant demand rises by ~746 t by 2030.

## The 2025 gap

| Item | t | Basis |
|---|---|---|
| USGS-based country lines | 1,026.4 | S0001, A; excludes the US |
| + Korea Zinc | 150 | Company 100–200 t midpoint, C;[18][19] 2024 actual 215 t, B[9] |
| + Captive loop | 178 | WP5 estimate, range 120–230 (G510) |
| = Identified supply | 1,354.4 | |
| Gross demand | 1,317 | WP2 v3 |
| **Identified balance** | **+37.4** | Within the error band |

WP5's ~300 t "gap" is explained without a plug. It is made up of:
- Korea Zinc, which sits outside USGS;
- the captive loop, which sits inside gross demand;
- producers left blank because they are unquantified.

**What would move the balance (not plugged)**
- **Unreported output would raise the surplus.**
  - US Cu₂Te output is "W" (withheld) and exported for refining (S0001).[14]
  - A third-party figure of ~70 t/yr Cu₂Te at Amarillo and Kennecott (S8017, C)[20] is unclear on basis, and Amarillo has been idle since 2019 (G002).
  - Germany, Belgium, LS MnM, the Japan split and the Philippines are unquantified.
- **The Kankberg double count would lower it** (−45 t).
- **Stocks.**
  - Fanya's ~170 t affects history only.
  - The US Defense Logistics Agency asked for information on up to 37 t of tellurium for the National Defense Stockpile (Bloomberg, 5 March 2026; S8016).[20][21][22] This would be demand not in WP2 (G809).
- **Intensity basis.** The deposited-film vs gross basis changes market size, not the sign of the balance.

**Does any WP1 world estimate already include Korea?**
- **USGS: no.** Footnote 8 names "the Republic of Korea" among countries without reliable estimates (S0001).[14] The Korea line is therefore additive.
- **SCRREEN: yes.** It gives Korea 27% of 806 t.
- **Vital Materials: possibly.** Its 1,179 t is consistent with including Korea, but this is not proven.

**2022.** USGS-based 879 t (grade D) plus Korea 133 t (B) = 1,012 t, against the 851.2 t anchor. The difference has four possible sources:
- the anchor's basis is unverified;
- WP1's 2022 world figure is grade D (MYB 2022 alternative: 584 t);
- the Fanya stock drawdown;
- there is no captive-loop history.

### Korea Zinc

**Why USGS omits Korea.** USGS says information is inadequate for reliable estimates (S0001, fn 8).[14] Korea Zinc recovers Te from zinc–lead residues at Onsan[7][23] and does not report it in its quarterly production tables.

| ID | Statement | Reliability now |
|---|---|---|
| K01/K02 | 100–200 t/yr[18][19][24][25] | B, but a rounded range; 2024 exceeded it |
| K03/K04 | 176 t | **Upgraded to B for 2023** (S8003) |
| K05 | 120–170 t[26] | C |
| K06 | 200 t | Capacity (= K08) |
| K07 | 215 t | **Upgraded: 2024 production, B** (S8002, S8004)[8] |
| K08 | USGS capacity 200 t | A, capacity |
| K09 | SCRREEN 27% of 806 t | C |
| K10 | Trade data: exports ≤ ~115 t in 2022 | C; compatible with 133 t |
| K11 | USGS does not list Korea | A |
| K12 | LS MnM 50 t capacity | Capacity only |
| New | 133 t in 2022 | B (S8001)[3] |

**Which conclusions depend on Korea**
- **2024–25 balance sign:** without Korea, −147 t (2024) and −112.6 t (2025).
- **Base sign 2026–2030:** without Korea, −160 t (2026) to −10.8 t (2030); with 150 t, +139.2 t in 2030.
- **2035 base surplus:** does not depend on Korea (+236.1 t without it).
- **High and joint cases:** in deficit whatever Korea does.
- **Likely understatement.** Reported output rose 133 → 176 → 215 t, so 150 t probably understates Korea. At 215 t the 2030 base balance would be +204 t. Lever L-KOREA has trial = 215 t.

## Scenario narratives and stress cases

Scenario labels do not imply probabilities.

- **Low.**
  - CdTe falls to 13.8 GW at 28 t/GW, so demand is 757 t in 2035.
  - China is flat, Korea is at 100 t, and few new circuits are built.
  - Surplus: +162 t (2030), +382 t (2035). Prices move toward the floor.
- **Base.**
  - WP2's gross intensity path: 58 → 47 → 38 t/GW.
  - China rises from 800 t to 1,010 t as slime capture improves (~45% in 2025 vs ~26% in 2018, S0017).
  - New circuits add ~140 t by 2035.
  - The 2026–27 deficit is a ramp-up gap during the Kennecott and Manyar outages; the market moves to surplus from 2028.
- **High.**
  - CdTe reaches 41.9 GW at 48 t/GW.
  - Deficit of about −200 to −230 t through 2034 and −362 t in 2035. That exceeds the ~300 t/yr of commercially accessible slime Te.
- **stress_low_scrap_recovery.** −30 t (2030), −22.5 t (2035); deeper deficits in 2026–28.
- **stress_low_cdte_intensity (with D33).** +262 t (2026), +418 t (2030), +627 t (2035), recomputed by hand. The build's +471 / +667 t overstates the surplus because it does not scale the captive scrap.
- **stress_crucible_full.** +249.2 t (2030), +496.1 t (2035).
- **stress_korea_excluded.** −160 t (2026), −222.8 t (2027), −121.1 t (2028), −66.3 t (2029), −10.8 t (2030), +54 t (2031), +236.1 t (2035).
- **stress_joint_tight (D34–D39).**
  - Settings: high demand, Korea at 100 t, scrap recovery 0.65, and no Manyar, L4 or Crucible.
  - Result: −174 t (2026), −530 t (2030), −788 t (2035), recomputed by hand.
- **Chinese export tightening (qualitative only).** The global balance is unchanged; the shortfall moves to buyers outside China.

## Price outlook

**Basis:** 99.95% minimum, FOB US warehouse, real 2025 US$, illustrative, grade D.
- `forecast_high` means a high price and is paired with the high scenario.
- `forecast_low` is paired with the low scenario.

**Reasoning**

1. **Balance → price.**
   - In 2024 the identified surplus was +68 t. The US price slipped from US$79.09 to US$74.77/kg; Rotterdam rose from US$76.74 to US$81.54 (S0001).[14]
   - A PatSnap Eureka report puts it this way: "This price-inelastic structure explains why tellurium prices have swung from below USD 50/kg to above USD 300/kg within a decade" (S8028, D).[27]
2. **2025.**
   - USGS: Chinese licensing (end-user documents, ~45-day issue time) "significantly limited the availability of tellurium" in Europe. The Rotterdam average rose 84% to ~US$150/kg and the US average 60% to ~US$120 (S0001).[20][14]
   - US-bound Chinese exports fell ~44% in March 2025 (S8022).[28]
   - Chinese domestic prices rose less: from RMB 555–640/kg (2024) to RMB 798.5 (October 2026) (S0056, S0029).[29]
   - Conclusion: 2025 was a regional access premium on a roughly balanced world market.
3. **2026.**
   - Rotterdam 99.99% was quoted at US$110/kg (SMM, 9 Nov 2026, S8019);[30] China 4N at ~US$104–106 (S0030).[31][32]
   - Strategic Metals Invest's US$ series was at "$132.00/kg, down 39.89% year to date after rising 50.46% in 2025" on 1 Dec 2026 (S8020, D).[33]
   - By contrast, Meltvalue's China 99.99% series shows +19.2% year to date at US$124.51/kg (7 Dec 2026; not registered, URL not checked).[34] The direction in 2026 depends on which series is used.
   - raremetals.net: "After record prices in 2025, European antimony fell by about two-thirds and tellurium eased as buyers cut use and new supply arrived" (S8021, D).[31]
   - The controls remain in force (S8018).[35][36][20][37]
   - Estimated 2026 US average: ~US$105/kg (D; G807).
4. **Cost support.**
   - WP4c full costs: new circuit (Case 1) ~US$74/kg; expansion US$37; upgrade US$52; standalone processor US$103.
   - Boliden's planning price is "Tellurium, USD/kg · 35 · –" (unchanged; S8009).[38] That is a floor, not a forecast.
5. **History.**
   - Rotterdam peaked at US$349/kg (2011) and bottomed at US$31–38 (2016–17).
   - "Material Availability Assessment Using System Dynamics: The Case of Tellurium" (NSF Public Access Repository): "tellurium yield from anode slimes improved from 33% to 50% when tellurium prices increased from 80 USD to 350 USD/kg" (S8024; snippet only).[39][40]

**Illustrative paths, US$/kg**

| Year | Low | Base | High |
|---|---|---|---|
| 2026 | 95 | 105 | 115 |
| 2027 | 80 | 105 | 140 |
| 2028 | 65 | 95 | 160 |
| 2029 | 55 | 85 | 175 |
| 2030 | 50 | 80 | 180 |
| 2031 | 45 | 75 | 185 |
| 2032 | 40 | 75 | 190 |
| 2033 | 40 | 75 | 195 |
| 2034 | 40 | 75 | 200 |
| 2035 | 40 | 75 | 200 |

**Price types kept separate**

| Type | Examples | Use |
|---|---|---|
| (i) Proxies and history | USGS/Argus 99.95% US and 99.99% Rotterdam; SMM China; IMARC US$112.64/kg Nov 2026 (S8025);[41] SMI US$132 (S8020) | Indicative only |
| (ii) Indicative scenario paths | The table above | Illustrative |
| (iii) Project price inputs | WP4c tested prices 30/80/115/250; case costs 37/52/74/103; Boliden 35 | Project economics only |

## Can by-product and recycling keep up?

**Merchant view: yes in base and low; no in high and in the joint case.**

In base, merchant supply grows from 1,176 t (2025) to 1,377 t (2030) and 1,554 t (2035). Merchant demand peaks at ~1,238 t, so no significant new primary mine is needed. Three conditions must hold:
1. Chinese slime capture keeps rising (+210 t).
2. Korea Zinc produces at least ~100–150 t.
3. The new circuits (~140 t) are built, which needs prices around US$75/kg.

**Where it fails**
- High: −203 t (2030), −362 t (2035).
- Joint tightness: −530 t (2030), −788 t (2035).
- Korea excluded: deficit from 2026 to 2030.
- Base and low scrap recovery in 2026–27: a temporary shortfall.

The binding constraint is economics, not geology. About 2,100 t of Te sits in anode slimes, but only ~300 t/yr beyond current output is commercially accessible.[42] The physical view shows the same surplus or deficit (SC-06 / SC-08).

## Sensitivities

Change against base balance, t, ranked by the 2035 effect.

| Variable | Change tested | 2030 | 2035 |
|---|---|---|---|
| Joint tightness | High demand + Korea 100 t + scrap 0.65 + no L3/L4/Crucible | −669.2 | −1,174.4 |
| CdTe GW (high) | WP2 high GW | −411 | −643 |
| CdTe GW (low) | WP2 low GW | +182 | +274 |
| China L1 | High path / low path | +110 / −140 | +250 / −250 |
| CdTe intensity | ×0.667 (with D33) | +278.7 | +241.1 |
| Korea | Excluded / 100 / 200 / 215 t | −150 / −50 / +50 / +65 | same |
| Thermoelectric growth | 9%/yr / 1%/yr | −49 / +42 | −137 / +97 |
| Crucible | Full 110 t | +110 | +110 |
| China L1 | ±10% | ±92 | ±101 |
| L4 | Excluded | −45 | −95 |
| L2 | High / low path | +50 / −30 | +50 / −50 |
| Manyar L3 | Excluded / high path | −25 / +35 | −45 / +30 |
| Kankberg | Zero | −45 | −40 |
| Scrap recovery | 0.65 | −30 | −22.5 |
| Export tightening | Qualitative | 0 | 0 |
| Stockpiling | DLA 37 t | 0 | 0 |

## Market concentration and risks

**Share of identified supply**

| | 2025 | 2030 base | 2035 base |
|---|---|---|---|
| Total (t) | 1,354.4 | 1,559.2 | 1,732.1 |
| China | 58.9% | 59.0% | 58.3% |
| China, Korea excluded from total | 66.3% | 65.3% | 63.8% |
| China, share of merchant supply | 67.8% | 66.8% | 65.0% |
| Korea | 11.1% | 9.6% | 8.7% |
| Captive loop | 13.1% | 11.7% | 10.3% |
| Rest of world existing (L2) | 13.2% | 12.2% | 12.1% |
| New circuits | 0% | 4.5% | 8.1% |

**Companies.** The top three named entities hold ~35% of identified supply:
- Korea Zinc, 150–215 t;
- First Solar's captive loop, ~178 t;
- Jiangxi Guixi, 148 t.

Only ~230 t of the other 650 t of Chinese output is attributed to named plants (G854).

**Export controls.**
- Announcement No. 10 (4 Feb 2025) covers Te metal and CdTe, CdZnTe and HgCdTe (S8027).[42][43][44][26][9]
- It was carried into the 2026 dual-use catalogue and was not part of the November 2025 suspensions (S8018, S8017).[20][37][35]
- About 59–68% of merchant supply sits behind this licence.

**Captive vs merchant.** About 180 t/yr never reaches the market. New entrants compete for ~100 t of merchant growth in base and ~750 t in high.

**Other risks**
- Chinese copper smelter output cuts.
- Kennecott and Grasberg incidents.
- DLA / Project Vault stockpiling.[22]
- First Solar's 2026 sales guidance cut to 16–17 GW (S8015).[45][46]

## Open questions and gaps

1. Korea forecast level (G804, G853).
2. 2022–23 captive-loop history (G803).
3. Han et al. basis (G805).
4. Kankberg concentrate inside China's total (G801).
5. L4 flow_id (G802).
6. Unquantified producers (G703, G404, G002).
7. Manyar Te circuit and buyer (G408).
8. Stockpile demand (G809, G010).
9. 2026 average price (G807).
10. No ex-China balance (G806).
11. Build arithmetic checks (G808).

---

### Data tables

The data tables that came with this memo are saved as separate files in this folder: `supporting_decisions.csv`, `WP8_prices.csv`, `WP8_assumptions.csv`, `WP8_scenario_levers.csv`, `WP8_scenario_links.csv`, `supporting_sensitivity.csv`, `WP8_sources.csv` (rows S8001–S8028 added), `WP8_gaps.csv` (updated and new rows), plus `input_manifest.md`.

## Anything that did not fit the layouts / needs the build to confirm

1. **L4 placeholder.** D28, D29 and D37 use the placeholder `F8-L4`. D28 must run before D02.
2. **D23 scope.** Confirm that it hits only the D15–D20 rows.
3. **New fields.** Confirm the new set_fields in D30/D31 and the year-list match in D31.
4. **D32 residual.** Confirm the identifier of the "Other countries" residual row.
5. **Hand-computed values.** These need confirming: high 2027–2035; low 2031–2035; history 2022–2024; stress_low_cdte_intensity (D33); stress_joint_tight.
6. **High 2035 captive.** The build shows 330 t, but the lines sum to 316 t (G808).
7. **stress_joint_tight demand.** It needs a demand-side copy of high; copy_scenario as written copies supply only.
8. **CdTe region list.** The L-CDTE-DEMAND links use the pattern D-cdte_pv-<region>; confirm the region list.
9. **Korea forecast levels.** SC-09 needs a scope decision given the 215 t actual for 2024 (G804).
10. **Meltvalue series.** It is cited in the price outlook but has no source ID (URL not checked).

---

## Save notes (added when saving, 2026-12-10)

The memo text above is unchanged from the research output. The points below record what was adjusted in the CSV files at the save step so the rules run in `wp8_build.py`, and what a scratch dry run of the build showed. No file in the project folder other than those listed under "Data tables" was written; `WP8_demand.csv`, `WP8_supply.csv` and `WP8_coverage.csv` were not touched.

**Mechanical changes to the rule file (intent unchanged)**
- D28, D29, D37: placeholder `F8-L4` replaced by the real flow_id `F8-cu_refinery_new_circuit_Rest_of_world` (answers item 1; G802 can be closed after the build).
- D27: `set_field` is `output_t` (the memo's "value" is not a model field). D32: matches `flow_id = F1-OTHER`, `output_t = 0`; no residual row exists for 2018, so it applies to 0 rows and is a record only (item 4).
- D30: the count basis is written into the row's `notes` (there is no `count_basis` field). D31: the research row was one column short; realigned. `tie_resolution` is not a model field, so D31 changes no value and documents the preference only (item 3).
- D44, D45: scenarios `low;base;high` in place of `all`, which in the script also means `actual` and would create empty 2026–2035 actual cells. Stress cases keep the default `partial`.
- Item 7 does not apply: `copy_scenario` in `wp8_build.py` copies demand as well as supply.

**Other files**
- `WP8_prices.csv`: `date` holds the year and `period` is `year` (the research rows had the run date and the year); currency/unit/product/purity follow the existing prices table (`US$`, `US$/kg`, `metal`, `99.95%`). Values and notes unchanged.
- `WP8_scenario_links.csv`: L-CDTE-DEMAND links use the demand_ids that exist in the build: `D-cdte_pv_North_America`, `_India`, `_Other_Asia`, `_China` in 2026, 2030 and 2035, and `D-cdte_pv_World` in the interpolated years (item 8).
- `WP8_sources.csv`: URLs written with normal `:` and `.` characters.
- `WP8_gaps.csv`: gaps already in the file (G853, G703, G010, G510, G404, G002, G852, G016) were updated in place: the WP8 2a text is put in front of the earlier workaround text and the row's description, wp and impact are kept; status changed only for G853 (open → partly_closed). G408 and G034 are added with their existing descriptions; G801–G809 are new.

**Dry run of the build (scratch copy, not saved to the project)**
All 45 rules applied without error. The balances equal the hand-recomputed figures in the memo: 2024 actual +68.0 t; high −171.4 (2027), −202.8 (2030), −361.6 (2035); low +382.0 (2035); stress_low_cdte_intensity +262.1 / +417.9 / +627.2 (2026 / 2030 / 2035); stress_joint_tight −174.4 / −530.0 / −788.3. The low-case cells marked "to confirm" are +208.0 (2031), +263.9 (2032), +308.0 (2033) and +341.0 (2034). D23 removed exactly the six D15–D20 rows (item 2). These remain to be confirmed by the step 2b build.

## Reference links for bracketed citation marks

Added when saving: the bracketed marks [n] in the memo text above point to these pages.

[1] https://investors.koreazinc.co.kr/media/a10b5ohw/korea-zinc-us-smelter-investment_english-version.pdf
[2] https://investors.koreazinc.co.kr/media/z1pp5yu3/korea-zinc-us-smelter-investment-english.pdf
[3] https://www.koreazinc.co.kr/en/wp-content/themes/koreazinc/assets/files/company/2022_%20Korea%20Zinc%20Sustainability%20Report_EN.pdf
[4] https://www.koreazinc.co.kr/wp-content/themes/koreazinc/assets/files/company/2024_KZ_Profile-240905_KR.pdf
[5] https://www.thecommoditiesnews.com/news/articleView.html?idxno=8753
[6] https://campaign.koreazinc.co.kr/newsroom/%EA%B3%A0%EB%A0%A4%EC%95%84%EC%97%B0-%EC%9D%B8%EB%93%90%EA%B3%BC-%EC%BD%94%EB%B0%9C%ED%8A%B8-%EB%93%B1-%ED%9D%AC%EC%86%8C%EA%B8%88%EC%86%8D%EB%8F%84-%EC%9C%84%ED%97%98%ED%95%98%EB%8B%A4/
[7] https://www.koreazinc.co.kr/wp-content/uploads/2025/07/2025-%EA%B3%A0%EB%A0%A4%EC%95%84%EC%97%B0-%ED%9A%8C%EC%82%AC%EC%86%8C%EA%B0%9C-%EB%B8%8C%EB%A1%9C%EC%8A%88%EC%96%B4_ENG.pdf
[8] https://campaign.koreazinc.co.kr/wp-content/uploads/2025/08/the_seventh_letter_to_shareholders_from_ceo_of_korea_zinc_250816.pdf
[9] https://investors.koreazinc.co.kr/media/j1tli2gz/the_seventh_letter_to_shareholders_from_ceo_of_korea_zinc.pdf
[10] https://investors.koreazinc.co.kr/media/hfzazcpu/%EA%B3%A0%EB%A0%A4%EC%95%84%EC%97%B0-%EC%A3%BC%EC%A3%BC-%EC%97%AC%EB%9F%AC%EB%B6%84%EA%BB%98-%EB%93%9C%EB%A6%AC%EB%8A%94-%EC%9D%BC%EA%B3%B1%EB%B2%88%EC%A7%B8-%EC%84%9C%ED%95%9C.pdf
[11] https://sirkularium.com/en/insight/manyar-smelter-restart-copper-value-ladder
[12] https://www.fcx.com/operations/indonesia
[13] https://karir.itb.ac.id/company/418102
[14] https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-tellurium.pdf
[15] https://www.fastmarkets.com/insights/korea-zincs-jpmorgan-backed-crucible-plant-to-focus-on-us-material/
[16] https://minedocs.com/31/Boliden-AR-2025.pdf
[17] https://www.boliden.com/globalassets/operations/exploration/mineral-resources-and-mineral-reserves-pdf/2020/resources-and-reserves-kankberg-2020-12-31.pdf
[18] https://www.heraldk.com/article/2025020921034315748
[19] https://campaign.koreazinc.co.kr/newsroom/%EC%9D%B4%EC%A0%9C%EC%A4%91-%EA%B3%A0%EB%A0%A4%EC%95%84%EC%97%B0-%EB%B6%80%ED%9A%8C%EC%9E%A5-%EC%A0%84%EB%9E%B5%EA%B4%91%EB%AC%BC-%EC%83%9D%EC%82%B0%EB%8F%99%ED%96%A5-%ED%98%84%EC%9E%A5%EC%A0%90/
[20] https://www.geopoliticalmonitor.com/critical-minerals-global-tellurium-supply-and-demand/
[21] https://www.bloomberg.com/news/articles/2026-03-05/us-defense-dept-seeks-information-to-expand-metal-stockpiles
[22] https://www.mining.com/web/us-defense-department-seeks-information-to-expand-metal-stockpiles/
[23] https://www.topdaily.kr/articles/113176
[24] https://biz.newdaily.co.kr/site/data/html/2025/10/29/2025102900215.html
[25] https://www.newstheai.com/news/articleView.html?idxno=7092
[26] https://campaign.koreazinc.co.kr/newsroom/%EC%A4%91%EA%B5%AD%EC%9D%B4-%ED%9D%AC%EC%86%8C%EA%B8%88%EC%86%8D-%ED%86%B5%EC%A0%9C%ED%95%A0-%EB%95%8C-%EB%8F%8B%EB%B3%B4%EC%9D%B4%EB%8A%94-%EA%B3%A0%EB%A0%A4%EC%95%84%EC%97%B0/
[27] https://eureka.patsnap.com/report/how-to-integrate-tellurium-recycling-into-pv-manufacturing
[28] https://www.scmp.com/economy/china-economy/article/3307410/chinas-critical-metal-exports-plummet-trade-war-curbs-take-effect
[29] https://vester.si/our-elements/elements/tellurium/market/
[30] https://news.metal.com/newscontent/A5LFWILLBZUZRURLEHVTF6TLINUGVVDGF26RWYA-te-market-quote-center-moves-up-smm-tellurium-market-weekly-review
[31] https://raremetals.net/prices/
[32] https://critical-minerals-news.com/tellurium-price/
[33] https://strategicmetalsinvest.com/tellurium-prices/
[34] https://meltvalue.com/tellurium-price
[35] https://www.materialsdispatch.com/en/policy-tracker
[36] https://zentriaflow.com/china-export-controls-2026
[37] https://www.lanthanides.io/elements/Te/
[38] https://mb.cision.com/Main/997/4301196/3912539.pdf
[39] https://par.nsf.gov/servlets/purl/10503494
[40] https://www.researchgate.net/publication/279582530_Selenium_and_Tellurium_from_Copper_Refinery_Slimes_and_their_Changing_Applications
[41] https://www.imarcgroup.com/tellurium-pricing-report
[42] https://hub.truesourcemetals.com/metals/tellurium
[43] https://www.urbanmines.com/china-implements-export-controls-on-tungsten-tellurium-and-other-related-items
[44] https://www.um-material.com/news/china-implements-export-controls-on-tungsten-tellurium-and-other-related-items/
[45] https://uk.investing.com/news/stock-market-news/first-solar-q3-2026-slides-margins-soar-despite-revenue-decline-93CH-4943563
[46] https://www.mercomindia.com/first-solar-cuts-2026-guidance-as-q3-revenue-falls-23-yoy


---

## Addendum – step 2b build (2026-12-10)

Added after the 2a run; the memo text above is unchanged. Figures here come from the build (`05_data/clean/balance.csv`), not by hand. All totals are identified (partial coverage).

**1. Korea forecast raised (user decision, SC-09 item 4).** The company-reported output found in 2a (133 / 176 / 215 t for 2022–24, B) replaces the 100/150/200 t range. 2025 actual carries 215 t; forecast low 175 t (2022–24 average), base 215 t, high 215 t. Gap G804 is resolved.

**2. High-case end-of-life recycling (user decision).** WP5's high 2035 end-of-life rows were speculative and dropped by D02. They are reclassed possible and risked at 50% (D46–D49), as for L4.

**3. Corrections to the memo text.**
- The low-scrap-recovery stress figures "−30 t (2030), −22.5 t (2035)" are changes against base, not balances. Build balances are now +174 t (2030) and +429 t (2035).
- The 2035 high captive question (G808) was not a summing error; it was the speculative end-of-life rows (item 2).
- `copy_scenario` copies demand as well as supply, so `stress_joint_tight` already uses high demand. The joint case now puts Korea at the low level (175 t; D38 = 0.814).
- D30 (Manyar) and D31 (ties) are record-only rules; D32 matches no row (2018 has no residual line).

**4. Balance after the build, t (identified, partial).**

| | 2024 | 2025 | 2026 | 2027 | 2030 | 2035 |
|---|---|---|---|---|---|---|
| Actual | +68 | +102 | | | | |
| Low | | | +46 | +51 | +237 | +457 |
| Base | | | +55 | −8 | +204 | +451 |
| High | | | −4 | −156 | −188 | −277 |
| Korea excluded | | | −160 | −223 | −11 | +236 |
| Low scrap recovery | | | +21 | −42 | +174 | +429 |
| Low CdTe intensity | | | +327 | +296 | +483 | +692 |
| Crucible full | | | +55 | −8 | +314 | +561 |
| Joint tightness | | | −99 | −257 | −455 | −643 |

**What changes in the conclusions.** Base is now in surplus in every year except 2027 (−8 t), so the "2026–27 deficit" becomes a near-balance in 2027. The answer to the key question is unchanged: by-product recovery and recycling keep up without new primary mines in base and low, and fail in high and in the joint case. Without Korea, base is in deficit until 2030. The price paths were set against the earlier balance (2a); WP9 or step 3 should check whether the base path (US$105 in 2027 falling to US$75) still fits a near-balanced 2027.


**Later changes (2026-12-10).** Price paths revised after WP9's price-path check: base falls to US$75/kg in 2030 and US$65 from 2032; low reaches US$40 from 2031; high unchanged (SC-12). New stress case `stress_captive_low` (First Solar loop at 50 t): base 2030 +91 t, 2026–27 −72 / −135 t (SC-11).
