# WP2 – Demand assessment and outlook to 2035
Version: v2 · Date: 2026-12-08 · Status: ready to run (in parallel with WP3, WP4a, WP6)

## Paste into a new chat in the Tellurium Research Project (deep research on)

---
Work package WP2: Demand assessment and outlook to 2035.

Covers master brief section 4 (4.1–4.4). Read it in `master_brief.md`, plus `scope_changes.md`, `evidence_standard.md`, `definitions.md`, `units_and_conventions.md` and `data_schemas.md`, before starting.

Inputs from earlier work packages: `WP0_memo_v1.md` and `WP1_memo_v1.md` in the Project; in the Tellurium_2035 folder, `04_research\WP1_history_pricing\WP1_observations.csv` (historical consumption and end-use shares), `04_research\WP1_history_pricing\WP1_gaps.csv`, `04_research\WP0_framework\WP0_gaps.csv`, and `03_sources\source_register.csv` (S0001–S0102). Reuse a registered source's existing ID. Build on WP1's consumption findings rather than collecting them again – in particular: global consumption about 1,300 t in 2024 with 70–73% PV; the stale 40/30/15/5/10 USGS end-use split; First Solar 12.1 GW module output in 2023; the dated 91 t/GW intensity (2009); China's CdTe exports going to First Solar's Malaysia, Vietnam and India plants.

WP0/WP1 gaps for this WP: G008 (First Solar Te intensity, sourcing, contracts), G009 (demand outside CdTe), G016 (China consumption definitions – demand side), G030 (regional consumption), G034 (Vital 1,308 t consumption vs ~980 t USGS output). Report the outcome of each and update its status in your gaps CSV, keeping the original ID.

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
A. Memo with headings: Research cut-off date · Demand today by application and region · CdTe PV (capacity, intensity, competition, scenarios) · Thermoelectrics · Other applications · Demand forecast 2025–2035 · Key assumptions and sensitivities · Open questions and gaps.
B. CSV: `demand` (annual by scenario, application, region); `participants` rows for CdTe and thermoelectric manufacturers found (company IDs from C2001); `observations` rows if any (IDs from O2001).
C. New source rows (`sources` layout), IDs from S2001 upward.
D. Gap rows, new IDs from G201 upward (plus updated rows for the gaps above).

Labelling rule: a figure published by a source (including figures it marks as estimated) is `reported`, with "source estimate" in notes. Use `estimate` only for our own calculations and forecasts; forecast inputs we choose are `assumption`.

Constraints: public sources only; keep announced capacity separate from operating capacity; follow the evidence standard; do not guess figures from memory.

When finished, save the outputs to the Tellurium_2035 folder:
- `04_research\WP2_demand\WP2_memo_v1.md` (the memo exactly as written)
- `WP2_demand.csv`, `WP2_participants.csv`, `WP2_sources.csv`, `WP2_gaps.csv` (and `WP2_observations.csv` if any) in the same folder, using the `data_schemas.md` layouts exactly (plain CSV, header row, no code fences, empty cells for unknowns); any other table as `WP2_<short_name>.csv`
- do NOT edit `03_sources\source_register.csv` – other work packages are running at the same time; your new sources go only in `WP2_sources.csv` and will be merged later
- do not edit any other file
Then reply with every file path and row count, the ID ranges used, and anything that didn't fit the layouts.
---

## Notes for me (not pasted)
- Outputs go to `04_research/WP2_demand/` (the chat is asked to save them; if it doesn't, send the save message).
- WP2 is a good candidate to split into WP2a (CdTe) and WP2b (other uses) if the first run is thin.
