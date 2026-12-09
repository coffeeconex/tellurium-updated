# WP4b: Untapped tellurium at copper refineries and copper-refinery Te supply, 2026–2035

The world's copper refineries are already recovering about half of the tellurium in their slimes, far more than the roughly one-fourth that Nassar et al. (2022) found for 2018. That leaves a commercially accessible untapped pool of only about 300 t/y of contained Te in the base case (range 50–800 t/y). We forecast copper-refinery Te supply of about 1,180 t in 2030 and 1,360 t in 2035 in the base case, against 945/935 t (low) and 1,410/1,810 t (high).

## TL;DR
- **The slime pool is smaller than often assumed.** Global anode slimes held an estimated ~2,100 t of contained Te in 2025 (range 1,700–2,700 t; estimate, grade D). About 1,600 t (1,000–2,400 t) is technically recoverable. After removing tonnes already recovered and plants with prohibitive constraints, only ~300 t/y (50–800 t/y) is commercially accessible. Recovery has risen from about one-fourth of contained Te in 2018 to roughly 45–55% in 2025, mostly because of Chinese capacity. The 2018 figure is from Nassar, Kim, Frenzel, Moats & Hayes (2022), who found that 2018 slimes held 1,930 t (95% CI 1,500–2,700), "nearly quadruple the reported tellurium production for that year".
- **Most additional supply will come from Chinese producers.** The single largest lever is better recovery at existing Chinese producers, whose plant data imply only 20–45% capture of slime Te, plus the slime expansions now under way (Jinguan 5,000→12,000 t/y slime; Daye's 4N line).[1][2] The largest identifiable non-Chinese untapped pool is Freeport Indonesia's Manyar precious metals refinery: an estimated 40–170 t/y contained at full rates, with no Te circuit disclosed.
- **Forecast totals.** Base case: 970 t in 2026 (dip from the Kennecott furnace outage and Chinese smelter cuts), 1,180 t in 2030 and 1,360 t in 2035. Low case: flat at ~940–950 t. High case: 1,410 t in 2030 and 1,810 t in 2035. New circuits outside China add at most ~0–140 t by 2030. Tailings contribute nothing material before 2035.

## Research cut-off date
Searches were run on **2026-12-09**. Sources are public only. Figures from paywalled consultancies (CRU, Wood Mackenzie, SMM paid tiers) appear only as free news snippets at grade C or lower, and are flagged.

## Method for estimating contained Te
**Layer 1: contained Te in slimes (SLM).** We use two cross-checks.
1. **Top-down.** We scale Nassar et al. (S0017) to 2025. They estimate 1,930 t Te contained in 2018 slimes (95% CI 1,500–2,700).[3] We assume 2018 electrolytic output of ≈20 Mt (assumption, D), which gives ≈95 g Te per tonne of electrolytic cathode (range 75–135). Applied to the ≈23 Mt electrolytic base for 2025 (WP4a, D), this yields 1,700–3,100 t.
2. **Bottom-up.** 115–122 kt of slime (5.0–5.3 kg/t anode, S0017) × 1.5–2.0% Te = 1,750–2,340 t.

We take **1,700 / 2,100 / 2,700 t** (low/base/high). The base is trimmed because the share of scrap-fed anodes (low Te) is rising. ICSG's 14 October 2026 forecast expects secondary refined output from scrap to grow about 4.7% in 2027, against around 3% for primary refined production including SX-EW (S4211).

**Deportment.** Nassar states that more than 98% of the Te in anodes reports to slimes (S0017).[4] Losses therefore happen in slime treatment, not in the tankhouse.

**Per-refinery rows.** Contained Te = cathode output (or capacity × utilisation) × slime fall × Te%. Each row states which input it uses.
- Slime fall is a plant figure where disclosed, otherwise 5.0–5.3 kg/t.
- Te% comes from a plant assay where available: Aurubis 1.5%, Amarillo 1.45%, Olympic Dam 3.5%, CCR 3.19% (S4208, 1993 patent; flagged >5 years old).[5]
- Otherwise we use porphyry slimes at 1–4% (S3001). Chinese literature says Chinese slimes are mostly about 1% Te (range 0.5–6%) (S4209, grade D).[6]
- These rows are value type `estimate`, grade D.

**Plant data imply low capture in China.** Public Chinese data allow implied-capture checks:
- **Southwest Copper** treats >8,000 t/y of slime in a Kaldo circuit and makes 50 t of Te powder (S4203).[7] That implies ~1% Te in the slime at ~60% recovery.[7]
- **Daye** treats 7,000+ t of slime (S4239) and produced 34.27 t of Te in 2025 (S4237).[8][9] That is 0.49% of slime mass.
- **Jinguan** treats 5,000 t/y of slime and makes 43.84 t/y of Cu2Te (S4242). At the Jinlong assay of 38.85% Te (S4207), that is ≈17 t Te, or 0.34% of slime mass.[2][10]

With slime Te of 1–2%, these plants capture roughly 17–60% of contained Te.

## Refineries with untapped potential
| Refinery (ID) | Est. slime t/y | Te in slime | Contained Te t/y | Current treatment | Barrier / constraint | Third-party access |
|---|---|---|---|---|---|---|
| PTFI Manyar PMR + PT Smelting (R0045/R0044) | ~4,000–4,200 at ~800 kt combined cathode (S4217) | 1–4% (porphyry range) | 40–170 (estimate D) | In-house PMR; Se but no Te disclosed. Manyar restarted late Aug 2026 | Indonesian export rules for intermediates; PMR flowsheet undisclosed | Low: slimes are now kept in-country |
| Chinese partial recoverers: Jinguan, Jinlong, Daye, Southwest Copper, Jinchuan, Zijin (R0101, R0102, R0016, R0015, R0017, R0014) | 5,000–12,000 each | ~0.5–2% | 50–180 each | In-house; Cu2Te or Te powder; Kaldo ~60% | Te lost to Kaldo/doré slag; low grade | None (export controls on Te products) |
| Adani Kutch (R0042) | ~2,100 at 400 kt | 1–2.5% (mixed imported concentrate) | 21–52 | Ramp-up; product list names Au, Ag, Se, Pt, no Te | Impure feed; ramp problems in 2026 | Possible if Cu2Te is sold |
| Almalyk (R0027) | ~770 now; ~1,560 at 300 kt | 1–4% | 8–31 now; 16–62 later | Te refined (18 t, capacity 50) | Smelter build ($2.5 bn) just started | None |
| Olympic Dam (R0048) | not disclosed | 3.5% | 18 per 100 kt cathode | No Te output | U-bearing circuit; remote | Possible |
| El Paso (R0002) | ~1,100 | 1.45–2% | 16–22 | Cu2Te exported | Buyer undisclosed | Already sold |
| CCR Montreal (R0005) | not found | 3.19% (1993) | 17 per 100 kt cathode | Conflict: Te or no Te | Pressure-leach Te extraction 27–87% | Unknown |
| Japan majors (R0007–R0009) | ~7,000 total | 2–3% decopperised | 140–220 total | Se+Te combined; TeO2 | Lost PT Smelting slimes in Dec 2024 | Some toll capacity |

Japan's Onahama circuit already showed that almost all slime Te can be captured as ~50% Cu2Te from decopperising liquor (S4236, 1990, grade D).[11] So the Japanese gap is mainly about economics, not technology.

## Global contained / recoverable / accessible Te
| Layer (2025 basis) | Low | Base | High | Method / exclusions |
|---|---|---|---|---|
| 1. Contained in slimes (SLM) | 1,700 | 2,100 | 2,700 | Electrolytic cathode × slime fall × Te%; excludes SX-EW |
| 2. Technically recoverable (TRC) | 1,000 | 1,600 | 2,400 | × 60/75/90% best-practice circuit recovery |
| 3. Commercially accessible, beyond current output | 50 | 300 | 800 | See steps below |

**Recovery rates behind Layer 2.**
- Industrial practice ranges from ~30% (production data, slime→Te slag; S4205) through Kaldo ~60%, semi-wet >70% and full-wet ~75% (S4203), up to 80–90% (S0017, S0050).[7][12][13]
- The 2026 LCA by Moats and co-authors assumes a pyrometallurgical baseline in which 92% of the Te left in leached slimes goes to doré slag (S4204).[14]

**How Layer 3 is derived.**
1. Start from TRC and subtract current copper-route output of 977 t.
2. Remove roughly half of the remainder. This covers plants whose slimes go to buyers without a Te circuit, closed or idle plants (Amarillo, Tuticorin), sanction-exposed Russian plants, and Kaldo-type flowsheets where the gain needs a new hydrometallurgical front end.

**What this means.** Implied 2025 capture is ~45% of contained Te (977/2,100). Nassar's "could more than triple" upside for 2018 has been about half used up by Chinese expansion.[13]

## Additional supply potential by route
Increments are relative to the 2025 baseline. Value type is assumption, grade D.

| Route | 2030 (low/base/high) | 2035 (low/base/high) | Likelihood |
|---|---|---|---|
| 1. Better recovery at existing producers (mostly China; Daye 4N line and decopperising-liquor Te; Jinguan slime expansion) | 20 / 70 / 160 | 20 / 120 / 300 | Probable |
| 2. New circuits at non-producers (PTFI, Adani, Olympic Dam) | 0 / 40 / 100 | 0 / 70 / 135 | Possible |
| 3. More slime processing (Almalyk 300 kt smelter; Kennecott growth) | 0 / 15 / 45 | 5 / 30 / 50 | Probable for Almalyk; possible for Kennecott |
| 4–5. New intermediate/final refining capacity and dedicated plants (toll Cu2Te refining in the West, e.g. under the DOE slime topic) | 5 / 30 / 40 | 15 / 70 / 150 | Speculative to possible |
| 6. Tailings and mine waste | 0 / 0 / 0 | 0 / 0 / 5 | Speculative |

**Dedicated processing.** No dedicated Te slime plant has been announced. DOE's April 2026 accelerator notice lists copper anode slimes in Topic 1A, with awards of up to $2 million each (S4225).[15] The August 2026 $162 million byproduct awards cover scandium, copper, antimony and rare earths, not Te (S4224).[16]

**Tailings.**
- Copper tailings average 0.40 ppm Te (S3045).
- A bioleaching study on gold tailings at 7.8 ppm Te is still at laboratory scale (S4233).[17]
- Fulcrum's Teck Hughes lab work reports 96% Te recovery from gold tailings (S4234, grade D).[18][19]
- Nothing reaches credible scale before 2035.

## Supply forecast 2026–2035
Contained Te, tonnes/year. Value type is assumption; full rows are in the `supply` CSV.

| Year | Low | Base | High |
|---|---|---|---|
| 2026 | 950 | 970 | 1,000 |
| 2027 | 950 | 1,010 | 1,065 |
| 2028 | 950 | 1,065 | 1,170 |
| 2029 | 940 | 1,120 | 1,290 |
| 2030 | 945 | 1,180 | 1,410 |
| 2031 | 945 | 1,230 | 1,500 |
| 2032 | 940 | 1,260 | 1,586 |
| 2033 | 940 | 1,295 | 1,667 |
| 2034 | 935 | 1,325 | 1,738 |
| 2035 | 935 | 1,360 | 1,810 |

**Supply lines.**
- **L1: China existing.** Baseline of 798 t (148 + 650) scaled to electrolytic volume, plus a recovery uplift.
  - Volume: −3% in 2026 then flat (low); ~+1.5%/y to 2030 and +1%/y after (base); +2%/y (high).
  - Volume evidence: in late November 2025 the China Smelters Purchase Team (CSPT) agreed to cut capacity load by more than 10% in 2026, and CNIA Vice President Chen Xuesen said about 2 Mt of planned smelting capacity had been halted (S4220). CNIA says concentrate-fed capacity is near its ceiling (S4221).
- **L2: Other existing producers** (Japan, Russian Federation, Uzbekistan, Canada, South Africa; 179 t in 2025). Canada dips in 2026 because of Kennecott's late-June flash converting furnace breach (S4215). Rio Tinto's Q3 2026 operations review says the rebuild took about 70 days and the furnace was back at normal capacity by the end of August. Kennecott refined 66 kt of copper in the first nine months of 2026, down 31%. Uzbekistan rises after the 300 kt Almalyk smelter (S4227).[20]
- **L3: PTFI.** Base case assumes a Te circuit from 2029 at ~60% of ~80 t contained.
- **L4: Other new circuits,** including Adani.
- **L5: Tailings.**

**Excluded.** Korea and the United States have no baseline tonnes because their output is not reported (consistent with USGS). Kankberg and recycling are excluded.

**Copper outlook used.** ICSG forecasts refined copper growth of 0.4% in 2026 and 3.4% in 2027 (S4211).[21] The IEA's Global Critical Minerals Outlook 2026 says the projected 2035 copper supply deficit has narrowed from around 30% to 25% as new projects advance, particularly in the DRC and Zambia (S4223). This still caps growth in concentrate-fed electrolytic output.

## Timing and likelihood
- **2026–2027 (operating):** volumes are flat to slightly down. Kennecott restores anode output after the furnace rebuild. Manyar is ramping. Freeport's Q3 2026 update puts Grasberg mill throughput at ~140,000 t/d (≈67% of pre-incident rates). It expects 80% of capacity in mid-2027 and near full capacity by year-end 2027 (S4217).
- **2027–2030 (probable):** Chinese recovery projects (Daye, Jinguan) and Almalyk's smelter. Daye's 2026 targets disagree: 36.2 t (annual results) versus a 45 t "self-produced Te" goal (S4240).[1][22] We use 36–45 t.
- **2029–2035 (possible to speculative):** PTFI Te circuit, Adani Te, Western toll refining. None has a public plan or capex. Kutch's Te design figure (96 t/y; S0076) remains a plan. Adani says it will reach 80–85% utilisation by March 2027 (S4213), after reports in April 2026 that it had not yet produced meaningful volumes (S4212).[23][24]

## Open questions and gaps
- Is the 650 t of unattributed Chinese output mostly copper-route? Identified non-Jiangxi plants (Daye 34, Southwest 50, Jinlong ~88, Jinguan ~17–22, Hengbang ~40) explain ~230 t. Vital's 106 t of Te in by-product is non-copper.[25]
- Te assays for PTFI, Adani and Olympic Dam slimes.
- Hengbang Te ingot conflict: 39.6 t/a vs 275.86 t/a.[26]
- Whether Aurubis's Te comes from copper slimes or secondary feeds.
- No Te recovery rates have been published for any plant except the Kaldo and other process-route averages (S4203).[7]

```csv
refinery_id,name,owner,operator,country,city,process_route,cu_refining_capacity_kt,cu_cathode_output_kt,output_year,anode_slime_t,te_in_slime_pct,contained_te_t,te_recovery_status,te_product,te_capacity_t,te_output_t,te_output_year,se_recovery,pm_circuit,slimes_destination,value_type,source_ids,confidence,notes
R0001,Kennecott,Rio Tinto,Rio Tinto Kennecott,United States of America,Magna,electrorefining,,,,,,,intermediate_only,Cu2Te,20,,,yes,yes,in_house,reported,S0067;S4214;S4215,B,WP4a row; new: furnace breach late Jun 2026; rebuilt in ~70 days to end-Aug (Rio Q3 2026 6-K); Cu2Te to 5N Plus
R0002,El Paso,Freeport-McMoRan,Freeport-McMoRan,United States of America,El Paso,electrorefining,410,217.8,2023,1100,1.45-2,16-22,intermediate_only,Cu2Te,,,,,,exported,estimate,S4003;S0017,D,WP4a row; contained added = slime x Amarillo/porphyry %
R0003,Amarillo,Asarco,Asarco,United States of America,Amarillo,electrorefining,,,,,1.45,,none,,,,,,,unknown,reported,S4046,C,carried from WP4a (idle since 2019)
R0004,5N Plus Montreal,5N Plus,5N Plus,Canada,Montreal,electrorefining,,,,,,,refined_metal,Te/CdTe,30,28,2025,,,,reported,S0001;S4214,B,WP4a row; refines Kennecott Cu2Te - not a slime producer
R0005,CCR,Glencore,Glencore,Canada,Montreal-East,electrorefining,,,,,3.19,,unknown,,,,,yes,yes,in_house,reported,S4025;S4208,D,WP4a conflict kept; 1993 patent: CCR slime 3.19% Te; Te extraction 27-87% (data >5y old)
R0006,Naoshima+Onahama,Mitsubishi Materials,Mitsubishi Materials,Japan,Naoshima/Onahama,electrorefining,,,,,,,refined_metal,Te 3N,32,,,yes,yes,in_house,reported,S4007;S4236,C,WP4a row; Onahama Cu2Te ~50% Te from decopperising liquor (S4236 1990)
R0007,Saganoseki,JX Metals,PPC,Japan,Saganoseki,electrorefining,,,,2500,,,partial,Se+Te,,,,yes,yes,in_house,reported,S4009,C,carried from WP4a
R0008,Niihama/Toyo,Sumitomo Metal Mining,SMM,Japan,Niihama,electrorefining,,,,,,,partial,TeO2,,,,yes,yes,in_house,reported,S0014,C,carried from WP4a
R0009,Dowa,Dowa,Dowa,Japan,Kosaka,electrorefining,,,,,,,unknown,,,,,,,unknown,reported,S0014,D,carried from WP4a
R0010,LS MnM Onsan,LS MnM,LS MnM,Korea Republic of,Onsan,electrorefining,,,,,,,refined_metal,Te 4N,50,,,yes,yes,in_house,reported,S4010,C,carried from WP4a
R0011,Korea Zinc Onsan,Korea Zinc,Korea Zinc,Korea Republic of,Onsan,electrorefining,,,,,,,unknown,,,,,,,unknown,reported,S4010,D,carried from WP4a
R0012,Jiangxi Guixi,Jiangxi Copper,Jiangxi Copper,China,Guixi,electrorefining,,,,,,,refined_metal,Te,,148.17,2025,yes,yes,in_house,reported,S3030,A,carried from WP4a
R0013,Tongling group,Tongling Nonferrous,Tongling,China,Tongling,electrorefining,,,,,,,refined_metal,Te incl. 6N,,,,yes,yes,in_house,reported,S3051;S4203,C,updated: group develops 6N Te (S3051); plant tonnes in R0101/R0102 only
R0014,Zijin Copper,Zijin Mining,Zijin,China,Shanghang,electrorefining,,,,5000,,,partial,by-product Te,,,,yes,yes,in_house,reported,S4245;S4203,C,updated unknown->partial: 2016 HKEX slime 3000->5000 t/y with Se Te by-products; no tonnage
R0015,Yunnan Copper Southwest,Yunnan Copper/Chinalco,Southwest Copper,China,Kunming,electrorefining,,,,8000,~1,80,partial,Te powder,50,,,yes,yes,in_house,reported,S4203,C,updated: Kaldo; Te powder 50 t (capacity basis unclear); Kaldo Te recovery ~60%; contained = 50/0.6 (estimate D)
R0016,Daye,China Daye Nonferrous,Daye,China,Huangshi,electrorefining,,,,7000,1-2,70-140,refined_metal,Te (4N line),,34.27,2025,yes,yes,in_house,reported,S4237;S4239;S4240,C,updated unknown->refined_metal; 2022 30.37 t; 2023 21.51 t; 2026 target 36.2 t vs goal 45 t
R0017,Jinchuan,Jinchuan Group,Jinchuan,China,Jinchang,electrorefining,,,,9000,,,partial,,,,,yes,yes,in_house,reported,S4246;S4203,C,updated: 9000+ t/y slime; SMM speaker lists Jinchuan as Te recoverer; no Te tonnage
R0018,Baiyin HPT,Baiyin Nonferrous,Baiyin,China,Baiyin,electrorefining,,,,,,,refined_metal,HPT,,,,,,,reported,S3053,C,carried from WP4a
R0019,Henan Yuguang,Yuguang Gold&Lead,Yuguang,China,Jiyuan,electrorefining,,,,,,,partial,,,,,,,,reported,S3052,C,lead route; carried from WP4a
R0020,Zhuzhou,Zhuzhou Smelter,Zhuzhou,China,Zhuzhou,electrorefining,,,,,,,unknown,,,,,,,,reported,S3055,D,carried from WP4a
R0021,Xiangguang,Shandong Xiangguang,Xiangguang,China,Yanggu,electrorefining,,,,,,,unknown,,,,,,,,reported,S4203,D,only 1000 t other rare/precious metals disclosed (subagent)
R0022,Dongying Fangyuan,Fangyuan,Fangyuan,China,Dongying,electrorefining,,,,,,,unknown,,,,,,,,reported,S0082,D,5000 t/y rare/precious processing (2016 prospectus); no Te
R0023,Vital Materials,Vital,Vital,China,Hunan,electrorefining,,,,,,,refined_metal,Te by-product,106,,,,,,estimate,S4247,C,non-copper secondary: 285.75 t/a by-product at 36.98% Te = 106 t; exclude from Cu route
R0024,Uralelektromed,UMMC,UMMC,Russian Federation,Verkhnyaya Pyshma,electrorefining,,,,,,,refined_metal,Te,,,,yes,yes,in_house,reported,S3032,C,carried from WP4a
R0025,Kyshtym,RCC,RCC,Russian Federation,Kyshtym,electrorefining,,,,,,,unknown,,,,,,,,reported,S3032,D,carried from WP4a
R0026,Norilsk,Nornickel,Nornickel,Russian Federation,Norilsk,electrorefining,,,,,,,unknown,,,,,,,,reported,S3032,D,carried from WP4a
R0027,Almalyk,Almalyk MMC,Almalyk MMC,Uzbekistan,Almalyk,electrorefining,,148.5,2025,770,1-4,8-31,refined_metal,Te,50,18,2025,,,in_house,estimate,S0001;S4228;S4227,D,updated: 300 kt smelter under construction ($2.5bn; S4226)
R0028,Balkhash,Kazakhmys,Kazakhmys,Kazakhstan,Balkhash,electrorefining,,,,,,,unknown,,,,,,,,reported,S0019,D,carried from WP4a
R0029,Rönnskär,Boliden,Boliden,Sweden,Skelleftehamn,electrorefining,,,,,,,unknown,,,,,,,,reported,S4017,D,carried from WP4a
R0030,Kankberg,Boliden,Boliden,Sweden,Boliden,both,,,,,,,intermediate_only,Te cement,,48,2025,,,exported,reported,S0001;S4018,B,mine not refinery; excluded from WP4b
R0031,Harjavalta/Pori,Boliden,Boliden,Finland,Pori,electrorefining,,,,,,,unknown,,,,,,,,reported,S4017,D,carried from WP4a
R0032,Aurubis Hamburg,Aurubis,Aurubis,Germany,Hamburg,electrorefining,,,,,1.5,,refined_metal,Te 99.995% and TeO2,,,,yes,yes,in_house,reported,S4230;S4015,C,REOPENED partial->refined_metal: product pages list Te metal and TeO2 'from our copper smelters'; tonnage undisclosed; feed incl. secondary
R0033,Aurubis Olen,Aurubis,Aurubis,Belgium,Olen,electrorefining,,,,,,,unknown,,,,,,,,reported,S4015,D,carried from WP4a
R0034,Aurubis Pirdop,Aurubis,Aurubis,Bulgaria,Pirdop,electrorefining,,,,,,,unknown,,,,,,,,reported,S4023,D,carried from WP4a
R0035,Umicore Hoboken,Umicore,Umicore,Belgium,Hoboken,electrorefining,,,,,,,refined_metal,Te,,,,,,,reported,S4013,C,carried from WP4a (PM refinery processing third-party feeds)
R0036,KGHM Głogów/Legnica,KGHM,KGHM,Poland,Głogów,electrorefining,,,,,,,unknown,,,,,yes,yes,in_house,reported,S0019,D,carried from WP4a
R0037,Atlantic Copper,Freeport-McMoRan,Atlantic Copper,Spain,Huelva,electrorefining,,,,,,,none,,,,,,,sold_third_party,reported,S4032,C,carried from WP4a
R0038,Zijin Bor,Zijin,Serbia Zijin Copper,Serbia,Bor,electrorefining,,,,,,,unknown,,,,,,,,reported,S4037,D,carried from WP4a
R0039,PASAR,Glencore,PASAR,Philippines,Isabel,electrorefining,,,,,,,partial,,,,,,,,reported,S0012,D,carried from WP4a (inferred)
R0040,Hindalco Dahej,Hindalco,Hindalco,India,Dahej,electrorefining,,,,,,,unknown,,,,,,,,reported,S4019,D,carried from WP4a
R0041,Sterlite Tuticorin,Vedanta,Vedanta,India,Thoothukudi,electrorefining,,,,,,,none,,,,,,,,reported,S3054,C,closed 2018
R0042,Adani Kutch,Adani Enterprises,Kutch Copper,India,Mundra,electrorefining,500,,,2100,1-2.5,21-52,unknown,,96,,,yes,yes,in_house,estimate,S0076;S4212;S4213,D,updated: ramp troubled 2026; 80-85% util. targeted Mar 2027 (company via press); Te 96 t/y is design only
R0043,Hindustan Copper ICC,HCL,HCL,India,Ghatsila,electrorefining,,,,,,,none,,,,,,,exported,reported,S3054,C,carried from WP4a
R0044,PT Smelting,Mitsubishi/PTFI,PT Smelting,Indonesia,Gresik,electrorefining,,,,2000,,,intermediate_only,Cu2Te,,,,,,in_house,reported,S4054;S4219,C,slimes now to PTFI PMR; contained counted in R0045
R0045,PTFI Manyar+PMR,PT Freeport Indonesia,PTFI,Indonesia,Gresik,electrorefining,800,,,4000-4200,1-4,40-170,none,,,,,yes,yes,in_house,estimate,S4217;S4005;S4219,D,800 kt is combined incl. PT Smelting; restarted late Aug 2026; PMR 6000 t/y; Se yes; no Te disclosed
R0046,Amman,Amman Mineral,AMIN,Indonesia,Sumbawa,electrorefining,,,,,,,unknown,,,,,,,,reported,S4043,D,carried from WP4a
R0047,Townsville,Glencore,Glencore,Australia,Townsville,electrorefining,,,,,,,unknown,,,,,,,,reported,S4026,D,carried from WP4a
R0048,Olympic Dam,BHP,BHP,Australia,Roxby Downs,both,,,,,3.5,,none,,,,,,,,reported,S0017,D,carried from WP4a; 18 t Te per 100 kt cathode at 5.2 kg/t
R0049,Codelco refineries,Codelco,Codelco,Chile,,both,,,,,,,unknown,,,,,,,sold_third_party,reported,S4034;S4049,D,carried from WP4a
R0050,ENAMI Paipote,ENAMI,ENAMI,Chile,Copiapó,electrorefining,,,,,,,unknown,,,,,,,,reported,S0019,D,carried from WP4a
R0051,Ilo,Southern Copper,SPCC,Peru,Ilo,electrorefining,,,,,,,unknown,,,,,,,,reported,S0019,D,carried from WP4a
R0052,La Caridad,Southern Copper,Mexicana de Cobre,Mexico,Nacozari,electrorefining,,,,,,,unknown,,,,,,,,reported,S0019,D,carried from WP4a
R0053,Palabora,Palabora,Palabora,South Africa,Phalaborwa,electrorefining,,,,,,,partial,,10,5,2025,,,,reported,S0001,C,WP4a (country output)
R0054,Tsumeb,Dundee,Dundee,Namibia,Tsumeb,electrorefining,,,,,,,unknown,,,,,,,,reported,S0019,D,carried from WP4a
R0055,DRC/Zambia aggregate,various,various,Democratic Republic of the Congo,,sx_ew,,,,,,,none,,,,,,,,reported,S0002,C,SX-EW excluded
R0056,Trail,Teck,Teck,Canada,Trail,electrorefining,,,,,,,unknown,,,,,,,,reported,S0019,D,carried from WP4a
R0057,Copper Cliff,Vale,Vale,Canada,Sudbury,electrorefining,,,,,,,unknown,,,,,,,,reported,S0019,D,carried from WP4a
R0101,Tongling Jinguan (Shuangshan),Tongling Nonferrous,Jinguan Copper,China,Tongling,electrorefining,,,,5000,1-2,50-100,partial,Cu2Te 43.84 t/y gross,,17-22,,yes,yes,in_house,estimate,S4242;S4207;S4250,C,design Cu2Te x 38.85-50.1% Te; slime expansion to 12000 t/y; Jinguan II 500 kt ramping (S4250)
R0102,Tongling Jinlong,Tongling Nonferrous,Jinlong Copper,China,Tongling,electrorefining,,,,,,,intermediate_only,Cu2Te (38.85% Te),,88,,yes,yes,in_house,reported,S4207,C,source estimate: 83.98 t refined Te/y at 95% => ~88 t Te in Cu2Te
R0103,Shandong Hengbang,Hengbang (Jiangxi Copper),Hengbang,China,Yantai,electrorefining,,,,10000,,,refined_metal,Te ingot 4N,39.6,,,yes,yes,in_house,reported,S4244,C,EIA 2022 conflict 39.624 vs 275.86 t/a; gold-concentrate feed too
R0104,Chifeng Jintong Phase II,Chifeng Jintong,Chifeng Jintong,China,Chifeng,electrorefining,,,,,,,unknown,,,,,,,,reported,S4251;S4250,D,first cathode Oct 2026; 300 kt (CRU snippet); no Te evidence
R0105,Guangxi Jinchuan,Jinchuan Group,Guangxi Jinchuan,China,Fangchenggang,electrorefining,,,,,,,unknown,,,,,,,,reported,S4249,D,listed in new-capacity table; no Te evidence
```

```csv
year,scenario,supply_source,country,region,asset_id,capacity_t,output_t,probability_class,value_type,source_ids,confidence,notes
2026,low,cu_refinery_existing,China,China,,,780,operating,assumption,S0001;S4220;S4221,D,L1
2027,low,cu_refinery_existing,China,China,,,780,operating,assumption,S0001;S4220;S4221,D,L1
2028,low,cu_refinery_existing,China,China,,,780,operating,assumption,S0001;S4220;S4221,D,L1
2029,low,cu_refinery_existing,China,China,,,780,operating,assumption,S0001;S4220;S4221,D,L1
2030,low,cu_refinery_existing,China,China,,,780,operating,assumption,S0001;S4220;S4221,D,L1
2031,low,cu_refinery_existing,China,China,,,780,operating,assumption,S0001;S4220;S4221,D,L1
2032,low,cu_refinery_existing,China,China,,,770,operating,assumption,S0001;S4220;S4221,D,L1
2033,low,cu_refinery_existing,China,China,,,770,operating,assumption,S0001;S4220;S4221,D,L1
2034,low,cu_refinery_existing,China,China,,,760,operating,assumption,S0001;S4220;S4221,D,L1
2035,low,cu_refinery_existing,China,China,,,760,operating,assumption,S0001;S4220;S4221,D,L1
2026,base,cu_refinery_existing,China,China,,,800,operating,assumption,S0001;S4211;S4237;S4242,D,L1 +10
2027,base,cu_refinery_existing,China,China,,,830,operating,assumption,S0001;S4211;S4237;S4242,D,L1 +25
2028,base,cu_refinery_existing,China,China,,,860,operating,assumption,S0001;S4211;S4237;S4242,D,L1 +40
2029,base,cu_refinery_existing,China,China,,,890,operating,assumption,S0001;S4211;S4237;S4242,D,L1 +55
2030,base,cu_refinery_existing,China,China,,,920,operating,assumption,S0001;S4211;S4237;S4242,D,L1 +70
2031,base,cu_refinery_existing,China,China,,,940,operating,assumption,S0001;S4211;S4237;S4242,D,L1 +80
2032,base,cu_refinery_existing,China,China,,,950,operating,assumption,S0001;S4211;S4237;S4242,D,L1 +90
2033,base,cu_refinery_existing,China,China,,,970,operating,assumption,S0001;S4211;S4237;S4242,D,L1 +100
2034,base,cu_refinery_existing,China,China,,,990,operating,assumption,S0001;S4211;S4237;S4242,D,L1 +110
2035,base,cu_refinery_existing,China,China,,,1010,operating,assumption,S0001;S4211;S4237;S4242,D,L1 +120
2026,high,cu_refinery_existing,China,China,,,820,operating,assumption,S0001;S4211;S4203,D,L1 +15
2027,high,cu_refinery_existing,China,China,,,860,operating,assumption,S0001;S4211;S4203,D,L1 +40
2028,high,cu_refinery_existing,China,China,,,910,operating,assumption,S0001;S4211;S4203,D,L1 +80
2029,high,cu_refinery_existing,China,China,,,970,operating,assumption,S0001;S4211;S4203,D,L1 +120
2030,high,cu_refinery_existing,China,China,,,1030,operating,assumption,S0001;S4211;S4203,D,L1 +160
2031,high,cu_refinery_existing,China,China,,,1070,operating,assumption,S0001;S4211;S4203,D,L1 +190
2032,high,cu_refinery_existing,China,China,,,1120,operating,assumption,S0001;S4211;S4203,D,L1 +220
2033,high,cu_refinery_existing,China,China,,,1170,operating,assumption,S0001;S4211;S4203,D,L1 +250
2034,high,cu_refinery_existing,China,China,,,1210,operating,assumption,S0001;S4211;S4203,D,L1 +275
2035,high,cu_refinery_existing,China,China,,,1260,operating,assumption,S0001;S4211;S4203,D,L1 +300
2026,low,cu_refinery_existing,,Rest of world,,,170,operating,assumption,S0001;S4215,D,L2 JP+RU+UZ+CA+ZA
2027,low,cu_refinery_existing,,Rest of world,,,170,operating,assumption,S0001;S4215,D,L2
2028,low,cu_refinery_existing,,Rest of world,,,170,operating,assumption,S0001,D,L2
2029,low,cu_refinery_existing,,Rest of world,,,160,operating,assumption,S0001,D,L2
2030,low,cu_refinery_existing,,Rest of world,,,160,operating,assumption,S0001,D,L2
2031,low,cu_refinery_existing,,Rest of world,,,160,operating,assumption,S0001;S4227,D,L2
2032,low,cu_refinery_existing,,Rest of world,,,160,operating,assumption,S0001;S4227,D,L2
2033,low,cu_refinery_existing,,Rest of world,,,160,operating,assumption,S0001;S4227,D,L2
2034,low,cu_refinery_existing,,Rest of world,,,160,operating,assumption,S0001;S4227,D,L2
2035,low,cu_refinery_existing,,Rest of world,,,160,operating,assumption,S0001;S4227,D,L2
2026,base,cu_refinery_existing,,Rest of world,,,170,operating,assumption,S0001;S4215,D,L2 Kennecott outage
2027,base,cu_refinery_existing,,Rest of world,,,180,operating,assumption,S0001;S4216,D,L2
2028,base,cu_refinery_existing,,Rest of world,,,190,operating,assumption,S0001;S4216,D,L2
2029,base,cu_refinery_existing,,Rest of world,,,190,probable,assumption,S0001;S4227,D,L2 Almalyk smelter
2030,base,cu_refinery_existing,,Rest of world,,,190,probable,assumption,S0001;S4227,D,L2
2031,base,cu_refinery_existing,,Rest of world,,,200,probable,assumption,S0001;S4227,D,L2
2032,base,cu_refinery_existing,,Rest of world,,,200,probable,assumption,S0001;S4227,D,L2
2033,base,cu_refinery_existing,,Rest of world,,,200,probable,assumption,S0001;S4227,D,L2
2034,base,cu_refinery_existing,,Rest of world,,,200,probable,assumption,S0001;S4227,D,L2
2035,base,cu_refinery_existing,,Rest of world,,,210,probable,assumption,S0001;S4227,D,L2
2026,high,cu_refinery_existing,,Rest of world,,,180,operating,assumption,S0001,D,L2
2027,high,cu_refinery_existing,,Rest of world,,,200,operating,assumption,S0001;S4216,D,L2
2028,high,cu_refinery_existing,,Rest of world,,,220,probable,assumption,S0001;S4216;S4227,D,L2
2029,high,cu_refinery_existing,,Rest of world,,,230,probable,assumption,S0001;S4227,D,L2
2030,high,cu_refinery_existing,,Rest of world,,,240,probable,assumption,S0001;S4227,D,L2
2031,high,cu_refinery_existing,,Rest of world,,,250,probable,assumption,S0001;S4227,D,L2
2032,high,cu_refinery_existing,,Rest of world,,,250,probable,assumption,S0001;S4227,D,L2
2033,high,cu_refinery_existing,,Rest of world,,,250,probable,assumption,S0001;S4227,D,L2
2034,high,cu_refinery_existing,,Rest of world,,,260,probable,assumption,S0001;S4227,D,L2
2035,high,cu_refinery_existing,,Rest of world,,,260,probable,assumption,S0001;S4227,D,L2
2026,low,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,,0,possible,assumption,S4217,D,L3
2027,low,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,,0,possible,assumption,S4217,D,L3
2028,low,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,,0,possible,assumption,S4217,D,L3
2029,low,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,,0,possible,assumption,S4217,D,L3
2030,low,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,,0,possible,assumption,S4217,D,L3
2031,low,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,,0,possible,assumption,S4217,D,L3
2032,low,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,,0,possible,assumption,S4217,D,L3
2033,low,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,,0,possible,assumption,S4217,D,L3
2034,low,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,,0,possible,assumption,S4217,D,L3
2035,low,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,,0,possible,assumption,S4217,D,L3
2026,base,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,,0,possible,assumption,S4217,D,L3
2027,base,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,,0,possible,assumption,S4217;S4218,D,L3
2028,base,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,,0,possible,assumption,S4217;S4218,D,L3
2029,base,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,50,10,possible,assumption,S4217;S4218,D,L3 circuit start
2030,base,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,50,25,possible,assumption,S4217,D,L3
2031,base,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,50,35,possible,assumption,S4217,D,L3
2032,base,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,50,40,possible,assumption,S4217,D,L3
2033,base,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,50,45,possible,assumption,S4217,D,L3
2034,base,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,50,45,possible,assumption,S4217,D,L3
2035,base,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,50,45,possible,assumption,S4217,D,L3 ~60% of ~80 t
2026,high,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,,0,possible,assumption,S4217,D,L3
2027,high,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,,0,possible,assumption,S4217,D,L3
2028,high,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,80,15,possible,assumption,S4217,D,L3
2029,high,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,80,40,possible,assumption,S4217,D,L3
2030,high,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,80,60,possible,assumption,S4217,D,L3
2031,high,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,80,70,possible,assumption,S4217,D,L3
2032,high,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,80,75,possible,assumption,S4217,D,L3
2033,high,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,80,75,possible,assumption,S4217,D,L3
2034,high,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,80,75,possible,assumption,S4217,D,L3
2035,high,cu_refinery_new_circuit,Indonesia,Other Asia,R0045,80,75,possible,assumption,S4217,D,L3
2026,low,cu_refinery_new_circuit,,Rest of world,,,0,speculative,assumption,S4212,D,L4 incl India
2027,low,cu_refinery_new_circuit,,Rest of world,,,0,speculative,assumption,S4212,D,L4
2028,low,cu_refinery_new_circuit,,Rest of world,,,0,speculative,assumption,S4212,D,L4
2029,low,cu_refinery_new_circuit,,Rest of world,,,0,speculative,assumption,S4212,D,L4
2030,low,cu_refinery_new_circuit,,Rest of world,,,5,possible,assumption,S4213,D,L4
2031,low,cu_refinery_new_circuit,,Rest of world,,,5,possible,assumption,S4213,D,L4
2032,low,cu_refinery_new_circuit,,Rest of world,,,10,possible,assumption,S4213,D,L4
2033,low,cu_refinery_new_circuit,,Rest of world,,,10,possible,assumption,S4213,D,L4
2034,low,cu_refinery_new_circuit,,Rest of world,,,15,possible,assumption,S4213,D,L4
2035,low,cu_refinery_new_circuit,,Rest of world,,,15,possible,assumption,S4213,D,L4
2026,base,cu_refinery_new_circuit,,Rest of world,,,0,possible,assumption,S4212,D,L4
2027,base,cu_refinery_new_circuit,,Rest of world,,,0,possible,assumption,S4213,D,L4
2028,base,cu_refinery_new_circuit,,Rest of world,,,15,possible,assumption,S4213;S4225,D,L4 India 5 + others 10
2029,base,cu_refinery_new_circuit,,Rest of world,,,30,possible,assumption,S4213;S4225,D,L4
2030,base,cu_refinery_new_circuit,,Rest of world,,,45,possible,assumption,S4213;S4225,D,L4
2031,base,cu_refinery_new_circuit,,Rest of world,,,55,possible,assumption,S4225,D,L4
2032,base,cu_refinery_new_circuit,,Rest of world,,,70,possible,assumption,S4225,D,L4
2033,base,cu_refinery_new_circuit,,Rest of world,,,80,possible,assumption,S4225,D,L4
2034,base,cu_refinery_new_circuit,,Rest of world,,,90,possible,assumption,S4225,D,L4
2035,base,cu_refinery_new_circuit,,Rest of world,,,95,possible,assumption,S4225,D,L4 India 25 + others 70
2026,high,cu_refinery_new_circuit,,Rest of world,,,0,speculative,assumption,S4225,D,L4
2027,high,cu_refinery_new_circuit,,Rest of world,,,5,speculative,assumption,S4225,D,L4
2028,high,cu_refinery_new_circuit,,Rest of world,,,25,speculative,assumption,S4225,D,L4
2029,high,cu_refinery_new_circuit,,Rest of world,,,50,speculative,assumption,S4225,D,L4
2030,high,cu_refinery_new_circuit,,Rest of world,,,80,speculative,assumption,S4225,D,L4
2031,high,cu_refinery_new_circuit,,Rest of world,,,110,speculative,assumption,S4225,D,L4
2032,high,cu_refinery_new_circuit,,Rest of world,,,140,speculative,assumption,S4225,D,L4
2033,high,cu_refinery_new_circuit,,Rest of world,,,170,speculative,assumption,S4225,D,L4
2034,high,cu_refinery_new_circuit,,Rest of world,,,190,speculative,assumption,S4225,D,L4
2035,high,cu_refinery_new_circuit,,Rest of world,,,210,speculative,assumption,S4225,D,L4
2026,low,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045,D,L5
2027,low,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045,D,L5
2028,low,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045,D,L5
2029,low,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045,D,L5
2030,low,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045,D,L5
2031,low,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045,D,L5
2032,low,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045,D,L5
2033,low,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045,D,L5
2034,low,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045,D,L5
2035,low,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045,D,L5
2026,base,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045;S4233,D,L5
2027,base,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045;S4233,D,L5
2028,base,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045;S4233,D,L5
2029,base,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045;S4233,D,L5
2030,base,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045;S4233,D,L5
2031,base,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045;S4233,D,L5
2032,base,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045;S4233,D,L5
2033,base,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045;S4233,D,L5
2034,base,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045;S4233,D,L5
2035,base,tailings_waste,,Rest of world,,,0,speculative,assumption,S3045;S4233,D,L5
2026,high,tailings_waste,,Rest of world,,,0,speculative,assumption,S4233;S4234,D,L5
2027,high,tailings_waste,,Rest of world,,,0,speculative,assumption,S4233;S4234,D,L5
2028,high,tailings_waste,,Rest of world,,,0,speculative,assumption,S4233;S4234,D,L5
2029,high,tailings_waste,,Rest of world,,,0,speculative,assumption,S4233;S4234,D,L5
2030,high,tailings_waste,,Rest of world,,,0,speculative,assumption,S4233;S4234,D,L5
2031,high,tailings_waste,,Rest of world,,,0,speculative,assumption,S4233;S4234,D,L5
2032,high,tailings_waste,,Rest of world,,,1,speculative,assumption,S4233;S4234,D,L5 pilot
2033,high,tailings_waste,,Rest of world,,,2,speculative,assumption,S4233;S4234,D,L5
2034,high,tailings_waste,,Rest of world,,,3,speculative,assumption,S4233;S4234,D,L5
2035,high,tailings_waste,,Rest of world,,,5,speculative,assumption,S4233;S4234,D,L5
```

```csv
obs_id,wp,stage,metric,entity,country,region,year,scenario,value,value_low,value_high,unit,te_basis,product_form,purity,value_type,source_ids,page_ref,confidence,notes
O4201,WP4b,SLM,share of anode Te recovered,World,,,2018,actual,26,18,33,%,contained,,,reported,S0017,results,B,source estimate (95% CI)
O4202,WP4b,SLM,anode Te reporting to slimes,World,,,2018,actual,98,,,%,contained,,,reported,S0017,methods,B,">98%"
O4203,WP4b,TRC,Te recovery Kaldo / semi-wet / full-wet / combined,China,China,China,2025,actual,60,40,75,%,contained,,,reported,S4203,,C,Kaldo ~60; semi-wet >70; full-wet ~75; combined ~40
O4204,WP4b,TRC,slime-to-Te-slag recovery (production data),China,China,China,,actual,30,,,%,contained,Te slag,,reported,S4205,intro,B,10-30% lost in pretreatment
O4205,WP4b,SLM,Te in Cu2Te slag,Jinlong Copper,China,China,2023,actual,38.85,,,%,gross,Cu2Te,,reported,S4207,Table 1,B,Cu 37.65%
O4206,WP4b,REF,Te output,China Daye,China,China,2025,actual,34.27,,,t,contained,Te,,reported,S4237,,C,2026 target 36.2
O4207,WP4b,INT,Cu2Te design output,Tongling Jinguan,China,China,,actual,43.84,,,t/y,gross,Cu2Te,,reported,S4242,,B,slime 5000 t/y
O4208,WP4b,SLM,global contained Te in slimes,World,,,2025,base,2100,1700,2700,t,contained,,,estimate,S0017;S0002,,D,Layer 1
O4209,WP4b,TRC,global technically recoverable Te,World,,,2025,base,1600,1000,2400,t,contained,,,estimate,S0017;S4203,,D,Layer 2
O4210,WP4b,ERC,commercially accessible untapped Te,World,,,2025,base,300,50,800,t,contained,,,estimate,S0017;S0001,,D,Layer 3; price not modelled
O4211,WP4b,TRC,PTFI contained Te at full rates,PTFI,Indonesia,Other Asia,2028,base,80,40,170,t,contained,,,estimate,S4217,,D,800 kt x 5.0-5.3 kg/t x 1-4%
O4212,WP4b,TRC,doré slag loss of leached-slime Te (LCA assumption),Generic,,,2026,actual,92,,,%,contained,,,reported,S4204,,B,author assumption
```

```csv
source_id,title,publisher,author,publication_date,url,source_type,default_grade,paywalled,access_date,local_file,notes
S4201,Critical Minerals Review 2022,USGS,USGS NMIC,2023-05-30,https://apps.usgs.gov/minerals-information-archives/articles/USGS-Critical-Minerals-Review-2022.pdf,agency_report,B,no,2026-12-09,,Nassar summary; ~90% of Te lost to tailings
S4203,Southwest Copper: Se/Te recovery technology (SMM conference),SMM,Wang Pengcheng,2025-06-14,https∶//news.metal.com/newscontent/103376223-shared-by-the-director-of-the-rare-and-precious-metals-plant-of-yunnan-copper-southwest-copper-industry-current-status-and-development-of-selenium-and-tellurium-recovery-technology-minor-metals-conference,conference,C,no,2026-12-09,,free SMM news
S4204,Effect of allocation ... Te production from copper anode slimes,Sustainability 18:6273,Paschalidou; Awuah-Offei; Moats,2026-06-18,https://www.mdpi.com/2071-1050/18/12/6273,peer_reviewed,B,no,2026-12-09,,
S4205,Extracting Te from calcine of copper anode slime,J. Cleaner Production,,2020,https://www.sciencedirect.com/science/article/abs/pii/S095965262031684X,peer_reviewed,B,yes,2026-12-09,,abstract only
S4206,Kinetics of Te recovery by Na2S leaching from copper anode slime,Separation and Purification Technology,,2025,https://www.sciencedirect.com/science/article/abs/pii/S1383586625038468,peer_reviewed,B,yes,2026-12-09,,Kaldo ~60%
S4207,Te recovery from Cu2Te slag (Jinlong),矿冶 Mining and Metallurgy 32(1),,2023-02,https://www.sciengine.com/parse/pdf/1005-7854/2AE498F9947C4E46A86E4E46812F43BA.pdf,peer_reviewed,B,no,2026-12-09,,
S4208,US5271909 Method of tellurium separation from copper electrorefining slime,USPTO,,1993,https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5271909,patent,D,no,2026-12-09,,CCR slime; >5 years old
S4209,从铜阳极泥中回收碲研究现状,运田金属 (company website),,,https://m.sgyuntianjs.com/a/538.html,other,D,no,2026-12-09,,secondary
S4211,ICSG: global copper surplus to widen in 2027 (Oct 2026 forecast),MINING.COM,,2026-10-14,https://www.mining.com/global-copper-surplus-to-more-than-triple-by-2027-icsg/,trade_press,C,no,2026-12-09,,basis conflict: 30.4 Mt (E&MJ) vs 28.76 Mt adjusted
S4212,Adani's copper plant said to be beset by problems,Bloomberg via MINING.COM,,2026-04-29,https://www.mining.com/web/billionaire-adanis-copper-plant-said-to-be-beset-by-problems/,trade_press,C,no,2026-12-09,,anonymous sources; company denied
S4213,Adani Kutch Copper targets 85% output by March,Whalesbook,,2026-11-06,https∶//www·whalesbook.com/news/English/industrial-goodsservices/Adani-Enterprises-Kutch-Copper-Targets-85percent-Output-by-March/6aed78b94fc30694db60b0ab,trade_press,D,no,2026-12-09,,
S4214,Rio Tinto expands solar power capacity at Kennecott,Rio Tinto,,2026-01-20,https://www.riotinto.com/en/news/releases/2026/rio-tinto-expands-solar-power-capacity-at-kennecott-utah,company_filing,B,no,2026-12-09,,
S4215,Rio Tinto 2026 half-year Form 6-K,SEC,Rio Tinto,2026-07,https://www.sec.gov/Archives/edgar/data/0000863064/000162828026050377/rio-20260630_d2.htm,company_filing,A,no,2026-12-09,,Kennecott furnace breach
S4216,Rio Tinto 2026 conference presentation (6-K),SEC,Rio Tinto,2026,https://www.sec.gov/Archives/edgar/data/0000863064/000086306426000031/ex05d12mmsconf26asx.htm,company_presentation,B,no,2026-12-09,,Kennecott +40-50% 2025-2028
S4217,Freeport Third-Quarter 2026 Operational Update,SEC,Freeport-McMoRan,2026-10-02,https://www.sec.gov/Archives/edgar/data/831259/000083125926000043/fcx_261002.htm,company_filing,A,no,2026-12-09,,
S4218,Freeport Indonesia aims for Manyar restart,Mining Weekly/Reuters,,2026-08-07,https∶//www·miningweekly.com/article/freeport-indonesia-aims-for-manyar-smelter-restart-next-month-ceo-says-2026-08-07,trade_press,C,no,2026-12-09,,
S4219,Freeport smelter to resume operations Q3 2026,Indonesia Miner,,2026,https∶//indonesiaminer.com/news/detail/freeport-smelter-to-resume-operations-in-third-quarter-of-2026-reach-full-capacity-in-2027,trade_press,C,no,2026-12-09,,Manyar treating PT Smelting slime
S4220,Copper prices have hit record highs but smelters face pressures,IEA,,2026,https∶//www·iea.org/commentaries/copper-prices-have-hit-record-highs-but-smelters-face-mounting-strategic-pressures,agency_report,B,no,2026-12-09,,
S4221,China's concentrate-fed smelting capacity nears ceiling,Kitco/Reuters,,2026-11-17,https://www.kitco.com/news/off-the-wire/2026-11-17/chinas-concentrate-fed-copper-smelting-capacity-nears-ceiling-2026,trade_press,C,no,2026-12-09,,
S4223,Global Critical Minerals Outlook 2026 - Executive summary,IEA,,2026,https://www.iea.org/reports/global-critical-minerals-outlook-2026/executive-summary,agency_report,B,no,2026-12-09,,complements S2524
S4224,DOE announces $162 million for critical materials recovery from industrial sources,US DOE,,2026-08-18,https∶//www·energy.gov/cmei/articles/does-office-critical-minerals-and-energy-innovation-announces-162-million-accelerate,gov_stats,A,no,2026-12-09,,no Te project
S4225,DOE releases Critical Minerals and Materials Accelerator NOFO,Holland & Knight,,2026-04,https://www.hklaw.com/en/insights/publications/2026/04/energy-department-releases-critical-minerals-and-materials-accelerator,other,C,no,2026-12-09,,Topic 1A includes copper anode slimes
S4226,First stage of new Copper Processing Plant launched in Almalyk,President of Uzbekistan,,2026-03-16,https://president.uz/en/lists/view/9012,other,B,no,2026-12-09,,
S4227,Metso books third part of orders for Almalyk smelter,International Mining,,2025-12-31,https://im-mining.com/2025/12/31/metso-books-third-part-of-orders-for-almalyks-copper-smelter-project/,trade_press,C,no,2026-12-09,,300 kt/y cathode
S4228,Uzbekistan targets 500 kt copper by 2030,SMM,,2026,https∶//news.metal.com/newscontent/UIZGLJEKAK2EAASEZGYZDJDWECZ6GLUT2T6JPEA-uzbekistan-targets-500000-tonnes-of-copper-output-by-2030-as-almalyk-expands,trade_press,C,no,2026-12-09,,cathode 148.5 kt
S4230,Tellurium Metal / Tellurium Dioxide product pages,Aurubis,,,https://www.aurubis.com/en/products/other-metals/tellurium-metal,company_presentation,C,no,2026-12-09,,undated
S4233,Bugs tease tellurium out of mine tailings,Ames Lab CMI,Fujita (INL),,https://www.ameslab.gov/cmi/research-highlights/bugs-tease-tellurium-out-of-mine-tailings-first-results,agency_report,B,no,2026-12-09,,lab scale
S4234,Fulcrum Metals tailings extraction results,The Armchair Trader,,2026,https://www.thearmchairtrader.com/uk-shares/fulcrum-metals-reports-big-improvement-in-tailings-extraction-tech/,trade_press,D,no,2026-12-09,,non-compliant figures
S4236,铜电解阳极泥浸出液的处理 (Onahama),有色金属 (rhhz),,1990,https://html.rhhz.net/YSJSYKXGC/html/199002019.htm,peer_reviewed,D,no,2026-12-09,,>5 years old
S4237,China Daye 2025 annual results,Tencent News/智通,,2026-03-31,https://news.qq.com/rain/a/20260331A07ZOM00,trade_press,C,no,2026-12-09,,reprint of HKEX filing
S4239,China Daye 2023 results,Sina Finance,,2024-03-28,https://finance.sina.com.cn/stock/hkstock/ggscyd/2024-03-28/doc-inapwqvm4348389.shtml,trade_press,C,no,2026-12-09,,also 2024-09-14 article: 7000+ t slime
S4240,China Daye F10 business outlook,10jqka,,,http://basic.10jqka.com.cn/HK0661/business.html,other,D,no,2026-12-09,,45 t goal; undated
S4242,Jinguan anode slime expansion EIA first notice,Tongling ETDZ government,,c.2025,https://jjjskfq.tl.gov.cn/tlsjjjskfq/c00029/pc/content/content_1926072148369924096.html,regulation,B,no,2026-12-09,,snippet only
S4244,Hengbang rare/precious metals upgrade EIA,Yantai government,,2022-04,https://www.yantai.gov.cn/attach/0/6ee0233952ee414cac01fe89de3d9b2c.pdf,regulation,B,no,2026-12-09,,internal conflict
S4245,Zijin HKEX announcement (slime project),HKEX,Zijin Mining,2016-11-28,https://www1.hkexnews.hk/listedco/listconews/sehk/2016/1128/ltn20161128056_c.pdf,company_filing,D,no,2026-12-09,,>5 years old
S4246,Jinchuan precious metals branch,cnmn.com.cn,,c.2023,https://www.cnmn.com.cn/ShowNews1.aspx?id=447938,trade_press,C,no,2026-12-09,,
S4247,Hunan Vital non-ferrous waste EIA,Hunan EEB,,2023-07,https://sthjt.hunan.gov.cn/xxgk/xzgs/jsxm/hpgs/spjdgk_2/202307/29395748/files/7b7707d311bb41848ea11d96c21d47cf.pdf,regulation,B,no,2026-12-09,,
S4249,China copper outlook Jan 2026 (new smelting capacity table),Minmetals Futures,,2026-01-06,https://www.wkjyqh.com/plat_files/upload/png_upload/20260106/202601061767686844732.pdf,other,C,no,2026-12-09,,
S4250,How CSPT smelter cuts could reshape China's copper demand,CRU (free article),Brian Peng,2025,https∶//www·crugroup.com/en/communities/thought-leadership/2025/how-cspt-smelter-cuts-could-reshape-chinas-copper-demand-in-2026/,trade_press,C,no,2026-12-09,,paywalled publisher free snippet
S4251,Copper smelting industry 2026 crisis,coppermachinery.com,,2026,https∶//www·coppermachinery.com/news/copper-smelting-industry-in-crisis-tc-rcs-plunge-to-record-negative-237-8-t-as-mine-supply-tightens-and-smelters-face-forced-production-cuts.html,other,D,no,2026-12-09,,
```

```csv
gap_id,wp,description,impact,workaround,status
G004,WP4a;WP4b,Te content of slimes and recovery by plant,high,Process-route recoveries (Kaldo ~60; wet 70-75; ~30 production data) and implied capture at Daye/Jinguan/Southwest (S4203;S4205;S4237;S4242),partly_closed
G005,WP4a;WP6,Cross-border slime/Cu2Te flows,medium,PT Smelting slimes now to Manyar PMR (S4219); Kennecott Cu2Te to 5N Plus confirmed (S4214); no tonnages,partly_closed
G401,WP4a;WP4b,Chinese plant output beyond Jiangxi,high,~230 t identified (Daye 34; Southwest 50; Jinlong ~88; Jinguan ~17-22; Hengbang ~40); ~420 t still unattributed,partly_closed
G402,WP4a,Japan Te split,medium,No new data,open
G403,WP4a,CCR Te conflict,medium,1993 patent shows historic Te circuit (S4208); current status unresolved,open
G404,WP4a,Aurubis/Umicore Te tonnage,medium,Aurubis confirms Te metal and TeO2 production (S4230); tonnage still undisclosed,partly_closed
G405,WP4a,Russia plant split,low,No new data,open
G406,WP4a,LS MnM capacity vs output,medium,No new data; Korea kept outside baseline,open
G407,WP4a,PASAR Te product,low,No new data,open
G408,WP4a;WP4b,PTFI PMR Te circuit,high,Restart confirmed (S4217); still no Te disclosure; modelled as possible,open
G409,WP4a;WP4b,Global slime volume,medium,Cross-checked top-down vs bottom-up (1700-2700 t Te),partly_closed
G421,WP4b,Te assay of Grasberg/PTFI slimes,high,Porphyry 1-4% range,open
G422,WP4b,Adani Kutch Te circuit status,medium,Design-only figure (S0076),open
G423,WP4b,Hengbang Te ingot 39.6 vs 275.86 t/a,medium,Read full EIA,open
G424,WP4b,Daye 2026 Te 36.2 vs 45 t,low,Use range,open
G425,WP4b,Electrolytic copper forecast to 2035 by country,high,ICSG to 2027 + IEA 2035 gap as proxy,open
G426,WP4b,Candidates not checked (NICICO; Eti Bakır; Paranapanema; Mexicana de Cobre; KAZ; Ma'aden; Baiyin; Chifeng),medium,Excluded from list until evidence,open
G427,WP4b,China refined 2025 conflict (NBS 13.64 vs ICBCS 14.7 vs USGS ~14.0 Mt),low,USGS used; growth indices only,open
G428,WP4b,No ERC price-based curve,medium,Layer 3 is a qualitative screen; no price assumed,open
```

---

## Reference marks [n] used above

Added when saving, so each [n] mark in the memo resolves to a link. The memo text above is unchanged from the research output.

[1] http://basic.10jqka.com.cn/HK0661/business.html
[2] https://jjjskfq.tl.gov.cn/tlsjjjskfq/c00029/pc/content/content_1926072148369924096.html
[3] https://www.usgs.gov/publications/global-tellurium-supply-potential-electrolytic-copper-refining
[4] https://scholarsmine.mst.edu/cgi/viewcontent.cgi?article=3928&context=matsci_eng_facwork
[5] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5271909
[6] https://m.sgyuntianjs.com/a/538.html
[7] https://news.metal.com/newscontent/103376223-shared-by-the-director-of-the-rare-and-precious-metals-plant-of-yunnan-copper-southwest-copper-industry-current-status-and-development-of-selenium-and-tellurium-recovery-technology-minor-metals-conference
[8] https://finance.sina.com.cn/money/future/wemedia/2024-09-14/doc-incpcqhk1490676.shtml
[9] https://stock.finance.sina.com.cn/hkstock/info/00661.html
[10] https://www.sciengine.com/parse/pdf/1005-7854/2AE498F9947C4E46A86E4E46812F43BA.pdf
[11] https://html.rhhz.net/YSJSYKXGC/html/199002019.htm
[12] https://www.sciencedirect.com/science/article/abs/pii/S095965262031684X
[13] https://www.researchgate.net/publication/361106799_Global_tellurium_supply_potential_from_electrolytic_copper_refining
[14] https://www.mdpi.com/2071-1050/18/12/6273
[15] https://www.hklaw.com/en/insights/publications/2026/04/energy-department-releases-critical-minerals-and-materials-accelerator
[16] https://www.energy.gov/cmei/articles/does-office-critical-minerals-and-energy-innovation-announces-162-million-accelerate
[17] https://www.ameslab.gov/cmi/research-highlights/bugs-tease-tellurium-out-of-mine-tailings-first-results
[18] https://www.thearmchairtrader.com/uk-shares/fulcrum-metals-reports-big-improvement-in-tailings-extraction-tech/
[19] https://discoveryalert.com/mine-tailings-cyanide-free-recovery-pilot-plant-2026/
[20] https://im-mining.com/2025/12/31/metso-books-third-part-of-orders-for-almalyks-copper-smelter-project/
[21] https://www.mining.com/global-copper-surplus-to-more-than-triple-by-2027-icsg/
[22] https://stock.10jqka.com.cn/hks//20260331/c675674772.shtml
[23] https://www.bloomberg.com/news/articles/2026-04-29/adani-s-giant-copper-plant-hit-by-technical-woes-in-first-year
[24] https://www.whalesbook.com/news/English/industrial-goodsservices/Adani-Enterprises-Kutch-Copper-Targets-85percent-Output-by-March/6aed78b94fc30694db60b0ab
[25] https://sthjt.hunan.gov.cn/xxgk/xzgs/jsxm/hpgs/spjdgk_2/202307/29395748/files/7b7707d311bb41848ea11d96c21d47cf.pdf
[26] https://www.yantai.gov.cn/attach/0/6ee0233952ee414cac01fe89de3d9b2c.pdf
