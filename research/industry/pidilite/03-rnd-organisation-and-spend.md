# Pidilite R&D: Organisation, Spend and Strategy

As of 2026-12-02. Stream: R&D organisation, spend and strategy. Companion data files:
`data/rnd-spend-history.csv` (144 rows, one number per row) and `data/rnd-organisation-facts.csv`
(58 rows: centres, people, imported technology, strategy text, sustainability R&D, IP; 21 reconciliation rows recon-*, dsir-*, picpl-04 to picpl-11 added 2026-12-03).

Units: INR crore (1 crore = 10 million INR) unless stated. Before FY2016-17 Pidilite reported in INR
million under Indian GAAP; those figures are converted to crore and marked "derived". Indian fiscal
years end 31 March ("FY2025-26" = 1 Apr 2025 to 31 Mar 2026). Local paths such as
`sources/text/ar-2025-26-full.txt:3914` are `pdftotext -layout` output of the PDF at the URL listed in
the Sources section. The line numbers point to that file.

## Summary

- **Spend.** Standalone R&D was INR 117.41 crore in FY2025-26 (capital 7.23, recurring 110.18), up from
  25.43 crore in FY2014-15, a CAGR of 14.9% (derived). That is about **0.87% of standalone revenue**
  (derived). R&D intensity peaked at 1.17% in FY2020-21 and fell after revenue jumped in FY2021-22. It has
  stayed under 1% for four years (FY2022-23 to FY2025-26; FY2021-22 was 1.01% on revenue as first
  reported). Consolidated R&D is 114.63 crore (0.79% of consolidated revenue,
  derived). Since FY2020-21 it has been *below* the standalone figure, which the reports do not explain.
- **Organisation.** The DSIR directory (as of 31 Jul 2024) lists three recognised in-house R&D units:
  two in Andheri (E), Mumbai and one at MIDC Mahad. The company now cites **5 R&D centres in India**, made
  up of 3 of its own plus subsidiary centres at Baroda (ICA) and Kishangarh (Grupo Puma). It also cites
  **1 in Singapore** (Pidilite Innovation Centre Pte Ltd, Singapore Science Park). In FY2025-26 the
  standalone company paid the Singapore subsidiary INR 12.77 crore for services. That equals 11.6% of
  standalone recurring R&D (derived). R&D headcount is **not disclosed** anywhere we read.
- **Leadership.** Anubhav Saxena joined as President - R&D in FY2018-19 and is now Chief R&D Officer and
  Senior Management. Construction chemicals has had its own R&D head (Anil Bendale, President R&D - CC,
  FY2023-24).
- **Strategy wording.** The Technology Absorption text has moved through three phases: "continue along
  present lines" (FY2013-14); building a Technology Platform and Synthesis group with academic
  collaborators (FY2014-15 to FY2018-19); and "safe and sustainable products" (from FY2019-20). From
  FY2024-25 "new technology platforms" returns, and the FY2025-26 text says R&D "proactively seeks
  collaborations with domain experts and academic institutions".
- **Imported technology.** No imports were declared from FY2013-14 to FY2017-18. Since then: hot melt
  (received 2018-19, absorbed 2021-22; this matches the 2018 Jowat technical collaboration), silicone
  sealant (2021-22 / 2022-23), leather adhesives (2023-24 / 2023-24), and polyurethane sealants and
  adhesives (received 2023-24, sealant absorbed FY2024-25, adhesive FY2025-26). Partner-led entry is the
  pattern in new chemistries: Jowat, CollTech, Hwaseung, ICA, Litokol and Grupo Puma.
- **Sustainability R&D.** The share of R&D spent on environmental and social improvements was 3%
  (FY2021-22), 6%, 4.6%, 5.3% and **6.9% (FY2025-26)**, about INR 8.1 crore (derived). The FY2024-25 and
  FY2025-26 priorities include **"products meeting CMR compliance standards"** and replacing solvent-based
  products with 100% solids, hot melt and water-based products. LCA work is gate-to-gate, in-house, and
  now covers 22% of turnover.
- **Digital and computation.** No annual report, BRSR, sustainability report, investor presentation or
  transcript we read mentions computational chemistry, molecular modelling or simulation in R&D. The
  stated AI work is in marketing, HR and manufacturing material variances (Q2 FY2026-27 call). The only
  "simulation" wording is a pigments-division web page.
- **IP.** "Intellectual Property Infringement" became a named key risk in FY2024-25. Mitigation includes
  "patent filing frameworks". No patent counts are disclosed.

## 1. R&D spend history

### 1.1 Standalone (company-stated; ratios derived)

| FY | Capital | Recurring | Total | Revenue from ops | R&D % of revenue (derived) | Source (local text:line) |
|---|---:|---:|---:|---:|---:|---|
| 2012-13 | 0.94 | 16.42 | 17.36 | 3,331.69 | 0.52% (company: 0.49% of "total turnover") | rnd-ar-2013-14:1393, 1395 |
| 2013-14 | 2.88 | 20.00 | 22.88 | 3,878.24 | 0.59% (company: 0.56%) | rnd-ar-2013-14:1393, 1395 |
| 2014-15 | 1.05* | 24.38 | 25.43 | 4,398.07 | 0.58% | rnd-ar-2014-15:1800 |
| 2015-16 | 3.08* | 29.09 | 32.17 | 4,734.50 (IGAAP net) | 0.68% | rnd-ar-2015-16:1843 |
| 2016-17 | 2.89 | 33.65 | 36.54 | 5,298.65 (incl. excise) | 0.69% | rnd-ar-2016-17:1818 |
| 2017-18 | 5.06 | 50.80 | 55.86 | 5,490.96 (excise in Q1) | 1.02% | rnd-ar-2017-18:2379 |
| 2018-19 | 0.45 | 64.09 | 64.54 | 6,094.66 | 1.06% | rnd-ar-2018-19:2369 |
| 2019-20 | 1.85 | 69.37 | 71.22 | 6,332.59 | 1.12% | rnd-ar-2019-20:2234-2238 |
| 2020-21 | 1.05 | 71.86 | 72.91 | 6,216.33 | 1.17% | rnd-ar-2020-21:2201 |
| 2021-22 | 5.26 | 79.01 | 84.27 | 8,340.17 | 1.01% | rnd-ar-2021-22:2339 |
| 2022-23 | 3.43 | 78.93 | 82.36 | 10,597.07 | 0.78% | rnd-ar-2022-23:3334 |
| 2023-24 | 4.17 | 86.22 | 90.39 | 11,166.97 | 0.81% | rnd-ar-2023-24:7107 |
| 2024-25 | 4.42 | 100.48 | 104.90 | 12,072.70 | 0.87% | ar-2025-26-full:3914 |
| 2025-26 | 7.23 | 110.18 | 117.41 | 13,487.59 | 0.87% | ar-2025-26-full:3914, 11690 |

\* FY2014-15 and FY2015-16 capital excludes capital work-in-progress on R&D of INR 29.8 million and
INR 1.39 million respectively (rnd-ar-2014-15:1803; rnd-ar-2015-16:1849). The FY2014-15 AR footnote
also marks the FY2013-14 capital (28.82 million) as excluding CWIP of INR 10.60 million. Values before FY2016-17 are
converted from INR million (derived). FY2021-22 revenue is as first reported. The FY2022-23 AR restated
it to 8,895.62 crore "on account of merger" (rnd-ar-2022-23:839).

The FY2025-26 annexure as published:

> "4. Expenditure incurred on Research and Development: ... i) Capital 7.23 4.42 / ii) Recurring 110.18
> 100.48 / TOTAL 117.41 104.90" (`sources/text/ar-2025-26-full.txt:3907-3918`, INR crore)

### 1.2 Consolidated

| FY | Capital | Revenue exp. | Total | Consolidated revenue | % (derived) | Source |
|---|---:|---:|---:|---:|---:|---|
| 2013-14 | 2.93 | 23.83 | 26.76 | 4,283.20 | 0.62% | rnd-ar-2014-15:7114 (comparative)† |
| 2014-15 | 1.10 | 28.28 | 29.38 | 4,844.10 | 0.61% | rnd-ar-2014-15:7114 |
| 2015-16 | 3.11 | 30.20 | 33.31 (Ind AS restated) | 5,369.45 (IGAAP net) | 0.62% | rnd-ar-2016-17:10326; rnd-ar-2015-16:8199 |
| 2016-17 | 5.40 | 36.61 | 42.01 | 6,062.31 | 0.69% | rnd-ar-2016-17:10326 |
| 2017-18 | 5.73 | 51.71 | 57.44 | 6,218.76 | 0.92% | rnd-ar-2017-18:11120 |
| 2018-19 | 1.27 | 64.89 | 66.16 | 7,078.74 | 0.93% | rnd-ar-2018-19:12008 |
| 2019-20 | 2.52 | 70.20 | 72.72 | 7,294.47 | 1.00% | rnd-ar-2019-20:9374 |
| 2020-21 | 3.69 | 68.62 | 72.31 | 7,292.71 | 0.99% | rnd-ar-2020-21:8242 |
| 2021-22 | 5.30 | 65.24 | 70.54 | 9,920.96 | 0.71% | rnd-ar-2021-22:8605 |
| 2022-23 | 6.01 | 76.31 | 82.32 | 11,799.10 | 0.70% | rnd-ar-2022-23:14961 |
| 2023-24 | 5.31 | 83.76 | 89.07 | 12,382.99 | 0.72% | ar-2024-25-full:10988 |
| 2024-25 | 4.68 | 97.79 | 102.46 | 13,140.31 | 0.78% | ar-2025-26-full:16728 |
| 2025-26 | 7.39 | 107.24 | 114.63 | 14,600.83 | 0.79% | ar-2025-26-full:16728 |

† The FY2013-14 AR's own consolidated R&D note (rnd-ar-2013-14:5861) shows 228.77 million, the same as
standalone. The FY2014-15 AR gives 267.63 million for the same year. The two disagree. The table uses the
later figure.

### 1.3 What the numbers say (derived)

- **Growth.** Standalone R&D grew at a 14.9% CAGR from FY2014-15 to FY2025-26, against 10.7% for standalone
  revenue. The step change came in **FY2017-18 (+53%)**, the year the "Technology Platform and Synthesis
  group" and retained "technology experts" first appear. Spend then flattened in FY2019-20 to FY2022-23
  (+2.4% in FY2020-21; −2.3% in FY2022-23) and has risen since: +9.7% (FY2023-24), +16.1% (FY2024-25),
  +11.9% (FY2025-26).
- **Intensity.** At about 0.8-0.9% of revenue, Pidilite spends less on R&D relative to sales than its
  self-description as a "pioneering" company might suggest. Absolute spend still rose about 1.8x from
  FY2018-19 to FY2025-26 (117.41 / 64.54, derived). Peer intensity was not sourced in this stream.
- **Mostly people and consumables.** Recurring spend is 93.8% of FY2025-26 R&D. Over FY2016-17 to
  FY2025-26, R&D capital totalled 35.81 crore against 780.40 crore total R&D, or 4.6%. For comparison,
  FY2025-26 company-wide capex was INR 561.53 crore (`ar-2025-26-full.txt:2145`). R&D *capital* (7.23)
  is 1.3% of that capex; total R&D (mostly revenue expense) equals 21% of it, which compares an opex
  figure with a capex figure and should not be read as a share.
- **Consolidated below standalone since FY2020-21.** A plausible reading is that intra-group R&D services,
  such as payments to the Singapore subsidiary, sit inside standalone R&D and are eliminated or classified
  differently on consolidation. This is not stated anywhere. **[UNVERIFIED]**
- **Budget calibration for a pilot.** 0.5% of FY2025-26 standalone recurring R&D is about INR 55 lakh
  (derived). The 12.77 crore paid to the Singapore centre shows they already buy R&D services, though
  from a subsidiary.

## 2. R&D centres, people and structure

### 2.1 Centres

| Centre | What is sourced | Source |
|---|---|---|
| Andheri (E), Mumbai: Marol Co-op Industrial Estate, Comp No. 43, Plot 9 | DSIR-recognised in-house R&D unit | DSIR directory, `sources/text/rnd-dsir-recognised-rd-units-2024-07-31.txt:1266` |
| Andheri (E), Mumbai: Ramkrishna Mandir Road (corporate office site; the registered office is Regent Chambers, Nariman Point, per company letterheads) | DSIR-recognised unit. The FY2013-14 AR mentions an "R&D facility at Kondivita, Mumbai"; Kondivita is the same Andheri (E) neighbourhood, but identity of the two is **[UNVERIFIED]** | DSIR; `rnd-ar-2013-14.txt:917` |
| MIDC Mahad, Raigad (Plot A-22) | DSIR-recognised unit at a manufacturing site | DSIR line 1266 |
| Baroda (Vadodara): ICA Pidilite (subsidiary/JV, wood finishes) | "Subsidiary R&D centre" | pidilite.com/about |
| Kishangarh: Grupo Puma JV (tile and stone, renders) | "Subsidiary R&D centre" | pidilite.com/about |
| Singapore: Pidilite Innovation Center Pte Ltd, 61 Science Park Road, The Galen #03-11/12, Singapore Science Park III | Research centre; incorporated 20.12.2006; FY2025-26 turnover INR 19.74 crore, PAT 2.99 crore. The website also lists a PICPL *factory* address at 38 Sungei Kadut Street 2, Singapore | pidilite.com/about/global-presence; `ar-2025-26-full.txt:18730` |
| Vapi (Gujarat) | Hot melt manufacturing and testing facility with Jowat (2023). **Not** an R&D centre in any source we found | third-party press (see Leads) |

The company's own counts:

> "Our ideas are powered by three fully equipped Pidilite R&D centres in India, two Pidilite Subsidiary
> R&D centres in Baroda (R&D ICA) and Kishangarh (R&D Groupopuma) and a cutting edge technical and
> research centre in Singapore." (https://www.pidilite.com/about, accessed 2026-12-02)

> "R&D Centers ... 5 India ... 1 Singapore" (Q4 FY2025-26 earnings presentation, `rnd-invpres-q4-fy26.txt:640`;
> the Q2 FY2026-27 deck repeats this)

> "5 R&D centres in India" (Sustainability Report 2025-26, `rnd-sr-2026-09-30.txt:304`)

The three own Indian centres are consistent with the three DSIR-recognised locations. This is an
inference. **DSIR status:** the directory, dated "As on 31.07.2024", prints Pidilite's validity as
"31.03.2024". Whether recognition was renewed is not confirmed. The directory is a DSIR document, but the
copy we found is hosted by IIITDM Kancheepuram, not by dsir.gov.in.

**The Singapore centre in numbers (FY2025-26, INR crore).** The standalone company paid PICPL 12.77 for
"Expense for services received" (11.28 in FY2024-25) (`ar-2025-26-full.txt:10620-10621`). PICPL's
AOC-1 shows turnover 19.74 (FY2024-25: 7.25), PBT 3.09 and PAT 2.99 (`ar-2025-26-full.txt:18730`;
`ar-2024-25-full.txt:12383`). Note an unexplained mismatch: PICPL's FY2024-25 AOC-1 turnover (7.25)
is lower than the 11.28 the parent booked as services from it that year. The services contract is a
natural question for the meeting.

### 2.2 People

| Item | Finding | Source |
|---|---|---|
| Chief R&D Officer | Anubhav Saxena, "Chief Research & Development Officer", Senior Management | `ar-2025-26-full.txt:12437` |
| Saxena title history | President - R&D (FY2018-19, FY2021-22); Chief R&D Officer (FY2023-24 onward) | `rnd-ar-2018-19.txt:2557`; `rnd-ar-2023-24.txt:7576` |
| Predecessor | Atul Bhatia, President - R&D (FY2016-17, FY2017-18). In the FY2018-19 list Bhatia is "Chief R & D Officer" while Saxena is "President - R & D", so the two overlapped that year | `rnd-ar-2016-17.txt:1950`; `rnd-ar-2017-18.txt:2569`; `rnd-ar-2018-19.txt:2548, 2557` |
| Construction chemicals R&D | Dr Anil Bendale: Sr VP - R&D CC (FY2018-19), President R&D - CC (FY2023-24) | `rnd-ar-2018-19.txt:2560`; `rnd-ar-2023-24.txt:2408` |
| Subsidiary R&D | Shreerang Nabar, President - R&D (Subsidiary Company), FY2016-17 | `rnd-ar-2016-17.txt:1952` |
| Analytical | First "Technology Leader - Analytical Laboratory R&D" profiled in SR 2025-26 | `rnd-sr-2026-09-30.txt:3692` |
| R&D headcount | **Not disclosed.** Standalone employees: 8,835 at 31 Mar 2026 | `ar-2025-26-full.txt:1647` |
| LCA-trained staff | "About 25% of the R&D product team members have received training in undertaking detailed LCA studies" | `ar-2025-26-full.txt:5018` |

Saxena's company bio (https://www.pidilite.com/about/leadership-team, accessed 2026-12-02): the page
heading reads "Chief - R&D Office[r]" but the bio text still opens "Anubhav Saxena is the President of
Pidilite's Research & Development division". Joined Pidilite in 2018. Before that he was "Global Technology Director - Corporate R&D (CRD) at Momentive
Performance Materials" and worked at GE Welch Technology Centre, Bangalore, from 2004 to 2012 after a
polymer postdoc in Japan. "Anubhav owns close to 45 global patents and has authored more than 40+
research articles". His publication and patent record is covered by the parallel people stream
(`05-people-rnd-leadership.md`, `data/people-anubhav-saxena-*.csv`). Note that his background is
**silicones**. Silicone sealant technology was imported in 2021-22, after he joined.

### 2.3 Digital, AI and computation

- Q1 FY2023-24 call (11 Aug 2023), Bharat Puri on AI: "We are still at the early stages. We are still
  working through use cases, some of which are incidentally confidential." (`rnd-concall-q1-fy24.txt:869`)
- Q2 FY2026-27 call (29 Oct 2026): top-30 leaders did a hands-on AI workshop and the company runs AI
  hackathons. Use cases named are marketing content, HR assessment, finance, and manufacturing. Kavinder
  Singh: "we are looking at using the power of AI to look at how we can improve the material variances,
  particularly in manufacturing" (`rnd-concall-q2-fy27.txt:525-578`). **R&D, formulation and chemistry
  are not named as AI use cases.**
- FY2025-26 AR: "IT-focused learning and AI-related capability building were prioritized"
  (`ar-2025-26-full.txt:1647-1651`, HR section).
- Pigments division web page: "Digital Simulation Models and data-driven IT systems support this rigorous
  testing process" (https://pigments.pidilite.com/research-and-innovation). This sits in a QC and testing
  context. It is the only simulation reference found.
- Searches of all 13 annual reports (FY2013-14 to FY2025-26), the SR 2025-26, 14 call transcripts (Q1
  FY2023-24 to Q2 FY2026-27) and 4 investor decks found no mention of "computational", "modelling",
  "molecular" or "quantum". This is a negative finding over the documents searched, not proof of absence.

### 2.4 Reconciliation table (added 2026-12-03 by the gap-fill stream)

This table settles three open points from 2.1 and 2.2: headcount, centre count and DSIR status. The
evidence and the Singapore detail are in the
"Addendum: Reconcile the R&D organisation" section at the end of this file. Rows are in date order.

| As of | Claim | Scope | Who says it | Source |
|---|---|---|---|---|
| 2013-09-08 | "A well-equipped and well-staffed R&D centre" plus "a state-of-the-art research centre in Singapore" | Group | Company website (archived) | `sources/text/rndorg-pidilite-about-innovation-archived-2013-2017.txt:178-179` |
| 2017-07-31 to 2024-06-17 (unchanged) | "three fully-equipped in-house R&D centres in India and five state-of-the-art technical research and innovation centres in Singapore, Thailand, Brazil, Dubai and USA. Over 150 professionals ..." | Group | Company website, legacy page `/about-pidilite/` (archived; now 404) | `rndorg-pidilite-about-pidilite-archived-2017-07-31.txt:115`; `rndorg-pidilite-about-pidilite-archived-2024-06-17.txt:161` |
| 2022-06-27 / 2023-06-30 / 2024-06-28 | "five R&D centers (three in India and one each in Singapore and the U.S.)" | Group | Third party (Adhesives & Sealants Industry, ASI Top 20) | archived adhesivesmag.com pages, see Addendum sources |
| 2024-03-15 | "5 fully equipped in-house centres in India", "1 centre overseas", "150+ R&D scientists with 2000+ years of cumulative experience"; overview slide "6 R&D Centres" | Group | Company (investor presentation) | `news-investor-presentation-2024-03-15.txt:597-617, 957` |
| 2024-05-07 to 2026-10-28 (every quarterly deck) | "5 R&D centres in India", "1 in Singapore". No headcount | Group | Company (earnings presentations) | `concall-presentation-q4fy24.txt:356-361`; `concall-presentation-q2fy27.txt:670-683` |
| 2024-07-19 and live 2026-12-03 | "three fully equipped Pidilite R&D centres in India, two Pidilite Subsidiary R&D centres in Baroda (R&D ICA) and Kishangarh (R&D Groupopuma) and a cutting edge technical and research centre in Singapore" | Group | Company website | `rndorg-pidilite-about-live-2026-12-03.txt:378` |
| 2025-07-06 | "three R&D centers (two in India and one in Singapore)" | Group | Third party (ASI Top 20 2025; repeated July 2026) | adhesivesmag.com, see Addendum sources |
| 2025-09-30 (directory dated 31 Oct 2025) | DSIR recognition TU/IV-RD/962 for 3 units (Marol, Ramkrishna Mandir Road, MIDC Mahad), **valid up to 31.03.2027** | Pidilite Industries Ltd (standalone) | Government (dsir.gov.in) | `rndorg-dsir-directory-recognised-rd-units-2025-09-30.txt:1217-1229` |
| FY2025-26 (SR dated 30 Sep 2026) | "5 R&D centres in India". No R&D headcount | India | Company (Sustainability Report) | `rnd-sr-2026-09-30.txt:304` |
| FY2025-26 AR and BRSR | No R&D headcount. 8,835 employees on the rolls of the company | Standalone | Company | `ar-2025-26-full.txt:1645-1647` |
| live 2026-12-03 | "a multidisciplinary team of over 270 experts across science, application engineering, and process support" | Pidilite Industrial Products (B2B) only | Company (business-unit website) | https://industrial-adhesives.pidilite.com/about-us |
| 2026-12-03 | "Research and Development 57 people" | People who self-list on TheOrg | Third party, crowd-sourced | https://theorg.com/org/pidilite/org-chart/anubhav-saxena |

**Reconciled reading (derived):**
- **Headcount.** Pidilite has published one company-wide figure: about 150. It appeared as "Over 150
  professionals" on the website from 2017 to mid-2024 and as "150+ R&D scientists" in the March 2024 deck.
  The AR, BRSR, SR and the quarterly decks from FY2024-25 to FY2026-27 give no figure. Dossiers 03 and 05
  ("not disclosed" in the AR and BRSR) and dossier 06 ("150+", from the March 2024 deck) are therefore both
  correct for the documents each one cites. The 150 figure has not changed since at least July 2017, while
  standalone R&D spend rose 1.8x (FY2018-19 to FY2025-26), so treat it as a stale lower bound. The 270
  figure covers one business unit and includes application and process staff, so it cannot be compared
  with 150 or added to it. The 57 on TheOrg counts only people who list themselves there.
- **Centres.** "5 India + 1 Singapore" = 3 Pidilite-owned Indian centres + 2 subsidiary/JV centres (ICA
  Pidilite, Baroda; Pidilite Grupo Puma, Kishangarh) + PICPL Singapore. The 3 owned centres match the 3
  DSIR-recognised locations (an inference; no source pairs them explicitly). The Thailand, Brazil, Dubai
  and USA "technical research and innovation centres" appear only on the legacy page, which was archived
  up to June 2024 and returns 404 today. Brazil was divested in March 2024 and the Americas fully exited
  (`ar-2024-25-full.txt:1417-1419`), so the Brazil and USA centres no longer exist. Thailand (Pidilite Bamco) and Dubai (Pidilite MEA
  Chemicals) are still listed as operations on the global-presence page, with no R&D label.
- **DSIR.** Recognition was renewed: valid to 31 Mar 2027 in DSIR's own directory as on 30 Sep 2025.

## 3. Stated R&D strategy, year by year (Technology Absorption, Board's Report annexure)

The wording below is quoted verbatim. Ellipses mark omissions.

| FY | Efforts / focus (verbatim) | What changed |
|---|---|---|
| 2013-14 | Form B: "R&D activities are continued for development of new products, improvement of existing products in the category of Adhesives, Art Materials, Construction Chemicals ... Surfactants, Coatings, Fabric Care Products, Maintenance Chemicals, Emulsions Polymers etc." Future plan: "Future R&D efforts will continue along present lines." Process note: "Isopropyl acetate process is further improved by establishing recycle of lightends at plant scale" (`rnd-ar-2013-14.txt:1370-1401`) | Baseline: incremental, with process chemistry visible |
| 2014-15 | "The Company has undertaken collaborative efforts with institutes and research centres ... To build capability in technology, a technology platform group has been created to work on new areas." (`rnd-ar-2014-15.txt:1780-1782`) | Technology platform group created |
| 2015-16 | "collaborative efforts with various institutes such as CSIR-NCL, University of New Hampshire, US, Lehigh University, US for emulsion polymer technologies. Discussions are in progress with other open innovation providers and SMEs for IP of emerging technologies" (`rnd-ar-2015-16.txt:1820-1823`) | Named academic partners; open innovation |
| 2016-17 | "The Technology Platform group developed new polymers, evaluated new chemistries and identified novel product applications." (`rnd-ar-2016-17.txt:1799`) | Polymer and chemistry development |
| 2017-18 | "technology experts were retained to support and accelerate technology development programs ... The Technology Platform and Synthesis group developed novel polymers, chemistries and product applications." (`rnd-ar-2017-18.txt:2358-2360`) | Synthesis group named; spend +53% |
| 2018-19 | "A technology roadmap has been developed by R&D department and will provide useful guidance for future R&D work." (`rnd-ar-2018-19.txt:2347`) | Roadmap (Saxena's first year) |
| 2019-20 | "R&D reinforced the strategic initiative and action plan on safe and sustainable products and product systems." (`rnd-ar-2019-20.txt:2276`) | "Safe and sustainable" enters |
| 2020-21 | "R&D continuously focus on upcoming technology trends ... R&D partners with various technology experts and research institutes regularly" (`rnd-ar-2020-21.txt:2171-2176`) | "Partners" |
| 2021-22 | "R&D maps new market and application trends on regular basis ... tile & stone fixing solutions ... R&D scouts for technology experts and research institutes continuously" (`rnd-ar-2021-22.txt:2315-2321`) | Market-led; tile and stone added |
| 2022-23 | Same wording as FY2021-22 (`rnd-ar-2022-23.txt:3304-3314`) | No change |
| 2023-24 | "R&D develops new technologies and upgrades our core technologies based on the insights from technology, marketing, and application trends" (`rnd-ar-2023-24.txt:2250`) | "Develops new technologies" |
| 2024-25 | "R&D maps regularly new market and application trends and develop new technology platforms ... R&D scouts continuously for domain experts and academic institutes ... R&D is focusing on initiatives related to safe and sustainable products" (`ar-2024-25-full.txt:2541-2550`) | "Technology platforms" return; academic institutes named |
| 2025-26 | "R&D tracks market, technology and application trends regularly to develop new technology platforms ... The R&D team proactively seeks collaborations with domain experts and academic institutions to foster the development of advanced technological capabilities ... R&D continues to prioritize efforts to develop safe, sustainable products and product systems." (`ar-2025-26-full.txt:3888-3895`) | "Proactively seeks collaborations"; "advanced technological capabilities" |

**How the "benefits" sentence changed.** FY2014-15 to FY2015-16 credit "R&D innovation ... helped to
increase product sales". FY2016-17 to FY2020-21 list "improved sales, product performance, process
efficiencies, capacity de-bottlenecking ... product cost reduction and improved environment compliance".
From FY2021-22 the sentence ties R&D to "revenue and margin growth", with wording that varies by year:
"R&D plays a key role in revenue and margin growth" (FY2021-22), "R&D innovations contributed to improve
the revenue and margin growth" (FY2023-24), "R&D plays a vital role in revenue and margin growth"
(FY2024-25), "R&D contributes significantly to revenue and margin growth" (FY2025-26). FY2025-26 adds
"advancing sustainability" (`ar-2025-26-full.txt:3898-3900`).

**Product-area list.** "Pigment dispersions" and "intermediates" appear in every year from FY2013-14
to FY2025-26; "pigments" appears in every year except FY2021-22, whose list reads "synthetic resins,
pigment dispersions, intermediates". These include synthesis activities, not only formulation.
"Surfactants", "Fabric Care" and "Maintenance Chemicals" drop out after FY2015-16
(`rnd-ar-2015-16.txt:1829-1831` still lists them). "Tile & stone fixing solutions" enters in FY2021-22.

Our reading (interpretation): the text moved from an in-house platform and synthesis build
(FY2015-FY2019) to a market-scouting and partner-sourcing posture (FY2020-FY2024). In FY2024-25 and
FY2025-26 "technology platforms" and active outreach to academia and experts come back. This matches the
user's observation that Pidilite leans on partners for technology.

## 4. Imported technology and partner model

| Technology | Received | Absorbed | AR text (source) |
|---|---|---|---|
| None | n/a | n/a | "No technology imported during the last 5 years." (FY2013-14, `rnd-ar-2013-14.txt:1405`); "There is no technology imported during the last 3 years." (FY2014-15 to FY2017-18, e.g. `rnd-ar-2017-18.txt:2370`) |
| Hot melt adhesives | 2018-19, "pursuant to a technology agreement signed in the previous year" | 2021-22 | `rnd-ar-2018-19.txt:2361`; `rnd-ar-2021-22.txt:2331` |
| Silicone sealant | 2021-22 | 2022-23 | `rnd-ar-2022-23.txt:3324` |
| Adhesives for leather applications | 2023-24 | 2023-24 | `rnd-ar-2023-24.txt:2270` |
| Polyurethane sealants and adhesives | 2023-24 | sealant FY2024-25; adhesive FY2025-26 | `ar-2024-25-full.txt:2566`; `ar-2025-26-full.txt:3902-3905` |

Notes:

- The PU technology "received ... during the year 2023-24" does **not** appear in the FY2023-24 AR, which
  lists only silicone and leather. It is first disclosed in FY2024-25.
- The licensors are **not named** in any AR. The hot melt import matches the Pidilite and Jowat SE press
  release of 7 March 2018: "the two companies have also entered into a technical collaboration
  encompassing the high growth, specialised category of Hot Melt adhesives"
  (`sources/text/rnd-press-jowat-2018-03-07.txt`). Treat the link as an inference.
- Capitalised "Technical Knowhow Fees" intangible (standalone) had a carrying value of INR 17.77 crore at
  31 Mar 2026 (20.50 a year earlier) (`ar-2025-26-full.txt:8792`). Royalty and technical know-how income
  was 6.95 crore (`ar-2025-26-full.txt:9924`).

**Partner pattern in new chemistry areas (reported).**

| Partner | Area | Form | Date | Source |
|---|---|---|---|---|
| Jowat SE (Germany) | Hot melts | Distribution plus technical collaboration; the FY2022-23 AR says Pidilite "will produce Fevicol Jowat, a range of hot melts in collaboration with Germany's Jowat, in Vapi" | 2018-03-07; FY2022-23 AR | Pidilite press release; FY2022-23 AR (`rnd-ar-2022-23.txt:733-736`) |
| CollTech Group (China) | Electronics adhesives, thermal management | Exclusive India distribution, "envisaged in phases"; Bangalore application centre opened Oct 2024 | 2023 per company; 2024-09-06 per press (conflict) | Company: "Partnered with CollTech for exclusive distribution of range of electronics adhesives in India in 2023" (`news-analyst-day-2025-03-18.txt:737`; also listed under 2023-24 in `news-investor-presentation-2024-03-15.txt:112`). Business Standard 2024-09-06 (HTTP 403 on re-check). Call: `rnd-concall-q2-fy25.txt:268-312` |
| Hwaseung Chemical (South Korea) | Footwear adhesives | Hwaseung formulations, Pidilite local technical support | 2026-09-29 | Indian Chemical News |
| ICA (Italy), Litokol (Italy), Grupo Puma (Spain), Tenax (Italy) | Wood finishes, epoxy grout, renders and tile, stone | JVs and subsidiaries; management says new products "through this joint venture route have gained very good market traction" | Q2 FY2026-27 | `rnd-concall-q2-fy27.txt:393-396` |

On CollTech in Q2 FY2025-26, Sudhanshu Vats said: "There is also work happening in trying to develop some
of these things and there we've also started work at R&D place." (`rnd-concall-q2-fy26.txt:593`). This
shows in-house R&D following a partner's entry into a category.

## 5. Sustainability, CMR and LCA work in R&D

### 5.1 Share of R&D spent on environmental and social improvements (BRSR Principle 2)

| FY | % of R&D | INR crore (derived = % × standalone R&D) | Source |
|---|---:|---:|---|
| 2021-22 | 3% | 2.53 | `rnd-ar-2022-23.txt:4407` |
| 2022-23 | 6% | 4.94 | same |
| 2023-24 | 4.6% | 4.16 | `rnd-ar-2023-24.txt:3036` |
| 2024-25 | 5.3% | 5.56 | `ar-2024-25-full.txt:3353` |
| 2025-26 | 6.9% | 8.10 | `ar-2025-26-full.txt:4941` |

The base for the percentage is not defined. The derivation assumes standalone total R&D.

### 5.2 Stated priority lists (verbatim, abridged)

- **FY2022-23**: "shift from solvent-based adhesives to sustainable alternatives like water-based systems
  and eco-friendly adhesives"; "roof seal coating that meets 'Green building' standards"; "Incorporate
  sustainable raw materials ... without compromising cost and performance"; MLP weight reduction; PCR
  plastics.
- **FY2023-24**: "Developed new water-based barrier coatings for paper and packaging industry to replace
  single use plastic laminates"; tile adhesives "to reduce carbon footprint"; "sustainable raw materials
  with retained performance"; "reduce overall cycle time at plants"; 80 MT less virgin plastic; 50 MT
  less MLP.
- **FY2024-25**: "Sustainable raw material development and replacements"; "Replacing hazardous
  solvent-based products with safer alternatives such as 100% solid products, hot melts or water-based
  products"; "Reducing material consumption in applications"; "Reducing batch cycle time of the products";
  "Continuing to develop products meeting CMR compliance standards." (`ar-2024-25-full.txt:3353-3367`)
- **FY2025-26**: "Identifying, developing and replacing sustainable raw materials"; "Replacing hazardous
  solvent-based products with safer alternatives such as 100% solid products, hot melts and water-based
  products"; "Replacing non-recyclable plastic packaging with recyclable plastics"; **"Continuing to
  develop products meeting CMR compliance standards."** (`ar-2025-26-full.txt:4941-4949`)

A CMR priority (carcinogenic, mutagenic or reprotoxic substances; glossary at
`rnd-sr-2026-09-30.txt:5090`) first appears in the R&D list in the FY2024-25 BRSR (item 6,
`ar-2024-25-full.txt:3367`) and is repeated in FY2025-26. It is absent from the FY2022-23 and FY2023-24
lists. Separately, the FY2025-26 BRSR says the company "has proactively instituted comprehensive
Carcinogenic, Mutagenic, and Reprotoxic (CMR) substances Handling Safety Guidelines across its
manufacturing operations" (`ar-2025-26-full.txt:5319`).

### 5.3 LCA

- FY2024-25: gate-to-gate LCA, not by an external agency, for "Manufacture of adhesives and ..." covering
  **4.2%** of turnover (`ar-2024-25-full.txt:3455`).
- FY2025-26: "Certain Adhesive Products", **22%** of turnover, gate-to-gate, in-house, results not
  public (`ar-2025-26-full.txt:5025`).
- "The Company has started building an internal capability for carrying out the product life cycle
  analysis." (`ar-2025-26-full.txt:5017`)
- The investor deck's 2025-2027 sustainability actions list "Product Life Cycle Assessments" and
  "Quantifying Scope 3 emissions" (`rnd-invpres-q4-fy26.txt:452-470`).

### 5.4 Sustainability Report 2025-26 (published 30 Sep 2026)

- "Our Research and Development (R&D) centre is dedicated to delivering innovative and differentiated
  products through technology platforms." (`rnd-sr-2026-09-30.txt:3141`)
- Named projects: water-based adhesives replacing solvent-based; "thin bed tile adhesives engineered to
  lower carbon footprint"; "water-based coatings provide a viable alternative to single-use plastic
  laminates"; "Fevicol Green, which is formulated using up to 98% natural ingredients"
  (`rnd-sr-2026-09-30.txt:3154-3185`).
- Process safety: "During FY 2025-26, we commenced Quantitative Risk Assessment (QRA) and Layer of
  Protection Analysis (LOPA) for high-hazard operations" (`rnd-sr-2026-09-30.txt:3347-3352`).

## 6. Innovation pipeline statements (management, earnings calls)

| Date | Statement (verbatim) | Source |
|---|---|---|
| Website, undated (accessed 2026-12-02) | "It is why two thirds of our sales come from in-house innovations." | pidilite.com/about |
| 8 May 2024 (Q4 FY2023-24) | "when we started on this journey, pioneers and growth categories were 20% of our business, and 80% was core. We are now at 55%- 45%." | `rnd-concall-q4-fy24.txt:912-914` |
| 8 Aug 2024 (Q1 FY2024-25; transcript filed 14 Aug) | Core at 1-2x GDP, growth 2-4x, "keep adding 1 to 2, pioneer categories"; "the moment the Pioneer category in 3 years, touches INR 100 crores, it becomes a growth category" | `rnd-concall-q1-fy25.txt:268-270, 399-400` |
| 24 Oct 2024 (Q2 FY2024-25) | "2/3rd of our growth should come out of growing the core and 1/3rd should come out of innovation ... Beyond that, if I share further detailed information, then I'll be helping my competition." | `rnd-concall-q2-fy25.txt:406-410` |
| 24 Oct 2024 | Pilot-led launch: "We reformulate the product ... In all new stuff, where if you have a success rate of over 70%-75% is a great success ratio." | `rnd-concall-q2-fy25.txt:1000-1009` |
| 31 Oct 2025 (Q2 FY2025-26) | "Pioneer, we define as once we cross INR 100 crores." | `rnd-concall-q2-fy26.txt:362` |
| 4 Feb 2026 (Q3 FY2025-26) | "our funnel on pioneering is reasonably strong" (FeviSeal sealants, UnoFin, Fevicol Shoefix, Fevicryl Yudu, Fevicol Nail-free Ultra, Roff Starlike epoxy grout) | `rnd-concall-q3-fy26.txt:499-525` |
| 29 Oct 2026 (Q2 FY2026-27) | "pioneering work around 20 categories or 10 categories"; targets: electronics (sub-segments, partnerships), auto/EV, footwear, external renders (Grupo Puma) | `rnd-concall-q2-fy27.txt:674-725` |

No disclosure gives "new products as % of sales" for a defined vintage. The only numeric claim is the
undated website "two thirds" figure. Management explicitly declined to give an innovation turnover index
on 24 Oct 2024.

The Q1 FY2026-27 deck's "New Product Innovation" slide shows "M-seal Advanced Solvent Cement ... an
industry-first water-washable medium bodied, low-smell solvent cement compatible with CPVC, UPVC, PVC
pipes" and "Fevicol's most technologically advanced adhesive, formulated with an anti-bending property"
(`rnd-invpres-q1-fy27.txt:168-180`).

## 7. Intellectual property

- **Risk register, from FY2024-25.** No IP risk appears in FY2013-14 to FY2023-24 ARs (grep). The
  FY2025-26 text: "R&D has a robust plan to safeguard its IP in all the R&D centers. Both physical and
  digital access controls are implemented, including biometric entry systems and restricted mobile phone
  usage in laboratories. Data loss prevention measures are also established ... Patent filing frameworks
  have been established to secure key innovations." (`ar-2025-26-full.txt:2470-2488`)
- **Policy.** "An established Intellectual Property Policy further ensures that new product innovations
  are developed in compliance with relevant regulatory frameworks." (`ar-2025-26-full.txt:6067`)
- **SR 2025-26.** "we continuously strengthen and protect our intellectual property by securing patents,
  designs, and trademarks across the regions we operate in" (`rnd-sr-2026-09-30.txt:3149-3151`).
- **Counts.** Not disclosed. Google Patents (HTTP 503) and WIPO Patentscope (HTTP 403) blocked automated
  queries. The parallel people stream recorded one recent Pidilite-assigned family, WO2025257731A1
  "Spreadable hybrid woodworking adhesive composition" (priority 2024-06-11), in
  `data/people-anubhav-saxena-patents.csv`. It was not re-verified here.

Implication for a meeting (interpretation): strict lab confidentiality (biometrics, phones restricted,
DLP) means any computational engagement must work under NDA. It may need to run on Pidilite-controlled
infrastructure, or on structures with the proprietary formulation context removed.

## Opportunity signals for DeepRealm

Each signal states the Pidilite evidence and then where molecular-scale chemistry plausibly applies.
The chemistry rationale is our hypothesis, not a Pidilite statement.

1. **CMR-compliant reformulation (strongest signal).** Evidence: "Continuing to develop products meeting
   CMR compliance standards" (FY2024-25 and FY2025-26 BRSRs), plus a solvent-to-safer-system shift every year since
   FY2022-23. Hypothesis: cure catalysts and crosslinkers in recently imported silicone and PU sealant
   technologies are typical places where CMR-classified ingredients sit, for example organotin
   catalysts. Calculated reaction barriers for alternative catalysts or crosslinkers (condensation cure,
   isocyanate-alcohol/water, silane hydrolysis) could rank candidates before lab trials. We have not
   confirmed which ingredients Pidilite is replacing. Ask.
2. **Cure chemistry in newly absorbed platforms.** Evidence: silicone sealant (absorbed 2022-23), PU
   sealants (FY2024-25) and PU adhesives (FY2025-26) were all imported, and "technology platforms" is back
   in the FY2025-26 text. Hypothesis: after absorbing licensed recipes, the next step is usually
   adapting them (cost, local raw materials, climate). Cure rate, pot life and shelf stability (moisture
   sensitivity) are governed by measurable reaction kinetics, where transition-state and rate-constant
   work fits.
3. **Raw-material substitution and "sustainable raw materials".** Evidence: sustainable raw materials appear
   in the R&D list of all four BRSRs from FY2022-23 to FY2025-26, as the first item in FY2024-25 and
   FY2025-26. Fevicol Green is "up to 98% natural ingredients". The supply
   risk register cites "an alternative formulation" as mitigation for single-source materials
   (`ar-2025-26-full.txt:2430-2440`). Hypothesis: screening bio-based or alternative monomers for
   reactivity (radical addition barriers, copolymerisation tendencies) and for degradation or
   hydrolysis stability is a fit. Formulation performance itself (rheology, tack) is mostly outside
   quantum chemistry.
4. **Synthesis businesses: intermediates and pigments.** Evidence: "intermediates" and "pigments" appear
   in every year's R&D list. The FY2013-14 text shows real process chemistry work: "Isopropyl acetate
   process is further improved by establishing recycle of lightends". The FY2017-18 "Synthesis group"
   existed. Hypothesis: by-product and impurity pathways, selectivity and toxic-species formation in
   pigment and intermediate routes are a classic mechanism-level problem.
5. **Process safety data.** Evidence: QRA and LOPA started in FY2025-26 for high-hazard operations.
   Hypothesis: these need decomposition and runaway scenarios as inputs. Bond dissociation energies and
   decomposition barriers can support thermal-hazard screening. This is a secondary, adjacent fit. The
   primary tools here are engineering ones (calorimetry, HAZOP).
6. **Budget and buying behaviour.** Evidence: recurring R&D is INR 110 crore. The company already pays an
   R&D services entity (Singapore, INR 12.77 crore) and states that R&D "proactively seeks
   collaborations with domain experts and academic institutions". A service model fits how they work;
   selling molecules does not.

Where it plausibly does **not** matter, or matters little:

- Tile adhesives, waterproofing systems, renders and grouts are dominated by cement hydration,
  polymer-modified mortar and application engineering. Quantum chemistry has little to add here at the
  level Pidilite works.
- Packaging and plastic-reduction work (MLP, PCR, lightweighting) is materials engineering.
- Gate-to-gate LCA uses inventory data, not molecular calculations.
- Electronics adhesives currently come through a distribution partner (CollTech), with only early
  in-house R&D.
- AI interest is in marketing, HR and manufacturing variances, so an "AI for R&D" framing has no stated
  internal sponsor yet.

## Open questions to ask in the meeting

1. How is R&D organised across the three DSIR-recognised Indian units (two in Andheri, one at Mahad),
   the subsidiary centres (Baroda, Kishangarh) and Singapore? Which centre owns synthesis,
   intermediates and pigments, and which owns formulation?
2. What does the Singapore Innovation Centre do for the parent (INR 12.77 crore of services in
   FY2025-26)? Is it research, application testing or talent access?
3. After absorbing the silicone and PU technologies, what is the current development agenda on them:
   cost-down, local raw materials, new cure systems?
4. Which ingredients drive the "CMR compliance" priority, and which target markets or customer
   specifications force it (export, OEM, footwear brands)?
5. How do you screen "sustainable raw materials" today, and how many lab iterations does a typical
   substitution take?
6. Does any group use modelling or simulation today (DFT, molecular dynamics, kinetics, cheminformatics)
   in-house, at Singapore, or through academic partners?
7. What does a typical academic or expert collaboration look like: contract research, sponsored PhD,
   consulting? Which institutions are active now (CSIR-NCL and US universities were named in FY2015-16)?
8. Does the Technology Platform and Synthesis group (FY2017-18) still exist, and what does it work on?
9. How is IP handled with external partners? Given the lab confidentiality controls, what data can leave
   the building?
10. With the QRA and LOPA programme for high-hazard operations, where do thermal and kinetic data come
    from today?
11. Is DSIR recognition (valid to 31 Mar 2024 per the July 2024 directory) renewed, and is the weighted
    deduction or recognition still used?
12. How many people work in R&D, and how is the R&D budget split between people, consumables, testing
    and external services?

## Gaps

- **R&D headcount**, scientists by discipline, and PhD share: not disclosed in any document read.
- **Patents filed or granted**: not disclosed. Google Patents (HTTP 503) and WIPO Patentscope (HTTP 403)
  blocked automated queries. Lens and Espacenet were not tried.
- **DSIR renewal status after 31 Mar 2024**: dsir.gov.in did not expose a newer list. The directory used
  is a copy hosted by IIITDM.
- **What each centre does**, especially Mahad and Singapore: not disclosed.
- **Licensors** for silicone sealant, leather adhesives and PU sealants and adhesives: not named in ARs.
- **Why consolidated R&D < standalone** from FY2020-21: not explained in the notes read.
- **BRSR LCA disclosures for FY2022-23 and FY2023-24** could not be located in the text extraction. The
  leadership indicator may be in an image or table that did not extract.
- **Investor Day (early 2025)**, referenced in the 9 May 2025 call (`rnd-concall-q4-fy25.txt`), was not
  read by this stream. A parallel stream saved a text copy (`sources/text/news-analyst-day-2025-03-18.txt`);
  it was used in verification only for the CollTech date.
- **OpenAlex** returned "Rate limit exceeded" (shared keyless budget). Pidilite-affiliated publication
  counts were not retrieved. The people stream covers Saxena's record.
- FY2019-20 to FY2023-24 annexures use a two-column layout. Quotes were checked against non-layout text
  extraction, which was kept in the scratchpad and not saved to the repo.

## Leads not confirmed

- **[UNVERIFIED]** The "R&D facility at Kondivita, Mumbai" (FY2013-14) is the same as the DSIR unit on
  Ramkrishna Mandir Road, Andheri (E).
- **Partly confirmed.** Pidilite told the exchanges on 18 Apr 2023 that it "has entered into an
  agreement with M/s. Basic Adhesives LLC, USA for purchase of certain assets inter-alia comprising of
  technology, design, trademark ..." (`sources/text/news-intimation-technology-acquisition-2023-04-18.txt`).
  The 15 Mar 2024 investor presentation lists "Technology partnerships for new applications in leather,
  leather goods & electronics (Basic Adhesives, SynBios, CollTech)" under 2023-24
  (`news-investor-presentation-2024-03-15.txt:108-112`). That Basic Adhesives is the source of the AR's
  leather-adhesives technology (received 2023-24) is still an inference **[UNVERIFIED]**; SynBios is
  also named under leather.
- **[UNVERIFIED]** A June 2024 licence of "certain UV technologies" from ICA (Italy) to the ICA Pidilite
  JV (search-result summary of indiainfoline.com; page not fetched).
- **[UNVERIFIED]** Vapi hot melt capacity rose from 3,500 t to about 12,000-15,000 t a year (2025 trade
  report, seen only in a search summary).
- Cipy Polyurethanes Pvt Ltd: the marketscreener item reports a 70% stake purchase. A company filing
  shows Cipy later became a wholly-owned subsidiary and was amalgamated into Pidilite (NCLT order dated
  23 Mar 2022; `sources/text/news-intimation-cipy-nclt-2022-04-13.txt`). Since that predates the PU
  technology "received ... during the year 2023-24", Cipy is not that import. Any relation is
  **[UNVERIFIED]**.

## Sources

Annual reports (pidilite.com, downloaded 2026-12-02; local text in `sources/text/`):

- FY2013-14: https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/annual-reports/annual-report-2013-14.pdf (`rnd-ar-2013-14.txt`)
- FY2014-15: https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/annual-reports/annual-report-2014-15.pdf (`rnd-ar-2014-15.txt`)
- FY2015-16: https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/annual-reports/annual-report-2015-16.pdf (`rnd-ar-2015-16.txt`)
- FY2016-17: https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/annual-reports/Annual-Report-2016-17.pdf (`rnd-ar-2016-17.txt`)
- FY2017-18: https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/annual-reports/ANNUAL-REPORT-2017-18.pdf (`rnd-ar-2017-18.txt`)
- FY2018-19: https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/annual-reports/ANNUAL-REPORT-2018-19.pdf (`rnd-ar-2018-19.txt`)
- FY2019-20: https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/annual-reports/Annual-Report-2019-20.pdf (`rnd-ar-2019-20.txt`)
- FY2020-21: https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/annual-reports/01-ANNUAL-REPORT-FINAL-3-3-2022.pdf (`rnd-ar-2020-21.txt`)
- FY2021-22: https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/annual-reports/Annual-Report-2021-2022.pdf (`rnd-ar-2021-22.txt`)
- FY2022-23: https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/annual-reports/Annual-Report-2022-2023.pdf (`rnd-ar-2022-23.txt`)
- FY2023-24: https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/annual-reports/Annual%20Report%202023-24.pdf (`rnd-ar-2023-24.txt`)
- FY2024-25: https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/annual-reports/annual-report-2024-25.pdf (`ar-2024-25-full.txt`)
- FY2025-26: https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/annual-reports/annual-report-2025-26.pdf (`ar-2025-26-full.txt`; BRSR in `ar-2025-26-brsr.txt`)

Other company sources:

- Sustainability Report 2025-26 (30 Sep 2026): https://www.pidilite.com/content/dam/pidilitecorporatewebsite/sustainability/sustainability-report-30-sept-2026.pdf (`rnd-sr-2026-09-30.txt`)
- Earnings call transcripts Q1 FY2023-24 to Q2 FY2026-27, listed at https://www.pidilite.com/investor-relations/financials/quarterly-reports (`rnd-concall-q*-fy*.txt`). Specific files cited:
  - Q1 FY24 https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/quarterly-reports/fy-2023-24/q1/S-E-Intimation-Transcript-of-Earnings-Call-11.08.2023.pdf
  - Q4 FY24 https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/quarterly-reports/fy-2023-24/q4/S-E-Intimation-Transcript-of-Earnings-Call-08.05.2024.pdf
  - Q1 FY25 https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/quarterly-reports/fy-2024-25/S%20E%20Intimation-Transcript%20of%20Earnings%20Call-14.08.2024.pdf
  - Q2 FY25 https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/quarterly-reports/fy-2024-25/q2/Analyst%20Call%20Transcript.pdf
  - Q2 FY26 https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/quarterly-reports/fy-2025-26/q2/se-intimation%20-earnings-call-q2-%20transcript.pdf
  - Q3 FY26 https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/quarterly-reports/fy-2025-26/q3/se-intimation-transcript-of-earnings-call-q3fy26.pdf
  - Q2 FY27 https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/quarterly-reports/fy-2026-27/q2/se-intimation-transcript-of-earnings-call-q2fy2027.pdf
- Investor presentations: Q4 FY26 https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/quarterly-reports/fy-2025-26/q4/se-intimation-earnings-presentation-31-03-2026.pdf ; Q1 FY27 https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/quarterly-reports/fy-2026-27/q1/se-intimation-earnings-presentation-30-06-2026.pdf ; Q2 FY27 https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/quarterly-reports/fy-2026-27/q2/se-intimation-investor-presentation-30th-september-2026.pdf
- Website (accessed 2026-12-02): https://www.pidilite.com/about ; https://www.pidilite.com/about/global-presence ; https://www.pidilite.com/about/leadership-team ; https://pigments.pidilite.com/research-and-innovation
- Exchange filings and presentations saved by parallel streams, used in verification: Basic Adhesives intimation 18 Apr 2023 (`news-intimation-technology-acquisition-2023-04-18.txt`); Cipy NCLT disclosure 13 Apr 2022 (`news-intimation-cipy-nclt-2022-04-13.txt`); investor presentation 15 Mar 2024 (`news-investor-presentation-2024-03-15.txt`); Analyst Day deck 18 Mar 2025 (`news-analyst-day-2025-03-18.txt`). Their source URLs are recorded by the streams that downloaded them.
- Jowat press release, 7 Mar 2018: https://pidilite.com/content/dam/pidilitecorporatewebsite/news/2018/SE-Intimation-Press-Release-07.03.2018.pdf (`rnd-press-jowat-2018-03-07.txt`)

Government and third-party sources:

- DSIR, "Directory of Recognised In-house R&D Units, As on 31.07.2024" (copy hosted by IIITDM): https://admissions.iiitdm.ac.in/phd_2502/pdf/R&D_Directory.pdf (`rnd-dsir-recognised-rd-units-2024-07-31.txt`)
- CollTech distribution agreement, Business Standard, 6 Sep 2024: https://business-standard.com/markets/capital-market-news/pidilite-industries-enters-partnership-with-colltech-124090600449_1.html
- Hwaseung Chemical partnership, Indian Chemical News, 29 Sep 2026: https://www.indianchemicalnews.com/chemical/pidilite-hwaseung-chemical-partner-to-bring-advanced-footwear-adhesives-to-india-32077
- Leads only: https://icicidirect.com/research/equity/trending-news/pidilite-enters-into-agreement-with-basic-adhesives ; https://www.barandbench.com/law-firms/dealstreet/kochhar-advises-basic-adhesives-in-sale-of-its-business-to-pidilite-industries ; https://www.indiainfoline.com/news/companies/pidilite-industries-jv-signs-agreement-with-italian-partner ; https://ca.marketscreener.com/quote/stock/PIDILITE-INDUSTRIES-LIMIT-6493137/news/Pidilite-Industries-Limited-agreed-to-acquire-70-stake-in-Cipy-Poly-Urethanes-Private-Limited-for-a-34858977

Blocked or unavailable: Google Patents (HTTP 503), WIPO Patentscope (HTTP 403), OpenAlex (daily rate
limit exhausted), pidilite.com/about-pidilite/about-innovation (HTTP 404; content now at /about).

## Verification log

Adversarial fact-check run on 2026-12-02. Each claim was re-checked against the cited local text line or
re-fetched URL.

**Checked and confirmed (no change):**

- Standalone R&D for FY2012-13 to FY2025-26 (capital, recurring, total), including the FY2025-26 annexure
  (`ar-2025-26-full.txt:3907-3918`) and note 49 (`:11685-11690`). Million-to-crore conversions are correct.
- Consolidated R&D for FY2013-14 to FY2025-26, including FY2025-26 at 114.63 (`ar-2025-26-full.txt:16724-16728`).
- Standalone and consolidated revenue from operations for all years, and the FY2021-22 restatement to 8,895.62.
- Derived ratios: 14.9% R&D CAGR, 10.7% revenue CAGR, 0.87% and 0.79% intensity, 93.8% recurring share,
  35.81 / 780.40 capital share, 11.6% Singapore share, INR 55 lakh pilot figure, and the BRSR crore conversions.
- PICPL: INR 12.77 crore services expense (11.28 prior year); AOC-1 turnover 19.74, PBT 3.09, PAT 2.99; FY2024-25 turnover 7.25.
- Anubhav Saxena is "Chief Research & Development Officer" in Senior Management (`ar-2025-26-full.txt:12437`) and
  "Chief R&D Officer" in the ESOP list (`:4080`). The bio quotes match the live leadership page.
- DSIR directory entry TU/IV-RD/962: three locations, validity 31.03.2024, directory dated 31.07.2024.
- R&D centre counts: website quote, Q4 FY2025-26 deck ("5 India", "1 Singapore") and SR 2025-26 ("5 R&D centres in India").
- Technology-import disclosures for every year (hot melt, silicone sealant, leather, PU), the Jowat press
  release wording, and the Technology Absorption quotes for FY2014-15 to FY2025-26.
- BRSR percentages (3%, 6%, 4.6%, 5.3%, 6.9%), LCA (4.2% and 22%, gate-to-gate, in-house), the IP risk text and its first appearance in FY2024-25.
- Earnings-call quotes (Q1 FY2023-24, Q4 FY2023-24, Q1 and Q2 FY2024-25, Q2 and Q3 FY2025-26, Q2 FY2026-27), SR quotes, the pigments "Digital Simulation Models" sentence and the Hwaseung article date.
- Negative finding: a grep for computational, molecular, quantum, simulation, in silico and modelling across all local ARs, the SR, transcripts and decks found no R&D-modelling mention.

**Corrected:**

1. CMR priority: it first appears in the **FY2024-25** BRSR (`ar-2024-25-full.txt:3367`), not FY2025-26. Fixed in
   the Summary, section 5.2 and opportunity signal 1. Also added the FY2025-26 CMR handling-safety guideline (`:5319`).
2. Atul Bhatia is listed as "Chief R & D Officer" in FY2018-19, the same year Saxena is listed as "President - R & D".
   Added to the people table and the CSV.
3. "Absolute spend rose about 1.6x from FY2018-19 to FY2025-26": the source data gives **1.8x** (117.41 / 64.54).
4. "Risen 12-16% a year since FY2022-23": the actual rises are 9.7%, 16.1% and 11.9%.
5. "Under 1% for five years": it is **four years**, because FY2021-22 was 1.01%.
6. The "benefits" sentence is not the same verbatim each year from FY2021-22. Each year's actual wording is now given.
7. Product list: "pigments" is missing in FY2021-22. Surfactants, Fabric Care and Maintenance Chemicals drop out after **FY2015-16**, not FY2014-15.
8. The Q1 FY2024-25 call was held on **8 Aug 2024**. 14 Aug 2024 is the filing date. Fixed in section 6 and in CSV rows strategy-06 and strategy-09.
9. CollTech date: company decks say the partnership began in **2023**. That conflicts with the 2024-09-06 press date, which is now flagged. The Business Standard URL returned HTTP 403 on re-check.
10. Ramkrishna Mandir Road is the corporate office. The registered office is at Nariman Point.
11. Jowat Vapi: the FY2022-23 AR says "will produce", not "made from 2023".
12. "Top-listed in four consecutive BRSRs" was reworded to what the lists actually show.
13. Capex comparison: added that R&D capital is 1.3% of capex, and that the 21% figure compares opex with capex.
14. Added notes on the FY2013-14 CWIP exclusion, the PICPL factory address, the mismatch between PICPL's turnover and the parent's payment, and the website bio title ("President").
15. Leads: the Basic Adhesives agreement is now dated from an exchange filing (18 Apr 2023). Its link to the leather technology is still [UNVERIFIED]. Cipy was amalgamated in 2022, so it is not the 2023-24 PU import.

**Not re-verified:** Indian Chemical News details beyond the date and wording, the icicidirect, barandbench, indiainfoline and
marketscreener leads, and the WO2025257731A1 patent record (owned by the people stream). The companion CSV named in the task brief as
`data/rnd-centres.csv` does not exist. The centre facts are in `data/rnd-organisation-facts.csv`, which was checked and corrected.

## Addendum: Reconcile the R&D organisation: headcount, centres, Singapore centre's role, and DSIR status

Added 2026-12-03 by the gap-fill stream. As of 2026-12-03 unless a row says otherwise. Local paths are
under `research/industry/pidilite/sources/text/`. New source files from this stream have the `rndorg-`
prefix. The dated reconciliation table is in section 2.4. This addendum gives the evidence behind it.

### A1. R&D headcount

**What the company says.**

> "We have three fully-equipped in-house R&D centres in India and five state-of-the-art technical research
> and innovation centres in Singapore, Thailand, Brazil, Dubai and USA. Over 150 professionals use a
> customer-focused innovation process to bring to fruition the learnings from these interactions."
> (pidilite.com/about-pidilite/, Wayback capture 2017-07-31,
> `rndorg-pidilite-about-pidilite-archived-2017-07-31.txt:115`; identical in the 2020-01, 2022-08 and
> 2024-06-17 captures, `rndorg-pidilite-about-pidilite-archived-2024-06-17.txt:161`)

> "R&D Team • 150+ R&D scientists with 2000+ years of cumulative experience"
> (investor presentation, 15 Mar 2024, `news-investor-presentation-2024-03-15.txt:610-614`)

> "Backed by a multidisciplinary team of over 270 experts across science, application engineering, and
> process support, our R&D ecosystem ..." (https://industrial-adhesives.pidilite.com/about-us, fetched
> 2026-12-03). This covers Pidilite Industrial Products only.

**Documents searched with no R&D headcount found** (grep for scientist, R&D team, researchers, experts):
FY2025-26 AR and BRSR, FY2024-25 AR, ARs FY2013-14 to FY2023-24, SR 2025-26 (`rnd-sr-2026-09-30.txt`) and
SR 2025, the Analyst Day deck of 18 Mar 2025, the decks of 22 May 2026 and 30 Sep 2026, all quarterly
earnings presentations from Q4 FY2023-24 to Q2 FY2026-27, and all local call transcripts. The BRSR
reports R&D only as shares of spend (6.9% / 5.3% on sustainability, `ar-2025-26-brsr.txt:500-507`) and an
LCA-training share ("About 25% of the R&D product team members", `ar-2025-26-brsr.txt:593`).

**Third party.** TheOrg lists "Research and Development 57 people, 0 jobs" (crowd-sourced, fetched
2026-12-03, https://theorg.com/org/pidilite/org-chart/anubhav-saxena).

**Derived.**
- 150 / 8,835 standalone employees = **1.7%** of the rolls (`ar-2025-26-full.txt:1645-1647`).
- Standalone R&D spend FY2025-26 of INR 117.41 crore / 150 = **about INR 0.78 crore (78 lakh) per R&D
  head per year**. This is an upper bound per head, because 150 is a stale floor.
- The 150 figure is the same in July 2017 and March 2024. Over that period the company grew and standalone
  R&D spend rose 1.8x (FY2018-19 to FY2025-26, section 1). The real current number is probably higher, but
  how much higher is **[UNVERIFIED]**.

**Wording for the meeting.** Say "about 150 or more R&D scientists, per your 2024 investor deck". Do not
quote 270 as the group figure. The 270 belongs to the B2B industrial business and includes application
and process people.

### A2. Centres

**Current company position (consistent across sources since mid-2024).** Five centres in India and one in
Singapore. The website spells out the five: "three fully equipped Pidilite R&D centres in India, two
Pidilite Subsidiary R&D centres in Baroda (R&D ICA) and Kishangarh (R&D Groupopuma) and a cutting edge
technical and research centre in Singapore" (`rndorg-pidilite-about-live-2026-12-03.txt:378`; the same
text appears in the 2024-07-19 Wayback capture). ICA Pidilite Pvt Ltd and Pidilite Grupo Puma
Manufacturing Ltd are 50% subsidiaries (`ar-2025-26-full.txt:4358-4360`). The industrial-adhesives site
says "state-of-the-art labs across India and Singapore" (https://industrial-adhesives.pidilite.com/,
fetched 2026-12-03).

**History of the overseas claim.**

| Period | Overseas R&D/technical sites claimed | Source | Status today |
|---|---|---|---|
| 2006 | "Pidilite sets up a R&D centre in Singapore, bringing in international talent" | live timeline, `rndorg-pidilite-about-live-2026-12-03.txt:258` | Active |
| 2013-2017 | Singapore research centre, "now a member of Singapore Chemical Industry Council (SCIC)" | `rndorg-pidilite-about-innovation-archived-2013-2017.txt:50, 179` | Active |
| 2017-07 to 2024-06 | Singapore, Thailand, Brazil, Dubai, USA ("five ... technical research and innovation centres") | legacy `/about-pidilite/` captures | Page returns HTTP 404 (checked 2026-12-03) |
| 2019 | "Pidilite USA Innovation Center, Raleigh, NC, USA" (author affiliation) | https://doi.org/10.1080/01932691.2019.1578662 (OpenAlex raw affiliation) | No other trace found |
| 2022-2024 | Singapore and U.S. (third party) | ASI Top 20, 27 Jun 2022, 30 Jun 2023, 28 Jun 2024 | Superseded |
| 2025-07 onward | Singapore only (third party says "two in India", which conflicts with the company's 5) | ASI Top 20, 6 Jul 2025; July 2026 digital edition | Matches company on the overseas side |

**Settled (derived).** The 4 extra overseas sites were technical or application centres attached to
overseas businesses, not R&D centres in the sense of the investor decks. Brazil (Pulvitec) was divested
in March 2024 and "the company had fully exited the businesses in Americas"
(`ar-2024-25-full.txt:1417-1419`), so the Brazil and USA sites are gone. Thailand (Pidilite Bamco, Bangkok)
and Dubai (Pidilite MEA Chemicals LLC, Dubai Investment Park factory) remain operating subsidiaries. The
global-presence page lists them with no R&D label (`rndorg-pidilite-global-presence-live-2026-12-03.txt`;
https://www.pidilitemea.com/). Whether either still has a technical lab is **[UNVERIFIED]**.

The March 2024 deck also prints "6 R&D Centres" on its company-overview slide
(`news-investor-presentation-2024-03-15.txt:957`). That is 5 + 1, consistent with the above.

### A3. Pidilite Innovation Centre Pte Ltd (PICPL), Singapore

**Identity (company and registry).**

| Item | Finding | Source (as of) |
|---|---|---|
| Purpose at founding | "the board of directors of Pidilite International Singapore ... decided to incorporate a wholly-owned subsidiary in Singapore, Pidilite Innovation Centre, to carry out research and development related activities" (board meeting 15 Dec 2006) | https://www.pidilite.com.sg/about-us/ (fetched 2026-12-03) |
| Origin | "In 2005, Pidilite has acquired Chemson Asia Pte Ltd, an existing Singapore-based in the business of manufacturing waterproof coating and emulsion paints" | same page |
| Stated focus | "Centre of Excellence for innovating Green Products"; "focuses on its Research and Development (R&D) on renewable and recycled raw materials and Green Coating Technologies for Building and Construction industries" | same page |
| Divisions | "Research & Development Division 61 Science Park Road, The Galen, # 03-11/12"; "Manufacturing Division No. 38 Sungei Kadut Street 2, Unit A6" | https://www.pidilite.com.sg/contact/ |
| Registry | UEN 200619063N, incorporated 20 Dec 2006, live. Principal activity SSIC 72103 "Research and experimental development on chemicals"; secondary SSIC 20229 "Manufacture of paints, varnishes and similar coatings, printing ink and mastics n.e.c."; 15 officers on record; auditor Helmi Talib LLP; annual return filed 22 Jul 2026 | RecordOwl, third-party aggregator of ACRA data (checked 16 Nov 2026), https://recordowl.com/company/pidilite-innovation-centre-pte-ltd; acrawatch.sg (third party) agrees on SSIC codes and 15 officers |
| Reclassification | On 6 Jul 2025 the primary industry classification changed from "RESEARCH AND EXPERIMENTAL DEVELOPMENT ON CHEMICALS (EXCLUDING MEDICAL SCIENCE)" to "R&D CHEMICAL AND TECHNICAL CONSULTANCY" | RecordOwl timeline (third party) |
| Products in its own name | Singapore Green Label certificate 032-063-4137 for "Dr Fixit Florcote Ultra", licensee Pidilite Innovation Centre Pte Ltd, valid until 20 Apr 2027; Singapore trademarks "Dr. Fixit ClearShield" and "Dr. Fixit HydroLock", registered 6 Jan 2022, expiring 6 Jan 2032 | https://sgls.sec.org.sg/sgl-directory/032-063-4137/ (Singapore Environment Council); RecordOwl (third party) |
| Website offer | An online shop selling Dr. Fixit hygienic (anti-microbial/anti-viral), anti-slip and cool-roof coatings; a "Testing & Consultancy" page listing about 40 standard paint, sealant and waterproofing tests (adhesion, rheology of sealant, storage stability, weathering, Taber abrasion, crack bridging, hydrostatic pressure, corrosion resistance and others). "Research & Innovation", "Licensing" and "Staff" pages read "Coming soon…" | `rndorg-pidilite-com-sg-pages-2026-12-03.txt` |

**Head.** The Singapore site's Director's Message names "Dr. Dien Pandiman is the Executive Director of
The Pidilite Innovation Centre, and is responsible for applied research and product innovations of
surface coatings and construction chemicals for Pidilite Group of Companies"
(https://www.pidilite.com.sg/about-us/directors-message/; the page carries a 2016 footer). The Singapore
National Institute of Chemistry's technical-committee page (undated, fetched 2026-12-03) repeats this
description. The FACS Executive Committee 2019-2021 page says he "is currently the Executive Director of
the Pidilite Innovation Centre" (https://facs.website/executive-committee-2019-2021/). **No source dated
after 2021 confirms he still holds the role [UNVERIFIED].** He does not appear in the Pidilite AR KMP or
senior-management lists.

**Staff.** No staff number is published: the "Staff" page reads "Coming soon…". RecordOwl gives a revenue
band of "1m - 5m" for the period ending 31 Mar 2022 (third party, currency not stated). A JobStreet
profile shows a current R&D Scientist title at PICPL. A LinkedIn profile shows an R&D scientist there in
2007-2010 (LinkedIn blocked automated fetch; seen in search snippets only). No PICPL job advert was found
on the public boards that search engines index (MyCareersFuture, JobStreet).

**What the INR 12.77 crore buys. The filings say only "services".** The standalone related-party note
for FY2025-26 shows these flows with PICPL, in INR crore, with FY2024-25 in brackets:

| Flow | FY26 (FY25) | Source |
|---|---|---|
| Sales and related income (Pidilite sells to PICPL) | 1.19 (1.55) | `ar-2025-26-full.txt:10495, 10515` |
| Income from services rendered (to PICPL) | 0.03 (0.02) | `:10569, 10582` |
| **Expense for services received (from PICPL)** | **12.77 (11.28)** | `:10620-10621` |
| Trade and other receivables from PICPL | 0.23 (0.28) | `:10783, 10800` |
| Trade payables to PICPL | 1.24 (1.07) | `:10858, 10868` |
| FY2023-24 services received | 10.63 | `ar-2024-25-full.txt:6963` |

The AR does not describe the service. The registry classification "R&D chemical and technical
consultancy", the stated 2006 purpose ("to carry out research and development related activities") and
the investor decks' count of Singapore as one of six R&D centres together point to a **contract-R&D
arrangement in which the parent pays the subsidiary for R&D work, probably cost-plus**. That arrangement
is an inference: no document states it, and cost-plus is a guess **[UNVERIFIED]**.

**Derived numbers** (AOC-1 rates: SGD = INR 73.70 for FY26 and 63.71 for FY25, `ar-2025-26-full.txt:18730`,
`ar-2024-25-full.txt:12383`; the parent books at transaction-date rates, so the SGD conversions are approximate):
- PICPL FY26 turnover 19.74 crore = about **SGD 2.68 million**. Services to the parent of 12.77 crore =
  about **SGD 1.73 million, 65% of PICPL turnover**. The remaining roughly 35% is plausibly Singapore
  product sales by the Manufacturing Division (inference).
- FY25 services of 11.28 crore = about SGD 1.77 million. In SGD the fee is flat year on year. The INR
  rise comes from the rate.
- The FY25 mismatch (AOC-1 turnover 7.25 crore, about SGD 1.14 million, is below the 11.28 crore the
  parent booked) is still unexplained.
- The 12.77 crore is 10.9% of standalone total R&D spend of 117.41 crore. Section 2.1 computes 11.6%
  against recurring spend.
- Order of magnitude only: assume a fully loaded cost of SGD 120,000-180,000 per technical employee
  in Singapore. That assumption is **not sourced**. On it, SGD 1.7 million funds roughly **10-15 people**
  **[UNVERIFIED estimate]**.

**Publications and patents.** OpenAlex raw-affiliation searches for "pidilite singapore" and "pidilite
innovation" return 0 works (2026-12-03). Of 25 OpenAlex works with any Pidilite affiliation, the only
overseas affiliation is the 2019 Raleigh paper. The Crossref affiliation search found only Mumbai-affiliated
Pidilite papers. The local patent pulls (Lens, Google Patents XHR) contain no Singapore or PICPL
assignee. Google Patents rejected the direct query for a "Pidilite Innovation" assignee (non-JSON
response), so the patent check is incomplete.

### A4. DSIR recognition

> "144. TU/IV-RD/962 Pidilite Industries Ltd. (i) Comp No. 43, Plot - 9, Marol Co-op Ind. Estate Ltd. ...
> (ii) Ramkrishna Mandir Road Off Mathuradas Vasanji Road, Andheri (East) ... (iii) Plot No.A-22, M.I.D.C.
> Mahad Dist.- Raigad ... 31.03.2027"
> (DSIR, "Directory of Recognised In-house R&D Units As on 30.09.2025", dated 31 Oct 2025,
> https://www.dsir.gov.in/static/uploads/2025/11/52f958662514cd533f9daab221e5572b.pdf,
> `rndorg-dsir-directory-recognised-rd-units-2025-09-30.txt:1217-1229`)

- Recognition was renewed beyond 31.03.2024 and is valid to **31 Mar 2027**. The same three units are
  recognised. This settles the open point in section 2.1.
- The directory covers "1994 Industries with 2535 In-house R&D units (RDIs) having valid recognition"
  (`:30-35`).
- DSIR also hosts the earlier "As on 31.07.2024" edition (dated 30 Aug 2024) at
  https://www.dsir.gov.in/static/uploads/2025/10/83b652a92ea40bfd010a4f356e61c0cb.pdf
  (`rndorg-dsir-directory-recognised-rd-units-2024-07-31-dsir-copy.txt`). It matches the IIITDM-hosted
  copy that section 2.1 used.
- No entries were found for ICA Pidilite, Grupo Puma, Nina Percept, Vinyl Chemicals, CIPY or Litokol in
  the 2025 directory. The two subsidiary R&D centres are therefore not DSIR-recognised in their own names,
  as far as this directory shows.
- No 2026 edition was found on dsir.gov.in. The site is a JavaScript app and could not be crawled. The
  edition was searched for by web search only.

### A5. Opportunity signals for DeepRealm (from this addendum)

- **PICPL is a working template for buying R&D as a service.** The parent pays a separate legal entity
  about SGD 1.7 million (INR 12-13 crore) a year for "services", and the entity is registered as "R&D
  chemical and technical consultancy". An external computational-chemistry service would be bought
  through a similar purchase order. The PICPL fee is a reasonable upper reference for the size of an
  annual R&D-services line. This is an inference about procurement, not a stated policy.
- **PICPL's stated remit is molecular-scale work:** "renewable and recycled raw materials", green
  coatings, anti-microbial and anti-viral coatings, and nanomaterials in coatings (the head's stated
  interest). Raw-material substitution (bio-based or recycled monomers and binders), cure chemistry of
  cool-roof and PU coatings, and photo-oxidative degradation in weathering are all areas where reaction
  barriers and BDEs matter.
- **Honest limit:** PICPL's visible lab offer is standard QC and performance testing (ASTM-style), not
  modelling. With 150+ scientists and roughly INR 0.8 crore of spend per head, Pidilite runs a lean,
  formulation-led R&D organisation. A computational service has to save bench iterations, not replace
  scientists.

### A6. Open questions to ask in the meeting

1. How many people are in R&D today across the five Indian centres and Singapore? Is "150+" still the
   right number?
2. What does the Singapore centre do for the group that the Indian centres do not? Is the
   services fee cost-plus, and who sets its work programme?
3. Do the ICA (Baroda) and Grupo Puma (Kishangarh) centres report to the Chief R&D Officer or to their JV
   boards?
4. Do Thailand or Dubai still have technical labs, and do they feed the R&D roadmap?
5. Does DSIR recognition (valid to March 2027) shape which work is done in-house versus bought outside,
   for example for the weighted tax deduction or for eligibility for government schemes?

### A7. Gaps

- No current, dated R&D headcount. The 150 figure dates from 2017 and was reused in 2024.
- PICPL staff numbers, current head (the latest dated confirmation is 2019-2021), and the scope of the
  services contract.
- The cause of the FY2024-25 mismatch between PICPL's turnover and the parent's services expense.
- Whether Thailand and Dubai retain technical labs. Whether the Raleigh "Innovation Center" ever had more
  than one researcher.
- ACRA officer names and filed financials need a paid BizFile extract, which was not obtained. Google
  Patents for a PICPL assignee was blocked. LinkedIn was blocked. Adhesivesmag.com returned HTTP 403, and
  its pages were read through Wayback captures.
- No 2026 DSIR directory was located.

### A8. Sources (this addendum)

Company and government:
- Pidilite about page (live), https://www.pidilite.com/about, fetched 2026-12-03 → `rndorg-pidilite-about-live-2026-12-03.txt`
- Pidilite global presence (live), https://www.pidilite.com/about/global-presence, fetched 2026-12-03 → `rndorg-pidilite-global-presence-live-2026-12-03.txt`
- Wayback captures of the legacy about page: http://web.archive.org/web/20170731131510id_/http://www.pidilite.com:80/about-pidilite/ and http://web.archive.org/web/20240617073318id_/https://pidilite.com/about-pidilite/ (also checked 20200101 and 20220801) → `rndorg-pidilite-about-pidilite-archived-*.txt`
- Wayback captures of the innovation page: http://web.archive.org/web/20130908101327id_/http://www.pidilite.com:80/about-innovation.html and http://web.archive.org/web/20170801052716id_/http://www.pidilite.com:80/about-pidilite/about-innovation/ → `rndorg-pidilite-about-innovation-archived-2013-2017.txt`
- Wayback availability API, https://archive.org/wayback/available?url=pidilite.com/about (closest captures 20240719130717 and 20260606233958)
- PICPL website pages (about-us, directors-message, milestone, staff, service/research-innovation, service/testing-consultancy, contact), https://www.pidilite.com.sg/, fetched 2026-12-03 → `rndorg-pidilite-com-sg-pages-2026-12-03.txt`
- Pidilite Industrial Adhesives, https://industrial-adhesives.pidilite.com/about-us and https://industrial-adhesives.pidilite.com/, fetched 2026-12-03
- Pidilite MEA, https://www.pidilitemea.com/, fetched 2026-12-03
- Investor presentation 15 Mar 2024, https://www.pidilite.com/content/dam/pidilitecorporatewebsite/listing-information/stock-exchange-announcements/intimation-and-updates/fy-2023-24/S-E-Intimation-Investor-Presentation-15.03.2024.pdf → `news-investor-presentation-2024-03-15.txt`
- Investor presentation Q2 FY2026-27, https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/quarterly-reports/fy-2026-27/q2/se-intimation-investor-presentation-30th-september-2026.pdf → `news-investor-presentation-2026-09-30.txt`, `concall-presentation-q2fy27.txt`
- Earnings presentations Q4 FY2023-24 to Q1 FY2026-27 (local `concall-presentation-*.txt`, `rnd-invpres-*.txt`), Analyst Day 18 Mar 2025 (`news-analyst-day-2025-03-18.txt`), deck of 22 May 2026 (`news-investor-presentation-2026-05-22.txt`)
- Annual Reports FY2025-26 and FY2024-25, BRSR FY2025-26, Sustainability Report 2025-26 (URLs in the main Sources section above)
- DSIR directory as on 30.09.2025, https://www.dsir.gov.in/static/uploads/2025/11/52f958662514cd533f9daab221e5572b.pdf → `sources/pdf/rndorg-dsir-directory-recognised-rd-units-2025-09-30.pdf`
- DSIR directory as on 31.07.2024 (DSIR-hosted), https://www.dsir.gov.in/static/uploads/2025/10/83b652a92ea40bfd010a4f356e61c0cb.pdf → `sources/pdf/rndorg-dsir-directory-recognised-rd-units-2024-07-31-dsir-copy.pdf`
- Singapore Green Labelling Scheme certificate 032-063-4137, https://sgls.sec.org.sg/sgl-directory/032-063-4137/, fetched 2026-12-03

Third party:
- RecordOwl (ACRA aggregator), https://recordowl.com/company/pidilite-innovation-centre-pte-ltd, record checked 16 Nov 2026
- ACRA Watch (aggregator), https://acrawatch.sg/company/pidilite-innovation-centre-pte-ltd, fetched 2026-12-03
- SNIC National Technical Committees, https://www.snic.org.sg/index.php/accreditation-and-professionalization/national-technical-committees (undated)
- FACS Executive Committee 2019-2021, https://facs.website/executive-committee-2019-2021/
- ASI Top 20 Pidilite profiles, read through Wayback because the live site returned 403: https://adhesivesmag.com/articles/99461-2022-asi-top-20-pidilite-industries-ltd (27 Jun 2022), https://adhesivesmag.com/articles/100285-2023-asi-top-20-pidilite-industries-ltd (30 Jun 2023), https://adhesivesmag.com/articles/101091-2024-asi-top-20-pidilite-industries-ltd (28 Jun 2024), https://www.adhesivesmag.com/articles/101834-2025-asi-top-20-pidilite-industries-ltd (6 Jul 2025); https://digitaledition.adhesivesmag.com/july-2026/feature-asi-top-20-pidilite-9/ (July 2026)
- TheOrg, https://theorg.com/org/pidilite/org-chart/anubhav-saxena, fetched 2026-12-03
- OpenAlex API, https://api.openalex.org/works?filter=raw_affiliation_strings.search:pidilite (25 works), queried 2026-12-03; Crossref API query.affiliation=pidilite+singapore, queried 2026-12-03
- 2019 Raleigh affiliation, https://doi.org/10.1080/01932691.2019.1578662
