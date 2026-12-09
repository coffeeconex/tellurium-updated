# WP4c set-up check and model load – 2026-12-09

Scope: schema and consistency check of `04_research/WP4c_augmentation/` before loading (set-up chat routine step 1), not the independent evidence review required by `evidence_standard.md` §4.

## Checks run
| Check | Result |
|---|---|
| Headers match `data_schemas.md` (case_studies, technology, participants, sources, gaps) | pass |
| Column counts, numeric fields, controlled values (`value_type`, `impact`) | pass (loader) |
| Unique keys (case+parameter; technology+developer; company_id; source_id; gap_id) | pass |
| Source IDs resolve (register + staged WP sources) | pass after fixes; old duplicate IDs appear only in the memo revision note |
| Duplicate source URLs against register and staged sources | 5 found and remapped (S4403→S4616, S4419→S4244, S4427→S2504, S4433→S4614, S4436→S3053) |
| Broken URLs | S4428, S4432 fixed |
| Case arithmetic re-computed (revenue, full cost, break-even, capex scaling, CNY conversions, implied yields) | all within rounding of memo values |
| Labelling: aspirations/capacity not shown as production | fixed Case 3 (45 t goal → assumption row), Case 2 (capacity range → estimate), Case 4 feed (design capacity) |
| Earlier gap rows | original wp, description and impact restored; WP4c appended; WP4c updates workaround/status only; G408 kept partly_closed |
| Consistency with WP1 | WP1 prefers 20 t/y Kennecott capacity; WP4c keeps 10–20 range because research cites Rio Tinto 20-F at 10 t/y (unverified, G456) |
| Consistency with current refinery register (post WP4a fact-check) | case inputs match R0001, R0016, R0045, R0208 rows |

## Model load
`merge_load.py` validate and build: 1,881 rows validate (was 1,730; +151 = 73 case + 16 technology + 12 participants + 38 sources + 12 new gaps). Publishable balances 0/46 (unchanged). Clean files changed: case_studies, technology, participants, sources, gaps. All other clean files and `balance_candidates.csv` byte-identical to the previous build. `supporting_price_sensitivity.csv` is not loaded (by design).

## Still open
- Independent review of ≥10 WP4c numbers against sources (evidence standard §4).
- Case capex/opex are grade D estimates; no public opex or Te payables exist (G441, G442).
