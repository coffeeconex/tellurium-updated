# WP1 – Historical market and pricing (2010–present)
Version: v2 · Date: 2026-12-08 · Status: ready to run

## Paste into a new chat in the Tellurium Research Project (deep research on)

---
Work package WP1: Historical market and pricing, 2010 to the latest available year.

Covers master brief section 3 and the historical parts of section 10. Read those sections of `master_brief.md`, plus `scope_changes.md` (note SC-01: no paid price agencies), `evidence_standard.md`, `definitions.md`, `units_and_conventions.md` and `data_schemas.md`, before starting.

Inputs from earlier work packages: `WP0_memo_v1.md` (data landscape, sources, discrepancies and gap map) in the Project, and the WP0 files in the Tellurium_2035 folder: `04_research\WP0_framework\WP0_observations.csv` and `03_sources\source_register.csv` (sources S0001–S0068). Reuse existing source IDs where a source is already registered; build on WP0's figures rather than collecting them again.

WP0 follow-ups this WP must handle (report the outcome of each in the memo and update the gap's status in WP1_gaps.csv, keeping its original ID):
- G013: retrieve USGS MCS editions 2011–2014 (and Data Series 140 if available) to fill 2010–2012.
- G006: China tellurium metal export tonnages and values (GAC code 2804500001), 2023–2026.
- G007: best public price history; paid benchmarks stay a gap.
- G016: Chinese consumption conflict (Antaike 600 t vs CNIA 262 t) – explain the definitions if possible.
- Verify against the original PDFs the values WP0 took from search snippets only (sources S0003, S0004, S0007–S0011, S0013, S0019–S0021), especially China's 2023 revision from 430 t to 725 t. Record corrections.
- Add observation rows for figures WP0 left only in its memo (MCS 2026 capacity for Bulgaria, Canada, South Africa, Sweden; MYB 2018/2020 values for Japan, Russia, Sweden, Canada, Uzbekistan; BGS 2013–2016 China; WMD 2020 and 2022 world totals; 2021 US trade; USGS prices 2018–2021).
- Put all price data in the `prices` layout, including the price figures WP0 placed in observations (O0063–O0075, O0114–O0120); reference the original obs_id in notes.

Questions to answer:
1. Global refined tellurium production by country, annually from 2010. Where sources disagree, show each and choose a preferred series.
2. Consumption by application and by region over the same period: what public evidence exists, and what is the best supported estimate?
3. Trade flows: main exporters and importers of tellurium (metal, compounds, scrap) from customs data; how the pattern has shifted, especially China's exports.
4. Market size by volume and value (volume × indicative price), with the method stated.
5. Industry structure today: main producing countries, processing centres, consuming countries and companies; the extent of captive supply (e.g. long-term producer–consumer agreements) versus merchant sales, as far as public evidence shows.
6. Prices: build the best public annual series (and quarterly/monthly where available) from 2010, by purity and location basis. Include customs unit values as a cross-check. Explain the main price movements (e.g. supply disruptions, Chinese policy, CdTe demand, new refinery output) with dated evidence.
7. Inventory and liquidity: what is publicly known.
8. How transparent and reliable is the published data overall?

Deliver:
A. Memo with headings: Research cut-off date · Production history · Consumption history · Trade flows · Market size · Industry structure and contracting · Price history and drivers · Inventories and liquidity · Data reliability · Open questions and gaps.
B. CSV: `observations` (production, consumption, trade), obs_id from O0126; `prices`.
C. New source-register rows from S0069.
D. Gap rows from G020.

Labelling rule: a figure published by a source (including figures the source itself marks as estimated, such as USGS "e" values) is `reported`; put "source estimate" in notes. Use `estimate` only for figures we calculate or judge ourselves.

Constraints: public sources only; label every price series "indicative"; follow the evidence standard; do not guess figures from memory.

When finished, save the outputs to the Tellurium_2035 folder:
- `04_research\WP1_history_pricing\WP1_memo_v1.md` (the memo exactly as written)
- `04_research\WP1_history_pricing\WP1_observations.csv`, `WP1_prices.csv`, `WP1_sources.csv`, `WP1_gaps.csv`, using the `data_schemas.md` layouts exactly (plain CSV, header row, no code fences, empty cells for unknowns); any other table as `WP1_<short_name>.csv`
- append the new source rows to `03_sources\source_register.csv` without changing existing rows
- do not edit any other file
Then reply with every file path and row count, the last source, obs and gap IDs used, and anything that didn't fit the layouts.
---

## Notes for me (not pasted)
- Save outputs to `04_research/WP1_history_pricing/` (the prompt asks the chat to do this itself).
