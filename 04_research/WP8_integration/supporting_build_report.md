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
- D02 exclude supply probability_class=speculative years=all scenarios=all: 48 rows
- D03 add supply =F8-CRUCIBLE years=2030-2035 scenarios=high: 6 rows
- D10 add supply =F8-KOREA_ZINC years=2023-2025 scenarios=actual: 3 rows
- D11 add supply =F8-KOREA_ZINC years=2026-2035 scenarios=low: 10 rows
- D12 add supply =F8-KOREA_ZINC years=2026-2035 scenarios=base: 10 rows
- D13 add supply =F8-KOREA_ZINC years=2026-2035 scenarios=high: 10 rows
- D15 add demand =D-HIST2022-cdte_pv years=2022 scenarios=actual: 1 rows
- D16 add demand =D-HIST2022-thermoelectric years=2022 scenarios=actual: 1 rows
- D17 add demand =D-HIST2022-metallurgical years=2022 scenarios=actual: 1 rows
- D18 add demand =D-HIST2022-rubber_chemical years=2022 scenarios=actual: 1 rows
- D19 add demand =D-HIST2022-semiconductor_ir years=2022 scenarios=actual: 1 rows
- D20 add demand =D-HIST2022-other years=2022 scenarios=actual: 1 rows
- D04 copy_scenario supply =base years=all scenarios=stress_low_scrap_recovery: 210 rows
- D05 scale supply flow_id=F5-001 years=2026-2035 scenarios=stress_low_scrap_recovery: 10 rows
- D06 copy_scenario supply =base years=all scenarios=stress_low_cdte_intensity: 210 rows
- D07 scale demand application=cdte_pv years=2026-2035 scenarios=stress_low_cdte_intensity: 19 rows
- D08 copy_scenario supply =base years=all scenarios=stress_crucible_full: 210 rows
- D09 add supply =F8-CRUCIBLE years=2030-2035 scenarios=stress_crucible_full: 6 rows
- D21 copy_scenario supply =base years=all scenarios=stress_korea_excluded: 210 rows
- D22 exclude supply flow_id=F8-KOREA_ZINC years=2026-2035 scenarios=stress_korea_excluded: 10 rows

| year | scenario | demand_t | supply_t | coverage D/S |
|---|---|---|---|---|
| 2010 | actual |  | 89 | unknown/partial |
| 2015 | actual |  | 411 | unknown/partial |
| 2020 | actual |  | 814 | unknown/partial |
| 2024 | actual | 1304 | 1307 | partial/partial |
| 2025 | actual | 1317 | 1354.4 | partial/partial |
| 2026 | base | 1368.4 | 1358.4 | partial/partial |
| 2026 | high | 1494.7 | 1475.9 | partial/partial |
| 2026 | low | 1270.9 | 1241.4 | partial/partial |
| 2026 | stress_crucible_full | 1368.4 | 1358.4 | partial/partial |
| 2026 | stress_korea_excluded | 1368.4 | 1208.4 | partial/partial |
| 2026 | stress_low_cdte_intensity | 1036.4 | 1358.4 | partial/partial |
| 2026 | stress_low_scrap_recovery | 1368.4 | 1324.65 | partial/partial |
| 2030 | base | 1420 | 1559.2 | partial/partial |
| 2030 | high | 2197 | 1954.2 | partial/partial |
| 2030 | low | 1029 | 1191.4 | partial/partial |
| 2030 | stress_crucible_full | 1420 | 1669.2 | partial/partial |
| 2030 | stress_korea_excluded | 1420 | 1409.2 | partial/partial |
| 2030 | stress_low_cdte_intensity | 1087.99 | 1559.2 | partial/partial |
| 2030 | stress_low_scrap_recovery | 1420 | 1529.2 | partial/partial |
| 2035 | base | 1346 | 1732.1 | partial/partial |
| 2035 | high | 2698 | 2231.4 | partial/partial |
| 2035 | low | 757 | 1104 | partial/partial |
| 2035 | stress_crucible_full | 1346 | 1842.1 | partial/partial |
| 2035 | stress_korea_excluded | 1346 | 1582.1 | partial/partial |
| 2035 | stress_low_cdte_intensity | 1064.95 | 1732.1 | partial/partial |
| 2035 | stress_low_scrap_recovery | 1346 | 1709.6 | partial/partial |
