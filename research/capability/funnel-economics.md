# Funnel Economics: What a Real Discovery Campaign Costs and Yields

**DeepRealm Labs / industry-ops research · capability axis · compiled 2026-09-11**
FX used throughout (frankfurter.dev, ECB reference, 2026-09-11): **USD 1 = INR 95.56 = EUR 0.86266 = GBP 0.7403**; GBP 1 = USD 1.3508.

This dossier is the **empirical conversion-rate layer** of the scale. The other axes say what you can
compute and what you can buy. This one says what a dollar actually converts into, measured on
published campaigns. It extends — does not repeat — `industry/pharma-discovery.md` (stage costs,
Paul/DiMasi model), `industry/candidate-to-reality.md` (the adjudication gap) and
`industry/lab-operations.md` (instrument capex).

Convention: **[M]** = measured/disclosed in a citable primary source. **[D]** = derived by me from
[M] inputs, with the arithmetic shown. **[UNVERIFIED]** = industry-consensus band I could not close
against a primary source. Every dollar figure carries a date.

---

## 0. The three numbers that set the business model

1. **Compute is free relative to matter, by 2 to 6 orders of magnitude.** Docking one compound costs
   **$1.0 × 10⁻⁴** [D, from 36 s/CPU-core and $0.01/CPU-hr]. Buying and assaying that compound costs
   **$200–$500**. The ratio is **2×10⁶ to 5×10⁶**. Even the most expensive routine physics — relative
   FEP at 8 GPU-hours/molecule — costs **$2.64–$31.92** per molecule, still **60× to 4,000×** cheaper
   than making it.
2. **For a 1–3 person team, cost per validated hit is labour-dominated, not chemistry-dominated,
   below ~110 compounds made per campaign** (India cost base) [D, §7]. This inverts the instinct to
   economise on reagents.
3. **The cost of one experimentally validated hit** ranges from **$1,600 (structure-based virtual
   screen, chemicals only)** to **$12.5M (a development candidate)** to **undefined (A-Lab's novel
   inorganic materials: 353 experiments, 0 novel materials surviving audit)**. §9 is the table.

---

## 1. Pharma: total cost per approved drug, and the actual dispute

The four load-bearing estimates, with their methods, because the 4× spread is entirely methodological:

| Source | Out-of-pocket | Capitalised | CoC | n | Cohort |
|---|---|---|---|---|---|
| Paul et al., *Nat Rev Drug Discov* 9, 203 (2010) | $873M | $1,778M | 11% | 13 firms (PBF benchmark) | Big pharma internal benchmarking |
| DiMasi et al., *J Health Econ* 47, 20 (2016) | $1,395M (2013 USD) | **$2,558M** | 10.5% | 106 drugs, 10 firms | Confidential survey, firm-supplied |
| **Prasad & Mailankody**, *JAMA Intern Med* 177, 1569 (2017) | **median $648.0M** (range $157.3M–$1,950.8M) | $757.4M @7%; $793.6M @9% | 7–9% | **10** | SEC filings of firms with **no prior approved drug**, cancer drugs 2006–2015 [M] |
| Wouters, McKee & Luyten, *JAMA* 323, 844 (2020) | — | **median $985.3M** (95% CI 683.6–1,228.9); **mean $1,335.9M** (1,042.5–1,637.5) | 10.5% | **63 of 355** approvals 2009–2018 | SEC filings + Drugs@FDA + ClinicalTrials.gov [M] |

**Resolution of the dispute, stated precisely.** The gap is not fraud on either side; it is three
choices. (a) *Cohort*: Prasad selected single-asset firms, which never pay for a full failed
portfolio; DiMasi surveyed firms that do. (b) *Cost of capital*: 0% vs 7% vs 9% vs 10.5% vs 11%
moves the answer by ~2×. (c) *Failure attribution*: Wouters explicitly accounts for failed trials
and still lands at $985M median, roughly **2.6× below DiMasi**, which is the honest size of the
disagreement once methods are matched.

The decisive datum is Prasad & Mailankody's revenue column, which nobody disputes: **total revenue
since approval $67.0B against total R&D of $7.2B ($9.1B at 7% CoC) across 10 drugs — a 7.4–9.3×
return**, median revenue per drug **$1,658.4M** [M]. Whatever development costs, it is not the
binding constraint on the industry. Capital is not scarce; *credible candidates* are.

Therapeutic-area spread (Wouters) is larger than the inter-study spread: nervous system median
**$765.9M**, antineoplastic/immunomodulating median **$2,771.6M** [M] — a 3.6× range inside one
consistent method.

**For DeepRealm this table is a distraction.** You will never be paid per approved drug. You will be
paid per stage-gate artifact. Those prices are §2.

---

## 2. What each stage-gate artifact is actually worth

From Paul et al. (2010), reading the WIP column as a price list rather than a cost model:

| Artifact delivered | Cost/project | Projects consumed per launch | Fully-attrited value |
|---|---|---|---|
| Confirmed hit list (structurally enabled) | $1M | 24.3 | $24M o-o-p / $94M capitalised |
| Lead series declaration | $2.5M | 19.4 | $49M / $166M |
| **Development candidate (PCC) nomination** | **$10M** | 14.6 | **$146M / $414M** |
| IND package | $5M (2010); $2.5–5M actual CRO spend 2025–26 | 12.4 | $62M / $150M |

The **development candidate is the most expensive discovery artifact and the one with the sharpest
publicly disclosed AI compression factor** (§3). It is the correct commercial target for a
physics-and-verification company.

---

## 3. Computational campaigns: the disclosed conversion rates

### 3.1 Recursion/Exscientia FY2025 Form 10-K (filed 2026-02-25) — the best audited funnel in existence

Verbatim from Item 1, "Centaur Chemist" [M]:

- **100 million+ molecules generated virtually** using synthetically-aware design, in 2025 alone
- **~90% of synthesized molecules are AI-generated**, scored and prioritised — all patentable
- **"On average, only ~330 compounds are synthesized per program to achieve an advanced candidate in
  ~17 months, compared to industry average of over 2,500 compounds and 42 months"**
- **>10 development candidates** designed to date

This single sentence closes the `[UNVERIFIED]` gap in `pharma-discovery.md` §2.5 from both sides at
once: it puts the **traditional med-chem number at >2,500 compounds / 42 months** and the
**AI-augmented number at ~330 compounds / 17 months** — a **7.6× compound compression and a 2.5×
time compression**, in an SEC-filed document rather than a press release.

Recursion's supporting scale, same filing [M]: automated high-throughput labs running **>2,000,000
experiments per week**; **>50 petabytes** of multimodal data; total R&D expense **$475.271M** FY2025
(Platform $232.557M, Discovery $81.808M, Clinical $81.102M, acquired IPR&D $22.840M, SBC $63.177M);
net loss **$644.8M**; cash $753.9M.

**Recursion's maps-per-dollar** [D]: Platform R&D $232.557M ÷ (2×10⁶ experiments/wk × 52 wk) =
**$2.24 per experiment**. That is the industrialised floor for a phenomics well. Their own stated
biological yield: **">100 novel insights triaged into ~10 actionable and translatable targets"** [M]
— i.e. **10⁸ experiments/yr → ~10 validated targets/yr**, or **~$23M of platform R&D per
translatable target**.

### 3.2 Schrödinger FY2025 Form 10-K (filed 2026-02-25)

- **"Our platform can explicitly evaluate billions of molecules per day, whereas traditional drug
  discovery methods only synthesize and evaluate approximately one thousand molecules per year"** [M]
  — the cleanest statement anywhere of the denominator a med-chem team actually operates on.
- FEP+ validation: **"approximately 3,000 molecules across approximately 90 distinct projects"** [M]
  — ~33 molecules per project in the benchmark set.
- Commercial traction, which is the price of the software layer: **27 commercial customers with ACV
  ≥ $1.0M** (down from 29 in FY2024), **average ACV among them $3.9M** (up from $3.3M); top-20 pharma
  cohort = **$73.7M (37%) of software revenue**, **$80.8M (41%) of ACV**; software revenue **$101.448M
  licence + $45.123M hosted = $146.571M** [M].

**Read those two together.** The whole software industry for physics-based design is ~$150M/yr of
revenue at Schrödinger, and the average large customer pays $3.9M/yr. That is the entire addressable
price point for "sell the calculation."

### 3.3 Insilico Medicine — the claim and the independent commentary

- **Zhavoronkov et al., *Nat Biotechnol* 37, 1038 (2019)**, DOI 10.1038/s41587-019-0224-x: GENTRL
  designed DDR1 inhibitors **in 21 days**; **4 compounds active in biochemical assays, 2 validated in
  cell-based assays**, one with favourable mouse PK [M].
- **Independent commentary: Walters & Murcko, "Assessing the impact of generative AI on medicinal
  chemistry," *Nat Biotechnol* 38, 143 (2020)**, DOI 10.1038/s41587-020-0418-2, with the authors'
  **Reply**, DOI 10.1038/s41587-020-0417-3. This is the exchange to cite whenever the 21-day number
  is quoted at you.
- **Ren et al. / rentosertib (ISM001-055)**, *Nat Biotechnol* (2024), PMC11738990: **"completed in
  roughly 18 months from target discovery to preclinical candidate nomination"** [M]. The
  phase 2a paper (PMC12353801, 2025) adds: **"phase 0/1 clinical testing to under 30 months from the
  initiation of target discovery"** [M].
- **Neither paper discloses how many molecules were synthesized, nor any cost.** I checked both full
  texts. Any "$2.6M to preclinical candidate" figure circulating is **not in the peer-reviewed
  record** — treat as [UNVERIFIED] until someone produces the filing.

### 3.4 The compute cost of the computational stage — explicit formulas

**Docking.** Measured throughput in the V-SYNTHES2 workflow: **~36 s per compound on a single CPU
core** [M, *npj Drug Discovery* 2026, DOI 10.1038/s44386-026-00053-6].

    C_dock(N) = N × (36/3600) CPU-hr × p_cpu = N × 0.01 × p_cpu

| N compounds | CPU-hours | @ $0.01/CPU-hr (spot/owned) | @ $0.045/vCPU-hr (AWS on-demand) | Wall-clock on 64 cores |
|---|---|---|---|---|
| 10⁶ | 10,000 | $100 | $450 | 6.5 days |
| 3.8×10⁶ (V-SYNTHES2 actual) | **38,400** [M] | **$380** [M] | $1,728 | **25 days** |
| 3.6×10¹⁰ (full REAL, brute force) | **3.6×10⁸** [M] | **$3.6M** [M] | $16.2M | **642 years** |

The paper's own framing [M]: brute-force docking of 36B REAL Space is "~130 years of wall-clock time
on 320 CPU cores"; V-SYNTHES2 reduces it to 3.8M compounds docked — **a ~10,000× cost reduction from
the algorithm, not the hardware.** Retain that sentence. It is the single best argument that a
one-person team with a better method beats a funded team with more silicon.

**Free-energy perturbation.** From *J Chem Theory Comput* 20 (2024) 4400, DOI 10.1021/acs.jctc.4c00399 [M]:
RFEP on 10,000 molecules costs **upward of 80,000 GPU-hours** → **8 GPU-hr/molecule**. Absolute FEP is
**4–10× slower** → **320,000–800,000 GPU-hours (36.5–91.3 GPU-years) for 10,000 ligands** → 32–80
GPU-hr/molecule. Same paper: high-throughput docking of hundreds of millions of compounds required
"upward of 40,000 core hours."

    C_RFEP(N) = N × 8 GPU-hr × p_gpu       C_AFEP(N) = N × (32 to 80) GPU-hr × p_gpu

GPU spot prices, **retrieved 2026-09-11**: RunPod community RTX A6000 48 GB **$0.33/hr**, A100 PCIe
80 GB **$1.19/hr**, H100 PCIe **$1.99/hr**, H200 **$3.59/hr**; Lambda H100 SXM **$3.99–4.29/hr**,
A100 SXM **$1.99–2.79/hr**, B200 **$6.69–6.99/hr**, GH200 **$2.29/hr** [M].

| Method | GPU-hr/molecule | $/molecule @ A6000 $0.33 | @ A100 $1.19 | @ H100 $3.99 |
|---|---|---|---|---|
| Docking (CPU) | — | **$0.0001–0.00045** | | |
| RFEP | 8 | **$2.64** | $9.52 | $31.92 |
| AFEP | 32–80 | $10.56–$26.40 | $38–$95 | $128–$319 |

**Compare to making the molecule**: catalogue fragment **$28** [M, §5.1]; Enamine REAL make-on-demand
**$100–200** [UNVERIFIED]; custom med-chem synthesis **$2,000–10,000** [UNVERIFIED]. RFEP on a
consumer-class GPU is cheaper than buying the compound from a catalogue.

---

## 4. Hit-finding conversion rates, by route

All rates are **confirmed actives ÷ compounds physically tested**, which is the only comparable
denominator.

| Route | Library evaluated | Physically tested | Confirmed hits | Hit rate | Source |
|---|---|---|---|---|---|
| **HTS, phenotypic (GSK TCAMS)** | 1,986,056 | 1,986,056 | **13,533** (≥80% inhib. @ 2 µM) | **0.68%** | Gamo et al., *Nature* 465, 305 (2010) [M] |
| **HTS, phenotypic (Novartis/GNF–St Jude)** | 309,474 | 309,474 | 172 profiled → 19 new inhibitors of 4 validated targets | ~0.06% to target-validated | *Nature* 465, 311 (2010), DOI 10.1038/nature09099 [M] |
| **SBVS, ultra-large (D₄ receptor)** | 138M docked (of 170M REAL) | **549** | **81 new chemotypes**, 30 submicromolar, best **180 pM** | **14.8%** (5.5% submicromolar) | Lyu et al., *Nature* 566, 224 (2019) [M] |
| **SBVS, ultra-large (AmpC)** | 99M docked | **44** | phenolate series, optimised to 77 nM | ~11% | same [M] |
| **Synthon SBVS (V-SYNTHES, CB₂)** | 11B space, <0.1% docked | ~60 | **33% hit rate**, 14 submicromolar, best Kᵢ 0.9 nM | **33%** | Sadybekov et al., *Nature* 601, 452 (2022) [M] |
| **Synthon SBVS (V-SYNTHES2, cPLA₂)** | 36B space, 3.8M docked | **117** | **19** (>40% inhib. @ 10 µM); best 0.88 nM after opt. | **16%** | *npj Drug Discov* (2026), DOI 10.1038/s44386-026-00053-6 [M] |
| **DEL-ML, fully open (WDR91)** | 3B DEL trained; 37B REAL screened | **48** | **7** SPR-confirmed, K_D 2.7–21 µM, + co-crystals | **15%** | *J Med Chem* (2025), DOI 10.1021/acs.jmedchem.5c01972 [M] |
| **Crystallographic fragments (LoCoFrag100)** | 100 fragments, 20 cocktails | 20 cocktail soaks / ~6–20 crystals | 1–6 fragments | **1–6%** | *FEBS Lett* (2026), DOI 10.1002/1873-3468.70281 [M] |
| **Crystallographic fragments (Jena library)** | 96 | 96 crystals | — | **9.4%** | tabulated in same [M] |
| **Crystallographic fragments (MiniFrags)** | 80 | 80 crystals | — | **44% (average)** | tabulated in same [M] |

**The enrichment law.** Modern structure-based virtual screening delivers **11–33% confirmation,
centred ~15%**, against HTS at **0.68%**. Enrichment ≈ **22×** on the tested-compound denominator
[D]. But note the asymmetry HTS defenders are right about: HTS tested **2 million** compounds and
produced **13,533** starting points; SBVS tested **48–549** and produced **7–81**. **SBVS buys you a
cheap campaign, not a big one.** For a 1–3 person team that is exactly the right trade.

**The adjudication warning, quantified.** Schiebel et al. compared **seven** biophysical methods for
detecting fragment binding to endothiapepsin across **361 fragments** and found **the overlap among
all seven methods was zero** — not a single fragment was detected by all seven [M, cited in *Nat
Commun* 16 (2025), DOI 10.1038/s41467-025-59233-z]. Your "validated hit" is method-defined. Any
conversion rate quoted without naming the confirmation assay is uninterpretable.

---

## 5. The price list: what matter and measurement actually cost

### 5.1 Compounds — the only fully auditable price I found

**LoCoFrag100** (Dundee, *FEBS Lett* 2026) [M]: **225 compounds purchased from Fluorochem for
£3,887.10 + £777.42 VAT = £4,664.52**, at ≥250 mg each. That is **£20.73 = $28.00 = ₹2,676 per
compound**. Their selection filter itself is a price statement: *"price below £40 with the quantity
over 250 mg."* A 100-fragment screening library is a **$6,301 / ₹602,000** one-time capital item,
amortisable across every target the team ever looks at.

| Item | Price | Basis |
|---|---|---|
| Catalogue fragment, ≥250 mg | **£20.73 / $28.00 / ₹2,676** | [M] LoCoFrag100 actual invoice |
| Enamine REAL make-on-demand, 20–100 mg | $100–200, **80% synthesis success in 4 weeks** | success rate [M] *npj Drug Discov* 2026; price [UNVERIFIED] |
| Custom med-chem synthesis, novel scaffold | $2,000–$10,000 | [UNVERIFIED] |
| Enamine REAL space size | **36 billion** (2026); 11B in 2022; ZINC-22 >37B | [M] |
| mcule Full (purchasable + ULTIMATE) | **140,523,943 compounds** as of 2026-08-01 | [M] |

**Vendor price opacity is itself a finding.** Enamine, Chemspace, mcule, HitGen, Charles River and
every discovery CRO route pricing through "request a quote." mcule states explicitly: *"we will
provide you with a quote on-the-fly ... or Next-Day Quote ... in 24–48 hours"* [M]. **There is no
public CRO price list.** Any single-number cost-per-compound in a business plan is a guess; build
the model with a band and a sensitivity.

### 5.2 Instrument time — published core-facility rates

ASU Eyring Materials Center published rate schedule, retrieved 2026-09-11 [M]. Four-tier structure
(internal academic / external academic / ? / industry), USD per hour:

| Tier band observed | Low-end instruments | Mid | High-end instruments |
|---|---|---|---|
| Internal academic | $25/day–$31/hr | $40–54/hr | **$79/hr** |
| External academic | $60/day–$65/hr | $91–106/hr | **$168/hr** |
| Third tier | $91–96/hr | $100–139/hr | $139/hr |
| **Industry** | **$161/hr** | $196–211/hr | **$273/hr** |

Membership tiers for the same facility: Platinum **$50,000/yr** (25% discount), Gold $25,000/yr
(20%), Silver $20,000/yr (15%), Bronze $10,000/yr (10%); per-student access **$1,200/student** [M].

**Read the industry/academic spread: 3.5–5.2×.** An academic affiliation is worth more than a GPU.
This is a direct argument for keeping the IISc relationship live and formal.

**Synchrotron beamtime for crystallographic fragment screening is effectively free to peer-reviewed
academic users** (Diamond Light Source was used for LoCoFrag100 data collection with no cost line in
the paper). **>10 major synchrotrons** worldwide now run dedicated fragment-screening workflows with
libraries **up to 1,000 fragments**; the community projects **1,000 campaigns/yr × 1,000 compounds =
10⁶ diffraction datasets/yr**, yielding **~10⁵ protein–ligand structures/yr at an assumed 10% hit
rate** [M, DOI 10.1038/s41467-025-59233-z]. **That is the largest free measurement resource in
structural biology and it is under-exploited by computational groups.**

### 5.3 Automation capex

| Platform | Capex / throughput | Source |
|---|---|---|
| "Frugal Twin" low-cost SDL | **<$50,000** off-the-shelf | [M] *ACS Cent Sci* (2026), DOI 10.1021/acscentsci.5c01624 |
| Lab-scale automated inorganic synthesis modules | **12 samples per run**, 400 mg–1 g isolated yield per sample | [M] *Chem Eur J* (2025), DOI 10.1002/chem.202502072 |
| AMANDA "LineOne" thin-film device SDL | **216 devices per workday** | [M] same review |
| A-Lab hardware list | 4 box furnaces, 2× UR5e, 1 Mitsubishi arm, powder dispensers, centrifuges, XRD — **capex not disclosed** | [M] *Nature* 624, 86 (2023) |
| Acceleration Consortium (Toronto) | **$200M** CFREF grant | [M] |
| NRC Canada Materials for Clean Fuels | **$57M** | [M] |
| Opentrons Flex liquid handler | from **$26,400**; NGS workstation from $55,100 | [M] prior dossier `lab-operations.md` |

**A "Frugal Twin" at <$50,000 = ₹4.78M is within reach of a DPIIT-recognised startup with a seed
round.** The $200M Acceleration Consortium is not a competitor you out-spend; it is a standards body
whose outputs you consume.

---

## 6. Materials: the conversion rates, and the number that is undefined

### 6.1 A-Lab (Szymanski et al., *Nature* 624, 86, 2023) — full disclosed funnel [M]

- **57 targets attempted; 36 realised; 17 days continuous operation; throughput >2 materials/day**
- **353 synthesis recipes tested** in total → **9.8 experiments per realised target** [D]
- 4 results inconclusive from ambiguous XRD
- **Failure modes, counted**: slow reaction kinetics **11/17**; computational inaccuracy **3**;
  precursor volatility **1**; product amorphisation **1**; metastable/unaccounted **1**
- Precursor bottles held 50–100 g of powder

**Cost model** [D, with every assumption labelled]:

    C_experiment = c_precursor + c_consumable + (CAPEX / N_lifetime) + (FTE_cost × T / N_experiments)

- Precursor, ~1 g research-grade oxide/carbonate at $0.5–$10/g → **$1–$10** [UNVERIFIED unit price band]
- Crucible, XRD consumables, gas → **$5–$20** [UNVERIFIED]
- Capex, built up from the disclosed component list: furnaces $20–60K + 2× UR5e ~$70K + Mitsubishi
  arm ~$50K + benchtop XRD $80–150K + powder dispensing $100–300K → **$0.4M–$1.0M hardware**, plus
  2–4 person-years integration [UNVERIFIED — A-Lab never published capex]
- Amortised over 3 yr at 20.8 exp/day × 250 days = 15,600/yr = 46,800 lifetime → **$9–$21/experiment**
- **All-in: ~$30–$85 per experiment; ~$300–$830 per realised target** [D]
- Whole 17-day campaign consumables: 353 × ~$20 ≈ **$7,060** [D]

### 6.2 …and then the audit

**Leeman et al., *PRX Energy* 3, 011002 (2024)** re-examined all 43 claimed products, identified four
classes of analytical shortfall, and concluded **"no new materials have been discovered in that
work"** — with two-thirds of claimed successes likely **known compositionally-disordered versions** of
the predicted ordered compounds. ***Nature* Author Correction, 19 January 2026**
(10.1038/s41586-025-09992-y) conceded the materials were **"new to the prediction platform, not
necessarily new to science."**

**Therefore:**

    Cost per experimentally validated NOVEL inorganic material, A-Lab campaign
      = (353 experiments × $30–85) / 0 novel materials
      = UNDEFINED

**This is the single most important number in this dossier.** A fully-automated, DeepMind-fed,
Berkeley-run campaign converted 353 experiments and 17 days into **zero** audited novel materials.
The marginal cost of an *experiment* was ~$50. The marginal cost of a *defensible claim* was
infinite. The gap between those two numbers is the entire product opportunity identified in
`candidate-to-reality.md` §D.1.

### 6.3 GNoME (Merchant et al., *Nature* 624, 80, 2023) [M]

- **2.2M structures** predicted stable w.r.t. prior work; **381,000 new entries → 421,000 total
  stable crystals**; **>45,500 novel prototypes**
- **736 structures independently experimentally realised**; **184 of those novel since project start**
- Of 3,182 compositions added to Materials Project since the snapshot, 2,202 in GNoME, **91% structure match**
- **"hundreds of millions of first-principles calculations"** — compute cost never disclosed

**Conversion** [D]: 2.2M → 736 realised = **0.033%**; → 184 novel = **0.0084%**, i.e. **1 novel
realised material per ~12,000 predicted stable structures**. And the realisation was performed by
*other groups, at their own expense, over years*. **GNoME externalised 100% of its validation cost.**
DeepRealm cannot. Any materials plan that assumes the world will validate your predictions for free
is assuming a DeepMind-sized reputational gravity well.

### 6.4 Matbench Discovery, live leaderboard retrieved 2026-09-11 [M]

| Rank | Model | F1 | **DAF** | Precision | Recall | Date added |
|---|---|---|---|---|---|---|
| 1 | TECE-OAM-RRA-1.0 | 0.929 | 6.073 | 0.928 | 0.978 | 2026-07-05 |
| 3 | EquiformerV3+DeNS-OAM | **0.931** | 6.074 | 0.928 | 0.978 | 2026-04-07 |
| 5 | PET-OAM-XL | 0.924 | **6.075** | 0.929 | 0.977 | 2026-01-10 |
| 7 | eSEN-30M-OAM | 0.925 | 6.069 | 0.928 | 0.977 | 2025-03-17 |
| 9 | Nequip-OAM-XL | 0.906 | 5.869 | 0.897 | 0.971 | 2025-11-30 |

**Discovery Acceleration Factor is pinned at 6.07 and has not moved in 18 months** while a dozen
labs push F1 from 0.925 to 0.931. The prior dossier said "stuck at ~6×"; this confirms it to three
significant figures with a July-2026 datestamp. **The screening-enrichment axis is exhausted as a
competitive surface.**

---

## 7. The formula: cost per validated hit

    N_validated = N_made × P_confirm
    C_total     = N_eval × c_compute + N_made × (c_acquire + c_assay) + T × c_FTE
    C_hit       = C_total / N_validated

Since `N_eval × c_compute` is negligible whenever N_eval < 10⁹ and c_compute < $10⁻³ (§3.4), drop it:

    C_hit ≈ (c_acquire + c_assay)/P_confirm  +  (T × c_FTE)/(N_made × P_confirm)
              └── chemistry term ──┘            └──── labour term ────┘

**The two terms are equal at**

    N_made* = T × c_FTE / (c_acquire + c_assay)

Worked with WDR91 parameters (N_made = 48, P_confirm = 0.146, c_acquire + c_assay = $150 + $80 = $230,
T = 0.75 FTE-yr) [D]:

| Cost base | c_FTE (fully loaded) | Chemistry term | Labour term | **C_hit** | **N_made\*** |
|---|---|---|---|---|---|
| **India, 1 founder-engineer** | $33,000 (₹3.15M) | $1,575 | $3,531 | **$5,106 (₹488,000)** | **108 compounds** |
| India, Indian discovery-CRO FTE | $95,000 [UNVERIFIED band] | $1,575 | $10,168 | $11,743 | 310 |
| US/EU academic postdoc + overhead | $150,000 | $1,575 | $16,054 | $17,629 | 489 |
| **US/EU industry med-chem FTE** | $250,000 | $1,575 | $26,755 | **$28,330** | **815** |

**Three conclusions that follow directly and are not obvious:**

1. **The same experimentally validated hit costs $5,106 in India and $28,330 in the US — a 5.5×
   structural arbitrage** that has nothing to do with algorithms, GPUs or quantum chemistry. It is the
   largest single lever DeepRealm has, and it is already in hand.
2. **Below ~110 compounds made per campaign, an Indian team is labour-dominated.** Buying more
   compounds is therefore *cheap* relative to the founder's time up to that point. The correct policy
   is to **order more compounds per campaign than instinct suggests**, because the marginal hit is
   $1,575 of chemistry against $3,531 of amortised salary. A US team does not reach that regime until
   ~800 compounds.
3. **Compute never appears in the answer.** At $380 for a 36-billion-compound screen, the compute
   line is 0.8% of a $48,000 campaign. **Buying GPUs to win this game is a category error.** The GPU
   matters only where it buys *accuracy the experiment cannot cheaply supply* — which is precisely
   the SQD / strongly-correlated / adjudication corner, not the screening corner.

---

## 8. Academic reality: what one PhD-year buys

| Quantity | Value | Source |
|---|---|---|
| Free CPU for a giga-scale screen | 38,400 CPU-hours on a university cluster (UNC "Longleaf"), **2 days on 800 CPUs**, for the entire 37B-compound WDR91 screen | [M] DOI 10.1021/acs.jmedchem.5c01972 |
| Academic instrument rate discount vs industry | **3.5–5.2×** | [D] from ASU schedule [M] |
| Synchrotron fragment-screening beamtime | **free** to peer-reviewed academic users; >10 facilities globally; libraries to 1,000 fragments | [M] DOI 10.1038/s41467-025-59233-z |
| Output of one focused PhD-year, computational | **one campaign** of the WDR91 shape: 1 target, ~10⁹–10¹⁰ compounds screened, 48–120 compounds tested, **7–19 validated hits**, 1–3 co-crystal structures, 1 paper | [D] from the three campaigns in §4 |
| Full academic HPC allocation cost to the researcher | **$0** at NSF ACCESS / university clusters; the resource pages did not render a credit table in-session | [UNVERIFIED — could not retrieve ACCESS exchange rates] |

**The measured output of one person-year of good computational work is 7–19 experimentally validated
micromolar binders with structures.** That is the honest unit of production. It is not "a drug." It
is not "a new material." Price everything against it.

---

## 9. THE CONVERSION TABLE — dollars in → evaluated → made → validated

All costs 2026-09-11 USD (₹ at 95.56). **Bold = the cost of one experimentally validated hit.**

| Campaign archetype | Evaluated | Made / tested | **Validated** | Campaign cost | **Cost per validated hit** |
|---|---|---|---|---|---|
| **Crystallographic fragment screen** (LoCoFrag100 shape) | 100 fragments | 20 cocktail soaks, ~6–20 crystals | **1–6 fragment hits with structures** | £4,665 library (one-time, reusable) + free beamtime + protein ~$8,000 | **$1,400–$14,000** (₹134K–1.34M); **~$2,300 marginal** once library owned [D] |
| **Synthon SBVS** (V-SYNTHES2 / cPLA₂ shape) | 3.6×10¹⁰ space, 3.8×10⁶ docked | 117 | **19** (>40% @10 µM) | $380 compute + ~$17,550 compounds + ~$12,000 assay + 0.75 FTE | India **$2,600**; US **$12,700** [D] |
| **DEL-ML open** (WDR91, actual) | 3×10⁹ DEL + 3.7×10¹⁰ REAL | 48 | **7 SPR binders + co-crystals** | India ~$35,700; US ~$198,300 [D] | **India $5,106 (₹488K); US $28,330** [D] |
| **Ultra-large SBVS** (Lyu D₄, actual) | 1.38×10⁸ docked | 549 | **81 chemotypes / 30 submicromolar** | $14 compute + $82,350 compounds + $54,900 assay + $33,000 FTE = **$170,264** | ~**$2,100/chemotype**; **$5,675/submicromolar** [D] |
| **Industrial HTS** (GSK TCAMS, actual) | 1,986,056 | 1,986,056 | **13,533 confirmed** | deck capital **>$20M** sunk; campaign $2–5M [UNVERIFIED] | **$150–$370** marginal; **>$1,630** including deck [D] |
| **Recursion phenomics platform** (actual) | ~10⁸ experiments/yr | 10⁸ wells | **~10 translatable targets/yr** | **$232.557M platform R&D** [M] | **$2.24/experiment**; **~$23M per translatable target** [D] |
| **AI med-chem to development candidate** (Exscientia, actual) | 10⁸ virtual | **~330** | **1 advanced candidate, 17 months** | ~$10M (Paul LO stage) | **~$10M per candidate** |
| **Traditional med-chem to candidate** | ~1,000/yr | **>2,500** | **1 candidate, 42 months** | $10M LO + $2.5M H2L | **~$12.5M per candidate** |
| **Autonomous inorganic synthesis** (A-Lab, actual) | 2.2M GNoME predictions → 57 targets | **353 experiments** | **36 "realised"; 0 novel after audit** | ~$7,060 consumables + $0.4–1.0M capex | **$300–$830/realised target**; **UNDEFINED per novel material** |
| **Computational materials screening** (GNoME, actual) | 2.2M stable predicted | 736 realised *by third parties* | **184 novel** | compute undisclosed; validation cost externalised | **not computable from public data** |
| **One approved drug** (portfolio level) | — | — | 1 NME | $648M–$2,558M | **$648M (Prasad) / $985M (Wouters median) / $2,558M (DiMasi)** |

---

## 10. What this means for a 1–3 person Indian team with Kanad

1. **Your reachable unit of work is the $5,000-per-validated-hit campaign, not the $10M candidate.**
   One founder-year produces 7–19 validated binders. Price, staff and pitch against that.
2. **Do not buy GPUs to compete on screening.** $380 of CPU screens 36 billion compounds. The
   binding constraint is matter and person-time, in that order above ~110 compounds/campaign.
3. **Buy the fragment library.** £4,665 / ₹602,000 is a one-time, reusable, target-agnostic capital
   item that unlocks 1–6% hit rates with *structures* — the highest-information hit type — and pairs
   with free synchrotron beamtime. Nothing else in this dossier has that capital efficiency.
4. **The IISc affiliation is worth 3.5–5.2× on every instrument hour** and converts synchrotron
   beamtime from a cost line to zero. Formalise it; it is a larger economic asset than the MI300X work.
5. **Sell adjudication, not generation.** A-Lab's marginal experiment cost ~$50 and its marginal
   *defensible claim* cost was infinite. Matbench DAF is pinned at 6.07. Schiebel's seven methods had
   zero overlap on 361 fragments. Every one of these is a demand signal for calibrated verification.
6. **Kanad's SQD/CASSCF/NEVPT2 stack is priced against FEP, not against DFT.** RFEP costs 8
   GPU-hr/molecule = $2.64–$31.92. That is the incumbent price of "an accurate number about one
   molecule." Anything Kanad delivers must beat that on accuracy-per-dollar *for the strongly
   correlated cases where FEP's force field is wrong* — 3d transition-metal actives, spin-state
   ordering, magnetic exchange. That is a defensible corner; general-purpose affinity is not.
7. **Never quote a cost-per-compound as a single number.** There is no public CRO price list (mcule,
   Enamine, Chemspace, HitGen all quote-only). Model with bands and publish the sensitivity — doing
   so credibly is itself a differentiator in a field where everyone quotes point estimates.

---

## 11. Open questions I could not close

- **Enamine/Chemspace/mcule per-compound make-on-demand price** — all quote-gated. Band $100–200 carried as [UNVERIFIED].
- **A-Lab and GNoME capex/compute cost** — never disclosed by either group.
- **Insilico's cost per preclinical candidate** — not in the peer-reviewed record.
- **HTS cost per well** — no primary source found; GSK does not publish TCAMS campaign cost.
- **REACH registration fee schedule** — ECHA (Azure WAF 403) and EUR-Lex both blocked in-session.
- **Ames test / genotox list prices** — Charles River 403; all CROs quote-only.
- **NSF ACCESS credit exchange rates** and **Indian NSM/PARAM INR per core-hour** — pages did not render.
- **CSIR JRF/SRF stipend rates** — csirhrdg.res.in did not serve the OM in-session. India FTE band $70–120K carried from `pharma-discovery.md` as [UNVERIFIED].

---

## Sources

**SEC filings (primary, audited)**
- Recursion Pharmaceuticals, Form 10-K FY2025, filed 2026-02-25. https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm
- Schrödinger, Inc., Form 10-K FY2025, filed 2026-02-25. https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm

**Cost of drug development**
- Prasad V, Mailankody S. *JAMA Intern Med* 177(11):1569–1575 (2017). DOI 10.1001/jamainternmed.2017.3601 · PMC5710275
- Wouters OJ, McKee M, Luyten J. *JAMA* 323(9):844–853 (2020). DOI 10.1001/jama.2020.1166 · PMC7054832
- DiMasi JA, Grabowski HG, Hansen RW. *J Health Econ* 47:20–33 (2016).
- Paul SM et al. *Nat Rev Drug Discov* 9:203–214 (2010).

**Hit finding and conversion rates**
- Gamo F-J et al. *Nature* 465:305–310 (2010). PMID 20485427
- "Chemical genetics of *Plasmodium falciparum*." *Nature* 465:311–315 (2010). DOI 10.1038/nature09099 · PMC2874979
- Lyu J et al. "Ultra-large library docking for discovering new chemotypes." *Nature* 566:224–229 (2019). DOI 10.1038/s41586-019-0917-9 · PMC6383769
- Sadybekov AA et al. "Synthon-based ligand discovery in virtual libraries of over 11 billion compounds." *Nature* 601:452–459 (2022). DOI 10.1038/s41586-021-04220-9 · PMC9763054
- "V-SYNTHES2 — the next generation tool for structure-based virtual screening of giga-scale chemical spaces." *npj Drug Discovery* (2026). DOI 10.1038/s44386-026-00053-6 · PMC13332051
- "Enabling Open Machine Learning of DNA-Encoded Library Selections…" *J Med Chem* (2025). DOI 10.1021/acs.jmedchem.5c01972 · PMC12557371
- Yan K et al. "Cell wall target fragment discovery using a low-cost, minimal fragment library." *FEBS Lett* (2026). DOI 10.1002/1873-3468.70281 · PMC13244422
- "Where and how to house big data on small fragments." *Nat Commun* 16 (2025). DOI 10.1038/s41467-025-59233-z · PMC12052810

**Computational cost**
- "Machine Learning Guided AQFEP…" *J Chem Theory Comput* (2024). DOI 10.1021/acs.jctc.4c00399 · PMC11360131
- Lambda GPU Cloud pricing, https://lambda.ai/service/gpu-cloud (retrieved 2026-09-11)
- RunPod pricing, https://www.runpod.io/pricing (retrieved 2026-09-11)
- mcule database page, https://mcule.com/database/ (retrieved 2026-09-11)

**AI drug discovery claims and independent commentary**
- Zhavoronkov A et al. *Nat Biotechnol* 37:1038–1040 (2019). DOI 10.1038/s41587-019-0224-x
- Walters WP, Murcko M. "Assessing the impact of generative AI on medicinal chemistry." *Nat Biotechnol* 38:143–145 (2020). DOI 10.1038/s41587-020-0418-2
- Reply to the above. *Nat Biotechnol* (2020). DOI 10.1038/s41587-020-0417-3
- Ren F et al. "A small-molecule TNIK inhibitor targets fibrosis…" *Nat Biotechnol* (2024). PMC11738990
- "A generative AI-discovered TNIK inhibitor for idiopathic pulmonary fibrosis: a randomized phase 2a trial." (2025). PMC12353801

**Materials**
- Szymanski NJ et al. "An autonomous laboratory for the accelerated synthesis of novel materials." *Nature* 624:86–91 (2023). DOI 10.1038/s41586-023-06734-w · PMC10700133
- *Nature* Author Correction, 19 Jan 2026. DOI 10.1038/s41586-025-09992-y
- Leeman J et al. *PRX Energy* 3:011002 (2024). DOI 10.1103/prxenergy.3.011002
- Merchant A et al. "Scaling deep learning for materials discovery." *Nature* 624:80–85 (2023). PMC10700131
- Matbench Discovery leaderboard, https://matbench-discovery.materialsproject.org/ (retrieved 2026-09-11)
- "Accelerated Emergence of Self-Driving Laboratories…" *ACS Cent Sci* (2026). DOI 10.1021/acscentsci.5c01624 · PMC13107214
- "Affordable Automated Modules for Lab-Scale High-Throughput Synthesis of Inorganic Materials." *Chem Eur J* (2025). DOI 10.1002/chem.202502072 · PMC12444737

**Facility rates and FX**
- ASU Eyring Materials Center rate schedule, https://cores.research.asu.edu/materials/rates (retrieved 2026-09-11)
- Frankfurter / ECB reference rates, https://api.frankfurter.dev/v1/latest (2026-09-11)
