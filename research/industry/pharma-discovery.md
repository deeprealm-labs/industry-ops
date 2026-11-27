# Drug Discovery: How a Molecule Actually Becomes a Medicine

**Industry intelligence dossier for DeepRealm Labs**
**Compiled:** 2026-09-10 · **Analyst pass:** primary sources chased where available; unverifiable figures explicitly marked `[UNVERIFIED]`
**Money:** USD unless stated. INR given for Indian entities. Every figure carries its year.

---

## 0. Bottom line

Drug discovery is not one industry, it is **two industries bolted together with a very expensive gate in the middle.**

- **Discovery (target → candidate)** costs roughly **$230–330M capitalised per launched drug** and consumes ~32% of total R&D cost per NME. It is chemistry-, biology- and compute-heavy. It is where DeepRealm's simulation stack could conceivably matter.
- **Development (IND → launch)** costs roughly **$1.0–1.4B capitalised per launched drug** and consumes ~63%. It is logistics, regulatory, and human-subject operations. It is essentially untouchable by quantum chemistry.

The single dominant economic fact is **attrition, and it is getting worse**: the likelihood of approval from Phase I fell from 10.4% (2014 study) → 9.6% (2016) → **7.9% (2011–2020, BIO/QLS/Informa)** → **6.7% (2014–2023, Citeline)**. Phase II is the killer: only **28–29%** of programs cross it. And Phase II failure is overwhelmingly **efficacy failure caused by a wrong target hypothesis**, not by a bad molecule.

Which means: **pharma's biggest unsolved problem is target validation and translational biology, not molecular property prediction.** Anyone selling a better binding-affinity number is selling into the cheapest, least-broken part of the value chain. That is the strategic trap DeepRealm must design around.

---

## 1. The pipeline, stage by stage, with real numbers

### 1.1 The canonical cost/attrition model (Paul et al., Nature Reviews Drug Discovery 2010, Eli Lilly + Pharmaceutical Benchmarking Forum data from 13 large pharma)

This is still the model every business-development deck in the industry is built on. Figures in **US$ millions**.

| Stage | p(TS) | WIP needed per launch | Cost per WIP | Cycle time (yr) | Out-of-pocket cost/launch | % of total | Capitalised cost/launch |
|---|---|---|---|---|---|---|---|
| Target-to-hit | 80% | 24.3 | $1 | 1.0 | $24 | 3% | $94 |
| Hit-to-lead | 75% | 19.4 | $2.5 | 1.5 | $49 | 6% | $166 |
| Lead optimisation | 85% | 14.6 | $10 | 2.0 | $146 | 17% | $414 |
| Preclinical (IND-enabling) | 69% | 12.4 | $5 | 1.0 | $62 | 7% | $150 |
| Phase I | 54% | 8.6 | $15 | 1.5 | $128 | 15% | $273 |
| Phase II | 34% | 4.6 | $40 | 2.5 | $185 | 21% | $319 |
| Phase III | 70% | 1.6 | $150 | 2.5 | $235 | 27% | $314 |
| Submission → launch | 91% | 1.1 | $40 | 1.5 | $44 | 5% | $48 |
| **Total** | **~8% from PCC** | | | **13.5 yr** | **$873M** | 100% | **$1,778M** (11% CoC) |

Read the WIP column carefully: **to launch one drug you must run ~24 target-to-hit projects, ~19 hit-to-lead campaigns and ~15 lead-optimisation programs.** A company wanting 2–5 launches/year needs 18–45 Phase I starts annually — a number almost nobody achieves internally. That gap is the structural reason big pharma in-licenses.

Excluded from the model: exploratory target discovery before target selection, post-launch R&D, and overheads (~20–30% of R&D spend).

### 1.2 Updated attrition (BIO / QLS Advisors / Informa Pharma Intelligence, Feb 2021, covering 2011–2020; n = 12,728 transitions)

| Transition | Success rate | n |
|---|---|---|
| Phase I → II | **52.0%** | 4,414 |
| Phase II → III | **28.9%** | 4,933 |
| Phase III → NDA/BLA | **57.8%** | 1,928 |
| NDA/BLA → approval | **90.6%** | 1,453 |
| **LOA from Phase I** | **7.9%** | — |

**Duration (all indications):** Ph I→II 2.3 yr · Ph II→III 3.6 yr · Ph III→filing 3.3 yr · filing→approval 1.3 yr → **10.5 years from first-in-human to approval.**

**By therapeutic area (LOA-ordered, Phase II POS is the discriminator):**

| Area | Ph I→II | Ph II→III | Ph III→NDA | NDA→appr | Clin. duration |
|---|---|---|---|---|---|
| Hematology | 69.6% | 48.1% | 76.8% | 93.1% | ~10.6 yr (LOA 23.9%) |
| Metabolic | 61.8% | 45.0% | 63.6% | 87.5% | 9.5 yr (LOA 15.5%) |
| Infectious disease | 57.8% | 38.4% | 64.0% | 92.9% | 9.7 yr |
| Ophthalmology | 71.6% | 35.5% | 51.2% | 91.1% | 9.8 yr |
| Autoimmune | 55.2% | 31.4% | 65.3% | 94.1% | 10.0 yr |
| **All indications** | **52.0%** | **28.9%** | **57.8%** | **90.6%** | **10.5 yr** |
| Neurology | 47.7% | 26.8% | 53.1% | 86.7% | 11.1 yr |
| Oncology | 48.8% | 24.6% | 47.7% | 92.0% | 10.3 yr (LOA 5.3%) |
| Cardiovascular | 50.0% | 21.0% | 55.2% | 82.5% | 11.6 yr |
| Urology | 40.9% | 15.0% | 69.2% | 84.6% | 12.2 yr (LOA 3.6%) |

**By modality (LOA from Phase I):** CAR-T 17.3% · siRNA/RNAi 13.5% · mAb 12.1% · ADC 10.8% · gene therapy 10.0% · vaccine 9.7% · protein 9.4% · peptide 8.0% · **small molecule 7.5%** · antisense 5.2%.

**Small molecules have the second-worst LOA of any modality.** This is the modality DeepRealm's physics stack addresses. Note that carefully.

**Biomarker-stratified programs have ~2× the LOA (15.9%)**, driven by a Phase II success rate near 1-in-2. Rare disease LOA 17.0%; chronic high-prevalence disease 5.9%.

### 1.3 Current numbers (Citeline, 2014–2023 cohort, published 2024)

Overall LOA from Phase I **6.7%** — an all-time low. Phase I 47%, Phase II 28%, Phase III 55%, post-filing 92%. Phase I success has collapsed from >75% (2006–08) to <40% in the most recent 3-year windows. Citeline's stated causes: (1) earlier biomarker-driven kills, (2) harder biology in new disease areas, (3) crowded pipelines killing non-best-in-class ROI. Trial starts are still rising: **10,503 Phase I–III trials initiated in 2024, +5.5% YoY.**

### 1.4 Total cost per approved drug

| Source | Figure | Basis |
|---|---|---|
| DiMasi/Tufts CSDD 2016 | **$1,395M out-of-pocket; $2,558M capitalised** (2013 USD); $2,870M incl. post-approval | 106 drugs, 10 firms |
| Paul et al. 2010 | $873M out-of-pocket; $1,778M capitalised | 13-firm PBF benchmark |
| Real annual growth in capitalised cost | **8.5%/yr** between DiMasi study periods | — |

Inflating the DiMasi capitalised figure at 8.5% real from 2013 to 2025 gives roughly **$6.8B** [UNVERIFIED — my extrapolation, not a published number]. Published 2024–2026 replications cluster lower ($1.0–2.8B) because they use different attrition and cost-of-capital assumptions. **There is no consensus number; treat any single figure as advocacy.**

### 1.5 Regulatory output — the denominator

FDA CDER novel approvals: **2024: 50** · **2025: 46** (34 NMEs + 12 BLAs; 20 = 43% first-in-class). Historic average since 1993: ~36/yr. So the entire global industry, spending ~$160B/yr in R&D at the top 16 alone, produces ~46–50 new medicines a year.

---

## 2. What actually happens at each gate, and what artifact is produced

### 2.1 Target identification (1–3 yr, mostly not costed into the model)
**Who:** computational biology, human genetics, disease biology groups. Typically 5–30 FTE per therapeutic area.
**Inputs:** GWAS/PheWAS, exome and biobank data (UK Biobank, FinnGen, All of Us), CRISPR screens (DepMap), proteomics (Olink, SomaScan), single-cell atlases, literature, patient tissue.
**Artifact produced:** a **Target Assessment / Target Dossier** — typically a 20–60 page document plus a slide deck, containing genetic evidence, expression atlas, tractability assessment (structure availability, ligandability, precedented chemotype), competitive landscape (who else is on this target), IP freedom-to-operate, and a Target Product Profile (TPP) draft.
**Gate:** a Target Selection Committee / Research Portfolio Committee vote.

> **This is the highest-leverage, least-automated artifact in the entire industry.** Open Targets exists precisely because everyone builds this dossier by hand.

### 2.2 Target validation (1–2 yr)
Knockdown/knockout in relevant cells, CRISPRa/i, chemical probes, animal models, human genetic phenocopy. **Artifact:** a validation package — target linked to disease in ≥2 orthogonal systems, plus a biomarker hypothesis.

### 2.3 Hit finding (~$1M per project in the Paul model; 6–18 months; ~24 projects per eventual launch)

Four industrialised routes, plus phenotypic screening:

| Route | Deck size | Typical hit rate | Physical cost | What you get |
|---|---|---|---|---|
| **HTS** | **1–3M compounds** in big-pharma corporate decks. Commercial: ChemBridge CORE 690K, EXPRESS-Pick 480K; Charles River Diversity 689K | 0.01–1% primary, far lower confirmed | Assay dev is the cost driver; a full-deck 1536-well campaign is a multi-month robotics run | µM hits, weak, often assay artifacts (PAINS, aggregators) |
| **DEL** | HitGen >**1 trillion** compounds; WuXi, X-Chem, Vipergen, BioDuro similar order | target-dependent | Requires only purified protein + standard lab; no robotics deck needed — this is why DEL displaced HTS at mid-size companies | On-DNA hits; must be resynthesised off-DNA to confirm. X-Chem: 90+ programs, 1,000+ validated hits, 30+ target classes |
| **Fragment (FBDD)** | **1,000–2,000 fragments** (most common size, 2023); focused kinase libraries ~300 | 0.5% (PPI targets) to 7% (kinases); 13–16% for focused kinase fragment sets. Novartis reports NMR fragment hit rates **10–1,000× HTS** | Crystallographic screen of 1,000–2,000 fragments against an amenable crystal form: **1–2 weeks** at a synchrotron beamline | mM–high-µM binders **with a bound structure** — the highest information-content hit |
| **Virtual / ultra-large docking** | Enamine **REAL Space ~64.9–94.5B** make-on-demand molecules (169 validated parallel-synthesis protocols × 202,620 in-stock building blocks); ZINC-22 >37B (Enamine REAL + WuXi GalaXi + Mcule Ultimate) | ~10–40% of *ordered* compounds bind in published campaigns, but only ~50–100 compounds ordered | Compute + ~$100–200/compound for 50–100 make-on-demand deliveries in 3–6 weeks | Structure-based, only works with a good structure and a defined pocket |
| **Phenotypic** | cell/organoid/in-vivo | n/a | high | mechanism unknown — deconvolution is its own multi-year project |

**Artifact at the hit gate:** a **hit list / hit triage report** — confirmed, resynthesised, dose–response-validated compounds with IC50/Kd, counter-screen data, structural class clustering, and (ideally) a co-crystal structure.

**What a hit costs:** in the Paul model, one target-to-hit project = **$1M**, and 24.3 such projects are consumed per eventual launch — so the fully attrited cost of "the hit that becomes a drug" is **$24M out-of-pocket / $94M capitalised.** A single confirmed, structurally-enabled hit series in isolation is worth roughly $0.5–2M of work.

### 2.4 Hit-to-lead (~1.5 yr, $2.5M/project, 19.4 projects per launch)
SAR expansion, series triage, early ADME (microsomal stability, permeability, plasma protein binding), selectivity counter-screens, patentability. **Typically 100–500 compounds synthesised per series.** Artifact: **lead series declaration** — 2–3 chemotypes with sub-µM potency, tractable SAR, no killer liability.

### 2.5 Lead optimisation (~2 yr, **$10M/project**, 14.6 projects per launch — the single most expensive discovery stage)
Multi-parameter optimisation against 15–30 simultaneous criteria: potency, selectivity, hERG, CYP inhibition/induction, Ames, hepatocyte clearance, solubility, permeability, efflux (P-gp/BCRP), plasma protein binding, in-vivo PK in 2–3 species, tissue distribution, in-vivo efficacy in a disease model, salt/polymorph, synthetic route cost.

**Compounds synthesised per program:** conventional med-chem programs typically make **1,000–2,500 compounds** from hit to development candidate [practitioner consensus; the exact median is not publicly benchmarked — treat as `[UNVERIFIED]`]. By contrast, **Insilico Medicine states 60–200 molecules per project** and **12–18 months project-initiation-to-preclinical-candidate versus a typical 2.5–4 years.** That is the sharpest publicly-stated quantification of the AI/computational value proposition in existence.

**Med-chem FTE cost (as of 2025–26):**

| Location | Fully-loaded annual cost per med-chem FTE | Notes |
|---|---|---|
| US/EU big pharma internal | **$300–450K** | salary + benefits + bench + overhead + compound management |
| US/EU CRO | **$250–400K** | |
| India (Syngene, Aragen, Sai Life, Jubilant Biosys, GVK/Aragen) | **$70–120K** | |
| China (WuXi, Pharmaron, Viva) | **$85–140K** | pre-BIOSECURE pricing |

*All FTE figures are `[UNVERIFIED]` industry-consensus ranges — CROs do not publish rate cards; Enamine, Symeres and SpiroChem all route pricing through "request a quote". Roughly **65% of discovery CRO revenue is FTE-based** rather than milestone-based.*

A 3-year lead-optimisation program with 8 chemists + 4 biologists in the US = **~$12–18M**; the same program run in Hyderabad = **~$3–5M**. This arbitrage is why the Indian and Chinese discovery CRO industry exists.

**Artifact:** a **development candidate nomination package (DCN / PCC dossier)** — typically 100–300 pages: full in-vitro profile, PK in ≥2 species, efficacy in ≥1 disease model, preliminary tox (7-day dose range finding), predicted human dose, projected TPP fit, a synthetic route to kilogram scale, salt/polymorph selection, and IP position.

### 2.6 IND-enabling / preclinical development (~1 yr, $5M/project in the 2010 model — now higher)

Actual 2025–26 CRO prices:

| Study | Cost |
|---|---|
| 28-day GLP rat tox (with TK) | **$300–500K** |
| 28-day GLP dog (non-rodent) tox | **$500–900K** |
| Genotox battery (Ames, micronucleus, chromosome aberration) | ~$150–300K [UNVERIFIED] |
| Safety pharmacology (hERG, CV, CNS, respiratory) | ~$200–400K [UNVERIFIED] |
| ADME package (met ID, CYP, transporters, PPB, mass balance) | ~$300–600K [UNVERIFIED] |
| GMP API manufacture + drug product for Ph I | $500K–2M [UNVERIFIED] |
| **Total CRO spend, small molecule, males-only Ph I** | **$1.5–2.8M** |
| **Including women of childbearing potential (adds DART)** | **$2.0–3.5M** |
| **All-in candidate selection → IND filed** | **$2.5–5M** |
| European/Asian CROs | 20–40% cheaper |

**Artifact:** the **IND** (US) or **CTA** (EU/UK/India) — a multi-thousand-page submission: CMC module, nonclinical pharmacology/tox, the Investigator's Brochure, and the Phase I protocol. FDA has 30 days to object.

### 2.7 Clinical

| Phase | n patients | Duration | Cost | Success |
|---|---|---|---|---|
| Phase I | 20–100 healthy volunteers (oncology: patients) | 1.5–2.3 yr | $15M/WIP (2010); $20–50M today [UNVERIFIED] | 47–52% |
| Phase II | 100–500 patients | 2.5–3.6 yr | $40M/WIP (2010); $50–100M today [UNVERIFIED] | **28–29%** |
| Phase III | 1,000–5,000+ patients | 2.5–3.3 yr | $150M/WIP (2010); $200–500M today | 55–58% |
| Filing → approval | — | 1.3 yr | $40M | 90–92% |

**Per-patient cost, Phase III (2024–25):** average **$113,030**; oncology 30–40% higher, routinely >$100K/patient; median site payment per enrolled subject ~**$41,413** across ~11 visits. Between 2013 and 2023 the average Phase III per-patient cost rose **~50%**. Typical budget split: sites 30%, recruitment 20%, data management 15%, regulatory 10%, manufacturing/overhead 25%.

**Artifacts:** CSRs (Clinical Study Reports), then the **NDA/BLA** (CTD modules 1–5, commonly 100,000+ pages), then the label.

### 2.8 Headcount, roughly, per program
[All `[UNVERIFIED]` — practitioner norms, not published benchmarks]
- Target ID/validation: 3–10 FTE, 1–3 yr
- Hit finding: 5–15 FTE (assay dev, screening, cheminformatics, protein production)
- Hit-to-lead: 8–20 FTE (4–8 chemists)
- Lead optimisation: **20–50 FTE** (8–20 chemists, 6–15 biologists/DMPK, structural biology, comp-chem)
- IND-enabling: 10–20 FTE + heavy CRO outsourcing
- Phase III: 50–200 internal FTE + CRO of 500–2,000 people

---

## 3. Players — Big Pharma (2025 financials; market caps as of ~Sept 2026)

| Company | Market cap (~Sep 2026) | 2025 revenue | 2025 R&D | R&D % | Notes |
|---|---|---|---|---|---|
| **Eli Lilly** | **$1.002T** | $65.2B (+45%) | $13.3B | 20.5% | Mounjaro/Zepbound drove +$20.2B YoY; R&D +21% |
| **Johnson & Johnson** | $642.5B | $94.2B | $14.7B | 15.6% | R&D **−15%**; exited infectious disease + vaccines |
| **AbbVie** | $448.2B | $61.2B | $9.1B GAAP / $13.8B adj. | 14.9% GAAP | $4.48B impairments |
| **Merck & Co.** | $357.3B | $65.0B | **$15.8B** | 24.3% | #1 R&D spender 2nd year running; Keytruda LOE 2028 |
| **Roche** | $345.8B | ~$68.9B | $13.7B (CHF 12.243B) | 19.9% | |
| **Novartis** | $262.0B | $54.5B | $11.2B | 20.5% | |
| **AstraZeneca** | $248.0B | $58.7B | $14.2B | 24.2% | R&D +5%; bispecifics, cell therapy, ADCs |
| **Amgen** | $207.0B | $36.8B | $7.3B | 19.8% | R&D **+22%** on MariTide |
| **Novo Nordisk** | $195.3B | ~$42.1B | $7.5B | 16.8% | |
| **Gilead** | $179.4B | $29.4B | $5.8B | 19.7% | |
| **Pfizer** | $156.8B | $62.6B (−2%) | $10.4B | 16.7% | R&D −4%; Seagen + Metsera acquisitions |
| **Vertex** | $131.1B | $12.0B | $3.9B | **32.5%** | Almost entirely internally discovered |
| **Bristol Myers Squibb** | $130.6B | $48.2B | $10.0B | 20.7% | R&D −11%; $1.5B savings target |
| **Sanofi** | $102.4B | ~$47.2B | $8.5B | 18.0% | |
| **GSK** | $96.4B | ~$42.9B | $9.9B | 23.0% | R&D +18%; £471M anti-TIGIT impairment |
| **Regeneron** | $82.2B | $14.3B | $5.9B | **41.0%** | Highest R&D intensity in the industry |
| **Takeda** | $57.9B | ~$31.2B | $4.9B | 15.9% | |

**Aggregate:** top-16 R&D spend **$159.1B in 2025**, down 3.6% from $165B in 2024 — the first meaningful contraction in a decade. Top-20 combined revenue **$928B (2025)**.

### 3.1 In-licensed vs internal — the fact that matters most

- **15 of the top 20 pharma companies rely predominantly on external innovation** for their pipelines. Pfizer, Gilead, Takeda and Daiichi Sankyo source primarily via M&A; Bayer, Amgen, Novo Nordisk and Biogen primarily via in-licensing.
- The structural driver: **~$200B of branded revenue faces patent expiry between 2024 and 2030** (Keytruda, Eliquis, Stelara, Trulicity, Farxiga…). Internal R&D cannot fill that at 46 approvals/year industry-wide.
- The Paul-model arithmetic proves it: 18–45 Phase I starts/year are needed for 2–5 launches, and essentially no company generates that internally.
- Deal velocity: metabolic/obesity licensing alone hit **$18.2B in headline value in H1 2025**, exceeding all of 2024. Deloitte's 2025 Pharma Collaboration Survey reports risk-sharing partnerships up **47% in 18 months**.
- Exceptions worth studying: **Vertex** (32.5% R&D intensity, overwhelmingly internal discovery) and **Regeneron** (41% R&D intensity, VelocImmune/VelociGene internal platform). These are the only two large caps that genuinely still discover their own drugs at scale.

**Implication for DeepRealm:** big pharma's revealed preference is to **buy validated assets, not platforms**. The buyer of a discovery platform is not Merck's CFO; it is a mid-size biotech, a CRO, or a government/academic consortium — or DeepRealm becomes the asset-generator itself.

---

## 4. Indian pharma — a different business entirely

Market caps as of **2 Sept 2026** unless noted; ₹1 lakh crore ≈ $11.3B at ₹88.5/USD.

| Company | Market cap | Business model |
|---|---|---|
| **Sun Pharma** | ₹463,000 cr / **$46.8B** | Largest Indian pharma. FY26 sales **₹582,201M (₹58,220 cr / ~$6.6B)**, +11.9%. **R&D ₹35,540M = 6.1% of sales.** Global Innovative Medicines **$1,420M = 20.7% of sales**. Segments FY26: India ₹192,904M; US $1,904M; EM $1,265M; RoW $969M; external API ₹21,853M. 552 approved ANDAs + 122 pending; 57 approved NDAs + 13 pending. **Only 5 novel entities in clinical stage.** India market share 8.4% (Pharmarack MAT Mar-2026) |
| **Divi's Laboratories** | ₹243,000 cr / ~$27B | Pure API/intermediates CDMO. No branded formulations. Custom synthesis for innovators |
| **Torrent Pharma** | >₹100,000 cr | Chronic branded generics, 50+ countries |
| **Zydus Lifesciences** | >₹100,000 cr | Generics + vaccines + biologics; has an NCE arm (Lipaglyn/saroglitazar — a rare Indian NCE approval) |
| **Cipla** | >₹100,000 cr | Respiratory, ARV; 1,500+ products |
| **Laurus Labs** | >₹100,000 cr | API + CDMO |
| **Dr Reddy's** | ~₹95,000 cr | Global generics; Q4 FY26 net profit −86.2% YoY |
| **Lupin** | ~₹98,400 cr | Inhalation, anti-TB APIs, biosimilars |
| **Mankind Pharma** | ~₹90,000 cr [UNVERIFIED] | Domestic branded + consumer health |
| **Aurobindo** | ~₹85,000 cr [UNVERIFIED] | Vertically integrated generics + API |
| **Biocon** | **~₹69,500 cr** (Jun 2026) | Biosimilars (top-5 globally); FY26 biosimilars EBITDA +40% |
| **Alkem** | ~₹65,000 cr [UNVERIFIED] | Anti-infectives; 40+ export markets |
| **Glenmark** | [UNVERIFIED] | Generics + Ichnos innovation arm (spun out) |

Nifty Pharma index weights, June 2026: Sun 23.01% · Divi's 9.34% · Torrent 7.82% · Cipla 5.71% · Lupin 5.61% · Zydus 5.58% · Dr Reddy's 5.54% · Mankind 5.21% · Biocon 3.52% · Alkem 3.36%.

### The generics/API vs innovator split — the core structural fact
- **Indian pharma R&D is 5–9% of sales; Western innovator R&D is 15–25%.** Sun, the largest, spends 6.1%.
- Almost all of that Indian R&D is **ANDA/bioequivalence/formulation/process chemistry, not discovery.** Sun's entire novel pipeline is **5 clinical-stage NCEs** against 552 approved ANDAs.
- Indian discovery is therefore concentrated not in pharma companies but in **CRDMOs**: Syngene, Aragen, Sai Life Sciences, Jubilant Biosys, Anthem Biosciences, Piramal Pharma Solutions, Divi's.
- **Sai Life Sciences FY26:** CDMO ₹1,417 cr (+33%), CRO ₹775 cr (+24%); **19 of the top 25 global pharma as customers**, average relationship >11 years. Expanding HTE (high-throughput experimentation) biology and peptide/ADC capability.
- Global **drug discovery outsourcing market: $4.70B (2025) → $7.16B (2031), 7.27% CAGR.** Medicinal chemistry is 37.74% of it; small molecules 64.70%; North America 40.58% of demand; APAC fastest-growing at 12.84% CAGR.

**Implication for DeepRealm:** the natural Indian customer/partner is not Sun Pharma. It is Syngene / Aragen / Sai Life / Anthem — organisations that already sell chemistry-hours to Western innovators and are structurally hungry for anything that raises value per FTE-hour. They also physically possess the labs and plants required for step (2) of DeepRealm's thesis.

---

## 5. Where computation already sits — and where it does not

### Already standard, already paid for (commodity — do not compete here)
- **Docking / virtual screening** (Glide, GOLD, AutoDock Vina, OpenEye). Ultra-large library docking against Enamine REAL is now routine at academic and mid-size industrial groups.
- **Free energy perturbation (FEP+/Schrödinger, OpenFE)** for lead optimisation potency prediction — the one place high-accuracy physics is genuinely bought. Schrödinger sells this as enterprise licences plus its own drug pipeline.
- **ADMET/property prediction ML** (Optibrium StarDrop, Simulations Plus GastroPlus/ADMET Predictor, Chemaxon, in-house models).
- **AlphaFold2/3 and successors** for structure prediction; **AlphaFold DB + PDB** are now default inputs.
- **Generative/de-novo design** (Insilico Chemistry42, Iktos, Chemify, Isomorphic). No longer novel.
- **Retrosynthesis planning** (ASKCOS, IBM RXN, Synthia/Merck KGaA, Reaxys/CAS route prediction).
- **PBPK modelling** (Simcyp, GastroPlus) — accepted by FDA in regulatory submissions.
- **QSP/systems pharmacology** and model-informed drug development for dose selection.

### Where physics/quantum chemistry does *not* currently sit
- Transition-metal and radical enzymology (nitrogenase-class FeS clusters, P450 catalysis) — scientifically exciting, **not on any pharma critical path.**
- Reaction mechanism prediction for **process chemistry route selection** — done empirically by DoE and HTE, not by computation.
- **Crystal structure / polymorph prediction** — genuinely valuable (a missed polymorph can kill a product; cf. ritonavir), currently served by a small field (CCDC CSP blind tests, Crystal Pharmatech, XtalPi). This is one of the few places where accurate energetics has direct commercial consequence.
- **Formulation and excipient interaction prediction** — largely empirical.
- **Predicting the *biology*** — target–disease causality, human translation. This is where 72% of Phase II failures come from and where nothing works.

### The honest verdict on AI drug discovery's track record
- **Rentosertib (ISM001-055, Insilico Medicine)** — TNIK inhibitor for IPF, target found by generative AI. Phase IIa published in *Nature Medicine*, June 2025: n=71, 22 sites in China, 12 weeks; 60 mg QD gave **FVC +98.4 mL vs −20.3 mL placebo**. Phase III initiated (n=320, 52 weeks). Insilico's stated efficiency: **12–18 months project-start-to-PCC vs 2.5–4 yr typical; 60–200 molecules synthesised per project vs ~1,000–2,500.** This is the industry's first genuine AI-origin clinical proof-of-concept.
- **Isomorphic Labs** (Alphabet/DeepMind) — Jan 2024 deals: **Lilly $45M upfront + up to $1.7B milestones**; **Novartis $37.5M upfront + $1.2B milestones** on 3 targets, expanded Feb 2025. Raised **$2.1B Series B**. Note the shape: small upfronts, enormous back-end. That is the market price of a computational platform with no clinical asset.
- Counter-evidence: Exscientia's clinical candidates were discontinued and the company merged into Recursion (2024); BenevolentAI collapsed. **No AI-designed drug has yet been approved.**

**The pricing lesson from Isomorphic:** $37–45M upfront for multi-target access from the best-resourced computational team on earth. That is the ceiling on "sell the platform." The value is all in the milestones — i.e. in *owning assets*.

---

## 6. What pharma will and will not pay for

**Will pay for:**
1. **A de-risked clinical asset.** IND-ready or Phase I-complete, with human data. Upfronts of $20–200M+ and $1–2B in milestones are routine.
2. **A validated novel target with a tool compound and a biomarker.** This is what target-focused biotechs are bought for.
3. **FTE chemistry/biology hours at lower cost** — the entire $4.7B discovery outsourcing market.
4. **Regulatory-accepted models** — PBPK, QSP, in-silico genotox (ICH M7 accepts (Q)SAR in place of Ames for impurities). Regulatory acceptance is the gate that converts software into revenue.
5. **Software that shortens lead optimisation cycle time** — FEP is the proof this is a real budget line, because LO is a $10M/project stage.
6. **CMC/process chemistry improvements**, because they hit COGS on a marketed product immediately.

**Will not pay meaningfully for:**
1. **Accuracy improvements with no decision attached.** A better energy is not a better decision. Pharma buys decisions.
2. **Simulation platforms sold as seat licences.** The market for computational chemistry software is small (Schrödinger, Simulations Plus, Certara, Optibrium, Chemaxon combined are ~$1–2B/yr of revenue against $160B of R&D spend) and already served.
3. **Anything that only works on toy systems** or requires the customer to have quantum expertise.
4. **Novel physics without retrospective validation on their own internal series.** Every pharma buyer will demand a blind retrospective on their own historic project data before paying.
5. **Anything that adds a step without removing one.**

---

## 7. Data sources for automated pipelines

Ranked by value-to-effort for a DeepRealm-style harvester. All access notes as of Sept 2026.

### Tier 1 — free, bulk-downloadable, licence-clean
| Source | URL | Access | What it gives |
|---|---|---|---|
| **ChEMBL** (v37, May 2026) | ftp.ebi.ac.uk/pub/databases/chembl/ChEMBLdb/latest/ | Free bulk: SQLite, MySQL, PostgreSQL, SDF, FASTA, RDF/Turtle. **CC-BY-SA** | v36 (Sep 2025): ~2.8M compounds, >24M bioactivities, 17,803 targets. v35: 2,496,335 cpds / 21,123,501 activities / 1,740,546 assays / 16,003 targets. The single best curated SAR corpus in existence |
| **Open Targets Platform** | platform.opentargets.org/downloads | Free; Parquet/JSON on EMBL-EBI FTP + GraphQL API + BigQuery + Azure Open Datasets. **CC0** | Target–disease associations, genetic evidence, tractability, known drugs. Exactly the "target dossier" DeepRealm would otherwise hand-build |
| **AACT (ClinicalTrials.gov)** | aact.ctti-clinicaltrials.org | **Free live PostgreSQL** at `aact-db.ctti-clinicaltrials.org:5432`; also daily pipe-delimited dumps. 40+ tables | Every registered trial: sponsors, phases, interventions, outcomes, results, adverse events. Reloaded daily from CTG |
| **ClinicalTrials.gov API v2** | clinicaltrials.gov/api/v2/studies | Free REST/JSON, no key | Live trial records. Use AACT for bulk, API for deltas |
| **openFDA** | api.fda.gov | Free key. **240 req/min; 1,000/day without key, 120,000/day with key.** `skip+limit ≤ 99` per query — date-partition for bulk | Drug labels (SPL), NDC, FAERS adverse events, approvals, recalls, enforcement |
| **PubChem** | pubchem.ncbi.nlm.nih.gov (PUG-REST + FTP) | Free; FTP bulk. Rate limit ~5 req/s / 400 req/min per IP | ~120M compounds, ~325M substances, ~1.7M bioassays [UNVERIFIED — verify at /docs/statistics] |
| **RCSB PDB** | rcsb.org | Free, CC0; FTP/rsync bulk + Search & Data APIs | **259,747 experimental structures + 1,062,058 computed models** (as of fetch, Sept 2026). Structures are the entry ticket for SBDD |
| **AlphaFold DB** | alphafold.ebi.ac.uk | Free, CC-BY-4.0; bulk tar per proteome | >200M predicted structures |
| **UniProt** | uniprot.org | Free, CC-BY-4.0; XML/FASTA/RDF bulk | Target sequences, function, PTMs, disease links |
| **SureChEMBL** | ftp.ebi.ac.uk/pub/databases/chembl/SureChEMBL/bulk_data/latest/ | Free bulk, updated **biweekly** | Chemistry extracted from patent full text — the only open route to competitor chemical space |
| **UniChem** | ftp.ebi.ac.uk/pub/databases/chembl/UniChem/ | Free, weekly dumps | Cross-database compound ID mapping — essential for dedup |
| **Guide to Pharmacology (IUPHAR/BPS)** | guidetopharmacology.org | Free, CC-BY-SA; CSV/SQL dumps | Expert-curated ligand–target pharmacology; the gold standard for target annotation |
| **BindingDB** | bindingdb.org | Free, CC-BY; TSV/SDF dumps | ~2.9M binding measurements, patent-derived affinities |
| **DrugCentral** | drugcentral.org | Free, CC-BY-SA; PostgreSQL dump | Approved drugs, targets, indications, pharmacology, ATC |
| **DailyMed / Orange Book / Purple Book** | dailymed.nlm.nih.gov, fda.gov | Free bulk | US labels, patent + exclusivity data, biosimilar reference products |
| **DepMap** | depmap.org | Free, CC-BY | Genome-wide CRISPR dependency screens across ~1,100 cell lines — the best open target-validation dataset |
| **EU CTIS / EudraCT, WHO ICTRP, CTRI (India)** | euclinicaltrials.eu, trialsearch.who.int, ctri.nic.in | Free; CTRI has no bulk API — scrape | Non-US trial registrations |
| **OpenAlex / Semantic Scholar / PubMed / CrossRef / ORCID** | — | Free APIs, generous limits | **DeepRealm already has this pipeline.** Reuse it for author→target→company graphs |

### Tier 2 — free-for-academia, paid for commercial
| Source | Access | Cost |
|---|---|---|
| **DrugBank** | Academic free; commercial licence required for API/redistribution | **~$25K–100K/yr** for small-to-mid commercial [UNVERIFIED, third-party estimate] |
| **CCDC / Cambridge Structural Database** | Subscription | >1.3M small-molecule crystal structures; the substrate for polymorph/CSP work |
| **Reaxys (Elsevier)** | Subscription | Reaction + synthesis routes. Enterprise pricing, not public |
| **CAS SciFinder / CAS Content Collection** | Subscription | ~$10–50K+/yr per seat-band [UNVERIFIED] |

### Tier 3 — commercial intelligence (expensive; the incumbents)
| Source | What it is | Cost |
|---|---|---|
| **Clarivate Cortellis** (Drug Discovery Intelligence, Competitive Intelligence, Regulatory Intelligence) | The pipeline/deal/regulatory bible | Enterprise, non-public. Six figures for a full-company subscription [UNVERIFIED] |
| **Citeline / Norstella** (Pharmaprojects, Trialtrove, Biomedtracker, Sitetrove) | Source of the LOA statistics in §1.2–1.3 | Enterprise, non-public |
| **Evaluate Pharma / Norstella** | Forecasts, consensus sales | Enterprise |
| **IQVIA / Pharmarack (India)** | Prescription and sales audit — Sun's 8.4% share figure comes from Pharmarack MAT | Enterprise |
| **GlobalData, Ozmosi (LENZ/BEAM)** | Trial + pipeline tracking | Enterprise |

### Tier 4 — scrapable but not offered as data
- **Company pipeline pages** (every top-30 pharma publishes a pipeline chart quarterly — parseable, and the only free source of asset-level phase data with company attribution).
- **Quarterly earnings PDFs and 10-K/20-F/Indian annual reports** — R&D spend, segment revenue, ANDA/NDA counts. Sun Pharma's ANDA counts in §4 came straight from a press-release PDF. `pdftotext -layout` works on almost all of them.
- **SEC EDGAR full-text search + XBRL financial statement datasets** — free bulk, no key, ideal for R&D-spend time series.
- **BSE/NSE filings + SEBI** for Indian issuers.
- **CDSCO** (cdsco.gov.in) approvals, **NPPA** price control lists, **CDSCO CT-approval lists** — poorly structured, scrapable, and almost nobody has normalised them.
- **Enamine / Mcule / WuXi GalaXi catalogues** — the make-on-demand spaces; Enamine REAL Space ~64.9–94.5B compounds from 169 parallel-synthesis protocols × 202,620 building blocks; ZINC-22 aggregates >37B free.

---

## 8. Concrete pipeline opportunities for DeepRealm

1. **Automated Target Dossier generator.** Join Open Targets (CC0) + DepMap + ChEMBL + AACT + SureChEMBL + OpenAlex into the exact artifact §2.1 describes, scored for tractability, competitive whitespace and clinical precedent. Nobody sells this as a self-serve product; every pharma builds it by hand. Reuses DeepRealm's existing researcher-harvesting stack directly.

2. **Competitive-landscape / "who else is on this target" pipeline.** AACT + company pipeline scrapes + SureChEMBL patents + Citeline-free proxies. The single most-asked question inside pharma BD, currently answered only by six-figure Cortellis subscriptions.

3. **Clinical failure post-mortem corpus.** AACT results + FDA CRLs + press releases, coded by failure cause (efficacy / safety / PK / commercial). This is the training set for the only prediction that matters — Phase II success — and no open version exists.

4. **Make-on-demand synthesis feasibility layer.** Enamine REAL / ZINC-22 / Mcule + retrosynthesis + building-block price and lead-time scraping. Turns "here is a designed molecule" into "here is a molecule you can order Tuesday for $180, delivered in 3 weeks" — which is the actual gap between simulation and reality DeepRealm says it wants to close.

5. **Indian lab & plant capability graph.** CDSCO/CDSCO-FDA facility registries + Syngene/Aragen/Sai/Anthem/Jubilant capability pages + Divi's/Laurus API portfolios + academic instrument registries. Nobody has mapped which Indian facility can actually run which chemistry at which scale. This is the physical-execution layer for step (2) of the pivot, and it is a defensible local advantage.

6. **Polymorph / solid-form risk register.** CCDC + patent solid-form claims + FDA labels. Solid-form is a place where accurate energetics has direct, expensive commercial consequences and where DeepRealm's physics is actually on-thesis.

7. **R&D spend and pipeline-productivity time series.** SEC EDGAR XBRL + Indian annual reports + FDA approvals, giving per-company $/approval — the metric every pharma board is judged on and which is surprisingly hard to get cleanly.

---

## 9. Open questions

1. What is the **published median number of compounds synthesised per lead-optimisation program**? Practitioner consensus is 1,000–2,500 but I could not find a primary benchmark. The 2025 *Nat Rev Drug Discov* paper "The changing landscape of medicinal chemistry optimization" (paywalled) likely contains it.
2. What fraction of the **2025 pipeline of each top-20 company is externally sourced**, asset by asset? Qualitative claims are everywhere ("15 of 20 rely predominantly on external innovation"); the asset-level breakdown sits behind Cortellis/Citeline.
3. **China-originated in-licensing share** in 2025 — widely reported as approaching a third of big-pharma in-licensed molecules, but I could not verify a primary figure. Flagged `[UNVERIFIED]`.
4. **Real CRO FTE rate cards.** Every vendor routes to "request a quote." Ranges in §2.5 are consensus, not sourced.
5. **What a DEL screen actually costs** as fee-for-service (HitGen/X-Chem/WuXi). UNC's DEL page offers either IP-sharing at no cost or "a negotiated fee-for-service arrangement" — no numbers published anywhere.
6. **2025-dollar replication of DiMasi.** Tufts CSDD has an open call for company data ("cost-study") but no updated figure has been published; every "$2.6B" citation in 2026 is still the 2016 paper in 2013 dollars.
7. Current **PubChem/PDB exact counts** — PubChem's statistics page is JS-rendered and did not yield to WebFetch; numbers in §7 marked accordingly.

---

## Sources

**Stage economics and attrition**
- Paul SM et al., "How to improve R&D productivity: the pharmaceutical industry's grand challenge," *Nat Rev Drug Discov* 9:203–214 (2010) — https://www.nature.com/articles/nrd3078 · full text https://gwern.net/doc/statistics/decision/2010-paul.pdf
- BIO / QLS Advisors / Informa Pharma Intelligence, "Clinical Development Success Rates and Contributing Factors 2011–2020" (Feb 2021) — https://go.bio.org/rs/490-EHZ-999/images/ClinicalDevelopmentSuccessRates2011_2020.pdf · https://www.bio.org/clinical-development-success-rates-and-contributing-factors-2011-2020
- Norstella/Citeline, "Why are clinical development success rates falling?" (May 2024) — https://www.norstella.com/insight/why-are-clinical-development-success-rates-falling/
- Citeline, "The Annual Clinical Trials Roundup, 2025 Edition" — https://www.citeline.com/en/resources/the-annual-clinical-trials-roundup-2025
- DiMasi JA, Grabowski HG, Hansen RW, "Innovation in the pharmaceutical industry: New estimates of R&D costs," *J Health Econ* 47:20–33 (2016) — https://pubmed.ncbi.nlm.nih.gov/26928437/
- Tufts CSDD cost study (open call) — https://csdd.tufts.edu/cost-study
- Wouters/Schoenberg systematic review — https://pmc.ncbi.nlm.nih.gov/articles/PMC8516790/

**Preclinical and clinical costs**
- Regfo, "IND-Enabling Studies: Timeline, Cost, and What You Need" (2025–26) — https://regfo.com/blog/ind-enabling-studies-timeline-cost-guide
- Altasciences, "Planning Your Preclinical Assessment" — https://www.altasciences.com/sites/default/files/2019-11/The%20Altascientist_issue11_0.pdf
- "Inclusion of phase III clinical trial costs in health economic evaluations," *BMC Health Serv Res* (2024) — https://link.springer.com/article/10.1186/s12913-024-11638-0
- Sofpromed, "How Much Does a Phase 3 Clinical Trial Cost?" — https://www.sofpromed.com/how-much-does-a-phase-3-clinical-trial-cost

**Hit finding**
- Fearon D et al., "Accelerating Drug Discovery With High-Throughput Crystallographic Fragment Screening," *Applied Research* (2025) — https://onlinelibrary.wiley.com/doi/10.1002/appl.202400192
- "Fragment-based drug discovery: A graphical review" — https://www.sciencedirect.com/science/article/pii/S2590257125000215
- DDW, "Size impact on primary screening libraries" — https://www.ddw-online.com/compound-profiling-size-impact-on-primary-screening-libraries-1360-201004/
- "DNA-Encoded Chemical Libraries: A Comprehensive Review" — https://pmc.ncbi.nlm.nih.gov/articles/PMC8369695/
- UNC Drug Discovery Initiative, DEL programme (HitGen >1 trillion compounds) — https://ddi.unc.edu/del/
- X-Chem DEL — https://www.x-chemrx.com/ · HitGen — https://www.hitgen.com/
- Enamine REAL Compounds / REAL Space — https://enamine.net/compound-collections/real-compounds · https://www.biosolveit.de/chemical-spaces/real-space/
- Tingle BI et al., "ZINC-22 — A Free Multi-Billion-Scale Database of Tangible Compounds," *J Chem Inf Model* (2023) — https://pubs.acs.org/doi/10.1021/acs.jcim.2c01253
- npj Drug Discovery, "Evaluation of DNA encoded library and machine learning model combinations for hit discovery" (2025) — https://www.nature.com/articles/s44386-025-00007-4

**Company financials and market caps**
- companiesmarketcap.com, largest pharmaceutical companies by market cap — https://companiesmarketcap.com/pharmaceuticals/largest-pharmaceutical-companies-by-market-cap/
- stockanalysis.com pharma and biotech lists — https://stockanalysis.com/list/biggest-pharmaceutical-companies/ · https://stockanalysis.com/list/biggest-biotech-companies/
- IntuitionLabs, "Pharmaceutical R&D Spending 2026" (data as of 31 Jul 2026) — https://intuitionlabs.ai/articles/pharma-rd-spending-percent-revenue-2026
- BioSpace, "Pharma R&D Spend Drops 3.6% as Pipeline Prioritizations Take Shape" — https://www.biospace.com/business/pharma-r-d-spend-drops-3-6-as-pipeline-prioritizations-take-shape
- Fierce Pharma, "The top 10 pharma R&D budgets of 2025" — https://www.fiercepharma.com/pharma/top-10-pharma-rd-budgets-2025
- Pfizer Q4 2025 earnings release — https://s206.q4cdn.com/795948973/files/doc_financials/2025/q4/Q4-2025-PFE-Earnings-Release.pdf
- Pfizer 2025 Annual Review — https://annualreview.pfizer.com/

**Indian pharma**
- Sun Pharma, "Q4 & full year results for FY26" (22 May 2026) — https://sunpharma.com/wp-content/uploads/2026/05/Press-Release-Sun-Pharma-Q4FY26-Financial-Result.pdf
- Indian Pharma Post, Sun Pharma FY26 — https://www.indianpharmapost.com/news/sun-pharma-reports-fy26-revenue-of-rs-58220-crore-net-profit-at-rs-11479-crore-20314
- The Financial World, "The Rise of ₹1 Lakh Crore Market Cap Pharma Club" (as of 2 Sep 2026) — https://www.thefinancialworld.com/the-rise-of-%E2%82%B91-lakh-crore-market-cap-pharma-club/
- Laafon, "Top 10 Pharma Companies in India (2026)" (19 Jun 2026, Nifty Pharma weights) — https://laafon.com/pharma-top-10-companies-in-india/
- Sai Life Sciences FY26 results — https://sailife.com/news/sai-life-sciences-limited-sustains-growth-momentum-in-q2fy26/
- Syngene International 4Q & FY2026 call transcript — https://www.syngeneintl.com/wp-content/uploads/2026/05/IR-Call-Transcript-Q4FY26.pdf
- Aragen, "Indian CDMOs expand capacities" — https://www.aragen.com/news/indian-cdmos-expand-capacities-syngene-and-aragen-lead-the-way/
- Dept. of Pharmaceuticals (GoI), "Study on CRO Sector in India" — https://pharma-dept.gov.in/sites/default/files/CRO%20Market%20Report_High%20Resolution.pdf

**AI / computational drug discovery**
- Insilico Medicine, Nature Medicine Phase IIa publication of rentosertib (Jun 2025) — https://insilico.com/news/tnrecuxsc1-insilico-announces-nature-medicine-publi · paper https://pubmed.ncbi.nlm.nih.gov/40461817/
- Insilico Phase III initiation — https://www.prnewswire.com/news-releases/insilico-initiates-phase-iii-clinical-trial-for-rentosertib-its-ai-empowered-tnik-inhibitor-for-idiopathic-pulmonary-fibrosis-302819553.html
- Isomorphic Labs / Lilly + Novartis collaborations (Jan 2024) — https://www.isomorphiclabs.com/articles/isomorphic-labs-kicks-off-2024-with-two-pharmaceutical-collaborations · https://www.prnewswire.com/news-releases/isomorphic-labs-announces-strategic-multi-target-research-collaboration-with-lilly-302027392.html · https://pharmaphorum.com/news/isomorphic-signs-lilly-novartis-3bn-ai-drug-hunt
- "The changing landscape of medicinal chemistry optimization," *Nat Rev Drug Discov* (2025) — https://www.nature.com/articles/s41573-025-01225-1

**Markets, licensing, outsourcing**
- Mordor Intelligence, Drug Discovery Outsourcing Market — https://www.mordorintelligence.com/industry-reports/drug-discovery-outsourcing-market
- Laboratorios Rubió, "Licensing Trends 2025: Fresh Data on In vs. Out for Pharma" — https://www.laboratoriosrubio.com/licensing-trends-2025-pharma/
- PharmExec, "2025 Pipeline Report" — https://www.pharmexec.com/view/2025-pipeline-report-the-edge-of-greatness
- Forbes/Zhavoronkov, "How Effective Is Big Pharma Internal R&D" — https://www.forbes.com/sites/alexzhavoronkov/2023/09/27/how-effective-is-big-pharma-internal-rd-and-how-to-boost-it/

**Regulatory**
- FDA, Novel Drug Approvals for 2025 — https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2025
- FDA, New Molecular Entity (NME) Drug and New Biologic Approvals — https://www.fda.gov/drugs/nda-and-bla-approvals/new-molecular-entity-nme-drug-and-new-biologic-approvals

**Data sources / APIs**
- ChEMBL downloads (v37) — https://chembl.gitbook.io/chembl-interface-documentation/downloads · FTP https://ftp.ebi.ac.uk/pub/databases/chembl/ChEMBLdb/latest/ · licence http://chembl.github.io/chembl-licensing/
- ChEMBL 36 release note — https://www.embl.org/news/updates-from-data-resources/chembl-36/ · https://chembl.blogspot.com/2025/09/chembl-36-is-out.html
- SureChEMBL bulk — https://ftp.ebi.ac.uk/pub/databases/chembl/SureChEMBL/bulk_data/latest/
- UniChem — https://ftp.ebi.ac.uk/pub/databases/chembl/UniChem/
- Open Targets Platform downloads + CC0 licence — https://platform.opentargets.org/downloads · https://platform-docs.opentargets.org/licence · paper https://academic.oup.com/nar/article/53/D1/D1467/7917960
- AACT / CTTI — https://aact.ctti-clinicaltrials.org/downloads · https://github.com/ctti-clinicaltrials/aact
- ClinicalTrials.gov API — https://clinicaltrials.gov/data-api/api
- openFDA authentication and rate limits — https://open.fda.gov/apis/authentication
- RCSB PDB growth statistics — https://www.rcsb.org/stats/growth/growth-released-structures
- PubChem statistics — https://pubchem.ncbi.nlm.nih.gov/docs/statistics
- DrugBank academic vs commercial licensing — https://go.drugbank.com/academic_research · https://trust.drugbank.com/drugbank-trust-center/drugbank-terms-of-service
- Clarivate Cortellis — https://clarivate.com/ · Citeline Biomedtracker — https://www.biomedtracker.com/

---

*Prepared for DeepRealm Labs (Mukul Kumar, mk@deeprealm.in). Figures marked `[UNVERIFIED]` could not be traced to a primary source in this pass and should be re-checked before being used in any external document or investor material.*
