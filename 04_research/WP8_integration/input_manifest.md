# WP8 step 2a – input manifest

Research run 2026-12-10. The research run could not open the project folder; it worked from a handoff digest prepared from the files marked below. The table is as written by the research run.

| input | path_or_identifier | version_or_date | owner_wp | status | impact_and_fallback |
|---|---|---|---|---|---|
| master_brief.md | master_brief.md | 2026-12-10 | PM | available (via handoff digest) | Requirements taken from prompt |
| scope_changes.md | scope_changes.md | 2026-12-10 | PM | available (via handoff digest) | Binding rules applied |
| model_contract.md | model_contract.md | 2026-12-10 | WP8 | available (via handoff digest) | Essentials applied |
| evidence_standard.md | evidence_standard.md | 2026-12-10 | PM | available (via handoff digest) | Grades applied |
| data_schemas.md | data_schemas.md | 2026-12-10 | WP8 | available (via handoff digest) | Headers used |
| WP memos | Project | latest | WP1–WP7 | partial | Digest figures only |
| demand, supply, prices, observations, refineries, mines, cohorts, retirements, participants, relationships, gaps | 05_data\clean\ | latest build | WP1–WP5 | missing (not readable in research run) | IDs from digest; L4 flow_id and full CdTe demand_ids unknown |
| balance_candidates.csv | 05_data\clean\ | latest build | WP8 | partial | Values from digest 4.3 |
| supporting_decisions.csv | 04_research\WP8_integration\ | latest | WP8 | available (via handoff digest) | Rewritten in full |
| WP8 gap-fill files and supporting_gapfill_review.csv | 04_research\WP8_integration\ | latest | WP8 | missing (not readable in research run) | S85xx IDs reused as given |
| supporting_build_report.md | 04_research\WP8_integration\ | latest | WP8 | available (via handoff digest) | Balances from digest 4.2 |
| supporting_korea_evidence / sensitivity | 04_research\WP8_integration\ | latest | WP8 | available (via handoff digest) | K01–K12 reviewed |
| source_register.csv | 03_sources\ | latest | PM | missing (not readable in research run) | New IDs from S8001 |
| handoff manifest | project | 2026-12-10 | PM | partial | Digest used instead |

## Added at the save step (2026-12-10)

Files read in the project folder to prepare the digest and to check the saved CSVs:

| input | path_or_identifier | version_or_date | owner_wp | status | impact_and_fallback |
|---|---|---|---|---|---|
| WP8_supply.csv, WP8_demand.csv (previous build) | 04_research\WP8_integration\ | 2026-12-10 build | WP8 | available | Gave the real L4 flow_id and CdTe demand_ids used in the rules and lever links |
| balance.csv, prices.csv, assumptions.csv, gaps.csv, sources.csv, observations.csv | 05_data\clean\ | 2026-12-10 | WP1–WP8 | available | Digest figures; source and gap IDs checked against them |
| supporting_production_preferred.csv | 04_research\WP1_history_pricing_v2\ | 2026-12-09 | WP1 | available | History world and China series |
| WP3/WP4a/WP4b/WP5 supply, WP2 annual demand | latest WP folders | 2026-12-09 | WP2–WP5 | available | Used only for a scratch dry run of the build |
| wp8_build.py, merge_load.py | 05_data\scripts\ | 2026-12-10 | WP8 | available | Rule syntax and ID checks |
| WP4b_memo_v1.md, WP5_memo_v1.md | Project | 2026-12-09 | WP4b, WP5 | available | Read in full for the digest |
| supporting_gapfill_review.csv, WP8_observations.csv, refineries, mines, cohorts, retirements, participants, relationships | 04_research\WP8_integration\, 05_data\clean\ | latest | WP3–WP8 | missing (not read) | Not needed for the rules written; no figure in the memo depends on them |
| Other WP memos (WP0–WP4a, WP4c, WP6, WP7) | Project | latest | WP0–WP7 | partial | Not re-read; their figures reached WP8 through the clean data and the two memos above |
