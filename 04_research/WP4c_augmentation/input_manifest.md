# WP4c input manifest

| input | path_or_identifier | version_or_date | owner_wp | status | impact_and_fallback |
|---|---|---|---|---|---|
| master_brief.md | Project / 00_brief | read 2026-12-09 | PM | available | sections 6.4, 6.5, 13 scoped |
| scope_changes.md | Project / 00_brief | read 2026-12-09 | PM | available | SC-01 public only; SC-04 global |
| model_contract.md | Project / 01_method | read 2026-12-09 | PM | available | common case boundary applied |
| evidence_standard.md | Project / 01_method | read 2026-12-09 | PM | available | grades A–D applied |
| definitions.md | Project / 01_method | read 2026-12-09 | PM | available | stage codes used |
| units_and_conventions.md | Project / 01_method | read 2026-12-09 | PM | available | t contained Te; US$/kg with purity |
| data_schemas.md | Project / 01_method | read 2026-12-09 | PM | available | CSV headers followed |
| WP1_memo_v1.md | Project; 04_research/WP1_history_pricing_v2 | v1, cut-off 2026-12-08; read 2026-12-09 | WP1 | available | price bases and Kennecott capacity preference (20 t/y) checked against cases |
| WP4a_memo_v1.md | Project; 04_research/WP4a_refinery_map_v3 | v1 | WP4a | partial | not read in full; superseded for case refinery facts by the v3 register (fact-checked 2026-12-09) |
| WP4a_expansion_memo.md | Project; 04_research/WP4a_refinery_map_v3 | 2026-12-09 | WP4a | available | refinery facts and S46xx IDs reused |
| WP4b_memo_v1.md | Project; 04_research/WP4b_untapped_recovery_v2 | cut-off 2026-12-09 | WP4b | available | slime Te and route benchmarks reused |
| refineries.csv | 05_data/clean/refineries.csv; WP4a_refinery_map_v3 and WP4b_untapped_recovery_v2 refineries | rebuilt 2026-12-09 after WP4a fact-check | WP4a; WP4b | available | case IDs R0045, R0001, R0016, R0208 |
| prices.csv | 05_data/clean/prices.csv | 78 rows | WP1 | available | proxies only; case prices are assumptions |
| gaps.csv | 05_data/clean/gaps.csv | 163 rows | all | available | earlier gaps updated with original wp, description and impact kept |
| source_register.csv | 03_sources/source_register.csv | 306 rows, S0001–S4251 | PM | available | read-only; not edited |
| staged WP sources | WP0–WP4b latest *_sources.csv | latest snapshots 2026-12-09 | WP0–WP4b | available | S2504, S3053, S4610–S4621, S4614, S4616, S4648 resolve here |
| participants.csv | 05_data/clean/participants.csv | C2001–C2509 | WP2; WP7 | available | new C4401–C4412; no duplicates |
