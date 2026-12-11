# How this kind of business works, and what it means for DeepRealm

As of 2026-12-11. Built on dossiers 01–08 and the conflict settlements in [00-index.md §3](00-index.md#3-conflict-settlement), which control where dossiers disagree. Conventions as in [00-index.md](00-index.md): INR crore (Cr) = 10 million INR; *derived* = arithmetic here or in the cited dossier; `[UNVERIFIED]` = unsupported.

Each claim is tagged with one of four labels:
- **[E]** evidence: a filing, a record, or a quote with a source;
- **[C]** company claim;
- **[I]** inference by this synthesis;
- **[D]** derived arithmetic.

The measured benchmark throughout is **Zetwerk's Prospectus (2026-10-19)**, an audited SEBI offer document ([08 Addendum](08-market-and-business-model-economics.md#addendum-primary-source-unit-economics-of-listed-managed-manufacturing-platforms-zetwerk-rhpprospectus-ofbusiness-drhp)). Zetwerk makes engineered goods, not chemicals, so every transfer to Scimplify is an analogy **[I]**.

---

## 1. The model from first principles

### 1.1 The value chain and who does what

| Step | What happens | At Scimplify | Where the risk lands |
|---|---|---|---|
| 1. Demand capture | RFQ, sample, NDA | Catalogue of ~6,920 SEO pages plus BD teams; 25 of 113 open roles are sales/BD, 11 of them in the US **[E]** ([05 §2](05-operating-model-and-unit-economics.md#2-how-an-order-flows-end-to-end)) | Cost of sale |
| 2. Feasibility and quote | Price set before lab work | "lead evaluation, technical coordination, costing, and quotation management" (Keka 92735) **[E]** | Mispricing |
| 3. Route and process development | Route scouting, impurity profiling | Own labs (~70 scientists) **[C]**, plus outside CROs bidding through Scinode **[C]** | Development cost, sometimes fee-funded |
| 4. Plant selection and audit | Match the route to a plant's equipment | Scinode scoring on "100+ parameters", then a human audit **[C]** | Wrong match |
| 5. Tech transfer and pilot | Run the process at a stranger's plant | Engineers on site; one manager covers 3–4 plants **[E]** (job ads) | **Critical path**: yield, impurity and exotherm surprises |
| 6. Customer qualification | Sample passes the customer's test | "passed its process test within two months" against about a year expected **[C]** | Qualification may not convert to orders (Sacra) |
| 7. Commercial supply | Scimplify takes title, buys inputs and holds inventory at job workers | Keka 74934: "inventory reconciliation across warehouses & job workers" **[E]** | Inventory, quality toward the customer, credit |
| 8. Payment | Customer pays Scimplify; Scimplify pays plants "promptly" | Accounts-receivable team; NBFC supply-chain finance (Keka 74953) **[E]** | Working capital |

The industry's units of work are the FTE-month, per-study, per-kg and per-campaign (`research/industry/specialty-cdmo.md` §0). A managed-manufacturing platform collapses steps 3–8 into **one price per kg**: development is mostly recovered in product margin, not invoiced separately **[I]** ([08 §7.1](08-market-and-business-model-economics.md#71-where-molecular-scale-chemistry-sits-in-the-chain)).

### 1.2 Where the intermediary captures margin

| Layer (FY2025–26) | Gross margin | EBITDA / EBITA | Source |
|---|---|---|---|
| Asset-owning CDMO (Divi's) | 61.2% **[D]** | 32.6% | [08 §2.2](08-market-and-business-model-economics.md#22-margin-by-layer-fy2025fy2026-actuals) **[E]** |
| Global specialty distributors (Brenntag, IMCD, Azelis) | 23.6–25.3% | 6.1–10.4% | same **[E]** |
| Zetwerk manufacturing, own plants ("captive") | **23%** | — | Investor presentation **[E]**, [08 §A.2](08-market-and-business-model-economics.md#a2-segment-revenue-and-gross-margin-fy2024fy2026) |
| Zetwerk manufacturing, third-party plants ("marketplace") | **17%** | segment 6.03% (all manufacturing) | same **[E]** |
| Zetwerk ecosystem (commodity trading, Terra91) | **2–5%** | ~1.2% | same **[E]** |
| Molbase (chemical marketplace turned trader) | 0.10–0.83% | loss; delisted 2022 | SEC 6-K **[E]** |
| Scimplify FY25 | not public | −10.3% (Inc42 estimate) | [01 §4.1](01-corporate-and-financials.md#41-reported-figures-standalone-cocreate-global-technologies-pvt-ltd) **[E]** |
| Scimplify, if EBITDA breaks even at the claimed run rate | **≈ 5–11%** | 0 | [05 §6.3](05-operating-model-and-unit-economics.md#63-implied-gross-margin-at-breakeven-derived-assumption-dependent) **[D]** |

The spread comes from five sources:

1. **Trust and qualification speed.** The buyer pays to de-risk a second source. Every case Scimplify publicises is a time-to-qualification story **[E]** ([04 lesson 1](04-deals-customers-partnerships.md#what-this-teaches-about-the-business-model)).
2. **Market.** Zetwerk earned 28% gross margin on international customers and 15% on Indian customers in FY26 **[E]**. Scimplify says customers outside India rose from under 5% to more than half of revenue **[C]**.
3. **Model.** Own plants earn more than third-party plants at Zetwerk (23% vs 17%) **[E]**. Part of that gain is spent below the gross line on plant wages: manufacturing contribution margin *fell* to 12.40% in FY26 as the own-plant share rose **[E]** ([08 §A.3](08-market-and-business-model-economics.md#a3-third-party-vs-own-plants-and-the-reconciliation-of-08s-two-figures)).
4. **Process improvement at the partner plant.** A 5% cut in partner cost lifts a 17% gross margin to 21.15%, i.e. +24% gross profit, if the platform keeps the saving **[D]** ([08 §A.9](08-market-and-business-model-economics.md#a9-6-restated-with-measured-inputs)).
5. **Liquidity.** Financing both sides can earn more than trading: lending produces about 55% of OfBusiness's segment profit before tax **[E]** ([08 §3.1](08-market-and-business-model-economics.md#31-buyer-side)).

Matching alone earns almost nothing (Molbase; Zetwerk ecosystem) **[E]**.

### 1.3 The flywheel (assembled from evidence; the loop itself is **[I]**)

1. **Demand.** Cheap catalogue pages and US BD hunters generate RFQs.
2. **Development.** Lab development wins a first qualification.
3. **Expansion.** Qualification leads to land-and-expand. The Japanese cathode-material customer "initiated three further supply programmes" **[C]**.
4. **Supply side.** Volume lets the company pitch idle plants ("Utilize your underutilized capacity" **[C]**), and the network grows (claimed 30+ → 500+ plants, 2024–2026 **[C]**).
5. **Data.** More projects give Scinode more cross-plant data, so quoting and matching get faster **[C]**.
6. **Capital.** Revenue scale unlocks bank lines (₹431.75 Cr of bank limits **[E]**). Customers become investors (Hitachi, Henkel, Teknor Apex **[E]**), which helps the next qualification.

**Brakes on the loop:**
- disintermediation once buyer and plant know each other;
- working capital consumed by every step up in revenue;
- one bad batch or one lost key account;
- partner plants that already know the process after tech transfer ([05 §3](05-operating-model-and-unit-economics.md#3-who-owns-the-chemistry-and-process-know-how), [05 §9](05-operating-model-and-unit-economics.md#9-bottlenecks-and-failure-modes)).

### 1.4 Unit economics per ₹100 of revenue

| Line | Zetwerk manufacturing FY26, measured **[E]** | Chemical platform on third-party plants, illustrative ([08 §A.9](08-market-and-business-model-economics.md#a9-6-restated-with-measured-inputs)) **[D]** |
|---|---:|---:|
| Paid to plants / goods | 81.2 | 83 |
| **Gross margin** | **18.8** | **17** |
| Direct costs (freight, QC, packaging, subcontracting, direct wages) | 6.4 | 5 |
| **Contribution before financing** | **12.4** | **12** |
| Working-capital carry | 1.5 (company-wide, net) | 1.0–2.0 |
| Segment opex plus corporate overhead | 6.4 + 1.4 | 7.5–11 |
| **EBITDA** | **6.0** (segment); company 2.65 | **≈ 2–5** |

**What it implies for Scimplify [D, I]:**
- Opex. Take the claimed ~₹1,903 Cr run rate and 05's opex range of ₹102–203 Cr a year (340–450 staff at ₹20–30 lakh loaded cost plus 50% non-people cost; the assumptions are `[UNVERIFIED]`).
- EBITDA by blended gross margin:

| Blended gross margin | Benchmark it matches | EBITDA |
|---|---|---|
| 17% | Zetwerk marketplace | **6–12%** (₹121–222 Cr) |
| 12.1% | Zetwerk company-wide, trading-diluted | **1.5–7%** |
| 8% | — | **−3% to +3%** |

- Reading **[I]**. The 8% case fits most naturally with a claim of "EBITDA-positive for the past two months" coming straight after FY25's −10%. The 12.1% case fits only if opex sits at the top of 05's range. So Scimplify's blended margin probably looks more like Zetwerk's trading-diluted company figure (≈12%, or lower) than its 17–19% manufacturing segment. This fits the trade records, where resold metals and bulk inorganics dominate the visible flows ([04 Addendum B](04-deals-customers-partnerships.md#b-implied-revenue-mix-vs-the-company-claim)). The FY26 cost lines will settle it.
- **Sensitivities ([08 §A.9](08-market-and-business-model-economics.md#a9-6-restated-with-measured-inputs)) [D]:**
  - +1 point of gross margin = +5.9% gross profit.
  - Each extra 30 days of receivables costs about 1.0 point of margin at 12%.
  - A ₹50 lakh remake on a ₹1 Cr order wipes out about 2.9 orders' gross profit, *if the platform bears it*.

### 1.5 Working capital and debt

**Scimplify:**
- **FY24.** Operating cash flow −₹17.37 Cr on ₹17.74 Cr of revenue **[E]** (TheKredible snippet).
- **FY25 balance sheet.** Total assets ₹424.7 Cr against ₹204 Cr of revenue (0.48x) **[E/D]**; borrowings up 364% **[E]**.
- **Open secured limits.** ₹509.25 Cr, which is:
  - 2.5x FY25 revenue **[D]**;
  - about 27% of the claimed run rate, or ≈ 98 days if fully drawn **[D]**;
  - about 73% of equity raised measured in INR **[D]** ([02 §6](02-funding-and-investors.md#6-debt-and-secured-charges)).
- **How the stack evolved.** Trustee-secured venture debt came first (2024). Three of those facilities and an HDFC line were repaid in Jul 2025–Jan 2026. Bank lines then scaled, with ₹215 Cr of new charges in 2026, including ₹106 Cr from foreign banks **[E]** ([01 §A.4](01-corporate-and-financials.md#a4-reconciled-charge-register)).
- **Interest.** If fully drawn at 10–12% `[UNVERIFIED rate]`, interest would be ₹51–61 Cr a year, or 2.7–3.2% of the claimed run rate **[D]**.

**Zetwerk, measured ([08 §A.4](08-market-and-business-model-economics.md#a4-working-capital-supplier-finance-and-interest)) [E]:**
- Cash conversion cycle 31.7 days in FY26, up from 8.3 days in FY24, as payable days fell from 88.9 to 50.4.
- ₹1,014 Cr of supplier-finance acceptances sit outside trade payables.
- Finance costs were 2.30% of revenue (1.49% net of interest income).
- Operating cash flow was negative in every period disclosed (−₹682 Cr in FY26).

**The mechanics [I].** Equity funds losses and the team; banks fund receivables and inventory. Supplier-finance programmes let the platform pay small plants quickly ("Get paid promptly") while it collects slowly. The cushion shrinks as supplier payable days compress, and a failed supplier turns a prepayment into a credit loss.

### 1.6 Failure modes, with real examples

| Failure mode | Real example | Evidence |
|---|---|---|
| Pure matching gets bypassed | Chemdex closed Dec 2000; Lanxess shut CheMondis on 2026-05-01; BluePallet had 3 staff on Tracxn (2026-05); Knowde pivoted to supplier software | [07 §6](07-competitive-landscape.md#6-failures-pivots-and-why) **[E]** |
| Taking title on commodities earns nothing | Molbase gross margin 0.10–0.83%, delisted 2022. Zetwerk's exit from trading categories cost INR 4,406.95 m in FY24, ≈ 47% of that year's gross profit **[D]** | [08 §A.6](08-market-and-business-model-economics.md#a6-quality-failure-liability-write-offs-what-the-filing-actually-books) **[E]** |
| Growth consumes cash | Zetwerk operating cash flow −₹682 Cr (FY26); Infra.Market finance cost +45% to ₹805 Cr (FY25); Scimplify FY24 operating cash flow ≈ −98% of revenue | [08 §4](08-market-and-business-model-economics.md#4-how-b2b-industrial-marketplaces-and-managed-manufacturing-platforms-fail) **[E]** |
| Growth before unit economics | Udaan: revenue −40% in FY23, ₹4,805 Cr of losses FY23–25 **[D]**. Elchemy: "$5 Bn by 2026" goal against ₹37–44 Cr of FY25 revenue | [08 §4](08-market-and-business-model-economics.md#4-how-b2b-industrial-marketplaces-and-managed-manufacturing-platforms-fail), [07 §6](07-competitive-landscape.md#6-failures-pivots-and-why) **[E]** |
| Supplier failure becomes a credit loss, not a warranty cost | Zetwerk: 29.7% of supplier advances credit-impaired **[D]**; warranty provision INR 2.80 m; contracts carry "risk purchase" rights and supplier indemnities | [08 §A.6](08-market-and-business-model-economics.md#a6-quality-failure-liability-write-offs-what-the-filing-actually-books) **[E]** |
| Lumpy single orders | Umiya Tubes (BSE) booked two tungsten orders from Cocreate (₹22.2 Cr incl. GST **[D]**), then disclosed "a major order" cancelled. Umiya's quarterly revenue fell from ₹1,358.71 lakh (Q1 FY27) to ₹154.02 lakh (Q2) | [04 Addendum A](04-deals-customers-partnerships.md#a-what-the-evidence-is-by-type) **[E]**; the link is **[I]** |
| Disputes in the trading book | *Sandery Polymers v. Cocreate* (D.N.J., breach of contract, filed 2026-09-24; antimony trioxide buyer); a carrier interpleader on a shipment for the same consignees | [04 Addendum A](04-deals-customers-partnerships.md#a-what-the-evidence-is-by-type) **[E]**, summary level only |
| Qualification does not become orders | "winning an initial development project does not guarantee those orders will reach commercial scale" (Sacra) | [05 §9](05-operating-model-and-unit-economics.md#9-bottlenecks-and-failure-modes) **[E]** (third-party view) |
| Regulatory action on registered products | CIB&RC rejected a boscalid TIM application ("NIL A.I. Content reported"), then approved it on follow-up. It ordered retrospective indoxacarb S/R-isomer profiling covering 7 Cocreate/Scimax products | [04 Addendum A](04-deals-customers-partnerships.md#a-what-the-evidence-is-by-type) **[E]** |
| Customer concentration and destocking | Zetwerk top-10 customers 35.9% of FY26 revenue; Syngene −16% in one quarter on one client; Cohance −13% and Aarti Pharmalabs −14% on destocking | [08 §A.5](08-market-and-business-model-economics.md#a5-concentration-and-repeat-business), [08 §4](08-market-and-business-model-economics.md#4-how-b2b-industrial-marketplaces-and-managed-manufacturing-platforms-fail) **[E]** |

---

## 2. Scimplify's choices against peers, and whether it works

### 2.1 Choices

| Choice | Scimplify | Peers |
|---|---|---|
| Principal or agent | Principal; FY25 turnover 100% trading **[E]**. Abandoned the marketplace: "Otherwise, you're simply a trader" (Forbes) **[E]** | Knowde and Pharmaoffer charge suppliers. Mstack, Atomgrid and Elchemy take title (mechanics partly `[UNVERIFIED]`) ([07 §7](07-competitive-landscape.md#7-differentiation-among-the-current-indian-cohort)) |
| Own R&D | ~70 scientists, three sites, ₹25–30 Cr a year **[C]** | Mstack: Hyderabad labs plus Chemstack AI **[C]**. NuSynth: proprietary processes **[C]**. Elchemy and Covvalent: no R&D found |
| Own plants | None confirmed; operated agro capacity likely (Halol, Hanumangarh, Scimax) **[I]** (C4) | Zetwerk: own plants 33% of manufacturing revenue (FY26), partly acquired **[E]**. OfBusiness: in-house manufacturing for 8 of 26 chemical products (Inc42) |
| Own brand or IP | Agro private label; house-coded CASE resins **[C]** | Mstack: ~20% of revenue from own-IP chemicals **[C]** |
| Lending | NBFC supply-chain finance for partners and customers (job ad) **[E]**; no lending arm | OfBusiness: Oxyzo, ~55% of segment profit before tax **[E]** |
| End market | From pharma/agro to metals, electronics and defence; >50% of revenue from outside India **[C]** | Atomgrid >50% exports **[C]**; Mstack sells to North America |
| Financing | $78M equity plus ₹509 Cr of limits; customer-investors **[E]** | Mstack $40M Series A plus HSBC debt; Atomgrid equity plus SIDBI, Trifecta and RevX debt **[E]** |

Scimplify is the largest of the Indian cohort on filed revenue: ₹204.3 Cr against ₹22–49 Cr for peers in FY24–25, about 4–9x **[E/D]** ([07 §1](07-competitive-landscape.md#1-summary)).

### 2.2 Does it work? What the evidence says

| For | Against | Unknown |
|---|---|---|
| Revenue grew ~11x from FY24 to FY25 (filed) **[E]** | FY25 net margin −12.4%; expenses 112% of revenue **[E]** | Gross margin, at any date |
| Share price up 4.25x in two years; Hitachi led the latest round **[E/D]** | The round closed smaller and lower than the March talks ($25M at ~$250M vs $30–40M at ~$300M) **[E]** | FY26 revenue (planning band ₹500–800 Cr **[D]**, C3) |
| Nine banks extended ₹431.75 Cr of secured limits **[E]** | FY26 accounts were not visible about 2.5 months after the AGM deadline (possibly aggregator lag or an extension) **[E/I]** | Drawn debt and interest |
| Strategic customers invested **[E]** | A US breach-of-contract suit and a cancelled supplier order **[E]**; anonymous employee reviews allege "FALSE commitments by upper management" (AmbitionBox, unverified) | Customer concentration, repeat share |
| Claimed EBITDA-positive for two months **[C]** | Profitability definitions keep changing: "breakeven at an operational level" (Feb 2026), "profitable excluding R&D" (Jul 2026), "EBITDA-positive" (Oct 2026) **[C]** | Whether development work is paid or bundled |

**Verdict [I].** Fast growth as a principal supplier is proven by filings. Profitability, and whether Scimplify earns more than a trader, is not. The FY26 cost lines are the test: purchases of stock-in-trade against materials consumed, and receivable and inventory days.

### 2.3 The drift toward metals and critical minerals

Six independent kinds of evidence point the same way:

| Evidence | What it shows |
|---|---|
| Founder claims **[C]** | Energy, electronics and defence: "nearly 40 per cent" (Jul 2026), then "about 45% to 50%" (Oct 2026). Hitachi Ventures: ">40% of its portfolio in advanced materials" (investor claim) |
| Catalogue API dates **[E]** | New industries added: critical metals 2026-05-15, advanced materials 2026-07-17, CASE and recycling metals 2026-11-13 ([03 §5.1](03-services-products-and-platform.md#51-size-and-taxonomy)). Listings, not sales |
| Trade records **[E]** | Antimony trioxide 53.5% of visible US-customs mass shipped **[D]**; tungsten oxide and APT purchase orders; Vietnamese yellow phosphorus; a bismuth sample ([04 Addendum A](04-deals-customers-partnerships.md#a-what-the-evidence-is-by-type)) |
| Hiring **[E]** | REE metallurgy GM, scrap sourcing, a metals QC manager at Vadodara (ICP-MS, XRF), a critical-metals category head; co-founder Manek's remit includes "Critical Metals … and our new-metals bets" (job 94078) |
| R&D direction **[C]** | R&D spend rising to ₹30–40 Cr "particularly towards advanced materials, rare earths and critical metals" (BusinessLine) |
| Market presence **[E]** | SEMICON Japan attendance; IISc showcase of rare-earth oxide from end-of-life NdFeB magnets and a photoresist |

**Assessment [I].**
- **Direction: supported.** The magnitude is not verifiable, and segment definitions shift between interviews (C14).
- **The visible metal flows are buy-and-resell.** Scimplify buys from third-party producers (the Umiya purchase orders), so margins there likely sit near trading levels unless the recycling and hydrometallurgy work is in-house. That is claimed ("toll-processing platform") but unconfirmed.
- **The drift moves revenue away from molecular chemistry.** Metal purity is a sourcing, separation and analytical problem, not a transition-state one ([04 Addendum C](04-deals-customers-partnerships.md#c-what-this-means-for-deeprealms-by-productimpurity-triage)).
- **The agro technical book remains.** It is large in registrations but nearly invisible in trade data, because domestic sales do not appear in customs records.

---

## 3. What Scimplify-type companies could be to DeepRealm

The ratings use DeepRealm's offer as defined in `research/synthesis/06-first-deal.md` §0: by-product or side-reaction triage on one reaction step, ₹3–6 lakh fixed price, delivered in three weeks as a document, with a retrospective blind check. The decision rule in §6 of that file names the "CDMO channel" as the fallback if direct buyers do not buy computation.

| Role | Rating | Why | Strongest evidence against |
|---|---|---|---|
| **Channel** | **Medium (best fit)** | Scimplify sits between 1,000+ customers and 500+ plants **[C]**. Development work is "customer-funded CDMO" business that one role prices and quotes (Keka 92735) **[E]**, so a triage fee could pass through to *their* customer, outside the end customer's R&D budget. That is the 06-first-deal §6 fallback. Scinode openly recruits outside CROs and labs to "List your services" **[C]** ([03 Relevance](03-services-products-and-platform.md#relevance-to-deeprealm)) | Scimplify owns the client, issues the purchase order and sets the price (bid-based). It would want white-labelling inside Scinode. Its margin is thin, so price pressure will be high **[I]** |
| **Customer** | **Low–Medium (small, specific)** | R&D budget ₹25–30 Cr a year, so ₹3–6 lakh is 0.1–0.24% **[D]**. No in-house computational capability **[E]**. Scimplify carries quality liability toward customers **[E]**. Concrete agro chemistry exists: export technical registrations for pyroxasulfone, chlorantraniliprole, permethrin and deltamethrin; a boscalid TIM rejection; an indoxacarb isomer action **[E]** | No evidence it has ever bought external computation. No documented failure to price against ([05 §A.7](05-operating-model-and-unit-economics.md#a7-is-there-documented-pain-a-triage-service-could-be-priced-against)). A speed-first culture. Growth is shifting to metals |
| **Partner** | **Low–Medium** | A white-label "pre-tech-transfer route-risk" module inside Scinode or Scira; joint work on agro technicals of the kind in the CSIR-IICT MoU ("joint IP creation") **[E]** | Platforms want to own the interface and the data **[I]**. 07 names NuSynth ("first principles", proprietary processes) as the closer design-partner candidate **[C]** |
| **Competitor** | **Low today; watch** | Settled in C9. No first-principles capability shown in jobs, patents or papers **[E]**. AI is a coordination and LLM layer ([05 §8](05-operating-model-and-unit-economics.md#8-what-ai-does-in-the-stack)) | Scinode markets "Computational Modelling" and Scira "feasibility insights". Mstack's Chemstack ranks retrosynthesis routes **[C]**. ML route ranking could become a free feature that crowds the space above DeepRealm's physics layer |
| **Model to copy** | **Low as a whole; Medium for parts** | Worth copying: the sales motion (dated time-to-qualification cases, named logos, customers as investors) and "own the science layer, rent the execution layer" ([03 Relevance](03-services-products-and-platform.md#relevance-to-deeprealm)) | The economics are working-capital-heavy, at 2–6% EBITDA when mature (Zetwerk) **[E]** |

### 3.1 As a customer: who inside would buy, and on what

There is no organisation chart, so the buying route below is inferred **[I]** from job ads, the company site, patents and press ([05 §A.6](05-operating-model-and-unit-economics.md#a6-who-is-the-technical-buyer), [06 §5](06-people-and-organisation.md#5-rd-organisation-the-technical-buyers)).

| Role | Person | Basis |
|---|---|---|
| Approver | Dr Ramasubramanian Shanmuganathan | VP R&D, the only R&D head title on the site **[E]** |
| Working-level champion | Prem Kumar | Head of SCI Hyderabad per a third-party profile; co-led the CSIR-IICT agro MoU **[E]** |
| Agro evaluator | Prasad N. Chandala | Co-inventor of a 2021 patent on a pyroxasulfone pyrazole intermediate (Incor Renovis) **[E]**. Cocreate now holds a pyroxasulfone 95% "manufacture for export" registration (TF072) **[E]**. Whether that regioselectivity question exists in their process is `[UNVERIFIED]` |
| Commercial counter-signer for agro | Sudheer Kumar | CEO Agro Chemicals **[E]** |
| Pricing gate | Senior Manager, R&D Program & Commercialization (Keka 92735) | Decides whether a fee is passed through into a customer-funded quote **[E]** |
| Influencer | Dr Javed Iqbal | Chief Scientific Advisor; Dr. Reddy's-era stereo- and regio-control patents **[E]** |

**Possible first questions [I]:**
- **Pyrethroids.** The cis/trans acid half of pyrethroids is DeepRealm's chosen first-deal target (`research/synthesis/06-first-deal.md` §1A). Cocreate holds registrations for permethrin technical 92% "for Indigenous Manufacture" (TF076), deltamethrin technical 98% (TF072) and cypermethrin 5% EC (TF075) **[E]**. Whether Scimplify or its plants make the acid intermediate is `[UNVERIFIED]`.
- **Pyroxasulfone.** The pyrazole intermediate in Chandala's patent (`[UNVERIFIED]` that regioisomers matter there).
- **Indoxacarb.** Isomer drift, where the link to mechanism is indirect.

**What would change the rating:**
- *Upward*: one named tech-transfer failure in an agro or API step, or evidence that development fees are charged separately.
- *Downward*: confirmation that the agro chemistry is run by loan licensees who would not pass on a fee.

### 3.2 As a model: could DeepRealm run an asset-light "compute-first" version?

- **DeepRealm is already asset-light in Scimplify's sense.** It owns no plant; its scarce input is founder time (06-first-deal §1A) **[E]**.
- **The question is whether to take Scimplify's next step:** selling an *outcome* and taking a share of the product economics.
- **What transfers [I]:**
  - **Sell a priced outcome, not access.** The platforms that survived sell a risk-bearing result, not a tool ([07 Relevance](07-competitive-landscape.md#relevance-to-deeprealm)).
  - **Climb toward outcome-linked fees.** Examples are a fee per qualified process or a royalty per kg on an improved route ([08 Relevance](08-market-and-business-model-economics.md#relevance-to-deeprealm)). These need a counterparty that books product revenue, which in practice means a CDMO or a platform.
  - **Use partners as the execution layer.** Lab validation can be rented, much as Scimplify rents plants.
- **What does not transfer [I]:**
  - **Taking title.** Any version where DeepRealm buys or sells chemicals turns it into a working-capital business funded by bank lines it cannot get.
  - **A matching marketplace for computation.** That repeats Chemdex, CheMondis and Knowde.
  - **Assuming Indian buyers pay for compute.** R&D runs 0.3–1.5% of revenue, and there are zero mentions of modelling software in 20 annual reports (`research/industry/india-sector.md`, via [08 §7.2](08-market-and-business-model-economics.md#72-how-big-is-the-prize-per-project)) **[E]**.
- **Rating:** copy the selling discipline and the "science layer over rented execution" structure; do not copy the P&L.

---

## 4. Lessons for DeepRealm

1. **Price against gross profit per order, not revenue.**
   - The platform runs on gross margin. Zetwerk's CEO: "EBITDA is an output, gross margin is an input" **[E]**.
   - At 17% gross margin, a ₹3–6 lakh fee is 18–35% of the gross profit on a ₹1 Cr order **[D]**.
   - So target new molecules or high-value scale-ups, not reorders.
   - Payback test **[D]**: a 5% partner-cost cut on a ₹1 Cr order adds ₹4.15 lakh of gross profit, so a ₹3–6 lakh study pays back on ₹0.7–1.5 Cr of annual volume. That holds only if triage yields a saving of that size, which is an assumption.
2. **Lead with qualification speed and margin, not "avoid the failed batch".**
   - Well-contracted platforms push direct batch cost back to the plant. Zetwerk's warranty provision is INR 2.80 m, backed by risk-purchase and indemnity clauses **[E]**.
   - What Scimplify sells is speed: "two months" against about a year **[C]**.
   - Pitch triage as fewer pilot iterations and faster qualification **[I]**.
3. **Go where the molecular chemistry is, not where the growth story is.**
   - Within Scimplify that means the agro technical and pharma intermediate book, approached through the agro leadership and the VP R&D.
   - It does not mean the metals, AI or US sales teams, which own the fastest-growing but least mechanistic revenue **[E/I]**.
4. **Treat platforms as the 06-first-deal §6 channel, and settle attribution and IP first.**
   - Scimplify is structurally that channel: it carries quality liability, has thin margins and runs customer-funded development **[E]**.
   - It will white-label anything it resells **[I]**.
   - Agree branding, data rights and non-circumvention before the first job, because platforms rely on non-circumvention clauses themselves (Zetwerk) **[E]**.
5. **Never take title.**
   - "Asset-light" here still means ₹509 Cr of secured limits on $78M of equity, and negative operating cash flow at the listed benchmark **[E]**.
   - DeepRealm's version of taking title is an outcome guarantee. Keep it to the money-back clause already in 06-first-deal, never inventory or supply commitments **[I]**.
6. **Copy the evidence style.**
   - Scimplify sells with dated, specific qualification cases, named logos and customer-investors **[E]**.
   - DeepRealm's equivalent is one retrospective blind hit on a real, named reaction (06-first-deal §1A), published as a case.
7. **Check claims against filings, including partners' claims.**
   - Run-rate claims ran about 8–9x ahead of the last filing. Network counts went 30 → 500+. A "Computational Modelling" tile has no content behind it **[E]**.
   - Base partnership plans on what a counterparty files or ships, not on its deck.
8. **Stay below the ML layer and prove it.**
   - Route ranking (Chemstack RetroRank, Scira) is becoming a free platform feature **[C]**.
   - DeepRealm's defensible layer is barriers, selectivity and side-reaction pathways. It must be shown on one failure the buyer already knows, or platforms will treat it as optional R&D spend **[I]**.

---

## 5. Listening questions if DeepRealm meets Scimplify

Ask, listen and record; do not pitch. Each question tests a specific gap in this corpus.

1. When a process moves from your lab to a partner plant, what most often makes the first commercial campaign miss spec? Who absorbs the cost: you, the plant or the customer? (Tests the failure economics; [05 §4](05-operating-model-and-unit-economics.md#4-who-carries-which-risk).)
2. In the last twelve months, how many tech transfers needed a route or work-up change after the pilot batch?
3. Is development work invoiced separately, bundled into the per-kg price, or a mix? Who approves an outside study on a customer-funded project?
4. Do your quality agreements with partner plants include back-to-back warranties or risk-purchase rights, and do they hold against small plants?
5. For the agro technicals you hold export registrations for (for example pyroxasulfone, chlorantraniliprole, permethrin), where is the chemistry run: your lab, a partner plant or a loan licensee?
6. What did the boscalid referee-lab finding and the indoxacarb stereoisomer requirement actually require of your team?
7. What does "Computational Modelling" on Scinode mean today: which tools, which people, which partners?
8. Have you ever paid an outside party for mechanistic or computational chemistry work? What made it worth it, or not?
9. Which customers ask for impurity fate or purge arguments in their qualification packs, and in which segments?
10. If an outside technical partner contributed to a customer project, how would you want it to appear: under your brand or theirs, and who would own the results?
11. Roughly how is revenue split between custom manufacturing, catalogue or traded supply, metals, and agro?
12. What runs at Halol, at the Gujarat R&D site and at the Hanumangarh factory address: owned, leased or partner capacity?
13. Before a pilot batch, what retrospective test would make your R&D team trust a prediction?
14. What would make a three-week, fixed-price answer on one reaction step useful, and what would make it useless?
