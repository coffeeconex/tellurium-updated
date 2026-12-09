# WP4a expansion – Comprehensive global register of copper smelters and refineries
Version: v1 · Date: 2026-12-09 · Status: ready to run (scope change SC-04); run after WP3 expansion

## Paste into a new chat in the Tellurium Research Project (Research turned on)

---
Work package WP4a expansion: complete the global register of copper smelters, electrolytic refineries and slime processors, with tellurium status, and the supply rows for any producer not yet counted.

The existing register (62 refineries) has thin or missing coverage in several countries. The countries named in the brief are examples, not a closed list (scope change SC-04). Read `master_brief.md` section 6, `scope_changes.md` (SC-04), `model_contract.md`, `evidence_standard.md`, `definitions.md` and `data_schemas.md` before starting.

Inputs: `WP4a_memo_v1.md`, `WP4b_memo_v1.md` and `WP3_expansion_memo.md` in the Project; in the Tellurium_2035 folder, `04_research\WP4b_untapped_recovery\WP4b_refineries.csv` (current register R0001–R0105: do NOT repeat these rows; amend one only with new evidence, keeping its ID), `04_research\WP4a_refinery_map_v2\WP4a_supply.csv` (2025 supply), `04_research\WP4b_untapped_recovery\WP4b_supply.csv` (2026–2035 forecast), `04_research\_staging\WP3_expansion\WP3_mines.csv` (if present: concentrate destinations) and `03_sources\source_register.csv`. Reuse a registered source's existing ID.

Scope – work systematically by country, and state for each what you checked:
1. Every copper smelter and electrolytic refinery of material size worldwide (use ICSG public directory data, company reports, national statistics), including the DRC, Zambia, Chile, Peru, Indonesia, Kazakhstan, Mexico, Russia, India, Iran, Turkey, Bulgaria, Serbia, Poland, Germany, Spain, Belgium, Sweden, Finland, Brazil, Australia, Philippines, Japan, Korea, China (by province/major group), the US and Canada. Separate SX-EW plants (no slimes) from electrorefineries.
2. For each: owner, capacity, slime handling (in-house, sold, exported – to whom), Te recovery status and product, and evidence.
3. Standalone slime and precious-metal processors and toll refiners that may take Te-bearing slimes from other countries.

Counting rule (model contract): tellurium is counted once, at the plant that first makes saleable Te. WP4a's 2025 supply already includes these country totals: China (Jiangxi Copper 148 t + 650 t unattributed), Japan, US, South Korea, Russia, Uzbekistan, Canada, South Africa, plus Sweden (Kankberg mine). A newly identified producer in one of those countries is already inside the total: record it in `refineries` but add NO supply row (say "within country total" in notes). Add supply rows only for producers in countries not yet counted, using the new supply columns: flow_id (F4A-xxx), stage (REF/HPT/INT), count_in_balance (yes only for first saleable output), product_form, purity, qualification, access, feed_origin.

Deliver:
A. Memo with headings: Research cut-off date · Method and country checklist · New smelters/refineries by country · Slime flows and toll processing · New Te producers outside existing totals · Countries with no public evidence · Open questions and gaps.
B. CSV:
   - `refineries`: new rows only, IDs from R0201 upward (plus amended rows for existing IDs, if any, with the reason in notes).
   - `supply`: only producers outside the existing country totals: 2025 (scenario actual) and every year 2026–2035 × low/base/high, with the extended supply columns.
   - `relationships` if supplier–buyer links are found (slime/Cu2Te sales): relationship IDs from RL4A01.
C. Sources: new IDs from S4601 upward.
D. Gaps: new IDs from G461 upward (one per country that could not be assessed); updated rows for earlier gaps you address, keeping their IDs.
E. `input_manifest.md` (format in `data_schemas.md` 10a).

Constraints: public sources only; Te in feed is not evidence of recovery; announced plans are not production; leave unknown numbers blank; follow the evidence standard.
---

## After the report arrives, send this save message in the same chat
```
Please do the save step now, writing to the Tellurium_2035 project folder
(C:\Users\BriannaDickey\Desktop\Tellurium_2035):
1. Create 04_research\_staging\WP4a_expansion\ and save the full memo,
   exactly as written, as WP4a_expansion_memo.md, plus input_manifest.md.
2. Save each table as plain CSV in that folder, using the data_schemas.md
   layouts exactly (header row, no code fences, empty cells for unknowns):
   WP4a_refineries.csv (new or amended rows only), WP4a_supply.csv,
   WP4a_sources.csv, WP4a_gaps.csv (and WP4a_relationships.csv if any).
   Any other table: supporting_<name>.csv.
3. Supply: no rows for producers already inside a country total; no tonnes
   counted twice.
4. Do NOT edit 03_sources\source_register.csv, any existing 04_research
   folder, or any other file.
5. Reply with every file path and row count, the ID ranges used, and
   anything that didn't fit the layouts.
```
Then: upload WP4a_expansion_memo.md to the Project and tell Claude (set-up chat). Claude merges the new rows into a complete `WP4a_refinery_map_v3` snapshot and reloads the model.
