# WP4a – Copper supply chain and existing tellurium recovery
Version: v2 · Date: 2026-12-08 · Status: ready to run (in parallel with WP1)

## Paste into a new chat in the Tellurium Research Project (deep research on)

---
Work package WP4a: Copper supply chain map and existing tellurium recovery.

Covers master brief sections 6 (introduction), 6.1 and 6.2. Read them in `master_brief.md`, plus `scope_changes.md`, `evidence_standard.md`, `definitions.md`, `units_and_conventions.md` and `data_schemas.md`, before starting.

Inputs from earlier work packages: `WP0_memo_v1.md` in the Project; in the Tellurium_2035 folder, `04_research\WP0_framework\WP0_observations.csv` and `WP0_gaps.csv`, and `03_sources\source_register.csv` (S0001–S0068). Reuse a registered source's existing ID. WP3 is running at the same time, so don't wait for its outputs. WP0 gaps for this WP: G002 (US Cu2Te output), G004 (Te in anode slimes and recovery by refinery), G005 (cross-border flows of slimes and Cu2Te), G014 (ICSG electrolytic vs SX-EW data) – report the outcome of each and update its status in your gaps CSV, keeping the original ID.

Questions to answer:
1. Global copper value chain: mine output by country, share of SX-EW vs concentrate, smelting and electrolytic refining capacity by country and main operators (use ICSG public data and company reports).
2. Where anode slimes are generated, and the main international flows of slimes and Te-bearing intermediates (e.g. slimes exported for toll treatment). What does public trade or company data show?
3. Every copper refinery or slimes processor known to recover tellurium today, as refined metal or as an intermediate. For each, fill the `refineries` layout: owner, location, copper capacity, slime volume (estimate if needed, with method), Te content of slimes where disclosed, recovery process, Te capacity and actual output, product purity, intermediate vs refined, customers or sales arrangements if public.
4. Refineries that make Te intermediates (e.g. Cu2Te, crude TeO2) but do not refine them, and who refines them.
5. How much Te does the known recovery base produce in total, and how does that compare with USGS world production? Explain the difference.

Deliver:
A. Memo with headings: Research cut-off date · Copper value chain · SX-EW vs electrorefining · Anode slime generation and flows · Refineries recovering Te today · Intermediate-only producers · Reconciliation with world production · Open questions and gaps.
B. CSV: `refineries` (all refineries assessed, including those with te_recovery_status = unknown); `supply` rows (cu_refinery_existing).
C. New source rows (`sources` layout), IDs from S4001 upward.
D. Gap rows, new IDs from G401 upward (plus updated rows for the WP0 gaps above).
Observation rows, if any, use IDs from O4001; refinery IDs from R0001.

Constraints: public sources only; Te in feed is not evidence of recovery; follow the evidence standard; do not guess figures from memory.

When finished, save the outputs to the Tellurium_2035 folder:
- `04_research\WP4a_refinery_map\WP4a_memo_v1.md` (the memo exactly as written)
- `WP4a_refineries.csv`, `WP4a_supply.csv`, `WP4a_sources.csv`, `WP4a_gaps.csv` (and `WP4a_observations.csv` if any) in the same folder, using the `data_schemas.md` layouts exactly (plain CSV, header row, no code fences, empty cells for unknowns); any other table as `WP4a_<short_name>.csv`
- do NOT edit `03_sources\source_register.csv` – other work packages are running at the same time; your new sources go only in `WP4a_sources.csv` and will be merged later
- do not edit any other file
Then reply with every file path and row count, the ID ranges used, and anything that didn't fit the layouts.
---

## Notes for me (not pasted)
- Save outputs to `04_research/WP4a_refinery_map/`.
- This CSV becomes the master refinery database. WP4b adds to it; it does not start a new one. Upload WP4a's refinery CSV to the Project before running WP4b.
