# Scope changes to the master brief

`master_brief.md` is frozen as received. Any departure from it is recorded here, dated, and applies to every work package from that date.

## SC-01 – Public sources only (2026-12-07)

**Change:** No proprietary SFA data and no subscription price-reporting agencies will be used. All data must come from publicly accessible sources found through research.

**Affects:**
- Section 17 ("SFA research and proprietary market intelligence", "Specialist market intelligence and price reporting agencies") – replaced by public equivalents; see `01_method/public_sources_guide.md`.
- Section 10 (pricing) – price history will be built from public proxies (e.g. USGS annual prices, customs unit values, prices quoted in company filings and free press reports). All price series are labelled **indicative**, not benchmark.
- Sections 3, 8, 9 – where public data cannot support a figure (e.g. Chinese refined output, inventories, contract terms), the gap is logged and any estimate is labelled `estimate` with its method shown.

**Consequence for confidence:** Expect wider low–high ranges than a study with paid data. That is acceptable and must be stated, not hidden.


## SC-02 · Client deliverable

The client-facing report is one comprehensive PPTX, including data tables, methods, technical exhibits and sources. See the exhibit register in `07_outputs/README.md`. Working memos, data and workbook support that report.

## SC-03 · Explicit evidence and model coverage

Apply `01_method/model_contract.md` and the current CSV schemas. Record coverage at every handoff. Preserve gaps and partial totals through modelling and presentation. The public-source rule applies equally to forecasts, historical reconstruction and commercially sensitive evidence.

## SC-04 · Comprehensive global coverage (2026-12-09)

The countries named in the brief (section 1) are examples, not a closed list. WP3 and WP4 must cover every material producing country, mine, smelter and refinery worldwide, including (but not limited to) the DRC, Zambia, Kazakhstan, Indonesia, Mexico, Russia, Chile, Peru, Sweden, Ireland and Scotland. Where a country cannot be assessed from public evidence, record it as a gap rather than leaving it out silently. Applies retroactively: WP3 and WP4a receive expansion runs (`02_prompts/WP3_expansion.md`, `02_prompts/WP4a_expansion.md`).

## SC-05 · Migration of completed work to the model contract (2026-12-09)

WP0–WP4b were produced before SC-02/SC-03. Their data is kept in full and remains candidate evidence. Mechanical fixes only (no figures changed) were applied in new snapshot folders: WP0_framework_v2, WP1_history_pricing_v2, WP2_demand_v3, WP4a_refinery_map_v2. Supporting tables were renamed `supporting_*.csv`; repeated source rows were removed where the register already holds them; three WP4a observation rows had scenario 'estimate' corrected to 'actual'. Model-contract fields (flow_id, demand_id, qualification, access, coverage) are added by WP8 when it stages the canonical rows, as the contract assigns. The WP2 installation-cohort handoff is produced by WP5.

## SC-06 · Gross CdTe demand, captive recycling and the two balance views (2026-12-09)

**Decision:** WP2 CdTe demand stays **gross** (Te consumed before crediting recycled manufacturing scrap), consistent with the historical consumption series it is compared against (USGS end-use shares, Vital Materials, CNIA). Te recovered from First Solar's manufacturing scrap and end-of-life returns, refined by a third party and returned to First Solar, is therefore counted once as secondary supply (`recycling_new_scrap` F5-001 and `recycling_eol` F5-002; stage SEC; `count_in_balance = yes`; `access = captive`). Merchant end-of-life Te sold to third parties is a separate physical subflow (F5-004; `access = merchant`). Captive and merchant tonnes are never added to each other twice, and captive tonnes are never presented as commercially available.

**Consequence for the report:** every balance exhibit shows two views, labelled as such:
- **Physical balance:** gross demand vs all supply, including the captive loop. This reconciles with history (2025: 1,321 t demand vs ~1,025 t identified refined supply plus ~178 t recycling; WP5).
- **Merchant (open-market) balance:** demand net of the captive loop vs primary refined supply plus merchant secondary supply. This is the view for investment and new-entrant questions, because captive Te is not available to other buyers.

*Correction (2026-12-09, SC-08):* the captive loop is removed from both sides, so the merchant surplus or deficit is the same number as the physical one. The two views differ in market size, supply shares and the volume open to new entrants, not in tightness. Exhibits must not suggest that the deficit changes between views.

The recycling exhibits show three volumes separately: theoretically recyclable, realistically recovered (mostly captive) and commercially available (merchant). The captive loop's size (~170 t/yr new scrap, 2025, range 120–230 t) is an estimate not confirmed by company disclosure (G510) and must carry that caveat wherever it appears.

**Affects:** WP2 (no change to figures), WP5 (supply rows split captive/merchant), WP8 (balance, eligibility, stress case on loop recovery), WP9 and the exhibit register (Recycling, Balance and sensitivity, Commercial decision). **Reversal rule:** if WP2 is ever restated net of scrap, set F5-001 to `count_in_balance = no` and reduce CdTe demand by the same tonnes – never both.


## SC-07 · Partial and complete coverage both published (2026-12-09)

**Decision:** the model publishes supply, demand and balance totals where coverage is **complete** and where it is **partial**, and labels every row (`balance_status` in the Balance tab: complete / partial / unknown). Unknown stays blank. A partial total is the balance of the *identified* market only: a lower bound on each side, not a market total.

**Consequence for the report:** every exhibit that shows a total, surplus, deficit, share or market size states its coverage status in the title, legend or footnote (e.g. "identified supply; excludes unquantified producers in Germany, Belgium, the US (Cu2Te) and Korea – G703"). The appendix lists, for each year and scenario, what is missing from partial cells. A cell is marked complete only through a WP8 coverage decision with sources and a reconciliation note.

**Affects:** model_contract.md, data_schemas.md, merge_load.py/model_checks.py (totals for partial cells), WP8, WP9, exhibit register.

## SC-08 · WP8 integration decisions (2026-12-09)

1. **WP8 runs in steps:** 1 refresh (done), 1b targeted gap-fill searches (`02_prompts/WP8_gapfill_prompts.md`), 2a judgement (Research chat), 2b build (`05_data/scripts/wp8_build.py` from `supporting_decisions.csv`), 3 review. Canonical model rows are generated by script, not written by hand.
2. **SC-06 wording corrected:** physical and merchant balances have the same surplus/deficit; they differ in volumes and shares (see SC-06).
3. **Korea Zinc Crucible** (110 t/yr announced from 2030): not base supply. Included in high at 50% risk (55 t/yr) and in the stress case `stress_crucible_full` at 110 t/yr.
4. **CdTe intensity (G708):** WP2's gross intensity path (58 t/GW 2025 → 47 t/GW 2030 → 38 t/GW 2035, `WP2_assumptions`) stands for base; `stress_low_cdte_intensity` scales CdTe demand to about two-thirds of that path. *(Corrected 2026-12-10: an earlier wording said a flat 60 t/GW; 60 is only the derived 2024 value. See SC-09 item 5.)*
5. **Unquantified producers (G703):** confirmed producers with no public tonnage (Germany, Belgium, US Cu2Te, Korea, Japan's Onahama split) stay as counted rows with blank values, so their cells are partial (SC-07), unless the gap-fill or 2a supplies a sourced estimate.
6. **Speculative supply** never enters low/base/high.
7. **History 2010–2024 (supply):** one line per country from WP1's observations (WP1's preferred series for China and the world; Sweden from WP3's Kankberg actuals), plus a derived "other countries" line up to WP1's preferred world total. Where WP1 holds several values for a country-year (USGS revisions), the build takes WP1's preferred or latest-revision value, then the best grade, then document over snippet, and flags remaining ties for WP8 2a. 2010–2012 world totals are ranges only, so those years carry the identified country lines and partial coverage.
8. **History 2010–2023 (demand):** no independent consumption series exists in the research. A reconstruction (identified refined output × USGS end-use shares; world range for 2010–2012) is kept in `supporting_demand_history.csv` for end-use history exhibits only. It is **not** model demand, because a balance against demand built from production would be ~0 by construction. The historical balance stays blank until an independent series is sourced (gap-fill P1).

## SC-09 · WP8 gap-fill results and decisions (2026-12-10)

1. **Gap-fill evidence enters as WP8 rows.** `05_data/scripts/gapfill_merge.py` reviews every staged row (Perplexity P1–P3, P5, the value-chain files) and writes the accepted ones as `WP8_observations`, `WP8_sources` (S8501–S8502 for USGS MCS 2010 and 2018, S8504+ new), `WP8_refineries`, `WP8_mines`, `WP8_participants`, `WP8_relationships` and `WP8_gaps`. Every input row and its decision (accept, duplicate, covered, reject, relabel-reject) with the reason is in `supporting_gapfill_review.csv`. USGS MCS tables 2010–2026 enter from the PDFs in `03_sources/raw/`, checked against P5.
2. **Capacity is never production.** External rows that record capacity, plans, county totals or trade as company or country production are rejected or relabelled (G851). Where a capacity figure is kept it carries "CAPACITY - not output" in its notes. **The report must label production and capacity explicitly wherever both appear, and explain any place where a public source presents capacity as output** (exhibit register rule).
3. **Refinery status changes (user decision for R0045 and R0051):** R0011 Korea Zinc Onsan → refined_metal; R0021 Xiangguang → refined_metal; R0022 Dongying Fangyuan, R0042 Kutch, R0045 PT Freeport Manyar, R0003 Asarco Amarillo → intermediate_only; R0020 Zhuzhou, R0051 Southern Copper Ilo, R0204 Kazzinc → partial. Status changes change no supply tonnage. The loader lets WP8 amend refinery and mine rows for this.
4. **Korea supply line (user decisions 2026-12-10, revised after WP8 2a):** `F8-KOREA_ZINC` (R0011). WP8 2a found company-reported production: 133 t (2022, 2022 Sustainability Report, S8001), 176 t (2023, Company Profile 2024, S8003) and 215 t (2024, 2025 Company Profile and CEO letter, S8002/S8004), all grade B. Actuals use these; 2025 carries 215 t (estimate, G853). Forecast 2026–2035: low 175 t (2022–24 average), base 215 t (latest reported, held flat as for other operating plants), high 215 t (no public evidence of more; USGS capacity 200 t is below 2024 output). This replaces the earlier 100/150/200 t range, which was based on the company's rounded "100–200 t a year" statement. USGS MCS 2026 footnote 8 names the Republic of Korea among countries it cannot estimate, so the line is additional to the USGS world total. Stress case `stress_korea_excluded` shows the USGS-only view; Excel lever `L-KOREA` (baseline 215 t) rescales the base line live. Evidence and sensitivity: `supporting_korea_evidence.csv` (K01–K15), `supporting_korea_sensitivity.csv` (`05_data/scripts/korea_section.py`). **The report carries a dedicated Korea section.** Crucible (SC-08 item 3) stays separate.
5. **CdTe intensity reopened and kept.** The new values (DOE 36 t/GW; NREL 49 t/GW at 3 µm and 19% efficiency) are deposited-film content. At 77–79% material utilisation they equal about 46–63 t/GW gross, which matches WP2's gross path. Base keeps WP2's path; the low-intensity stress case covers the content-basis view.
6. **2022 demand anchor:** world consumption 851.2 t by end use (Chinese supply-demand study, B) enters as 2022 actual demand (D15–D20), the only independent world consumption figure found. Other historical years stay blank (G852).
7. **Rejected external errors:** value-chain country "production" for 2025 that is USGS 2026 capacity; US trade rows labelled production; Hunan Silver 320 t (county total); Jiangxi 55 t (D, superseded by 148 t, B). Vital's 600 t group figure is kept as an observation only, not added to supply (overlaps smelter output).
8. **High-case end-of-life recycling 2035 (user decision 2026-12-10):** WP5's high 2035 end-of-life rows are speculative, so D02 removed them and the high case had less recycling than base. They are reclassed possible and risked at 50% (D46–D49), as WP8 2a did for L4 (D28–D29).

## SC-10 · Report design and remaining research (2026-12-10)

1. **Benchmark.** SFA's *High-Level Market Document: Scandium* (281 pages) is the benchmark for scope, analytical depth, method and presentation only. No scandium data, assumptions or findings enter the tellurium research. Its conventions are adopted in the exhibit register (report design).
2. **No client implications chapter.** The benchmark's sponsor-specific chapter is not reproduced. The decision content is the commercial opportunity assessment (brief section 14) and the conclusions (section 16).
3. **Beyond the benchmark.** All tellurium research that the benchmark has no equivalent for stays in the report: the four refinery augmentation cases and untapped recovery (WP4b–c), captive and merchant recycling (SC-06), the Korea Zinc section, production against capacity (SC-09), export controls and policy (WP6), and the stress cases.
4. **WP8b – grade, purity and company profiles.** A research run before WP9 (`02_prompts/WP8b_grade_purity_profiles.md`) covers product grades and purity, five company profiles (First Solar, Boliden Kankberg, Korea Zinc, 5N Plus, Jiangxi Copper; Vital Materials if the evidence shows it matters more), property and substitute tables, and published forecasts. ID ranges: sources S8801–S8999, gaps G861–G899, observations from O88001. Claude turns the grade tables into model rules (high-purity balance).
5. **WP9 v4** runs after WP8b and delivers the opportunity scores, an attractiveness scorecard, conditions for proceeding, conclusions, a price-path check and key messages. Claude writes the report storyline and drafts the report.

## SC-11 · WP8b results in the model (2026-12-10)

1. **WP8b loaded** (`04_research/WP8b_grade_profiles/`): 152 observations, 60 sources (S8801+), 26 gap rows (14 new, G861–G874; existing descriptions kept), grade, profile, milestone, property, substitute and published-forecast tables.
2. **Captive loop kept, with a stress case.** First Solar discloses 7% recycled semiconductor input, implying about 42–55 t of recycled tellurium, against WP5's 170–178 t loop. WP5's figure follows from the gap between gross intensity (~60 t/GW) and deposited content (49 t/GW), and internal recirculation may not count as recycled content, but this is unconfirmed (G510). Base keeps WP5; new stress case `stress_captive_low` sets the loop to 50 t (D50–D51). Base 2030 falls from +204 t to +91 t; 2026–27 turn to deficit (−72, −135 t). The report shows this beside the Korea sensitivity.
3. **Grade and purity.** Demand by grade = model demand × WP8b's share of each use bought at each grade (`supporting_grade_demand_by_grade.csv`): about 88% of 2025 demand needs 5N or better. No producer reports output by grade, so supply is shown by the highest grade each line is evidenced to make (`supporting_grade_supply_2025.csv`): capability, not output. No numeric high-purity balance is computed; the report presents the demand by grade, the capability evidence and WP8b's reasoning (5N not scarce in China; 6N–7N tight; ex-China 5N+ conversion is the gap). Script: `05_data/scripts/grade_section.py`.

## SC-12 · WP9 results, prices and coverage (2026-12-10)

1. **WP9 loaded** (`04_research/WP9_conclusions/`): opportunity scores, scorecard, conditions, key messages, 39 sources (S9001+), gap updates (G901+). Its balance figures agree with the model. Its save notes correct two small items (Case 2/3 margins differ by at most US$0.04m/yr; the "14–28%" surplus range came from the digest, not the brief); the report uses the model-derived shares. Before the report uses them, check: the Kennecott extension (S9010–S9011, read from snippets) and Vital's 1,000 t/yr approval (Baidu Baike, D; capacity, not output).
2. **Price paths revised (Claude decision, following WP9's price-path check).** The surplus widened after the 2a paths were set, and prices sat near Chinese full cost in past surplus years. Base now falls from US$105/kg (2026) to US$75 (2030) and US$65 from 2032; low reaches US$40 from 2031; high unchanged. All illustrative, 99.95% FOB US warehouse, real 2025 US$. The report also shows WP9's two-tier view (China domestic falling to about US$45–55/kg; ex-China at China +20–40%) as a sensitivity. Consequence (WP9): the US$75/kg incentive level for a new ex-China 4N circuit no longer holds in the base case.
3. **Coverage: what "partial" leaves out.** No cell is marked complete. The missing supply (US Cu2Te, Umicore, Aurubis, LS MnM, PASAR, India, Indonesia, Chile, Australia) has no public output, so it is not added; where capacity is known (Umicore 150 t, LS MnM 50 t, Kennecott 20 t) it bounds the gap from above. Some of it is refined in countries already counted, so not all is additional. Missing demand is small (about 4 t of emerging uses; a possible one-off 37 t US stockpile purchase). On balance the identified surplus is more likely understated than overstated by the coverage gaps; the opposite risks are the Korea Zinc level and the size of First Solar's captive loop (stress cases). `supporting_coverage_bridge.csv` lists each item for the report's coverage exhibit.
