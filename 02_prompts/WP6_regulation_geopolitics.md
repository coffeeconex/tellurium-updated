# WP6 – Regulation, trade policy and geopolitical risk
Version: v4 · Date: 2026-12-09 · Status: ready to run

## Paste into a new chat in the Tellurium Research Project (Research turned on)

---
Work package WP6: Regulation, trade policy and geopolitical risk.

Covers master brief section 11 (11.1–11.4). Read it in `master_brief.md`, plus `scope_changes.md`, `model_contract.md`, `evidence_standard.md` and `data_schemas.md`, before starting.

Inputs: `WP0_memo_v1.md` (MOFCOM/GAC Announcement No. 10 of 2025, tariff codes, early trade effects – build on it), `WP1_memo_v1.md` (trade flows and price effects of China's licensing), `WP4b_memo_v1.md` and `WP4a_expansion_memo.md` (slime and intermediate flows, producing countries) in the Project; in the Tellurium_2035 folder, `05_data\clean\gaps.csv` and `03_sources\source_register.csv`. Reuse a registered source's existing ID.

## Handoff and evidence
Verify inputs against the handoff manifest. Keep unavailable numeric cells blank, log gaps, and continue independent work. Use public evidence only. Own legal status. Align policy dates, product scope and jurisdiction to WP1 trade records. Record access restrictions separately from physical output.

Gaps for this WP: G005 (regulatory side: how slimes and Cu2Te move across borders), G006 (China export volumes under licensing), G015 (Japan/Korea tariff lines), G017 (HS lines for Te scrap and compounds). Report the outcome of each and update its status, keeping the original ID.

Questions to answer:
1. China: current export-control and licensing rules covering tellurium and tellurium products/technologies – the legal instruments, dates, products covered, how they are enforced, any suspensions or exemptions, and observed effects on export volumes and prices. Give the current status as of the research date with sources.
2. Critical-mineral status of tellurium in: US, EU (CRM Act lists – critical and strategic), UK, Canada, Australia, Japan, South Korea, China, India, and any other producing country where it matters for access (e.g. the DRC, Zambia, Kazakhstan, Indonesia, Russia). For each: is Te listed, since when, and what practical support or obligations follow (funding, stockpiling, permitting fast-track, offtake, tariffs, tax credits, export restrictions on slimes or concentrates).
3. US policy relevant to CdTe and domestic supply chains (manufacturing tax credits, tariffs, any changes since the IRA), and EU Net-Zero Industry Act effects.
4. Environmental and permitting rules for anode-slime handling, hydrometallurgical plants, hazardous waste, emissions, occupational exposure (Te, Cd, Se), solar panel recycling, and transboundary movement of slimes and scrap (Basel Convention, OECD rules). Which are the biggest permitting risks for a new Te processing plant, by region?
5. Geopolitical and supply-chain risks: concentration in China, sanctions (incl. Russia), US–China competition, shipping, dependence on few processors and reagents. Which countries benefit from diversification? Implications for stockpiling, long-term contracts and regional refining.

Deliver:
A. Memo with headings: Research cut-off date · China export controls · Critical-mineral classifications · Solar and industrial policy · Environmental and permitting regulation · Geopolitical risk assessment · Implications · Open questions and gaps.
B. CSV: `WP6_policy.csv` (one row per jurisdiction × instrument).
C. Sources: new IDs from S6001 upward.
D. Gaps: updated rows for the gaps above; new IDs from G601 upward.
E. `input_manifest.md` (format in `data_schemas.md` 10a).

Constraints: public sources only; cite the official instrument wherever possible (grade A); policy changes fast – date every statement; follow the evidence standard.
---

## After the report arrives, send this save message in the same chat
```
Please do the save step now, writing to the Tellurium_2035 project folder
(C:\Users\BriannaDickey\Desktop\Tellurium_2035):
1. Create 04_research\WP6_regulation\ and save the full memo, exactly as
   written, as WP6_memo_v1.md, plus input_manifest.md.
2. Save each table as plain CSV in that folder, using the data_schemas.md
   layouts exactly (header row, no code fences, empty cells for unknowns):
   WP6_policy.csv, WP6_sources.csv, WP6_gaps.csv. Any other table:
   supporting_<name>.csv.
3. Do NOT edit 03_sources\source_register.csv or any other file.
4. Reply with every file path and row count, the ID ranges used, and
   anything that didn't fit the layouts.
```
Then: upload WP6_memo_v1.md to the Project and tell Claude (set-up chat) to check and load it.
Re-run the China section shortly before final delivery; it is the most likely to change.
