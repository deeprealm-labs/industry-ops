# Scimplify: corporate identity and financials

Stream: CORPORATE IDENTITY & FINANCIALS. Written 2026-12-11. All sources fetched 2026-12-11 unless stated.
Local copies sit in `sources/text/` (prefix `corpfin-`, plus files saved by parallel streams, cited by name) and `sources/api/`.
Machine-readable tables: `data/financials.csv`, `data/entities.csv`.

Conventions. INR crore (Cr) = 10 million INR. Indian FY ends 31 March (FY25 = 1 Apr 2024 to 31 Mar 2025).
USD/INR uses ECB reference rates from the Frankfurter API (`sources/api/corpfin-usd-inr-frankfurter.json`):
83.38 (28 Mar 2024), 85.44 (31 Mar 2025), 96.35 (16 Jul 2026), 95.16 (14 Oct 2026), 92.78 (10 Dec 2026);
FY25 average of daily rates 84.54 (`sources/api/corpfin-usd-inr-fy25-series.json`).
"derived" means my arithmetic. `[UNVERIFIED]` means no source supports it.
"Company claim" means the company or its founders said it. "Third party" means press, data aggregators or investors.

---

## 1. Bottom line

- **One Indian operating company, founded in 2023, not 2019.** Scimplify is the brand of **Cocreate Global Technologies Private Limited**. Its CIN is U20119KA2023PTC179006 (earlier U21009KA2023PTC179006), it was incorporated on 22 Sep 2023 in Bengaluru, and its registered office is L73, 15th Cross Rd, Sector 6, HSR Layout, Bengaluru 560102. The website, MCA aggregators and the GLEIF LEI register all agree.
- **No offshore parent flip is visible.** No holding company is on record. GLEIF reports no parent, and the July 2026 shareholders are the two founders, VC funds and an ESOP pool. There is one known foreign subsidiary, **Scimplify Chemtech FZ-LLC (UAE)**. There are also offices in Delaware (US), Tokyo and Jakarta, but their legal entities are unnamed.
- **Only two years of filed accounts exist.**
  - FY24 was a 6-month first period: operating revenue ₹17.74 Cr and net loss ₹1.95 Cr.
  - FY25 had operating revenue of about ₹200 Cr (₹204.3 Cr total revenue), a net loss of ₹25.38 Cr and an Inc42-estimated EBITDA of –₹21.1 Cr. Expenses were 112% of revenue.
  - As of July 2026 FY26 had not been filed. I found no FY26 figure in any aggregator as of 11 Dec 2026.
- **Run-rate claims since then come only from the founders and are large.** In October 2026 co-founder Sachin Santhosh claimed about $200M annualised revenue (≈ ₹1,900 Cr/yr, derived), "tripling" over a year, and two months of positive EBITDA (TechCrunch 2026-10-14). Against FY25 actuals this is about an 8x jump in USD terms ($200M vs FY25 total revenue of ≈ $24.2M) or about 9x in INR terms (₹1,903 Cr vs ₹204 Cr; the gap is rupee depreciation), measured from the FY25 average to October 2026, i.e. over roughly 18–24 months (derived). Treat it as a claim until FY26 and FY27 filings land.
- **Gross margin cannot be derived from public data.** The cost-of-materials and purchases-of-stock-in-trade lines sit behind paywalls (Tofler Pro, Zauba, Tracxn, TheKredible).
  - The structure looks like trading or managed manufacturing, not owned plants. Expenses exceed revenue, the company says it owns no plants, Tofler lists "Wholesale Trading in Chemical … Manufacture of chemicals" as its activity, and it buys finished material from listed manufacturers (the Umiya Tubes tungsten-oxide orders, §6.4).
  - The business is highly working-capital-intensive. FY24 operating cash flow was –₹17.37 Cr on ₹17.74 Cr of revenue.
- **Debt is real but its size is unknown.** *[Superseded 2026-12-11 by the Addendum, §A.4: the reconciled register shows 19 charges ever registered. 14 are open, totalling ₹509.25 Cr of secured limits (not drawn debt), and 5 are satisfied. All holders are named.]* Original text: there are 15 registered charges (10 open; latest 16 Oct 2025), and borrowings grew 364% in FY25. Venture Intelligence lists **Alteria Capital** and **InnoVen Capital** among its funders. I found no evidence of Stride Ventures or Trifecta.

---

## 2. Legal entity

### 2.1 Indian operating company

| Attribute | Value | Source (as-of) |
|---|---|---|
| Legal name | COCREATE GLOBAL TECHNOLOGIES PRIVATE LIMITED | Website footer and terms: "Scimplify (Cocreate Global Technologies Pvt. Ltd.)" (scimplify.com/termsofuse, 2026-12-11); Inc42, Tracxn, Tofler, SiliconANGLE ("Scimplify, officially Cocreate Global Technologies Pvt Ltd.", 2026-10-14) |
| CIN (current) | U20119KA2023PTC179006 (NIC 20119, basic chemicals) | Tofler: "The Corporate Identification Number (CIN) of Cocreate Global Technologies Private Limited is U20119KA2023PTC179006" (2026-12-11); Tracxn |
| CIN (earlier) | U21009KA2023PTC179006 (NIC 21009, pharmaceuticals) | Zaubacorp, Qorpiq, GLEIF `registeredAs` (LEI record last updated 2025-12-19) |
| Incorporated | 22 Sep 2023, RoC Bangalore, Karnataka | Tofler: "incorporated on 22 September, 2023"; Zaubacorp; GLEIF creationDate 2023-09-21T21:00Z (= 22 Sep IST) |
| Registered office | L73, 15th Cross Rd, Sector 6, HSR Layout, Bengaluru 560102 | Tofler, Zaubacorp, GLEIF; website footer |
| Earlier address | Bno 62/3, G-64, SNN Raj Grandeur, Kodichikkanahalli, Bommanahalli, Bengaluru 560068 | Tracxn "Registered Address" (stale). GLEIF records a legal-address change effective 2025-12-17 |
| GST address (trade name "SCIMPLIFI") | 445, 2nd Floor, 17th Cross Road, Bengaluru 560102; GSTIN 29AALCC3311J1ZM; registered 20/10/2023 | knowyourgst.com (2026-12-11) |
| LEI | 8945000O5UCRFOS3N972 (issued 2024-02-14; next renewal 2027-02-14; fully corroborated) | GLEIF API (`sources/api/corpfin-gleif-cocreate.json`) |
| Capital | Authorised ₹35.0 lakh; paid-up ₹15.88 lakh. An earlier snapshot showed ₹20 lakh / ₹14.39 lakh | Tofler (current); Zaubacorp and Qorpiq (earlier) |
| Principal activity (aggregator) | "Wholesale Trading in Chemical and Chemical related products, Manufacture of chemicals and chemical products" | Tofler |
| Last AGM on record | 29 Sep 2025 (approves FY25 accounts) | Tofler |
| Charges | "15 charges registered, 10 still open; the latest was created on 16 Oct 2025." Lenders are not shown. *Stale Qorpiq snapshot (between 31 Jan and 25 Jun 2026); see Addendum §A.4: 19 charges ever, 14 open (₹509.25 Cr), all holders named* | Qorpiq via WebFetch (2026-12-11) |
| Company email | COSEC@SCIMPLIFY.COM | Tofler |
| Holding company | "No holding company on record"; GLEIF direct-parent lookup returns 404 (none reported) | Qorpiq; GLEIF API |

**Name history.** At seed stage the brand was "Scimplifi". The Entrackr headline of 7 Dec 2023 reads "Scimplifi raises $3.67 Mn in seed round", and the GST trade name is still SCIMPLIFI. By the August 2024 Series A coverage it had become "Scimplify".

**Founding date confusion.** Inc42's profile says "Founded in 2022", while its FAQ and every news source say 2023. TechCrunch (14 Oct 2026) writes "the startup, founded in 2023". Forbes (12 Mar 2025) quotes Santhosh co-founding "in India last September", which is wrong by a year if read literally. MCA incorporation is **22 Sep 2023**. The founders did talk to 3one4 before incorporation: a 3one4 LinkedIn post describes "whiteboarding their business model with 3one4 Capital before incorporation" (`sources/text/deals-linkedin-company-page.txt`).

### 2.2 Subsidiaries, offices and affiliates

| Entity or location | What is known | Source | Confidence |
|---|---|---|---|
| **Scimplify Chemtech FZ-LLC** (UAE) | Listed as a subsidiary of Cocreate. The website's UAE office is "FOB51778 Compass Building, Al Shohada Road, AL Hamra Industrial Zone-FZ, Ras Al Khaimah", which is a RAK free-zone address | Tofler "Subsidiary Companies" (2026-12-11); scimplify.com/contact-us | Medium-high |
| Indonesia subsidiary (name unknown) | TechCrunch (12 Mar 2025): Scimplify "has subsidiaries in Dubai and Indonesia". Office at Jl. Yusuf Adiwinata No. 32/34, Gondangdia, Menteng, Jakarta Pusat | TechCrunch 2025-03-12; contact page | Medium (existence); name unknown |
| US office | "16192 Coastal Highway, Lewes, Delaware 19958". This is a registered-agent-style address, which suggests a Delaware entity whose name was not found. TechCrunch (Oct 2026) mentions "local teams in the U.S." | contact page; TechCrunch 2026-10-14 | Entity existence [UNVERIFIED] |
| Japan office | "Kanda Building 2F, 3-10-2 Nihonbashi-Hamacho, Chuo-ku, Tokyo, 103-0007"; entity name not found | contact page | Entity existence [UNVERIFIED] |
| Scimax Agrosciences Private Limited | Shares 2 directors with Cocreate (both founders). **CIN U20219KA2025PTC211766** (the CIN year segment indicates a 2025 incorporation, derived), registered at the same address as Cocreate: "L73, 15th Cross Rd,Sector 6,Bangalore South,Bangalore,Karnataka,560102" (Zaubacorp "Companies with Similar Address", `sources/text/corpfin-zauba-cocreate.txt` lines 553–555, fetched 2026-12-11). Ownership relationship not found. It may be the vehicle for the agrochemical branded and formulation business [UNVERIFIED] | Qorpiq "linked companies" (2026-12-11); Zaubacorp | Existence and CIN: medium-high. Relationship [UNVERIFIED] |
| Zwittor Manufacturing Private Limited | CIN U20119TS2023PTC174496, incorporated 30 Jun 2023 in Hyderabad, paid-up ₹10 lakh, director Salil Srivastava. Tofler status "Strike Off" | Zaubacorp; Tofler company network | High (facts); its link to Scimplify is unclear |
| Foodsource Agro Pvt Ltd (UP); Unbranded Global Technology Pvt Ltd (KA) | Listed as connected through Salil Srivastava. Zauba shows a 14 Nov 2023 date that may be his cessation | Tofler, Qorpiq, Zaubacorp | Low relevance |
| Zetchem Supply Chain Services Pvt Ltd (U24100KA2022PTC163875) | Salil Srivastava was a director, with a 31 Mar 2023 date on Zauba (likely his cessation). Zetchem appears to be Zetwerk's chemicals entity (inferred, see `sources/text/competitors-zetchem-tofler.txt`) | Zaubacorp | Shows where the founder came from: Zetwerk chemicals |

**Parent flip check.** I found no Delaware or Singapore holding company. The cap-table aggregators (Inc42 and Tracxn, 17 Jul 2026) name the Indian company's shareholders directly: "Srivastava Salil Kumar, 3one4 Capital Fund IV, and Accel India VII Mauritius Limited" are the top three. Investors hold through Mauritius and Netherlands vehicles ("Bertelsmann Nederland"). In other words the Indian company **is** the holding company. The US entity, if there is one, looks like a sales and operations subsidiary. Its name and ownership are open questions.

### 2.3 Offices and facilities (company website, 2026-12-11)

| Type | Location |
|---|---|
| HQ / registered office | L73, 15th Cross Rd, Sector 6, HSR Layout, Bengaluru 560102 |
| Bengaluru lab | Roach Lifescapes "BLR District", Suites 03 & 04, Block B, Arehalli village, Attibele Hobli, Anekal 562106 |
| Hyderabad office | 11th floor, Sanali Spazio, Madhapur 500081 |
| Hyderabad lab | Building No. 270, Touchstone Building, Genome Valley Rd, Turkapally 500078 |
| Other India offices | Gurugram (ENKAY Centre, Udyog Vihar Ph V); Mumbai (Community Coworks, Andheri East); Vadodara (73 East Avenue, Sarabhai Campus) |
| Overseas | Ras Al Khaimah (UAE), Lewes DE (US), Tokyo (JP), Jakarta (ID) |

Source: `sources/text/corpfin-site-contact.txt` lines 44–88.

**No owned manufacturing plant was reported.**
- TechCrunch (12 Mar 2025) says Santhosh "is considering acquiring one or two chemical factories".
- In October 2026 the production model is still partner plants: "network of more than 500 manufacturing facilities" and "About 90% of Scimplify's manufacturing currently takes place in India" (TechCrunch 2026-10-14).
- For the US, Teknor Apex will be "a manufacturing partner", not an acquisition (Entrepreneur India, Global Venturing, Oct 2026).
- The Hyderabad R&D facility was set up before March 2025. Bertelsmann's Rohit Sood cites "the establishment of a cutting-edge R&D facility in Hyderabad" (Indian Chemical News, Series B release). The August 2024 Series A release already mentions "research labs in Genome Valley" (Hans India, `sources/text/people-hansindia-898227.txt`), so a Hyderabad lab existed by August 2024.

---

## 3. Founders, directors, people

| Person | Role | Background (source) |
|---|---|---|
| Salil (Kumar) Srivastava | Co-founder; called "cofounder and CEO" at seed (Inc42, Dec 2023). Whole-time director, DIN 08760481, on board since 22 Sep 2023 | ITC, then led Zetwerk's chemicals vertical (Hans India, Aug 2024; arr.club says that vertical reached $20M revenue, an unverified third-party claim). Largest shareholder at 19.4% (Inc42 cap table, 17 Jul 2026) |
| Sachin Santhosh | Co-founder and public spokesperson. Whole-time director, DIN 09487893, since 22 Sep 2023 | IIT Madras (materials science), Credit Suisse, then OfBusiness and Bizongo (Entrepreneur India, Feb 2026; Hans India). Also founder of RemAssis (Tracxn); ex-director of Remassis Solutions Pvt Ltd (Zauba) |
| Dheeraj Dhingra | Co-founder (not a director) | Ex-Zetwerk (TechCrunch 2025-03-12) |
| Hersh Manek | Named co-founder from October 2026 coverage onward (Inc42, Global Venturing, Entrepreneur, Open) | Not in 2023–2025 coverage. Treat as a later addition to the founder list |
| Prasad Narasimhulu Chandala | Chief Scientist | Inc42 people page (third party) |
| Sudheer Kumar | CEO, Agro Chemicals (appointed Nov 2025) | Tracxn news list citing Krishi Jagran, 28 Nov 2025 (third-party snippet) |

**The board is founders-only.** Every aggregator lists only two directors, Salil Srivastava and Sachin Santhosh ("Directors of COCREATE GLOBAL TECHNOLOGIES PRIVATE LIMITED are SRIVASTAVA SALIL KUMAR, and SACHIN SANTHOSH", Zaubacorp; Qorpiq: "Nobody has left the board since incorporation"). No investor nominee director appears in these MCA-derived lists; Zaubacorp does not state this explicitly, it is an inference from the director list. Investors may hold observer seats or protective rights through the CCPS terms [UNVERIFIED].

### 3.1 Headcount over time

| As of | Headcount | Basis | Source |
|---|---|---|---|
| Aug 2024 | ≈ 85 (derived: 236 ÷ 2.78) | Tracxn trend, "+178%" Aug 24 → Aug 25 | Tracxn (third party) |
| Mar 2025 | 150 employees; "more than 50 scientists based in two labs" | Company | TechCrunch 2025-03-12; Forbes 2025-03-12 |
| 31 Aug 2025 | 236 | Tracxn (likely EPFO-based) | Tracxn |
| 1 May 2026 | 248 (legal entity) | Tracxn | Tracxn |
| Oct 2026 | "about 340 people, including roughly 70 scientists"; SiliconANGLE says "50-person research team" | Company | TechCrunch 2026-10-14; PitchBook "340 total employees" |
| Dec 2026 | 426 (+4.67% over the last 90 days); LinkedIn "View all 436 employees", band 201–500 | Inc42 Datalabs; LinkedIn | Third party |

The India-only payroll counts (Tracxn 248 in May 2026) run below the company's group figure (340 in Oct 2026). The gap is consistent with overseas teams, contractors or hiring after May. Revenue per employee, derived: about $200M run-rate ÷ 340 ≈ **$590k per head** (claim-based). FY25 actual: ₹204 Cr ÷ about 150–236 staff ≈ ₹0.9–1.4 Cr per head (derived; note 236 is an August 2025 count, after FY25 closed, and FY25 average headcount was probably between the ≈ 85 of Aug 2024 and the 150 of Mar 2025, which would put revenue per head higher, ≈ ₹1.4–2.4 Cr, derived). Both figures fit a trading or managed-manufacturing business, not a services firm.

---

## 4. Financials from MCA filings

### 4.1 Reported figures (standalone, Cocreate Global Technologies Pvt Ltd)

| Line (₹ Cr) | FY24 (22 Sep 2023 – 31 Mar 2024, ~6 months) | FY25 (Apr 2024 – Mar 2025) | Source |
|---|---|---|---|
| Revenue from operations | **17.74** | **≈ 200** (reported as "Rs 200 crore", likely rounded) | Entrackr exclusive, July 2026: "operating revenue jumped more than 11X to Rs 200 crore from Rs 17.74 crore in FY24" |
| Total revenue (incl. other income) | 18.26 | **204.27** | Inc42 Datalabs JSON `total_revenue: 2042700000`; TheKredible snippet FY24 "₹18.26 crore" |
| Other income (derived) | ≈ 0.52 | ≈ 4.3 (imprecise: depends on rounding of the ₹200 Cr) | derived |
| Total expenses | 20.21 | **229.7** | Inc42 "Total Expenses ₹229.7 Cr"; FY24 from TheKredible snippet ("expenses of ₹20.21 crore") and Inc42 % change |
| EBITDA | n/a | **–21.1** (Inc42 estimate, "derived from its profit before tax, finance costs, and depreciation & amortisation") | Inc42 financials FAQ |
| Net profit (loss) | **–1.95** | **–25.38** | TheKredible snippet ("-₹1.95 Cr"); Entrackr ("losses also ballooned to Rs 25.38 crore") |
| Net profit margin | –10.7% | –12.4% | Inc42; Tofler change –1.74 pp matches (derived check) |
| Total assets | ≈ 49.8 (derived from +752.96%) | **424.7** | Inc42 |
| Cash from operations | **–17.37** | n/a | TheKredible snippet (third party) |
| Borrowings | n/a | +364.45% YoY | Tofler (level paywalled) |
| Net worth | n/a | +928.86% YoY | Tofler |

The figures are consistent with each other (derived checks):
- FY25 total revenue 204.27 minus total expenses 229.65 = –25.38, which equals the reported loss. This implies **no tax expense**.
- Inc42's percentage changes reproduce the FY24 figures: 204.27 ÷ 11.1867 = 18.26 and 229.65 ÷ 11.3632 = 20.21. The loss ratio (–25.38 vs –1.95) gives Inc42's "–1201.5%".
- CB Insights' "2024 revenue was $2.13M" equals ₹17.74 Cr at 83.38 INR/USD, so it is the same FY24 figure.

In USD (derived): FY25 total revenue ≈ **$24.2M** at the FY25 average of 84.54. FY24 operating revenue ≈ $2.1M.

### 4.2 What the cost lines reveal, and what they do not

- **Gross margin is not derivable.** The P&L split (cost of materials consumed, purchases of stock-in-trade, change in inventories, employee benefits, finance costs, D&A, other expenses) is paywalled on Tofler Pro, Zaubacorp, Tracxn (digits obfuscated in the page) and TheKredible (HTTP 530, blocked). Tofler shows only the change in gross margin, **+0.98 pp FY24→FY25**, not the level. I am reading its "Change" column this way because the net-margin change of –1.74 pp matches –12.42% minus –10.68%. Caveat (verification 2026-12-11): the same Tofler table shows ROCE change "-0.98" and operating-margin change "-0.06" (`sources/text/corpfin-tofler-cocreate.txt` lines 150–154); the units of those rows are not labelled, so the +0.98 pp gross-margin reading is plausible but not certain.
- **Below-EBITDA items in FY25 total ≈ ₹4.3 Cr** (derived: –25.38 minus –21.1): finance costs plus D&A, with tax zero. That is small relative to revenue, which fits an asset-light model with some interest-bearing working-capital debt.
- **Expenses of 112% of revenue (FY25), with total assets twice revenue.** Total assets of ₹424.7 Cr against ₹204 Cr of revenue (derived asset turnover 0.48x) are inflated by fresh equity cash. Funds raised by 31 Mar 2025 include the Series A (₹59 Cr in CCPS, about June–Aug 2024) and possibly some of the $40M Series B announced 12 Mar 2025. Entrackr and Ascendants later date the Series B to "August 2025", so the allotment may have fallen after year-end. Open question.
- **Working-capital intensity.** FY24 operating cash flow of –₹17.37 Cr on ₹17.74 Cr of revenue (derived: about –98% of sales) means almost every rupee of first-year revenue went into receivables or inventory. This is the main economic signature of a trading or managed-manufacturing model: the platform pays the contract plant (or holds the stock) before the customer pays. It explains the 15 secured charges.
- **Trading vs manufacturing.** The evidence points to a principal (buy-and-resell) model, revenue booked gross:
  - "We're an asset-light specialty chemicals manufacturer" (Santhosh, Forbes, 12 Mar 2025).
  - Sacra: "Its reported revenue reflects a chemical supply business with production costs, rather than a subscription fee for access to Scinode or a disclosed marketplace commission."
  - Tofler activity: wholesale trading plus manufacture.
  - Purchase orders placed on listed manufacturers (Umiya Tubes, §6.4).

  The split between traded goods and contract-manufactured goods (tolling, where Scimplify supplies inputs or IP) is not public.

### 4.3 FY26 and FY27: claims and estimates

| Date | Claim | Who says it | Type |
|---|---|---|---|
| 12 Mar 2025 | "now targeting annualised revenues of $100 million within the next 12 to 15 months" | Forbes (Prosser) paraphrasing founders | Company claim |
| Jun 2025 | "2024 was our first year … partnered with 200+ factories … began production at scale" | Salil Srivastava, Indian Chemical News interview | Company claim |
| Feb 2026 | Santhosh "notes that the company is approaching profitability" | Entrepreneur India | Company claim |
| 2 Apr 2026 (page shows "Updated 2 April, 2026"; original publication date not shown) | "recently crossed the significant milestone of ₹1000 crore in revenue"; period not stated; targets "Top 30 agrochemical companies in India by 2026" and "a ₹1000+ crore agrochemical business" | Krishi Jagran; reads as company-placed copy | Company claim, period unclear |
| 26 Mar 2026 | In talks to raise $30–40M at "around $300 million post-money" | ET via TelecomLive, "three people aware" | Third party |
| 9 Jul 2026 | Headline "Scimplify Targets Revenue Doubling, Bets on AI, Semiconductors, and Defence Chemicals" | Business Line, via Tracxn news list (body not retrieved) | Third-party snippet |
| Jul 2026 | "Scimplify has yet to file its financial statements for FY26" | Entrackr exclusive | Third party |
| 14 Oct 2026 | "annualized revenue run rate of about $200 million, tripling from a year earlier"; US run-rate "about $60 million from $10 million a year ago"; non-India customers ">more than half"; "EBITDA-positive for the past two months and expects to turn profitable after tax this month"; target "$400 million annualized revenue run rate over the next year" | Santhosh to TechCrunch | Company claim |
| ~early Dec 2026 | "scaling from an initial ₹2 lakh order to delivering over ₹800 crore worth of export-grade chemicals across 30 countries in just 22 months" | 3one4 Capital LinkedIn post (investor), about 1 week before 2026-12-11 | Investor claim; the 22-month window is not defined |

**Derived reconciliation (low confidence):**
- $200M at 95.16 is about ₹1,900 Cr a year, or about ₹159 Cr a month.
- "Tripling" implies about $67M (≈ ₹570–590 Cr a year) in October 2025.
- If revenue ramped roughly linearly between those points, and from about ₹17 Cr a month at FY25 average levels, FY26 (Apr 2025 – Mar 2026) revenue would be about **₹600–1,000 Cr**. The upper end matches the April 2026 "₹1,000 crore" claim only if that claim is FY26 revenue and not a run-rate or cumulative figure.
- **Treat any FY26 number as `[UNVERIFIED]` until the FY26 AOC-4 shows up on aggregators.** The filing should be due around October–November 2026 after a September 2026 AGM. The aggregators still showed the September 2025 AGM on 2026-12-11.

The "about 8x" observation is derived and depends on currency: FY25 average monthly revenue of about ₹17 Cr against the claimed October 2026 run-rate of about ₹159 Cr a month is ≈ 9.3x in INR; in USD it is ≈ 8.3x ($24.2M vs $200M). The span is about 24 months from the FY25 midpoint, or about 18–19 months from FY25 year-end.

---

## 5. Capital raised, valuation, cap table

### 5.1 Equity rounds

| Round | Date | Amount | Instrument, price and allottees (RoC-based where available) | Valuation | Sources |
|---|---|---|---|---|---|
| Seed | Reported 7 Dec 2023 (Tracxn first round 30 Nov 2023) | $3.67M | 3one4 Capital, BEENEXT and angels "from the chemical and B2B commerce industries" | n/a | Entrackr 2023-12-07; Inc42; Zee Business |
| Series A | RoC filing reported about June 2024; announced 8 Aug 2024 | $9.5M announced; first filing "17,514 Series A CCPS at an issue price of Rs 33,676 each to raise Rs 59 crore" | Omnivore ₹24.7 Cr, Bertelsmann ₹14.82 Cr, 3one4 ₹13.56 Cr, Beenext Asia ₹5.6 Cr | n/a | Indian Startup News citing Entrackr; Entrackr 2024-08-08 ("Entarckr was first to report about Scimplify's Series A in June") |
| Series B | Announced 12 Mar 2025 (Tracxn 5 Mar 2025; Entrackr later dates it "August 2025") | $40M (≈ ₹348 Cr per Inc42) | Co-led by Accel and Bertelsmann India Investments; UMI (Universal Materials Incubator), Beenext, Omnivore, 3one4 | **$150M post-money** ("according to the company", TechCrunch 2025-03-12). CB Insights: "$110 – $150M" | TechCrunch; Entrackr; Inc42 |
| Series C, Indian CCPS tranche | Board resolution / RoC, July 2026 (Ascendants dated 16 July) | ₹180.87 Cr (≈ $18.8M at 96.35, derived; Entrackr says $19.05M) | "12,647 Series C compulsorily convertible preference shares (CCPS) at an issue price of Rs 1,43,012 per share". Hitachi Ventures ₹76.15 Cr, 3one4 ₹31.41 Cr, Accel ₹28 Cr, Omnivore ₹24.55 Cr, Bertelsmann Nederland ₹20.75–20.76 Cr | Entrackr estimate: post **≈ ₹2,323 Cr (~$245M)**, up 114% from ≈ ₹1,086 Cr (~$128M) | Entrackr exclusive; Ascendants; Venture Intelligence; Dealroom |
| "Strategic round" (announcement of the full Series C) | 14 Oct 2026 | **$25M**, "all-equity" | Led by Hitachi Ventures; new: Henkel, Teknor Apex (both customers) and "a Japanese chemical company" (Mint/HT via TradingView); existing: Accel, Bertelsmann, Omnivore, 3one4 | **$250M post-money** "according to a person familiar"; the company "declined to disclose its valuation" | TechCrunch; Inc42 ("$25 Mn (around ₹238 Cr)"); Global Venturing; Entrepreneur |

Derived observations:
- **The Hitachi round is a single round in two steps, not two raises.** The July 2026 CCPS tranche of ₹180.87 Cr (about $19M) plus about $6M from Henkel, Teknor Apex and the Japanese chemical company gives about $25M. The ~$6M is derived by assuming the July tranche is part of the October-announced $25M; the strategics' tranche has not been seen in filings `[UNVERIFIED]`.
- **Total equity:** $3.67M + $9.5M + $40M + $25M = **$78.17M**, matching Inc42's "$78.17 Mn". The company says "$80 million".
- **Price per share** rose from ₹33,676 (Series A) to ₹1,43,012 (Series C), **4.25x** in about two years (derived). Hitachi's ₹76.15 Cr buying 3.28% implies a ₹2,322 Cr post-money (derived), consistent with Entrackr.
- **Valuation vs revenue.** $250M ÷ $200M claimed run-rate = **1.25x** (TNW: "A $250M valuation on a claimed $200M run rate is 1.25 times revenue, which is what manufacturing earns rather than software"; Sacra: "about 1.25x its October annualized revenue run rate"). Against FY25 actual revenue: ₹2,323 Cr ÷ ₹204 Cr ≈ **11.4x trailing** (derived).
- **The ET talks were bigger than the outcome.** In March 2026 ET reported "$30-40 million" at "around $300 million post-money". The round closed smaller ($25M) and lower ($245–250M).
- **Rupee effect on the step-up.** Series B post was $150M ≈ ₹1,282 Cr at 85.44 (derived), against Entrackr's "previous valuation of around Rs 1,086 crore (approximately $128 million)". Entrackr's ₹1,086 Cr is its estimate of the **prior round's (Series B) valuation**, not the Series C pre-money: ₹1,086 Cr + ₹181 Cr of new money would give ≈ ₹1,267 Cr, not ₹2,323 Cr (derived). Entrackr's figure is also below the company's $150M; the gap probably reflects Entrackr's share-count or fully-diluted basis, not FX (₹1,086 Cr ÷ $128M implies ≈ 84.8 INR/USD, close to the March 2025 rate, derived). Open question.

### 5.2 Cap table (third-party estimates)

| Holder | Stake | As of | Source |
|---|---|---|---|
| Founders, total | 29.8% (Tracxn 29.79%) | 17 Jul 2026 | Inc42 cap table; Tracxn |
| Salil Srivastava | 19.4% | 17 Jul 2026 | Inc42 |
| Sachin Santhosh | ≈ 10.4% (derived: 29.8 − 19.4, assuming only two founder shareholders) | 17 Jul 2026 | derived |
| Funds / investors | 63.7% (Tracxn 63.59%) | 17 Jul 2026 | Inc42; Tracxn |
| 3one4 Capital | 15.54% (largest external) | post-Series C | Entrackr |
| Accel India | 13.84% | post-Series C | Entrackr |
| Omnivore | 12.14% | post-Series C | Entrackr |
| Bertelsmann Nederland | 10.26% | post-Series C | Entrackr |
| Hitachi Ventures | 3.28% | post-Series C | Entrackr |
| ESOP pool | 6.4% (Tracxn 6.41%) | 17 Jul 2026 | Inc42; Tracxn |
| Enterprises / angels | 0.10% / 0.10% | 17 Jul 2026 | Tracxn |
| Shareholder count | 22–23 | 17 Jul 2026 | Inc42 |

Tracxn values the whole cap table at ₹2,400 Cr and founders' holdings at ₹715 Cr (17 Jul 2026, third party).

### 5.3 Debt and working-capital lines

> **Superseded 2026-12-11.** The table below (Qorpiq counts, "lender names unknown", implied ≈ $4M venture debt) is replaced by the reconciled charge register in **Addendum §A.4**. That register has 19 charges by MCA charge ID: 14 open, totalling ₹509.25 Cr, held by 9 banks, 3 NBFC or venture lenders and 1 debenture trustee; and 5 satisfied, totalling ₹57.52 Cr. The original table is kept for audit.

| Item | Evidence | Status |
|---|---|---|
| Secured charges | 15 registered, 10 open, 5 closed; latest created 16 Oct 2025 | Qorpiq via WebFetch (third party). Lender names paywalled |
| Borrowings growth | "Borrowings … 364.45%" FY25 vs FY24 | Tofler (level paywalled) |
| **Alteria Capital** | "Between Nov 2023 and Oct 2025, Scimplify had attracted about $ 57 M from 3ONE4 Capital, Alteria Capital, Accel India, Beenext, InnoVen Capital, Bertelsmann India Investments, Omnivore Partners, Others." | Venture Intelligence (third party). Amount and terms unknown |
| **InnoVen Capital** | Same Venture Intelligence sentence | Third party. Amount and terms unknown |
| Stride Ventures, Trifecta Capital | No evidence found | Not confirmed |
| Implied venture debt (derived, low confidence) | Venture Intelligence's ~$57M (Nov 2023 – Oct 2025) less equity of $53.17M (seed + A + B) ≈ **$4M** attributable to Alteria and InnoVen | derived. Bank working-capital lines (likely behind several of the 10 open charges) would be extra |

**Interpretation.** FY25 below-EBITDA costs of about ₹4.3 Cr (finance plus D&A) and 10 open charges point to a mix of a small venture-debt facility and bank or NBFC working-capital lines (receivable or inventory finance). This is normal for an asset-light chemicals trader. Lender names need the MCA charge register (CHG-1 filings).

---

## 6. Other identity facts that bear on the model

### 6.1 Customers and markets (company claims)
- **March 2025:** "600 customers across more than 16 countries"; ATOMS lists products from "more than 5,000 factories run by over 200 manufacturers in 10 countries" (TechCrunch 2025-03-12).
- **October 2026:** ">1,000 customers", "delivered products to more than 40 countries". Named customers include TDK, BASF, Hitachi (TechCrunch), and Henkel, Coromandel, Dr Reddy's, Coherent, Holcim, Sanyo and Marubeni (Inc42).
- **Mix in October 2026:** energy, electronics and defence make up "about 45% to 50%" of revenue, against <15% a year earlier. The US is about 30%.

### 6.2 Partner network
The company's partner-plant count has grown in its own statements:
- 150+ manufacturers in August 2024 (Hans India).
- 200+ in March 2025 (Entrackr, Forbes, Chemical Weekly). Note that Inc42's Series B article the same week says "a manufacturing network of over 150 factories" (`sources/text/funding-inc42-2025-series-b.txt` line 5), so the March 2025 count is itself inconsistent across outlets.
- 500+ in October 2026 (TechCrunch, website).

### 6.3 Verticals
Krishi Jagran (April 2026) names established businesses in "flame retardants, pharmaceuticals, VCC, industrial chemicals, food ingredients, and flavours & fragrances" and an integrated agrochemical push ("from intermediates to technicals to formulations and branded products"). Other streams cover these in detail.

### 6.4 Evidence of buy-side trading
Listed Umiya Tubes Ltd (BSE 539798) disclosed an order from "Cocreate Global" for **6 MT of yellow tungsten oxide worth ₹12.56 Cr** (early April 2026; Tracxn's news list gives the headline "Umiya Tubes bags order worth Rs 12.57 crore", Udaipur Kiran, 6 Apr 2026), and a second order worth ₹9.64 Cr (3 MT yellow tungsten oxide + 2 MT ammonium paratungstate, delivery by 2 May 2026).
- Second order verified on 2026-12-11 against the live Aliceblue page: "Umiya Tubes Limited has received an order from Cocreate Global Technologies Private Limited valued at Rs 9.64 crore including GST for supply of tungsten based chemical products" and "three metric tonnes Yellow Tungsten Oxide and two metric tonnes Ammonium Paratungstate with delivery scheduled on or before May 2 2026" (`sources/text/corpfin-verify-aliceblue-umiya-9-64cr.txt`). This confirms the buyer is the Scimplify legal entity, not a similarly named company. Aliceblue describes it as a "domestic client" order.
- First order (₹12.56 Cr, 6 MT): ScanX and TradeBrains headlines only (third-party snippets; ScanX page returned 403). Whether its value includes GST is not confirmed.
- A Whalesbook headline of 24 Apr 2026 reads "Umiya Tubes Cancels Big Cocreate Order, Revenue Outlook Uncertain" (Tracxn news list, third-party snippet). I could not retrieve the body, so the cancellation, which order it concerns, and its cause are unconfirmed.
- Implied price ≈ **₹20,900/kg** for yellow tungsten oxide (derived: ₹12.56 Cr = ₹125.6M ÷ 6,000 kg = ₹20,933/kg; ≈ $220/kg at 95.16, derived; possibly GST-inclusive). *Corrected 2026-12-11: the earlier text said ₹2,090/kg, a 10x arithmetic error.*

This shows Scimplify buying finished material from a manufacturer, presumably for resale into its critical-metals and tungsten programme (the resale purpose is an inference). It is consistent with gross revenue booking.

---

## What this teaches about the business model

1. **It is a principal, not an agent.** Scimplify books the full value of the chemical as revenue and pays the partner plant as cost. That is why revenue reached ₹200 Cr in its first full year, and why the useful metric is gross margin and cash conversion, not GMV take-rate. Valuation follows (1.25x run-rate, a manufacturing multiple, not a software one).
2. **Working capital is the binding constraint, not capex.** "Asset-light" means no plants. It does not mean little capital: FY24 operating cash burn equalled revenue, total assets are twice revenue, and there are 15 charges. Each step up in revenue needs equity or debt to fund receivables and inventory. This is why a company that claims EBITDA-positivity still raised $25M and is borrowing.
3. **Growth comes from mix shift and geography, not the original pharma and agro base.** By October 2026, about half of revenue is claimed to come from energy, electronics and defence (tungsten, rare earths, cathode material, semiconductor chemicals), and more than half from outside India. These categories have higher qualification barriers and arguably better pricing power than generic intermediates. They are also likely lumpy and commodity-linked (tungsten prices). The reported, unconfirmed cancellation of a Cocreate order by Umiya Tubes (April 2026, headline only, cause unknown) is a reminder that single large metal orders can fall through; it is not evidence of price exposure by itself.
4. **Thin margins at small scale; operating leverage is the bet.** FY25 EBITDA was about –10% of revenue (Inc42 estimate). The claimed path to profit is scale (claimed run-rate about 8x the FY25 actual in USD terms, ≈ 9x in INR, within roughly two years, derived) spreading a fixed R&D and sales team of about 340 people. This holds only if gross margin per order is defended. That is the number to watch in the FY26 filing.
5. **Strategic customers become shareholders.** Henkel and Teknor Apex, both described as customers, invested alongside Hitachi, and Teknor Apex is to be a US manufacturing partner (Entrepreneur India, Global Venturing, Oct 2026). The intent appears to be anchoring demand and partner capacity (interpretation). A possible flip side is customer concentration, but no customer-concentration data is public [UNVERIFIED].

## Relevance to DeepRealm

| Role | Assessment |
|---|---|
| Customer | **Possible, small.** Scimplify runs 50–70 scientists across two labs on route scouting and tech transfer (company claims, March 2025 and October 2026). Its R&D spend is not disclosed. A fixed-price by-product and impurity triage on a route being transferred to a partner plant (`synthesis/06-first-deal.md`) addresses a risk that sits with Scimplify, because it carries the quality liability for a plant it does not own. Its new critical-metals and semiconductor-chemical lines (purity specifications) are less suited to reaction-barrier work than its agro and pharma intermediates. |
| Channel | **Plausible and probably the better fit.** Scimplify sells process development plus supply to 1,000+ customers and 500+ plants. A DeepRealm module in its offer ("impurity pathway pre-screen before scale-up") would reach agro and API process R&D at scale. The risk is that Scimplify bundles it, captures the margin and keeps the customer relationship. |
| Partner | Partly; same as channel. Its "Scinode" agentic AI platform claims route selection, so Scimplify may see DeepRealm as a feature supplier, not a peer. |
| Competitor | **No.** Scimplify does not sell computational chemistry. Scinode is about matching chemistry to plants and tracking quality and regulatory data. |
| Model to copy | **Only in part.** The transferable lesson is to sell a priced outcome (material or answer), not access to a tool, and to let customer-investors anchor demand. DeepRealm should avoid the working-capital-heavy principal model. Its own product is compute and expertise, not goods. |

## Open questions

1. FY26 (Apr 2025 – Mar 2026) audited revenue, gross margin, EBITDA and net result. Was the AOC-4 filed after the expected September 2026 AGM?
2. The cost-of-materials vs purchases-of-stock-in-trade split for FY25. This is the trading-vs-manufacturing answer, and it needs the paid MCA AOC-4 XBRL (Tofler, Zauba or MCA V3 at ₹100 per document).
3. The 10 open charges: lender names, amounts and security (MCA charge index, CHG-1). How large are the Alteria and InnoVen facilities?
4. Names and ownership of the US (Delaware), Japan and Indonesia entities. Whether Scimplify Chemtech FZ-LLC holds them, or whether they sit directly under the Indian company.
5. What Scimax Agrosciences Pvt Ltd (CIN U20219KA2025PTC211766, same registered address as Cocreate) is (subsidiary, founder vehicle or agro registration holder), who owns it, and whether its numbers are consolidated.
6. Whether the Series B cash arrived before 31 Mar 2025 (which would explain the ₹424.7 Cr in total assets) or was allotted in August 2025 as Entrackr states.
7. The exact tranche structure of the $25M (July 2026 CCPS of ₹180.87 Cr plus the Henkel, Teknor Apex and Japanese-company tranche), and the identity of the Japanese chemical company.
8. What period sits behind the "₹1,000 crore revenue" (April 2026) and "₹800 crore … in 22 months" (December 2026) claims.

## Gaps

- **Web-search budget ran out mid-stream.** I could not run further searches for "Scimplify Chemtech FZ-LLC", the US entity, Scimax Agrosciences' ownership (its CIN was later found in the already-saved Zaubacorp page during verification), the Business Line (July 2026), Forbes India (October 2025) and Mint (October 2026) articles, or an Entrackr or TheKredible FY25 "Fintrackr" piece with expense breakdowns. Direct fetches of known URLs continued.
- **Paywalled or blocked:** Tofler Pro, Zaubacorp report, Tracxn financials (digits obfuscated), TheKredible (HTTP 530 / Cloudflare 1016), Qorpiq (Cloudflare; read via WebFetch extraction only), ScanX (403), LinkedIn (only a logged-out view, captured by a parallel stream), OpenCorporates API (token required).
- **No FY26 or FY27 audited numbers.** Every number after March 2025 is a company or investor claim.
- **No gross margin, employee cost, finance cost or cost-of-materials levels.** Only Tofler's percentage and pp changes and Inc42's EBITDA estimate.
- **Consolidated vs standalone:** all figures are standalone (Inc42 labels them "Standalone"). Overseas subsidiaries are not included.

## Leads not confirmed

- `[UNVERIFIED]` 16192 Coastal Highway, Lewes, DE is the address of a commercial registered agent (from memory: Harvard Business Services). If so, the US entity is a Delaware company formed through an agent, not a US operating site.
- `[UNVERIFIED]` Stride Ventures or Trifecta Capital venture debt (named in the task brief). No source found.
- `[UNVERIFIED]` arr.club's statement that Salil Srivastava built Zetwerk's chemicals vertical "to $20M in revenue" (single third-party source, no attribution).
- `[UNVERIFIED]` That Zwittor Manufacturing Pvt Ltd (Hyderabad, struck off) was a pre-incorporation vehicle for Scimplify's Hyderabad operations.

## Sources

Company:
- https://www.scimplify.com/contact-us, /about-us, /termsofuse, /privacy, /labs: `sources/text/corpfin-site-*.txt` (2026-12-11)
- Founder quotes in TechCrunch 2025-03-12 (https://techcrunch.com/2025/03/12/scimplify-raises-40m-to-help-manufacturers-access-specialty-chemicals): `sources/text/corpfin-techcrunch-series-b.txt`
- TechCrunch 2026-10-14 (https://techcrunch.com/2026/10/14/scimplify-raises-25m-to-challenge-chinas-grip-on-critical-materials-with-ai/): `sources/text/corpfin-techcrunch-25m.txt` lines 70–84
- Forbes, D. Prosser, 2025-03-12 (Wayback): `sources/text/opmodel-forbes-prosser-2025-03-wayback.txt`
- Indian Chemical News, Salil Srivastava interview (https://www.indianchemicalnews.com/interviews/our-ambition-is-to-take-molecules-from-india-to-the-world-495): `sources/text/opmodel-icn-salil-interview-2025-06.txt`
- Entrepreneur India, "Chemistry of systematic scaling" (2026-02-28): `sources/text/opmodel-entrepreneur-india-scaling.txt`
- Krishi Jagran, 2026-04-02 (https://krishijagran.com/news/scimplify-crosses-1000-crore-revenue-strengthens-its-position-as-a-fast-growing-integrated-chemical-player/): `sources/text/corpfin-krishijagran-1000cr.txt`
- Indian Chemical News, Series B release (https://www.indianchemicalnews.com/general/lite/specialty-chemicals-startup-scimplify-raises-40-million-25467): `sources/text/corpfin-indianchemicalnews-seriesb.txt`

Registries and MCA-derived aggregators (third party):
- Tofler (https://www.tofler.in/cocreate-global-technologies-private-limited/company/U20119KA2023PTC179006): `sources/text/corpfin-tofler-cocreate.txt`
- Zaubacorp (https://www.zaubacorp.com/COCREATE-GLOBAL-TECHNOLOGIES-PRIVATE-LIMITED-U20119KA2023PTC179006): `sources/text/corpfin-zauba-cocreate.txt`; Zwittor: `sources/text/corpfin-zauba-zwittor.txt`
- Qorpiq (https://qorpiq.com/company/cocreate-global-technologies-private-limited/U21009KA2023PTC179006), read via WebFetch extraction only (curl got a Cloudflare page): `sources/text/corpfin-qorpiq-cocreate.txt`
- GLEIF API (https://api.gleif.org/api/v1/lei-records?filter[entity.legalName]=COCREATE GLOBAL TECHNOLOGIES PRIVATE LIMITED): `sources/api/corpfin-gleif-cocreate.json`
- knowyourgst (https://knowyourgst.com/gst-number-search/scimplifi-29AALCC3311J1ZM): `sources/text/corpfin-knowyourgst.txt`
- Inc42 Datalabs (https://inc42.com/company/scimplify/financials/ and /captable/, /people/, /funding/): `sources/text/corpfin-inc42-*.txt`, `sources/api/corpfin-inc42-financials-nextdata.json`
- Tracxn (https://tracxn.com/d/companies/scimplify/__gOC715A1spZ-Hgoueans_IULN_9iNgHNxpLyc05jVQI): `sources/text/corpfin-tracxn.txt`
- TheKredible (https://thekredible.com/company/scimplify/people): blocked. FY24 figures taken from a search-result snippet (third-party snippet, 2026-12-11): `sources/text/corpfin-thekredible-snippet.txt`
- CB Insights (https://www.cbinsights.com/company/scimplify/financials): `sources/text/corpfin-cbinsights-fin.txt`
- PitchBook (https://pitchbook.com/profiles/company/541535-59): `sources/text/funding-pitchbook-profile.txt`

Press (third party):
- Entrackr exclusive, Series C (https://entrackr.com/exclusive/exclusive-scimplify-set-to-raise-rs-181-cr-at-over-2x-valuation-jump-12170648): `sources/text/opmodel-entrackr-series-c-exclusive.txt`
- Ascendants, 16 July [2026] (https://ascendants.in/business-stories/scimplify-raise-rs-181-crore-hitachi-ventures-series-c/): `sources/text/corpfin-ascendants-series-c.txt`
- Venture Intelligence (https://news.ventureintelligence.com/private-equity/speciality-chemicals-maker-scimplify-to-raise-rs.181-cr-led-by-hitachi-ventures): `sources/text/funding-ventureintel-series-c.txt`
- Dealroom (https://dealroom.co/news/139417-scimplify-raises-19m-series-c-doubles-valuation-to-245m/): `sources/text/funding-dealroom-entrackr-series-c.txt`
- Entrackr seed 2023-12-07: `sources/text/corpfin-entrackr-seed.txt`; Series A 2024-08-08: `sources/text/corpfin-entrackr-series-a.txt`; Series B 2025-03: `sources/text/funding-entrackr-2025-03-series-b.txt`
- Indian Startup News, Series A RoC (https://indianstartupnews.com/funding/bengaluru-based-scimplify-raises-usd-7-million-in-funding-6792683): `sources/text/funding-isn-series-a-7m.txt`
- Inc42 seed / Series A / Series B / Hitachi: `sources/text/corpfin-inc42-seed.txt`, `corpfin-inc42-series-a.txt`, `funding-inc42-2025-series-b.txt`, `corpfin-inc42-hitachi-25m.txt`
- Global Venturing 2026-10-14: `sources/text/corpfin-globalventuring-hitachi.txt`
- Entrepreneur India 2026-10: `sources/text/corpfin-entrepreneur-25m.txt`
- SiliconANGLE 2026-10-14: `sources/text/corpfin-siliconangle-25m.txt`
- TNW: `sources/text/funding-tnw-2026-10.txt`
- TelecomLive/ET 2026-03: `sources/text/funding-telecomlive-2026-03-talks.txt`
- TradingView/Mint 2026-10-14: `sources/text/opmodel-tradingview-moodys-hitachi.txt`
- Open Magazine: `sources/text/opmodel-open-magazine-customer-investor.txt`
- Hans India 2024-08: `sources/text/people-hansindia-898227.txt`
- Sacra (https://sacra.com/c/scimplify/): `sources/text/corpfin-sacra.txt`
- arr.club: `sources/text/corpfin-arrclub-200m.txt`
- 3one4 Capital LinkedIn post (via company page): `sources/text/deals-linkedin-company-page.txt` lines 125–148
- Umiya Tubes orders: ScanX https://scanx.trade/stock-market-news/companies/umiya-tubes-limited-secures-rs-12-56-crore-order-for-yellow-tungsten-oxide-supply/36702544 (403; third-party snippet only); Aliceblue https://aliceblueonline.com/news/umiya-tubes-rises-5-percent-after-bagging-rs-9-64-cr-order-for-tungsten-products (page live and read in the 2026-12-11 verification pass: `sources/text/corpfin-verify-aliceblue-umiya-9-64cr.txt`); Tracxn news list headlines (`sources/text/corpfin-tracxn.txt` lines 454–458)

FX: Frankfurter / ECB reference rates (https://api.frankfurter.dev/v1/): `sources/api/corpfin-usd-inr-frankfurter.json`, `corpfin-usd-inr-fy25-series.json`

## Verification log

Adversarial fact-check, 2026-12-11. Method: re-read every cited local file in `sources/text/` and `sources/api/` and grepped it for the quoted wording; recomputed every derived figure; re-requested 10 key URLs (TechCrunch 2025 and 2026, the Entrackr Series C exclusive, Krishi Jagran, Inc42 financials, Tofler, Venture Intelligence, Ascendants, Indian Chemical News, Aliceblue). All returned HTTP 200. No new research beyond verification.

### Confirmed (no change)

| # | Claim | Check |
|---|---|---|
| 1 | Legal entity Cocreate Global Technologies Pvt Ltd; CIN U20119KA2023PTC179006 (earlier U21009…); incorporated 22 Sep 2023 | Tofler line 81/91; Zauba line 100; GLEIF JSON `creationDate` 2023-09-21T21:00Z, `registeredAs` U21009KA2023PTC179006 |
| 2 | LEI 8945000O5UCRFOS3N972, issued 2024-02-14, renewal 2027-02-14, fully corroborated; address change effective 2025-12-17 | GLEIF JSON |
| 3 | GSTIN 29AALCC3311J1ZM, trade name Scimplifi, registered 20/10/2023 | knowyourgst lines 63, 71, 83 |
| 4 | Authorised ₹35 lakh / paid-up ₹15.88 lakh (earlier ₹20 lakh / ₹14.39 lakh); AGM 29 Sep 2025; activity "Wholesale Trading in Chemical…"; UAE subsidiary Scimplify Chemtech FZ-LLC | Tofler lines 81, 87, 119, 963; Zauba line 100 |
| 5 | FY24 revenue from operations ₹17.74 Cr; FY25 ≈ ₹200 Cr; FY25 net loss ₹25.38 Cr; FY26 not filed (Jul 2026) | Entrackr exclusive (16 Jul 2026), Ascendants, Dealroom: identical wording. Venture Intelligence independently: "about INR 200 Cr in Operating Income and about INR 25 Cr in Net Loss" |
| 6 | FY25 total revenue ₹204.27 Cr, expenses ₹229.7 Cr, total assets ₹424.7 Cr, net margin –12.4%; FY24 back-calculations (18.26, 20.21, ≈ 49.8) | Inc42 JSON; recomputed from the % changes: 204.27/11.1867 = 18.26; 229.7/11.3632 = 20.21; 424.7/8.5296 = 49.79 |
| 7 | FY25 EBITDA –₹21.1 Cr (Inc42 estimate); figures standalone | `corpfin-inc42-financials.txt` lines 78, 126 |
| 8 | FY24 total revenue 18.26, expenses 20.21, loss –1.95, CFO –17.37 | TheKredible search snippet only (site blocked); labelled third-party snippet in the text |
| 9 | Tofler borrowings +364.45%, net worth +928.86%, net margin change –1.74 | Tofler lines 147–152 (see new caveat on the +0.98 gross-margin reading) |
| 10 | FX: 83.38, 85.44, 96.35, 95.16, 92.78; FY25 average 84.54 | Frankfurter JSON; average of 257 daily rates recomputed = 84.54 |
| 11 | Seed $3.67M (Entrackr 7 Dec 2023, spelled "Scimplifi"), 3one4 and BEENEXT plus angels; Salil "cofounder and CEO" | Entrackr seed; Inc42 seed |
| 12 | Series A: 17,514 CCPS × ₹33,676 = ₹59 Cr; Omnivore 24.7, Bertelsmann 14.82, 3one4 13.56, Beenext 5.6; $9.5M announced 8 Aug 2024; Entrackr reported in June | ISN; Entrackr 2024-08-08 line 70. 17,514 × 33,676 = ₹58.98 Cr (derived) |
| 13 | Series B $40M (≈ ₹348 Cr), co-led Accel and Bertelsmann, UMI participating; $150M post-money "the company said"; CB Insights $110–150M; Tracxn date 5 Mar 2025; Entrackr's later "August 2025" | TechCrunch 2025 line 129; Inc42 Series B; CB Insights line 113; Tracxn line 174; Entrackr exclusive |
| 14 | Series C CCPS: 12,647 × ₹1,43,012 = ₹180.87 Cr; investor split; Entrackr post ≈ ₹2,323 Cr (~$245M); post-round stakes 15.54/13.84/12.14/10.26/3.28% | Entrackr exclusive, Ascendants (Bertelsmann ₹20.76 Cr), Dealroom. 76.15/0.0328 = ₹2,322 Cr (derived) |
| 15 | $25M strategic round, 14 Oct 2026, Hitachi Ventures lead, Henkel and Teknor Apex (customers), "all-equity", $250M post "according to a person familiar", company "declined to disclose"; total equity "$80 million"; Japanese chemical company | TechCrunch 2026 line 129; Mint via TradingView line 30; Inc42 line 244; Entrepreneur line 73 |
| 16 | Total equity $78.17M | Inc42 JSON `total_funding` 78170000; CB Insights "$78.17M"; 3.67 + 9.5 + 40 + 25 = 78.17 (derived) |
| 17 | October 2026 claims: $200M run-rate, tripling, US $60M from $10M, ~30% US, >50% non-India (vs <5% about 18 months earlier), EBITDA-positive two months, $400M target, 45–50% energy/electronics/defence, >1,000 customers, >40 countries, ~340 staff incl. ~70 scientists, >500 facilities, ~90% India manufacturing | TechCrunch 2026 lines 141–157. All are statements by Santhosh, correctly labelled company claims |
| 18 | March 2025 claims: 150 staff, 600 customers, 16+ countries, ATOMS 5,000 factories / 200 manufacturers / 10 countries, subsidiaries in Dubai and Indonesia, considering buying 1–2 factories | TechCrunch 2025 lines 133–147 |
| 19 | Forbes quotes ("asset-light specialty chemicals manufacturer", "in India last September", ">50 scientists based in two labs", "$100 million within the next 12 to 15 months") | Forbes Wayback lines 762–776 (dated 12 Mar 2025) |
| 20 | ET talks: $30–40M, "around $300 million post-money", three people aware | TelecomLive repost (27 Mar 2026) of ET/Indiatimes (26 Mar 2026 per Tracxn news list) |
| 21 | Cap table (Inc42/Tracxn, 17 Jul 2026): Salil 19.4%, founders 29.8% (29.79%), investors 63.7% (63.59%), ESOP 6.4%, 22–23 shareholders; Tracxn ₹2,400 Cr / ₹715 Cr | Inc42 cap table lines 80–118; Tracxn lines 375–411 |
| 22 | Headcount: Tracxn 236 (31 Aug 2025, +178% YoY), 248 legal entity (1 May 2026); Inc42 426; LinkedIn 436, band 201–500; PitchBook 340; SiliconANGLE "50-person research team" | Tracxn lines 134, 152, 214; Inc42; LinkedIn lines 20, 31; PitchBook line 465; SiliconANGLE line 106 |
| 23 | Founder backgrounds: Salil ITC then Zetwerk chemicals; Santhosh IIT Madras (materials science), Credit Suisse, OfBusiness, Bizongo; Dhingra ex-Zetwerk; Hersh Manek named only from Oct 2026 | Hans India line 177; Entrepreneur India line 72; TechCrunch 2025 line 143; Global Venturing line 129 |
| 24 | Venture Intelligence "about $ 57 M from 3ONE4 Capital, Alteria Capital, … InnoVen Capital …" | `funding-ventureintel-series-c.txt` line 37 |
| 25 | 3one4 LinkedIn post: "₹2 lakh order … over ₹800 crore … 30 countries in just 22 months"; "whiteboarding … before incorporation" | LinkedIn capture lines 145–147 |
| 26 | Krishi Jagran "₹1000 crore in revenue", verticals list, Top-30 agro target; Sudheer Kumar CEO Agro (28 Nov 2025) | Krishi Jagran lines 206–264; Tracxn line 464 |
| 27 | Zwittor Manufacturing: CIN U20119TS2023PTC174496, incorporated 30 Jun 2023, paid-up ₹10 lakh, Strike Off; Zauba dates for Zetchem (31 Mar 2023), Foodsource and Unbranded (14 Nov 2023) sit in Zauba's "Cessation" column | Zauba Zwittor line 100, 106; Zauba Cocreate lines 498–528 |
| 28 | Valuation multiples: 1.25x run-rate; ₹2,323 / ₹204 = 11.4x trailing; price step-up 1,43,012 / 33,676 = 4.25x; $150M × 85.44 = ₹1,282 Cr | Recomputed |

### Changed

| # | Location | Problem | Fix |
|---|---|---|---|
| A | §6.4, Umiya Tubes | **Arithmetic error, 10x.** Implied price was given as ₹2,090/kg. ₹12.56 Cr ÷ 6,000 kg = ₹20,933/kg | Corrected to ≈ ₹20,900/kg (≈ $220/kg at 95.16), flagged as possibly GST-inclusive |
| B | §6.4 | Order evidence was snippet-only, and the buyer identity rested on a name match ("Cocreate Global") | Read the live Aliceblue page: it names "Cocreate Global Technologies Private Limited", ₹9.64 Cr "including GST", "domestic client". Saved as `sources/text/corpfin-verify-aliceblue-umiya-9-64cr.txt`. Added Tracxn's ₹12.57 Cr headline variant. The resale purpose is now labelled an inference |
| C | Lesson 3 | Presented the Umiya cancellation as fact and attributed it to tungsten price swings; the only evidence is an unread headline with no stated cause | Reworded: cancellation reported, unconfirmed, cause unknown; not evidence of price exposure |
| D | §1, §4.3, Lesson 4 | "8x jump in run-rate in 18 months" mixed currencies and periods. In INR the jump is ≈ 9.3x; in USD ≈ 8.3x; the span is ≈ 24 months from the FY25 midpoint (≈ 18–19 from FY25 year-end). Also, "the founders claimed" → the source is one co-founder (Santhosh) | Stated both currency bases and the period |
| E | §5.1 last bullet; `data/financials.csv` row 44 | Entrackr's ₹1,086 Cr was labelled the Series C **pre-money**. Entrackr calls it the "previous valuation", and ₹1,086 + ₹181 ≠ ₹2,323, so it cannot be the pre-money | Relabelled as the prior-round (Series B) valuation in text and CSV (`metric` now `previous_round_valuation`) |
| F | §5.1 valuation bullet | The quote "which is what manufacturing earns rather than software" was attributed to "Sacra and TNW"; it is TNW's alone | Split the attribution: TNW's full quote and Sacra's own "about 1.25x" wording |
| G | §2.2, Open question 5, Gaps; `data/entities.csv` | Said Scimax Agrosciences' CIN was "not found", but the stream's own saved Zauba page lists "U20219KA2025PTC211766 SCIMAX AGROSCIENCES PRIVATE LIMITED" at Cocreate's registered address | Added the CIN and the same-address fact, with file and line. Added a `cin` row to `entities.csv`. The ownership relationship remains [UNVERIFIED] |
| H | §3 board note | "Zaubacorp says no investor nominee directors": Zauba does not say this. It only lists two directors | Reworded as an inference from the director lists, with the Zauba and Qorpiq quotes |
| I | §4.2 gross margin | The "+0.98 pp" reading of Tofler's change column is uncertain. The same table shows ROCE "-0.98" and operating margin "-0.06" with no units | Added a caveat |
| J | §6.2 partner count | March 2025 "200+" omitted that Inc42 the same week said "over 150 factories" | Noted the inconsistency |
| K | §2.3 Hyderabad lab | "Set up before March 2025" was understated. The Aug 2024 release already says "research labs in Genome Valley" | Added |
| L | §3.1 revenue per head | Used an Aug 2025 headcount (236) for FY25, which is outside the period | Added an in-period alternative (≈ ₹1.4–2.4 Cr per head, derived) |
| M | Lesson 5 | "Customer concentration" was asserted without data | Marked [UNVERIFIED]; the strategic-investor intent is labelled interpretation |
| N | §4.3 Krishi Jagran row | The page shows only an "Updated 2 April, 2026" stamp; the original publication date is unknown | Noted |

### Not refuted but weak (left as labelled)

- The FY26 revenue band of ₹600–1,000 Cr is a low-confidence interpolation. A linear ramp through the derived Oct 2025 run-rate (≈ ₹48 Cr a month) gives about ₹570–600 Cr. The ₹1,000 Cr upper end rests only on the undated-period Krishi Jagran claim.
- The 3one4 "₹800 crore … in 22 months" (cumulative) is hard to reconcile with a ₹1,000 Cr revenue claim in April 2026 and a ≈ ₹1,900 Cr run-rate in October 2026, unless the podcast was recorded much earlier. It is an investor claim, unreconciled.
- The implied ≈ $4M of venture debt (Venture Intelligence $57M less $53.17M equity) is fragile. VI's dollar total may use different FX or round dating.
- The "single round in two steps" reading of the Hitachi round (₹180.87 Cr July tranche + ≈ $6M strategics) is derived. The strategics' tranche is not seen in filings. Tracxn instead labels the 17 Jul 2026 round "Series B", and CB Insights calls it "Series C for $25M on July 16, 2026", so aggregators disagree on its labelling.
- The 15 charges / 10 open figure comes from a WebFetch extraction of Qorpiq (Cloudflare-blocked to curl). It was not re-verified.
- The "Leads not confirmed" item on the Lewes, DE registered-agent identity is from memory and correctly marked [UNVERIFIED].

---

## Addendum: FY26 audited accounts, FY25 cost lines (gross margin) and a reconciled charge register

Gap-fill stream `gapfin`, written 2026-12-11. All pages were fetched on 2026-12-11 with curl and saved as text under `sources/text/gapfin-*.txt`; the first line of each file holds the URL and fetch date. Everything here comes from third-party MCA-data aggregators (Tofler, Credhive, Infyner, InstaFinancials, Qorpiq, Zaubacorp, Inc42 Datalabs), not from the MCA portal itself. The MCA V3 "View Index of Charges" page returned **HTTP 403** to the research client (`https://www.mca.gov.in/content/mca/global/en/mca/fo-llp-services/view-index-of-charges.html`), so I could not read the primary register. INR crore (Cr) = 10 million INR. USD/INR rates are as stated in the header of this dossier.

### A.1 Bottom line

- **There are still no FY26 audited accounts in public view.** Every aggregator I checked on 2026-12-11 still shows the 29 Sep 2025 AGM and the 31 Mar 2025 balance sheet as the latest. That includes Tofler (page "Updated: 04 Dec 2026") and InstaFinancials ("Last Updated: 10-November-2026"). Inc42 Datalabs still shows FY25 only. So the founders' ~$200M run-rate claim and the conflicting FY26 estimates (₹600–1,000 Cr in §4.3 vs ₹500–700 Cr in 05) **cannot be tested yet**.
- **FY25 cost lines are still paywalled, so gross margin is still unknown.** No free source gives cost of materials, purchases of stock-in-trade, receivables, inventory or payables. The one new structural fact is Infyner's reading of the MCA principal-activity field: **"wholesale Trading, which made up 100% of turnover"**. That supports booking revenue gross on a buy-and-resell basis. It says nothing about the size of the spread.
- **The debt contradiction is resolved.** Credhive lists charges by MCA charge ID (17 charges, page updated 27 Jul 2026). Combined with Tofler's later list (updated 04 Dec 2026), it reconciles every earlier reading:
  - By early December 2026 there were **19 charges ever registered. 14 are open, totalling ₹509.25 Cr, and 5 are satisfied, totalling ₹57.52 Cr** (derived).
  - Tofler's "14 charges / ₹509.3 Cr" is the **open** set.
  - Qorpiq's "15 charges, 10 open, latest 16 Oct 2025" is an older snapshot. It reflects the register some time between 31 Jan 2026 and 25 Jun 2026.
  - The open set has 13 holders: 9 banks, 3 NBFC or venture lenders and 1 debenture trustee.
- **Three earlier statements in this corpus need correcting:**
  - "Lender names unknown" is wrong. All 13 holders of open charges are now named, and the 5 satisfied holders too.
  - "~$4M venture debt" is not supported as a measure of debt. Charges are secured limits, not drawn balances.
  - "₹477 Cr created Sep 2025 – Sep 2026" (02/04/05) is wrong. Several 2026 dates are **modifications** (enhancements) of charges created in 2024–25, not new charges. The derived corrections are in A.4.

### A.2 FY26 filing status

| Check | Result | Source (as of) |
|---|---|---|
| Tofler header | "Updated: 04 Dec 2026". "The last reported AGM … was held on 29 September, 2025." FY25 revenue band "INR 100 cr - 500 cr for the financial year ending on 31 March, 2025" | `sources/text/gapfin-tofler-refetch.txt` lines 51–55 (third party, 2026-12-04) |
| InstaFinancials | "Last Updated: 10-November-2026". "AGM … was last held on 29 Sep 2025 … balance sheet was last filed on 31 Mar 2025" | `gapfin-instafinancials-overview.txt` lines 38, 67–68 (third party, 2026-11-10) |
| Credhive | "Last AGM 2025-09-29" | `gapfin-credhive-overview.txt` (third party, 2026-07-27) |
| Infyner | "Last AGM: 2025-09-29"; "has filed accounts for 3 years, the latest for FY 2025" | `gapfin-infyner-overview.txt` line 186 (third party, profile 2025-12-30) |
| Inc42 Datalabs | Still FY25 only: "Above mentioned stats are for FY24-25"; Total Revenue ₹204.3 Cr, Total Expenses ₹229.7 Cr, PAT ₹-25.4 Cr, Total Assets ₹424.7 Cr, labelled "Standalone" | `gapfin-inc42-financials-refetch.txt` (third party, 2026-12-11) |
| Zaubacorp | Snapshot "As on: 2026-07-13"; AGM and balance-sheet dates paywalled | `gapfin-zauba-refetch.txt` line 54 |
| Entrackr / Dealroom | "Scimplify has yet to file FY26 financials" (Dealroom, 16 Jul 2026, crediting Entrackr) | https://dealroom.co/news/139417-scimplify-raises-19m-series-c-doubles-valuation-to-245m/ (WebFetch 2026-12-11) |
| Inc42 FY26 startup tracker (07 Dec 2026) | No Scimplify or Cocreate entry in the fetched page (0 matches) | https://inc42.com/?p=561947 (curl 2026-12-11) |
| Rupeia deep report (7 Nov 2026) | "Audited figures not published"; lists "FY26 accounts filed" as an upcoming milestone | `deals-rupeia-deep-report-2026-11-07.txt` lines 23, 231 |
| TheKredible | HTTP 530 (blocked), as before | — |

**Deadlines and what the gap means.** Under Companies Act s.96, an AGM falls within six months of year-end, so the FY26 AGM was due by 30 Sep 2026. The AOC-4 is due within 30 days of the AGM. A Registrar of Companies (RoC) may extend the AGM by up to three months, i.e. to 31 Dec 2026. My source for the statute is a third-party search snippet (taxguru/ICSI-type compliance pages, 2026-12-11), not the Act itself. Several Bengaluru-RoC FY26 extensions were reported in September 2026, for example ITI Ltd (third-party snippet). There are three possible explanations, and the public record does not distinguish them:
1. the FY26 AGM was held and the AOC-4 filed, but the aggregators have not yet ingested it (they often lag MCA V3 by weeks to months);
2. an AGM extension was granted;
3. the filing is late.

The next check is MCA V3 master data (AGM date, "date of balance sheet"). It was blocked to this client.

**Standalone vs consolidated.** Inc42 labels the FY25 figures **"Standalone"**. Since Scimplify Chemtech FZ-LLC (UAE) and an Indonesian subsidiary exist (§2.2), FY25 and FY26 should also have consolidated statements (AOC-4 CFS). No aggregator shows consolidated numbers. US and Japan sales booked through foreign subsidiaries would therefore be missing from the standalone revenue. That would make standalone revenue an **under**-statement of the group, which matters when testing the "$60M US run-rate" claim. [derived inference]

### A.3 FY25 cost lines and gross margin: still not public

| Line (FY25, ₹ Cr) | Value | Status |
|---|---|---|
| Revenue from operations | ≈ 200 | Reported (Entrackr, Jul 2026); §4.1 |
| Total income | 204.27 | Inc42 (third party) |
| Cost of materials consumed | not public | Paywalled: Tofler Pro, Zaubacorp report, Tracxn (digits obfuscated: `corpfin-tracxn.txt` lines 313–351), Infyner (₹449 single report), TheKredible (blocked) |
| Purchases of stock-in-trade | not public | same |
| Change in inventories | not public | same |
| Employee cost | not public | Tracxn shows an "Employee Expenses" row but the digits are scrambled |
| Finance cost + D&A | ≈ 4.3 | derived (PAT −25.38 minus Inc42 EBITDA −21.1; tax nil); §4.2 |
| EBITDA | −21.1 | Inc42 estimate (third party) |
| PAT | −25.38 | Entrackr / Inc42 (third party) |
| Trade receivables, inventory, trade payables | not public | Tracxn rows exist ("Accounts Receivables", "Inventory", "Accounts Payable") but the values are obfuscated |
| Borrowings (short- vs long-term) | not public; +364.45% YoY | Tofler (change only) |
| Cash, equity | not public; net worth +928.86% YoY | Tofler (change only) |

- **Derived gross margin:** *not computable*. Revenue minus (materials + stock-in-trade + change in inventory) needs at least two lines that are not public.
- **Receivable, inventory and payable days:** *not computable*.
- **The only margin signals remain these:**
  1. Tofler's unlabelled "Gross Margin … 0.98" change, which may mean +0.98 pp (§4.2 caveat).
  2. Expenses equal to 112% of revenue in FY25.
  3. The new Infyner reading that **wholesale trading = 100% of turnover**: "Its filings describe the main line of business as wholesale Trading, which made up 100% of turnover" (`gapfin-infyner-overview.txt` line 247, third party, profile 2025-12-30).

  If the FY25 MGT-7 classifies all turnover as trading, then the P&L is most likely dominated by **purchases of stock-in-trade**, with little or no "cost of materials consumed" (owned conversion). That is consistent with the 05 thin-spread hypothesis (5–11% derived breakeven gross margin), but it **does not prove it**. [derived inference]
- **The 18% gross margin assumed in 05 and 08 remains an assumption.** Nothing found here confirms or refutes it.

**Cheapest route to the missing lines (paid; not bought).** Each of these would give the FY25 AOC-4 line items and, once filed, FY26:
- Tracxn financial report, "₹999 ₹249 (excl. taxes)" (`corpfin-tracxn.txt`);
- Infyner single-company report, "₹700 ₹449" (`gapfin-infyner-charges.txt`);
- MCA V3 public-document view (fee not checked) [UNVERIFIED].

### A.4 Reconciled charge register

**Method.** Credhive's charges tab lists each charge with its MCA charge ID, holder, amount, and creation, modification and satisfaction dates (page "Last updated on 27 Jul 2026"). Tofler's list (updated 04 Dec 2026) adds two later holders. It also shows every open Credhive charge, with matching amounts, and none of the satisfied ones. I therefore read Tofler's list as the open set. Infyner (30 Dec 2025) and Qorpiq give counts that match the Credhive dates at their snapshot times.

| # | Charge ID | Holder | Holder type (my label) | Amount (₹ Cr) | Created | Last modified | Satisfied | Status (as of) |
|---|---|---|---|---|---|---|---|---|
| 1 | 100836375 | State Bank of India | Bank | 3.42 | 11 Dec 2023 | — | 06 Apr 2024 | Satisfied |
| 2 | 100939322 | Orbis Trusteeship Services Pvt Ltd | Debenture/security trustee | 8.10 | 26 Feb 2024 | 16 Jul 2024 | 16 Jan 2026 | Satisfied |
| 3 | 100939323 | Catalyst Trusteeship Ltd | Debenture/security trustee | 6.00 | 26 Feb 2024 | — | 03 Jul 2025 | Satisfied |
| 4 | 100930577 | HDFC Bank Ltd | Bank | 30.00 | 30 Apr 2024 | 19 Feb 2025 | 19 Nov 2025 | Satisfied |
| 5 | 100993995 | RBL Bank Ltd | Bank | 32.00 | 24 Oct 2024 | — | — | Open (Dec 2026) |
| 6 | 101037500 | Equentia Financial Service Pvt Ltd | NBFC | 7.50 | 06 Jan 2025 | 04 May 2026 | — | Open |
| 7 | 101044219 | Credas Trusteeship Service Pvt Ltd | Debenture/security trustee | 10.00 | 22 Jan 2025 | — | 31 Jan 2026 | Satisfied |
| 8 | 101064371 | Standard Chartered Bank | Bank | 50.00 | 25 Feb 2025 | 20 Mar 2026 (Credhive); Tofler date 24 Aug 2026 | — | Open |
| 9 | 101083320 | Northern Arc Capital Ltd | NBFC | 25.00 | 29 Mar 2025 | 11 Mar 2026 | — | Open |
| 10 | 101124649 | Unity Small Finance Bank Ltd | Small finance bank | 50.00 | 11 Jul 2025 | 18 Jun 2026 | — | Open |
| 11 | 101145587 | HSBC | Bank | 21.00 | 06 Aug 2025 | 19 Nov 2025 | — | Open |
| 12 | 101170260 | Axis Bank Ltd | Bank | 20.00 | 23 Sep 2025 | — | — | Open |
| 13 | 101173777 | ICICI Bank Ltd | Bank | 43.75 (30.00 at creation per Infyner) | 03 Oct 2025 | 20 Mar 2026 | — | Open |
| 14 | 101192812 | InnoVen Capital India Pvt Ltd | Venture debt | 15.00 | 16 Oct 2025 | — | — | Open |
| 15 | 101218289 | Catalyst Trusteeship Ltd | Debenture/security trustee | 30.00 | 16 Oct 2025 | — | — | Open |
| 16 | 101335049 | IDFC First Bank Ltd | Bank | 75.00 | 25 Jun 2026 (Credhive); Tofler date 01 Jul 2026 | — | — | Open |
| 17 | 101338694 | RBL Bank Ltd | Bank | 60.00 | 30 Jun 2026 | — | — | Open |
| 18 | not seen | DBS Bank India Ltd | Bank | 35.00 | 19 Aug 2026 (Tofler "creation/modification") | — | — | Open (Tofler) |
| 19 | not seen | Kotak Mahindra Bank Ltd | Bank | 45.00 | 17 Sep 2026 (Tofler "creation/modification") | — | — | Open (Tofler) |

Where each row comes from:
- Rows 1–17: `sources/text/gapfin-credhive-charges.txt` lines 70–235. Each charge ID appears on lines 77–229, e.g. line 77 "101338694 / rbl bank limited / ₹60,00,00,000 / Creation : 30 Jun 2026".
- Rows 18–19: `gapfin-tofler-refetch.txt` lines 518–560 (and the original `opmodel-tofler-cocreate.txt` lines 723–900).
- ICICI's amount at creation: Infyner overview, "Others / Creation Date: 03 Oct 2025 / 30.00 cr", matched to charge ID 101173777 in `gapfin-infyner-charges.txt` line 216.
- All of these sources are third-party aggregators.

**Totals (derived):**

| Measure | Value | Check |
|---|---|---|
| Open charges at 27 Jul 2026 (rows 5, 6, 8–17) | **12 charges, ₹429.25 Cr** | Equals Credhive's own "Sum of Charges ₹ 429.25 Cr" (`gapfin-credhive-overview.txt` line 79–80). Exact match |
| Open charges at ~Dec 2026 (adds DBS, Kotak) | **14 charges, ₹509.25 Cr** (≈ $54.9M at 92.78, 10 Dec 2026) | Equals Tofler's 14 entries / "₹509.3 Cr" (Tofler rounds ICICI to 43.8) |
| Satisfied charges | **5 charges, ₹57.52 Cr** (SBI, Orbis, Catalyst ₹6 Cr, HDFC, Credas) | Not shown by Tofler |
| Ever registered | **19** (17 with known IDs + 2) | — |
| Open, by holder type | Banks ₹431.75 Cr (85%); NBFC/venture (Northern Arc, InnoVen, Equentia) ₹47.5 Cr (9%); trustee (Catalyst) ₹30 Cr (6%) | derived |
| New charges **created** Sep 2025 – Sep 2026 | Axis 20 + ICICI 43.75 + InnoVen 15 + Catalyst 30 + IDFC 75 + RBL 60 + DBS 35 + Kotak 45 = **₹323.75 Cr** (8 charges, at current amounts) | Replaces 02/04/05's "₹477.3 Cr created Sep 2025 – Sep 2026". Their figure treated modification dates (Unity, Northern Arc, Equentia, StanChart, HSBC) as creations |
| Created in calendar 2026 | IDFC 75 + RBL 60 + DBS 35 + Kotak 45 = **₹215 Cr** | The other ₹176.25 Cr with 2026 dates (Unity 50, ICICI 43.75, StanChart 50, Northern Arc 25, Equentia 7.5) are 2026 modifications of charges created in 2025. Their pre-modification amounts are unknown except ICICI's ₹30 Cr |
| Open charges vs FY25 revenue | 509.25 / 204.27 = **2.5x** | derived. FY25 revenue is the only audited figure |

**How each earlier reading fits:**

| Reading in corpus | Snapshot | Reconciled explanation |
|---|---|---|
| 01: Qorpiq "15 charges registered, 10 still open; latest created 16 Oct 2025" | Qorpiq record stamp 23 Jul 2026 | Charges created up to 16 Oct 2025 = 15 (rows 1–15). Satisfied by 31 Jan 2026 = 5. So 10 open. This matches the register after 31 Jan 2026 and before IDFC's creation on 25 Jun 2026. Qorpiq's charge data predates its record stamp |
| Infyner "Open charges 11 / Closed charges 3 / Total 14", "Open 125.68 cr, Satisfied 9.42 cr" | Profile 30 Dec 2025 | Matches the register after HDFC's satisfaction (19 Nov 2025) and before Orbis's (16 Jan 2026). Catalyst 101218289 is missing, probably not yet ingested. Infyner's ₹ totals use **amounts at creation** (e.g. ICICI ₹30 Cr), and its "Satisfied 9.42" = SBI 3.42 + Catalyst 6 excludes HDFC's ₹30 Cr, so the ₹ totals are internally inconsistent. Counts are reliable; amounts are not |
| Credhive "Sum of Charges ₹ 429.25 Cr" | 27 Jul 2026 | Exact sum of the 12 open charges at that date |
| 02/04/05: Tofler "14 charges, ₹509.3 Cr, 13 holders, latest Sep 2026" | 04 Dec 2026 | The **open** set. Tofler's dates are "creation/modification" dates. For example, HSBC's 19 Nov 2025 is a modification, and StanChart's 24 Aug 2026 is probably a further modification of charge 101064371, since there is no second StanChart ID [inference] |

**What the register says about the financing model** (charge amounts are secured limits, not drawn debt, and may include non-fund limits such as LCs and bank guarantees):

1. **Venture debt arrived first; banks followed.** The first non-SBI charges, on 26 Feb 2024 five months after incorporation, are two **trustee** charges created the same day with consecutive IDs (Orbis ₹8.1 Cr, Catalyst ₹6 Cr). Another trustee charge followed in Jan 2025 (Credas ₹10 Cr), then Catalyst ₹30 Cr in Oct 2025. Trustee charges usually secure debentures (NCDs), the standard wrapper for Indian venture debt. Who holds the debentures is not in the register. Venture Intelligence names Alteria Capital and InnoVen among funders (§5.3), but which debentures Alteria holds, if any, is [UNVERIFIED].
2. **Repayment and refinancing.** Three of the four early trustee-secured facilities (₹24.1 Cr) and the HDFC line (₹30 Cr) were **satisfied** between Jul 2025 and Jan 2026, while larger bank lines were added. That is consistent with refinancing expensive venture debt into cheaper bank working-capital lines as revenue scaled [derived inference].
3. **Bank lines scaled fastest in mid-2026.** Banks hold 85% of open limits: RBL ₹92 Cr across 2 charges, IDFC First ₹75 Cr, StanChart ₹50 Cr, Unity SFB ₹50 Cr, Kotak ₹45 Cr, ICICI ₹43.75 Cr, DBS ₹35 Cr, HSBC ₹21 Cr and Axis ₹20 Cr. Foreign banks (StanChart, HSBC, DBS) hold ₹106 Cr, which fits export receivables and trade-finance needs [inference].
4. **The "~$4M venture debt" in §5.3 should be retired.** It was a difference between a Venture Intelligence dollar total and the equity raised. The register shows identifiable venture or NBFC security of ₹47.5 Cr open (InnoVen, Northern Arc, Equentia) plus ₹30 Cr trustee-secured, and ₹24.1 Cr of trustee-secured facilities already repaid. Drawn amounts are unknown.

### A.5 Corrections to other sections (not rewritten; flagged here)

| Where | Statement | Correction |
|---|---|---|
| 01 §1 bullet "Debt is real but its size is unknown" and §2 table "Charges" row | 15 charges / 10 open / latest 16 Oct 2025; lenders not shown | Superseded by A.4: 19 charges ever, 14 open (₹509.25 Cr), 5 satisfied (₹57.52 Cr); latest 17 Sep 2026; all holders named |
| 01 §5.3 | "Lender names need the MCA charge register"; implied ≈ $4M venture debt | Superseded (A.4 point 4). A pointer has been added in §5.3 |
| 02 §6, 04 headline, 05 line 15 | "₹477 Cr created Sep 2025 – Sep 2026"; "₹391.3 Cr registered Mar–Sep 2026" | ₹323.75 Cr was **created** Sep 2025 – Sep 2026. ₹391.25 Cr carries **2026 dates**, but only ₹215 Cr of that is new charges; the rest are enhancements |
| 04 line 238; 05 line 434 | "Tofler page does not say whether each charge is open or satisfied" | Tofler lists only open charges. All 14 are open as of its 04 Dec 2026 update (derived from the match with Credhive's satisfied list) |
| 05 line 150 | Catalyst Trusteeship ₹30 Cr "probably NCDs" | Still an inference. There are now three more trustee charges (Orbis, Catalyst ₹6 Cr, Credas), all satisfied, which strengthens the venture-debt-via-debentures reading |

### What this teaches about the business model

- **The financing stack is part of the product.** A managed-manufacturing platform that books revenue gross (100% "wholesale trading") must fund the gap between paying plants and collecting from buyers. Scimplify built that stack in three steps. It started with trustee-secured venture debt (2024), moved to a mix of banks, NBFCs and venture lenders (2025), then scaled up bank and foreign-bank working-capital lines (2026, ₹215 Cr of new charges). That climb is what lets it grow without owning plants.
- **Bank appetite is evidence, but weak evidence.** Nine banks extending ₹431.75 Cr of secured limits suggests lenders saw receivables and inventory they could underwrite, presumably against FY25 accounts and later management numbers. It does not reveal margin, and the limits may be far from fully drawn.
- **Gross margin is still the unknown that decides everything.** At a 5–11% spread, ₹509 Cr of limits, if drawn, would cost about ₹51–61 Cr a year at 10–12% [UNVERIFIED rate assumption, as in 05]. That is a large share of gross profit. At 18% or more it is comfortable.

### Relevance to DeepRealm

- **No change to the earlier conclusion.** Scimplify is a possible **channel or customer** for process-chemistry services, not a competitor.
- **The register adds one practical point.** Scimplify's growth is financed with secured bank working-capital lines, so it is sensitive to batch failures and rework: a failed batch ties up financed inventory and receivables. That strengthens the pitch for by-product and impurity triage *before* tech transfer to a partner plant. It is still an argument, not evidence of demand.

### Open questions

1. Was the FY26 AGM held by 30 Sep 2026, or was an extension granted? Has the FY26 AOC-4 (standalone and consolidated) been filed? Check MCA V3 master data directly.
2. FY25 and FY26: cost of materials, purchases of stock-in-trade, inventory change, receivables, inventory, payables, short- vs long-term borrowings, cash.
3. How much of the ₹509.25 Cr is drawn, and how much is non-fund (LC/BG)? Who holds the debentures behind the Catalyst ₹30 Cr charge?
4. What are the MCA charge IDs and exact creation dates for the DBS and Kotak charges? Does Tofler's StanChart date of 24 Aug 2026 reflect a further modification?
5. Infyner reports "14 court cases on record, 10 pending, 0 filed against the company", all in District Court (`gapfin-infyner-overview.txt` lines 200, 250, 495; third party, profile 2025-12-30). If accurate, all 14 were filed **by** Cocreate. For a trader extending credit, that pattern would fit recovery suits or cheque-dishonour complaints against buyers [UNVERIFIED inference]. That would be a direct signal of receivable risk. Case types and counterparties were not investigated.

### Gaps

- MCA V3 charge index and master data: HTTP 403 to this client. All charge data is from aggregators.
- TheKredible: HTTP 530. Zaubacorp, Tofler Pro, Tracxn and Infyner financial line items: paywalled. No report was purchased.
- The web-search budget for the session ran out during this gap-fill. I could not run a final search for an Entrackr "Fintrackr" FY25 or FY26 piece with an expense breakdown.
- Consolidated FY25 figures (UAE and Indonesia subsidiaries) were not found anywhere.

### Leads not confirmed

- [UNVERIFIED] Alteria Capital holds the debentures behind one of the trustee charges (Orbis, Catalyst or Credas). This is based only on Venture Intelligence listing Alteria as a funder.
- [UNVERIFIED] The MCA V3 document-view fee is low (around ₹100 per company). From memory; not checked.

### Sources (addendum)

| # | Source | URL | Local file | As of |
|---|---|---|---|---|
| G1 | Credhive charges tab (third party) | https://www.credhive.in/ind/corporate/U21009KA2023PTC179006/COCREATE%20GLOBAL%20TECHNOLOGIES%20PRIVATE%20LIMITED/charges | `sources/text/gapfin-credhive-charges.txt` | page updated 2026-07-27; fetched 2026-12-11 |
| G2 | Credhive overview ("Sum of Charges ₹ 429.25 Cr"; "Last AGM 2025-09-29") | https://www.credhive.in/ind/corporate/U21009KA2023PTC179006/COCREATE%20GLOBAL%20TECHNOLOGIES%20PRIVATE%20LIMITED/overview | `sources/text/gapfin-credhive-overview.txt` | 2026-07-27 |
| G3 | Infyner charges (IDs, open/closed counts) | https://www.infyner.com/charges/cocreate-global-technologies-private-limited/U21009KA2023PTC179006 | `sources/text/gapfin-infyner-charges.txt` | profile 2025-12-30 |
| G4 | Infyner overview (100% wholesale trading; open/satisfied totals; court cases) | https://www.infyner.com/company/cocreate-global-technologies-private-limited/U21009KA2023PTC179006 | `sources/text/gapfin-infyner-overview.txt` | 2025-12-30 |
| G5 | Tofler (re-fetch; open charges; AGM) | https://www.tofler.in/cocreate-global-technologies-private-limited/company/U20119KA2023PTC179006 | `sources/text/gapfin-tofler-refetch.txt`; `sources/api/opmodel-tofler-charges.json` | updated 2026-12-04 |
| G6 | InstaFinancials (AGM, balance-sheet date) | https://www.instafinancials.com/company/cocreate-global-technologies-private-limited/U21009KA2023PTC179006 | `sources/text/gapfin-instafinancials-overview.txt` | 2026-11-10 |
| G7 | Inc42 Datalabs financials (re-fetch; FY25 standalone only) | https://inc42.com/company/scimplify/financials/ | `sources/text/gapfin-inc42-financials-refetch.txt` | 2026-12-11 |
| G8 | Zaubacorp (re-fetch; paywalled) | https://www.zaubacorp.com/company/COCREATE-GLOBAL-TECHNOLOGIES-PRIVATE-LIMITED/U20119KA2023PTC179006 | `sources/text/gapfin-zauba-refetch.txt` | snapshot 2026-07-13 |
| G9 | Dealroom news citing Entrackr ("yet to file FY26 financials") | https://dealroom.co/news/139417-scimplify-raises-19m-series-c-doubles-valuation-to-245m/ | WebFetch only | 2026-07-16 |
| G10 | Inc42 FY26 startup financial tracker (no Scimplify entry) | https://inc42.com/?p=561947 | not saved (0 matches) | 2026-12-07 |
| G11 | MCA V3 View Index of Charges (HTTP 403) | https://www.mca.gov.in/content/mca/global/en/mca/fo-llp-services/view-index-of-charges.html | — | 2026-12-11 |
| G12 | Rupeia deep report ("Audited figures not published") | https://www.rupeia.com/aif/independent-report/rupeia-deep-report-03-scimplify | `sources/text/deals-rupeia-deep-report-2026-11-07.txt` | 2026-11-07 |
| G13 | Companies Act s.96 AGM timing and RoC extension; ITI Ltd Bengaluru RoC FY26 extension (third-party search snippet) | https://www.investywise.com/?p=119713 ; https://taxguru.in/?p=1077613 | — | 2026-12-11 |
