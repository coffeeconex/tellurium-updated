# WP4b input manifest

Created retroactively on 2026-12-09 at migration to the model contract (SC-05). The WP ran before manifests were required.

| input | path_or_identifier | version_or_date | owner_wp | status | impact_and_fallback |
|---|---|---|---|---|---|
| Master brief | 00_brief/master_brief.md | 2026-12-07 | - | available | - |
| Scope changes | 00_brief/scope_changes.md (SC-01) | 2026-12-07 | - | available | - |
| Evidence standard, definitions, schemas | 01_method/* | 2026-12-07/08 | - | available | Pre-dates model_contract (SC-02/03); see SC-05 |
| WP4a refinery register and supply | 04_research/WP4a_refinery_map | 2026-12-09 | WP4a | available | - |
| WP3 memo | Project: WP3_memo_v1.md | 2026-12-08 | WP3 | available | - |
| WP4a expansion amendments | 04_research/WP4a_refinery_map_v3 (from _staging/WP4a_expansion) | 2026-12-09 | WP4a | available | Carried into this snapshot so the loader does not overwrite them with older WP4b values |

## Snapshot v2 (2026-12-09)

This is a mechanical carry-over; no WP4b estimate was changed. It is WP4b v1 with two sets of rows replaced by the WP4a expansion versions (in `WP4a_refinery_map_v3`), so the loader's rule that WP4b amends WP4a no longer reverts them:
- 13 refinery rows: R0003, R0005, R0032, R0036, R0037, R0039, R0040, R0042, R0045, R0049, R0051, R0052, R0055.
- 8 gap rows: G005, G403, G404, G406, G407, G408, G422, G426.

Supply, sources, observations and memo v1 are unchanged from v1. The v1 folder is kept for the record.
