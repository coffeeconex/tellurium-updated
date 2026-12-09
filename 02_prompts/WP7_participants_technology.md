# WP7 – Industry participants, relationships, financiers and technology
Version: v3 · Date: 2026-12-09 · Status: run after WP4c, WP5 and WP6

## Paste into a new chat in the Tellurium Research Project (Research turned on)

---
Work package WP7: Industry participants, buyer–supplier relationships, financiers, potential entrants and technology developments.

Covers master brief sections 12 (12.1–12.6) and 13. Read them in `master_brief.md`, plus `scope_changes.md`, `model_contract.md`, `evidence_standard.md` and `data_schemas.md`, before starting.

Inputs: the WP memos in the Project (especially WP2, WP3 and its expansion, WP4a and its expansion, WP4b, WP4c, WP5, WP6); in the Tellurium_2035 folder, `05_data\clean\participants.csv` (companies found so far – extend and correct it, do not start over), `05_data\clean\refineries.csv`, `05_data\clean\mines.csv`, `04_research\WP4c_augmentation\WP4c_technology.csv`, `05_data\clean\gaps.csv` and `03_sources\source_register.csv`. Reuse a registered source's existing ID.

## Handoff and evidence
Verify inputs against the handoff manifest. Keep unavailable numeric cells blank, log gaps, and continue independent work. Use public evidence only. Use the refinery and mine registers as the asset/owner crosswalk (refinery_id, asset_id → company_id). Provide a relationships CSV with binding status, amount/status, qualification and evidence date, plus dated technology and company profiles. Reuse WP4c route evidence rather than repeating it. Use grade-specific commercial proxies only where the underlying basis is supported.

Questions to answer:
1. Complete the company database across the chain: miners and resource owners; copper smelters/refiners (with Te status); Te refiners, TeO2 and high-purity producers, compound makers, toll processors, traders; buyers (CdTe, thermoelectric, semiconductor, chemical, metallurgical) with approximate consumption, sourcing approach and specs where public. Link each to its assets by ID.
2. Buyer–supplier relationships: offtake and supply agreements (e.g. Rio Tinto–5N Plus, First Solar's suppliers), toll arrangements, slime sales – with binding status, volume, qualification and evidence date.
3. Financiers: mining PE, infrastructure investors, strategic investors, development finance institutions, export credit agencies, government programmes (e.g. US DOE/DoD/EXIM/DFC, EU, Canada, Australia, Japan JOGMEC, Korea), critical-minerals funds, commodity finance banks. Which have funded comparable by-product or processing projects? What project features do they require (feed security, offtake, qualification, technology readiness, compliance)?
4. Potential new entrants by route (new mine, refinery recovery, standalone processing, toll treatment, recycling, strategic investment, offtake-backed development): motives, advantages, barriers, likely partnerships.
5. Technology: developments in slime processing, selective leaching, purification, low-grade and complex feeds, tailings recovery, CdTe Te-intensity reduction, recycling, substitute materials. For each: who (companies, universities, institutes), and maturity (lab / pilot / commercial / established).

Deliver:
A. Memo with headings: Research cut-off date · Value-chain map · Buyers and procurement · Supply relationships · Financing landscape · Potential entrants · Technology developments and maturity · Open questions and gaps.
B. CSV:
   - `WP7_participants.csv`: the FULL combined list – existing rows kept with their company_id (correct only with evidence, say so in notes), new companies from C7001; put linked asset IDs in `assets`.
   - `WP7_relationships.csv` (relationships layout), IDs from RL7001.
   - `WP7_technology.csv` (technology layout: technology, developer, maturity, te_relevance, source_ids).
C. Sources: new IDs from S7001 upward.
D. Gaps: updated rows for earlier gaps you address (keep their IDs); new IDs from G701 upward.
E. `input_manifest.md` (format in `data_schemas.md` 10a).

Constraints: public sources only; leave unknown numbers blank; follow the evidence standard; do not guess figures from memory.
---

## After the report arrives, send this save message in the same chat
```
Please do the save step now, writing to the Tellurium_2035 project folder
(C:\Users\BriannaDickey\Desktop\Tellurium_2035):
1. Create 04_research\WP7_participants_technology\ and save the full memo,
   exactly as written, as WP7_memo_v1.md, plus input_manifest.md.
2. Save each table as plain CSV in that folder, using the data_schemas.md
   layouts exactly (header row, no code fences, empty cells for unknowns):
   WP7_participants.csv, WP7_relationships.csv, WP7_technology.csv,
   WP7_sources.csv, WP7_gaps.csv. Any other table: supporting_<name>.csv.
3. Do NOT edit 03_sources\source_register.csv or any other file.
4. Reply with every file path and row count, the ID ranges used, and
   anything that didn't fit the layouts.
```
Then: upload WP7_memo_v1.md to the Project and tell Claude (set-up chat) to check and load it.
