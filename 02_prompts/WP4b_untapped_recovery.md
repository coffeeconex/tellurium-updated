# WP4b – Untapped tellurium in copper refinery residues
Version: v2 · Date: 2026-12-09 · Status: ready to run

## Paste into a new chat in the Tellurium Research Project (Research turned on)

---
Work package WP4b: Untapped tellurium recovery potential at copper refineries, and the copper-refinery supply forecast to 2035.

Covers master brief sections 6.3 and 6.6. Read them in `master_brief.md`, plus `scope_changes.md`, `evidence_standard.md`, `definitions.md`, `units_and_conventions.md` and `data_schemas.md`, before starting.

Inputs: `WP4a_memo_v1.md` and `WP3_memo_v1.md` in the Project; in the Tellurium_2035 folder, `04_research\WP4a_refinery_map\WP4a_refineries.csv` (the master refinery list, R0001–R0057: add to it, do not replace it), `WP4a_supply.csv` (2025 actual supply by refinery/country, ~977 t), `WP4a_gaps.csv`, and `03_sources\source_register.csv`. Reuse a registered source's existing ID.

Gaps for this WP: G004 (Te in slimes and recovery by refinery), G005 (slime and Cu2Te flows), plus WP4a's G401–G409 where they concern untapped potential. Report the outcome of each and update its status, keeping the original ID.

Questions to answer:
1. Which large electrolytic copper refineries produce Te-bearing slimes but do not recover Te, or recover only part of it? Extend the refinery list with them.
2. For each: estimated slime production, Te concentration (from disclosures, literature ranges for similar concentrate feeds, or regional averages – state which), contained Te, current slime treatment (in-house precious metals circuit? Se recovery? sold or exported?), technical barriers, environmental constraints, and whether intermediates could be available to a third-party processor.
3. Build up the global estimate of Te in refinery slimes in three layers: total contained, technically recoverable, and commercially accessible. Show the method and the range.
4. Additional supply potential to 2030 and 2035 from: better recovery at existing producers; new circuits at non-producers; more slime processing; new intermediate/final refining capacity; dedicated processing facilities; mine waste and tailings. Give timing, scale and likelihood for each.
5. Forecast total copper-refinery Te supply for every year 2026–2035, low/base/high: the existing producers' baseline (starting from WP4a's 2025 figures) plus additions from question 4.

Deliver:
A. Memo with headings: Research cut-off date · Method for estimating contained Te · Refineries with untapped potential · Global contained / recoverable / accessible Te · Additional supply potential by route · Supply forecast 2026–2035 · Timing and likelihood · Open questions and gaps.
B. CSV:
   - `refineries`: the full list – WP4a rows kept (correct them only with evidence, and say so in notes) plus new rows with IDs from R0101.
   - `supply`: one row per year (every year 2026–2035) × scenario (low, base, high) × supply line. Use supply_source `cu_refinery_existing` for the existing producers' baseline and improved recovery there, `cu_refinery_new_circuit` for new recovery at current non-producers or new processing plants, `tailings_waste` for tailings. Give output_t in tonnes of contained Te. Do NOT repeat 2025 actual rows (WP4a has them). Do not list the same tonnes both per refinery and in a regional or world total: either refinery rows or country/region rows for a given line, not both.
   - `observations` if any (IDs from O4201).
C. Sources: new IDs from S4201 upward.
D. Gaps: updated rows for the gaps above; new IDs from G421 upward.

Labelling rule: a figure published by a source (including figures it marks as estimated) is `reported`, with "source estimate" in notes. Use `estimate` only for our own calculations; forecast inputs we choose are `assumption`. Use scenario = actual only for historical years.

Constraints: public sources only; Te in feed is not evidence of recoverability; announced plans are not production (use probability_class); follow the evidence standard; do not guess figures from memory.
---

## After the report arrives, send this save message in the same chat
```
Please do the save step now, writing to the Tellurium_2035 project folder
(C:\Users\BriannaDickey\Desktop\Tellurium_2035):
1. Create 04_research\WP4b_untapped_recovery\ and save the full memo, exactly
   as written, as WP4b_memo_v1.md.
2. Save each table as plain CSV in that folder, using the data_schemas.md
   layouts exactly (header row, no code fences, empty cells for unknowns):
   WP4b_refineries.csv, WP4b_supply.csv, WP4b_sources.csv, WP4b_gaps.csv
   (and WP4b_observations.csv if any). Any other table: WP4b_<short_name>.csv.
3. Supply: every year 2026-2035 x low/base/high, no 2025 actual rows, no
   tonnes counted twice (refinery rows OR regional totals, not both).
4. Do NOT edit 03_sources\source_register.csv or any other file.
5. Reply with every file path and row count, the ID ranges used, and
   anything that didn't fit the layouts.
```
