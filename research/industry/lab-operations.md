# How Experiments Actually Get Run

**Dossier for DeepRealm Labs — the physical and software reality of an industrial / contract R&D lab**
Compiled 2026-09-10 / 2026-09-11. All market caps and TTM revenues are as of **2026-09-10** (source: stockanalysis.com) unless noted. Figures I could not verify in-session are marked **[UNVERIFIED]**.

---

## 0. Bottom line for the pivot

If you want to emit *executable* synthesis recipes and experimental protocols, the binding constraint is not chemistry intelligence — it is **the gap between a protocol as prose and a protocol as a validated, resourced, signed, waste-accounted, instrument-scheduled work order inside somebody's LIMS**. Every incumbent lab already runs a rigid state machine (request → registration → material reservation → execution → analysis queue → review → release → disposal), and every step of that machine emits structured metadata that nobody currently feeds back into design. The commercial software layer (Benchling, Dotmatics, LabWare, Empower) owns the *record*; nobody owns the *plan*. That is the seam.

Second: the published autonomous-lab literature is far weaker than its press releases. The flagship result (Berkeley A-Lab, Nature 2023, 41/58 novel compounds in 17 days) was substantially refuted in a peer-reviewed critique (PRX Energy 2024) that concluded **no genuinely new materials were produced**. The most recent head-to-head benchmark (Research Square preprint, 2026) found GPT-5.1 reasoned **35× faster and ~1,900× cheaper** than human chemists in a 25-dimensional closed-loop catalysis optimization — and still **lost** to them, with "costly silent errors, logical inconsistencies, and apparent memory limitations." Auto-generated protocols fail at *analysis and verification*, not at *action selection*. Build the verification layer.

---

## 1. A real day in an industrial / contract lab, mechanism level

This is the sequence in a GMP/GLP-adjacent pharma or specialty-chemical lab. A pure discovery lab drops the signature steps; a contract testing lab (ISO/IEC 17025) adds chain-of-custody rigor.

### 1.1 Request intake and sample registration
A study, batch or project generates a **request** — in QC it's a batch release spec; in discovery it's a compound submitted for assay. The sample gets a **LIMS-generated ID and barcode label** at the moment of registration; from that instant everything is keyed on that ID. Registration captures: sample type, matrix, source batch/lot, sampling date/time/operator, storage condition, requested test list (each test resolved against a **method** and a **specification/limit set**), priority, and due date. In 17025 labs, chain-of-custody is a signed, timestamped handoff record. In discovery, registration is chemical: structure normalization, tautomer/salt/parent resolution, duplicate check against the corporate registry, assignment of a corporate compound number (this is what Dotmatics/Benchling/CDD "Registration" modules do).

**Data emitted:** sample ID ↔ lot ↔ method ↔ spec ↔ operator ↔ timestamp. This is the join key for everything downstream.

### 1.2 Material and reagent sourcing
Reagents come from a **local inventory** (LIMS/ELN Inventory module, barcoded down to the bottle) backed by a **catalog order** (Sigma-Aldrich/Merck, Thermo Fisher, TCI, Fisher, Enamine, Combi-Blocks) or an internal solid store. Each bottle carries: CAS number, lot, purity/assay, COA (certificate of analysis), open date, expiry/retest date, storage class, and an SDS. In regulated work, a reagent cannot be used without an in-date COA and, for critical reagents, an incoming-QC identity test.

Practical realities that break naive auto-generated recipes: lead times (weeks for non-catalog building blocks), minimum order quantities, hazard/transport restrictions (Class 4.2 pyrophorics, Class 5.1 oxidizers, controlled precursors), country-specific import licensing (India: DGFT/Narcotics Control Bureau for scheduled precursors; EU: REACH registration status), and the fact that "commercially available" in a vendor catalog frequently means "make-on-demand, 6–10 weeks."

### 1.3 Weighing and dispensing
The balance is the first regulated instrument of the day. Practice is governed by USP General Chapters **<41> Balances** and **<1251> Weighing on an Analytical Balance**, operationalized by vendors as **Mettler-Toledo Good Weighing Practice (GWP)**: the balance must have a daily/periodic routine test (sensitivity, repeatability, eccentricity), and — the critical one — a **minimum sample weight** below which the balance cannot meet the required 0.10% relative measurement uncertainty. In practice this is why "weigh 0.5 mg of catalyst" is often physically non-compliant on the balance the lab owns, and why milligram-scale recipes must specify solution-based dispensing instead.

Modern balances (Mettler XPR, Sartorius Cubis II) push weight + tare + operator + timestamp **directly into the ELN/LIMS** over serial/network, eliminating transcription. Automated solid dosing (Chemspeed CRYSTAL POWDERDOSE / SWILE, Mettler Quantos) dispenses powders gravimetrically into vials and writes the actual dispensed mass back — which matters enormously, because the *actual* mass, not the *target* mass, is what stoichiometry should be recalculated against.

### 1.4 Reaction setup and execution
Glassware or reactor is assigned; inert atmosphere established (Schlenk line, glovebox, or automated `EvacuateAndRefill`/`Purge`); temperature control set (jacketed reactor + circulator, or heating block); stirring engaged; addition performed (bolus, portionwise, or syringe-pump dosing at a controlled rate). Inline analytics — ReactIR, online NMR (Bruker Fourier 80 / Magritek Spinsolve), Raman, or a sampling loop to an HPLC — give conversion-vs-time. Chemspeed FLEX ISYNTH and the Cronin group's Chemputer both operate at exactly this level of abstraction.

Every one of these is a step type in **XDL** (see §5).

### 1.5 Workup
Quench → phase separation → extraction → wash → dry → filter → concentrate → purify (column chromatography, crystallization, prep-HPLC, distillation). This is where auto-generated recipes are weakest, because workup choice is driven by properties the model rarely predicted: partition coefficient in the *actual* solvent pair, emulsion tendency, product stability to acid/base, and whether the impurity profile is separable. XDL encodes `Separate`, `WashSolid`, `FilterThrough`, `Evaporate`, `Crystallize`, `Dissolve`, `Dry`, `RunColumn` — but the *parameters* are the hard part.

### 1.6 The analysis queue
This is the true throughput bottleneck of an industrial lab, and it is a scheduling problem, not a chemistry problem. Samples enter a queue on shared instruments — LC-MS, HPLC/UPLC, GC-MS, NMR, ICP-MS, XRD, DSC/TGA, particle size. Sequence files are built in a **Chromatography Data System (CDS)**:

| CDS | Vendor | Note |
|---|---|---|
| **Empower** | Waters | Dominant installed base in pharma QC; arguably the stickiest software in the industry — method + audit trail + e-sig in one, validated once and never migrated |
| **OpenLab CDS** | Agilent | Merged ChemStation/EZChrom lineage |
| **Chromeleon** | Thermo Fisher | Strong in ion chromatography and multi-vendor control |
| **LabSolutions** | Shimadzu | Strong in Japan/APAC and in QC |
| **TopSpin / IconNMR** | Bruker | NMR queue automation with autosampler |

A sequence contains: blanks, system suitability standards (SST — e.g. USP tailing, theoretical plates, RSD of ≥5 replicate injections), calibration standards, QC check samples at bracketing positions, then unknowns. If SST fails, the whole run is invalid and re-queued. Instrument time is booked in a scheduler; typical industrial LC run 10–30 min/injection means a 96-sample plate is a 24–48 h instrument commitment.

### 1.7 Data capture, processing, review
Raw instrument data lands in vendor-native binary (Waters `.raw`, Agilent `.d`, Bruker `fid`/`ser`, Thermo `.raw`) inside the CDS or an **SDMS** (Scientific Data Management System) that archives it immutably. Processing = integration, calibration, quantitation. Then **second-person review**: a reviewer who did not run the sample checks the audit trail, integration parameters, manual integrations (a data-integrity red flag), and calculation. Only then does the result flow to the LIMS as a reportable value against spec.

Anything out-of-spec triggers an **OOS investigation** (FDA guidance, "Investigating Out-of-Specification Test Results"): Phase I lab investigation (was it lab error?), then Phase II full investigation with defined retest/resample rules. This is expensive and slow and is a large fraction of why QC labs are conservative about new methods.

The governing data-integrity framework everywhere is **ALCOA+** — Attributable, Legible, Contemporaneous, Original, Accurate, plus Complete, Consistent, Enduring, Available.

### 1.8 QC sign-off and electronic records
Electronic records and signatures in FDA-regulated work must satisfy **21 CFR Part 11**. Operative requirements, verified against the regulation text:

- **§11.10** — validated systems; ability to generate accurate, complete copies; protected retention; limited system access.
- **§11.10(e)** — "secure, computer-generated, time-stamped audit trails to independently record the date and time of operator entries and actions that create, modify, or delete electronic records"; audit trails retained as long as the record and available to FDA.
- **§11.50** — a signed record must display the signer's printed name, date/time, and the *meaning* of the signature (author/review/approval).
- **§11.70** — signatures cryptographically linked to their record so they cannot be excised or transplanted.
- **§11.100 / §11.200** — signatures unique, never reused; non-biometric signatures need **two distinct components** (e.g. user ID + password); identity verified before issuance; organization must certify to FDA that e-sigs are legally binding.

This is why the software layer is so sticky: a validated system has a validation package (IQ/OQ/PQ), SOPs, and a change-control history that costs 6–18 months and seven figures to reproduce elsewhere.

### 1.9 Waste and EHS
Waste is segregated at the bench into compatible streams (halogenated organic / non-halogenated organic / aqueous acid / aqueous base / heavy metal / solid contaminated / sharps), each in a labeled satellite accumulation container with a running log of constituents and quantities. In the US this is **RCRA**; generator status (VSQG / SQG / LQG) sets accumulation limits and time limits and drives cradle-to-grave manifesting to a licensed TSDF. In India the equivalent is the **Hazardous and Other Wastes (Management and Transboundary Movement) Rules, 2016** under CPCB/SPCB, with authorization, Form-based manifests, and disposal only through authorized TSDFs (e.g. common facilities in Gujarat/Maharashtra/Tamil Nadu).

Before any new reaction runs, EHS requires: SDS review for every reagent, a hazard assessment / risk assessment (often a formal "Chemical Hazard Review" for energetic, pyrophoric, or highly toxic chemistry), engineering controls (fume hood face velocity check, blast shield, pressure relief), PPE specification, incompatibility check (e.g. never store nitric acid with organics), and a spill/exposure response plan. **Reaction hazard screening** — DSC, ARC/RC1 calorimetry, thermal stability — is mandatory before scale-up past gram scale in any competent organization. An auto-generated recipe that does not carry a hazard classification is unrunnable in a real lab.

---

## 2. The software layer: ELN / LIMS / SDMS / CDS

### 2.1 Market size
- **Laboratory informatics overall: USD 3.95 B (2025) → USD 5.37 B (2035), 3.12% CAGR**; North America 43% share in 2025 (Precedence Research). LIMS is the largest segment; ECM fastest growing.
- **ELN specifically: USD 0.68 B (2024) → 0.72 B (2025) → 1.03 B (2030), 7.3% CAGR** (MarketsandMarkets).
- These are small markets in absolute terms. The money is not in the seat licenses; it is in the switching cost and the data gravity.

### 2.2 Vendors

| Vendor / product | Owner & status | Positioning | Verified facts |
|---|---|---|---|
| **Benchling** | Private (VC) | Cloud ELN + Registry + Inventory + Insights + Bioprocess; default for biotech | Pricing not public: "we work with your team to customize a solution." Funding ~$544M / ~$6.1B valuation **[UNVERIFIED]** |
| **Dotmatics** | **Siemens**, acquired for **$5.1 B**, announced Apr 2025, **closed 1 Jul 2025** | Multi-app R&D platform: Luma (low-code SaaS aggregation layer, launched Oct 2023), GraphPad Prism, SnapGene, Geneious Prime, LabArchives, Protein Metrics | Claims "2 million scientists and researchers and 10,000 customers." Founded 2005 out of MSD code; Insight Partners → Insightful Science (Mar 2021) → Dotmatics brand (Apr 2022). CEO Brian Lee from Dec 2025 |
| **LabWare** | Private, Wilmington DE | LIMS + ELN + Mobile + AI/ML; SaaS variants ASSURE, GROW, QAQC | **"over 30,000 laboratories worldwide."** Named customers: Pfizer, Merck, GSK, J&J, ExxonMobil, Chevron, Hershey, Tyson, USDA, NIH. 13 languages. No public financials |
| **LabVantage** | Private (PE) | LIMS + ELN + LES + SDMS, strong in pharma QC/manufacturing | Site returned 403; ownership Battery Ventures **[UNVERIFIED]** |
| **STARLIMS** | Spun out of Abbott; PE-owned (Francisco Partners **[UNVERIFIED]**) | LIMS, **Labstep** R&D ELN, SDMS, LES, Advanced Analytics 2.0, MODA-EM/MODA-ES environmental monitoring | Founded **1986**; **700+ customers, 2,000+ laboratories, 85+ countries**; HQ Hollywood, FL |
| **Revvity Signals Software** | Carved out of PerkinElmer/Revvity | Signals Research Suite, Signals Notebook, **ChemDraw**, Spotfire-derived analytics | Site 403'd in-session. ChemDraw is a near-universal chemistry drawing standard |
| **Sapio Sciences** | Private | "AI-native" unified LIMS+ELN+SDMS, no-code; **Elain** AI co-scientist | Customers named: Genentech, BioNTech, Charles River, Oxford Biomedica, Castle Biosciences, **Wellcome Sanger Institute**. HQ Baltimore + London |
| **Scispot** | Private | ELN+LIMS+SDMS+QMS, "Digital Brain" tiers | **Explicitly no per-seat pricing — "unlimited users" on every plan**; 4 tiers priced on outcomes/integrations/validation scope; forward-deployed engineers included |
| **SciSure** (formerly **eLabNext**) | Eppendorf group **[UNVERIFIED]** | ELN + inventory for academic and mid-market labs; rebranded eLabNext → scisure.com | Rebrand confirmed by 301 redirect from elabnext.com/pricing |
| **CDD Vault** | Collaborative Drug Discovery, private | Modules: Registration, Activity, Assays, Visualization, ELN, Inventory, Curves, Automation | Claims onboarding proficiency in ~90 minutes. Customers: X-CHEM, **Jubilant Biosys**, Indiana University, Gates Foundation |
| **Schrödinger LiveDesign** | SDGR, **mkt cap $1.41 B**, TTM rev **$259.0 M** | Design/DMTA collaboration hub; LiveDesign ML; API "snap-in" for external tools | 2025 revenue $255.87 M (+23.3% YoY). Launched **Bunsen** AI co-scientist; BMS partnership |
| **Certara / Chemaxon** | CERT, **mkt cap $1.13 B**, TTM rev **$421.8 M**, net loss $68.4 M | Chemaxon (Marvin, JChem, Instant JChem, Design Hub) now served under certara.com/cxn | Chemaxon fully absorbed into Certara's web presence (confirmed by 301 from chemaxon.com/pricing) |
| **Thermo SampleManager LIMS** | TMO, **mkt cap $223.1 B**, TTM rev **$46.3 B** | LIMS + LES + SDMS, strong in energy/chemicals/water | Product pages did not resolve cleanly in-session |

### 2.3 Pricing models and stickiness
Three models coexist: **named-user/seat SaaS** (Benchling, CDD, SciSure), **outcome/site-based with unlimited users** (Scispot — a deliberate wedge against per-seat incumbents), and **perpetual + maintenance + services** (LabWare, LabVantage, STARLIMS, where implementation services often exceed license cost 1–3×).

**Almost nobody publishes list prices.** Benchling, CDD, Sapio, LabVantage, LabWare and Revvity Signals all gate pricing behind sales. That opacity is itself a market signal: value capture is per-deal, based on validation scope and integration count.

Stickiness comes from four things, in order of strength: (1) the **validation package** under 21 CFR Part 11 / GxP — revalidating is the real cost; (2) **audit-trail continuity** — regulators expect an unbroken record, so migration means keeping the old system in read-only for the retention period (often 10–25 years); (3) **instrument driver integrations** — every LC, balance and plate reader is individually connected; (4) **method/spec libraries** encoded as system objects. Empower in a pharma QC lab is effectively immovable.

---

## 3. Instruments: the razor/blade model

| Company | Ticker | Market cap (2026-09-10) | Revenue TTM | What they sell |
|---|---|---|---|---|
| Thermo Fisher Scientific | TMO | **$223.1 B** | $46.34 B | MS, chromatography, Chromeleon CDS, consumables, CRO/CDMO (PPD, Patheon) |
| Danaher | DHR | **$141.5 B** | $25.11 B | Beckman Coulter, SCIEX, Molecular Devices, Leica, Cytiva |
| Agilent Technologies | A | **$40.3 B** | $7.37 B | LC/GC/MS, ICP-MS, OpenLab CDS, columns; **CrossLab** services |
| Waters | WAT | **$39.4 B** | $4.64 B | UPLC/HPLC (ACQUITY, Alliance), MS (Xevo, Synapt), **Empower**, TA Instruments, columns |
| Mettler-Toledo | MTD | **$25.7 B** | $4.13 B | Balances, titrators, ReactIR/EasyMax, pipettes, GWP |
| Sartorius AG | SRT3.DE | **€14.3 B** | €3.58 B | Bioprocess, balances (Cubis II), filtration, single-use |
| Revvity (ex-PerkinElmer) | RVTY | **$13.5 B** | $2.91 B | Plate readers, imaging, reagents, Signals software, newborn screening |
| Shimadzu | TYO:7701 | **¥1.09 T** (~$7.3 B **[UNVERIFIED FX]**) | ¥572.96 B | LC/GC/MS, LabSolutions, UV-Vis, testing machines |
| Bruker | BRKR | **$8.15 B** | $3.50 B | NMR, MALDI, FT-IR/Raman, XRD, microCT; **owns Chemspeed** |
| Tecan | SWX:TECN | **CHF 2.43 B** | CHF 870.5 M | Liquid handling (Fluent, Freedom EVO), Spark readers, OEM partnering. **Net income −CHF 116.3 M TTM** — instrument capex is in a downcycle |
| JEOL | TYO:6951 | **[UNVERIFIED]** | — | NMR, TEM/SEM, MS |

**Agilent FY2025** (year ended 31 Oct 2025, 10-K filed 2025-12-22): revenue **$6.95 B**, operating income **$1.48 B**, net income **$1.30 B**, total assets **$12.7 B**, **18,100 employees**. Three segments: Life Sciences & Applied Markets, Diagnostics & Genomics, **Agilent CrossLab** (services/consumables).

**Waters 2025** (pre-merger): revenue **$3.17 B**, net income **$643 M**, ~**7,600 employees**. Acquisitions: Wyatt Technology **$1.36 B (2023)**, Andrew Alliance **$77.4 M (2020)**. The **BD Biosciences & Diagnostic Solutions combination closed February 2026** (Reverse Morris Trust structure; headline value ~$17.5 B **[UNVERIFIED]**) — Waters' TTM revenue jumped **+52.5%** and market cap **+116.3%** as a result.

**The razor/blade mechanism.** Instrument makers sell a capital box at 30–40% gross margin, then monetize a 7–15 year installed life at 55–70% margin through: columns and cartridges (a Waters ACQUITY column is a consumable with a defined injection lifetime), vials/septa/filters/frits, calibration standards and reference materials, gases and solvents, **service contracts** (typically 8–12% of instrument list price per year), **IQ/OQ requalification** (mandatory annually in GxP labs), software subscriptions/entitlements, and training. Agilent has institutionalized this as a named segment (CrossLab). Roughly 50–60% of Agilent's and Waters' revenue is recurring **[approximate; not verified line-item in-session]**. Consequence for DeepRealm: a protocol that specifies a *different* column or a *different* vendor's consumable will not be executed, because the lab's method is validated against a specific part number.

---

## 4. Automation and self-driving labs

### 4.1 Hardware layer (what exists, what it costs)

| Player | What it is | Verified detail |
|---|---|---|
| **Opentrons** | Open-source-ish liquid handler; Python protocol API | **Flex from $26,400**; NGS workstation **from $55,100**; 12 deck slots + 4 staging; 1–1000 µL; **8% accuracy / 7% precision at 1 µL**; modules: thermocycler, heater-shaker, temp module, magnetic block, gripper; 88.5 kg, half a bench |
| **Hamilton** | Microlab STAR/VANTAGE/NIMBUS/Prep | Site 403'd; the workhorse of high-reliability clinical/genomics automation |
| **Tecan** | Fluent, Freedom EVO, Resolvex, Spark | See §3; also a large OEM/partnering business building instruments for others |
| **Chemspeed** (now **part of Bruker**) | Automated *synthesis* and formulation, not just pipetting | Product families **CRYSTAL POWDERDOSE**, **CRYSTAL SWILE** (gravimetric solid dosing), **FLEX ISYNTH** (synthesis workstation), **FLEX AUTOPLANT** (process), **FLEX EP**, **ARKSUITE** software. Customers named: **Merck KGaA, Astellas**. ~25 years old |
| **Unchained Labs** | Lunatic, Uncle, Big Tuna, Stunner — biologics characterization | Site 404'd in-session; ownership **[UNVERIFIED]** |
| **Andrew Alliance** | Pipetting robot ("Andrew+"), OneLab cloud protocol software | Acquired by **Waters for $77.4 M in 2020** — i.e. an instrument giant bought the protocol-authoring layer |
| **Automata** | **LINQ** platform: LINQ Bench (modular linear-track bench, "800,000+ configurations"), LINQ Canvas (node-based no-code workflow designer), **Python SDK**, MCP connectivity for AI agents | Customers: **Francis Crick Institute, Royal Marsden NHS FT, Lonza, Bit.bio, Earlham Institute, CellVoyant**. Claims 3× throughput in same footprint, **95.25% reduction in manual interactions**, 5× throughput on specific assays. UK (London + Cambridge MA) |

### 4.2 Cloud labs
- **Emerald Cloud Lab** (Austin/South SF): **200+ instrument models** (HPLC, FPLC, GC, MS, NMR, PCR, qPCR, ELISA, flow cytometry), **ECL Command Center with 4,500+ functions**, "24 hours a day, 365 days a year." Experiments are written in a Mathematica-derived **Symbolic Lab Language**. Pricing not published (academic packages → enterprise subscriptions). Site presents as operational as of Sept 2026.
- **Strateos**: offered "Control Our Lab / Control Your Lab / Build Your Lab"; authored **Autoprotocol**. **Their site's most recent news is from 2023 and one event in Nov 2024 — no 2025–2026 activity.** Treat as dormant/wound-down absent contrary evidence.
- **Arctoris** (Abingdon, UK): "Partnership Research Organisation" running the **Ulysses** automated wet-lab biology platform, selling *AI-ready data generation* rather than robot time.
- **Ginkgo Datapoints** (Ginkgo Bioworks): sells purpose-built AI training datasets from automated foundry capacity. Page did not resolve in-session; treat specifics as **[UNVERIFIED]**.

The economically important observation: **the cloud-lab-as-utility model has not worked** (Strateos), while **the data-generation-as-product model is alive** (Arctoris, Ginkgo Datapoints). Customers buy answers, not robot-hours.

### 4.3 Academic / national-lab autonomous labs — what was actually demonstrated

**Berkeley A-Lab** — Szymanski, Rendy, Fei, … Ceder, *Nature* **624**, 86–91 (2023), DOI 10.1038/s41586-023-06734-w, PMC10700133.
Claim: over **17 days of continuous operation**, realized **41 novel compounds from 58 targets** (oxides and phosphates), targets from Materials Project + Google DeepMind ab-initio phase stability; recipes proposed by NLP models trained on literature; optimized by active learning grounded in thermodynamics; product ID by automated Rietveld refinement of powder XRD.

**The critique** — Leeman, Liu, Stiles, S. B. Lee, Bhatt, Schoop, **Palgrave**, "Challenges in High-Throughput Inorganic Materials Prediction and Autonomous Synthesis," *PRX Energy* **3**, 011002 (2024), DOI 10.1103/prxenergy.3.011002 (**75 citations**). They examined the **43 claimed novel materials** and found **four classes of analytical shortfall**, concluding that **no genuinely new materials were produced**. Specifically:
1. **Automated Rietveld analysis of powder XRD is not reliable enough** to assert phase novelty without human review — fits were accepted that a solid-state chemist would reject.
2. **Disorder was mishandled**: "two thirds of the claimed successful materials are likely to be **known compositionally disordered versions** of the predicted ordered compounds" — i.e. the DFT pipeline predicted an ordered supercell of an already-known solid solution and the analysis called it new.
3. Composition/site-sharing was not modelled, so predicted "new" phases were really alloys already in the ICSD.
4. Their two prescriptions: better AI tools for XRD analysis, and better computational treatment of elemental disorder.

**This is the single most important lesson for auto-generated protocols**: the failure was not in *doing* the experiment, it was in *interpreting* it. An autonomous loop with a weak characterization/verification stage manufactures false positives at machine speed.

**Coscientist** — Boiko, MacKnight, Kline, Gomes, *Nature* (2023), DOI 10.1038/s41586-023-06792-0, PMC10733136. GPT-4 driven agent with internet search, documentation search, code execution and instrument control; six tasks including **autonomous optimization of palladium-catalysed cross-couplings** on a liquid handler. Honest framing in the paper itself: "(semi-)autonomous."

**Chemputer / Chemify** (Lee Cronin, Glasgow) — the most developed *chemical* (not biological) automation stack, and the one whose abstraction layer you should study hardest:
- Šiaučiulis, Knittl-Frank, Mehr, Clarke, Cronin, "Reaction blueprints and logical control flow for parallelized chiral synthesis in the Chemputer," *Nat. Commun.* **15**, 10261 (2024) — introduces **blueprints as the chemical analogue of functions**, plus control flow.
- Leonov, Hammer, Lach, Mehr et al., "An integrated self-optimizing programmable chemical synthesis and reaction engine," *Nat. Commun.* **15**, 1240 (2024) — **seven sensors**, closed-loop optimization, discovery of new molecules.
- Gahler, Thomas, Lach, Cronin, "Achieving Operational Universality through a Turing Complete Chemputer," *JACS Au* **6**(1), 460–468 (2026) — formal claim of Turing completeness for the XDL execution model.
- Pagel, Jirasek, Cronin, "Verification and execution of the scientific literature via chemputation augmented by large language models," *Commun. Chem.* **9**, 191 (2026) — **LLMs extract procedures and analytical data from papers, translate to universal XDL, and execute on robots.** This is directly adjacent to DeepRealm's (2).
- Applications: molecular machines/rotaxanes (Rauschen et al., *Chem* **11**, 102504, 2025); **kinase inhibitors for KRAS-mutant colorectal cancer** via SNAr + Suzuki (Badmos et al., *Commun. Biol.* **9**, 874, 2026); automated reaction kinetics (Matysiak et al., *Angew. Chem.* **63**, e202315207, 2024).
- Chemify (the company) operates the **Maryhill Chemifarm** and an Advanced Research Centre in Glasgow. Funding/customers not disclosed on their site.

**Toronto Acceleration Consortium**: claims **30+ SDLs operating globally**, **60+ partners** (Amii, Merck, IBM, AWS, Thermo Fisher, IVADO, UBC, Unilever, UHN), **200+ members**, and headline claims of **10–100× faster and 10–100× cheaper** discovery. Treat 10–100× as marketing; the peer-reviewed evidence does not support it in general.

**Argonne Polybot**, **NC State (Abolhasani) flow-based self-driving labs** — pages did not resolve in-session; specifics **[UNVERIFIED]**.

### 4.4 The 2026 reality check on LLM-driven experimentation
Cooper, Yeow, Xiao, Zhu, Cissé, Evangelopoulos, Boott — **"Large language models do not replace chemists in a closed-loop catalysis experiment,"** Research Square preprint, 2026, DOI 10.21203/rs.3.rs-10032842/v1. Benchmarked **GPT-5.1 against human chemistry experts** on a **25-dimensional** robotic catalysis optimization. Results: the LLM "reasoned **35 times faster** and was estimated to be around **1,900 times less expensive** than human reasoning," but **human experts found more active catalyst formulations**. Documented failure modes: **costly silent errors, logical inconsistencies, and apparent memory limitations.** Conclusion: machine speed + expert oversight, not replacement.

Corroborating 2025–2026 literature: a *Chemical Science* (2026) paper on **multi-task scheduling** finds conventional scheduling algorithms "do not adequately account for scientific constraints," risking data quality (i.e. the robot runs the samples in an order that invalidates them); a 2025 paper builds **a visual dataset for anomaly detection in SDLs** because "detecting anomalies in events, object states, and environmental conditions remains challenging"; a *Clin. Pharmacol. Ther.* (2026) piece notes existing governance "does not address the failure modes that accompany delegation of scientific judgment."

**Synthesis: the documented failure modes of autonomous labs are (a) characterization/interpretation error, (b) silent reasoning errors with no error signal, (c) scheduling that violates scientific constraints, (d) physical anomalies the system cannot perceive, (e) no governance for who is accountable.** None of these are solved by a better generative model. All of them are solvable by a better *verification and constraint* layer — which is a product.

---

## 5. Protocol and data standards (the interop layer)

| Standard | Scope | Verified detail |
|---|---|---|
| **XDL 2.0** (χDL) | Hardware-independent executable chemical synthesis | Sections: file stub, metadata, **Parameters, Reagents, Procedure** (+ Hardware). Step vocabulary includes `Add`, `Separate`, `Transfer`, `StartStir`/`Stir`/`StopStir`, `HeatChill`/`HeatChillToTemp`/`Start`/`StopHeatChill`, `EvacuateAndRefill`, `Purge`/`Start`/`StopPurge`, `Filter`, `FilterThrough`, `WashSolid`, `Wait`, `Repeat`, `CleanVessel`, `Crystallize`, `Dissolve`, `Dry`, `Evaporate`, `Irradiate`, `Precipitate`, `ResetHandling`, `RunColumn`. Supports **blueprints** (reusable templates ≈ functions), **equivalents-based scaling**, and **parallel step scheduling**. Maintained by Cronin group / Chemify |
| **Autoprotocol** | JSON protocol description for automated biology | Created by **Strateos** (formerly Transcriptic); open source. Vendor now dormant — the standard outlived the company |
| **SiLA 2** (v1.1) | Instrument ↔ software control | **HTTP/2 + Protocol Buffers + gRPC**. Three parts: **Core** (design goals, errors, data types, security, auth, discovery), **Mapping**, **Features**. Servers expose **Features** containing **Commands** and **Properties**. Reference implementations in **C#, Java, Python** on GitLab. v1.1 adds a **server-initiated connection method** for cloud/isolated lab networks. **Free and open licensing.** Documented interop with ASTM-AnIML |
| **AnIML** | Analytical data interchange | **ASTM E13.15** XML standard. Four parts: core schema, technique-specific schemas, **Technique Definition Documents** (constraints per method), and vendor/institution extensions. Still described as "emerging" |
| **ISA-Tab** | Experiment metadata | Three tab-separated file levels: **Investigation `i_*.txt` → Study `s_*.txt` → Assay `a_*.txt`**. UTF-8, U+0009 tab delimiter, ISO8601 dates, `Characteristics[...]`, `Parameter Value[...]`, `Comment[...]` column syntax. Assay-specific columns for microarray, gel electrophoresis, MS |
| **Allotrope** (ADF / ADM / AFO / **ASM**) | Vendor-neutral analytical data + ontology | Consortium model; **ASM Certification Program** for vendors; downloadable "Data Models and Domains." Member list and fees are behind login — membership is expensive and enterprise-only **[UNVERIFIED cost]** |

**Practical read:** SiLA 2 is the only one with a clean, modern, machine-consumable contract (gRPC + protobuf + reference SDKs in three languages). XDL is the only one that describes *chemistry as a program* rather than *data as a file*. AnIML and Allotrope are where instrument output should land. ISA-Tab is where study metadata should land. **A DeepRealm protocol object should compile down to XDL for the chemistry, SiLA 2 calls for the devices, and ISA-Tab/AnIML for the record.**

---

## 6. India: where the physical execution actually is

| Company | Market cap (2026-09-10) | Revenue TTM | Note |
|---|---|---|---|
| **Divi's Laboratories** | **₹2.51 T** (~$28.4 B **[UNVERIFIED FX]**) | **₹112.30 B** (+16.3%) | Generic APIs + custom synthesis; Q1 FY27 growth "led by custom synthesis" |
| **Sai Life Sciences** | **₹355.4 B** | **₹22.50 B** (+17.7%) | CRDMO; FY2026 revenue ₹21.92 B, **+29.4% YoY** |
| **Syngene International** | **₹152.9 B** | **₹36.00 B** (−3.4%) | Biocon subsidiary, founded 1993, ~**6,692 employees**; serves 8 of top-10 global pharma (Amgen, Zoetis, GSK, BMS). **FY26 revenue fell 16% YoY on loss of a major biologics customer + client attrition**; recovery guided to FY2028 |

Also relevant and un-quantified here: **Aragen Life Sciences, TCG Lifesciences, Jubilant Biosys** (a named CDD Vault customer), **Piramal Pharma Solutions, Anthem Biosciences, Neuland Labs, Laurus Labs**. India is where a simulation-to-synthesis system can actually buy bench hours cheaply — a scientist-hour at an Indian CRO is roughly 1/4–1/6 of a US one **[UNVERIFIED ratio]**.

The **Syngene FY26 revenue decline is a strategically important datapoint**: CRO revenue is concentrated and fragile. A platform that brings *demand* (validated protocols + candidate pipelines) to Indian CROs is selling into a market with idle capacity and an urgent need for differentiation.

---

## 7. Data sources for automated pipelines

Ranked by leverage for a "candidate → recipe → executable protocol" system.

### Tier 1 — free, structured, immediately harvestable
- **Open Reaction Database (ORD)** — reactions as **Protocol Buffers in Parquet**; Git LFS with a **Hugging Face mirror** (no LFS config needed); `uspto-grants` alone is **1.8 M reactions / 1.1 GB** consolidated from 489 monthly datasets; **dual licence: CC-BY-SA-4.0 for data, Apache-2.0 for code**; `ord_schema` Python lib converts to `.pbtxt`/JSON. **This is the single best free reaction-conditions corpus and it is protobuf-typed, i.e. pipeline-native.**
- **PubChem** — PUG-REST + PUG-View + FTP bulk. Public domain. Dynamic request throttling (per-second and per-minute caps).
- **NCBI E-utilities / PubMed / PMC** — **max 3 requests/sec** without an API key (10/s with a key **[UNVERIFIED]**); bulk >100 requests must run 21:00–05:00 ET weekdays or weekends; must send `tool` and `email` params. Sequence/molecular data unrestricted; PMC/Bookshelf/OMIM are third-party copyrighted.
- **ChEMBL** — REST web services + Beaker cheminformatics utils; full Postgres/MySQL dumps; CC-BY-SA.
- **Materials Project** — `mp-api`, free with an API key. (Page 403'd in-session; specifics **[UNVERIFIED]**.) Peers: **OQMD, AFLOW, NOMAD, Crystallography Open Database (COD)** — all free.
- **protocols.io** — versioned, DOI'd, machine-readable protocols with a public API. **[UNVERIFIED terms]**
- **ClinicalTrials.gov API**, **openFDA** (drug labels, adverse events, **enforcement/recalls**), **DailyMed**, **Orange Book**.
- **ECHA REACH registered-substance dossiers** — free, per-substance tonnage bands, identified uses, tox/ecotox endpoints, and manufacturing/processing conditions. Massively underused for "how is this chemical actually made and handled at scale."
- **EPA**: **TRI** (facility-level chemical releases), **CDR** (Chemical Data Reporting — who manufactures/imports what, in what volume), **RCRAInfo** (hazardous waste generators/handlers), **ECHO** (enforcement). All bulk-downloadable.
- **USPTO PatentsView + bulk full text**; **EPO OPS API**; **Google Patents on BigQuery**. Reaction extraction from patent text (Lowe's USPTO dataset, CC0) is the classic pipeline.

### Tier 2 — the differentiated, hard-to-get sources
- **Accreditation scope documents.** Every ISO/IEC 17025 lab publishes a *scope of accreditation* listing the exact test methods it is authorized to run. **NABL** (India), **A2LA**/**ANAB** (US), **UKAS** (UK), **DAkkS** (DE) all publish searchable directories with downloadable scope PDFs. **Scraping these gives you a global map of protocol → lab that can physically execute it, with method-level granularity.** I am not aware of anyone having built this. It is the closest thing to an "execution layer index" and it is free.
- **FDA inspection data**: Data Dashboard (inspections, classifications), **Form 483 observations** and **Warning Letters** (published). This is a corpus of *how labs actually fail* — invaluable for building a protocol-risk model.
- **Supplier catalogs and availability**: Sigma-Aldrich/Merck, Thermo/Fisher, TCI, Combi-Blocks, **Enamine REAL** (make-on-demand space), Mcule, Molport, **eMolecules**, Chemspace. These give price, pack size, lead time, and purity. Scraping terms vary; some offer paid APIs. **This turns "propose a molecule" into "propose a molecule whose starting materials are in stock at ₹X and arrive in Y days."**
- **SDS documents** (vendor PDFs, GHS-structured): hazard class, incompatibilities, PPE, storage class, disposal. Parseable at scale; directly feeds an EHS-annotation layer on generated protocols.
- **Instrument/consumable part catalogs** (Waters, Agilent, Thermo columns) — needed to make a protocol *orderable*.
- **Used-instrument marketplaces** (LabX, BiotechEquip) — price signals and a proxy for installed base.
- **Job postings + accreditation scopes + FDA establishment registration**, joined, give a capability map of every lab in a region.

### Tier 3 — paid, high-value
- **Reaxys** (Elsevier): **1 B+ chemistry data points**; 105 patent offices; substances from new patents in **5 days**; **API, MCP and flat-file access available as a separate licence**. This is the highest-quality reaction-conditions source and it now ships an MCP endpoint — i.e. it is explicitly agent-ready. Price by negotiation **[UNVERIFIED]**.
- **CAS SciFinder / CAS Content Collection**: substances, reactions, regulatory, spectra, supplier data; AI retrosynthesis. Institutional licence **[UNVERIFIED price]**.
- **ICSD** (inorganic crystal structures) and **CSD** (Cambridge, organic/metal-organic) — both paid, both essential for the *novelty verification* problem that sank the A-Lab.
- **Pistachio / NextMove** reaction dataset; **Informa/Citeline Pharmaprojects**; **Evaluate**; **Clarivate Cortellis**.

---

## 8. Where DeepRealm could win

1. **The verification layer, not the generation layer.** The A-Lab failure and the 2026 LLM-vs-chemist result both say the same thing: generation is cheap and adequate; *interpretation is where the loop breaks.* A service that takes a claimed result (a PXRD pattern, an LC-MS trace, an NMR) plus a claimed target and returns a calibrated "is this actually the thing, and is it actually new" verdict — checked against ICSD/CSD/COD for disorder-aware novelty — is a defensible product that the incumbents demonstrably do not have.
2. **Protocol compilation to XDL + SiLA 2.** DeepRealm's simulation output should not be prose. It should be an XDL document with `Parameters`/`Reagents`/`Procedure`, resolved against a real supplier catalog (prices, lead times, pack sizes), annotated with GHS hazards from parsed SDS, checked against balance minimum-weight and reactor volume constraints, and emitted with an ISA-Tab study skeleton. Cronin's group already showed LLM→XDL→robot works (*Commun. Chem.* 9:191, 2026); nobody has industrialized it with sourcing and EHS attached.
3. **The execution-layer index.** Scrape NABL/A2LA/UKAS/ANAB accreditation scopes + FDA establishment registrations + CRO capability pages into a searchable "which lab on earth can run this protocol tomorrow, at what accreditation level, in what country." Pair with Indian CRO capacity (Syngene down 16% YoY — hungry) and you have both a routing engine and a business-development asset.
4. **Sell answers, not robot time.** Strateos (cloud-lab-as-utility) went quiet; Arctoris and Ginkgo Datapoints (data-as-product) did not. Do not build a lab; broker validated protocols into existing labs and sell the resulting dataset.
5. **India cost arbitrage on the physical leg.** Candidate generation is compute; recipe validation is bench-hours. Indian CRDMO bench-hours are a fraction of US/EU cost, and the CRDMO sector is publicly hunting for differentiated demand.
6. **Own the reaction-conditions corpus.** ORD is protobuf-typed, CC-BY-SA, and mirrored on Hugging Face — you can ingest it in an afternoon. Extend it with patent-extracted and literature-extracted reactions and you have the training substrate for condition prediction without paying Elsevier or CAS.

---

## 9. Open questions to close next

1. What is Benchling's actual ARR and valuation post-2024? (Site publishes nothing; Crunchbase 403'd.)
2. Confirm STARLIMS' and LabVantage's current PE owners and revenue.
3. What did Siemens actually disclose about Dotmatics' ARR and growth at the $5.1 B acquisition? (Press release URL 404'd.)
4. Exact Waters–BD deal value, ownership split and combined revenue guidance.
5. Is Emerald Cloud Lab still commercially operating in 2026, and at what price per experiment? Is Strateos formally wound down?
6. Bruker's acquisition date and terms for Chemspeed.
7. Allotrope membership fee tiers and current member list — is ADF worth adopting or is ASM (the lighter JSON model) sufficient?
8. Reaxys API/MCP and CAS list pricing for a small commercial entity in India.
9. protocols.io API terms for commercial bulk harvest.
10. Whether NABL publishes machine-readable scope data or only PDFs (determines pipeline cost).
11. Argonne Polybot and NC State (Abolhasani) — what was actually demonstrated, with numbers.
12. Recurring-revenue percentages for Agilent CrossLab and Waters chemistry/service, line-item from the FY2025 10-Ks.

---

## Sources

- Agilent 10-K FY2025 (filed 2025-12-22): https://www.sec.gov/Archives/edgar/data/1090872/000109087225000087/a-20251031.htm
- Agilent EDGAR filing index: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001090872&type=10-K
- Agilent (Wikipedia): https://en.wikipedia.org/wiki/Agilent_Technologies
- Waters Corporation (Wikipedia): https://en.wikipedia.org/wiki/Waters_Corporation
- Becton Dickinson (Wikipedia): https://en.wikipedia.org/wiki/Becton_Dickinson
- Dotmatics (Wikipedia): https://en.wikipedia.org/wiki/Dotmatics
- Market data (all as of 2026-09-10): https://stockanalysis.com/stocks/a/ · /wat/ · /brkr/ · /tmo/ · /mtd/ · /rvty/ · /dhr/ · /sdgr/ · /cert/ · https://stockanalysis.com/quote/tyo/7701/ · /swx/TECN/ · /etr/SRT3/ · /nse/SYNGENE/ · /nse/DIVISLAB/ · /nse/SAILIFE/
- LabWare: https://www.labware.com/
- STARLIMS: https://www.starlims.com/
- Sapio Sciences: https://www.sapiosciences.com/
- Scispot pricing: https://www.scispot.com/pricing
- SciSure (ex-eLabNext): https://www.scisure.com/
- Benchling pricing: https://www.benchling.com/pricing
- CDD Vault: https://www.collaborativedrug.com/
- Schrödinger LiveDesign: https://www.schrodinger.com/platform/products/livedesign/
- Chemaxon → Certara: https://www.certara.com/cxn/pricing
- Opentrons Flex: https://www.opentrons.com/products/robots/flex/
- Chemspeed (Bruker): https://www.chemspeed.com/
- Automata LINQ: https://automata.tech/
- Emerald Cloud Lab: https://www.emeraldcloudlab.com/
- Strateos: https://www.strateos.com/
- Arctoris: https://www.arctoris.com/
- Acceleration Consortium: https://acceleration.utoronto.ca/
- A-Lab, Szymanski et al., Nature 624:86–91 (2023): https://doi.org/10.1038/s41586-023-06734-w · PMC10700133
- Leeman, …, Palgrave, PRX Energy 3:011002 (2024): https://doi.org/10.1103/PRXEnergy.3.011002
- Coscientist, Boiko et al., Nature (2023): https://doi.org/10.1038/s41586-023-06792-0 · PMC10733136
- Cooper et al., "LLMs do not replace chemists in a closed-loop catalysis experiment," Research Square (2026): https://doi.org/10.21203/rs.3.rs-10032842/v1
- Šiaučiulis et al., Nat. Commun. 15:10261 (2024); Leonov et al., Nat. Commun. 15:1240 (2024); Gahler et al., JACS Au 6:460–468 (2026); Pagel/Jirasek/Cronin, Commun. Chem. 9:191 (2026); Rauschen et al., Chem 11:102504 (2025); Badmos et al., Commun. Biol. 9:874 (2026); Matysiak et al., Angew. Chem. 63:e202315207 (2024) — via Europe PMC
- Chemify: https://www.chemify.io/
- XDL 2.0 standard: https://croningroup.gitlab.io/chemputer/xdl/standard/index.html
- SiLA 2: https://sila-standard.com/standards/
- AnIML (ASTM E13.15): https://www.animl.org/
- ISA-Tab spec: https://isa-specs.readthedocs.io/en/latest/isatab.html
- Allotrope Foundation: http://allotropefoundation.org/
- 21 CFR Part 11 (eCFR API): https://www.ecfr.gov/api/versioner/v1/full/2026-01-01/title-21.xml?part=11
- NCBI usage policies / E-utilities rate limits: https://www.ncbi.nlm.nih.gov/home/about/policies/
- PubChem programmatic access: https://pubchem.ncbi.nlm.nih.gov/docs/programmatic-access
- ChEMBL web services: https://chembl.gitbook.io/chembl-interface-documentation/web-services
- Open Reaction Database: https://open-reaction-database.org/ · https://docs.open-reaction-database.org/en/latest/ · https://github.com/open-reaction-database/ord-data
- Reaxys: https://www.elsevier.com/products/reaxys
- CAS SciFinder: https://www.cas.org/solutions/cas-scifinder-discovery-platform/cas-scifinder
- LIMS overview (Wikipedia): https://en.wikipedia.org/wiki/Laboratory_information_management_system
- ELN overview (Wikipedia): https://en.wikipedia.org/wiki/Electronic_lab_notebook
- ELN market size: https://www.marketsandmarkets.com/Market-Reports/electronic-lab-notebook-market-241748554.html
- Laboratory informatics market: https://www.precedenceresearch.com/laboratory-informatics-market
- Syngene International: https://www.syngeneintl.com/investors/ · https://en.wikipedia.org/wiki/Syngene_International
