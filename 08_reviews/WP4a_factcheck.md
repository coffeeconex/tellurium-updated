# WP4a expansion fact-check

- **What was checked:** the WP4a expansion, which is staged in `04_research/_staging/WP4a_expansion` and merged into `WP4a_refinery_map_v3` and `WP4b_untapped_recovery_v2`.
- **Reviewer:** a separate agent with no access to the authoring work. It was given only the claims, their source IDs, URLs and locators, and was told to confirm each claim from the source itself, not from memory.
- **Sources accessed:** 2026-12-09.
- **Date recorded:** 2026-12-09.
- **Standard applied:** `evidence_standard.md` §4. At least 10 numbers are checked, plus the most consequential claims.

**Result: 24 items checked. 18 match, 6 match in part, none contradicted.** No number in the CSVs is wrong. The partial matches are wrong citations, wording or dates, not wrong values.

| # | Number / claim | Source ID | Matches | Correction |
|---|---|---|---|---|
| 1 | Bulgaria refinery Te 2025 = 1 t contained | S0001 | yes | – |
| 2 | Bulgaria 2024 = 1 t; capacity 5 t | S0001 | yes | – |
| 3 | Footnote 8 country list; no Korea figure in the table | S0001 | yes | – |
| 4 | Bulgaria 3 t/y 2019–2021 (BGS) | S3054 | yes | Table 4, p.14-4 |
| 5 | HCL no Te since 2004-05 | S3054 | yes | p.14-2 |
| 6 | USGS attributes Bulgarian Te to Gorubso Kardzhali, not Pirdop | S4022 | yes | Table 2 |
| 7 | Ilo refinery 294.8 kt/y, 244.2 kt (2025); PMR 460 t/y slime, 353.6 t (2025) | S4629 | yes | pp.36–37 |
| 8 | La Caridad 300 kt/y, 227.8 kt; PMR 1.8 kt/y, 1.0 kt; Toquepala SX-EW 56.3 kt/y, 23.5 kt | S4629 | yes | – |
| 9 | La Caridad anodic mud → PM plant recovering Se, Ag, Au (no Te) | S4629 | partly | The sentence is in SCC's general refining description (p.33) and names no site. Change R0052 notes: "SCC's general refining description: anodic mud is processed at a precious-metal plant recovering Se, Ag and Au; site not named; Te not mentioned". The evidence for `none` is weaker than stated (see decision 1). |
| 10 | Atlantic Copper 2024 cathode 254,388 t; slimes 816 t; Cu2Te plant | S4639 | yes | §2.1–2.2, pp.3–5 |
| 11 | Cu2Te among products; slimes sold mainly to Asia | S4637; S4640 | yes | – |
| 12 | CCR Te → TeO2 shipped to customers; ~325 kt/y; TeO2 in product list | S4601; S4602 | yes | The capacity figure comes from S4602 p.4, not S4601 (both are already cited in R0005) |
| 13 | PASAR produced Cu2Te in 2024 | S4634 | yes | pp.3–4 |
| 14 | KGHM PM products Ag, Au, Pt-Pd concentrate, Se (no Te) | S4636 | yes | p.24. Only part of the document was searched for "tellurium" |
| 15 | Głogów I ~240 kt, Głogów II ~235 kt | S4635 | yes | Slide 11 |
| 16 | Kamoa-Kakula 500 kt/y anode; first anode 29 Dec 2025 | S4606; S3193 | partly | The anode basis and date come from S4606 only. S3193 says "direct-to-blister" with start-up on 21 Nov 2025. Cite S4606 for the anode figure. |
| 17 | Offtake 80% CITIC + Gold Mountains (Zijin), 20% Trafigura | S4608 | partly | The 80% is a combined share with no split between the two buyers. Trafigura's contract is a 3-year term signed in June 2025. Reword RL4A05/RL4A06 and the R0201 notes. |
| 18 | Kazzinc 70 kt/y cathode; crude Se 97.5%, 24 t/y | S4623; S4624 | yes | – |
| 19 | Mopani Mufulira electrorefinery 220 kt/y | S4643 | partly | The source says "Mopani refinery, 220 kt/y" but does not name Mufulira. The location rests on S4645 (SAIMM 2018); cite both. |
| 20 | Hindalco Dahej 500 kt/y; PM plant Au, Ag, Se | S4613 | yes | – |
| 21 | Adani EIA Cu2Te 21+21 t/month; Te 4+4 t/month | S4619 | partly | The source gives totals only: Cu2Te 42 t/month, Te 8 t/month, no phase split. The applicant is Adani Enterprises Ltd (1.0 MTPA proposal). The derived 504 t/y and 96 t/y figures are unchanged. Reword the R0042 notes and S4619. |
| 22 | PTFI PMR 6,000 t/y slime; Se 285 t, Bi 220 t; no Te | S4620 | partly | The values match, but the publication date is 2023-03-29, not 2023-04-05. Correct S4620's `publication_date`. |
| 23 | Zhezkazgan smelter and refinery 250 kt/y each | S4628 | yes | Table 2, p.24.14 |
| 24 | Kazzinc Te ~17–18 t/yr (historical) | S4627 | yes | p.4.8 |

## Reviewer findings that bear on the register

1. **USGS MYB 2019 Bulgaria (S4022), Table 1, gives refined Te in kilograms.** The figures for 2015–2019 are 4,046 / 4,479 / 5,095 / 3,931 / 2,944 kg. That puts 2019 at about 2.9 t, which agrees with the BGS 3 t. It also supports the high scenario's 3 t/y basis for F4A-001.
2. **Text extracted from MCS 2026 (S0001) is garbled for Sweden 2024 and the world totals:** footnote markers run into the numbers. The Bulgaria cells are not affected. Check those cells visually before anyone uses them.
3. **Atlantic Copper's precious-metals page (S4640) gives Te in anode slimes as 0.4–1.2%, normally 0.7%.** This is a public input for estimating the Te contained in R0037's slimes (`te_in_slime_pct`). It is not used yet.
4. **USGS MYB 2020-21 Kazakhstan (S4628) shows a combined "minor metals (indium, selenium, tellurium, thallium…)" row** for Belogorskiy, Chimkent and Ust-Kamenogorsk, with a footnote saying it is unknown which of these are still produced. This weakens R0204's `intermediate_only` status (see decision 2).
5. **The Adani proposal (S4619) also lists Se at 24 t/month and anode slime at 500 t/month.** These are design figures.

## Limits of this review

- KGHM (item 14) and Southern Copper (item 9) were searched only in part for any mention of Te.
- Items 1–3 and 12 were checked against cached copies of the sources.
- Nothing in this review came from memory.

## Status

**Passed. Corrections applied on 2026-12-09 with the user's approval.** All six partial items were corrected in the staging files, `WP4a_refinery_map_v3` and `WP4b_untapped_recovery_v2`, and the model was rebuilt. Decisions taken: R0052 stays `none` with confidence lowered to B; R0204 is set to `unknown`. Reviewer finding 3 was also applied: R0037 `te_in_slime_pct` is 0.7.

| Decision | Options |
|---|---|
| 1. R0052 La Caridad `te_recovery_status` | **Decided:** keep `none`, confidence B |
| 2. R0204 Kazzinc `te_recovery_status` | **Decided:** `unknown` |
