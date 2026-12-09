# WP9 – Commercial opportunities, conclusions and the client PowerPoint
Version: v3 · Date: 2026-12-09 · Status: run after WP8 is built and reviewed

WP9 owns the decision synthesis and the PPTX assembly (model contract). It runs in two steps.

## Step 1 – Opportunities and conclusions (paste into a new chat in the Tellurium Research Project, Research turned on)

---
Work package WP9: Commercial opportunity assessment, conclusions and recommendations.

Covers master brief sections 14 and 16. Read them in `master_brief.md`, plus `scope_changes.md`, `model_contract.md`, `evidence_standard.md` and `exhibit_register.md`.

Inputs: all WP memos in the Project (WP0–WP8); in the Tellurium_2035 folder, `05_data\clean\` (all merged tables, incl. balance and participants), `04_research\WP4c_augmentation\WP4c_case_studies.csv`, `04_research\WP8_integration\WP8_prices.csv`, `05_data\clean\gaps.csv` and `03_sources\source_register.csv`. Reuse a registered source's existing ID.

## Handoff and evidence
Verify inputs against the handoff manifest. Keep unavailable numeric cells blank, log gaps, and continue independent work. Use public evidence only. Use explicit opportunity gates (feed, permits, product eligibility) and state them before scoring; leave unsupported scores blank. Reconcile every figure to model exports and public-source evidence. Include sponsor, regional and resource-grade detail where evidence supports a specific decision. Record the reason for omitting decision-relevant exhibits with insufficient evidence.

Tasks:
1. Evaluate the eight opportunity categories in section 14 (primary mines; recovery from existing slimes; new circuits at refineries; standalone extraction/refining; centralised multi-refinery processing; mine waste and tailings; CdTe recycling; high-purity Te and compounds). For each: gates, addressable feed, capacity, technology, capex/opex ranges, product and customer requirements, market access, margins and price sensitivity, competition, permitting, feed security, offtake, financing, timeline, execution risks.
2. Score each on technical feasibility, commercial attractiveness, time to market, scalability and strategic importance (1–5), with weights summing to 1 and their justification; blank where evidence is insufficient.
3. Name the most promising regions and potential partners (company IDs from participants).
4. Conclusions required by section 16, ending with a clear view: does the outlook support further work on mining, refinery augmentation, standalone processing and recycling – which, where, and on what conditions?
5. Key information gaps still open (from gaps.csv) and the technical, commercial and market due diligence needed next, in priority order.
6. Apply SC-06: base market-size, surplus/deficit and opportunity messages on the merchant (open-market) balance, use the physical balance only to reconcile with history, and label which view every number uses. Under SC-07, state for every total, surplus, deficit or share whether its cell is complete or partial (identified market only) and what is missing. For CdTe recycling (opportunity 7), distinguish the captive First Solar loop from merchant end-of-life supply and state that the loop's size is unverified (G510).
7. Executive summary (max 2 pages) and a slide-by-slide storyline for the PPTX that follows the exhibit register: for each exhibit, its ID, title, key message, the workbook table or memo it draws on, and any evidence gap to show.

Deliver:
A. Memo with headings: Research cut-off date · Executive summary · Opportunity assessment · Ranking and scoring · Regions and partners · Conclusions · Investment view · Information gaps and recommended due diligence · PPTX storyline.
B. CSV:
   - `WP9_opportunity_scores.csv` (opportunity_scores layout: opportunity, criterion, weight, score, rationale, source_ids) – one row per opportunity × criterion.
   - `supporting_exhibit_plan.csv`: exhibit_id, exhibit_group, title, key_message, data_source, coverage_note, gap_ids.
C. Sources: new IDs from S9001 upward (if any).
D. Gaps: updated rows for earlier gaps (keep their IDs); new IDs from G901 upward.
E. `input_manifest.md` (format in `data_schemas.md` 10a).
---

### Save message (send in the same chat after the report)
```
Please do the save step now, writing to the Tellurium_2035 project folder
(C:\Users\BriannaDickey\Desktop\Tellurium_2035):
1. Create 04_research\WP9_conclusions\ and save the full memo, exactly as
   written, as WP9_memo_v1.md, plus input_manifest.md.
2. Save each table as plain CSV in that folder, using the data_schemas.md
   layouts exactly (header row, no code fences, empty cells for unknowns):
   WP9_opportunity_scores.csv, supporting_exhibit_plan.csv, WP9_sources.csv,
   WP9_gaps.csv.
3. Do NOT edit 03_sources\source_register.csv, the workbook or any other file.
4. Reply with every file path and row count, the ID ranges used, and
   anything that didn't fit the layouts.
```
Then upload WP9_memo_v1.md to the Project and tell Claude (set-up chat) to check and load it; Claude fills the Opportunity_Evidence tab and rebuilds the workbook and charts.

## Step 2 – Build the client PowerPoint (you, with the Claude add-ins)
1. Open the SFA PowerPoint template and `06_model\Tellurium_Model_generated.xlsx` side by side, with the Claude add-ins for PowerPoint and Excel active and cross-app working on.
2. In PowerPoint, ask Claude to build the deck from `supporting_exhibit_plan.csv` and the WP9 storyline, one exhibit group at a time (in the order of `07_outputs\README.md`), pulling numbers and charts from the open workbook. Keep basis/units, source and coverage notes on each slide.
3. Save as `07_outputs\deck\Tellurium_2035_Report_v1.pptx`.
4. Ask Claude (set-up chat) to run the pre-release checks in the exhibit register: numbers and case names reconciled to the workbook or memos, figure numbering, appendix tables, and that no partial data reads as a complete market total.
