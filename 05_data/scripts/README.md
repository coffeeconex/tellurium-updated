# Model build and validation

Requires Python and openpyxl. Run from the repository root.

```sh
python 05_data/scripts/merge_load.py . 06_model/Tellurium_Model.xlsx --validate-only
python 05_data/scripts/merge_load.py . 06_model/Tellurium_Model.xlsx 06_model/Tellurium_Model_generated.xlsx
```

The validator reads the latest staged version of each WP and merges named tables. Source IDs are checked across the tracked register and staged data. Missing inputs are permitted. Conflicting keys, invalid entered values and unresolved references fail before publication outputs are written. The source register and template are read-only. Record validation and manual evidence review in `08_reviews/`.

The build refreshes clean CSVs and working workbook tabs. Only reviewed WP8 rows feed the Balance and Eligibility tabs. Totals are published for complete and partial coverage, with `balance_status` on every row (SC-07); unknown stays blank. The Balance tab also carries the merchant view (SC-06). The workbook tracks assumptions and scenario results and is refreshed by staged CSV inputs. Edit trial assumptions in Scenario_Inputs to recalculate Live_Scenarios in Excel. Use the staged inputs to publish reviewed results. Cohort_Check and Conversion_Check expose missing inputs and residuals before publication. Workbook chart layouts are working visuals for the PPTX.

## Set-up chat routine (after each WP is saved)

1. Check the WP's files against `01_method/data_schemas.md` (Claude, set-up chat).
2. Expansion runs save to `04_research/_staging/` (ignored by the loader); Claude merges them with the existing WP into a complete `_vN` snapshot.
3. `python 05_data/scripts/merge_load.py . 06_model/Tellurium_Model.xlsx 06_model/Tellurium_Model_generated.xlsx`
4. `python 05_data/scripts/balance_candidates.py .` – un-reviewed candidate totals for WP8 (`05_data/clean/balance_candidates.csv`); not a publishable balance.
5. `annualise_demand.py` is kept for reference: it produced `WP2_demand_v3/supporting_demand_annual.csv` (removes WP2's 2024 double count, fills missing years, matches WP2's own totals).

`Tellurium_Model.xlsx` is the template (Workplan statuses are kept there). Open `Tellurium_Model_generated.xlsx` to work with the data.

## WP8 build (step 2b)

`python 05_data/scripts/wp8_build.py .` reads the candidate rows (each WP's latest `WPx_supply.csv`, never WP8's own output), WP2's annual demand, WP1's country history and preferred world series, and `04_research/WP8_integration/supporting_decisions.csv`, and writes WP8_demand, WP8_supply and WP8_coverage plus `supporting_build_report.md`. Then run `merge_load.py` as above. Re-run both whenever a decision or an input changes.
