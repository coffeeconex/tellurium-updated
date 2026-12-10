# Data schemas

Every work package returns its data as CSV in these layouts, so the Code pipeline can merge them without manual cleanup. Column names are exact (lower-case, underscores). Leave a cell empty if unknown – never write "n/a" in a numeric column. The same layouts are the tabs of `06_model/Tellurium_Model.xlsx`.

Shared controlled values:
- `value_type`: reported | derived | estimate | assumption | illustrative
- `confidence`: A | B | C | D
- `scenario`: actual | low | base | high (use `actual` for history)
- `stage`: RES | ORE | CON | SLM | TRC | ERC | INT | REF | HPT | SEC (see `definitions.md`)
- `te_basis`: contained | gross
- `source_ids`: one or more IDs from the source register, separated by `;`

## 1. sources (`03_sources/source_register.csv`)
`source_id, title, publisher, author, publication_date, url, source_type, default_grade, paywalled, access_date, local_file, notes`
- `source_id`: S0001, S0002 … (never reused).
- `source_type`: gov_stats | customs | geological_survey | company_filing | technical_report | company_presentation | agency_report | peer_reviewed | trade_press | conference | patent | regulation | other

## 2. observations (general-purpose facts, mostly WP0, WP1)
`obs_id, wp, stage, metric, entity, country, region, year, scenario, value, value_low, value_high, unit, te_basis, product_form, purity, value_type, source_ids, page_ref, confidence, notes`
- `metric` examples: production, consumption, exports, imports, reserves, capacity, inventory.

## 3. mines (WP3)
`asset_id, name, owner, operator, country, location, status, deposit_type, principal_commodities, te_minerals, te_grade_ppm, resource_code, resource_category, resource_mt, contained_te_t, ore_capacity_mtpa, te_fate, te_production_t, te_production_year, mine_life_end, recovery_upside, value_type, source_ids, confidence, notes`
- `asset_id`: M0001 …
- `status`: operating | care_maintenance | historical | development | exploration
- `te_fate`: recovered_on_site | sold_in_concentrate | stockpiled | discarded | unknown

## 4. refineries (WP4)
`refinery_id, name, owner, operator, country, city, process_route, cu_refining_capacity_kt, cu_cathode_output_kt, output_year, anode_slime_t, te_in_slime_pct, contained_te_t, te_recovery_status, te_product, te_capacity_t, te_output_t, te_output_year, se_recovery, pm_circuit, slimes_destination, value_type, source_ids, confidence, notes`
- `refinery_id`: R0001 …
- `process_route`: electrorefining | sx_ew | both
- `te_recovery_status`: refined_metal | intermediate_only | none | partial | unknown
- `slimes_destination`: in_house | sold_third_party | exported | unknown (name the buyer in notes if known)

## 5. demand (WP2, WP8)
`year, scenario, application, region, product_form, purity, te_t, intensity_value, intensity_unit, driver_value, driver_unit, value_type, source_ids, confidence, notes`
- `application`: cdte_pv | thermoelectric | metallurgical | rubber_chemical | semiconductor_ir | phase_change_memory | other_emerging | other
- Example driver: driver_value = 20, driver_unit = GW_cdte_modules; intensity_value = t/GW.

## 6. supply (WP3–WP5, WP8)
`year, scenario, supply_source, country, region, asset_id, capacity_t, output_t, probability_class, value_type, source_ids, confidence, notes`
- `supply_source`: mine_primary | cu_refinery_existing | cu_refinery_new_circuit | other_byproduct | tailings_waste | recycling_new_scrap | recycling_eol | other
- `probability_class`: operating | committed | probable | possible | speculative
- `asset_id`: an M…, R… or C… (recycler) ID where applicable.

## 7. prices (WP1, WP8)
`date, period, price, currency, unit, product, purity, location_basis, price_type, source_ids, confidence, notes`
- `period`: day | week | month | quarter | year
- `price_type`: quote | annual_average | customs_unit_value | filing_reference | forecast_low | forecast_base | forecast_high

## 8. participants (WP7)
`company_id, name, hq_country, roles, assets, te_activity, est_te_volume_t, listed_exchange, status, source_ids, notes`
- `roles` (`;`-separated): miner | smelter | cu_refiner | te_refiner | hpt_producer | compound_producer | consumer | recycler | trader | technology_provider | engineering | financier | government_program

## 9. policy (WP6)
`jurisdiction, instrument, date, te_listed, measure, status, source_ids, notes`
- `te_listed`: yes | no | partial | unclear

## 10. gaps (all WPs)
`gap_id, wp, description, impact, workaround, status`
- `impact`: high | medium | low; `status`: open | partly_closed | closed

## 10a. Input manifest (every WP folder)

Each WP folder contains `input_manifest.md` (not a CSV, so the loader ignores it) with one table:

| input | path_or_identifier | version_or_date | owner_wp | status | impact_and_fallback |
|---|---|---|---|---|---|

`status`: available | partial | missing. Record every input the prompt names, plus any other file relied on.

## 10b. Supporting tables

Tables with no layout in this document are saved as `supporting_<name>.csv` (or kept in the memo). A file named `WPx_<name>.csv` must match a documented layout, or the loader rejects it.

## 11. Integrated model input extensions

Earlier WP CSVs may omit these new columns. WP8 stages its reviewed, canonical rows in `WP8_demand.csv` and `WP8_supply.csv`. Earlier CSVs remain candidate evidence. Use numerals with a decimal point and no thousands separators.

- Append to **demand**: `demand_id, match_key, qualification, access, page_ref, gap_id`.
- Append to **supply**: `flow_id, stage, count_in_balance, product_form, purity, qualification, access, match_key, feed_origin, page_ref, gap_id`.
- Append to **prices**: `value_type, page_ref, gap_id`.
- `demand_id` and a counted `flow_id` must be unique per year and scenario on their respective sides. For intermediate/repeated flows use `count_in_balance=no`. For first saleable supply use `yes` and stage `REF`, `HPT` or `SEC`. Input volumes always use contained Te.
- `qualification` is `eligible`, `ineligible` or `unknown`. `access` is `merchant`, `captive`, `restricted` or `unknown`. An affirmative match requires form, purity and demonstrated access. Match keys identify mutually exclusive allocations by specification and market. See the model contract.
- `scenario` also accepts explicit `stress_...` labels in lower case with underscores. Use source-linked assumptions and paired rows for baseline comparisons.

### coverage (WP8)

`year, scenario, side, coverage_status, source_ids, gap_id, notes`

`side` is `demand` or `supply`. Use `complete` only for a reconciled market total with supporting evidence and a reconciliation note. Use `partial` or `unknown` otherwise. Under SC-07 the Balance tab publishes totals and differences for both `complete` and `partial` cells, with `balance_status` (complete / partial / unknown) on every row; partial totals cover the identified market only. Unknown cells stay blank.

Balance outputs also carry the merchant view (SC-06): `captive_supply_t` (counted supply with `access = captive`), `merchant_demand_t` and `merchant_supply_t` (each side minus captive supply). The merchant surplus/deficit equals `balance_t` by construction.

### WP8 decisions (step 2a → 2b)

`04_research/WP8_integration/supporting_decisions.csv`: `rule_id, action, side, match_field, match_value, years, scenarios, value, set_field, set_value, value_type, source_ids, confidence, notes`. Actions: set, exclude, fill, add, scale, copy_scenario, coverage. `05_data/scripts/wp8_build.py` applies them in order to the candidate rows (each WP's latest `WPx_supply.csv`, never WP8's own output) and writes WP8_demand, WP8_supply, WP8_coverage, `supporting_demand_history.csv` (end-use history for exhibits only; columns year, application, te_t, te_t_low, te_t_high, share_pct, refined_output_basis, share_obs_ids, source_ids, value_type, confidence, notes) and `supporting_build_report.md`. Its docstring defines each action.

### Gap-fill findings (staging)

External targeted searches save to `04_research/_staging/WP8_gapfill/` as `gapfill_findings.csv`: `finding_id, prompt_id, topic, entity, country, year, metric, value, value_low, value_high, unit, te_basis, product_form, purity, value_type, source_title, publisher, publication_date, url, page_or_table, quote_or_locator, confidence, notes`. One row per number; one source per row. Claude converts accepted rows into observations/supply/demand with source IDs from S8501 upward.

### assumptions (WP8 and earlier WPs)

`assumption_id, wp, category, parameter, scenario, year, value, unit, value_type, basis, source_ids, confidence, date_set, notes`

Use distinct IDs and provide the basis or explain why the assumption could not be set. Driver inputs and categorical levers can coexist in this log.

### Specialist outputs

| File suffix | Fields |
|---|---|
| case_studies | `case, parameter, low, base, high, unit, value_type, basis, source_ids` |
| technology | `technology, developer, maturity, te_relevance, source_ids` |
| opportunity_scores | `opportunity, criterion, weight, score, rationale, source_ids` |
| relationships | `relationship_id, supplier, buyer, product, agreement, binding, volume_t, qualification, evidence_date, source_ids, notes` |

Custom evidence tables can be kept in the memo or stored under a filename that does not begin with the WP prefix. Use blank numeric fields and an explanatory note for incomplete records. Every staged directory can be loaded with missing or header-only files. A supplied but malformed CSV, inconsistent key or broken source reference needs correction.

### Recycling cohorts and conversion steps

| File | Fields |
|---|---|
| WP2_cohorts.csv | `cohort_id, scenario, install_year, region, installed_gw, te_t_per_gw, value_type, source_ids, page_ref, gap_id, notes` |
| WP5_retirements.csv | `cohort_id, year, scenario, retired_gw, collection_fraction, recovery_fraction, value_type, source_ids, page_ref, gap_id, notes` |
| WP8_conversions.csv | `year, scenario, flow_id, step, from_stage, to_stage, input_t, output_t, loss_t, diverted_t, count_in_balance, value_type, source_ids, page_ref, gap_id, notes` |

Use unique cohort IDs. Reuse an actual cohort across forecast scenarios by referencing its ID. Give projected cohorts distinct IDs. Use fractions from 0 to 1. The cohort check computes tonnes in retired modules and potential recovery when those inputs exist. Independent evidence of marketability and external availability is required to include recycling in supply. The loader accepts a missing WP2 cohort reference and marks the comparison incomplete.

Use positive integer conversion steps in flow order. All masses are tonnes of contained Te. `diverted_t` is material leaving this flow for another stream or inventory. Where a split exists, document the recipient ID and use a distinct flow for the branch. Supply must use the same ID and stage as the counted step. A conversion residual or inconsistent link is flagged, and missing measurements leave a blank residual. Keep these checks separate from the aggregate market balance and resolve or disclose material residuals before release.

### Editable scenario assumptions

| File | Fields |
|---|---|
| WP8_scenario_levers.csv | `lever_id, parameter, baseline, trial, unit, value_type, source_ids, page_ref, gap_id, notes` |
| WP8_scenario_links.csv | `lever_id, year, scenario, side, row_id` |

Use a positive numeric baseline and an optional nonnegative trial in the same units. A lever can scale only a row it was explicitly linked to by `demand_id` or counted `flow_id`. Use this method only when proportional scaling is justified. Multiple linked levers multiply their trial-to-baseline ratios. For nonlinear, capacity-capped or eligibility-changing effects, stage a separately reviewed stress case. Do not link actuals. Blank levers or staged quantities leave affected totals blank. The generated workbook's `Live_Scenarios` sheet recalculates when edited in Excel. The `Balance`, `Eligibility`, charts and CSV exports reflect reviewed staged inputs. Promotion of a live scenario to those outputs requires review and staging.
