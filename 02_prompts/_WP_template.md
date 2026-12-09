# WPx – [Title]
Version: v1 · Date: YYYY-MM-DD · Status: draft / ready to run / run / reviewed

## Paste into a new chat in the Tellurium Research Project (Research turned on)

---
Work package WPx: [Title].

Covers master brief section(s): [n]. Read those sections of `master_brief.md`, plus `scope_changes.md`, `model_contract.md`, `evidence_standard.md`, `definitions.md` and `data_schemas.md`, before starting.

Inputs: [memos in the Project]; in the Tellurium_2035 folder, [files in 05_data\clean\ or 04_research\...], and `03_sources\source_register.csv`. Reuse a registered source's existing ID.

## Handoff and evidence
Verify inputs against the handoff manifest. Keep unavailable numeric cells blank, log gaps, and continue independent work. Use public evidence only. Follow the scope decisions and model contract. Verify the version and availability of expected inputs before using them.

Questions to answer:
1. …

Deliver:
A. Memo (Markdown), with these headings: [ … ], then "Open questions and gaps". State the research cut-off date at the top.
B. CSV in the `data_schemas.md` layouts, named `WPx_<layout>.csv`: [ … ]. Tables with no layout: `supporting_<name>.csv`.
C. Sources: new IDs from S[reserved block] upward.
D. Gaps: updated rows for earlier gaps (keep their IDs); new IDs from G[reserved block] upward.
E. `input_manifest.md` (format in `data_schemas.md` 10a).

Constraints: public sources only; leave unknown numbers blank; follow the evidence standard; do not guess figures from memory.
---

## After the report arrives, send this save message in the same chat
```
Please do the save step now, writing to the Tellurium_2035 project folder
(C:\Users\BriannaDickey\Desktop\Tellurium_2035):
1. Create 04_research\WPx_<name>\ and save the full memo, exactly as written,
   as WPx_memo_v1.md, plus input_manifest.md.
2. Save each table as plain CSV in that folder, using the data_schemas.md
   layouts exactly (header row, no code fences, empty cells for unknowns):
   [file list]. Any other table: supporting_<name>.csv.
3. Do NOT edit 03_sources\source_register.csv or any other file.
4. Reply with every file path and row count, the ID ranges used, and
   anything that didn't fit the layouts.
```
Then: upload the memo to the Project and tell Claude (set-up chat) to check and load it.

## Reserved ID blocks
WP3 exp S3101/G311/M0101 · WP4a exp S4601/G461/R0201 · WP4c S4401/G441/C4401 · WP5 S5001/G501/C5001 · WP6 S6001/G601 · WP7 S7001/G701/C7001 · WP8 S8001/G801/A8 · WP9 S9001/G901
