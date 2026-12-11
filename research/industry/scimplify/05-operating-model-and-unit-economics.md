# Scimplify: operating model and unit economics

Stream: operating model and unit economics (file prefix `opmodel-`). As of 2026-12-11.
Entity: Cocreate Global Technologies Pvt Ltd, CIN U21009KA2023PTC179006, incorporated 22 Sep 2023 (`sources/text/opmodel-tofler-cocreate.txt`; site footer `sources/text/opmodel-site-cmo.txt:343-344`).
Currency: INR crore = 10 million INR. Indian FY ends 31 March, so FY25 = Apr 2024 to Mar 2025.
FX used for conversions: ₹94.94 per USD. This is derived from Entrackr's July 2026 conversion "Rs 180.87 crore (approximately $19.05 Million)" (`sources/text/opmodel-entrackr-series-c-exclusive.txt`). It is a press conversion, not a market rate. Cross-check: the ECB reference rate was ₹95.16 per USD on 2026-10-14 and ₹92.78 on 2026-12-10 (`sources/api/corpfin-usd-inr-frankfurter.json`). At ₹95.16, $200M is about ₹1,903 crore rather than ₹1,899 crore, so no conclusion below changes. Earlier-period amounts were raised at different rates, so INR equivalents of older USD figures are approximate.
Labels: *company claim* means the company or its founders said it. *Third party* means press, an analyst, or a filings aggregator. *Derived* means my own arithmetic. `[UNVERIFIED]` means no source supports it.
Facts table: `data/operating-model-facts.csv` (60 rows). Job table: `data/job-postings.csv` (113 rows).

## Summary

- **It is a principal, not a marketplace.** Scimplify buys or tolls the product, invoices the customer itself, and takes responsibility for the order. Revenue is booked gross, as product revenue. The founders tried a buyer-seller marketplace first and dropped it: "Otherwise, you're simply a trader" (Forbes, 2025-03-12).
- **Its value-add is process development plus tech transfer into idle Indian plants.** About 70 scientists work in its own labs (company claim, TechCrunch 2026-10-14). The labs are at Hyderabad Genome Valley and Bengaluru Attibele (company site), plus an R&D site in Gujarat (founder, BusinessLine 2026-07-09). It also brings in outside CROs and labs. Production runs at 500+ partner plants, about 90% of them in India (company claim, TechCrunch and BusinessLine). The CMO page also says "our own plants sit alongside" the partner network, and job ads for factory finance and factory HR at Halol, Gujarat point the same way.
- **It carries inventory, credit and quality risk.** A finance job ad describes inventory held at warehouses **and at job workers' sites**, under GST job-work rules. That means Scimplify owns raw materials and work-in-progress at the partner plants. It runs accounts-receivable collections. It is also building NBFC supply-chain finance: vendor financing, dealer financing, factoring and bill discounting.
- **Working capital is debt-funded and growing fast.** The MCA charge register shows **₹509.3 crore of charges from 13 lenders**. Of that, ₹477 crore was created between Sep 2025 and Sep 2026. If fully drawn, that equals about 27% of the claimed run rate, or about 98 days of revenue (derived, upper bound).
- **Its economics look like those of a trading company, not a CDMO (derived inference).** FY25 total revenue was ₹204.3 crore (operating revenue ₹200 crore) and EBITDA was about −₹21 crore (−10.3%, derived from Inc42's estimate). By October 2026 a co-founder claims a run rate of about $200M and two months of positive EBITDA. For EBITDA to break even at that scale, the gross margin after materials, tolling and freight must be about **5 to 11% of revenue** (derived, assumptions stated in §6.3). For comparison, the three listed distributors earned 23.6 to 25.4% gross margin in FY2025, and three asset-owning Indian CDMOs earned 43 to 59% in FY26.
- **The AI layer today is mostly matching and coordination.** In late 2025 the company's own blog described AI route prediction as something its teams "envision adopting". The page was updated on 2026-10-13 and still says this. Of the $25M October 2026 round, $2M is earmarked for Scinode. None of the 113 open roles is for computational chemistry.

## 1. What is sold

| Offer line | What the customer buys | How Scimplify gets paid | Evidence |
|---|---|---|---|
| Contract and managed manufacturing (CMO) | Commercial supply of a specified molecule, "from gram-scale route work to hundreds of tonnes a month" | Product price. Scimplify is the seller of record | `sources/text/opmodel-site-cmo.txt:31-38`; Sacra `sources/text/opmodel-sacra-company-page.txt:179` |
| Contract research (CRO) and process development | Route scouting, process optimisation, analytical work, impurity profiling, regulatory documentation | Development fees, per Rupeia (third party). Fee structure not disclosed | `sources/text/opmodel-site-research.txt:40-56`; `sources/text/deals-rupeia-deep-report-2026-11-07.txt:100` |
| Catalogue sourcing (ATOMS) | Quote or sample for listed chemicals, with order tracking | Product margin | `sources/text/opmodel-site-atoms.txt:34-61`. Sitemaps list 2,778 pharma, 1,560 industrial and 842 agro SKU pages, crawled 2026-12-11 |
| Scinode for manufacturers and labs (supply side) | Matched projects, QA/QC upgrades, compliance support, logistics, "get paid promptly" | No subscription disclosed. Sacra says revenue is not a Scinode fee | `sources/text/opmodel-site-scinode-manufacturers.txt`; `sources/text/opmodel-site-manufacturers.txt:39-71` |
| Critical metals and recycling | Tungsten from scrap, rare-earth compounds, ferroalloys and ores | Product margin | TechCrunch `sources/text/opmodel-techcrunch-2026-10-14.txt:150`. The critical-metals sitemap lists 48 SKUs, including ferrochrome, ferrosilicon and manganese ore |
| Agro "integrated platform" | Intermediates, technicals, formulations and, per a trade-press piece, branded products | Product margin | `sources/text/corpfin-krishijagran-1000cr.txt` (KrishiJagran, 2026-04-02, promotional in tone); a CEO for agro chemicals was appointed (`sources/text/people-krishijagran-2025-11-agro-leadership.txt`) |

The mix is shifting. Energy, electronics and defence make up about 45 to 50% of revenue, up from under 15% a year earlier (company claim, TechCrunch 2026-10-14, `opmodel-techcrunch-2026-10-14.txt:148`). Three months earlier the same co-founder gave a different baseline: "nearly 40 per cent" of revenue, up from "less than 10 per cent of revenue six months ago" (BusinessLine 2026-07-09, `people-businessline-2026-07-09-doubling-revenue.txt:276,278`). The sector definitions differ slightly between the two interviews. Part of the critical-metals catalogue is commodity ferroalloys and ores. Those are probably low-margin trading lines, but this is an inference: no SKU-level revenue data is public.

## 2. How an order flows end to end

The company publishes a seven-stage, customer-gated CMO flow (`opmodel-site-cmo.txt:62-91`). The table below adds evidence from job postings and press.

| # | Stage | Who does it | What it implies | Evidence |
|---|---|---|---|---|
| 1 | Demand capture: RFQ, sample request, "send your requirement" under NDA | Business development teams (US BD managers in NJ, Boston, Atlanta, LA, Chicago, Florida, Texas), category and BU heads, the ATOMS catalogue | Sales-heavy organisation. 25 of 113 open roles are sales or BD, and 14 are category or BU heads | `data/job-postings.csv`; `opmodel-site-atoms.txt:46-53` |
| 2 | Feasibility, costing and quote | R&D programme management: "lead evaluation, technical coordination, costing, and quotation management" | The quote depends on a feasibility judgement made before any lab work | Keka job 92735 (`sources/api/opmodel-keka-active-jobs.json`) |
| 3 | Route design and process development | In-house labs (Hyderabad SCI, Bengaluru Attibele, Gujarat), plus external CROs and labs matched or bidding through Scinode | Know-how is created partly in-house and partly by network labs | `opmodel-site-research.txt:70-77`; SiliconAngle `opmodel-siliconangle-2026-10.txt:107`; ICN `opmodel-icn-salil-interview-2025-06.txt:106` |
| 4 | Manufacturer selection | Scinode scoring on "100+ parameters" (CMO page) or "200+ critical parameters" (ATOMS), then a technical, quality and compliance audit of the shortlisted site | The matching data is the claimed moat. The audit is human | `opmodel-site-cmo.txt:71`; `opmodel-site-atoms.txt:70`; QA blog `opmodel-blog-qa-qc.txt:64` |
| 5 | Tech transfer and pilot | Scimplify process engineers and production chemists on site at partner plants. One manager covers 3 to 4 CMO plants. Pilot validation, then pilot samples go to the customer | Labour-intensive. This is the critical-path step | Keka jobs 94717, 94716; `opmodel-site-scinode.txt` ("Senior process engineers embedded directly on-site") |
| 6 | Customer qualification and sign-off | Customer approves process, specification and documents | A development win does not guarantee commercial orders (Sacra) | `opmodel-site-cmo.txt:87`; `opmodel-sacra-company-page.txt:183` |
| 7 | Commercial manufacture | Partner plant runs the process, in at least some cases as a **job worker** on Scimplify-owned inputs (how often is not disclosed; 4 of 113 postings mention job work or toll manufacturing). Scimplify sourcing buys raw materials, including through a China sourcing operation | Scimplify holds raw material and work-in-progress inventory at partner sites | Keka job 74934; BusinessLine `people-businessline-2026-07-09-doubling-revenue.txt:279` |
| 8 | QC and release | Certificate of analysis (COA) on every batch. Scimplify QC does a "final round of stringent inspections, including batch testing" before shipment. A QC manager for critical metals and hydrometallurgy at Vadodara is being hired to "develop and strengthen testing capabilities using ICP-OES/ICP-MS, XRF" (whether the lab is operating is not stated) | Quality liability sits with Scimplify toward the customer | `opmodel-site-cmo.txt:91`; `opmodel-blog-qa-qc.txt:65`; Keka job 98702 |
| 9 | Logistics and trade compliance | EXIM team, dangerous-goods shipping, REACH/TSCA declarations, a US customs and logistics manager | Customers outside India are more than half of revenue (company claim, TechCrunch). A head of compliance and regulatory is being hired (job 94259) | Keka jobs 100091, 100089, 90240, 94259 |
| 10 | Payment | Customer pays Scimplify, with AR collections and ageing tracked. Scimplify pays plants, pitching "get paid promptly". Gaps are funded by bank lines and NBFC programmes | Scimplify finances the cash cycle | Keka jobs 95338, 74953; `opmodel-site-manufacturers.txt:71`; `sources/api/opmodel-tofler-charges.json` |

## 3. Who owns the chemistry and process know-how

- **Company claim: Scimplify develops the process and transfers it.** "Scimplify develops chemical manufacturing processes at its research facilities in Bengaluru and Hyderabad and then transfers them to partner factories" (TechCrunch, 2026-10-14, `opmodel-techcrunch-2026-10-14.txt:134`).
- **Some of the know-how comes from the network.** "Our R&D is not limited by our own lab infrastructure... we connect the right projects with the right scientific expertise" (Salil Srivastava, ICN, 2025-06-10, `opmodel-icn-salil-interview-2025-06.txt:106`). Labs onboarded through Scinode finish with a "Completion and handover of tech stack" step (`opmodel-site-labs.txt:135-136`).
- **The partner plant inevitably learns the process.** Tech transfer means process engineers verify batch configurations at the partner's site (`opmodel-site-scinode.txt`).
- **The contractual IP position is not public.** Scinode's researcher page promises "full IP protection" (`opmodel-site-scinode-researchers.txt:32`). The CSIR-IICT MoU speaks of "joint IP creation" (`deals-krishijagran-csir-iict-mou-2026-04-28.txt`). An EY partner quoted in Forbes India names "concerns around intellectual property protection" as a structural risk of these platforms (`people-forbesindia-2025-10-28-three-founders.txt:129`).
- **For pharma APIs, the regulatory file probably belongs to the plant.** The pharma brochure lists APIs with "DMF: Yes" and the plant's accreditation (WHO-GMP, USFDA, CEP) (`services-brochure-pharma-brochure.txt`). Who holds those DMFs is not stated. The likeliest reading is that the partner plants hold them, which would make this line closer to trading than to owned know-how `[UNVERIFIED]`.

**Assessment:** the know-how a customer sees is co-owned in practice. Scimplify owns the customer relationship, the cross-plant data and the tech-transfer team. The plant owns the equipment, the approvals and, after tech transfer, working knowledge of the process. That creates a standing disintermediation risk: the customer or the plant can deal directly once the process is qualified. This is this stream's inference. Sacra makes a related but narrower point: customers "can also contract directly with an established chemical manufacturer" instead of using Scimplify (`opmodel-sacra-company-page.txt:191`).

## 4. Who carries which risk

| Risk | Who carries it | Evidence | Confidence |
|---|---|---|---|
| Quality, toward the customer | **Scimplify**, which "takes full responsibility for customers' orders" | Forbes 2025-03-12 (`opmodel-forbes-prosser-2025-03-wayback.txt:775`); final QC release (`opmodel-blog-qa-qc.txt:65`) | High |
| Quality, toward the plant (recourse) | Not disclosed. Supplier-claim KPIs appear in sourcing roles ("reduction in claims") | Keka job 60675 | Low |
| Raw-material and WIP inventory | **Scimplify**, at least for job-work arrangements | Keka job 74934: "inventory reconciliation across warehouses & job workers... GST compliance for job work transactions". Rupeia (third party): "cash is tied up in inventory" (`deals-rupeia-deep-report-2026-11-07.txt:243`) | Medium-high |
| Customer credit | **Scimplify**: AR team, ageing, overdue follow-up. Partly shifted through dealer financing and factoring with NBFCs | Keka jobs 95338, 74953; category heads "manage... customer credit exposure" (job 93960) | High |
| Supplier credit and payment timing | Scimplify pays plants promptly as a recruitment pitch and runs vendor financing | `opmodel-site-manufacturers.txt:71`; Keka job 74953 | Medium |
| Capacity and capex | **Mostly the plants.** Scimplify claims "zero CAPEX" for customers, but says it has "own plants" and is hiring factory staff at Halol | `opmodel-site-cmo.txt:38,56`; Keka jobs 85988, 81685 | Medium |
| Regulatory filings (DMF, REACH registration) | Plants hold plant approvals and probably the DMFs `[UNVERIFIED]`. Scimplify does trade compliance, SDS, declarations, and is building a REACH/TSCA function | Keka jobs 94259, 100089 | Medium |
| Development risk (process fails to scale) | Shared. Scimplify absorbs lab and tech-transfer cost. Whether development fees cover it is undisclosed | Sacra `opmodel-sacra-company-page.txt:183,207` | Low |

## 5. Pricing model

- **There is no take rate.** Sacra (third party, October 2026) says revenue is "a chemical supply business with production costs, rather than a subscription fee for access to Scinode or a disclosed marketplace commission" (`opmodel-sacra-company-page.txt:179`).
- **The margin is a spread plus development fees.** Rupeia (third party, 2026-11-07): "Scimplify earns the spread between what the buyer pays and what the partner factory charges, plus development fees. Public sources give no margin" (`deals-rupeia-deep-report-2026-11-07.txt:100`).
- **Margin is managed through sourcing and logistics.** Sourcing roles are measured on "landed cost savings %, credit days improvement, freight cost reduction" (Keka job 60675). They evaluate options "through landed cost, logistics, duties, working capital" (jobs 94215, 92157, 93961). An export-pricing role does "landed costing & margin modeling" (job 98391). So pricing is cost-plus or market-referenced, built up from landed cost. Nothing suggests a fixed fee per project.
- **Contract structure is mostly unseen.** The contract-manufacturing head owns "pricing strategy, contract negotiations... long-term manufacturing engagements" (job 93206). International partner development owns structure "from LOI to signed manufacturing agreement" (job 86860). No public data shows how much revenue is under contract versus spot purchase orders.

## 6. Unit economics

### 6.1 Reported and claimed numbers

| Period | Metric | Value | Type | Source |
|---|---|---|---|---|
| FY24 (incorporated Sep 2023) | Revenue | ₹17.74 crore operating (Entrackr); ₹18.3 crore (Inc42 total revenue; also Tracxn via Forbes India) | Filings via aggregator | `opmodel-entrackr-series-c-exclusive.txt`; `opmodel-inc42-financials.txt` |
| FY25 | Revenue | ₹200 crore operating (Entrackr); ₹204.3 crore total (Inc42) | Filings via aggregator | same |
| FY25 | Total expenses | ₹229.7 crore | Inc42 | `opmodel-inc42-financials.txt` |
| FY25 | PAT | −₹25.4 crore (−12.4% margin) | Inc42 / Entrackr | same |
| FY25 | EBITDA | −₹21.1 crore (Inc42 estimate), which is **−10.3%** of revenue | Inc42; ratio derived | same |
| FY25 | Total assets | ₹424.7 crore, giving revenue/assets of 0.48x | Inc42; ratio derived | same |
| FY25 vs FY24 | Borrowings | +364% | Tofler | `opmodel-tofler-cocreate.txt:147` |
| Sep 2025 to Feb 2026 | "Running at breakeven for the last six months" at the operating level | Company claim | Entrepreneur India 2026-02-28 | `opmodel-entrepreneur-india-scaling.txt:94` |
| Mar 2026 | Run rate about $100M ("approximately Rs 800-900 crore") | Unnamed source | ET 2026-03-26 | `people-et-2026-03-26-talks-30-40m.txt:99` |
| Jul 2026 | "Profitable over the past four months" excluding R&D; ₹1,000 crore **cumulative** revenue since 2023 | Company claim | BusinessLine 2026-07-09 | `people-businessline-2026-07-09-doubling-revenue.txt:277,282` |
| Oct 2026 | Run rate about $200M (about ₹1,899 crore, derived), tripled YoY. US about $60M (30%). EBITDA-positive for two months. PAT-positive expected in October | Company claim | TechCrunch 2026-10-14 | `opmodel-techcrunch-2026-10-14.txt:144-146` |
| FY26 | Audited accounts | Not yet public. Entrackr in Jul 2026 said "yet to file" | — | `opmodel-entrackr-series-c-exclusive.txt` |

A run-rate claim is not revenue. The only filed years are FY24 (a part-year) and FY25, and even those are seen only through aggregators (Inc42, Entrackr, Tofler). FY26 revenue has not been reported. A rough interpolation of the claimed run rates gives about ₹500 to 700 crore (derived, `[UNVERIFIED]`). It assumes a run rate of about ₹630 crore in October 2025 ($200M ÷ 3, from the "tripled" claim), about ₹800 to 900 crore by March 2026 (ET), and roughly ₹300 to 400 crore in April 2025 (assumption). The March 2026 figure is an exit run rate, so FY26 revenue as a whole must be well below ₹900 crore if the claims hold. Treat any FY26 figure as `[UNVERIFIED]` until filings appear.

### 6.2 Margin and capital-intensity benchmarks

| Model | Company (period) | Gross margin | EBITDA or operating margin | Asset turnover | Working capital | Source |
|---|---|---|---|---|---|---|
| Chemical distribution | Brenntag (FY2025) | 25.3% | Operating margin 4.9% | 1.36x | €1,892.6m, **12.5% of sales** (derived) | `opmodel-benchmark-stockanalysis-etr-BNR-*.txt`; `market-brenntag-fy2025.txt:8` |
| Chemical distribution | IMCD (FY2025) | 25.4% (release: 25.0%) | Operating margin 8.2% | 1.01x | — | `opmodel-benchmark-stockanalysis-ams-IMCD-*.txt`; `market-imcd-fy2025.txt` |
| Chemical distribution | Azelis (FY2025) | 23.6% | Adj. EBITA 10.0% | — | **14.1% of revenue, 51 days** | `market-azelis-fy2025.txt:3-8` |
| Asset-owning CDMO and API (India) | Divi's (FY26) | 59.1% | EBITDA 32.6% | 0.57x | Inventory turnover 1.2x | `opmodel-benchmark-stockanalysis-nse-DIVISLAB-*.txt`; `market-cdmo-results-fy26.txt:5` |
| Asset-owning CSM | Anupam Rasayan (FY26) | 43.3% (FY25: 56.8%) | EBITDA about 23% (incl. other income) | 0.36x | Inventory turnover `[UNVERIFIED]`: the saved stockanalysis page has no value for it | `opmodel-benchmark-stockanalysis-nse-ANURAS-*.txt`; `market-cdmo-results-fy26.txt:3` |
| Asset-owning CDMO and API | Aarti Pharmalabs (FY26) | 51.4% | Operating margin 16.4% | 0.57x (FY25: 0.77x) | — | `opmodel-benchmark-stockanalysis-nse-AARTIPHARM-*.txt` |
| Asset-light B2B manufacturing | Zetwerk (FY26) | — | Adj. EBITDA 2.65%; manufacturing segment 6.03% | — | — | `market-zetwerk.txt:5,9` |
| Asset-light B2B construction-materials commerce | Infra.Market (FY25) | — | EBITDA 7.97%; expense/revenue 0.99 | — | — | Entrackr 2026-01-12, via `market-ofbusiness-infra-market.txt:6-7` |
| Asset-light B2B commerce with lending | OfBusiness (FY26) | — | Commerce EBITDA ₹769 crore on commerce revenue ₹19,056 crore, about 4.0% (derived). Group FY25 net margin 0.9% (Inc42) | — | — | Inc42 2026-10-30, via `market-ofbusiness-infra-market.txt:1-3`; `opmodel-peer-inc42-ofbusiness-financials.txt` |
| Managed-manufacturing peers | Atomgrid FY25 ₹26.2 crore, net −10.4%. Elchemy FY25 ₹37.3 crore, −6.0% (the same Inc42 page also gives a conflicting FY25 revenue of ₹44.1 crore and a ₹2.6 crore loss, `competitors-elchemy-inc42.txt`). Covvalent FY25 ₹49.1 crore, +0.5%. Mstack India FY24 ₹22.2 crore, −0.4% | — | — | — | — | `opmodel-peer-inc42-*.txt` (Inc42 Datalabs) |
| **Scimplify** | FY25 | **Not public** | EBITDA −10.3% (derived) | 0.48x (derived) | Charges of ₹509 crore by Sep 2026 | above |

**Reading.** Distributors live on gross margins in the mid-20s, with 12 to 14% of revenue in working capital and asset turnover above 1x. CDMOs that own their plants earn 43 to 59% gross margin, but turn their assets only 0.36 to 0.57x (FY26). Scimplify sells on CDMO-style value (route development, speed, tech transfer). On the data available, its margins look like trading margins (§6.3). Its capital intensity is also not distributor-light: the FY25 asset turnover is 0.48x, although cash from equity rounds may inflate the asset base (see open questions).

### 6.3 Implied gross margin at breakeven (derived, assumption-dependent)

This is the question: what gross margin (revenue minus materials, toll or conversion charges, freight and testing) makes EBITDA zero at the October 2026 run rate of about ₹1,899 crore?

Assumptions:

- **Headcount:** 340 (TechCrunch, Oct 2026) or 450+ (company job ads, Dec 2026). An earlier figure of 260 employees (Entrepreneur India fact sheet, Feb 2026, `opmodel-entrepreneur-india-scaling.txt:104`) suggests the payroll averaged over the year was lower.
- **Loaded cost per head:** ₹20 lakh or ₹30 lakh a year `[UNVERIFIED assumption]`. Anchors from salaries posted on Keka: Manager, Contract & External Manufacturing ₹14 to 20 lakh; Inventory Manager "10–20" with no unit (lakh is inferred); Factory HR ₹10 to 13 lakh; Contract Manufacturing Head ₹40 to 50 lakh.
- **Non-people operating cost** (offices in 5 countries, travel, audits, IT, marketing, non-payroll R&D): 50% of people cost `[UNVERIFIED assumption]`. The R&D budget of ₹25 to 30 crore a year (BusinessLine) mostly falls inside these buckets.

| Headcount | Loaded cost per head | People cost | Total opex | Breakeven gross margin |
|---|---|---|---|---|
| 340 | ₹20 lakh | ₹68 crore | ₹102 crore | **5.4%** |
| 340 | ₹30 lakh | ₹102 crore | ₹153 crore | **8.1%** |
| 450 | ₹20 lakh | ₹90 crore | ₹135 crore | **7.1%** |
| 450 | ₹30 lakh | ₹135 crore | ₹203 crore | **10.7%** |

All rows are derived. So if the claim of positive EBITDA is true, the blended gross margin is in the **high single digits to low double digits**. That is far below the 23.6 to 25.4% the three listed distributors earned in FY2025. One possible explanation, not evidenced by any source, is that Scimplify passes most of the value to the plants and the customer, or prices low to win share. A higher margin is possible only if the claimed EBITDA is well above zero or opex is larger than assumed.

**Interest cost.** If the ₹509 crore of charged facilities were fully drawn at 10 to 12% `[UNVERIFIED rate assumption]`, annual interest would be ₹51 to 61 crore, or about 2.7 to 3.2% of run-rate revenue (derived). PAT breakeven therefore needs EBITDA of roughly 3% or more. That fits the sequence of claims: EBITDA breakeven first, then a PAT-positive month expected in October 2026.

### 6.4 Working-capital cycle and how it is financed

- **What creates the cycle:**
  1. Raw materials are bought before production, including imports through the China sourcing operation.
  2. Inventory sits at job workers and warehouses (Keka job 74934).
  3. Partner plants are paid "promptly" (`opmodel-site-manufacturers.txt:71`).
  4. Customers buy on credit, and an AR team tracks collections, ageing and overdue invoices (job 95338). The posting does not say whether these are export or domestic receivables.
  5. Category heads manage "customer credit exposure... and working capital" (job 93960).
  6. "Working capital" appears in 11 of the 113 postings (`data/job-postings.csv`).
- **How it is financed:**
  - **Equity.** About $80M raised in total (company statement reported by TechCrunch and Entrackr, 2026-10-14). Inc42 Datalabs lists "$78.17 Mn+" (`opmodel-inc42-financials.txt`).
  - **Secured bank and NBFC lines.** The charge register lists RBL (₹92 crore across 2 charges), IDFC First (₹75 crore), Standard Chartered (₹50 crore), Unity SFB (₹50 crore), Kotak (₹45 crore), ICICI (₹43.8 crore), DBS (₹35 crore), Catalyst Trusteeship (₹30 crore; it is a debenture trustee, so this is probably NCDs `[UNVERIFIED inference]`), Northern Arc (₹25 crore), HSBC (₹21 crore), Axis (₹20 crore), InnoVen (₹15 crore, venture debt) and Equentia (₹7.5 crore). Total: **₹509.3 crore** (`sources/api/opmodel-tofler-charges.json`; Tofler, 2026-12-11).
  - **Supply-chain finance with NBFCs.** Vendor and dealer financing, bill discounting and factoring (job 74953). This moves part of the cycle onto partners' and customers' balance sheets.
- **Scale (derived):** the charges equal about 27% of run-rate revenue, or about 98 days if fully drawn. Charge amounts are sanctioned security, not drawn balances, and may include non-fund limits. Distributors run about 51 days of working capital (Azelis). Without the balance sheet, Scimplify's actual cash-conversion cycle cannot be computed.

### 6.5 Customer concentration and repeat business

- **Breadth (company claims):** more than 1,000 customers in more than 40 countries (Oct 2026). More than 100 global customers in the international order pipeline (Jul 2026). Customers outside India are more than half of revenue, against under 5% about 18 months earlier. The US is about 30%.
- **Named accounts:**
  - TDK, BASF and Hitachi (TechCrunch).
  - Henkel and Teknor Apex, which are both customers and investors. Teknor Apex will also be a US manufacturing partner (Entrackr 2026-10-14, `opmodel-entrackr-hitachi.txt`).
  - In India: Dr. Reddy's, Hetero, Coromandel and Godrej Agrovet (Entrepreneur India, `opmodel-entrepreneur-india-scaling.txt:107`).
- **Concentration, repeat share and contracted share are not disclosed.** "Repeat orders from global players" is the only repeat-business claim (ICN, 2025-06-10). With about $60M of US revenue and a handful of strategic accounts, top-10 concentration could be material, but that is `[UNVERIFIED]`.

## 7. The role of R&D and process chemistry

| Date | Stated R&D capacity | Source |
|---|---|---|
| 2023-12 | Seed plan: "adding labs in 3 more categories" | `opmodel-entrackr-seed-2023-12.txt` |
| 2025-02 | "R&D team of 30+ scientists" | `opmodel-blog-ideal-cdmo-partner.txt` |
| 2025-03 | "more than 50 scientists based in two labs" | `opmodel-forbes-prosser-2025-03-wayback.txt:771` |
| 2025-11 | "40+ distinguished scientific experts" at the Hyderabad SCI | `opmodel-blog-chemistry-needs-ai.txt:71` |
| 2026-07 | ₹25 to 30 crore a year on R&D across Bengaluru, Hyderabad and Gujarat; about ₹15 crore for a new Bengaluru lab; ₹30 to 40 crore planned next year | `people-businessline-2026-07-09-doubling-revenue.txt:280` |
| 2026-10 | About 70 scientists out of about 340 staff; "600+ scientists, CROs, and advisors" including the network | `opmodel-techcrunch-2026-10-14.txt:156`; `opmodel-site-home.txt:114,138` |

- **R&D intensity is at the top of the range for listed Indian chemical companies.** ₹25 to 30 crore (July 2026 claim) against a ₹1,899 crore run rate (October 2026 claim) is about 1.3 to 1.6% of revenue (derived; both inputs are company claims from different dates). Most listed Indian chemical companies spend 0.3 to 1.5%; UPL (2.95%) and PI Industries (2.91%) spend more (`industry/india-sector.md:13`).
- **The R&D is applied: route scouting, process optimisation, scale-up, impurity control.** The CRO page lists "impurity profiling" and analysis of "impurity profiles" in route design (`opmodel-site-research.txt:50,215`). Reaction pages cover hazardous chemistry: cyanation, Grignard, fluorination, hydrogenation (plants up to 60 KL at 25 kg and 180°C), Friedel-Crafts and Suzuki couplings (`opmodel-site-hydrogenation.txt:153`).
- **Speed is the product.** One flame-retardant job went from China export cut-off to scaled supply at a partner plant in about 3 months (Forbes India 2025-10-28, `people-forbesindia-2025-10-28-three-founders.txt:100`). Another delivered a semiconductor-chemical sample that passed the customer's process test in two months (Entrackr 2026-10-14).
- **No role covers computational chemistry, kinetics, calorimetry or process simulation.** The 113 active postings contain no mention of DFT, computational chemistry, retrosynthesis, kinetics, RC1/DSC calorimetry or Aspen. HAZOP and process safety appear only in two production-chemist roles. The R&D hiring is for bench chemists: Research Chemist Pharma, Agro and Polymer; Group Lead Agro; Principal Scientist Polymer (`data/job-postings.csv`).

### 7.1 Technical depth, documented pain and technical buyers (added 2026-12-11)

A gap-fill pass searched patents, publications, talks and the legal and quality record. Full evidence is in the addendum at the end of this file. In short:

- No patent or paper names Scimplify or Cocreate Global Technologies as applicant or affiliation.
- The named scientists hold generic-API and agro-intermediate process patents from earlier employers.
- No Scimplify-specific failure (batch rejection, recall, import alert, court case) was found in the sources that could be reached.

## 8. What "AI" does in the stack

- **What it is said to do now** (company claims):
  - Match projects to plants at the unit-operation level, using 100+ or 200+ parameters.
  - Run "specialized AI agents" for research, manufacturing and QC that "remember customer context" (TechCrunch).
  - Notify network labs of projects and take their bids (SiliconAngle).
  - Ingest batch analytics and compliance logs to flag drift (`opmodel-site-scinode.txt`).
  - Offer an R&D agent called "Scira" for "synthesis, patents, molecules, and literature" (`opmodel-site-scinode-researchers.txt:208`).
  - Track orders in real time through ATOMS.
- **What is aspirational:** "In R&D, our teams envision adopting AI to predict the Route of Synthesis (RoS)... reducing a week-long search to a few days" (blog, 2025-11-27, `opmodel-blog-chemistry-needs-ai.txt:72`). The same post says the tech team "is developing a 'suite of Agentic AI'" (`:74`). The post was updated on 2026-10-13, and the fetched current version still uses this wording. Founder, July 2026: "deploying AI to accelerate chemical synthesis and optimise manufacturing through sensor-driven process controls" (BusinessLine).
- **Investment signals:**
  - $2M of the $25M round goes to Scinode, against $7.5M for US expansion.
  - 4 of 113 open roles are tech or software, including an Engineering Lead who must have "at least 2 years working directly on AI/ML-driven products".
  - A marketing manager is tasked to "Translate AI capabilities and agentic workflows into tangible business value" (job 100071).
- **The company says humans decide.** "While AI supports the process by suggesting routes and risks, it's our on-ground team that makes the final decisions" (`opmodel-blog-chemistry-needs-ai.txt:75`).

**Assessment:** in this business, AI is a workflow and memory layer over a services operation. The economic engine is sourcing, tech-transfer labour and working capital. That matches Sacra's view that "an AI tool or a large factory directory alone does not complete that task" (`opmodel-sacra-company-page.txt:187`).

## 9. Bottlenecks and failure modes

| Bottleneck | Why it bites | Evidence |
|---|---|---|
| Tech transfer into SME plants | Each new plant brings different equipment, practices and quality systems. The tech-transfer team has to visit, and one manager covers only 3 to 4 plants | Open Magazine `opmodel-open-magazine-customer-investor.txt:134`; Keka job 94717 |
| Quality at scale | One failed batch threatens repeat orders, and Scimplify carries the liability | Sacra `opmodel-sacra-company-page.txt:205` |
| Partner compliance | 500+ plants (company claim) must hold PCB consents, hazardous-waste permits, PESO and similar approvals. A Head of Compliance & Regulatory is being hired (whether this is a new role or a replacement is not stated) | Keka job 94259 |
| Export regulatory (REACH, TSCA, dual-use, DG shipping) | Customers outside India are more than half of revenue (company claim), and critical metals add sanctions and dual-use exposure | Keka jobs 100089, 94259 |
| Working capital | Growth consumes cash. ₹477 crore of charges were created in the 12 months to Sep 2026 | `opmodel-tofler-charges.json` |
| Conversion from development to commercial supply | Development projects may never reach scale | Sacra `opmodel-sacra-company-page.txt:183` |
| Disintermediation and IP leakage | After qualification, the customer and plant can contract directly (this stream's inference). Sacra notes the related alternative that customers "can also contract directly with an established chemical manufacturer" | Sacra `opmodel-sacra-company-page.txt:191`; EY quote, Forbes India `people-forbesindia-2025-10-28-three-founders.txt:129` |
| Geographic concentration | About 90% of manufacturing is in India while customers outside India are more than half of revenue (company claims). Tariffs or local-content rules would hit hard | Sacra `opmodel-sacra-company-page.txt:209` |
| Thin margin under fixed overhead | A ~5 to 11% gross margin at breakeven (derived) leaves little room for one bad campaign or one lost key account | §6.3 |

## 10. What the job postings reveal (113 active roles, Keka, 2026-12-11)

| Function (classification by this stream) | Open roles | What it says about the model |
|---|---|---|
| Sales, BD, key accounts | 25 | Demand generation is the growth engine. 11 roles are US-based (7 "Sr. Business Development Manager" postings, jobs 87843 to 87857, and 4 New Jersey, Texas and California postings, jobs 71123 to 71160) |
| Manufacturing operations and tech transfer (CMO management, production chemists, partner development, metallurgy) | 15 | Labour-heavy supply-side execution |
| Category and BU heads (textile, dyes, oleo, biofuels, essential oils, water treatment, paper, oil and gas, F&F, critical metals) | 14 | Horizontal expansion into many specialty verticals at once, each with a P&L owner |
| R&D and process chemistry | 12 | Bench chemistry, project management and polymer R&D. No computational roles |
| Sourcing and procurement | 10 | Landed cost, credit days and margin are the KPIs. Scrap sourcing for rare earths |
| Logistics, EXIM, supply-chain operations | 7 | Export-heavy operations |
| Quality (QA/QC) | 6 | Pharma QC at Hyderabad; metals QC at Vadodara |
| Finance, treasury, working capital | 6 | AR, inventory at job workers, NBFC supply-chain finance, factory finance |
| Marketing and strategy | 6 | Manufacturer acquisition and Scinode adoption marketing |
| Regulatory and trade compliance | 5 | REACH, TSCA, dual-use; a function being built |
| Tech and software | 4 | A small engineering team |
| Admin and HR | 3 | Includes Factory HR at Halol |

Source: `data/job-postings.csv`, built from `sources/api/opmodel-keka-active-jobs.json`. The "operating_model_signals" column flags postings that mention working capital (11), P&L or gross margin (21), USFDA or GMP (11), job work or toll manufacturing (4), and NBFC or supply-chain finance (3).

## Leads not confirmed

- `[UNVERIFIED]` **Owned or leased plant at Halol, Gujarat.** Inferred only from Factory Finance (job 85988) and Factory HR under an "Agro Chemical" department (job 81685), together with "our own plants" on the CMO page. No press report or filing was found. Searches for a Halol acquisition returned nothing about Scimplify.
- `[UNVERIFIED]` **DMF holders** for APIs listed in the pharma brochure. Presumed to be the partner plants.
- `[UNVERIFIED]` **FY26 revenue.** A range of about ₹500 to 700 crore is only an inference from run-rate claims (§6.1). An earlier draft gave ₹600 to 900 crore, but ₹900 crore is the March 2026 exit run rate and cannot be the full-year figure. The KrishiJagran "₹1,000 crore revenue" headline (2026-04-02) conflicts with BusinessLine's "₹1,000 crore in cumulative revenue since 2023" (2026-07-09). The cumulative reading is more plausible.
- `[UNVERIFIED]` **Whether the Series B cash was on the 31 March 2025 balance sheet.** The Series B was announced on 2025-03-12, but Entrackr (Jul 2026) calls it the "Series B round led by Accel in August 2025". The answer changes how to read the FY25 total assets of ₹424.7 crore.
- `[UNVERIFIED]` **Hersh Manek's role.** One job ad (94078) names him a co-founder running "Global Supply, Critical Metals, Quality and our new-metals bets". Entrackr and Open Magazine (Oct 2026) list him as a co-founder; earlier press lists three founders.

## What this teaches about the business model

1. **"Asset-light managed manufacturing" is a principal trading business with an R&D front end.** Revenue is gross product revenue, and the margin is a spread. Value comes from turning a specification into qualified supply quickly, and the company is paid for that through the product price, not a fee.
2. **The marketplace version did not work for Scimplify.** Buyers want one accountable counterparty for quality, documentation and continuity, and the founders say so directly (Forbes, 2025-03-12). The peer evidence is mixed. Sacra says Atomgrid, Mstack and Distil "also combine research with external manufacturing capacity" (`opmodel-sacra-company-page.txt:187`). Elchemy still described itself as a "tech-powered marketplace and distribution platform" in November 2024 (`competitors-elchemy-inc42.txt`). Whether each peer books revenue as principal is `[UNVERIFIED]`.
3. **Margins are thin, and working capital is the binding constraint.** Implied gross margin at breakeven is about 5 to 11% (derived). Listed distributors earn about 24 to 25% gross margin (23.6 to 25.4%, FY2025) with about 12 to 14% of revenue in working capital, and asset-owning CDMOs earn 43 to 59%. So growth has to be financed with bank and NBFC lines (₹509 crore of charges) and with NBFC programmes that push the cycle onto partners and customers. Thin margins plus financed inventory and receivables is the classic failure mode: a bad batch or a slow payer wipes out months of spread.
4. **The moat is execution data and tech-transfer people, not software.** The durable assets are knowing which route works in which plant, a qualified partner base, and customer qualifications. Scinode codifies that knowledge. It does not replace the people.
5. **The model appears to be vertically integrating (a hypothesis on margins, not a finding).** Scimplify has its own R&D labs, claims "own plants", is hiring factory staff at Halol and a metals QC manager at Vadodara, and is building an integrated agro platform aiming at branded products (trade-press claim). The likely motive is better margins as it takes on more of the value chain, but no Scimplify margin data shows this `[UNVERIFIED]`. A peer states the logic: OfBusiness says "Trading brings scale, manufacturing helps improve margins" (Inc42, 2026-10-30, `market-ofbusiness-infra-market.txt:5`).
6. **Founder pedigree is consistent with the playbook (interpretation).** Srivastava "launched and scaled a chemicals vertical at Zetwerk", Santhosh worked at OfBusiness (and Bizongo per Sacra), and Dhingra was at Zetwerk (`people-forbesindia-2025-10-28-three-founders.txt:71-75`; `opmodel-sacra-company-page.txt:165`). Those companies run B2B commerce with financed working capital and category heads. Scimplify appears to apply that playbook to specialty chemistry, adding a lab and a tech-transfer team.

## Relevance to DeepRealm

**Customer: plausible, small, specific.**

- **The pain matches.** Scimplify's R&D runs route scouting and impurity profiling under 2 to 6 month timelines. It then hands processes to SME plants that have "limited R&D capability" (ICN). A by-product or side reaction found at the plant shows up as a failed campaign, stuck inventory at a job worker, and a quality claim, all on Scimplify's balance sheet. That is exactly the pain in `synthesis/06-first-deal.md` (by-product triage for agrochemical and API process R&D).
- **The budget fits.** R&D spend is ₹25 to 30 crore a year. A ₹3 to 6 lakh triage engagement is about 0.1 to 0.24% of that (derived: ₹3 lakh ÷ ₹30 crore = 0.10%; ₹6 lakh ÷ ₹25 crore = 0.24%).
- **There is no in-house competitor.** None of the 113 open roles is computational. The AI roadmap is aimed at route search and matching, not barriers or kinetics.
- **The buyers are reachable.** VP R&D Dr Ramasubramanian Shanmuganathan (`opmodel-site-research.txt:66-67`) and the agro leadership (CEO Agro Chemicals Sudheer Kumar, `people-krishijagran-2025-11-agro-leadership.txt:212`; Dr Prem Kumar, who co-led Scimplify's team at the CSIR-IICT meet, `deals-krishijagran-csir-iict-mou-2026-04-28.txt:17`) are public. The agro push (Halol, the CSIR-IICT MoU) overlaps DeepRealm's chosen segment.
- **Against it:** margins are thin, the culture is speed-first, and growth is moving toward metals and hydrometallurgy, where molecular transition-state work matters less.

**Channel: real but low-margin.**

- Scinode's researcher network accepts external CROs and labs, which "compete for contracts by placing bids" (SiliconAngle). DeepRealm could list as a computational CRO and see matched projects. Bid-based pricing and unclear IP terms argue against relying on it.
- The stronger channel play would be a referral or white-label deal. Scimplify would offer "pre-tech-transfer impurity triage" to its 500+ partner plants and customers.

**Partner: possible.** Scinode wants route and risk prediction (Scira) and has a $2M budget. Physics-based barrier and side-reaction estimates are a differentiator Scimplify cannot easily hire for. The risk is the usual platform one: Scimplify would want to own the interface and the data.

**Competitor: no.** It sells product, not computation.

**Model to copy: no, though there are lessons.** DeepRealm should not copy the principal trading model; it is working-capital-heavy and thin-margin. Two lessons do transfer:
- Customers pay for accountability for an outcome, not for access to a tool.
- Speed claims have to be backed by people on site.

## Open questions

1. What were the FY25 cost of goods sold, gross margin, receivables, inventory and payables? (These sit in MCA filings behind Tofler Pro and TheKredible.)
2. When will FY26 accounts be filed, and does FY26 revenue reconcile with the $100M (Mar 2026) and $200M (Oct 2026) run-rate claims?
3. How much of the ₹509 crore of charges is drawn, and at what cost? How much of the cycle has moved onto NBFC programmes?
4. Which plants does Scimplify own or lease (Halol? Gujarat R&D?), and what share of volume goes through them versus job work versus outright purchase?
5. Who owns process IP under the customer contracts and plant contracts? Are there non-circumvention clauses?
6. What share of revenue is under multi-year supply agreements, and how concentrated are the top 10 customers?
7. What share of the "energy, electronics, defence" revenue is commodity ferroalloys and ore trading versus engineered materials?
8. What are the batch failure and rejection rates at partner plants, and who pays for failed campaigns?

## Gaps

- **Search budget.** The session's web-search budget ran out partway through this stream. LinkedIn, Naukri and Instahyre postings, YourStory, The Ken, The Morning Context and ET Prime were not searched. The job analysis relies on the company's own Keka feed (113 roles).
- **Blocked sources.**
  - PlasticsToday's Scinode interview returned HTTP 403 and has no Wayback copy.
  - Sacra "chat" pages are rendered in JavaScript and returned no content.
  - Tofler and TheKredible line items are paywalled.
  - FAQ answers on the manufacturer and lab pages, such as "How do I receive payment?", are not in the server HTML.
- **No transcripts.** No YouTube or podcast transcripts were retrieved, including the "Molecule Makers" webinar series on the company's YouTube channel.
- **No gross margin anywhere.** No source discloses gross margin, take rate, receivable days or inventory days. Section 6.3 is an assumption-driven bound, not a measurement. Tofler's free key-metrics table shows an unlabelled figure "Gross Margin ... 0.98" next to "Operating Margin -0.06" and "Net Profit Margin -1.74" (`opmodel-tofler-cocreate.txt:143-155`). These do not match Inc42's −12.4% net margin when read as levels, so they look like year-on-year changes. They are not used here.
- **Sacra is not independent corroboration.** Sacra's October 2026 figures ($200M run rate, 1,000+ customers, two EBITDA-positive months, 90% India manufacturing) restate the company's TechCrunch interview (`opmodel-sacra-company-page.txt:153-161,201`). Its value here is its interpretation, not its numbers.
- **Headcount conflicts.** Sources give 260 (Entrepreneur India fact sheet, Feb 2026), 340 (TechCrunch, Oct 2026), 450+ (job ads, Dec 2026) and 426 (Inc42, Dec 2026). The same Feb 2026 fact sheet gives "$54Million raised in total", which differs from Forbes India's $53.1M (Oct 2025).
- **Founding-date conflicts.** Sources give 2022 (Inc42), "September 2023" (Forbes and Forbes India) and an incorporation date of 22 Sep 2023 (Tofler). These are left to the corporate stream.

## Sources

Fetched 2026-12-11 unless noted. Local paths are relative to `research/industry/scimplify/`.

**Company: website and careers portal**

- https://www.scimplify.com/ → `sources/text/opmodel-site-home.txt`
- https://www.scimplify.com/cmo → `sources/text/opmodel-site-cmo.txt`
- https://www.scimplify.com/research → `sources/text/opmodel-site-research.txt`
- https://www.scimplify.com/labs → `sources/text/opmodel-site-labs.txt`
- https://www.scimplify.com/manufacturers → `sources/text/opmodel-site-manufacturers.txt`
- https://www.scimplify.com/atoms → `sources/text/opmodel-site-atoms.txt`
- https://www.scimplify.com/about-us → `sources/text/opmodel-site-about-us.txt`
- https://www.scimplify.com/scinode → `sources/text/opmodel-site-scinode.txt`
- https://www.scimplify.com/scinode/manufacturers → `sources/text/opmodel-site-scinode-manufacturers.txt`
- https://www.scimplify.com/scinode/researchers → `sources/text/opmodel-site-scinode-researchers.txt`
- https://www.scimplify.com/hydrogenation → `sources/text/opmodel-site-hydrogenation.txt`
- https://www.scimplify.com/contact-us → `sources/text/opmodel-site-contact-us.txt`
- https://www.scimplify.com/careers → `sources/text/opmodel-site-careers.txt`
- https://www.scimplify.com/termsofuse, /esg, /brochures → `sources/text/opmodel-site-termsofuse.txt`, `opmodel-site-esg.txt`, `opmodel-site-brochures.txt`
- Sitemaps (product counts): https://www.scimplify.com/sitemap.xml and https://www.scimplify.com/sitemap/products-*.xml
- Blogs:
  - https://www.scimplify.com/blogs/chemistry-needs-ai-but-ai-alone-is-not-enough (dated 2025-11-27) → `sources/text/opmodel-blog-chemistry-needs-ai.txt`
  - https://www.scimplify.com/blogs/tech-transfer-2025 (2025-09-15) → `sources/text/opmodel-blog-tech-transfer-2025.txt`
  - https://www.scimplify.com/blogs/why-scimplify-is-your-ideal-cdmo-partner (2025-02-13) → `sources/text/opmodel-blog-ideal-cdmo-partner.txt`
  - https://www.scimplify.com/blogs/quality-first-importance-of-qa-qc-in-chemical-manufacturing (2025-02-21) → `sources/text/opmodel-blog-qa-qc.txt`
- Keka careers API (113 active jobs): https://scimplify.keka.com/careers/api/embedjobs/default/active/6e7d7968-e438-49d0-ac71-9f0487fd4395 → `sources/api/opmodel-keka-active-jobs.json`
- Pharma brochure (fetched by another stream): `sources/text/services-brochure-pharma-brochure.txt`

**Founder interviews and press**

- TechCrunch, Jagmeet Singh, 2026-10-14: https://techcrunch.com/2026/10/14/scimplify-raises-25m-to-challenge-chinas-grip-on-critical-materials-with-ai/ → `sources/text/opmodel-techcrunch-2026-10-14.txt`
- Forbes, David Prosser, 2025-03-12 (via Wayback 20261117015647): https://www.forbes.com/sites/davidprosser/2025/03/12/why-scimplify-thinks-the-world-needs-a-new-chemicals-supplier/ → `sources/text/opmodel-forbes-prosser-2025-03-wayback.txt`
- Forbes Argentina (Spanish version of the same piece): https://www.forbesargentina.com/negocios/esta-empresa-india-quiere-revolucionar-suministro-productos-quimicos-proyecta-facturar-us-100-millones-n69161 → `sources/text/opmodel-forbes-argentina-2025.txt`
- Indian Chemical News, interview with Salil Srivastava, 2025-06-10: https://www.indianchemicalnews.com/interviews/our-ambition-is-to-take-molecules-from-india-to-the-world-495 → `sources/text/opmodel-icn-salil-interview-2025-06.txt`
- Entrepreneur India, 2026-02-28: https://india.entrepreneur.com/entrepreneurs/chemistry-of-systematic-scaling → `sources/text/opmodel-entrepreneur-india-scaling.txt`
- SiliconAngle, 2026-10-14: https://siliconangle.com/2026/10/14/chemical-sourcing-startup-scimplify-closes-25m-investment/ → `sources/text/opmodel-siliconangle-2026-10.txt`
- Chemical Weekly, Series B (2025-03): https://www.chemicalweekly.com/news/sharednews/article/1276 → `sources/text/opmodel-chemicalweekly-1276.txt`
- Open Magazine, 2026-10: https://openthemagazine.com/business/customers-buy-in-can-scimplify-make-the-chemistry-pay → `sources/text/opmodel-open-magazine-customer-investor.txt`
- Fetched by other streams and cited here:
  - BusinessLine, 2026-07-09: https://www.thehindubusinessline.com/companies/scimplify-bets-on-ai-semiconductors-and-defence-chemicals-as-new-growth-engines-targets-doubling-revenue/article71202699.ece → `sources/text/people-businessline-2026-07-09-doubling-revenue.txt`
  - Economic Times, 2026-03-26: https://economictimes.indiatimes.com/tech/funding/manufacturing-startup-scimplify-in-talks-to-raise-30-40-million-from-hitachi-ventures-others/articleshow/129826083.cms → `sources/text/people-et-2026-03-26-talks-30-40m.txt`
  - Forbes India, 2025-10-28: https://www.forbesindia.com/article/enterprise/startups/how-three-founders-built-scimplify-to-fill-indias-chemical-supply-gap/2988300/1 → `sources/text/people-forbesindia-2025-10-28-three-founders.txt`
  - KrishiJagran, 2026-04-02: https://krishijagran.com/news/scimplify-crosses-1000-crore-revenue-strengthens-its-position-as-a-fast-growing-integrated-chemical-player/ → `sources/text/corpfin-krishijagran-1000cr.txt`
  - KrishiJagran, CSIR-IICT MoU: https://krishijagran.com/news/scimplify-and-csir-iict-partner-to-accelerate-agrochemical-innovation/ → `sources/text/deals-krishijagran-csir-iict-mou-2026-04-28.txt`
  - KrishiJagran, agro leadership: https://krishijagran.com/news/scimplify-announces-new-agro-business-leadership-structure-sudheer-kumar-appointed-ceo-agro-chemicals → `sources/text/people-krishijagran-2025-11-agro-leadership.txt`

**Funding press (Entrackr, Ascendants, TradingView)**

- Entrackr:
  - Series C exclusive, 2026-07: https://entrackr.com/exclusive/exclusive-scimplify-set-to-raise-rs-181-cr-at-over-2x-valuation-jump-12170648 → `sources/text/opmodel-entrackr-series-c-exclusive.txt`
  - Hitachi round, 2026-10-14: https://entrackr.com/news/scimplify-raises-25-mn-in-strategic-round-led-by-hitachi-ventures-12676144 → `sources/text/opmodel-entrackr-hitachi.txt`
  - Series A (2024-08), Series B (2025-03) and seed (2023-12) → `sources/text/opmodel-entrackr-series-a-2024-08.txt`, `opmodel-entrackr-series-b-2025-03.txt`, `opmodel-entrackr-seed-2023-12.txt`
- Ascendants, Series C: https://ascendants.in/business-stories/scimplify-raise-rs-181-crore-hitachi-ventures-series-c/ → `sources/text/opmodel-ascendants-series-c.txt`
- TradingView (Mint wire), 2026-10-14 → `sources/text/opmodel-tradingview-moodys-hitachi.txt`

**Analysts and filings aggregators (third party)**

- Sacra company page (Oct 2026 figures): https://sacra.com/c/scimplify/ → `sources/text/opmodel-sacra-company-page.txt`
- Rupeia Deep Report 03, 2026-11-07: https://www.rupeia.com/aif/independent-report/rupeia-deep-report-03-scimplify → `sources/text/deals-rupeia-deep-report-2026-11-07.txt`
- Inc42 Datalabs, Scimplify financials: https://inc42.com/company/scimplify/financials/ → `sources/text/opmodel-inc42-financials.txt`; company page → `sources/text/opmodel-inc42-company.txt`
- Tofler, Cocreate Global Technologies: https://www.tofler.in/cocreate-global-technologies-private-limited/company/U21009KA2023PTC179006 → `sources/text/opmodel-tofler-cocreate.txt`; charge register → `sources/api/opmodel-tofler-charges.json`
- Glassdoor overview (another stream) → `sources/text/people-glassdoor-scimplify-overview.txt`

**Benchmarks**

- stockanalysis.com income statements and ratios for Brenntag (etr/BNR), IMCD (ams/IMCD), Divi's (nse/DIVISLAB), Anupam Rasayan (nse/ANURAS) and Aarti Pharmalabs (nse/AARTIPHARM): https://stockanalysis.com/quote/{ticker}/financials/ and /financials/ratios/ → `sources/text/opmodel-benchmark-stockanalysis-*.txt`
- Inc42 Datalabs peers: https://inc42.com/company/{atomgrid,elchemy,covvalent,mstack,ofbusiness}/financials/ → `sources/text/opmodel-peer-inc42-*-financials.txt`
- Market-stream compilations (re-cited): `sources/text/market-brenntag-fy2025.txt`, `market-imcd-fy2025.txt`, `market-azelis-fy2025.txt`, `market-cdmo-results-fy26.txt`, `market-zetwerk.txt`, `market-ofbusiness-infra-market.txt`
- DeepRealm corpus: `research/industry/india-sector.md:13` (R&D intensity of Indian chemical companies); `research/synthesis/06-first-deal.md` (by-product triage offer)

## Verification log

Adversarial fact-check, 2026-12-11. Each claim was re-checked against the cited local file (grep or line read). The Scimplify sitemap index was re-fetched live. No new research was added.

### Confirmed as written

| # | Claim | Checked against | Result |
|---|---|---|---|
| 1 | CIN U21009KA2023PTC179006, incorporated 22 Sep 2023 | `opmodel-tofler-cocreate.txt:80,1047`. The CIN appears in the site footer (`opmodel-site-cmo.txt:343-344`), not at the originally cited `opmodel-site-home.txt:75-76` | Confirmed. The footer citation was corrected in the header |
| 2 | FX ₹94.94/USD | Entrackr: ₹180.87 crore ≈ $19.05M → 94.94 | Arithmetic correct. ECB cross-check added |
| 3 | FY25 revenue ₹204.3 crore total, ₹200 crore operating; expenses ₹229.7 crore; PAT −₹25.4 crore; EBITDA −₹21.1 crore (Inc42 estimate); assets ₹424.7 crore; FY24 ₹17.74 crore / ₹18.3 crore | `opmodel-inc42-financials.txt`; `opmodel-entrackr-series-c-exclusive.txt` | Confirmed. All figures are aggregator readings of filings, not audited statements seen directly |
| 4 | Derived ratios −10.3%, −12.4%, 0.48x | Recomputed | Correct |
| 5 | Charges ₹509.3 crore, 14 charges, 13 lenders; ₹477.3 crore created Sep 2025 to Sep 2026; per-lender amounts | `sources/api/opmodel-tofler-charges.json`; `opmodel-tofler-cocreate.txt:723-900` | Sum recomputed: 509.3 and 477.3. Correct |
| 6 | Borrowings +364% (FY25 vs FY24) | `opmodel-tofler-cocreate.txt:147` | Confirmed (364.45%) |
| 7 | $200M run rate, US ~$60M (30%), 1,000+ customers, 40+ countries, EBITDA-positive two months, PAT-positive expected in October, 45 to 50% energy, electronics and defence, $7.5M US and $2M Scinode, ~340 staff, ~70 scientists, 500+ facilities, ~90% India, $80M total equity | `opmodel-techcrunch-2026-10-14.txt:130-156` | Confirmed verbatim. All are company claims |
| 8 | ₹1,899 crore, 27%, 98 days, interest ₹51 to 61 crore (2.7 to 3.2%) | Recomputed | Correct (derived) |
| 9 | §6.3 breakeven table (5.4 / 8.1 / 7.1 / 10.7%) | Recomputed | Correct (derived, assumption-dependent) |
| 10 | "Otherwise, you're simply a trader"; "takes full responsibility for customers' orders"; "more than 50 scientists based in two labs" | `opmodel-forbes-prosser-2025-03-wayback.txt:771,775` | Verbatim |
| 11 | BusinessLine: ₹1,000 crore **cumulative**; profitable ex-R&D for four months; ₹25 to 30 crore R&D; ₹15 crore lab; China sourcing operation; 100+ global customers in pipeline | `people-businessline-2026-07-09-doubling-revenue.txt:277-282` | Confirmed |
| 12 | ET: ~$100M run rate "approximately Rs 800-900 crore", unnamed source | `people-et-2026-03-26-talks-30-40m.txt:99` | Confirmed. ET's INR conversion understates it at ~₹94/USD (≈₹940 crore) |
| 13 | Entrepreneur India: "breakeven for the last six months"; clients Dr. Reddy's, Hetero, Coromandel, Godrej Agrovet | `opmodel-entrepreneur-india-scaling.txt:94,107` | Confirmed |
| 14 | Henkel and Teknor Apex are customers and investors; Teknor Apex is a US manufacturing partner; semiconductor sample in two months; four co-founders incl. Hersh Manek | `opmodel-entrackr-hitachi.txt:71-77`; `opmodel-open-magazine-customer-investor.txt:124`; Keka job 94078 | Confirmed |
| 15 | Series B announced 2025-03-12 vs Entrackr Jul 2026 "August 2025" | `opmodel-entrackr-series-b-2025-03.txt:62`; Series C exclusive | Conflict is real. Entrackr contradicts its own March 2025 report |
| 16 | Founders from Zetwerk and OfBusiness | Forbes India `:71-75`; Sacra `:165` | Confirmed. Lesson 6 now cites them and is labelled interpretation |
| 17 | Keka quotes for jobs 74934, 74953, 94717, 93960, 60675, 94215/92157/93961, 98391, 93206, 86860, 92735, 95338, 94259, 100071, 89017 ("450+", "AI/ML-driven") | `sources/api/opmodel-keka-active-jobs.json` (113 jobs) | All verbatim. Salaries match `salaryRange` |
| 18 | Function counts 25/15/14/12/10/7/6/6/6/5/4/3 = 113; signal counts 11/21/11/4/3; "working capital" in 11 postings | `data/job-postings.csv`; JSON regex | Confirmed |
| 19 | No DFT, computational, retrosynthesis, kinetics, calorimetry or Aspen in any posting; HAZOP in 2 | JSON regex | Confirmed ("DSC" hits are substrings of "landscape") |
| 20 | Distributor benchmarks: Brenntag GM 25.26%, op 4.94%, turnover 1.36; IMCD 25.38%, 8.20%, 1.01; Azelis 23.6%, 14.1%, 51 days; Brenntag WC 12.5% | stockanalysis files; `market-*-fy2025.txt` | Confirmed |
| 21 | Divi's GM 59.06%, EBITDA 32.6%, turnover 0.57, inventory turnover 1.20; Anupam GM 43.28% (FY25 56.83%), turnover 0.36, EBITDA 23% | stockanalysis files; `market-pl-divis-q4fy26.txt:60`; `market-cdmo-results-fy26.txt:3` | Confirmed |
| 22 | Zetwerk FY26 adj. EBITDA 2.65%, manufacturing 6.03% | `market-zetwerk.txt` | Confirmed |
| 23 | Peer Inc42 numbers: Atomgrid, Covvalent, Mstack | `opmodel-peer-inc42-*.txt` | Confirmed |
| 24 | Sitemap SKU counts 2,778 / 1,560 / 842 / 48 | `services-sitemap-product-url-counts.txt` (product sitemap lastmod 2026-01-28). Sitemap index re-fetched live 2026-12-11; `/sitemap/products-*.xml` pattern confirmed (HTTP 200) | Confirmed |
| 25 | Site quotes: "own plants sit alongside", "Zero CAPEX", 100+ / 200+ parameters, "Get paid promptly", "Senior process engineers embedded directly on-site", "full IP protection", Scira, 600+ scientists, 60 KL hydrogenation, VP R&D | `opmodel-site-*.txt` | Verbatim |
| 26 | Rupeia "spread ... plus development fees"; "cash is tied up in inventory" | `deals-rupeia-deep-report-2026-11-07.txt:100,243` | Verbatim |
| 27 | Indian chemicals R&D intensity 0.3 to 1.5% | `industry/india-sector.md:13` | Confirmed, but the same line lists UPL 2.95% and PI 2.91% (see changes) |
| 28 | All local files cited in this dossier exist | Scripted existence check | All present |

### Corrected

| # | Original | Problem | Change |
|---|---|---|---|
| C1 | §6.2: "OfBusiness (FY25) — EBITDA 7.97%; expense/revenue 0.99" | **Wrong company.** In `market-ofbusiness-infra-market.txt:6-7` these figures are Infra.Market's FY25 (Entrackr 2026-01-12), not OfBusiness's | Row relabelled Infra.Market. Added an OfBusiness FY26 row: commerce EBITDA ₹769 crore ÷ ₹19,056 crore ≈ 4.0% (derived). CSV OM55 fixed |
| C2 | Aarti Pharmalabs (FY26) asset turnover 0.77x | The stockanalysis ratios row reads "– / 0.57 / 0.77 …" (Current, FY26, FY25). 0.77 is FY25 | Now 0.57x (FY25 0.77x). CDMO turnover range changed from "0.3 to 0.8x" to "0.36 to 0.57x". CSV OM54 fixed |
| C3 | Anupam Rasayan inventory turnover 0.83x | No value in the saved source (`opmodel-benchmark-stockanalysis-nse-ANURAS-ratios.txt` ends at an empty "Inventory Turnover" row). Not found in any other file | Marked `[UNVERIFIED]` |
| C4 | "12 roles are US-based" (sales) | The JSON `jobLocations` shows 11 US sales postings | Changed to 11, with job IDs |
| C5 | FY26 revenue "₹600 to 900 crore" | ₹800 to 900 crore is the **March 2026 exit** run rate (ET), so it cannot be the full-year average | Replaced with a stated-assumption interpolation of ~₹500 to 700 crore, still `[UNVERIFIED]` |
| C6 | Lesson 2: "every peer (Mstack, Atomgrid, Elchemy) has converged on the same principal model" | Unsupported. Elchemy describes itself as a "marketplace and distribution platform" (`competitors-elchemy-inc42.txt`). Sacra names Atomgrid, Mstack and Distil only as combining research with external manufacturing | Rewritten. Principal status of peers is `[UNVERIFIED]` |
| C7 | Lesson 5: "margins improve as the company … vertically integrates" | No Scimplify margin data supports this | Reframed as a hypothesis `[UNVERIFIED]`, citing the OfBusiness quote as peer logic only |
| C8 | §3 and §9: "Sacra makes the same point" on post-qualification disintermediation | Sacra `:191` says customers can contract directly with an established manufacturer *instead of* using Scimplify. That is a related point, not the same one | Wording narrowed. The disintermediation reading is labelled this stream's inference |
| C9 | "Exports are more than half of revenue" (§2, §9 twice) | TechCrunch says "customers outside India collectively contribute more than half of its revenue". That is not the same as exports (Scimplify has US and Japan entities) | Changed to "customers outside India" and labelled as a company claim |
| C10 | "In-house QC labs exist for metals (ICP-MS, XRF)" | Job 98702 hires a manager to "develop and strengthen testing capabilities". It does not show an operating lab | Reworded |
| C11 | Commercial manufacture "often as a job worker" | Only 4 of 113 postings mention job work. Frequency is undisclosed | Changed to "in at least some cases" |
| C12 | "A dedicated head role is being created only now" (compliance) | The posting does not say whether the role is new | Reworded |
| C13 | "Exports go out on credit terms … (job 95338)" | The AR posting (Gurugram) does not mention exports | Reworded |
| C14 | Summary and §6.3: distributors "24 to 25%" | Azelis is 23.6% | Changed to 23.6 to 25.4% (FY2025) |
| C15 | "R&D intensity is high for Indian chemicals" (1.3 to 1.6%) | The cited line shows UPL at 2.95% and PI at 2.91%. The ratio also divides a July claim by an October claim | Changed to "top of the range for listed Indian chemical companies", with both caveats |
| C16 | Budget fit "0.1 to 0.2%" | ₹6 lakh ÷ ₹25 crore = 0.24% | Changed to 0.1 to 0.24% |
| C17 | Inventory Manager salary "₹10 to 20 lakh" | Posted as "10–20" with no unit | The lakh unit is flagged as inferred |
| C18 | Summary: 70 scientists, Gujarat site, 500+ plants stated as fact | These are company claims | Labelled as company claims, with sources |
| C19 | Summary: "the founders claim"; "its economics are those of a trading company" | The claim came from one co-founder. The economics conclusion is a derived inference | Wording adjusted |
| C20 | Headcount conflicts omitted Entrepreneur India's 260 (Feb 2026), which is in a cited file | Incomplete | Added to §6.3 and Gaps; CSV OM49 updated |
| C21 | Elchemy FY25 ₹37.3 crore stated without caveat | The same Inc42 page also shows ₹44.1 crore (`competitors-elchemy-inc42.txt`) | Conflict noted; CSV OM56 updated |
| C22 | AI-blog "aspirational" framing dated only 2025-11-27 | The page shows "Updated October 13, 2026" and still carries the wording, which strengthens the claim | Note added (CSV OM21 updated) |
| C23 | Sacra's October 2026 numbers implicitly treated as third-party support | They restate the company's TechCrunch interview | Gap note added |
| C24 | Catalyst Trusteeship charge "so probably NCDs" | An inference | Marked `[UNVERIFIED inference]` |

### Not checked or still open

- Whether every Tofler charge listed is still open (not satisfied). The free page does not show status.
- The Tofler key-metric values "Gross Margin 0.98" and similar are ambiguous and were not used (see Gaps).
- The live URLs of press articles were not re-fetched. Verification relied on the saved copies, each of which carries its URL and fetch date on line 1.

## Addendum: Scimplify's technical depth, process-chemistry pain and named technical buyers: patents, publications, talks, and the legal/quality record

Stream: gap-fill `techdepth-`. As of 2026-12-11. All searches and fetches were made on 2026-12-11 unless a different date is given. This section adds evidence only and does not change the sections above.

### A.1 Bottom line

1. **No in-house technical record exists in public databases.**
   - No patent lists Scimplify, Cocreate Global Technologies or Scimax Agrosciences as applicant.
   - No paper lists any of them as an author affiliation (Google Patents, OpenAlex, Crossref).
   - So the "computational modelling" and "kinetic profiling" claims (§7, blog of 2025-02-13) have no corroboration in patents or publications.
2. **The named scientists come from Indian generic-API and agro-intermediate process R&D.** Their patents, all filed before Scimplify, cover route redesign, hazardous-reagent substitution and work-up and isolation for generic APIs and one agro intermediate.
   - That background is exactly where impurity and by-product control is daily work (inference).
   - None of it is computational.
3. **No Scimplify-specific process failure is documented.** The only public statements about failure are:
   - generic company content: a tech-transfer blog and an ATOMS page;
   - one podcast description from April 2026: "why quality failures still happen despite meeting COA" (transcript not retrieved);
   - routine OOS, deviation and CAPA duties in QC job ads;
   - risk lists by analysts (Sacra, Remio, Rupeia), who state that no batch-rejection data is public.
4. **No adverse legal or regulatory record was found in the sources that could be reached.** FDA import alerts (58 India alert pages), openFDA recalls and NDC labeller records, and CDSCO NSQ and spurious-drug alerts (58 PDFs, Dec 2023 to Aug 2025) contain no match for the Scimplify, Cocreate or Scimax names. IndianKanoon, eCourts, NCLT, IP India and Lens could not be queried (blocked or behind captcha).
5. **Technical buyer.** The approver is most likely **VP R&D Dr Ramasubramanian Shanmuganathan**, the only R&D head title the company publishes. The working-level champion for an agro or API triage pilot is most likely **Prem Kumar** (the "Chief Scientist, Hyderabad" in a third-party profile; co-led the CSIR-IICT agro MoU), with **Prasad N. Chandala**, who holds an agro-intermediate process patent. The "agro R&D lead" is an open mid-level vacancy, not a budget holder. See A.6.
6. **No documented pain can anchor a price.** A by-product or impurity-triage offer would have to be priced against a pain uncovered in discovery, not against any public Scimplify failure.

### A.2 Patents

**Method.** The Google Patents query endpoint (`patents.google.com/xhr/query`) was queried by assignee and inventor. The JSON responses are saved under `sources/api/techdepth-googlepatents-*.json`, each with `_source` and `_fetched`. Lens.org returned a JavaScript challenge (HTTP 202). The IP India public search requires a captcha. Neither was searched. After about 20 queries Google Patents began serving a "Sorry..." (rate-limit) page, so the planned Prem Kumar and "Incor Renovis" assignee queries were not run.

| Query | Hits | Result | File |
|---|---|---|---|
| assignee = Scimplify | 0 | none | `techdepth-googlepatents-assignee-scimplify.json` |
| assignee = "Cocreate Global" | 0 | none | `techdepth-googlepatents-assignee-cocreate-global.json` |
| assignee = Scimax Agrosciences | 0 | none | `techdepth-googlepatents-assignee-scimax.json` |
| full text "scimplify" | 0 | none | `techdepth-googlepatents-fulltext-scimplify.json` |
| inventor "Ramasubramanian Shanmuganathan" (both name orders) | 1 | WO2012131540A1 (Piramal) | `techdepth-googlepatents-inventor-shanmuganathan*.json` |
| inventor Shanmuganathan + indium/tantalum/organometallic/steroid/catalyst | 19 | only the same Piramal patent matches him; the rest are other people | `techdepth-googlepatents-inventor-shanmuganathan-topics.json` |
| inventor "Prasad Narasimhulu Chandala" | 1 | WO2022259210A1 (Incor Renovis Pharma) | `techdepth-googlepatents-inventor-chandala-full.json` |
| inventor "Javed Iqbal" + assignee Reddy | 14 | Dr. Reddy's / Institute of Life Sciences / Nutracryst, 2000 to 2013 | `techdepth-googlepatents-inventor-iqbal-reddy.json` |
| inventor "Ravi Ponniah" | 3 | Cadila Pharmaceuticals (2005, 2006); Davuluri (2012) | `techdepth-googlepatents-inventor-ravi-ponniah.json` |
| inventor "Prem Kumar" | not run | The name is too common without a surname or employer filter, and the filtered queries were rate-limited | — |

**The patents that matter.** Each was fetched from Google Patents and saved as `sources/text/techdepth-patent-<number>.txt`.

| Patent | Applicant, priority date | Scimplify-linked inventor(s) | Chemistry | Relevance |
|---|---|---|---|---|
| WO2022259210A1 | Incor Renovis Pharma Pvt Ltd; priority 2021-06-10, published 2022-12-15 | **Javed Iqbal, Prasad Narasimhulu Chandala** (with Aman Iqbal, Patrick Perlmutter) | 1-methyl-3-(trifluoromethyl)-1H-pyrazol-5-ol, an intermediate for "pyroxasulfone" (herbicide), made from alkyl 4,4,4-trifluoroacetoacetate plus a **methyl hydrazine salt** in acid. The aim is to replace free methyl hydrazine, "a volatile liquid and a potent carcinogen". Examples: 72% yield; 420 g scale; HPLC purity | Agro intermediate process chemistry. The motive is reagent hazard and cost. The text never uses "impurity", "isomer" or "regio" (keyword count, `techdepth-patent-WO2022259210A1.txt`) |
| WO2012131540A1 | Piramal Healthcare Ltd; priority 2011-03-25 | **Ramasubramanian Shanmuganathan** (one of 7 inventors) | Donepezil HCl intermediates. Condensation of 5,6-dimethoxy-1-indanone with 4-pyridinecarboxaldehyde in water using alkali hydroxide at 15 to 45°C, then benzylation to the pyridinium bromide | Generic-API route and solvent redesign |
| WO2007113650A2 | Cadila Pharmaceuticals; priority 2006-04-05 | **Ravi Ponniah** (with Renugadevi Gurusamy and others) | Nateglinide, via the acid chloride and N,O-bis-TMS-protected D-phenylalanine; polymorph form H | Generic API, including polymorph control |
| EP2855432A1 | Davuluri Ramamohan Rao; priority 2012-05-30 | **Ponniah Ravi** | Saxagliptin and new intermediates | Generic API |
| US20160168138A1 | Dr. Reddy's; priority 2013-07-15 | **Javed Iqbal** | Suvorexant and intermediates. The text has 17 hits for "isomer" and 22 for "selectiv" (keyword count) | Stereo- and regio-control in API process work |

**What this shows (inference).**
- The scientists' patent DNA is **Indian generic-API and agro-intermediate process chemistry**: route redesign, safer reagents, isolation and polymorphs.
- That is consistent with the company's "impurity profiling" and "route scouting" CRO claims (§7).
- It is not evidence of computational capability.
- One co-inventor, Renugadevi Gurusamy, appears on both the Piramal patent (with Shanmuganathan) and the Cadila patent (with Ponniah). The two may share an earlier network, but that is an inference only.
- The company bio for Shanmuganathan cites "ultra-pure indium, tantalum and titanium organometallics for semiconductors ... steroid APIs commercialised with metal-free green oxidation" (`sources/text/opmodel-site-research.txt:67`). No patent found corroborates it, so the claim stays a **company claim**.
- Prem Kumar's "20+ patents and 8 publications" (`opmodel-site-research.txt:64`) is **unverified**: his surname is not published.

### A.3 Publications

**Method.** OpenAlex and Crossref were queried. All JSON is under `sources/api/techdepth-openalex-*.json` and `techdepth-crossref-*.json`. OpenAlex rate-limited anonymous search for much of the session (HTTP 429 "retry in 34s"). Two queries never succeeded, and their files hold the error response: Javed Iqbal + Reddy affiliation 2021 onward, and Prem Kumar + Changwon.

| Query | Result |
|---|---|
| OpenAlex institutions "Scimplify", "Cocreate Global Technologies" | 0 institutions |
| OpenAlex works, raw affiliation "scimplify" | **0 works** (`techdepth-openalex-works-rawaff-scimplify.json`) |
| OpenAlex works, raw affiliation "cocreate global" | 2 works, both from the unrelated "CoCREATE Research Equity Hub", Stellenbosch |
| OpenAlex works, full text "scimplify" | 6 hits. One is relevant: C&EN, 2026-01-12, "Indian chemical sector's aspirations will face roadblocks" (doi 10.1021/cen-10401-feature6). It cites a Scimplify **blog post** on India's raw-material dependence. It is not a technical paper |
| Crossref affiliation "scimplify"; bibliographic "scimplify" | 0 and 0 |
| OpenAlex/Crossref authors "Ramasubramanian Shanmuganathan" | 0 OpenAlex authors. Crossref returned only other people (`techdepth-crossref-author-shanmuganathan.json`) |
| OpenAlex/Crossref "Chandala" | 98 OpenAlex works, all by other people (medicine, social science, textiles). None is chemistry by Prasad N. Chandala |
| OpenAlex authors "Ravi Ponniah" | 0 |
| Crossref "Prem Kumar" + Changwon | 3 papers by "Begari Prem Kumar", Changwon National University: POSS nanohybrids (2014) and CdSe quantum-dot ligands (2015); Tata Steel R&D by 2020. Whether this is Scimplify's Prem Kumar is `[UNVERIFIED]`. The third-party profile below says "natural products", which does not match |

**Conclusion.** None of the named scientists has published with a Scimplify affiliation. The only Scimplify mention in the indexed literature is a trade-press citation of a marketing blog. The 8 publications claimed for Prem Kumar cannot be attributed without a surname.

### A.4 Talks and webinars (Molecule Makers and others)

The official YouTube channel is **@scimplify_** (channel UCs8BxkKLLKzVrM8b5z3aRzw; linked from scimplify.com). Note that **@Scimplify, without the underscore, is an unrelated video-production channel.** Titles, dates, descriptions and caption availability were saved to `sources/text/techdepth-youtube-scimplify-channel-video-metadata.txt`.

**Transcripts were not retrieved.** Auto-generated English captions exist for most episodes, but the plain caption URL returned an empty body. A second method (YouTube's internal transcript endpoint) was blocked by this session's permission policy and was not pursued. Every statement below comes from **company-written video descriptions**, not from what was said.

| Date (publish) | Episode | Scimplify people | What the description says (relevant parts) | Line |
|---|---|---|---|---|
| 2024-05-23 | Ep 1: Protecting IPR in R&D outsourcing (58 min) | host not named | Guest Dr T Pavan Kumar (CSIR-IMMT); process vs product patents | :25-47 |
| 2024-07-04 | Ep 2: Fragrance value chain | Hersh Manek, "Business Head, Flavors & Fragrances"; Nikita Ghode | China+1, logistics | :49-75 |
| 2024-08-13 | Ep 3: Productivity and scalability for CDMOs (62 min) | Host Karthik Kumar, "Head of the Pharmaceuticals Division" | Guest Javed Iqbal, "former Director of Dr. Reddy's Institute of Life Sciences"; quality and compliance in CDMOs | :77-100 |
| 2024-12-24 | Ep 4: Synergising India's pharma ecosystem (97 min, no captions) | Host Sachin Santhosh | Panel of J.S. Yadav, Srinivas Oruganti, D.S. Reddy, Rakeshwar Bandichhor and others (per the `/labs` page) | :102-118 |
| 2025-08-06 | Ep 5: India's role in chemical supply chains | Salil Srivastava | With Aarti Industries and IMCD | :120-140 |
| 2025-11-27 | Ep 6: Innovation in pharmaceutical R&D | **"Dr. Javed Iqbal, Chief Scientific Advisor, Scimplify"** | "the challenges in scaling complex molecules" | :142-158 |
| 2025-12-02 | Ep 7: Business of chemistry 2026 | Head of Global Strategy; BD managers for the US, Indonesia and UAE | Market outlook | :160-178 |
| 2026-03-16 | Ep 8: Photocatalysis and electrocatalysis | Javed Iqbal with Prof. Oliver Reiser | Earth-abundant catalysts, LED photochemistry | :180-196 |
| 2026-04-06 | "The Future of Chemical Manufacturing Isn't What You Think" | **Hersh Manek, "Founding Member & Head of Manufacturing"**, with Dr R. S. Khinnavar (ex-VP, Rallis India) | "how trust is built, **why quality failures still happen despite meeting COA**, and what global companies actually look for when selecting partners" | :198-216 |
| 2026-05-05 | "50 Years of Secrets ... Dr. GD Yadav" | Salil Srivastava; **G. D. Yadav, "Scientific Advisory Board Member, Scimplify"** | Green chemistry, catalysis | :218-236 |
| 2025-07-20 | "Inside Scimplify Center for Innovation" (3.75 min) | — | SCI Genome Valley; pharma, agro, "high-purity niche chemistries"; research@scimplify.com | :4-23 |

**Conferences.**
- **CPHI & PMEC India** (New Delhi, 2026-11-23 to 25): Scimplify exhibited at booth 1A51.
- **SEMICON Japan** (Tokyo, 2026-12-09 to 11): the team attended.

Both facts come from LinkedIn per stream 04 (`04-deals-customers-partnerships.md:275-276`). No speaker slot, abstract or talk by Scimplify R&D was found. A deeper search was not possible because the session's web-search budget ran out during this pass.

**Statements about scale-up failures, impurities, rejections, route changes or qualification delays.**

| Statement | Speaker / author | Date | Type | Source |
|---|---|---|---|---|
| "why quality failures still happen despite meeting COA" | Video description for the Hersh Manek episode | 2026-04-06 | company content (topic teaser; contents unknown) | `techdepth-youtube-...-metadata.txt:210` |
| "Studies indicate that over 40% of chemical companies experience tech transfer issues ... Nearly $30 billion is lost globally every year." The blog cites no study | Scimplify blog "Tech Transfer in 2025" | blog dated 2025-09-15 (§Sources) | company marketing; uncited industry figure | `opmodel-blog-tech-transfer-2025.txt:39` |
| "a catalyst stable under one set of conditions can fail under another" | same blog | 2025-09-15 | company marketing (generic) | `opmodel-blog-tech-transfer-2025.txt:38` |
| "Unverified suppliers and inconsistent product standards lead to rejections and delays." This describes "The Industry Before ATOMS" | ATOMS quality page | fetched 2026-12-11 | company marketing (about the industry, not Scimplify) | `services-site-atoms_quality-and-compliance.txt:40` |
| "A failed batch, inconsistent process transfer, or delayed qualification could interrupt a customer's production" | Sacra | 2026-10 | third-party risk statement | `corpfin-sacra.txt:206` |
| "public reporting does not describe audit failure rates or batch rejection levels" | Remio analysis | 2026-10 | third party | `funding-remio-2026-10.txt:190` |
| Risk "Chemical safety and compliance failure at a partner plant ... A shipment recall or regulatory ban", rated Medium | Rupeia Deep Report | 2026-11-07 | third party | `deals-rupeia-deep-report-2026-11-07.txt:199-200` |
| Case card "Process Optimization, Agrochemicals: Target cost achieved at MT scale". The fix was a re-optimised Friedel-Crafts acylation with less solvent, and water extraction replacing "costly purification" | Scinode page | fetched 2026-12-11 | company case study. **The driver was cost, not impurity or failure** | `opmodel-site-scinode.txt:52-68` |
| QC roles "Investigate deviations, Out-of-Specification (OOS) results"; production chemists "troubleshoot process deviations and support CAPA" | Keka jobs 98703, 88772, 75120, 94716, 89355 | 2026-12-11 | company job ads (routine GMP duties, not incidents) | `sources/api/opmodel-keka-active-jobs.json` |

None of these names a Scimplify batch, product, customer or partner plant that failed.

### A.5 Legal and quality record

| Check | Scope | Result | Source / file |
|---|---|---|---|
| IndianKanoon, "Cocreate Global Technologies", "Cocreate Global", "scimplify", "Scimax Agrosciences" | Judgments and orders | **Not checked.** A Cloudflare challenge blocked curl, and WebFetch got HTTP 403 | — |
| eCourts (services.ecourts.gov.in), NCLT, consumer forums (e-Daakhil / CONFONET) | Party-name search | **Not checked.** The searches need a captcha | — |
| USFDA import alerts | All 58 import alerts with Indian firms (`cms_ia/country_IN.html`) | **0 matches** for scimplify / cocreate global / scimax | `sources/text/techdepth-fda-import-alerts-india-scimplify-check.txt` |
| openFDA drug enforcement (recalls), shortages, NDC labeller | Firm-name queries | **0 records** | `sources/api/techdepth-openfda-scimplify-cocreate.json` |
| USFDA warning letters | fda.gov listing search "scimplify" | **Inconclusive.** The listing is rendered in JavaScript, and WebFetch showed no results table | — |
| CDSCO NSQ and spurious-drug alerts | 58 PDFs, 2023-12-20 to 2025-08-28 | **0 matches**. 5 PDFs were image-only. NSQ alerts after Aug 2025 moved to a new link and were not checked | `sources/text/techdepth-cdsco-nsq-alerts-scimplify-check.txt` |
| Partner-plant FDA or CDSCO status | — | **Impossible.** No Indian partner plant is named publicly (stream 04: "No partner factory other than Teknor Apex has been named"). The pharma brochure lists APIs with "DMF: Yes" and the plant's accreditation (USFDA, WHO-GMP, CEP), but no plant names | `services-brochure-pharma-brochure.txt:3-90` |
| AmbitionBox reviews (third-party snippets) | 92 reviews, header "updated 10 Dec, 2026"; 10 pages fetched | **No review text mentions quality failures, batch rejections, tech transfer, impurities or customer complaints.** Many cards show ratings only (the text is not in the server HTML). Negative comments are about management and culture (below) | `sources/text/techdepth-ambitionbox-scimplify-reviews.txt` |
| Glassdoor | 4.3/5 on 59 ratings (stream 06 copy). The reviews page returned 403 | The saved overview contains no quality-related text | `people-glassdoor-scimplify-overview.txt:44,142` |

**AmbitionBox snippets** (third-party, anonymous and unverified; labelled as such):

| Role and location (as rated) | Date | Text | Line |
|---|---|---|---|
| Senor [sic] Research Scientist, Hyderabad | 2025-02-14 | "Lack of transparency at upper management level ,can't handle pressure& lack of decision making ability, moreover FALSE commitments by upper management." | :2194, :2240 |
| Senior Research Chemist, Hyderabad | 2024-10-06 | "Abusive Behavior , partiality from Management and scientist ,Salary issues" | :1741, :1753 |
| Lab Analyst, Bengaluru | 2026-10-01 | "Business number 1st, rest -time pass to discuss, 0 implementation" | :2281, :2315 |
| QA Engineer, Bengaluru (department "Quality Assurance and Testing"; probably software QA `[UNVERIFIED]`) | 2026-11-16 | "Don't know what they are building, chaos environment" | :13 |
| Senior Research Chemist, Hyderabad (positive) | 2024-10-06 | "seeing projects move from R&D to real world production" | :1998 |

The reviews also show two operating details:
- An "Executive Production" reviewer located at **MIDC Kurkumbh** (Maharashtra), dated 2026-10-01 (`:1962`).
- A reviewer rated as "**Chief Scientist** in Mumbai", R&D department, dated 2025-07-30 (`:3004`).

Neither is corroborated. Kurkumbh could be a partner-plant posting or an owned site `[UNVERIFIED]`.

### A.6 Who is the technical buyer?

| Candidate | Title and evidence | Technical record found | Role in a DeepRealm sale (assessment) |
|---|---|---|---|
| **Dr Ramasubramanian Shanmuganathan** | "VP of R&D at Scimplify". This is the only R&D head title on the company site (`opmodel-site-research.txt:66-67`, fetched 2026-12-11) | 1 patent: Piramal 2011, a donepezil intermediate process. The semiconductor-organometallic claims are not corroborated | **Approver and economic owner of R&D spend** (inference from the title). Likely signs off any external R&D service |
| **Prem Kumar** | Company: "spearheading key research projects", "20+ patents and 8 publications" (`opmodel-site-research.txt:64`). Third-party snippet (village.ai, `sources/text/techdepth-third-party-snippets.txt` [1]): "Chief Scientist ... Hyderabad", Dec 2023 onward, with Sai Life Sciences Principal Scientist 2019 to 2024, a Changwon postdoc and an IICT PhD. Co-led the Scimplify team at the CSIR-IICT agrochemicals MoU (2026-04-28) | Not verifiable without a surname | **Most likely head of SCI Hyderabad and working-level champion** for agro and API process projects (inference). Note: the third-party profile's Sai Life dates (to 2024) overlap its Scimplify start (Dec 2023). The profile is unreliable on dates |
| **Prasad Narasimhulu Chandala** | Inc42 lists him as "CXO (Chief Scientist)" (third party) | 1 patent: Incor Renovis 2021, the pyroxasulfone pyrazole intermediate, co-invented with Javed Iqbal | **Agro-intermediate process chemist with a documented reagent-hazard and route patent.** A plausible technical evaluator for agro triage. Seniority is unclear |
| "Agro R&D lead" | The Group Lead-Agro (R&D) role at Attibele is an **open posting** (Keka job 41875, posted 2026-05-13, ₹12 to 15 lakh a year) | — | **Not a buyer.** It is a mid-level vacancy under the R&D organisation |
| Dr Javed Iqbal | "Chief Scientific Advisor, Scimplify" (company YouTube description, 2025-11-27, `techdepth-youtube-...-metadata.txt:150,157`). This settles the employee-or-adviser question in stream 06 in favour of adviser (company wording) | 14+ Dr. Reddy's-era patents, including stereo- and regio-control in suvorexant. Co-inventor with Chandala in 2021 | **Influencer, not a buyer.** Well placed to judge the scientific merit of transition-state and side-reaction work, and a credible referee |
| Dr Ravi Ponniah | theorg.com snippet: "Chief Scientific Officer", Bangalore (third party, 403) | 3 generic-API process patents (Cadila 2005-06; saxagliptin 2012) | Identity and current role `[UNVERIFIED]` |
| Prof. G. D. Yadav | "Scientific Advisory Board Member, Scimplify" (YouTube 2026-05-05, `:226`) | Not searched here (well-known catalysis academic; not needed) | Adviser |
| Senior Manager, R&D Program & Commercialization | Open role (job 92735, ₹20 to 30 lakh a year): "costing, and quotation management", "Customer-Funded CDMO Business" | — | **The pricing gate.** If the role is filled, it decides whether a triage fee can be passed through into customer quotes |

**Answer to the brief.** Among VP R&D Shanmuganathan, the agro R&D lead and the SCI Hyderabad head, the most likely route is this (inference; no organisation chart or reporting lines are public):

- **Shanmuganathan approves.**
- **The SCI Hyderabad head, most likely Prem Kumar, champions.** Chandala is the agro-chemistry evaluator.
- **The agro R&D lead is not a decision-maker.** The role is a vacant mid-level post.
- For agro work funded through the agro business, the **CEO Agro Chemicals (Sudheer Kumar)** is the commercial counter-signer (stream 06).

### A.7 Is there documented pain a triage service could be priced against?

**No.** The evidence supports only a generic and plausible pain, not a documented and quantified one:

- **For.**
  - The company publicly frames tech transfer as failure-prone (blog, 2025-09-15).
  - It ran a manufacturing podcast on quality failures "despite meeting COA" (2026-04-06).
  - Its scientists' patents are in route and reagent redesign for generic APIs and agro intermediates.
  - QC and production job ads list deviation, OOS and CAPA work.
  - Scimplify carries quality liability toward the customer (§4).
- **Against.**
  - No named failed batch, recall, import alert, NSQ listing, court case or employee complaint about quality was found.
  - The one public case study (Friedel-Crafts acylation) was a **cost and solvent** re-optimisation, not an impurity rescue.
  - Analysts say batch-rejection data is not public.
- **Implication for pricing (derived; no Scimplify cost data).** The §6.3 bound puts gross margin at about 5 to 11% at breakeven. On that bound, a single failed campaign on a ₹1 crore order would wipe out ₹5 to 11 lakh of spread (derived: ₹1 crore × 5 to 11%), plus rework and inventory cost that is not disclosed. That would make a ₹3 to 6 lakh triage fee about the size of one campaign's margin. This is an **illustration, not evidence**: no order size or failure rate is public. Price the offer only after discovery surfaces a real incident.

### A.8 Leads not confirmed (addendum)

- `[UNVERIFIED]` Condensing methyl hydrazine (or its salts) with trifluoroacetoacetates can give a mix of N-methyl pyrazole regioisomers. If so, the regioisomer content of the pyroxasulfone intermediate in WO2022259210A1 would be a natural transition-state-selectivity question for DeepRealm. The patent itself never uses "isomer" or "regio" (keyword count). This comes from general chemistry memory, not a source.
- `[UNVERIFIED]` The brochure's sartans (valsartan, losartan) belong to a drug class with a history of nitrosamine-impurity regulatory action. Whether Scimplify or its plants faced any such issue is unknown, and no source was checked.
- `[UNVERIFIED]` "Begari Prem Kumar" (Changwon, then Tata Steel R&D) may or may not be Scimplify's Prem Kumar. The research topics differ from the company bio.
- `[UNVERIFIED]` Incor Renovis Pharma Pvt Ltd (the 2021 applicant) may be an earlier venture of Javed Iqbal. Its relationship to Scimplify, if any, is unknown.
- `[UNVERIFIED]` A production site or partner at MIDC Kurkumbh (AmbitionBox reviewer location).

### A.9 Gaps (addendum)

- **Transcripts.** Molecule Makers captions (ASR) exist but were not retrieved, so no spoken quote about failures is available. Next step: watch or transcribe the 2026-04-06 Manek–Khinnavar episode (`watch?v=2x5uxrZnZR8`, about 58 min) and Ep 6 (`watch?v=Dj1k8VCgE4Q`).
- **Legal databases.** IndianKanoon (Cloudflare and 403), eCourts, NCLT and the consumer-forum portals (captcha) were not searched. A human search with captcha is needed.
- **Patents.** IP India public search (captcha) and Lens.org (JavaScript challenge) were not searched. Google Patents rate-limited the "Prem Kumar" and "Incor Renovis" queries. Indian applications filed by Scimplify after 2024 may not be published yet: Indian applications are published 18 months after filing.
- **OpenAlex.** The "Javed Iqbal 2021+" and "Prem Kumar + Changwon" queries returned 429 throughout. Their files hold the error.
- **Web search budget** for the session was exhausted during this pass. No further searches were made, including for CPHI India 2026 or SEMICON Japan 2026 speaker lists, the village.ai profile or Incor Renovis.
- **FDA warning letters.** These were not checked directly (JavaScript listing). Plant-level checks are impossible until Scimplify names its partner plants.

### A.10 Sources (addendum)

All fetched 2026-12-11. CSV updates:
- `data/operating-model-facts.csv`: rows OM61 to OM67 added (the table now has 67 rows).
- `data/people.csv`: 11 rows added on patents, adviser titles and absence results.

Third-party search snippets are in `sources/text/techdepth-third-party-snippets.txt`.

- Google Patents query JSON: `sources/api/techdepth-googlepatents-*.json` (each has `_source` = the query URL). Patent pages: https://patents.google.com/patent/WO2022259210A1/en, `/WO2012131540A1/en`, `/WO2007113650A2/en`, `/EP2855432A1/en`, `/US20160168138A1/en` → `sources/text/techdepth-patent-*.txt`
- OpenAlex (https://api.openalex.org/) and Crossref (https://api.crossref.org/works): `sources/api/techdepth-openalex-*.json`, `sources/api/techdepth-crossref-*.json`
- YouTube channel https://www.youtube.com/@scimplify_/videos and watch pages → `sources/text/techdepth-youtube-scimplify-channel-video-metadata.txt`
- AmbitionBox https://www.ambitionbox.com/reviews/scimplify-reviews (pages 1 to 10) → `sources/text/techdepth-ambitionbox-scimplify-reviews.txt`
- FDA import alerts https://www.accessdata.fda.gov/cms_ia/country_IN.html → `sources/text/techdepth-fda-import-alerts-india-scimplify-check.txt`; openFDA https://api.fda.gov/drug/ → `sources/api/techdepth-openfda-scimplify-cocreate.json`
- CDSCO alerts https://cdsco.gov.in/opencms/opencms/en/Notifications/Alerts/ → `sources/text/techdepth-cdsco-nsq-alerts-scimplify-check.txt`
- C&EN, 2026-01-12, doi:10.1021/cen-10401-feature6 (abstract via OpenAlex, `techdepth-openalex-works-search-scimplify.json`)
- Re-cited from other streams: `opmodel-site-research.txt`, `opmodel-site-scinode.txt`, `opmodel-blog-tech-transfer-2025.txt`, `services-site-atoms_quality-and-compliance.txt`, `corpfin-sacra.txt`, `funding-remio-2026-10.txt`, `deals-rupeia-deep-report-2026-11-07.txt`, `people-third-party-snippets.txt` [1], [15], `sources/api/opmodel-keka-active-jobs.json`, `data/job-postings.csv`
