# WP3 expansion input manifest

Two passes on 2026-12-09 (research cut-off 2026-12-09): pass 1 ordinary web search (memo kept as `WP3_expansion_memo_pass1.md`); pass 2 Research run (memo `WP3_expansion_memo.md`). CSVs merge both passes: M0101–M0116 and S3101–S3146 from pass 1, M0117–M0126 and S3147–S3212 from pass 2; gaps G311–G346 (pass 1, 21 updated in pass 2) and G347–G355 (pass 2).

| input | path_or_identifier | version_or_date | owner_wp | status | impact_and_fallback |
|---|---|---|---|---|---|
| WP3 expansion prompt | 02_prompts/WP3_expansion.md (as given in chat) | v1 2026-12-09 | - | available | - |
| Master brief | 00_brief/master_brief.md | 2026-12-07 | - | partial | Section 5 not re-read in full; scope taken from prompt and SC-04 |
| Scope changes | scope_changes.md (Project; SC-04) | 2026-12-09 | - | available | - |
| Model contract | model_contract.md (Project) | 2026-12-09 | - | available | Counting rule applied: no supply rows |
| Evidence standard | evidence_standard.md (Project) | 2026-12-09 | - | available | - |
| Definitions | 01_method/definitions.md | 2026-12-09 | - | partial | Not re-read in pass 2; controlled values taken from data_schemas.md |
| Data schemas | data_schemas.md (Project) | 2026-12-09 | - | available | - |
| WP3 v1 memo | WP3_memo_v1.md (Project) | 2026-12-08 | WP3 | available | M0001–M0022 not repeated |
| WP3 v1 mines | 04_research/WP3_primary_supply/WP3_mines.csv | 2026-12-08 | WP3 | available | Read via v1 memo table; not edited |
| WP3 v1 supply | 04_research/WP3_primary_supply/WP3_supply.csv | 2026-12-08 | WP3 | available | Kankberg already has rows; no new row added |
| WP4a memo | WP4a_memo_v1.md (Project) | 2026-12-08 | WP4a | partial | Not re-read in full; WP4b refinery register used for destinations |
| WP4b refineries | 04_research/WP4b_untapped_recovery/WP4b_refineries.csv | 2026-12-09 | WP4b | available | Refinery IDs for destinations |
| WP4b supply | 04_research/WP4b_untapped_recovery/WP4b_supply.csv | 2026-12-09 | WP4b | available | No mine_primary overlap |
| Source register | 03_sources/source_register.csv | 2026-12-09 (S0001–S4251) | all | available | Reused S0101, S3010, S3011, S3015, S3044, S4205; not edited |
| WP3 expansion pass 1 staging | 04_research/_staging/WP3_expansion/ (all files) | 2026-12-09 | WP3 | available | Rows carried into merged CSVs; pass-1 supporting CSVs left untouched |
| Research report | task wf-44273225-ddba-85db-9929-3e451746e14b | 2026-12-09 | WP3 | available | Source of pass-2 memo and rows |
