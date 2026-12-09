# WP2: Demand assessment and outlook to 2035

**TL;DR**
- **Demand today.** Global Te demand was about 1,300 t in 2024 and an estimated 1,350 t in 2025. About 73% went to CdTe PV, and First Solar (FS) is almost all of that.
  - The 2024 figure is Vital's 1,308 t (S0035, grade C).
  - A bottom-up check supports it. FS made 15.5 GW of modules in 2024 and 16.1 GW in 2025 (S2010, S2001). At an implied gross intensity of about 60 t/GW, CdTe alone needs about 950–1,000 t.
  - This is well above USGS world refined output (981 t in 2024), which supports the WP1 finding (G034) that there is supply or stock draw outside the USGS figures.
- **Intensity.** The only current published value is **49 t Te per GW** for Te content in the module (Sartor et al., Joule, Jan 2026; 3 µm absorber, 19% module; S2014). Gross first-use, including deposition losses, is probably **50–70 t/GW in 2025** (base 60). The USGS figure of 91 t/GW dates from 2010 and is obsolete.
- **Outlook (base).** Demand rises to about **1,600 t in 2030** and then eases to about **1,500 t in 2035**. CdTe module output plateaus at about 24 GW while intensity falls about 3.5% a year. The other two scenarios:
  - **Low:** about 830 t in 2035. In this case Malaysia closes, the US 45X credit expires and thrifting is faster.
  - **High:** about 3,100 t in 2035, with 46 GW of CdTe output and slower thrifting.
- **What matters.** Two assumptions decide the 2035 number, CdTe GW and the intensity path; together they span about 1,800 t. Next are the starting intensity (±170 t) and thermoelectric growth (±100 t). Every other use is within ±40 t.
- **Evidence quality.** All non-PV tonnages are derived or assumed (grade D). No public source gives Te tonnage for thermoelectrics, metallurgy, detectors or phase-change memory (PCM).

## Research cut-off date

Searches ran on **2026-12-08**, and all new sources were accessed that day. Advanced Research could not be used in this session (usage limit), so WP2 used standard web search only. Most new sources (S2001–S2039) were seen as search snippets. Fully fetched sources are marked in `WP2_sources.csv` notes: S2014, S2015, S2016, S2025, S0050 and S0001. Existing IDs from S0001–S0102 are reused where they apply.

Labelling follows the WP rule. A figure a source publishes is `reported` (with "source estimate" where relevant). `derived` means our arithmetic on reported numbers, `estimate` means our judgement or forecast, and `assumption` means a forecast input we chose.

## Demand today by application and region

**Global total.**

| Year | Total (t Te) | Basis | Grade |
|---|---|---|---|
| 2024 | 1,308 | Vital via Argus (S0035) | reported, C |
| 2025 | ~1,350 | WP2 bottom-up (CdTe 984 t + non-PV 364 t) | estimate, D |

**By application.** Shares for 2025 are from USGS (S0001); tonnages are derived or assumed.

| Application | Share | t Te 2025 | Basis |
|---|---|---|---|
| CdTe PV | 70% (USGS) / 73% (Vital) | ~985 | 16.4 GW × 60 t/GW |
| Thermoelectric | 15% | ~180 | share × total |
| Metallurgical | 10% | ~120 | share × total |
| Other (USGS 5%) | 5% | ~60 | our split below |

We split the USGS "other" 5% as follows (all assumptions, G205):

| Use | t Te 2025 |
|---|---|
| Rubber/chemical | ~20 |
| Semiconductor/IR (CZT, HgCdTe, ZnTe) | ~25 |
| Phase-change memory (PCM) / ovonic threshold switch (OTS) | ~5 |
| Other | ~11 |

**Older splits are stale.** The old 40/30/15/5/10 split still appears in SCRREEN2 as "2019" data (S0050). It rests on the same Selenium-Tellurium Development Association (STDA) estimate for 2010 and should not be used for current years.

**By region.** Region here means where CdTe is deposited or where the device is made. Estimated 2025 demand, t Te:

| Region | t Te 2025 | Driver |
|---|---|---|
| North America | ~640 | FS US output 10.0 GW |
| Other Asia | ~225 | Malaysia + Vietnam |
| China | ~210 | Mostly thermoelectric and metallurgy; CdTe PV under 0.5 GW |
| India | ~175 | FS Chennai |
| Japan | ~45 | |
| Europe | ~40 | |
| Russia & CIS | ~15 | |

The CdTe compound used at FS's Asian plants is made in China: about 646 t of Te left China as CdTe in 2024 (WP1). It is counted where it is deposited, not in China. This is what drives the CNIA/Antaike difference (G016; see Open questions). Regional shares for non-PV uses are assumptions only (G209).

## CdTe PV (capacity, intensity, competition, scenarios)

**Capacity and output (operating vs announced kept separate; full table in `WP2_cdte_capacity.csv`).**

*Operating capacity and output*
- **First Solar.**
  - **Output:** 16.1 GW in 2025, a record. US 10.0 GW, India 2.8 GW, Malaysia + Vietnam 3.3 GW (S2001, S2002).
  - **Output in earlier years:** 15.5 GW in 2024 (Series 6 about 10 GW, Series 7 5.9 GW; S2010) and 12.1 GW in 2023 (S0096).
  - **Nameplate at end-2025:** about 23.5 GW in total (S2008), of which about 13 GW in the US (S2001) and 10.2 GW outside the US, including 3.2 GW in India (S2001).
  - **US plants:** two Ohio Series 6 plants (3.6 GW), the third Ohio plant (3.5 GW), Alabama (3.5 GW, 2024) and Louisiana (3.5 GW, commercial operation from August 2025).
- **Other CdTe makers.** These are small. CPIA put global CdTe output at 2.7 GW (2018), 9.12 GW (2022) and "over 11 GW" (2023) (S2018).
  - The 2023 CPIA figure conflicts with FS's 12.1 GW. We prefer the FS figure (company filing).
  - The Joule roadmap gives about 20 GW of global capacity and about 15.1 GW of production in 2024 (S2014). The production figure is close to FS's 15.5 GW, so non-FS output is marginal.
  - China (CNBM Chengdu and Handan, Advanced Solar Power Hangzhou) makes building-integrated PV (BIPV) "power glass". Capacity is not published. The Handan line makes about 1 million m²/yr, which is about 0.15–0.2 GW (our derivation; S2019). We assume about 0.3 GW in total for China (G203).

*Announced capacity (not production)*
- **US by 2027:** more than 17 GW, including the South Carolina 3.7 GW finishing plant (S2001, S2013, S2008). That plant finishes Series 6 modules whose CdTe is deposited in Vietnam or Malaysia, so it adds **no** Te demand in the US.
- **The earlier "25 GW by 2026" target** (S2011, S2010) was not met.
- **2026 guidance:** US output up to 13.3 GW and India 2.6–2.8 GW (S2002); India 2.2–2.6 GW in 2027 (S2006).
- **Sales cut.** FS cut 2026 sales to 16–17 GW in October 2026 (S2005).
- **Malaysia.** A "binary" decision on the 1.8 GW Malaysia plant is due in H1 2027: run it at or near full capacity, or close it (S2004).

**Intensity (`WP2_intensity.csv`).**

| Year | t/GW | Basis | Source |
|---|---|---|---|
| 2008 | 100 | gross feedstock | Fthenakis via S2016 (C) |
| 2010 | 91 | consumption | Zweibel via USGS S0076 (B, dated) |
| ~2010 | 60 | content (11.7%, 2 µm) | S2016 |
| 2010 | 82–187 | feedstock scenarios (utilisation 55–75%) | S2016 |
| 2021 | 37.7 | content, Series 6 | S2017 (C, abstract) |
| 2024 | 49 | content (19%, 3 µm) | S2014 (B) |
| 2024 | ~60 | gross, implied | 1,308 × 73% ÷ 15.8 GW (derived, D) |

**What drives the decline.**
- **Efficiency.** The module record is 19.9%, and the consortium targets cells above 24–26% (S2015).
- **Thinner absorbers.** First Solar reports over 20% at 2 µm, and 1.2 µm is the optical minimum (S2014).
- **Material utilisation and in-house recycling** of overspray and scrap. FS reports 95%+ material recovery in 2025 and that up to 90% of semiconductor material is reused (S2035, S2036). FS does not publish utilisation or scrap-loop shares (G201).
- **Not a driver:** Se alloying (CdSeTe) does not cut Te materially.

**Defensible range (gross first-use, before crediting in-house scrap):**
- 2025: 50–70 t/GW (base 60).
- 2030: 44–56 (base 50).
- 2035: 32–52 (base 42).

Net-of-scrap values may be 10–25% lower (G201). The Joule "aggressive" case (1.2 µm, 23%) implies about 16 t/GW content. We treat it as a research target, not a forecast.

**Competition and policy.**
- **Market share.** Crystalline silicon (c-Si) made 98% of 2024 output (S2034), and global module production was 726 GW (S2033) and 694 GW in 2025 (S2032). CdTe was about 3% of world PV but about 34% of US utility-scale PV in 2022 (S2015).
- **Why CdTe holds its US position:**
  - US manufacturing credits (45X), which the One Big Beautiful Bill Act (OBBBA) kept for solar on the Inflation Reduction Act (IRA) phase-out schedule (S2022).
  - New foreign entity of concern (FEOC) rules from 2026 that penalise Chinese c-Si supply chains (S2021).
  - Tariffs, including the August 2026 Section 232 action (S2004).
- **Threats:**
  - The 45X phase-down from 2030 and the end of the 45Y/48E solar project credits.
  - Weak Series 6 demand outside the US (S2037).
  - c-Si price collapse and TOPCon/back-contact efficiency gains.
  - Perovskite tandems. FS itself has licensed Oxford PV and CubicPV IP (S2004).
  - Te supply risk from China's licensing.

**Scenarios (`WP2_assumptions.csv`).**

| Scenario | 2030 GW | 2035 GW | t/GW 2030 / 2035 | CdTe Te 2030 / 2035 (t) |
|---|---|---|---|---|
| Low | 16.6 | 13.8 | 44 / 32 | 730 / 450 |
| Base | 23.5 | 24.0 | 50 / 42 | 1,180 / 1,010 |
| High | 32.0 | 46.0 | 56 / 52 | 1,780 / 2,370 |

**What each scenario assumes.**
- **Low:** Malaysia closes, Vietnam only feeds South Carolina, US output drifts to about 10 GW after 45X ends, and thrifting is fast.
- **Base:** FS US output about 16 GW, India about 3–4 GW and China BIPV about 2 GW.
- **High:** a new US fab, India and Chinese scale-up and new entrants. This is still well below the 100 GW "roadmap" in S2014.

## Thermoelectrics

- **Current demand: about 180 t in 2025** (15% × total; derived, D). No tonnage source was found (G204).
- **Applications:**
  - Electronics and laser cooling, which is the growth driver. TECs stabilise lasers in 800G–3.2T optical transceivers for AI data centres (S2026). Module power rises from 10–12 W (400G) to 20–40 W (1.6T) (S2031).
  - Automotive seat and battery climate control, medical/PCR and car fridges.
  - Waste-heat generators. Defence and space use PbTe/TAGS.
- **Market value.** TEC market value is put at US$1.2–1.35bn in 2025, growing 12–14% a year (S2028, S2029; grade D). Phononic reports more than 25 million optical TECs deployed (S2027).
- **Value growth overstates Te growth.** Micro-TECs carry little Te per unit, and price and mix effects inflate value growth.
- **Supply chain.** Production of 7N Te for high-end TECs is concentrated in China, and Japan holds much of the high-end TEC capacity (S2030, D, uncorroborated).
- **Barriers and competition.** Low coefficient of performance (COP) against vapour compression. Substitutes include Mg3(Sb,Bi)2 and SnSe in research, and SiGe at high temperature. SCRREEN2 lists SiGe, Bi selenide and polymers as partial substitutes (S0050).
- **Growth assumptions:** low 1%, base 4%, high 8% a year, giving 200, 270 and 390 t in 2035.

## Other applications

| Use | Status | 2025 t (basis) | Growth base (low–high) | Intensity | Substitution risk |
|---|---|---|---|---|---|
| Metallurgical: free-machining steel, Te-copper, lead alloys, cast iron | established | ~120 (USGS 10%, derived) | 1.5% (0–3%) | additions typically <0.1% (not sourced) | medium: Bi, Se, S, Pb, Ca (S0050) |
| Rubber vulcanising, chemicals/catalysts | established | ~20 (assumption) | 0% (−2 to +1%) | n/a | high: S, Se (S0050) |
| Semiconductors/IR: CZT detectors (SPECT, photon-counting CT), HgCdTe IR, ZnTe | established, growing | ~25 (assumption) | 6% (3–12%) | grams per detector (not sourced) | low (performance-critical). Kromek is one of about four CZT makers; Siemens Healthineers licensed its technology in 2025 (S2023, S2024) |
| Phase-change memory, OTS selectors (Ge-Sb-Te chalcogenides) | emerging (after Optane exit) | ~5 (assumption) | 3% (0–10%) | thin-film targets, small | medium |
| Glass/ceramic pigments, blasting caps, other | established | ~11 (assumption) | 1% (0–3%) | n/a | medium |
| Emerging: batteries, 2D materials, quantum | speculative | 0 | 0 / 5 / 30 t by 2035 | n/a | n/a |

## Demand forecast 2025–2035

Annual totals are in `WP2_totals.csv` (the sum of `WP2_demand.csv`). Values are t Te:

| | 2025 | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Low | 1,348 (actual est.) | 1,319 | 1,243 | 1,195 | 1,149 | 1,106 | 1,042 | 983 | 928 | 879 | 834 |
| Base | 1,348 | 1,394 | 1,482 | 1,526 | 1,567 | 1,605 | 1,582 | 1,561 | 1,541 | 1,523 | 1,507 |
| High | 1,348 | 1,471 | 1,703 | 1,901 | 2,097 | 2,289 | 2,451 | 2,611 | 2,770 | 2,928 | 3,086 |

**CdTe share.** CdTe's share stays at 67–78% in the base and high cases. In the low case it falls to 53% by 2035.

**Regions, base 2035.** North America about 690 t, China about 345 t, India about 175 t, Other Asia about 120 t, Japan about 63 t, Europe about 50 t.

**Incremental demand.** Almost all of it comes from CdTe in the US and India, with thermoelectrics in China and Japan as the second driver.

**Product form and purity.** CdTe and Bi2Te3 need 5N–7N HPT; metallurgy uses 3N–4N. These are listed in `product_form` and `purity`.

## Key assumptions and sensitivities

The assumption table is `WP2_assumptions.csv`. The tornado below (`WP2_sensitivity.csv`) flexes one assumption at a time from a 2035 base of 1,507 t:

| Rank | Assumption | 2035 total, low–high (t) | Swing (t) |
|---|---|---|---|
| 1 | CdTe GW in 2035 (13.8 / 24 / 46) | 1,078–2,431 | 1,353 |
| 2 | Intensity decline (−6% / −3.5% / −1.5% a year) | 1,274–1,736 | 462 |
| 3 | 2025 starting intensity (50 / 60 / 70 t/GW) | 1,339–1,675 | 336 |
| 4 | Thermoelectric growth (1 / 4 / 8%) | 1,439–1,630 | 192 |
| 5 | Semiconductor/IR growth | 1,496–1,540 | 44 |
| 6 | Metallurgy growth | 1,487–1,529 | 42 |
| 7 | Emerging uses | 1,502–1,532 | 30 |
| 8 | PCM growth | 1,505–1,513 | 8 |

The outlook therefore depends mainly on one company's capacity decisions and on how much Te each GW consumes. Neither is disclosed in tonnes.

The demand figures here are gross first-use. Te recycled from CdTe manufacturing scrap supplies part of this gross figure. WP5 and WP8 must net it against secondary supply, not subtract it here.

## Open questions and gaps

**Gaps from WP0 and WP1** (status updated in `WP2_gaps.csv`):
- **G008: partly closed.** Te content is now sourced at 49 t/GW (2024), and gross use is implied at about 60. Still missing: FS gross use, utilisation, scrap loop and contract volumes.
- **G009: partly closed.** Non-PV tonnages are derived from the USGS 2025 shares. No direct source exists.
- **G016: partly closed (demand side).** WP2 supports WP1's scope labels. CNIA's figure excludes the CdTe exported to FS's Asian plants, because China's own CdTe PV is under 0.5 GW.
- **G030: partly closed.** CdTe demand is now regionalised from plant data. Non-PV regional splits remain assumptions.
- **G034: partly closed.** Bottom-up CdTe demand (about 950–1,000 t) supports Vital's 1,308 t. The gap to USGS output is plausibly US Cu2Te, unreported refiners, recycled new scrap and stock draw. This should be quantified in WP8.

**New gaps:**
1. FS gross Te consumption and its in-house scrap recycling (G201, high).
2. FS output by plant for 2023–24 (G202).
3. Chinese CdTe capacity and output, and the CPIA vs FS conflict for 2023 (G203).
4. No Te tonnage for thermoelectrics (G204, high).
5. No tonnage for detectors, PCM or OTS (G205).
6. No tonnage for metallurgy or rubber (G206).
7. Effect of policy on FS output after 2030 (G207).
8. The Argus/Vital article could not be re-fetched, so the scope of Vital's figure is unverified (G208).
9. Non-PV regional split (G209).
10. IEA and Fraunhofer 2026 projections not read (G210).
11. The FS Malaysia decision in 2027, worth about 100 t a year (G211).

**Not attempted in this run:** paid market reports (TEC unit volumes), the JOGMEC Japan material flow for tellurium (not found free) and the CPIA roadmap tables.

**Snippet risk.** Most First Solar and market figures here come from search snippets. The WP2 review pass should verify at least 10 of them against the original filings.
