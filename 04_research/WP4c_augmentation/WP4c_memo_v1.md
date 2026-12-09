# WP4c – Refinery augmentation for tellurium: recovery routes, costs and four illustrative refinery cases

> **Revision note (2026-12-09, set-up chat review).** Fixes after saving: duplicate source IDs replaced by existing ones (S4403→S4616, S4419→S4244, S4427→S2504, S4433→S4614, S4436→S3053); S4428 and S4432 URLs corrected; Kennecott 20-F quote flagged unverified (new S4448, G456); Case 3 output split into reported 2025 output and an assumed post-expansion output (45 t is a company goal, not production); Case 2 output relabelled estimate (base is our midpoint of a capacity conflict); Case 4 feed marked as design capacity; earlier gaps now keep their original wp, description and impact (WP4c appended; only workaround/status updated); G452 dropped. Annex tables below are regenerated from the CSVs. No case economics changed.

**TL;DR**
- Bolting a Te circuit onto an existing slime plant is mature and cheap: public, dated evidence puts the front end at low single-digit US$ millions (Kennecott US$2.9m for "approximately 20 tonnes of tellurium per year" in Cu2Te, per the Rio Tinto media release of 8 Mar 2021 filed on Form 6-K; Jinlong CNY 20.9m for ~81.5 t/y refined Te; Chifeng CNY 1.78m for 16.8 t/y crude TeO2), but industrial full-route yields are 30–75%, far below the 85–95% step recoveries reported in tests.
- Our case break-even prices (4N-equivalent, estimate, grade D) are ~US$37/kg for an incremental expansion at Daye (R0016), ~US$70/kg for a Kennecott-type Cu2Te-only circuit (R0001), ~US$80/kg for a new circuit at PTFI Manyar PMR (R0045) and ~US$120/kg for a Te circuit at a low-grade toll processor (PRM, R0208); at 2026 proxy prices of ~US$105–115/kg 4N, Cases 1–3 clear break-even and Case 4 is marginal.
- The best model is two-tier: every refinery with more than ~5–10 t/y contained Te should make Cu2Te or crude TeO2 on site, and centralised third-party refining/HPT (the Kennecott → 5N Plus → First Solar chain) beats individual investment when single-site output is below ~30–50 t/y, intermediates can legally cross borders, and the hub is already qualified with CdTe makers; centralised processing of whole slimes is the weakest option for Te, as PRM (designed for 20 t/y Te, no Te product evidenced) shows.

## Research cut-off date

Research cut-off: **2026-12-09** (searches run 2026-12-09). Evidence base: 18 web searches, fetches of primary documents (Chinese EIA notices, MDPI papers, NIOSH, SEC filings, Codelco releases) and one subagent search on Te-circuit capex. Several Chinese government PDFs and the 2023 PRM SEIA update could only be read via search snippets; these are flagged in source notes. All case prices are assumptions; all case capex/opex are our estimates (grade D) built from dated public benchmarks. Common case boundary (model contract): input = anode slime (or purchased intermediate) at plant gate; output = first saleable Te product; Te in tonnes contained; capex = new Te circuit only, battery limits, excluding the existing slime plant, US$ million 2026 money; CNY converted at 7.1 CNY/US$ (assumption); capital charge = capital recovery factor 0.163 (10% real, 10 years, assumption).

## Process routes and maturity

**Bottom line:** every unit step needed to go from slime to 4N Te, and from 4N to 6N–7N, is commercial somewhere; the industry problem is not technology but Te deportment (Te scattered between leach liquors, Kaldo/doré slags and residues) and low incentive to chase it.

| Step | Practice | Maturity | Step recovery (test or plant) | Reagents, energy, water, residues | Sources |
|---|---|---|---|---|---|
| Characterisation | Full assay (Te, Se, Cu, Ag, Au, Pb, Bi, As, Sb), mineralogy of tellurides/selenides; porphyry slimes 1–4% Te, Chinese slimes mostly ~1% | Commercial | n/a | Slime Te assay is the first acceptance gate in every case | S3001, S0017, S4204 |
| Decopperisation – oxidative pressure acid leach (autoclave) | H2SO4 + O2, ~10 bar, 100–200 °C; Cu and Te dissolve, Se stays in residue[1] | Commercial (Kennecott, El Paso, CCR, many Chinese plants) | Cu >95%, Te 70–80% dissolution (Wang 2011 as cited)[2] | Acid, oxygen, steam; Te liquor cannot return to Cu electrolysis[3][2] | S4404, S4412, S4002, S4039 |
| Decopperisation – atmospheric acid leach | Dilute H2SO4, ambient–90 °C | Commercial | Cu ~92%, Te only ~9.5% dissolution (patent example)[4] | Most Te stays in slime and follows to smelting slag | S4616 |
| Sulfation roasting + leach | Roast with H2SO4, Se volatilised | Commercial (Asia) | Production data: 10–30% of Te lost in pretreatment; slime→Te slag ~30% | SO2/SeO2 off-gas to Se recovery | S4205 |
| Kaldo/TBRC or doré smelting with soda slag | Batch top-blown rotary converter (0.2–20 m3), Te to soda slag, Se to fume[5] | Commercial (Metso Kaldo; Yunnan Copper Southwest)[6] | Kaldo route Te recovery ~60% | Fluxes, coke, oxygen; TBRC needs prior hydromet Cu/Te removal | S4410, S4203, S4002 |
| BBOC | Bottom-blown oxygen cupel for doré | Commercial | "Improved tellurium capture by the slag", 80% lower flux | Less Se emission | S4002 |
| Cu2Te cementation | Cu powder/shot or Cu plates added to Te-bearing leach liquor[7][3] | Commercial (Kennecott, Mitsubishi Onahama, Chinese plants) | Patent example Cu:Te ≈5:1;[4] plant slags 19.6–50% Te | Cu2Te slag can carry Ag (30.06% Ag, 19.56% Te in one Chinese slag) | S4039, S4616, S4425, S4207 |
| Alkaline oxidative leach of Cu2Te | NaOH + O2 (pressure) or H2O2; Te to Na2TeO3, Cu to oxide residue[8][2] | Commercial (China); optimised conditions lab/pilot | >95% Te dissolution (5 mol/L NaOH, 150 °C, 0.7 MPa, 2 h); NaOH leach of decopperised slime 87.8%[4][2] | NaOH; Cu/Ag residue returned to smelter or Kaldo | S4404, S4616, S4425 |
| TeO2 precipitation | Neutralise Na2TeO3 liquor with H2SO4 (pH ~4.5)[9] | Commercial | Overall Cu2Te→TeO2 ~90% (lab);[8] TeO2 is 79.9% Te | Na2SO4 effluent; Chifeng: zero liquid discharge via sulfidation + gypsum neutralisation + softening | S4405, S4416 |
| Roast + NaOH leach of high-Te slime | 450 °C roast then 1 M NaOH[10] | Lab | ~90% Te recovery on slime with 24.7% Te[10] | Only relevant to Te-rich residues | S4401 |
| Caustic electrowinning to 3N–4N | Na2TeO3 electrolyte, stainless cathodes, ~150–200 A/m2 | Commercial | Purity >99.9% (lab), 99.94% (patent); current efficiency >87%[4][11][12] | Power; spent electrolyte recycled | S4402, S4616, S4401 |
| Chemical reduction of TeO2 (SO2/catalytic) + casting | Reduce, wash, cast | Commercial (China)/pilot | Direct yield 97.5% (source: 27–37 points above electrolysis); 95.2% in a patent; meets Te9999[13] | SO2, HCl; Se removal step needed | S4424, S4423 |
| Vacuum distillation | 460–500 °C under high vacuum | Commercial (HPT producers) | Raises 99.97% to 99.999%; triple distillation gives 5N[14][15][16] | Power; Se and volatile impurities hardest | S4407, S4408 |
| Zone refining (H2 atmosphere) | Multi-pass horizontal zone melting | Commercial (HPT producers) | 4N→6N–7N; 3 passes at 1.0 mm/min and 1 L/min H2 reached 7N; "low metal yield and long processing time"[17][18][19] | H2, power; ends recycled | S4407, S4409 |
| Emerging (ultrasound-persulfate leach, molten-salt electrolysis, vacuum carbothermal) | — | Lab | Not comparable to plant data | — | S4406 |

**Step recovery vs route yield.** The test numbers above multiply to a theoretical hydromet route yield of ~55–75% (e.g., 0.75 × 0.90 × 0.95 ≈ 0.64), and best practice is 80–90% (S0017, S0050). Reported plant outcomes are lower: Yunnan Copper Southwest reports Kaldo ~60%, semi-wet >70%, full-wet ~75% and a combined ~40% (S4203); production data show ~30% slime→Te slag (S4205); Daye's 2025 output implies 24–49% capture (estimate). The 2026 Paschalidou/Moats LCA tests 15%, 45% and 75% recovery scenarios and finds burdens fall markedly with higher grade and recovery (S4204). We therefore use 40–75% as the full-route range for new circuits, never the step figures.

**Energy, water, residues.** No public source reviewed gives plant energy or water per kg Te (gap G454). Qualitatively: autoclave steam/oxygen and electrowinning/vacuum-furnace power dominate; Na2SO4/acidic effluents go to existing refinery WWTPs; residues (Cu oxide, Ag-bearing leach residue) recycle to smelter or Kaldo. A 2026 LCA (Hanna & Anctil) finds hydro-pyrometallurgical Te production in North America has the lowest impact, and that prior literature underestimated CdTe module freshwater toxicity by 35% and abiotic depletion by 50% (S4443).[20][21]

## Integration and permitting

**Bottom line:** a Te circuit integrates best as a side-stream on the decopperisation liquor and Cu2Te, using existing buildings, scrubbers and WWTP; it does not reduce Au/Ag/Se/Cu recovery if Ag-bearing residues are recycled, and it usually improves precious-metal smelting by removing a nuisance element.

- **Au/Ag:** TBRC/Kaldo practice requires prior hydromet removal of Cu and Te (S4002); removing Te upstream therefore helps doré quality.[22] Risk: Cu2Te slags can carry high Ag (30% Ag in one Chinese slag, S4425); alkali-leach residues must go back to the Kaldo/doré circuit, as the Chinese patent and the Chifeng EIA specify (S4425, S4416).[23][24]
- **Se:** autoclave conditions can be set to dissolve Cu and Te while leaving Se in the residue (S4412); Se recovery is unaffected if pressure/acid are controlled.[1]
- **Cu:** Te-bearing liquor cannot return to copper electrolysis because Te contaminates cathode (S4039); Te removal by cementation is already a copper-quality step, so the "Te circuit" is often an upgrade of an existing purge.[3][2]
- **Space and utilities:** Jinlong's ~81.5 t/y refined-Te project (approved 28 May 2025, R0102) reuses idle crushing and precious-metal buildings and adds no Cu/Au/Ag capacity (S4417);[25][26] Chifeng Yunnan Copper's Cu2Te→crude TeO2 line sits inside the existing slime leaching workshop and relies on existing utilities and environmental works (S4416).[23]
- **Emissions and waste:** Chifeng's EIA identifies H2S and sulfuric-acid mist as the air pollutants, routed to an existing acid-mist scrubber (24 m stack); process water goes to the site WWTP and is fully recycled; alkali-leach residue returns to the smelter (S4416).[23] Jinlong must meet GB 25467-2010 effluent limits and use acid-mist scrubbing with ≥15 m stacks (S4417).[26][25]
- **Worker exposure:** Te and compounds (as Te) OSHA PEL 0.1 mg/m3 (8 h TWA), NIOSH REL 0.1 mg/m3 (10 h), ACGIH TLV 0.1 mg/m3, IDLH 25 mg/m3; target organs skin, CNS, blood; fine Te powder is a flammable solid (S4413, S4414, S4415).[27][28][29] H2Te and TeF6 have separate limits.[30][29] Dust control in powder handling, casting and zone-refining is the design driver.
- **Permitting by jurisdiction (evidence-based):** China – EIA "report form" (报告表) for retrofits within existing plants, approved by city bureaus (Jinlong: Dec 2024 project code, approval May 2025; Chifeng: public notice Feb 2026), i.e., ~6–9 months (S4417, S4416).[23][31][25] Chile – DIA via SEA (PRM DIA filed April 2013, RCA Nov 2013; update DIA Dec 2023) (S4429).[32][33][34] USA – Kennecott built its circuit within the existing refinery; announcement (8 Mar 2021) to production took ~14 months, with Rio Tinto's 6-K media release of 11 May 2022 stating "Rio Tinto has started producing tellurium at its Kennecott copper operation" (S0068, S0067). Indonesia – AMDAL amendment likely needed for a new PMR circuit (assumption; not verified, G445).

## Product specs and qualification

| Product | Specification | Source |
|---|---|---|
| Cu2Te (intermediate) | Te 50.1% stoichiometric; plant slags 19.6–50% Te with Cu, Ag, Se | S4425, S4207 |
| Crude/technical TeO2 | Aurubis: Te >79.55%, TeO2 >99.5% | S4230, S4610, S4611 |
| Te ingot China YS/T 222-2010 | Grades Te9999, Te999, Te99; reconfirmed valid in 2021 review[35][36] | S4421 |
| Te-1 (1996 edition, predecessor of Te9999) | Te ≥99.99%; max Cu 0.001%, Pb 0.002%, Se 0.002%, Na 0.003%, As 0.0005%, total impurities 0.01%[37] | S4422 |
| Aurubis Te metal | 99.995% | S4230 |
| Commercial grade from slime | 99.7–99.99% with Cu, Si, Se, Pb, Fe, As, Bi impurities[18] | S4407 |
| HPT 5N/6N/7N (supplier specs) | 5N: listed impurities <10 ppm total; 6N <1 ppm; 7N <0.1 ppm[38][39] | S4447 |
| II-VI semiconductors | Minimum 6N starting material, moving to 7N[18] | S4407 |

**Qualification.** First Solar buys CdTe compound (not raw Te) from a limited number of qualified suppliers; its FY2007 10-K states supplier qualification "can take up to 12 months" (S4426, >5 years old, grade D as current),[40] and recent 10-Ks describe "rigorous qualification procedures" and flag Chinese export-licence risk (S2504).[41][42] A new primary Te source therefore normally qualifies *through* an already-qualified compound maker (5N Plus), not directly. Our estimate for a new refinery's metal to be accepted into CdTe supply: 6–18 months after first consistent product (estimate, D), including compound-maker incoming-material qualification and First Solar change control. Kennecott shortened this by selling Cu2Te to a qualified refiner under a pre-existing First Solar contract (S0067, S0087).[43][44] The 5N vs 4N premium is modest (SMM China ex-works 8 Oct 2026: 4N US$105.06/kg, 5N US$118.75/kg, +13%; 7N US$394.72/kg) (S0030), so on-site 5N only pays if added cost is below ~US$14/kg and a qualified buyer exists.

## Capability providers

- **Slime-plant technology and equipment:** Metso (Kaldo TBRC "commonly used for treating copper anode slimes", batch 0.2–20 m3, pilot TBRC for customer tests; Oct 2024 Hindalco PMR order covering Kaldo, off-gas, silver refining and basic engineering) (S4410, S4411).[5][6][45]
- **EPC for precious-metal refineries:** Chiyoda (co-developer of PTFI Gresik PMR) (S4441).[46]
- **Process R&D/licensing:** CSIR-IMMT (India; US 9630844 hydromet Te route, linked to Hindalco Dahej) (S4616, S4614);[4][47] Central South University (vacuum distillation to 4N/5N for Southwest Copper, 2024) (S4438);[48] Missouri S&T Moats group (LCA, slime characterisation) (S4204); Mitsubishi Materials patents (S4039); Chinese academic flowsheets (S4404, S4405).[49][50]
- **Specialist Te refiners/HPT (buyers of intermediates):** 5N Plus (C2004), Vital Materials (C2503), Shandong Humon (C2014; 39.6 t/y Te ingot in its 2022 EIA baseline, S4244), Baiyin Nonferrous (50 t/y 4N Te line, trial production May 2024, ~40 t made by early 2025, S3053), Shimian Kuoshan (100 t/y phase-1 refinery approved 2018, S4434), Yongxing Hesheng (80 t/y + 10 t/y high-purity planned 2025, S4435), Jinrun Tellurium (S4445), Umicore (R0035), Aurubis (R0032).[51][52][53][54][55]
- **Not evidenced in this search:** Hatch, Fluor, Worley, AtkinsRéalis, Wood, Ausenco, BGRIMM, ENFI/China Nerin, Mintek, SGS/ALS, Kemetco, Retorte, PPM Pure Metals and zone-refining equipment makers (G449). No public Te-circuit reference was found; do not score them as Te providers yet.

## Case studies (1–4)

Selection: Case 1 – **R0045** PTFI Manyar PMR (largest new slime source with no Te circuit, slime export banned); Case 2 – **R0001** Kennecott (only intermediate circuit with dated capex and start-up); Case 3 – **R0016** Daye (public annual Te output series and expansion target); Case 4 – **R0208** PRM Mejillones (only register toll slime processor with public capex and a Te design figure). Alternatives considered: R0037 Atlantic Copper (no tonnage), R0015 Southwest Copper (no output series), R0004 5N Plus (buys Cu2Te, not slime; the hub variant discussed below).

| Parameter (common boundary) | Case 1 – R0045 | Case 2 – R0001 | Case 3 – R0016 | Case 4 – R0208 |
|---|---|---|---|---|
| Feed slime t/y | 4,000–4,200 (est.) | not public | 7,000+ (reported) | 3,500–4,000 (design) |
| Contained Te in feed t/y | 40–170, base ~80 | not public | 70–140, base ~105 | 18–60, base ~28 |
| Route yield % | 40–74, base 60 | not public | now 24–49; target 50–65 | 50–75, base 65 |
| Saleable Te t/y | 16–130, base 50 | 10–20 (capacity conflict) | 34.27 (2025); 45 company goal (aspiration) as case input | 10–40, base 18 (design 20) |
| First saleable product | 4N Te | Cu2Te (~50% Te) | 4N Te | crude TeO2 |
| Capex US$m (2026) | 5–25, base 12 | 2.9 sunk (2021$) | 0.5–4, base 1.5 (increment) | 3–15, base 7 |
| Opex US$/kg Te | 20–60, base 35 | 10–30, base 20 | 10–25, base 15 | 25–60, base 40 |
| Break-even US$/kg (4N-eq.) | 55–125, base 80 | 40–130, base 70 | 20–60, base 37 | 70–200, base 120 |
| Timeline months | 30–48 | 14 (actual) | 12–24 | 24–36 |

**Case 1 – R0045 (large refinery, Te-bearing slimes, no recovery).** Feed: PMR capacity 6,000 t/y slime; Freeport's Indonesia operations page states "Anode slimes processed through the PMR totaled 1,900 metric tons in 2025", the PMR having "operated on a limited basis... primarily processing anode slimes from PT Smelting"; 4,000–4,200 t/y expected at full rates; slime Te not public, porphyry 1–4% gives 40–170 t contained (WP4b, D). PMR design outputs list Au, Ag, Se, Bi and Pb but not Te (S4620, S4621). Since PT-FI's slime export approvals ran only to Dec 2024 (S4439) and, per Permitindo, "The Indonesian government has officially banned the export of copper concentrate and anode sludge, effective January 1, 2025" (S4440), Te must be recovered in-country or lost to PMR slags/residues. Configuration (assumption): Te side-stream on the decopperisation liquor → Cu2Te cementation → NaOH/O2 leach → TeO2 → SO2 reduction or electrowinning → 4N cast. Step recoveries 70–80% / 85–95% / 90–97.5% multiply to 54–74%; we use 40–74% (base 60) to cover ramp-up and Te left in Kaldo slag. Capex basis: Kennecott US$2.9m for ~20 t/y Cu2Te scaled by the 0.6 rule to ~60 t/y design ≈ US$5.6m for the intermediate step alone, plus 1–3× for TeO2/4N refining, cross-checked against Jinlong (≈US$36k per t/y, Chinese retrofit) × 2–4 location factor.[26][44] Opex basis: 20 FTE, maintenance 4% of capex, reagents/power and analytics ≈ US$1.7m/y over 50 t. Feed terms: own slime, no feed payment. Credits: no Se/PM gain assumed; Ag in Cu2Te must be recycled. Revenue at the US$115/kg assumption ≈ US$5.2m/y (90% realisation for a new, unqualified origin). Acceptance gates: slime Te assay ≥1% (G421); 6–12 months metallurgical test work on PMR liquors; AMDAL amendment; offtake with a qualified refiner; Indonesian ruling on exporting Cu2Te/TeO2 if not refined locally (G455). Key risks: PMR still ramping after the Aug 2026 restart (S4217), unknown Te deportment in the PMR flowsheet, export policy.

**Case 2 – R0001 (refinery making an intermediate only).** Rio Tinto invested US$2.9m in a circuit with "a capacity to produce approximately 20 tonnes of tellurium per year" (Rio Tinto media release, 8 Mar 2021, Form 6-K), announced for Q4 2021 start, producing from May 2022; Argus reports construction took under a year (S0068, S0067, S4428). USGS (MYB 2021) and, per the research, Rio Tinto's own FY2021 Form 20-F ("approximately ten tonnes of tellurium annually"; quote not verified in review, S4448, G456) give 10 t/y (G032), so the conflict may sit inside Rio Tinto's own filings; WP1 prefers 20 t/y capacity and output is 10–20 t/y Te in Cu2Te; Cu2Te goes to 5N Plus Montreal (R0004) and on to First Solar (S0067). Feed slime tonnage and Te assay are not public (G446). Cash break-even ≈ opex/payable = US$20/0.75 ≈ US$27/kg; full-cost break-even ≈ US$70/kg (40–130, driven mostly by whether real output is 10 or 20 t). Upgrade option: adding on-site TeO2 or 4N (US$3–10m, estimate) gains only the payable uplift (~10 points × US$115 ≈ US$11.5/kg × 15 t ≈ US$0.17m/y), a payback of decades — **stay intermediate**. Gates: Cu2Te assay consistency, buyer's incoming qualification. Risks: single buyer, the late-June 2026 furnace breach (~70-day rebuild, S4215), undisclosed payables (G442).

**Case 3 – R0016 (existing circuit that could expand).** Daye produced 34.27 t Te in 2025 (30.37 t 2022, 21.51 t 2023) from 7,000+ t slime; 2026 target 36.2 t vs 45 t goal (S4237, S4239, S4240); a liquid-Te recovery project hit its lab target in Aug 2024 with industrial scale-up planned (S4437).[56][57] At 1–2% slime Te, capture is 24–49%; lifting it to 50–65% (full-wet benchmark ~75%, S4203) adds ~11–35 t/y. Incremental capex basis: Chinese retrofit costs of ≈US$15–36k per t/y (Chifeng, Jinlong) up to ≈US$78k per t/y greenfield (Shimian).[23][26][53] Opex US$10–25/kg; price input China ex-works 4N US$105/kg (S0030). Break-even ≈ US$37/kg on the increment (20–60). Gates: slime Te assay (G447), pilot proof of liquid-Te recovery, city EIA approval (~6–9 months). Key risks: China export controls confine sales to the domestic market (S2513), domestic price swings, and capture limited by upstream slime chemistry.

**Case 4 – R0208 (standalone processor buying slimes).** PRM (LS MnM 66%/Codelco 34%) was approved under a DIA at US$80m for 4,000 t/y of intermediates and "20 toneladas de telurio" (Codelco, Apr 2013), re-scoped to US$96m and 3,500 t/y at the JV (Jul 2014), and El Mercurio Economía y Negocios (9 Dec 2017) reported "PRM requirió de una inversión cercana a los US$ 100 millones, comenzando a funcionar a mediados del año pasado" (S4429, S4430, S4432). It treats Codelco and third-party intermediates.[58][59] PRM's own 2023 due-diligence report lists copper sulphate, selenium shot, doré, silver and gold bars as products and mentions Te only as a slime constituent (S4431) – no Te product is evidenced (G494).[60] Design 20 t from 3,500–4,000 t implies ~0.8% slime Te at 65% yield (estimate). A Te circuit costing US$3–15m with opex US$40/kg gives a full cost ≈ US$103/kg and break-even ≈ US$120/kg of 4N-equivalent for TeO2 at 85% payable; if the slime owner takes 30% of Te value, ≈US$170/kg. Gates: Te assay of incoming lots, DIA amendment, toll-contract clause on Te ownership, buyer for crude TeO2. Risks: low and variable Te grade, the 2017 contractor dispute/court seizure history (S4432), Au/Ag priority in plant scheduling.[61]

**Price sensitivity (base outputs, margin US$m/y):** Case 1: −2.4 at US$30, −0.1 at US$80, +1.5 at US$115, +7.6 at US$250; Case 2: −0.4 / +0.1 / +0.5 / +2.0; Case 3 increment: −0.1 / +0.5 / +0.9 / +2.3; Case 4: −1.4 / −0.6 / −0.1 / +2.0 (full table in supporting_price_sensitivity.csv). Rough ERC reading for G428: new non-Chinese Te circuits need sustained 4N prices of roughly US$80–120/kg; Chinese incremental capacity works at roughly US$40/kg — which is why Chinese capacity responded first to 2025–26 prices.

## Centralised vs individual processing

**Position:** centralise the *refining and high-purity* steps, not the *slime* step.

- **Scale:** dated Chinese costs show per-tonne capex falling with size and with reuse of existing plant: Chifeng ≈US$15k per t/y (crude TeO2, 17 t/y), Jinlong ≈US$36k per t/y (refined, 81.5 t/y, idle buildings), Yongxing ≈US$63k per t/y (90 t/y, recycler), Shimian ≈US$78k per t/y (100 t/y, new site, 2018) (S4416, S4417, S4435, S4434).[23][25][26][52][53] New standalone Chinese refiners are sized at 80–100 t/y, which we read as the practical minimum efficient scale for a 4N refinery (inference). Only a few refineries (e.g., R0045 at high grade, R0015, R0016) reach that alone.
- **Qualification:** CdTe qualification (up to ~12 months per supplier, S4426) and 5N/6N know-how favour a few hubs. The working example is Kennecott Cu2Te → 5N Plus → First Solar, scaled via 5N Plus contracts: +50% volume in 2024 (S0087), and, per the 5N Plus press release of 5 Aug 2025, an increase in "production and delivery of CdTe by 33% for the 2025-2026 period compared to initial levels, and by an additional 25%" for 2027–28, which CEO Gervais Jacques said would be met "with minimal additional investment" (S2517).
- **Against centralised slime processing:** slimes carry Au/Ag value that dominates toll terms, Te is usually unpaid (no public payable evidence, G442), and centralised slime plants schedule for precious metals; PRM is the clearest case of a designed Te circuit with no evidenced Te product.[62][63][32][60] Trade rules increasingly block slime movement: Indonesia's ban on exports of "copper concentrate and anode sludge, effective January 1, 2025" (Permitindo, S4440), China's Feb 2025 export controls on Te products (S2513), and Basel/national waste rules (not verified here, G443).
- **Conditions favouring the centralised (hub) model:** (1) single-site contained Te below ~30–50 t/y; (2) the material shipped is a concentrated intermediate (Cu2Te 20–50% Te or crude TeO2), not slime; (3) the export and import of that intermediate is legal and licensable; (4) the hub is already qualified with CdTe/thermoelectric customers; (5) contracts pay for Te (payable or toll with Te credit to the refinery). Individual investment wins when contained Te exceeds ~50 t/y, intermediates cannot leave the country (Indonesia, China), or the refinery can sell directly into a domestic market.

## Open questions and gaps

- No public opex for any Te circuit (G441); all opex values are bottom-up estimates.
- No public Te payables/penalties in slime or Cu2Te contracts (G442); Kennecott–5N Plus and 5N Plus–First Solar terms remain undisclosed (G033).
- Slime Te assays missing for R0045, R0001, R0016 (G421, G446, G447); PMR flowsheet and Te deportment unknown (G445).
- Kennecott capacity conflict 20 vs 10 t/y unresolved (G032).
- Whether PRM ever built/commissioned its Te circuit (G494); the 2023 DIA update was not readable (G448).
- Basel/transboundary classification of anode slimes and Cu2Te not verified (G443); whether Indonesia allows export of Cu2Te/TeO2 (G455).
- First Solar's current qualification duration (only a 2007 figure) (G444).
- Engineering firms' Te references (G449); energy and water per kg Te from the S4204 inventory not extracted (G454).

## Annex B – CSV deliverables

```csv
case,parameter,low,base,high,unit,value_type,basis,source_ids
Case 1 – R0045,feed_slime_t_y,4000,4100,4200,t/y gross slime,estimate,WP4b full-rate estimate; PMR capacity 6000 t/y; 1900 t processed through PMR 2025 (Freeport Indonesia operations page),S4620;S4621;S4217
Case 1 – R0045,slime_te_pct,1,2,4,% Te in slime,assumption,porphyry range; no PTFI assay (G421),S3001;S0017
Case 1 – R0045,contained_te_feed_t_y,40,80,170,t Te contained,estimate,feed x Te% (WP4b grade D),S0017
Case 1 – R0045,step_recovery_pretreatment_pct,70,75,80,% Te dissolved in leach,reported,pressure acid leach 70-80% Te,S4404
Case 1 – R0045,step_recovery_te_separation_pct,85,90,95,% Cu2Te-to-TeO2,reported,alkaline leach >95%; overall ~90% (lab),S4404;S4405
Case 1 – R0045,step_recovery_refining_pct,90,95,97.5,% TeO2-to-4N,reported,SO2 reduction 97.5%; 95.2% patent,S4424;S4423
Case 1 – R0045,route_yield_pct,40,60,74,% slime Te to saleable Te,estimate,product of steps 54-74% cut for ramp-up and slag losses,S4203;S4205;S4204
Case 1 – R0045,saleable_te_output_t_y,16,50,130,t Te in 4N metal,estimate,contained x route yield,
Case 1 – R0045,product_purity,,,,text,assumption,4N cast Te to YS/T 222 Te9999-type limits,S4421;S4422
Case 1 – R0045,capex_usd_m,5,12,25,US$ million 2026,estimate,Kennecott scaled (0.6 rule) plus refining 1-3x; Jinlong x2-4; battery limits,S0068;S4417
Case 1 – R0045,opex_usd_per_kg_te,20,35,60,US$/kg Te,estimate,20 FTE + 4% capex maintenance + reagents/power ~US$1.7m/y over 50 t (G441),
Case 1 – R0045,price_input_usd_per_kg,50,115,150,US$/kg 4N Rotterdam proxy,assumption,case input not forecast,S0030;S0056;S0001
Case 1 – R0045,revenue_usd_m_y,2.3,5.2,6.8,US$ million/y,estimate,50 t x price x 90% realisation,
Case 1 – R0045,se_pm_credit_effect,,,,text,assumption,no Se/Au gain; Ag in Cu2Te returns to Kaldo; Te removal eases doré refining,S4002;S4425
Case 1 – R0045,feed_terms,,,,text,assumption,own slime; no feed payment,
Case 1 – R0045,break_even_price_usd_per_kg,55,80,125,US$/kg 4N-equivalent,estimate,(opex + capex x 0.163)/0.9,
Case 1 – R0045,timeline_months,30,36,48,months,estimate,test work 6-12; engineering 6-9; AMDAL; build 12-18,S0068;S0067
Case 1 – R0045,permitting,,,,text,assumption,AMDAL amendment (G445); anode sludge export banned effective 1 Jan 2025 (Permitindo),S4439;S4440
Case 1 – R0045,acceptance_gates,,,,text,assumption,slime Te assay >=1%; test work; permit; offtake; Cu2Te/TeO2 export ruling,
Case 1 – R0045,key_risks,,,,text,assumption,PMR ramp-up after Aug 2026 restart; Te deportment; export policy,S4217
Case 2 – R0001,feed_slime_t_y,,,,t/y gross slime,reported,not public (G446),
Case 2 – R0001,slime_te_pct,,,,% Te in slime,reported,not public (G446),
Case 2 – R0001,contained_te_feed_t_y,,,,t Te contained,reported,not public,
Case 2 – R0001,route_yield_pct,,,,% slime Te to Cu2Te,reported,not public,
Case 2 – R0001,saleable_te_output_t_y,10,15,20,t Te in Cu2Te,estimate,"capacity not production: low 10 t/y (USGS MYB 2021; Rio Tinto FY2021 20-F per research, quote unverified G456) and high 20 t/y (Rio Tinto 6-K Mar 2021; MCS 2023) are reported; base 15 is our midpoint; WP1 prefers 20 t/y capacity (G032); actual output withheld",S0068;S0067;S0005;S0013;S4428;S4448
Case 2 – R0001,product_purity,,,,text,reported,Cu2Te intermediate (Te 50.1% stoichiometric),S0067
Case 2 – R0001,capex_usd_m,2.9,2.9,2.9,US$ million 2021 (sunk),reported,Rio Tinto 6-K,S0068
Case 2 – R0001,capex_upgrade_to_4n_usd_m,3,6,10,US$ million 2026,estimate,on-site leach + TeO2 + reduction; Chinese benchmarks x US factor,S4416;S4417
Case 2 – R0001,opex_usd_per_kg_te,10,20,30,US$/kg Te in Cu2Te,estimate,no public data (G441),
Case 2 – R0001,price_input_usd_per_kg,50,115,150,US$/kg 4N proxy,assumption,prices.csv proxies,S0030;S0056
Case 2 – R0001,feed_terms,60,75,85,% payable for Cu2Te,assumption,5N Plus contract undisclosed (G033; G442),S0067
Case 2 – R0001,revenue_usd_m_y,0.3,1.3,2.6,US$ million/y,estimate,output x price x payable,
Case 2 – R0001,break_even_price_usd_per_kg,40,70,130,US$/kg 4N-equivalent,estimate,(opex + 2.9m x 0.163/output)/payable; cash ~27,
Case 2 – R0001,timeline_months,14,14,14,months,reported,announced 8 Mar 2021; production May 2022 (Rio Tinto 6-K 11 May 2022),S0068;S0067
Case 2 – R0001,permitting,,,,text,reported,built within existing refinery,S0068
Case 2 – R0001,acceptance_gates,,,,text,assumption,Cu2Te assay consistency; buyer qualification via 5N Plus,S0087;S2517
Case 2 – R0001,key_risks,,,,text,reported,single buyer; furnace breach June 2026; undisclosed payables,S4215
Case 3 – R0016,feed_slime_t_y,7000,7000,8000,t/y gross slime,reported,7000+ t slime,S4239
Case 3 – R0016,slime_te_pct,1,1.5,2,% Te in slime,assumption,Chinese slimes mostly ~1% (G447),S0017
Case 3 – R0016,contained_te_feed_t_y,70,105,140,t Te contained,estimate,feed x Te%,
Case 3 – R0016,route_yield_current_pct,24,33,49,%,estimate,34.27 t / contained,S4237
Case 3 – R0016,route_yield_target_pct,50,57,65,%,assumption,full-wet benchmark ~75%,S4203
Case 3 – R0016,saleable_te_output_t_y,34.27,34.27,34.27,t Te in 4N,reported,2025 reported output (current circuit),S4237
Case 3 – R0016,saleable_te_output_after_expansion_t_y,45,45,68,t Te in 4N,assumption,"45 t is a company goal (aspiration, not production; S4240) used as case input; 68 = 105 t contained x 65% target yield (estimate)",S4240
Case 3 – R0016,incremental_output_t_y,11,11,35,t Te/y,estimate,goal minus 2025; high at 65% yield,
Case 3 – R0016,product_purity,,,,text,reported,4N line,S4237
Case 3 – R0016,capex_usd_m,0.5,1.5,4,US$ million 2026 incremental,estimate,US$15-78k per t/y x 11-35 t/y,S4416;S4417;S4434
Case 3 – R0016,opex_usd_per_kg_te,10,15,25,US$/kg Te,estimate,no public opex,
Case 3 – R0016,price_input_usd_per_kg,50,105,150,US$/kg 4N China ex-works,assumption,SMM 8 Oct 2026 US$105.06,S0030
Case 3 – R0016,revenue_usd_m_y,0.6,1.2,3.7,US$ million/y incremental,estimate,increment x price,
Case 3 – R0016,break_even_price_usd_per_kg,20,37,60,US$/kg 4N,estimate,incremental opex + capex charge,
Case 3 – R0016,timeline_months,12,18,24,months,estimate,city EIA ~6-9 months + build,S4417;S4416
Case 3 – R0016,permitting,,,,text,reported,China EIA report form for in-plant retrofit,S4417
Case 3 – R0016,acceptance_gates,,,,text,assumption,slime Te assay; liquid-Te pilot; EIA approval,S4437
Case 3 – R0016,key_risks,,,,text,reported,China export controls (Feb 2025); domestic price; slime chemistry,S2513
Case 4 – R0208,feed_slime_t_y,3500,3500,4000,t/y intermediates,reported,"design capacity, not throughput: 4000 t/y DIA 2013; 3500 t/y JV 2014",S4429;S4430
Case 4 – R0208,slime_te_pct,0.5,0.8,1.5,% Te,assumption,back-calculated from 20 t design,S4429
Case 4 – R0208,contained_te_feed_t_y,18,28,60,t Te contained,estimate,feed x Te%,
Case 4 – R0208,step_recovery_pretreatment_pct,70,75,80,%,reported,pressure leach Te dissolution,S4404
Case 4 – R0208,step_recovery_te_separation_pct,85,90,95,%,reported,Cu2Te alkaline leach to TeO2,S4404;S4405
Case 4 – R0208,route_yield_pct,50,65,75,%,assumption,to crude TeO2,S4203
Case 4 – R0208,saleable_te_output_t_y,10,18,40,t Te in TeO2,estimate,design 20 t/y; Te product not evidenced (G494),S4429;S4430;S4431
Case 4 – R0208,product_purity,,,,text,assumption,crude TeO2 (79.9% Te),
Case 4 – R0208,capex_usd_m,3,7,15,US$ million 2026 Te circuit only,estimate,whole PRM US$80m (2013)/US$96m (2014)/~US$100m (El Mercurio 9 Dec 2017); Te share undisclosed,S4429;S4430;S4432
Case 4 – R0208,opex_usd_per_kg_te,25,40,60,US$/kg Te,estimate,small-scale circuit,
Case 4 – R0208,price_input_usd_per_kg,50,115,150,US$/kg 4N proxy,assumption,prices.csv,S0030
Case 4 – R0208,feed_terms,,,,text,assumption,toll: Au/Ag returned; Te ownership to negotiate (processor keeps or pays 30%),S4648
Case 4 – R0208,revenue_usd_m_y,0.8,1.8,2.3,US$ million/y,estimate,18 t x price x 85% payable,
Case 4 – R0208,break_even_price_usd_per_kg,70,120,200,US$/kg 4N-equivalent,estimate,(opex + capex x 0.163/output)/0.85; ~170 if 30% to owner,
Case 4 – R0208,timeline_months,24,30,36,months,estimate,DIA amendment + build,S4429
Case 4 – R0208,permitting,,,,text,reported,Chile SEA DIA (RCA 2013; update Dec 2023),S4429
Case 4 – R0208,acceptance_gates,,,,text,assumption,lot Te assays; DIA amendment; Te toll clause; TeO2 buyer,
Case 4 – R0208,key_risks,,,,text,reported,low Te grade; 2017 dispute and seizure; Au/Ag priority,S4432;S4431
```

```csv
technology,developer,maturity,te_relevance,source_ids
Oxidative pressure acid leach,industry standard (Kennecott; El Paso; CCR),commercial,step: Cu >95% and Te 70-80% dissolved,S4404;S4412;S4002
Atmospheric acid leach,industry standard,commercial,step: Cu ~92%; Te ~9.5% dissolved,S4616
Sulfation roasting + leach,Asian refiners,commercial,route: 10-30% Te lost in pretreatment; slime to Te slag ~30%,S4205
Kaldo TBRC,Metso,commercial,route: Kaldo Te recovery ~60%; needs prior Cu/Te removal,S4410;S4203;S4002
BBOC,Glencore Technology (as cited),commercial,improved Te capture in slag,S4002
Cu2Te cementation,Mitsubishi Materials and others,commercial,step: Te to Cu2Te; slag 19.6-50% Te,S4039;S4616;S4425
Alkaline oxidative leach of Cu2Te,Chinese academic/industrial,commercial,step: >95% Te dissolved,S4404
H2O2 alkaline leach + TeO2 precipitation,Chinese academic,pilot,route Cu2Te-to-TeO2 ~90% (lab),S4405
Roast + NaOH leach of high-Te slime,academic,lab,~90% Te on 24.7% Te slime,S4401
Hydromet slime route (acid; brine; NaOH; EW),CSIR-IMMT,pilot,Te extraction 85-90%; EW purity 99.94%,S4616
Caustic electrowinning,industry standard,commercial,purity >99.9%; current efficiency >87%,S4402;S4401
SO2 catalytic reduction of TeO2,Chinese refiners,commercial,direct yield 97.5% to Te9999; 95.2% patent,S4424;S4423
Vacuum distillation,HPT producers; CSU,commercial,99.97% to 99.999%; triple distillation 5N,S4407;S4408;S4438
Zone refining under H2,HPT producers,commercial,4N to 6N-7N; low metal yield,S4407;S4409
Ultrasound-persulfate leach; molten-salt electrolysis,academic,lab,not comparable to plant data,S4406
Full industrial route benchmarks,Yunnan Copper Southwest; Daye,commercial,route: Kaldo ~60%; semi-wet >70%; full-wet ~75%; combined ~40%; Daye 24-49%,S4203;S4237
```

```csv
company_id,name,hq_country,roles,assets,te_activity,est_te_volume_t,listed_exchange,status,source_ids,notes
C4401,Metso Oyj,Finland,technology_provider;engineering,Kaldo TBRC; PMR technology,slime smelting; Hindalco PMR order Oct 2024,,Nasdaq Helsinki,active,S4410;S4411,no Te circuit reference
C4402,Chiyoda Corporation,Japan,engineering,PTFI Gresik PMR,PMR EPC; no Te circuit,,Tokyo,active,S4441,
C4403,Planta Recuperadora de Metales SpA,Chile,te_refiner,R0208 Mejillones,design 20 t/y Te; no Te product evidenced,,,operating,S4429;S4430;S4431,LS MnM 66%/Codelco 34%
C4404,Jinlong Copper Co.,China,cu_refiner;te_refiner,R0102 Te-rich slag line,~81.5 t/y refined Te design (May 2025),,,permitted,S4417,capacity not production
C4405,Chifeng Yunnan Copper Nonferrous Metals,China,smelter;cu_refiner,Cu2Te line,16.84 t/y crude TeO2,,,EIA notice Feb 2026,S4416,
C4406,Baiyin Nonferrous Group,China,smelter;te_refiner,high-purity Te centre,50 t/y 4N line; trial May 2024,,Shanghai,operating,S3053,~40 t by early 2025
C4407,Shimian Kuoshan New Material Technology,China,te_refiner,refined Te plant,100 t/y phase 1,,,permitted 2018,S4434,
C4408,Yongxing Hesheng Environmental Technology,China,recycler;te_refiner,Te line,80 t/y + 10 t/y high-purity planned,,,EIA notice 2025,S4435,
C4409,Hunan Jinrun Tellurium,China,recycler;te_refiner,Te wet system,accepted Te hydromet system,,,operating,S4445,
C4410,Central South University,China,technology_provider,research,vacuum distillation for Southwest Copper,,,active,S4438,
C4411,CSIR-IMMT,India,technology_provider,research,hydromet Te patent; Hindalco work,,,active,S4616;S4614,
C4412,Missouri University of Science and Technology,United States,technology_provider,research,Te LCA,,,active,S4204,
```

## Annex C – WP4c_sources.csv

```csv
source_id,title,publisher,author,publication_date,url,source_type,default_grade,paywalled,access_date,local_file,notes
S4401,Recovery of Tellurium from Waste Anode Slime Containing High Copper and High Tellurium,MDPI Sustainability 15 11919,,2023,https://www.mdpi.com/2071-1050/15/15/11919,peer_reviewed,B,no,2026-12-09,,lab
S4402,The recovery of tellurium from copper anode slimes by hydrometallurgical processes,OSTI ETDE,Lee; Rhee; Sohn,,https://www.osti.gov/etdeweb/biblio/649622,peer_reviewed,C,no,2026-12-09,,>5 years old
S4404,Recycling of copper telluride from copper anode slime processing,Hydrometallurgy,,2020,https://www.sciencedirect.com/science/article/abs/pii/S0304386X20303133,peer_reviewed,B,yes,2026-12-09,,abstract only
S4405,An environmental-friendly process for recovery of tellurium and copper from copper telluride,Journal of Cleaner Production,,2020,https://www.sciencedirect.com/science/article/abs/pii/S0959652620327700,peer_reviewed,B,yes,2026-12-09,,abstract only
S4406,A comprehensive review on tellurium extraction and recycling from copper anode slime,Chemical Engineering Journal,,2025,https://www.sciencedirect.com/science/article/abs/pii/S1385894725108802,peer_reviewed,B,yes,2026-12-09,,abstract only
S4407,Purification principles and methodologies to produce high-purity tellurium,Canadian Metallurgical Quarterly,,2024,https://www.tandfonline.com/doi/full/10.1080/00084433.2024.2355031,peer_reviewed,B,no,2026-12-09,,
S4408,Purification of tellurium to nearly 7N purity,Materials Science and Engineering B,Zaiour et al.,2006,https://www.sciencedirect.com/science/article/abs/pii/S0921510706002005,peer_reviewed,C,yes,2026-12-09,,>5 years old
S4409,Experimental and simulation study of tellurium zone refining,Elsevier,,2025,https://www.sciencedirect.com/science/article/abs/pii/S2468519425003787,peer_reviewed,B,yes,2026-12-09,,abstract
S4410,Kaldo process,Metso,,,https://www.metso.com/portfolio/kaldo-process/,company_presentation,C,no,2026-12-09,,
S4411,Metso to deliver precious metals refinery to Hindalco in India,Metso,,2024-10,https://www.metso.com/corporate/media/news/2024/10/metso-to-deliver-precious-metals-refinery-to-hindalco-in-india/,company_presentation,B,no,2026-12-09,,
S4412,Selenium Recovery in Precious Metal Technology (thesis),Umeå University,Kling Willig,,https://umu.diva-portal.org/smash/get/diva2:703367/FULLTEXT01.pdf,other,C,no,2026-12-09,,
S4413,NIOSH Pocket Guide: Tellurium,CDC NIOSH,,,https://www.cdc.gov/niosh/npg/npgd0587.html,regulation,A,no,2026-12-09,,
S4414,IDLH: Tellurium compounds (as Te),CDC NIOSH,,1994-05,https://cdc.gov/niosh/idlh/13494809.html,regulation,A,no,2026-12-09,,
S4415,Hazardous Substance Fact Sheet: Tellurium,New Jersey Department of Health,,,https://nj.gov/health/eoh/rtkweb/documents/fs/1777.pdf,regulation,B,no,2026-12-09,,ACGIH TLV
S4416,Chifeng Yunnan Copper Cu2Te recovery project EIA notice,Chifeng Ecology and Environment Bureau,,2026-02-27,http://sthjj.chifeng.gov.cn/ywgz/hjyxpjhpwgl/hjyxpjgl/202602/t20260227_2734928.html,regulation,B,no,2026-12-09,,CNY 1.7764m; 16.84 t/y crude TeO2
S4417,Approval of Jinlong Copper Te-rich slag project EIA,Tongling Ecology and Environment Bureau,,2025-05-28,https://www.tltg.gov.cn/openness/file_tl/2/202505/202505293556ee5575a04c228af0383260f4a4d1.pdf,regulation,B,no,2026-12-09,,snippet only; CNY 20.8959m; ~81.515 t/y
S4421,Industry standards confirmed valid (incl. YS/T 222-2010),Beijing municipal government,,2022-02,https://www.beijing.gov.cn/zhengce/zhengcefagui/qtwj/202202/W020220228349389625251.pdf,regulation,A,no,2026-12-09,,
S4422,YS/T 222-1996 Te ingot standard (reproduction),Luoyang Xinting,,,http://lyxinting.com/M/html/974065326.html,other,D,no,2026-12-09,,superseded edition
S4423,CN112390231B Method of preparing refined tellurium,CNIPA,,,https://patentimages.storage.googleapis.com/c8/fc/f2/7a1dde65170b0b/CN112390231B.pdf,patent,B,no,2026-12-09,,
S4424,Catalytic reduction of tellurium oxide powder to refined tellurium,Hans Publishers,,2020,https://www.hanspub.org/journal/paperinformation?paperid=39503,peer_reviewed,C,no,2026-12-09,,
S4425,CN104928483B Recovery of Ag Se Te Cu from copper telluride slag,CNIPA,,,https://patents.google.com/patent/CN104928483B/zh,patent,B,no,2026-12-09,,
S4426,First Solar Form 10-K FY2007,SEC,First Solar,2008,https://www.sec.gov/Archives/edgar/data/1274494/000095015308000367/p75017e10vk.htm,company_filing,A,no,2026-12-09,,>5 years old
S4428,Rio Tinto starts Te production; signs deal with 5N Plus,Argus Media (free news),,2022-05,https://www.argusmedia.com/en/news-and-insights/latest-market-news/2331244-rio-tinto-starts-te-production-signs-deal-with-5n-plus,trade_press,C,no,2026-12-09,,
S4429,Codelco ingresa a Evaluación Ambiental proyecto de Planta Recuperadora de Metales,Codelco,,2013-04-24,https://www.codelco.com/prensa/2013/codelco-ingresa-a-evaluacion-ambiental-proyecto-de-planta-recuperadora,company_presentation,B,no,2026-12-09,,US$80m; 20 t Te design
S4430,Codelco y empresa coreana LS-Nikko construirán planta recuperadora de metales,Codelco,,2014-07-07,https://www.codelco.com/prensa/2014/codelco-y-empresa-coreana-ls-nikko-construiran-planta-recuperadora-de,company_presentation,B,no,2026-12-09,,US$96m
S4431,Informe Final Debida Diligencia 2023,PRM,,2024-01,https://prm.cl/wp-content/uploads/2025/01/Informe-Final-Debida-Diligencia_2023_Ver.2.pdf,company_filing,B,no,2026-12-09,,no Te product listed
S4432,PRM investment ~US$100m and contractor dispute,El Mercurio Economía y Negocios,,2017-12-09,http://www.economiaynegocios.cl/noticias/noticias.asp?id=424455,trade_press,C,no,2026-12-09,,quote: inversión cercana a los US$ 100 millones
S4434,Sichuan EIA approval: Shimian Kuoshan refined Te project phase 1,Sichuan Ecology and Environment Dept,,2018-12-06,https://sthjt.sc.gov.cn/sthjt/c100452/2018/12/6/f35eef9792e64208b59a92ba2fd360e7.shtml,regulation,B,no,2026-12-09,,CNY 55.984m; snippet
S4435,Yongxing Hesheng project EIA first notice,yanshougs.com,,2025-03-21,https://yanshougs.com/content/95572.html,regulation,C,no,2026-12-09,,CNY 40m; snippet
S4437,Daye liquid Te recovery project reaches lab target,China Nonferrous Metals News,,2024-09,https://www.cnmn.com.cn/ShowNews1.aspx?id=454032,trade_press,C,no,2026-12-09,,
S4438,CSU and Southwest Copper Te vacuum distillation agreement,Central South University,,2024-07,https://zyxh.csu.edu.cn/info/1059/3279.htm,other,C,no,2026-12-09,,
S4439,Freeport Commissions New Indonesian Smelter,E&MJ,,2024-07,https://www.e-mj.com/news/australia-and-oceania/freeport-commissions-new-indonesian-smelter/,trade_press,C,no,2026-12-09,,
S4440,Indonesia Copper Export Ban,Permitindo,,2025,https://www.permitindo.com/news/indonesia-copper-export-ban-opportunities,other,C,no,2026-12-09,,
S4441,Analysis: Freeport export permit against downstream policy,The Jakarta Post,,2025-03-28,https://www.thejakartapost.com/opinion/2025/03/28/analysis-freeport-copper-ore-export-permit-against-downstream-policy,trade_press,C,no,2026-12-09,,
S4443,Environmental impact of tellurium: from copper mining to thin film solar modules,Solar Energy Materials and Solar Cells,Hanna; Anctil,2026-01,https://www.sciencedirect.com/science/article/abs/pii/S0927024825004994,peer_reviewed,B,yes,2026-12-09,,abstract
S4445,Jinrun Tellurium phase 1 completion acceptance report,yanshougs.com,,2022-01,https://oss.yanshougs.com/upload/20220121/eb37fd12ce864266ba794b35ed01e81e.pdf,regulation,C,no,2026-12-09,,
S4447,High-purity tellurium specifications (Te-05/06/07),Sichuan Kaiyada Semiconductor Materials,,,http://www.kydmaterials.com/show-2-7-1.html,other,D,no,2026-12-09,,supplier spec
S4448,Rio Tinto Form 20-F/A (Amendment No. 1) for FY2021,SEC,Rio Tinto,2023,https://www.sec.gov/Archives/edgar/data/863064/000162828023009794/rio-20211231.htm,company_filing,A,no,2026-12-09,,cited by WP4c research for Kennecott ~10 t/y Te; quote not verified in review (document 2.4m characters) - G456
```

## Annex D – WP4c_gaps.csv

```csv
gap_id,wp,description,impact,workaround,status
G004,WP4a;WP4b;WP4c,Te content of slimes and recovery by plant,high,WP4c: route-yield benchmarks 24-75% compiled; plant assays missing | earlier: Process-route recoveries (Kaldo ~60; wet 70-75; ~30 production data) and implied capture at Daye/Jinguan/Southwest (S4203;S4205;S4237;S4242),partly_closed
G032,WP1;WP4a;WP4c,Kennecott Te circuit capacity conflict (MYB 2021 10 t/y vs Rio Tinto 20 t/y) and actual output unknown,low,"WP4c: research cites Rio Tinto FY2021 20-F as ~10 t/y (unverified, G456), so the conflict may be within Rio Tinto filings; case uses 10-20 t/y range (WP1 prefers 20) | earlier: Rio Tinto annual reports; 5N Plus disclosures",open
G033,WP1;WP7;WP4c,Volumes and prices in 5N Plus-First Solar supply agreements (4 Jun 2024; 5 Aug 2025) not disclosed,low,WP4c: relative volume changes only | earlier: 5N Plus MD&A and AIF; First Solar 10-K,open
G306,WP3;WP4c,Redlinger et al. 2013 Te cost-supply curve thresholds,medium,WP4c: WP4c break-evens used instead | earlier: Obtain NREL/CSM report; current thresholds are illustrative,open
G408,WP4a;WP4b;WP4c,PTFI PMR Te circuit: PMR design yields and PTFI product page omit Te (S4620;S4621) - treated as no circuit; open only for a future addition,medium,WP4c: Case 1 models a new circuit | earlier: FCX filings,partly_closed
G421,WP4b;WP4c,Te assay of Grasberg/PTFI slimes,high,WP4c: 1-4% range used | earlier: Porphyry 1-4% range,open
G422,WP4b;WP4c,Adani Kutch Te circuit: Te 96 t/y and Cu2Te 504 t/y gross traced to 2017 EIA design (S4619); company language aspirational; no production evidence,medium,WP4c: no new evidence | earlier: Kutch Copper annual report; Gujarat PCB consent,partly_closed
G428,WP4b;WP4c,No ERC price-based curve,medium,WP4c: break-evens ~US$40/kg (China incremental) to ~US$80-120/kg (new non-China) | earlier: Layer 3 is a qualitative screen; no price assumed,partly_closed
G491,WP4a;WP4c,Atlantic Copper Cu2Te tonnage and buyer not public; 2025 slime tonnage conflict (88 t press vs 816-939 t EMAS),medium,WP4c: not addressed | earlier: EMAS 2025 declaration; Spanish customs HS 2842.90/2804.50 exports,open
G494,WP4a;WP4c,PRM Mejillones (Chile) Te circuit: design reportedly 20 t/y Te (secondary) but Te not among products PRM sells; possible flow to LS MnM Onsan unevidenced,medium,WP4c: design 20 t/y confirmed; 2023 due diligence lists no Te product | earlier: Chile SEIA environmental filings for PRM; LS MnM disclosures; Chilean customs,partly_closed
G503,WP4a;WP4c,Hindalco Cu2Te pilot: whether commissioned after FY2022-23 not found,low,WP4c: IAR 2022-23: lab complete; pilot pending; no capex | earlier: Hindalco IAR 2023-24 to 2025-26,partly_closed
G018,WP7;WP4c,Company filings (5N Plus Umicore Boliden Aurubis JX MMC Sumitomo MM LS MnM Vital Glencore Southern Copper Codelco Teck Nyrstar) not reviewed in WP0,medium,WP4c: First Solar 10-Ks and Rio Tinto 6-K reviewed | earlier: WP7 review,partly_closed
G441,WP4c,No public opex for any Te circuit,high,bottom-up estimates (D),open
G442,WP4c,No public Te payables in slime or Cu2Te contracts,high,payable 60-85% assumption,open
G443,WP4c,Basel/national classification of slimes and Cu2Te not verified,medium,flagged qualitatively,open
G444,WP4c,Current First Solar qualification duration,medium,6-18 month estimate,open
G445,WP4c,PTFI PMR Te deportment and AMDAL requirements,high,configuration assumed,open
G446,WP4c,Kennecott slime tonnage and Te assay,medium,cells blank,open
G447,WP4c,Daye slime Te assay,medium,1-2% assumption,open
G448,WP4c,PRM DIA update (Dec 2023) not readable,low,2013/2014 releases used,open
G449,WP4c,Engineering firms' Te-circuit references not found,low,listed as unverified,open
G454,WP4c,Energy/water per kg Te not extracted from LCA inventories,medium,qualitative only,open
G455,WP4c,Whether Indonesia allows export of Cu2Te/TeO2,high,Case 1 assumes local refining,open
G456,WP4c,Rio Tinto FY2021 20-F statement of ~10 t/y Kennecott Te (cited by the research) not verified; document located (S4448) but the passage was not found in the part read,low,Kennecott kept as 10-20 t/y capacity range; verify by searching the 20-F/A text for tellurium,open
```

supporting_price_sensitivity.csv:

```csv
case,price_usd_per_kg,output_t_y,realisation_or_payable_pct,revenue_usd_m_y,full_cost_usd_per_kg,margin_usd_m_y,value_type
Case 1 – R0045,30,50,90,1.35,74,-2.35,estimate
Case 1 – R0045,80,50,90,3.60,74,-0.10,estimate
Case 1 – R0045,115,50,90,5.18,74,1.48,estimate
Case 1 – R0045,250,50,90,11.25,74,7.55,estimate
Case 2 – R0001,30,15,75,0.34,52,-0.44,estimate
Case 2 – R0001,80,15,75,0.90,52,0.12,estimate
Case 2 – R0001,115,15,75,1.29,52,0.51,estimate
Case 2 – R0001,250,15,75,2.81,52,2.03,estimate
Case 3 – R0016,30,11,100,0.33,37,-0.08,estimate
Case 3 – R0016,80,11,100,0.88,37,0.47,estimate
Case 3 – R0016,115,11,100,1.27,37,0.86,estimate
Case 3 – R0016,250,11,100,2.75,37,2.34,estimate
Case 4 – R0208,30,18,85,0.46,103,-1.39,estimate
Case 4 – R0208,80,18,85,1.22,103,-0.63,estimate
Case 4 – R0208,115,18,85,1.76,103,-0.09,estimate
Case 4 – R0208,250,18,85,3.83,103,1.98,estimate
```

## Annex E – input_manifest.md

| input | path_or_identifier | version_or_date | owner_wp | status | impact_and_fallback |
|---|---|---|---|---|---|
| master_brief.md | Project / 00_brief | read 2026-12-09 | PM | available | sections 6.4, 6.5, 13 scoped |
| scope_changes.md | Project / 00_brief | read 2026-12-09 | PM | available | SC-01 public only; SC-04 global |
| model_contract.md | Project / 01_method | read 2026-12-09 | PM | available | common case boundary applied |
| evidence_standard.md | Project / 01_method | read 2026-12-09 | PM | available | grades A–D applied |
| definitions.md | Project / 01_method | read 2026-12-09 | PM | available | stage codes used |
| units_and_conventions.md | Project / 01_method | read 2026-12-09 | PM | available | t contained Te; US$/kg with purity |
| data_schemas.md | Project / 01_method | read 2026-12-09 | PM | available | CSV headers followed |
| WP1_memo_v1.md | Project; 04_research/WP1_history_pricing_v2 | v1, cut-off 2026-12-08; read 2026-12-09 | WP1 | available | price bases and Kennecott capacity preference (20 t/y) checked against cases |
| WP4a_memo_v1.md | Project; 04_research/WP4a_refinery_map_v3 | v1 | WP4a | partial | not read in full; superseded for case refinery facts by the v3 register (fact-checked 2026-12-09) |
| WP4a_expansion_memo.md | Project; 04_research/WP4a_refinery_map_v3 | 2026-12-09 | WP4a | available | refinery facts and S46xx IDs reused |
| WP4b_memo_v1.md | Project; 04_research/WP4b_untapped_recovery_v2 | cut-off 2026-12-09 | WP4b | available | slime Te and route benchmarks reused |
| refineries.csv | 05_data/clean/refineries.csv; WP4a_refinery_map_v3 and WP4b_untapped_recovery_v2 refineries | rebuilt 2026-12-09 after WP4a fact-check | WP4a; WP4b | available | case IDs R0045, R0001, R0016, R0208 |
| prices.csv | 05_data/clean/prices.csv | 78 rows | WP1 | available | proxies only; case prices are assumptions |
| gaps.csv | 05_data/clean/gaps.csv | 163 rows | all | available | earlier gaps updated with original wp, description and impact kept |
| source_register.csv | 03_sources/source_register.csv | 306 rows, S0001–S4251 | PM | available | read-only; not edited |
| staged WP sources | WP0–WP4b latest *_sources.csv | latest snapshots 2026-12-09 | WP0–WP4b | available | S2504, S3053, S4610–S4621, S4614, S4616, S4648 resolve here |
| participants.csv | 05_data/clean/participants.csv | C2001–C2509 | WP2; WP7 | available | new C4401–C4412; no duplicates |

---

## Reference marks [n] used above

Added when saving, so each [n] mark in the memo resolves to a link. The memo text above is the research output with only the fixes listed in the revision note at the top.

[1] https://umu.diva-portal.org/smash/get/diva2:703367/FULLTEXT01.pdf
[2] https://www.sciencedirect.com/science/article/abs/pii/S0304386X20303133
[3] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5160588
[4] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9630844
[5] https://www.metso.com/portfolio/kaldo-furnace/
[6] https://www.metso.com/portfolio/kaldo-process/
[7] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5939042
[8] https://www.sciencedirect.com/science/article/abs/pii/S0959652620327700
[9] https://www.researchgate.net/publication/372903234_Recovery_of_Tellurium_from_Waste_Anode_Slime_Containing_High_Copper_and_High_Tellurium_of_Copper_Refineries
[10] https://www.mdpi.com/2071-1050/15/15/11919
[11] https://www.osti.gov/etdeweb/biblio/649622
[12] https://www.academia.edu/120438186/Recovery_of_Tellurium_from_Waste_Anode_Slime_Containing_High_Copper_and_High_Tellurium_of_Copper_Refineries
[13] https://www.hanspub.org/journal/paperinformation?paperid=39503
[14] https://www.gbw114.com/news/n26805.html
[15] https://publications.rwth-aachen.de/record/987003/files/987003.pdf
[16] https://www.sciencedirect.com/science/article/abs/pii/S0921510706002005
[17] https://www.researchgate.net/publication/380818318_Purification_principles_and_methodologies_to_produce_high-purity_tellurium
[18] https://www.tandfonline.com/doi/full/10.1080/00084433.2024.2355031
[19] https://www.sciencedirect.com/science/article/abs/pii/S2468519425003787
[20] https://ieee-pvsc.org/virtual/index.php?page=presentation&session_id=3&presentation_id=5
[21] https://www.sciencedirect.com/author/35108756400/annick-anctil
[22] https://www.mdpi.com/2227-9717/12/12/2686
[23] http://sthjj.chifeng.gov.cn/ywgz/hjyxpjhpwgl/hjyxpjgl/202602/t20260227_2734928.html
[24] https://patents.google.com/patent/CN104928483B/zh
[25] https://www.tltg.gov.cn/openness/file_tl/2/202505/202505293556ee5575a04c228af0383260f4a4d1.pdf
[26] https://www.tltg.gov.cn/openness/OpennessContent/show/1093413.html
[27] https://nj.gov/health/eoh/rtkweb/documents/fs/1777.pdf
[28] https://cdc.gov/niosh/idlh/13494809.html
[29] https://www.cdc.gov/niosh/npg/npgd0587.html
[30] https://www.cdc.gov/niosh/idlh/7783804.html
[31] https://www.tltg.gov.cn/openness/OpennessContent/show/1094483.html
[32] https://www.codelco.com/prensa/2013/codelco-ingresa-a-evaluacion-ambiental-proyecto-de-planta-recuperadora
[33] https://tribunalambiental.cl/tribunal-llevo-a-cabo-audiencia-en-reclamacion-asociada-a-la-aprobacion-de-proyecto-planta-recuperadora-de-metales-en-mejillones/
[34] https://seia.sea.gob.cl/archivos/2023/12/19/d94_DIA_Actualizacion_PRM_Capitulo_1.pdf
[35] https://www.beijing.gov.cn/zhengce/zhengcefagui/qtwj/202202/W020220228349389625251.pdf
[36] https://baike.baidu.com/item/%E7%A2%B2%E9%94%AD/16280926
[37] http://lyxinting.com/M/html/974065326.html
[38] https://show.cnpowder.com.cn/proshow/view.php?id=203630
[39] http://www.kydmaterials.com/show-2-7-1.html
[40] https://www.sec.gov/Archives/edgar/data/1274494/000095015308000367/p75017e10vk.htm
[41] https://www.sec.gov/Archives/edgar/data/1274494/000127449425000010/fslr-20241231.htm
[42] https://www.sec.gov/Archives/edgar/data/1274494/000127449419000004/fslr10-k12x31x2018.htm
[43] https://www.sec.gov/Archives/edgar/data/863064/000162828022015867/ex06d11kennecotttelluriummr.htm
[44] https://www.miningnewsnorth.com/story/2023/09/14/critical-minerals-alliances-2023/tellurium-secret-clean-energy-ingredient/8093.html
[45] https://www.metso.com/corporate/media/news/2024/10/metso-to-deliver-precious-metals-refinery-to-hindalco-in-india/
[46] https://www.thejakartapost.com/opinion/2025/03/28/analysis-freeport-copper-ore-export-permit-against-downstream-policy
[47] https://www.immt.res.in/webroot/upload/admin/people/personal_doc/2026-08-20_personal_doc_1787227582.pdf
[48] https://zyxh.csu.edu.cn/info/1059/3279.htm
[49] https://mst.elsevierpure.com/en/persons/michael-s-moats/
[50] https://www.mdpi.com/2071-1050/18/12/6273
[51] https://www.yantai.gov.cn/attach/0/6ee0233952ee414cac01fe89de3d9b2c.pdf
[52] https://yanshougs.com/content/95572.html
[53] https://sthjt.sc.gov.cn/sthjt/c100452/2018/12/6/f35eef9792e64208b59a92ba2fd360e7.shtml
[54] https://oss.yanshougs.com/upload/20220121/eb37fd12ce864266ba794b35ed01e81e.pdf
[55] https://www.cnmn.com.cn/ShowNews1.aspx?id=459126
[56] https://www.cnmn.com.cn/ShowNews1.aspx?id=454032
[57] https://finance.sina.com.cn/jjxw/2024-09-06/doc-incnefsy5035939.shtml
[58] https://enernews.com/nota/261268/chile-acuerdo-de-codelco-con-coreanos-para-construir-planta-recuperadora-de-metales
[59] https://www.latercera.com/pulso/codelco-construira-planta-recuperadora-de-metales-en-conjunto-con-coreana-ls-nikko/
[60] https://prm.cl/wp-content/uploads/2025/01/Informe-Final-Debida-Diligencia_2023_Ver.2.pdf
[61] http://www.economiaynegocios.cl/noticias/noticias.asp?id=424455
[62] https://espace2.etsmtl.ca/id/eprint/30363/1/Moosavi-Khoonsari-E-2024-30363.pdf
[63] https://marketcap.com.au/selling-metal-concentrates-payable-metal-treatment-charges-penalties-terms-of-sale/
