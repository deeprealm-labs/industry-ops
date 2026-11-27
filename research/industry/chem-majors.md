# The Global Chemical Majors — Who They Are, How They Actually Make Money

**Dossier for DeepRealm Labs · compiled 2026-09-11 · analyst: Claude (research subagent)**

**Scope:** the incumbent global chemical/materials producers. Sister dossiers cover pharma, CDMO/CRO,
lab automation, and feedstock/logistics.

---

## 0. Reading notes, currency and confidence

- Almost all financials below are **FY2025** (calendar year unless noted). Japanese companies report
  fiscal years ending 31 March; Air Products' FY2025 ended 30 September 2025.
- **FX is indicative, not authoritative.** Rates used: €1 ≈ $1.16, CHF 1 ≈ $1.25, SAR 3.75/$ (hard peg),
  RMB 6.92/$ (implied by Sinopec's own USD conversion in its results release), ¥150/$, NT$31.4/$,
  ₹88/$. **Any pipeline that ingests this data must fetch dated FX itself; do not hard-code these.**
- **Market caps** come from a single aggregator snapshot (companiesmarketcap.com) retrieved
  2026-09-11. The page carries no as-of stamp — treat as **[UNVERIFIED as-of date, ±1 trading week]**.
  Use it for *rank ordering*, not for valuation work. For hard numbers, pull shares outstanding from
  SEC `companyfacts` (`dei:EntityCommonStockSharesOutstanding`) × a dated close.
- Anything I could not verify against a primary or first-tier source is explicitly marked
  **[UNVERIFIED]**. I have not invented a single number.

---

## 1. The league table (FY2025 unless stated)

| # | Company | Ticker / status | Mkt cap (agg. snapshot, 2026-09-11) | Revenue FY2025 | EBITDA (definition varies) | EBITDA margin | R&D | R&D % rev | Employees |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Linde plc** | Nasdaq LIN | $212.6bn | $33,986m | adj. operating profit $10,100m | 29.8% (adj. op.) | not disclosed in 10-K excerpt **[UNVERIFIED]** | — | **65,177** (31 Dec 25) |
| 2 | **Air Liquide** | Euronext AI | $123.7bn | €26.94bn (~$31.3bn) | operating margin 20.7% | 20.7% (op.) | **[UNVERIFIED]** — €100m of *innovation* spend on energy transition cited for 2023 | — | 63,030 |
| 3 | **Shin-Etsu Chemical** | TSE 4063 | $67.8bn | ¥2,573.9bn (~$17.2bn), +0.5% | operating income ¥635.2bn, −14.4% | 24.7% (op.) | **[UNVERIFIED]** | — | **[UNVERIFIED]** |
| 4 | **Air Products** | NYSE APD | $65.4bn | $12.0bn (FYE 30 Sep 25), −1% | adj. EBITDA $5,076m | **42.2%** | **[UNVERIFIED]** | — | ~23,000 **[UNVERIFIED]** |
| 5 | **Nan Ya Plastics** (Formosa grp) | TWSE 1303 | $61.2bn | **[UNVERIFIED]** | — | — | — | — | — |
| 6 | **BASF SE** | XETRA BAS | $53.4bn | **€59.7bn** (~$69.3bn) | EBITDA b.s.i. €6.6bn | **11.0%** | **€1,995m** (~$2.31bn; ≈₹20,300 cr) | **3.34%** | **~112,000** |
| 7 | **SABIC** | Tadawul 2010 | $39.8bn | SAR 116.53bn ($31.1bn), −1% | EBIT SAR 4.37bn ($1.17bn), −54% | 3.7% (EBIT) | **[UNVERIFIED]** | — | >28,000 |
| 8 | **Wanhua Chemical** | SSE 600309 | $36.0bn | RMB 203.2bn (~$29.4bn), **+11.6%** | **[UNVERIFIED]** | — | rising, amount **[UNVERIFIED]** | — | **[UNVERIFIED]** |
| 9 | **PPG Industries** | NYSE PPG | $23.2bn | $15.9bn | segment EBITDA $3,057m (sum) | ~19% (segment) | **$423m** | **2.66%** | **[UNVERIFIED]** |
| 10 | **Dow Inc.** | NYSE DOW | $21.5bn | **$40.0bn** | Operating EBITDA $3,256m | **8.1%** | **$752m** (2024 $810m; 2023 $829m) | **1.88%** | ~34,600 |
| 11 | **LyondellBasell** | NYSE LYB | $20.8bn | **$30,153m** (2024 $33,394m) | EBITDA $1,126m; ex-items $2,543m | 3.7% / 8.4% ex-items | not in release **[UNVERIFIED]** | — | ~19,000 **[UNVERIFIED]** |
| 12 | **DuPont** | NYSE DD | $17.2bn | $6.8bn (post-Qnity spin) | Operating EBITDA $1,630m | **24.0%** | $531m (FY2024, pre-spin basis) | ~7.8% (2024 basis) | ~15,000 (of which ~1,700 Aramids) |
| 13 | **Covestro** | XETRA 1COV | $14.5bn | €12.9bn (~$15.0bn), −8.7% | EBITDA €740m | **5.7%** | **€342m**, −12.8% | **2.65%** | ~17,500 **[UNVERIFIED]** |
| 14 | **Sherwin-Williams** | NYSE SHW | not in agg. list **[UNVERIFIED]** | **$23.57bn**, +2.1% | adj. EBITDA $4,610m | 19.6% | not separately disclosed | — | **[UNVERIFIED]** |
| 15 | **Evonik** | XETRA EVK | not in top-30 agg. list | €14.1bn (~$16.4bn), −7% | adj. EBITDA €1,870m | **13.3%** | H1-25 €211m → FY ~€430m *(est., flag)* | ~3.0% *(est.)* | ~31,000 |

**Also in scope (FY2025):**

| Company | Revenue | Earnings metric | Notes |
|---|---|---|---|
| **Sinopec** (600028 / 0386.HK) | **RMB 2.78tn (~$402bn)** | net profit attrib. RMB 31.81bn ($4.6bn), **−36.8%** | Refining segment op. profit ~RMB 9.1bn (2024: 6.3bn). **Chemicals segment ran an operating LOSS**: sources give RMB −14.58bn and RMB −19.9bn — **conflicting, verify against the 20-F/A-share annual report**. 250 Mt crude processed; 149 Mt refined products; 87.12 Mt chemical sales volume (+3.6%); 44.22 Mt light chemical feedstock (+8.4%). Payout ratio 81%. |
| **Formosa Plastics Group** (4 listed units: FPC 1301, Nan Ya 1303, FCFC 1326, FPCC 6505) | combined Oct-25 monthly sales NT$100.85bn ($3.26bn) | **combined FY2025 net loss** | FPC net loss NT$10.05bn (widened NT$8.82bn YoY, ≈ −$320m). FCFC net loss NT$5.488bn (−NT$0.94/sh) — **first annual loss in its history**. |
| **Ineos** (private, UK) | ~$55bn **[UNVERIFIED period]** | Ineos Group Holdings SA loss £124.4m | >25,000 employees, 29 countries. No consolidated public filing for the whole group; bond-issuing subsidiaries (Ineos Group Holdings, Ineos Quattro, Ineos Enterprises) file separately — **that's the harvestable surface**. |
| **Arkema** | €9.06bn *(computed from €1,251m EBITDA ÷ 13.8%)* | EBITDA €1,251m, margin **13.8%**; recurring cash flow €464m vs €300m guidance | Explicitly *increased* R&D spend in 2025 while cutting other fixed costs. |
| **Syensqo** (Solvay specialty spin-off) | ~€7.1bn *(computed from €1.21bn ÷ 17%)* | pro-forma underlying EBITDA €1.21bn, margin **17%** (−230bps organic) | >13,000 associates, 30 countries. FCF €356m. |
| **Solvay** (post-split "essential chemicals") | €4.3bn (~$5.0bn), −6.5% organic | underlying EBITDA €881m, **20.7% margin** | ~9,000 employees. Soda ash, bicarbonate, peroxides, silica, Coatis solvents, rare earths, fluorine. Net debt €1.6bn / 1.8× leverage. |
| **Clariant** | CHF 3.915bn (~$4.9bn), flat LC | EBITDA b.e.i. CHF 697m, **17.8%** (+180bps, 3rd straight year of improvement) | Net income CHF 189m after a CHF 230m non-cash Venezuela FX charge. **R&D held at ~3% of sales (~CHF 117m)**. |
| **Eastman Chemical** | $8.752bn, −7% | adj. EBIT $930m (2024 $1,298m); net earnings $474m; adj. dil. EPS $5.42 | Segments: Additives & Functional Products, Advanced Materials, Chemical Intermediates, Fibers. |
| **Celanese** | $9.5bn, −7% (−4% price, −4% volume) | operating EBITDA $1.9bn (**20%**); adj. EBIT $1.2bn (12%); **GAAP operating loss $(786)m**; GAAP dil. LPS $(10.44) | Acetyl Chain + Engineered Materials. Textbook case of a specialty-labelled business getting hit by commodity acetyls. |
| **Huntsman** | $5,683m | adj. EBITDA $275m (**4.8%**); net loss $(284)m | Polyurethanes / Performance Products / Advanced Materials. MDI-levered — the downcycle's worst-hit large US name. |
| **Chemours** | $5.8bn (flat) | adj. EBITDA $742m (**12.8%**, 2024 $768m); net loss $(386)m | TSS (Opteon refrigerants) hit record annual sales with double-digit growth; TiO2 and APM weak. |
| **AkzoNobel** | €10.158bn (~$11.8bn) | adj. EBITDA €1,444m (**14.2%**) | 33,500 employees. 2025 annual report discusses a pending merger (widely reported as Axalta) — **[UNVERIFIED, confirm]**. |
| **Lanxess** | **[UNVERIFIED]** — 2025 annual report located but figures not extracted | — | See Sources. |
| **Mitsubishi Chemical Group** | ¥4,407.4bn for FYE Mar-2024 (core op. income ¥298.4bn) | FYE Mar-2026 **[UNVERIFIED]** | |
| **Sumitomo Chemical** | H1 FY2025 ¥1,095.4bn (−11.8%); core op. income ¥108.7bn (vs ¥29.5bn) | full year **[UNVERIFIED]** | Big swing from petrochemical restructuring + Essential Chemicals turnaround. |
| **Toray, Braskem** | **[UNVERIFIED]** | — | Gaps to close. |
| **Brenntag** (distributor, not producer — but the channel) | €15.2bn, −3.7% | operating gross profit €3.8bn; **gross margin 25.3%** | Essentials OGP €2.73bn @26.4% conversion margin; Specialties €1.10bn @22.9%. FCF €941m. |

---

## 2. What they physically sell, and into what

- **Crackers / olefins & polyolefins** (Dow P&SP $19.97bn; LYB O&P; Sinopec; Formosa; Ineos; SABIC):
  ethylene, propylene, butadiene → PE (film, pipe, bottles), PP (auto parts, fibres, caps), EO/EG
  (PET, antifreeze), PVC. This is ~half of the industry by tonnage and the source of its cyclicality.
- **Aromatics chain**: benzene → styrene/ABS/polycarbonate + cumene → phenol/acetone → bisphenol-A →
  **epoxy and polycarbonate** (Covestro, Ineos, Mitsui). Paraxylene → PTA → PET.
- **Isocyanates/polyurethanes** (Wanhua 3.8 Mt/yr MDI — world's largest, going to 4.5 Mt/yr with a
  700 kt Fujian train in Q2 2026 and 5.94 Mt total isocyanate capacity; Covestro; BASF; Huntsman;
  Dow): MDI/TDI + polyether polyols → rigid insulation foam, mattresses, car seats, shoe soles,
  adhesives, coatings.
- **Industrial gases** (Linde, Air Liquide, Air Products, Nippon Sanso): O₂, N₂, Ar, H₂, CO₂, He,
  electronic specialty gases. Consumed by steel (BOF oxygen), refining (hydrotreating H₂), glass,
  food freezing, welding, hospitals, semiconductor fabs.
- **Coatings** (Sherwin-Williams $23.6bn, PPG $15.9bn, AkzoNobel €10.2bn, Axalta, Nippon Paint):
  architectural paint sold through *owned store networks* (SHW: 4,853 PSG stores + 307 CBG + 317 PCG
  branches), plus OEM automotive, aerospace, packaging (can coatings), protective & marine, coil.
- **Fluoroproducts / TiO₂** (Chemours): Opteon HFO refrigerants (auto A/C, stationary cooling),
  Ti-Pure TiO₂ pigment (paint opacity, plastics, paper), PTFE/PFA (chemical process, semis, wire).
- **Silicones, PVC, semiconductor silicon** (Shin-Etsu — the profit outlier at **24.7% operating
  margin**, driven by Electronics Materials sales +9% / OI +6% while Lifestyle & Environment
  Materials OI fell 43%). Shin-Etsu is simultaneously the world's largest PVC producer (Shintech,
  Louisiana/Texas) and the largest 300 mm silicon wafer supplier.
- **Specialties/formulations** (Evonik, Clariant, Arkema, Syensqo, Solvay, Croda, IFF, Lubrizol):
  catalysts, adsorbents, amino acids (methionine), oil-field chemicals, surfactants, crop
  adjuvants, adhesives (Bostik = Arkema's largest segment), specialty polymers (PEEK, PVDF,
  polyamides), flame retardants, silica, peroxides.

---

## 3. Business-model mechanics — the part that actually matters

### 3.1 The three-tier margin ladder is real and quantified

Verified spreads: **formulation-based specialty chemicals run 18–28% EBITDA; commodity producers
5–8%**; the broader specialty band is 15–25% vs 8–12% commodity, i.e. specialty gross margins sit
roughly 10–15 percentage points above commodity. FY2025 confirms it from the bottom up:

- Commodity floor: **Dow IIS segment 0.5% EBITDA margin** ($61m on $11.16bn), Huntsman group 4.8%,
  Covestro 5.7%, Sinopec chemicals **negative**.
- Mid: Dow P&SP 11.3%, BASF group 11.0%, Evonik 13.3%, Arkema 13.8%, AkzoNobel 14.2%.
- Specialty/formulated: Clariant 17.8%, Syensqo 17.0%, PPG Performance Coatings 23.3%,
  Sherwin-Williams PSG **22.5% segment margin on 48.8% group gross margin**, DuPont 24.0%.
- Structural monopoly-ish: **Air Products 42.2% adjusted EBITDA**, Linde 29.8% adjusted operating
  margin. These are not "chemistry" margins — they are infrastructure margins (§3.4).

**Implication for DeepRealm:** discovery value per molecule scales with where the molecule lands on
this ladder. A better ethylene catalyst saves fractions of a cent per kg across megatonnes; a new
formulated additive earns 20%+ margins on hundreds of tonnes. Two completely different customers.

### 3.2 Cracker economics and why cyclicality is structural

- A steam cracker's economics = (olefin price) − (feedstock cost) − (energy). US ethane crackers
  have run **~$200–300/tonne of ethylene below European and Asian naphtha crackers** in feedstock
  cost, a shale-geology advantage that has persisted a decade. Ethane cracker cash margins averaged
  **~$480/t** in Jul–Aug 2024, a three-year high.
- Cash cost of ethylene production ≈ **$1,000/t**; an ethane cracker needs roughly **$1,100 of capex
  per tonne/year of capacity** to clear a 10–15% IRR. A world-scale 1.5 Mt/yr cracker is therefore a
  **~$1.5–2bn, 4–5 year** commitment. Capacity arrives in indivisible lumps; demand grows smoothly;
  hence the ~7–10 year cycle.
- **2025 inverted part of the old order:** with crude soft, Argus's modelled cracker cost curve shows
  Middle Eastern *naphtha* crackers now beating some *ethane-importing* units. Feedstock advantage
  is a moving target, not a permanent moat.
- **Capacity utilisation is the whole game.** EU27 chemicals capacity utilisation: Q1-25 **74.0%**,
  Q2 75.6%, Q3 74.6%, year-end **74.0%** — against a long-run average of **81.3%** and 9.5 points
  below the 2014–19 baseline. **37 Mt of European capacity — 9% of the continent's total — was
  permanently closed across 2024–2025.** LYB guided Q1-2026 operating rates of ~85% (O&P Americas),
  **~75% (O&P Europe/Asia/International)**, ~85% (I&D). Europe is being structurally shut down; EU
  natural gas costs ~3× US.
- **Turnarounds:** steam crackers take a major planned shutdown roughly **every 5 years** (3–5 years
  for units generally), lasting weeks to months, and eat a large share of a site's annual maintenance
  budget. Between turnarounds the target is 365 days/year of continuous run. **Nothing in a chemical
  plant is "tried out" casually** — this is why a simulation-to-plant pipeline must produce
  *drop-in* recipes, not process redesigns.

### 3.3 Integration ("Verbund") and why they own their feedstock

BASF's core doctrine is the **Verbund**: co-located plants where one unit's by-product is the next
unit's feed, sharing steam, cracker off-gas, hydrogen, logistics and utilities. Ludwigshafen is the
canonical example. The commercial logic is that (a) intermediate transfer avoids merchant-market
margin capture, (b) waste heat and off-spec streams become revenue, and (c) a single site amortises
one set of permits, jetties, rail yards and safety infrastructure. The same logic drives Sinopec's
refinery-petrochemical integration (250 Mt of crude feeding 44.22 Mt of light chemical feedstock)
and Formosa's Mailiao complex. **Integration is also why a candidate molecule is only interesting to
an incumbent if it can be made from a stream they already have.**

### 3.4 Take-or-pay and the industrial-gas exception

Industrial gases earn 30–42% margins because they sell **infrastructure, not molecules**:

| Channel | Contract length | Structure | Margin character |
|---|---|---|---|
| On-site / pipeline | **10–20 years** (Linde 10-K) | *Total requirement* contracts with **minimum purchase requirements and price escalation provisions** — i.e. take-or-pay with energy/inflation pass-through | Lowest unit margin, highest certainty; often a guaranteed minimum ROIC |
| Merchant (liquid bulk, tanker truck) | **3–7 years** | requirements contracts | Higher |
| Packaged (cylinders) | **1–3 years** | supply contracts | Highest |

Gases are typically **1–5% of the customer's cost base but 100% of their ability to operate**; once
an air separation unit sits inside a steel mill's fence, switching is impractical. Market shares:
Linde ~31%, Air Liquide ~23%, Air Products ~13% — a three-firm oligopoly over ~2/3 of the world.
Linde generated 64% of 2025 sales outside the US across ~50 European, ~15 APAC and ~20 Americas
countries under Americas / EMEA / APAC / Engineering segments.

Air Products is the cautionary tale of what happens when you break the model: it took **~$3.6bn of
project-exit costs in FY2025**, mostly on clean-energy (green/blue hydrogen) projects built without
locked-in offtake, producing a **GAAP loss per share of $(1.74)** against adjusted EPS of $12.03.
**Take-or-pay is the product. Speculative capacity is not.**

### 3.5 How chemicals are actually priced and sold

- **Contract, not spot, is the norm** for base chemicals. In the US, the **ethylene contract price
  settles monthly on roughly a 50/50 formula of spot ethylene and ethane feedstock cost**. In Europe
  and Asia, monthly contract prices are negotiated as a discount/premium to prevailing spot —
  Europe's monthly CP regime dates from the July 2008 settlement at €785/t.
- A typical polymer contract formula is **~80% supplier-set + ~20% published spot index**. Spot and
  contract diverge **10–20%** in genuinely tight or long markets, with spot leading.
- **Price reporting agencies (ICIS, Argus, S&P Global Platts/OPIS) are load-bearing infrastructure**:
  their published assessments *are* the settlement reference in binding contracts. This is why their
  data is expensive and why open substitutes barely exist.
- **Distribution:** everything below ~full-truckload goes through distributors. Brenntag moved
  €15.2bn of product in 2025 at a **25.3% gross margin** (Essentials 26.4%, Specialties 22.9%) —
  meaning roughly a quarter of the delivered price of a drum of chemical is channel margin. IMCD,
  Univar/Solventum, Azelis play the same role. Distributor catalogues are the single best public map
  of *which chemical goes into which application*.

### 3.6 What a chemical company's R&D actually consists of

Evidence, not assumption:

- **Spend level:** chemical companies allocate **on average 2–3% of sales to R&D**, with the top of
  the range at 8–9%. FY2025 actuals confirm: Dow **1.88%**, Covestro **2.65%**, PPG **2.66%**,
  Clariant **~3%**, BASF **3.34%**. Contrast pharma at 15–25%. **The chemical industry does not
  fund discovery the way pharma does.**
- **Where the money goes:** in process industries, roughly **40% of R&D resources go to *process
  development*** — and that share was expected to rise. Not new molecules: cheaper, safer,
  higher-yield routes to molecules that already sell.
- **Where the money sits organisationally:** BASF is explicit — **87% of R&D spend sits in the
  operating divisions** (application- and customer-driven), and only **13% in cross-divisional /
  strategic corporate research**. Group Research coordinates the cross-divisional 13%.
- **Output metrics they actually manage:** BASF filed **898 new patents worldwide in 2025** (45%
  sustainability-related), collaborated with **269 universities and research institutes**, and
  reported **~€11bn of sales from products launched in the last five years** — the "innovation
  vitality" KPI that most majors run. ~**9,000 of BASF's 112,000 employees are in R&D (8%)**, across
  Ludwigshafen, Shanghai, Mumbai, Research Triangle Park NC and Wyandotte MI.
- **Digital/compute is already inside the tent:** BASF runs its own supercomputer, **Quriosity**, for
  R&D and explicitly frames "digitalization in R&D" as a standing programme. Any DeepRealm pitch
  lands next to an existing internal HPC/simulation group, not into a vacuum.
- **The day-to-day mix**, in descending order of headcount: (1) plant/process troubleshooting and
  yield improvement; (2) application development and technical service — reformulating an existing
  product for one customer's line speed, substrate, or regulation; (3) scale-up (bench → pilot →
  demo → commercial); (4) regulatory/EHS dossier work (REACH registrations, SDS, tox packages);
  (5) genuinely new molecules — the smallest bucket, and increasingly outsourced to universities and
  startups.

**This is the single most important strategic fact in this dossier for DeepRealm.** The incumbent
does not have a candidate-generation bottleneck it is currently paying to solve. It has a
*scale-up, process-optimisation, formulation and regulatory-dossier* bottleneck, and it pays for
that every day. A system that outputs **synthesis recipes and experimental protocols** is aimed at
the 40%-of-R&D bucket, not the 5% bucket. That is the correct target.

### 3.7 Industry aggregate context

- **China is 46% of the global chemical market; the EU27 is 13%** (€635bn turnover, ~31,000 companies
  — mostly SMEs — and 1.2m direct employees). US chemical shipments ≈ **$613bn** (2025), ~25% of all
  US manufacturing output, with **$38.9bn of capital investment**.
- The 2024–26 downcycle is not ordinary: Chinese capacity additions + European energy costs have
  produced simultaneous **negative chemical segment earnings at Sinopec**, a **first-ever annual loss
  at Formosa Chemicals & Fibre**, a **$(2.44)bn net loss at Dow**, a **$(738)m net loss at LYB**, and
  **9% of European capacity permanently shut**. Incumbent R&D budgets are being cut, not grown
  (Dow R&D −7% YoY; Covestro −12.8%; Evonik −5%). **Arkema and Clariant, which both *held or raised*
  R&D through the trough, are the anomalies worth approaching first.**

---

## 4. Data sources a pipeline can actually harvest

### 4.1 Free / open (build these first)

| Source | Access | What it gives | Cost / limits |
|---|---|---|---|
| **SEC EDGAR APIs** (`data.sec.gov`) — `submissions`, `companyconcept`, `companyfacts`, `frames`; plus full-text search | Free REST, **no API key**, `User-Agent` header required | Every XBRL fact any US filer ever tagged: `Revenues`, `ResearchAndDevelopmentExpense`, segment tables, headcount, plant lists in Item 2. `frames` gives one tag across all filers for a period — instant peer tables. | **10 req/s**; XBRL updated <1 min after filing |
| **ECHA CHEM** (REACH registered substances + C&L Inventory) | Free; **full bulk download of registered-substance factsheets** available (full list downloadable as of 2026-02-12); also released in pools | Every substance legally manufactured/imported >1 t/yr into the EU: identity, tonnage band, uses, classification, registrant company names | Free. Re-use conditions per ECHA legal notice — **check before redistributing** |
| **EPA Chemical Data Reporting (CDR)** | Free download + ChemView | **Production and import volumes in pounds, by chemical and by site**, US. 2024 submission cycle covers CY2020–2023. 2024 CDR Chemical Status Spreadsheet (xlsx, 9.89 MB) | Free; CBI-redacted fields |
| **EPA Toxics Release Inventory (TRI)** | Envirofacts REST API + bulk files | >21,000 facilities, chemical-level releases and waste management (2024 preliminary dataset). Cross-walkable to CDR via EPA's published CDR–TRI mapping | Free |
| **EU ETS / EUTL** | DG CLIMA annual Excel; EEA ETS data viewer; euets.info relational DB; datahub.io mirror | **Installation-level verified CO₂**, annually, for every ETS chemical plant in Europe. A superb capacity proxy and shutdown detector. Chemicals ≈5% of stationary ETS emissions | Free |
| **EEA Industrial Emissions Portal** (`industry.eea.europa.eu`) | Dataset download | E-PRTR successor: facility-level pollutant releases, permits, NACE codes, coordinates | Free |
| **Global Energy Monitor — Global Chemicals Inventory** | Google-Sheets/Excel download | **868 chemical plants, 80 countries, 751 owners**, covering ethylene, propylene, butadiene, benzene, toluene, xylene, ammonia, methanol. Fields: location, ownership, primary + secondary products, feedstocks. Nov-2025 V1, as-of 2025-09-01; annual updates planned; to become a full Tracker | Free, cite GEM |
| **Eurostat PRODCOM** (+ **COMEXT**) | Bulk download | Production **sold, in physical volume and value**, by 8-digit PRODCOM code, per EU country. COMEXT = EU trade, updated daily | Free |
| **UN Comtrade** | REST API (dev portal, keys) + bulk/async | HS-code trade for ~200 reporters back to 1962 — the only global view of chemical flows | Free tier; **bulk/async = premium** |
| **PubChem PUG-REST / PUG-View** | Free REST, no key | 115M+ compounds, 300M+ substances, 1.5M+ bioassays; identifiers, properties, hazards, vendor links | **5 req/s, 400 req/min per IP**, 200 ms spacing |
| **PatentsView** (USPTO) | Free API | AI-disambiguated US patent data — assignee, inventor, CPC, citations. Best free assignee resolution | Free |
| **EPO OPS** | Free, register for key | Bibliographic + INPADOC families + legal status across EPO/WIPO/national offices | Free tier, quota'd |
| **Google Patents Public Datasets (BigQuery)** | Query-priced | Full text, 100+ countries — **the only practical way to bulk-mine worked examples (temperatures, catalysts, solvents, yields) out of process patents** | BigQuery compute cost |
| **Lens.org** | Free for research | 140M+ patent records + scholarly linkage; 50k-record downloads | Free/non-commercial; commercial tiers priced |
| **USPTO reaction dataset (Lowe, 1976–2016)** and **Open Reaction Database (ORD)** | Open | The only **open-access** structured reaction corpora; ORD is a schema + growing dataset | Free |
| **Cefic Facts & Figures + quarterly Chemical Trends Report** | Free PDF/XLS/PPT | EU capacity utilisation, turnover, employment, trade, energy prices — the numbers in §3.2 | Free |

### 4.2 Paid — know what you'd be buying

| Source | What it uniquely gives | Price |
|---|---|---|
| **ICIS** (LSEG/RELX) — also distributed via ICE Developer Portal | Benchmark price assessments that *are* the contract settlement reference; supply/demand and capacity databases; IPEX index | Enterprise, not published **[UNVERIFIED — expect five to six figures USD/yr]** |
| **Argus Media** (via LSEG, ICE) | Petrochemical benchmarks; **modelled steam-cracker cost curves** by feedstock and region | Not published **[UNVERIFIED]** |
| **S&P Global Commodity Insights** (Platts / OPIS / Chemical Week) | Olefins/aromatics daily assessments with published methodology; World Petrochemical Analytics | Not published **[UNVERIFIED]** |
| **NexantECA** | *Petrochemical Capacity and Supply/Demand Database*; **Petrochemical Simulator: 2,100+ plants monitored monthly** by producer, capacity, location and **process technology** | Subscription **[UNVERIFIED]** |
| **GlobalData Petrochemicals** (also on LSEG) | **3,036 active complexes + 624 announced/planned; 13,000+ plant profiles**; daily updates, annual audits | Subscription **[UNVERIFIED]** |
| **Industrial Info Resources (IIR)** | Global Chemical Processing Database — **project-level capex and turnaround/outage schedules** | Subscription **[UNVERIFIED]** |
| **ChemAnalyst** | 1,000+ commodities, 40 countries: capacity, production, demand-supply gap, trade, **operating efficiency**, company shares | Subscription **[UNVERIFIED]** |
| **Reaxys** (Elsevier), **CAS SciFinder/CAS Registry**, **Pistachio** (NextMove — **16,678,201 patent-extracted reactions**) | The curated reaction corpora everyone's retrosynthesis models are actually trained on | Licensed **[UNVERIFIED]** |
| **ACC Guide to the Business of Chemistry** | US industry financials, trade, innovation, capex, employment, EHS, energy, distribution | Paid via ACC store **[UNVERIFIED]** |

### 4.3 Scrapable (high value, no one has consolidated it)

- **Safety Data Sheets (SDS)** — millions of PDFs on manufacturer and distributor sites. Section 3
  gives composition ranges, §7 handling/storage, §9 physical properties, §10 incompatibilities.
  **This is the closest thing to a free global protocol corpus.**
- **Technical datasheets (TDS)** — dosage, cure schedules, processing windows, substrates.
- **Reagent catalogues** (Sigma-Aldrich, Thermo/Fisher, TCI, Alfa) — **price per gram/kg**, the input
  a synthesis-route costing model needs. Bulk-scale pricing lives on **ChemicalBook, Molbase,
  Made-in-China, IndiaMART** — the real Chinese/Indian supply base.
- **Company IR sites** — annual reports, capital-markets-day decks, segment bridges, capacity tables.
  Non-US names (BASF, Covestro, Evonik, Arkema, Clariant, Solvay, Syensqo, AkzoNobel, Shin-Etsu,
  Wanhua) are **not in EDGAR** — each needs its own fetcher.
- **Bond-issuer filings for private groups** — Ineos publishes nothing at group level but Ineos Group
  Holdings / Ineos Quattro / Ineos Enterprises file for bondholders.
- **Regulatory dockets** — EPA TSCA PMNs (every new US commercial chemical, with intended use),
  ECHA registration dossiers, FDA Drug Master Files, EPA pesticide registrations.
- **Indian CPCB / state PCB consent-to-operate orders** — list product-wise plant capacities in
  tonnes/month for Indian sites. Messy, scannable, and largely unmined **[UNVERIFIED coverage]**.

---

## 5. Open questions to close next

1. Sinopec's FY2025 chemicals-segment operating loss: **RMB −14.58bn or −19.9bn?** Pull the A-share
   annual report.
2. R&D disclosures missing: Linde, Air Liquide, Air Products, SABIC, Wanhua, LYB, Shin-Etsu,
   Sherwin-Williams. Several are recoverable from `companyfacts` (`ResearchAndDevelopmentExpense`)
   or the German/French *Anhang*.
3. Lanxess, Toray, Braskem, Mitsubishi Chemical and Sumitomo Chemical FY2025 full-year figures.
4. Headcount for PPG, Sherwin-Williams, Shin-Etsu, Wanhua, LYB, Air Products.
5. Real, quoted prices for ICIS / Argus / NexantECA / GlobalData — worth one procurement call each.
6. Does the GEM Global Chemicals Inventory carry **capacity in t/yr per plant**, or only identity and
   feedstock? The methodology page 404'd; confirm before designing a schema around it.
7. Whether ECHA's bulk registered-substance download permits commercial redistribution.

---

## Sources

- BASF FY2025 preliminary figures — https://www.basf.com/global/en/media/news-releases/2026/01/p-26-013
- BASF Report 2025, Innovation — https://report.basf.com/2025/en/combined-managements-report/fundamentals-of-the-group/strategy/innovation.html
- BASF Our R&D — https://www.basf.com/global/en/who-we-are/innovation/our-RnD
- BASF Report 2025 (full PDF) — https://www.basf.com/dam/jcr:d54ddca4-f9c7-4b4f-b65e-d6ae3188ee24/basf/www/global/documents/en/investor-relations/calendar-and-publications/reports/2026/BASF_Report_2025.pdf
- Dow Q4/FY2025 results — https://investors.dow.com/en/news/news-details/2026/Dow-reports-fourth-quarter-2025-results/default.aspx
- Dow FY2025 10-K — https://www.sec.gov/Archives/edgar/data/1751788/000175178826000018/dow-20251231.htm
- Dow R&D history — https://www.macrotrends.net/stocks/charts/DOW/dow/research-development-expenses
- LyondellBasell FY2025 earnings — https://www.lyondellbasell.com/en/who-we-are/updates-events/corporate--financial-news/lyondellbasell-reports-2025-earnings/
- SABIC FY2025 earnings release — https://www.sabic.com/en/Images/EARNINGS%20RELEASE%202025_tcm1010-49420.pdf
- SABIC Integrated Annual Report 2025 — https://www.sabic.com/en/Images/SABIC-Integrated-Annual-Report-2025-EN_tcm1010-49452.pdf
- Sinopec FY2025 annual results — https://www.morningstar.com/news/accesswire/1150508msn/sinopec-announced-2025-annual-results-annual-payout-ratio-reached-81
- Sinopec 2025 profit coverage — https://oilprice.com/Company-News/Sinopec-Profit-Slumps-in-2025-as-Oil-Prices-and-Chemicals-Weigh.html
- Formosa Plastics FY2025 losses — https://www.taipeitimes.com/News/biz/archives/2026/01/13/2003850488
- Formosa Plastics Group 2024 financial highlights — https://www.fpg.taipei/uploads/images/media-center/ebook-top/2025/2024%20EN%20annual.pdf
- Covestro FY2025 results — https://www.covestro.com/press/covestro-concludes-fiscal-year-2025-within-narrowed-guidance-range/
- Covestro Annual Financial Report 2025, results of operations — https://annualreport.covestro.com/annual-financial-report-2025/en/report/management-report/report-on-economic-position/results-of-operations-financial-position-and-net-assets-of-the-covestro%C2%A0group/results-of-operations/
- Evonik FY2025 results — https://www.evonik.com/en/news/press-releases/2026/03/Q4-reporting-2025.html
- Evonik Financial and Sustainability Report 2025 — https://www.evonik.com/content/dam/evonik/documents/Evonik_Financial_and_Sustainability_Report_2025.pdf
- Arkema FY2025 press release — https://www.arkema.com/files/live/sites/shared_arkema/files/downloads/investorrelations/en/finance/arkema-press-release-results-q4-2025.pdf
- Solvay Q4/FY2025 results — https://www.solvay.com/en/press-release/solvay-fourth-quarter-and-full-year-2025-results
- Syensqo Q4/FY2025 results — https://finance.yahoo.com/news/syensqo-fourth-quarter-full-2025-060000807.html
- Clariant FY2025 results — https://www.clariant.com/en/Corporate/News/2026/02/Clariant-delivers-third-year-of-strong-EBITDA-margin-improvement
- Lanxess Annual Report 2025 — https://lanxess.com/-/media/project/lanxess/corporate-internet/investors/reporting/2025/q4/2025-ar-lxs-web.pdf
- Linde FY2025 10-K — https://www.sec.gov/Archives/edgar/data/1707925/000162828026011430/lin-20251231.htm
- Linde FY2025 earnings tables — https://assets.linde.com/-/media/global/corporate/corporate/documents/press-releases/2025/linde-4q25-earnings-release-tables.pdf
- Air Liquide FY2025 results — https://www.airliquide.com/group/press-releases-news/2026-02-20/2025-record-performance-and-confident-its-transformation-dynamic-air-liquide-confirms-its-growth
- Air Liquide FY2025 presentation — https://www.airliquide.com/sites/airliquide.com/files/2026-02/air-liquide-presentation-fy-2025-new-heights.pdf
- Air Products FY2025 results — https://www.prnewswire.com/news-releases/air-products-reports-fiscal-2025-full-year-and-fourth-quarter-results-302606997.html
- Air Products FY2025 10-K — https://www.sec.gov/Archives/edgar/data/2969/000000296925000055/apd-20250930.htm
- Eastman FY2025 results — https://www.eastman.com/en/media-center/news-stories/2026/eastman-announces-fourth-quarter-and-full-year-2025-financial-results
- Celanese FY2025 results — https://www.celanese.com/news-and-media/2026/february/celanese-corporation-reports-full-year-2025-and-fourth-quarter-earnings
- Huntsman Q4 2025 results — https://www.huntsman.com/news/media-releases/detail/618/huntsman-announces-fourth-quarter-2025-earnings
- Chemours FY2025 results — https://investors.chemours.com/news-releases/news-release-details/chemours-company-reports-fourth-quarter-and-full-year-2025
- DuPont FY2025 results — https://www.investors.dupont.com/news-and-media/press-release-details/2026/DuPont-Reports-Fourth-Quarter-and-Full-Year-2025-Results/default.aspx
- DuPont 2025 10-K — https://s23.q4cdn.com/116192123/files/doc_financials/2025/ar/DuPont-2025-10-K.pdf
- PPG FY2025 results — https://investor.ppg.com/news/news-details/2026/PPG-reports-fourth-quarter-and-full-year-2025-financial-results/default.aspx
- Sherwin-Williams FY2025 results — https://www.prnewswire.com/news-releases/the-sherwin-williams-company-reports-2025-year-end-and-fourth-quarter-financial-results-302673909.html
- AkzoNobel Q4/FY2025 — https://www.akzonobel.com/en/media/media-releases/q4-2025
- Wanhua Chemical FY2025 — https://news.futunn.com/en/post/71767520/wanhua-chemical-s-revenue-in-2025-reached-203-235-billion
- Wanhua isocyanate capacity — https://www.bloominglobal.com/media/detail/wanhua-chemical-strengthens-global-dominance-with-594-million-tons-of-isocyanate-capacity
- Shin-Etsu FY results (FYE Mar 2026) — https://www.shinetsu.co.jp/wp-content/uploads/2025/07/20260127_con_E.pdf
- Shin-Etsu Annual Report 2025 financial section — https://www.shinetsu.co.jp/wp-content/uploads/2025/07/Financial-Section.pdf
- Mitsubishi Chemical Group IR library — https://www.mcgc.com/english/ir/library/financial_accounts.html
- Sumitomo Chemical H1 FY2025 — https://www.investing.com/news/company-news/sumitomo-chemical-q2-fy2025-slides-core-operating-income-surges-268-despite-revenue-decline-93CH-4329260
- Brenntag FY2025 results — https://corporate.brenntag.com/en/media/news/brenntag-reports-fullyear-2025-financial-results.html
- Ineos overview — https://en.wikipedia.org/wiki/Ineos
- Market cap snapshot — https://companiesmarketcap.com/chemicals/largest-chemical-companies-by-market-cap/
- Cefic Facts & Figures 2025 — https://cefic.org/facts-and-figures-of-the-european-chemical-industry/
- Cefic Chemical Trends Report Q2 2025 — https://cefic.org/app/uploads/2025/09/Cefic-Chemical-Trends-Report-Q2-2025.pdf
- Cefic/Advancy, Competitiveness of the European Chemical Industry — https://cefic.org/app/uploads/2025/05/Cefic-Advancy-study-The-Competitiveness-of-the-European-Chemical-Industry.pdf
- ACC innovation statistics — https://www.americanchemistry.com/chemistry-in-america/data-industry-statistics/economic-elements-of-chemistry/innovation
- ACC capital spending — https://www.americanchemistry.com/chemistry-in-america-industry-innovation-impact/chemical-industry-statistics-u.s.-jobs-economic-impact/economic-impact-of-the-u.s.-chemical-industry/capital-spending
- Argus Steam Cracker Outlook 2025 — https://www.argusmedia.com/en/news-and-insights/market-insight-papers/steam-cracker-outlook-2025
- Argus US ethylene contract settlement — https://www.argusmedia.com/en/news-and-insights/latest-market-news/2604901-us-august-ethylene-contract-settles-higher
- Platts, petrochemical spot vs contract — https://www.spglobal.com/commodityinsights/plattscontent/_assets/_files/en/specialreports/petrochemicals/petrochemical-spot-discounts-contract-prices.pdf
- BCG, Opportunities in Global Ethylene Economics — https://media-publications.bcg.com/opportunities-in-global-ethylene-economics.pdf
- Thunder Said Energy, ethane cracking economics — https://thundersaidenergy.com/downloads/ethane-cracking-the-economics/
- Bain, Demystifying R&D Performance in Chemicals — https://www.bain.com/insights/demystifying-research-and-development-performance-in-chemicals
- Specialty vs commodity margin bands — https://ibinterviewquestions.com/guides/industrials-investment-banking/specialty-chemicals-materials-formulation-vs-commodity
- SEC EDGAR APIs — https://www.sec.gov/search-filings/edgar-application-programming-interfaces
- ECHA CHEM — https://echa.europa.eu/echa-chem
- ECHA dissemination platform updates (bulk download) — https://echa.europa.eu/dissemination-platform-updates
- EPA Access CDR Data — https://www.epa.gov/chemical-data-reporting/access-cdr-data
- EPA 2024 TRI preliminary dataset — https://www.epa.gov/toxics-release-inventory-tri-program/2024-tri-preliminary-dataset
- EPA CDR–TRI mapping — https://www.epa.gov/system/files/documents/2023-12/cdr-tri-mapping2.pdf
- EU ETS data viewer (EEA) — https://www.eea.europa.eu/data-and-maps/dashboards/emissions-trading-viewer-1
- EUTL relational database description — https://euets-info-public.s3.eu-central-1.amazonaws.com/Description_EUTL_database.pdf
- EEA Industrial Emissions Portal dataset — https://industry.eea.europa.eu/industrial-emissions/dataset
- GEM Global Chemicals Inventory — https://globalenergymonitor.org/projects/global-chemicals-inventory
- GEM data downloads — https://globalenergymonitor.org/download-data
- Eurostat PRODCOM — https://ec.europa.eu/eurostat/web/prodcom
- Eurostat bulk download — https://ec.europa.eu/eurostat/data/bulkdownload
- UN Comtrade API docs — https://comtrade.un.org/Data/Doc/API
- PubChem PUG-REST — https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest
- PatentsView (USPTO) — https://www.uspto.gov/ip-policy/economic-research/patentsview
- Google Patents Public Datasets — https://cloud.google.com/blog/topics/public-datasets/google-patents-public-datasets-connecting-public-paid-and-private-patent-data
- Open Reaction Database (JACS) — https://pubs.acs.org/doi/10.1021/jacs.1c09820
- Reaction dataset landscape (Chem. Sci.) — https://pubs.rsc.org/en/content/articlehtml/2020/sc/c9sc04944d
- NexantECA Petrochemical Capacity & Supply/Demand Database — https://www.nexanteca.com/reports/petrochemical-capacity-and-supplydemand-database
- NexantECA Petrochemical Simulator — https://www.nexanteca.com/insights-and-analytics/markets-and-profitability/petrochemical-simulator
- GlobalData Petrochemicals databases — https://www.globaldata.com/marketplace/oil-and-gas/petrochemicals/
- Industrial Info Resources chemical processing database — https://www.industrialinfo.com/industries/global-chemical-processing-database-and-market-intelligence/
- ChemAnalyst — https://www.chemanalyst.com/
- ICIS via ICE Developer Portal — https://developer.ice.com/fixed-income-data-services/catalog/icis
- Argus via LSEG — https://www.lseg.com/en/data-analytics/financial-data/commodities-data/energy-data/argus-commodities-pricing
- ACC Business of Chemistry store — https://store.americanchemistry.com/products/business-of-chemistry-situation-and-outlook-mid-year-2025
