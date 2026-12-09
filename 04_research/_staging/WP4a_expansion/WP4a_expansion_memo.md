# WP4a expansion: global copper smelter, refinery and slime-processor register with tellurium status

Status: draft, merged into `WP4a_refinery_map_v3` (amended rows also in `WP4b_untapped_recovery_v2`) and fact-checked on 2026-12-09. It follows scope change SC-04. The counting rule is in `model_contract.md`.

## Research cut-off date

**9 December 2026.** All web sources were accessed on that date. Each figure's publication date is in `WP4a_sources.csv`, or in the register for reused IDs.

## Method and country checklist

**Inputs read.**
- Project documents: `master_brief.md` (section 6), `scope_changes.md` (SC-04), `model_contract.md`, `evidence_standard.md`, `definitions.md`, `data_schemas.md`.
- Earlier work: the WP4a and WP4b gap logs, and the current register `WP4b_refineries.csv` (62 rows: R0001–R0057 and R0101–R0105).
- Supply files: 2025 supply (`WP4a_supply.csv`, v2) and the 2026–2035 forecast (`WP4b_supply.csv`).
- WP3 expansion staging: mines and concentrate destinations.
- `source_register.csv` (S0001–S4251).

**Research run.** One public-source research pass, run country by country. The brief asked for these things for each country:
- every smelter and electrorefinery of material size;
- whether each plant is SX-EW or electrorefining;
- how slimes are handled;
- Te recovery status;
- standalone slime and toll processors;
- supplier–buyer links.

Paywalled services were not used: Fastmarkets, Argus, CRU, Antaike and the ICSG directory. USGS MCS 2026 quotes Argus prices; those are not used here.

**Evidence rules applied.**
- Te in feed or slimes is not counted as recovery.
- A by-product list that names Se but omits Te is recorded as evidence of **no** Te recovery.
- Permit or design figures are kept out of capacity and output fields.

**Coverage, stated plainly.** The search budget ran out before every country could be covered.
- **17 countries were assessed in whole or in part:** Belgium, Bulgaria, Canada, Chile, DR Congo, Germany, India, Indonesia, Iran, Kazakhstan, Mexico, Peru, Philippines, Poland, Spain, United States, Zambia. South Korea was checked against the USGS note only.
- **29 countries were not reached, including Brazil and the China province audit.** Each has its own gap ID (G461–G489).
- China, Japan and Russia were not re-audited plant by plant. All three are inside counted country totals, so this affects the register's completeness, not the balance.
- The full per-country record (what was checked, what was found, refinery IDs, gap IDs) is in `supporting_country_checklist.csv`.

**Data rows checked against what is already counted.** WP4a's 2025 supply already counts these countries: China, Japan, the US, South Korea, Russia, Uzbekistan, Canada, South Africa, and Sweden (Kankberg). New supply rows were added only for producers outside those countries.

## New smelters/refineries by country

**New register rows (R0201–R0211)**

| ID | Plant | Country | Route | Te status | Key evidence |
|---|---|---|---|---|---|
| R0201 | Kamoa-Kakula direct-to-blister smelter | DR Congo | smelter only (anodes) | none on site | Nameplate 500 kt/y of 99.7% anodes, first anode 29 Dec 2025 (S4606); Ivanhoe describes it as direct-to-blister, start-up 21 Nov 2025 (S3193). Te leaves inside anodes: 80% combined to CITIC Metal and Gold Mountains (Zijin), split not disclosed; 20% to Trafigura on a 3-year term (S4608). |
| R0202 | Lualaba Copper Smelter | DR Congo | blister smelter | none on site | Toll-smelts Kamoa concentrate (S3109, S4607) |
| R0203 | Mopani Mufulira smelter and electrorefinery | Zambia | electrorefining | unknown | Refinery 220 kt/y per the company (S4643, which does not name the site; Mufulira location per S4645); 275 kt/y per Wikipedia (S4644). Company figure preferred. Produces slimes; how they are handled was not found. |
| R0204 | Kazzinc Ust-Kamenogorsk copper plant and precious-metals refinery | Kazakhstan | electrorefining | unknown | 70 kt/y cathode (S4623); crude Se 24 t/y (S4624). Te concentrate appears in one company product menu (S4625) but not the main list (S4626); USGS 2020-21 says it is unknown which minor metals, Te included, are still produced (S4628). |
| R0205 | Kazakhmys Zhezkazgan | Kazakhstan | electrorefining | unknown | 250 kt/y (S4628) |
| R0206 | NICICO Sarcheshmeh | Iran | electrorefining | unknown (R&D only) | Te in slimes characterised (S3168); Te recovery as Cu2Te studied at R&D level (S3133) |
| R0207 | NICICO Khatoon-Abad | Iran | electrorefining | unknown | S3168 |
| R0208 | Planta Recuperadora de Metales (PRM), Mejillones | Chile | slime toll processor | unknown | See the next section |
| R0209 | Met-Mex Peñoles, Torreón | Mexico | lead/zinc/precious metals (not copper) | none | Product list has no Te (S4632) |
| R0210 | Toquepala SX-EW | Peru | sx_ew | none | 56.3 kt/y capacity; 23.5 kt in 2025 (S4629). Excluded from Te potential. |
| R0211 | Horne smelter | Canada | smelter only | none on site | Anodes go to CCR (S4602) |

**Amended existing rows (IDs kept; each row's `notes` gives the reason)**

| ID | Change | Basis |
|---|---|---|
| R0003 Amarillo | none → **unknown** | USGS MYB 2018: semirefined Se and Te exported to Mexico (S3016). MCS 2026 says one Texas refinery made Cu2Te in 2025 but does not name it (S0001). |
| R0005 Glencore CCR | unknown → **intermediate_only (TeO2)** | Glencore says Te is converted to TeO2 and shipped to customers (S4601). The 2024 due-diligence report lists TeO2 (S4602). This closes the conflict in G403. Coded `intermediate_only` because the TeO2 grade is not disclosed. |
| R0032 Aurubis Hamburg | evidence added | Environmental Reports 2024 and 2026 (S4610, S4611). Tonnage still not public. |
| R0036 KGHM | unknown → **none** | The precious-metals plant lists Ag, Au, Pt-Pd concentrate and Se, not Te (S4636). Capacity set to 475 kt, derived: Głogów I ~240 + Głogów II ~235 (S4635). |
| R0037 Atlantic Copper | unknown → **intermediate_only (Cu2Te)** | Cu2Te plant named in EMAS 2023/2024 and on the company website (S4637–S4639). 2024: 254.4 kt cathode, 816 t slimes. Te in slimes is typically 0.4–1.2%, normally 0.7% (S4640); 0.7 is entered. |
| R0039 PASAR | partial → **intermediate_only (Cu2Te, 2024)** | 2024 due-diligence report (S4634). Care and maintenance from Feb 2025; sold Sep 2025 (S4650, S4651). |
| R0040 Hindalco Dahej | unknown → **none (commercial)** | Precious-metals plant recovers Au, Ag and Se only (S4613). Cu2Te is a planned pilot (S4614). |
| R0042 Adani Kutch | te_capacity_t 96 cleared to blank | The environmental-clearance proposal by Adani Enterprises Ltd (1.0 MTPA) lists Cu2Te 42 t/month gross and Te 8 t/month, with no phase split (S4619). Derived: 504 t/y Cu2Te and 96 t/y Te. These are design figures, not installed capacity, so they stay in notes only. |
| R0045 PTFI Manyar PMR | confidence raised to C | PMR design yields and PTFI's product page both omit Te (S4620, S4621). |
| R0049 Codelco | slime destination documented | Slimes are toll-treated at PRM (R0208) (S4646, S4647). |
| R0051 Ilo | unknown → **none** | Precious-metals plant makes Ag, Au and Se. Refinery 294.8 kt/y; 244.2 kt in 2025; 353.6 t slime treated (S4629, S4630). |
| R0052 La Caridad | unknown → **none** (confidence B) | SCC's company-wide refining description (10-K p.33) says anodic mud goes to a precious-metals plant recovering Se, Ag and Au; Te is not mentioned and no site is named. Refinery 300 kt/y; 227.8 kt in 2025; 1.0 kt slime treated (S4629). |
| R0055 DRC/Zambia aggregate | narrowed to SX-EW only | Anode, blister and electrorefining plants split out to R0201–R0203. The earlier statement that DRC output is 100% SX-EW no longer holds. |

**R0034 Pirdop is deliberately NOT amended.**
- The research inferred that Bulgaria's USGS Te output comes from Aurubis Pirdop.
- The register row (citing S4022, USGS Bulgaria 2019) instead attributes Bulgarian Te to Gorubso Kardzhali.
- Because the two sources conflict, the Bulgaria supply row is left unattributed (see G490).

## Slime flows and toll processing

**Standalone processors and toll refiners**
- **PRM Mejillones, Chile (R0208).** Owned by LS MnM (66%) and Codelco (34%). Toll-treats slimes from Chuquicamata, Ventanas and Potrerillos and returns Au and Ag to Codelco. PRM sells Pd, Pt and Se; Te is not named (S4646, S4647).
  - One secondary source gives an original design of 20 t/y Te (S4648, grade D, unverified). That is design, not output.
  - A Te intermediate going to LS MnM Onsan (R0010) is possible but **not evidenced** (G494).
- **PTFI precious-metals refinery, Gresik.** Treats Manyar and PT Smelting slimes; no Te product. This ends the earlier PT Smelting slime flow to Japan (S4620, S4004).
- **Umicore Hoboken (R0035).** Buys anode slimes, BiTe manufacturing scrap and end-of-life CdTe panels, and makes refined Te (S4013, S4649). Part of its Te may be secondary; the feed split is not public.
- **Aurubis Hamburg (R0032).** Recovers Te from primary and secondary materials, including third-party feed (S4230, S4610).
- **Glencore CCR (R0005).** Refines anodes from Horne, other Glencore smelters and third parties, and sells TeO2 (S4601, S4602).

**Supplier–buyer links (`WP4a_relationships.csv`, RL4A01–RL4A11)**
- Codelco → PRM
- PT Smelting → Japan (historical)
- PT Smelting → PTFI PMR
- Atlantic Copper slimes → "specialised refineries, mainly in Asia"
- Kamoa anodes → CITIC/Zijin (80%) and Trafigura (20%)
- Kamoa → Lualaba (toll smelting)
- Amarillo → Mexico (2018)
- El Paso → Asia (2018)
- Horne → CCR
- CCR TeO2 → unnamed customers

None of these links has a public volume.

**Not researched:** Retorte, PPM Pure Metals, 5N Plus feed purchases, and Chinese slime buyers.

## New Te producers outside existing totals

**Supply rows (`WP4a_supply.csv`, 96 rows).** All flows are in tonnes of contained Te.

| flow_id | Country | Asset | Stage | count_in_balance | 2025 actual | 2026–2035 | Basis |
|---|---|---|---|---|---|---|---|
| F4A-001 | Bulgaria | not attributed | REF | yes | **1 t** (capacity 5 t) | low 1 / base 1 / high 3 | USGS MCS 2026 (S0001, reported, USGS's own estimate). Forecasts are assumptions, confidence D: low and base hold the 2024–25 level; high returns to the BGS 2019–21 level of 3 t/y (S3054), within the 5 t capacity. |
| F4A-002 | Germany | R0032 Aurubis Hamburg | REF | yes | blank | blank (all scenarios) | Producer confirmed; tonnage not public (G404) |
| F4A-003 | Belgium | R0035 Umicore Hoboken | REF | yes | blank | blank (all scenarios) | Producer confirmed; tonnage not public; some output may be secondary (G404) |
| F4A-004 | Spain | R0037 Atlantic Copper | INT (Cu2Te) | no | blank | – | Intermediate; counted where first refined (G491) |
| F4A-005 | Philippines | R0039 PASAR | INT (Cu2Te) | no | blank | – | Idle from Feb 2025 (G407) |
| F4A-006 | Kazakhstan | R0204 Kazzinc | INT (Te concentrate) | no | blank | – | Current production unknown (G492) |

**Double-count checks**
- **Bulgaria** is not in WP4a or WP4b supply, so its 1 t is additive.
  - Once Aurubis Hamburg is quantified, check whether Bulgarian intermediates are refined in Hamburg. Neither row has a Hamburg number yet, so nothing overlaps numerically today.
- **Germany and Belgium** are counted at first saleable refined output. Slimes they buy from counted countries do not create a double count, because those countries' totals are refined output, not slime.
  - Umicore's output includes some recycled feed. This needs a primary/secondary split before WP8 promotes the row.
- **Spain, the Philippines and Kazakhstan** are intermediates (`count_in_balance = no`). Where their Te is first refined is not public.
  - If that refining happens in a counted country, it is already in that country's total.
  - If it happens elsewhere, the world total is understated. That risk is logged under G491, G407 and G492.
- **Blank rows are unknown, not zero.** The supply coverage for Germany and Belgium must stay `partial` until they are quantified.
- **No rows were added for new plants inside counted countries.** These are CCR's TeO2 (Canada) and Kamoa/Lualaba (no Te on site).

**Other signals (not supply)**
- USGS MCS 2026, footnote 8, lists Australia, Belgium, Chile, Germany, India, Indonesia, the Republic of Korea and the Philippines as countries that "may have produced" refined Te (S0001).
- In 2021–24, 14% of US Te imports came from the Philippines and 5% from Germany (S0001).

**Plans that are not production**
- Adani Kutch: 2017 environmental-clearance design (S4619).
- Hindalco: Cu2Te pilot (S4614).
- PRM: 20 t/y Te design (S4648).

## Countries with no public evidence

- **Not reached in this pass**, so these are open questions, not findings of "no Te" (gap IDs G461–G489): Argentina, Armenia, Australia, Austria, Brazil, Finland, Georgia, Italy, Laos, Mongolia, Myanmar, Namibia, North Korea, Norway, Oman, Papua New Guinea, Saudi Arabia, Serbia, Slovakia, Sweden (Rönnskär re-audit), Taiwan, Thailand, Turkey, UAE, Uzbekistan (re-audit), Vietnam, Zimbabwe, South Africa (PGM refineries), and China (province audit).
- **Searched, but no Te product found:**
  - Iran: Te R&D only.
  - Zambia: Mopani slime handling unknown.
  - DR Congo: no electrorefining.
  - Chile: PRM Te not named.
  - Kazakhstan: Zhezkazgan and Balkhash.

## Open questions and gaps

**New gaps (G461–G503)**
- **G461–G489:** one per country not assessed (see above).
- **G490:** Bulgaria. USGS gives 1 t; BGS gave 3 t/y; the plant attribution conflicts.
- **G491:** Atlantic Copper Cu2Te tonnage and buyer. The 2025 slime figure also conflicts: 88 t in the press vs 816–939 t in the company's EMAS statements.
- **G492:** Kazzinc Te concentrate. Is it still produced, how much, and who buys it?
- **G493:** Kamoa-Kakula anodes. Which refineries receive them? This is a high-impact question: the Te-bearing material is large.
- **G494:** PRM Te circuit and any link to LS MnM.
- **G495:** Amarillo (R0003). Status conflict, and the Mexican recipient is unknown.
- **G496:** Korea. USGS MCS 2026 gives no Korea figure. **Check what the counted Korea row in WP4a supply rests on.**
- **G497:** Zambian smelters (Kansanshi, Chambishi, KCM) and Mopani slime handling.
- **G498:** DRC SX-EW list, Gécamines, and the destination of Lualaba blister.
- **G499:** NICICO Te product and capacities.
- **G500:** Amman PMR (R0046), not re-researched.
- **G501:** La Oroya.
- **G502:** Chile's other smelters (Altonorte, Chagres, ENAMI).
- **G503:** Has Hindalco's Cu2Te pilot been commissioned?

**Updated existing gaps**
- **G403:** closed.
- **G404:** partly closed; tonnage still open.
- **G406:** still open; Korea cross-referenced to G496.
- **G407:** partly closed.
- **G408:** partly closed.
- **G422:** partly closed.
- **G426:** partly closed.
- **G005:** partly closed; new links, no tonnages.
- **G014:** ICSG World Copper Factbook 2025 still not parsed.

**Not addressed:** G402 (Japan split) and G405 (Russia split). No new evidence was found.

**Other open items**
- **Sources from WP3 staging.** Five source IDs come from WP3 expansion staging rather than the register: S3109, S3110, S3133, S3168, S3193. They were reused to avoid duplicate URLs and now resolve through `WP3_primary_supply_v2`.
- **Sources without URLs.** S4650 (Glencore FY2025 production report) and S4651 (Engineering News, PASAR sale) have no URL captured. Verify them before release.
- **Secondary sources (grade C–D).** These are used only for context or conflicts: sulphuric-acid.com (Kamoa Q1 2026 output), El Ciudadano (PRM design), Wikipedia (Mopani capacity, Met-Mex) and trade directories.
- **Review.** An independent fact-check of 24 items was completed on 9 December 2026 (`08_reviews/WP4a_factcheck.md`): 18 matched, 6 matched in part, none were contradicted. The corrections are applied in this version. R0052 confidence was lowered to B; R0204 was set to `unknown`; R0037 `te_in_slime_pct` was set to 0.7 (range 0.4–1.2%, S4640). The S4620 date and the Kamoa, Mopani and Adani wording were corrected.
