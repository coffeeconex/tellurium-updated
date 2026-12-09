# Definitions – tellurium market framework

Use these terms exactly. Every data row names which of these stages it describes (`stage` column in `data_schemas.md`).

## Value-chain stages (from ground to market)

| Code | Stage | Meaning |
|---|---|---|
| RES | Resources and reserves | Te in deposits as reported under a code (JORC, NI 43-101, S-K 1300, PERC, Chinese standards) or by a geological survey. State the code and category (measured/indicated/inferred; proved/probable). Most copper deposits do not report Te at all. |
| ORE | Te in mined ore | Te contained in ore actually mined in a year. |
| CON | Te in concentrates | Te contained in concentrates shipped to smelters. Usually unreported; mostly estimated from assays and grades. |
| SLM | Te in smelter products / anode slimes | Te reaching copper refinery anode slimes (and other smelter streams such as dusts and slags). |
| TRC | Technically recoverable Te | The share of SLM (or other stream) that existing, proven processes could recover, regardless of cost. |
| ERC | Economically recoverable Te | The share of TRC that can be recovered at a profit at a stated price and cost. Always quote the price assumed. |
| INT | Tellurium-bearing intermediates | Products such as copper telluride (Cu2Te), crude TeO2, tellurium-bearing residues and leach products sold or transferred for further refining. |
| REF | Refined tellurium metal | Commercial-grade metal, typically 99.9–99.99% (3N–4N). |
| HPT | High-purity Te and compounds | 5N–7N metal and compounds (CdTe, Bi2Te3, ZnTe, etc.) for PV, thermoelectrics and semiconductors. |
| SEC | Recycled / secondary Te | Te recovered from scrap: CdTe manufacturing scrap (new scrap) and end-of-life products (old scrap). |

## Supply and market terms

- **Primary production** – Te from mined material, whether as main product, co-product or by-product (includes refinery anode-slime recovery).
- **Secondary production** – Te from recycled material (SEC).
- **Total commercial supply** – countable saleable contained Te at the boundary specified in the model contract. Report intermediate throughput separately.
- **Refined production** – annual saleable refined output on a contained Te basis, excluding repeated upgrades of the same material.
- **Consumption** – Te used by manufacturers in a year (Te content), by application and region.
- **Apparent consumption** – production + imports − exports ± stock change. Use only where stock change is known or explicitly assumed.
- **Inventories** – producer, consumer, trader and state stocks. Rarely public; record what is known and label everything else as an assumption.
- **Captive supply** – material moving within one group or under a long-term producer–consumer agreement, not offered on the open market.
- **Merchant market** – material sold on spot or short-term terms to third parties.

## Recovery roles

- **Primary product** – the deposit or plant is developed mainly for Te.
- **Co-product** – Te contributes enough revenue to influence the decision to mine or process.
- **By-product** – Te is recovered only because the main metal (usually Cu) is processed anyway; its supply does not respond much to Te price.

## Copper-processing terms

- **Pyrometallurgical route** – concentrate smelting → converting → anode casting → electrorefining. Te reports mainly to anode slimes. This is the main source of Te.
- **SX-EW** – leach – solvent extraction – electrowinning. No anode slimes; essentially no Te recovery. Copper from SX-EW must be excluded when estimating Te potential.
- **Anode slimes** – insoluble residue from copper electrorefining, containing Au, Ag, Se, Te, PGMs and others. Slimes are often processed off-site or exported.

## Scenarios

- **Low / Base / High** – the three cases required by the brief. A scenario describes a coherent world (demand, copper output, recovery, policy); it is not the low or high end of every variable at once.

Use the [model contract](model_contract.md) for commercially qualified supply, allocation and internal scrap.
