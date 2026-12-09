# WP5 – Recycling and circular supply
Version: v3 · Date: 2026-12-09 · Status: ready to run

## Paste into a new chat in the Tellurium Research Project (Research turned on)

---
Work package WP5: Recycling and secondary tellurium supply.

Covers master brief section 7 and the recycling parts of 4.1 and 13. Read them in `master_brief.md`, plus `scope_changes.md`, `model_contract.md`, `evidence_standard.md`, `definitions.md`, `units_and_conventions.md` and `data_schemas.md`, before starting.

Inputs: `WP1_memo_v1.md`, `WP2_memo_v2.md` and `WP4b_memo_v1.md` in the Project; in the Tellurium_2035 folder, `05_data\clean\demand.csv` (CdTe demand by year and scenario), `04_research\WP2_demand_v3\supporting_cdte_capacity.csv` and `supporting_intensity.csv`, `05_data\clean\supply.csv`, `05_data\clean\gaps.csv`, and `03_sources\source_register.csv`. Reuse a registered source's existing ID.

## Handoff and evidence
Verify inputs against the handoff manifest. Keep unavailable numeric cells blank, log gaps, and continue independent work. Use public evidence only. WP2 did not produce the installation-cohort handoff (it predates the model contract), so build it here as `WP5_cohorts.csv`, then stage `WP5_retirements.csv` against those cohort IDs, recording assumed lives, collection, losses, processing limits and access. Include only external saleable recycling in the integrated supply flow when demand uses net intensity.

Two things to settle first, and state clearly in the memo:
- **Double counting with WP2 (model contract).** Check whether WP2's CdTe tellurium intensity (t/GW) is gross Te consumed or net of in-house manufacturing-scrap recycling. Internal manufacturing scrap reduces net external demand or is an internal flow, with no credit in external supply when net intensity is used. Say which applies and produce supply rows accordingly.
- **The 2025 gap.** Reported 2025 consumption (~1,321 t) exceeds identified refined supply (~1,025 t). Assess how much of the ~300 t gap recycling (new scrap and end-of-life) could explain (gap G034).

Questions to answer:
1. CdTe manufacturing scrap: how much Te is recycled in-house today (e.g. First Solar's recycling programme), at what recovery rate.
2. End-of-life CdTe modules: installed base by year and region (the cohorts), expected retirement profile (module life; early failures; repowering), Te contained, and realistic collection and recovery rates to 2035.
3. Other streams: e-waste, thermoelectric devices, industrial and metallurgical residues, historical stockpiles. Which are material, which are theoretical?
4. Recycling technologies, operating facilities, companies, capacities and locations.
5. Economics: collection and logistics costs, processing costs, product purity, the effect of regulation (EU WEEE, US state rules, others).
6. Contribution to supply every year 2026–2035: theoretically recyclable vs realistically recovered vs commercially available Te, low/base/high.

Deliver:
A. Memo with headings: Research cut-off date · Treatment of manufacturing scrap vs WP2 demand · Manufacturing scrap · End-of-life CdTe · Other streams · Technologies and facilities · Economics and regulation · Supply contribution to 2035 · The 2025 gap · Open questions and gaps.
B. CSV:
   - `WP5_cohorts.csv` (cohorts layout): IDs CH-<region>-<year>; actual cohorts shared across scenarios, projected cohorts with distinct IDs.
   - `WP5_retirements.csv` (retirements layout), fractions 0–1.
   - `WP5_supply.csv`: every year 2026–2035 × low/base/high, supply_source `recycling_eol` (and `recycling_new_scrap` only if WP2's intensity is gross), output_t = commercially recovered external Te; extended columns flow_id (F5-xxx), stage SEC, count_in_balance yes, product_form, purity, qualification, access. Add 2024–2025 rows (scenario actual) if evidence exists. No tonnes counted twice.
   - `WP5_participants.csv` (recyclers), IDs from C5001.
C. Sources: new IDs from S5001 upward.
D. Gaps: updated rows for earlier gaps you address (keep their IDs, incl. G034); new IDs from G501 upward.
E. `input_manifest.md` (format in `data_schemas.md` 10a).

Labelling rule: a figure published by a source is `reported` ("source estimate" in notes if the source calls it an estimate); our own calculations are `estimate`; forecast inputs we choose are `assumption`.

Constraints: public sources only; separate theoretical, realistic and commercial volumes; leave unknown numbers blank; follow the evidence standard.
---

## After the report arrives, send this save message in the same chat
```
Please do the save step now, writing to the Tellurium_2035 project folder
(C:\Users\BriannaDickey\Desktop\Tellurium_2035):
1. Create 04_research\WP5_recycling\ and save the full memo, exactly as
   written, as WP5_memo_v1.md, plus input_manifest.md.
2. Save each table as plain CSV in that folder, using the data_schemas.md
   layouts exactly (header row, no code fences, empty cells for unknowns):
   WP5_cohorts.csv, WP5_retirements.csv, WP5_supply.csv,
   WP5_participants.csv, WP5_sources.csv, WP5_gaps.csv.
   Any other table: supporting_<name>.csv.
3. Supply: every year 2026-2035 x low/base/high, no tonnes counted twice,
   and no manufacturing-scrap rows if WP2's intensity is already net of it.
4. Do NOT edit 03_sources\source_register.csv or any other file.
5. Reply with every file path and row count, the ID ranges used, and
   anything that didn't fit the layouts.
```
Then: upload WP5_memo_v1.md to the Project and tell Claude (set-up chat) to check and load it.
