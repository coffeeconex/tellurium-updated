# WP2 rerun – Demand assessment and outlook to 2035 (full Research run)
Version: v3 · Date: 2026-12-08 · Status: ready to run once Research usage resets

## Paste into a new chat in the Tellurium Research Project (Research turned on)

---
Work package WP2 (rerun with Research): Demand assessment and outlook to 2035.

Covers master brief section 4 (4.1–4.4). Read it in `master_brief.md`, plus `scope_changes.md`, `evidence_standard.md`, `definitions.md`, `units_and_conventions.md` and `data_schemas.md`, before starting.

A first draft of WP2 already exists, made with ordinary web search only: `04_research\WP2_demand\` in the Tellurium_2035 folder (`WP2_memo_v1.md` and its CSVs, sources S2001 onward). Read it first. Your job is a full research run that supersedes it: verify its figures against primary sources, fill its gaps, replace weak evidence with stronger evidence, and say in the memo what changed from the draft and why. Reuse the draft's source IDs where you cite the same source.

Other inputs: `WP0_memo_v1.md` and `WP1_memo_v1.md` in the Project; in the folder, `04_research\WP1_history_pricing\WP1_observations.csv` (historical consumption and end-use shares), `04_research\WP1_history_pricing\WP1_gaps.csv`, `04_research\WP0_framework\WP0_gaps.csv`, and `03_sources\source_register.csv` (S0001–S0102). Reuse a registered source's existing ID. Build on WP1's consumption findings: global consumption about 1,300 t in 2024 with 70–73% PV; the stale 40/30/15/5/10 USGS end-use split; First Solar 12.1 GW module output in 2023; the dated 91 t/GW intensity (2009); China's CdTe exports going to First Solar's Malaysia, Vietnam and India plants.

Gaps for this WP: G008 (First Solar Te intensity, sourcing, contracts), G009 (demand outside CdTe), G016 (China consumption definitions – demand side), G030 (regional consumption), G034 (Vital 1,308 t consumption vs ~980 t USGS output), plus the gaps the draft logged in `WP2_gaps.csv`. Report the outcome of each and update its status, keeping the original ID.

Questions to answer:
1. CdTe PV (the main driver):
   a. Current CdTe module manufacturing capacity and output by company and plant (First Solar and others, including Chinese CdTe producers), with announced expansions marked separately.
   b. Tellurium intensity (t Te per GW): published values over time, what drives the decline (thinner absorber layers, efficiency gains, material utilisation, in-house scrap recycling), and a defensible range for 2025, 2030 and 2035. State whether each value is gross Te consumed or net of recycled manufacturing scrap.
   c. CdTe's position against crystalline silicon and other PV technologies; policy drivers for CdTe (e.g. US manufacturing incentives, localisation) and threats.
   d. Low/base/high CdTe production paths to 2035 and resulting Te demand.
2. Thermoelectrics (mainly Bi2Te3): current demand, applications (electronics cooling, data centres, automotive, waste heat, defence), adoption barriers, competing materials, growth scenarios.
3. Other uses (metallurgical additives, steel and copper machinability, lead alloys, rubber vulcanisation, semiconductors/IR detectors, phase-change memory, chemicals, emerging uses): for each, current consumption, growth, intensity, substitution risk. Mark each as established, emerging or speculative.
4. Combine into annual demand 2025–2035 by application and region, low/base/high, with the key assumptions in a table. Use scenario = actual for historical years.
5. Which assumptions move the 2035 total the most?

Deliver:
A. Memo with headings: Research cut-off date · Changes from the draft · Demand today by application and region · CdTe PV (capacity, intensity, competition, scenarios) · Thermoelectrics · Other applications · Demand forecast 2025–2035 · Key assumptions and sensitivities · Open questions and gaps.
B. CSV: `demand` (full replacement for the draft's demand table); `participants` (full list, draft rows kept or corrected; new company IDs from C2501); `observations` if any (new IDs from O2501).
C. Sources: the full list you cite, reusing existing IDs; new IDs from S2501 upward.
D. Gaps: updated rows for the gaps above; new IDs from G251 upward.

Labelling rule: a figure published by a source (including figures it marks as estimated) is `reported`, with "source estimate" in notes. Use `estimate` only for our own calculations; forecast inputs we choose are `assumption`.

Constraints: public sources only; keep announced capacity separate from operating capacity; follow the evidence standard; do not guess figures from memory.

When finished, save the outputs to the Tellurium_2035 folder in a NEW folder, `04_research\WP2_demand_v2\`:
- `WP2_memo_v2.md` (the memo exactly as written)
- `WP2_demand.csv`, `WP2_participants.csv`, `WP2_sources.csv`, `WP2_gaps.csv` (and `WP2_observations.csv` if any), using the `data_schemas.md` layouts exactly (plain CSV, header row, no code fences, empty cells for unknowns); any other table as `WP2_<short_name>.csv`
- do NOT change anything in `04_research\WP2_demand\` (the draft stays as it is)
- do NOT edit `03_sources\source_register.csv`; sources will be merged later
- do not edit any other file
Then reply with every file path and row count, the ID ranges used, and anything that didn't fit the layouts.
---

## Notes for me (not pasted)
- If Research still won't start, wait rather than letting it fall back to ordinary search: the draft already covers that.
- After it finishes: Claude checks v2 against the draft and the schemas; v2 supersedes v1 at merge.
