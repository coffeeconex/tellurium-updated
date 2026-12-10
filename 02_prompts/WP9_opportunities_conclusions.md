# WP9 – Commercial opportunities and conclusions
Version: v4 · Date: 2026-12-10 · Status: run after WP8b is loaded

v4 changes (SC-10): runs after WP8b (grade and purity); no client-implications chapter; adds the attractiveness scorecard and conditions for proceeding; uses the current model (Korea revised, stress cases, captive/merchant views); the report storyline is written by Claude (set-up chat), so WP9 delivers the decision content and key messages only.

## Paste into a new chat in the Tellurium Research Project (Research turned on)

---
Work package WP9: commercial opportunity assessment, conclusions and recommendations.

Covers master brief sections 14, 15 and 16. Read in this Project: `master_brief.md`, `scope_changes.md` (SC-01 to SC-10), `model_contract.md`, `evidence_standard.md`, `exhibit_register.md`, and every WP memo (WP0–WP8b; the WP8 memo addendum holds the current balance). The project data are public on GitHub at https://github.com/coffeeconex/tellurium-updated: `05_data/clean/` (balance, supply, demand, prices, participants, relationships, refineries, mines, gaps), `04_research/WP4c_augmentation/WP4c_case_studies.csv`, `04_research/WP4b_untapped_recovery_v2/`, `04_research/WP8_integration/` (`WP8_prices.csv`, `supporting_sensitivity.csv`, `supporting_korea_sensitivity.csv`) and `04_research/WP8b_grade_profiles/`. If you cannot open them, work from the memos and say so in the input manifest. Reuse registered source IDs.

## Rules
Public evidence only. Keep unavailable numbers blank and log gaps. State gates (feed, permits, product eligibility) before scoring, and leave a score blank where evidence is insufficient. Reconcile every figure to the model or a cited source. Market-size, surplus/deficit and opportunity messages use the merchant (open-market) balance; the physical balance only reconciles with history; label which view each number uses (SC-06). State for every total, surplus, deficit or share that coverage is partial (identified market only) and what is missing (SC-07). Never present capacity as output (SC-09). Do not write a client- or sponsor-specific chapter (SC-10).

Current model (identified market, partial): base balance 2025 +102 t, 2027 −8 t, 2030 +204 t, 2035 +451 t; high 2030 −188 t, 2035 −277 t; joint tightness 2030 −455 t; without Korea Zinc base 2030 −11 t. Prices (illustrative, 99.95% FOB US, real 2025 US$): base US$105/kg in 2026 falling to US$75/kg from 2031; low to US$40; high to US$200.

Tasks:
1. **Eight opportunity types** (section 14): primary mines; recovery from existing anode slimes; new circuits at refineries; standalone extraction and refining; centralised multi-refinery processing; mine waste and tailings; CdTe recycling (captive First Solar loop separate from merchant end-of-life supply; the loop's size is unverified, G510); high-purity tellurium and compounds (use WP8b's grade evidence). For each: gates, addressable feed, capacity, technology, cost ranges, product and customer requirements, market access, margin and price sensitivity, competition, permitting, feed security, offtake, financing, timeline and execution risks.
2. **Four refinery augmentation cases** (WP4c): carry their economics into the comparison, update anything the later evidence changes, and say which case types the market outlook supports.
3. **Scoring.** Score each opportunity 1–5 on technical feasibility, commercial attractiveness, time to market, scalability and strategic importance, with weights summing to 1 and justified; blank where evidence is insufficient.
4. **Attractiveness scorecard for a new supplier** (merchant view, base case to 2035): one row per factor (demand growth, supply growth, high-purity gap, buyer concentration, price level and visibility, policy and market access, competition and capacity, feed availability, substitution risk), each with the key figure, evidence and a rating: favours / mixed / against a new entrant.
5. **Conditions for proceeding.** For each opportunity worth pursuing: what must be true, which evidence would confirm it, and the next diligence step.
6. **Regions and partners.** The most promising regions and potential partners (company IDs from participants), with the evidence for each.
7. **Conclusions** (section 16), ending with a clear view: does the outlook support further work on mining, refinery augmentation, standalone processing, recycling and high-purity production – which, where, and on what conditions? Say which conclusions depend on Korea Zinc, the CdTe intensity path or high demand.
8. **Price path check.** The base price path was set before the balance was revised. Say whether a roughly balanced 2027 and a growing surplus support it, and propose any change with reasons.
9. **Open gaps and due diligence**, in priority order (from gaps.csv).
10. **Key messages**: 8–12 one-sentence findings for the report's executive summary and decision section, each with its supporting figure and source.

## Deliver
A. Memo with headings: Research cut-off date · Summary · Opportunity assessment · Augmentation cases · Scoring · Attractiveness scorecard · Conditions for proceeding · Regions and partners · Conclusions · Price path check · Information gaps and due diligence · Key messages.
B. CSV (plain, header row, blank cells for unknowns):
   - `WP9_opportunity_scores.csv` (opportunity_scores layout: opportunity, criterion, weight, score, rationale, source_ids), one row per opportunity × criterion.
   - `supporting_scorecard.csv`: factor, key_figure, evidence, rating, view (merchant/physical), coverage_note, source_ids.
   - `supporting_conditions.csv`: opportunity, condition, evidence_needed, next_step, priority, gap_ids.
   - `supporting_key_messages.csv`: message_id, message, figure, source_or_table, coverage_note.
   - `WP9_sources.csv` (new IDs from S9001), `WP9_gaps.csv` (update earlier gaps by keeping ID, description and impact and adding to the workaround; new IDs from G901).
C. `input_manifest.md` (format in `data_schemas.md` 10a).
---

### Save message (send in the same chat after the report)
```
Please do the save step now:
1. Save the full memo, exactly as written, as WP9_memo_v1.md, plus input_manifest.md.
2. Save each table as plain CSV (header row, no code fences, empty cells for
   unknowns) with the file names given in the Deliver section.
3. Put everything in one folder named 04_research/WP9_conclusions/ and give me
   the files to download.
4. Reply with every file name and row count, the ID ranges used, and anything
   that didn't fit the layouts.
```
Then upload the files to GitHub and the memo to the Project, and tell Claude (set-up chat) to check and load them. Claude then writes the report storyline and drafts the report.
