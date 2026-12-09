# WP5 input manifest

WP5 – Recycling and secondary tellurium supply. Research cut-off 2026-12-09. Files saved 2026-12-09.

| input | path_or_identifier | version_or_date | owner_wp | status | impact_and_fallback |
|---|---|---|---|---|---|
| Master brief (s7; recycling parts of 4.1 and 13) | master_brief.md (Project) / 00_brief/master_brief.md | 2026-12-07 | - | available | - |
| Scope changes | scope_changes.md (SC-01 to SC-05) | 2026-12-09 | - | available | SC-05: WP5 builds the cohort handoff WP2 did not produce |
| Model contract | model_contract.md / 01_method/model_contract.md | 2026-12-09 | - | available | Gross-intensity case: captive scrap loop counted once as SEC supply (see memo) |
| Evidence standard | evidence_standard.md | 2026-12-09 | - | available | - |
| Definitions | 01_method/definitions.md | 2026-12-09 | - | available | - |
| Units and conventions | units_and_conventions.md | 2026-12-07 | - | available | - |
| Data schemas | data_schemas.md | 2026-12-09 | - | available | - |
| Handoff manifest | 04_research/README.md | 2026-12-09 | - | available | WP5 expects WP2 cohorts: missing (see below) |
| WP1 memo | WP1_memo_v1.md (Project) | 2026-12-08 | WP1 | available | Consulted by search only (inventories, Fanya stock, data reliability) |
| WP2 memo | WP2_memo_v2.md (Project) | 2026-12-08 | WP2 | available | Source of gross-intensity finding and G201/G034 |
| WP4b memo | WP4b_memo_v1.md (Project) | 2026-12-09 | WP4b | available | Not read directly; the 2025 identified-supply total (~1,025 t) came from supply.csv |
| CdTe demand | 05_data/clean/demand.csv | 2026-12-09 (mtime) | WP2/WP8 | partial | Forecast cdte_pv rows only for 2026, 2030, 2035 (base); other years and low/high taken from WP2 memo totals and interpolated. (An earlier note said the 2024 North America row appears twice; that was an artefact of the check command, not the file — corrected 2026-12-09) |
| CdTe capacity | 04_research/WP2_demand_v3/supporting_cdte_capacity.csv | SC-05 snapshot | WP2 | available | Manufacturing sites, not installation regions |
| CdTe intensity | 04_research/WP2_demand_v3/supporting_intensity.csv | SC-05 snapshot | WP2 | available | All values gross or deposited; none net of scrap |
| WP2 assumptions | 04_research/WP2_demand_v3/WP2_assumptions.csv | SC-05 snapshot | WP2 | available | Scrap credit 10–25% noted, not applied to demand |
| Supply | 05_data/clean/supply.csv | 2026-12-09 (mtime) | WP3–WP4/WP8 | available | No existing recycling rows; 2025 actual rows sum to ~1,026 t |
| Gaps | 05_data/clean/gaps.csv | 2026-12-09 (mtime) | all | available | G501–G503 already used by WP4a, so new WP5 gaps start at G510 |
| Source register | 03_sources/source_register.csv | 2026-12-09 (mtime) | WP0 | available | Not edited. Reused IDs: S0001, S0046, S0050, S0087, S0088, S2014, S2016, S4040. No S5xxx IDs pre-existing |
| Installation-cohort handoff | WP2_cohorts.csv | - | WP2 | missing | Built here as WP5_cohorts.csv (First Solar proxy; installation region from 10-K sales shares; G511) |
| Existing cohorts/retirements | 05_data/clean/cohorts.csv, retirements.csv | 2026-12-09 | WP8 | available | Header-only |

## Changes made at the save step (research content unchanged)

- **Source IDs.** Placeholders from the research run were mapped to registered IDs: EX-Joule2026→S2014, EX-Marwede2012→S2016, EX-FSLR10K2025→S0046, EX-5NPlus-PR2024→S0087, EX-5NPlus-AIF2025→S0088, EX-MMC-Naoshima→S4040. S5032 (SCRREEN2 factsheet) duplicated S0050 and was dropped in favour of S0050. EX-FS-CRR2025 was not in the register and became new source S5003. "WP2" in source_ids was replaced by S2014;S0046 (WP2's basis sources), with "driver from WP2 demand.csv" in the notes.
- **Retirements.** The research run gave fleet-level rows (CH-FLEET-L/B/H) that matched no cohort ID. Retirements were recomputed per cohort with the stated Weibull (T = 30; α = 5.3759/3.5/2.4928) and fleet-weighted collection and recovery. Fleet totals match the research run (e.g. base 2030 ≈ 40 t Te, 2035 ≈ 98 t). The original fleet table is kept as supporting_retirements_fleet.csv.
- **Supply.** Stable flow IDs were assigned: F5-001 is the new-scrap loop, F5-002 the EOL loop and F5-003 thermoelectric scrap (count = no). asset_id was set to C5001 (First Solar) instead of FSLR-LOOP; region "GLB" was changed to World, with the countries in the notes; match_key was left blank (WP8 assigns it).
- **Participants.** Roles were mapped to controlled values. The combined e-scrap smelter row was split into C5006–C5009.
- **Memo.** The inline CSV blocks were replaced by a pointer to the CSV files; a list of reference links for the [n] marks was appended.
- **Gap IDs (load step).** The loader accepts one gap ID per cell. Three cohort rows (CH-EU-2011, CH-US-2016, CH-US-2020) had two; the second ID was moved into the notes ("also G512").
- **Merchant split (2026-12-09, SC-06).** End-of-life rows F5-002 were split into a captive share (F5-002) and a merchant share (F5-004; 0/5/10% low/base/high); totals unchanged. Supply rows 65 → 95.
