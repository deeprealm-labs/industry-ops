# 01 — HOW THE INDUSTRY OPERATES

**The operating map: chemicals, advanced materials and pharma as one connected system.**
Synthesised from 14 sector dossiers under `/home/mk/deeprealm/industry-ops/research/industry/`.
As-of **2026-09-11**. Financials are FY2025 unless stated. Market caps are a single aggregator
snapshot dated 2026-09-11 with **no as-of stamp on the source page** — use them for rank ordering,
not valuation. FX used: €1≈$1.16, CHF1≈$1.25, ¥150/$, RMB6.92/$, SAR3.75/$ (peg), ₩1,400/$,
₹88/$. Anything not traceable to a primary or first-tier source is marked **[UNVERIFIED]**.

---

## 0. The answer in one paragraph

These three sectors are not discovery businesses. They are **capacity-utilisation, qualification and
documentation businesses** that happen to be made of molecules. A chemical major spends 1.9–3.3% of
sales on R&D, and ~40% of that goes to *process development* — cheaper, safer, higher-yield routes to
molecules that already sell — while 87% of the total budget sits inside operating divisions doing
customer-specific application work (BASF's own disclosure). A materials supplier's moat is a 2–5 year
fab qualification or a 10-year aerospace design-allowables campaign, not a composition. A pharma
company runs a work-in-progress arithmetic that requires ~24 target-to-hit projects per launch and
therefore in-licenses rather than discovers: 15 of the top 20 rely predominantly on external
innovation. In every one of the three, the scarce, monetisable artefact is the same thing — **a
complete, costed, sourced, hazard-classified, change-controlled process package that a specific
plant can execute inside a specific scheduled window.** Everything upstream of that (the candidate,
the binding energy, the formation enthalpy) is cheap, crowded, and getting cheaper.

---

## 1. The value chain, drawn

```
  A. SUBSURFACE / FEEDSTOCK             B. FIRST-TIER BUILDING BLOCKS
  ┌────────────────────────────┐        ┌─────────────────────────────────────────────┐
  │ Natural gas / NGL (ethane) │        │ ETHYLENE   PROPYLENE   BUTADIENE            │
  │ Crude ▶ refinery ▶ NAPHTHA │        │ BENZENE / TOLUENE / XYLENES (BTX)           │
  │ Natural gas ▶ syngas (SMR) │        │ METHANOL   AMMONIA                          │
  │ Coal ▶ syngas  (China CTO) │        │ CHLORINE + CAUSTIC  (fixed 1 : 1.1)         │
  │ Ore / brine / REE / PGM    │        │ Li, Co, Ni, Ga, graphite, Pt-group          │
  │ Biomass, pyrolysis oil     │        │ (bio & recycled = mass-balance CERTIFICATE, │
  └────────────────────────────┘        │  not a different molecule)                  │
                                        └─────────────────────────────────────────────┘

        Feed choice fixes the SLATE, not just the cost:  ethane ▶ ~80% ethylene and
        little else;   naphtha ▶ 26-35% C2, 12-20% C3, ~5% butadiene, plus aromatics.
                                        │
                                        ▼
  C. COMMODITY INTERMEDIATES                   D. FINE / SPECIALTY INTERMEDIATES
  ┌───────────────────────────────────────┐    ┌──────────────────────────────────────────┐
  │ EO/EG · cumene ▶ phenol/acetone ▶ BPA │    │ nitro-chloro-benzenes · fluorinated      │
  │ acrylonitrile · PTA · aniline         │    │ intermediates · heterocycles · chiral    │
  │ nitrobenzene · MDI/TDI · polyols      │    │ building blocks · catalyst ligands       │
  └───────────────────────────────────────┘    │ (Aarti, SRF, Deepak Nitrite, Navin, TCI) │
                                               └──────────────────────────────────────────┘
                      │                                              │
                      ▼                                              ▼
  E. FORMULATED / QUALIFIED PRODUCT       F. REGULATED ACTIVES
  ┌───────────────────────────────────┐   ┌───────────────────────────────────────┐
  │ coatings · adhesives · additives  │   │ API / drug product — GMP boundary set │
  │ electronic chemicals (ppt-grade)  │   │ by the ICH Q11 Regulatory Starting    │
  │ cathode / anode · superalloys     │   │ Material.  Agrochemical AI.           │
  │ surfactants · flavour & fragrance │   └───────────────────────────────────────┘
  └───────────────────────────────────┘
                    │                                         │
                    └────────────────────┬────────────────────┘
                                         │
   ┌───────────── DIRECT, top-20 accounts ─────────────┐  ┌── DISTRIBUTOR, long tail ───┐
   │ consignment / VMI stock · take-or-pay · 10-20 yr  │  │ lot-size transformation,    │
   │ gas contracts · design-in only after a 2-5 yr     │  │ credit float, SDS + REACH   │
   │ qualification, then locked by change control      │  │ carriage, applications lab. │
   └───────────────────────┬───────────────────────────┘  │ ~25% of delivered price is  │
                           │                              │ channel margin              │
                           │        ┌─────────────────────┴─────────────────────────────┘
                           ▼        ▼
              G. OEM · FORMULATOR · FAB · HOSPITAL · FARMER

  ═════════════ CROSS-CUTTING SERVICE AND CONTROL LAYERS ═════════════
   CRO / CDMO, $80-100bn/yr [UNVERIFIED total]  ·  reagent catalog + make-on-demand
   instrument & consumable razor/blade  ·  ELN / LIMS / CDS record layer under
   21 CFR Part 11  ·  price reporting agencies (ICIS, Argus, Platts) whose
   assessments ARE the contract settlement reference  ·  tank farms, parcel tankers,
   ISO tanks  ·  regulators: ECHA, EPA, FDA, EMA, CDSCO
```

**The gate ladder that any candidate must survive**, and the fact that almost all cost and calendar
sit on the right-hand side:

```
 idea ─▶ candidate ─▶ route ─▶ safety ─▶ kilo ─▶ pilot ─▶ PPQ/qual ─▶ spec-in ─▶ ship
  │        │           │        │         │       │        │           │
  │        │           │        │         │       │        │           └ 2–5 yr fab qual;
  │        │           │        │         │       │        │             9–18 mo AEC-Q on
  │        │           │        │         │       │        │             3 production lots;
  │        │           │        │         │       │        │             up to 10 yr + $2–10M
  │        │           │        │         │       │        │             for an aero alloy
  │        │           │        │         │       │        └ 3 consecutive GMP runs
  │        │           │        │         │       └ 6–12 wk/campaign, 100–2,000 L
  │        │           │        │         └ 4–8 wk/campaign, 20–100 L, often cGMP
  │        │           │        └ DSC + RC1 + ARC. No competent org scales past ~1 kg without it
  │        │           └ 2–6 months route scouting, 5–30 routes enumerated, 2–4 taken to bench
  │        └ this is where every AI/simulation vendor currently stops
  └ cheap, crowded, commoditised by Meta/Microsoft/Google open releases
```

---

## 2. Who the real players are

### 2.1 Chemical majors — the tonnage and integration layer

| Company | Mkt cap | FY2025 revenue | Margin | R&D | R&D % | Staff |
|---|---|---|---|---|---|---|
| Linde | $212.6bn | $33,986m | 29.8% adj op | n.d. **[UNVERIFIED]** | — | 65,177 |
| Air Liquide | $123.7bn | €26.94bn | 20.7% op | **[UNVERIFIED]** | — | 63,030 |
| Shin-Etsu | $67.8bn | ¥2,573.9bn (~$17.2bn) | 24.7% op | **[UNVERIFIED]** | — | — |
| Air Products | $65.4bn | $12.0bn (FYE Sep-25) | **42.2% adj EBITDA** | **[UNVERIFIED]** | — | ~23,000 |
| BASF | $53.4bn | €59.7bn (~$69.3bn) | 11.0% EBITDA bsi | €1,995m | **3.34%** | ~112,000 (9,000 R&D) |
| SABIC | $39.8bn | SAR116.5bn ($31.1bn) | 3.7% EBIT | **[UNVERIFIED]** | — | >28,000 |
| Wanhua | $36.0bn | RMB203.2bn (~$29.4bn) +11.6% | — | rising, amt **[UNVERIFIED]** | — | — |
| PPG | $23.2bn | $15.9bn | ~19% segment | $423m | 2.66% | — |
| Dow | $21.5bn | $40.0bn | **8.1%** | $752m (2024: $810m) | **1.88%** | ~34,600 |
| LyondellBasell | $20.8bn | $30,153m | 3.7% (8.4% ex-items) | **[UNVERIFIED]** | — | ~19,000 |
| DuPont (post-Qnity) | $17.2bn | $6.8bn | 24.0% | $531m (FY24 basis) | ~7.8% | ~15,000 |
| Covestro | $14.5bn | €12.9bn −8.7% | 5.7% | €342m −12.8% | 2.65% | ~17,500 |
| Sherwin-Williams | — | $23.57bn | 19.6% adj EBITDA | n.d. | — | — |
| Evonik | — | €14.1bn −7% | 13.3% | ~€430m *(est.)* | ~3.0% | ~31,000 |
| Sinopec | — | RMB2.78tn (~$402bn) | **chemicals segment: operating LOSS** | — | — | — |
| Ineos (private) | — | ~$55bn **[UNVERIFIED period]** | IGH loss £124.4m | — | — | >25,000 |
| Clariant | — | CHF3.915bn | **17.8%** (+180bp, 3rd yr) | ~CHF117m | ~3% | — |
| Arkema | — | ~€9.06bn *(computed)* | 13.8% | **raised in 2025** | — | — |
| Huntsman | — | $5,683m | **4.8%** | — | — | — |
| Celanese | — | $9.5bn | 20% op EBITDA / GAAP op loss $(786)m | — | — | — |

### 2.2 Distributors — the channel (global market ~$297–323bn; leader ~5% share)

| Distributor | FY2025 revenue | Gross margin | EBITA ÷ gross profit |
|---|---|---|---|
| **Brenntag** (Essentials + Specialties) | €15.2bn | 25.0% | **24.4%** |
| — Essentials | €10.4bn | 26.3% | 24.1% |
| — Specialties | €4.8bn | 22.9% | **35.2%** |
| Univar Solutions (Apollo, $8.1bn EV) | ~$11.5bn (2023) | — | — |
| Tricon | ~$10.6bn (2023) | — | — |
| Nagase | >¥1tn (~$6.7bn) | — | — |
| HELM AG | €5.8bn (2024) | — | — |
| **IMCD** | €4,779m | ~25.0% | **41.7%** |
| Azelis | €4.1bn | 23.6% | — |
| Barentz / Biesterfeld | €2.28bn / €1.29bn | — | — |

IMCD's ~42% conversion vs Brenntag's ~24% *is* the sector's strategic story: technical selling
converts far more gross profit into operating profit than bulk logistics. Everyone is trying to
become IMCD.

### 2.3 Advanced materials — where purity and qualification are the product

| Company | Mkt cap | Revenue | R&D | R&D % |
|---|---|---|---|---|
| CATL | RMB1.59tn (~$223bn) | RMB423.7bn (+17%) | RMB22.1bn | 5.2% |
| Corning | $141.4bn | $16.96bn TTM | $800m | ~4.7% |
| Murata | ¥13.70tn (~$91bn) | ¥1.92tn TTM | n.d. | — |
| Coherent | $57.7bn | $7,118m (FY26) | $723m | **10.2%** |
| Merck KGaA Electronics | (group $66.5bn) | €3,515m (−7.1%) | not split out | — |
| Carpenter Technology | $22.2bn | ~$2.86bn | **$26.1m** | **0.9%** |
| Entegris | $21.0bn | $3,196.6m | $329.0m | **10.3%** |
| Qnity (ex-DuPont E&I) | ~$16.7bn | $4,754m | $354m | 7.4% |
| ATI | $26.8bn | $4,587.4m | **$21.3m** | **0.46%** |
| Albemarle | $14.6bn | $5.14bn | $51.4m (cut from $86.7m) | 1.0% |
| Umicore | €5.54bn | **€3.6bn ex-metal** (€24.6bn turnover) | — | — |
| Wolfspeed | $1.35bn | $757.6m | $175.1m (**23%**) | — |

Two numbers to hold together: the **entire global semiconductor materials market was $73.2bn in
2025** ($45.8bn wafer-fab + $27.4bn packaging) against a ~$700bn chip industry — materials are ~10%
of cost and 100% of yield risk. And Wolfspeed, holder of 33.7% of the SiC substrate market, filed
Chapter 11 in 2025 after substrate revenue *fell* 9% to $1.04bn on ~30% price decline despite volume
growth. Materials markets deflate hard once a process is qualified and multi-sourced.

### 2.4 Pharma — the R&D-rich end

| Company | Mkt cap | FY2025 revenue | R&D | R&D % |
|---|---|---|---|---|
| Eli Lilly | $1,002bn | $65.2bn | $13.3bn | 20.5% |
| J&J | $642.5bn | $94.2bn | $14.7bn | 15.6% |
| AbbVie | $448.2bn | $61.2bn | $9.1bn GAAP / $13.8bn adj | 14.9% / 22.5% |
| Merck & Co | $357.3bn | $65.0bn | **$15.8bn** | 24.3% |
| Roche | $345.8bn | ~$68.9bn | $13.7bn | 19.9% |
| Novartis | $262.0bn | $54.5bn | $11.2bn | 20.5% |
| AstraZeneca | $248.0bn | $58.7bn | $14.2bn | 24.2% |
| Amgen | $207.0bn | $36.8bn | $7.3bn (+22%) | 19.8% |
| Novo Nordisk | $195.3bn | ~$42.1bn | $7.5bn | 16.8% |
| Gilead | $179.4bn | $29.4bn | $5.8bn | 19.7% |
| Pfizer | $156.8bn | $62.6bn | $10.4bn | 16.7% |
| Vertex | $131.1bn | $12.0bn | $3.9bn | **32.5%** |
| BMS | $130.6bn | $48.2bn | $10.0bn | 20.7% |
| Sanofi / GSK | $102.4bn / $96.4bn | ~$47.2bn / ~$42.9bn | $8.5bn / $9.9bn | 18.0% / 23.0% |
| Regeneron | $82.2bn | $14.3bn | $5.9bn | **41.0%** |
| **Sun Pharma** (India) | ₹4.63 lakh cr ($46.8bn) | ₹58,220cr (~$6.6bn) | **₹3,554cr** | **6.1%** |

Only Vertex and Regeneron still genuinely discover at scale. Sun Pharma — India's largest — holds
552 approved ANDAs and **five** novel entities in clinical stage: Indian pharma is a process-chemistry
and regulatory-filings industry, not a discovery industry.

### 2.5 CDMO / CRO — the outsourced execution layer

| Company | Mkt cap | Revenue | Unit of work | Backlog |
|---|---|---|---|---|
| WuXi AppTec | HKD536bn (~$68.8bn) | RMB45.46bn (+15.8%) | FTE, per-compound, per-kg, per-campaign | RMB58.0bn |
| Samsung Biologics | KRW65.8tn (~$47bn) | KRW4,557bn (~$3.3bn) | take-or-pay capacity reservation | >$21bn cumulative |
| Lonza | CHF37.4bn | CDMO CHF6.5bn (+21.7% CER) | per-batch + slot + FTE + milestone | — |
| Divi's Labs | ₹2.51tn ($28.5bn) | ₹10,560cr (~$1.20bn) | per-kg long-term supply + CS fees | — |
| WuXi Biologics | HKD195bn (~$25bn) | RMB21.8bn | phase-based project fee + per-batch | $23.7bn |
| IQVIA | $42.4bn | $16.98bn TTM | per-study, per-patient, + data licensing | $32.7bn |
| ICON | — | $8,251m | per-study FFS | $21.8bn |
| Charles River | $13.0bn | $4.02bn | **per-study** GLP tox; per-animal; per-test | — |
| Sai Life / Neuland / Syngene | ₹33,799cr / ₹30,463cr / ₹15,287cr | ₹2,192cr / ₹2,023cr / ₹3,739cr | FTE + per-kg | — |
| Enamine (private) | — | n.d. | per-compound, FTE | — |

### 2.6 Reagent, instrument and software vendors

| Vendor | Mkt cap | Revenue | Sells |
|---|---|---|---|
| Thermo Fisher | $223.1bn | $44.56bn | instruments + consumables + Patheon/PPD |
| Danaher | $141.5bn | $25.11bn | SCIEX, Beckman, Cytiva |
| Merck KGaA Life Science | (group $66.5bn) | €8,980m (catalog BU €4,536m) | Sigma-Aldrich, >300,000 SKUs |
| Agilent | $40.3bn | $7.37bn TTM | LC/GC/MS + **CrossLab** consumables/services |
| Waters | $39.4bn | $4.64bn TTM | UPLC + **Empower** CDS + columns |
| Mettler-Toledo | $25.7bn | $4.13bn | balances, RC1 calorimetry, GWP |
| Avantor | $10.0bn | $6.55bn | VWR channel, RANKEM in India |
| Bruker | $8.15bn | $3.50bn | NMR/XRD + owns **Chemspeed** |
| Tecan | CHF2.43bn | CHF870.5m (net loss −CHF116.3m) | liquid handling |
| **Schrödinger** | **$1.41bn** | $255.9m; **ACV $198.5m, +4%** | molecular design software + own pipeline |
| **Certara** | $1.13bn | $418.8m (software $183.3m / **services $235.6m**) | biosimulation |
| Simulations Plus | $372.6m | $82.1m TTM | GastroPlus/ADMET — being taken private |
| Dotmatics | acquired **$5.1bn** by Siemens (closed 1 Jul 2025) | — | ELN/R&D platform |

---

## 3. What they actually sell, and to whom

Six product archetypes, each with a different buyer and a different unit of sale:

1. **Tonnage polymers and intermediates** — PE, PP, EO/EG, PVC, MDI/TDI, phenol/BPA. Sold to
   converters and formulators on **monthly/quarterly formula contracts**, roughly 80% supplier
   reference + 20% published spot index. 5–8% EBITDA. Dow's Industrial Intermediates segment made
   **0.5% EBITDA margin** ($61m on $11.16bn) in FY2025.
2. **Infrastructure disguised as molecules** — industrial gases, sold as a 10–20 year total-requirement
   take-or-pay contract with minimum purchase and price escalation. 1–5% of the customer's cost base
   but 100% of their ability to operate. 30–42% margins. Linde ~31% share, Air Liquide ~23%,
   Air Products ~13%.
3. **Formulated performance** — coatings, adhesives, additives, surfactants, flavours. Sold on
   *what it does in the customer's line*, through owned stores (Sherwin-Williams: 4,853 Paint Stores
   Group outlets) or through a distributor's applications lab. 18–28% EBITDA.
4. **Purity and qualification** — semiconductor-grade chemicals (5N–7N+, individual metals specified
   in **parts per trillion**, particle counts by size bin, per SEMI M- and C-series), wafer, cathode,
   superalloy billet. Sold direct to a named fab or OEM after a 2–5 year qualification, then locked
   in by change control.
5. **Regulated actives** — API and drug product, sold per-kg or per-batch against a DMF and a GMP
   certificate, with the GMP boundary set by where the ICH Q11 Regulatory Starting Material sits.
6. **Capacity and hours** — FTE-months, per-study, per-kg, per-batch, per-patient. This is the
   contract economy, and it is the *only* one of the six where an outsider selling science is already
   a normal, budgeted line item.

---

## 4. How they arrange raw materials and chemicals

**Feedstock is a regional, time-varying decision that fixes the product slate.** Ethane cracking
yields ~80% ethylene and little else; naphtha yields 26–35% ethylene, 12–20% propylene, ~5%
butadiene and significant aromatics. The US ethane build-out therefore structurally starved the world
of propylene, butadiene and aromatics — which is why on-purpose PDH, metathesis and MTO proliferated
(GAIL is commissioning 500 kt/yr PDH at Usar). Indicative 2025 cash costs per tonne of ethylene:
US ethane **$300–500**, European naphtha **$600–900**, NE Asian naphtha **$700–1,000**
**[UNVERIFIED — synthesised from secondary commentary]**. Argus notes the gap is *narrowing*, with
Middle Eastern naphtha crackers now beating some ethane importers. **A route that is elegant from
ethylene in Texas can be uneconomic from ethylene in Antwerp.**

**Pricing is contractual, not spot.** The US ethylene contract price settles monthly on roughly a
50/50 formula of spot ethylene and ethane feedstock cost; Europe negotiates a monthly contract price
as a premium/discount to spot (the regime dates from the July 2008 settlement at €785/t). Contract
volumes are ~65–80% of transactions **[UNVERIFIED]** and can diverge 10–20% from spot — ICIS
documented European ethylene contract down ~30% y/y while spot fell ~47%. **The price reporting
agencies are load-bearing infrastructure: ICIS, Argus and Platts assessments *are* the settlement
reference in binding contracts.** That is why they cost $20k–150k/yr **[UNVERIFIED estimate]** and
why no free substitute exists. Feedstock linkage is itself a contractual instrument: ~35% of
Methanex's own gas cost is linked to its realised methanol price.

**Chlor-alkali is stoichiometrically rigid** — one ECU = 1 t chlorine + ~1.1 t caustic soda dry
basis. You cannot make one without the other, so caustic price is set by chlorine demand.

**Form factor sets both price and who you can buy from at all**: parcel tanker (1,000–5,000 t) →
rail car (60–90 t) → road tanker (20–30 t) → ISO tank (17,000–26,000 L, T-code from SDS §14) →
IBC (1,000 L) → drum (200/208 L) → lab bottle. **The step from IBC-from-a-distributor to
ISO-tank-from-a-producer is where unit price drops 20–40%** and where the producer starts demanding
a supply agreement. Everything below full-truckload goes through a distributor, and **roughly a
quarter of the delivered price of a drum is channel margin** (Brenntag group gross margin 25.0%).

**Nothing ships without a hazmat identity.** A UN number, hazard class 1–9, packing group, proper
shipping name, and mode-specific compliance (IMDG at sea, IATA DGR by air, ADR/RID in Europe,
49 CFR 171–180 in the US). **A candidate molecule with no UN number, no SDS and no GHS
classification cannot be shipped commercially at all** — which makes a *provisional* hazard
classification a genuine, underserved deliverable alongside a proposed synthesis.

**At the research end, "buyable" stopped meaning "on a shelf" around 2018.** Only ~5–8M compounds are
physically in stock (Enamine ~300,000 building blocks + 4.8M screening; MolPort 5.8M; Mcule
7.17M in-stock of 140.5M catalogued). Above that sits make-on-demand: **Enamine REAL Space is
94.5 billion molecules generated from 173 validated parallel-synthesis protocols × 202,620 in-stock
reagents, delivered in 3–4 weeks at >80% success**, priced flat in three confidence tiers (s-REAL
≥85%, m-REAL ≥75% at ~+50% price, u-REAL ≥65%). Chemspace's Freedom Space 5.0 (296bn) was
deliberately built by selecting 215,000 reagents from the 15 most reliable suppliers **prioritising
price and lead time** — the space is *constructed to be procurable*. The operational consequence:
**a retrosynthesis leaf on REAL is a three-to-four-week, 80%-probability promise, not an order.**

**India adds a landed-cost trap.** Heading 9802 "Laboratory Chemicals" covers imports for own use in
packs ≤500 g/500 ml. BCD went 10% → 150% on 24 Jul 2024, then Budget 2025-26 set 70% BCD + 70% AIDC
= **140% effective**, with Sr. No. 606A preserving 10% only for actual-user R&D imports under a
non-resale undertaking. Verified institutional discounts off list (NIPER Raebareli rate contract
2023-24): Merck 20%, RANKEM-Avantor 20%, SD Fine 20%, **Sigma only 10%**, Thermo/Loba/Spectrochem/
Avra/TCI 5% — Indian domestic brands are already priced near the floor.

---

## 5. How they process experiments

Every incumbent lab runs the same rigid state machine, and every step emits structured metadata:

```
request ─▶ REGISTRATION (LIMS ID + barcode; test list resolved to a validated METHOD
           and a SPECIFICATION) ─▶ material reservation (bottle-level: CAS, lot, assay,
           in-date CoA, SDS, storage class) ─▶ WEIGHING ─▶ execution ─▶ workup ─▶
           ANALYSIS QUEUE (CDS sequence: blanks, SST, calibrants, bracketing QC,
           then unknowns) ─▶ processing ─▶ SECOND-PERSON REVIEW ─▶ release
           ─▶ RCRA/CPCB-segregated waste with cradle-to-grave manifest
```

Four mechanisms inside that machine matter more than the chemistry:

- **The balance is a regulatory instrument.** USP <41>/<1251> and Mettler Good Weighing Practice
  define a **minimum sample weight** below which the balance cannot meet 0.10% relative measurement
  uncertainty. "Weigh 0.5 mg of catalyst" is frequently non-compliant on the balance the lab owns
  and must be respecified as solution dispensing. Modern balances and gravimetric dosers write the
  **actual** dispensed mass back to the ELN — stoichiometry should be recomputed against actual,
  not target.
- **The analysis queue is the throughput bottleneck, and it is a scheduling problem.** At 10–30 min
  per injection a 96-sample plate is a **24–48 hour instrument commitment**. System-suitability
  failure invalidates and re-queues the entire run.
- **Results are not real until a second person who did not run the sample reviews the audit trail.**
  Out-of-spec triggers a formal OOS investigation (Phase I lab-error, then Phase II full). That cost
  is the main reason QC labs resist new methods.
- **21 CFR Part 11 makes the software layer immovable.** §11.10(e) demands secure computer-generated
  time-stamped audit trails retained as long as the record; §11.50 requires the signature to display
  name, timestamp and *meaning*; §11.70 requires cryptographic binding. Stickiness comes from, in
  order: the IQ/OQ/PQ validation package (6–18 months and seven figures to reproduce), audit-trail
  continuity across a 10–25 year retention period, per-instrument driver integrations, and method/spec
  libraries encoded as system objects. **Empower in a pharma QC lab is effectively immovable.**

**The instrument layer is a razor/blade business.** A capital box sells at 30–40% gross margin, then
a 7–15 year installed life is monetised at 55–70% through columns with defined injection lifetimes,
vials and filters, reference standards, service contracts at ~8–12% of list per year, mandatory
annual IQ/OQ requalification in GxP labs, and software entitlements. Agilent has institutionalised
this as a named segment (CrossLab). **Consequence: a protocol specifying a different vendor's column
will not be executed, because the lab's method is validated against a specific part number.**

**Automation and autonomous labs are weaker than their press releases.** The flagship Berkeley A-Lab
result (Nature 624:86, 2023) was refuted in PRX Energy 3:011002 (2024), which reviewed all 43 products
and concluded "no new materials have been discovered in that work" — roughly two-thirds were likely
known compositionally disordered phases. Nature issued a formal Author Correction on 19 January 2026.
A 2026 head-to-head found GPT-5.1 reasoned **35× faster and ~1,900× cheaper** than human chemists in a
25-dimensional closed-loop catalysis optimisation **and still lost**, with "costly silent errors."
**The failure mode is interpretation and verification, not action selection.**

**Roughly $80–100bn/yr of R&D is bought rather than built [UNVERIFIED total]** — the five listed CROs
alone take $33.8bn. Under Frascati accounting this money is *extramural* and sits outside the
intramural budget entirely, which is why it is invisible in R&D-intensity ratios.

---

## 6. How they deliver and distribute

**Scale-up is a physics problem, not a chemistry problem.** Heat generation scales with volume (r³),
heat removal with jacket area (r²), so a 1 L flask's ~30–50 m²/m³ becomes ~1–2 m²/m³ at 6,000 L —
a **20–40× loss of specific cooling**. A 30-minute lab addition becomes a 4–8 hour dose-controlled
addition, which changes the impurity profile. Blend time goes from <2 s to 30–120 s, so anything
selectivity-sensitive to local concentration (Grignards, diazotisations, fast acylations) behaves
differently. kLa falls, so hydrogenations shift from kinetic to mass-transfer control. And the most
common failure is mundane: **a 5-minute lab filtration becomes an 18-hour filtration on an agitated
Nutsche filter dryer** if crystal habit shifts — cake resistance is not calculable from first
principles. Scale factor between rungs is 5–20×; **jumps above ~30× are where the industry has its
accidents** (T2 Laboratories 2007, four dead, reactor parts thrown 400 ft).

**Route economics are dominated by volume efficiency and cycle time, not reagent price.** A step at
10 L/kg makes 400 kg in a 4,000 L reactor; at 60 L/kg it makes 67 kg — same reactor, same cycle,
6× the cost. COGS decomposes as raw materials 25–50%, solvents net of 60–90% recovery 5–20%,
precious-metal catalyst 0–30%, waste 3–15%, and **conversion cost (reactor-days × $/reactor-day)
20–50% — usually the single largest line**, at ~$8,000–20,000/reactor-day in a Western multipurpose
cGMP train and 30–50% of that in India **[UNVERIFIED rules of thumb]**. Pharma runs an E-factor of
**25–100** and a median PMI near **120 kg/kg** for a launched API, because **solvent is 56–80% of the
mass**.

**The deliverable at the handoff is a document set, not a molecule.** A tech-transfer package must
carry the process development report (industry's own view: "the most valuable and most frequently
absent element"), process description and flow diagram, a scaled master batch record template, bill
of materials and approved vendor list, analytical methods with ICH Q2 validation *and* a separate
analytical transfer protocol with acceptance criteria, CQAs and QTPP, CPPs with NOR/PAR ranges, FMEA,
equipment and IQ/OQ/PQ requirements, stability data, cleaning validation, and deviation/CAPA history.
**Analytical transfer, not chemistry, is the usual schedule killer** — one documented case of stale
methods and an unavailable reagent cost a CMO 3–6 months. Tech transfer alone is **15–20% of the
total cost of outsourcing**, and change orders plus regulatory support add **30–40% on top of the base
quote**.

**Then qualification, which is where the calendar actually goes:**

| Sector | Gate | Duration | Reset condition |
|---|---|---|---|
| Semiconductor | fab material qualification | **2–5 years**; must engage 2–3 yr before node ramp | any PCN can force requalification |
| Automotive electronics | AEC-Q100/101/200 + PPAP | **9–18 months** on **3 production lots**, then IATF 16949 | any silicon/package/test change |
| Battery cells | A→B→C→D sample ladder | several months per rung, years total | **"any change to chemistry, supply, material pre-processing or production process resets to B Sample"** |
| Aerospace alloys | MMPDS A/B-basis allowables + AMS + NADCAP | **up to 10 years, $2M–$10M** | new heat/thickness/orientation |
| Pharma | PPQ, 3 consecutive GMP runs + filing | months + 6–18 mo review | any registered-detail change |

The NIST/MGI framework names the four stages — Design (TRL 1–3), Development (TRL 4–6),
**Manufacturing, where standards and specifications get established** (TRL 7–8), Deployment (TRL 9) —
and consensus lab-to-market for a genuinely new material is **10–20 years**. Simulation sits entirely
in Stage 1, which is where the least money and the least time are.

**Plants are almost never opened for experiments.** Steam crackers take a major planned turnaround
roughly **every 5 years** (3–5 years for units generally), lasting weeks to months; between
turnarounds the target is 365 days of continuous run. **Any simulation-to-plant output must be a
drop-in change fitted to a scheduled turnaround window, not a process redesign.**

---

## 7. What their R&D actually is

**Budget level.** Chemicals 1.9–3.3% of sales (Dow 1.88%, Covestro 2.65%, PPG 2.66%, Clariant ~3%,
BASF 3.34%); the whole EU27 chemical industry spends **€10.4bn/yr on R&I against €635bn of turnover
(1.64%)** — less than Merck & Co alone. Semiconductor materials 10–13%. Innovator pharma 15–25%,
median 20.5%. Indian chemicals 0.14–2.95%, with **only UPL (2.95%) and PI Industries (2.91%)
behaving like research companies**; Coromandel is 0.14% and Gujarat Fluorochemicals and Jubilant
Ingrevia formally disclose R&D as "Nil".

**Budget composition** (Eurostat BERD `rd_e_berdcostr2`, intramural only): chemicals R&D is
**62–73% payroll**, pharma **48–55%**, capital 5–12%, everything else — reagents, consumables,
instrument depreciation, software, pilot time — shares the remaining 17–47%. **The software line is
1–3% of R&D at the outside, and molecular design is a fraction of that.**

**Headcount.** BASF: ~9,000 of 112,000 staff (8%) in R&D. A top-20 Indian chemical company runs
60–300 bench scientists with 5–20% PhDs on ₹8–170 crore/yr (US$1–19m) — PI Industries 572 scientists
/200 PhDs, Aarti 250+/19 PhDs, Clean Science 64+/7 PhDs.

**What the work consists of**, in descending order of headcount: (1) plant and process
troubleshooting and yield improvement; (2) application development and technical service —
reformulating an existing product for one customer's line speed, substrate or regulation; (3)
scale-up; (4) regulatory and EHS dossier work; (5) **genuinely new molecules — the smallest bucket,
and increasingly outsourced.** Roughly **40% of R&D resources in process industries go to process
development**. Verbatim from Indian statutory annexures: "develop continuous process (process
intensification) for existing batch processes" (Alkyl Amines); "better handling of effluents from
various plants" counted as R&D (Balaji Amines); highly dispersible silica made from Nagpur rice-husk
ash to cut variable cost (Tata Chemicals).

**Where decisions are made.** **87% of R&D spend sits in the operating divisions; 13% in
cross-divisional Group Research** (BASF, and structurally typical). The Head of Computational
Chemistry evaluates you; the business-unit VP of R&D pays you. In pharma the split is the same in
different clothes: the Head of CADD runs the retrospective blind benchmark that gates everything,
the Head of Chemical Development owns the route and scale-up budget, and the Research President signs
a $150M upfront.

**What they buy vs build.** They build people and plant. They buy: contract science (~$80–100bn/yr),
instruments and consumables, price data (ICIS/Argus/Platts), reaction corpora (Reaxys, CAS,
Pistachio's 16.7M patent-extracted reactions), and — barely — software. The evidence for "barely" is
exact: **all twenty of the world's largest pharma companies combined pay Schrödinger $80.8M of
annual contract value, about $4.0M each**, which is 0.030% of Lilly's R&D budget. Schrödinger's total
ACV is $198.5m growing 4%, from 27 customers above $1M (down from 29), on a $166.9m operating loss.
And across **twenty FY2025-26 Indian chemical annual reports there are ZERO mentions of Schrödinger,
BIOVIA, Materials Studio, Gaussian or COMSOL** — one SciFinder, two Reaxys, four Aspen. There is no
incumbent to displace and no software budget to capture in that market.

**KPIs they actually manage:** BASF filed 898 patents in 2025 (45% sustainability-related),
collaborates with 269 universities, and reports **~€11bn of sales from products launched in the last
five years** — the "innovation vitality" metric. Croda reports New & Protected Products at 35% of
sales; Elementis reports recently-launched products at 16.4%.

---

## 8. Follow the money

Value accrues at five places along the chain, and at none of them is it the molecule itself.

**1. Contracted certainty (30–42% margins).** Industrial gases earn infrastructure margins because
they sell a 10–20 year take-or-pay total-requirement contract with price escalation, not a gas.
Air Products proved the converse by taking **~$3.6bn of project-exit costs in FY2025** on
clean-hydrogen capacity built without locked-in offtake, turning $12.03 of adjusted EPS into a
GAAP loss per share of $(1.74). Samsung Biologics runs the same play in biologics with >$21bn of
cumulative take-or-pay contract value. **Take-or-pay is the product; speculative capacity is not.**

**2. Formulation and application service (18–28% EBITDA).** Value is captured by knowing what the
molecule does in *someone else's* line, not by owning the molecule. This is why IMCD converts 41.7%
of gross profit to EBITA against Brenntag Essentials' 24.1%, why Croda measures New & Protected
Products, and why Elementis shipped >1,500 innovation samples and raised R&D 50% in 2025.

**3. Qualified position (the real moat).** Carpenter Technology spends **0.9% of sales on R&D** and
is worth $22bn; its 10-K states the mechanism plainly — products "often require the materials to be
qualified prior to supplying the customer." The 2–5 year fab qual, the 3-lot AEC-Q campaign, the
MMPDS allowables dataset and the B-sample reset clause are not friction; they *are* the asset. Once
qualified, change control means the incumbent's own customers forbid them from switching — which
protects the incumbent and excludes the newcomer symmetrically.

**4. Channel margin (~25% of delivered price).** Because a world-scale cracker cannot invoice,
credit-check and technically support 160,000 customers ordering 200 kg at a time, the distributor
takes a quarter of the delivered price for lot-size transformation, route density, receivable float,
SDS/REACH carriage and applications service. Brenntag moved €15.2bn at 25.0% gross margin in 2025.

**5. Equity and asset ownership, not licences.** Schrödinger's single largest FY2025 gain was a
**$48.2m mark-to-market on Structure Therapeutics** — more than its entire ACV growth — with $20.98m
realised in January 2026; earlier it took $147.2m on Takeda's acquisition of Nimbus Lakshmi.
Insilico Medicine's H1 2026 shows the same asymmetry inside one P&L: **$103.1m from drug licensing
(97%) versus $2.70m from software (3%)**, producing its first profit. Isomorphic Labs — Alphabet's
DeepMind spinout with AlphaFold and $2.7bn raised — could extract only **$45M and $37.5M upfronts**
from Lilly and Novartis against $2.9bn of "up to" milestones. Recursion has banked >$500m against
>$20bn of theoretical milestones: a **~2.4% realisation rate**. Upfronts are plannable; biobucks
are marketing.

**Where value conspicuously does NOT accrue:** in selling computation. The category leader captures
under $200m of ACV, growing 4%, while losing $167m at the operating line; Certara's market cap fell
34.5% in a year; Simulations Plus, the only profitable pure-play, is being taken private for $373m;
and Meta, Microsoft, Google and NVIDIA are deliberately driving the model and dataset layer to zero
(OMat24's 110M DFT calculations, MatterGen, GNoME's 381k structures — all free). Meanwhile the
molecule-generation end has been publicly discredited twice: Cheetham & Seshadri found "scant
evidence" that GNoME produced compounds with "novelty, credibility, and utility," and the A-Lab
correction conceded its materials were "new to the prediction platform, not necessarily new to
science."

**The structural read for DeepRealm.** The money sits between a candidate and a qualified,
change-controlled, shipping product — in the process-development 40%, the tech-transfer 15–20%,
the +30–40% of change orders, the qualification evidence package, and the equity in whatever the
process makes. That entire span is bought today from CROs, CDMOs, EPC contractors and consultants
under MSAs and SOWs that already exist. It is not bought as software, and it never has been.

---

## 9. What is uncertain, and what would change the picture

| Open question | Why it matters | Confidence today |
|---|---|---|
| Real per-reactor-day occupancy rates, India vs West | No credible COGS model without it; every route-costing claim rests on it | **Low** — industry rules of thumb only |
| Current-year China share of Indian KSM/API imports | The ubiquitous "~70%" traces to **2016-17** data and is being recycled as current | **Low** |
| Sinopec FY2025 chemicals operating loss: RMB −14.58bn or −19.9bn | Sources conflict by 36% | **Conflicting** |
| ICIS / Argus / Platts / Reaxys / CAS real pricing for a small Indian entity | Determines whether the reaction and price corpora must be built from open sources | **Unknown** — all quote-gated |
| Whether a material qualified at TSMC N5 shortens the cycle at Samsung | Determines whether a qualification-prediction product has one customer or twenty | **Unknown** |
| What a chemical company will pay for a *route* (as opposed to a candidate) | There is **no public comparable anywhere** | **Unknown** — the single most commercially important gap |
| Published median compounds synthesised per lead-optimisation programme | Practitioner consensus 1,000–2,500, no primary benchmark found | **Low** |
| Whether Indian firms buy computational chemistry without disclosing it | Absence in twenty statutory annexures is strong evidence, not proof — and it is the load-bearing assumption under the pivot | **Medium** |

Three specific numbers in circulation that should not be repeated externally without re-verification:
market caps here carry no as-of stamp; the "$2.6bn per approved drug" figure is a 2016 study in 2013
dollars with no consensus replication; and the DeepRealm-side claim of "400–500K researchers
harvested" is an addressable-pool estimate — **the delivered corpus is 269,774 rows**.

---

## 10. Source trace

Every claim above is drawn from one of the following dossiers under
`/home/mk/deeprealm/industry-ops/research/`:

| § | Primary dossiers |
|---|---|
| Players, margins, integration, chemical R&D | `industry/chem-majors.md` |
| Feedstock, cracker yields, PRAs, Incoterms, packaging, hazmat, HS codes, distributors | `industry/feedstock-supply.md` |
| CDMO/CRO units of work, tech transfer, CMC cost anchors, IP norms | `industry/specialty-cdmo.md` |
| Purity grades, qualification gates, critical minerals, metal pass-through | `industry/materials-sector.md` |
| Stage costs, attrition, LOA by modality, in-licensing, Indian pharma | `industry/pharma-discovery.md` |
| Lab state machine, GWP/minimum weight, CDS queue, Part 11, razor/blade, autonomous labs | `industry/lab-operations.md` |
| Scale ladder, scale-down physics, COGS build-up, PMI/E-factor, documents, capex | `industry/scaleup-manufacturing.md` |
| Reagent economy layers, make-on-demand, catalog premium, India duty and rate contracts | `industry/reagent-catalog.md` |
| R&D intensity, BERD decomposition, buyer map, procurement path, deal terms | `industry/rnd-economics.md` |
| Schrödinger/Certara economics, AI-discovery track record, GNoME/A-Lab critiques | `industry/ai-incumbents.md`, `industry/candidate-to-reality.md` |
| REACH/TSCA/ICH gates, PFAS restriction, nitrosamines, fee schedules | `industry/regulatory.md` |
| Indian statutory R&D annexures, ZLD, PARIVESH, promoter ownership | `industry/india-sector.md` |
| Harvestable sources, licences, rate limits | `industry/data-sources.md` |
| DeepRealm's own assets and precedents | `assets/*.md` |
