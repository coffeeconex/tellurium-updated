# Evidence standard

Every material number in any memo, CSV or workbook must meet this standard. Applies to every work package.

## 1. Each number carries

- **Source ID** from `03_sources/source_register.csv` (or full citation if new – then add it to the register).
- **Publication date** and **access date**.
- **Page, table or section** where the number appears.
- **Units** and **Te basis**: contained Te, or gross product weight (state the product).
- **Value type** (one of):
  - `reported` – stated directly by the source. This includes figures the source itself marks as estimated or modelled (e.g. USGS "e" values, BGS "*" values, a published model result): label them `reported` and put "source estimate" in the notes.
  - `derived` – calculated from reported numbers (show the formula, e.g. TeO2 × 0.7995).
  - `estimate` – our own judgement combining several inputs (method written in the notes or memo). Never use it for a figure a source has published.
  - `assumption` – a value set to make a forecast or model work, not evidence of fact.
  - `illustrative` – used only to show how a calculation works; never feeds a conclusion.
- **Confidence grade** (below).

## 2. Confidence grades

| Grade | Typical sources | Meaning |
|---|---|---|
| A | Government statistics (USGS, national geological surveys, customs data), audited company reports and regulatory filings (10-K, annual reports), code-compliant technical reports (NI 43-101, JORC, S-K 1300) | Reliable for the item it measures. |
| B | Company investor presentations, sustainability reports, IEA/ICSG public publications, peer-reviewed papers, permitting documents | Good, but may be partial, promotional or dated. |
| C | Trade press, conference slides, industry association statements, reputable secondary compilations, free price snippets | Use with corroboration where possible. |
| D | Our estimates based on indirect evidence, single uncorroborated reports, older (>5 years) data used as current | Indicative only; must show the method. |

A derived or estimated value takes the **lowest** grade of its inputs unless there is good reason to upgrade (say why).

## 3. Rules

1. **Capacity ≠ production.** Keep announced capacity, nameplate capacity, technically feasible output and actual production in separate fields or rows.
2. **Presence ≠ recovery.** Te in a refinery's feed is not evidence that it recovers Te. Recovery requires a documented circuit, product sales or a credible disclosure.
3. **Resources ≠ supply.** Exploration results and resources are not production. Note the reporting code and category.
4. **Conflicting sources:** list each value with its source, pick a preferred value, and state why (recency, primary vs secondary, method).
5. **No false precision.** Round to a precision the evidence supports (often 2 significant figures). Use ranges where appropriate.
6. **Gaps are outputs.** Anything that could not be found goes into the WP's "Open questions and gaps" list and the workbook `Gap_Log`.
7. **No memory-only figures.** A number recalled without a source found in this research is not usable. Find it or log the gap.
8. **Dates.** Every memo states its research cut-off date. Data older than 3 years used as "current" is flagged.
9. **Paywalls.** If a source is cited only through a paywalled report, cite the free secondary report and grade it C or lower.

## 4. Review

Before a WP is marked done: a separate review pass (a new chat or a reviewer who did not write it) checks a sample of at least 10 numbers, or all numbers if fewer, against their sources, and records the result in `08_reviews/`.


## Missing evidence and validation

Leave numeric cells empty for unavailable, withheld, incompatible or unverified values. Give the reason, source attempts and gap ID in the row/memo. A reported zero requires evidence just like any other number. A supportable estimate must have an identified input basis and reproducible method. When only a range is supportable, keep the range as observations or scenario bounds and leave the point estimate blank. Distinguish source quality from evidence for the specific claim. Store claim locators and dates in structured fields where available, or in notes linked to source IDs. Validate the most consequential claims even when they fall outside the numerical review sample.
