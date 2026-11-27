# The Money and the Buyer: How Industrial R&D Is Funded and Who Signs the Cheque

**Dossier for DeepRealm Labs — prepared 2026-09-10**
Scope: R&D intensity by sector, decomposition of an R&D budget, the buyer map inside chemical
and pharma companies, procurement mechanics, open-innovation channels, and what has actually
been paid for AI/computational discovery. All figures carry an as-of date. Numbers I could not
verify against a primary source are marked **[UNVERIFIED]**.

**Method note.** Nearly every ratio in Section 1 was computed by me directly from the SEC's XBRL
`companyfacts` API (`data.sec.gov`), reading the `ResearchAndDevelopmentExpense` and revenue tags
out of each company's own 10-K / 20-F for fiscal years ending 2022–2025 (FY2025 10-Ks were filed
Feb 2026 and are in the data). The R&D-cost decomposition in Section 3 comes from Eurostat's
`rd_e_berdcostr2` dataset via the open dissemination API. Software price points in Section 4 come
from Schrödinger's and Certara's 10-Ks plus actual awarded US federal contracts pulled from the
USAspending API. Deal terms in Section 7 are quoted from the 10-K text itself, not from press
coverage. This is deliberate: it means every number here is re-derivable by a pipeline.

---

## 0. Bottom line

The R&D money is overwhelmingly **people and consumables, not software**. Software is a rounding
error inside an R&D budget — roughly 0.03% of Eli Lilly's R&D goes to the single largest
computational-chemistry vendor on earth. The entire global market for molecular-design software,
measured by its leader's annual contract value, is about **$200M/year**, and that leader loses
$167M/year at the operating line. Meanwhile the *outcome* market — a molecule that works — pays
**$100–150M upfront and $400M–$2.3B in milestones** per programme family. The gap between those
two numbers is the whole strategy question for DeepRealm, and the answer the market has already
given is unambiguous: **do not sell the tool; sell, co-own or own the candidate.**

---

## 1. R&D intensity by sector — the actual numbers

### 1.1 Company-level, computed from SEC filings

All figures below are **FY2025** unless noted, computed as (R&D expense ÷ revenue) from each
company's own XBRL facts. Fiscal years ending in June/July/October are labelled by their fiscal
year end.

| Company | Sector | FY2025 R&D | FY2025 Revenue | R&D % of revenue |
|---|---|---|---|---|
| LyondellBasell | Commodity petrochemicals | $0.136B | $30.15B | **0.45%** |
| Linde plc | Industrial gases | $0.147B | $33.99B | **0.43%** |
| Air Products | Industrial gases | $0.096B | $12.04B | **0.80%** |
| Albemarle | Lithium / specialty | $0.051B | $5.14B | **1.00%** |
| Ecolab | Specialty / services | $0.202B | $16.08B | **1.26%** |
| Celanese | Acetyls / engineered materials | $0.125B | $9.54B | **1.31%** |
| Dow Inc. | Commodity + performance | $0.752B | $39.97B | **1.88%** |
| Huntsman | Polyurethanes / performance | $0.120B | $5.68B | **2.11%** |
| PPG Industries | Coatings | $0.423B | $15.88B | **2.66%** |
| DuPont de Nemours | Specialty / electronics | $0.193B | $6.85B | **2.82%** |
| Eastman Chemical | Specialty | $0.255B | $8.75B | **2.91%** |
| BASF SE (FY2024) | Diversified chemicals | €2.061B | ~€65bn **[UNVERIFIED sales]** | **~3.2%** |
| Thermo Fisher Scientific | Life-science tools | $1.397B | $44.56B | **3.14%** |
| Mettler-Toledo | Lab instruments | $0.200B | $4.03B | **5.0%** |
| Waters Corp | Analytical instruments | $0.196B | $3.17B | **6.2%** |
| Danaher | Life science / diagnostics | $1.60B | $24.57B | **6.5%** |
| Agilent Technologies | Analytical instruments | $0.455B | $6.95B | **6.5%** |
| Corteva | Seeds / crop protection | $1.474B | $17.40B | **8.47%** |
| Dr. Reddy's (FY Mar-2025) | Indian generics | ₹2,738 cr ($320M) | ₹31,632 cr ($3,811M) | **8.66%** |
| Certara | Biosimulation software+services | $0.041B | $0.419B | **9.8%** |
| Lam Research (FY Jun-2026) | Semicap equipment | $2.376B | $23.23B | **10.2%** |
| Entegris | Semiconductor materials | $0.329B | $3.20B | **10.3%** |
| Bruker | Scientific instruments | $0.396B | $3.44B | **11.5%** |
| Applied Materials (FY Oct-2025) | Semicap equipment | $3.570B | $28.37B | **12.6%** |
| AbbVie | Pharma | $9.096B | $61.16B | **14.9%** |
| Johnson & Johnson | Pharma + MedTech | $14.665B | $94.19B | **15.6%** |
| Pfizer | Pharma | $10.437B | $62.58B | **16.7%** |
| Sanofi | Pharma | €7.842B | €43.63B | **18.0%** |
| Amgen | Biotech | $7.272B | $36.75B | **19.8%** |
| Eli Lilly | Pharma | $13.337B | $65.18B | **20.5%** |
| Novartis AG | Pharma | $11.200B | $54.53B | **20.5%** |
| Bristol-Myers Squibb | Pharma | $9.951B | $48.19B | **20.7%** |
| Illumina | Sequencing | $0.968B | $4.34B | **22.3%** |
| GSK plc | Pharma | £7.525B | £32.67B | **23.0%** |
| AstraZeneca | Pharma | $14.232B | $58.74B | **24.2%** |
| Merck & Co. | Pharma | $15.789B | $65.01B | **24.3%** |
| Synopsys (FY Oct-2025) | EDA software (comparator) | $2.475B | $7.05B | **35.1%** |
| Schrödinger | Comp-chem software + drug programmes | $0.173B | $0.256B | **67.7%** |
| Recursion Pharmaceuticals | AI-native drug discovery | $0.475B | $0.075B | **636%** |

**Caveats you must carry.** Pharma R&D lines are contaminated by *acquired IPR&D* charges, which
are lumpy and can double a year's number. Merck & Co.'s FY2023 R&D reads **$30.5B (50.8% of
revenue)** because of the Prometheus/Imago acquisitions; AbbVie's FY2024 reads **$12.8B (22.7%)**
for the same reason. Use FY2025 or a 3-year median, not a single year. Albemarle's FY2024 ratio
(1.61%) is an artefact of revenue collapsing, not R&D rising.

### 1.2 Sector bands — the honest summary

| Band | R&D as % of revenue | Representative |
|---|---|---|
| Industrial gases / commodity petrochemicals | **0.4 – 0.8%** | Linde, LyondellBasell, Air Products |
| Basic & performance chemicals | **1.0 – 2.1%** | Dow, Celanese, Ecolab, Albemarle, Huntsman |
| Specialty chemicals & coatings | **2.5 – 3.5%** | PPG, Eastman, DuPont, BASF |
| Life-science tools & instruments | **3 – 7%** | Thermo Fisher, Agilent, Waters, Danaher, Mettler |
| Ag-chem / seeds | **8 – 9%** | Corteva |
| Indian generic pharma | **8 – 9%** | Dr. Reddy's |
| Semiconductor materials & equipment | **10 – 13%** | Entegris, Lam, Applied Materials |
| Innovator pharma | **15 – 25%** | Pfizer through Merck & Co. |
| Software (comparator) | **30 – 40%** | Synopsys |

The commonly quoted "specialty chemicals is 3–4%" is right at the top end and only for the
genuinely specialty players; "commodity chemicals ~2%" is generous — Dow is the *high* end of
commodity at 1.88%, and the gases majors are under 1%. "Pharma 15–20%" is now low: the median of
the eleven big-pharma names above is **20.5%**, and AstraZeneca and Merck & Co. are at 24%.

### 1.3 Industry aggregates

- **EU27 chemical industry (CEFIC, 2025 Facts & Figures):** R&I spending **€10.4bn in 2024**, flat
  vs 2023, which was the highest level on record. Capital spending **€28.4bn in 2024** (down from
  €29.3bn in 2023). EU27 chemical turnover **€635bn**, 1.2 million employees. Implied R&D
  intensity: **€10.4bn / €635bn = 1.64%**. R&I in 2024 was 22% above pre-crisis (2014–2019)
  levels; capex 35% above. China now contributes ~one third of global chemical R&I spending; the
  EU27 ranks third globally and has lost R&I market share continuously since 2009.
- **The scale mismatch that matters for DeepRealm:** the *entire* EU27 chemical industry's annual
  R&D (€10.4bn ≈ $11.3bn) is **less than Merck & Co.'s single-company R&D budget** ($15.8bn,
  FY2025) and less than AstraZeneca's ($14.2bn). If your product is priced against R&D budgets,
  pharma is roughly an order of magnitude richer per customer than chemicals.
- **BASF specifics (2024):** R&D expense **€2,061M** (down from €2,130M in 2023); **~10,000
  R&D employees** worldwide; **1,159 new patents** filed, 44.5% sustainability-related; ~**€11bn**
  of 2024 sales came from products launched in the previous five years. Critically: **87% of R&D
  spend sits inside the operating divisions** (application- and customer-driven) and only **13%**
  in cross-divisional/strategic Group Research. That 87/13 split is the single most important
  structural fact in this dossier for anyone selling discovery capability into a chemical company
  — see Section 5.
- **India:** Dr. Reddy's FY2025 (year ended 31 Mar 2025) R&D **₹2,738 crore / $320M** on revenue
  **₹31,632 crore / $3,811M** = **8.66%**, up from 8.43% in FY2024 (₹2,287cr on ₹27,140cr). Indian
  innovator-aspirant generics sit at roughly one third of Western innovator intensity. Indian
  specialty chemicals sit at **1–2%** **[UNVERIFIED — not independently confirmed in this pass]**.

---

## 2. The absolute pool — how much money is actually in play

FY2025 R&D expense, largest spenders relevant to molecular discovery (source: SEC XBRL):

| Company | FY2025 R&D |
|---|---|
| Merck & Co. | $15.79B |
| Johnson & Johnson | $14.67B |
| AstraZeneca | $14.23B |
| Eli Lilly | $13.34B |
| Novartis | $11.20B |
| Pfizer | $10.44B |
| Bristol-Myers Squibb | $9.95B |
| AbbVie | $9.10B |
| Sanofi | €7.84B |
| GSK | £7.53B |
| Amgen | $7.27B |
| Applied Materials | $3.57B |
| Lam Research | $2.38B |
| BASF (2024) | €2.06B |
| Corteva | $1.47B |
| Thermo Fisher | $1.40B |
| Dow | $0.75B |

Eleven big-pharma names alone account for roughly **$120bn/year** of R&D. The whole EU chemical
industry accounts for **€10.4bn**. Applied Materials alone out-spends Dow, DuPont, Eastman,
Celanese, PPG, Huntsman and Albemarle **combined**.

---

## 3. Anatomy of an R&D budget — where the money actually goes

### 3.1 Official cost decomposition (Eurostat BERD, `rd_e_berdcostr2`)

This is the only clean, statistically-collected decomposition available. It splits **intramural**
business R&D into *current — labour cost*, *current — other*, and *capital expenditure*. NACE C20
is chemicals; C21 is basic pharmaceutical products and preparations.

| Country / year | Sector | Total | Labour | Other current | Capital |
|---|---|---|---|---|---|
| Germany 2021 | C20 Chemicals | €4,599M | **61.6%** | 27.6% | 10.8% |
| Germany 2021 | C21 Pharma | €5,527M | **55.4%** | 33.1% | 11.5% |
| Germany 2021 | C Manufacturing (all) | €62,638M | 62.9% | 29.8% | 7.3% |
| Italy 2023 | C20 Chemicals | €533M | **73.3%** | 17.2% | 9.5% |
| Italy 2023 | C21 Pharma | €843M | **48.5%** | 39.4% | 12.1% |
| Spain 2023 | C20 Chemicals | €379M | **64.8%** | 27.1% | 8.1% |
| Spain 2023 | C21 Pharma | €885M | **48.0%** | 47.0% | 5.0% |
| Italy 2023 | C Manufacturing (all) | €12,061M | 63.5% | 28.7% | 7.8% |
| Spain 2023 | C Manufacturing (all) | €5,445M | 51.9% | 42.8% | 5.3% |

**Read this carefully.**

- **Chemicals R&D is 62–73% payroll.** Everything else — reagents, solvents, catalyst charges,
  analytical consumables, instrument depreciation, software licences, pilot-plant time, utilities,
  overhead — shares the remaining **17–28%**.
- **Pharma R&D is 48–55% payroll** and has a much fatter "other current" bucket (33–47%), because
  materials, animal studies, GMP material and analytics cost more per head.
- **Capital is 5–12%** — instruments, robotics, pilot lines.
- **Frascati caveat that changes everything:** these are **intramural** figures. Money paid to a
  CRO or CDMO to *perform* R&D is **extramural** and sits *outside* these totals entirely. So the
  external-services line is not inside the 17–47% "other current" — it is a separate layer on top.

### 3.2 The external-services layer, sized from vendor revenue

FY2025 revenue of the listed CROs (SEC XBRL) — a floor on what pharma pays out for contracted R&D:

| Vendor | FY2025 revenue |
|---|---|
| IQVIA | $16.31B |
| ICON plc | $8.25B |
| Charles River Laboratories | $4.02B |
| Fortrea | $2.72B |
| Medpace | $2.53B |
| **Listed subtotal** | **$33.8B** |

Add private and Asian players (Parexel, Syneos, Thermo's PPD unit, WuXi AppTec, WuXi Biologics,
Labcorp Biopharma Services, Syngene, Aragen, Sai Life Sciences) and CDMOs (Lonza, Catalent,
Samsung Biologics, Siegfried, Recipharm, Divi's, Piramal Pharma) and the outsourced layer is
plausibly **$80–100bn/year** globally **[UNVERIFIED total]**. Against ~$120bn of R&D at eleven big
pharmas plus everyone else, **a very large minority of pharma R&D is bought, not built**. This is
the single most encouraging structural fact for DeepRealm: incumbents are *already habituated to
paying outsiders to run the science*. What they are not habituated to is paying outsiders for
software.

### 3.3 A working decomposition to plan against

Synthesising the Eurostat splits, the extramural layer, and the qualitative R&D-expense
definitions in Recursion's 10-K (which enumerates: platform build and operation; discovery
efforts including research materials and external research; clinical development; materials and
supplies for API and investigational product manufacture; personnel including stock comp; digital
infrastructure; other direct costs), a realistic planning model for a mid-size pharma discovery
organisation is:

| Line | Share of R&D | Notes |
|---|---|---|
| People (salary, benefits, stock comp) | **45–55%** | Verified: Eurostat C21 48–55% |
| Materials, reagents, consumables, animals, GMP material | **15–25%** | Inside "other current" |
| External services (CRO/CDMO/academic contract) | **15–30%** | Extramural, on top of intramural |
| Instruments & facilities (capital + depreciation) | **5–12%** | Verified: Eurostat CAP 5–12% |
| Digital infrastructure, compute, software licences | **1–3%** | Derived; see Section 4 |
| Overhead / allocated | balance | |

For chemicals, shift ~10 points from external services and materials into people, and cut the
software line further. **The software line item is 1–3% of R&D at the outside, and the
molecular-design slice of it is a fraction of that.** Section 4 puts a hard number on it.

---

## 4. The software line item — hard price points

This is where hand-waving usually happens. Here are real numbers.

### 4.1 Schrödinger, FY2025 (from its 10-K filed 2026-02-25)

| Metric | FY2025 | FY2024 |
|---|---|---|
| Software revenue | **$199.5M** (+11%) | $179.7M |
| Annual Contract Value (ACV) | **$198.5M** (+4%) | $190.8M |
| On-premise software revenue | $101.4M | — |
| Hosted software revenue | $45.1M | — |
| Top-20-pharma cohort: share of software revenue | $73.7M (**37%**) | — |
| Top-20-pharma cohort: share of ACV | $80.8M (**41%**) | $70.0M |
| Commercial customers with ACV ≥ $1M | **27** | 29 |
| Average ACV among those customers | **$3.9M** | — |
| Academic institutions using the software | **1,750+** | — |
| Typical licence term | **1 year** | — |
| Stated software sales cycle | **9–12 months** | — |
| Sales & marketing expense | **$41.0M** (20.6% of software rev) | $39.9M |
| G&A expense | $95.4M | $99.7M |
| Company R&D expense | $173.1M | $201.8M |
| Total revenue (software + drug discovery) | **$255.9M** | $207.5M |
| **Operating income** | **–$166.9M** | –$209.3M |
| Net loss | –$103.3M | –$187.1M |
| Accumulated deficit | **$628.8M** | — |

**Derive the buyer's cheque.** All twenty of the top-20 pharma companies license Schrödinger.
Their combined ACV is $80.8M. That is an average of **~$4.0M per top-20 pharma company per year**
for the world's leading molecular-design software suite. Set that against Eli Lilly's FY2025 R&D
of $13.34B: **$4M is 0.030% of Lilly's R&D budget.** Against Novartis's $11.2B: 0.036%. Even if
you assume a big pharma's *entire* computational chemistry software stack (Schrödinger + OpenEye/
Cadence + Certara + CCDC + Chemaxon + BIOVIA + internal) costs ten times that, you are at **0.3%
of R&D**.

**And note the P&L.** Schrödinger has 100% penetration of the top-20 pharma, $199.5M of software
revenue, and still loses $166.9M at the operating line, because it spends $173.1M on its own R&D
and drug programmes. A pure computational-chemistry software business, executed about as well as
it can be executed, tops out around **$200M ACV and does not make money.** This is the empirical
ceiling on the model DeepRealm has just decided to walk away from — which validates the pivot.

### 4.2 Certara, FY2025 (10-K filed 2026-02-26)

| Metric | FY2025 |
|---|---|
| Software revenue | **$183.3M** (+18%, boosted by the Chemaxon acquisition) |
| Services revenue | **$235.6M** (+3%) |
| Total revenue | **$418.9M** |
| Software : services mix | **44 : 56** |
| Customers served | **2,600+ life-sciences companies** |
| Subscription term | **1–3 years**, recognised ratably |
| Maintenance term | generally **1 year** |
| Services contract types | time-and-materials or fixed fee |
| Claimed reach | customers involved in **≥90% of novel FDA drug approvals, 2014–2025** |

**The lesson:** the second-largest pure-play computational vendor in life sciences makes **more
money from services than from licences**, and its services grow slower but carry the relationship.
Certara's own model is "validated software applications delivered as technology-enabled services,
by scientists with drug-development experience." That is much closer to what DeepRealm proposes to
build than Schrödinger's licence model is.

### 4.3 Actual awarded contract values (USAspending API, awards FY2022–FY2026)

Real, signed US federal contracts — these are true transaction prices, not list prices:

| Award | Recipient | Agency | Value |
|---|---|---|---|
| Molecular modeling software to design next-generation HIV therapeutics | Schrödinger LLC | HHS | **$683,974** |
| X-ray crystallography + SPR studies | Schrödinger, Inc. | HHS | $247,500 |
| Schrödinger Software Suite | Schrödinger LLC | HHS | $239,240 |
| Schrödinger Suite licence with maintenance & support | Schrödinger LLC | HHS | $209,093 |
| Renewal, Schrödinger small-molecule drug discovery suite (COVID-19) | Schrödinger LLC | HHS | $200,325 |
| Schrödinger drug discovery software licence renewal | Schrödinger LLC | HHS | $198,220 |
| Certara Simcyp software licences | Certara UK Ltd | HHS | **$636,459** |
| CDER Certara Phoenix licences (combination) | Certara USA Inc | HHS | $665,980 |
| Certara software licence subscriptions & support | via reseller | Treasury | $2,443,854 |
| Pinnacle 21 | Certara USA Inc | DoD | $919,258 |
| Computational chemistry & modeling services task order | Bowhead | DoD | $212,103 |
| Computational chemistry (services) | SIMETRI, Inc. | DoD | $480,537 |
| Army SBIR Phase II — computational chemistry approach to signature mechanisms | Spectral Sciences | DoD | $997,138 |

**Calibration:** an institutional site licence for the best-in-class suite transacts at
**$200K–$700K**. A multi-year enterprise subscription with support transacts around **$2.4M**. A
computational-chemistry *services* task order transacts at **$140K–$1.0M**. An SBIR Phase II
research contract is **~$1M**. Those are the price bands a new entrant's software or service
offering will be benchmarked against, and they are public.

### 4.4 Public research grant scale, for comparison

NIH RePORTER, FY2025, projects matching "computational chemistry drug design": **47 projects**.
Largest awards: NCATS internal platform development **$4.39M**; University of Kentucky COBRE for
Translational Chemical Biology $2.31M; Purdue Cancer Center Support Grant $1.88M; VeraChem LLC
(a small computational company) "Metalloenzyme binding affinity prediction with VM2" **$915K**.
The whole US federal grant channel for this specific topic is tens of millions of dollars a year —
useful as non-dilutive funding, useless as a business model.

---

## 5. The buyer map — who inside a chemical or pharma company actually signs

### 5.1 The structural fact that determines everything

BASF's own disclosure: **87% of R&D spend sits in the operating divisions** (application- and
customer-related) and **13% in cross-divisional Group Research**. Every large chemical company is
built this way. This means:

- **Corporate/Group R&D and the CTO office control ~10–15% of the money.** They are the easiest
  to reach, the most receptive to a quantum-chemistry pitch, and the *least* able to write a large
  cheque or commit a plant.
- **Division/business-unit R&D controls ~85–90%.** They are measured on product launches, customer
  qualification wins, and cost-down programmes — not on scientific novelty. They will only pay for
  something that shortens *their* named programme.

Selling to Group Research gets you a pilot. Selling to a business unit gets you a P&L line. Almost
every startup dies in the first because it never reaches the second.

### 5.2 Titles, reporting lines, budget authority — chemicals / materials

| Role | Typical reporting line | Realistic budget authority | What they buy |
|---|---|---|---|
| **CTO / Chief Scientist / President of Group Research** | Executive board member or direct report | Discretionary corporate research budget, ~10–15% of total R&D | Strategic partnerships, consortium memberships, moonshots, CVC referrals |
| **SVP/VP R&D, Business Unit** (e.g. Coatings, Catalysts, Battery Materials, Electronic Materials) | Division President | The real money — the 85–90% | Programme-level contracts tied to a named product or customer qualification |
| **Head of Computational Chemistry / Molecular Modelling / Digitalization in R&D** | Group Research or division R&D | Small direct budget; large *influence*; usually the technical gatekeeper | Software licences, benchmark studies, PoCs. **This is the person who evaluates you, not the person who pays you.** |
| **Head of Process Development / Process R&D / Chemical Engineering** | Division R&D or Operations | Owns scale-up and pilot-plant budget | Route scouting, kinetics, DoE, scale-up de-risking. **The natural buyer for "simulation → synthesis recipe."** |
| **Head of Analytical Sciences / Characterization** | R&D or Quality | Instrument capex + method development | Characterisation packages, method transfer |
| **Head of Open Innovation / External Innovation / Scouting** | CTO office or Strategy | Small pilot budget (often $50–250K per engagement) **[UNVERIFIED range]** | Scouting agreements, joint development agreements (JDAs), consortium seats |
| **Corporate Venture Capital MD** | CFO/Strategy or CTO | Fund capital (see Section 6) | Equity, not procurement |
| **Category Manager / Strategic Sourcing, Indirect (R&D services & software)** | Procurement | No technical authority; total veto on terms | Runs the RFP, the MSA, the price negotiation |

### 5.3 Titles, reporting lines, budget authority — pharma

| Role | Reporting line | Authority |
|---|---|---|
| **President / Head of Biomedical Research** (e.g. Fiona Marshall, President of Biomedical Research at Novartis — named in the Isomorphic Labs partnership announcement) | CEO / Executive Committee | Signs the strategic AI-discovery collaborations. This is the level at which a $150M upfront gets approved. |
| **Chief Scientific Officer / Head of Discovery Sciences** | Research President | Portfolio-level; approves platform deals and target selection |
| **VP/Head of Medicinal Chemistry**, **Head of Computer-Aided Drug Design (CADD)** / **Head of Computational Sciences / Molecular Design** | Discovery Sciences | Technical gatekeeper for any modelling claim; owns software budget; runs the retrospective benchmark that decides whether you get a prospective test |
| **Head of Chemical Development / API Process Chemistry / CMC** | Technical Operations / Development | Owns route selection, scale-up, and the "recipe" problem. **The natural buyer for synthesis-protocol generation.** |
| **Head of DMPK / Preclinical Safety** | Development | Buys prediction (Simcyp, GastroPlus) — note Certara's FDA/CDER contracts above |
| **Head of External Innovation / Search & Evaluation / Business Development** | Business Development | Sources and negotiates in-licensing and collaboration deals; the actual counterparty for a milestone-bearing agreement |
| **Head of Digital / Chief Data Officer, R&D** | R&D leadership or IT | Owns platform/compute budget and vendor consolidation; increasingly the veto on new point tools |
| **CVC Managing Director** (Pfizer Ventures, Novartis Venture Fund, M Ventures, Leaps by Bayer, Lilly Catalyze360) | CFO / Strategy / Research | Equity |
| **Procurement — Category Lead, R&D Services / Scientific Software** | CPO | MSA, MSA, MSA |

### 5.4 Practical routing rule for DeepRealm

- If you are selling **software** → Head of CADD / Head of Computational Chemistry → 9–12 month
  cycle → $200K–$1M → procurement grinds it down → the customer treats it as a renewable
  commodity. Schrödinger's numbers show the ceiling.
- If you are selling **a candidate with data** → Head of External Innovation / Search & Evaluation,
  sponsored by the Head of Discovery or Research President → 6–18 month cycle → **$20M–$150M
  upfront** with milestones. Section 7 shows the terms.
- If you are selling **a synthesis route / process** → Head of Chemical Development or Head of
  Process R&D in the division → tied to a live programme → contract sized against the *saving*, not
  against a licence list price.
- **You already have a shortcut to the buyer map.** Your existing OpenAlex/Semantic Scholar/ORCID/
  PubMed/CrossRef pipeline with 400–500K researchers can be filtered on *industry affiliation* to
  produce a named list of every computational chemist, process chemist and modelling lead publishing
  from BASF, Novartis, Merck KGaA, Dow, Corteva, Sun Pharma and so on — with their co-author
  networks and topic vectors. That is a directly monetisable asset and it is already built.

---

## 6. Procurement mechanics

### 6.1 The standard path (chemicals and pharma both)

1. **Scouting / inbound.** Open-innovation portal, conference (ACS, Gordon Research Conferences,
   AIChE, BIO, Bio-Europe, ChemOutsourcing), a paper, a CVC referral, or an academic collaborator.
2. **Technical qualification / retrospective benchmark.** The computational lead hands you a set of
   systems with known answers and asks you to reproduce them blind. **This is the real gate.** For
   quantum chemistry the benchmark will be against DFT/CCSD(T) references and against whatever the
   incumbent suite already gives them. Kanad's 40-qubit FeS run on `ibm_marrakesh` is exactly the
   kind of thing that survives this gate for strongly-correlated systems — and exactly the kind of
   thing that fails it if the customer's molecules are ordinary organics where DFT is already fine.
3. **Non-disclosure agreement.** 2–8 weeks.
4. **Paid pilot / feasibility study / PoC.** Typically **3–9 months**, **$50K–$500K**
   **[UNVERIFIED range — derived from the USAspending task-order band, not from a published
   schedule]**. Sometimes unpaid, which you should refuse: an unpaid pilot has no internal sponsor
   with money at risk and almost never converts.
5. **Prospective test.** They give you a target/material they care about and no answer. Everything
   depends on this.
6. **Master Services Agreement (MSA) + Statements of Work**, or a **Joint Development Agreement
   (JDA)** with defined IP allocation, or a **research collaboration and licence agreement** with
   upfront/milestone/royalty.
7. **Procurement.** Supplier qualification, insurance, cyber-security review, data-residency,
   export control (relevant for you: quantum hardware access and Indian entity status), payment
   terms of 60–90 days.

### 6.2 Cycle lengths and contract values — what is documented

| Item | Value | Source |
|---|---|---|
| Software sales cycle, biopharma | **9–12 months** | Schrödinger 10-K, FY2025 |
| Software subscription term | **1 year** (Schrödinger); **1–3 years** (Certara) | 10-Ks |
| Maintenance term | 1 year | Certara 10-K |
| Institutional software licence | $198K–$684K per award | USAspending, HHS |
| Enterprise software subscription + support | ~$2.44M | USAspending, Treasury |
| Computational services task order | $138K–$997K | USAspending, DoD |
| Average ACV, top-20 pharma customer | **~$4.0M/yr** | Derived from Schrödinger 10-K |
| Average ACV, commercial customer ≥$1M | **$3.9M** | Schrödinger 10-K |
| Strategic AI-discovery collaboration upfront | **$20M–$150M** | Section 7 |

### 6.3 What kills deals

- **No internal sponsor with a live programme.** Corporate research pilots that are not attached to
  a business unit's launch plan die at renewal.
- **IP terms.** Chemical companies routinely demand ownership of anything touching their materials.
  A JDA that assigns background IP to them and foreground IP jointly is normal; one that assigns
  your platform improvements to them is fatal.
- **Vendor consolidation.** The Head of R&D Digital is under pressure to reduce the number of point
  tools. A new tool must displace something, not add to it.
- **Validation burden in pharma.** Anything touching a regulatory submission (DMPK, PBPK) needs
  documented validation. Certara's FDA/CDER contracts exist because Simcyp is regulatory-accepted.

---

## 7. What has actually been paid for AI/computational discovery

All terms below are quoted from the companies' own 10-K filings unless marked otherwise.

### 7.1 Schrödinger's collaboration agreements (10-K, FY2025)

| Counterparty | Signed | Upfront | Milestones | Royalty |
|---|---|---|---|---|
| **Novartis** | Nov 2024; **$150.0M received Jan 2025** | **$150.0M** | **up to $2.272B** across the initial programmes — **$892.0M discovery & development + $1.380B commercial** | tiered percentage royalty on net sales |
| **Bristol-Myers Squibb** | Nov 2020, amended; additional upfront Dec 2022; programme fee Dec 2024 | **$55.0M** initial | **up to $482.0M** for the one remaining neurology target (of which up to $257.0M development-type) | yes; $32.0M of milestone revenue recognised to date |
| **Eli Lilly** (immunology target; expanded Feb 2025 to add an undisclosed target) | — | undisclosed | **up to $420.0M** discovery, development and commercial | **low single- to low double-digit** on net sales, all markets |
| **Otsuka** (expanded to add an undisclosed target) | — | undisclosed | discovery, development and regulatory milestones | tiered royalties |

Historic proof point Schrödinger cites: **Nimbus Therapeutics**' ACC inhibitor firsocostat sold to
Gilead in a transaction valued at **~$1.2B** (upfront + earn-outs), of which **$601.3M** has been
paid; Schrödinger received **$46.0M** in cash distributions from its equity stake in 2016–2017. And
in 2023 Schrödinger received **$147.2M** in cash distributions from Nimbus on Takeda's acquisition
of Nimbus Lakshmi. **Schrödinger's largest single realisations came from equity in companies built
on its platform — not from licences and not from milestones.** That is the loudest signal in this
entire dossier.

### 7.2 Recursion's collaboration agreements (10-K, FY2025)

| Counterparty | Signed | Upfront | Subsequent payments actually received | Royalty |
|---|---|---|---|---|
| **Roche / Genentech** | Jan 2022 | **$150.0M** non-refundable | **$30.0M** acceptance fee for first neuroscience Phenomap (Sept 2024); **$30.0M** for the Microglia Map (Oct 2025); **$3M** option fee for a single molecule-validation programme (Oct 2023). **$213M total cash inflows to date.** | tiered, **up to high single digits** |
| **Sanofi** | Jan 2022; expanded Nov 2024 and Apr 2025 | **$100.0M** non-refundable | $7.0M milestone (Apr 2025) + ~$30.0M other milestones. **$134M total cash inflows to date.** | **mid-single to low-double digits** |
| **Merck KGaA** (via the Exscientia acquisition, Nov 2024) | Sept 2023 | **$20.1M** non-refundable | — | **mid-single to low-double digits**; **max $73.0M** per project across discovery, development and sales milestones |
| **Bayer** | — | — | — | — |

**The reality check that DeepRealm must internalise.** Recursion states it has secured **"more than
$500 million in upfront and progress-based milestone payments to date, with the potential for over
$20 billion in additional milestones before royalties."** Read those two numbers together: **$500M
banked over roughly four years against $20bn of theoretical milestones — about 2.4% realisation.**
Headline "biobucks" totals are marketing. Upfronts and near-term data-acceptance fees are the only
cash you can plan against. Note also the *structure* Roche used: **$30M per accepted dataset**.
That is a **deliverable-priced data contract**, not a drug royalty, and it paid out twice in two
years. It is by far the most replicable structure in this table for a young company.

Recursion's own economics for context: FY2025 revenue **$75M**, R&D expense **$475M**.

### 7.3 The AI-discovery funding environment (2025–2026)

| Event | Date | Amount |
|---|---|---|
| Isomorphic Labs external investment round | Mar 2025 | **$600M** |
| Isomorphic Labs **Series B** — led by Thrive Capital, with Alphabet, GV, MGX, Temasek, CapitalG and the UK Sovereign AI Fund | **May 2026** | **$2.1B** |
| Isomorphic Labs × Johnson & Johnson — cross-modality, multi-target research collaboration (small molecules, antibodies, peptides, molecular glues) | **Jan 2026** | terms not disclosed |
| Isomorphic Labs × Novartis — initially three challenging small-molecule targets (Jan 2024), **expanded Feb 2025 to add up to three additional programmes** | Jan 2024 / Feb 2025 | Jan-2024 terms widely reported as **$37.5M upfront, up to $1.2B milestones** **[UNVERIFIED — primary source not accessible in this pass]** |
| Isomorphic Labs × Eli Lilly — small molecules against undisclosed targets | Jan 2024 | widely reported as **$45M upfront, up to $1.7B milestones** **[UNVERIFIED — primary source not accessible in this pass]** |
| Insilico Medicine × Sanofi | Nov 2022 | "worth up to **$1.2 billion**" (Insilico press release) |
| Insilico Medicine × Exelixis — exclusive global licence to ISM3091 (USP1 inhibitor) | Sept 2023 | terms not disclosed on Insilico's own page; **[UNVERIFIED $80M upfront reported elsewhere]** |
| Insilico Medicine × Fosun Pharma | Jan 2022 | terms not disclosed |

$2.1B into a single AI-drug-design company in May 2026 tells you the capital is there for the
*asset-owning* model. It is not there for the tool-selling model.

---

## 8. Open innovation — the actual channels and their sizes

### 8.1 Corporate venture capital (verified from the funds' own pages, Sept 2026)

| Fund | Parent | Size | Structure / stage | Notes |
|---|---|---|---|---|
| **BASF Venture Capital GmbH** | BASF | **€250M evergreen fund** | Minority stakes of **€1–5M**; **seed to Series B**; invests after technical *and* market proof of concept | Founded 2001; offices Ludwigshafen, Boston, Shanghai; **new MD Heike Pfistner since 1 Mar 2026** (succeeding Roland Nunheim). Focus: CO₂ reduction, circular economy, **new materials**, biotechnology, **AI and software solutions**. Example outcome: BASF + Bota Biosciences launched SkinNexus™ Collag3n (AI-designed recombinant Collagen III) in **June 2026**. |
| **M Ventures** | Merck KGaA | **€600M fund allocation** | Dual strategic + financial; **100+ investments** since **2009** | Covers Healthcare drug development, **Life Science tools**, **Electronics**, and **Frontier Technology & Sustainability** — an unusually good fit for a quantum-chemistry-to-materials company |
| **Novartis Venture Fund** | Novartis | **>US$750M committed capital** | **40+ portfolio companies**, early through later stage | Basel + Cambridge, MA |
| **Leaps by Bayer** | Bayer | **[UNVERIFIED — site returned 403]** | Impact-thesis, builds and funds companies | |
| **Lilly Catalyze360** (ExploR&D, Lilly Ventures, Gateway Labs) | Eli Lilly | **[UNVERIFIED — site not reachable]** | Combines equity, lab space and scientific access | |
| **Pfizer Ventures** | Pfizer | **[UNVERIFIED]** | | |
| **Evonik Venture Capital** | Evonik | **[UNVERIFIED — domain not resolving at time of check]** | | |
| **Dow Ventures**, **Mitsui Global Investment**, **Mitsubishi Chemical**, **Solvay/Syensqo Ventures**, **Johnson Matthey**, **Aramco Ventures / Wa'ed**, **Shell GameChanger** | — | **[UNVERIFIED]** | Shell GameChanger historically funds very early, unproven ideas with small non-dilutive grants | Pages were 404/timeout during this pass; re-check needed |

**How to read CVC for DeepRealm.** BASF VC writes **€1–5M** cheques and wants proof of concept
*plus* market validation first. M Ventures at €600M and Novartis Venture Fund at $750M are the
serious pools. But note what CVC actually buys you: it is a **strategic signal and an internal
sponsor**, not revenue. The most valuable thing a BASF VC investment gives you is a mandated
introduction to the operating divisions that hold 87% of the R&D budget.

### 8.2 Consortia and public programmes

| Programme | Scale | Relevance |
|---|---|---|
| **Acceleration Consortium** (University of Toronto) | **200+ members, 60+ partners, 30+ self-driving labs globally**; claims **10–100× faster** discovery at **10–100× lower cost**. Membership fee scales with company size and role — **not published**. For PIs and "global acceleration partners" the only cost is time. In 2026 the AC with IVADO and Institut Courtois awarded **$650K** to AI materials-discovery projects. | The single most relevant consortium on earth for "simulation → physical protocol." Offers members access to self-driving labs, open-source software, hardware designs, databases and support staff, plus directed pre-competitive research projects. **This is the cheapest route DeepRealm has to real robotic wet-lab execution.** |
| **Horizon Europe** | **€93.5bn, 2021–2027**. Successor framework (FP10) proposed **16 July 2025** at **€175bn for 2028–2034**. | Cluster 4 (Digital, Industry and Space) and Cluster 1 (Health) carry the materials and drug-discovery calls. Indian entities can participate in most calls as associated partners, generally without EU funding unless specific provisions apply. **[UNVERIFIED — cluster-level budgets not obtainable in this pass]** |
| **Anusandhan National Research Foundation (ANRF)**, India | Programme list confirmed live at anrfonline.in: **AI for Science & Engineering**, **Critical Raw Materials Research Program**, **Catalytic Partnership Program**, **Translational Research and Innovation**, **Leapfrog Demonstrators Program**, **MAHA MedTech Mission**, **2D Innovation Hub**, Convergence Research Centres of Excellence, Prime Minister Early Career Research Grant. Budget commonly cited as **₹50,000 crore over 2023–28 with ₹36,000 crore from non-government sources** — **[UNVERIFIED]** | Directly addressable by an Indian company. "AI for Science & Engineering" and "Critical Raw Materials" map onto Kanad's capabilities almost exactly. The **Catalytic Partnership Program** is explicitly industry-matched. |
| **PRIP** (Promotion of Research and Innovation in Pharma-MedTech), India | Commonly cited at **₹5,000 crore** — **[UNVERIFIED, DoP site unreachable]** | Non-dilutive Indian funding for pharma R&D |
| **NIH RePORTER / SBIR-STTR** | FY2025: 47 funded projects matching "computational chemistry drug design"; largest $4.39M; a small computational firm (VeraChem LLC) held a **$915K** award | Non-dilutive, but requires a US entity for SBIR |
| **DoD computational chemistry task orders** | $138K–$997K per task order; Army SBIR Phase II at **$997K** | Requires US entity |
| **Materials Genome Initiative (MGI)** / **Materials Data Facility** | **[UNVERIFIED — not examined in this pass]** | US federal materials-data infrastructure |

---

## 9. Revenue models compared — the conclusion

Five models, scored against the evidence above.

### Model A — Sell software licences
- **Evidence:** Schrödinger, with 100% top-20-pharma penetration, gets **$4.0M/customer/year**,
  **$198.5M ACV total**, a **9–12 month sales cycle**, and an **operating loss of $166.9M**.
  Certara gets $183.3M of software revenue and needs $235.6M of services alongside it.
- **Verdict: rejected, and DeepRealm has already rejected it.** The ceiling is ~$200M ACV globally
  and it is structurally unprofitable at that scale. Correct pivot.

### Model B — Sell discovery *services* (fee-for-service, FTE, or fixed-deliverable)
- **Evidence:** Certara's services ($235.6M) exceed its software ($183.3M). Pharma already
  outsources $80–100bn/year of R&D to CROs, so the procurement motion exists and is frictionless.
  DoD/HHS pay $140K–$1.0M per computational task order. Roche paid Recursion **$30M for a single
  accepted dataset**, twice.
- **Verdict: this is the beachhead.** It is the only model that produces revenue in year 1, it
  reuses the buyer's existing CRO procurement path (MSA + SOW, not a new software line item), and
  it generates the proprietary data and validated protocols that every later model depends on.
  Price against the *programme*, not against a licence. Target the Head of Process Development and
  the Head of Chemical Development, not the Head of CADD.

### Model C — Co-development with milestones and royalties
- **Evidence:** Schrödinger–Novartis **$150M upfront + up to $2.272B milestones + tiered royalty**;
  Recursion–Roche **$150M upfront + $30M per accepted map + high-single-digit royalty**;
  Recursion–Sanofi **$100M upfront**; Exscientia–Merck KGaA **$20.1M upfront, max $73M per project**;
  Schrödinger–Lilly **up to $420M, low-single to low-double-digit royalty**.
- **Realisation rate:** Recursion has banked **>$500M against >$20bn of "potential" milestones —
  ~2.4%.** Plan on the upfront and the near-term data-acceptance fees; treat everything downstream
  as option value.
- **Verdict: the destination.** But it is gated on Model B first. Nobody writes a $100M upfront to
  a company that has not prospectively delivered something physical.

### Model D — Own the asset (found the molecule, develop it, sell or license it)
- **Evidence:** Schrödinger's two largest cash events were **equity in Nimbus** — $46.0M in
  2016–17 and **$147.2M in 2023** on Takeda's acquisition of Nimbus Lakshmi, against a $1.2B
  Gilead transaction for firsocostat. Isomorphic Labs raised **$2.1B in May 2026** explicitly to
  "progress its drug candidate pipeline."
- **Verdict: the highest-value model, and the most capital-hungry.** Recursion spends **$475M/year**
  of R&D to run it. Not reachable from a standing start without $100M+ of capital. But the *hybrid*
  — take equity or a co-ownership stake in the asset instead of a fee, on selected programmes — is
  reachable immediately and is exactly what Schrödinger's best outcomes came from.

### Model E — Consortium / membership
- **Evidence:** Acceleration Consortium runs 200+ members with fees scaled to company size.
- **Verdict: not a revenue model for DeepRealm; a *cost* model.** Join one to get robotic wet-lab
  access cheaply. Do not try to found one.

### The recommended structure

**A CRO-shaped services business at the front, a milestone-and-equity business at the back.**

1. **Year 1–2 — Deliverable-priced discovery services.** Sell "candidate + synthesis route +
   experimental protocol" as a fixed-deliverable engagement, $150K–$1M per programme, contracted
   through the customer's existing R&D-services MSA. Target Heads of Process Development and
   Chemical Development in specialty chemicals, battery/electronic materials, catalysis and Indian
   pharma CDMOs — buyers who own scale-up pain and are not already saturated with CADD tools. Use
   an Indian CRO/CDMO (Syngene, Aragen, Sai Life Sciences, Anthem Biosciences) or an Acceleration
   Consortium self-driving lab as the physical execution arm rather than building wet labs.
2. **In parallel — data-acceptance contracts.** Copy Roche's structure: sell a *defined, accepted
   dataset or validated protocol library* for a fixed fee on acceptance. It is the most replicable
   AI-discovery contract in the public record and it paid Recursion $60M in two instalments.
3. **Year 2–4 — Convert the best relationships into co-development.** Upfront in the $5–25M range
   is realistic for a first deal by an Indian entrant (Merck KGaA paid Exscientia $20.1M);
   $100–150M is what an established platform commands. Take royalties in the mid-single to
   low-double digits and cap milestone optimism at ~3% realisation in your model.
4. **Selectively — take the asset, not the fee.** On programmes where you have unusual conviction
   and the counterparty is capital-constrained, trade services for equity or co-ownership. That is
   where Schrödinger actually made its money.
5. **Fund the gap non-dilutively.** ANRF (AI for Science & Engineering; Critical Raw Materials;
   Catalytic Partnership Program), PRIP, Horizon Europe association, plus a CVC round from M
   Ventures / BASF Venture Capital (€1–5M ticket) chosen for the operating-division introductions
   more than the money.

**What never to do:** price against a software licence, sell to the Head of Computational Chemistry
as the economic buyer, or put a "potential milestone value" number in a board deck.

---

## 10. Data sources for the intelligence pipeline

Everything below was exercised in producing this dossier unless noted.

| Source | Access | Auth / limits | What it gives | Cost |
|---|---|---|---|---|
| **SEC XBRL `companyfacts` / `companyconcept`** — `https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json` | Free JSON API | No key. Requires a descriptive `User-Agent` with contact email. ~10 req/s fair-use. | Exact R&D expense, revenue, S&M, G&A, operating income for every SEC registrant incl. 20-F filers (Novartis, AZ, Sanofi, GSK, Dr. Reddy's) in USD/EUR/GBP/CHF/INR. **This is how every ratio in Section 1 was computed.** | Free |
| **SEC EDGAR `submissions` API + primary documents** — `https://data.sec.gov/submissions/CIK##########.json` | Free JSON, then fetch the `.htm` | Same | Full 10-K/20-F text. **All Section 7 deal terms came from here.** Grep for "upfront payment", "milestone payments", "tiered royalt", "sales cycle", "annual contract value". | Free |
| **Eurostat dissemination API** — `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/rd_e_berdcostr2` | Free JSON-stat | No key | BERD by NACE Rev.2 × type of expenditure (TOTAL / CUR_LC / CUR_OTH / CAP) × country × year, 2005–2024. C20 chemicals, C21 pharma. **Section 3's decomposition.** Catalogue at `.../catalogue/toc/txt?lang=en`. | Free |
| **USAspending API** — `POST https://api.usaspending.gov/api/v2/search/spending_by_award/` | Free JSON | No key | **Real awarded contract values** for named vendors and keywords. Section 4.3. Also reveals resellers (Government Acquisitions LLC for Certara) and competitor task orders. | Free |
| **NIH RePORTER API** — `POST https://api.reporter.nih.gov/v2/projects/search` | Free JSON | No key | Grant amounts, PIs, organisations, abstracts, full-text search. 47 FY2025 hits for "computational chemistry drug design". Joins to your existing OpenAlex researcher graph. | Free |
| **CEFIC Facts & Figures** — `https://cefic.org/a-pillar-of-the-european-economy/facts-and-figures-of-the-european-chemical-industry/capital-ri-spending/` | Scrapable HTML + downloadable **xls** | None | EU27 chemical R&I spend, capex, sales, regional shares, 2009–2024. Section 1.3. | Free |
| **Company annual-report microsites** — e.g. `report.basf.com/2024/en/...` | Scrapable HTML | None; note 404s on guessed paths and heavy JS on IR landing pages | R&D expense, employee counts, patent counts, R&D governance split (BASF's 87/13). | Free |
| **Corporate VC sites** — basf-vc.de, m-ventures.com, nvfund.com | Scrapable HTML | Some 403/404; a few domains not resolving | Fund size, ticket size, stage, portfolio, team, news. Section 8.1. | Free |
| **Acceleration Consortium** — acceleration.utoronto.ca | Scrapable; note URL slugs differ from nav labels (`/join-consortium`, `/frequently-asked-questions`) | None | Member and partner lists (a ready-made target list of chemical/pharma companies already committed to automated discovery), SDL facilities, programmes. | Free; membership fee scales with company size, **not published** |
| **EU Industrial R&D Investment Scoreboard (JRC IRI)** | **Currently degraded** — `iri.jrc.ec.europa.eu` 302-redirects to knowledge4policy which returns 403; `data.jrc.ec.europa.eu` returns "Request Rejected" | — | Top-2000 global R&D investors with R&D, sales, capex, employees, sector. Historically the canonical source. **Re-check; fall back to SEC XBRL + Eurostat, which are better anyway.** | Free when reachable |
| **NSF NCSES BERD data tables** — ncses.nsf.gov | XLSX/PDF downloads; no usable public API found (page uses internal numeric table IDs) | — | US BERD by industry (NAICS 325 chemicals, 3254 pharma) and by type of cost; R&D intensity by industry. | Free |
| **CORDIS** (Horizon Europe project database) | Bulk open-data downloads | None | Funded consortia, budgets, partners for every Horizon project — a direct map of which chemical/pharma companies co-fund what research with whom. | Free |
| **ClinicalTrials.gov API v2** | Free JSON | No key | Sponsor, phase, site — maps who is actually running trials on what. | Free |
| **Yahoo Finance chart API** | JSON | **Rate-limited/blocked (HTTP 429) during this pass** — use a paid quote provider or scrape exchange sites | Market caps | — |
| **Your existing OpenAlex / Semantic Scholar / ORCID / PubMed / CrossRef pipeline** | Already built | Already solved | **Filter on industry affiliation to generate the named buyer map** — every computational chemist, process chemist and modelling lead publishing from BASF, Dow, Novartis, Merck KGaA, Corteva, Sun Pharma etc., with co-author networks and topic vectors. Highest-leverage reuse of an asset you already own. | Free |
| Crunchbase / Dealroom / PitchBook | Paid API | Licence required | CVC deal flow, round sizes, cap tables | Paid |

### Pipeline designs worth building

1. **`rnd-intensity`** — nightly SEC XBRL sweep over a curated CIK list (chemicals, pharma, semis
   materials, tools, discovery platforms) computing R&D/revenue, R&D/employee, S&M/revenue,
   3-year medians and acquired-IPR&D flags. Emits the Section 1 table automatically. ~200 lines.
2. **`deal-terms`** — EDGAR full-document fetch for a watchlist of platform companies, regex over
   "upfront payment", "milestone payments", "tiered royalt", "non-refundable", "eligible to
   receive up to $", producing a structured deal table with counterparty, date, upfront, milestone
   ceiling and royalty band. This is the highest-value proprietary dataset in the whole list —
   nobody sells a clean version of it.
3. **`price-signals`** — USAspending + NIH RePORTER + EU CORDIS sweep for computational-chemistry
   and materials-discovery awards, producing an empirical price distribution for licences, task
   orders and research contracts, refreshed monthly.
4. **`buyer-graph`** — join your existing 400–500K-researcher OpenAlex corpus against a company
   list, extract industry-affiliated authors in comp-chem / process chemistry / materials
   informatics, rank by recency and topical proximity to Kanad's strengths (strongly-correlated
   systems, transition-metal catalysis, FeS clusters, battery materials), and enrich with title
   from ORCID/LinkedIn. Output: a named, ranked, contactable buyer list.
5. **`cvc-and-consortia`** — scrape CVC portfolio pages and Acceleration Consortium member/partner
   lists to detect which incumbents are already funding or partnering with computational-discovery
   startups, and who their MDs are. Warm-intro graph.
6. **`rnd-budget-model`** — Eurostat `rd_e_berdcostr2` pull across all EU countries × C20/C21 ×
   all years, maintaining a live labour/other/capital decomposition by geography, so pricing can
   be anchored to what a given customer's cost structure actually looks like.

---

## 11. Open questions

1. **Cluster-level Horizon Europe budgets** (Cluster 1 Health, Cluster 4 Digital/Industry/Space)
   and the exact eligibility of an Indian SME as a beneficiary vs an associated partner.
2. **EU Industrial R&D Scoreboard 2024/2025** — the JRC hosting is currently returning 403/redirect
   loops. The canonical top-2000 dataset is still worth recovering, if only for the non-US,
   non-listed companies that SEC XBRL misses (Evonik, Syensqo, Clariant, Arkema, Merck KGaA, Bayer,
   Johnson Matthey, Sumitomo, Mitsui, Shin-Etsu, LG Chem, Wanhua, Hengli).
3. **Evonik, Merck KGaA, Syensqo, Arkema, Clariant, Johnson Matthey R&D intensity** — all IR pages
   were 404/406/timeout in this pass. Needs a direct PDF-annual-report pull.
4. **BASF 2024 group sales** — the €2,061M R&D figure is verified; the ~€65bn denominator is not
   independently confirmed here, so the 3.2% intensity is derived, not sourced.
5. **Actual pilot/PoC price schedule** in industry (as opposed to government). The $50K–$500K band
   is inferred from federal task orders. Real commercial PoC pricing is not published anywhere and
   will have to be learned from the first ten conversations.
6. **Acceleration Consortium membership fee schedule** by company size — explicitly not published.
7. **Isomorphic Labs' Jan-2024 Lilly and Novartis terms** — the $45M/$1.7B and $37.5M/$1.2B figures
   are the widely reported numbers but neither Lilly's IR (403) nor Isomorphic's own article URLs
   were reachable to confirm them primary-source.
8. **Indian specialty-chemical R&D intensity** — SRF, Aarti Industries, Navin Fluorine, Deepak
   Nitrite, Pidilite, Tata Chemicals. Requires BSE/NSE annual-report scraping; no XBRL equivalent
   to SEC exists in a comparably clean form.
9. **What a chemical company will actually pay for a synthesis route**, as distinct from a
   candidate. There is no public comparable. This is the most commercially important unknown in
   the dossier and can only be answered by selling one.
10. **CVC fund sizes for Dow, Evonik, Solvay/Syensqo, Mitsui, Mitsubishi, Aramco, Shell, Johnson
    Matthey, Pfizer Ventures, Leaps by Bayer, Lilly Catalyze360** — all pages failed in this pass.

---

## Sources

**Primary financial data (computed directly from filings)**
- SEC XBRL company facts API — https://data.sec.gov/api/xbrl/companyfacts/ (all Section 1, 2 and 3.2 ratios)
- SEC EDGAR submissions API — https://data.sec.gov/submissions/
- Schrödinger, Inc. Form 10-K for FY2025, filed 2026-02-25 — https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm
- Recursion Pharmaceuticals Form 10-K for FY2025, filed 2026-02-25 — https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm
- Certara, Inc. Form 10-K for FY2025, filed 2026-02-26 — https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm

**Official statistics**
- Eurostat, *BERD by NACE Rev. 2 activity and type of expenditure* (`rd_e_berdcostr2`), last updated 2026-03-18 — https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/rd_e_berdcostr2
- Eurostat dataset catalogue — https://ec.europa.eu/eurostat/api/dissemination/catalogue/toc/txt?lang=en
- Cefic, *2025 Facts and Figures of the European Chemical Industry — Capital & R&I Spending* — https://cefic.org/a-pillar-of-the-european-economy/facts-and-figures-of-the-european-chemical-industry/capital-ri-spending/
- Cefic, *Facts and Figures* overview — https://cefic.org/a-pillar-of-the-european-economy/facts-and-figures-of-the-european-chemical-industry/
- USAspending.gov Award Search API — https://api.usaspending.gov/api/v2/search/spending_by_award/
- NIH RePORTER API v2 — https://api.reporter.nih.gov/v2/projects/search
- NSF NCSES, *Business Enterprise Research and Development Survey 2023* — https://ncses.nsf.gov/surveys/business-enterprise-research-development/2023

**Company sources**
- BASF Report 2024, *Innovation* — https://report.basf.com/2024/en/combined-managements-report/fundamentals-of-the-group/strategy/innovation.html
- BASF Venture Capital GmbH — https://www.basf-vc.de/en/about-us/
- M Ventures (Merck KGaA) — https://www.m-ventures.com/about/
- Novartis Venture Fund — https://www.nvfund.com/
- Isomorphic Labs, *Series B investment round* (12 May 2026) — https://www.isomorphiclabs.com/articles/isomorphic-labs-announces-series-b-investment-round
- Isomorphic Labs, *Research collaboration with Johnson & Johnson* (20 Jan 2026) — https://www.isomorphiclabs.com/articles/isomorphic-labs-enters-into-a-research-collaboration-with-johnson-johnson
- Isomorphic Labs, *Partnerships* (Novartis, Lilly, J&J) — https://www.isomorphiclabs.com/partnerships
- Isomorphic Labs, *$600M external investment round* (31 Mar 2025) — https://www.isomorphiclabs.com/articles/isomorphic-labs-announces-600m-external-investment-round
- Insilico Medicine news — https://insilico.com/news

**Consortia and public programmes**
- Acceleration Consortium, University of Toronto — https://acceleration.utoronto.ca/
- Acceleration Consortium, *Join Consortium* — https://acceleration.utoronto.ca/join-consortium
- Acceleration Consortium, *FAQ* — https://acceleration.utoronto.ca/frequently-asked-questions
- European Commission, *Horizon Europe* — https://research-and-innovation.ec.europa.eu/funding/funding-opportunities/funding-programmes-and-open-calls/horizon-europe_en
- Anusandhan National Research Foundation (ANRF), India — https://anrfonline.in/

**Not reachable during this pass (re-check)**
- EU Industrial R&D Investment Scoreboard (JRC IRI) — https://iri.jrc.ec.europa.eu/scoreboard (302 → https://knowledge4policy.ec.europa.eu/economics-industrial-research-innovation-iri_en, which returns 403)
- Evonik Venture Capital — https://venturecapital.evonik.com/ (domain did not resolve)
- Leaps by Bayer — https://leaps.bayer.com/en/about (403)
- Lilly Catalyze360 — https://www.lillycatalyze360.com/ (redirects to consumer site)
- Shell GameChanger — https://www.shell.com/what-we-do/innovating-together/shell-gamechanger.html (404)
- Aramco Ventures — https://www.aramco.com/en/what-we-do/energy-innovation/aramco-ventures (timeout)
- Department of Pharmaceuticals, PRIP scheme — pharmaceuticals.gov.in (domain did not resolve)
