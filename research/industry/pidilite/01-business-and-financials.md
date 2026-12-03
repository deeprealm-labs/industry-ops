# Pidilite Industries: business and financials

Stream: business and financials. Recorded 2026-12-03 (data as of the Q2 FY2026-27 results, published 2026-10-28).
Companion data: `data/financials.csv`, `data/segments.csv`, `data/group-entities.csv` (same directory as this file).

## Conventions

- **Currency and units.** Figures are in INR crore (1 crore = 10 million INR) unless stated. VAM prices are in USD per tonne, as stated by management on earnings calls.
- **Periods.** Indian fiscal years end 31 March. "FY26" means FY2025-26 (1 Apr 2025 to 31 Mar 2026). Q2 FY27 is Jul to Sep 2026.
- **Bases.** "Standalone" means Pidilite Industries Ltd alone, which is about 92% of group revenue (derived). "Consolidated" means the group: 34 subsidiaries, 7 associates and 1 JV per the Q4 FY26 results (`q4-fy26-results.txt` L1224).
- **Labels.** **[AR]** marks a verbatim quote from Pidilite's own filings. *(derived)* marks my own arithmetic. `[UNVERIFIED]` marks a claim with no source found. Third-party reporting is labelled as such.
- **Local sources.** File references such as `ar-2025-26-full.txt` L1234 point to text extracted with `pdftotext -layout` into `sources/text/`. Line numbers refer to those text files.
- **EBITDA definition.** Pidilite defines EBITDA as **[AR]** "Profit before tax and exceptional items (PBT) + finance cost + Depreciation - other income" (`ar-2025-26-full.txt` L1138). Derived consolidated EBITDA here starts from profit *before* the share of associates/JV, so it differs slightly from the literal definition (FY26: ₹3,519.00 cr as computed vs ₹3,516.63 cr if the −₹2.37 cr associate share is included; `q4-fy26-results.txt` L948-952) *(derived; fact-check note 2026-12-02)*.

---

## 1. Summary

1. **This is a consumer brand company that makes its own chemistry.** FY26 consolidated revenue was ₹14,600.83 cr (+11.1%) and PAT was ₹2,470.72 cr. About 79% of consolidated segment revenue is Consumer & Bazaar *(derived)*, sold through roughly 9,000 dealers and distributors. Advertising (₹561 cr) is **4.8×** R&D (₹117 cr) at the standalone level *(derived)*.
2. **Raw materials set the margin.** Consolidated gross margin fell from 53.7% (FY21) to 42.7% (FY23) when VAM reached $2,250 to $2,420/t. It recovered to 55.6% in FY26, when VAM was about $830 to $925/t *(derived)*. In Q2 FY27, VAM consumption cost $1,630/t ("nearly double" year on year) and standalone gross margin fell **720 bps** year on year. The CFO said so on the 2026-10-29 call. Input-cost exposure is management's most pressing problem today.
3. **Management has said it will not backward-integrate into VAM.** The MD said on 2026-10-29: "from a pricing point of view, we see no advantage". India "does not have natural advantage on either ethylene or acetic acid". Pidilite rides commodity cycles through procurement, inventory cover and pricing. It sold the VAM business it once had (§6.3).
4. **Construction chemicals are the growth engine.** Construction & Paint Chemicals (Dr. Fixit, Roff and others) were 22.6% of standalone sales in FY26, up from 19.3% in FY23. They grew 20.3% in FY26. The B2B line "Industrial Resins, Construction Chemicals (Projects)" grew 18.9%. Pigments declined 8.1%.
5. **Several newer categories rely on foreign partners' technology**, although the company itself says **[AR]** "Most of the products have been developed through strong in-house R&D" (`concall-press-release-q2fy27.txt` L165). It has JVs with Litokol (Italy, epoxy grouts), Tenax (Italy, stone care), Grupo Puma (Spain, mortars, renders and C2 tile adhesives), and ICA/Italcoats (Italy, wood finishes). With Jowat (Germany) it distributes and, per its website, manufactures in India hot-melt adhesives co-branded "FevicolJowat". Araldite came with the 2020 Huntsman India acquisition (₹2,196 cr). Polyurethane sealant and adhesive technology was imported in FY24 and absorbed in FY25 and FY26 (§6.4).
6. **R&D is small relative to the business.** Standalone R&D was ₹117.41 cr in FY26, or **0.87% of revenue** *(derived)*. That spend covers 5 R&D centres in India and 1 in Singapore (presentation count). Pidilite's website splits the Indian five as three Pidilite centres plus two subsidiary centres, ICA at Baroda and Grupo Puma at Kishangarh (pidilite.com/about, fetched 2026-12-03; the 3 + 2 = 5 reconciliation is *derived*). A computational chemistry service would have to justify itself against that budget. It cannot be priced as a share of revenue.

---

## 2. Company snapshot (company-stated)

| Item | Value | Source |
|---|---|---|
| Founded / listed | Brand since 1959. CIN L24100MH1969PLC014336. NSE PIDILITIND, BSE 500331 | `concall-presentation-q2fy27.txt` L650s; `q4-fy26-results.txt` header |
| Leadership (FY26 AR) | M B Parekh (Executive Chairman), A N Parekh (Executive Vice Chairman), Sudhanshu Vats (MD), Kavinder Singh (Joint MD), Sandeep Batra (ED Finance & CFO), Swaminathan K (Director, Operations, from 2025-08-01) | `ar-2025-26-full.txt` L596-611 |
| Chief R&D Officer (KMP list) | Shri Anubhav Saxena | `ar-2025-26-full.txt` ~L4080, ~L12437 (anchors given in the task brief, not re-checked in this stream) |
| Plants | 32 plants, 29 co-makers, 6 international set-ups (Thailand, Dubai, Egypt, Bangladesh, Sri Lanka, Kenya), 45 warehouses (Q2 FY27). BRSR: 33 national plants and 9 offices | `concall-presentation-q2fy27.txt` L672-692; `ar-2025-26-full.txt` L4262-4265 |
| R&D centres | 5 in India, 1 in Singapore. Website: "three fully equipped Pidilite R&D centres in India" plus "two Pidilite Subsidiary R&D centres in Baroda (R&D ICA) and Kishangarh (R&D Groupopuma)" | `concall-presentation-q2fy27.txt` L675-683; https://pidilite.com/about (fetched 2026-12-03) |
| Reach | "80+" countries (presentation). BRSR: 74 countries and 36 states/UTs | presentation L672; `ar-2025-26-full.txt` L4268-4270 |
| Employees (standalone) | 8,835 on rolls at 2026-03-31 (8,153 a year earlier). Presentation: "9000+" | `ar-2025-26-full.txt` L1647; `ar-2024-25-full.txt` L2752; presentation L715 |
| Products and SKUs | 850+ products, 6,200+ SKUs | presentation L715 |
| Brands named | Fevicol, M-Seal, Fevikwik, Fevistik, Roff, Dr. Fixit, Fevicryl, Araldite, Araldite Karpenter, Araseal, Haisha (paints) | `concall-press-release-q2fy27.txt` L158-164; presentation L653-657. Haisha is not in either; it is named on earnings calls (e.g. `concall-transcript-q2fy26.txt`) and in `news-concall-q4-fy23-transcript.txt` L176 |
| Market cap | ₹1,30,859 cr at 2026-03-31 | `ar-2025-26-full.txt` L1719 |
| Debt | No borrowings. CRISIL ratings AAA (long term) and A1+ (short term) | `ar-2025-26-full.txt` L1847, L12976 |
| Promoter holding | 69.19% (Sep 2026, third-party: screener.in) | https://www.screener.in/company/PIDILITIND/consolidated/ |

Pidilite's own description says the business is built on its own chemistry. Its standard press-release text reads **[AR]** "Most of the products have been developed through strong in-house R&D" (`concall-press-release-q2fy27.txt`, About Pidilite).

---

## 3. Financial history

### 3.1 Consolidated, FY20 to FY26 (audited)

| FY | Revenue from ops | YoY | Gross margin *(derived)* | EBITDA *(derived)* | EBITDA % | PAT (incl. NCI) | Source |
|---|---|---|---|---|---|---|---|
| 2019-20 | 7,294.47 | | 53.4% | 1,576.02 | 21.6% | 1,122.05 | `rnd-ar-2020-21.txt` L6398 |
| 2020-21 | 7,292.71 | 0.0% | 53.7% | 1,680.62 | 23.0% | 1,126.13 | `rnd-ar-2021-22.txt` L6663 |
| 2021-22 | 9,920.96 | 36.0% | 45.1% | 1,847.29 | 18.6% | 1,206.76 | `rnd-ar-2022-23.txt` L12150 |
| 2022-23 | 11,799.10 | 18.9% | 42.7% | 1,984.37 | 16.8% | 1,288.87 | `rnd-ar-2022-23.txt` L12150 |
| 2023-24 | 12,382.99 | 4.9% | 51.6% | 2,707.27 | 21.9% | 1,747.42 | `ar-2024-25-full.txt` L9063 |
| 2024-25 | 13,140.31 | 6.1% | 54.4% | 3,012.51 | 22.9% | 2,096.17 | `ar-2024-25-full.txt` L9063 |
| 2025-26 | 14,600.83 | 11.1% | 55.6% | 3,519.00 | 24.1% | 2,470.72 | `q4-fy26-results.txt` L933 |

- *(derived)* Gross margin = 1 − (materials consumed + purchases of stock-in-trade + change in inventories) / revenue from operations.
- FY26 PAT attributable to shareholders was ₹2,448.92 cr (`q4-fy26-results.txt` L958). Diluted EPS was ₹24.01 after the 1:1 bonus issue (L976).
- Company-stated FY26 growth: **[AR]** "Consolidated Net Sales grew by 11.1%", EBITDA before non-operating income "grew by 16.9%", PAT (excluding exceptional items) "grew by 17.1%" (`ar-2025-26-full.txt` L1337-1370). My derived EBITDA growth is 16.8%. The 0.1 point difference is probably rounding or an FX item.
- FY22 is a step change. Huntsman's Indian subsidiary (Araldite, Araldite Karpenter, Araseal) was acquired on 2020-11-03 for ₹2,196.46 cr cash (`rnd-ar-2020-21.txt` L1089-1093, L5376). FY22 was the first full year. The FY22 to FY23 margin collapse coincides with VAM at $2,250 to $2,420/t (§4.1). Separating price, volume and acquisition effects is my interpretation and is not disclosed.
- Third party: screener.in reports consolidated sales back to FY2015 (₹4,844 cr) and OPM figures close to my derived EBITDA. It is not used as primary evidence.

### 3.2 Standalone, FY24 to FY26 (audited)

| FY | Revenue from ops | YoY | Gross margin *(derived)* | EBITDA *(derived)* | EBITDA % | PAT | Source |
|---|---|---|---|---|---|---|---|
| 2023-24 | 11,166.97 | | 51.5% | 2,549.68 | 22.8% | 1,799.47 | `ar-2024-25-full.txt` L5118 |
| 2024-25 | 12,072.70 | 8.1% | 54.0% | 2,834.83 | 23.5% | 2,073.83 | `q4-fy26-results.txt` L247 |
| 2025-26 | 13,487.59 | 11.7% | 54.9% | 3,300.38 | 24.5% | 2,384.30 | `q4-fy26-results.txt` L247 |

My derived EBITDA matches the AR's KPI chart: ₹3,300 cr (FY26), ₹2,835 cr (FY25) and ₹2,550 cr (FY24) (`ar-2025-26-full.txt` L1088-1095). The AR's "Net Sales" KPI is slightly below revenue from operations: ₹13,437 cr in FY26, ₹12,023 cr in FY25 and ₹11,118 cr in FY24.

### 3.3 Standalone, ten years (AR table, ₹ cr)

| FY | 16-17 | 17-18 | 18-19 | 19-20 | 20-21 | 21-22^ | 22-23 | 23-24 | 24-25 | 25-26 | CAGR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sales + other income | 5,409 | 5,627 | 6,285 | 6,484 | 6,290 | 8,936 | 10,660 | 11,333 | 12,367 | 13,766 | 10.9% |
| Operating profit | 1,339 | 1,430 | 1,490 | 1,637 | 1,623 | 1,826 | 1,940 | 2,717 | 3,133 | 3,585 | 11.6% |
| PAT | 774 | 955 | 979 | 1,102 | 1,081 | 1,191 | 1,257 | 1,799 | 2,074 | 2,384 | 13.3% |

Source: `ar-2025-26-full.txt` L1792-1831. ^FY22 is restated for the merger of Pidilite Adhesives Pvt Ltd (the former Huntsman entity) and Cipy Polyurethanes Pvt Ltd into the parent, effective 2022-04-01 (`rnd-ar-2022-23.txt` L1248-1256). FY2015-16 sales and other income were ₹5,134 cr (`ar-2024-25-full.txt` L1154).

### 3.4 Current year: FY27 to date (company press releases)

| ₹ cr | Q1 FY27 | Q2 FY27 | H1 FY27 | H1 YoY |
|---|---|---|---|---|
| Consolidated net sales | 4,541 (+21.3%) | 4,285 (+21.1%) | 8,826 | +21.2% |
| Consolidated EBITDA (margin) | 1,194 (26.3%) | 878 (20.5%) | 2,071 (23.5%) | +15.6% |
| Consolidated PAT | 884 (+30.3%) | 626 (+7.1%) | 1,510 | +19.6% |
| Standalone net sales | 4,237 (+22.2%) | 3,982 (+21.7%) | 8,219 | +22.0% |
| Standalone UVG (underlying volume growth) | 11.3% | 10.7% | 11.0% | |
| Standalone gross margin | 52.5% (−90 bps) | −720 bps YoY (CFO on call) | | |

Sources: `concall-press-release-q1fy27.txt` L64-91 (released 2026-08-04); `concall-press-release-q2fy27.txt` L66-95 (released 2026-10-28); `concall-transcript-q2fy27.txt` L118-120.

- About half of the 21% revenue growth comes from price. UVG was 11% *(derived)*. Management says **[AR]** "Price increases were taken across all categories to offset the increase in input costs" (Q1 FY27 press release L72-73).
- Consolidated material cost was 51.6% of net sales in Q2 FY27, against 45.1% in Q2 FY26. The figures are ₹2,211 / 4,285 and ₹1,598 / 3,540 cr (`concall-presentation-q2fy27.txt` L455) *(derived)*.
- MD statement, 2026-10-28: **[AR]** "Despite very high material inflation, amidst unprecedented volatility and uncertainty, we delivered steady margins in H1 FY27" (`concall-press-release-q2fy27.txt`).
- Guidance on the 2026-10-29 call: double-digit UVG and an EBITDA "corridor of 20% to 24%" (`concall-transcript-q2fy27.txt` L251, L814). Pidilite had priced up in Q1, then "rebated" prices as VAM cooled early in Q2; when VAM rose again it took "one round of price on our 2 big brands, Fevicol and Dr. Fixit on October 1" and "may follow up with another round" (L232-239, L265-267).

---

## 4. Raw materials and input costs

### 4.1 VAM is the biggest single input, but most of the basket is something else

- **[AR]** CFO, Q2 FY26 call: "VAM, which is Vinyl Acetate Monomer, which is our single biggest raw material" (`concall-transcript-q2fy26.txt` L121).
- **[AR]** CFO, Q4 FY26 call: "if you look at FY '25-26, VAM would be under 10% of our raw material consumption for the company. This year, it would be a different story" (`concall-transcript-q4fy26.txt` L927).
- Cross-check *(derived)*: the standalone company bought ₹558.39 cr of goods from its associate Vinyl Chemicals (India) Ltd, which mainly trades VAM. That is 10.8% of the ₹5,170.23 cr of standalone raw-material purchases in FY26 (`ar-2025-26-full.txt` L10599, L9953). The two figures are broadly consistent but not on the same basis: management's figure is VAM's share of consumption, while 10.8% is all goods bought from VCIL as a share of RM purchases. That VCIL sells mainly VAM rests on third-party summaries (§6.3).
- **[AR]** "Certain key raw materials and packing materials used by the Company are derivatives of commodities such as crude oil, paper, aluminium, etc. ... The Company does not undertake commodity hedging activities" (`ar-2025-26-full.txt` L12984-12990).
- The rest of the basket (about 90%) is not itemised in any filing read. On 2026-10-29 the MD said "there is raw material inflation in many other raw materials of Pidilite. Some of them have reasonable crude linkage" (`concall-transcript-q2fy27.txt` L166-168). The specific inputs (polymers, solvents, isocyanates, epoxy resins, cement and fillers, pigments intermediates, packaging) are `[UNVERIFIED]` for Pidilite.

**VAM consumption cost per quarter, as stated by management (USD per tonne)**

| Quarter | VAM $/t | Call date | Source line |
|---|---|---|---|
| Q1 FY23 | 2,250 | 2023-08-11 (as comparator) | `news-concall-q1-fy24-transcript.txt` L184 |
| Q4 FY22 | 2,420 | 2023-05-09 (as comparator) | `news-concall-q4-fy23-transcript.txt` L173 |
| Q4 FY23 | ~1,300 | 2023-05-09 | same |
| Q1 FY24 | 1,150 | 2023-08-11 | `news-concall-q1-fy24-transcript.txt` L184 |
| Q4 FY24 | 925 | 2024-05-08 | `concall-transcript-q4fy24.txt` L116 |
| Q1 FY25 | 1,022 | 2024-08-08 | `concall-transcript-q1fy25.txt` L120 |
| Q2 FY25 | ~980 | 2024-10-24 | `concall-transcript-q2fy25.txt` L118 |
| Q3 FY25 | ~884 | 2025-01-23 | `concall-transcript-q3fy25.txt` L111 |
| Q4 FY25 | ~880 | 2025-05-09 | `concall-transcript-q4fy25.txt` L123 |
| Q1 FY26 | 924 | 2026-08-05 (as comparator) | `concall-transcript-q1fy27.txt` L123 |
| Q2 FY26 | 883 | 2025-10-31 | `concall-transcript-q2fy26.txt` L122 |
| Q3 FY26 | ~830 | 2026-02-04 | `concall-transcript-q3fy26.txt` L146 |
| Q4 FY26 | ~840 | 2026-05-08 | `concall-transcript-q4fy26.txt` L1103 |
| Q1 FY27 | 1,370 | 2026-08-05 | `concall-transcript-q1fy27.txt` L123 |
| Q2 FY27 | 1,630 | 2026-10-29 | `concall-transcript-q2fy27.txt` L114 |

After the West Asia conflict, the MD said VAM "shot up to almost $2,000, if I am not mistaken", cooled to "about $1,000" early in Q2 FY27, then rose again (`concall-transcript-q2fy27.txt` L189-211). A Saudi Arabian supply source was disrupted, and Pidilite is exploring sources in China (`concall-transcript-q4fy26.txt` L1116-1122). Pidilite **[AR]** "carr[ies] much higher than normal covers" of VAM inventory (L477).

### 4.2 Management's position on backward integration

On 2026-10-29, the MD responded to a competitor commissioning PVA/VAM capacity (the analyst described it as "the largest paint company"; `concall-transcript-q1fy27.txt` L171). Excerpts follow, with `concall-transcript-q2fy27.txt` L869-907 as the source:

> "we have evaluated VAM ourselves or with one of our large international partners multiple times ... the minimum size for VAM ... this is a scale product ... having a suboptimal size may not help you from pricing in the long term."
> "from a pricing point of view, we see no advantage ... India does not have natural advantage on either ethylene or acetic acid."
> "Many branded players across the world in most categories are not fully backward integrated. They run their businesses very well by procuring well and managing the cycles."

On 2026-08-05 the MD said Pidilite had "detailed conversation with some of our large partners and vendor suppliers" (`concall-transcript-q1fy27.txt` L196-203).

### 4.3 Procurement structure and risk (FY26 BRSR and Board report)

- 20% of purchases go through trading houses (28% in FY25). There are 206 trading houses, and the top 10 account for 74% (`ar-2025-26-full.txt` L4870-4876).
- Related-party purchases were 9.73% of total purchases (L4897), mostly from VCIL.
- Stated risk **[AR]**: "single-source or dominant material supplier which can cause disruption". Mitigation **[AR]**: "the Company has identified alternate raw materials or alternate sources of supply, including supply from different geography or an alternative formulation" (`ar-2025-26-full.txt` L2428-2440).
- Foreign exchange used was ₹1,450.69 cr and earned ₹839.68 cr in FY26 (L3929-3931). The company is a net importer.

---

## 5. Segments and categories

### 5.1 The two reporting segments

**[AR]** C&B "covers sale of products mainly to end consumers which are retail users such as carpenters, painters, plumbers, mechanics, households, students, offices". B2B covers "large business users", including "adhesives, synthetic resins, organic pigments, pigment preparations, construction chemicals (projects), surfactants". "Others" mainly covers raw-material sales and, at consolidated level, the NBFC (`q4-fy26-results.txt` L333-339, L1029-1032).

**Consolidated segment results (₹ cr, gross of inter-segment)**

| FY | C&B revenue | C&B EBIT | C&B margin* | B2B revenue | B2B EBIT | B2B margin* | Source |
|---|---|---|---|---|---|---|---|
| 2023-24 | 9,957.63 | 2,716.60 | 27.3% | 2,638.56 | 319.26 | 12.1% | `ar-2024-25-full.txt` L11222 |
| 2024-25 | 10,391.53 | 2,979.18 | 28.7% | 2,995.21 | 489.21 | 16.3% | `ar-2025-26-full.txt` L16987 |
| 2025-26 | 11,573.75 | 3,546.30 | 30.6% | 3,211.10 | 529.31 | 16.5% | same |

**Standalone segment results (₹ cr)**

| FY | C&B revenue | C&B EBIT | C&B margin* | B2B revenue | B2B EBIT | B2B margin* | Source |
|---|---|---|---|---|---|---|---|
| 2023-24 | 9,062.61 | 2,631.83 | 29.0% | 2,256.49 | 301.30 | 13.4% | `ar-2024-25-full.txt` L6746 |
| 2024-25 | 9,655.92 | 2,869.82 | 29.7% | 2,590.05 | 459.92 | 17.8% | `ar-2025-26-full.txt` L10269 |
| 2025-26 | 10,836.94 | 3,381.96 | 31.2% | 2,800.39 | 512.82 | 18.3% | same |

\*Margin = segment result / gross segment revenue *(derived)*.

- C&B earns about 6.7× the EBIT of B2B *(derived)*. B2B carries about 200 cr of inter-segment sales a year (₹200.74 cr in FY26), so some of its output feeds C&B products.
- **Filing error to note.** The FY26 standalone segment note's "Net Revenue" row shows C&B at 10,844.27 and B2B at 3,001.13. These add the inter-segment amounts instead of subtracting them, and the row does not sum to the ₹13,487.59 cr total. The correct net figures are C&B ₹10,829.61 cr and B2B ₹2,599.65 cr *(derived)*.
- Segment growth in the MD&A (C&B +12.0%, B2B +9.4%) is measured on "sales". It differs slightly from the derived gross-segment growth (C&B +12.2%, B2B +8.1%).

### 5.2 Product categories (standalone, % of company sales)

| Category | FY23 share (growth) | FY24 | FY25 | FY26 | FY26 value, ≈₹ cr *(derived)* |
|---|---|---|---|---|---|
| **C&B total** | 81.1% (+22.0%) | 82.5% (+11.7%) | 81.2% (+6.9%) | 81.6% (+12.0%) | |
| Adhesives & Sealants (incl. tapes) | 55.7% (+20.2%) | 55.5% (+9.4%) | 53.2% (+5.0%) | 53.4% (+9.4%) | ~7,175 |
| Construction & Paint Chemicals | 19.3% (+24.0%) | 21.0% (+19.5%) | 22.2% (+13.9%) | 22.6% (+20.3%) | ~3,037 |
| Art & Craft Materials etc. | 6.1% | 6.0% (+8.2%) | 5.8% (−0.2%) | 5.6% (+7.4%) | ~752 |
| **B2B total** | 18.0% (+11.8%) | 17.0% (+3.5%) | 18.4% (+16.1%) | 18.0% (+9.4%) | |
| Industrial Adhesives (packaging, footwear, cigarette, automotive, joinery) | 5.8% (+12.5%) | 5.2% (−1.7%) | 5.1% (+7.4%) | 4.9% (+6.6%) | ~658 |
| Industrial Resins, Construction Chemicals (Projects) etc. | 7.8% (+24.4%) | 8.4% (+17.3%) | 9.2% (+16.7%) | 9.7% (+18.9%) | ~1,303 |
| Pigments & Preparations | 4.4% | 3.4% (−14.2%) | 4.1% (+27.4%) | 3.4% (−8.1%) | ~457 |
| Others (raw-material sales) | | | | 0.4% | |

Sources: `ar-2025-26-full.txt` L1478-1546; `ar-2024-25-full.txt` L957-994; `rnd-ar-2023-24.txt` L743-778; `rnd-ar-2022-23.txt` L1273-1309. The ₹ values apply the shares to the FY26 net-sales KPI of ₹13,437 cr and are approximate.

- The BRSR gives a cross-cut by industrial activity code. 58.3% of turnover is "Manufacture of adhesives and sealants including rubber-based glues, industrial adhesives, consumer adhesives" (NIC 20295). 35.7% is "Manufacture of Pigments and preparations, paint chemicals, industrial resins etc." (NIC 20297) (`ar-2025-26-full.txt` L4250-4257).
- The company groups brands into **Core** (mature; growth 1-2× GDP), **Growth** (2-4× GDP) and **Pioneer** ("100 Crores revenue in 3 years") (`concall-presentation-q2fy27.txt` L566-580). In May 2025 the MD said he wanted "an equilibrium at about 50:50 (in terms of revenue share) with our core and growth portfolios". This was reported by Angel One and Financial Express (third party, §Sources).
- **Paints (Haisha)** is a small venture. On 2026-05-08 the MD said the "Rurban" business (rural and very small towns) was "doing okay", but that for "slightly bigger towns, what we call internally small town India", the business-model tweak and Pidilite's "right to win" were "still work in progress". The brand was in the 5 southern states and has gone into West Bengal and Bihar (`concall-transcript-q4fy26.txt` L533-548). Revenue is not disclosed.
- **Recent launches** named on the Q2 FY27 call and in third-party summaries: Fevicol "Multi Lock and X-Per" (piloted; "going national in November" 2026), UnoFin (a plaster product from the Grupo Puma JV), NioPro (premium tile adhesive with Grupo Puma, "going beyond 1 plant to 4 plants", Q1 FY27 call L446-447), Araldite "White X" and "Wud X" (spelling as in the transcript; official brand spelling `[UNVERIFIED]`) for premium wood and stone, Dr. Fixit Wonderproof, M-Seal Advance (pilot; "low on VOC and solvents"), and Stainoff (`concall-transcript-q2fy27.txt` L341-368, L921-945; `concall-transcript-q1fy27.txt` L444-450).

---

## 6. Group structure: subsidiaries, JVs, associates

The full table, with FY26 turnover, PAT, net assets and sources per entity, is in `data/group-entities.csv` (42 rows). Holdings below are at 2026-03-31 (`ar-2025-26-full.txt` L17898-17948). Turnover and PAT come from Form AOC-1 (L18695-18760). Net assets come from the Schedule III table (L18333-18400). All figures are ₹ cr.

### 6.1 Domestic subsidiaries (15 including 1 partnership firm)

| Entity | Holding | Business (source) | FY26 turnover | FY26 PAT |
|---|---|---|---|---|
| ICA Pidilite Pvt Ltd | 50% (controlled) | Wood finishes. JV with ICA S.p.A. and Italcoats, Italy (formed as Wood Coat Pvt Ltd; `rnd-ar-2015-16.txt` L1017) | 395.55 | 35.30 |
| Nina Percept Pvt Ltd | 100% | Waterproofing and roofing application services and projects (`rnd-ar-2018-19.txt` L1332) | 319.17 | −0.93 |
| Pidilite Litokol Pvt Ltd | 60% | Tile and stone epoxy grouts and chemical products. Litokol S.p.A., Italy holds 40% (`rnd-ar-2019-20.txt` L6527). Pidilite says Litokol and Tenax "transferred technology to Pidilite in the Joint Venture" (pidilite.com/about) | 113.01 | 11.28 |
| Tenax Pidilite India Pvt Ltd | 70% | Stone-care products. Tenax S.p.A., Italy holds 30%. Tenax Italy is "the leading manufacturer of adhesives, coating, surface treatment chemicals and abrasives for the marble, granite and stone industry" (`rnd-ar-2020-21.txt` L5371) | 55.72 | 8.47 |
| Building Envelope Systems India Ltd | 60% | "manufacturing of construction chemicals" (`rnd-ar-2013-14.txt` L922) | 34.11 | 3.91 |
| Hybrid Coatings (partnership) | 60% | "manufactures specialised waterproofing products" (`rnd-ar-2013-14.txt` L175) | n/a | −1.50 |
| Pidilite Grupo Puma Manufacturing Ltd | 50% (controlled) | "technical mortars, building materials, high quality C2 t[ile adhesives]" (`rnd-ar-2019-20.txt` L6528-6533). On the Q2 FY27 call the JMD mentioned "the current facility that we have in Rajasthan" for render production (`concall-transcript-q2fy27.txt` L940-941); that this plant belongs to the JV entity is `[UNVERIFIED]`. Pidilite lists a "Pidilite Subsidiary R&D centre" at Kishangarh "(R&D Groupopuma)" (pidilite.com/about) | 22.60 | −10.69 |
| Pidilite C-Techos Walling Ltd | 100% (from 60% in Nov 2025, for ₹72,720) | Walling construction "using C-Techos wall technology", ACC panels (`rnd-ar-2019-20.txt` L6542) | 0 | −0.63 |
| Pidilite Ventures Pvt Ltd | 100% | Corporate venture vehicle: "made certain investments in early-stage companies" (`ar-2025-26-full.txt` L2131) | 0 | −13.01 |
| Bhimad Commercial Company Pvt Ltd | 100% | Holding company for Pargro | 0 | 0.01 |
| Pargro Investments Pvt Ltd | 100% via Bhimad | NBFC: **[AR]** "provides credit in the form of small value retail loans to support its domain ecosystem" (`ar-2025-26-full.txt` L11808). Subsidiary from 2024-08-13 (L17888); before that it was a related party under "Significant Influence of KMP" (`ar-2024-25-full.txt` L6859). Press (Nov 2023) calls it the promoter group's NBFC | 2.22 | −9.32 |
| Fevicol Company Ltd | 100% | Holding entity (nil turnover) | 0 | 0.18 |
| Pagel Concrete Technologies Pvt Ltd | 80% | `[UNVERIFIED]`. Dormant, with negative net worth | 0 | 0 |
| Solstice Business Solutions Pvt Ltd | 100% | `[UNVERIFIED]` | 3.46 | 0.03 |

Domestic subsidiaries in aggregate (excluding consolidation adjustments): FY26 C&B sales were ₹586.43 cr (+17.1%) with EBITDA ₹88.72 cr. B2B sales were ₹359.13 cr (−5.1%) with EBITDA ₹17.81 cr (−41%). The AR attributes the B2B decline to **[AR]** "Nina Percept Pvt. Ltd., where there were disruptions in execution due to extended monsoons and environmental restrictions in winter months" (`ar-2025-26-full.txt` L2153-2165). In Q2 FY27, domestic subsidiaries grew 22.2% (`concall-presentation-q2fy27.txt` L391-410).

### 6.2 International subsidiaries and JV (19 subsidiaries: 5 direct, 14 step-down; 1 JV)

| Entity | Country | Holding | FY26 turnover | FY26 PAT |
|---|---|---|---|---|
| Pidilite MEA Chemicals LLC ("Jupiter") | UAE | 100% | 253.54 | 13.99 |
| Pidilite Speciality Chemicals Bangladesh Pvt Ltd | Bangladesh | 100% | 221.16 | 33.12 |
| Pidilite Lanka (Pvt) Ltd | Sri Lanka | 76% | 64.52 | 5.93 |
| Pidilite East Africa Ltd | Kenya | 55% | 57.09 | 4.09 |
| Pidilite Bamco Ltd | Thailand | 100% | 56.30 | 6.95 |
| Pidilite Industries Egypt SAE | Egypt | 100% | 26.71 | −0.16 |
| **Pidilite Innovation Centre Pte Ltd** | Singapore | 100% | 19.74 | 2.99 |
| PIL Trading (Egypt) LLC | Egypt | 100% | 6.67 | −0.76 |
| Bamco Supply and Services Ltd | Thailand | 49% (controlled) | 6.32 | 1.09 |
| Nina Lanka Construction Technologies | Sri Lanka | 93.94% | 1.74 | 0.14 |
| Pidilite Industries Trading (Shanghai) | China | 100% | 1.12 | 0.40 |
| Pidilite International Pte Ltd (holding) | Singapore | 100% | 0 | 18.10 |
| Pidilite Middle East Ltd (holding) | UAE | 100% | 0 | 0.05 |
| Pidilite USA Inc; Pidilite Ventures LLC | USA | 100% | 0 | 4.84; 0.07 |
| PT Pidilite Indonesia; Pidilite Chemical PLC (Ethiopia); Nebula East Africa (Kenya); Nina Percept (Bangladesh) | various | 100% | ~0 | ~0 |
| Pidilite Insignia Ltd (new, 2026-02-24) | Tanzania | 55% via PIPL | 0 | 0 |
| PidilitePuma MEA Chemical LLC (JV) | UAE | 50% | equity-accounted | −1.09 (share) |

- In aggregate at constant currency, FY26 international subsidiary sales were ₹699.65 cr (+6.3%): Asia ₹358.67 cr, Middle East & Africa ₹340.98 cr. EBITDA was ₹103.73 cr, a 14.8% margin (`ar-2025-26-full.txt` L2167-2179).
- **[AR]** "The Company's major international subsidiaries are in Dubai, Bangladesh, Sri Lanka, Thailand and Kenya" (L1614).
- Pidilite has exited the Americas. **[AR]** "In March 2024, the Company divested its business in Brazil and with this, the company had fully exited the businesses in Americas" (`ar-2024-25-full.txt` L1419).
- Pidilite Insignia is a new JV with Insignia Ltd of Tanzania **[AR]** "to carry on business of construction chemicals and waterproofing material" (`ar-2025-26-full.txt` L2140-2150).
- Geography *(derived)*: outside-India revenue was 10.0% of consolidated revenue in FY26 (₹1,466.84 cr), against 11.7% in FY24. Standalone exports were 7.01% of turnover (`ar-2025-26-full.txt` L4273). Exports were hit by **[AR]** "Imposition of Tariffs in key markets" (L1598). In Q4 FY26, B2B **exports** UVG declined by 21.8%, while domestic B2B UVG was +21.5% (`concall-presentation-q4fy26.txt` L124-125).

### 6.3 Vinyl Chemicals (India) Ltd and the VAM demerger

- **Status.** VCIL is an associate. Pidilite holds 40.64% (74,51,540 shares). Its stated principal activity is **[AR]** "Trading in chemicals" (`ar-2025-26-full.txt` L16562). It is listed (NSE VINYLINDIA, BSE 524129). Pidilite's Executive Chairman M B Parekh is VCIL's "Managing Director and Chairman", and Kavinder Singh and A B Parekh sit on its board (L12091-12097).
- **History.** VCIL's VAM manufacturing unit was demerged into Pidilite. **[AR]** "In March 2008, some of the members of Vinyl Chemicals (India) Limited (VCIL) were allotted 6% Secured Redeemable Preference Shares ... pursuant to the Scheme of Demerger of VAM Manufacturing Unit of VCIL into the Company" (`ar-2025-26-full.txt` L19189-19193). Pidilite therefore once owned VAM manufacturing. In May 2024, then-MD Bharat Puri noted "we have made VAM ourselves in the past" (`concall-transcript-q4fy24.txt` L758). Whether Pidilite still holds any VAM plant is `[UNVERIFIED]`. The Q2 FY27 statements suggest it does not.
- **Trade flows (FY26, standalone).** Pidilite bought ₹558.39 cr of goods from VCIL (₹570.10 cr in FY25). Pidilite owed VCIL ₹106.33 cr in trade payables, and VCIL paid Pidilite a ₹5.22 cr dividend (`ar-2025-26-full.txt` L10591-10599, L10860).
- **Third party.** A directors'-report summary on IndiaInfoline gives VCIL's business as mainly VAM trading, with FY26 trading sales of ₹63,193 lakh (₹631.93 cr). On that figure, Pidilite takes about 88% of VCIL's sales *(derived)*. Verify against VCIL's own annual report, which is filed on NSE (URL in Sources) and was not downloaded here.

### 6.4 Technology partners and imported technology

| Partner | Country | Form | What it brings | Source |
|---|---|---|---|---|
| Huntsman (Araldite India) | USA | Acquisition, 2020-11-03, ₹2,196.46 cr | Araldite epoxy adhesives, Araldite Karpenter, Araseal; trademarks | `rnd-ar-2020-21.txt` L1089, L5376 |
| Litokol S.p.A. | Italy | 60:40 JV | Epoxy grouts and tile chemicals; technology transfer | `rnd-ar-2019-20.txt` L6527; pidilite.com/about |
| Tenax S.p.A. | Italy | 70:30 subsidiary | Stone adhesives, coatings and surface treatments | `rnd-ar-2020-21.txt` L5371 |
| Grupo Puma | Spain | 50:50 JVs in India and the UAE | Technical mortars, exterior renders, C2 tile adhesives (NioPro) | `rnd-ar-2019-20.txt` L6533; `concall-transcript-q2fy27.txt` L921-945 |
| ICA S.p.A. / Italcoats | Italy | 50:50 JV | Wood finishes. Pidilite lists a "Pidilite Subsidiary R&D centre" at Baroda "(R&D ICA)" | `rnd-ar-2015-16.txt` L1017, L1033-1042; pidilite.com/about |
| Jowat SE | Germany | Collaboration (2018) for distribution; website says Pidilite "began manufacturing Jowat Hot Melt Adhesives from Germany in India, co-branded as FevicolJowat" | Hot-melt adhesives | `rnd-press-jowat-2018-03-07.txt` L1-7; pidilite.com/about (fetched 2026-12-03); `ar-2025-26-full.txt` L862-868 (IndiaWood 2026 showcase) |
| Unnamed licensor | n/a | Imported technology | **[AR]** "The technology to manufacture polyurethane sealants and adhesives, received by the Company during the year 2023-24, the sealant part was fully absorbed during the Financial Year i.e. 2024-25. The Adhesive part was absorbed during the Financial Year 2025-26." | `ar-2025-26-full.txt` L3903-3905 |

- Licensed know-how carries a small intangible value: "Technical Knowhow Fees" of ₹17.77 cr net. Trademarks are ₹1,334.31 cr net (`ar-2025-26-full.txt` L8784-8792).
- Pidilite also earns royalty and technical know-how income: ₹6.95 cr in FY26 (L9924).
- The JVs also work as captive manufacturers. In FY26 the standalone company bought goods worth ₹112.49 cr from Pidilite Litokol (₹75.00 cr in FY25), ₹61.01 cr from ICA Pidilite, ₹55.13 cr from Tenax Pidilite, ₹28.94 cr from BESI and ₹20.25 cr from Pidilite Grupo Puma (₹4.87 cr in FY25) (`ar-2025-26-full.txt` L10599-10611). Pidilite sells the partner-technology products under its own channel.

### 6.5 Associates and venture stakes (all India)

| Associate | Holding (FY25 → FY26) | Activity (AR wording) | FY26 group share of P/L |
|---|---|---|---|
| Vinyl Chemicals (India) Ltd | 40.64% | Trading in chemicals | +6.68 |
| Aapkapainter Solutions | 47.67% | Painting and waterproofing solutions | 0 (impaired) |
| Kaarwan Eduventures | 28.88% | Architecture, interior and design education | +0.39 |
| Buildnext Construction Solutions | 28.16% → 36.20% | End-to-end home construction | −5.81 |
| Finemake Technologies | 36.45% | Modular kitchens and wardrobes (investment impaired by ₹7.98 cr) | −2.85 |
| **Constrobot Robotics** | 29.37% → 23.72% | "Research & Development, Manufacturing and Trade of Robotic Equipment and related software for Construction" | −0.56 |
| Imagimake Play Solutions (from 2025-10-17) | 26.15% | Educational toys and DIY craft kits | +0.87 |

Source: `ar-2025-26-full.txt` L16555-16580, L18382-18465. Third party: Business Standard (Nov 2021, via search snippet; direct fetch returned 403) reported that a Pidilite subsidiary would acquire 19.51% of Constrobot Robotics for about ₹1.56 cr. PR Newswire (Dec 2021) reported that Pace Robotics (Bengaluru), whose robot does wall and ceiling plastering, painting and putty, raised seed funding from Pidilite for a 19.5% stake. That Constrobot and Pace Robotics are the same company is inferred from the matching stake and timing, not stated in any source read `[UNVERIFIED]`. The pattern across these stakes is that Pidilite invests in the **applicator and channel ecosystem** (painters, contractors, home builders, interiors), not in chemistry start-ups.

### 6.6 Pidilite Innovation Centre Pte Ltd (Singapore)

- Wholly owned and incorporated 2006-12-20. FY26 turnover was ₹19.74 cr and PAT ₹2.99 cr (AOC-1, `ar-2025-26-full.txt` L18730); net assets ₹14.31 cr (Schedule III table, L18364). The standalone company recorded ₹12.77 cr of "Expense for services received" from it in FY26 (₹11.28 cr in FY25) (L10619-10621). Most of its revenue therefore appears to be intra-group R&D service fees *(derived inference)*.
- Its registered principal activity is "R&D chemical and technical consultancy", at 61 Science Park Road, The Galen (third party: Singapore company registry aggregators).
- Pidilite says it set up the Singapore centre "to attract international talent and expand its product innovation strategies", and that it is a member of the Singapore Chemical Industry Council (pidilite.com innovation page, via search snippet; the page returned HTTP 404 on direct fetch on 2026-12-03, so the wording is not verbatim-checked).
- The BRSR records that it does not take part in the parent's business-responsibility initiatives (`ar-2025-26-full.txt` L4375).

---

## 7. Manufacturing, capex and operations

- **Plant locations** **[AR]** "Atchutapuram, Vizag, Visakhapattanam (Andhra Pradesh); Daman (Union Territory of India); Dahej, Vapi, Amod, Paria (Gujarat); Baddi, KalaAmb, Nalagarh (Himachal Pradesh); Kathua (Jammu & Kashmir); Kamothe, Taloja, Mahad, Karad, Shirwal (Maharashtra); Ludhiana (Punjab); Alwar (Rajasthan); Coimbatore (Tamil Nadu); Jadcherla, Secunderabad (Telangana) and Lucknow (Uttar Pradesh)" (`ar-2025-26-full.txt` L12957-12966). Compared with the FY25 list (`ar-2024-25-full.txt` L8512-8522), Surat, Guwahati and Perundurai have dropped off, and Atchutapuram, Kamothe and Coimbatore have been added.
- **Count.** The BRSR shows 33 national plants and 0 international. 23 of the 33 plants are zero liquid discharge (`ar-2025-26-full.txt` L4262-4265, L5872). Pidilite's website says "68 Manufacturing Units in India", which probably includes co-makers `[UNVERIFIED reconciliation]`.
- **Which products each plant makes is not disclosed** in the filings read. Exceptions: the "large plant in West India for our premium white glue and Fevicol", to be commissioned in Q1 FY27 (`concall-transcript-q4fy26.txt` L875-879), and the render "facility that we have in Rajasthan" mentioned in the context of the Grupo Puma partnership (`concall-transcript-q2fy27.txt` L940-941; ownership by the JV entity `[UNVERIFIED]`).
- **Capex.** Standalone capex was ₹561.53 cr in FY26 (₹420.44 cr in FY25), **[AR]** "primarily spent on fixed assets for various manufacturing units, offices, laboratories, warehouses and on information technology" (`ar-2025-26-full.txt` L2144-2148). Consolidated capex including CWIP was ₹587.53 cr (FY25 ₹466.08 cr; FY24 ₹510.05 cr), almost all of it in India (L17016). Management's band is "3% to 5% of our revenue turnover" across three buckets: growth capacity, "automation, consolidation and major renovation" of core categories, and new categories (`concall-transcript-q4fy26.txt` L862-890). FY26 capex was 4.2% of standalone revenue *(derived)*.
- **Contract manufacturing.** "Processing and Packing Charges" were ₹129.85 cr in FY26, and contract labour ₹253.72 cr (`ar-2025-26-full.txt` L10045-10080). The 29 co-makers were all internally audited (L5443).
- **Impairments.** Machinery in CWIP at Dahej SEZ and Sarigam-Vapi was assessed "as unusable" (₹5.72 cr FY26; ₹6.43 cr FY25) (L11849-11852).

---

## 8. Distribution and customers

- **[AR]** 89% of sales go to dealers and distributors, of whom there are 8,955 (9,082 in FY25). The top 10 take 3% (`ar-2025-26-full.txt` L4879-4891). No single customer reaches 10% of revenue (L10297).
- The company presentation gives "5900+ Distributors" at Q2 FY27 and 5,150+ at Q4 FY26 (`concall-presentation-q2fy27.txt` L715; `concall-presentation-q4fy26.txt` L686). The two counts use different definitions. The reason is not explained.
- Channels named: **[AR]** "wholesalers, distributors, retailers, and e-commerce platforms", reaching carpenters, painters, plumbers and mechanics (L4281). Third-party summaries of the Q2 FY27 call mention quick-commerce initiatives.
- Retail outlet and village reach is not given in any primary source read here (see Gaps).
- The NBFC (Pargro) lends to this channel. Third-party coverage from November 2023 (Outlook Business, PSU Watch) describes the targets as "furniture contractors, plumbing contractors, masons ... tile layers, and dealers", with up to ₹100 cr to be invested over two years.

---

## 9. People

- Standalone headcount at 2026-03-31: 8,614 permanent employees and 1,773 non-permanent employees. There were 221 permanent workers and 4,007 non-permanent (contract) workers. 6% of permanent employees are women (`ar-2025-26-full.txt` L4300-4312). Permanent-employee attrition was 11% (L4337).
- Employee cost was ₹1,941.22 cr consolidated (13.3% of revenue *(derived)*) and ₹1,710.27 cr standalone. FY26 includes a one-time Labour Codes charge: ₹37.06 cr gratuity, ₹22.27 cr compensated absences and ₹14.55 cr in other expenses, standalone (`q4-fy26-results.txt` L510-518).
- Group-wide headcount is not disclosed.

---

## 10. R&D spend in financial context

R&D content is covered in depth by another stream. This section only sizes it.

| ₹ cr | FY25 | FY26 | Source |
|---|---|---|---|
| Standalone R&D: capital | 4.42 | 7.23 | `ar-2025-26-full.txt` L3910-3918 |
| Standalone R&D: recurring | 100.48 | 110.18 | same |
| **Standalone R&D total** | **104.90** | **117.41** | same |
| Consolidated R&D total | 102.46 | 114.63 | L16724-16732 |
| R&D / standalone revenue *(derived)* | 0.87% | 0.87% | |
| Advertisement & publicity (standalone) | 471.44 | 561.43 | L10067 |
| Legal, professional & consultancy fees (standalone) | 80.11 | 85.32 | L10045-10080 |

- Consolidated R&D is lower than standalone R&D. Intra-group service charges, such as those from the Singapore centre, are probably eliminated `[UNVERIFIED reason]`.
- **[AR]** "R&D contributes significantly to revenue and margin growth by facilitating the introduction of new products, enhancing existing products and processes, implementing cost-saving measures, addressing capacity constraints" (L3897-3900).
- **[AR]** "The R&D team proactively seeks collaborations with domain experts and academic institutions" (L3892).
- Scale *(derived)*: a ₹50 lakh/yr engagement would be about 0.45% of recurring R&D spend. A ₹5 cr/yr engagement would be about 4.5%. Total professional and consultancy fees across all functions are ₹85 cr.

---

## 11. What the company says versus what third parties report

| Topic | Company says (filings, calls) | Third parties say |
|---|---|---|
| Growth drivers | Broad-based double-digit UVG. Rural ahead of urban until recently. Construction chemicals strong | Aggregators (Sovrenn, InvestyWise) repeat this. One also cites 12-15% revenue growth guidance [not found in primary docs] |
| Input costs | VAM below 10% of RM in FY26. "Very high material inflation" in FY27. No backward integration | InvestyWise summary of Q2 FY27 call matches the transcript |
| NBFC | Pargro gives "small value retail loans to support its domain ecosystem" | Press (Nov 2023): pilot in one geography, up to ₹100 cr over two years, "arm's length" |
| Paints | "Rurban" (rural and very small towns) doing okay. The model for "small town India" (slightly bigger towns) is "still work in progress" | FE (May 2025): launched 2023 in southern states |
| Plants | 32 plants + 29 co-makers (presentation). 33 plants (BRSR) | Website: 68 manufacturing units in India |

---

## Opportunity signals for DeepRealm

These are hypotheses, ranked by how clearly molecular-scale chemistry applies **and** how much the business visibly cares. Items marked **[DOMAIN]** rest on general polymer and adhesive chemistry, not on a Pidilite source.

1. **Polyurethane sealants and adhesives (imported technology, absorbed FY25-26). Strong fit on chemistry, unknown on need.** Moisture-cure PU chemistry involves isocyanate/water and isocyanate/polyol kinetics, catalyst choice, and CO₂ blistering. **[DOMAIN]** Organotin catalysts such as DBTDL face regulatory pressure, and catalyst substitution is a barrier and selectivity problem that DFT can screen. **[DOMAIN]** Having just absorbed a licensed technology, Pidilite may now want to localise or reformulate it, for example cheaper polyols, non-tin catalysts or lower free-MDI/TDI. Ask before assuming.
2. **Epoxy systems (Araldite, Litokol epoxy grouts, Araldite "White X"/"Wud X" described as new on the 2026-10-29 call). Strong fit.** Amine/epoxy cure barriers, accelerator effects, and **yellowing and photo-oxidation degradation pathways** are bond-level problems. The bond-dissociation-energy and radical-pathway work DeepRealm already does applies here. **[DOMAIN]** The "White X" name suggests a white or non-yellowing positioning; no Pidilite source states a non-yellowing claim `[UNVERIFIED]`.
3. **Raw-material substitution under input-cost shock. Highest business salience, partial fit.** Gross margin fell 720 bps in one quarter, and the AR names "alternative formulation" as a supply-risk mitigation. Quantum chemistry cannot lower the VAM price. It can help evaluate **alternative monomers and comonomers, initiators, plasticisers or crosslinkers**: reactivity, hydrolytic stability and toxic by-products. Rheology, coalescence and price cannot be modelled this way, so this signal should be presented modestly.
4. **Cyanoacrylates (Fevikwik). Good fit.** **[DOMAIN]** Anionic initiation, stabiliser and acid-inhibitor chemistry, and shelf-life versus cure-speed trade-offs are molecular-scale. This is a core brand, so the work could matter even though the category is mature.
5. **Construction chemicals (the fastest-growing area: +20% C&B, +19% B2B projects). Mixed fit.** Cement hydration, PCE admixtures, crystalline waterproofing and render durability are mostly mesoscale, colloidal or inorganic. Quantum chemistry helps only at the edges, for example silane/siloxane water-repellent reactivity and polymer-modified mortar degradation. Lead with listening here, not with capability.
6. **Organic pigments (3.4% of sales, declining). Fit is real, value is low.** Lightfastness and degradation of azo and phthalocyanine pigments are classic computational targets. The segment is small and shrinking, so it is a weak entry point.
7. **Regulatory and toxic-species questions. Fit depends on their pain.** Examples are residual monomers, formaldehyde release, isothiazolinone biocides, and CMR substitution (see `../pidilite-adhesives.md` §0). These are barrier and pathway questions with a compliance deadline attached, which tends to unlock budget.
8. **Where it does not fit.** Pidilite's VAM sourcing decisions, distribution, the NBFC, paints go-to-market, and the robotics and design venture stakes have no molecular content.
9. **Commercial shape.** R&D is ₹117 cr in total, with a Singapore centre and two JV-subsidiary R&D centres in India (ICA Pidilite at Baroda, Grupo Puma at Kishangarh, per pidilite.com/about). Whether those two are funded inside the ₹117 cr standalone figure is unknown (they are separate companies, so probably not) `[UNVERIFIED]`. A credible first engagement is a **small, scoped problem** (lakhs, not crores) owned by one category R&D head. The aim would be one measurable cost or time saving that compares well with what they pay partners and licensors.

## Open questions to ask in the meeting

1. Which categories does central R&D own, and which are owned by JV partners (Litokol, Grupo Puma, ICA, Tenax) or by the Singapore centre?
2. When you import or license a technology, as with the PU sealants and adhesives absorbed in FY25-26, what work remains after absorption: localisation of raw materials, cost-down, or regulatory reformulation?
3. Beyond VAM, which three or four raw materials drove the FY27 margin squeeze? For which of them is "an alternative formulation" a live project today?
4. How do you currently screen a substitute monomer, catalyst or additive? How many lab iterations does a typical substitution take, and how long?
5. Are there shelf-life, yellowing, discoloration or field-failure complaints (for example in Araldite, Fevikwik or M-Seal) whose chemical cause is still unclear?
6. Which upcoming regulatory changes (CMR lists, biocides, tin catalysts, VOC limits, export-market chemical rules) drive reformulation work?
7. What does the Singapore Innovation Centre do that the five Indian centres do not?
8. How does R&D buy outside help today: academic collaborations, CROs, partner R&D, or consultants? What did the last such engagement cost and deliver?
9. Is there any appetite to use computation (DFT, kinetics) in-house, or would it always be bought as a service?
10. For construction chemicals, which performance failures (efflorescence, adhesion loss, UV or alkali degradation) cost you the most in warranty or reputation?

## Gaps

- **Q2 FY27 primary documents:** this stream could not download them itself from BSE. The BSE API and attachment downloads were refused by the session's permission classifier, and the pidilite.com investor pages are JavaScript-rendered or return 404. The press releases, presentations and transcripts used here are local files that a parallel stream saved to `sources/pdf/` and `sources/text/`. Their original URLs were not recorded.
- **Raw-material basket:** no breakdown beyond VAM (under 10% in FY26) was found. Imported versus domestic split, top inputs by value, and supplier names are all missing.
- **Plants:** plant-by-product mapping, capacities, and capex by plant are not disclosed. The new West India Fevicol plant is unnamed. The 32/33/68 plant counts are not reconciled.
- **Subsidiaries:** business descriptions for Solstice, Pagel, Pidilite Middle East, PT Indonesia, Bamco, the Egypt entities and the East Africa entities come from no primary source and are marked `[UNVERIFIED]` in the CSV. Pidilite publishes subsidiary financial statements (for example `beta.pidilite.com/.../subsidiary-companies/fy-2025-26/domestic/pargro-investments-private-limited.pdf`). These were not downloaded and would fill the gaps.
- **VCIL:** its own FY26 annual report (NSE URL below) was not read. The VAM trading volume and suppliers are therefore unconfirmed.
- **Distribution:** retail outlet and town or village reach figures are not in any primary source read.
- **History:** consolidated figures before FY20 are not extracted from primary sources, although older ARs (FY14-FY19) exist in `sources/text/rnd-ar-*.txt`.
- **Paints, NBFC and pioneer categories:** revenue is not disclosed.
- **Group headcount:** not disclosed. Standalone figures only.

## Sources

### Primary: company filings (local text, `research/industry/pidilite/sources/text/`)

- `ar-2025-26-full.txt`: Annual Report FY2025-26 (Board report dated 2026-05-07; AGM 2026-08-04). Public copy filed on NSE 2026-07-06: https://nsearchives.nseindia.com/corporate/Nisha_06072026180613_SEintimationAnnualReport2026final1.pdf (seen in search results only; not checked for byte-identity).
- `ar-2024-25-full.txt`: Annual Report FY2024-25 (Board report dated 2025-05-08).
- `rnd-ar-2013-14.txt` to `rnd-ar-2023-24.txt`: earlier annual reports (downloaded by a parallel stream).
- `q4-fy26-results.txt`: audited standalone and consolidated results for FY26, filed 2026-05-07.
- `concall-press-release-q1fy27.txt` (2026-08-04), `concall-press-release-q2fy27.txt` (2026-10-28), and earlier `concall-press-release-*.txt`.
- `concall-presentation-q2fy27.txt` (2026-10-28) and `concall-presentation-q4fy26.txt` (2026-05).
- `concall-transcript-q4fy24.txt` to `concall-transcript-q2fy27.txt`: earnings call transcripts (call dates 2024-05-08 to 2026-10-29); `news-concall-q4-fy23-transcript.txt` (2023-05-09); `news-concall-q1-fy24-transcript.txt` (2023-08-11).

### Company web

- https://pidilite.com/about: 68 manufacturing units, 3 Pidilite R&D centres in India, two "Pidilite Subsidiary R&D centres" at Baroda (ICA) and Kishangarh (Grupo Puma), Litokol and Tenax technology transfer, Jowat hot melts made in India and co-branded FevicolJowat. Fetched 2026-12-03 (re-fetched by fact-check 2026-12-03).
- https://pidilite.com/about-pidilite/about-innovation/: Singapore centre (search snippet, 2026-12-03; HTTP 404 on direct fetch).

### Third party (fetched or seen 2026-12-02/03)

- https://www.screener.in/company/PIDILITIND/consolidated/: quarterly and annual consolidated series, shareholding (Sep 2026).
- https://www.investywise.com/?p=132142 and https://www.sovrenn.com/concall-summary/pidilite-industries: summaries of the Q2 FY27 call.
- https://www.indiainfoline.com/company/vinyl-chemicals-i-ltd/reports/directors-report: VCIL business and FY26 trading sales.
- https://nsearchives.nseindia.com/annual_reports/AR_29257_VINYLINDIA_2025_2026_A_1328209_12052026193353.pdf: VCIL FY26 annual report (not read).
- https://www.screener.in/company/VINYLINDIA/: VCIL promoter holding and business model.
- https://recordowl.com/company/pidilite-innovation-centre-pte-ltd: Singapore registry data.
- https://business-standard.com/amp/article/news-cm/pidilite-industries-to-acquire-19-51-in-constrobot-robotics-121112400823_1.html and https://www.prnewswire.com/in/news-releases/pace-robotics-raises-seed-funding-from-pidilite-842744242.html: Constrobot / Pace Robotics (Nov to Dec 2021).
- https://www.angelone.in/news/pidilite-industries-expands-paints-brand-haisha-in-small-town-india-boosts-focus-on-growth-portfolio: Haisha (May 2025).
- https://www.outlookbusiness.com/news/adhesive-maker-pidilite-to-enter-lending-business-to-acquire-promoter-groups-nbfc-firm and https://psuwatch.com/newsupdates/pti/biz-pidilite-puri-nbfc: NBFC entry (Nov 2023).

### Blocked or failed

- BSE announcement API and BSE PDF attachments: the session's permission classifier refused the requests, and the first attempt returned HTML, not PDFs.
- pidilite.com/investor-relations/financials: JavaScript-rendered, with no PDF links in the HTML.
- pidilite.com/jv-subsidiaries/: 404.
- business-standard.com articles: HTTP 403.

## Verification log

Adversarial fact-check, 2026-12-02. Each claim was re-checked against the cited local text line or re-fetched URL.

**Scope note.** The fact-check brief named `data/segments-financials.csv`, `data/subsidiaries-jvs.csv` and `data/manufacturing-sites.csv`. None of these files exist. This dossier's actual companions, `data/financials.csv`, `data/segments.csv` and `data/group-entities.csv`, were checked instead. No manufacturing-sites CSV was produced.

### Confirmed against source (no change)

| Claim | Check |
|---|---|
| Consolidated FY26 revenue ₹14,600.83 cr, PAT ₹2,470.72 cr, attributable ₹2,448.92 cr, diluted EPS ₹24.01 | `q4-fy26-results.txt` L933-976 |
| Derived gross margins (FY22 45.1%, FY23 42.7%, FY26 55.6%) and EBITDA (FY22 1,847.29; FY23 1,984.37; FY25 3,012.51; FY26 3,519.00) | Recomputed from the P&L lines |
| Standalone R&D ₹117.41 cr (capital 7.23 + recurring 110.18) in FY26 and ₹104.90 cr in FY25; consolidated ₹114.63 / 102.46 cr; 0.87% of revenue; A&P ₹561.43 cr (4.78×) | `ar-2025-26-full.txt` L3906-3918, L16724-16727, L10067 |
| PU sealant/adhesive technology imported 2023-24, sealant absorbed FY25, adhesive FY26 (verbatim) | L3903-3905 |
| VAM consumption $/t series, Q1 FY23 to Q2 FY27 (all 15 values) and "single biggest raw material"; "under 10%" of RM consumption in FY26 | Each transcript line cited |
| −720 bps standalone gross margin in Q2 FY27; "nearly double" VAM; MD backward-integration quotes (ellipses, otherwise verbatim) | `concall-transcript-q2fy27.txt` L114-120, L869-907 |
| Q1/Q2 FY27 press-release tables (sales, EBITDA, PAT, UVG) and material cost 51.6% vs 45.1% | Press releases; presentation L455 |
| Segment tables FY24-FY26; FY26 standalone "Net Revenue" filing error (10,844.27 and 3,001.13 add the inter-segment amounts; the correct figures are 10,829.61 and 2,599.65) | L10269-10273, L16987-16991; FY25 row is correct |
| Category shares FY23-FY26 | AR category pages |
| Huntsman acquisition ₹2,196.46 cr, closed 2020-11-03; Litokol 60:40; Grupo Puma 50:50; Tenax 70% | `rnd-ar-2020-21.txt` L1089-1093; `rnd-ar-2019-20.txt` L6524-6533 |
| VCIL 40.64%, "Trading in chemicals", ₹558.39 cr purchases, demerger of VCIL's VAM manufacturing unit (verbatim), M B Parekh as VCIL MD and Chairman | L16562, L10599, L19189-19193, L12091 |
| Bharat Puri (then MD) "we have made VAM ourselves in the past" | `concall-transcript-q4fy24.txt` L758 |
| Anubhav Saxena, Chief R&D Officer (remuneration table) / Chief Research & Development Officer (KMP list) | L4080, L12437 |
| Plants list, 33 plants (BRSR), 23 ZLD; dropped/added plants vs FY25 | L12957-12966, L4262, L5872; `ar-2024-25-full.txt` L8512-8522 |
| Singapore centre: incorporated 20.12.2006, turnover ₹19.74 cr, PAT ₹2.99 cr, services ₹12.77 cr | L18730, L10621 |
| Dealers 8,955; 89% of sales; trading houses 20% / 206 / 74%; related-party purchases 9.73% | L4870-4897 |

### Corrected

1. **EBITDA definition.** Derived consolidated EBITDA excludes the associates' share. The text said it applied the AR definition literally. A note was added.
2. **Summary 5, "Much of its technology comes from foreign partners."** This contradicts the company's own statement that "Most of the products have been developed through strong in-house R&D". It was reworded to apply only to the partner categories.
3. **Jowat.** It was described as co-branding and distribution only. The website says Pidilite manufactures Jowat hot melts in India; the 2018 press release is now cited.
4. **"ICA has an R&D centre at Baroda" / "Grupo Puma's R&D centre is at Kishangarh" / "JV partners who bring their own R&D".** pidilite.com/about calls these "Pidilite Subsidiary R&D centres". The likely reconciliation is 3 Pidilite + 2 subsidiary = the presentation's "5 India" *(derived)*. Fixed in the summary, the snapshot, §6.1, §6.4 and opportunity 9.
5. **Price increases.** "A second round of price increases followed on 1 October 2026" misstated the sequence: Q1 price rises, a mid-Q2 "rebate", then one round on Fevicol and Dr. Fixit on October 1, with another round possible. The guidance line cite was also fixed (L251, not L236-240).
6. **Haisha.** "Urban playbook was 'still work in progress'" misquoted the MD, who referred to "small town India" (slightly bigger towns), not urban. Fixed in §5.2 and §11. The brands-row source was also wrong: Haisha is in neither the cited press release nor the presentation.
7. **Araldite "Whitex and Woodex".** The transcript spells them "White X" and "Wud X". The official spelling is marked `[UNVERIFIED]`, as is the non-yellowing inference in opportunity 2.
8. **Grupo Puma "Rajasthan plant".** The call mentions a render "facility that we have in Rajasthan" but does not say the JV entity owns it. Marked `[UNVERIFIED]` in §6.1, §7 and `group-entities.csv`.
9. **Pargro "acquired from the promoter group".** No AR source says this. It is replaced with the AR facts (subsidiary w.e.f. 2024-08-13; before that a related party under "Significant Influence of KMP") plus the press characterisation. Also fixed in `group-entities.csv`.
10. **Exports.** The "Q4 FY26 export UVG −21.8%" figure is the **B2B** exports UVG (domestic B2B +21.5%).
11. **VCIL cross-check.** "The two figures agree" is overstated because the bases differ (all VCIL goods vs VAM consumption). It now reads "broadly consistent", here and in `financials.csv`.
12. **Constrobot = Pace Robotics.** Neither source states this identity; it is inferred from the matching 19.5% stake and timing. Marked `[UNVERIFIED]`, and `group-entities.csv` is annotated.
13. **VAM spike quote.** "Spot price" was not the MD's wording. It is now quoted as said, with his hedge "if I am not mistaken".
14. **Line-number fixes.** Singapore AOC-1 is at L18730, with net assets at L18364. Presentation R&D centres are at L675-683.

### Not independently verifiable (left labelled as third party)

- Screener.in promoter holding, the IndiaInfoline VCIL trading sales (₹631.93 cr), the recordowl Singapore registry data, and the Outlook/PSU Watch NBFC coverage were not re-fetched.
- The pidilite.com innovation-page wording (talent; SCIC membership) appears only in a search snippet. The page returned 404 on 2026-12-03.
- Minor point: the AR ten-year table has two PAT rows that differ for FY18-FY19 (909/927 vs 955/979). §3.3 uses the "$" row (profit after tax before OCI).
