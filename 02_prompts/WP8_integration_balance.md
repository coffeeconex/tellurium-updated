# WP8 – Integrated model: supply forecast, balance, prices and scenarios
Version: v3 · Date: 2026-12-09 · Status: run after WP1–WP7 are loaded

WP8 owns the integrated model (model contract). It runs in three steps.

## Step 1 – Refresh (set-up chat with Claude)
Ask Claude: "Refresh the model for WP8." Claude runs the loader so `05_data\clean\` holds every candidate row from WP1–WP7 and writes `balance_candidates.csv` (the un-reviewed totals by year, scenario and source line) for WP8 to start from.

## Step 2 – Research and stage the model rows (paste into a new chat in the Tellurium Research Project, Research turned on)

---
Work package WP8: Integrated supply forecast, supply–demand balance, price outlook and scenario analysis to 2035.

Covers master brief sections 8, 9, 10 (outlook) and 15. Read them in this project under  `master_brief.md`, plus `scope_changes.md`, `model_contract.md`, `evidence_standard.md` and `data_schemas.md` (section 11 in particular).

Inputs: all WP memos in the Project; in the Tellurium_2035 folder, `05_data\clean\` (demand, supply, prices, observations, refineries, mines, cohorts, retirements, participants, relationships, gaps and `balance_candidates.csv`) and `03_sources\source_register.csv`. Earlier WP rows are candidate evidence; you stage the reviewed, canonical rows. Reuse a registered source's existing ID.

## Handoff and evidence
Verify inputs against the handoff manifest. Keep unavailable numeric cells blank, log gaps, and continue independent work. Stage the canonical WP8_demand, WP8_supply and WP8_coverage CSVs plus linked assumptions. Promote WP1's preferred historical observations to model rows (scenario actual), recording the observation ID. Preserve incomplete historical, aggregate and eligibility outputs. Generate independent variants for driver and supply/access stress tests (`stress_...` scenarios), reconcile flow/coverage and compare against base in 2030 and 2035. Separate indicative price logic and economics assumptions.

Tasks:
1. Build the canonical demand and supply rows: every year 2010–2035 where supported, actual for history and low/base/high for forecasts, each with demand_id / flow_id, stage, count_in_balance, qualification, access and match_key as the contract requires. Each flow counted once; intermediates count_in_balance = no.
2. Assert coverage for every year × scenario × side (complete / partial / unknown) with the reconciliation note.
3. Explain the 2025 gap between consumption (~1,321 t) and identified supply (~1,025 t) and how the model treats it (stock draw, unreported output, recycling, overstated consumption) – never as an unexplained plug.
4. Check the supply build-up: operating / committed / probable / possible / speculative kept separate; copper-output assumptions, recovery rates, recycling and Chinese policy consistent across scenarios; no double counting (especially recycled scrap vs net CdTe intensity); missing lines (e.g. mine supply in missing years) filled or logged.
5. Scenario narratives for low, base and high, plus at least one joint tightness stress case.
6. Price outlook: illustrative low/base/high price paths to 2035, built from the balance, by-product cost-curve reasoning and historical behaviour; keep proxies, indicative paths and project price inputs separate.
7. Key question: can more copper-refinery recovery and recycling meet demand growth without significant new primary Te mines? Under which scenarios does that fail?
8. One-at-a-time sensitivities on the main levers; report the change against base at 2030 and 2035.
9. Apply SC-06 (gross CdTe demand, captive recycling). Produce both a physical balance (gross demand vs all supply incl. the captive First Solar loop, WP5 flows F5-001/F5-002) and a merchant balance (demand net of captive tonnes vs primary refined supply plus merchant secondary, WP5 F5-004), with a bridge between them for every year and scenario. Give captive-loop rows a match_key that allocates them only to First Solar CdTe demand. Stage `stress_low_scrap_recovery` (new-scrap recovery 0.65) and report its effect in 2025, 2030 and 2035. State which view each conclusion uses.

Deliver:
A. Memo with headings: Research cut-off date · Model build and coverage · Supply forecast · Supply–demand balance · Physical and merchant balances (SC-06) · The 2025 gap · Scenario narratives and stress cases · Price outlook · Can by-product and recycling keep up? · Sensitivities · Market concentration and risks · Open questions and gaps.
B. CSV (layouts in `data_schemas.md`):
   - `WP8_demand.csv`, `WP8_supply.csv` (extended columns), `WP8_coverage.csv`, `WP8_assumptions.csv` (IDs A8-xxx)
   - `WP8_prices.csv`: forecast rows, price_type forecast_low / forecast_base / forecast_high, every year 2026–2035, US$/kg with purity
   - `WP8_conversions.csv` where conversion chains are documented
   - `WP8_scenario_levers.csv` and `WP8_scenario_links.csv` for proportional live sensitivities
   - `supporting_sensitivity.csv`: variable, change_tested, balance_change_2030_t, balance_change_2035_t, price_effect_note
   - `supporting_model_changes.csv`: tab_or_file, change, reason
C. Sources: new IDs from S8001 upward.
D. Gaps: updated rows for earlier gaps you address (keep their IDs); new IDs from G801 upward.
E. `input_manifest.md` (format in `data_schemas.md` 10a).
---

### Save message (send in the same chat after the report)
```
Please do the save step now, writing to the Tellurium_2035 project folder
(C:\Users\BriannaDickey\Desktop\Tellurium_2035):
1. Create 04_research\WP8_integration\ and save the full memo, exactly as
   written, as WP8_memo_v1.md, plus input_manifest.md.
2. Save each table as plain CSV in that folder, using the data_schemas.md
   layouts exactly (header row, no code fences, empty cells for unknowns,
   numbers with a decimal point and no thousands separators):
   WP8_demand.csv, WP8_supply.csv, WP8_coverage.csv, WP8_assumptions.csv,
   WP8_prices.csv, WP8_conversions.csv, WP8_scenario_levers.csv,
   WP8_scenario_links.csv, WP8_sources.csv, WP8_gaps.csv,
   supporting_sensitivity.csv, supporting_model_changes.csv.
3. Do NOT edit 03_sources\source_register.csv, the workbook or any other file.
4. Reply with every file path and row count, the ID ranges used, and
   anything that didn't fit the layouts.
```

## Step 3 – Build and review (set-up chat with Claude, then Excel)
Tell Claude WP8 is saved. Claude validates and builds `06_model\Tellurium_Model_generated.xlsx` (Balance, Eligibility, Coverage, Cohort_Check, Conversion_Check, Live_Scenarios, charts), reports any validation errors back for correction, and applies the model changes you approve. Then review the workbook in Excel with the Claude add-in: test trial values in Scenario_Inputs (Live_Scenarios recalculates), check the Balance and Eligibility views, and note anything to change before WP9.
