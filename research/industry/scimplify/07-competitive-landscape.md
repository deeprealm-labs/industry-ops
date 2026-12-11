# Scimplify competitive landscape: chemical sourcing, managed manufacturing and distribution platforms

As of 2026-12-11. Stream: competitive landscape. Companion data: `data/competitors.csv` (103 fact rows covering 38 companies, long format, one fact per row, each with `source_url` and `as_of`). Extracts of key sources: `sources/text/competitors-*.txt`.

Evidence conventions: **company claim** = the company's own site, press release or founder interview. **Third party** = press, aggregators (Inc42/Tofler/Tracxn/CB Insights), analysts (Sacra, Contrary) or filings. A "search snippet" is a search-engine summary of a page I could not open in full. Calculations are marked *derived*. Items from memory that I could not source are marked [UNVERIFIED].

Currency: INR 1 crore = 10 million INR. The *derived* USD/INR rate of 84.3 comes from Inc42's own conversion of Elchemy's round ("$5.6 Mn (INR 47.2 Cr)", 2024-11-25). I apply it only to FY25 (Apr 2024 to Mar 2025) figures. Indian FY ends 31 March.

Search budget: the shared web-search quota ran out partway through this stream. Several rows therefore rest on one source or on search snippets, and the **Gaps** section lists them.

## 1. Summary

- **Four business models compete for the same buyer spend.**
  1. **Listing marketplaces and directories** (IndiaMART, Tradeindia, Knowde, ChemicalBook, Pharmaoffer). Revenue comes from supplier subscriptions.
  2. **Transactional marketplaces** that match buyers and sellers per order (ChemDirect, BluePallet, CheMondis, Pinpools, Kemiex). Most are now dead, dormant or small.
  3. **Platforms that take title to the goods and add managed manufacturing** (Scimplify, Mstack, Atomgrid, Distil, NuSynth, Elchemy, OfBusiness, Zetwerk). They earn the spread between buy and sell prices.
  4. **Incumbent distributors** (Brenntag, Univar/ChemPoint, IMCD, Azelis). They earn roughly 23–25% gross margin and 6–10% EBITA margin (FY2025; see section 5).
- **Marketplaces that only list and match have mostly failed or shrunk:**
  - Chemdex shut in December 2000 (closure announced 2000-12-06).
  - CheMondis was closed by Lanxess on 1 May 2026.
  - BluePallet shows 3 employees on Tracxn (2026-05-31).
  - ChemDirect has had no news since 2023.
  - The survivors became software or data vendors (Knowde's master-data-management (MDM) software, Kemiex, Covalo, ChemAnalyst) or started taking title.
- **Taking title is not enough by itself.** Molbase (Shanghai, Nasdaq-listed) turned into a chemical trader with **0.10% gross margin in H1 2020 and 0.83% in H1 2021**. Nasdaq suspended its ADSs on 2022-09-07 and the delisting took effect on 2022-11-07 (Form 25-NSE).
- **The best-funded R&D-led entrants since 2022 have added in-house R&D or process chemistry.** The sourcing and distribution players (Elchemy, Covvalent) show no such evidence.
  - Mstack: Chemstack AI and Hyderabad labs.
  - Scimplify: SciNode.
  - Atomgrid calls itself "R&D-focused".
  - Distil: "a 19-member team of scientists and engineers" (Zawya press release). That is the whole team, not R&D alone.
  - NuSynth: "going back to first principles".
- **Scimplify leads its Indian peers on scale, by about 4–9x on like-for-like filed revenue.** Do not compare its company run-rate claim with peers' filed numbers.
  - **Like-for-like, MCA-derived (Inc42 financials pages, fetched 2026-12-11):**
    - Scimplify (Cocreate Global Technologies): ₹204.3 Cr in FY25, about $24.2M (*derived*).
    - Covvalent: ₹49.1 Cr in FY25.
    - Elchemy: ₹37.3–44.1 Cr in FY25. The same page gives both figures.
    - Atomgrid: ₹26.2 Cr in FY25.
    - Mstack's Indian entity: ₹22.2 Cr in FY24 (the latest year shown).
    - Local files: `sources/text/opmodel-inc42-financials.txt` lines 82–121 and `sources/text/opmodel-peer-inc42-*-financials.txt`.
  - **Company claims (not filed):**
    - Scimplify: about $200M annualised run rate (company figure via TechCrunch, 2026-10-14). That run rate is about 8x the FY25 filed figure, which is consistent with the claimed ~3x YoY growth but unaudited.
    - Distil: about $7M in annual sales (press release, 2025-09).
    - Mstack: discloses no absolute revenue.
  - **OfBusiness** is the only Indian player with a larger chemicals book. Inc42 (2026-10-30) gives "chemicals" revenue of ₹3,663 Cr in FY26 (+4%). A secondary blog's FY25 figure of ₹2,592 Cr for "chemicals & petroleum" conflicts with the ~₹3,520 Cr (*derived*) that Inc42's +4% implies. This is a commodity trading line inside a larger B2B commerce and lending business.

## 2. Map of models

| Model | How it makes money | Who carries inventory and quality risk | Examples | 2026 status of the model |
|---|---|---|---|---|
| Listing marketplace or directory | Supplier subscriptions, advertising, leads | Supplier | IndiaMART, Tradeindia, ChemicalBook, Knowde (early), Pharmaoffer, Chemxpert (data) | Survives, at low revenue per supplier |
| Transactional marketplace | Commission on each order | Supplier, with the platform as agent | Chemdex (1999–2000), ChemDirect, BluePallet, CheMondis, Pinpools | Mostly closed, dormant or pivoted |
| Supplier software or data | Software subscription | n/a | Knowde MDM, Kemiex, Covalo, Elemica, ChemAnalyst | Survives; acquisitions by PE (Elemica, Scientist.com) |
| Platform that takes title, sourcing only | Buy–sell spread | Platform | Elchemy, Molbase (late), OfBusiness chemicals, ECHEMI | Works at scale only with credit or own manufacturing (OfBusiness); fails at commodity margins (Molbase) |
| Managed manufacturing / custom synthesis platform | Spread on custom-made product plus development fees | Platform, with partner plants | Scimplify, Mstack, Atomgrid, Distil, NuSynth, Covvalent, Zetwerk (engineered goods) | The current VC-funded cohort |
| Incumbent distributor | Gross margin on supplier-exclusive lines plus technical service | Distributor | Brenntag, Univar/ChemPoint, IMCD, Azelis | Mature; 2025 margins under pressure |

## 3. India: direct and adjacent competitors

### 3.1 Managed manufacturing and R&D-led platforms (closest to Scimplify)

| Company | HQ / founded | Model | Segments | Funding (latest) | Revenue / scale | Status | Sources |
|---|---|---|---|---|---|---|---|
| **Scimplify** (reference) | Bengaluru | Managed manufacturing; ATOMS platform; SciNode AI | Pharma, agro, personal care, flavours and fragrances, industrial; moving into semiconductor, energy and defence materials | $25M strategic round led by Hitachi Ventures, 2026-10; ~$250M post-money (person familiar); $80M total equity | ~$200M annualised run rate, ~3x YoY; EBITDA-positive for the past two months; 1,000+ customers; 500+ facilities (company figures via TechCrunch, 2026-10-14; the 2025-03 claim was "5,000 factories run by over 200 manufacturers"). Filed FY25 revenue ₹204.3 Cr, net loss ₹25.4 Cr (Inc42, MCA-derived) | Growing | TechCrunch 2026-10-14; TechCrunch 2025-03-12; Sacra; Inc42 financials |
| **Mstack** | Houston and Bengaluru / 2022 | Cross-border custom manufacturing with partner plants; Hyderabad R&D labs; Chemstack AI | Oil and gas, coatings, water treatment, home and personal care; agro and pharma planned | $40M Series A, 2024-10 (Lightspeed, Alphawave), "along with" HSBC Innovation Banking debt. Entrackr does not say whether the $40M includes the debt. Valuation $90–100M per Reuters via Entrackr. Reported $100M Series B *target* (Axios Pro headline, 2025-09) | No company figure. Indian entity filed ₹22.2 Cr revenue in FY24 (Inc42, MCA-derived; US entity not covered). Claims "tenfold increase in revenue and operational profitability" and 100+ enterprise customers (2025-09-25) | Growing (company claim); Series B close not found | Entrackr 2024-10-04; ecommercenews.asia 2025-09-25; Inc42 financials |
| **Atomgrid** | Bengaluru / 2023 [founding year UNVERIFIED] | "full-stack specialty chemicals platform focused on integrating the value chain": distribution, R&D, own products | Pharma, agro, personal care, flavours and fragrances (Sacra) | $7M pre-Series A in equity and debt, 2026-01 (A99 lead; SIDBI, Trifecta, RevX debt); ₹10 Cr seed 2024-05 | Filed FY25 revenue ₹26.2 Cr, PAT −₹2.7 Cr (Inc42, MCA-derived). >50% of revenue from exports; 150+ customers in 15 countries; targets ~3x FY26 over FY25 (company claims) | Growing (company claim) | Entrackr 2026-01-13; Entrackr 2024-05-08; Inc42 financials |
| **Distil** | India (city unverified) / 2021 per Zawya press release (other sources conflict) | R&D-led, asset-light; "15+ SME partner plants" [UNVERIFIED: not in the Entrepreneur article cited in the CSV] | Paints and coatings, plastics, construction chemicals; Sacra adds personal care and polymers | $7.7M Series A, 2025-09 (Jungle Ventures and CE-Ventures lead; Rubamin, Mayank Singhal, India Quotient participated); $10.8M total (Entrepreneur India, 2025-09-23) | Claims ~$7M annual sales, 100+ enterprise customers, a 19-member team of scientists and engineers; guided $25–30M topline and breakeven within 12 months | Growing (company claim) | Entrepreneur India 2025-09-23; Zawya press release |
| **NuSynth Technologies** | Bengaluru / 2026 | Develops proprietary processes in-house, then scales with Indian manufacturing partners; R&D plus AI | Pharma and electronics chemicals | ₹36.5 Cr (~$4M) seed, 2026-10 (Avaana, Shastra VC) | Pre-revenue or undisclosed | New entrant | Inc42 2026-10-13 |
| **Covvalent** | US and Gurugram / 2022 | "tech-enabled managed marketplace" for specialty chemicals | Specialty chemicals sourcing | $4.3M seed, 2022-11-28 (Nexus) | Filed FY25 revenue ₹49.1 Cr, PAT ₹26.5 lakh (Inc42, MCA-derived) | Operating at least through FY25 (filed accounts); no later round found | Inc42 2022-11-28; Inc42 financials |
| **Carbanio** | Hyderabad / undated | Listing marketplace (9M+ listed chemicals) plus logistics; CarbanioPlus "AI-driven custom manufacturing" | Academic labs (1,300+ research organisations), pharma, agro | Not found | ZoomInfo estimate $5.3M (uncorroborated) | Status unverified | Indian Chemical News (search snippets) |

NuSynth's Inc42 coverage names Distil, Scimplify and Mstack as the comparable set. Atomgrid's Entrackr coverage names Scimplify and Covvalent. Sacra names Atomgrid, Mstack and Distil as Scimplify's competitors. These are the same names the brief lists, confirmed by third parties.

### 3.2 Distribution and B2B commerce players with chemicals exposure

| Company | Model | Chemicals relevance | Key numbers | Sources |
|---|---|---|---|---|
| **Elchemy** (BizInBiz Technologies Pvt Ltd), Delhi NCR, 2021 | "tech-powered marketplace and distribution platform"; cross-border exports from Indian makers | Direct overlap with Scimplify's sourcing business, without manufacturing | $5.6M Series A, 2024-11 (Prime, InfoEdge). FY25 revenue ₹37.3–44.1 Cr: the Inc42 page's FAQ text says ₹44.1 Cr (FY24 ₹36.8 Cr) and its headline card says ₹37.3 Cr. FY25 net loss ₹2.2–2.6 Cr, also inconsistent. Treat as unresolved until an MCA filing is read | Inc42 2024-11-25; Inc42 financials page |
| **OfBusiness** (OFB Tech), Gurugram | Takes title to bulk raw materials, sells smaller lots on credit; own manufacturing; Oxyzo lending arm | "Chemicals & petroleum" revenue line | FY26 operating revenue ₹20,645 Cr, net profit ₹724 Cr, EBITDA ₹769 Cr at ~4% margin (Inc42, 2026-07-29). A later Inc42 piece (2026-10-30) gives FY26 consolidated operating revenue of ₹20,472 Cr and **chemicals revenue of ₹3,663 Cr (+4%)**. A secondary blog with no cited primary gives chemicals & petroleum of ₹2,592 Cr in FY25 and ₹1,561 Cr in FY24; this conflicts with Inc42's implied FY25 of ~₹3,520 Cr (*derived*). IPO of up to $800M planned; DRHP filing not verified | Inc42 2026-07-29; Inc42 2026-10-30 (local `sources/text/market-ofbusiness-infra-market.txt`); unlistedzone |
| **Zetwerk**, Bengaluru (**listed**: stock-market debut 2026-10-23 per Inc42) | Managed manufacturing of engineered goods, plus an "ecosystem" segment, which Inc42 calls a "managed marketplace and digital trade platform" (₹6,539 Cr, 41.1% of FY26 revenue). The "Terra91" brand name is [UNVERIFIED] | **Zetchem Supply Chain Services Pvt Ltd**: incorporated 2022-07-15, activity "Manufacturing of Chemical Products", paid-up capital ₹1 lakh. Its link to Zetwerk is *inferred* from a director's other directorships (search snippet). No public chemicals revenue. Sacra says Scimplify co-founder Salil Srivastava previously led Zetwerk's chemicals vertical | FY26 operating revenue ₹15,913 Cr; net loss ₹1,606 Cr (Inc42 2026-08-15, from the UDRHP); adjusted EBITDA margin 2.65% (Inc42 2026-10-23) | Inc42; Tofler; local `sources/text/market-zetwerk.txt` |
| **Bizongo**, Mumbai | Packaging and raw-material procurement | Inc42 (2023-10-05) reports nearly 50 layoffs a day after a nearly $50M Series E led by Schroders Adveq. Inc42 says the cuts "likely" reflect a shift toward raw materials and metals procurement. Sacra says Scimplify co-founder Sachin Santhosh previously worked at OfBusiness and Bizongo | — | Inc42 2023-10-05; Sacra |
| **Moglix** | MRO procurement platform | Serves chemical **manufacturers as customers** (maintenance, repair and operations supplies, packaging). **No chemical-sourcing line found** | — | business.moglix.com/industry/chemical |
| **IndiaMART** | Listing marketplace; supplier subscriptions | Chemicals is one category; "~56 industries" and "no single industry exceeds ~8% of paying suppliers" are [UNVERIFIED] (no source cited) | "paying suppliers at the end of the quarter were 221K" (Q3 FY26) | IndiaMART Q3 FY26 release |
| **Tradeindia** (Infocom Network Pvt Ltd), New Delhi, 1996 | Listing marketplace | Generic B2B; no chemicals vertical data | — | Messe Frankfurt exhibitor profile |
| **Chemxpert** (Lifescience Intellipedia), Noida | Data platform covering APIs, suppliers, patents and regulatory information | Intelligence tool, **not a marketplace** | Claims 2M+ supplier/buyer records | chemxpert.com/about |
| **ChemXchange** (Chemical Weekly) | Directory of Indian chemical makers | Probably the "ChemX" in the brief [match UNVERIFIED] | — | chemicalweekly.com/chemXchange |

**Brief items not found:** "Vama", "Pi Green" and a standalone "ChemX" platform did not appear in a targeted search (2026-12-11). They may not exist as chemical-sourcing platforms, or they are too small to show up.

## 4. Global: digital platforms

| Company | HQ / founded | Model | Funding / valuation | Scale / revenue | Status (as of) | Sources |
|---|---|---|---|---|---|---|
| **Knowde** | San Francisco Bay Area (Contrary) / 2017 | Started as a marketplace with supplier storefronts. Now sells supplier and distributor software (AI master data management, storefronts, used by e.g. Quadra and Palmer Holland). "A chemical supplier on Knowde pays a flat fee to create its online storefront" | $72M Series B 2021-08 (Coatue); $60M Series C 2024-08 (Blue Cloud, Point72, Socium, Sequoia); $175M total per Digital Commerce 360. That does not reconcile with Contrary's ~$91M total at 2023-12 plus $60M, which gives ~$151M (*derived*). Valuation undisclosed | 8,000+ suppliers, 180K+ products, ~1.2K quotes/month (Contrary, 2023-12). Revenue undisclosed | Operating; moving toward software (2025-08 Palmer Holland deal) | Contrary; DC360 |
| **ChemDirect** | Green Bay, WI / 2018 | Marketplace with Schneider logistics | Series A 2022 led by Schneider; total $5.84M (CB Insights) vs ">$10M" (another source) | GMV target ~$40M by end-2023 (DC360 snippet) | No news after 2023; status unclear | DC360; CB Insights |
| **BluePallet** | Chicago, relocating to Austin (2021) / 2020 | Marketplace | $5M 2021-10 (led by Vinmar Ventures, TechCrunch); $8.3M 2022-02 (Gradient) [2022 round not re-verified] | Tracxn: 3 employees (2026-05-31) | Likely dormant (third-party snippet) | TechCrunch 2021; Tracxn snippet |
| **CheMondis** | Cologne (Lanxess subsidiary) / launched 2019-01 | Marketplace owned by a corporate (Lanxess) | Lanxess-funded | At launch (2019-01-30) "more than 200 companies have already registered" (CHEManager). The "~12% of the EU's 22,000 chemical companies" figure from a snippet is [UNVERIFIED] | **Closed 2026-05-01**; no reason given | CHEManager 2026-05-06 |
| **Pinpools** | Düsseldorf / 2016 | Marketplace plus tender software; independent | — | ~750 registered buyers and suppliers; 23K products (2020); €10M turnover in 2018 (Italian trade page) | Status unverified | CHEManager 2020 (snippet) |
| **Kemiex** | Zurich | Marketplace plus procurement software plus market intelligence (nutrition, pharma, agro raw materials) | CME Group took a stake (2023-02) | — | Operating (last news 2023) | CHEManager 2023-02-24 |
| **Covalo** | Zurich / 2021 spin-out of Clariant's Chemberry | Personal-care ingredient data and search platform | €3.5M extension 2026 (Hi inov, HTGF) | Acquired Cosmetitrovo (Italy), 2024-11/12 | Operating; consolidating | Clariant 2021; BeautyMatter |
| **Molbase / Molecular Data Inc.** | Shanghai | Chemical e-commerce that became **direct-sales trading** (99.9% of revenue) | Nasdaq IPO 2019-12-30: 11.5M ADSs at $5.38; $61.2M gross per Davis Polk; $55.4M net per a later prospectus | H1 2020 revenue RMB 4,438.2M at **0.10% gross margin**; H1 2021 RMB 1,461.1M (US$226.3M) at 0.83%; H1 2021 net loss RMB 32.5M | ADSs suspended 2022-09-07; delisting effective 2022-11-07 (Form 25-NSE) | SEC 6-K (local extract) |
| **ECHEMI** | Qingdao / 2015 | Cross-border marketplace plus trading and warehousing | Series A2: Xinli Capital, Mountain View Capital (Dealroom snippet) | Claims 130K buyers and 24K suppliers; claims ICIS top-50 distributor listing (2025) | Operating (company PR) | Company PRs |
| **ChemicalBook** | China / 2006 | Chemical information database plus "procurement group" trading service (since 2016) | — | — | Operating | chemicalbook.com |
| **ChemAnalyst** | India/US / ~2016 | Price and market-intelligence subscription (250–500+ commodities) | — | — | Operating; not a marketplace | chemanalyst.com |
| **ChemHub** | — | Several unrelated small entities share the name (ChemHubs, ChemTradeHub, ChemHub International CRO/CMO) | — | — | No material player identified | Search results |
| **Elemica** | US / 2000 (founded by chemical majors) | Supply-chain network software | Acquired by Thoma Bravo (2016); "Secured growth capital from Eurazeo" (company timeline, 2021–2026 entry) | Company page says "connecting thousands of companies". The "450+ customers, including 39 of the top 100" figure is not on the page [UNVERIFIED] | Operating | elemica.com/why-elemica/about-us |

### 4.1 Pharma: API/CDMO sourcing and R&D outsourcing brokers

| Company | HQ / founded | Model | Key facts | Sources |
|---|---|---|---|---|
| **Pharmaoffer** | Netherlands (Haarlem per CB Insights; PR datelined Amsterdam) / 2016 | API, excipient and (since 2024-02) CDMO marketplace. Sellers pay membership; buyers free | "About half of registrations get declined" (CEO, Outsourced Pharma 2024-09-03). Revenue "from the sellers – CDMOs"; buyers register free. At launch the company claimed "more than 80,000 pharma professionals on a monthly basis" and activity in "200+ countries" (PR Newswire, 2024-02-15). The earlier "140K+ monthly users in 185 countries" was not found [UNVERIFIED] | PR Newswire 2024-02-15; Outsourced Pharma 2024-09-03 |
| **Scientist.com** | San Diego area | Private R&D outsourcing marketplaces for pharma, run as procurement layers | $24M 2017 (5AM) [UNVERIFIED]. Agreed to be **acquired by GHO Capital** 2025-09-16; closing reported 2025-11-20 (Business Wire, search snippet). Price undisclosed | NIH CREx blog 2025-09-16; Business Wire 2025-11-20 (snippet) |
| **ChemPartner PharmaTech** | Shanghai (SZSE:300149) | CRO/CMO that runs its own labs, not a broker | FY2025 revenue CNY 1.13bn (+17.0%), after CNY 970.2M (−14.8%) in FY2024; TTM to 2026-09-30 CNY 1.27bn (StockAnalysis, fetched 2026-12-11) | StockAnalysis |

"Molecule/ChemPartner" in the brief most likely refers to Shanghai ChemPartner. It is an operator CRO, not an asset-light broker.

## 5. Incumbents: the distributor benchmark

| Company | FY2025 revenue | Gross margin | EBITA margin | Status | Sources |
|---|---|---|---|---|---|
| **Brenntag** (Germany) | €15,171.5M (−6.6% reported) | 25.26% (StockAnalysis); operating gross profit ~€3.8bn | Operating EBITA €929.3M, **6.1%** (*derived*: 929.3 / 15,171.5; 6.8% in 2024) | Cost cuts. 2026 operating EBITDA guidance was €1.15–1.35bn (2026-03), raised to €1.25–1.40bn and then on 2026-08-07 to €1.35–1.45bn (company ad hoc notices, via search) | Brenntag AR 2025; local file `sources/text/opmodel-benchmark-stockanalysis-etr-BNR-income.txt` line 36 |
| **IMCD** (Netherlands) | €4,779M (+5% at constant currency) | 25.0% (*derived*: 1,194 / 4,779) | Operating EBITA €498M, ~10.4% (*derived*) | Slowing (operating EBITA −3% cc, −6% reported) | Euronext release 2026-02-18 (body not retrievable; figures via release snippets and European Coatings 2026-02-20; local `sources/text/market-imcd-fy2025.txt`) |
| **Azelis** (Belgium) | ~€4.1bn (−2.4% reported; +1.3% at constant currency) | 23.6% (24.5% in 2024) | Adjusted EBITA €411M, 10.0% (company-stated) | Margin pressure from mix | Azelis release 2026-02-19 |
| **Univar Solutions** (US; ChemPoint is its e-distribution unit) | Private since the take-private | — | — | Apollo take-private completed 2023-08-01 at $36.15/share; enterprise value ~$8.1bn (Wikipedia, secondary) | PR Newswire 2023-08-01 |

The incumbent model is the ceiling to measure against. These are the most efficient specialty distributors in the world, and even they earn about 23–25% gross and 6–10% EBITA margins across their portfolios (FY2025). A managed-manufacturing platform that resells undifferentiated product should expect to sit below that band. Molbase is the floor at about 0–1% gross margin. A platform can get above the band only if it owns the process (custom synthesis, process IP) and so captures a share of the manufacturer's margin.

## 6. Failures, pivots and why

| Case | What happened | Evidenced reason | Lesson |
|---|---|---|---|
| **Chemdex / Ventro** (US, 1997–2000) | Peak market cap ~$7bn (Wikipedia) to "approaching $10 billion" (2000 trade report), on minimal revenue. Announced the closure of Chemdex and Promedix on 2000-12-06, with ~235 positions cut across Chemdex, Promedix and Ventro. FY2000 loss $618.1M (search snippets of contemporaneous coverage). Pivoted to marketplace software | "Chemdex failed to attract enough suppliers to interest buyers" (Computerworld, "Autopsy of a Dot Com"). "Took title end-to-end", ">30 competing science marketplaces" and "too ambitious" were not found on re-check [UNVERIFIED] | Without supplier liquidity, a marketplace burns cash quickly |
| **ChemConnect** (US, 1995–2000s) | Survived the crash by consolidating (Envera 2001, CheMatch 2002; per the AUEB case study, not re-opened). ICE later bought its commodity trading business [UNVERIFIED] | Commodity chemicals suit an exchange; the value ended up in trading infrastructure | Commodity chemicals can be traded on an exchange; specialty chemicals cannot |
| **CheMondis** (Lanxess, 2019–2026) | Closed 2026-05-01 | No reason published | Even a corporate-backed neutral marketplace failed. Suppliers do not want a neutral middleman |
| **BluePallet** (US) | Raised ~$13M in 2021–22 (*derived*: 5 + 8.3); 3 employees by 2026-05 (Tracxn snippet) | Not published | Same pattern |
| **ChemDirect** (US) | GMV target ~$40M for 2023; silent since then | Not published | Pure marketplace GMV stays small |
| **Molbase** (China) | Marketplace became trading (99.9% of revenue); gross margin 0.1–0.8%; delisted 2022 | SEC 6-K | Taking title on commodity-like products earns no margin; scale cannot fix this |
| **Knowde** (US) | From marketplace to software and data for suppliers and distributors (MDM, Palmer Holland, Quadra) | Contrary: large suppliers can build their own storefronts; industry slow to digitise | The marketplace becomes a software business |
| **Covalo / Chemberry** | Clariant's internal platform spun out; now a data platform consolidating rivals (Cosmetitrovo) | — | Ingredient discovery works as a data product |
| **Bizongo** (India) | Layoffs after a big round; refocused on raw materials and metals | Inc42 inference | Indian B2B commerce players move toward commodities with working-capital intensity |
| **Elchemy** (India) | Feb-2023 goal of "$5 Bn" of business with SME manufacturers by 2026, against FY25 revenue of ₹37.3–44.1 Cr (~$4.4–5.2M *derived* at 84.3) | Inc42 | Treat founder volume claims as aspirations, not data |

## 7. Differentiation among the current Indian cohort

| Dimension | Scimplify | Mstack | Atomgrid | Distil | NuSynth | Elchemy |
|---|---|---|---|---|---|---|
| Primary buyer | Global manufacturers (pharma, agro, personal care; now semiconductor, energy, defence) | Enterprises; company cites customers in North America, India, China and the Middle East (2025-09). "Mid-to-large North American" [UNVERIFIED] | Global; >50% exports | Coatings, plastics, construction chemicals | Pharma and electronics | Global importers |
| Takes title | Yes (Sacra: sells product, pays partner plants) | Yes (custom manufacturing) [mechanics UNVERIFIED] | Yes (distribution plus own products) | Yes [UNVERIFIED] | Planned | Yes ("distribution platform") [title transfer UNVERIFIED] |
| Owns process R&D | Labs plus SciNode AI | Hyderabad labs (25+ scientists); Chemstack AI (retrosynthesis ranking, Bayesian optimisation) | "R&D-focused" | 19-member team of scientists and engineers (company PR) | Core thesis ("first principles") | No |
| Manufacturing | 500+ partner facilities | Partner plants in India and elsewhere | Partner plants | SME partner plants ("15+" [UNVERIFIED]) | Indian partners | Supplier plants |
| Reported scale (company claim) | ~$200M run rate (2026-10) | "10x", undisclosed | ~3x FY26 target | ~$7M sales (2025-09) | — | — |
| Filed revenue (Inc42, MCA-derived) | ₹204.3 Cr FY25 | ₹22.2 Cr FY24 (Indian entity) | ₹26.2 Cr FY25 | Not checked | n/a | ₹37.3–44.1 Cr FY25 |
| Total funding | ~$80M equity (company, 2026-10) | $40M Series A plus undisclosed HSBC debt | ~$8.2M incl. debt (*derived*: $7M + ₹10 Cr ≈ $1.2M) | $10.8M | ~$4M | ~$7.6M (*derived*: $5.6M + $2M) |

*Derived* capital efficiency: Scimplify's ~$200M run rate on ~$80M of equity is about 2.5x revenue per equity dollar. Its ~$250M post-money valuation is about **1.25x run-rate revenue**. On its last *filed* revenue (FY25, ₹204.3 Cr ≈ $24.2M at 84.3) the multiple is about **10x**, but that year ended 18 months before the round. Investors are pricing it like a distributor or trader only if the run-rate claim holds. Both figures depend on unconfirmed company and "person familiar" numbers.

## What this teaches about the business model

1. **The money is in taking title and owning the process, not in matching.** Most transactional marketplaces in this map have failed, stalled or turned into software: Chemdex, CheMondis, BluePallet, ChemDirect and Knowde. The survivors (IndiaMART, Pharmaoffer) charge suppliers subscriptions rather than taking a cut of each order. Specialty chemical purchases depend on specification and qualification and are repeat buys. Once a buyer qualifies a supplier, the platform loses its role. Contrary puts it this way: "Knowde's primary competitor continues to be pen and paper."
2. **Taking title alone turns into trading margins.** Molbase's 0.1–0.8% gross margin shows the floor. Indian filed numbers point the same way: Covvalent's FY25 net margin was 0.5% and Elchemy's −6.0% (Inc42 cards). A managed-manufacturing platform's margin comes from three things a trader does not have:
   - custom synthesis that no catalogue supplier makes;
   - process development and tech transfer to partner plants;
   - quality, compliance and documentation risk the buyer would otherwise carry.
   This is why the whole 2022–2026 cohort is adding labs and "AI R&D".
3. **The distributor benchmark caps the economics.** IMCD and Azelis earn about 23–25% gross margin and about 10% EBITA margin after decades of exclusive supplier contracts. Brenntag earns 6.1% operating EBITA (*derived*) on €15.2bn. A new platform's sustainable gross margin likely sits in a similar or lower band unless its process IP is real [margin for Scimplify and its peers undisclosed; see Gaps].
4. **India's specific edge is China+1 supply plus spare SME capacity.** It shows up in export-heavy revenue: Atomgrid >50% exports; Scimplify's US share ~30%; Elchemy is fully cross-border. US-facing entrants (Mstack, Scimplify US) sell to North American buyers and make the product in India.
5. **Working capital and credit decide who reaches scale.** OfBusiness pairs commerce with lending (Oxyzo) and its own manufacturing. It reached a ₹20,645 Cr revenue business at a ~4% EBITDA margin (FY26). Financial services produced "nearly 55% of combined segment PBT" (Inc42, 2026-10-30). Scale is achievable, but the commerce margins are thinner than a distributor's, and lending carries much of the profit.
6. **Valuation evidence is mixed. Do not assume distribution multiples.** Scimplify is at ~1.25x its claimed run rate but ~10x its last filed (FY25) revenue (both *derived*). Mstack's reported $90–100M valuation (Reuters via Entrackr, 2024-10) is far above its Indian entity's FY24 revenue of ₹22.2 Cr (~$2.7M). Its US entity's revenue is unknown, so no multiple can be computed. The data support a revenue-multiple framing only if the run-rate claims are true.
7. **Founder claims run ahead of filings.** Elchemy's "$5 Bn by 2026" compares with ~$4.4–5.2M of FY25 revenue. Mstack's "10x" and Distil's "$25–30M in 12 months" have no filed numbers behind them. Rely on MCA filings (Tofler, TheKredible, Inc42 MCA-derived) wherever they exist.

## Relevance to DeepRealm

| Role | Assessment |
|---|---|
| **Customer** | **Plausible, best fit.** Managed-manufacturing platforms earn their margin from process development and tech transfer to SME partner plants with weak R&D. Impurity and by-product formation, route selection and scale-up surprises are exactly where they lose time and margin. Mstack (agro and pharma plans, Hyderabad lab), Atomgrid, Distil and NuSynth are small enough to buy a scoped by-product-triage engagement. Scimplify is the largest but has its own labs. |
| **Channel** | **Plausible.** One platform touches hundreds of partner plants: Scimplify claims 500+ facilities (company claim, 2026-10); Distil's "15+" is [UNVERIFIED]. Bundling a "pre-tech-transfer by-product and impurity triage" into a platform's onboarding of a new custom molecule would reach many plants through one contract. Incumbent distributors (Brenntag, IMCD, Azelis, ChemPoint) sell supplier-made products and have little use for reaction-mechanism work, so they are not a channel. |
| **Partner** | **Possible with NuSynth.** Its thesis ("proprietary processes", "first principles", R&D plus AI) is the closest in spirit. It would be either a natural design partner or an eventual competitor. |
| **Competitor** | **Partial overlap.** Mstack's Chemstack AI (retrosynthesis ranking, Bayesian experiment optimisation) and Scimplify's SciNode are machine-learning and agentic R&D tools. No company in this map was found offering first-principles quantum-chemistry barrier, transition-state or rate calculations [absence of evidence, not confirmed]. The risk is that these platforms add impurity prediction to their own AI stacks. |
| **Model to copy** | **Mostly no.** The lesson from the marketplace failures is: do not build a matching marketplace. The relevant pattern is Pharmaoffer and Knowde selling paid software and data to the supply side, and the managed-manufacturing platforms selling a risk-bearing outcome rather than access. |

## Open questions

1. Did Mstack close its targeted $100M Series B (Axios Pro, 2025-09)? At what valuation?
2. What gross margin does any managed-manufacturing platform actually earn? No company in the cohort discloses it. MCA filings for Scimplify's Indian entity and for Atomgrid and Distil could give a COGS/revenue ratio.
3. Covvalent filed FY25 accounts (₹49.1 Cr revenue). Has it raised since 2022, and is it still independent?
4. Why did Lanxess close CheMondis? Look for Lanxess annual-report commentary.
5. What does Zetchem Supply Chain Services actually do, and what is its revenue? Is it part of Zetwerk's Terra91 ecosystem segment?
6. Which OfBusiness chemicals figure is right? Inc42 gives ₹3,663 Cr for FY26, and a blog gives ₹2,592 Cr for FY25. Check the DRHP once filed.
7. Is BluePallet dormant? Has ChemDirect been sold or shut down?
8. Do Mstack, Scimplify or Atomgrid offer impurity or by-product prediction as a product?

## Gaps

- **Search budget exhausted** during this stream. Univar's last public revenue (FY2022), Knowde's latest status, Distil's HQ and founding year, the Pinpools and Kemiex 2024–26 status, and the Bizongo article date were not verified.
- **Paywalled or blocked:** Axios Pro (Mstack), the GlobeNewswire Mstack release (403), SEC direct download (the SEC requires contact details in the User-Agent, which I did not send for privacy reasons; I used a WebFetch extraction instead), Tracxn, PitchBook, Crunchbase, YourStory (403).
- **Inconsistent aggregator data:**
  - Elchemy FY25 revenue appears as both ₹44.1 Cr and ₹37.3 Cr on the same Inc42 page.
  - ChemDirect funding: $5.84M vs >$10M.
  - Distil founding year: 2021, 2023 or 2024. The Zawya PR says "Founded in 2021".
  - OfBusiness FY26 operating revenue: ₹20,645 Cr (Inc42 2026-07-29) vs ₹20,472 Cr (Inc42 2026-10-30).
  - Knowde total funding: $175M (DC360) vs ~$151M (*derived* from Contrary plus the Series C).
- **OfBusiness chemicals revenue** comes from a secondary blog with no cited primary source.
- **No disclosed gross margins** for any Indian managed-manufacturing startup.
- **Leads not confirmed [UNVERIFIED]:**
  - Brenntag HQ Essen; IMCD HQ Rotterdam; Azelis HQ Antwerp; Univar HQ Downers Grove, IL.
  - Univar FY2022 net sales of ~$11.5bn.
  - Elemica's "sale to Eurazeo around 2018": **contradicted**. Elemica's own timeline says "Secured growth capital from Eurazeo" (2021–2026 entry).
  - ICE's purchase of ChemConnect's trading business around 2007.
  - Knowde initially taking a per-transaction commission (a CB Insights-type snippet said so; Contrary says seller subscriptions).

## Sources

All fetched or searched on 2026-12-11 unless stated. Local extracts are in `sources/text/competitors-*.txt`.

- TechCrunch, "Scimplify raises $25M…", 2026-10-14: https://techcrunch.com/2026/10/14/scimplify-raises-25m-to-challenge-chinas-grip-on-critical-materials-with-ai/ (local: `sources/text/competitors-scimplify-techcrunch.txt`)
- TechCrunch, "Scimplify raises $40M…", 2025-03-12: https://techcrunch.com/2025/03/12/scimplify-raises-40m-to-help-manufacturers-access-specialty-chemicals
- Sacra, Scimplify profile (undated; data to 2026-10): https://sacra.com/c/scimplify/
- Entrackr, Mstack $40M, 2024-10-04: https://entrackr.com/2024/10/speciality-chemical-startup-mstack-raises-40-mn-led-by-lightspeed-and-alphawave (local: `sources/text/competitors-mstack-2024-2025.txt`)
- eCommerceNews Asia, Mstack Chemstack AI, 2025-09-25: https://ecommercenews.asia/story/mstack-launches-chemstack-ai-to-speed-up-chemical-manufacturing
- Axios Pro (headline only), 2025-09-24: https://www.axios.com/pro/supply-chain-deals/2025/09/24/specialty-chemicals-startup-mstack-targets-100m-fundraise
- Entrackr, Atomgrid $7M, 2026-01-13: https://entrackr.com/snippets/specialty-chemicals-startup-atomgrid-raises-7-mn-in-pre-series-a-10994068 (local: `sources/text/competitors-atomgrid-entrackr-2026-01.txt`)
- Entrackr, Atomgrid seed, 2024-05: https://entrackr.com/2024/05/atomgrid-raises-rs-10-cr-in-seed-round-led-by-merak-ventures
- YourStory, Distil Series A, 2025-09: https://yourstory.com/2025/09/speciality-chemicals-startup-distil-7-million-jungle-ventures ; Zawya PR: https://www.zawya.com/en/press-release/companies-news/ce-ventures-backs-global-speciality-chemicals-platform-xqj3xru6
- Inc42, NuSynth, 2026-10-13: https://inc42.com/buzz/speciality-chemicals-startup-nusynth-raises-%E2%82%B936-5-cr-from-avaana-capital-shastra-vc/ (local: `sources/text/competitors-nusynth-inc42-2026-10.txt`)
- Inc42, Covvalent seed, 2022: https://inc42.com/?p=369962
- Inc42, Elchemy Series A, 2024-11-25: https://inc42.com/buzz/elchemy-bags-5-6-mn-funding-to-widen-global-customer-base-for-indian-chemical-manufacturers ; Inc42 Elchemy financials: https://inc42.com/company/elchemy/financials/ (local: `sources/text/competitors-elchemy-inc42.txt`)
- Indian Chemical News, Carbanio: https://www.indianchemicalnews.com/chemical/carbanio-launches-carbanioplus-10815
- Inc42, OfBusiness FY26, 2026-07-29: https://inc42.com/buzz/ipo-bound-ofbusiness-fy26-profit-jumps-21-yoy-to-%e2%82%b9724-cr/ ; Unlistedzone, 2026-01-27: https://unlistedzone.com/ofbusiness-the-quiet-b2b-giant-powering-indias-sme-supply-chain ; Inc42 IPO plan: https://inc42.com/buzz/ofbusiness-set-to-file-drhp-for-800-mn-ipo-by-mid-november/ (local: `sources/text/competitors-ofbusiness.txt`)
- Inc42, Zetwerk FY26: https://inc42.com/?p=568770 ; Tofler, Zetchem: https://www.tofler.in/zetchem-supply-chain-services-private-limited/company/U24100KA2022PTC163875 (local: `sources/text/competitors-zetchem-tofler.txt`)
- Inc42, Bizongo layoffs: https://inc42.com/buzz/a-day-after-50-mn-fundraise-bizongo-lays-off-50-employees
- Moglix chemical industry page: https://business.moglix.com/industry/chemical
- IndiaMART Q3 FY26 release, 2026-01-20: https://corporate.indiamart.com/2026/01/20/indiamart-intermesh-limited-releases-q3fy26-results-reports-consolidated-revenue-rs-402-crore-representing-a-growth-of-13/
- Chemxpert: https://chemxpert.com/about ; Chemical Weekly ChemXchange: https://chemicalweekly.com/chemXchange
- Contrary Research, Knowde (updated 2023-12-15): https://research.contrary.com/company/knowde ; Digital Commerce 360, 2024-08-15: https://www.digitalcommerce360.com/2024/08/15/chemicals-marketplace-company-knowde-gets-60-million/ (local: `sources/text/competitors-knowde-contrary-dc360.txt`)
- Palmer Holland–Knowde, 2025-08: https://techintelpro.com/news/ai/enterprise-ai/palmer-holland-partners-with-knowde-for-ai-powered-product-knowledge-platform
- ChemDirect: https://www.indianchemicalnews.com/general/lite/b2b-online-marketplace-chemdirect-closes-series-a-funding-round-13979 ; https://www.digitalcommerce360.com/2023/06/16/chemdirect-upgrades-its-b2b-marketplace-with-more-payment-options/amp/
- BluePallet: https://techcrunch.com/2021/10/19/bluepallet-raises-5m-to-take-its-chemical-industry-marketplace-global ; Tracxn (snippet): https://tracxn.com/d/companies/bluepallet/__n5JmNm9VBEy_mMtjDQH-LB-NirTChB89K9pHbP7texA
- CHEManager, CheMondis closure, 2026-05-06: https://chemanager-online.com/de/news/lanxess-stellt-marktplatz-chemondis-ein (local: `sources/text/competitors-chemondis-shutdown-chemanager.txt`)
- Pinpools: https://www.chemanager-online.com/node/420750 ; Kemiex/CME: https://chemanager-online.com/de/news/cme-group-beteiligt-sich-an-kemiex
- Covalo: https://www.clariant.com/de/Corporate/News/2021/03/Introducing-Covalotrade-Clariantrsquos-former-ingredient-search-platform-Chemberry-expands-its-visio ; https://beautymatter.com/articles/covalo-acquires-italian-competitor-cosmetitrovo
- Molecular Data (Molbase) 6-K H1 2021: https://www.sec.gov/Archives/edgar/data/1758736/000182912621011044/moleculardata_6k.htm (local: `sources/text/competitors-molbase-6k-h1-2021.txt`); Nasdaq notice: https://www.prnewswire.com/news-releases/molecular-data-inc-receives-nasdaq-notification-301574851.html
- ECHEMI PR: https://news.marketersmedia.com/echemi-announces-expanded-global-chemical-sourcing-solutions-for-international-b2b-buyer/89190355
- ChemicalBook: https://www.chemicalbook.com/AboutUS_EN.aspx ; ChemAnalyst: https://chemanalyst.com/ChemAnalyst/AboutUs
- Pharmaoffer CDMO launch: https://prnewswire.com/news-releases/pharmaoffer-combats-medicine-shortages-by-unveiling-expansion-into-cdmos-marketplace-302062077.html ; Outsourced Pharma: https://www.outsourcedpharma.com/doc/the-cdmo-chase-has-gone-digital-is-it-safe-0001
- Scientist.com / GHO: https://crex.nih.gov/blog/2025/09/16/scientist-com-announces-agreement-to-be-acquired-by-gho-capital-partners
- ChemPartner PharmaTech revenue: https://stockanalysis.com/quote/she/300149/revenue/
- ChemPoint IngredientPoint, 2025-03-12: https://news.univarsolutions.com/2025-03-12-ChemPoint-Unveils-New-Digital-Platform-for-the-Food,-Nutrition,-and-Personal-Care-Industries?asPDF=1
- Elemica: https://elemica.com/why-elemica/about-us/
- Chemdex: https://www.pharmaceuticalonline.com/doc/ventro-pulls-the-plug-on-chemdex-promedix-onl-0003 ; https://www.techdirt.com/2002/01/03/whatever-happened-to-ventro/ ; ChemConnect case: https://e-learning.dmst.aueb.gr/mis/Cases/Chemconnect/Case/overview.htm
- Added during verification (fetched 2026-12-11):
  - Inc42 financials pages (MCA-derived): https://inc42.com/company/scimplify/financials/ , https://inc42.com/company/covvalent/financials/ , https://inc42.com/company/atomgrid/financials/ , https://inc42.com/company/mstack/financials/ . Local: `sources/text/opmodel-inc42-financials.txt`, `sources/text/opmodel-peer-inc42-*-financials.txt`.
  - Inc42, OfBusiness segments, 2026-10-30: https://inc42.com/?p=578616 (local `sources/text/market-ofbusiness-infra-market.txt`).
  - Inc42, Zetwerk debut, 2026-10-23: https://inc42.com/features/zetwerk-makes-its-market-debut-can-scale-alone-widen-its-thin-margins/ (local `sources/text/market-zetwerk.txt`).
  - Entrepreneur India, Distil, 2025-09-23: https://india.entrepreneur.com/news-and-trends/distil-bags-77-mn-in-series-a-led-by-jungle-ventures-and/497442
  - Inc42, Bizongo layoffs, 2023-10-05 (same URL as above).
  - Molbase IPO: https://www.davispolk.com/experience/molecular-data-61-2-million-ipo-and-nasdaq-listing ; Form 25-NSE: https://www.sec.gov/Archives/edgar/data/1758736/000135445722000599/mkddelistreason.txt (search snippet).
  - Chemdex: https://www.computerworld.com/article/1358070/autopsy-of-a-dot-com-2.html ; https://en.wikipedia.org/wiki/Chemdex (search snippet).
  - CheMondis launch, 2019-01-30: https://chemanager-online.com/en/news/lanxess-launches-online-marketplace
  - Brenntag guidance raise (ad hoc notice, search snippet): https://live.deutsche-boerse.com/news/EQS-Adhoc-Brenntag-SE-publishes-preliminary-operating-EBITDA-for-the-second-quarter-of-2026-and-increases-its-guidance-for-the-financial-year-2026-a7fecfbc-d893-4193-ae96-5532c08ed9f2
  - Scientist.com closing: https://www.businesswire.com/news/home/20251120289047/en (search snippet)
- Brenntag: https://annualreport.brenntag.com/en/to-our-shareholders/key-financial-figures ; https://www.brenntag.com/en-au/media/news/brenntag-reports-fullyear-2025-financial-results.html ; StockAnalysis (local `sources/text/opmodel-benchmark-stockanalysis-etr-BNR-income.txt`)
- IMCD FY2025, 2026-02-18: https://live.euronext.com/en/products/equities/company-news/2026-02-18-imcd-reports-ebita-eur-498-million-2025
- Azelis FY2025, 2026-02-19: https://www.azelis.com/en/news/full-year-2025-results-azelis-delivers-strong-cash-flow-growth-challenging-markets-0
- Univar/Apollo, 2023-08-01: https://www.prnewswire.com/news-releases/univar-solutions-completes-transaction-with-apollo-funds-301890468.html

## Verification log

**2026-12-11. An adversarial fact-check of this dossier and `data/competitors.csv`.**

**Method.** About 45 load-bearing claims were re-checked. Each was checked against local extracts (`sources/text/competitors-*.txt`, `opmodel-*`, `market-*`) or by re-opening the cited URL with WebFetch. The shared web-search quota ran out partway through. Claims that could not be re-opened keep their original labels.

### Confirmed unchanged

- **Scimplify, TechCrunch 2026-10-14:** $25M all-equity round led by Hitachi Ventures; Henkel and Teknor Apex; $250M post-money (person familiar); $80M total equity; ~$200M run rate, ~3x YoY; EBITDA-positive for two months; 1,000+ customers; 500+ facilities; US ~30%.
- **Scimplify, other sources:** Series B $40M at ~$150M post (TechCrunch 2025-03-12). Sacra competitor set Atomgrid, Mstack, Distil.
- **Mstack:** $40M Series A; $90–100M valuation per Reuters via Entrackr; founded 2022; Chemstack AI and the Hyderabad lab claims.
- **Atomgrid:** $7M equity plus debt (2026-01-13). Seed ₹10 Cr from Merak (2024-05-08).
- **NuSynth:** ₹36.5 Cr seed; "first principles" quote.
- **Distil:** $7.7M Series A, $10.8M total, $25–30M topline guidance.
- **Elchemy:** $5.6M Series A.
- **OfBusiness:** FY26 ₹20,645 Cr, ₹724 Cr profit, 4% EBITDA.
- **Zetwerk:** FY26 ₹15,913 Cr and ₹1,606 Cr loss (UDRHP).
- **Zetchem:** Tofler facts.
- **IndiaMART:** 221K paying suppliers.
- **Knowde:** Series C and the flat-fee storefront quote.
- **BluePallet:** $5M round led by Vinmar.
- **CheMondis:** closure on 2026-05-01.
- **Molbase:** H1 2020 and H1 2021 revenue, gross margins and net loss (SEC 6-K extract); suspension on 2022-09-07.
- **Chemdex:** 2000-12 closure, ~235 cuts, FY2000 loss $618.1M.
- **Distributors:** Brenntag FY2025 sales, EBITA and gross margin. IMCD revenue, gross profit and EBITA. Azelis revenue, −2.4% reported, 23.6% gross margin, €411M EBITA.
- **Others:** Univar $36.15/share on 2023-08-01; Covalo €3.5M led by Hi inov (2026-04-02); Pharmaoffer CDMO launch 2024-02-15 and the "about half of registrations get declined" quote; Scientist.com/GHO agreement 2025-09-16.
- **Derived arithmetic:** 1.25x, 2.5x and the 84.3 INR/USD rate (47.2 Cr / $5.6M).

### Corrected

1. **Apples-to-oranges scale comparison.** The dossier set Scimplify's unaudited ~$200M run rate against peers' filed FY25 revenue and said peers had "undisclosed" revenue. The corpus already held Inc42 MCA-derived figures:
   - Scimplify FY25 ₹204.3 Cr, net loss ₹25.4 Cr;
   - Covvalent FY25 ₹49.1 Cr;
   - Atomgrid FY25 ₹26.2 Cr;
   - Mstack's Indian entity FY24 ₹22.2 Cr.

   The summary, sections 3.1 and 7, and the CSV now compare like with like. The gap is ~4–9x, not ~40x.
2. **Covvalent "status unverified".** It filed FY25 accounts, so the dossier now says operating through FY25.
3. **Elchemy ₹44.1 Cr presented as the figure.** Inc42's headline card says ₹37.3 Cr. The dossier now reports a range everywhere, and the derived $5.2M becomes $4.4–5.2M.
4. **OfBusiness chemicals.** Inc42 (2026-10-30) gives FY26 chemicals revenue of ₹3,663 Cr (+4%). That conflicts with the blog's FY25 ₹2,592 Cr. Both are shown, Inc42 is preferred, and the conflict is flagged.
5. **Lesson 6 premise is false for Mstack.** A $90–100M valuation on ~$2.7M of Indian-entity FY24 revenue is not a distribution multiple. Scimplify's multiple on filed FY25 revenue is ~10x. The lesson was rewritten as "evidence mixed".
6. **Lesson 1 overgeneralised.** "Every pure matching marketplace has failed" ignored IndiaMART and Pharmaoffer. Chemdex is also cited elsewhere as taking title. The lesson was softened, and the Contrary quote replaced with the verbatim "Knowde's primary competitor continues to be pen and paper."
7. **Summary bullet "every well-funded entrant since 2022 has added R&D".** Covvalent and Elchemy contradict it. Narrowed to the R&D-led cohort.
8. **Distil "19-member R&D team".** The PR says "19-member team of scientists and engineers". "15+ SME plants" is not in the cited Entrepreneur article and is now [UNVERIFIED]. Founding year 2021 per the Zawya PR.
9. **Mstack "$40M A (incl. debt)".** Entrackr says the debt came "along with" the round and does not say whether it is included. "Mid-to-large North American enterprises" is not in the cited sources and is now [UNVERIFIED].
10. **Zetwerk.** Now listed (debut 2026-10-23). "Terra91" is not in Inc42's segment description and is now [UNVERIFIED]. The Zetchem–Zetwerk link is labelled inferred.
11. **Brenntag 2026 guidance stale.** €1.15–1.35bn was raised to €1.35–1.45bn (2026-08-07; ad hoc notice via search snippet). Brenntag and Azelis margins relabelled: the Brenntag margin is derived, and Azelis's 10.0% is company-stated, not derived.
12. **ChemPartner stale.** FY2024 revenue was replaced by FY2025 CNY 1.13bn (+17%).
13. **Pharmaoffer "140K+ monthly users in 185 countries".** Not found. Replaced with the launch PR figures (80,000+ monthly, 200+ countries). Haarlem relabelled as the CB Insights figure.
14. **Molbase.** IPO sized at $61.2M gross per Davis Polk, not "~$62M". Delisting effective 2022-11-07 added.
15. **Chemdex.** Peak market cap given as ~$7–10bn. "Took title end-to-end", ">30 competing marketplaces" and "too ambitious" were not found and are [UNVERIFIED]. Only "failed to attract enough suppliers" is verified (Computerworld).
16. **Elemica.** "450+ customers / 39 of top 100" is not on the cited page, so it is [UNVERIFIED]. Eurazeo provided growth capital (2021–2026), not a 2018 sale, so the lead is contradicted.
17. **Other fixes:**
    - CheMondis "12% of EU companies" marked [UNVERIFIED]; the launch-time figure is "more than 200 companies".
    - IndiaMART "~56 industries / ~8%" marked [UNVERIFIED].
    - Bizongo article dated 2023-10-05; Inc42's "likely" framing kept.
    - Scimplify founder backgrounds attributed to Sacra (Santhosh: OfBusiness and Bizongo; Srivastava: Zetwerk chemicals).
    - Knowde HQ given as Bay Area; its funding totals do not reconcile.
    - Scientist.com closing (2025-11-20) added; the $24M 2017 round marked [UNVERIFIED].
    - Section 1 EBITA band changed from 5–10% to 6–10%.

### Not re-verified (search quota exhausted)

- ChemDirect: funding and GMV target.
- BluePallet: $8.3M 2022 round and the Tracxn headcount.
- Pinpools and Kemiex.
- ECHEMI claims.
- Carbanio.
- Covalo/Cosmetitrovo.
- Moglix, Chemxpert, ChemXchange.
- The Univar EV.
- The OfBusiness $800M IPO plan.
- Atomgrid founding year, now marked [UNVERIFIED].
- The Axios Mstack headline.
- An August 2026 aggregator report that Mstack was "in talks to raise at least $30 million". This is a search snippet only, not added as a fact.
