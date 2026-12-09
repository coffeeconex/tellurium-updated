# WP4c – Refinery augmentation: processes, costs and case studies
Version: v3 · Date: 2026-12-09 · Status: ready to run (after the WP3/WP4a expansions)

## Paste into a new chat in the Tellurium Research Project (Research turned on)

---
Work package WP4c: Technical and commercial assessment of adding or expanding tellurium recovery, with four illustrative cases.

Covers master brief sections 6.4, 6.5 and 13 (processing parts). Read them in `master_brief.md`, plus `scope_changes.md`, `model_contract.md`, `evidence_standard.md`, `definitions.md`, `units_and_conventions.md` and `data_schemas.md`, before starting.

Inputs: `WP1_memo_v1.md`, `WP4a_memo_v1.md`, `WP4b_memo_v1.md` and `WP4a_expansion_memo.md` in the Project; in the Tellurium_2035 folder, `05_data\clean\refineries.csv` (full refinery register), `05_data\clean\prices.csv` (indicative price history), `05_data\clean\gaps.csv`, and `03_sources\source_register.csv`. Reuse a registered source's existing ID. Choose the four case-study refineries from the register where the evidence supports it, and give their refinery IDs.

## Handoff and evidence
Verify inputs against the handoff manifest. Keep unavailable numeric cells blank, log gaps, and continue independent work. Use public evidence only. Provide the case_studies and technology tables. Distinguish test/step recoveries from full route yield. State dated engineering evidence, feed terms, credits, break-even conditions and acceptance gates. Use common case units and boundaries for the four cases (model contract).

Questions to answer:
1. Process routes: characterisation needed; slime pre-treatment (decopperisation, pressure leaching, roasting); Te extraction and separation from Se, Cu, Ag, Au, Bi, Pb; production of Cu2Te and other intermediates; conversion to TeO2 and metal (e.g. electrowinning, reduction); purification to 4N–7N (vacuum distillation, zone refining). For each step: maturity (lab / pilot / commercial), typical recoveries, reagents, energy, water and residues, with sources.
2. Integration with existing refineries: effect on Au, Ag, Se and Cu recovery; space, utilities, permitting, worker exposure, waste treatment.
3. Product specifications and customer qualification (especially for CdTe makers): what is required and how long qualification takes.
4. Technology providers, engineering firms, equipment suppliers, licensors and specialist metallurgical companies with relevant capability.
5. Four illustrative cases: (1) large refinery, Te-bearing slimes, no recovery; (2) refinery making an intermediate only; (3) existing Te circuit that could expand; (4) standalone processor buying slimes/intermediates from several refineries. For each: feed and grade, output, recovery, process configuration, capex and opex **ranges** with the basis stated, reagents and energy, permitting, timeline, product spec, revenue sensitivity to price, break-even conditions, acceptance gates, key risks.
6. Does centralised third-party processing have advantages over individual refinery investment? Under what conditions?

Deliver:
A. Memo with headings: Research cut-off date · Process routes and maturity · Integration and permitting · Product specs and qualification · Capability providers · Case studies (1–4) · Centralised vs individual processing · Open questions and gaps.
B. CSV:
   - `WP4c_case_studies.csv`: case, parameter, low, base, high, unit, value_type, basis, source_ids. Name each case with its refinery ID, e.g. "Case 1 – R0012".
   - `WP4c_technology.csv`: technology, developer, maturity, te_relevance, source_ids (put step recoveries and route yields in te_relevance).
   - `WP4c_participants.csv` (`participants` layout): technology providers, engineering firms, processors; IDs from C4401.
C. Sources: new IDs from S4401 upward.
D. Gaps: updated rows for earlier gaps you address (keep their IDs); new IDs from G441 upward.
E. `input_manifest.md` (format in `data_schemas.md` 10a).

Labelling rule: a figure published by a source is `reported` ("source estimate" in notes if the source calls it an estimate); our own calculations are `estimate`; case inputs we choose are `assumption` or `illustrative`.

Constraints: public sources only; no unsupported precision on costs – give ranges and explain them; leave unknown numbers blank; follow the evidence standard.
---

## After the report arrives, send this save message in the same chat
```
Please do the save step now, writing to the Tellurium_2035 project folder
(C:\Users\BriannaDickey\Desktop\Tellurium_2035):
1. Create 04_research\WP4c_augmentation\ and save the full memo, exactly as
   written, as WP4c_memo_v1.md, plus input_manifest.md.
2. Save each table as plain CSV in that folder, using the data_schemas.md
   layouts exactly (header row, no code fences, empty cells for unknowns):
   WP4c_case_studies.csv, WP4c_technology.csv, WP4c_participants.csv,
   WP4c_sources.csv, WP4c_gaps.csv. Any other table: supporting_<name>.csv.
3. Do NOT edit 03_sources\source_register.csv or any other file.
4. Reply with every file path and row count, the ID ranges used, and
   anything that didn't fit the layouts.
```
Then: upload WP4c_memo_v1.md to the Project and tell Claude (set-up chat) to check and load it in the model.
