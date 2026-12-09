# WP3 expansion – Comprehensive global coverage of tellurium-bearing mines and deposits
Version: v1 · Date: 2026-12-09 · Status: ready to run (scope change SC-04)

## Paste into a new chat in the Tellurium Research Project (Research turned on)

---
Work package WP3 expansion: complete the global register of tellurium-bearing mines, deposits and projects.

WP3 (v1) covered 22 assets but missed material countries. The countries named in the brief are examples, not a closed list (scope change SC-04): coverage must be comprehensive. Read `master_brief.md` section 5, `scope_changes.md` (SC-04), `model_contract.md`, `evidence_standard.md`, `definitions.md` and `data_schemas.md` before starting.

Inputs: `WP3_memo_v1.md` and `WP4a_memo_v1.md` in the Project; in the Tellurium_2035 folder, `04_research\WP3_primary_supply\WP3_mines.csv` (existing register M0001–M0022: do NOT repeat these rows), `WP3_supply.csv`, `04_research\WP4b_untapped_recovery\WP4b_refineries.csv` (refinery register, for concentrate destinations) and `03_sources\source_register.csv`. Reuse a registered source's existing ID.

Scope – work systematically by country, and state for each country what you checked:
1. All major copper and copper-gold mines (porphyry, sediment-hosted, VMS, IOCG) in every significant producing country, including the DRC, Zambia, Chile, Peru, Indonesia, Kazakhstan, Mexico, Russia, the US, Canada, Australia, China, Mongolia, Iran, Poland, Brazil, Panama, Argentina, the Philippines, Papua New Guinea, Serbia, Bulgaria, Uzbekistan and others: where public evidence shows tellurium in ore or concentrate, or reports none.
2. Gold-telluride, epithermal and other Te-bearing deposits worldwide (e.g. Sweden, Ireland, Scotland, Fiji, Colorado, Western Australia, Romania, China's Dashuigou/Majiagou), including historical producers and exploration projects.
3. For each asset: where its concentrate or ore goes (smelter/refinery and country, using refinery IDs where they match), and therefore where any tellurium could be recovered.

Counting rule (model contract): by-product tellurium is counted once, at the plant that first makes saleable Te. A mine whose concentrate goes to a smelter/refinery does NOT get a supply row; record te_fate = sold_in_concentrate and the destination. Add a `supply` row only where tellurium is recovered at or by the mine itself (as Kankberg), and check it is not already inside a refinery or country total in WP4a/WP4b supply.

Deliver:
A. Memo with headings: Research cut-off date · Method and country checklist · New assets by country · Concentrate destinations and Te recovery points · Countries with no public Te evidence · Implications for supply · Open questions and gaps.
B. CSV:
   - `mines`: NEW rows only, asset IDs from M0101 upward.
   - `supply`: only mine-recovered Te not counted elsewhere (likely few or none); every year 2025–2035, scenario actual for 2025 and low/base/high after.
C. Sources: new IDs from S3101 upward.
D. Gaps: new IDs from G311 upward (one per country that could not be assessed); updated rows for earlier gaps you address, keeping their IDs.
E. `input_manifest.md` (format in `data_schemas.md` 10a).

Constraints: public sources only; resources are not production; presence of Te is not recovery; leave unknown numbers blank; follow the evidence standard.
---

## After the report arrives, send this save message in the same chat
```
Please do the save step now, writing to the Tellurium_2035 project folder
(C:\Users\BriannaDickey\Desktop\Tellurium_2035):
1. Create 04_research\_staging\WP3_expansion\ and save the full memo, exactly
   as written, as WP3_expansion_memo.md, plus input_manifest.md.
2. Save each table as plain CSV in that folder, using the data_schemas.md
   layouts exactly (header row, no code fences, empty cells for unknowns):
   WP3_mines.csv (new rows only), WP3_supply.csv, WP3_sources.csv,
   WP3_gaps.csv. Any other table: supporting_<name>.csv.
3. Do NOT edit 03_sources\source_register.csv, anything in
   04_research\WP3_primary_supply\, or any other file.
4. Reply with every file path and row count, the ID ranges used, and
   anything that didn't fit the layouts.
```
Then: upload WP3_expansion_memo.md to the Project and tell Claude (set-up chat). Claude merges the new rows with WP3 v1 into a complete `WP3_primary_supply_v2` snapshot and reloads the model.
