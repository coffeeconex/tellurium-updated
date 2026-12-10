# WP9 input manifest

Date: 2026-12-10. The research run itself could not open project files; it worked from a digest written in this chat from the files below. "Read" here means read in this chat before the research run.

| input | path_or_identifier | version_or_date | owner_wp | status | impact_and_fallback |
|---|---|---|---|---|---|
| master_brief.md | 00_brief/master_brief.md | frozen brief | PM | partial | Sections 14–17 read; other sections not read. Sections 14–16 define the WP9 scope |
| scope_changes.md | Project doc | SC-01 to SC-10, 2026-12-10 | PM | available | Read in full; SC-06 to SC-10 applied |
| model_contract.md | 01_method/model_contract.md | 2026-12-10 copy | PM | available | Read in full |
| evidence_standard.md | 01_method/evidence_standard.md | folder copy | PM | available | Read in full |
| exhibit_register.md | 07_outputs/exhibit_register.md | 2026-12-10 | PM | available | Read in full |
| data_schemas.md | Project doc | 2026-12-10 | PM | available | Read in full; opportunity_scores, sources, gaps and 10a layouts followed |
| WP9 prompt | 02_prompts/WP9_opportunities_conclusions.md | v4, 2026-12-10 | PM | available | Same text as the pasted prompt |
| WP0_memo_v1.md | 04_research/WP0_framework_v2 | v1 | WP0 | missing | Staged but not read; nothing in WP9 relies on it directly |
| WP1_memo_v1.md | 04_research/WP1_history_pricing_v2 | v1, cut-off 2026-12-08 | WP1 | partial | Opening summary only (first ~5 kB); price history taken from the WP8 and WP8b memos |
| WP2_memo_v2.md | 04_research/WP2_demand_v3 | v2, cut-off 2026-12-08 | WP2 | partial | Opening summary and change table only; demand figures taken from balance.csv and WP8 |
| WP3_memo_v1.md, WP3_expansion_memo.md | 04_research/WP3_primary_supply_v2 | cut-off 2026-12-08/09 | WP3 | partial | Opening summaries only; mine facts (Kankberg, Deer Horn, Curraghinalt) from those summaries and WP7/WP8b |
| WP4a_memo_v1.md | 04_research/WP4a_refinery_map_v3 | v1 | WP4a | missing | Staged but not read; refinery facts taken from the WP4a expansion memo, WP4b and WP4c |
| WP4a_expansion_memo.md | 04_research/WP4a_refinery_map_v3 | 2026-12-09 | WP4a | partial | Opening sections only (method, new and amended rows) |
| WP4b_memo_v1.md | 04_research/WP4b_untapped_recovery_v2 | cut-off 2026-12-09 | WP4b | partial | TL;DR, method and start of the untapped-refinery table only |
| WP4b_supply.csv, WP4b_refineries.csv, WP4b_observations.csv, WP4b_gaps.csv | 04_research/WP4b_untapped_recovery_v2 | 2026-12-09 | WP4b | missing | Staged but not read; figures taken from the WP4b and WP8 memos |
| WP4c_memo_v1.md | Project doc | v1 revised 2026-12-09 | WP4c | available | Read in full, including the case-study, technology and price-sensitivity annexes |
| WP4c_case_studies.csv | 04_research/WP4c_augmentation | 2026-12-09 | WP4c | available | Same rows as memo Annex B (read there); file itself staged, not re-read |
| WP5_memo_v1.md | 04_research/WP5_recycling | cut-off 2026-12-09 | WP5 | partial | Opening summary and scrap-treatment section only |
| WP6_memo_v2.md | 04_research/WP6_regulation | v2, 2026-12-09 | WP6 | partial | TL;DR and start of the China section only |
| WP7_memo_v1.md | 04_research/WP7_participants_technology | v1, cut-off 2026-12-09 | WP7 | partial | Summary and start of the value-chain map only |
| supporting_entrants.csv, supporting_financiers.csv | 04_research/WP7_participants_technology | 2026-12-09 | WP7 | available | Read in full |
| WP8_memo_v1.md | Project doc | v1 with step 2b addendum, 2026-12-10 | WP8 | available | Read in full; the addendum holds the current balance |
| WP8b_memo_v1.md | Project doc | v1, cut-off 2026-12-10 | WP8b | available | Read in full |
| balance.csv | 05_data/clean/balance.csv | build of 2026-12-10 | WP8 | available | All scenarios 2024–2035 read; memo figures checked against it |
| supply.csv, demand.csv | 05_data/clean | build of 2026-12-10 | WP8 | missing | Staged but not read; supply by source and demand by use taken from the WP8 memo (2a table, before the Korea revision) and from balance.csv totals |
| prices.csv, WP8_prices.csv | 05_data/clean; 04_research/WP8_integration | 2026-12-10 | WP1; WP8 | missing | Staged but not read; price paths taken from the WP8 memo table |
| participants.csv | 05_data/clean/participants.csv | 147 rows | WP7; WP8 | available | IDs, names, roles and activities read; company IDs in the memo come from here |
| relationships.csv | 05_data/clean/relationships.csv | RL4A01–RL8530 | WP4a; WP7; WP8 | available | Read |
| refineries.csv, mines.csv | 05_data/clean | 2026-12-10 | WP3; WP4a; WP8 | missing | Staged but not read; refinery and mine IDs taken from the memos |
| gaps.csv | 05_data/clean/gaps.csv | 233 rows | all | partial | High-impact open and partly closed gaps listed; rows updated in WP9_gaps.csv were read in full. WP8b gaps (G861–G874) are not yet in the clean file |
| sources.csv | 05_data/clean/sources.csv | 968 rows, to S8799 | all | available | Used to check that every reused source ID exists; WP8b sources (S8801–S8860) checked in WP8b_sources.csv |
| supporting_sensitivity.csv | 04_research/WP8_integration | 2026-12-10 | WP8 | available | Read in full. Computed at the earlier Korea base of 150 t (2a), not the 215 t build |
| supporting_korea_sensitivity.csv | 04_research/WP8_integration | 2026-12-10 | WP8 | missing | Staged but not read; Korea-excluded results taken from balance.csv |
| supporting_grade_demand.csv, supporting_grade_supply.csv | 04_research/WP8b_grade_profiles | 2026-12-10 | WP8b | available | Read in full |
| other WP8b supporting files | 04_research/WP8b_grade_profiles | 2026-12-10 | WP8b | missing | Company profiles, milestones, forecasts, properties and substitutes not read as files; content taken from the WP8b memo |
| eligibility.csv | 05_data/clean/eligibility.csv | 2026-12-10 | WP8 | partial | First rows read: all tonnes are unclassified, so WP9 has no documented eligibility match to use |
| New web evidence | S9001–S9040 (S9030 not used) | accessed to 2026-12-09/10 | WP9 | partial | Most items read as search snippets only; see notes column in WP9_sources.csv |
