# Raw Materials, Feedstock and the Physical Supply Chain
### How chemicals actually get sourced — a DeepRealm Labs intelligence dossier

**Compiled:** 10 September 2026. All figures carry their own as-of date. Anything I could not verify against a primary or near-primary source is explicitly marked `[UNVERIFIED]`.
**Scope:** hydrocarbon → building block → intermediate → specialty; bio and recycled routes; how procurement, pricing, packaging, hazmat and customs actually work; the distributor layer; and a pipeline-grade catalogue of trade/price data sources.

---

## 0. Bottom line for DeepRealm

A simulation that names a molecule is worth roughly nothing until you can answer three questions: **can I buy the inputs, at what form/price/lead time, and can I legally move them?** The industry answers those questions with a small number of published price benchmarks, a customs-code system, a hazmat classification system, and a distributor layer that exists precisely because producers will not sell you 200 kg of anything. All four are machine-harvestable. Nobody has assembled them into a single graph that a candidate-generation engine can query. That is the opening.

---

## 1. The physical value chain

### 1.1 Feedstock → cracker/reformer

Four primary carbon sources feed essentially all of industrial organic chemistry:

| Source | Route | Primary outputs | Where it dominates |
|---|---|---|---|
| Natural gas / NGLs (ethane, propane, butane) | Steam cracking (light feed) | Ethylene, some propylene | US Gulf Coast, Middle East, increasingly India (imported ethane) |
| Crude → refinery → **naphtha** | Steam cracking (heavy feed); catalytic reforming | Ethylene, propylene, butadiene, pygas → benzene/toluene/xylenes | Europe, NE Asia, India |
| Natural gas → syngas | Steam methane reforming | **Methanol**, **ammonia**, hydrogen | Trinidad, Middle East, NZ, Egypt, US |
| Coal → syngas / acetylene | Gasification, CTO/MTO | Methanol → olefins; PVC via calcium carbide | China |

Methanex — the largest merchant methanol producer — reports that as of Spring 2025 global methanol feedstock was **~59% natural gas, ~40% coal, <1% green**, on 2024 demand of **~97 million tonnes**, and that **~85% of Chinese methanol production is coal-based** (Methanex Investor Presentation, Oct 2025, sourcing OPIS/Chemical Market Analytics World Analysis).

**Steam cracker yields drive everything downstream.** Feed choice is not a cost decision alone — it determines the *product slate*:

| Feed | Ethylene | Propylene | Butadiene | Aromatics/pygas |
|---|---|---|---|---|
| Ethane | ~80% | minimal | minimal | minimal |
| Propane | ~40–45% | ~15% | some | low |
| Butane | ~35–40% | ~20–25% | some | low |
| Naphtha | ~26–35% | ~12–20% | ~5% | significant |
| Gas oil | ~24% | ~14.5% | ~4.7% | high |

(Naphtha figure of 25.86 wt% ethylene / 12.14 wt% propylene / 4.98 wt% butadiene is from a worked cracking example at 865 °C coil outlet temperature, US patent literature; range figures are industry-standard.)

The consequence: **the US ethane build-out structurally starved the world of propylene, butadiene and aromatics**, which is why on-purpose routes — PDH (propane dehydrogenation), metathesis, MTO/MTP — proliferated. GAIL is commissioning a 500 kt/yr PDH unit at Usar (expected 2025) for exactly this reason.

### 1.2 Cost curve and current state of the cycle (2025–26)

- Global ethylene operating rates fell to **84% in 2025**, versus >90% pre-2019 (Wood Mackenzie).
- Wood Mackenzie: **27% of global steam cracker capacity — over 63 Mt — faces closure risk by 2030**. Back-solving, global ethylene capacity is therefore ~230–240 Mt/yr [derived, not directly stated].
- Indicative cash costs per tonne of ethylene, 2025: US ethane crackers **$300–500/t**; European naphtha crackers **$600–900/t**; NE Asian naphtha crackers **$700–1,000/t** `[UNVERIFIED — synthesised from secondary commentary, not a primary Argus/WoodMac table]`.
- Argus notes the gap is **narrowing**: ethane-importing crackers face rising feedstock cost while naphtha units benefit from softer crude, so Middle Eastern naphtha crackers now beat some ethane importers on cost (Argus, *Steam Cracker Outlook 2025*).

This matters to DeepRealm because the **cheapest carbon is regional and time-varying**. A synthesis route that is elegant from ethylene in Texas may be uneconomic from ethylene in Antwerp.

### 1.3 The seven first-tier building blocks

Everything a specialty or pharma company buys descends from: **ethylene, propylene, butadiene, benzene/toluene/xylenes (BTX), methanol, ammonia, chlorine/caustic soda**.

- **Chlor-alkali** is uniquely rigid: electrolysis of brine produces chlorine and caustic soda in fixed stoichiometry — one **ECU (electrochemical unit) = 1 t chlorine + ~1.1 t caustic soda (dry basis)**. You cannot make one without the other, so caustic price is set by chlorine demand and vice versa. Global chlorine ~80 Mt/yr and caustic ~90 Mt/yr (2021); US chlorine capacity 13.7 Mt/yr vs Western Europe 11.1 Mt/yr `[dated figures]`.
- **Ammonia**: global capacity ~240 Mt (2023) heading to ~290 Mt by 2030; the Haber–Bosch process remains the only commercial-scale route including for "green" ammonia (electrolytic H₂ + Haber–Bosch). Majors: Yara, Nutrien (gross ammonia capacity >7 Mt, >11 Mt total nitrogen products across US/Canada/Trinidad), CF Industries.
- **Methanol**: Methanex operates **~10.4 Mt/yr across 7 production locations (11 plants)** — ~6.4 Mt in North America (6 plants, 3 locations) plus ~4 Mt elsewhere; 2025E equity production ~8 Mt, run-rate ~9.6 Mt. 2024 Average Realized Price **$355/t** (2023: $333/t); 2024 Adjusted EBITDA $764M. Demand split: **traditional chemical ~50%, energy/fuel ~30%, MTO ~20%**.

### 1.4 Intermediates → specialties

The tiering is roughly: **building block → commodity intermediate (EO/EG, cumene/phenol, acrylonitrile, PTA, aniline, nitrobenzene) → fine/specialty intermediate (nitro-chloro-benzenes, fluorinated intermediates, heterocycles) → API / agrochemical AI / additive / formulation.**

Indian specialty chemical players sit almost entirely in tiers 3–4 and are the natural first customers for a candidate+route engine (all figures consolidated FY2025, i.e. year ended March 2025, via Screener.in; market caps as of retrieval, Sept 2026):

| Company | Mkt cap (₹ cr) | FY25 sales (₹ cr) | FY25 EBITDA (₹ cr) | FY25 PAT (₹ cr) | What they actually make |
|---|---|---|---|---|---|
| SRF Ltd | 74,818 | 14,693 | 2,718 | 1,251 | Fluorochemicals, refrigerants, agro/pharma fluorinated intermediates; also packaging films, technical textiles |
| Aarti Industries | 18,252 | 7,269 | 997 | 331 | NCB (nitro-chloro-benzenes), DCB, PDA, nitrotoluenes, sulphuric acid chain; 100+ products; Vapi/Jhagadia/Dahej/Kutch/Tarapur |
| Deepak Nitrite | ~22,600 | 8,575 | — | 783 | Phenol/acetone, nitrites, fuel additives, agro intermediates |
| Tata Chemicals | — | 15,707 (FY24) | 1,623 (FY24) | — | Soda ash, sodium bicarbonate, salt, silica |

At ₹86–90/USD (2025–26 range), ₹14,693 cr ≈ **$1.7bn**; ₹7,269 cr ≈ **$0.85bn**.

Upstream in India: **Reliance O2C segment revenue ₹6,26,921 crore in FY2024-25 (~$73bn)**, with a "virtual ethane pipeline" importing US ethane to Jamnagar to keep feed light. Indian cracker capacity is thin relative to demand: IOCL Panipat 800 kt/yr ethylene + 600 kt/yr propylene; HMEL Bathinda 1.2 Mt/yr ethylene (2022); GAIL Pata 810 KTA; HPCL Barmer ~820 kt/yr; OPaL Dahej dual-feed; GAIL evaluating a ~1.5 Mt ethane cracker at ~$6bn (~₹50,000 cr). **China supplies ~44% of India's organic chemical imports and ~70% of bulk drug imports** — the single largest structural vulnerability in Indian chemistry, and the strongest political tailwind for a domestic route-design capability.

### 1.5 Bio-based and recycled routes

- **Bio-ethylene**: Braskem "I'm green" at Triunfo, Brazil — sugarcane ethanol → dehydration → ethylene, **260,000 t/yr** after a 30% expansion completed June 2023 ($87M investment); target 1 Mt biopolymers by 2030. Chemically identical to fossil PE; sells at a green premium, mass-balance certified.
- **Chemical recycling / pyrolysis oil**: European nameplate input capacity for mixed-plastic pyrolysis ~**100,000 t/y**, ~60% of all operating European chemical recycling capacity (2023). OMV **ReOil**, Schwechat, Austria: **16,000 t/yr**, launched 18 March 2025. Pyrolysis oil must be hydrotreated/hydrocracked before it can go into a cracker — chlorine, nitrogen, silicon and diolefin contaminants are the binding constraint, which is itself a live materials-discovery problem (guard-bed adsorbents, hydrotreating catalysts).
- Both routes are **mass-balance accounted** (ISCC PLUS, REDcert²): the physical molecule is fossil, the certificate is bio/recycled. Any pipeline tracking "green feedstock availability" must track *certificates*, not just tonnes.

---

## 2. How procurement actually works

### 2.1 Contract vs spot, and formula pricing

Commodity petrochemicals move overwhelmingly on **term contracts with formula pricing**, not spot. Typical structure:

- A **monthly or quarterly contract price (MCP/QCP)** is negotiated between major producers and major buyers and then published by price reporting agencies. Example: the **European ethylene March MCP settled at €1,220/t, up €30/t on February** (Argus). European ethylene, propylene, benzene and butadiene all settle this way.
- Individual supply contracts then price off that: a common shape is **~80% of the price set by the seller's contract reference and ~20% floating on a spot index**, so the buyer shares in spot moves without full exposure. Contract volumes are estimated at **65–80% of transaction volume** `[UNVERIFIED — secondary]`.
- Contract and spot can diverge violently. ICIS documented a period where European ethylene contract prices fell ~30% y/y while spot pipeline prices fell ~47%.
- **Methanol** is priced off producer **posted contract prices** (Methanex Non-Discounted Reference Price is a widely used benchmark), with negotiated discounts; Methanex reports an **Average Realized Price** = revenue ÷ sales volume, which sits below posted. Notably, **~35% of Methanex's own gas cost is contractually linked to its realized methanol price** — a $50/t ARP change moves portfolio gas cost by ~$6/t. Feedstock-price-linkage is a real contractual instrument, not a theory.

### 2.2 Who publishes the indices (the PRAs)

| Agency | Owner | Coverage | Notes |
|---|---|---|---|
| **ICIS** | LexisNexis Risk Solutions / RELX | 300+ chemical, fertilizer and recycled-plastic markets; 180+ commodities in the subscriber platform | Publishes **IPEX**, the ICIS Petrochemical Index: settled contract prices for the prior calendar month plus averaged weekly spot, weighted by regional nameplate capacity across US / W. Europe / Asia. Also distributed via the **ICE Developer Portal** as a data feed. |
| **S&P Global Platts** (now part of S&P Global Commodity Insights) | S&P Global | Crude, naphtha, olefins, aromatics, polymers | MOC (Market on Close) assessment methodology |
| **Argus Media** | General Atlantic-backed / private | Olefins, aromatics, fertilizers, NGLs, ethane, methanol | Publishes European ethylene/propylene contract settlements; also on ICE Developer Portal |
| **OPIS / Chemical Market Analytics** | Dow Jones | "World Analysis" series (chlor-alkali, olefins, methanol) — supply/demand balances and cost curves | This is the source Methanex cites publicly |
| **Tecnon OrbiChem** | private, UK | ChemFocus (monthly analytics), ChemExpert (plants, capacities, S/D balances, regional trade flows), ChemForesight | Best value-for-money for *capacity and trade-flow* data rather than daily prices |
| **ChemAnalyst** | private, India | 250+ chemicals, prices + plant database | Cheapest entry point; India-heavy |
| **Chemical Week** | ICIS/RELX | News and pricing commentary | |

**Pricing:** none of these publish list prices. Public reference points for a budget model: high-volume UN Comtrade institutional access is quoted at **$6,000–12,000/yr** by third parties `[UNVERIFIED]`, and DGCIS (India, official) charges **INR 350,000/yr** for Indian users / **USD 7,500/yr** for foreign users for full annual bulk trade data — PRA subscriptions are typically an order of magnitude above that per commodity family. Assume **$20k–150k/yr** for a serious multi-commodity ICIS/Platts/Argus package `[UNVERIFIED — estimate]`.

### 2.3 Incoterms 2020, payment and documents

Eleven rules: **EXW, FCA, FAS, FOB, CPT, CIP, CFR, CIF, DAP, DPU, DDP**. In chemicals:

- **FOB / CFR / CIF** dominate bulk seaborne (FOB and CIF are sea/inland-waterway only). CIF is the standard for letter-of-credit trades because the seller controls the freight and insurance documents the bank will inspect.
- **FCA** is correct for containerised/ISO-tank cargo (FOB is technically wrong for containers but is used anyway, constantly).
- **DAP / DDP** dominate distributor-to-formulator delivery. Under DDP the seller carries customs clearance and duty in the buyer's country — a heavy lift for chemicals because of import licensing, and rarely offered by non-resident sellers.
- **Payment**: irrevocable documentary **Letter of Credit under UCP 600** for new counterparties and high-risk jurisdictions; banks examine documents **strictly on their face**, so an Incoterm mismatch between the LC, the invoice and the bill of lading is the single most common cause of discrepancy and delayed payment. Established relationships run on **open account** (30/60/90 days) or **documentary collection (D/P, D/A)**. Distributors' working capital is largely this receivable float.
- Document set: commercial invoice, packing list, **bill of lading / airway bill**, certificate of analysis (**CoA** — the batch-specific assay), **safety data sheet (SDS, GHS 16-section format)**, certificate of origin, dangerous goods declaration, and for pharma inputs a **GMP certificate / CEP / DMF reference**.

### 2.4 Packaging, MOQs and lead times

Form factor sets both price and who you can even buy from. Typical practice (industry-standard; treat exact numbers as indicative `[UNVERIFIED]`):

| Form | Typical volume | Who sells it | Typical MOQ | Typical lead time |
|---|---|---|---|---|
| Parcel tanker / chemical vessel | 1,000–5,000 t per parcel | Producer / trader | full parcel | 3–8 weeks + voyage |
| Rail tank car | ~60–90 t | Producer | 1 car | 1–3 weeks domestic |
| Road tanker | 20–30 t | Producer / large distributor | 1 load | 3–10 days domestic |
| **ISO tank container (T-code)** | **17,000–26,000 L** (commonly 21,000–24,000 L) | Producer / trader / distributor | 1 tank | 2–6 weeks incl. ocean leg |
| Flexitank (non-hazardous only) | ~16,000–24,000 L in a 20' box | Trader | 1 unit | 2–5 weeks |
| **IBC** | 1,000 L | Distributor | 1–4 IBCs | days–2 weeks ex-stock |
| **Drum** (UN steel or HDPE) | 200 L / 208 L | Distributor | 1 drum–1 pallet (4) | days ex-stock |
| Pail / carboy | 20–25 L | Distributor / lab supplier | 1 | days |
| Lab bottle | 25 mL–2.5 L | Sigma-Aldrich/Merck, TCI, Thermo, Enamine | 1 | 1 day–8 weeks (custom) |

Custom/large orders of packaging itself run 4–8 weeks. The step from "IBC from a distributor" to "ISO tank from a producer" is typically where unit price drops 20–40% and where the producer starts requiring a supply agreement.

### 2.5 Tank farms, terminals and marine logistics

Independent storage is a separate industry and a good proxy for where chemical trade physically clears:

- **Royal Vopak** (Euronext: VPK), FY2025: revenue **€1,299M**, proportional EBITDA **€1,184M**, net profit **€604M**, **35.5 million cbm** total storage capacity / **20.4 million cbm** proportional, **91% occupancy**. Vopak explicitly flagged *chemical* storage demand as weak in 2025 while gas and industrial terminals were stable — a direct read on the petrochemical downcycle. Expanded Thai Tank Terminal by 160k cbm for **ethane** handling.
- **Odfjell SE** (Oslo): 2025 tank terminal gross revenue **USD 90.2M** (2024: 88.0M); terminals = 12% of group revenue, shipping = 88%.
- **Stolt-Nielsen / Stolt Tankers**: world's largest chemical parcel-tanker fleet, **167 ships**, **>26 million tonnes of cargo per year**; Stolthaven Terminals is the storage arm.

A "parcel tanker" carries dozens of segregated stainless/coated tanks, which is why you can ship 500 t of a specialty and 3,000 t of a commodity on the same hull. This is the physical reason small-lot chemical trade is possible at all.

### 2.6 Hazmat classification — the real gate on any new molecule

Every shipped chemical needs, at minimum: a **UN number**, a **hazard class (1–9)**, a **packing group (I/II/III)**, a **proper shipping name**, and mode-specific rules:

- **IMDG Code** (sea, IMO), **IATA DGR** (air — the strictest; shipper training required, recurrent), **ADR/RID** (European road/rail), **49 CFR Parts 171–180** (US DOT/PHMSA), and India's CMVR/Hazardous Wastes rules.
- **Portable tank instructions (T-codes)** sit in **SDS Section 14** and set the minimum ISO-tank spec: **T11** covers most flammable/toxic/corrosive liquids; **T14** is for highly corrosive and higher-pressure products; T22 for the most aggressive. T-codes are defined in the UN Model Regulations and mirrored in IMDG.
- Common UN numbers you will meet constantly: **UN1005** anhydrous ammonia, **UN1017** chlorine, **UN1230** methanol, **UN1114** benzene, **UN1294** toluene, **UN1090** acetone, **UN1170** ethanol, **UN1789** hydrochloric acid, **UN1830** sulphuric acid (>51%), **UN1824** sodium hydroxide solution, **UN1993** flammable liquid n.o.s.
- UN-rated packaging carries a stamped code (e.g. `1A1/Y1.4/150`): container type, packing-group performance level, specific gravity, test pressure.

**A candidate molecule with no assigned UN number, no SDS and no GHS classification cannot be shipped commercially at all.** Generating a *provisional* hazard classification alongside a proposed synthesis is a genuine and underserved deliverable.

### 2.7 Customs and HS codes

Chemicals live in a handful of HS chapters. This is the join key for all trade data:

| Chapter | Contents | Examples |
|---|---|---|
| 27 | Mineral fuels, oils | 2709 crude; 2710.12 light oils/naphtha; 2711 petroleum gases (2711.14 ethylene/propylene/butadiene/butylene) |
| 28 | Inorganic chemicals | 2801.10 chlorine; 2807 sulphuric acid; 2814.10 anhydrous ammonia; 2815.11/12 sodium hydroxide |
| 29 | Organic chemicals | 2901.21 ethylene; 2901.22 propene; 2901.24 butadiene; 2902.20 benzene; 2902.30 toluene; 2902.4x xylenes; 2905.11 methanol; 2905.31 ethylene glycol; 2914.11 acetone; 2917.36 terephthalic acid; **2933/2934 heterocyclics — where most APIs and agro intermediates sit** |
| 30 | Pharmaceutical products | 3003/3004 formulations |
| 32, 34, 38 | Dyes, surfactants, miscellaneous chemical products | 3808 pesticides; 3824 prepared binders/chemical preparations n.o.s. |
| 39 | Plastics in primary forms | 3901 PE; 3902 PP; 3907 polyesters/polycarbonates |

National extensions: **ITC-HS 8-digit (India)**, **HTSUS 10-digit (US)**, **CN8 (EU Combined Nomenclature)**. Beyond HS, chemicals are additionally gated by: **EU REACH** (registration required to place >1 t/yr on the EU market), **US TSCA** inventory/PMN, **K-REACH**, **China MEE new chemical substance notification**, India's **BIS/CIB&RC** and **NDPS/precursor controls**, and **CWC scheduled chemicals**.

**REACH cost as of 5 November 2025** (Regulation 2025/2067 raised fees ~19.5%): 1–10 t band ≈ **€2,078** individual / **€1,558** joint submission; >1,000 t band **>€40,000** individual, before consortium/testing costs (which dwarf the fee). SME reductions were held flat.

---

## 3. The distributor layer

### 3.1 Who they are

Global chemical distribution market ≈ **$297–323 billion in 2025** (third-party estimates; GMInsights puts it at $322.6bn) — so the market leader holds only ~5%. It is genuinely fragmented.

| Distributor | Ownership | FY2025 revenue | Gross profit | EBITA | Market cap |
|---|---|---|---|---|---|
| **Brenntag SE** (XETRA: BNR) | listed | **€15.2bn** | €3.8bn op. gross profit (25.0%) | €929M op. EBITA (−12.6% y/y); op. EBITDA €1.29bn; FCF €941M | ~€6–7bn `[UNVERIFIED]` |
| — Brenntag *Essentials* | | €10.4bn | €2.73bn | €659M EBITA | |
| — Brenntag *Specialties* | | €4.8bn | €1.10bn | €387M EBITA | |
| **Univar Solutions** | Apollo (take-private, $8.1bn EV, closed Aug 2023) | ~$11.5bn (2023) | — | — | private |
| **Tricon** (Houston) | private | ~$10.6bn (2023) `[wide range in secondary sources: $10–13bn]` | — | — | private |
| **Nagase & Co.** (TSE: 8012) | listed | >¥1 trillion (FY ended Mar 2025) ≈ $6.7bn | — | — | listed, Japan |
| **HELM AG** (Hamburg) | family-owned | €5.8bn (2024) `[secondary]` | — | — | private |
| **IMCD N.V.** (Euronext: IMCD) | listed | **€4,779M** | €1,194M (25.0% of revenue; company also cites "22.5% gross profit margin" on a different base) | €498M operating EBITA (−3% cc); FCF €465M; DPS €1.81 | **~€5.8bn** |
| **Azelis** (Euronext: AZE) | listed | **€4.1bn** (+1.3% cc) | €968M (**23.6%**) | — | listed |
| **Ravago** (Belgium) | family-owned | ~$4bn `[UNVERIFIED — secondary sources conflict badly]` | — | — | private |
| **Barentz** (Netherlands) | Cinven-backed | €2.28bn / ~$2.7bn `[secondary]` | — | — | private |
| **Biesterfeld SE** (Hamburg) | family-owned | **€1.29bn** (FY2024) | — | — | private |
| Nexeo | **absorbed into Univar (2019)** — no longer independent | | | | |

Brenntag operational scale (as of its 2025 report): **~17,300 employees, ~600 sites, >70 countries, >10,000 products, ~160,000 customers.**

### 3.2 Why a distributor exists at all

Producers run world-scale plants. A single 800 kt/yr cracker complex cannot economically invoice, credit-check, deliver, and technically support 160,000 customers ordering 200 kg at a time. The distributor solves five specific problems:

1. **Lot-size transformation** — buys bulk/ISO tank, sells drums and IBCs. This is the core arbitrage.
2. **Route density** — one truck serving thirty customers with multiple product lines beats thirty producer deliveries. Distributors demonstrably lower total system cost through territory density and multi-line routes.
3. **Credit and working capital** — the distributor carries the receivable and the inventory, not the producer.
4. **Regulatory and compliance carriage** — SDS authoring/localisation, GHS labelling, REACH-only-representative services, hazmat licensing, waste take-back. ICTA (the international chemical trade association) now cites regulatory compliance support as one of the most-quoted reasons to outsource procurement.
5. **Value-added handling** — blending, formulating, repackaging, relabelling, and *technical/applications service* (this is what separates "Specialties" from "Essentials" and why Specialties earns a much better EBITA-to-gross-profit conversion: **35.2%** vs **24.1%** at Brenntag in 2025).

### 3.3 Margin structure — read the numbers, not the marketing

The industry does **not** manage to revenue. It manages to **gross profit** and to **EBITA conversion (EBITA ÷ gross profit)**:

| | Gross margin | EBITA/revenue | **EBITA ÷ gross profit** |
|---|---|---|---|
| Brenntag Essentials 2025 | 26.3% | 6.3% | 24.1% |
| Brenntag Specialties 2025 | 22.9% | 8.1% | 35.2% |
| Brenntag Group 2025 | 25.0% | 6.1% | 24.4% |
| IMCD 2025 | ~25.0% | 10.4% | 41.7% |
| Azelis 2025 | 23.6% | — | — |

IMCD's ~42% conversion versus Brenntag's ~24% is the entire strategic story of the sector: **pure specialty/ingredients distribution with technical selling converts far more gross profit into operating profit than bulk logistics does.** Everyone is trying to become IMCD.

### 3.4 What a "distribution agreement" actually means

A distribution agreement is a contract between a **principal** (the producer) and the distributor covering:

- **Products and territory**, often **exclusive** by (product × territory × market segment) — e.g. "BASF's XYZ polymer, personal care segment, India". Exclusivity is the distributor's core asset; the top houses compete to hold exclusive rights from top principals.
- **Title and risk**: the distributor **buys and resells for its own account** (unlike an agent, who earns commission). It owns the inventory, sets the resale price, and carries the credit risk.
- **Volume/revenue targets with penalties**, minimum purchase commitments, and information-transparency clauses (the distributor must report end-customer data back to the principal — the key point of tension).
- **Term and termination** — typically 1–3 years auto-renewing, with notice periods; European agency/distribution law can create termination indemnity obligations.
- **Responsible Care / product stewardship obligations**, downstream-user REACH obligations, and audit rights.

For a producer, granting distribution = giving up direct customer relationships in exchange for reach and working capital. For DeepRealm this matters because **the distributor, not the producer, holds the ground-truth data on who actually buys what at small scale.**

---

## 4. Trade data — the harvestable layer

This is the closest thing that exists to a public ledger of the physical chemical economy. Two tiers: **aggregate statistics** (free, official, HS-level) and **shipment-level manifest data** (who shipped what to whom — mostly commercial, sourced from customs manifests).

| Source | URL | Access / cost | What it exposes | Rate limits / mechanics |
|---|---|---|---|---|
| **UN Comtrade** | comtradeplus.un.org · comtradedeveloper.un.org · uncomtrade.org/docs | Free tier; Premium Individual / Institutional Pro / Trial. Third-party quote for institutional: **$6k–12k/yr** `[UNVERIFIED]` | Reporter, partner, HS code (HS/H0–H5, SITC S3), flow, netweight, qty, trade value USD. Annual + monthly, ~200 reporters | **No token: unlimited calls/day, 500 records/call.** **Free token: 500 calls/day, 100,000 records/call.** Endpoints: `public/v1/preview`, `data/v1/get`, `data/v1/getTariffline`, `bulk/v1/get` (premium). `?subscription-key=`. JSON/CSV/TXT |
| **US Census International Trade API** | api.census.gov/data/timeseries/intltrade/imports/hs and `/exports/hs` | **Free**, API key required | HS 2–10 digit, country, district, port, general vs consumption imports, value by vessel/air, YTD. Jan 2010–present, monthly | Key mandatory; rate limits not published. Also NAICS/SITC/end-use/ATP endpoints |
| **USITC DataWeb** | dataweb.usitc.gov | **Free** account + API key; **key valid 6 months, no auto-refresh** | HTS 10-digit US imports/exports, customs value, duties, districts, partners; long history | Query API documented at usitc.gov/sites/default/files/applications/dataweb/api/ |
| **Eurostat Comext** | ec.europa.eu/eurostat (Easy Comext; bulk download facility) | **Free** | **CN8** (8-digit) intra- and extra-EU trade, monthly + annual, from **January 1988** | Bulk CSV files by month/year. **Not served over the standard SDMX API** — use the bulk facility or the `comRex` wrapper. "Comext Analytical" needs a login |
| **India — TRADESTAT / DGCIS (official)** | tradestat.commerce.gov.in · dgciskol.gov.in · dashboard.commerce.gov.in | Aggregate free; **detailed data paid: INR 1.00 per record/row**; **annual bulk (all commodities × all countries × all ports, month-wise): INR 350,000/yr Indian users, USD 7,500/yr foreign users**; **60% discount for Indian academic/research institutions** on IP-recognition subscription with a non-commercial undertaking. Free only for Govt ministries, RBI, Indian embassies, UN bodies — plus principal-commodity data for the past 24 months free to private users | ITC-HS **2/4/6/8-digit**, commodity × country × port, region-wise, chapter-wise; **state-wise exports since 2018-19**, **district-wise top-10 commodities since 2021-22**; monthly + annual | Web UI (EIDB/MEIDB/FTPA/FTSPCC). **No documented official public developer API** — third-party wrappers exist. Data available 2017-18 → current |
| **India — data.gov.in (OGD)** | data.gov.in | **Free**, free API key | DGFT datasets among the most-pulled; JSON/CSV resource APIs | Standard OGD resource API pattern |
| **India — ICEGATE** | icegate.gov.in | Free (transactional) | Shipping-bill / bill-of-entry **status** by IEC or SB number; statistics & reports section | Per-document lookup, not bulk. Useful for validation, not harvesting |
| **Volza** | volza.com | Paid subscription | Shipment-level: HS code, product description, shipment date, quantity, unit price, origin/destination country and **port**, **importer and supplier names**, decision-maker contacts. **79.97M India BoL shipments (65.20M import, 14.77M export)**; 90+ countries plus mirror data for 119+; daily updates | Web + export; API on enterprise plans |
| **Export Genius / Seair / Zauba** | exportgenius.in · seair.co.in · zauba.com | Paid (Zauba has a partly-open front end) | Indian bill-of-entry / shipping-bill records: BoE date, HS code, product description, importer, port, quantity, value | Zauba is the cleanest semi-public Indian customs shipment source; scrapable (Apify actors exist) |
| **Panjiva (S&P Global), ImportGenius, Datamyne (Descartes), ImportYeti** | panjiva.com · importgenius.com · datamyne.com · importyeti.com | Paid (Datamyne offers pay-as-you-go; ImportYeti has a free tier) | **US CBP vessel manifest data obtained under FOIA (1966) / Tariff Act**: consignee (importer), shipper/consignor, cargo description, ports of lading and discharge, carrier, container count, weight | **Critical gotcha: importers/shippers can file a confidentiality request with CBP — valid 2 years, renewable — which suppresses their name.** Coverage is therefore systematically incomplete and biased against the most sensitive shippers |

### 4.1 Non-trade sources worth wiring into the same graph

| Source | Access | Value |
|---|---|---|
| **EIA Open Data API v2** (eia.gov/opendata) | Free API key | Crude, naphtha, propane, **ethane**, natural gas spot and weekly series. **5,000 rows per response cap** (300 for XML); throttled per second/hour with auto-suspension and cooldown |
| **PubChem PUG-REST** (pubchem.ncbi.nlm.nih.gov/docs/pug-rest) | Free, **no key** | 115M+ compounds, 300M+ substances, 1.5M+ bioassays; names, CIDs, InChI, SMILES, properties, and **vendor/source cross-links**. **Limits: ≤5 requests/sec and ≤400 requests/min** |
| **ChemSpider (RSC)** | API key required; **1,000 calls/month** on the preview tier | 67M+ structures, physical properties, spectra, **supplier links** |
| **ZINC-22** (cartblanche22.docking.org) | Free | **54.9 billion purchasable compounds as of Nov 2025**: Enamine REAL (~34bn+ and growing), WuXi GalaXi 2.5bn, Mcule Ultimate 128M, ZINC20 in-stock 4M. Similarity/substructure/pattern search |
| **Enamine building blocks catalog** | Free browse | **2,692,638 building blocks, ~300,000 in stock** — the practical definition of "commercially available starting material" |
| **ECHA / REACH registered substances** | Free | Registered substances, tonnage bands, registrants — a direct read on *who makes what, at what scale, in Europe* |

### 4.2 Pipeline architecture notes (reusing the OpenAlex harvester patterns)

The OpenAlex/PubMed pipeline already built at DeepRealm maps almost one-to-one:

- **Rate-limiting**: PubChem needs a token bucket at 5 rps / 400 rpm; Comtrade at 500 calls/day per token (rotate multiple free tokens legitimately obtained, or buy premium); Census/EIA need per-key backoff on 429/auto-suspension.
- **Bulk-first**: Eurostat Comext and Comtrade premium both offer **bulk file download** — always prefer bulk over per-query for backfill, then use the query APIs only for incremental monthly deltas.
- **Dedup/entity resolution** is the hard part and the moat: company names in customs manifests are filthy ("RELIANCE INDS LTD", "RELIANCE INDUSTRIES LIMITED, JAMNAGAR"). The researcher-dedup logic transfers directly. Anchor on **IEC (India)**, **DUNS**, **LEI**, **GSTIN**, and **VAT number** where present.
- **Join keys across the whole graph**: `CAS RN ↔ InChIKey ↔ HS/ITC-HS/CN8/HTSUS code ↔ UN number ↔ EC number ↔ company identifier`. Building and maintaining **that crosswalk table** is arguably a product in itself — there is no good free public version of CAS↔HS.
- **Licensing caution**: UN Comtrade data is UN-licensed with attribution and redistribution restrictions; DGCIS bulk data carries an explicit non-commercial undertaking on the discounted academic tier; Volza/Panjiva contracts prohibit redistribution. Scraping Zauba/ChemicalBook-class sites is a ToS question, not a copyright-free zone. Design the pipeline so licensed and open data are stored in separately-flagged tables from day one.

---

## 5. What this means for DeepRealm

1. **Feasibility scoring beats candidate generation.** Anyone can enumerate molecules. Very few can say: *this route's three starting materials are in Enamine's in-stock 300k, cost $X/kg at 1 kg and $Y/kg at 100 kg, ship as UN1993 PG II, are made by four suppliers in Gujarat, and India imported 42,000 t of the key intermediate from China last year at an average unit value of $3.10/kg.* That composite answer requires exactly the sources catalogued above.
2. **Unit-value arbitrage is visible in the free data.** Comtrade/TRADESTAT give quantity *and* value per HS line, so you can compute implied $/kg by origin-destination pair and time. That is a free, legal, global price signal for thousands of chemicals — a poor man's ICIS, and a genuine differentiator against anyone paying $100k/yr for a PRA feed they cannot query programmatically.
3. **Import-substitution is the Indian wedge.** ~44% of India's organic chemical imports and ~70% of bulk drugs come from China. A pipeline that ranks HS lines by (import value × China concentration × domestic capability gap) produces a defensible, government-fundable target list of molecules India *should* be making. That list is the demand side of a candidate+route engine.
4. **Hazard/regulatory classification is a first-class output.** A proposed molecule with no GHS classification, no UN number and no REACH/TSCA path cannot be commercialised. Generating provisional classification and a registration cost estimate (REACH 1–10 t = €1,558 joint; >1,000 t = >€40,000 plus testing) alongside the route turns a simulation into a business case.
5. **Sell to the distributor layer, not only the producer.** IMCD converts ~42% of gross profit to EBITA on technical selling. Distributors' "innovation/technical service" arms are actively looking for differentiated products and are far easier to reach than a BASF R&D gatekeeper — and they hold the small-lot demand data nobody else has.

---

## Sources

**Distributors and producers**
- Brenntag FY2025 results — https://corporate.brenntag.com/en/media/news/brenntag-reports-fullyear-2025-financial-results.html
- Brenntag about/scale — https://corporate.brenntag.com/en/about/
- Brenntag Annual Report 2025 — https://annualreport.brenntag.com/en/
- IMCD FY2025 (EBITA €498M) — https://www.globenewswire.com/news-release/2026/02/18/3239914/0/en/imcd-reports-ebita-of-eur-498-million-in-2025.html
- IMCD market cap — https://stockanalysis.com/quote/ams/IMCD/market-cap/
- Azelis FY2025 — https://www.azelis.com/en/news/full-year-2025-results-azelis-delivers-strong-cash-flow-growth-challenging-markets
- Univar/Apollo $8.1bn — https://ir.apollo.com/news-events/press-releases/detail/434/univar-solutions-to-be-acquired-by-apollo-funds-for-8-1
- HELM AG Impact Report 2024 — https://www.helmag.com/fileadmin/helmag/01_02_Werte_und_Verantwortung/01_02_02_Impact_Report/HELM_Impact_Report_2024.pdf
- Biesterfeld SE group — https://www.biesterfeld.com/en/se/group/
- ICTA on chemical distribution — https://icta-chem.org/about/chemical-distribution/
- Safic-Alcan, how distributors add value — https://www.safic-alcan.com/en-us/industry-articles/chemical-distributor-add-value/
- Simon-Kucher, distributor strategy — https://www.simon-kucher.com/en/insights/distributor-strategy-fundamental-success-chemicals-industry
- Chemical distribution market size — https://www.gminsights.com/industry-analysis/chemical-distribution-market
- C&EN Global Top 50 chemical firms 2026 — https://cen.acs.org/business/finance/CENs-Global-Top-50-2026/104/web/2026/07

**Feedstock, crackers, building blocks**
- Wood Mackenzie, global steam cracker closure threat — https://www.woodmac.com/news/opinion/quantifying-the-steam-cracker-closure-threat/ and https://www.woodmac.com/press-releases/global-ethylene-closure/
- Argus, Steam Cracker Outlook 2025 — https://www.argusmedia.com/en/news-and-insights/market-insight-papers/steam-cracker-outlook-2025
- Methanex Investor Presentation Oct 2025 — https://www.methanex.com/wp-content/uploads/MEOH-Investor-Presentation-Oct-2025.pdf
- Methanex 2025 Annual Report — https://www.methanex.com/wp-content/uploads/2025-Annual-Report.pdf
- Thunder Said Energy, chlor-alkali economics — https://thundersaidenergy.com/downloads/chlor-alkali-process-the-economics/
- CHEManager, chlor-alkali — https://www.chemanager-online.com/en/news/chlor-alkali-strives-stay-competitive
- Honeywell UOP naphtha-to-ethane/propane — https://ess.honeywell.com/content/dam/ess/en/documents/document-lists/uop/events/metech/Honeywell-UOP-NEP-brochure.pdf
- Oxford Institute for Energy Studies, US NGLs and cracker substitution — https://www.oxfordenergy.org/wpcms/wp-content/uploads/2014/09/US-NGLs-Production-and-Steam-Cracker-Substitution.pdf
- Reliance FY2024-25 annual report — https://www.ril.com/ar2024-25/reliance-at-a-glance.html ; 4Q FY25 analyst presentation — https://www.ril.com/sites/default/files/2025-04/RIL_4Q_FY25_Analyst_Presentation_25Apr25.pdf
- IEA, Indian Oil Market Outlook to 2030 — https://iea.blob.core.windows.net/assets/c0c21f22-8159-4f0c-bf42-c5bd3a9b360c/IndianOilMarket-Outlookto2030.pdf
- Oil & Gas Journal, IOCL Panipat cracker — https://www.ogj.com/refining-processing/refining/article/17267088/indian-oil-dedicates-panipat-naphtha-cracker
- Hydrocarbon Processing, GAIL ethane cracker — https://www.hydrocarbonprocessing.com/news/2024/05/gail-to-invest-6-b-in-new-ethane-cracker-in-india/
- SRF on Screener — https://www.screener.in/company/SRF/consolidated/ ; Aarti Industries — https://www.screener.in/company/AARTIIND/consolidated/ ; Deepak Nitrite — https://www.screener.in/company/DEEPAKNTR/consolidated/
- GTRI on India-China industrial dependence — https://www.business-standard.com/economy/news/china-supplies-over-30-of-industrial-goods-overdependence-critical-gtri-126042800598_1.html

**Bio and recycled routes**
- Braskem I'm green — https://www.braskem.com.br/imgreen/home-en ; capacity expansion — https://www.braskem.com.br/usa/news-detail/braskem-expands-its-biopolymer-production-by-30-following-an-investment-of-us-87-million
- ICIS mixed plastic waste and pyrolysis oil — https://www.icis.com/explore/commodities/chemicals/mixed-plastic-waste-and-pyrolysis-oil/
- Digital Refining, chemical recycling to drop-in naphtha — https://www.digitalrefining.com/article/1003379/chemical-recycling-at-scale-for-high-quality-drop-in-naphtha-production
- BASF, advancing chemical recycling — https://chemical-catalysts-and-adsorbents.basf.com/dam/jcr:19586181-d078-467b-964b-f169eb8203f6/basf/chemical-catalysts-and-adsorbents/Adsorbents/Advancing-Chemical-Recycling-Refinery-and-Petrochemicals-Paper.pdf

**Pricing, PRAs, contracts**
- ICIS IPEX methodology — https://www.icis.com/explore/about/methodology/ipex-methodology/
- ICIS pricing services — https://www.icis.com/explore/services/pricing/ ; benchmarks — https://www.icis.com/explore/about/benchmarks/
- ICIS, Europe contract vs spot disconnect — https://www.icis.com/explore/resources/news/2023/07/10/10903877/europe-s-growing-disconnect-between-contract-and-spot-prices/
- Argus, European March ethylene contract price — https://www.argusmedia.com/en/news-and-insights/latest-market-news/2544657-european-march-ethylene-contract-price-agreed-higher
- Tecnon OrbiChem ChemExpert / ChemFocus — https://www.orbichem.com/solutions/global-chemical-data and https://www.orbichem.com/solutions/chemical-analytics
- OPIS Chemical Market Analytics, World Analysis chlor-alkali — https://chemicalmarketanalytics.com/products/wa-chlor-alkali/
- ChemAnalyst — https://www.chemanalyst.com/
- ICE Developer Portal: ICIS — https://developer.ice.com/fixed-income-data-services/catalog/icis ; Argus — https://developer.ice.com/fixed-income-data-services/catalog/argus

**Logistics, packaging, hazmat, Incoterms**
- Royal Vopak FY2025 record results — https://www.vopak.com/newsroom/news/vopak-reports-record-financial-results-2025-and-announces-shareholder-distributions
- Vopak Q3 2025 analyst presentation — https://www.vopak.com/system/files/Q3%202025%20Analyst%20presentation.pdf
- Odfjell Annual Report 2025, board report — https://annual2025.odfjell.com/reports/board-of-directors-report
- Stolt Tankers — https://www.stolt-nielsen.com/our-businesses/stolt-tankers/
- ISO tank T-codes (T11/T14/T22) — https://www.bolt-tanks.com/knowledge-hub/blog/understanding-the-difference-between-t11-and-t14-un-portable-t-code-tanks-iso-tanks and https://www.deccantrans.com/blog/the-different-types-of-iso-tanks-t11-t14-t22-explained
- IMDG-compliant ISO tank shipping — https://totalconnection.com/service-pages/iso-tank-shipping
- ICC Academy, Incoterms 2020 DAP vs DDP — https://academy.iccwbo.org/incoterms/article/incoterms-2020-dap-or-ddp/
- US ITA, Know Your Incoterms — https://www.trade.gov/know-your-incoterms
- Incoterms and letters of credit (UCP 600) — https://www.globalior.com/incoterms-and-letters-of-credit-which-terms-work-and-which-create-documentary-problems/

**Regulatory**
- EU REACH fee increase (Reg. 2025/2067, +19.5% from 5 Nov 2025) — https://en.reach24h.com/news/industry-news/chemical/eu-reach-registration-fee-increase-and-sme-verification-changes
- REACH registration cost guide — https://en.reach24h.com/news/insights/chemical/eu-reach-registration-cost

**Trade and chemistry data sources**
- UN Comtrade help centre, API — https://uncomtrade.org/docs/un-comtrade-api/ ; developer portal — https://comtradedeveloper.un.org/ ; platform — https://comtradeplus.un.org/
- UN Comtrade API python package — https://github.com/uncomtrade/comtradeapicall
- US Census international trade API — https://www.census.gov/data/developers/data-sets/international-trade.html ; guide PDF — https://www.census.gov/foreign-trade/reference/guides/Guide_to_International_Trade_Datasets.pdf
- USITC DataWeb API user guide — https://www.usitc.gov/sites/default/files/applications/dataweb/api/dataweb_query_api.html ; sign-in — https://dataweb.usitc.gov/sign-in
- Eurostat ITG detailed data metadata — https://ec.europa.eu/eurostat/cache/metadata/en/ext_go_detail_sims.htm ; datasets — https://ec.europa.eu/eurostat/web/international-trade-in-goods/database ; EUI guide to Comext — https://eui.libguides.com/az/comext-intra-and-extra-eu-trade-data ; comRex wrapper — https://github.com/datapumpernickel/comRex
- **DGFT, "Type of Trade Data available on different sources"** (the authoritative statement of Indian trade-data tiers and DGCIS pricing) — https://content.dgft.gov.in/Website/TTDA.pdf
- TRADESTAT — https://tradestat.commerce.gov.in/ ; DGFT trade statistics — https://www.dgft.gov.in/CP/?opt=trade-statistics ; Commerce dashboard — https://dashboard.commerce.gov.in/commercedashboard.aspx ; DGCIS portal — https://www.dgciskol.gov.in
- data.gov.in DGFT datasets — https://www.data.gov.in/ministrydepartment/Directorate%20General%20of%20Foreign%20Trade%20(DGFT)
- ICEGATE statistics & reports — https://www.icegate.gov.in/services/statistics-reports
- Volza India trade data — https://www.volza.com/global-trade-data/india-export-import-trade-data/ ; bill of lading database — https://www.volza.com/bill-of-lading-database/
- Seair DGFT import data — https://www.seair.co.in/dgft-import-data.aspx
- Federal Reserve FEDS paper, "Bill of Lading Data in International Trade Research" (how manifest data is built and its biases) — https://www.federalreserve.gov/econres/feds/files/2021066pap.pdf
- CBP manifest confidentiality requests — https://customsandinternationaltradelaw.com/2013/04/15/do-you-keep-your-manifest-information-confidential/
- EIA Open Data API documentation — https://www.eia.gov/opendata/documentation.php ; API v2.1.0 PDF — https://www.eia.gov/opendata/documentation/APIv2.1.0.pdf
- PubChem PUG-REST — https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest ; programmatic access — https://pubchem.ncbi.nlm.nih.gov/docs/programmatic-access
- ChemSpider API (ChemSpiPy docs) — https://chemspipy.readthedocs.io/en/latest/api.html
- ZINC-22 paper — https://pubs.acs.org/doi/10.1021/acs.jcim.2c01253 ; CartBlanche — https://cartblanche22.docking.org
- Enamine building blocks catalog — https://enamine.net/building-blocks/building-blocks-catalog ; REAL compounds — https://enamine.net/compound-collections/real-compounds
