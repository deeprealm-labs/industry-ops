# The Real Budget Envelope
### Money, compute and time for one incorporated, DPIIT-recognised, 1–3 person deep-tech company in India

**A DeepRealm Labs capability dossier — axis 4 of the scale.**
**Compiled 11 September 2026.** Every figure carries a source and date. Anything not verified against a primary source *in this session* is marked `[UNVERIFIED]`; my own estimates are marked **[DERIVED]** and show their arithmetic.
**FX:** ₹88 = US$1 (2025–26 range ₹86–90). 1 crore = 10 million = 100 lakh.
**Method:** the §1.1 figures come from `pdftotext` on the Union Budget 2026-27 *Notes on Demands for Grants*, Demands No. 89 (DST) and 90 (DBT), from indiabudget.gov.in. It is the load-bearing table here because it separates what was *announced* from what was *spent*.

---

## 0. Bottom line

Four numbers govern this company's envelope:

1. **NSM/PARAM charges MSME and startup users ₹0 for compute** (limited allocation, normal priority), ₹42/GPU-card-hour academic against ₹100 commercial. A Hot Aisle MI300X costs **$2.99/GPU-hour ≈ ₹263**. Indian public HPC is **2.6–6.3× cheaper than the cheapest commercial MI300X** and, at the startup tier, free. **Compute is not the binding constraint.**
2. **The ₹20,000 crore RDI scheme released ₹3,000 crore in RE 2025-26 — 15.0% of budget.** The Deep Tech Fund of Funds is a fund-of-funds line: it reaches startups as equity through AIFs, not as a grant. Not non-dilutive, not directly reachable.
3. **The largest non-dilutive cheque this company can realistically apply for is ₹50 lakh** (BIRAC BIG or PACE-CRS), on an 18–24 month clock, with a window that opens twice a year. Everything bigger is institution-routed and needs an academic PI.
4. **Full characterisation of one new compound at a public Indian central facility costs ₹17,452–₹29,087 incl. GST** [DERIVED, SAIF Panjab University 2026 rate card]. **₹10 lakh buys 34–57 characterised compounds**, and nothing else.

The company is compute-rich, characterisation-poor and people-poor. Draw the scale accordingly.

---

## 1. Non-dilutive money

### 1.1 What was actually allocated — primary, from the Union Budget

Union Budget 2026-27, *Notes on Demands for Grants*, Demand No. 89 (Department of Science & Technology) and No. 90 (Department of Biotechnology). All figures ₹ crore. Columns are the budget's own: Actual FY2024-25 | BE FY2025-26 | RE FY2025-26 | BE FY2026-27.

| Line | Actual 24-25 | BE 25-26 | **RE 25-26** | BE 26-27 | Read |
|---|---|---|---|---|---|
| **Research, Development & Innovation (RDI) scheme** (capital) | — | **20,000.00** | **3,000.00** | **20,000.00** | **15.0% of budget actually released.** Budget note: *"A corpus to facilitate setting up of a Deep-Tech Fund of Funds to provide long term financing to scale up research, development and innovation"* |
| **National Research Foundation (ANRF)** | — | 2,000.00 | **1,948.00** | 2,000.00 | 97.4% released. ANRF is real money that moves |
| **National Quantum Mission** | 62.36 | 600.00 | **755.15** | **900.00** | *Over*-spent its BE and grows again. The only line here trending up hard |
| **National Supercomputing Mission** | 221.00 | 265.00 | 530.00 | **0.01** | **Token allocation for FY2026-27.** NSM as a capital programme is finished; the installed base remains |
| NM-ICPS | 715.97 | 900.00 | 750.60 | 700.00 | Declining |
| Technology Development Board | 5.00 | 7.00 | 7.00 | 7.00 | Rounding error — do not plan around TDB |
| **Bio-RIDE** (DBT unified scheme; BIRAC sits inside) | 279.62 | 2,300.00 | **1,717.00** | 2,300.00 | 74.7% released |
| BIRAC own IEBR | 30.76 | 16.00 | 32.50 | 20.50 | BIRAC's internal resources are ~₹20–33 cr/yr — tiny |

**Three consequences:** (i) **Do not assume new NSM hardware** — ₹0.01 cr in BE 2026-27 is a token accounting line; the 22 installed PARAM systems (§2.1) are the whole estate. (ii) **NQM is the growing line**, and its *Quantum Materials & Devices* hub and stated benefit *"drug design"* map onto Kanad; ₹900 cr BE against ₹62 cr actual two years earlier is a programme hunting for spendable proposals. (iii) **RDI's 15% release rate is the corrective to the "₹1 lakh crore corpus" narrative** — the Budget 2025-26 speech (paras 79–80) allocated ₹20,000 cr and said a Deep Tech Fund of Funds "will also be explored"; "explored" and a 15% release rate are the same fact seen twice.

### 1.2 Scheme-by-scheme: amount, dilution, time-to-money, realistic odds

| Scheme | Ticket | Instrument / dilution | Call cadence (verified) | Time application→money | P(success) for *this* company |
|---|---|---|---|---|---|
| **BIRAC BIG** | **₹50 lakh** | Grant-in-aid, **0% equity** | Opens **1 Jan / 1 Jul**, ~**45 days** open (25th call: 1–30 Nov 2025) | 6–9 months `[UNVERIFIED]` | Low–moderate. BIG is **biotech-scoped**; a pure quantum-chemistry engine must be framed as a drug-design or bio-process tool |
| **BIRAC PACE — Contract Research Scheme (CRS)** | **Total project cost ≤ ₹50 lakh**, non-recurring ≤10% of total | Grant to *both* academic and industry partner | Rolling / periodic | 6–12 months `[UNVERIFIED]` | **Best structural fit.** Needs an academic PI with ≥1 completed 3-year extramural project and a first-author Scopus paper in-area — **Sirohiwal qualifies; DeepRealm is the validating industrial partner** |
| **BIRAC BIPP** | ₹523.79 cr over 214 projects = **₹2.45 cr mean** (to 31 Mar 2020) | Cost-shared grant, **IP stays with Indian industry** | **3 calls/yr: 15 Feb–31 Mar, 15 Jun–31 Jul, 15 Oct–30 Nov** | 9–15 months `[UNVERIFIED]` | Low — BIPP wants cost-share capacity and a validated platform |
| **BIRAC SEED Fund** | **Up to ₹30 lakh** | **Equity**, via a BioNEST incubator (which gets ₹200 lakh/cycle to deploy; LEAP partners get ₹500 lakh/cycle) | Via incubator | 4–8 months `[UNVERIFIED]` | Moderate *if* incubated. Dilutive |
| **ANRF** (AI for Science & Engineering; Critical Raw Materials; Catalytic Partnership; Leapfrog Demonstrators; ATRI) | Not published per-programme | Grant, institution-routed | EPPMS, anrfonline.in | 9–18 months `[UNVERIFIED]` | **Catalytic Partnership is explicitly industry-matched** — the one ANRF door a company can lean on. The rest need the institute as grantee |
| **NQM** | Outlay **₹6,003.65 cr, FY2023-24→FY2030-31** (Cabinet, 19 Apr 2023) | Grant via the four Thematic Hubs | Hub calls | 9–18 months `[UNVERIFIED]` | **Highest-leverage target.** Hubs: Quantum Computing, Communication, Sensing & Metrology, **Materials & Devices**. Host institutions `[UNVERIFIED]` |
| **RDI scheme / Deep Tech FoF** | ₹20,000 cr BE; **₹3,000 cr RE** | **Fund-of-funds → AIF → equity** | n/a | n/a | **Not directly reachable** — it buys LP positions in VC funds; you meet it as an investor, not a grantee |
| **SIDBI Fund of Funds** | — | SIDBI → AIF → equity | n/a | n/a | Not directly reachable `[UNVERIFIED — sidbivcf.in 404]` |
| MeitY TIDE 2.0 / SAMRIDH; Startup India Seed Fund | `[UNVERIFIED — meity.gov.in 403/404, seedfund portal returned no figures]` | Grant / convertible debenture, via incubator | — | — | Venture Center Pune runs a **MeitY SAMRIDH** programme — the door is the incubator, not the ministry |
| State schemes (Karnataka ELEVATE, Telangana, Gujarat) | `[UNVERIFIED — state portals did not resolve]` | Grant, ₹25–50 lakh band `[UNVERIFIED]` | — | — | Low effort, low certainty; domicile required |
| CSIR / DRDO / ISRO contract research | Negotiated | **Revenue, not funding** | Rolling | 3–6 months to a PO `[UNVERIFIED]` | The cleanest non-dilutive rupee: it is a sale, and it prices the capability |

### 1.3 The expected-value calculation

Write the non-dilutive stack as

```
E[N]  =  Σ_i  p_i · A_i                               (expected rupees)
T_cash = max_i ( t_call,i + t_review,i + t_sanction,i )   (elapsed months to first rupee)
```

With the tickets above and honest probabilities for a one-person company with no wet lab and no biotech track record:

| Application | A_i (₹) | p_i (estimate) | p_i·A_i |
|---|---|---|---|
| BIRAC PACE-CRS with IISc as academic partner | 50,00,000 | 0.30 | 15,00,000 |
| BIRAC BIG (biotech-framed) | 50,00,000 | 0.10 | 5,00,000 |
| NQM hub call (quantum materials / quantum chemistry) | 50,00,000 `[UNVERIFIED ticket]` | 0.15 | 7,50,000 |
| ANRF Catalytic Partnership (via IISc) | 1,00,00,000 `[UNVERIFIED ticket]` | 0.10 | 10,00,000 |
| State scheme | 25,00,000 `[UNVERIFIED]` | 0.20 | 5,00,000 |
| **Total** | | | **≈ ₹42.5 lakh** |

**[DERIVED]** Expected non-dilutive yield ≈ **₹42.5 lakh** for **5 applications × 3–6 weeks each ≈ 4–6 founder-months**, first cash **9–15 months** out. The probabilities are my estimates and are the weakest numbers in this document.

**Structural finding: every ticket above ₹50 lakh in India runs through an academic institution.** The named collaboration with Prof. Sirohiwal at IISc is therefore **the access key to the entire upper half of the funding table** — worth more than any single grant in it.

---

## 2. Compute access

### 2.1 NSM / PARAM — the decisive numbers

**Charging policy (nsmindia.in, retrieved 11 Sep 2026):**

| User class | CPU, ₹/core-hour | GPU, ₹/card-hour | Storage | Priority |
|---|---|---|---|---|
| Academic and R&D institutions | **0.96** | **42** | 100 GB free/account, then ₹1/GB/month | High |
| **MSME / startups** | **Free (limited allocation)** | **Free (limited allocation)** | 100 GB free | Normal |
| Commercial | **1.50** | **100** | ₹1.50/GB/month | High |

Billing is monthly, quarterly or annual. Account creation is through the User Creation Portal (services.nsmindia.in/userportal/account) with institutional email, ID proof, and endorsement by a Head of Department / PI; **allocation is decided by C-DAC and the host institute**. Support: nsmsupport@cdac.in.

**The installed estate (nsmindia.in/infrastructure/nsm-systems/, retrieved 11 Sep 2026):**

| System | Host | Peak |
|---|---|---|
| PARAM Siddhi-AI | C-DAC Pune | **5.27 PF** |
| **PARAM Pravega** | **IISc Bangalore** | **3.3 PF** |
| PARAM Rudra | IIT Bombay / IIT Madras / IUAC Delhi | 3 PF each |
| PARAM Brahma | IISER Pune | 1.75 PF |
| PARAM Yukti | JNCASR Bangalore | 1.8 PF |
| Sanganak / Ganga / Shakti | IIT Kanpur / Roorkee / Kharagpur | 1.67, 1.67, 1.66 PF |
| Rudra (GMRT Narayangaon) | GMRT | 1.3 PF |
| Ten further systems at 838 TF each | IIT BHU, IIT Hyderabad, NABI Mohali, C-DAC Bangalore, IIT Gandhinagar, NIT Trichy, IIT Mandi, IIT Guwahati, SN Bose, IIT Patna | 838 TF |
| Rudra (C-DAC Delhi) | C-DAC | 200 TF |

**22 systems, ~34 PF aggregate.** Commissioning dates are not published on that page `[UNVERIFIED]`.

### 2.2 The compute-cost formula, and what it buys

```
C_compute(₹) = N_gpu · t_h · r_gpu   +   N_core · t_h · r_cpu
r_gpu ∈ {0 (MSME tier), 42 (academic), 100 (commercial), 263 (Hot Aisle MI300X), 254 (RunPod H100 PCIe), 140 (RunPod A100 PCIe)}
r_cpu ∈ {0, 0.96, 1.50}       ₹ per card-hour / core-hour, ₹88 = $1
```

Commercial GPU reference prices, retrieved 11 Sep 2026:

| Offer | $/GPU-h | ₹/GPU-h | Note |
|---|---|---|---|
| Hot Aisle **MI300X** VM (1×/2×/4×) | **2.99** | 263 | 192 GB HBM3/GPU, per-minute billing, no commitment |
| Hot Aisle **8×MI300X bare metal** | **3.39** | 298 | 1.5 TB HBM3, 8×400G RoCEv2, 1-month minimum (grandfathered customers 1.99) |
| RunPod H100 SXM / PCIe (secure) | 3.49 / 2.89 | 307 / 254 | community tier 2.69 / 1.99 |
| RunPod A100 PCIe / SXM | 1.59 | 140 | |
| **NSM academic** | **0.48** | **42** | |
| **NSM MSME/startup** | **0** | **0** | Limited allocation, normal priority |

**[DERIVED] A 1,000-molecule screen at 0.5 GPU-hour each (500 GPU-hours) costs: ₹0** on the NSM MSME/startup tier · **₹21,000 ($239)** at NSM academic · ₹50,000 ($568) at NSM commercial · **₹1,31,500 ($1,495)** on Hot Aisle MI300X · ₹1,53,500 ($1,745) on RunPod H100 SXM secure.

**This is the best arbitrage available to the company, and it is native to its stated edge.** rocm-planck (3,647 LOC, 75 tests, validated on real MI300X) is what makes AMD-class hardware usable; MI300X rental is the most expensive line in the table and NSM is the escape. The move is not to rent MI300X — it is to win an NSM allocation and keep the ROCm code as the portability moat.

### 2.3 What the IISc collaboration realistically gives

Prof. Sirohiwal is at IISc, which hosts **PARAM Pravega (3.3 PF)**. Realistically it gives: (1) **academic-rate compute (₹0.96/core-hr, ₹42/card-hr) instead of commercial (₹1.50, ₹100)** — a 1.6–2.4× cut — *plus* high priority rather than normal, which matters more than price on long jobs; (2) **eligibility for the institution-routed half of the funding table** (ANRF, NQM hubs, PACE-CRS academic arm), worth more than the compute; (3) **co-authorship and a citable affiliation**, which is how the adjudication play gets refereed into existence. It does **not** give unlimited compute, an institutional software licence, or wet-lab access; IISc allocations follow the host institute's own policy.

Costed: an advisor engages either as unpaid co-PI on a grant (₹0 cash, IP negotiated) or as a paid consultant routed through the institute with an overhead share `[UNVERIFIED — no published rate card found]`. Budget **₹3–8 lakh/year** for a formal part-time arrangement **[estimate]**.

### 2.4 Quantum hardware

**IBM Quantum pricing (ibm.com/quantum/pricing, retrieved 11 Sep 2026):**

| Plan | Rate | Commitment |
|---|---|---|
| **Open** | **Free — up to 10 minutes of QPU runtime per 28-day rolling window** | None |
| Pay-As-You-Go | **from $96/minute**, billed per second, 1-second minimum | None |
| Flex | from $72/minute | ≥400 minutes/year pre-purchase |
| Premium | from $48/minute | ≥5,200 minutes/year pre-purchase |
| On-Prem | Quote | Dedicated system |

**[DERIVED] The Open Plan's imputed value is 10 min × $96/min = $960 per 28-day window ≈ $12,514/year ≈ ₹11.0 lakh/year.** That is the largest single free resource this company holds, and it is exactly what produced the three citable ibm_marrakesh results. At $96/min = **$1.60 per QPU-second**, a job consuming 60 s of QPU time costs **$96 (₹8,448)**; the 10-minute window is therefore roughly **6–10 substantial jobs per month** before any cash leaves.

**Consequence:** quantum access is *free at the volume DeepRealm currently uses* and prohibitive the moment it scales — the Flex floor is **$28,800/yr (₹25.3 lakh)**, more than the entire plausible annual budget in scenarios A and B. **Design every workflow to fit inside 10 minutes per 28 days, or to need no QPU at all.**

### 2.5 Vendor and cloud credit programmes

| Programme | What it gives (all retrieved 11 Sep 2026) |
|---|---|
| **AWS Activate Founders** | $1,000 start, **up to $5,000** in credits; pre-Series B, founded <10 yrs, paid-tier AWS account; reply in 5–10 business days |
| **AWS Activate Portfolio** | **up to $200,000** — requires an Organization ID from an accelerator/VC/angel **Activate Provider** |
| **Microsoft for Startups Founders Hub** | **up to $150,000** in Azure credits |
| **NVIDIA Inception** | **Free to join**, no fees/deadlines/cohorts. Preferred GPU/software pricing, free cloud credits from NVIDIA and partners (**amounts unpublished**), free DLI courses. Needs ≥1 employed developer, incorporation, live website, <10 years old |
| Google for Startups Cloud; Oracle for Startups | `[UNVERIFIED — truncated / 403 on fetch]` |

**The Portfolio tier is the one that matters ($200k ≈ ₹1.76 crore), and it is gated on having an accelerator or VC behind you** — which converts "join an incubator" from a soft benefit into a **₹1.76 crore compute line item**, and is the strongest argument for an incubator relationship even at some equity cost.

---

## 3. People cost

### 3.1 The fully-loaded formula for India

Indian CTC already includes employer PF and gratuity, so the US-style 1.3–1.4× loading does not apply:

```
FLC = CTC × 1.12  +  S_seat  +  H/3
  1.12  ≈ recruitment amortisation, insurance top-up, laptop/software licences beyond CTC
  S_seat ≈ ₹96,000–1,80,000/yr (incubator desk at ₹8,000–15,000/month) [UNVERIFIED rate]
  H     ≈ ₹1.5–2.5 lakh workstation, amortised over 3 years
```

### 3.2 What people actually cost, Bangalore / Hyderabad / Pune, 2026

The only hard salary data verifiable in session is levels.fyi (retrieved 11 Sep 2026, page updated 9 Sep 2026), **biased upward** — it samples self-reporting engineers at large well-paying employers. Software Engineer, India: **median ₹29,86,956**; p25 ₹16,73,229; p75 ₹48,79,092; p90 ₹70,00,000. By city: **Bengaluru ₹39,08,410**, **Hyderabad ₹32,58,463**, Gurgaon ₹27,87,673. Sample sizes not published `[UNVERIFIED]`. Against that anchor, adjusted for a seed-stage startup that cannot pay Broadcom's ₹1.39 crore:

| Role | Realistic CTC band (₹/yr) | FLC (₹/yr) **[DERIVED]** | Source/confidence |
|---|---|---|---|
| **Computational chemistry PhD** (3–6 yr post-PhD, DFT/CASSCF fluent) | 14–24 lakh | 17–29 lakh | **[estimate]** — no public Indian rate card found; anchored below the levels.fyi 25th pct because academic-track chemists price below SWEs |
| **MSc chemist** (bench/data, 0–3 yr) | 4.5–8 lakh | 6–10 lakh | **[estimate]** |
| **Strong ML engineer** (GNN/MLIP, 3–6 yr) | 25–45 lakh | 29–52 lakh | Anchored on levels.fyi Bengaluru median ₹39.1 lakh; a startup pays the low end plus equity |
| **Process chemist** (route scouting, scale-up literate) | 12–22 lakh | 15–26 lakh | **[estimate]** |
| **Part-time academic advisor** (named professor, IISc/IIT) | 3–8 lakh | 3–8 lakh | **[estimate]** — institute consultancy rules apply, overhead share unverified |

**[DERIVED] The ratio that decides strategy: one strong ML engineer (₹29–52 lakh FLC) costs 1.7–3.0× a computational chemistry PhD (₹17–29 lakh) and 3.6–6.5× an MSc chemist (₹6–10 lakh).** For a team whose scarce asset is *chemistry judgement* rather than model-fitting labour, the first hire is the chemistry PhD; the second is an MSc chemist to run the characterisation queue — the cheapest FTE on the board, attached to the only step the company cannot buy.

**A ₹50 lakh BIG grant buys, over 18 months: 1 comp-chem PhD (₹25.5 lakh) + 1 MSc chemist (₹12 lakh) + ₹12.5 lakh of everything else.** That is the entire arithmetic of a grant-funded team.

---

## 4. Wet-lab access without owning one

### 4.1 Verified public rate card — SAIF, Panjab University Chandigarh, 2026

`saif.puchd.ac.in/saif-charges-2026.pdf`, retrieved 11 Sep 2026. Four price columns: PU campus | other educational institutions | **R&D labs** | **industry**. All except column 1 add 18% GST. Rates per sample unless noted.

| Technique | PU | Educational | **R&D lab** | **Industry** |
|---|---|---|---|---|
| **NMR 500 MHz, 1D (¹H/¹³C/DEPT), CDCl₃** | 320 | 400 | **1,200** | **2,000** |
| **NMR 2D (COSY/NOESY/HSQC/HMBC/TOCSY), CDCl₃** | 640 | 800 | **2,400** | **4,000** |
| **XRD** | 320 | 400 | **1,200** | **2,000** |
| **LC-MS** | 840 | 1,050 | **3,150** | **5,250** |
| **HRMS** | 840 | 1,050 | 3,150 | 5,250 |
| **DSC, RT–650 °C** | 630 | 840 | **2,520** | **4,200** |
| **TGA/DSC, RT–750 °C** | 1,260 | 1,680 | 5,040 | **8,400** |
| **FESEM** | 1,010 | 1,260 | 3,780 | 6,300 |
| **XPS** | 1,050 | 1,400 | 4,200 | **7,000** |
| **Raman (regular)** | 540 | 600 | 1,800 | **3,000** |
| **AFM non-contact / contact** | 1,440 / 2,160 | 1,600 / 2,400 | 4,800 / 7,200 | 8,000 / 12,000 |
| **BET** / **ICP-MS (first 5 elements)** / **DLS** | 950 / 600 / 190 | 1,260 / 1,200 / 270 | 3,780 / 3,600 / 790 | 6,300 / 6,000 / 1,320 |

Operational terms: **payment strictly in advance by NEFT/IMPS** (no DD or money order), samples posted with the UTR reference, **"Interpretation of spectra is NOT undertaken"**, radioactive/unstable/explosive compounds refused, and acknowledgement of the facility mandatory to keep the educational discount.

### 4.2 [DERIVED] Cost of characterising one new compound

```
C_char = 1.18 × Σ_i r_i
```

A minimum defensible package for a new small molecule — ¹H+¹³C 1D NMR (1,200 / 2,000), one 2D set (2,400 / 4,000), HRMS (3,150 / 5,250), PXRD (1,200 / 2,000), TGA/DSC to 750 °C (5,040 / 8,400), Raman (1,800 / 3,000), quoting R&D-lab / industry columns:

| | R&D-lab | Industry |
|---|---|---|
| Subtotal | 14,790 | 24,650 |
| **+18% GST** | **₹17,452 ($198)** | **₹29,087 ($330)** |

**Throughput formula:** `N_compounds = B_char / C_char`.

| Characterisation budget | At R&D rate | At industry rate |
|---|---|---|
| ₹5 lakh | 28 compounds | 17 |
| **₹10 lakh** | **57** | **34** |
| ₹25 lakh | 143 | 86 |
| ₹1 crore | 573 | 344 |

**This number sets the width of the whole exploration funnel.** A campaign nominating 10,000 candidates and a ₹10 lakh characterisation budget are incompatible by ~200×. The scale must therefore price *selection* — nominating the right 34 — as the product, which is the adjudication thesis the prior synthesis reached by another route.

### 4.3 Incubators, bench space and CSIR labs

| Facility | What exists (verified) | Rate |
|---|---|---|
| **Venture Center, NCL Innovation Park, Pune** | 750+ science startups since Dec 2006; analytical services (mass spec, thermal, mechanical, flow cytometry/confocal, particle size, SEC-MALS), Medtech cleanroom, Protoshop, Center for Biopharma Analysis, BIRAC BioNEST, **MeitY SAMRIDH**, NIDHI-CoE; service pages carry "Terms and Pricing" + forms | **Not published** — frontdesk@venturecenter.co.in |
| **IKP Knowledge Park, Genome Valley, Hyderabad** | **20,000 sq ft modular wet-lab** (DST-backed since 2006; 13 current, 135 innovators to date); **A-LABS, NABL-accredited**, est. 2012 with BIRAC/DBT support; 200-acre park | **Not published** — LSI@ikpknowledgepark.com |
| **C-CAMP, Bangalore** | Platforms + incubation on the NCBS/inStem BLiSC campus | Not published `[403]` |
| **CSIR-IICT Hyderabad** | Divisions incl. Analytical & Structural Chemistry, Organic Synthesis & Process Chemistry; pilot plants; contract research via the **BDRM** cell | Negotiated — no rate card |
| **CSIR-NCL Pune** | C1 chemistry, catalysis, polymers; NCL Innovations licensing | Negotiated |

**Practical read:** no Indian incubator or CSIR lab publishes a rate card, so every wet-lab number must come from a written quote — itself a 2–4 week action. **Treat the SAIF public-university card as the floor and CSIR/incubator pricing as 1.5–3× it** `[UNVERIFIED multiplier — no quotes obtained]`.

### 4.4 Custom synthesis

Verified anchors only. **Enamine REAL:** synthesis in **3–4 weeks**, **>80% delivered on time**; flat-rate pricing but the base figure is quote-gated `[UNVERIFIED]` (enamine.net, 11 Sep 2026). **Indian/general custom synthesis** (prior reagent dossier): quote-only, **6–16 weeks**. Indian institutional rate contracts (NIPER Raebareli RC price list 2023-24, prior dossier) show Merck discounting more than Sigma and Indian domestic brands least — yet a Loba equivalent is still commonly **5–20× cheaper** than the Sigma SKU.

**Consequence:** the emitted recipe must resolve to Indian-landable SKUs, or the 6–16 week custom-synthesis clock dominates every loop the company can run.

---

## 5. Time

| Event | Elapsed | Confidence |
|---|---|---|
| BIRAC BIG call window | **1 Jan / 1 Jul**, ~**45 days** open | **Verified** |
| BIPP call windows | **15 Feb–31 Mar, 15 Jun–31 Jul, 15 Oct–30 Nov** | **Verified** |
| Grant application → first tranche | **6–15 months** | `[UNVERIFIED]` estimate |
| Project duration: PACE-CRS **≤24 months** (extendable at TEC discretion); BIG **18 months** | | **Verified** |
| Custom synthesis, Enamine REAL | **3–4 weeks**, >80% on time | **Verified** |
| Custom synthesis, Indian CRO, novel compound | **6–16 weeks** | Prior dossier |
| Characterisation turnaround, public central facility | **1–4 weeks** after payment clears | `[UNVERIFIED]` estimate; payment-in-advance verified |
| Written quote from an Indian incubator / CSIR lab | **2–4 weeks** | `[UNVERIFIED]` estimate |
| NSM account → credentials | Registration → HoD/PI endorsement → host approval | `[UNVERIFIED]` |
| Indian patent: filing → publication | **18 months** from priority (statutory) | Statutory, not re-verified in session |
| Indian patent: RFE deadline | **31 months** from priority | `[UNVERIFIED]` — Patents Rules as amended 2024; the ipindia fee page is JS-rendered and did not yield the First Schedule |
| Indian patent fees, startup/small entity | `[UNVERIFIED]` | |
| Paper: submission → publication | **6–14 months** for a chemistry journal | `[UNVERIFIED]` — nature.com and pubs.acs.org both refused fetch |

**The controlling clock:** one closed *simulate → nominate → synthesise → characterise → compare* loop is **6–16 weeks synthesis + 1–4 weeks characterisation + 2–4 weeks quoting = 9–24 weeks** — at best **5.8 loops/year**, at worst **2.2**. That number, not GPU-hours, is the company's real cycle time.

---

## 6. Three budget scenarios

### A. Bootstrap — ₹0 external

Compute **₹0** (NSM MSME/startup free tier + NVIDIA Inception + AWS Activate Founders **$1,000–5,000 = ₹0.9–4.4 lakh**). Quantum **₹0** (IBM Open Plan, 10 QPU-min/28 days — imputed **₹11.0 lakh/yr**). People ₹0 (founder unpaid). Characterisation ₹1.5 lakh = **5–8 compounds/yr** at R&D rate. Compliance and filings ₹1.5–3 lakh/yr. **Total burn ₹3–4.5 lakh/yr (₹25–37k/month)**; runway indefinite if founder living costs sit outside this line.

**Produces:** papers, benchmarks, reproducible artifacts, 1–2 real IBM Heron results a month, **≤8 physically validated compounds/year**. No closed discovery loop at useful width. Its job is to manufacture the credibility that unlocks scenario B.

### B. Grant-funded — ₹50 lakh to ₹1 crore over 18 months

Assume BIG **or** PACE-CRS lands (₹50 lakh), plus one state/incubator instrument (₹25 lakh), 18-month clock.

| Line | 18-month cost | Detail |
|---|---|---|
| Comp-chem PhD, 1 FTE | ₹25.5 lakh | ₹17 lakh FLC/yr |
| MSc chemist, 1 FTE | ₹12 lakh | ₹8 lakh FLC/yr |
| Compute | ₹1.5 lakh | NSM academic via IISc = **3,571 GPU-card-hours** at ₹42 |
| Quantum | ₹0 | IBM Open Plan only; Flex (**$28,800/yr**) is out of reach |
| Characterisation | **₹12 lakh** | **68 compounds** at R&D rate, **41** at industry |
| Custom synthesis, outsourced | ₹15 lakh | ~20–40 novel compounds `[UNVERIFIED unit price]` |
| IP (2 provisionals + 1 PCT) | ₹5 lakh `[UNVERIFIED]` | |
| Incubator seat + admin (10%) | ₹4 lakh | Unlocks AWS Activate **Portfolio** — to **$200,000 (₹1.76 cr)** |
| **Total** | **₹75 lakh** | |

**Produces:** **2–4 complete simulate→synthesise→characterise loops**, 40–68 characterised compounds, 2 patents, 2–3 papers, and the first retrospective blind benchmark against a customer's own answers. The minimum configuration in which the central claim can be *tested* rather than argued.

### C. Seed-funded — ₹5–8 crore over 24–30 months

| Line | 24-month cost | Detail |
|---|---|---|
| People: 2 comp-chem PhD, 1 ML engineer, 1 MSc chemist, 1 process chemist, founder | **₹2.6–3.6 cr** | FLC bands of §3.2 at their low end |
| Compute: NSM commercial + burst rental | ₹30–50 lakh | ₹30 lakh = **30,000 GPU-card-hours** at NSM commercial, but only **11,400 h** on Hot Aisle MI300X |
| Quantum: IBM **Flex** (400 min/yr @ $72/min) | ₹50.7 lakh | $57,600 over 2 yr — only if a QPU result is load-bearing for a customer |
| Characterisation | **₹60 lakh** | **344 compounds** at R&D rate |
| CRO synthesis programme | ₹80 lakh–1.2 crore | |
| Wet-lab bench at IKP/Venture Center | ₹20–40 lakh `[UNVERIFIED]` | Modular wet lab + shared analytical |
| IP portfolio | ₹25 lakh `[UNVERIFIED]` | |
| G&A, audit, insurance, travel | ₹40 lakh | |
| **Total** | **₹5.6–7.4 crore** | |

**Produces:** **8–12 closed loops**, 300+ characterised compounds, a defensible adjudication dataset, and enough transaction history to price the service. Even at ₹8 crore the company **cannot afford IBM Premium ($48/min × 5,200 min = $249,600/yr = ₹2.2 crore)** — the quantum ceiling binds before the money does.

---

## 7. What this axis makes impossible, and at what threshold

1. **No GMP, no scale-up, no animal work at any budget here.** A limited-contact biocompatibility panel alone is $40k–120k, a permanent-implant panel $150k–500k (prior regulatory dossier). Threshold >₹10 crore.
2. **No campaign wider than ~344 physically validated compounds at ₹8 crore, or ~57 at ₹10 lakh.** Threshold: `N_validated ≤ B_char / ₹17,452`.
3. **No sustained QPU workload.** Past 10 QPU-min/28 days the cost jumps ₹0 → ₹25.3 lakh/yr (Flex floor) with nothing in between.
4. **No non-dilutive path above ~₹1.5 crore over three years**, and no direct access to RDI/Deep Tech FoF — an equity fund-of-funds that released 15.0% of its FY2025-26 budget.
5. **No institution-routed grant without an academic PI.** The IISc collaboration is binary: with it the upper half of §1.2 is reachable; without it the ceiling is ₹50 lakh.
6. **No plan assuming new Indian public supercomputing capacity** — NSM BE 2026-27 is ₹0.01 crore.
7. **No loop faster than ~9 weeks** — at most 5.8 design-make-test cycles a year regardless of compute.

---

## 8. Open questions worth one more session each

1. Whether DPIIT recognition alone qualifies DeepRealm for the **NSM MSME/startup free tier**, and what "limited allocation" means in core-hours and card-hours. **The single highest-value unknown here.**
2. Ticket sizes and eligibility for ANRF **Catalytic Partnership** and **AI for Science & Engineering** — the EPPMS portal is JS-rendered and exposed no programme detail pages.
3. **NQM Thematic Hub host institutions**, and whether any hub has issued a call a company can bid into.
4. Written quotes from **Venture Center Pune**, **IKP Hyderabad**, **CSIR-IICT BDRM** — the only way to replace the 1.5–3× multiplier in §4.3 with a number.
5. **DST/ANRF fellowship rates (JRF/SRF/RA)** — the cheapest legal way to put a chemistry PhD on a funded project.
6. **IPO First Schedule fees**; MeitY **TIDE 2.0**/**SAMRIDH** and Karnataka **ELEVATE**/Idea2PoC amounts — all sites 403'd or failed to resolve.

---

## 9. Sources

**Government budget and schemes**
- Union Budget 2026-27, Notes on Demands for Grants, Demand No. 89 (DST) — https://www.indiabudget.gov.in/doc/eb/sbe89.pdf
- Union Budget 2026-27, Notes on Demands for Grants, Demand No. 90 (DBT) — https://www.indiabudget.gov.in/doc/eb/sbe90.pdf
- Union Budget 2025-26 Speech (paras 79–80: RDI ₹20,000 cr; Deep Tech Fund of Funds) — https://www.indiabudget.gov.in/budget2025-26/doc/budget_speech.pdf
- Union Budget 2026-27 Speech — https://www.indiabudget.gov.in/doc/budget_speech.pdf
- PIB, "Cabinet approves National Quantum Mission", Release ID 1917888, 19 Apr 2023 — https://pib.gov.in/PressReleaseIframePage.aspx?PRID=1917888
- ANRF / EPPMS — https://anrfonline.in/ANRF/HomePage · https://anrfonline.in/ANRF/rdi_scheme
- BIRAC — big.php · bipp.php · seedFundNew.php · leapFundNew.php · pace.php · cfp.php (all at https://birac.nic.in/)
- Startup India schemes index — https://www.startupindia.gov.in/content/sih/en/government-schemes.html

**Compute**
- NSM HPC Usage Charging Policy — https://nsmindia.in/hpc-usage-charging-policy/
- NSM systems inventory — https://nsmindia.in/infrastructure/nsm-systems/
- NSM access — https://nsmindia.in/access-to-param-systems/ · https://services.nsmindia.in/userportal/account · nsmsupport@cdac.in
- IBM Quantum pricing — https://www.ibm.com/quantum/pricing · plans https://quantum.cloud.ibm.com/docs/en/guides/instances
- Hot Aisle MI300X — https://hotaisle.xyz/pricing/ · RunPod — https://www.runpod.io/pricing
- AWS Activate — https://aws.amazon.com/startups/credits · Microsoft for Startups — https://www.microsoft.com/en-us/startups · NVIDIA Inception — https://www.nvidia.com/en-us/startups/

**People**
- levels.fyi, Software Engineer compensation in India (page last updated 9 Sep 2026) — https://www.levels.fyi/t/software-engineer/locations/india

**Wet lab and characterisation**
- SAIF Panjab University, Service Charges 2026 (PDF) — https://saif.puchd.ac.in/saif-charges-2026.pdf · index https://saif.puchd.ac.in/service-charges.php · CIL 2025 https://saif.puchd.ac.in/cil-charges-2025.pdf
- Venture Center Pune — /services/analytical-measurements-and-certifications · /services/scientific-services-and-facilities (https://www.venturecenter.co.in)
- IKP Knowledge Park — /life-sciences-incubator/ · /a-labs/ (https://ikpknowledgepark.com)
- CSIR-IICT Hyderabad — https://www.iict.res.in/
- Enamine REAL (3–4 week synthesis, >80% on time) — https://enamine.net/compound-collections/real-compounds

**Prior DeepRealm dossiers extended here** — `research/industry/india-sector.md`, `reagent-catalog.md`, `rnd-economics.md`, `research/synthesis/03-strategic-position.md` (all under `/home/mk/deeprealm/industry-ops/`).
