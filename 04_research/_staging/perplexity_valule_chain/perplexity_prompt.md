Notes: New Prompt for Tellurium value chain map

Self-contained: it can be pasted into a new thread without the shared header.
 
# What this is for
 
I am building a supply and demand model of the tellurium market and need a map
of the whole value chain: who holds tellurium at each stage, in what form, in
what quantity, and who they pass it to. The results go into a workbook as three
linked tables (participants, links between them, and figures), so consistent
names and units matter more than narrative.
 
Earlier research already covers three things. List these participants in the
map, but do not re-research their numbers unless you find something newer:
- historical demand by end use and by country;
- tonnage for Aurubis, Umicore Hoboken, Rio Tinto Kennecott, Freeport El Paso,
  Korea Zinc, LS MnM, PASAR, PT Smelting, Hindalco, Vedanta, Adani Kutch Copper
  and Vital Materials;
- First Solar's tellurium use per GW and its recycling loop, with 5N Plus
  identified as its refiner.
 
## How tellurium moves
 
This decides where to look. Tellurium is almost never mined for itself. Most is
recovered from the anode slimes of copper electrorefining, with smaller amounts
from lead, zinc, bismuth and gold-telluride processing. The tonnage therefore
does not become visible at the mine. It becomes visible at the refinery that
treats the slimes. Many refineries do not recover tellurium at all, and it is
lost or leaves in slimes sold to someone else. Those that do recover it often
stop at an intermediate (copper telluride, tellurium dioxide, crude tellurium)
and sell that to a specialist refiner, who makes high-purity metal and
compounds such as CdTe and Bi2Te3 for device makers. Scrap flows back to the
same specialist refiners. One tonne can therefore be reported twice, once as an
intermediate and once as refined metal, and the map has to let me separate the
two.
 
## Stages to cover
 
The names given are starting points, not the boundary. I expect the finished
list to be several times longer, especially for China, Japan, Russia and
Central Asia.
 
1. Source mines and deposits. The few mines where tellurium is a primary or
   co-product (Dashuigou and Majiagou in Sichuan, Boliden's Kankberg in
   Sweden), and host-metal mines that report a tellurium grade, resource or
   by-product credit.
2. Projects. Exploration and development projects with a tellurium resource
   (for example First Tellurium's Deer Horn and Klondike), and new or expanded
   tellurium circuits at smelters and refineries. Capture status, contained Te
   and grade with the resource classification, planned capacity and start
   date.
3. Recovery at smelters and refineries. Every plant that treats anode slimes
   or equivalent residues: whether tellurium is recovered, in what form, and
   where it goes next. Start with the copper refiners of Japan (Mitsubishi
   Materials, JX Advanced Metals, Sumitomo Metal Mining, Dowa), China (Jiangxi
   Copper, Tongling, Jinchuan, Yunnan Copper, Zijin), Russia and Central Asia
   (UMMC Uralelectromed, Almalyk), Europe (Boliden Ronnskar) and the Americas
   (Glencore CCR, Codelco, Southern Copper, Asarco). Include lead, zinc and
   precious-metal refiners that recover it.
4. Specialist refiners and compound makers. Producers of 4N to 7N tellurium,
   tellurium dioxide, CdTe, CdZnTe, Bi2Te3, sputtering targets and tellurium
   chemicals (5N Plus, Vital Materials, Apollo Solar Energy, Sichuan Xinju,
   PPM Pure Metals, Shinko Chemical, Nippon Rare Metal, Coherent's Philippine
   refinery, among others).
5. Traders and stockholders. Merchants who handle tellurium, and any state or
   exchange stocks (China's state reserve, the former Fanya Metal Exchange
   inventory). Note how China's February 2025 export controls on tellurium
   changed who can ship what.
6. End users, by application. CdTe solar (First Solar, the Chinese CdTe
   makers, and smaller or defunct producers); thermoelectric modules (Ferrotec,
   Coherent/Marlow, KELK, Phononic, Kryotherm and Chinese makers); metallurgy
   (free-machining steel, tellurium copper, lead alloys); chemicals, rubber
   and catalysts; electronics (phase-change memory, HgCdTe infrared detectors,
   CdZnTe radiation detectors). For each application, name the companies that
   account for most of the consumption rather than every user.
7. Recyclers. Who recovers tellurium from manufacturing scrap, end-of-life
   solar modules, thermoelectric scrap and other residues, and who refines the
   recovered material.
 
## What to send back
 
Three CSV files and a short note.
 
File 1, participants. One row per company, site and stage; a company active at
several stages gets one row per stage.
entity_id,entity_name,local_name_or_aliases,parent_company,site,country,stage,
role,feed_or_host_metal,te_form_handled,te_recovered,status,start_or_planned_year,
source_title,publisher,publication_date,url,quote_or_locator,confidence,notes
(stage: source_mine, project, recovery_refinery, specialist_refiner,
trader_or_stockholder, end_user, recycler. te_recovered: yes, no, unknown.
status: operating, idled, closed, planned, unknown.)
 
File 2, links. One row per relationship between two participants.
link_id,from_entity,to_entity,material,link_type,start_year,end_year,volume,unit,
basis,source_title,publisher,publication_date,url,quote_or_locator,confidence,notes
(link_type: ownership, supply_contract, tolling, merchant_sale, slimes_sale,
scrap_return, country_trade. basis: stated if a source names both parties,
inferred if you deduced it, with the reasoning in notes.)
 
File 3, figures. One row per number, each with its own source, in the same
layout as the earlier files so they can be merged. Use topic for the stage and
make entity match entity_name in file 1 exactly.
finding_id,topic,entity,country,year,metric,value,value_low,value_high,unit,
value_type,source_title,publisher,publication_date,url,page_or_table,
quote_or_locator,confidence,notes
(value_type: reported or derived. confidence: A official or audited, B company
or peer-reviewed, C press or secondary, D single uncorroborated.)
Figures wanted: capacity, output, tellurium grade and resource, tellurium
content of feed, recovery rate, purchases or consumption, stocks. Give the
latest year available, and the history back to 2018 where a series exists.
 
The note: number of participants by stage, where coverage is thin, where
sources contradict each other, and what you looked for and could not find or
could not open, with the addresses that failed so I can try them by hand.
 
## Rules for the numbers
 
- Tonnes of contained Te unless stated. Where a source gives gross product
  (copper telluride, tellurium dioxide, slimes, CdTe), record it as gross and
  give the Te content only if the source does. Do not convert with an assumed
  grade.
- Keep capacity and output apart, and say which it is in the metric.
- Never estimate without a source. A derived value is fine if the inputs are
  sourced and the arithmetic is in notes.
- "No source found" and "a source says they do not recover tellurium" are
  different findings. Record the first as unknown and the second as no.
- If you searched for something and found nothing, add a row with NOT FOUND
  as the value and say where you looked.
- Open every source you cite and check the statement is on the page. Do not
  cite from a search result summary.
 
## Where the difficulty is
 
- Most refiners publish nothing on tellurium in English. Search in the local
  language as well (碲, テルル, теллур, 텔루륨) and look at Chinese
  environmental impact filings, Japanese and Korean statistics, Russian and
  Kazakh company reports, and stock-exchange filings.
- Surveys of copper tankhouses and slimes treatment in the Copper conference
  proceedings, and papers on slimes processing at named plants, often state
  whether tellurium is recovered and in what form when the company itself
  does not.
- Customs data helps with links where no contract is disclosed, but the
  six-digit code 2804.50 combines boron and tellurium. Use national lines
  that split them (I believe US 2804.50.0020, China 2804.5020 and EU
  2804 50 90; confirm against the current schedules) and record the result as
  a country_trade link, not a company link.
- Company names change. Record former names and local-language names as
  aliases so one plant does not appear twice.
 
## Priorities and when to stop
 
Stages 3 and 4 and the links between them matter most, because that is where
the tonnage is and where double counting happens. If the full scope does not
fit in one run, finish those first, then projects and recyclers, then end
users, and tell me which stages remain.
 
The map is complete when:
- every country that USGS lists as a tellurium producer has its recovering
  plants named;
- each of roughly the 50 largest copper electrorefineries by cathode capacity
  has a row saying whether it recovers tellurium (yes, no or unknown), along
  with any smaller plant that does;
- every specialist refiner has at least one upstream and one downstream link,
  or a note that none is disclosed;
- every application has its main consumers named.