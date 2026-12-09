# WP5 set-up check (2026-12-09)

Schema and load check of `04_research/WP5_recycling/` before loading. This is not the independent evidence review required by evidence_standard.md §4; that review is still open.

## Checks
| Check | Result |
|---|---|
| Memo headings match WP5 prompt | Pass (all 10 headings present; research cut-off 2026-12-09 stated) |
| Project copy of `WP5_memo_v1.md` matches folder copy | Pass |
| CSV layouts match data_schemas.md | Pass after fixes below |
| Source IDs resolve (register + staged) | Pass; no S5xxx collision with register |
| Cohort keys in retirements resolve | Pass (1,569/1,569) |
| Supply: 2026–2035 × low/base/high complete | Pass (new scrap + EOL each cell) |
| Supply: counted flow_id unique per year × scenario | Pass |
| Gap IDs single-valued, resolvable | Pass after fix (3 cohort rows) |
| Loader `--validate-only` | Pass: 3,641 rows |
| Cohort_Check | 1,569 rows reconciled; EOL potentially recovered 7.6 t (2025), 23.3 t (2030 base), 60.8 t (2035 base) – matches WP5_supply within rounding |

## Fixes applied (no figures changed)
- Placeholder source IDs → registered IDs (EX-Joule2026→S2014, EX-Marwede2012→S2016, EX-FSLR10K2025→S0046, EX-5NPlus-PR2024→S0087, EX-5NPlus-AIF2025→S0088, EX-MMC-Naoshima→S4040, WP2→S2014;S0046); S5032→S0050 (duplicate); FS CRR 2025 added as S5003.
- Fleet retirement rows (no matching cohort) recomputed per cohort with the stated Weibull; fleet table kept as `supporting_retirements_fleet.csv`.
- Stable flow IDs F5-001/002/003; asset_id C5001; region World; match_key blank for WP8.
- Participant roles mapped to controlled values; e-scrap smelters split into C5006–C5009.
- Three multi-ID gap cells reduced to one ID (others moved to notes).
- Earlier gaps G011, G034, G201: original description and impact kept, WP5 finding appended to workaround, status partly_closed (same convention as the WP4c load).

## Open items for WP8 / reviewer
- Captive First Solar loop counted in balance because WP2 intensity is gross (memo, "Treatment of manufacturing scrap"). If WP2 moves to net intensity, set F5-001 to count=no and cut demand – not both.
- `output_t` = realistically recovered captive Te, not the "commercially available external" volume in the WP5 prompt; merchant volume (0–14 t/yr) is in notes only.
- Correction: an earlier note that `demand.csv` duplicates the 2024 North America CdTe row was wrong (an artefact of the check command); the row appears once.
- New-scrap loop (~170 t/yr) is the most consequential WP5 number and is unverified by company disclosure; include in the §4 review sample.

## Update 2026-12-09 (SC-06)
- WP5_supply.csv: end-of-life rows split into captive F5-002 and merchant F5-004 subflows (95 rows); counted flow IDs still unique per year × scenario.
- SC-06 recorded in scope_changes.md; exhibit register, WP8 and WP9 prompts updated so the report shows physical and merchant balances and the captive/merchant recycling split.
