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
4. **CdTe intensity (G708):** WP2's 60 t/GW gross stands for base; `stress_low_cdte_intensity` uses 40 t/GW (published range 38–60).
5. **Unquantified producers (G703):** confirmed producers with no public tonnage (Germany, Belgium, US Cu2Te, Korea, Japan's Onahama split) stay as counted rows with blank values, so their cells are partial (SC-07), unless the gap-fill or 2a supplies a sourced estimate.
6. **Speculative supply** never enters low/base/high.
7. **History 2010–2024 (supply):** one line per country from WP1's observations (WP1's preferred series for China and the world; Sweden from WP3's Kankberg actuals), plus a derived "other countries" line up to WP1's preferred world total. Where WP1 holds several values for a country-year (USGS revisions), the build takes WP1's preferred or latest-revision value, then the best grade, then document over snippet, and flags remaining ties for WP8 2a. 2010–2012 world totals are ranges only, so those years carry the identified country lines and partial coverage.
8. **History 2010–2023 (demand):** no independent consumption series exists in the research. A reconstruction (identified refined output × USGS end-use shares; world range for 2010–2012) is kept in `supporting_demand_history.csv` for end-use history exhibits only. It is **not** model demand, because a balance against demand built from production would be ~0 by construction. The historical balance stays blank until an independent series is sourced (gap-fill P1).
