# WP0 — Tellurium market assessment to 2035: framework, data landscape and gap map

Free public data can support a defensible estimate of refined tellurium (Te) production by country and a usable annual price history. It cannot show where Te sits in the steps before refining (slimes, intermediates, recovery), Chinese plant-level output, US output, inventories or contract terms. Later work packages (WPs) must model those from proxies and grade them C–D.

**Notes on this deliverable.** The draft had to fit a 50 KB limit, so some observation rows were dropped and the obs_id numbers have gaps. Dropped: MCS 2015–2016 country values, the earlier world totals from MCS 2021–2022, some BGS and Rotterdam price rows, and the 2018–2019 Minerals Yearbook rows for Japan, Russia, Sweden and Uzbekistan. USGS blocked direct fetches of MCS 2020, 2021, 2024 and 2025, so values from those editions come from search snippets and should be checked against the PDFs. This includes the revision of China's 2023 output from 430 t to 725 t.

**TL;DR**
- **Production.** USGS Mineral Commodity Summaries (MCS) 2026 (6 Feb 2026) is the latest anchor: world refinery output was about 1,000 t in 2025 and 981 t in 2024, excluding the United States. China is credited with 800 t (80%), and USGS now says reserves "cannot be reliably quantified".[1][2] The series is not consistent over time: USGS revised China's 2023 figure from 430 t to 725 t between editions,[3][4] and BGS, World Mining Data and Chinese industry totals differ by up to about 20–60% for the same year.
- **Trade.** Tellurium has its own national tariff line in the US (HTS 2804.50.00.20), the EU (CN 2804 50 90), China (2804500001) and Korea (HSK 2804502000, verification pending). Japan's line is still combined with boron (2804.50-000). There is no specific line for anode slimes or copper telluride (Cu2Te). Free Chinese tellurium-metal export tonnages were not found; cadmium telluride (CdTe) exports are public (about 1,215 t gross in 2024).[5]
- **Prices.** The best free benchmarks are the USGS annual averages (sourced from Argus; US 99.95% $120/kg and Rotterdam 99.99% $150/kg in 2025) and SMM's free daily snapshots (China 99.99% about $105/kg, 5N about $119/kg, 7N about $395/kg on 8 Oct 2026).[6][2] Under MOFCOM/GAC Announcement No. 10 of 2025 (4 Feb 2025), China's export licensing pushed prices outside China above Chinese domestic prices.[7][2]

## Research cut-off date

Searches were run on **2026-12-07**. All access dates are 2026-12-07. The latest USGS editions found were MCS 2026, published 6 Feb 2026 (S0001), and the Minerals Yearbook (MYB) 2022 Selenium and Tellurium chapter, published Sep 2025 (S0012).[1] No MYB 2023 Te chapter was found. The latest BGS World Mineral Production edition covers 2020–2024 (S0019).[8] The latest World Mining Data edition (WMD 2026) covers 2020–2024 (S0022).[9]

## Data landscape by stage

Grades: A = government or audited; B = agency, peer-reviewed or company presentation; C = trade press or secondary; D = our estimate or stale.

| Stage | Source (ID) | Publisher | Years | Countries | Units / Te basis | Grade |
|---|---|---|---|---|---|---|
| RES | MCS reserves tables (S0003–S0011) | USGS | to 2024 (dropped in MCS 2026) | ~8 countries + "other" | t contained; Te in copper reserves, assuming more than half of the Te in anodes is recoverable; China and Sweden are reported Te reserves | A (method), D as a resource estimate |
| RES | NI 43-101 / JORC Te projects | companies | — | not reviewed in WP0 | — | gap |
| ORE/CON | none systematic; Sweden "tellurium concentrate" in USGS/BGS (S0012, S0019) | USGS, BGS | 2013–2025 | Sweden only | t contained | A |
| SLM | Nassar et al. 2022 model (S0017) | Resources, Conservation & Recycling (RCR) / USGS | 1986–2018 | by country | t Te in slimes, with 95% confidence interval | B |
| SLM | ICSG Factbook (electrolytic vs SX-EW copper) | ICSG | — | not accessed (gap) | — | — |
| INT | MYB / MCS US text on copper telluride (S0001, S0012); Rio Tinto statements (S0040, S0041) | USGS, Rio Tinto | 2021–2025 | US | Cu2Te (50.1% Te); volumes withheld (W) | A/C |
| REF | MCS refinery production (S0001–S0011) | USGS | 2013–2025 | 8–10 named countries | t contained, excl. US | A (many values marked e = estimate) |
| REF | MYB Table 7 (S0012) | USGS | 2018–2022 | 9 countries | kg contained | A |
| REF | World Mineral Production (S0019–S0021) | BGS | 2013–2024 | about 9 countries | t; * = estimate | A/B |
| REF | World Mining Data (S0022–S0028) | Austrian Ministry of Finance (BMF; Reichl & Schatz) | 2010–2024 | about 15–18 countries incl. Peru, India, Kazakhstan, Serbia | t | B (compilation) |
| REF | Chinese industry (Vital Materials, CNIA, Antaike) via press (S0035, S0037, S0012) | secondary | 2021–2024 | China, world | t | C |
| HPT | SMM free 5N/7N price lines (S0030); 5N Plus filings | SMM; 5N Plus | 2026 | China | US$/kg | C; 5N Plus not reviewed |
| SEC | MCS recycling text; First Solar 10-K (S0046); EU CRM factsheets (S0049, S0050) | USGS, SEC, EU | 2021–2025 | US, EU | qualitative; end-of-life recycling input rate (EOL-RIR) about 0–1% | A/B; no tonnages |
| Demand | MCS end-use shares (S0001, S0005); Vital/CNIA (S0035); Antaike (S0012) | USGS; secondary | 2021–2025 | world, China | % / t | B/C |
| Trade | US Census via MYB (S0012); GAC CdTe (S0036–S0039); UN Comtrade/WITS (S0045) | various | 2017–2026 | US, China, world | kg gross; purity unknown | A/C |

## Production statistics and coverage

**USGS MCS 2026 (S0001), t contained; e = estimated.** Production is refined Te unless stated. US output is withheld (W) and excluded from the world total.[2]

| Country | 2024 | 2025e | Capacity 2025e |
|---|---|---|---|
| United States (Cu2Te) | W | W | W |
| Bulgaria | 1 | 1 | 5 |
| Canada | 27 | 28 | 30 |
| China | 750 | 800 | 1,000 |
| Japan | 70 | 61 | 75 |
| Russia | 64 | 67 | 80 |
| South Africa | 5 | 5 | 10 |
| Sweden (concentrate) | 46 (reported) | 48 | 50 |
| Uzbekistan | 18 | 18 | 50 |
| World (rounded, excl. US) | 981 | 1,000 | 1,300 |

- **Countries not reported.** USGS says Australia, Belgium, Chile, Germany, India, Indonesia, the Republic of Korea and the Philippines "may have produced refined tellurium" but are not estimated.[2] Earlier editions also listed Colombia, Kazakhstan, Mexico and Poland (S0005, S0006).[10][11]
- **US data.** Production, consumption and stocks are all W. Two electrolytic refineries, Kennecott (Utah) and Freeport El Paso (Texas), produce Cu2Te, which is exported for refining.[2]
- **US trade, t.** Imports for 2021–2025 were 42, 37, 8, 6 and 14. Exports were 2, 1, 15, 3 and 3, which may include Cu2Te. Net import reliance was ">95, >75, E (net exporter), <25, >25" percent.[2]
- **US import sources, 2021–24.** Canada 64%, Philippines 14%, Japan 8%, Germany 5%, other 9%.[2]
- **End uses, 2025.** Solar 70%, thermoelectric 15%, metallurgy 10%, other 5%.[2]
- **Stockpile.** The US Government stockpile holds no tellurium ("None").[2]

**How USGS coverage changed**

- **MCS 2015–2016 (S0010, S0011).** The table listed only the US (W), Canada, Japan, Russia and, from MCS 2016, Sweden. China sat in the "other countries" footnote. The world total was "NA". Text estimates gave world output of about 400 t for both 2015 and 2016 (S0009, S0010).[12][13]
- **By MCS 2020–2021 (S0007, S0008).** A world total appeared (460 t for 2018, 470 t for 2019) and China was estimated (e325 t for 2019, 300 t for 2020).[14][15] The exact edition in which China was added (2018–2020) was not verified.
- **MCS 2023 (S0005).** Uzbekistan was added. This edition gave China's share as 53%.[10]
- **MCS 2025 (S0003).** China's 2023 output was revised to 725 t, up from 430 t in MCS 2024 (S0004).[3][4] USGS's China report (S0015) uses 725 t, 77%, for 2023.[16]
- **MCS 2026.**
  - A capacity column was added.[2]
  - The reserves column was removed. Previously, reserves were the Te content of copper reserves, except for China and Sweden. The world total was 24,000 t (MCS 2015), 31,000 t (MCS 2020/2022), 32,000 t (MCS 2023) and 36,000 t (MCS 2024).[2][10][11][4][14]
  - End-use shares changed. They had been 40/30/15/5(rubber)/10 (MCS 2022–2023) and became 70/15/10/5.[2][10][11]
- **Throughout.** The US has been excluded from every world total ("Excludes U.S. production").[2][10]

**MYB 2022 Table 7 (S0012), revised, t contained**

| Year | China | Japan | Russia | Sweden (conc.) | Canada | Uzbekistan | World |
|---|---|---|---|---|---|---|---|
| 2018 | 310e | 57 | 70 | 45 | 15e | 48 | 553 |
| 2020 | 350e | 72e | 70 | 42 | 23 | 25e | 589 |
| 2022 | 380e | 68e | 70e | 33 | 24e | 2.8 | 584 |

**Alternative compilations**

- **BGS (S0019–S0021).**
  - China: *150 / *180 / 210 / 279 / 281 t for 2013–2017, then 461 / 330 / *330 / *380 / *430 t for 2019–2023.[17][18]
  - USA: *50 t a year for 2013–2017.[18]
  - Russia: 55–73 t for 2020–2024.[8]
  - BGS says "Germany and Belgium are believed to produce refined tellurium."[17]
- **World Mining Data 2026 (S0022), world totals.** 459, 742, 681, 917 and 958 t for 2020–2024.[9]

**Gap in the series.** MCS editions 2011–2014 (data for 2010–2012) and USGS Data Series 140 were not retrieved. WP1 must fill this gap.

## Trade data and HS/national codes

| Jurisdiction | Code | Coverage | Portal | Notes |
|---|---|---|---|---|
| HS 6-digit | 2804.50 | boron and tellurium | UN Comtrade / WITS (S0045) | Mixed with boron. In 2019, Hong Kong imported 1,409,730 kg worth $95.0m |
| United States | HTS 2804.50.00.20 (tellurium, kg); .10 boron (S0044, S0001) | metal | USITC DataWeb / Census | Duty free. MYB gives imports by country with values. Schedule B export code not verified |
| EU | CN 2804 50 10 boron; 2804 50 90 tellurium (S0042, S0043) | metal | Eurostat Comext | Also dual-use item 6C002.a (JRC handbook, S0043)[19] |
| China | 2804500001 tellurium metal; CdTe 2842902000 and 3818009021 (S0031) | metal, CdTe | GAC online query portal (free) | Under licence since 4 Feb 2025. CEIC monthly series for 2804.50 combined (boron + Te) is paywalled (S0047) |
| Japan | 2804.50-000 "boron; tellurium" (S0048) | combined | MOF Trade Statistics | No separate Te line. USGS assumes the "majority" of the line is Te: 62 t exported in 2024, 72% to Canada (S0014)[20][21] |
| Korea | HSK 2804502000 텔루르 (tellurium) (S0053) | metal | K-stat / KCS | Taken from FTA schedules (HSK 2007–2012). Not confirmed for HSK 2022 |
| Canada | not verified | — | Statistics Canada CIMT | gap |
| Sri Lanka (example) | 2804.50.10 "tellurium waste and scrap" (S0052) | scrap | — | Shows that national scrap lines exist. No equivalent found for the main producing countries[22] |

**Limits of trade data**

- Anode slimes and Cu2Te have no identified dedicated line in any jurisdiction checked. Possible classification under 2620/7112 was not verified.
- Purity is never recorded.
- US exports "may include copper telluride".[2]
- Since February 2025 Chinese export flows have been shaped by licensing. USGS reports a typical licence takes 45 days, and a new licence is required for any change of recipient or end use (S0001).[2]

**Headline trade figures**

- **US imports, 2022 (S0012).** 36.8 t worth $3.78m, a derived unit value of about $100/kg. Of this, 25.3 t came from Canada.[23]
- **China CdTe exports (gross).** 685 t (2022), 1,200.85 t (2023) and 1,214.668 t worth $98.2m (2024) (S0036–S0039).[5][24][25] That implies about $81/kg of CdTe, or about $150/kg of contained Te, and about 650 t of contained Te in 2024 (derived: ×0.532).
- **After the controls.** CdTe exports in January–May 2025 were 88 t, against 468 t a year earlier (Argus free news, S0035).[26] In 2026 they recovered to 48, 64 and 80 t a month in February, March and April (SMM, S0039).[27]
- **Not found.** Free tonnages for Chinese exports of tellurium metal (2804500001).

**The control measure itself.** MOFCOM/GAC Announcement No. 10 of 2025 took effect on 4 February 2025 (S0031–S0034).[28][29][7] It covers:
- 6C002.a tellurium metal;[30]
- 6C002.b single-crystal and polycrystalline products of CdTe, CdZnTe and CdHgTe, including substrates and epitaxial wafers;[31][29][32]
- related production technology.[29]

Pillsbury Law's summary table lists Announcement No. 10 as "Still Valid" (S0065). MOFCOM Announcement No. 72 of 2025 (9 Nov 2025) suspended only Clause 2 of Announcement No. 46 of 2024, which covers gallium, germanium, antimony and superhard materials. On 24 Nov 2026 MOFCOM extended that suspension to 27 Jan 2027, according to ChemRadar (S0066). Grade: C.

## Price indicators

| Indicator | Basis | Frequency | Access | Latest free point |
|---|---|---|---|---|
| USGS / Argus, US (S0001) | 99.95% min, free on board (FOB) US warehouse | annual average | free (Argus is paid) | $120/kg 2025e; $74.77 2024; $79.09 2023 |
| USGS / Argus, Europe (S0001) | 99.99% min, in warehouse Rotterdam | annual | free | $150/kg 2025e; $81.54 2024 |
| Earlier USGS single series (S0006) | 99.95%, Rotterdam | annual | free | 38, 74, 60, 56, 68 $/kg for 2017–2021 (the basis differs from the later series) |
| SMM China 99.99% (S0030) | ex-works China, US$/kg (VAT treatment of the USD series unverified) | daily | free snapshot; history paid | $103.94–106.18 (average 105.06), 8 Oct 2026 |
| SMM China 5N / 7N (S0030) | HPT | daily | free snapshot | 5N $118.75; 7N $394.72 (8 Oct 2026) |
| SMM Rotterdam 99.99% (S0030) | in warehouse Rotterdam | daily | free snapshot | $111–116 (8 Oct 2026) |
| SMM RMB (S0029) | 99.99%, China | daily | free news | RMB 798.5/kg average, week to 16 Oct 2026 |
| Argus via secondary (S0056) | 99.95% FOB US; 99.99% duty unpaid Rotterdam; 99.99% ex-works China | — | C | 12 May 2026: $80–135; $80–150; RMB 785–805/kg |
| Customs unit values | CdTe, China exports; US imports | annual | free | about $81/kg CdTe (2024); about $100/kg US imports (2022) |
| Aggregator sites (S0057, S0058) | unclear | — | D | $122 (24 Aug 2026); $124.43 (5 Dec 2026). Method opaque; do not use |

**Paid sources (not used).** Fastmarkets, Argus Non-Ferrous, Asian Metal, SMM historical data and CRU are paywalled (S0059–S0063).

**Price movements, 2025.** USGS attributes the 2025 rise to Chinese licensing: Europe +84% and US +60% (S0001).[2] China's domestic price was RMB 670–680/kg on 6 Feb 2025, against an H1 2024 average of RMB 577/kg (Jiemian, citing SMM, S0037).[24] By late 2026, SMM's China price was below SMM's Rotterdam price, with roughly an 8% premium outside China.[33][34]

## Key discrepancies

1. **China output.**
   - 2023: USGS MCS 2024 gave 430 t; MCS 2025 gave 725 t. BGS gives 430 t and WMD gives 500 t.[3][4][35][17]
   - 2024: USGS gives 750 t; Vital Materials (via Argus) gives 803 t, 68.1% of 1,179 t.[26][2]
   - Preference: use USGS MCS 2026 for consistency. Treat China as a range of 750–800 t for 2024 (grade B/C).
2. **World totals.**
   - 2024: USGS 981 t (excl. US); WMD 958 t; Vital 1,179 t.[26][2][9]
   - 2023: WMD 692 t (2025 edition) became 917 t (2026 edition).[9][35]
   - 2022: MCS 2023 gave 640 t; MYB gave 584 t; WMD gave 681 t.[10][9]
   - Preferred range for 2024: about 1,000–1,200 t, including US output and unreported countries (estimate, grade D).
3. **Korea.** The EU CRM 2023 study's supply table appears to list South Korea at 24% and China at 46% (S0049, table alignment uncertain). USGS does not list Korea at all.[2] This must be resolved in WP3.
4. **Uzbekistan and Canada.** MCS 2023 gave Uzbekistan 48/50 t for 2021/2022; MYB 2022 gives 12.75/2.8 t. MCS 2023 gave Canada 44/50 t; later editions give 24/27 t.[10]
5. **US output.** USGS withholds it. BGS used *50 t a year for 2013–2017.[2][18] Rio Tinto's May 2022 release, also filed with the SEC on Form 6-K (S0067), states that "Approximately 20 tons of tellurium will be produced per year through a new $2.9 million circuit built at the Kennecott refinery". 5N Plus refines this tellurium and supplies it "primarily" to First Solar. Utah Business (24 Apr 2024, S0041) reports Rio Tinto's April 2023 estimate that this is "around 3 percent of the global supply". This is circuit capacity, not reported output.
6. **Chinese consumption.** Antaike (via USGS) gives 600 t for 2022;[23] CNIA (via Argus) gives 246.2 t for 2023 and 262 t for 2024.[26] The difference is probably one of definition (including or excluding CdTe made for export) and is unresolved.
7. **End-use shares.** USGS gives solar 70% (2025) after 40% (2022). Vital gives PV 73% of 1,308 t global consumption in 2024.[26][2][10]
8. **Price bases.** The earlier USGS series was 99.95% Rotterdam; the later one is 99.95% US and 99.99% Rotterdam.[2][11] Across the two series, 2018 is $74, $79.55 or $73.67/kg depending on edition.
9. **Te in slimes against recovery.** Nassar et al. (Resources, Conservation & Recycling 184:106434, 2022) estimate 1,930 t (1,500–2,700) contained in slimes in 2018. They describe this as "nearly quadruple the reported tellurium production for that year", with "only about 26% (18-33%)" recovered. This frames the upside for WP4b.

## Gap map (ranked)

1. China plant-level output and capacity (high).
2. Output from unreported countries, including Belgium, Germany, Korea, the Philippines and India (high).
3. US Cu2Te volumes (high).
4. Te content of anode slimes and recovery rate by refinery (high).
5. Cross-border flows of intermediates such as slimes and Cu2Te (high).
6. Post-control export tonnages of Chinese tellurium metal (high).
7. Paid benchmark price history (high, for WP1).
8. First Solar's Te intensity, sourcing and contracts (high, for WP2/WP7).
9. Inventories and stockpiles (medium).
10. Recycling tonnages (medium).
11. Code-compliant Te resources (medium).
12. Demand outside CdTe (medium).
13. Japan's trade line combining boron and Te (medium).
14. USGS data for 2010–2012 (low/medium).

Full detail is in Deliverable D.

## Implications for WP1–WP9

- **WP1 (history and pricing).** Build the series from successive MCS editions plus MYB Table 7, logging every revision. Use the USGS/Argus annual prices as the backbone. SMM free snapshots are spot checks (C). Paid history is a gap.
- **WP2 (demand).** Use CdTe module output (First Solar 10-K, which gives GW) multiplied by an assumed Te intensity (to be sourced). Chinese CdTe exports give a check on demand outside the US. Non-PV demand rests only on percentage shares.
- **WP3 (primary supply).** Use USGS by country. For China, use a 750–800 t range. Sweden is concentrate. Resource reporting requires a separate review of NI 43-101 and JORC reports.
- **WP4a (copper refinery map).** Begin from electrolytic refinery lists (ICSG, not accessed). Count a refinery as recovering Te only where a circuit is documented (e.g. Kennecott 2022; Freeport El Paso Cu2Te).
- **WP4b (untapped recovery).** Nassar et al. (2022) give the ceiling. Update it with copper anode output for 2018–2025.
- **WP4c (refinery augmentation).** Few public cost data exist. Use Kennecott as the analogue: Rio Tinto's Form 6-K of 8 Mar 2021 (S0068) reports "investing $2.9 million to set up the plant" with "capacity to produce approximately 20 tonnes of tellurium per year".
- **WP5 (recycling).** No tonnages are published. First Solar discloses only recycling liabilities and facilities.[36][37] EOL-RIR is about 1%.[38]
- **WP6 (regulation and geopolitics).** The text of Announcement No. 10 and the USGS licensing description are solid (A/B). Trade effects for Te metal need GAC portal queries.
- **WP7 (participants and technology).** Filings from 5N Plus, Umicore, Boliden, Aurubis, JX, Mitsubishi Materials, Sumitomo Metal Mining, LS MnM, Vital, Jiangxi, Zijin and Tongling were not reviewed in WP0.
- **WP8 (integration and balance).** Supply must include the US and unreported countries. State the world total as a range.
- **WP9 (opportunities and conclusions).** Flag that the price premium outside China depends on the policy.

**Deliverable B — observations.csv**

```csv
obs_id,wp,stage,metric,entity,country,region,year,scenario,value,value_low,value_high,unit,te_basis,product_form,purity,value_type,source_ids,page_ref,confidence,notes
O0001,WP0,REF,refinery production,USGS,China,China,2025,actual,800,,,t,contained,refined Te,,estimate,S0001,World Refinery Production table,A,USGS e
O0002,WP0,REF,refinery production,USGS,China,China,2024,actual,750,,,t,contained,refined Te,,estimate,S0001,World Refinery table,A,
O0003,WP0,REF,refinery production,USGS,Japan,Japan,2025,actual,61,,,t,contained,refined Te,,estimate,S0001,World Refinery table,A,
O0004,WP0,REF,refinery production,USGS,Japan,Japan,2024,actual,70,,,t,contained,refined Te,,estimate,S0001,World Refinery table,A,
O0005,WP0,REF,refinery production,USGS,Russian Federation,Russia & CIS,2025,actual,67,,,t,contained,refined Te,,estimate,S0001,World Refinery table,A,
O0006,WP0,REF,refinery production,USGS,Russian Federation,Russia & CIS,2024,actual,64,,,t,contained,refined Te,,estimate,S0001,World Refinery table,A,MCS2025 gave 70
O0007,WP0,REF,refinery production,USGS,Canada,North America,2025,actual,28,,,t,contained,refined Te,,estimate,S0001,World Refinery table,A,
O0008,WP0,REF,refinery production,USGS,Canada,North America,2024,actual,27,,,t,contained,refined Te,,estimate,S0001,World Refinery table,A,
O0009,WP0,CON,concentrate production,USGS,Sweden,Europe,2025,actual,48,,,t,contained,Te concentrate,,estimate,S0001,World Refinery table,A,concentrate not refined
O0010,WP0,CON,concentrate production,USGS,Sweden,Europe,2024,actual,46,,,t,contained,Te concentrate,,reported,S0001,World Refinery table fn7,A,
O0011,WP0,REF,refinery production,USGS,Uzbekistan,Russia & CIS,2025,actual,18,,,t,contained,refined Te,,estimate,S0001,World Refinery table,A,
O0012,WP0,REF,refinery production,USGS,Uzbekistan,Russia & CIS,2024,actual,18,,,t,contained,refined Te,,estimate,S0001,World Refinery table,A,MCS2025 gave 13
O0013,WP0,REF,refinery production,USGS,South Africa,Africa,2025,actual,5,,,t,contained,refined Te,,estimate,S0001,World Refinery table,A,
O0014,WP0,REF,refinery production,USGS,Bulgaria,Europe,2025,actual,1,,,t,contained,refined Te,,estimate,S0001,World Refinery table,A,
O0015,WP0,REF,refinery production,USGS world excl US,World,,2025,actual,1000,,,t,contained,refined Te,,estimate,S0001,World total fn9,A,excludes US and unlisted countries
O0016,WP0,REF,refinery production,USGS world excl US,World,,2024,actual,981,,,t,contained,refined Te,,estimate,S0001,World total fn9,A,
O0017,WP0,REF,refinery capacity,USGS,China,China,2025,actual,1000,,,t/y,contained,refined Te,,estimate,S0001,Refinery capacity col,A,
O0018,WP0,REF,refinery capacity,USGS world excl US,World,,2025,actual,1300,,,t/y,contained,refined Te,,estimate,S0001,Refinery capacity col,A,
O0019,WP0,REF,refinery capacity,USGS,Russian Federation,Russia & CIS,2025,actual,80,,,t/y,contained,refined Te,,estimate,S0001,capacity col,A,
O0020,WP0,REF,refinery capacity,USGS,Japan,Japan,2025,actual,75,,,t/y,contained,refined Te,,estimate,S0001,capacity col,A,
O0021,WP0,REF,refinery capacity,USGS,Uzbekistan,Russia & CIS,2025,actual,50,,,t/y,contained,refined Te,,estimate,S0001,capacity col,A,
O0022,WP0,INT,production copper telluride,USGS,United States of America,North America,2025,actual,,,,t,contained,Cu2Te,,reported,S0001,Salient stats,A,W withheld
O0023,WP0,REF,refinery production,USGS MCS2025,China,China,2023,actual,725,,,t,contained,refined Te,,estimate,S0003;S0015,World Refinery table,A,MCS2024 gave 430
O0024,WP0,REF,refinery production,USGS MCS2024 (superseded),China,China,2023,actual,430,,,t,contained,refined Te,,estimate,S0004,World Refinery table,A,revised to 725
O0025,WP0,REF,refinery production,USGS MCS2024 (superseded),World,,2023,actual,640,,,t,contained,refined Te,,estimate,S0004,World total,A,excl US
O0029,WP0,REF,refinery production,USGS MYB,China,China,2018,actual,310,,,t,contained,refined Te,,estimate,S0012,Table 7,A,
O0030,WP0,REF,refinery production,USGS MYB,China,China,2019,actual,330,,,t,contained,refined Te,,estimate,S0012,Table 7,A,
O0031,WP0,REF,refinery production,USGS MYB,China,China,2020,actual,350,,,t,contained,refined Te,,estimate,S0012,Table 7,A,
O0032,WP0,REF,refinery production,USGS MYB,China,China,2021,actual,360,,,t,contained,refined Te,,estimate,S0012,Table 7,A,
O0033,WP0,REF,refinery production,USGS MYB,China,China,2022,actual,380,,,t,contained,refined Te,,estimate,S0012,Table 7,A,
O0036,WP0,REF,refinery production,USGS MYB,Japan,Japan,2022,actual,68,,,t,contained,refined Te,,estimate,S0012,Table 7,A,
O0038,WP0,REF,refinery production,USGS MYB,Russian Federation,Russia & CIS,2022,actual,70,,,t,contained,refined Te,,estimate,S0012,Table 7,A,
O0040,WP0,CON,concentrate production,USGS MYB,Sweden,Europe,2022,actual,33,,,t,contained,Te concentrate,,reported,S0012,Table 7,A,
O0041,WP0,REF,refinery production,USGS MYB,Canada,North America,2022,actual,24,,,t,contained,refined Te,,estimate,S0012,Table 7,A,MCS2023 gave 50
O0043,WP0,REF,refinery production,USGS MYB,Uzbekistan,Russia & CIS,2022,actual,2.8,,,t,contained,refined Te,,reported,S0012,Table 7,A,MCS2023 gave 50
O0044,WP0,REF,refinery production,USGS MYB world,World,,2018,actual,553,,,t,contained,refined Te,,estimate,S0012,Table 1,A,excl US
O0045,WP0,REF,refinery production,USGS MYB world,World,,2019,actual,563,,,t,contained,refined Te,,estimate,S0012,Table 1,A,
O0046,WP0,REF,refinery production,USGS MYB world,World,,2020,actual,589,,,t,contained,refined Te,,estimate,S0012,Table 1,A,
O0047,WP0,REF,refinery production,USGS MYB world,World,,2021,actual,578,,,t,contained,refined Te,,estimate,S0012,Table 1,A,
O0048,WP0,REF,refinery production,USGS MYB world,World,,2022,actual,584,,,t,contained,refined Te,,estimate,S0012,Table 1,A,MCS2023 gave 640
O0051,WP0,REF,refinery production,USGS MCS2020,World,,2019,actual,470,,,t,contained,refined Te,,estimate,S0008,table,A,later revised 563
O0052,WP0,REF,refinery production,USGS MCS2017 text,World,,2016,actual,400,,,t,contained,refined Te,,estimate,S0009,Events text,A,about 400 t
O0057,WP0,RES,reserves,USGS MCS2024,World,,2023,actual,36000,,,t,contained,Te in Cu reserves,,estimate,S0004,Reserves col,D,method dropped in MCS2026
O0058,WP0,RES,reserves,USGS MCS2023,World,,2022,actual,32000,,,t,contained,Te in Cu reserves,,estimate,S0005,Reserves col,D,
O0059,WP0,RES,reserves,USGS MCS2025,China,China,2024,actual,3100,,,t,contained,reported Te reserves,,reported,S0003,Reserves col,C,Govt reports
O0060,WP0,RES,reserves,USGS MCS2025,Russian Federation,Russia & CIS,2024,actual,5800,,,t,contained,Te in Cu reserves,,estimate,S0003,Reserves col,D,
O0061,WP0,RES,reserves,USGS MCS2025,Sweden,Europe,2024,actual,740,,,t,contained,reported Te reserves,,reported,S0003,Reserves col,C,
O0063,WP0,REF,price annual average,USGS/Argus,United States of America,North America,2025,actual,120,,,US$/kg,contained,metal,99.95%,estimate,S0001,Salient fn3,B,FOB US warehouse
O0064,WP0,REF,price annual average,USGS/Argus,United States of America,North America,2024,actual,74.77,,,US$/kg,contained,metal,99.95%,reported,S0001,Salient fn3,B,
O0065,WP0,REF,price annual average,USGS/Argus,United States of America,North America,2023,actual,79.09,,,US$/kg,contained,metal,99.95%,reported,S0001,Salient fn3,B,
O0066,WP0,REF,price annual average,USGS/Argus,United States of America,North America,2022,actual,70.34,,,US$/kg,contained,metal,99.95%,reported,S0001;S0012,Table 1,B,
O0067,WP0,REF,price annual average,USGS/Argus,United States of America,North America,2021,actual,69.72,,,US$/kg,contained,metal,99.95%,reported,S0001,Salient,B,
O0068,WP0,REF,price annual average,USGS/Argus,United States of America,North America,2020,actual,59.37,,,US$/kg,contained,metal,99.95%,reported,S0005,Salient,B,
O0069,WP0,REF,price annual average,USGS/Argus,United States of America,North America,2019,actual,68.11,,,US$/kg,contained,metal,99.95%,reported,S0005,Salient,B,
O0070,WP0,REF,price annual average,USGS/Argus,United States of America,North America,2018,actual,79.55,,,US$/kg,contained,metal,99.95%,reported,S0005,Salient,B,
O0071,WP0,REF,price annual average,USGS/Argus Rotterdam,Netherlands,Europe,2025,actual,150,,,US$/kg,contained,metal,99.99%,estimate,S0001,Salient fn4,B,
O0072,WP0,REF,price annual average,USGS/Argus Rotterdam,Netherlands,Europe,2024,actual,81.54,,,US$/kg,contained,metal,99.99%,reported,S0001,Salient fn4,B,
O0073,WP0,REF,price annual average,USGS/Argus Rotterdam,Netherlands,Europe,2023,actual,76.74,,,US$/kg,contained,metal,99.99%,reported,S0001,Salient,B,
O0075,WP0,REF,price annual average,USGS MCS2022 single series,Netherlands,Europe,2017,actual,38,,,US$/kg,contained,metal,99.95%,reported,S0006,Salient fn3,B,older basis
O0076,WP0,REF,imports for consumption,USGS,United States of America,North America,2025,actual,14,,,t,contained,metal,,estimate,S0001,Salient,A,
O0077,WP0,REF,imports for consumption,USGS,United States of America,North America,2024,actual,6,,,t,contained,metal,,reported,S0001,Salient,A,
O0078,WP0,REF,imports for consumption,USGS,United States of America,North America,2023,actual,8,,,t,contained,metal,,reported,S0001,Salient,A,
O0079,WP0,REF,imports for consumption,USGS,United States of America,North America,2022,actual,37,,,t,contained,metal,,reported,S0001;S0012,Salient;Table 5,A,MCS2023 gave 50e
O0081,WP0,REF,exports,USGS,United States of America,North America,2023,actual,15,,,t,contained,metal and Cu2Te,,reported,S0001,Salient fn1,A,may include Cu2Te
O0082,WP0,REF,import unit value,derived 3780000/36800,United States of America,North America,2022,actual,100,,,US$/kg,contained,metal,,derived,S0012,Table 5,A,value/kg
O0083,WP0,REF,import share Canada,USGS,United States of America,North America,2024,actual,64,,,%,contained,metal,,reported,S0001,Import Sources 2021-24,A,
O0084,WP0,REF,end-use share solar,USGS,World,,2025,actual,70,,,%,contained,,,estimate,S0001,Domestic Production and Use,B,
O0085,WP0,REF,end-use share thermoelectric,USGS,World,,2025,actual,15,,,%,contained,,,estimate,S0001,Domestic Production and Use,B,
O0086,WP0,REF,end-use share solar,USGS MCS2023,World,,2022,actual,40,,,%,contained,,,estimate,S0005,Events,B,
O0087,WP0,REF,refinery production,BGS,China,China,2023,actual,430,,,t,contained,refined Te,,estimate,S0020,Tellurium p70,A,* estimate
O0088,WP0,REF,refinery production,BGS,China,China,2019,actual,461,,,t,contained,refined Te,,reported,S0020,p70,A,
O0089,WP0,REF,refinery production,BGS,China,China,2017,actual,281,,,t,contained,refined Te,,reported,S0021,p74,A,
O0091,WP0,REF,refinery production,BGS,United States of America,North America,2017,actual,50,,,t,contained,refined Te,,estimate,S0021,p74,C,BGS * estimate
O0094,WP0,REF,refinery production,BGS,Japan,Japan,2023,actual,75,,,t,contained,refined Te,,estimate,S0020,p70,A,USGS 65
O0095,WP0,REF,refinery production,WMD 2026,World,,2024,actual,958,,,t,contained,refined Te,,reported,S0022,Tellurium table,B,
O0096,WP0,REF,refinery production,WMD 2026,World,,2023,actual,917,,,t,contained,refined Te,,reported,S0022,Tellurium table,B,WMD2025 gave 692
O0097,WP0,REF,refinery production,WMD 2025 (superseded),World,,2023,actual,692,,,t,contained,refined Te,,reported,S0023,Tellurium table,B,
O0098,WP0,REF,refinery production,WMD 2025,China,China,2023,actual,500,,,t,contained,refined Te,,reported,S0023,Rank table,B,
O0099,WP0,REF,refinery production,WMD 2026,World,,2021,actual,742,,,t,contained,refined Te,,reported,S0022,Tellurium table,B,WMD2023 gave 734
O0101,WP0,REF,refinery production,Vital Materials via Argus,China,China,2024,actual,803,,,t,contained,refined Te,,reported,S0035,Argus 7 Jul 2025,C,USGS 750
O0102,WP0,REF,refinery production,Vital Materials via Argus,World,,2024,actual,1179,,,t,contained,refined Te,,reported,S0035,Argus 7 Jul 2025,C,
O0103,WP0,REF,consumption,Vital via Argus,World,,2024,actual,1308,,,t,contained,,,reported,S0035,Argus 7 Jul 2025,C,73% PV
O0104,WP0,REF,consumption,CNIA via Argus,China,China,2024,actual,262,,,t,contained,,,reported,S0035,Argus 7 Jul 2025,C,
O0105,WP0,REF,consumption,Antaike via USGS,China,China,2022,actual,600,,,t,contained,,,reported,S0012,China section,C,conflicts CNIA
O0106,WP0,SLM,Te in anode slimes,Nassar et al.,World,,2018,actual,1930,1500,2700,t,contained,anode slimes,,estimate,S0017,Abstract,B,95% CI
O0107,WP0,SLM,recovery rate slimes to Te,Nassar et al.,World,,2018,actual,26,18,33,%,contained,,,estimate,S0017;S0018,Results,B,
O0108,WP0,HPT,exports CdTe,GAC via Gelonghui,China,China,2024,actual,1214.668,,,t,gross,CdTe,,reported,S0038,,C,US$98.2m
O0109,WP0,HPT,exports CdTe Te content,derived x0.532,China,China,2024,actual,650,,,t,contained,CdTe,,derived,S0038,,C,1214.668*0.532
O0110,WP0,HPT,exports CdTe,GAC via Jiemian,China,China,2023,actual,1200.85,,,t,gross,CdTe,,reported,S0037,,C,
O0111,WP0,HPT,exports CdTe,GAC via Fastmarkets,China,China,2022,actual,685,,,t,gross,CdTe,,reported,S0036,,C,
O0112,WP0,HPT,exports CdTe Jan-May,Argus free news,China,China,2025,actual,88,,,t,gross,CdTe,,reported,S0035,,C,468 t Jan-May 2024
O0113,WP0,HPT,CdTe export unit value,derived,China,China,2024,actual,81,,,US$/kg,gross,CdTe,,derived,S0038,,C,=150 US$/kg Te contained
O0114,WP0,REF,spot price,SMM,China,China,2026,actual,105.06,103.94,106.18,US$/kg,contained,metal,99.99%,reported,S0030,8 Oct 2026,C,
O0115,WP0,HPT,spot price,SMM,China,China,2026,actual,118.75,117.76,119.73,US$/kg,contained,metal,5N,reported,S0030,8 Oct 2026,C,
O0116,WP0,HPT,spot price,SMM,China,China,2026,actual,394.72,355.25,434.2,US$/kg,contained,metal,7N,reported,S0030,8 Oct 2026,C,
O0117,WP0,REF,spot price,SMM Rotterdam,Netherlands,Europe,2026,actual,113.5,111,116,US$/kg,contained,metal,99.99%,reported,S0030,8 Oct 2026,C,
O0118,WP0,REF,spot price,SMM,China,China,2026,actual,798.5,790,807,RMB/kg,contained,metal,99.99%,reported,S0029,week to 16 Oct 2026,C,
O0119,WP0,REF,spot price,Argus via vester.si,United States of America,North America,2026,actual,,80,135,US$/kg,contained,metal,99.95%,reported,S0056,12 May 2026,C,paywalled origin
O0120,WP0,REF,spot price,SMM via Jiemian,China,China,2025,actual,,670,680,RMB/kg,contained,metal,99.99%,reported,S0037,6 Feb 2025,C,
O0121,WP0,INT,capacity Cu2Te circuit,Rio Tinto Kennecott,United States of America,North America,2022,actual,20,,,t/y,contained,Cu2Te,,reported,S0005;S0012;S0040;S0067,Events,B,capacity not output; US$2.9m circuit
O0122,WP0,REF,exports HS 2804.50,USGS,Japan,Japan,2024,actual,62,,,t,gross,boron+Te,,reported,S0014,Commodity review,A,majority assumed Te
O0123,WP0,REF,consumption,USGS,Japan,Japan,2024,actual,50,,,t,contained,,,estimate,S0014,Commodity review,A,
O0124,WP0,REF,refinery production share,EU CRM 2023,Korea Republic of,South Korea,2020,actual,24,,,%,contained,refined Te,,reported,S0049,supply table,C,alignment uncertain; base year assumed
O0125,WP0,SEC,recycling liability,First Solar 10-K,United States of America,North America,2025,actual,146.0,,,US$ million,,modules,,reported,S0046,Recycling,A,no Te tonnage
```

**Deliverable C — sources.csv**

```csv
source_id,title,publisher,author,publication_date,url,source_type,default_grade,paywalled,access_date,local_file,notes
S0001,Mineral Commodity Summaries 2026 - Tellurium,USGS,D.M. Flanagan,2026-02-06,https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-tellurium.pdf,geological_survey,A,no,2026-12-07,,fetched; prices from Argus
S0002,Mineral Commodity Summaries 2026 (full),USGS,,2026-02-06,https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf,geological_survey,A,no,2026-12-07,,Table 4 export controls
S0003,Mineral Commodity Summaries 2025 - Tellurium,USGS,D.M. Flanagan,2025-01,https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-tellurium.pdf,geological_survey,A,no,2026-12-07,,snippet only (fetch blocked)
S0004,Mineral Commodity Summaries 2024 - Tellurium,USGS,D.M. Flanagan,2024-01,https://pubs.usgs.gov/periodicals/mcs2024/mcs2024-tellurium.pdf,geological_survey,A,no,2026-12-07,,snippet only
S0005,Mineral Commodity Summaries 2023 - Tellurium,USGS,D.M. Flanagan,2023-01,https://pubs.usgs.gov/periodicals/mcs2023/mcs2023-tellurium.pdf,geological_survey,A,no,2026-12-07,,fetched
S0006,Mineral Commodity Summaries 2022 - Tellurium,USGS,C.S. Anderson,2022-01,https://pubs.usgs.gov/periodicals/mcs2022/mcs2022-tellurium.pdf,geological_survey,A,no,2026-12-07,,fetched
S0007,Mineral Commodity Summaries 2021,USGS,,2021-01,https://pubs.usgs.gov/periodicals/mcs2021/mcs2021.pdf,geological_survey,A,no,2026-12-07,,snippet only
S0008,Mineral Commodity Summaries 2020,USGS,,2020-01,https://pubs.usgs.gov/periodicals/mcs2020/mcs2020.pdf,geological_survey,A,no,2026-12-07,,snippet only
S0009,Mineral Commodity Summaries 2017,USGS,,2017-01,https://apps.usgs.gov/minerals-information-archives/mcs/mcs2017.pdf,geological_survey,A,no,2026-12-07,,snippet only
S0010,Mineral Commodity Summaries 2016 - Tellurium,USGS,,2016-01,https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/selenium/mcs-2016-tellu.pdf,geological_survey,A,no,2026-12-07,,snippet only
S0011,Mineral Commodity Summaries 2015 - Tellurium,USGS,,2015-01,https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/selenium/mcs-2015-tellu.pdf,geological_survey,A,no,2026-12-07,,snippet only
S0012,2022 Minerals Yearbook - Selenium and Tellurium [advance release],USGS,D.M. Flanagan,2025-09,https://pubs.usgs.gov/myb/vol1/2022/myb1-2022-selenium-tellurium.pdf,geological_survey,A,no,2026-12-07,,fetched; Tables 1 5 7
S0013,2021 Minerals Yearbook - Selenium and Tellurium [advance release],USGS,,2025-02,https://pubs.usgs.gov/myb/vol1/2021/myb1-2021-selenium-tellurium.pdf,geological_survey,A,no,2026-12-07,,snippet only
S0014,Japan country page (2024 Minerals Yearbook),USGS,,2026,https://www.usgs.gov/centers/national-minerals-information-center/japan,geological_survey,A,no,2026-12-07,,
S0015,Production of mineral commodities ... of China (OFR 2026-1018),USGS,,2026,https://pubs.usgs.gov/publication/ofr20261018/full,geological_survey,A,no,2026-12-07,,China Te 725 t 77%
S0016,Methodology ... 2025 U.S. List of Critical Minerals (OFR 2025-1047),USGS,,2025,https://pubs.usgs.gov/publication/ofr20251047/full,geological_survey,A,no,2026-12-07,,US output modelled from slimes
S0017,Global tellurium supply potential from electrolytic copper refining,Resources Conservation & Recycling 184:106434,Nassar Kim Frenzel Moats Hayes,2022-06-05,https://pubs.usgs.gov/publication/70232114,peer_reviewed,B,no,2026-12-07,,
S0018,USGS Critical Minerals Review 2022,USGS / Mining Engineering,,2023-05,https://apps.usgs.gov/minerals-information-archives/articles/USGS-Critical-Minerals-Review-2022.pdf,geological_survey,B,no,2026-12-07,,
S0019,World Mineral Production 2020-2024,BGS,,2026,https://nora.nerc.ac.uk/id/eprint/541620/1/WMP_2020%20to%202024.pdf,geological_survey,A,no,2026-12-07,,snippet
S0020,World Mineral Production 2019-2023,BGS,,2025,https://nora.nerc.ac.uk/id/eprint/539285/1/WMP_2019-2023_COMPLETE.pdf,geological_survey,A,no,2026-12-07,,snippet
S0021,World Mineral Production 2013-2017,BGS,,2019,https://nora.nerc.ac.uk/id/eprint/534467/1/WMP_2013_2017.pdf,geological_survey,A,no,2026-12-07,,snippet
S0022,World Mining Data 2026,Austrian Federal Ministry of Finance,Reichl Schatz,2026,https://www.bmf.gv.at/dam/jcr:b778238b-9952-4fee-84ab-f3293b00c4e9/WMD%202025.pdf,gov_stats,B,no,2026-12-07,,file name says 2025
S0023,World Mining Data 2025,Austrian Federal Ministry of Finance,Reichl Schatz,2025,https://www.world-mining-data.info/wmd/downloads/PDF/WMD%202025.pdf,gov_stats,B,no,2026-12-07,,
S0024,World Mining Data 2024,Austrian Federal Ministry of Finance,Reichl Schatz,2024,https://www.world-mining-data.info/wmd/downloads/PDF/WMD%202024.pdf,gov_stats,B,no,2026-12-07,,
S0025,World Mining Data 2023,Austrian Federal Ministry of Finance,Reichl Schatz,2023,https://world-mining-data.info/wmd/downloads/PDF/WMD2023.pdf,gov_stats,B,no,2026-12-07,,
S0026,World Mining Data 2022,Austrian Federal Ministry,Reichl Schatz,2022,https://www.world-mining-data.info/wmd/downloads/PDF/WMD2022.pdf,gov_stats,B,no,2026-12-07,,
S0027,World Mining Data 2017,Austrian Federal Ministry,Reichl Schatz Zsak,2017,https://www.world-mining-data.info/wmd/downloads/PDF/WMD2017.pdf,gov_stats,B,no,2026-12-07,,2011-15 totals far below later editions
S0028,World Mining Data 2020,Austrian Federal Ministry,Reichl Schatz,2020,https://www.world-mining-data.info/wmd/downloads/PDF/WMD2020.pdf,gov_stats,B,no,2026-12-07,,
S0029,SMM tellurium weekly (RMB 798.5/kg),Shanghai Metals Market,,2026-10,https∶//news.metal.com/newscontent/104165088-several-mt-in-metal-content-of-crude-selenium-traded-successfully-at-a-major-plant-in-northwest-china-smm-selenium,trade_press,C,no,2026-12-07,,
S0030,SMM Bismuth/Selenium/Tellurium price page,Shanghai Metals Market,,2026-10-08,https://www-old.metal.com/Bismuth-Selenium-Tellurium,trade_press,C,no,2026-12-07,,free snapshot; history paid
S0031,MOFCOM/GAC Announcement No.10 of 2025 (reproduced),SMM news,,2025-02-04,https∶//news.metal.com/newscontent/103158882-ministry-of-commerce-and-general-administration-of-customs-export-controls-imposed-on-tungsten-tellurium-bismuth-molybdenum-and-indium-related-items,regulation,A,no,2026-12-07,,2804500001
S0032,Decision to implement export controls ... (policy record),IEA Policies Database,,2025,https∶//www·iea.org/policies/26795-decision-to-implement-export-controls-on-tungsten-tellurium-bismuth-molybdenum-and-indium-related-items,regulation,B,no,2026-12-07,,
S0033,Commercial Information Circular 135/2025,HKSAR Trade and Industry Dept,,2025-02-07,https://www.tid.gov.hk/en/tradecircular/2025/ci1352025.html?categoryId=27,regulation,A,no,2026-12-07,,
S0034,China's export controls on critical raw materials inventory,Global Trade Alert,,2025,https://globaltradealert.org/blog/chinese-export-controls-on-critical-raw-materials-inventory,other,C,no,2026-12-07,,41 HS10 codes
S0035,Tepid demand may cut China's tellurium prices further,Argus Media (free news),,2025-07-07,https∶//www·argusmedia.com/metals-platform/newsandanalysis/article/2707371-Tepid-demand-may-cut-China-s-tellurium-prices-further,trade_press,C,no,2026-12-07,,via subagent snippet; cites Vital and CNIA
S0036,Market reacts cautiously to China's export control,Fastmarkets (free insight),,2025-02,https∶//www·fastmarkets.com/insights/market-reacts-cautiously-to-chinas-immediate-export-control-on-certain-critical-metals/,trade_press,C,no,2026-12-07,,
S0037,Jiemian report on Te export controls (Sina),Jiemian/Sina Finance,,2025-02-06,https://finance.sina.com.cn/jjxw/2025-02-06/doc-ineiptny1596624.shtml,trade_press,C,no,2026-12-07,,GAC CdTe; SMM prices
S0038,CdTe export 2024 summary,Gelonghui,,2025,https://m.gelonghui.com/p/1738277,trade_press,C,no,2026-12-07,,
S0039,China refined bismuth output... (CdTe exports 2026),SMM,,2026-06-03,https∶//news.metal.com/newscontent/103936281-Chinas-Refined-Bismuth-Output-to-Drop-17-in-May-2026-Amid-Tight-Raw-Material-Supply,trade_press,C,no,2026-12-07,,
S0040,Rio Tinto Kennecott interview,GBR Western USA Mining 2025,,2025,https://projects.gbreports.com/western-usa-mining-2025/rio-tinto-kennecott-interview,company_presentation,C,no,2026-12-07,,about 20 t/y
S0041,Utah's Kennecott mine recovers tellurium,Utah Business,,2024-04-24,https://www.utahbusiness.com/industry/2024/04/24/utah-kennecott-mine-recovers-tellurium/,trade_press,C,no,2026-12-07,,
S0042,Combined Nomenclature 2011 Section VI,CBS / EU,,2010-09-30,https://www.cbs.nl/-/media/imported/onze-diensten/methoden/classificaties/documents/2012/29/2011-cn-06.pdf?sc_lang=en-gb,customs,A,no,2026-12-07,,
S0043,Export Control Handbook for Chemicals,EC JRC,,2019,https://publications.jrc.ec.europa.eu/repository/bitstream/JRC117839/kjna29879enn.pdf,regulation,A,no,2026-12-07,,Te 2804.50.90 6C002.a
S0044,HTS 2804 tariff (2804.50.00.20 Tellurium),Flexport (USITC HTS mirror),,2026,https://www.flexport.com/data/hs-code/2804-hydrogen-rare-gases-and-other-nonmetals/,customs,B,no,2026-12-07,,verify on hts.usitc.gov
S0045,Boron; tellurium imports by country 2019,WITS/UN Comtrade,,2019,https://wits.worldbank.org/trade/comtrade/en/country/ALL/year/2019/tradeflow/Imports/partner/WLD/product/280450,customs,B,no,2026-12-07,,
S0046,First Solar Form 10-K FY2025,First Solar / SEC,,2026-02,https://www.sec.gov/Archives/edgar/data/1274494/000127449426000021/fslr-20251231.htm,company_filing,A,no,2026-12-07,,no Te tonnages
S0047,China export HS8 boron; tellurium,CEIC,,2026,https∶//www·ceicdata.com/en/china/rmb-hs28-inorganic-chemicals-organic-or-inorganic-compounds-of-precious-metals-of-rareearth-metals-of-radioactive-elements-or-of-isotopes/cn-export-hs-8-boron-tellurium,customs,C,yes,2026-12-07,,snippet only
S0048,Japan Customs tariff schedule Ch.28 (2024),Japan Customs,,2024-04-01,https://www.customs.go.jp/english/tariff/2024_04_01/data/e_28.htm,customs,A,no,2026-12-07,,2804.50-000 combined
S0049,Study on the Critical Raw Materials for the EU 2023,European Commission,,2023,https://cepi.eoi.es/sites/default/files/documents/Study%202023%20CRM%20Assessment.pdf,agency_report,B,no,2026-12-07,,
S0050,SCRREEN2 factsheet Tellurium,SCRREEN2 (EU H2020),,2023-08,https://scrreen.eu/wp-content/uploads/2023/08/SCRREEN2_factsheets_TELLURIUM.pdf,agency_report,B,no,2026-12-07,,EOL-RR <1%
S0051,China adds export restrictions for thin-film solar minerals,pv magazine USA,,2025-02-07,https://pv-magazine-usa.com/2025/02/07/china-adds-export-restrictions-for-thin-film-solar-minerals/,trade_press,C,no,2026-12-07,,cites Dongguan Securities 750 t
S0052,Sri Lanka Customs tariff Chapter 28,Sri Lanka Customs,,2023,https://www.customs.gov.lk/wp-content/uploads/2023/05/Chapter-28.pdf,customs,A,no,2026-12-07,,Te waste line example
S0053,KORUS FTA Korean tariff schedule,Korea MOTIE,,2007,https://fta.motir.go.kr/webmodule/_PSD_FTA/us/doc/kor/05-02MarketAccess_KORnotes_kor.pdf,customs,B,no,2026-12-07,,via subagent; HSK 2804502000
S0054,China's mineral export restrictions: market impacts,Swedish Institute of International Affairs,,2025,https∶//www·ui.se/globalassets/ui.se-eng/publications/other-publications/chinas-mineral-export-restrictions_market-impacts-and-implications_nkk_2025.pdf,agency_report,B,no,2026-12-07,,Te not quantified
S0055,China export controls status tracker,Materials Dispatch,,2026-10,https://www.materialsdispatch.com/en/policy-tracker,other,C,no,2026-12-07,,
S0056,Tellurium price history (quotes Argus 12 May 2026),vester.si,,2026,https://vester.si/our-elements/elements/tellurium/market/,other,C,no,2026-12-07,,secondary of paywalled Argus
S0057,Tellurium Metal 99.99% price,ScrapMonster,,2026-08-24,https://www.scrapmonster.com/metal-prices/tellurium-metal-9999-min-price/805,other,D,no,2026-12-07,,method unknown
S0058,Tellurium price today,MeltValue,,2026-12-05,https://meltvalue.com/tellurium-price,other,D,no,2026-12-07,,method unknown
S0059,Fastmarkets tellurium price assessments,Fastmarkets,,,,trade_press,C,yes,2026-12-07,,gap
S0060,Argus Non-Ferrous Markets tellurium,Argus Media,,,,trade_press,C,yes,2026-12-07,,USGS price source
S0061,Asian Metal tellurium prices,Asian Metal,,,,trade_press,C,yes,2026-12-07,,gap
S0062,SMM historical price database,Shanghai Metals Market,,,,trade_press,C,yes,2026-12-07,,gap
S0063,Project Blue / CRU / BNEF tellurium market reports,various,,,,other,C,yes,2026-12-07,,gap
S0064,ICSG World Copper Factbook,International Copper Study Group,,,,agency_report,B,no,2026-12-07,,not accessed in WP0
S0065,China export controls summary table (suspensions and still-valid measures),Pillsbury Winthrop Shaw Pittman,,2025-11,,other,C,no,2026-12-07,,via enricher; URL not captured
S0066,MOFCOM suspension extension report,ChemRadar,,2026-11,,trade_press,C,no,2026-12-07,,via enricher; URL not captured
S0067,Rio Tinto starts tellurium production at Kennecott (media release; Form 6-K),Rio Tinto,,2022-05-11,,company_filing,A,no,2026-12-07,,via enricher and USGS MYB 2022 reference; URL not captured
S0068,Rio Tinto Form 6-K (Kennecott tellurium plant investment),Rio Tinto / SEC,,2021-03-08,,company_filing,A,no,2026-12-07,,via enricher; URL not captured
```

**Deliverable D — gaps.csv**

```csv
gap_id,wp,description,impact,workaround,status
G001,WP3;WP4a,China refined Te output and capacity by plant; USGS gives only a national estimate (750-800 t) and conflicts with Vital (803 t),high,Triangulate USGS/BGS/WMD/Vital; Chinese company annual reports (Jiangxi Copper Zijin Tongling Yunnan Copper); copper refinery capacity,partly_closed
G002,WP3;WP4a,US Te output (Cu2Te at Kennecott and Freeport El Paso) withheld by USGS,high,Kennecott ~20 t/y statements; Nassar slime model; Freeport filings,open
G003,WP3;WP4a,Refined output in Belgium Germany Korea Philippines India Australia Chile Indonesia Kazakhstan Mexico Poland not estimated by USGS,high,Company reports (Umicore Aurubis LS MnM Pasar Boliden); EU CRM supply shares,open
G004,WP4a;WP4b,Te content of anode slimes and recovery rate by refinery,high,Nassar et al. 2022 country model; tank-house surveys; technical papers,partly_closed
G005,WP4a;WP6,Cross-border flows of anode slimes and Cu2Te; no dedicated HS lines,high,Company disclosures (US Cu2Te exported to Canada/Mexico); mirror trade in precious-metal residue codes (unverified),open
G006,WP1;WP6,China tellurium metal (2804500001) export tonnages 2023-2026 not found free,high,Query GAC online portal at 10-digit; CdTe exports as proxy,open
G007,WP1,Paid benchmark daily/monthly price history (Fastmarkets Argus Asian Metal SMM),high,USGS annual Argus averages; SMM free snapshots; customs unit values,partly_closed
G008,WP2;WP7,First Solar Te intensity (g/W) sourcing split and contract terms; 10-K gives no tonnages,high,10-K risk factors; GW output; literature intensity values (to source in WP2),open
G009,WP2,Demand by application outside CdTe; USGS shares changed 40%->70% solar,medium,USGS + Vital + CNIA; thermoelectric industry data,open
G010,WP8,Inventories and stockpiles (producer W in US; China state reserve unknown; US Government stockpile none),medium,Price/flow inference,open
G011,WP5,Recycling volumes (CdTe new scrap and EOL); no tonnages published,medium,First Solar recycling facilities and liability; EU EOL-RIR ~1%,open
G012,WP3,Code-compliant Te resources (NI 43-101/JORC/S-K 1300); USGS dropped reserves in MCS 2026,medium,Targeted project search in WP3,open
G013,WP1,USGS MCS editions 2011-2014 and Data Series 140 not retrieved (2010-2012 gap),medium,Retrieve archived MCS PDFs,open
G014,WP4a,ICSG electrolytic vs SX-EW refinery data not accessed,medium,ICSG Factbook (free) and USGS copper chapters,open
G015,WP6,Japan 2804.50-000 mixes boron and Te; Korea line unverified for HSK 2022,medium,Use USGS assumption; verify Korea K-stat,partly_closed
G016,WP2,China consumption conflict (Antaike 600 t 2022 vs CNIA 262 t 2024),medium,Clarify definitions in WP2,open
G017,WP5;WP6,HS lines for Te waste/scrap and compounds (other than China CdTe) unverified,low,Check national tariffs,open
G018,WP7,Company filings (5N Plus Umicore Boliden Aurubis JX MMC Sumitomo MM LS MnM Vital Glencore Southern Copper Codelco Teck Nyrstar) not reviewed in WP0,medium,WP7 review,open
G019,WP0,NRCan/StatCan Japan METI/JMIA Korea KOMIR China CGS IEA data explorer not checked,low,Check in WP1/WP3,open
```

## Open questions and gaps

1. What is China's true refined output, plant by plant? Does 750–800 t include crude TeO2 or secondary material?
2. How much Cu2Te do Kennecott and Freeport produce each year, and where is it refined (5N Plus Canada; Mexico)?
3. Does the Republic of Korea refine significant Te? This bears on the 24% share in the EU study.
4. Which Belgian, German, Philippine and Indian refineries recover Te, on documented evidence?
5. What are China's tellurium metal export tonnages and unit values for 2024, 2025 and 2026 (GAC portal)?
6. What Te intensity (g/W) do First Solar modules have, and what are its sourcing and recycling yields?
7. Why do the Chinese consumption figures from Antaike and CNIA differ?
8. Which USGS revisions apply for 2010–2016? MCS editions 2011–2014 and Data Series 140 were not retrieved.
9. Is the SMM USD series VAT-exclusive? RMB 798.5 versus about $105 suggests VAT may be excluded, but this is unverified.
10. Not found at all: free Te inventory data, recycling tonnages, Te contract terms, and code-compliant Te resource reports (not searched in WP0).

---

## Reference marks [n] used above

Added when saving, so each [n] mark in the memo resolves to a link. The memo text above is unchanged.

[1] https://usgs.gov/publications/mineral-commodity-summaries-2026
[2] https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-tellurium.pdf
[3] https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-tellurium.pdf
[4] https://pubs.usgs.gov/periodicals/mcs2024/mcs2024-tellurium.pdf
[5] https://www.fastmarkets.com/insights/market-reacts-cautiously-to-chinas-immediate-export-control-on-certain-critical-metals/
[6] https://www-old.metal.com/Bismuth-Selenium-Tellurium
[7] https://news.metal.com/newscontent/103158882-ministry-of-commerce-and-general-administration-of-customs-export-controls-imposed-on-tungsten-tellurium-bismuth-molybdenum-and-indium-related-items (same page as [28]; the research tool listed a truncated form of this URL)
[8] https://nora.nerc.ac.uk/id/eprint/541620/1/WMP_2020%20to%202024.pdf
[9] https://www.bmf.gv.at/dam/jcr:b778238b-9952-4fee-84ab-f3293b00c4e9/WMD%202025.pdf
[10] https://pubs.usgs.gov/periodicals/mcs2023/mcs2023-tellurium.pdf
[11] https://pubs.usgs.gov/periodicals/mcs2022/mcs2022-tellurium.pdf
[12] https://apps.usgs.gov/minerals-information-archives/mcs/mcs2017.pdf
[13] https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/selenium/mcs-2016-tellu.pdf
[14] https://pubs.usgs.gov/periodicals/mcs2020/mcs2020.pdf
[15] https://pubs.usgs.gov/periodicals/mcs2021/mcs2021.pdf
[16] https://pubs.usgs.gov/publication/ofr20261018/full
[17] https://nora.nerc.ac.uk/id/eprint/539285/1/WMP_2019-2023_COMPLETE.pdf
[18] https://nora.nerc.ac.uk/id/eprint/534467/1/WMP_2013_2017.pdf
[19] https://publications.jrc.ec.europa.eu/repository/bitstream/JRC117839/kjna29879enn.pdf
[20] https://www.usgs.gov/centers/national-minerals-information-center/japan
[21] https://www.customs.go.jp/english/tariff/2024_04_01/data/e_28.htm
[22] https://www.customs.gov.lk/wp-content/uploads/2023/05/Chapter-28.pdf
[23] https://pubs.usgs.gov/myb/vol1/2022/myb1-2022-selenium-tellurium.pdf
[24] https://finance.sina.com.cn/jjxw/2025-02-06/doc-ineiptny1596624.shtml
[25] https://m.gelonghui.com/p/1738277
[26] https://www.argusmedia.com/metals-platform/newsandanalysis/article/2707371-Tepid-demand-may-cut-China-s-tellurium-prices-further
[27] https://news.metal.com/newscontent/103936281-Chinas-Refined-Bismuth-Output-to-Drop-17-in-May-2026-Amid-Tight-Raw-Material-Supply
[28] https://news.metal.com/newscontent/103158882-ministry-of-commerce-and-general-administration-of-customs-export-controls-imposed-on-tungsten-tellurium-bismuth-molybdenum-and-indium-related-items
[29] https://www.iea.org/policies/26795-decision-to-implement-export-controls-on-tungsten-tellurium-bismuth-molybdenum-and-indium-related-items
[30] https://www.um-material.com/news/china-implements-export-controls-on-tungsten-tellurium-and-other-related-items/
[31] https://pv-magazine-usa.com/2025/02/07/china-adds-export-restrictions-for-thin-film-solar-minerals/
[32] https://www.metal.com/en/newscontent/103163052
[33] https://critical-minerals-news.com/tellurium-price/
[34] https://raremetals.net/prices/
[35] https://www.world-mining-data.info/wmd/downloads/PDF/WMD%202025.pdf
[36] https://www.sec.gov/Archives/edgar/data/1274494/000127449426000021/fslr-20251231.htm
[37] https://stocklight.com/stocks/us/nasdaq-fslr/first-solar/annual-reports/nasdaq-fslr-2025-10K-25663226.pdf
[38] https://scrreen.eu/wp-content/uploads/2023/08/SCRREEN2_factsheets_TELLURIUM.pdf
