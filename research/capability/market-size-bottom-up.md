# DeepRealm bottom-up market size

As of 2026-11-03. Built from the target-account database (140 accounts: 77 researched, 63 discovery-only) in `industry/target-accounts.xlsx`, sheets `Assumptions` and `Model`. Every figure below is read from the recalculated workbook and labelled **derived** where it is a calculation. Figures a dossier marks unverified are carried as assumptions and tagged [UNVERIFIED].

The principle: no number copied from a paid report. We count the companies we can name in each segment, multiply by the share with an evidenced problem, the share that would pay, engagements per year and a price per engagement, and show the arithmetic. Change an assumption in the sheet and every result moves.

> **Review status.** An independent red-team pass (section 11) concluded this is "not investor-ready as a market size, but defensible as a transparent account-count scaffold." The arithmetic reconciles across the CSV, the workbook and this text. The inputs do not yet carry the weight: p_buy, engagements per year and price are unsourced, group B (MNC centres) is 45% of the base total on the thinnest evidence, memberships are double-counted in the headline, and the segment ranking partly reflects where research effort went. Read the Indian-only, each-company-once figure (about INR 2.4-3.1 crore a year at base, see section 11) as the beachhead number, and read group B as option value. The fixes are listed in section 11 and have **not** yet been applied to the workbook.

## 1. Headline

The counted market is small at entry prices, and the range is wide. Counted means accounts we can name today: a sample and a lower bound, not the market.

| Result (derived) | Low | Base | High |
|---|---:|---:|---:|
| Counted market, five segments, A+B, INR crore per year | 0.16 | 5.66 | 78.9 |
| Same, USD million per year at the scenario FX (88 / 94.75 / 95.56; dated 2026-11-03 for the base) | 0.02 | 0.60 | 8.3 |
| Same with each company counted once, INR crore | 0.12 | 4.60 | 66.0 |
| Indicative universe, Indian companies only, INR crore (not counted) | 0.19 | 7.6 | 94.5 |

Read it this way. At a 10-50 lakh price point, a few hundred named accounts add up to single-digit crore a year. That is a beachhead, not a venture-scale market by itself. Reaching INR 100 crore (about USD 10.6 million) needs roughly 18 times the base case (derived), which only comes from a larger universe, higher-priced engagements at the biggest R&D spenders, and a higher conversion rate together. The low-to-high spread is about 500 times because several assumptions are stacked in each direction, so use the model for ordering and for "what must be true", not for a point estimate.

Which segment first: **S3, agrochemical stability and degradation**, with **S5, pharma process chemistry**, a close second and the better capability proof. Section 8 gives the reasoning and the condition that flips it.

## 2. Method

**Step 1, count.** For each segment and group, `N_counted` is a live COUNTIFS on the `Accounts` sheet: accounts whose segment list contains the segment and whose group is A (Indian) or B (MNC India R&D centre). It includes the 63 discovery-only accounts.

**Step 2, problem share.** `p_problem` is the share with at least one evidenced technical problem tagged to that segment in the `Problems` sheet. The Low scenario uses only company-stated or patent-evidenced problems, divided by all counted accounts (unresearched accounts count as no problem). Base applies the observed rate among researched accounts to the whole segment, and falls back to the pooled group rate when fewer than 5 accounts were researched (all MNC cells). High equals Base: there is no basis to go above the observed rate. This is a segment-tagged count, so it is lower than the account-level "any problem" counts in `segment-summary.csv` (for example S1 A: 11 here against 16).

**Step 3, buy, frequency, price.** `p_buy`, engagements per year and price per engagement are assumptions with low, base and high (all in the `Assumptions` sheet). Indian price is INR lakh. MNC price is USD thousand, converted at the dated FX cell.

**Step 4, total.** N x p_problem x p_buy x engagements x price. Low, Base and High move all drivers together. Section 7 moves them one at a time.

**Overlap.** A company in two segments is counted in both (176 segment memberships for 139 unique accounts: overlap factor 1.31 for A, 1.14 for B). The unique-company row divides by that factor.

**What is not in the number.** The blind test itself is unpriced (it is a sales cost). Recurring revenue beyond one engagement stream, co-development, milestone or royalty income, and accounts we have not found are all outside it.

## 3. What the database holds (live counts, derived)

| Segment | Group | N counted | Tier A | with any problem | with strict problem | with R&D | with owner | in_house | signals_only | none_found | trusted-node link |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S1 | A | 31 | 21 | 11 | 6 | 10 | 19 | 2 | 1 | 17 | 10 |
| S1 | B | 7 | 3 | 2 | 1 | 2 | 3 | 3 | 0 | 0 | 2 |
| S2 | A | 11 | 9 | 4 | 2 | 4 | 8 | 0 | 3 | 5 | 4 |
| S2 | B | 9 | 3 | 1 | 0 | 3 | 3 | 1 | 2 | 0 | 2 |
| S3 | A | 33 | 31 | 28 | 24 | 25 | 31 | 2 | 9 | 20 | 19 |
| S3 | B | 10 | 3 | 3 | 2 | 3 | 3 | 1 | 0 | 0 | 1 |
| S4 | A | 10 | 8 | 7 | 4 | 7 | 8 | 0 | 2 | 6 | 3 |
| S4 | B | 4 | 2 | 2 | 1 | 2 | 2 | 0 | 2 | 0 | 1 |
| S5 | A | 51 | 32 | 21 | 16 | 24 | 32 | 4 | 7 | 18 | 17 |
| S5 | B | 10 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |

Tier A means researched; "strict problem" means company-stated or patent-evidenced. MNC cells have 1 to 3 researched accounts each, so their rates are pooled.

## 4. Arithmetic per segment

Columns read left to right: N x p_problem = accounts with a problem; x p_buy = buying accounts; x engagements per year x price = market. MNC price: Low USD 50K at 88, Base USD 100K at 94.75, High USD 500K at 95.56 (dated FX in Section 10).

### S1. Dyes, pigments and OLED / organic-electronic materials

| Group | Scenario | N counted | x p_problem | = with problem | x p_buy | = buyers | x per year | x price (INR lakh) | = INR lakh | = INR crore |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A | Low | 31 | 19% | 6.0 | 5% | 0.30 | 0.5 | 10.0 | 1.5 | 0.015 |
| A | Base | 31 | 52% | 16.2 | 15% | 2.44 | 1 | 22.4 | 54.6 | 0.546 |
| A | High | 31 | 52% | 16.2 | 30% | 4.87 | 2 | 50.0 | 487.1 | 4.871 |
| B | Low | 7 | 14% | 1.0 | 3% | 0.03 | 0.5 | 44.0 | 0.7 | 0.007 |
| B | Base | 7 | 67% | 4.7 | 10% | 0.47 | 1 | 94.8 | 44.2 | 0.442 |
| B | High | 7 | 67% | 4.7 | 20% | 0.93 | 2 | 477.8 | 891.9 | 8.919 |

### S2. Photoinitiators and UV absorbers / light stabilisers

| Group | Scenario | N counted | x p_problem | = with problem | x p_buy | = buyers | x per year | x price (INR lakh) | = INR lakh | = INR crore |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A | Low | 11 | 18% | 2.0 | 5% | 0.10 | 0.5 | 10.0 | 0.5 | 0.005 |
| A | Base | 11 | 44% | 4.9 | 15% | 0.73 | 1 | 22.4 | 16.4 | 0.164 |
| A | High | 11 | 44% | 4.9 | 30% | 1.47 | 2 | 50.0 | 146.7 | 1.467 |
| B | Low | 9 | 0% | 0.0 | 3% | 0.00 | 0.5 | 44.0 | 0.0 | 0.000 |
| B | Base | 9 | 67% | 6.0 | 10% | 0.60 | 1 | 94.8 | 56.9 | 0.569 |
| B | High | 9 | 67% | 6.0 | 20% | 1.20 | 2 | 477.8 | 1,146.7 | 11.467 |

### S3. Agrochemical actives: stability and environmental degradation

| Group | Scenario | N counted | x p_problem | = with problem | x p_buy | = buyers | x per year | x price (INR lakh) | = INR lakh | = INR crore |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A | Low | 33 | 73% | 24.0 | 5% | 1.20 | 0.5 | 10.0 | 6.0 | 0.060 |
| A | Base | 33 | 90% | 29.8 | 15% | 4.47 | 1 | 22.4 | 100.1 | 1.001 |
| A | High | 33 | 90% | 29.8 | 30% | 8.94 | 2 | 50.0 | 894.2 | 8.942 |
| B | Low | 10 | 20% | 2.0 | 3% | 0.06 | 0.5 | 44.0 | 1.3 | 0.013 |
| B | Base | 10 | 67% | 6.7 | 10% | 0.67 | 1 | 94.8 | 63.2 | 0.632 |
| B | High | 10 | 67% | 6.7 | 20% | 1.33 | 2 | 477.8 | 1,274.1 | 12.741 |

### S4. Battery electrolytes: salts, solvents and additives

| Group | Scenario | N counted | x p_problem | = with problem | x p_buy | = buyers | x per year | x price (INR lakh) | = INR lakh | = INR crore |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A | Low | 10 | 40% | 4.0 | 5% | 0.20 | 0.5 | 10.0 | 1.0 | 0.010 |
| A | Base | 10 | 88% | 8.8 | 15% | 1.31 | 1 | 22.4 | 29.4 | 0.294 |
| A | High | 10 | 88% | 8.8 | 30% | 2.62 | 2 | 50.0 | 262.5 | 2.625 |
| B | Low | 4 | 25% | 1.0 | 3% | 0.03 | 0.5 | 44.0 | 0.7 | 0.007 |
| B | Base | 4 | 67% | 2.7 | 10% | 0.27 | 1 | 94.8 | 25.3 | 0.253 |
| B | High | 4 | 67% | 2.7 | 20% | 0.53 | 2 | 477.8 | 509.7 | 5.097 |

### S5. Pharma process chemistry: APIs, intermediates, CRDMO

| Group | Scenario | N counted | x p_problem | = with problem | x p_buy | = buyers | x per year | x price (INR lakh) | = INR lakh | = INR crore |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A | Low | 51 | 31% | 16.0 | 5% | 0.80 | 0.5 | 10.0 | 4.0 | 0.040 |
| A | Base | 51 | 66% | 33.5 | 15% | 5.02 | 1 | 22.4 | 112.5 | 1.125 |
| A | High | 51 | 66% | 33.5 | 30% | 10.04 | 2 | 50.0 | 1,004.1 | 10.041 |
| B | Low | 10 | 0% | 0.0 | 3% | 0.00 | 0.5 | 44.0 | 0.0 | 0.000 |
| B | Base | 10 | 67% | 6.7 | 10% | 0.67 | 1 | 94.8 | 63.2 | 0.632 |
| B | High | 10 | 67% | 6.7 | 20% | 1.33 | 2 | 477.8 | 1,274.1 | 12.741 |

### Roll-up (INR crore per year, derived)

| Segment | Low | Base | High | Base share of total | Base USD million (at 94.75) |
|---|---:|---:|---:|---:|---:|
| S1 Dyes, pigments and OLED | 0.022 | 0.988 | 13.790 | 17% | 0.10 |
| S2 Photoinitiators and UV absorbers | 0.005 | 0.733 | 12.934 | 13% | 0.08 |
| S3 Agrochemical actives | 0.073 | 1.633 | 21.683 | 29% | 0.17 |
| S4 Battery electrolytes | 0.017 | 0.547 | 7.722 | 10% | 0.06 |
| S5 Pharma process chemistry | 0.040 | 1.756 | 22.782 | 31% | 0.19 |
| **All five, A+B** | **0.156** | **5.657** | **78.911** | 100% | **0.60** |
| of which A (Indian) | 0.130 | 3.130 | 27.946 | 55% | 0.33 |
| of which B (MNC centres) | 0.026 | 2.527 | 50.965 | 45% | 0.27 |
| Each company counted once (derived) | 0.123 | 4.604 | 65.965 | | 0.49 |

MNC centres supply about 45% of the base total from only 40 memberships. That comes from the USD price and a pooled problem rate built on 7 researched MNC accounts, so treat the B column as a second wave, not as something to show an investor as firm.

## 5. Counted versus universe

The database is a sample. The counted figure is what we can name. The universe below is indicative and never added to it.

| Anchor | Value | Source |
|---|---:|---|
| DSIR-recognised industries, all sectors, 31.07.2024 | 1,957 (2,501 R&D units) | DSIR directory, https://admissions.iiitdm.ac.in/phd_2502/pdf/R&D_Directory.pdf, fetched 2026-11-03. "As on 31st July, 2024, there are 1957 Industries with 2501 in-house R&D units having valid recognition." |
| Of which company names with a chemicals keyword | 132 | derived by keyword match on the directory |
| Pharma keyword | 373 | derived |
| Agrochemical keyword | 37 | derived |
| Dye / pigment / ink keyword | 7 | derived |
| Any of the four (unique) | 534 | derived |
| Bulk-drug PLI applications / approved projects | 258 / 48 | Dept of Pharmaceuticals Annual Report 2025-26, https://pharma-dept.gov.in/sites/default/files/Annual%20Report%202025-26_0.pdf, fetched 2026-11-03. "A total of 258 applications were received under the Scheme for 41 products across four target segments, of which 48 projects covering 33 products have been approved." |

| Indian companies (unique) | Low | Base | High |
|---|---:|---:|---:|
| COUNTED in the database | 104 | 104 | 104 |
| ESTIMATED universe in our five segments (534 x in-segment share 30% / 50% / 70%) | 160 | 267 | 374 |
| Universe / counted | 1.5x | 2.6x | 3.6x |
| Observed p_problem (Low strict, Base and High observed) | 48% | 84% | 84% |
| Counted Indian market, each company once, INR crore | 0.12 | 2.95 | 26.3 |
| Universe Indian market, same drivers, INR crore (indicative) | 0.19 | 7.6 | 94.5 |

Caveats, all stated plainly. The 534 is a name-keyword lower bound on DSIR-recognised firms: it misses firms with neutral names (many dye and agro makers) and includes formulators, paint and fertiliser firms, which the 30-70% in-segment share (UNSOURCED) tries to net out. Unlisted firms without DSIR recognition are outside it. By segment the keyword counts are 7 (dyes), 37 (agro) and 373 (pharma) against 31, 33 and 51 counted Indian accounts; only S5 looks clearly under-covered by the database, and the 258 PLI applicants point the same way (applications, not unique companies).

Not obtained, so not used: a verified count of listed specialty-chemical companies (searches returned only broad chemical-sector lists of several hundred names with no stable definition, none fetched and checked), a census of Indian API and CDMO manufacturers, any MNC India R&D centre universe, and the EU Industrial R&D Investment Scoreboard (blocked in the database build). The MNC universe is therefore not estimated.

## 6. Cross-check: top-down from disclosed R&D (secondary)

Indian accounts with an INR R&D figure disclose INR 14,485 crore a year (derived, latest year per account, each account counted once by equal split across its segments; standalone and consolidated and capex bases are mixed as the sources state them). Six firms (Sun Pharma 3,554, Dr. Reddy's 2,406, Zydus 2,273, Lupin 2,063, UPL 1,534, Alembic 706 crore, derived from `target-accounts.csv`) are about 86% of it; the median disclosing Indian account spends INR 24.5 crore (46 accounts; the earlier 21.8 included one MNC account and one zero).

| Step (derived) | Low | Base | High |
|---|---:|---:|---:|
| Disclosed R&D, INR crore | 14,485 | 14,485 | 14,485 |
| x external-services share | 5% | 10% | 20% |
| x addressable share | 2% | 5% | 10% |
| = Top-down addressable spend, INR crore | 14.5 | 72.4 | 289.7 |
| Primary estimate on the same accounts, INR crore | 0.06 | 1.52 | 13.5 |
| Primary / top-down | 0.004 | 0.021 | 0.047 |
| Primary engagement spend as share of average R&D | 0.02% | 0.08% | 0.37% |

The external share comes from the dossier's pharma planning model less about 10 points for chemicals (rnd-economics.md s.3.3) and is [UNVERIFIED] for India; the addressable share is UNSOURCED.

The top-down figure is about 48 times the primary at base. The gap has two parts. First, only about 13% of accounts end up buying (p_problem x p_buy, base). Second, a 22-lakh engagement is about 0.08% of average R&D against an assumed 0.5% addressable slice (10% x 5%). So budget is not what limits the number. Adoption and the price point are. The R&D pool also says the six large spenders could pay far more than 50 lakh per engagement; the primary model prices them like everyone else, so large-account upside is not in the base.

Memo, not used in any total: MNC accounts disclose global R&D of EUR 8,473 million and JPY 10,159 million (global, not India), about INR 89,742 and 608 crore at the dated rates. India-centre R&D is not disclosed, so no top-down is possible for group B.

## 7. Sensitivity

One assumption at a time, others at base, counted market A+B (derived). Base total INR 5.66 crore.

| Rank | Driver | Low value | High value | Total at low (INR crore) | Total at high (INR crore) | Swing |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Price per engagement, MNC centres (USD thousand) | 50 | 500 | 4.39 | 15.76 | 11.37 |
| 2 | Engagements per account per year | 0.5 | 2 | 2.83 | 11.31 | 8.48 |
| 3 | Price per engagement, Indian accounts (INR lakh) | 10 | 50 | 3.92 | 9.51 | 5.59 |
| 4 | p_buy, Indian accounts | 0.05 | 0.3 | 3.57 | 8.79 | 5.22 |
| 5 | p_buy, MNC centres | 0.03 | 0.2 | 3.89 | 8.18 | 4.30 |
| 6 | p_problem definition (strict versus observed) | strict (Low) | observed (Base) | 2.13 | 5.66 | 3.53 |
| 7 | USD to INR rate | 88 | 95.56 | 5.48 | 5.68 | 0.20 |

The MNC price band moves the answer most, mainly because its range is the widest (10x) and MNC accounts are 45% of the base. Engagements per year, Indian price and the two buy rates follow within a factor of two of each other. The FX rate hardly matters (0.2 crore). The strict-versus-observed problem definition is worth 3.5 crore, so the quality of evidence on problems matters more than the exchange rate. Cheapest ways to cut uncertainty: run three blind tests to learn p_buy, and quote one real MNC India centre to pin the USD price.

## 8. Segment priority score and ranking

Six criteria, each scaled so the best segment is 1, weighted with the cells in `Assumptions` (all UNSOURCED): fit with what is decision-grade 25%, problem density 20%, evidence depth 15%, price realism 15%, reachability 15%, readiness 10%.

| Segment | Evidence depth | Problem density | Readiness | Price realism | Reach | Fit | Score | Rank | Equal weights | Fit weight 0.40 | Fit weight 0.10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| S1 | 0.45 | 0.50 | 0.15 | 0.40 | 0.50 | 0.50 | **55.8** | **5** | 54.6 (#5) | 58.0 (#5) | 53.6 (#5) |
| S2 | 0.45 | 0.42 | 0.46 | 0.25 | 0.50 | 0.60 | **62.1** | **4** | 64.2 (#4) | 65.7 (#4) | 58.5 (#4) |
| S3 | 0.72 | 1.59 | 0.31 | 0.60 | 0.59 | 0.55 | **86.4** | **1** | 86.1 (#1) | 83.8 (#2) | 89.1 (#1) |
| S4 | 0.68 | 0.80 | 0.40 | 0.71 | 0.40 | 0.40 | **70.0** | **3** | 73.9 (#3) | 66.7 (#3) | 73.3 (#3) |
| S5 | 0.47 | 1.09 | 0.29 | 0.79 | 0.52 | 0.75 | **82.9** | **2** | 80.6 (#2) | 86.3 (#1) | 79.5 (#2) |

Raw inputs scaled to the best segment:

| Segment | Scaled evidence | Scaled problems | Scaled readiness | Scaled price | Scaled reach | Scaled fit |
|---|---:|---:|---:|---:|---:|---:|
| S1 | 0.62 | 0.31 | 0.32 | 0.51 | 0.85 | 0.67 |
| S2 | 0.62 | 0.26 | 1.00 | 0.32 | 0.85 | 0.80 |
| S3 | 1.00 | 1.00 | 0.67 | 0.76 | 1.00 | 0.73 |
| S4 | 0.94 | 0.50 | 0.87 | 0.90 | 0.68 | 0.53 |
| S5 | 0.65 | 0.69 | 0.63 | 1.00 | 0.88 | 1.00 |

How each criterion is built (all derived from the live sheets). Evidence depth: counted accounts with R&D data plus those with a named owner, over twice N. Problem density: company-stated or patent problems per researched account. Readiness: signals_only plus half of in_house, over researched accounts. Price realism: Indian accounts with INR R&D where one base engagement is at most 2% of annual R&D (R&D of at least INR 11.2 crore). Reachability: researched accounts with a trusted-node link (ICT Mumbai, CSIR-NCL, CSIR-IICT, IIT, IISc). Fit: judgement scores from `capability/accuracy-per-property.md` and `property-targets.md` (S5 0.75, S2 0.60, S3 0.55, S1 0.50, S4 0.40).

**Readiness cuts both ways.** Accounts with in_house or signals_only computational chemistry are easier to approach: they know the vocabulary and can judge a blind test. They are also the least dependent on us. The data show few of them (7 in_house and 14 signals_only unique accounts of 77 researched; 50 none_found), and 6 of the 14 in_house memberships are MNC centres. So the score gives signals_only full credit and in_house half, at 10% weight. The India dossier points the other way for the wider market: no molecular-design software budget is disclosed in the 20 largest Indian chemical companies' annual reports (absence of disclosure, not proof of no budget), so the blind test has to create the budget line. S2 scores best on readiness and still ranks fourth.

### Ranking (base weights)

1. **S3 Agrochemical stability and degradation, 86.4.** 2. **S5 Pharma process chemistry, 82.9.** 3. S4 Battery electrolytes, 70.0. 4. S2 Photoinitiators and UV absorbers, 62.1. 5. S1 Dyes, pigments and OLED, 55.8.

### Attack S3 first, and run S5 beside it

**Why S3.** It has the deepest evidence: 31 of 33 Indian accounts researched, 28 with an evidenced problem, 24 with a company-stated or patent-evidenced one, 25 with disclosed R&D, 31 with a named owner, 19 with a trusted-node link. It has the highest problem density (1.59 strict problems per researched account, against 1.09 for S5). Its counted base market is INR 1.63 crore, within 7% of S5's 1.76. Its decisive property is barriers and stability, where double hybrids reach 1.23 kcal/mol against a 1.36 bar for hydrolysis and photolysis steps (accuracy-per-property.md s.3.2). Soil and metabolic degradation involves enzymes and matrices, so sell the hydrolysis and photolysis steps, not the whole environmental fate.

**Why not yet S5 as number one.** S5 has the best decision-grade fit, the best price realism (19 of 24 Indian accounts with R&D clear the cap) and the largest R&D pool, and the strategy dossier picks nitrosamine and impurity risk as the first problem because a regulator accepts computation. But only 33 of 61 counted S5 accounts are researched (1 of 10 MNC), and it has fewer evidenced problems per account. The two segments are 3.6 points apart. The order flips to S5 first if the fit weight goes above about 0.33 (S5 first at 0.40, S3 first at 0.10 and at equal weights). In plain words: S3 wins on how much we know and how reachable it is; S5 wins on whether we can hit the number.

**What to do.**
- Wave 1: S3, Indian accounts. Open with the blind test on 10-20 compounds the account has already measured, sized at INR 10-50 lakh for the paid follow-on. Start with the 24 accounts that have a company-stated or patent-evidenced problem (31 of the 33 researched accounts also have a named person), and use the 19 trusted-node links (ICT Mumbai, CSIR-NCL, IICT, IIT) for introductions.
- In parallel: the S5 nitrosamine blind retrospective test from the strategy dossier. It needs no lab, takes about 90 days and is the strongest accuracy proof for the public scoreboard.
- Finish researching S5 (28 unresearched accounts, 9 of them MNC) before claiming its size.
- Hold S4, S2, S1. S4 is small and the fit is marginal (relative oxidation potentials only). S2 is small, and only 1 of its 4 Indian accounts with R&D figures clears the price cap (three disclose about INR 12.5 crore between them in FY2025-26, a fourth INR 1,044 million, per `segment-summary.csv`). S1 is third by size but last by score: excited-state accuracy is triage-level against experiment (about 0.55-0.60 eV), 17 of 21 researched Indian accounts show no computational-chemistry signal, and only 4 of 10 with R&D clear the price cap.

## 9. UNSOURCED assumptions

All sit in `Assumptions` with a justification. None has a measured source.

- p_buy, Indian accounts: 5% / 15% / 30%.
- p_buy, MNC centres: 3% / 10% / 20%.
- Engagements per buying account per year: 0.5 / 1 / 2.
- Base price per engagement, Indian: INR 22.4 lakh (geometric mean). The 10-50 lakh range is a dossier judgement (india-sector.md s.9), not transaction data.
- Base price per engagement, MNC: USD 100K. The USD 50K-500K band is [UNVERIFIED] in the dossier; USAspending task orders (USD 138K-997K) are US federal, not Indian buyers.
- External-services share of R&D, 5% / 10% / 20% [UNVERIFIED] for India (derived from a pharma planning model).
- Addressable share of external spend: 2% / 5% / 10%.
- In-segment share of DSIR keyword-matched firms: 30% / 50% / 70%.
- Minimum researched accounts to trust a segment rate: 5.
- Priority weights (six), in_house weight 0.5, R&D cap 2%.
- Decision-grade fit scores for the five segments.

## 10. Gaps and limits

- The counted market is a sample. Group A has 104 named in-segment accounts, 69 of them researched (70 researched Indian accounts in total; the 70th, Sharda Cropchem, has no segment left after its evidence was refuted, which is also why 140 accounts are 139 unique segment-counted accounts); group B has 35, 7 researched.
- Problem evidence for many accounts is inferred from product or process lists (the QA report flags this); the strict definition in the Low scenario removes those.
- R&D figures mix standalone and consolidated bases and include capex for some accounts; two are FY2024-25.
- DSIR directory was read from a mirror (IIIT Design and Manufacturing Kancheepuram admissions site) of the DSIR publication dated 30 August 2024; the DSIR site itself was blocked to automated access in the database build.
- FX: USD/INR 94.75, EUR/INR 105.9155, JPY/INR 0.59859, all dated 2026-11-03 from https://api.frankfurter.dev/v1/latest?from=USD&to=INR,EUR,JPY (and the EUR and JPY base calls). Earlier dossiers use 88 (india-sector.md, property-targets.md) and 95.56; both are used as the low and high FX scenarios.
- Workbook recalculated headlessly with LibreOffice: 893 formulas, no #REF!, #NAME?, #DIV/0! or #VALUE! errors; formulas are kept and cached values are present.

## Sources

- Target-account database, `target-accounts.csv`, `target-accounts-problems.csv`, `target-accounts-people.csv`, `segment-summary.csv`, `qa-report.md`, `target-accounts.xlsx`, as of 2026-11-03.
- DSIR, Directory of Recognised In-house R&D Units, as on 31.07.2024: https://admissions.iiitdm.ac.in/phd_2502/pdf/R&D_Directory.pdf
- Department of Pharmaceuticals, Annual Report 2025-26: https://pharma-dept.gov.in/sites/default/files/Annual%20Report%202025-26_0.pdf
- Frankfurter FX API: https://api.frankfurter.dev/v1/latest?from=USD&to=INR,EUR,JPY
- Repository dossiers: industry/rnd-economics.md (s.3.3, 4.3, 6.1, 6.2, 9), industry/india-sector.md (s.0, 6, 9), synthesis/03-strategic-position.md (s.3, 5), capability/accuracy-per-property.md (s.3.2, 3.5, 3.7, 6, 7), capability/property-targets.md (T-03, T-04, s.4).


## 11. Red-team review (2026-11-03): open issues

Two independent reviewers read this write-up, the workbook (formulas and values) and the database. One attacked assumptions and spot-checked 16 database rows against their cited sources (R&D figures for Sun Pharma, Dr. Reddy's, Lupin, UPL, Alembic, PI, Hikal, Divi's, Coromandel, Atul, Sumitomo Chemical and Aarti; named people at Aarti, UPL and Divi's; problem quotes for Coromandel, Alembic, Dr. Reddy's and Aarti) and found no value or quote errors. The other recomputed every Model quantity from scratch in Python and found only low-severity mismatches. **None of the fixes below has been applied yet.**

| # | Severity | Issue | Fix |
|---|---|---|---|
| 1 | High | `p_problem` (Base) is the share of researched accounts with any evidenced problem. 83 of 198 problem rows (42%) are inferred from a product list or a regulation, and many "stated" rows are formulation, process-engineering or QC items our methods cannot decide. The rate is then applied to the 63 discovery-only memberships, and High equals Base, so this driver is never stress-tested | Define a problem as a failure or bottleneck in the company's own words or a patent Background, on a barrier, excited-state or stability property. Drop the inferred and formulation rows. Research a random sample of about 15 unresearched accounts and report the rate with a confidence interval. Label the 63 discovery-only memberships as imputed |
| 2 | High | The segment ranking is partly circular: evidence depth, problem density, reachability and readiness are all computed per researched account, so the most-researched segment (S3, 31 of 33 Indian accounts) wins. 73 of 77 researched accounts cite exhausted search budget or credits in `gaps`, and 49 of 50 `none_found` computational-chemistry results carry such a note, so "no signal" is mostly "not found with the budget used" | Rank on an equal-effort sample, or use evidence, reach and readiness only to sequence outreach. Treat S3 and S5 as co-first-wave. Label `none_found` as [UNVERIFIED - search limited] |
| 3 | High | The three drivers that set the answer (p_buy 5/15/30%, engagements per year 0.5/1/2, price INR 10/22.4/50 lakh) are unsourced, and the 10-50 lakh figure is a pricing remark, not willingness-to-pay evidence. The full price is applied to every account although 17 of 46 Indian accounts with R&D data fail the model's own 2%-of-R&D cap. There is no adoption ramp | Price each account at min(base price, 2% of its R&D). Add a year-1/2/3 ramp and call the steady state "year-5 potential". Replace p_buy with a funnel (blind-test acceptance x paid conversion x repeat) and fill it from 10-15 real buyer conversations before quoting a headline |
| 4 | High | Group B is 45% of the base total and 65% of High on the weakest evidence. 28 of 35 MNC accounts are discovery-only with no evidenced India R&D site. Of the 7 researched, Merck KGaA has no India site and Bayer's is a formulation lab in a separate entity. The 67% pooled rate is imputed over an observed 0 of 1 for S5-B, and the USD 100K base price is 4.2x the Indian price with p_buy cut only from 15% to 10% | Take group B out of the headline and show it as option value. Count an MNC only when an India R&D site is evidenced. Price an India centre at its local discretionary budget. Never impute a pooled rate over an observed zero |
| 5 | Medium | Double counting: 176 memberships for 139 accounts, each assumed to buy an engagement per year. The each-company-once row divides by an average overlap factor, and the write-up carries three different Indian once-each figures (2.95, 2.39 and 3.13 crore) | Dedupe at account level in the Model and lead with that number; reconcile or delete the extras |
| 6 | Medium | The top-down pool (INR 14,485 crore) is mostly consolidated global R&D of large pharma groups (six firms are 86%) and mixes capex with revenue spend and standalone with consolidated. About 17% rests on figures the verifier could not open (Zydus 2,273 crore, SRF 165 crore) | Rebuild on India-domiciled, opex-only, standalone R&D, or relabel as "global R&D of Indian-listed groups". Replace Zydus and SRF with exchange-archive filings |
| 7 | Medium | The universe estimate is not reproducible: the parsing script was not delivered, an independent parse of the same DSIR directory gives about 457 rather than 534, keywords such as "laborator" and "healthcare" over-match, MNC subsidiaries are included, many recognitions have lapsed, and per-segment keyword counts (dye 7, agro 37) fall below the counted accounts (31, 33) | Ship the script and the matched names, exclude MNC parents and lapsed recognitions, use per-segment universes (S5 from PLI and CDMO lists) |
| 8 | Medium | Patent evidence was effectively not obtained: `patents_by_segment_2016_2026` is null for all 77 researched accounts. Only 18 problem rows come from patents, 12 of them unverifiable or unchecked, yet "strict" leans on that label | Say so in section 3 and section 9. Restrict "strict" to verifier-confirmed rows. Obtain counts for S2 and S4 first |
| 9 | Medium | "Named owner" is overstated: any listed person counts, and `owns` is blank in 90 of 227 people rows. Rows include a CIO, quality heads and a seed-research head. 17 of 36 trusted-node links are an alumnus in a leadership bio, not an introduction path | Count an owner only for R&D, technology or process heads whose `owns` names the problem. Separate active collaboration from alumnus-only links |
| 10 | Medium | Loose segment tags: Anupam Rasayan, Hikal and Nocil sit in S2; Eurofins (a testing lab), Thermo Fisher and Dai Nippon Printing are counted among MNC rows | Re-review tags, drop non-buyers, tag primary versus secondary and count primary only |
| 11 | Medium | The fit scores (S5 0.75, S2 0.60, S3 0.55, S1 0.50, S4 0.40) are unsourced judgement and drive the S3/S5 order. The S3 claim cites benchmark barrier-height sets, not agrochemical hydrolysis or photolysis in water or soil | Tag the scores [UNVERIFIED judgement] and show the ranking across a 0.1-0.5 fit weight. Validate with a blind test on about 10 agrochemical hydrolysis rate constants before asserting S3 is decision-grade |
| 12 | Low | Write-up versus sheet: USD figures in the Low and High columns use the scenario FX (88, 95.56), not 94.75 (corrected in the table above); the sensitivity table omits p_problem High; the S2 problem-density input counts one Artience row whose account is not in S2 (S2 score 62.1 would be about 61.0, rank unchanged); NATCO and Sudarshan stated R&D percentages do not match their own R&D and revenue values (basis mix); Sumitomo Chemical India discloses INR 14.4 crore of India R&D that the top-down leaves out | Apply the small corrections in the workbook |

The reviewers' one-line verdict on the data: arithmetic consistent, inputs and interpretation are the weakness. The first rewrite should be: lead with a deduped, Indian-only, capped-price number as a beachhead of low single-digit crore per year, show group B separately, and report `p_problem` with a confidence interval from a random sample.
