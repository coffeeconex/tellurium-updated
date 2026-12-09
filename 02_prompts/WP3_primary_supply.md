# WP3 – Geology, mines and primary supply projects
Version: v2 · Date: 2026-12-08 · Status: ready to run (in parallel with WP1)

## Paste into a new chat in the Tellurium Research Project (deep research on)

---
Work package WP3: Geology, mining operations and future primary supply projects.

Covers master brief section 5 (5.1–5.3). Read it in `master_brief.md`, plus `scope_changes.md`, `evidence_standard.md`, `definitions.md`, `units_and_conventions.md` and `data_schemas.md`, before starting.

Inputs from earlier work packages: `WP0_memo_v1.md` in the Project; in the Tellurium_2035 folder, `04_research\WP0_framework\WP0_observations.csv` and `WP0_gaps.csv`, and `03_sources\source_register.csv` (S0001–S0068). Reuse a registered source's existing ID. WP0 gaps for this WP: G001 (China output by plant), G003 (unreported producing countries), G012 (code-compliant Te resources) – report the outcome of each and update its status in your gaps CSV, keeping the original ID.

Questions to answer:
1. Geology: deposit types that host tellurium (porphyry Cu/Cu-Au, epithermal Au-Ag, gold-telluride, Cu-telluride veins, Bi-Te, native Te, others), the main Te minerals and their metallurgical behaviour, and whether Te is recoverable as primary product, co-product or by-product in each.
2. Operating mines that produce Te-bearing ore or concentrate, or recover Te directly. For each, fill the `mines` layout. Separate operating, care-and-maintenance, historical, development and exploration assets.
3. Where Te goes for major Te-bearing operations: recovered, sold in concentrate (and to which smelters, if public), stockpiled or discarded.
4. Development and exploration projects with reported Te resources or credible Te potential, with resource code and category, metallurgical test work, capex, timeline, permitting and ownership.
5. Which countries and districts have the most primary Te potential?
6. At what price ranges might primary Te or co-product projects become viable? Give the reasoning, not a single number.

Deliver:
A. Memo with headings: Research cut-off date · Geology and mineralogy · Operating assets · Te fate at major operations · Projects and prospects · Regional potential · Price thresholds for primary supply · Open questions and gaps.
B. CSV: `mines`; `supply` rows (mine_primary) for operating and project assets with probability classes.
C. New source rows (`sources` layout), IDs from S3001 upward.
D. Gap rows, new IDs from G301 upward (plus updated rows for the WP0 gaps above).
Observation rows, if any, use IDs from O3001; mine asset IDs from M0001.

Constraints: public sources only; resources are not production; follow the evidence standard; do not guess figures from memory.

When finished, save the outputs to the Tellurium_2035 folder:
- `04_research\WP3_primary_supply\WP3_memo_v1.md` (the memo exactly as written)
- `WP3_mines.csv`, `WP3_supply.csv`, `WP3_sources.csv`, `WP3_gaps.csv` (and `WP3_observations.csv` if any) in the same folder, using the `data_schemas.md` layouts exactly (plain CSV, header row, no code fences, empty cells for unknowns); any other table as `WP3_<short_name>.csv`
- do NOT edit `03_sources\source_register.csv` – other work packages are running at the same time; your new sources go only in `WP3_sources.csv` and will be merged later
- do not edit any other file
Then reply with every file path and row count, the ID ranges used, and anything that didn't fit the layouts.
---

## Notes for me (not pasted)
- Save outputs to `04_research/WP3_primary_supply/`.
- Expect few assets with disclosed Te grades. That is a finding, not a failure.
