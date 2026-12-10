# WP8 build report

- Demand: 271 rows from 04_research/WP2_demand_v3/supporting_demand_annual.csv
- Demand values withheld (no source in WP2): other_emerging, phase_change_memory; 4 t in 2025 - coverage stays partial until sourced
- History 2010: WP1 world total is a range (450-500 t); country lines only, coverage partial
- History 2011: WP1 world total is a range (500-550 t); country lines only, coverage partial
- History 2012: WP1 world total is a range (550-600 t); country lines only, coverage partial
- History 2018: country lines exceed WP1 world total by 3 t - review in 2a
- History 2010-2024: country lines from WP1/WP3 plus residual to WP1 world total; 8 ties flagged for 2a
- Supply: 456 rows (97 history rows; 11 pre-2025 candidate rows replaced by the history lines)
- End-use history 2010-2023 (exhibits only, not in Balance): 68 rows -> supporting_demand_history.csv
- D01 fill supply asset_id=M0001 years=2026-2035 scenarios=low;base;high: 27 rows
- D28 set supply flow_id=F8-cu_refinery_new_circuit_Rest_of_world years=all scenarios=high: 10 rows
- D29 scale supply flow_id=F8-cu_refinery_new_circuit_Rest_of_world years=all scenarios=high: 10 rows
- D46 set supply flow_id=F5-002 years=2035 scenarios=high: 1 rows
- D47 set supply flow_id=F5-004 years=2035 scenarios=high: 1 rows
- D48 scale supply flow_id=F5-002 years=2035 scenarios=high: 1 rows
- D49 scale supply flow_id=F5-004 years=2035 scenarios=high: 1 rows
- D02 exclude supply probability_class=speculative years=all scenarios=all: 36 rows
- D03 add supply =F8-CRUCIBLE years=2030-2035 scenarios=high: 6 rows
- D24 add supply =F8-KOREA_ZINC years=2022 scenarios=actual: 1 rows
- D25 add supply =F8-KOREA_ZINC years=2023 scenarios=actual: 1 rows
- D26 add supply =F8-KOREA_ZINC years=2024 scenarios=actual: 1 rows
- D10 add supply =F8-KOREA_ZINC years=2025 scenarios=actual: 1 rows
- D11 add supply =F8-KOREA_ZINC years=2026-2035 scenarios=low: 10 rows
- D12 add supply =F8-KOREA_ZINC years=2026-2035 scenarios=base: 10 rows
- D13 add supply =F8-KOREA_ZINC years=2026-2035 scenarios=high: 10 rows
- D15 add demand =D-HIST2022-cdte_pv years=2022 scenarios=actual: 1 rows
- D16 add demand =D-HIST2022-thermoelectric years=2022 scenarios=actual: 1 rows
- D17 add demand =D-HIST2022-metallurgical years=2022 scenarios=actual: 1 rows
- D18 add demand =D-HIST2022-rubber_chemical years=2022 scenarios=actual: 1 rows
- D19 add demand =D-HIST2022-semiconductor_ir years=2022 scenarios=actual: 1 rows
- D20 add demand =D-HIST2022-other years=2022 scenarios=actual: 1 rows
- D23 exclude demand region=World years=2022 scenarios=actual: 6 rows
- D27 set supply asset_id=M0001 years=2031-2035 scenarios=low: 5 rows
- D30 set supply asset_id=R0045 years=2026-2035 scenarios=low;base;high: 30 rows
- D31 set supply = years=2013;2014;2015;2019 scenarios=actual: 30 rows
- D32 set supply flow_id=F1-OTHER years=2018 scenarios=actual: 0 rows
- D04 copy_scenario supply =base years=all scenarios=stress_low_scrap_recovery: 210 rows
- D05 scale supply flow_id=F5-001 years=2026-2035 scenarios=stress_low_scrap_recovery: 10 rows
- D06 copy_scenario supply =base years=all scenarios=stress_low_cdte_intensity: 210 rows
- D07 scale demand application=cdte_pv years=2026-2035 scenarios=stress_low_cdte_intensity: 19 rows
- D33 scale supply flow_id=F5-001 years=2026-2035 scenarios=stress_low_cdte_intensity: 10 rows
- D08 copy_scenario supply =base years=all scenarios=stress_crucible_full: 210 rows
- D09 add supply =F8-CRUCIBLE years=2030-2035 scenarios=stress_crucible_full: 6 rows
- D21 copy_scenario supply =base years=all scenarios=stress_korea_excluded: 210 rows
- D22 exclude supply flow_id=F8-KOREA_ZINC years=2026-2035 scenarios=stress_korea_excluded: 10 rows
- D34 copy_scenario supply =high years=all scenarios=stress_joint_tight: 206 rows
- D35 exclude supply flow_id=F8-CRUCIBLE years=2030-2035 scenarios=stress_joint_tight: 6 rows
- D36 exclude supply asset_id=R0045 years=2026-2035 scenarios=stress_joint_tight: 10 rows
- D37 exclude supply flow_id=F8-cu_refinery_new_circuit_Rest_of_world years=2026-2035 scenarios=stress_joint_tight: 10 rows
- D38 scale supply flow_id=F8-KOREA_ZINC years=2026-2035 scenarios=stress_joint_tight: 10 rows
- D39 scale supply flow_id=F5-001 years=2026-2035 scenarios=stress_joint_tight: 10 rows
- D40 coverage supply = years=2010-2012 scenarios=actual: 3 rows
- D41 coverage supply = years=2013-2025 scenarios=actual: 13 rows
- D42 coverage demand = years=2010-2023 scenarios=actual: 14 rows
- D43 coverage demand = years=2024-2025 scenarios=actual: 2 rows
- D44 coverage supply = years=2026-2035 scenarios=low;base;high: 30 rows
- D45 coverage demand = years=2026-2035 scenarios=low;base;high: 30 rows
- D50 copy_scenario supply =base years=all scenarios=stress_captive_low: 210 rows
- D51 scale supply flow_id=F5-001 years=2026-2035 scenarios=stress_captive_low: 10 rows

| year | scenario | demand_t | supply_t | coverage D/S |
|---|---|---|---|---|
| 2010 | actual |  | 89 | unknown/partial |
| 2015 | actual |  | 411 | unknown/partial |
| 2020 | actual |  | 814 | unknown/partial |
| 2024 | actual | 1304 | 1372 | partial/partial |
| 2025 | actual | 1317 | 1419.4 | partial/partial |
| 2026 | base | 1368.4 | 1423.4 | partial/partial |
| 2026 | high | 1494.7 | 1490.9 | partial/partial |
| 2026 | low | 1270.9 | 1316.4 | partial/partial |
| 2026 | stress_captive_low | 1368.4 | 1296.32 | partial/partial |
| 2026 | stress_crucible_full | 1368.4 | 1423.4 | partial/partial |
| 2026 | stress_joint_tight | 1494.7 | 1395.35 | partial/partial |
| 2026 | stress_korea_excluded | 1368.4 | 1208.4 | partial/partial |
| 2026 | stress_low_cdte_intensity | 1036.4 | 1363.46 | partial/partial |
| 2026 | stress_low_scrap_recovery | 1368.4 | 1389.65 | partial/partial |
| 2030 | base | 1420 | 1624.2 | partial/partial |
| 2030 | high | 2197 | 2009.2 | partial/partial |
| 2030 | low | 1029 | 1266.4 | partial/partial |
| 2030 | stress_captive_low | 1420 | 1511.24 | partial/partial |
| 2030 | stress_crucible_full | 1420 | 1734.2 | partial/partial |
| 2030 | stress_joint_tight | 2197 | 1741.98 | partial/partial |
| 2030 | stress_korea_excluded | 1420 | 1409.2 | partial/partial |
| 2030 | stress_low_cdte_intensity | 1087.99 | 1570.92 | partial/partial |
| 2030 | stress_low_scrap_recovery | 1420 | 1594.2 | partial/partial |
| 2035 | base | 1346 | 1797.1 | partial/partial |
| 2035 | high | 2698 | 2421.4 | partial/partial |
| 2035 | low | 757 | 1214 | partial/partial |
| 2035 | stress_captive_low | 1346 | 1712.38 | partial/partial |
| 2035 | stress_crucible_full | 1346 | 1907.1 | partial/partial |
| 2035 | stress_joint_tight | 2698 | 2054.74 | partial/partial |
| 2035 | stress_korea_excluded | 1346 | 1582.1 | partial/partial |
| 2035 | stress_low_cdte_intensity | 1064.95 | 1757.14 | partial/partial |
| 2035 | stress_low_scrap_recovery | 1346 | 1774.6 | partial/partial |
