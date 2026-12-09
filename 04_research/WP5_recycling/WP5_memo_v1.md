# WP5 – Recycling and Secondary Tellurium Supply: Research Memo and Data Tables (SFA Oxford, Global Te Market Assessment to 2035)

**Research cut-off date: 9 December 2026.** Only public sources were used. All tonnes are metric tonnes of contained Te unless stated otherwise.

Recycling is a real tellurium flow today, but almost all of it is one captive loop. First Solar recycles CdTe deposition overspray, off-spec modules and a small number of field returns. A third party refines the material and returns it to First Solar as CdTe. We estimate this loop at about 170 t Te in 2025 (range 120–230 t). End-of-life (EOL) recovery adds only about 8 t. Merchant secondary Te sold on the open market is close to zero. Because WP2 demand is gross, this loop must enter the balance as `recycling_new_scrap`. It plausibly explains about 40–80% of the ~300 t 2025 gap (G034).

## TL;DR
- **WP2 intensity is gross, so `recycling_new_scrap` rows are produced and counted once.** About 20% of gross CdTe Te (≈210 t in 2025) leaves deposition as overspray or scrap. About 80% of that is recovered (≈170 t; range 120–230 t) and returned to First Solar under a tolling-type loop. First Solar's 2026 Corporate Responsibility Report says the recovered "unrefined semiconductor material product … is sent to a third-party for refining and returned to us". This Te is not in the USGS country refinery estimates. Count it in the balance (access = captive); it is not merchant supply.
- **EOL CdTe is small until the 2030s.** Of ~92 GW of CdTe installed in 2002–2025, the Te contained in retiring modules is 5–28 t in 2025 (base 14 t). It rises to 18–73 t by 2030 (base 40 t) and 55–160 t by 2035 (base ~100 t). Realistically recovered EOL Te is ~8 t (2025), ~23 t (2030) and ~60 t (2035, base). Merchant external Te from EOL is ≤3 t/yr in base and ~14 t at most in the high case.
- **Total secondary Te counted in the balance (base) is ~180 t/yr in both 2030 and 2035**, with a range of ~100–320 t in 2030 and ~70–470 t in 2035. The mix shifts from >95% new scrap today to about one-third EOL by 2035. Other streams are either internal loops or already inside primary refinery output (WP4), or are dissipative: thermoelectric (TE) scrap (~48 t Te/yr arising), e-scrap and old stocks.

---

## Research cut-off date
9 December 2026. Sources published after this date are not considered. Key 2026 documents: First Solar's 2026 Corporate Responsibility Report (CRR, reporting 2025 data), the IEA-PVPS T12-32:2026 recycling LCI report (April 2026), First Solar's FY2025 10-K and Q3 2026 10-Q, and the Fraunhofer ISE Photovoltaics Report (2026 edition).

## Treatment of manufacturing scrap vs WP2 demand
**(i) WP2 intensity is gross; therefore `recycling_new_scrap` rows are produced.** This is confirmed. WP2 states that no intensity value is net of recycled scrap. The gross 2024 intensity (~60 t/GW) is well above the deposited content (49 t/GW at 19%/3 µm, Joule/Sartor et al. 2026). That implies a deposition yield of 71–82%. The 18–29% difference is overspray and residue, which First Solar captures and sends out for refining.

**Evidence for a captive or tolled loop (not merchant sales):**
- First Solar CRR 2026, p. 22: "The metals are then precipitated into an unrefined semiconductor material product which is sent to a third-party for refining and returned to us for manufacturing new solar modules."[1]
- First Solar CRR 2025, p. 35: "Our goal is to be able to feed all our recycled materials back into the solar supply chain, as we currently do with our semiconductor material."[2]
- IEA-PVPS T12-32:2026, §2.1: the unrefined semiconductor material (USM) "is sent to a third-party facility for processing into semiconductor-grade cadmium telluride, enabling closed-loop recycling."[3]

**Who refines it.** No source names the refiner of the USM (gap G510). 5N Plus is the most likely refiner: it is First Solar's CdTe supplier; its AIF lists "recycling services" for Specialty Semiconductors customers; it credited expanded "recycling capabilities" in Montréal and Eisenhüttenstadt for the 50% volume increase in the 4 June 2024 renewal; and it ran a Kulim (Malaysia) plant "dedicated to recycling cadmium telluride bearing residues until September 2020" (5N Plus AIF FY2022, Properties), sold in August 2022.[4][5]

**Model treatment (recommended).** Book the recovered Te as `recycling_new_scrap` with stage SEC, `count_in_balance = yes` and `access = captive`.
- It must be credited somewhere, because demand is gross. Otherwise the model will show a structural deficit of ~170 t that does not exist physically.
- It is not merchant supply and must not be added to "commercially available external Te". In the three-volume framework it is volume (b), realistically recovered.
- This deliberately departs from the generic rule ("no for captive/tolled loops"), which assumes net intensities. If SFA switches WP2 to net intensity, set these rows to `count_in_balance = no` and cut WP2 CdTe demand by the same tonnes. Do not do both.

**Double-counting checks performed:**
1. **USGS country refinery figures.** Canada (28 t, MCS 2026) is far below the ~170 t loop and is refinery production from copper by-product, so the loop is not embedded. The US figure is withheld; USGS says only that Te "was recycled from CdTe solar cells in the United States, but the quantity recycled was limited."[6] Risk: low.
2. **Vital Materials' 2024 production figure (1,179 t).** There is no evidence that Vital refines First Solar's USM, but Vital's methodology is proprietary (gap G514). Risk: medium.
3. **WP2 demand.** WP2 is gross, so the loop sits on both sides once and nets to zero physically. Consistent.
4. **Kennecott Te** is primary supply in WP4 and must not be confused with recycled CdTe. Rio Tinto's 8 Mar 2021 release (SEC 6-K, Ex-99.4) says the US$2.9 m plant "will have a capacity to produce approximately 20 tonnes of tellurium per year". The Te is refined by 5N Plus and is to "primarily be supplied to First Solar".

## Manufacturing scrap
**Quantification (base, derived):** new-scrap Te arising = WP2 gross demand × (1 − deposition yield). With a 2025 yield of 78% (mid-point of 71–82%): 956 t × 0.22 ≈ 210 t Te arising. A recovery factor of 0.8 gives ≈170 t recovered. The 0.8 combines overspray capture (Marwede & Reller 2012 assume 75%, range 50–99%) with refining yield (First Solar reports ≥90% semiconductor recovery).[7][8] Range: 120–230 t. 2024: 954 × 0.22 × 0.8 ≈ 170 t. Per GW this is ~13 t/GW arising and ~10 t/GW recovered. WP2's G201 note ("net would be ~10–25% lower") is confirmed at ~18% (base).

**Sub-streams:**
- **(a) Deposition overspray and equipment residues.** The bulk, roughly 130 t in 2025 (estimate). Not reported anywhere.
- **(b) Off-spec, broken and mislabelled modules** processed in First Solar's own plants.[3] Collected tonnage (40,400 t in 2024; 59,522 t in 2025) "includes both manufacturing-line scrap and modules returned from the field" (CRR 2026, p. 19).[1][2] First Solar says 112,000 t ≈ 3 million modules (~37 kg/module); at ~0.46–0.5 kW/module, 59,522 t ≈ 0.8 GW holding ~40 t Te (~27 t in 2024).[2]
- **USM is not Te.** First Solar reports "semiconductor materials" at 0.5% (2024) and 1.3% (2025) of collected mass, i.e. ~200 t and ~770 t of precipitate.[3] CdTe is <0.1% of module mass, so do not use USM tonnes as Te.[9][2]

**Recovery rates:** global material recovery ~95% (2024) and >95% (2025);[2][1] semiconductor recovery "≥ 90 mass-%"; "One kilogram of First Solar's semiconductor material can be recycled 41 times."[1][2]

**Other CdTe makers.** No public source covers Chinese CdTe makers (CNBM/Triumph, Advanced Solar Power) (gap G515). With China at ~23 t of CdTe demand (WP2), their scrap is ≤5 t Te/yr and immaterial.

## End-of-life CdTe
**Installed base (cohorts).** First Solar is used as a proxy for global CdTe; Fraunhofer counts only First Solar for thin film, ~16 GWp in 2025.[10]
- First Solar had sold ">75 GW" by end-2024 and ">93 GW … as of the end of 2025".[1][2]
- Milestones: "over 10 GW" installed by January 2015;[11] ~25 GW shipped by end-2019; 50th GW produced by early 2023.[12][13][14]
- Annual production (GW DC): 2015 2.5,[11] 2018 2.7, 2019 5.7, 2021 7.9, 2022 9.1, 2023 12.1, 2024 15.5, 2025 16.1.[15][16][14][2] 2020 is ~5.9 (guidance; actual not retrieved). 2016+2017 is derived at 4.1. Pre-2015 is one ~10 GW block (mean install year 2011). The sum, ~91.5 GW, matches the 93 GW sold.

**Installation regions.** Estimated from 10-K net sales by customer country (dollars by invoice country, not MW by site; distorted in the 2012–2020 systems era).
- 2008: 94% of sales to EU-headquartered customers; 2009: 86%; 2011: 43% EU and ~45% US. From 2012 the US is 66–96% of sales.[17][18][19][20][21]
- India is overridden by First Solar's statement: "Since 2011, the 5 GW of First Solar products sold in India" (CRR 2026, p. 15); "just above 2 GW" by 2021.[1][22]
- Result (cumulative to 2025): US ~75 GW, EU ~6 GW (mostly Germany, 2007–2011), India ~5 GW, rest of world ~6 GW (Japan, Australia, Chile, Canada, Jordan/UAE, Turkey).

**Te content (deposited, which is what EOL modules contain):** 60 t/GW for the pre-2015 block (Marwede & Reller: ~2 µm, ~11.7% efficiency in 2010); 55 t/GW for 2015–2018, 52 for 2019, 49 for 2020–2023 (Joule: 19%, 3 µm), 47 for 2024, 45 for 2025. Projected base: 37 t/GW in 2030 and 30 t/GW in 2035, consistent with WP2's gross 47/38 t/GW at ~78–80% yield and with Joule's 28 t/GW at 22%/2 µm. Te stock in the field at end-2025 is ≈4,600 t (derived).

**Retirement profile.** Weibull F(t) = 1 − exp(−(t/T)^α) with T = 30 years:
- Low: IRENA/IEA-PVPS 2016 regular-loss, α = 5.3759.[23]
- Base: α = 3.5 (US EPA "mid loss" case).[24]
- High: IRENA early-loss, α = 2.4928 (calibrated on 0.5% transport/installation loss, 0.5% within 2 years, 2% after 10 years, 4% after 15 years). At 20 years, regular-loss has retired 10.7% and early-loss 30.5%.[25][26]
- First Solar's liability funding assumes "an estimated solar module life of 25 years".[27][28] But its modules have operated >30 years at NREL Golden and retain >80% performance, which supports low/base over high.[1] The high case stands in for repowering.

**Te contained in retiring modules (theoretical, t):**

| Year | Low | Base | High |
|---|---|---|---|
| 2025 | 5 | 14 | 28 |
| 2030 | 18 | 40 | 73 |
| 2035 | 55 | 98 | 160 |

The pre-2015 block, mostly EU and early US, provides ~70% of retirements in 2025 and ~25% in 2035.

**Collection.**
- **US (~80% of the fleet):** utility-scale owners; a First Solar Recycling Service Agreement (RSA) offered to all customers; and a legacy pre-funded programme for pre-2013 sales, now "discontinued", with a liability of $146.0 m at end-2025.[1][29][30][31] Possible RCRA hazardous status (TCLP Cd) pushes owners toward recycling.[32]
- **EU:** the WEEE Directive (PV included since 2012) makes collection mandatory.
- **India (~5 GW):** waste must be stored until FY2034-35, with no EPR recycling targets for PV, so ~0 recovered Te before 2035.[33][34]
- **Fleet-weighted collection:** base 0.60 (2026) → 0.69 (2035); low 0.40 → 0.49; high 0.80 → 0.89. **Recovery to refined CdTe:** base 0.90, low 0.85, high 0.95.

**Processing capacity check.** Derived: 136,000 t/yr ÷ ~74 t/MW ≈ 1.8 GW/yr of modules, holding ≈90 t Te/yr. Base 2035 EOL plus manufacturing-scrap modules (~68 + ~40 t) slightly exceeds this; the high case exceeds it ~2×. Expansion is assumed in base and high. First Solar's CRR 2026 equates 136,000 t to "up to 12 million modules", which conflicts with 3 million modules = 112,000 t in CRR 2025 (gap G519).[1][2]

## Other streams
| Stream | Te volume | Status | Treatment |
|---|---|---|---|
| Thermoelectric (Bi2Te3) manufacturing scrap (zone-melting ingot ends, dicing/kerf) | ~48 t Te/yr of waste arising (IOP "2026 roadmap toward sustainable thermoelectrics", §1.7)[35] | Material (>10 t). Mostly internal re-melting at ingot makers (e.g. secondary zone-melting, Fu et al. 2024).[36] Recovered share unknown. | Internal loop. No external credit unless WP2 TE intensity is gross (G517) |
| EOL thermoelectric modules | Unknown, small | Lab/pilot recovery (>90% Te as 99.9% TeO2 at scale-up)[37] | Theoretical |
| E-scrap / Se-Te photoreceptors | "very small amount" (USGS)[38] | Te reports to anode slimes at integrated smelters (Umicore, Boliden, Aurubis, Mitsubishi Materials Naoshima) | Inside primary refinery output (WP4). count_in_balance = no |
| Metallurgical additives, chemicals, optical discs, steel | Dissipative ("little or no scrap", USGS)[38] | Theoretical only | None |
| Detector/CZT and specialty-semiconductor scrap | Unknown, probably <10 t | 5N Plus recycling services | Mostly tolled; gap |
| Old stocks: Fanya Metal Exchange | 170 t sold Dec 2019 (starting price US$43/kg); Vital Materials bought it, "majority … consumed internally"[39][40] | One-off, not recycling | Stock drawdown 2020–2022; not in 2025+ supply |

The EU SCRREEN2 Tellurium factsheet (2023) says "very little material becomes available for recycling" and that "a very small quantity is currently recovered from end-of-life electrical products". It also cites a recycling rate of around 1%, with 5% dissipated in use; this figure still needs checking against the factsheet's secondary-supply section. UNEP's earlier EOL-RR is <1%. This matches our finding that EOL is <1% of supply today.

## Technologies and facilities
| Operator | Location | Process | Capacity (stated units) | Status | Te product |
|---|---|---|---|---|---|
| First Solar | OH, AL, LA (US); Sriperumbudur (IN); Kulim (MY); HCMC (VN); Frankfurt (Oder) (DE) | Shred, hammer-mill, H2SO4/H2O2 leach, precipitation → USM, then third-party refining to semiconductor-grade CdTe. 4th generation deployed 2022; 5th in development. 265 kWh/t[3][41] | 136,000 t modules/yr designed (2026); 112,000 t (2024). Throughput 40,400 t (2024), 59,522 t (2025)[1][2] | Operating | USM, then CdTe returned (captive)[2] |
| First Solar India | Sriperumbudur | As above | 21,900 t/yr designed, ~13,100 t processed to FY2026 (trade press);[42] CEEW cites 9,514 t/yr (G522) | Operating | USM[43] |
| 5N Plus | Montréal (CA); Eisenhüttenstadt (DE); formerly Kulim (MY) | Hydrometallurgical refining of CdTe-bearing residues to 5N+ CdTe | Not disclosed | Operating (Kulim closed Sep 2020) | CdTe, Te 5N–7N[4] |
| SOLARCYCLE | Mesa, AZ (US) | Thin-film CdTe pilot | Not disclosed (Odessa TX c-Si: 20,000 t/yr) | Pilot[3] | Not disclosed |
| PHOTORAMA / LuxChemtech | Tangermünde (DE) | Diamond-wire/flash-light delamination, leaching, electrowinning; CIGS line "compatible with CdTe" | 1,000 t/yr | TRL 7 pilot (ended Apr 2025)[3] | Metals via electrowinning |
| Loser Chemie, ANTEC, Veolia, ROSI, Reiling, Chinese recyclers | EU/CN | Not researched | — | — | Gap G516 |

Recovered CdTe must be re-refined to ≥5N for vapour-transport deposition, which is why the loop runs through a semiconductor refiner and not a smelter.[44]

## Economics and regulation
**Value.** At ~0.07% Te by module mass (derived), a tonne of CdTe modules contains ~0.7 kg Te, worth ~US$70–90 at US$100–130/kg (China 4N, 2026). Te value alone cannot pay for collection and treatment.[45] Trade press puts c-Si recycling at US$15–25 per panel, not CdTe-specific (grade D).[46]

**What drives recycling instead:** (1) cadmium liability and hazardous-waste rules; (2) First Solar's closed-loop CdTe cost avoidance — it raised its recycling liability in 2021 "due to lower estimated by-product credits for certain semiconductor materials recovered";[12] (3) pre-funded obligations: $146.0 m at 31 Dec 2025 and $145.9 m at 30 Sep 2026,[47] with a 10% rise in recycling cost per module adding $20.3 m.[48][30] No public per-module or per-watt CdTe recycling cost was found (G520).

**Regulation:**
- **EU:** WEEE 2012/19/EU covers PV; producer take-back mandatory.[49]
- **US federal:** no universal-waste listing yet. EPA announced the rulemaking on 23 Oct 2023. A J.J. Keller summary of EPA's 2026 regulatory agenda (published 3 Jul 2026) says the projected proposed rule for "Universal Waste Regulations for Solar Panels and Lithium Batteries" (RIN 2050-AH32) has slipped to August 2026; this date comes from a search snippet because the page did not render. EPA's own page still says it "is developing a proposed rule", so publication of the proposal could not be confirmed by the cut-off.
- **US states:**
  - Washington's PV stewardship sales prohibition is delayed from 1 Jul 2025 to 31 Jan 2031 (E2SSB 5175).[50][51]
  - California treats state-only hazardous PV modules as universal waste.[52]
  - New Jersey: S3399 (P.L.2025, c.211) was signed by Gov. Phil Murphy on 12 Jan 2026. Resource Recycling (6 Apr 2026) calls it "the first state to pass a mandatory solar panel recycling law... without an extended producer responsibility (EPR) framework". Resource Recycling (2 Nov 2026) reports NJDEP saying six sites may accept panels but only one recycles them, and that the universal-waste rule amendments were in legal review. These quotes come from search snippets (grade C).
- **India:** E-Waste (Management) Rules 2022 (in force 1 Apr 2023) require storage of PV waste "up to the year 2034-2035" with no EPR targets for PV, deferring Indian EOL Te recovery beyond 2035.[33][53]
- **China, Japan, Korea, Australia:** not researched (G518); negligible CdTe fleets.

**Competition with primary.** Recycled CdTe Te is cheaper than buying new 5N Te because First Solar already owns the material, so the Te price barely affects the loop. Prices matter only for a future merchant EOL stream, which stays <15 t/yr to 2035.

## Supply contribution to 2035
Volumes (a) theoretically recyclable, (b) realistically recovered (the balance entry; captive), and (c) commercially available external merchant Te. Units t Te. NS = new scrap.

| Year | Scen | (a) NS | (a) EOL | (a) total | (b) NS | (b) EOL | (b) total | (c) merchant |
|---|---|---|---|---|---|---|---|---|
| 2024 | actual | 210 | 12 | 220 | 170 | 6 | 180 | ~0 |
| 2025 | actual | 210 | 14 | 220 | 170 | 8 | 180 | ~0 |
| 2026 | L/B/H | 210/220/220 | 6/17/33 | 220/240/250 | 140/180/200 | 2/9/25 | 140/190/230 | 0/0.5/2.5 |
| 2030 | L/B/H | 140/200/290 | 18/40/73 | 160/240/360 | 90/160/260 | 7/23/58 | 100/180/320 | 0/1/6 |
| 2035 | L/B/H | 69/150/360 | 55/98/160 | 120/250/520 | 45/120/330 | 23/61/140 | 70/180/470 | 0/3/14 |

**Assumptions:** WP2 gross CdTe demand (base as given; 2028–2029 and 2031–2034 interpolated; low 947 → 386 t; high 1,000 → 2,011 t). Scrap share 22% (2025–2026) falling to 18% (2035). New-scrap recovery 0.65 / 0.80 / 0.90. EOL per the Weibull, collection and recovery assumptions above. Merchant share of EOL 0 / 5% / 10%.

The base secondary contribution is flat at ~180 t/yr: ~18% of base CdTe Te demand in 2030 and ~21% in 2035.

## The 2025 gap
**(ii) Recycling can explain about 130–240 t (base ~180 t) of the ~300 t 2025 gap (G034: 1,321 t consumption vs ~1,025 t identified refined supply), i.e. ~40–80% (base ~60%).** This holds only if WP2 consumption is gross of the First Solar loop and USGS supply excludes it; both appear to hold.
- **2024 check:** the Vital consumption–production difference was 129 t, consistent with a ~170 t loop partly offset by stock movements.
- **Remainder, ~60–170 t:** unreported or withheld primary output — US Kennecott (~20 t/yr design), Germany, Belgium (Vital's Tilly site, bought from 5N Plus in 2022),[4] Philippines/Japan/Korea refiners (USGS lists Canada, Germany, Philippines and Japan as US import sources);[54] thermoelectric scrap re-melt if WP2 TE demand is gross; inventory drawdown (the Fanya 170 t was absorbed 2020–2022); and basis differences (gross product vs contained Te).[40][55]

## Open questions and gaps
See table D. Key open items: G510 (no Te tonnes or refiner identity published), G511 (installation MW by region), G514 (Vital basis).

---

### B1–B4, C, D
The data tables (B1 cohorts, B2 retirements, B3 supply, B4 participants, C sources, D gaps) are saved as separate CSV files in this folder: `WP5_cohorts.csv`, `WP5_retirements.csv`, `WP5_supply.csv`, `WP5_participants.csv`, `WP5_sources.csv`, `WP5_gaps.csv`, with the research run's fleet-level retirement table kept as `supporting_retirements_fleet.csv`. See `input_manifest.md` for the changes made when saving them.

### E. Inputs unavailable
Paywalled recycled-Te data (Argus, Fastmarkets, CRU, SMM, Roskill); First Solar per-plant throughput and USM Te assay; 5N Plus recycling volumes; Chinese CdTe recycling data; Germany/EU cumulative CdTe capacity; First Solar actual production for 2005–2014, 2016, 2017 and 2020.

**Caveats.** All forward values are model estimates (grade D) built on grade A/B anchors. The new-scrap loop estimate is the single most consequential number in WP5 and has not been verified by any company disclosure. Field data suggest CdTe modules last longer than 30 years.[1] If so, the low EOL path is more likely than the high one.

---

## Addendum (2026-12-09, after loading): report treatment of captive and merchant recycling

Recorded as scope change SC-06. This addendum adds no new research; it fixes how the findings above are presented.

**Two balance views.** CdTe demand stays gross, so the captive First Solar loop is counted once as supply. Every balance exhibit therefore shows:
- **Physical balance:** gross demand vs all supply, including the captive loop. This is the view that reconciles with history.
- **Merchant (open-market) balance:** demand net of the captive loop vs primary refined supply plus merchant secondary supply. This is the view for investment and new-entrant questions.

**Supply rows (WP5_supply.csv).** End-of-life recovery is now split into two physical subflows, so the merchant volume is data rather than a note:

| Flow | Content | Access | 2030 L/B/H (t) | 2035 L/B/H (t) |
|---|---|---|---|---|
| F5-001 | New-scrap loop | captive | 90 / 160 / 260 | 45 / 120 / 330 |
| F5-002 | EOL, captive share | captive | 7 / 22 / 52 | 23 / 58 / 126 |
| F5-004 | EOL, merchant share (0 / 5% / 10%) | merchant | 0 / 1.2 / 5.8 | 0 / 3.1 / 14 |

F5-002 + F5-004 equal the recovered EOL totals in the supply table above (7/23/58 t in 2030; 23/61/140 t in 2035). The 2024–2025 actual rows are not split (merchant ~0). The low-case merchant 0 is a scenario assumption, not evidence of zero. Merchant qualification is `unknown`, because buyers and purity are not evidenced (G516).

**Bridge in base (t, from these rows and WP2 base demand):**

| Year | Gross demand | Captive recycling | Demand net of captive | Merchant secondary |
|---|---|---|---|---|
| 2025 | 1,321 | ~178 | ~1,143 | ~0 |
| 2030 | ~1,426 | ~182 | ~1,244 | ~1 |
| 2035 | ~1,356 | ~178 | ~1,178 | ~3 |

**Caveat to carry into every exhibit:** the captive loop (~170 t/yr of new scrap in 2025, range 120–230 t) is our estimate and is not confirmed by any company disclosure (G510).

---

## Reference links for bracketed citation marks

Added when saving: the bracketed marks [n] in the memo text above point to these pages.

[1] https://www.firstsolar.com/-/media/First-Solar/Sustainability-Documents/2026_Corporate-Responsibility_Report.pdf
[2] https://www.firstsolar.com/-/media/First-Solar/Sustainability-Documents/FirstSolar_Corporate-Responsibility-Report_2025.pdf
[3] https://iea-pvps.org/wp-content/uploads/2026/04/IEA-PVPS-T12-32-2026-REPORT-Recycling-LCI-2026.pdf
[4] https://www.5nplus.com/media/uploads/documents/b5n_plus_inc_aif_fy2022.pdf
[5] https://en.wikipedia.org/wiki/5N_Plus
[6] https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf
[7] https://files01.core.ac.uk/download/pdf/154261714.pdf
[8] https://www.firstsolar.com/-/media/First-Solar/Sustainability-Documents/PVTP_6pp_First-Solar-recycling-hi.pdf
[9] https://www.energy.gov/sites/default/files/2023-10/SETO-PV-End-of-Life-Action-Plan-1.pdf
[10] https://www.ise.fraunhofer.de/content/dam/ise/de/documents/publications/studies/Photovoltaics-Report.pdf
[11] https://content.edgar-online.com/ExternalLink/EDGAR/0001274494-16-000067.html
[12] https://www.sec.gov/Archives/edgar/data/1274494/000127449421000033/fslr-20210930.htm
[13] https://s202.q4cdn.com/499595574/files/doc_presentations/2020/04/1/First-Solar-Investor-Overview-Feb-2020-vF.pdf
[14] https://s202.q4cdn.com/499595574/files/doc_financials/2022/q4/Q4-22Presentation-FINAL-v1.pdf
[15] https://s202.q4cdn.com/499595574/files/doc_financials/2021/2021-AR.pdf
[16] https://www.firstsolar.com/-/media/First-Solar/Sustainability-Documents/FirstSolar_Sustainability-Report_2020.ashx
[17] https://www.sec.gov/Archives/edgar/data/0001274494/000127449412000015/fslrdec1110k.htm
[18] https://www.sec.gov/Archives/edgar/data/1274494/000127449424000004/fslr-20231231.htm
[19] https://www.sec.gov/Archives/edgar/data/1274494/000095013409003635/p14089e10vk.htm
[20] https://www.sec.gov/Archives/edgar/data/1274494/000127449410000007/form10-k.htm
[21] https://companiesmarketcap.com/sgd/first-solar/sec-reports-10k/0001274494-26-000021/
[22] https://www.pv-magazine-india.com/2021/10/09/the-long-read-first-solar-india-presents-a-big-market-opportunity-for-us/
[23] https://www.irena.org/-/media/Files/IRENA/Agency/Publication/2016/IRENA_IEAPVPS_End-of-Life_Solar_PV_Panels_2016.pdf
[24] https://mde.maryland.gov/programs/Air/ClimateChange/MCCC/Doclib_SPSRRR/EPA_Sahle_Maryland%20Solar%20PV%20WG%20Meeting.pdf
[25] https://www.slideshare.net/slideshow/end-oflife-management-solar-photovoltaic-panels-2016-irena-67921150/67921150
[26] https://itsupportworld.co.uk/blog/photovoltaic-waste-uk-europe-failure-modes-volumes-2050-weee-recycling.html
[27] https://www.sec.gov/Archives/edgar/data/1274494/000127449424000033/fslr-20240630.htm
[28] https://s202.q4cdn.com/499595574/files/doc_financials/2025/q2/d4a956dc-7455-4bdb-b4bf-5a7e6ac30633.pdf
[29] https://www.stocktitan.net/sec-filings/FSLR/10-k-first-solar-inc-files-annual-report-9a5c2da2e4e0.html
[30] https://companiesmarketcap.com/first-solar/sec-reports-10k/0001274494-26-000021/
[31] https://stocklight.com/stocks/us/nasdaq-fslr/first-solar/annual-reports/nasdaq-fslr-2025-10K-25663226.pdf
[32] https://www.epa.gov/hw/end-life-solar-panels-regulations-and-management
[33] https://www.ceew.in/publications/is-solar-module-recycling-in-india-financially-feasible
[34] https://www.greenfueljournal.com/post/part-2-solar-panel-recycling-technologies-processes-plants-economics-circular-models-and-ind
[35] https://iopscience.iop.org/article/10.1088/2515-7655/ae2d98
[36] https://link.springer.com/article/10.1007/s10854-024-12097-3
[37] https://pubs.acs.org/acsodf/article/8/42/39222/406367/Efficient-Separation-and-Purification-Method-for
[38] https://pubs.usgs.gov/periodicals/mcs2025/mcs2025_ver.1.0.pdf
[39] https://pubs.usgs.gov/periodicals/mcs2021/mcs2021.pdf
[40] https://www.fastmarkets.com/insights/exclusive-vital-materials-confirms-buying-fanya-minor-metals-stocks/
[41] https://www.firstsolar.com/-/media/First-Solar/Sustainability-Documents/Sustainability-Peer-Reviews/QESST-Thin-Film-PV-Report-2020.pdf
[42] https://www.semiconductorforu.com/first-solar-wins-cii-national-award-for-environmental-best-practices-2026-for-closed-loop-solar-module-recycling/
[43] https://www.ceew.in/publications/solar-module-waste-and-recycling-roadmap-by-2047
[44] https://eureka.patsnap.com/report/how-to-integrate-tellurium-recycling-into-pv-manufacturing
[45] https://d-nb.info/1077703074/34
[46] https://energy-solutions.co/articles/sub/solar-panel-recycling-costs-centers-2026
[47] https://www.sec.gov/Archives/edgar/data/1274494/000127449426000212/fslr-20260930.htm
[48] https://www.sec.gov/Archives/edgar/data/1274494/000127449426000021/fslr-20251231.htm
[49] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7731920
[50] https://lawfilesext.leg.wa.gov/biennium/2025-26/Htm/Bill%20Reports/House/5175-S2.E%20HBR%20ENVI%2025.htm
[51] https://lawfilesext.leg.wa.gov/biennium/2025-26/Pdf/Bill%20Reports/House/5175-S2.E%20HBR%20APH%2025.pdf
[52] https://natlawreview.com/article/california-department-toxic-substances-control-proposes-regulation-classifying
[53] https://www.iea.org/policies/25027-e-waste-management-rules-2022
[54] https://pubs.usgs.gov/periodicals/mcs2024/mcs2024_bef-silver-fix.pdf
[55] https://dev.semiconductor-today.com/news_items/2022/may/riotinto-5nplus-180522.shtml
