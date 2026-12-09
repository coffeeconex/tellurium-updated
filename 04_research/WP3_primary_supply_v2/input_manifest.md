# WP3 input manifest (v2 snapshot)

Complete snapshot created 2026-12-09: WP3 v1 (`WP3_primary_supply`) merged with the WP3 expansion run (SC-04), research cut-off 2026-12-09. The loader uses this folder in place of v1.

Contents: mines M0001–M0022 (v1) + M0101–M0126 (expansion) = 48; sources 51 (v1) + 112 (expansion: S3101–S3212) = 163; gaps 57 (v1 G001-series and G301–G309, with G003, G012, G303, G304 replaced by the expansion versions; G311–G355 added); supply 18 and observations 3 (v1, unchanged; the expansion added no supply rows). Memos: `WP3_memo_v1.md`, `WP3_expansion_memo.md` (Research run), `WP3_expansion_memo_pass1.md` (interrupted ordinary-search pass, kept for the record). Supporting tables from both expansion passes are suffixed `_pass1` / `_pass2`.

| input | path_or_identifier | version_or_date | owner_wp | status | impact_and_fallback |
|---|---|---|---|---|---|
| WP3 v1 data and memo | 04_research/WP3_primary_supply | 2026-12-08 | WP3 | available | Rows carried over unchanged |
| WP3 expansion output | 04_research/_staging/WP3_expansion | 2026-12-09 | WP3 | available | Merged; user checked before merge |
| WP3 expansion prompt | 02_prompts/WP3_expansion.md | v1 2026-12-09 | - | available | - |
| Master brief | 00_brief/master_brief.md | 2026-12-07 | - | partial | Section 5 not re-read in full in the expansion run |
| Scope changes | scope_changes.md (SC-01, SC-04) | 2026-12-09 | - | available | - |
| Model contract, evidence standard, data schemas | Project / 01_method | 2026-12-09 | - | available | Counting rule applied: no new supply rows |
| Definitions | 01_method/definitions.md | 2026-12-09 | - | partial | Not re-read in expansion pass 2 |
| WP4a memo | WP4a_memo_v1.md (Project) | 2026-12-08 | WP4a | partial | Not re-read in full; WP4b register used for destinations |
| WP4b refineries and supply | 04_research/WP4b_untapped_recovery | 2026-12-09 | WP4b | available | Refinery IDs for destinations; no mine_primary overlap |
| Source register | 03_sources/source_register.csv | 2026-12-09 (S0001–S4251) | all | available | Not edited; loader combines register and staged sources |
| Research report | task wf-44273225-ddba-85db-9929-3e451746e14b | 2026-12-09 | WP3 | available | Basis of expansion memo and rows M0117–M0126 |
