# WP8 step 1b – Targeted gap-fill searches (Perplexity)

Version: v3 · Date: 2026-12-09

These three prompts cover only what the Claude research runs searched for and could not find (or could not open), and that changes the model's numbers. Everything else is already in the research files or is fixed by a WP8 decision rule (e.g. Kankberg's missing forecast years: rule D01).

Save each result in `04_research\_staging\WP8_gapfill\` as `P1_findings.csv` (P2, P3 …). Then tell Claude (set-up chat) "Gap-fill saved". Claude checks every row, rejects any without a proper source, gives accepted sources IDs from S8501, turns them into WP8 observations and decision rules, and rebuilds the model. Nothing is merged without that review.

## Header (paste once per thread)

```
Public-sources research for a tellurium market study (e.g. USGS, company reports and filings, government statistics, customs data, peer-reviewed papers, reputable press). One row per number, each with its own source. Never estimate without a source; if nothing is found, say so. Tonnes of contained Te unless stated; flag gross product (Cu2Te, TeO2) and capacity vs output.
Return a CSV with these columns, and note what you could not find:
finding_id,topic,entity,country,year,metric,value,value_low,value_high,unit,
value_type,source_title,publisher,publication_date,url,page_or_table,
quote_or_locator,confidence,notes
(value_type: reported or derived. confidence: A official/audited, B company or
peer-reviewed, C press/secondary, D single uncorroborated.)
```

## P1 – Historical demand

Gaps G030, G009, G204. Why: the balance is blank for 2010–2023 because there is no demand history.

```
Global tellurium consumption by year 2010-2023, in total and by end use (CdTe
solar, thermoelectrics, metallurgy, rubber/chemicals, other), and by country
where published (e.g. China, Japan, US, Europe). Include First Solar module
production (GW) by year 2010-2023.
```

## P2 – Producers with no published tonnage

Gaps G703, G404, G002. Why: these keep supply coverage "partial" in every year.

```
Annual refined tellurium output or capacity, any year 2015-2026, for: Umicore
(Hoboken, Belgium), Aurubis (Hamburg), Vital Materials (Tilly, Belgium), LS MnM
and Korea Zinc (Korea), PASAR (Philippines), Hindalco/Vedanta/Adani (India),
PT Smelting (Indonesia); and copper telluride output of Rio Tinto Kennecott and
Freeport El Paso (US).
```

## P3 – CdTe intensity and First Solar's recycling loop

Gaps G708, G008, G201, G510. Why: the biggest swing variables in the forecast.

```
Tellurium used per GW of CdTe solar modules (t Te/GW, CdTe absorber thickness,
material utilisation) for First Solar Series 6 and Series 7, 2018-2026; and any
figure for tellurium recovered from First Solar's manufacturing scrap and
module recycling (tonnes Te or share of supply), plus the name of the refiner
that processes it.
```

## P4 – Copper refining outlook to 2035

Gap G425. Why: the copper-refinery supply forecast (WP4b) rests on it, and no country-level forecast was found.

```
Forecasts of refined copper production from electrolytic refining (excluding
SX-EW) by country for 2030 and 2035, from ICSG, government agencies or company
guidance, plus announced new or closing copper refineries 2026-2035 with
capacity.
```

## P5 – USGS figures read only from search snippets

Why: the USGS site blocked Claude's downloads, so 2010–2012 have only ranges and several values are unverified.

```
From the USGS Mineral Commodity Summaries "Tellurium" chapters for 2010, 2011, 2012,
2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026: the world refinery production table (each country, each year shown), US price lines, and any
revision notes. Quote the table values exactly as printed.
```

## Deliberately left out

- China trade/export data (G006, G022, G252) and China plant-level split (G001, G401): searched in WP1/WP6 with no free source; they affect the trade and concentration exhibits, not the balance totals. Try later if time allows.
- Kankberg history and mine life, prices 2008–2026, new supply projects: already in the research files (WP3, WP1, WP4b/WP4a expansion/WP7).
