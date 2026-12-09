# WP7 input manifest

Run date 2026-12-09. Research cut-off 2026-12-09.

| input | path_or_identifier | version_or_date | owner_wp | status | impact_and_fallback |
|---|---|---|---|---|---|
| Master brief | Project `master_brief.md` | frozen as received | – | available | Sections 12–13 read |
| Scope changes | Project `scope_changes.md` (SC-01 to SC-06) | 2026-12-09 | – | available | SC-06 captive/merchant rule applied to RL7004 |
| Model contract | Project `model_contract.md` | 2026-12-09 | – | available | WP7 owns company/relationship register |
| Evidence standard | Project `evidence_standard.md` | 2026-12-09 | – | available | Applied |
| Data schemas | Project `data_schemas.md` | 2026-12-09 | – | available | participants, relationships, technology, sources, gaps layouts used |
| WP7 prompt | `02_prompts\WP7_participants_technology.md` | v3, 2026-12-09 | – | available | – |
| Participants (existing) | `05_data\clean\participants.csv` | mtime 2026-12-09 | WP2/WP4c/WP5 | available | 36 rows kept with IDs; 3 duplicate pairs flagged |
| Refinery register | `05_data\clean\refineries.csv` | mtime 2026-12-09 (73 rows) | WP4a | available | Used as asset/owner crosswalk; R0055 aggregate not linked |
| Mine register | `05_data\clean\mines.csv` | mtime 2026-12-09 (48 rows) | WP3 | available | Crosswalk; 10 owner-less rows not linked (G712) |
| WP4c technology | `04_research\WP4c_augmentation\WP4c_technology.csv` | 2026-12-09 (16 rows) | WP4c | available | Reused by reference, not repeated |
| Relationships (existing) | `05_data\clean\relationships.csv` (RL4A01–RL4A11) | 2026-12-09 | WP4a | available | Not repeated; RL7006 refreshes RL4A09 |
| Gap log | `05_data\clean\gaps.csv` | mtime 2026-12-09 (188 rows) | all | available | 12 earlier gaps updated, IDs kept |
| Source register | `03_sources\source_register.csv` and merged `05_data\clean\sources.csv` | 2026-12-09 | – | available | Registered IDs reused (S0001, S0046, S0067, S0088, S2508, S2517, S3010, S4214, S4426, S5001 etc.); new S7001–S7048 |
| WP2, WP3 (+expansion), WP4a (+expansion), WP4b, WP4c, WP5 memos | Project docs | v1/v2 | WP2–WP5 | partial | Not re-read in full; their content was used through the clean registers and gap log. Fallback: register values carried as-is, flagged "not re-verified" |
| WP6 memo | Project `WP6_memo_v2.md` | added to Project during this run | WP6 | partial | Not read before research launch (no WP6 folder in Tellurium_2035 at start). Chinese licensing status and policy deferred to WP6 (G713) |
| Handoff manifests of upstream WPs | `04_research\*\input_manifest.md` | various | upstream | partial | Not individually re-checked; clean files used as the handoff |
| Web research report | Claude research task wf-07338e26 | 2026-12-09 | WP7 | available | Primary evidence for new rows |
