# WP4a input manifest – snapshot v3

Snapshot v3 (2026-12-09) = `WP4a_refinery_map_v2` merged with the WP4a expansion run (`04_research/_staging/WP4a_expansion`, SC-04).
- Refineries: v2's 57 rows, with 13 rows amended in place (IDs kept), plus R0201–R0211.
- Supply: v2's 11 rows, plus 96 expansion rows (F4A-001 to F4A-006).
- Sources: v2's 51 rows, plus S4601–S4653.
- Gaps: v2's 13 rows, with 7 updated in place, plus G461–G503 and updated WP4b gaps G422/G426.
- Relationships: RL4A01–RL4A11 (new file).
- Observations and memo v1: carried over unchanged.

## v2 inputs (retroactive, SC-05)

| input | path_or_identifier | version_or_date | owner_wp | status | impact_and_fallback |
|---|---|---|---|---|---|
| Master brief | 00_brief/master_brief.md | 2026-12-07 | - | available | - |
| Scope changes | 00_brief/scope_changes.md (SC-01) | 2026-12-07 | - | available | - |
| Evidence standard, definitions, schemas | 01_method/* | 2026-12-07/08 | - | available | Pre-dates model_contract (SC-02/03); see SC-05 |
| WP0 memo and data | 04_research/WP0_framework | 2026-12-08 | WP0 | available | - |
| WP3 mines | 04_research/WP3_primary_supply | 2026-12-08 | WP3 | missing | Ran in parallel; mine-refinery links not made |
| Flow IDs, access/eligibility evidence (model contract) | - | - | WP4a | partial | Added for expansion flows F4A-001 to F4A-006; v2 rows still lack them (WP8) |

## Expansion inputs
| input | path_or_identifier | version_or_date | owner_wp | status | impact_and_fallback |
|---|---|---|---|---|---|
| Master brief | Project `master_brief.md` (section 6) | as received | – | available | Scope for smelter and refinery coverage |
| Scope changes | Project `scope_changes.md` (SC-04) | 2026-12-09 | – | available | Requires global coverage and a gap for each country not assessed |
| Model contract | Project `model_contract.md` | current | WP8 | available | Count-once rule; blank cells mean unknown |
| Evidence standard | Project `evidence_standard.md` | current | – | available | Value types and confidence grades |
| Definitions | Project `definitions.md` | current | – | available | Stage codes (REF/INT) |
| Data schemas | Project `data_schemas.md` | current | – | available | CSV layouts, including the extended supply columns |
| WP4a memo v1 | Project `WP4a_memo_v1.md` | v1 | WP4a | partial | Not reread in full; register CSV and gap log used instead |
| WP4b memo v1 | Project `WP4b_memo_v1.md` | v1 | WP4b | partial | Not reread in full; register CSV, supply CSV and gap log used instead |
| WP3 expansion memo | `04_research\_staging\WP3_expansion\WP3_expansion_memo.md` | staged 2026-12-09 | WP3 | partial | Not reread; WP3 mines, concentrate-destination and source CSVs used instead |
| Refinery register | `04_research\WP4b_untapped_recovery\WP4b_refineries.csv` | mtime 2026-12-09 10:34 UTC | WP4a/WP4b | available | 62 rows (R0001–R0057, R0101–R0105); none repeated; 13 amended with IDs kept |
| 2025 supply | `04_research\WP4a_refinery_map_v2\WP4a_supply.csv` | v2 | WP4a | available | Defines the countries already counted; Sweden (Kankberg) taken as counted per the prompt, although its row is not in this file |
| 2026–2035 supply forecast | `04_research\WP4b_untapped_recovery\WP4b_supply.csv` | v1 | WP4b | available | Checked: no rows for Bulgaria, Germany, Belgium, Spain, Philippines or Kazakhstan |
| WP3 mines (staging) | `04_research\_staging\WP3_expansion\WP3_mines.csv` | staged 2026-12-09 | WP3 | available | Context only |
| WP3 concentrate destinations | `04_research\_staging\WP3_expansion\supporting_concentrate_destinations.csv`; `..._pass2.csv` | staged 2026-12-09 | WP3 | available | Leads for Kamoa-Kakula, Amman, Murgul/Cayeli, NICICO and Palabora |
| WP3 sources (staging) | `04_research\_staging\WP3_expansion\WP3_sources.csv` | staged 2026-12-09 | WP3 | available | S3109, S3110, S3133, S3168 and S3193 reused; now resolved by WP3_primary_supply_v2 |
| Source register | `03_sources\source_register.csv` | mtime 2026-12-09 10:37 UTC (S0001–S4251) | all | available | Registered IDs reused where the URL matches; new IDs S4601–S4653 |
| Gap log | `05_data\clean\gaps.csv`; WP4a and WP4b gap CSVs | 2026-12-09 | all | available | New IDs G461–G503; existing IDs kept for updated rows |
| Public research pass | Research report "Global Copper Smelter and Refinery Register: Tellurium Producers Outside Counted Countries" | 2026-12-09 | WP4a | partial | 29 countries not reached (G461–G489); the ICSG Factbook 2025 was not parsed (G014) |
| ICSG World Copper Factbook 2025 | icsg.org download page | 2025-10 | – | missing | No ICSG smelter/refinery tables; plant lists come from company sources and USGS |
