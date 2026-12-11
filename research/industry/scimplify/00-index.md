# Scimplify deep dive: index and executive summary

As of 2026-12-11. Synthesis of dossiers 01–08 (including every Addendum and Verification log), the 13 CSVs in `data/` and spot checks of primary text in `sources/`. Companion analysis: [09-business-model-lessons.md](09-business-model-lessons.md).

Conventions. INR crore (Cr) = 10 million INR. Indian FY ends 31 March (FY25 = Apr 2024–Mar 2025). USD conversions use ECB reference rates in `sources/api/corpfin-usd-inr-frankfurter.json` and `sources/api/corpfin-usd-inr-fy25-series.json` (rule in conflict C7). *Derived* = arithmetic done in this corpus. `[UNVERIFIED]` = no source supports it. **Company claim** = Scimplify or its founders; **third party** = press, analysts, MCA-data aggregators, filings of other companies. A catalogue entry, listing or registration is never treated as evidence of sales. Every MCA figure here comes through aggregators (Tofler, Credhive, Infyner, Inc42, Tracxn, Qorpiq); the MCA V3 portal returned HTTP 403.

---

## 1. One-page summary

**What it is.** Scimplify is the brand of **Cocreate Global Technologies Pvt Ltd** (CIN U20119KA2023PTC179006, earlier U21009…; incorporated 22 Sep 2023; Bengaluru) ([01 §2.1](01-corporate-and-financials.md#21-indian-operating-company)). It is an "asset-light" managed-manufacturing and sourcing platform. It takes a customer's specification, develops or sources a route, has the product made at partner plants and sells it on its own invoice. It has a UAE subsidiary (Scimplify Chemtech FZ-LLC), entities or offices in the US, Japan and Indonesia, and an agro sister company, Scimax Agrosciences Pvt Ltd (incorporated 5 Dec 2025) ([01 §2.2](01-corporate-and-financials.md#22-subsidiaries-offices-and-affiliates)).

**What it sells** ([03 §4](03-services-products-and-platform.md#4-service-lines-how-the-company-describes-them), [05 §1](05-operating-model-and-unit-economics.md#1-what-is-sold)):
1. Contract or managed manufacturing (CMO), "from gram-scale route work to hundreds of tonnes a month, without you owning a plant" (company, CMO page).
2. CRO and process development: route scouting, process optimisation and impurity profiling in its own labs in Hyderabad, Bengaluru and Gujarat (company claim).
3. Catalogue sourcing: about 6,920 unique product URLs with templated MOQ and lead times. This is a lead funnel, not evidence of sales.
4. Since 2026: critical metals, recycling, advanced materials and CASE. Agro technicals, formulations and private label sit alongside.
5. The ATOMS platform, renamed Scinode in 2026, coordinates the work. No subscription or commission revenue is disclosed (Sacra).

**How it makes money.** It acts as principal. It buys or tolls the product, books gross product revenue and earns "the spread between what the buyer pays and what the partner factory charges, plus development fees" (Rupeia, third party; [05 §5](05-operating-model-and-unit-economics.md#5-pricing-model)). In its MCA filings the main business is "wholesale Trading, which made up 100% of turnover" (Infyner reading of FY25 filings, `sources/text/gapfin-infyner-overview.txt:247`). Gross margin is not public. If the claimed EBITDA breakeven is true at the claimed run rate, the implied blended gross margin is about 5–11% (derived, assumption-dependent; [05 §6.3](05-operating-model-and-unit-economics.md#63-implied-gross-margin-at-breakeven-derived-assumption-dependent)).

**How big.**
- **Filed (via aggregators).** FY24 (six months) operating revenue ₹17.74 Cr. FY25 operating revenue about ₹200 Cr; total revenue ₹204.27 Cr (≈ $24.2M at the FY25 average of 84.54, derived). FY25 net loss ₹25.38 Cr; estimated EBITDA −₹21.1 Cr (−10.3%) ([01 §4.1](01-corporate-and-financials.md#41-reported-figures-standalone-cocreate-global-technologies-pvt-ltd)).
- **Claimed.** About $200M annualised run rate in Oct 2026 (≈ ₹1,903 Cr, derived), "tripling" year on year, and EBITDA-positive for two months (co-founder Sachin Santhosh to TechCrunch, 2026-10-14).
- **Not yet visible.** FY26 accounts did not appear on any aggregator as of 2026-12-11 ([01 §A.2](01-corporate-and-financials.md#a2-fy26-filing-status)).
- **People.** About 340 staff including about 70 scientists in Oct 2026 (company figure via TechCrunch). Settled table in C8.

**Who funds it, and why.**
- **Equity.** $78.17M across four rounds ([02 §1](02-funding-and-investors.md#1-summary)):
  - seed, Dec 2023 (3one4, BEENEXT);
  - Series A, Aug 2024 (Omnivore, Bertelsmann);
  - Series B, Mar 2025, $40M at $150M post (Accel, Bertelsmann);
  - Series C/"strategic" round, Jul–Oct 2026, $25M at a reported $245–250M post, led by Hitachi Ventures with Henkel, Teknor Apex and an unnamed Japanese chemical company.
- **Investor thesis.** Hitachi Ventures: "India has the manufacturing capacity, but much of it sits underused, without the science and quality systems global customers require" ([02 §7.6](02-funding-and-investors.md#76-hitachi-ventures-strategic-round-lead)). The narrative moved from procurement platform (2023) to science-led CMO (2024–25) to critical-materials supplier with AI (2026) ([02 §8](02-funding-and-investors.md#8-how-the-investor-base-changed)).
- **Valuation.** About 1.25x the claimed run rate, which is a manufacturing multiple, not a software one.
- **Debt.** 14 open secured charges totalling ₹509.25 Cr of limits (not drawn debt) from 13 holders ([01 §A.4](01-corporate-and-financials.md#a4-reconciled-charge-register)).

**Key deals and customers** ([04 §2–3](04-deals-customers-partnerships.md#2-strategic-investors-and-what-they-buy)):
- **Customers who became investors.** Hitachi, Henkel and Teknor Apex. Teknor Apex is also to be a US manufacturing partner, and it is the only partner plant named anywhere.
- **Customers named by the company.** Dr. Reddy's, Hetero, Coromandel, Godrej Agrovet, Mankind, BASF, Holcim, Coherent, TDK, Marubeni and "Sanyo". No customer has confirmed, and no contract value is known.
- **Third-party transaction evidence** ([04 Addendum A](04-deals-customers-partnerships.md#a-what-the-evidence-is-by-type)):
  - antimony trioxide and bulk inorganics shipped to the US;
  - tungsten oxide purchase orders on Umiya Tubes (₹12.56 Cr + ₹9.64 Cr incl. GST; one order reported cancelled);
  - Vietnamese yellow phosphorus;
  - a US breach-of-contract suit by an antimony buyer (filed 2026-09-24; seen at search-summary level only).
- **Agro registrations.** A large CIB&RC footprint: 14+ "manufacture for export" technical approvals and 282 + 127 registration certificates (CRs).

**Who runs it** ([06 §1](06-people-and-organisation.md#1-summary)):
- **Co-founders.**
  - Salil Srivastava: largest holder at 19.4%; ex-ITC; led Zetwerk's chemicals vertical.
  - Sachin Santhosh: public face; IIT Madras, Credit Suisse, OfBusiness, Bizongo.
  - Dheeraj Dhingra: ex-Zetwerk.
  - Hersh Manek: named as a co-founder from Oct 2026; runs manufacturing, critical metals and quality.
- **Board.** Two whole-time directors and no visible investor nominee.
- **Technical seniors.** VP R&D Dr Ramasubramanian Shanmuganathan; Prem Kumar (SCI Hyderabad); Chief Scientific Advisor Dr Javed Iqbal; CEO Agro Chemicals Sudheer Kumar.
- **Shape of the organisation.** An operator team running a matrix of category P&L owners over shared sourcing, manufacturing, R&D, quality and EXIM functions.

**Bottom line for DeepRealm** (detail in [09 §3](09-business-model-lessons.md#3-what-scimplify-type-companies-could-be-to-deeprealm)):
- Best use: a **channel**, plus a small, specific **customer** in its agro and pharma process work.
- **Not a competitor** in first-principles chemistry today; it overlaps only in AI positioning.
- **Not a model to copy** wholesale: it is a working-capital-heavy trading business with a lab at the front.

---

## 2. The 12 facts that matter most

| # | Fact | Basis and as-of | Where |
|---|---|---|---|
| 1 | Legal entity Cocreate Global Technologies Pvt Ltd, incorporated 22 Sep 2023. Two whole-time directors (Srivastava, Santhosh). No offshore holding company | MCA aggregators and GLEIF, 2026-12-11 | [01 §2.1](01-corporate-and-financials.md#21-indian-operating-company), [06 §3.1](06-people-and-organisation.md#31-board) |
| 2 | It is a principal trader: revenue is booked gross, and "wholesale Trading … 100% of turnover" (FY25 MCA activity field) | Infyner (third party), profile 2025-12-30; Sacra; Rupeia | [01 §A.3](01-corporate-and-financials.md#a3-fy25-cost-lines-and-gross-margin-still-not-public), [05 §5](05-operating-model-and-unit-economics.md#5-pricing-model) |
| 3 | FY25: operating revenue ≈ ₹200 Cr (total ₹204.27 Cr), net loss ₹25.38 Cr, estimated EBITDA −₹21.1 Cr, total assets ₹424.7 Cr. FY24 operating cash flow −₹17.37 Cr on ₹17.74 Cr of revenue | Entrackr, Inc42, TheKredible snippet (MCA-derived) | [01 §4.1](01-corporate-and-financials.md#41-reported-figures-standalone-cocreate-global-technologies-pvt-ltd) |
| 4 | Gross margin is not public. If the claimed EBITDA breakeven is true at the ~₹1,900 Cr run rate, blended gross margin is ≈ 5–11% (derived). Listed distributors earn 23.6–25.4% | Derived from stated headcount and cost assumptions | [05 §6.3](05-operating-model-and-unit-economics.md#63-implied-gross-margin-at-breakeven-derived-assumption-dependent) |
| 5 | Claimed ~$200M run rate and two EBITDA-positive months (Oct 2026). FY26 accounts were still not visible on 2026-12-11. The FY26 AGM was due by 30 Sep 2026 unless extended | Company claim; aggregators | [01 §4.3](01-corporate-and-financials.md#43-fy26-and-fy27-claims-and-estimates), [01 §A.2](01-corporate-and-financials.md#a2-fy26-filing-status) |
| 6 | Equity $78.17M. Price per share rose from ₹33,676 (Series A) to ₹1,43,012 (Series C), 4.25x (derived). Post-money ≈ ₹2,323 Cr (~$245M; Entrackr), against $300M sought in Mar 2026 talks | RoC filings via Entrackr; ET | [01 §5.1](01-corporate-and-financials.md#51-equity-rounds), [02 §1](02-funding-and-investors.md#1-summary) |
| 7 | Debt stack: 14 open charges for ₹509.25 Cr of limits (2.5x FY25 revenue, derived). Holders: 9 banks (85%), 3 NBFC or venture lenders and 1 trustee. ₹215 Cr of new charges were created in 2026. Three of four early trustee-secured (venture-debt-type) facilities were repaid | Credhive and Tofler (third party) | [01 §A.4](01-corporate-and-financials.md#a4-reconciled-charge-register) |
| 8 | Strategic customers became shareholders (Hitachi Ventures lead; Henkel; Teknor Apex, also US manufacturing partner) | TechCrunch, Mint, Global Venturing, 2026-10-14 | [04 §2](04-deals-customers-partnerships.md#2-strategic-investors-and-what-they-buy) |
| 9 | The mix is drifting to metals and materials. Claimed: energy, electronics and defence are 45–50% of revenue (from <15%). Seen in trade data: antimony trioxide is 53.5% of the visible US-customs mass (derived; mass, not revenue) | TechCrunch (claim); ImportGenius snippets; Umiya Tubes disclosures | [04 Addendum B](04-deals-customers-partnerships.md#b-implied-revenue-mix-vs-the-company-claim) |
| 10 | Operations (company claims): 500+ partner plants, ~90% in India; ~70 scientists across three R&D sites; R&D spend ₹25–30 Cr a year; one tech-transfer manager covers 3–4 plants | TechCrunch, BusinessLine, Keka job ads | [05 §2](05-operating-model-and-unit-economics.md#2-how-an-order-flows-end-to-end), [05 §7](05-operating-model-and-unit-economics.md#7-the-role-of-rd-and-process-chemistry) |
| 11 | No computational chemistry: 0 of 113 open roles; no patents or papers with a Scimplify affiliation; "AI to predict the Route of Synthesis" is something its teams "envision adopting" (blog, updated 2026-10-13); $2M of the $25M round goes to Scinode | Keka JSON; Google Patents, OpenAlex, Crossref; company blog | [05 §8](05-operating-model-and-unit-economics.md#8-what-ai-does-in-the-stack), [05 §A.1](05-operating-model-and-unit-economics.md#a1-bottom-line) |
| 12 | The agro chemistry is concrete and regulated. It includes export technical registrations (chlorantraniliprole, pyroxasulfone, permethrin, deltamethrin and others), a boscalid TIM rejection ("NIL A.I. content"), and a retrospective indoxacarb S/R-isomer requirement covering 7 Cocreate/Scimax products | CIB&RC minutes (government record; registrations, not sales) | [04 Addendum C](04-deals-customers-partnerships.md#c-what-this-means-for-deeprealms-by-productimpurity-triage) |

---

## 3. Conflict settlement

Each row names the primary or best available evidence, the reading to use from now on, and the statements it supersedes. The superseded text has not been rewritten in the dossiers; treat this table as controlling.

| # | Conflict | Evidence checked | Use this reading | Superseded |
|---|---|---|---|---|
| C1 | **Secured charges.** 01: 15 charges (10 open), latest 16 Oct 2025, lenders unknown, ≈ $4M venture debt. 02/04/05: 14 charges, ₹509.3 Cr, latest Sep 2026 | Credhive charge list by MCA charge ID, "Sum of Charges ₹ 429.25 Cr" (`sources/text/gapfin-credhive-overview.txt:79-80`, page dated 2026-07-27; `gapfin-credhive-charges.txt:70-235`). Tofler open list, updated 2026-12-04 (`gapfin-tofler-refetch.txt:518-560`). Both are aggregators; MCA V3 returned 403 | **19 charges ever registered. 14 are open, totalling ₹509.25 Cr of secured limits (≈ $54.9M at 92.78 on 2026-12-10, derived). The latest is Kotak, dated 17 Sep 2026 (a Tofler "creation/modification" date; charge ID not seen). 5 are satisfied (₹57.52 Cr).** ₹323.75 Cr was *created* Sep 2025–Sep 2026, of which ₹215 Cr in CY2026; other 2026 dates are enhancements. Drawn debt is unknown. Qorpiq's "15/10" is a snapshot from between 31 Jan and 25 Jun 2026 | 01 §1, §2.1 "Charges" row and §5.3, including the ≈ $4M venture-debt estimate (already flagged in 01). 02 §6, 04 §1 and §6, and 05 Summary and §9: "₹477 Cr created Sep 2025–Sep 2026" and "₹391.3 Cr registered Mar–Sep 2026". 04 §6 and 05 log: "Tofler does not say open or satisfied" (Tofler lists the open set) |
| C2 | **Charge-holder count.** 05: "13 lenders". 04: 12 lenders + 1 trustee | Holder list in [01 §A.4](01-corporate-and-financials.md#a4-reconciled-charge-register) | **13 distinct holders of the 14 open charges = 12 lenders + 1 security trustee.** The 12 lenders are 9 banks (RBL, with 2 charges; Standard Chartered; Unity SFB; HSBC; Axis; ICICI; IDFC First; DBS; Kotak) and 3 NBFC or venture lenders (Northern Arc, InnoVen, Equentia). The trustee is Catalyst Trusteeship; the debenture holder behind it is unnamed | 05 Summary "₹509.3 crore of charges from 13 lenders" |
| C3 | **FY26 revenue.** 01: ₹600–1,000 Cr (upper end if the "₹1,000 crore" is FY26). 05 and 04: ₹500–700 Cr, with ₹1,000 Cr cumulative | BusinessLine 2026-07-09, `people-businessline-2026-07-09-doubling-revenue.txt:277`: "after crossing ₹1,000 crore in cumulative revenue since 2023". Krishi Jagran (page "Updated 2 April, 2026"), `corpfin-krishijagran-1000cr.txt:206`: "crossed the significant milestone of ₹1000 crore in revenue", no period. ET 2026-03-26: run rate "approximately Rs 800-900 crore". No FY26 filing seen | **₹1,000 Cr is cumulative, not FY26 revenue**; the only source that states a period says so. **FY26 revenue is unknown `[UNVERIFIED]`.** Planning band **₹500–800 Cr (derived)**. The lower part comes from 05's run-rate interpolation. The top applies only if the April 2026 headline is the same cumulative milestone: 1,000 − 17.74 − ≈200 ≈ ₹782 Cr. That sits above the run-rate path, so the founder claims cannot all be exact (GST-inclusive or group-level counting would explain part of it `[UNVERIFIED]`). The 3one4 "₹800 crore … in 22 months" remains unreconciled | 01 §4.3: the ₹1,000 Cr upper bound and the open reading that it is FY26 revenue (01's own verification log already rated it weak) |
| C4 | **Plant ownership.** 01: "the company says it owns no plants", "Asset-light means no plants". 04: only owned assets appear to be R&D labs. 03/05/06: signs of owned or operated capacity | CMO page, `services-site-cmo.txt:28`: "Our own plants sit alongside a network of audited manufacturing sites". Keka 85988 (Factory Finance, Halol) and 81685 (Assistant Manager-HR (Factory), Agro Chemical dept, Halol; Factories Act and contract labour). Scimax Agrosciences, activity "Manufacture of chemicals and chemical products" (`people-third-party-snippets.txt:28`). CIB&RC: new factory address at RIICO Hanumangarh endorsed for 282 Cocreate CRs (TF055) and 127 CRs moved from "Agriserve" to Scimax (TF056). FY25 turnover 100% trading (Infyner). Mar 2025: "considering acquiring one or two chemical factories" (TechCrunch) | **No owned plant is confirmed by any filing or press report. FY25 had no manufacturing turnover. By late 2026, operated agro capacity is likely but its tenure (owned, leased, loan-licence) is unknown `[UNVERIFIED]`.** The signals are Halol, the Hanumangarh factory address on Cocreate registrations, Scimax and the "own plants" wording. Specialty, metals and export volume runs through partner plants (~90% India, company claim) and third-party producers | 01 §1 bullet "the company says it owns no plants" (no such company statement exists; the CMO page says the opposite) and 01 lesson 2 "Asset-light means no plants". 04 §8 "Its only owned assets appear to be R&D labs" |
| C5 | **R&D lab count.** 01: two labs. 03: "3 R&D Labs", third unidentified. 05: Gujarat is the third | Careers timeline, `services-site-careers.txt:33-100`: "January 2024: 1st SCI Lab Opened", "December 2024: 2nd" lab. Wayback 2026-07-17 counter "3 R&D Labs". BusinessLine L280: "spends ₹25-30 crore annually on R&D across facilities in Bengaluru, Hyderabad and Gujarat"; "recently invested about ₹15 crore to establish a new R&D laboratory in Bengaluru" | **Three R&D locations by mid-2026: Hyderabad (SCI, Genome Valley), Bengaluru (Attibele) and an unnamed Gujarat site** (founder claim). Whether the "new" ₹15 Cr Bengaluru lab is the Attibele centre or an additional site is open. "Two labs" was correct for Mar 2025 (Forbes) | 01 §2.3 and Relevance "two labs" (dated, not wrong); 03 §1 and §7 "third lab not named" |
| C6 | **Cap-table stakes.** 01/02/04: 3one4 15.54%, Accel 13.84%. 06: 15.2% and 13.7% | Entrackr, `opmodel-entrackr-series-c-exclusive.txt:76`: "After the allotment of the Series C round, 3one4 Capital will remain the largest external shareholder with a 15.54% stake, followed by Accel India at 13.84%". Mint, `people-mint-2026-10-14-hitachi.txt:166`: "Per the … (MCA) platform accessed via Tracxn … 3one4 Capital at 15.2% and Accel at 13.7%" (no date or basis). Neither is an SH-7 or PAS-3 filing | **Use Entrackr's explicitly post-Series C figures** (3one4 15.54, Accel 13.84, Omnivore 12.14, Bertelsmann 10.26, Hitachi 3.28%). Cite Mint/Tracxn as an alternative basis of unstated date (possibly pre-allotment `[UNVERIFIED]`). The gap is ≤ 0.34 pp and changes no conclusion | 06 §3.2 should be read alongside Entrackr's figures |
| C7 | **FY25 USD conversion.** 01: ≈ $24.2M (₹204.27 Cr at 84.54). 04: ≈ $23.4M (₹200 Cr at 85.44). 08: $23.9M (₹204.3 Cr at 85.44) | ECB series: FY25 average 84.54 (257 daily rates); 85.44 on 2025-03-31 | **Rule: quote INR first. Convert flows (revenue, P&L) at the period-average rate and stocks or limits at the dated spot rate.** FY25 total revenue ₹204.27 Cr ≈ **$24.2M**; operating revenue ≈ ₹200 Cr ≈ **$23.7M** (derived at 84.54). Charges ₹509.25 Cr ≈ $54.9M at 92.78 (2026-12-10) | 04 §10 "$23.4M at ₹85.44"; 08 §2.2 "~$23.9M"; 04 §6 "$53.5M at ₹95.2" (all alternate bases) |
| C8 | **Scientists and headcount** (definitions differ) | See table below | **Employees ≈ 340 (Oct 2026, company figure); in-house scientists ≈ 70.** The Dec 2026 third-party 426–436 may include plant or contract staff. **"600+ scientists, CROs, and advisors" is a network figure, not headcount** | 03 §2's use of "250+ Curious Minds" as headcount (a stale careers counter) |
| C9 | **Competitor verdict.** 01/04/05/06: not a competitor. 07: "partial overlap" (Scinode, Chemstack). 01: Scinode "claims route selection" | 0/113 job postings mention computational, DFT, quantum, kinetics or calorimetry (Keka JSON; [06 §5.3](06-people-and-organisation.md#53-what-rd-does-according-to-the-job-descriptions-company-keka-2026-12-11)). No Scimplify patents or papers ([05 §A.2](05-operating-model-and-unit-economics.md#a2-patents)). Blog: route prediction is something its teams "envision adopting". Scinode tile "Computational Modelling" has no text (03 §4). Mstack "RetroRank" 72.6% top-1 (company claim; [08 §7.3](08-market-and-business-model-economics.md#73-what-the-platforms-themselves-do)) | **Not a competitor in first-principles barriers, transition states or rates today. Positioning overlaps: ML or LLM route suggestion (Scira, Chemstack) is marketed as part of the platform offer and could be bundled free on the platforms' own projects.** Rating: low, watch. The two verdicts agree once "product" is separated from "positioning" | None removed; 07's "partial overlap" is read as positioning overlap |
| C10 | **Zetwerk plant share (08).** "In-house plant GMV 8.3%→13.9%" shown beside "third-party-sourced 96.51%→80.46% of manufacturing revenue" | Zetwerk Prospectus 2026-10-19 (primary, audited offer document), via [08 §A.3](08-market-and-business-model-economics.md#a3-third-party-vs-own-plants-and-the-reconciliation-of-08s-two-figures): p.325 L18954–18956; p.30 L2347; p.322 L18782 | **Own-plant share of manufacturing revenue: 7.10% → 28.82% → 33.17% (FY24→FY26), 52.58% in Q1 FY27.** 96.51% → 80.46% is the third-party-sourced share of *combined* manufacturing + ecosystem revenue. 8.12% → 13.93% is the *ODM (design-led)* share of manufacturing GMV | 08 §0.3 and §4 "pattern that survives" (08 §A.10 already records the correction) |
| C11 | **Failure or litigation record.** 05 §7.1 and §A.1: no Scimplify-specific court case found. 04 Addendum: US cases | 04 Addendum A: *Pegasus Maritime v. Cocreate* (S.D.N.Y. 1:25-cv-10050, interpleader, filed 2025-12-03, dismissed 2026-01-16). *Sandery Polymers v. Cocreate and Scimplify Chemtech FZ-LLC* (D.N.J. 3:2026cv12637, "diversity breach of contract", filed 2026-09-24; summary only). Infyner: "14 court cases … 0 filed against the company" | **There is a non-company record of a commercial dispute in the antimony trioxide line.** Its nature (quality, delivery, payment) is unknown. 05's negative holds only for the FDA, CDSCO and Indian databases it could reach | 05 §7.1 bullet 3 and §A.1 point 4 as general statements |
| C12 | **Acquisitions.** 04 §8: none | Careers timeline: "June 2025: Made 1st acquisition: 100 factories in Japan" (meaning unclear). TF056: 127 Agriserve CRs moved to Scimax | **No acquisition is confirmed by filing or press; two signals are unexplained** | 04 §8 "None found" stands only as "none confirmed" |
| C13 | **Scimax directors.** 01 §2.2: shares 2 directors with Cocreate (both founders) | Qorpiq company digest, `people-third-party-snippets.txt:28`: directors Srivastava and Sudheer Kumar; Santhosh listed as "Non-Individual Subscriber" | **Directors: Srivastava and Sudheer Kumar (CEO Agro).** Ownership is still unknown | 01 §2.2 Scimax row |
| C14 | **Revenue-mix baseline** | TechCrunch (Oct 2026): 45–50%, "up from less than 15% a year ago". BusinessLine (Jul 2026, L276, L278): "nearly 40 per cent", "less than 10 per cent … six months ago". Overseas share: TechCrunch "<5%" about 18 months earlier vs Mint "20%" a year earlier | **The direction is consistent across sources; the levels are founder claims with shifting sector definitions.** Quote ranges, not points | Point estimates used without the baseline caveat |

**Headcount and scientists, unified (C8)**

| Definition | Value | As of | Source and type |
|---|---|---|---|
| Employees, company figure | 150 | 2025-03 | TechCrunch 2025-03-12 (company) |
| Employees, press fact sheet | 260 | 2026-02-28 | Entrepreneur India |
| Employees, company figure | ~340 | 2026-10-14 | TechCrunch, `deals-techcrunch-25m-2026-10-14.txt:31` |
| India legal-entity payroll (likely EPFO-based) | 236 / 248 | 2025-08-31 / 2026-05-01 | Tracxn (aggregator) |
| Third-party profile count | 426 / 436 | 2026-12 | Inc42 Datalabs / LinkedIn |
| Job-ad boilerplate | "250+", "300+", "400+", "450+" | 2025-08 to 2026-12 | Keka (old ads not edited; unreliable) |
| Careers counter | "250+ Curious Minds" | live 2026-12-11 | `services-site-careers.txt:33-34` (stale counter) |
| In-house scientists | 30+ → "more than 50 … in two labs" → ~70 | 2025-02 → 2025-03 → 2026-10 | Company blog; Forbes; TechCrunch |
| Network, not staff | "600+ scientists, CROs, and advisors" (also "In-house labs backed by 600+ scientists and advisors"); Scinode "1000+ Research partners" | live 2026-12-11 | `services-site-home.txt:74,88`; Scinode researcher page |

---

## 4. File map

**Dossiers**

| File | Scope | Read especially |
|---|---|---|
| [01-corporate-and-financials.md](01-corporate-and-financials.md) | Entity, subsidiaries, FY24–FY25 figures, FY26 claims, cap table, debt | [Addendum §A.4](01-corporate-and-financials.md#a4-reconciled-charge-register) (charge register, controlling) |
| [02-funding-and-investors.md](02-funding-and-investors.md) | Rounds, valuation path, cap table, investor theses, peer rounds | [§8](02-funding-and-investors.md#8-how-the-investor-base-changed) (narrative by round) |
| [03-services-products-and-platform.md](03-services-products-and-platform.md) | Service lines, catalogue, ATOMS to Scinode, labs, certifications, Wayback history | [§3](03-services-products-and-platform.md#3-how-the-offering-changed-2024-to-2026-wayback), [§6.2](03-services-products-and-platform.md#62-scinode-2026) |
| [04-deals-customers-partnerships.md](04-deals-customers-partnerships.md) | Deals, customers, partners, international, events | [Addendum](04-deals-customers-partnerships.md#addendum-what-scimplify-actually-ships-trade-flow-product-registration-and-supplier-disclosure-evidence-of-product-mix-and-customers) (trade flows, CIB&RC, litigation) |
| [05-operating-model-and-unit-economics.md](05-operating-model-and-unit-economics.md) | Order flow, risk allocation, pricing, unit economics, AI, jobs | [§6.3](05-operating-model-and-unit-economics.md#63-implied-gross-margin-at-breakeven-derived-assumption-dependent), [Addendum §A.6](05-operating-model-and-unit-economics.md#a6-who-is-the-technical-buyer) (technical buyer) |
| [06-people-and-organisation.md](06-people-and-organisation.md) | Founders, board, leadership, R&D organisation, hiring | [§5](06-people-and-organisation.md#5-rd-organisation-the-technical-buyers) |
| [07-competitive-landscape.md](07-competitive-landscape.md) | Four model types, Indian and global peers, failures | [§6](07-competitive-landscape.md#6-failures-pivots-and-why), [§7](07-competitive-landscape.md#7-differentiation-among-the-current-indian-cohort) |
| [08-market-and-business-model-economics.md](08-market-and-business-model-economics.md) | Market, value-chain margins, failure modes, illustrative unit economics | [Addendum §A.2–A.9](08-market-and-business-model-economics.md#a2-segment-revenue-and-gross-margin-fy2024fy2026) (Zetwerk measured benchmark, controlling) |
| [09-business-model-lessons.md](09-business-model-lessons.md) | How this business works; what it means for DeepRealm | — |

**Data (`data/`, data rows excluding header, counted 2026-12-11)**

| CSV | Rows | Content |
|---|---:|---|
| `financials.csv` | 90 | FY24–FY25 lines, claims, valuations |
| `entities.csv` | 45 | Legal identifiers, subsidiaries, linked companies |
| `funding-rounds.csv` | 86 | Round facts, allotments, stakes |
| `deals.csv` | 88 | Deals, customers, partners (D001–D088) |
| `trade-flows-and-registrations.csv` | 78 | Bills of lading, export records, CIB&RC, litigation (TF001–TF078) |
| `operating-model-facts.csv` | 67 | Operating facts and benchmarks (OM01–OM67) |
| `job-postings.csv` | 113 | Keka active roles, 2026-12-11 |
| `people.csv` | 73 | People facts, patents, adviser titles |
| `services.csv` | 24 | Service lines in company wording |
| `products-catalogue.csv` | 297 | Catalogue sample (listings, not sales) |
| `platform-claims-over-time.csv` | 48 | Dated site metrics |
| `competitors.csv` | 106 | 38+ companies, long format |
| `market-benchmarks.csv` | 201 | Market and margin benchmarks, incl. 125 Zetwerk/OfBusiness offer-document rows |

**Sources (`sources/`; untrusted downloaded data)**

| Directory | Files | By prefix |
|---|---:|---|
| `sources/text/` | 324 | services 71, opmodel 54, corpfin 41, funding 31, deals 28, market 26, shipments 24, people 21, techdepth 10, competitors 10, gapfin 8 |
| `sources/pdf/` | 42 | shipments 16 (CIB&RC minutes, PHMSA, Umiya Tubes, two court-docket HTML pages, FDA DMF page), services 15 (brochures), market 11 (Zetwerk offer documents and results, NITI Aayog, Azelis, broker notes) |
| `sources/api/` | 53 | techdepth 37 (patents, OpenAlex, Crossref, openFDA), corpfin 6, services 4, shipments 2, opmodel 2, people 1, market 1 |

---

## 5. Known gaps

1. **FY26 accounts and FY25 cost lines.** These cover COGS, purchases of stock-in-trade, receivables, inventory, payables, gross margin and consolidated (UAE, Indonesia, US) figures. Paid routes exist (Tracxn ₹249, Infyner ₹449, MCA V3) but none was bought. Everything after March 2025 is a claim.
2. **Drawn debt and its cost.** It is unknown how much of the ₹509.25 Cr is drawn, how much is non-fund (letters of credit, bank guarantees), and who holds the Catalyst-trusteed debentures.
3. **Revenue mix.** No source splits custom manufacturing, catalogue or trading, metals and agro. US bills of lading carry no values; Indian export data is masked.
4. **Customers.** No contract values, volumes, concentration or repeat share. No customer has confirmed the relationship.
5. **Plants.** Who owns or operates Halol, Hanumangarh and the Gujarat R&D site. The meaning of "own plants" and of "1st acquisition: 100 factories in Japan". No Indian partner plant is named.
6. **Contracts and IP.** Partner-plant quality agreements (back-to-back warranties, risk-purchase rights, non-circumvention) and customer IP terms.
7. **Regulatory files.** USFDA DMF holders (the XLS was blocked) and ECHA REACH (only-representative unknown).
8. **Litigation.** The *Sandery v. Cocreate* complaint is not retrieved. Indian courts (IndianKanoon, eCourts, NCLT) and Infyner's 14 cases were not searched (captcha or blocks).
9. **Failure data.** No batch rejection, rework or failure rate for Scimplify or any chemical platform. Zetwerk's engineered-goods record is an analogy only.
10. **Technical buyers.** No organisation chart. Three different people are named "Chief Scientist" by third parties. Whether Scimplify has ever bought external computation is unknown.
11. **Platform.** Scinode and ATOMS in-app features were not observed (sign-up required). Molecule Makers webinar transcripts were not retrieved.
12. **Benchmarks.** No OfBusiness DRHP (its chemicals figures conflict). No distributor EV multiples. No contribution margin from any chemical platform.
13. **Method limit.** The shared web-search budget ran out in every stream. Several items rest on a single source or a search snippet and are labelled that way in the dossiers.
