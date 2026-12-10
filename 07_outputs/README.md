# Deck build (SFA tellurium report)

Builds `SFA_Tellurium_draft.pptx` from the SFA template (`SFA_Tellurium.pptx`, placed one folder up as `sfa_template.pptx`)
and the model files in this repository (set `REPO` to the repository root; default `/home/claude/coffeeconex/tu_s2`).

    python3 deck.py SFA_Tellurium_draft.pptx            # whole deck
    python3 deck.py out.pptx ch05,ch06                  # selected sections

Sections, in report order: front, exec, tables, ch01–ch12, appendix, refs.
Files: `deck_lib.py` (slide builders), `clone.py` (template slide cloning), `pptlib.py` (text, table and chart helpers),
`data.py` (model series), `map_slide.py` + `sites.csv` (world map), one file per chapter group, `appendix.py` (profiles,
methods, gap ledger, references built from the source IDs cited on the slides). `render.sh` validates and renders a PDF for checking.
All numbers are pulled from the model at build time; re-run after any model change.
