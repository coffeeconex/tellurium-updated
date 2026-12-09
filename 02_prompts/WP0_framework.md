# WP0 – Framework, data landscape and gap map
Version: v1 · Date: 2026-12-07 · Status: draft

## Paste into a new chat in the Tellurium Research Project (deep research on)

---
Work package WP0: Framework, data landscape and gap map.

Covers master brief sections 1, 2 and 17. Read those sections of `master_brief.md`, plus `scope_changes.md`, `evidence_standard.md`, `definitions.md`, `units_and_conventions.md`, `public_sources_guide.md` and `data_schemas.md`, before starting.

Inputs from earlier work packages: none.

This WP does not estimate the market. It maps what public data exists so that every later WP knows where to look and what it will not find.

Questions to answer:
1. For each value-chain stage in `definitions.md` (RES → SEC), which public sources report tellurium data, for which years, countries and units? How reliable is each?
2. What do the latest USGS Mineral Commodity Summaries and Minerals Yearbook report for world tellurium production, by country, and which major producing countries are not reported or are withheld? How has USGS's coverage changed since 2010?
3. Which national customs lines identify tellurium separately (China, Japan, South Korea, US, EU, Canada, others)? Give the codes, what they cover (metal, waste and scrap, compounds) and their limitations.
4. What public price indicators exist, and what is each one's basis (purity, location, frequency)?
5. Where do public sources conflict most (e.g. world production totals, China's output)? List the main discrepancies to be resolved in later WPs.
6. What can public data not answer? Rank the gaps by impact on the study's conclusions.

Deliver:
A. Memo (Markdown) with headings: Research cut-off date · Data landscape by stage · Production statistics and coverage · Trade data and HS/national codes · Price indicators · Key discrepancies · Gap map (ranked) · Implications for WP1–WP9 · Open questions and gaps.
B. CSV: `observations` layout for any headline figures collected (e.g. USGS world production by year and country).
C. New source-register rows (`sources` layout), numbered from S0001.
D. Gap rows (`gaps` layout), IDs G001 onward.

Constraints: public sources only; follow the evidence standard; do not guess figures from memory.
---

## Notes for me (not pasted)
- Save outputs to `04_research/WP0_framework/`.
- After WP0, update `public_sources_guide.md` with anything new it found, and upload the WP0 memo to the Project.
