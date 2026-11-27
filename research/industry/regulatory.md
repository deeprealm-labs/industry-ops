# REGULATION — The Gate Every New Molecule and Material Must Pass

**Dossier for DeepRealm Labs · compiled 2026-09-10/11 · analyst: research subagent**
**Scope:** chemicals (REACH / TSCA / K-REACH / China MEE / India CMSR / CLP-GHS / PFAS), pharma (IND-CTA / ICH / cGMP / Orange Book / DMF / ANDA-NDA-505(b)(2) / nitrosamines), materials qualification (food contact, ISO 10993, RoHS-SVHC, UL, AMS-Nadcap, IATF 16949-PPAP), and the public regulatory databases a pipeline can harvest.

> **Method note.** Figures marked ✅ were pulled from a primary or near-primary source during this research session (EUR-Lex full texts, epa.gov, fda.gov, clinicaltrials.gov API, api.fda.gov, data.europa.eu, ema.europa.eu). Figures marked **[UNVERIFIED]** are from analyst domain knowledge and could **not** be confirmed today — ECHA's entire web estate (echa.europa.eu, chem.echa.europa.eu) is behind an Azure WAF that returns HTTP 403 to non-browser clients, including the Internet Archive's crawler. **This WAF is itself a first-class engineering finding for DeepRealm: any ECHA-facing pipeline needs a headless browser or a commercial data reseller, not plain HTTP.**

---

## 0. The one-paragraph thesis

A simulation is worthless commercially until it survives a regulatory gate, and the gate is almost never about whether the molecule *works* — it is about whether you can produce a **dossier**: a structured, traceable, GLP/GMP-attributable body of physicochemical, toxicological, ecotoxicological, manufacturing and impurity data, in a machine-readable format the agency mandates (IUCLID for REACH, eCTD for FDA/EMA, PPAP binders for automotive). The bottleneck for a candidate-generation company is therefore not "can I find the molecule" but "**can I predict which dossier this molecule will require, what that dossier will cost, and how long it will take**". That is a *modellable, harvestable, monetisable* problem — and it is the single highest-leverage adjacency to DeepRealm's stated pivot.

---

## 1. CHEMICALS

### 1.1 EU REACH — Regulation (EC) No 1907/2006

**Rule of the road:** *No data, no market.* Anyone manufacturing or importing ≥1 tonne/year of a substance into the EU/EEA must register it with ECHA before placing it on the market. Non-EU manufacturers must appoint an **Only Representative (OR)** established in the EU.

**Tonnage bands drive the data requirements** (REACH Annexes VII–X, cumulative):

| Band | Annex | Core data set | Typical study count |
|---|---|---|---|
| 1–10 t/y | VII | Substance ID + physchem (mp, bp, density, vapour pressure, water solubility, log Kow, flash point, flammability, granulometry), skin/eye irritation (in vitro), skin sensitisation, in vitro gene mutation in bacteria (Ames), acute aquatic invertebrate (Daphnia), algal growth inhibition, ready biodegradability | ~15–20 endpoints |
| 10–100 t/y | VIII | + acute toxicity (oral + one other route), in vitro cytogenicity + mammalian gene mutation, 28-day repeated dose, screening repro/dev tox (OECD 421/422), short-term fish tox, activated sludge respiration inhibition, hydrolysis, adsorption/desorption screening | ~30 endpoints |
| 100–1 000 t/y | IX | + sub-chronic 90-day repeated dose, pre-natal developmental toxicity (one species), long-term Daphnia + fish, simulation biodegradation in water/soil/sediment, bioaccumulation in fish, terrestrial tox (earthworm/plant/microorganism) | ~45 endpoints |
| >1 000 t/y | X | + Extended One-Generation Reproductive Toxicity Study (EOGRTS, OECD 443), second-species pre-natal dev tox, possible carcinogenicity bioassay, long-term terrestrial + sediment tox, further degradation studies | ~60+ endpoints |

Annexes IX and X studies must be **proposed** to ECHA as a *testing proposal* and approved before they run (Art. 40) — a hard 6–18-month gate on top of the study duration itself. Vertebrate testing is subject to a **mandatory data-sharing / last-resort rule**; you must use an existing study if one exists, which forces you into the **SIEF / joint submission** and a **Letter of Access (LoA)** negotiation with the lead registrant.

**ECHA registration fees — current, effective 5 November 2025** (Commission Implementing Regulation (EU) **2025/2067** of 15 Oct 2025, amending Reg. (EC) 340/2008). ✅ *Extracted from EUR-Lex full text.* Note the sharp asymmetry: **standard fees rose ~19.5%; SME reduced fees were left untouched** — a deliberate policy nudge toward SME registration.

| Tonnage band | Standard, individual | Standard, joint | Medium (joint) | Small (joint) | Micro (joint) |
|---|---|---|---|---|---|
| 1–10 t | €2,078 | €1,558 | €848 | €457 | €65 |
| 10–100 t | €5,585 | €4,190 | €2,279 | €1,227 | €175 |
| 100–1,000 t | €14,939 | €11,204 | €6,094 | €3,282 | €469 |
| >1,000 t | €40,270 | €30,202 | €16,428 | €8,846 | €1,264 |

Other current fees ✅: 1–10 t registration with a **full Annex VII** dataset is **free** (Art. 74(2) REACH). Isolated intermediates (Art. 17/18/19) flat **€2,078** individual / €1,558 joint. **PPORD notification €650** (5-year R&D exemption, extendable; extension charge €1,299). Tonnage-band upgrade 1–10 t → >1,000 t: **€38,192** individual. Confidentiality claim on a robust study summary: **€5,846**. **Authorisation application (Art. 62): base fee €64,650 + €12,930 per extra substance + €58,185 per extra use**; review report charge identical. A new reduced track for **legacy spare parts / repair of no-longer-produced articles** halves this to a €32,325 base. Appeals: €2,392–€7,175. From **5 February 2027** SME status must be recognised by ECHA **at least two months before** the fee-triggering submission — a real planning trap.

**The fee is the small number.** The dossier itself dominates:
- Analytical substance identification (Art. 10(a)(ii), spectra + purity + impurity profile ≥0.1%): typically €5k–€20k **[UNVERIFIED]**
- LoA to a joint-submission dataset: routinely €5k–€30k for low bands, €30k–€150k+ for Annex IX/X substances **[UNVERIFIED]**
- Generating a full Annex X dataset from scratch (no existing data): commonly cited at **€1M–€2.5M**, dominated by the EOGRTS (OECD 443, ~€1.2M–€1.6M) and any carcinogenicity bioassay (~€1M–€2M, ~2.5–3 years) **[UNVERIFIED — figures are industry-standard but I could not reach a citable source today]**
- **CSR (Chemical Safety Report) + Exposure Scenarios** required above 10 t/y: consultant cost €15k–€80k **[UNVERIFIED]**
- Only Representative retainer: €3k–€15k/year **[UNVERIFIED]**

**Elapsed time:** ECHA completeness check 3 weeks (or 3 months if a technical completeness check requires a resubmission); registration number issued if complete. But a from-scratch Annex IX/X programme is **3–6 years** end to end because the studies are serial (you cannot run a 90-day before you have the acute, cannot design the EOGRTS without the 28-day).

**Post-registration, the regulation keeps biting.** From the ECHA *REACH and CLP Report 2026* (covering 2021–2025, via secondary summary — treat as near-primary): **18,911 initial registrations** and **45,189 dossier updates** received; **1,528 compliance checks** concluded producing **1,198 decisions with 6,693 information requests**; **161 substance evaluations** completed; and critically **54% of active registrations were never updated during 2021–2025**, 16% not in ten years. Translation: the industry's registered dataset is stale, and ECHA is now enforcing maintenance. **This is a harvestable market signal.**

### 1.2 SVHC, Authorisation and Restriction — the escalation ladder

1. **Candidate List (SVHC)** — substances meeting Art. 57 criteria (CMR 1A/1B, PBT, vPvB, endocrine disruptors, equivalent concern). **253 substances as of the 4 February 2026 update** ✅ (added: **n-hexane**, CAS 110-54-3, STOT-RE; and the group of 9 salts of **4,4′-[2,2,2-trifluoro-1-(trifluoromethyl)ethylidene]diphenol** — bisphenol AF — repro tox). Listing immediately triggers: **Art. 33** supply-chain communication above **0.1% w/w** in articles (consumer request answered within 45 days); **Art. 7(2)** notification to ECHA if >0.1% w/w *and* >1 t/y per actor, within 6 months of listing; and mandatory entry in the **SCIP** database (Waste Framework Directive), which is **publicly searchable** — a rare open window into competitors' bills of materials.
2. **Authorisation List (Annex XIV)** — a sunset date after which use is banned unless an authorisation is granted. Application fee €64,650 base ✅ plus an Analysis of Alternatives + Socio-Economic Analysis; typical total cost of an authorisation dossier €0.5M–€2M and 18–24 months of ECHA/RAC/SEAC/Commission process **[UNVERIFIED]**.
3. **Restriction (Annex XVII)** — an outright conditional ban on manufacture/placing on market/use, applying to everyone including importers of articles. The heavyweight instrument.

### 1.3 The EU universal PFAS restriction — the biggest live materials event

This is the single most consequential regulatory action in the materials industry right now. Verified chronology ✅:

- **2023:** restriction dossier submitted by **five Member States** (DE, DK, NL, NO, SE) proposing a **group restriction on all PFAS**, initially 15 sectors.
- **2025:** revised proposal by the same five states, expanded to **15 original + 8 additional sectors**.
- **2 March 2026: RAC (Committee for Risk Assessment) final opinion** — backs **Restriction Option 1, a full ban** with an **18-month transition**, and **rejects a derogation for "degradable PFAS"**.
- **26 March 2026: SEAC draft opinion published** — favours **RO2 (ban with use-specific derogations)** as most appropriate, while stating proportionality **cannot be confirmed because of significant data gaps**.
- **Public consultation on the SEAC draft opinion: 60 days, closed 25 May 2026.**
- **SEAC final opinion expected end-2026**, then Commission legislative proposal → REACH Committee → Parliament/Council scrutiny. Entry into force realistically **2028–2029**, with transitions running to the mid-2030s.

**Scope:** the proposal would cover **more than ten thousand substances** ✅ under a broad OECD-style PFAS definition (any substance with at least one fully fluorinated methyl or methylene carbon) at very low thresholds. Proposed derogation shape ✅: **time-unlimited** exemption for **active pharmaceutical ingredients** (human and veterinary); **time-limited 6.5–23.5 years** for medical-device components, ophthalmic treatments and certain packaging; **no derogation for food-contact materials or cosmetics**. Fluoropolymers (PTFE, PVDF, FEP, PFA), fluorinated refrigerants, fluorosurfactants, semiconductor photoresists, Li-ion battery binders and electrolyte salts (PVDF, LiFSI/LiTFSI), aerospace seals and hydraulic fluids, and chrome-plating mist suppressants are all in scope.

**Parallel US action:** EPA's **TSCA §8(a)(7) PFAS reporting rule** requires anyone who manufactured or *imported* PFAS — **including PFAS inside articles** — in **any year since 1 January 2011** to report chemical identity, volumes, uses, byproducts, worker exposure, disposal and any health/environmental effects data. After the May 2025 interim final rule and an April 2026 final rule adding 60 days, the deadlines are ✅ **13 October 2026** for most manufacturers and **13 April 2027** for small businesses reporting only imported PFAS in articles. There is **no de minimis and no exemption for R&D quantities or impurities** — the broadest chemical data call in TSCA history. The **Federal Register API** returned **396 PFAS-tagged documents** ✅ on query, with EPA SNUR proposals and new-chemicals notices flowing monthly.

**What this means for a candidate-generation platform:** "is this molecule PFAS under the OECD/ECHA definition?" is a **deterministic substructure query** you can run on any generated candidate. Building a PFAS-screen (plus SVHC, Annex XIV, Annex XVII, Prop 65, POPs, RoHS) as a *pre-filter on generation* is cheap, defensible and immediately saleable.

### 1.4 CLP / GHS and the SDS

**Regulation (EC) 1272/2008 (CLP)** implements the UN GHS in the EU; the US analogue is OSHA HazCom 29 CFR 1910.1200 (aligned to GHS Rev. 7 as of the 2024 final rule). Every substance placed on the market must be **classified** (physical, health, environmental hazard classes), **labelled** (pictogram, signal word, H-statements, P-statements), **packaged** appropriately, and **notified to the ECHA C&L Inventory**. CLP was amended in 2023 to add **ED HH / ED ENV / PBT / vPvB / PMT / vPvM** hazard classes — new, and directly relevant to any novel material.

The **Safety Data Sheet** (REACH Annex II, 16 sections) is the operational document that actually moves between companies. Above 10 t/y it must carry **exposure scenarios** as annexes (an "extended SDS", often 100+ pages). SDS authoring is a real cost line: €500–€3,000 per substance per language, and the EU requires all official languages of every member state you sell into **[UNVERIFIED]**. **This is an obvious LLM-automatable artefact and a natural DeepRealm product.**

### 1.5 US TSCA — the American gate

**The Inventory is the definition of "new".** As of the **July 2026** update ✅: **42,698 chemicals active** in US commerce and **44,043 inactive** (~86,741 total). Downloadable as CSV and MS Access ZIPs, refreshed roughly every six months. If your substance is not on it, it is a **new chemical** and needs a **Premanufacture Notice (PMN)** under TSCA §5, filed at least **90 days before manufacture or import**.

Unlike REACH, **TSCA requires no minimum test data** — you submit what you have. In practice EPA then applies structure-activity relationships and its New Chemicals Collaborative Research Program models, and the burden lands as a **§5(e) consent order** and/or a **Significant New Use Rule (SNUR)** constraining use, PPE, and release. The 90-day clock is routinely **suspended** by EPA for information requests; realistic median is **6–18 months** **[UNVERIFIED as a statistic — but the statutory 90 days is not what industry experiences]**. EPA must make one of five §5(a)(3) determinations (not likely to present unreasonable risk / insufficient information / may present unreasonable risk / substantial production with substantial exposure / etc.) before manufacture can start.

**TSCA fees** ✅ (epa.gov TSCA Fee Amounts, page updated 10 July 2026; small business ≈80% discount):

| Fee-triggering event | Standard | Small business |
|---|---|---|
| PMN / consolidated PMN | $37,000 | $6,480 |
| SNUN | $37,000 | $6,480 |
| MCAN (microbial) | $37,000 | $6,480 |
| LoREX, LVE, TME, Tier II, TERA, film articles | $10,870 | $2,180 |
| §4 test order | $25,000 | $5,000 |
| §4 test rule / enforceable consent agreement | $50,000 | $10,000 |
| EPA-initiated risk evaluation (§6) | $4,287,000 (two payments) | $857,000 |
| Manufacturer-requested RE, Work Plan chemical | 2 × $1,414,924 + 50% cost recovery | — |
| Manufacturer-requested RE, non-Work Plan | 2 × $2,829,847 + 100% cost recovery | — |

**Exemptions that matter for an R&D-stage company:** **R&D exemption** (40 CFR 720.36 — small quantities solely for R&D under a technically qualified individual, no PMN, but recordkeeping and worker notification required); **Low Volume Exemption (LVE)**, ≤10,000 kg/yr, 30-day review, $10,870; **LoREX** (low release and exposure); **Test Marketing Exemption (TME)**; **polymer exemption** (40 CFR 723.250 — self-executing if the polymer meets the exemption criteria, with an annual report; the single most-used doorway in the polymer industry). **Chemical Data Reporting (CDR)** then requires four-yearly volume/use reporting — the **next cycle is 2028, covering 2024–2027 production** ✅.

### 1.6 Other jurisdictions (compressed)

| Jurisdiction | Instrument | Key mechanics |
|---|---|---|
| **South Korea** | **K-REACH** (Act on Registration and Evaluation of Chemicals, as amended 2019) | Registration mandatory ≥1 t/y for both new **and existing** substances; existing-substance deadlines were phased 2021 (≥1,000 t & CMR ≥1 t), 2024 (100–1,000 t), and **2030 (1–100 t)**; new substances ≥0.1 t/y must register. Data requirements mirror REACH tiers. Reduced-data track below 1 t. **[UNVERIFIED — deadline specifics from domain knowledge]** |
| **China** | **MEE Order No. 12** (New Chemical Substance Environmental Management Registration Measures, in force 1 Jan 2021) | Three tiers: **Regular registration** (≥10 t/y, full data, ~6–12 months, National Registration Center for Chemicals review), **Simplified registration** (1–10 t/y), **Record/filing** (<1 t/y, polymers meeting exemption criteria, intermediates for export). IECSC is the existing-substance inventory. Requires a China-based agent for foreign manufacturers and, for regular registration, **domestic Chinese eco-tox testing data for some endpoints**. **[UNVERIFIED — mechanics from domain knowledge]** |
| **India** | **Chemicals (Management and Safety) Rules** (CMSR) — draft circulated 2020, revised drafts since; **still not notified as of 2026** **[UNVERIFIED — could not confirm current status today]** | Would create an India REACH: national chemical inventory, ≥1 t/y registration, an Indian Chemical Regulatory Authority, GHS-aligned classification. In the meantime India regulates via **Manufacture, Storage and Import of Hazardous Chemical Rules 1989**, the **Insecticides Act**, **Drugs & Cosmetics Act**, and **BIS** standards. **Practical consequence for DeepRealm: India is currently a low-friction jurisdiction for chemical innovation, and a first-mover data asset if CMSR lands.** |
| **UK** | **UK REACH** (post-Brexit) | Separate registration into HSE's "Comply with UK REACH" service; deadlines repeatedly extended (currently phased to 2026–2030 **[UNVERIFIED]**); UK operates its own fee table (hse.gov.uk/reach/fees-and-charges-table.htm) and its own Candidate List. Effectively **doubles** the EU cost for anyone selling into both. |

---

## 2. PHARMA

### 2.1 The path

**Discovery → IND/CTA → Phase I/II/III → NDA/BLA/MAA → approval → post-marketing.**

- **US IND** (21 CFR 312): a **30-day** default clock — you may begin dosing 30 days after FDA receipt unless FDA places a **clinical hold**. Contents: (1) **CMC** — drug substance/product manufacture, specifications, stability; (2) **Pharmacology/Toxicology** — GLP studies per **ICH M3(R2)** and the **S-series**; (3) **Clinical protocol + Investigator brochure**; (4) previous human experience.
- **EU CTA**: under **Regulation (EU) 536/2014**, all applications go through **CTIS**; the transition from the old Directive/EudraCT ended and **from 31 January 2025 all ongoing EU trials must be in CTIS** ✅. Single submission, coordinated Member State assessment, Part I (scientific) + Part II (national/ethics).
- **India CDSCO**: **New Drugs and Clinical Trials Rules, 2019** — CT applications via the **SUGAM** portal, statutory **30-working-day deemed approval** for applications involving drugs discovered in India; Form CT-04 (CT permission), CT-06, CT-21; local Phase III generally required for foreign new drugs unless waived; Ethics Committee registration mandatory.

### 2.2 The ICH stack — what actually governs your chemistry

| Series | Guideline | What it forces you to generate |
|---|---|---|
| **Q1A(R2)** | Stability testing of new drug substances & products | Long-term (25°C/60%RH, 12+ months), accelerated (40°C/75%RH, 6 months), intermediate; photostability (Q1B). **This alone is a 12–24-month calendar item you cannot compress.** |
| **Q2(R2)** | Analytical validation | Specificity, linearity, accuracy, precision, LOD/LOQ, robustness for every method |
| **Q3A/Q3B** | Impurities in new drug substances / products | Reporting 0.05%, identification 0.10%, qualification 0.15% thresholds (dose-dependent) |
| **Q3C(R9)** | Residual solvents | Class 1 (avoid), Class 2 (limited, PDE-based), Class 3 (≤5,000 ppm) |
| **Q3D(R2)** | Elemental impurities | PDEs for 24 elements by route; risk assessment mandatory for every product |
| **Q6A/Q6B** | Specifications | The acceptance criteria you must justify |
| **Q7** | GMP for APIs | The API manufacturing standard, incorporated by reference nearly everywhere |
| **Q8(R2)/Q9(R1)/Q10/Q11/Q12** | Pharmaceutical development, Quality Risk Management, Quality System, Drug substance development & manufacture, Lifecycle management | **QbD**: design space, CQAs, CPPs, control strategy, established conditions |
| **Q13** | Continuous manufacturing | The 2023 guideline that legitimised flow chemistry in regulated production |
| **Q14** | Analytical procedure development | Enhanced/QbD approach to analytical methods (adopted with Q2(R2)) |
| **M3(R2)** | Nonclinical safety studies for clinical trials | The timing map: what tox you need before Phase I/II/III |
| **M7(R2)** | **Assessment and control of DNA-reactive (mutagenic) impurities** | **The single most computationally relevant guideline in pharma.** Requires (Q)SAR assessment of *every* actual and potential impurity using **two complementary methodologies — one expert-rule-based (e.g. Derek Nexus) and one statistical (e.g. Sarah Nexus / Leadscope)** — against the bacterial mutagenicity endpoint, with expert review to resolve conflicts. Class 1–5 classification; the **TTC of 1.5 µg/day** for lifetime exposure with a Less-Than-Lifetime staircase. |
| **S1A–S1C, S2(R1), S3, S5(R3), S7A/B, S9, S11, S12** | Carcinogenicity, genotoxicity, TK/PK, repro tox, safety pharmacology, oncology, paediatric, gene therapy | The GLP tox battery |
| **E6(R3)** | Good Clinical Practice | The 2025-era revision of GCP |

**ICH M7 is a standing invitation for DeepRealm.** It mandates *computational* prediction as a regulatory deliverable, accepts it in lieu of testing, and requires a documented, auditable, dual-methodology workflow. A quantum-chemistry house that can do genuinely better DNA-reactivity prediction — and produce the M7-format expert-review dossier — is selling into an existing, mandatory, budgeted line item.

### 2.3 cGMP, Part 11, and data integrity

**21 CFR 210/211** (finished pharmaceuticals) and **ICH Q7** (APIs) are the manufacturing law. **21 CFR Part 11** governs electronic records and signatures: validated systems, audit trails (who, what, when, why, with no overwrite), record retention, and controls on open/closed systems. The EU equivalent is **EudraLex Volume 4 Annex 11**. The operative regulatory ideology is **ALCOA+** (Attributable, Legible, Contemporaneous, Original, Accurate, + Complete, Consistent, Enduring, Available). **Any DeepRealm system that generates a synthesis recipe or protocol destined for a GMP environment must be architected for Part 11 from day one — audit trails, versioned models, reproducible outputs, e-signature. Retrofitting this is a company-killer.**

### 2.4 The application types

| Route | Statute | What you must prove | FY2026 fee ✅ |
|---|---|---|---|
| **NDA 505(b)(1)** | FD&C §505(b)(1) | Full safety + efficacy from your own studies | **$4,682,003** (application requiring clinical data) |
| **NDA 505(b)(2)** | §505(b)(2) | Hybrid: rely partly on FDA's prior findings for a listed drug or published literature; bridge with your own data. New salt/ester/formulation/route/indication. Must address Orange Book patents. | $4,682,003 (or $2,341,002 if no clinical data) |
| **ANDA (generic)** | §505(j) | Same active, strength, dosage form, route; **bioequivalence** (90% CI of AUC/Cmax within 80–125%); Paragraph I–IV patent certifications; 180-day first-filer exclusivity | **$358,247** |
| **BLA / biosimilar** | PHS §351(a)/(k) | Full or "highly similar + no clinically meaningful differences" | BsUFA rates (separate schedule) |
| **Annual program fee** | PDUFA | Per prescription drug product | **$442,213** |
| **DMF (Type II, drug substance)** | 21 CFR 314.420 | Confidential CMC package referenced by an ANDA/NDA via Letter of Authorization | **$102,584** (one-time, on first ANDA reference) |
| **Facility fees** | GDUFA | Domestic API **$43,549** / foreign API **$58,549**; domestic FDF **$238,943** / foreign FDF **$253,943**; domestic CMO **$57,346** / foreign CMO **$72,346** | |
| **GDUFA program fee** | | Large (20+ ANDAs) **$1,918,377**; medium (6–19) **$767,351**; small (≤5) **$191,838** | |
| **Medical device** ✅ (FY2026, MDUFA) | | 510(k) **$26,067** (SB $6,517); De Novo **$173,782** (SB $43,446); PMA **$579,272** (SB $144,818); panel-track supp. **$463,418**; 180-day supp. **$86,891**; annual establishment registration **$11,423** | |

**The Orange Book** (*Approved Drug Products with Therapeutic Equivalence Evaluations*) is the load-bearing document of the generic industry: it lists every approved drug product, its **Reference Listed Drug** status, **therapeutic equivalence codes (AB, AB1/AB2, BX…)**, and — critically — the **patents and exclusivities** the innovator has listed. An ANDA filer must certify against every listed patent; a **Paragraph IV** certification triggers a 45-day window in which the innovator can sue and win an automatic **30-month stay**. The **Purple Book** is the biologics analogue (BLA reference products, interchangeability, exclusivity dates).

### 2.5 Case study — the nitrosamine saga (chemistry meets regulation)

The definitive demonstration that a **process-chemistry decision made decades ago can destroy a global product line**.

- **Mid-2018** ✅: **NDMA** found in valsartan API from Zhejiang Huahai. Root cause: a **2011–2012 process change** to a solvent (DMF) + sodium nitrite quench route in the tetrazole ring formation, in which residual dimethylamine reacted with nitrous acid. Global recalls of valsartan, losartan, irbesartan.
- **2019–2020**: **ranitidine** — NDMA found to be generated *by the molecule itself* on storage and possibly in vivo; FDA requested market withdrawal of all ranitidine (April 2020). Then **metformin**, then **rifampin/rifapentine**, then **varenicline** (Chantix) ✅ — each a different root cause (nitrite in excipients, amine in the API backbone, degradation on storage).
- **EMA** ran an **Article 5(3) referral** ✅ under Reg. 726/2004 and issued a **three-step Call for Review** to all marketing authorisation holders: Step 1 risk evaluation, Step 2 confirmatory testing, Step 3 variation of the marketing authorisation. EMA/CMDh published a consolidated report on the network response in **July 2025** ✅.
- **FDA** issued *Control of Nitrosamine Impurities in Human Drugs* (revised **4 September 2024** ✅) and *Recommended Acceptable Intake Limits for Nitrosamine Drug Substance-Related Impurities (NDSRIs)* (**4 August 2023** ✅). AI limits are derived by the **Carcinogenic Potency Categorical Approach (CPCA)** — a **structure-based, rule-driven potency categorisation** using α-hydrogen count and steric/electronic features at the α-carbons, binning NDSRIs into five AI categories (roughly 1,500 / 400 / 100 / 26.5 / 18 ng/day).

**Why this matters enormously to DeepRealm:** CPCA is a crude, hand-built SAR because nobody had better. AI limits, N-nitrosamine formation propensity, α-hydrogen reactivity, and DNA-adduct formation energetics are **exactly the kind of thing quantum chemistry can compute from first principles**. A validated, regulator-legible computational nitrosamine risk platform — *predict which route/excipient/API combination will generate an NDSRI, and at what potency* — addresses a problem that has already cost the pharma industry billions and remains unsolved. **This is arguably the single sharpest wedge in this entire dossier.**

---

## 3. MATERIALS QUALIFICATION

| Domain | Instrument | What data, who generates it, cost/time |
|---|---|---|
| **Food contact (US)** | **Food Contact Notification (FCN)**, FD&C §409(h) | Chemistry (identity, specs, impurities), **migration/extraction testing** under conditions of use, **dietary exposure estimate (EDI/CDI)**, tox data scaled to exposure. **120-day statutory review; effective unless FDA objects.** Alternatives: **Threshold of Regulation** exemption (<0.5 ppb dietary concentration), GRAS self-affirmation, or a full food additive petition (multi-year). Cost typically $75k–$400k incl. tox **[UNVERIFIED]** |
| **Food contact (EU)** | Reg. 1935/2004 + **Plastics Reg. 10/2011** | Union List positive listing; **SML/OML** compliance; EFSA opinion required for new monomers/additives — dossier per EFSA's 2008/2023 guidance, **18–36 months** **[UNVERIFIED]** |
| **Biocompatibility** | **ISO 10993 series** (10993-1 risk-based framework; -3 genotox; -4 blood; -5 cytotox; -6 implantation; -10 irritation/sensitisation; -11 systemic; -12 sample prep; -17 toxicological risk assessment of constituents; -18 **chemical characterisation**) + FDA's 2023 §10993-1 guidance | Modern practice is **chemical characterisation first** (exhaustive/exaggerated extraction, GC-MS + LC-MS + ICP-MS, E&L profiling), then **toxicological risk assessment** against TTC/PDE, then only the animal tests you cannot avoid. A full panel for a permanent implant runs **$150k–$500k and 9–18 months**; a limited-contact device $40k–$120k **[UNVERIFIED]**. **Chemical characterisation + TRA is directly computable — another DeepRealm wedge.** |
| **Electronics** | **RoHS** (Dir. 2011/65/EU): Pb, Hg, Cd, Cr(VI), PBB, PBDE ≤0.1%, Cd ≤0.01%, + DEHP/BBP/DBP/DIBP. **REACH SVHC** declarations at 0.1% w/w per article, **SCIP** submissions. **WEEE**, **POPs Reg.**, **Conflict Minerals**, **EU Battery Reg. 2023/1542** | Compliance is a **supply-chain data problem**, not a lab problem: full material declarations (**IPC-1752A**, **IEC 62474**) collected from every tier. Cost is headcount + IMDS/BOMcheck subscriptions |
| **Safety certification** | **UL Listing / Recognition / Classification**, plus IEC 60950/62368, UL 94 flammability, UL 746 for plastics, UL 1973/2054 for batteries | Type testing at a **Nationally Recognized Testing Laboratory** + **quarterly factory follow-up inspections**. A new polymer entering the **UL Yellow Card** (UL 746B long-term thermal ageing, RTI) is a **12–24-month, $50k–$200k** exercise **[UNVERIFIED]** — a genuine barrier for novel materials |
| **Aerospace** | **AMS** specs (SAE), OEM specs (Boeing BMS, Airbus AIMS, GE, RR), **AS9100** QMS, **Nadcap** accreditation for special processes (heat treat, NDT, chemical processing, welding, composites, coatings, materials testing labs) | New material qualification into an airframe is the most brutal gate in industry: **allowables generation (CMH-17 / MMPDS B-basis or A-basis statistics)** requires hundreds to thousands of coupons across environments; **5–10 years and $5M–$50M** for a new structural composite or alloy **[UNVERIFIED]**. Nadcap audits are annual/biennial, run by **PRI** on behalf of subscribing primes |
| **Automotive** | **IATF 16949:2016** (built on ISO 9001:2015) + **AIAG core tools**: **APQP**, **PPAP**, **FMEA (AIAG-VDA 2019)**, **MSA**, **SPC** | **PPAP** is the concrete artefact: 18 elements at Level 3 submission — design records, DFMEA/PFMEA, control plan, process flow, **MSA studies**, **dimensional results**, **material/performance test results**, **initial process studies (Ppk ≥1.67)**, **qualified laboratory documentation (ISO/IEC 17025)**, appearance approval, master sample, PSW. A new chemical/material into a Tier-1 supply chain requires PPAP at every tier. **IMDS** (International Material Data System) entry is mandatory for every substance. Typical PPAP cycle 6–18 months **[UNVERIFIED]** |

---

## 4. HARVESTABLE REGULATORY DATABASES — pipeline specification

Everything below was probed live on 2026-09-10/11.

### Tier 1 — clean APIs, free, no key or free key

| Source | Endpoint | Scale (verified today) | Limits / licence |
|---|---|---|---|
| **openFDA** | `https://api.fda.gov/<noun>/<endpoint>.json`; bulk manifest at **`https://api.fda.gov/download.json`** | ✅ `drug/event` **20,692,690** records (1,767 partitions); `device/event` **26,136,889** (370 partitions); `device/udi` **5,182,695**; `other/nsde` **667,694**; `device/registrationlisting` **334,839**; `drug/label` **262,801**; `other/unii` **176,118**; `device/510k` **176,000**; `other/substance` **167,385**; `drug/ndc` **137,867**; `device/pma` **57,066**; **`drug/orangebook` 48,664**; `device/recall` 59,129; **`drug/drugsfda` 29,323**; `drug/enforcement` 17,938; `drug/shortages` 1,619. Most last updated **2026-09-10** | ✅ **240 req/min & 1,000 req/day** without a key; **240 req/min & 120,000 req/day** with a free key. Public domain. `download.json` gives every partition URL + `total_records` + `export_date` — **build the pipeline off this manifest, not the query API** |
| **ClinicalTrials.gov API v2** | `https://clinicaltrials.gov/api/v2/studies`, `/stats/size`, `/version` | ✅ **602,345 total studies**, dataTimestamp **2026-09-10**; **246,714** with a drug intervention; avg record 17,290 bytes | No API key, no auth, no published rate-limit headers observed. Public domain. Full-corpus pull ≈ 10 GB JSON |
| **PubChem PUG-REST / PUG-View** | `https://pubchem.ncbi.nlm.nih.gov/rest/pug/...` ✅ working | ~120M+ compounds; GHS classification, toxicity sections, safety & hazard data aggregated from **ECHA C&L, EPA, NITE, OSHA, ILO** | Documented limits: **≤5 requests/second, ≤400 requests/minute, ≤300 s cumulative processing time/minute** **[UNVERIFIED — doc page is JS-rendered; enforce these conservatively]**. Bulk via **FTP `ftp.ncbi.nlm.nih.gov/pubchem/`** and **PubChemRDF**. Public domain. **PubChem is the cheapest single route to GHS/tox data at scale** |
| **US Federal Register API** | `https://www.federalregister.gov/api/v1/documents.json` ✅ | ✅ 396 hits for "PFAS"; full-text search, agency filter, date filter, JSON | No key, generous limits, public domain. **The best early-warning feed for TSCA SNURs, PMN receipt notices, EPA/FDA rulemaking.** Pair with `regulations.gov` API (free key from api.data.gov) for docket comments |
| **EPA CTX APIs** (CompTox) | `https://api-ccte.epa.gov/...`; docs via `epa.gov/comptox-tools/computational-toxicology-and-exposure-apis` ✅ | ✅ CompTox Dashboard front page reports **1,376,722 chemicals** | **Free API key by email to `ccte_api@epa.gov`.** EPA states data are "free of all copyright restrictions… for both non-commercial and commercial use" ✅. R and Python client packages exist |
| **EPA downloadable comptox data** | `epa.gov/comptox-tools/downloadable-computational-toxicology-data` ✅ | ✅ **DSSTox** (structures + physchem, DOI 10.23645/epacomptox.5588566); **ToxValDB v9.7.0 — 249,071 records / 41,855 chemicals / 27,068 with structures / 51 sources**; **ToxRefDB v3.0 (Aug 2025) — 6,000+ guideline studies on 1,000+ chemicals**; **ToxCast/invitroDB**; **CPDat**; **httk** R package | Figshare-hosted, CC0-ish, versioned. **This is the single richest free tox-endpoint corpus in existence and it is trivially bulk-downloadable.** |
| **TSCA Inventory** | `epa.gov/tsca-inventory/how-access-tsca-inventory` ✅ | ✅ **42,698 active / 44,043 inactive**, CSV + MS Access ZIP, **last created 07/2026**, ~6-monthly refresh | Public domain. Join key: CAS RN + EPA "accession number" for CBI substances |
| **EMA medicine data** | `ema.europa.eu/en/medicines/download-medicine-data` ✅ | ✅ Human medicines, post-auth procedures, referrals, PIPs, **orphan designations**, PSUSAs, **DHPCs**, **shortages**, herbal, MRLs — all **XLSX, updated overnight**; EMA also states its **entire website is available in JSON** ✅ | Free reuse with attribution |
| **FDA static data files** | Drugs@FDA ZIP (12 tab-delimited tables, **updated every weekday morning** ✅); **Orange Book ZIP** (`Products.txt`, `Patent.txt`, `Exclusivity.txt`, tilde-delimited, monthly ✅); **DMF list** (quarterly XLS, ✅ Q2-2026 file current through **DMF 044443**, ~2 MB); Purple Book downloads; FAERS quarterly ASCII/XML extracts 2004→2026 ✅ (7–140 MB per quarter) | | Public domain |

### Tier 2 — valuable but hostile

| Source | Reality check |
|---|---|
| **ECHA** (dissemination portal, ECHA CHEM, Candidate List, C&L Inventory, registered substances, SCIP, Annex XVII, PACT/CoRAP) | ✅ **echa.europa.eu and chem.echa.europa.eu return HTTP 403 (Azure WAF) to curl and to the Internet Archive.** `chem.echa.europa.eu/api/*` returns 502. The **only** viable automated routes are (a) a **headless browser with a real fingerprint**, (b) ECHA's periodic **IUCLID bulk dissemination packages**, (c) the **EU Open Data Portal** — ✅ `https://data.europa.eu/api/hub/search/search?q=ECHA` returns **1,173 datasets** including *Candidate List of SVHCs* (CSV + XML), *Restricted substances by Annex XVII*, *REACH dossier evaluation decisions*, *REACH registration statistics* (XLSX), *POPs*, *ECHA Term* — though many distributions still resolve back to blocked echa.europa.eu URLs. **Budget real engineering here.** |
| **CTIS** (`euclinicaltrials.eu`) | ✅ Public search UI; **no documented public API or bulk download**. Legacy **EudraCT / EU CTR** still holds pre-2022 trials. Since **31 Jan 2025** everything ongoing is in CTIS ✅ — so CTIS is now the authoritative EU trial register and a gap in every commercial dataset |
| **CDSCO India** (`cdsco.gov.in`) | ✅ Reachable (HTTP 200) but a legacy OpenCMS site with JS/DataTables-rendered tables; **no API**. Harvestable targets: approved new drugs list, CT approvals, banned drugs, import/manufacture licences, recalls, **SUGAM** public lists. **This is a genuinely underexploited dataset with clear Indian-market value for DeepRealm.** |
| **regulations.gov / EPA ChemView** | ChemView surfaces TSCA §4/§5/§8(d)/§8(e) submissions, SNURs and consent orders; UI-driven, no clean API — scraping required |
| **EU CLP C&L Inventory** | ~350k notifiers, ~150k substances **[UNVERIFIED]**; mirrored into PubChem — **prefer the PubChem mirror** |

### Tier 3 — paid, but sometimes unavoidable
CAS/SciFinder-n and CAS Common Chemistry (limited free API); Reaxys; Cortellis / Clarivate; Citeline (Pharmaprojects, Trialtrove); Evaluate Pharma; GlobalData; Chemical Watch / Enhesa (regulatory horizon scanning, ~$5k–$50k/yr **[UNVERIFIED]**); IHS Markit/S&P Chemical Economics Handbook; IMDS/BOMcheck for automotive material declarations. **Chemical Watch's core value proposition — "tell me what changed in global chemical regulation this week" — is a straightforwardly automatable product with the Federal Register API + EUR-Lex + data.europa.eu + national gazettes.**

---

## 5. WHERE DEEPREALM CAN WIN

1. **Regulatory pre-screening as a generation constraint.** Every candidate a generative system emits should be scored, before a human sees it, against: TSCA Inventory membership (new vs existing), EU REACH registration status and tonnage band, SVHC/Annex XIV/Annex XVII, **PFAS substructure under the ECHA/OECD definition**, RoHS, POPs, Prop 65, CLP hazard-class prediction, and ICH M7 mutagenicity class. This is a deterministic + ML layer built entirely on free, bulk-downloadable data (TSCA Inventory CSV, PubChem GHS, ToxValDB, DSSTox, data.europa.eu ECHA sets). **Cheapest, fastest, most defensible first product.**
2. **ICH M7 / nitrosamine computational toxicology.** M7 *mandates* dual-methodology in-silico assessment; the nitrosamine CPCA is an admittedly crude structural heuristic filling a gap that first-principles chemistry should own. A quantum-grounded N-nitrosamine formation-propensity and potency predictor, wrapped in an M7-format expert-review report, sells into a mandatory, funded, industry-wide line item.
3. **Dossier cost/time prediction.** "Given this candidate, what regulatory path does it face, what studies, what fees, what calendar, what probability of a testing proposal being rejected?" Trainable on ECHA dossier evaluation decisions, EPA §5(e) consent orders and SNURs, Drugs@FDA approval histories, and Federal Register rulemaking — all free.
4. **Automated SDS / eSDS and IUCLID dossier authoring.** REACH Annex II SDS in 24 languages, extended SDS exposure scenarios, IUCLID 6 dossier assembly. High-volume, formulaic, currently done by consultancies at €500–€3,000 per substance.
5. **Chemical characterisation + toxicological risk assessment for ISO 10993-18/-17 and food contact.** Predict extractables/leachables from a formulation, assign TTC/PDE, output the TRA. Directly replaces a $50k–$300k lab-plus-consultant line.
6. **The regulatory change feed.** Federal Register API + EUR-Lex + data.europa.eu + national gazettes + CDSCO → a maintained, queryable "what changed" graph. DeepRealm has already built exactly this shape of pipeline for 400–500K researchers; the engineering is a known quantity.
7. **India as a wedge.** CMSR is not yet notified, CDSCO has no API, and no incumbent has cleanly digitised the Indian chemical/pharma regulatory estate. First-mover advantage on a home-market dataset.

## 6. OPEN QUESTIONS TO CLOSE NEXT

- Exact current REACH testing costs per Annex band from a citable 2024–2026 source (Cefic, RPA, or the Commission's REACH revision impact assessment).
- Current count of REACH registrations and registered substances from ECHA's registration-statistics XLSX (needs a headless-browser fetch).
- Status of the **REACH revision / Chemicals Industry Package** (Commission proposal expected 2025–2026) — this could change tonnage triggers, polymer registration, and the mixture assessment factor.
- Whether India's **CMSR** has been notified since the last public draft, and the status of BIS chemical standards.
- K-REACH 2030 deadline mechanics and China MEE Order 12 data-generation requirements, from primary NIER/MEE sources.
- Whether ECHA's IUCLID bulk dissemination packages are still published and under what licence.
- MDUFA/PDUFA FY2027 rates (the FDA page showed a FY2026/FY2027 comparison table that did not parse).

---

## Sources

- EUR-Lex, Commission Implementing Regulation (EU) 2025/2067 of 15 Oct 2025 (current REACH fees): https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32025R2067
- EUR-Lex, consolidated Reg. (EC) 340/2008 (REACH fees, all amendments): https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02008R0340-20251105
- EUR-Lex, Commission Implementing Regulation (EU) 2015/864: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32015R0864
- EUR-Lex, Commission Implementing Regulation (EU) 2018/895: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32018R0895
- Linklaters Sustainable Futures — EU universal PFAS restriction, SEAC draft opinion: https://sustainablefutures.linklaters.com/post/102mp62/eu-universal-pfas-restriction-process-enters-its-decisive-phase-seac-draft-opin
- Covington — ECHA launches new public consultation on proposed universal PFAS ban (Mar 2026): https://www.cov.com/en/news-and-insights/insights/2026/03/echa-launches-a-new-public-consultation-on-a-proposed-universal-ban-on-pfas-in-the-eu
- H2 Compliance — ECHA SVHC Candidate List February 2026 (253 substances): https://h2compliance.com/echa-svhc-candidate-list-february-2026/
- REACH24H — ECHA REACH & CLP 2026 report statistics: https://en.reach24h.com/news/insights/chemical/echa-reach-clp-2026-reach-dossier-update
- EPA — TSCA Fee Amounts: https://www.epa.gov/tsca-fees/tsca-fees-table
- EPA — TSCA Administration Fees: https://www.epa.gov/tsca-fees/fees-administration-toxic-substances-control-act
- EPA — How to Access the TSCA Inventory: https://www.epa.gov/tsca-inventory/how-access-tsca-inventory
- EPA — Reviewing New Chemicals under TSCA: https://www.epa.gov/reviewing-new-chemicals-under-toxic-substances-control-act-tsca
- EPA — TSCA §8(a)(7) PFAS reporting and recordkeeping: https://www.epa.gov/assessing-and-managing-chemicals-under-tsca/tsca-section-8a7-reporting-and-recordkeeping
- EPA — Chemical Data Reporting: https://www.epa.gov/chemical-data-reporting
- EPA — CompTox Chemicals Dashboard: https://comptox.epa.gov/dashboard/
- EPA — Computational Toxicology and Exposure APIs: https://www.epa.gov/comptox-tools/computational-toxicology-and-exposure-apis
- EPA — Downloadable Computational Toxicology Data (ToxValDB v9.7.0, ToxRefDB v3.0, DSSTox, CPDat): https://www.epa.gov/comptox-tools/downloadable-computational-toxicology-data
- FDA — PDUFA fee rates FY2026: https://www.fda.gov/industry/fda-user-fee-programs/prescription-drug-user-fee-amendments
- FDA — GDUFA fee rates FY2026: https://www.fda.gov/industry/fda-user-fee-programs/generic-drug-user-fee-amendments
- FDA — MDUFA fee rates FY2026: https://www.fda.gov/industry/fda-user-fee-programs/medical-device-user-fee-amendments-mdufa-fees
- FDA — Drugs@FDA data files: https://www.fda.gov/drugs/drug-approvals-and-databases/drugsfda-data-files
- FDA — Orange Book data files: https://www.fda.gov/drugs/drug-approvals-and-databases/orange-book-data-files
- FDA — List of Drug Master Files: https://www.fda.gov/drugs/drug-master-files-dmfs/list-drug-master-files-dmfs
- FDA — Nitrosamine impurities in medications: https://www.fda.gov/drugs/drug-safety-and-availability/information-about-nitrosamine-impurities-medications
- FDA — FAERS quarterly data extract files: https://fis.fda.gov/extensions/FPD-QDE-FAERS/FPD-QDE-FAERS.html
- openFDA — API overview and authentication/rate limits: https://open.fda.gov/apis/ · https://open.fda.gov/apis/authentication/
- openFDA — bulk download manifest: https://api.fda.gov/download.json
- ClinicalTrials.gov API v2: https://clinicaltrials.gov/api/v2/studies · https://clinicaltrials.gov/api/v2/stats/size
- PubChem PUG-REST: https://pubchem.ncbi.nlm.nih.gov/rest/pug/ · https://pubchem.ncbi.nlm.nih.gov/docs/programmatic-access
- US Federal Register API: https://www.federalregister.gov/api/v1/documents.json
- EMA — Nitrosamine impurities: https://www.ema.europa.eu/en/human-regulatory-overview/post-authorisation/pharmacovigilance-post-authorisation/referral-procedures-human-medicines/nitrosamine-impurities
- EMA — Download medicine data: https://www.ema.europa.eu/en/medicines/download-medicine-data
- CTIS / EU Clinical Trials Information System: https://euclinicaltrials.eu/about-this-website/
- EU Open Data Portal (ECHA datasets, 1,173 hits): https://data.europa.eu/api/hub/search/search?q=ECHA
- European Commission — Chemicals (DG GROW): https://single-market-economy.ec.europa.eu/sectors/chemicals_en
- CDSCO India: https://cdsco.gov.in/opencms/opencms/en/Home/
- ICH guidelines (site is JS-rendered; guideline PDFs at): https://www.ich.org/page/quality-guidelines · https://www.ich.org/page/safety-guidelines · https://www.ich.org/page/multidisciplinary-guidelines
- HSE UK REACH fees and charges: https://www.hse.gov.uk/reach/fees-and-charges-table.htm
- IATF Global Oversight (IATF 16949:2016): https://www.iatfglobaloversight.org/iatf-169492016/
