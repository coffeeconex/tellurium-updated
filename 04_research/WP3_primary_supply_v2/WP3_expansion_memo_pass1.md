# WP3 expansion: global register of tellurium-bearing mines, deposits and projects

**Status: partial coverage.** The Research run could not start because the account had no usage left for one. This pass used ordinary web search instead. Every country that was not assessed has its own gap ID (G311–G343). Do not treat this register as complete until those gaps are worked.

## Research cut-off date

Searches were run on **9 December 2026**. "Current" statements are as of that date. Data more than 3 years old that is used as current is flagged in the CSV notes. That covers Kumtor 1992, the KGHM Te grade from 1987, Dongping 2000 and Kajaran 2001.

## Method and country checklist

- **Method.**
  - Searches were run by country and by asset, in English, Chinese, Polish, Romanian and Spanish.
  - Sources were geological surveys, peer-reviewed papers, government reports, company pages and free trade press.
  - No paywalled data was used. The S&P Global page cited is a free article.
  - Every registered asset has documentary evidence of Te in its ore, concentrate or mineralogy. Large copper mines with no public Te evidence are listed in the checklist but are not registered as Te-bearing assets.
  - IDs used: assets M0101–M0116, sources S3101–S3146, gaps G311–G346. Earlier gaps G003, G012, G303 and G304 are updated under their existing IDs.
- **Checklist.** The full table is in `supporting_country_checklist.csv` (41 rows). It gives, for each country, the assets checked, the sources searched, the Te evidence class, the result and the gap ID. In summary:
  - **Te grade found:** Indonesia, Poland, Kyrgyzstan and China (Xiaoqinling).
  - **Qualitative Te evidence:**
    - Countries: UK/Ireland, Philippines, Russia, US, Mexico, Greece, Romania, Japan and Iran.
    - Iran's evidence is Te in anode slime only.
  - **Absent or not recovered:**
    - KGHM does not recover Te.
    - Balkhash refines Se but mentions no Te.
    - The Čukaru Peki pyrite study does not list Te among its elevated elements.
    - Golden Mile gold is extracted but its Te is not.
  - **No public evidence, or not searched:** every other country. Each has a gap ID.

## New assets by country

All figures are as reported by the cited source unless marked otherwise. Contained Te is in tonnes.

| ID | Asset (country) | Status | Te evidence | Te fate | Conf. |
|---|---|---|---|---|---|
| M0101 | Curraghinalt (UK, Northern Ireland) | development (public inquiry) | Bi-Au-Ag tellurides. About 157 t Te in the 2018 resource and about 37 t in the 2016 reserves. These are preliminary government estimates from Au grade, not a Te resource (S3101 p.9). About 3–4 t/y if fully recovered. The applicant has stated it intends to extract Te commercially (S3102) | unknown | C |
| M0102 | Cononish (UK, Scotland) | care_maintenance (restart announced 2025) | Te/Au ≈2.4. About 7 t contained Te (earlier estimate, cited in S3101) | unknown | D |
| M0103 | Grasberg district (Indonesia) | operating | Ore 2.7 ppm Te; concentrate 16 ppm Te (S3104) | sold_in_concentrate | B |
| M0104 | KGHM Legnica-Głogów district (Poland) | operating | Ore about 2 ppm, locally up to 10 ppm. Not recovered by KGHM (S3105, citing 1987 data) | sold_in_concentrate | D |
| M0105 | Lepanto/Far Southeast (Philippines) | historical | Te in enargite, enriched near the Far Southeast porphyry | unknown | C |
| M0106 | Acupan (Philippines) | operating (limited) | Au-Ag-Te epithermal | unknown | C |
| M0107 | Kumtor (Kyrgyzstan) | operating | Ore 9.7 g/t Te (USBM 1992) | unknown (doré route) | D |
| M0108 | Aginskoe (Russia, Kamchatka) | operating (as of 2013) | Calaverite, hessite, altaite | unknown | D |
| M0109 | Sandaowanzi (China) | operating | Au-Ag tellurides; USGS says Te is "likely" recovered, amount unknown | unknown | C |
| M0110 | Xiaoqinling concentrator, unnamed (China) | operating at test date | Feed 14.8 g/t Te. Industrial test at 300 t/d gave a Te concentrate of 241.6 g/t at 95.4% recovery (S3119) | unknown | D |
| M0111 | Dongping (China) | operating (2000) | Te-rich alkaline-hosted Au | unknown | D |
| M0112 | Zhuojiazhuang (China) | operating | Native Te, altaite, Au-Ag tellurides | unknown | D |
| M0113 | Perama Hill (Greece) | development | Au-Ag-Te-Se high-sulfidation deposit | unknown | C |
| M0114 | Roșia Montană (Romania) | historical | Tellurides. Press claims of 20–40 g/t Te in the region are not verified | unknown | D |
| M0115 | Golden Sunlight (US) | operating (tailings) | Tellurides; a 2015 study looked at Te as a by-product | unknown | C |
| M0116 | Moctezuma/La Bambolla (Mexico) | historical | Au-Te deposit; US Bureau of Mines investigated its Te (1964) | unknown | D |

**Updates to v1 assets.** These are recorded under the gap IDs; no v1 rows were repeated.
- **Emperor/Vatukoula (M0013).** It ran a commercial Te metal circuit from 1976 to 1980 (S3127). Gold output fell 64% in 2025 (S3137), and the operator is considering exporting concentrate instead of doré (S3136).
- **Golden Mile (M0012).** Gold is extracted but its Te is not (S3127).

## Concentrate destinations and Te recovery points

The full mapping is in `supporting_concentrate_destinations.csv`.

- **Grasberg → PT Smelting (R0044) and Manyar/PMR (R0045).** WP4b classes R0044 as intermediate-only and R0045 as none. So the Te in Grasberg concentrate (about 16 ppm) is currently not recovered as saleable Te in Indonesia.
- **KGHM → Głogów/Legnica (R0036).** WP4b records "unknown". S3105 says Te is not recovered. **Recommendation:** WP4 should set R0036 to `none` and cite S3105.
- **Kamoa-Kakula (DRC) → Lualaba smelter (CNMC) and its own smelter.** Offtake is split between CITIC Metal and Zijin (S3109, S3110, S3144). Neither smelter is in the refinery register.
  - **Flag:** WP4a's R0055 says DRC refined copper is 100% SX-EW. That may be true of refined cathode. But blister from concentrate smelting carries Te out of the DRC to refineries that are not publicly named. This deserves a WP4 check.
- **Kumtor → doré → Kyrgyzaltyn refinery.** There is no Te route.
- **Kajaran (Armenia) → Alaverdi → blister to Germany (2001 data).** Alaverdi stopped smelting copper in 2019, per USGS.
- **Every other new asset:** the destination is unknown (gap G346).

**Te recovery points.**
- No new asset was found that recovers Te at the mine as a saleable product.
- The Xiaoqinling test sends Te to a mixed Au-Ag-Te concentrate. That is not first saleable Te, and the plant's current status is unknown.

## Countries with no public Te evidence

At mine level we found no public Te data for:
- DR Congo, Zambia, Chile, Peru, Kazakhstan, Mongolia, Panama, Argentina, Brazil, Serbia, Armenia and Papua New Guinea (Porgera's Te fate).
- Copper mines in the US, Canada and Australia beyond the v1 assets.

We did not search Turkey, the Iberian Pyrite Belt, Laos/Myanmar, Ecuador, southern Africa, the Gulf states and Cyprus, Pakistan/Vietnam, Eritrea/Mauritania, or Georgia/Tajikistan. Each country is logged under its own gap (G311–G343). These are evidence gaps, not evidence of zero Te. The model contract applies: missing rows never count as zero.

## Implications for supply

1. **No new mine supply rows.** `WP3_supply.csv` contains the header only. No new asset recovers saleable Te at the mine, so under the counting rule all new by-product Te is counted, if at all, at the refinery (WP4a/WP4b). Mine-primary supply stays at Kankberg plus small Chinese output, as in v1.
2. **The pipeline beyond Kankberg is thin and early.**
   - Curraghinalt is the only Western project where the developer has publicly said it intends to recover Te. Its potential is about 3–4 t/y on a preliminary estimate, and it depends on the planning inquiry.
   - The Chinese Te-gold mines (Sandaowanzi, Xiaoqinling) may already recover some Te into concentrate. No tonnage is public, and any Te they produce would probably fall inside the Chinese refinery totals.
3. **Concentrates from large copper mines have low Te grades** (Grasberg 16 ppm, KGHM ore about 2 ppm). Te in them is neither paid for nor penalised, so mine-side behaviour will not respond to Te prices. This supports v1's conclusion that refinery recovery is the lever.
4. **Two leads to raise with WP4:**
   - DRC blister leaving the country (a Te flow that WP4a treats as SX-EW).
   - La Oroya (Peru), which historically recovered Te and is not in the refinery register.

## Open questions and gaps

- **G311–G343:** country gaps, as listed in `WP3_gaps.csv`. The highest-impact ones are DRC, Chile, Peru and China copper mines (G311, G313, G314, G318).
- **G344:** Curraghinalt's Te route, product and planning outcome. Next step: read the applicant's Statement of Case (October 2025) and section 4 of the DfE report. Only the first part of that report was read.
- **G345:** the identity and current status of the Xiaoqinling plant.
- **G346:** plant-level concentrate destinations for most major copper mines.
- **Updated earlier gaps:**
  - G003 and G304 move to partly_closed.
  - G012 stays partly_closed. No new code-compliant Te resource was found; the Curraghinalt and Cononish tonnages are estimates.
  - G303 stays open.
- **Not addressed:** G301, G302, G305–G309 are unchanged.
- **Status checks still needed:** the operating status of Aginskoe, Dongping, Zhuojiazhuang, Golden Sunlight and Acupan, and the ownership of Kumtor, were not re-verified. Their status fields are best available and graded D/C.
- **Inputs:** `WP4a_memo_v1.md` was not re-read in full. Destination mapping used the WP4b refinery register.
