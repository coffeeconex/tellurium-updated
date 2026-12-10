# WP8b – Grade and purity, company profiles and fundamentals tables
Version: v1 · Date: 2026-12-10 · Status: run after WP8 step 2b (built), before WP9

Fills the evidence the report needs that the model does not yet hold (SC-10): which grades of tellurium are made and needed, profiles of five companies, property and substitute tables, and published forecasts to compare against. Claude (set-up chat) turns the grade tables into model rules afterwards; this run does not write model rows.

## Paste into a new chat in the Tellurium Research Project (Research turned on)

---
Work package WP8b: tellurium product grades and purity, five company profiles, fundamentals tables and published forecasts.

Read in this Project: `master_brief.md` (sections 2, 4, 6, 10, 12, 13), `scope_changes.md` (SC-01 to SC-10), `evidence_standard.md`, `definitions.md`, `units_and_conventions.md`, `data_schemas.md` and the WP memos (WP2, WP4a, WP4b, WP4c, WP5, WP7 and WP8 matter most). The project data are public on GitHub at https://github.com/coffeeconex/tellurium-updated (for example `05_data/clean/participants.csv`, `refineries.csv`, `observations.csv`, `prices.csv`, `sources.csv`). If you cannot open them, work from the memos and say so in the input manifest. Reuse an existing source ID where the same document is already registered; otherwise give new IDs.

## Rules
Public sources only (SC-01). Every number carries source, date, unit, Te basis (contained Te or gross product), value type and confidence A–D. Never present capacity, design figures or company aspirations as output. Leave unknown numbers blank and log a gap. Where sources conflict, show each value and say which you prefer and why. State the research cut-off date at the top.

Current model, for context (identified market, partial coverage): 2025 demand 1,317 t vs supply 1,419 t; base 2030 +204 t, 2035 +451 t; high 2030 −188 t. CdTe solar is about three-quarters of demand and needs 5N–6N tellurium (WP2). The model does not yet split supply or demand by grade.

## Part A – Grade and purity (main task)
1. **Grade ladder.** Define the traded forms and grades: crude tellurium and tellurium-bearing intermediates (Cu2Te, tellurium mud, TeO2), refined metal 2N–4N, high purity 5N, 6N, 7N, and compounds (CdTe, CdZnTe, HgCdTe, Bi2Te3, ZnTe). For each: typical specification (purity and key impurities), how it is made, who buys it, and trade codes where known.
2. **What each use needs.** For every end use in the model (CdTe solar, thermoelectric, metallurgical, rubber/chemical, semiconductor and infrared detectors, phase-change memory, other), the grade and form bought, qualification requirements and how long qualification takes. Give the share of each use's tellurium bought at each grade, with low/base/high where evidence allows.
3. **Who makes which grade.** For every producer and refiner you can identify (start from `refineries.csv` and `participants.csv`, roles te_refiner, hpt_producer, compound_producer, recycler), the highest grade made, product forms, stated capacity by grade and any reported output, with dates. Separate capacity from output. Include purification capacity outside China (5N Plus, Mitsubishi Materials, Pan Pacific/JX, Umicore, Apollo Solar, Firebird and others you find) and in China (Vital Materials and others).
4. **Conversion and yield.** Purification routes from 4N to 5N–7N (zone refining, vacuum distillation, electrorefining), step yields and losses, and where high-purity scrap is recycled back.
5. **Price by grade.** Public prices or premia for 4N vs 5N+ metal, TeO2 and CdTe, with basis, location and date.
6. **High-purity balance inputs.** From the above, the evidence needed to compare 5N+ supply with 5N+ demand in 2025, 2030 and 2035: which tonnes are high-purity capable, which are not, and what is unknown. Do not compute a final balance; give the inputs and your reasoning.

## Part B – Five company profiles
For **First Solar, Boliden (Kankberg), Korea Zinc, 5N Plus and Jiangxi Copper**:
- Highlights: ownership, sites, tellurium role, products and grades, stated capacity and reported output (each on its own basis), customers and suppliers, latest status.
- Dated milestones: every dated event with a figure (capacity, output, contract, investment, permit, incident), its basis and source.
- Reported figures against the model's view: what the company reports versus the tonnage the model uses (from the WP8 memo addendum and `supporting_korea_evidence.csv` for Korea Zinc).
- What would change the view: the disclosures or events that would move our numbers.
- Process route: the steps from feed to saleable product, each labelled commercial, demonstration, pilot, design or unconfirmed.
If you find strong evidence that Vital Materials matters more to the high-purity market than one of the five, profile it as well and say why.

## Part C – Fundamentals tables
1. Tellurium's physical and chemical properties (atomic data, density, melting and boiling points, semiconducting properties, toxicity) from reference sources.
2. Substitutes by use: CdTe against crystalline silicon, CIGS and perovskite; Bi2Te3 against other thermoelectric materials; selenium, bismuth or other additives in metallurgy and rubber. For each: the property or performance that matters, the comparison, cost where public, and how likely switching is by 2035.
3. Abundance and occurrence: crustal abundance, tellurium minerals, typical grades in copper, gold and lead-zinc ores and in anode slimes.

## Part D – Published forecasts
Every public forecast of tellurium demand, supply or balance for any year to 2035 (agencies, academic studies, companies, analysts with free summaries): the figure, year, basis, scenario and source, so the report can place our cases among them.

## Deliver
A. Memo with headings: Research cut-off date · Summary · Grade ladder · Grade needed by use · Who makes which grade · Purification and yields · Prices by grade · High-purity balance inputs · Company profiles (one section each) · Properties, substitutes and occurrence · Published forecasts · Open questions and gaps.
B. CSV (plain, header row, blank cells for unknowns):
   - `WP8b_observations.csv` (observations layout; IDs from O88001): every number found, including grade capacity and output by plant.
   - `WP8b_sources.csv` (sources layout; new IDs S8801–S8999).
   - `WP8b_gaps.csv` (gaps layout; update earlier gaps by keeping their IDs, description and impact and adding to the workaround; new IDs G861–G899).
   - `supporting_grade_demand.csv`: application, grade_needed, product_form, share_low, share_base, share_high, qualification_note, value_type, source_ids, confidence, notes.
   - `supporting_grade_supply.csv`: entity, company_id, refinery_id, country, product_form, max_purity, capacity_t, output_t, year, value_type, source_ids, confidence, notes.
   - `supporting_company_profiles.csv`: company, company_id, section, field, value, date, basis, source_ids, confidence, notes.
   - `supporting_company_milestones.csv`: company, company_id, date, event, figure, unit, basis, source_ids, confidence.
   - `supporting_properties.csv`, `supporting_substitutes.csv`, `supporting_published_forecasts.csv` (your own clear column layouts, each with source_ids and confidence).
C. `input_manifest.md` (format in `data_schemas.md` 10a).
---

### Save message (send in the same chat after the report)
```
Please do the save step now:
1. Save the full memo, exactly as written, as WP8b_memo_v1.md, plus input_manifest.md.
2. Save each table as plain CSV (header row, no code fences, empty cells for
   unknowns) with the file names given in the Deliver section.
3. Put everything in one folder named 04_research/WP8b_grade_profiles/ and give
   me the files to download.
4. Reply with every file name and row count, the ID ranges used, and anything
   that didn't fit the layouts.
```
Then upload the files to GitHub (folder `04_research/WP8b_grade_profiles/`) and the memo to the Project, and tell Claude (set-up chat) to check and load them.
