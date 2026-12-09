# Work-package handoffs

Use one folder per WP, with optional `_vN` snapshots. A newer folder is a complete snapshot of that WP's staged files. Keep the memo, CSVs and an input manifest there. Record each required input's path or external identifier, version/date, owner and status (available, partial, missing). Record the impact and fallback for a missing input. Historic WP0 IDs in prompts are conditional on verification against the manifest. Never recreate an unidentified observation or source from an ID alone.

| WP | Expected inputs | Canonical handoff |
|---|---|---|
| WP0 | Brief and current method | Public-data map, staged sources, observations and gaps |
| WP1 | WP0 verified register and findings | Preferred historical series, trade and indicative price evidence |
| WP2 | WP0 and available WP1 demand history | Demand drivers, buyer/capacity checks and a `WP2_cohorts.csv` installation handoff |
| WP3 | WP0 | Keyed mine and project register, candidate supply |
| WP4a | WP0, plus WP3 links where known | Keyed refinery register, existing supply and flow evidence |
| WP4b | WP4a and available WP3 results | Incremental flow estimates and keyed refinery amendments |
| WP4c | WP4a, WP4b and available WP1 prices | Route/R&D evidence and case economics |
| WP5 | WP2 cohorts and demand boundary | `WP5_retirements.csv`, recovery and external supply bridge |
| WP6 | WP0 and, when ready, WP1 trade | Legal chronology and access constraints |
| WP7 | Available WP2, WP4a, WP4c and WP5 registers | Company and relationship evidence with stable asset links |
| WP8 | Available WP1–WP7 inputs | Preferred model rows, coverage, scenarios and validation |
| WP9 | WP8 and WP1–WP7 evidence | Decisions and comprehensive client PPTX |

Stage new sources per WP. Use disjoint package IDs for new records or reserve IDs with the register owner. Reuse a verified ID for the same source. The loader combines the register and staged files without editing the tracked register. A projector model or dependent analysis may remain incomplete while independent work continues.

## Staging and snapshots on this desktop

- Expansion runs (WP3, WP4a) save to `04_research/_staging/<name>/`. The loader ignores `_staging`. Claude merges staged rows with the existing WP into a complete `_vN` snapshot.
- `WP0_framework_v2`, `WP1_history_pricing_v2`, `WP2_demand_v3` and `WP4a_refinery_map_v2` are migration snapshots (scope change SC-05). Older folders are kept for the record; the loader uses the highest version.
- Each folder holds `input_manifest.md` (format: `01_method/data_schemas.md` 10a).
