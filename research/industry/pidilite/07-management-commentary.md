# Pidilite Industries: management commentary from earnings calls and investor material (Q4 FY24 to Q2 FY27)

As of 2026-12-03. Scope: Pidilite Industries Ltd (NSE: PIDILITIND, BSE: 500331). The scope covers 11 quarters of earnings-call transcripts, investor presentations and results press releases, from Q4 FY24 (quarter ended 31 March 2024) to Q2 FY27 (quarter ended 30 September 2026). Indian fiscal years end on 31 March. Money is in INR crore (1 crore = 10 million INR) unless stated otherwise. VAM prices are in USD per tonne, as management quotes them. Most figures are standalone (the listed parent company), because that is the basis on which management reports UVG and gross margin.

Companion data:

- `research/industry/pidilite/data/management-quotes.csv` holds 125 verbatim quotes. Each row carries the quarter, speaker, topic, source URL, local file and line number. A script checked every quote against the downloaded transcript text. Line numbers follow `grep -n` numbering of the `sources/text/` files (corrected on 2026-12-02; see [Verification log](#verification-log)).
- `research/industry/pidilite/data/management-quarterly-headlines.csv` holds 117 rows, one fact per row: quarterly sales, UVG, gross margin, EBITDA margin and VAM price, each with source URL, line number and a derived flag.

Citation keys such as `[T-Q2FY27 L114]` refer to a local text file and line, listed under [Sources](#sources).

## Summary

1. **All 11 transcripts are on the record.** Pidilite publishes every transcript, presentation and press release on pidilite.com. We downloaded all 33 primary documents. No third-party summary was needed.
2. **VAM sets the margin narrative, though by the company's own figures it is a small share of costs.** The CFO gives the quarterly "VAM consumption rate" on every call. It was about USD 830 to 1,022/t from Q1 FY25 to Q4 FY26, then USD 1,370 in Q1 FY27 and USD 1,630 in Q2 FY27. The CFO also says VAM was "under 10% of our raw material consumption" in FY26 [T-Q4FY26 L927]. After the West Asia conflict began, management put inflation across the whole weighted raw-material basket at "40% to 50%" [T-Q4FY26 L408].
3. **Q2 FY27 shows the margin shock.** Standalone gross margin fell 720 bps year on year (to about 47.1%, derived). EBITDA margin fell 430 bps, to 20.4%, the floor of the 20-24% "corridor". Pricing of about 12-15% in the first round, plus another 3-5% now being taken, is management's lever [T-Q2FY27 L119, L406, L408].
4. **R&D is almost absent from the calls.** In 11 calls, "R&D" comes up three times: once about a partner's staffing, once as "started work at R&D place" for electronics, and once as a general strength. No analyst asked about R&D spend. The Chief R&D Officer named in the annual report never appears in any call or presentation. Management frames innovation commercially: pilots, a ₹100 crore target within 3 years, roughly a 70-75% success rate, and "1/3rd" of growth from innovation.
5. **Imported technology through JVs and partnerships is a stated strategy, not a gap.** Named examples:
   - Jowat (hot-melt and pressure-sensitive adhesives)
   - CollTech (electronics adhesives, distribution first)
   - Grupo Puma (UnoFin renders, NeoPro/NioPro tile adhesives)
   - Litokol (Roff Starlike epoxy grout)
   - Tenax (stone and marble care)

   Management says this route makes it "an early mover" and builds "a moat" [T-Q2FY27 L948].
6. **The innovation language turned technical in FY27.** Examples: "fundamental innovations", an "anti-bending" Fevicol (X-PER), a "water-washable medium bodied, low-smell" M-Seal solvent cement [P-Q1FY27 L175] that is "low on VOC and solvents", a waterproofing coat that tolerates moisture (Wonderproof), a PU-based patch coating, and Araldite Wud-X, White-X and Stone-X.
7. **Regulation and compliance pressure is not discussed at all.** CMR, formaldehyde, REACH and BIS never come up in 11 transcripts. VOC appears only as a product benefit. Sustainability appears only as an ESG slide (SBTi alignment, Scope 3, product life-cycle assessments).
8. **Capital allocation is conservative and partnership-led.** Capex is 3-5% of revenue (about ₹570 crore in FY26). Cash is "roughly close to INR 3,000 crores" (Oct 2025). Acquisitions happen only at "substantial value". Management twice ruled out VAM backward integration on economics [T-Q4FY24 L758; T-Q2FY27 L889].

## Source coverage

| Quarter | Call date | Transcript | Presentation | Press release | Who spoke for management |
|---|---|---|---|---|---|
| Q4 FY24 | 2024-05-08 | yes | yes | yes | Bharat Puri (MD), Sudhanshu Vats (MD-designate), Sandeep Batra (ED Finance and CFO) |
| Q1 FY25 | 2024-08-08 | yes | yes | yes | Puri, Vats (MD-designate), Batra |
| Q2 FY25 | 2024-10-24 | yes | yes | yes | Puri, Vats (MD-designate), Kavinder Singh (JMD-designate), Batra |
| Q3 FY25 | 2025-01-23 | yes | yes | yes | Puri, Vats (MD-designate), Singh (JMD-designate), Batra |
| Q4 FY25 | 2025-05-09 | yes | yes | yes | Vats (MD), Singh (JMD), Batra |
| Q1 FY26 | 2025-08-07 | yes | yes | yes | Vats, Singh, Batra |
| Q2 FY26 | 2025-10-31 | yes | yes | yes | Vats, Singh, Batra |
| Q3 FY26 | 2026-02-04 | yes | yes | yes | Vats, Singh, Batra |
| Q4 FY26 | 2026-05-08 | yes | yes | yes | Vats, Singh, Batra |
| Q1 FY27 | 2026-08-05 | yes | yes | yes | Vats, Singh, Batra |
| Q2 FY27 | 2026-10-29 | yes | yes | yes | Vats, Singh, Batra, Amit Agarwal (CFO designate) |

The management lists come from each transcript's cover page. Bharat Puri's last call as MD was Q3 FY25. In that call an analyst said it "has been absolute delight to engage with you" [T-Q3FY25]. From Q4 FY25 the MD is Sudhanshu Vats. In Q2 FY27, Amit Agarwal appears as "Chief Financial Officer Designate" alongside Batra, which suggests a CFO transition [T-Q2FY27 cover page]. The timing of that transition is not stated.

## Quarterly headline numbers (standalone)

All values come from the company's press releases, presentations or call remarks. The full row-level evidence is in `data/management-quarterly-headlines.csv`.

| Quarter | Net sales (₹ cr) | Sales growth YoY | UVG | C&B UVG | B2B UVG | Gross margin | EBITDA margin | VAM (USD/t) | Price/mix gap (derived) |
|---|---|---|---|---|---|---|---|---|---|
| Q4 FY24 | 2,576 | 9% | 15.2% | 12.7% | 25.2% | ~53.0% (derived) | 20.5% | 925 | -6.2 pts |
| Q1 FY25 | 3,134 | 6% | 9.6% | 8% | 18% | ~53.4% (derived, approx.) | 24.6% | 1,022 | -3.6 pts |
| Q2 FY25 | 2,965 | 7% | 8% | 6% | 21% | 53.8% | 24.6% | 980 | -1.0 pts |
| Q3 FY25 | 3,085 | 9.3% | 9.7% | 7.3% | 21.7% | 53.7% | 24.3% | 884 | -0.4 pts |
| Q4 FY25 | 2,839 | 10.2% | 9.8% | 8.0% | 16.4% | 54.6% | 20.6% | ~880 | +0.4 pts |
| Q1 FY26 | 3,467 | 10.6% | 9.9% | 9.3% | 12.6% | 53.4% | 25.6% | 924 | +0.7 pts |
| Q2 FY26 | 3,272 | 10.4% | 10.3% | 10.4% | 9.9% | 54.3% | 24.7% | 883 | +0.1 pts |
| Q3 FY26 | 3,425 | 11.0% | 9.3% | 9.7% | 7.4% | 55.7% | 24.5% | ~830 | +1.7 pts |
| Q4 FY26 | 3,272 | 15.3% | 15.3% | 15.4% | 14.8% | 55.6% | 23.4% | ~840 | 0.0 pts |
| Q1 FY27 | 4,237 | 22.2% | 11.3% | 12.2% | 7.3% | 52.5% | 26.4% | 1,370 | +10.9 pts |
| Q2 FY27 | 3,982 | 21.7% | 10.7% | 11.1% | 9.2% | ~47.1% (derived) | 20.4% | 1,630 | +11.0 pts |

Notes on the table:

- **UVG ("underlying volume growth")** is the company's term, defined as "volume growth including the impact of mix of turnover realization of products sold" [PR-Q4FY24]. Management stresses that it is "not volume growth. This is turnover growth at constant price". Tonnage growth is a "multiple" of UVG [T-Q4FY26 L986].
- **The price/mix gap** is derived as sales growth minus UVG. It is a rough proxy for net pricing. It was negative through FY25, when prices were cut after VAM deflation: "we would have reduced prices, overall, by 5%" [T-Q4FY24 L410]. It jumped to about +11 points in FY27 H1 after the price increases.
- **Derived gross margins:**
  - Q2 FY27: 1 − material costs ₹2,106 cr / net sales ₹3,982 cr [P-Q2FY27]. This is consistent with the CFO's "720 basis points decline" [T-Q2FY27 L119].
  - Q4 FY24: Q4 FY25's 54.6% less the 154 bps improvement the company reported for Q4 FY25.
  - Q1 FY25: approximate, from the statement that Q1 FY26 was "in line with Q1 last year".

  For Q1 FY26, Q4 FY25 and Q3 FY26, the derived formula reproduces the reported percentages exactly. Material costs are cost of materials consumed, plus purchases of stock-in-trade, plus the change in inventories; we checked this against the Q4 FY26 results filing, `sources/text/q4-fy26-results.txt` lines 247-256.
- **The Q3 FY26 EBITDA margin** includes a one-time new-labour-code provision of ₹47 crore (standalone) [T-Q3FY26].
- **Consolidated figures** for net sales and EBITDA margin are in the CSV. In Q2 FY27, consolidated net sales were ₹4,285 crore (+21.1%) and the EBITDA margin was 20.5%.

## 1. Raw materials, VAM and gross margin

### What management says VAM is

- In Q2 FY26 the CFO called VAM "our single biggest raw material" [T-Q2FY26 L121].
- In Q3 FY26 he said "VAM today is maybe even less than 10% of our raw material basket" [T-Q3FY26 L845].
- In Q4 FY26: "if you look at FY '25-26, VAM would be under 10% of our raw material consumption for the company. This year, it would be a different story" [T-Q4FY26 L927].
- In Q2 FY27 an analyst framed VAM as "around 10% of your RM". On crude linkage, the CFO answered: "bulk of our raw materials would be linked to crude, be it raw materials or packaging materials. But the linkage is not instantaneous or not immediate" [T-Q2FY27 L308].

### The cycle as management narrated it

| Phase | Quarters | What management said |
|---|---|---|
| Deflation and price give-back | Q4 FY24 to Q1 FY25 | Gross margin up 691 bps and 465 bps YoY. "Value growth lagged UVG due to pricing actions taken as a result of softer input prices" [T-Q1FY25 L111]. VAM was "very near the bottom" because a major producer had declared force majeure in its US and Mexico plants [T-Q1FY25 L536]. |
| Benign plateau, reinvested | Q2 FY25 to Q3 FY26 | VAM about USD 830-980/t. Margin headroom went into A&SP, which in Q2 FY26 was up nearly 80% YoY in absolute terms [T-Q2FY26 L126]. The company kept margins at the top of the 20-24% corridor rather than exceeding it: "we do not want to pocket all the gains and suddenly make our category very attractive for competition to enter via the back door" [T-Q4FY25 L671]. In Q3 FY26 the CFO attributed the low volatility to "significant capacity expansion in China, and that capacity is not getting consumed locally" [T-Q3FY26 L827]. |
| Shock | Q4 FY26 call (May 2026) | West Asia / Iran conflict. Basket inflation of "40% to 50%" at replacement prices. VAM "hovering around $1,800". A Saudi Arabian VAM supply source was hit, with China as the alternative [T-Q4FY26 L408, L447, L1117]. |
| Pass-through | Q1 FY27 | Price increases "across all categories". Gross margin 52.5% (−90 bps YoY). Margin was cushioned by low-cost inventory and "moderation in scheme", giving an EBITDA margin of 26.4% [T-Q1FY27 L122; inventory carry-over and "moderation in scheme" at L541-547]. |
| Full hit | Q2 FY27 | VAM consumption at USD 1,630, "nearly double" YoY. Gross margin −720 bps. EBITDA margin 20.4%. VAM briefly fell to about USD 900-1,000, prompting rebates, and then rose again. The current price is "around $1,200" [T-Q2FY27 L114, L191, L249]. |

### Pricing mechanics described by management

- **Replacement-margin pricing.** Prices are set off the replacement cost of inputs, not the cost of inventory consumed: "pricing based on replacement margins" [T-Q1FY27 L527]. Local competitors run "one margin" on spot prices because they hold little inventory [T-Q2FY27].
- **Sequence.** First, pass through the absolute rupee increase; restore the margin percentage later: "we will first pass on the absolute increase in our raw material prices in rupee terms in a calibrated fashion" [T-Q4FY26 L410].
- **Quantum.** Fevicol division prices rose about 5% in April 2026 and another 7-9% in early May [T-Q4FY26 L448]. The company-level blended increase was "around 4% to 5%" in April and "another 7% to 8%" in May [T-Q4FY26 L1152]. The first round on high-inflation items totalled 12-15%. Another round on Fevicol and Dr. Fixit took effect on 1 October 2026, with a further 3-5% planned [T-Q2FY27 L406, L408].
- **Competitors follow.** "competition tends to follow us almost to a T" [T-Q1FY27 L302].
- **Inventory buffer.** "about 60 to 75 days cover in terms of raw materials" (Q4 FY25) [T-Q4FY25 L661]. In March 2026 the company carried "much higher than normal covers" for VAM [T-Q4FY26 L476].

### Sensitivity

Management's own arithmetic: "if you have to be at 50% gross margin, you have to price in 2x of the cost increase to be at the same percentage level of margin" [T-Q2FY27 L507]. No formal ₹-per-USD-of-VAM sensitivity was given in any of the 11 calls.

Our rough derivation (approximate, our own calculation):

- FY26 standalone material costs were ₹6,083 crore on net sales of ₹13,437 crore, or 45.3% [P-Q4FY26].
- If VAM is under 10% of material costs, VAM is under about 4.5% of net sales.
- A move in VAM from about USD 880/t to USD 1,630/t (+85%) at constant volumes adds at most about 3.8% of sales, roughly 380 bps of gross-margin pressure before pricing.
- The observed fall was 720 bps (Q2 FY27, YoY), even after double-digit price increases. So non-VAM inputs drove at least as much of the hit. This matches the management statements on crude-linked inputs and packaging.

This is an upper-bound sketch. It ignores FX, inventory timing, mix and the effect of pricing.

### Margin corridor

The EBITDA margin "corridor" of 20-24% is reiterated on every call. The CFO declined to raise the floor, noting that when input costs spiked before, "our margins had indeed fallen into the high teens" [T-Q1FY27 L321]. The MD explained the ceiling: going "really high on margin" "could compromise the growth opportunity" and "open up the segments for competitors" [T-Q2FY27 L849].

## 2. Innovation, R&D, new products and "pioneer" categories

### The portfolio framework, as stated

| Element | Statement | Source |
|---|---|---|
| Core / Growth / Pioneer | Core grows 1-2x GDP. Growth grows 2-4x GDP. Pioneer categories should reach ₹100 crore within 3 years of going national | P-Q2FY27 slide 34; T-Q1FY26 L861 |
| Portfolio shift | From 80% core / 20% growth+pioneer to "55%- 45%" | T-Q4FY24 L912 |
| Innovation share of growth | "2/3rd of our growth should come out of growing the core and 1/3rd should come out of innovation" | T-Q2FY25 L406 |
| Pioneer success rate | "success rate of over 70%-75% is a great success ratio" | T-Q2FY25 L1007 |
| Time to judge a launch | "12 to 18 months" | T-Q4FY24 L509 |
| Dedicated scouting | "2 of our senior most managers who were CEOs of businesses, currently spend 100% of their time identifying new businesses" | T-Q2FY25 L888 |
| Economics of new categories | Gross margin must match the rest of the portfolio. EBITDA is allowed to lag | T-Q4FY24 L919 |

Asked directly for the share of sales from innovation, management declined to give a number. In Q2 FY25: "if I share further detailed information, then I'll be helping my competition" [T-Q2FY25 L409]. In Q1 FY26 an analyst asked again ("could you give us some color on what that number would be for you?" [T-Q1FY26 L915]), and the MD answered with a description of the business model rather than a figure. Press releases say only that innovation "continued to be a significant contributor to the overall revenues" [PR-Q3FY25 L76].

### Launches management highlighted

| Quarter | Product | What management said about it |
|---|---|---|
| Q4 FY24 | Fevicol Ultra / Nail-free Ultra (sealant in a canister); Fevicol Hiper Star (super-premium); Fevikwik range extensions (gel, wet-surface, flexible) | Nail-free Ultra "is actually a different chemistry by the way but it's applicable to multiple substrates" [T-Q4FY25 L394] |
| Q4 FY25 | Fevicol Relam ("laminate over a laminate") | Premiumisation within core |
| Q2 FY26 | Professional Fevikwik range; professional tile adhesive range "with Techno Adapt technology"; NeoPro by Roff (premium tile adhesive) | NeoPro "has come from the Grupo Puma technology" [T-Q2FY26 L746] |
| Q3 FY26 | Fevicryl YUDU kids' art range ("washable"); a liquid additive for floor-levelling screed; Fevicol Shoefix (repairs leather and EVA shoes); FeviSeal sealants | [P-Q3FY26; T-Q3FY26 L501, L507] |
| Q4 FY26 | High-performance footwear adhesive; an adhesive "to bond any substrate to any sheet—including challenging combinations like Acrylic to WPC" | [P-Q4FY26] |
| Q1 FY27 | Fevicol X-PER ("anti-bending"); Fevicol Multi Lock; M-Seal Advanced Solvent Cement ("industry-first water-washable medium bodied, low-smell solvent cement compatible with CPVC, UPVC, PVC pipes") | "fundamental innovations" [T-Q1FY27 L220, L244; P-Q1FY27 L175] |
| Q2 FY27 | Araldite Wud-X, White-X and Stone-X (premium wood and stone); Dr. Fixit Kwik N Ezee ("transparent patch repair waterproof PU Based Coating"); Dr. Fixit Wonderproof; Stainoff | Wonderproof "allows you to sort of do the waterproofing even in some level of moisture and water content" [T-Q2FY27 L360; P-Q2FY27] |

The tone changed in FY27. Before FY27, launches were described as premiumisation and convenience. In FY27 the MD repeatedly calls them "fundamental" or "core" innovations, and attributes technical properties to them: anti-bending, water-washability, low VOC, moisture tolerance [T-Q2FY27 L340].

### How often R&D is mentioned

Searching all 11 transcripts for "R&D", "research", "scientist", "laboratory" and "patent" returned only:

- Q2 FY25. The MD-designate said of CollTech: "they have a very strong inclination on R&D. 20% of the manpower is on R&D" [T-Q2FY25 L306]. This describes the partner, not Pidilite.
- Q4 FY25. The JMD spoke of "Pidilite's strengths that we have with regard to our R&D and our solutioning approach" in construction projects [T-Q4FY25 L500].
- Q2 FY26. On electronics adhesives: "there we've also started work at R&D place" [T-Q2FY26 L592].

The presentations' "Company at a glance" slide lists "5" R&D centres in India and "1" in Singapore [P-Q2FY27]. The press-release boilerplate says "Most of the products have been developed through strong in-house R&D" [PR-Q2FY27 L165].

For context, the annual report shows FY26 R&D spend of ₹117.41 crore (₹110.18 crore recurring and ₹7.23 crore capital), against ₹104.90 crore in FY25 [AR-FY26 L3907-3918]. That is about 0.87% of FY26 standalone net sales of ₹13,437 crore (derived).

The KMP list in the annual report includes a Chief R&D Officer, Shri Anubhav Saxena (around AR-FY26 line 4080). His name and title appear in none of the 33 investor documents.

### Product-development cycle times stated

- Electronics: "The process of all of this is anywhere between 12-24 months. You need to keep developing products with them for their future products" [T-Q3FY25 L828]. Also: "each of the round could be 12 months, 12 to 18 months" [T-Q3FY26 L965].
- UnoFin (render): "reformulated the product also for cost efficiency" [T-Q1FY27 L649].
- Tile adhesives: "These products are susceptible to product inconsistency" without "the right technology, the right level of, let's say, automation" [T-Q1FY27 L415].
- Manufacturing AI: "how we can improve the material variances, particularly in manufacturing" [T-Q2FY27 L573].

## 3. Technology partnerships, imported technologies and JVs

| Partner (as named on calls) | What it brings | Status per management | Key quote / source |
|---|---|---|---|
| Jowat | "technological partnership ... for manufacturing of hot melt adhesives, hot melt pressure sensor's adhesives" | Underpins advanced packaging and conversion growth; relevant to auto and electronics | T-Q3FY25 L519, L529 |
| CollTech ("a Chinese/German company") | Electronics adhesives: "specialized high-precision thermal resistant kind of chemistry portfolio" | Exclusive distributor for India. Application centre in Bangalore (Oct 2024). Cold chain with Snowman. A few commercial and repeat orders. "not going to be material to the size of Pidilite" in 6-12 months; "meaningful ... in 3 to 5 years" | T-Q1FY25 L591; T-Q2FY25 L273, L312; T-Q4FY25 L717; T-Q2FY26 L598 |
| Grupo Puma (a "Spanish company" [T-Q1FY27 L623]) | UnoFin sprayable, breathable exterior render ("15, 20 years of waterproofing"); NeoPro/NioPro premium tile adhesive | UnoFin "has not delivered in line with our expectations so far" (Oct 2025), then "green shoots" (Aug 2026); plant in Rajasthan. NioPro "going beyond 1 plant to 4 plants" | T-Q2FY26 L750; T-Q1FY27 L447; T-Q2FY27 L699 |
| Litokol (country not stated in the 33 investor documents; Italy is [UNVERIFIED]) | Epoxy grout sold as Roff Starlike | "doing very well" | T-Q1FY26 L1051; T-Q3FY26 |
| Tenax | Marble and stone care | Cited as a JV example | T-Q1FY26 L1115 |
| ICA (wood finishes) | Wood finishes, through a domestic subsidiary | "a pioneer, which is now a clear growth category" | T-Q2FY27 |
| Footwear adhesive partner (unnamed) | Footwear adhesives | "another promising one" | T-Q2FY27 L720 |
| Electronics sub-segment partners (unnamed) | — | "we are looking at partnerships in those sub-segments" | T-Q2FY27 L714 |

The CFO stated the model in Q1 FY26: "you get a foreign partner to India, where you contribute your knowledge of the Indian market, your distribution and the partner brings in maybe technology" [T-Q1FY26 L1113]. The JMD added in Q2 FY27: "wherever there's a technology that we can bring in, it helps us to be an early mover in the category" [T-Q2FY27 L948]. The CFO reported that "most of the new products that have come through this joint venture route have gained very good market traction" [T-Q2FY27 L395].

This supports the requester's reading that Pidilite depends on partners for technology. Management presents this as a deliberate strategy, not a weakness.

## 4. B2B vs Consumer & Bazaar; construction chemicals and waterproofing

### Mix

In FY26, Consumer & Bazaar (C&B) was 81.6% of standalone sales and Business-to-Business (B2B) was 18.0%. By product group:

| Product group | Share of FY26 standalone sales |
|---|---|
| Adhesives and sealants | 53.4% |
| Construction and paint chemicals | 22.6% |
| Industrial resins, construction chemicals (project) etc. | 9.7% |
| Art and craft | 5.6% |
| Industrial adhesives | 4.9% |
| Pigments and preparations | 3.4% |

Source: P-Q2FY27, "Industry segment composition".

### B2B

Management describes three B2B divisions: projects; industrial adhesives (including "advanced packaging and conversion"); and pigments, paper and textile emulsions [T-Q1FY25; T-Q3FY25 L362].

B2B UVG peaked at about 18-25% in FY24-FY25. It then slowed as exports fell:

- Q3 FY26: exports UVG −28.8%, domestic B2B UVG +15.6% [P-Q3FY26].
- Q1 FY27: exports UVG −8.4% [T-Q1FY27].

Pigments are "our direct exposure on exports" [T-Q4FY26 L912].

Electronics adhesives:

- Market "could be a billion-dollar market by 2030" [T-Q4FY25 L695].
- Management is mapping "multiple areas of adhesion and thermal conduction" component by component [T-Q2FY26 L618].
- The focus is widening from consumer electronics to auto and EV.

### Construction chemicals

- Tile adhesive (Roff) grew "about 8 to 9x" over 4 years to FY24 [T-Q4FY24 L891]. Penetration is "not more than 25%, at best 30%" [T-Q1FY27 L854].
- Waterproofing: "4 out of 10 homes are doing any form of waterproofing" [T-Q4FY24 L573]. Growth recovered to growth-category rates in FY26 [T-Q4FY26 L1037]. The Nina waterproofing subsidiary's revenue was hit by "environmental challenges in getting work front" (Q4 FY26, Nina down 16%) and by not having "adequate workfront available" (Q2 FY27) [T-Q4FY26 L169-173; T-Q2FY27 L138-139]. Reading these as pollution-related construction bans is our inference [UNVERIFIED]; management did not say so.
- Go-to-market moved to "systems" through Pidilite Professional Solutions, a group that gets the company specified by architects and structural consultants: "we are not trying to offer products, but actually offer systems" [T-Q1FY27 L877].
- Demand mix: "70% comes from repair and renovation, 30% comes from new construction" [T-Q2FY25 L383].

## 5. Regulatory, compliance and sustainability

No transcript, presentation or press release among the 33 documents mentions CMR substances, formaldehyde, REACH, BIS standards or a solvent-free mandate. We searched for VOC, formaldehyde, REACH, toxic, solvent, BIS, Bureau of Indian, CMR, regulat*, eco-friendly, bio-based and life cycle. The only matches were: VOC/solvent as M-Seal product benefits (below); "regulatory developments" in the forward-looking-statement disclaimer of the presentations; one remark that "Hyderabad has a new regulation around construction" as a demand factor [T-Q3FY25 L281]; and "Product Life Cycle Assessments" on the ESG slide.

- **VOC appears only as a product benefit.** M-Seal Advanced: "It's lower on VOC, it's very low on smell, easy to wash off" [T-Q1FY27 L250]. Also: "It's low on VOC and solvents. That is a progressive thing as you go forward" [T-Q2FY27 L354]. Management presents these as a selling point, not a response to a rule.
- **Sustainability appears as a standard ESG slide.** A "Sustainability Journey" slide with 2030 ambitions first appears in the Q2 FY26 presentation [P-Q2FY26 L412-440]; the roadmap-and-KPI version described here appears from Q3 FY26 onward. It covers onboarding value-chain partners, quantifying Scope 3, "Product Life Cycle Assessments" (2025-2027), aligning decarbonisation with SBTi (2027-2029), and 2030 goals. It reports KPIs for FY26 against an FY19 baseline: water-use intensity down 68%, energy-use intensity down 72%, renewable share 48.4%, and volume produced up 247% against Scope 1+2 emissions up 11% [P-Q2FY27 slides 29-30]. No analyst asked about it.

Absence from investor calls does not mean absence of regulatory pressure. The BRSR and the regulatory dossier from other streams should be checked; see Gaps.

## 6. Analyst questions on R&D or margins, and how management answered

| Quarter | Analyst (firm) | Question (paraphrased) | Answer (gist, with quote) |
|---|---|---|---|
| Q4 FY24 | Ritesh Shah (Investec) | Competitor backward-integrating into VAM/VAE: impact? | No advantage: "the economic size of a plant worldwide does not justify a plant in India" [L758] |
| Q1 FY25 | Rishi Mody (Marcellus) | Is VAM at bottom; how far can the 20-24% band hold without hikes? | "very near the bottom"; premium-gap pricing model [L536, L542] |
| Q2 FY25 | Bharat Sheth (Quest Investment) | Innovation turnover index? | "2/3rd ... core and 1/3rd ... innovation"; no more detail [L406-409] |
| Q2 FY25 | Krishnendu Saha (Quantum AMC) | How many pioneer launches failed? | Pilot-first model; 70-75% success [L1007] |
| Q3 FY25 | Latika Chopra (JP Morgan) | Inorganic growth intent? | "conservative and unless we can see substantial value, we don't do stuff" [L462] |
| Q1 FY26 | Jay Doshi (Kotak) | Share of sales/growth from innovation? | Not quantified; described closeness to applicators [L915] |
| Q1 FY26 | Jay Doshi (Kotak) | M&A appetite? | Three tests: customer, channel, chemistry; premium and specialised end [L1096, L1100] |
| Q2 FY26 | Saurabh Kundan (Goldman Sachs) | When will electronics/CollTech be material? | Not in 6-12 months; maybe in 3-5 years; "started work at R&D place" [L592, L598] |
| Q3 FY26 | Tejash Shah (Avendus) | Why is VAM less volatile now? | Chinese overcapacity; benign acetic acid and oil; VAM under 10% of basket [L827, L845] |
| Q4 FY26 | Sonali Salgaonkar (Jefferies); clarification by Percy Panthaki (IIFL) | West Asia impact (Salgaonkar); weighted COGS inflation at current spot prices, and is 40-50% for Fevicol or the whole company? (Panthaki) | MD Vats first gave the figure to Salgaonkar: "inflation is anywhere between 40% to 50%" on the "weighted average raw material basket" [L408-409]; to Panthaki he referred back to it, then confirmed "Weighted average company" [L556-598] |
| Q4 FY26 | Rajeshvari (iThought) | VAM share of the RM basket? | "under 10%" in FY26 [L927] |
| Q1 FY27 | Abneesh Roy (Nuvama) | Do the two launches matter? | "fundamental innovations ... not fringe innovations. They are core innovations" [L220] |
| Q1 FY27 | Abneesh Roy (Nuvama) | Raise the margin floor? | No; margins once fell "into the high teens" [L321] |
| Q2 FY27 | Siddhi Soni (Hansa) | Own VAM plant like a competitor? | "India does not have natural advantage on either ethylene or acetic acid"; brands need not integrate [L889, L902] |
| Q2 FY27 | Tejash Shah (Avendus) | Use the crisis to reset margins higher? | No; keep 20-24% [L841] |

Pattern: the questions concentrate on pricing, VAM, UVG, competition and paints. No question in 11 calls asked about R&D spending, R&D headcount, formulation cost-down programmes, or how much of the margin recovery comes from reformulation rather than pricing.

## 7. Capital allocation: acquisitions vs in-house development

- **Acquisitions.** Puri (Q3 FY25): "cash rich ... also quite conservative"; capture synergies "rather than give them as payment to the person we are acquiring" [T-Q3FY25 L462, L469]. Vats (Q1 FY26): adjacencies must bring something "from a customer ... channel ... chemistry point of view", with a preference for "premium and specialized products" [T-Q1FY26 L1096, L1100]. Puri's earlier adjacency rule: "right to win in at least 2 of the 3", meaning consumer, channel and technology [T-Q2FY25 L876].
- **JVs as an alternative to M&A.** "So the Tenax, Litokol, Grupo Puma, they are all examples in that" [T-Q1FY26 L1115].
- **Cash and capex.** Cash is "roughly close to INR 3,000 crores" (Oct 2025) [T-Q2FY26 L440]. Capex is "3% to 5% of our revenue turnover", about ₹570 crore in FY26 against ₹430 crore in FY25 [T-Q4FY26 L862, L899]. Capex has three buckets: growth capacity; automation and consolidation of core (including a "large plant in West India for our premium white glue and Fevicol" commissioning in Q1 FY27); and new categories [T-Q4FY26 L877].
- **No backward integration into VAM.** Stated in Q4 FY24, Q1 FY27 and Q2 FY27. Pidilite says it "made VAM ourselves in the past" [T-Q4FY24 L758].
- **Other moves.** BuildNext was swapped for a small stake in JSW One: "strategic synergies" [T-Q4FY26 L199]. Pidilite Ventures makes start-up investments ("nothing really to report", Q2 FY26). On Akzo Nobel India's decorative business (Q2 FY25): "at an appropriate time, we will then reply on whether it's an area of interest or not" [T-Q2FY25 L352]. Haisha Paints is still a pilot; "we are not being able to ascertain for ourselves as to what our right-to-win model is" [T-Q3FY26 L945].

## What this implies for a listen-first meeting

The calls show a company that manages chemistry through:

- procurement (inventory cover, multiple sources, replacement-margin pricing);
- formulation and product (premium launches with stated performance claims);
- imported technology (JVs and distributorships).

Management explains all three in commercial terms. R&D leadership is invisible to investors. The parts of the business with the most technical depth (electronics adhesives, hot melts, PU coatings, epoxy systems) are the ones running through partners. That makes the R&D organisation's own agenda, and its budget of about ₹117 crore, the main unknown to learn about in the meeting.

## Opportunity signals for DeepRealm

These are hypotheses about where molecular-scale modelling plausibly matters. They are drawn from what management said, and they are not established needs. Each is flagged for how strongly the calls support it.

| Signal from the calls | Possible molecular-scale question | Strength of evidence | Honest caveat |
|---|---|---|---|
| Raw-material basket inflation of 40-50%, gross margin down 720 bps, "reformulated the product also for cost efficiency" | Screening lower-cost or less crude-exposed monomers, co-monomers, plasticisers or solvents for an equivalent function (e.g. reactivity, hydrolytic stability, compatibility) | Medium: cost pressure is explicit; reformulation is mentioned only twice in 11 calls (UnoFin "for cost efficiency" [T-Q1FY27 L649]; pilots where "We reformulate the product" [T-Q2FY25 L1006]) | Management's stated lever is pricing, not reformulation. Most substitution work is empirical formulation and polymer science, where electronic-structure calculations inform only part of the problem |
| VAM is the "single biggest raw material"; no backward integration | Little: VAM process chemistry belongs to suppliers | Low for DeepRealm | Pidilite does not make VAM. Modelling VAM synthesis would not serve its decisions |
| Low-VOC, water-washable solvent cement (M-Seal Advanced); "low on VOC and solvents" called "a progressive thing" | Solvent-polymer interaction and solvent substitution for PVC/CPVC solvent cements; volatility and solubility trade-offs | Medium: an explicit product direction | Many solvent-selection tasks are handled with Hansen/COSMO-type tools rather than multireference methods. The value of DeepRealm's specific methods here is unproven |
| Moisture-tolerant waterproofing (Wonderproof), PU patch coating (Kwik N Ezee), "anti-bending" wood adhesive (X-PER) | Cure-chemistry kinetics: isocyanate-water competition, crosslinking barriers, hydrolysis and degradation pathways that set durability claims | Medium: properties are named, chemistries mostly not | Pidilite did not disclose the chemistries; the mapping to specific reactions is our hypothesis |
| Electronics adhesives with "thermal conduction"; 12-24 month specification cycles; "started work at R&D place" | Thermal and oxidative degradation, outgassing and bond-strength predictors to shorten qualification iterations | Medium-low: early and partner-led | The technology currently comes from CollTech; in-house R&D is at an early stage |
| JV technology imports (Grupo Puma renders, Litokol epoxy grouts, Jowat hot melts) | Localising imported formulations to Indian raw materials and climates (heat, humidity, monsoon cure) | Medium-low | Partners may own the chemistry and IP; Pidilite may not be free to commission third-party modelling on it |
| Pigments are the main export line | Stability and degradation of organic pigments; process-impurity formation | Low-medium | Pigments are only 3.4% of standalone sales; no call content on pigment R&D |
| Regulation (CMR, formaldehyde, REACH, BIS) | Toxic-species formation and hazard substitution | Not evidenced in the calls | Absent from investor dialogue; check the BRSR and the regulatory stream before assuming any pull |

Overall, the calls support a "reduce iterations and screen substitutes" message better than a "regulatory compliance" message. Even so, management attributes its margin defence to pricing, not R&D. The meeting should test whether R&D owns any cost-down target at all.

## Open questions to ask in the meeting

1. Of the FY27 margin defence, how much is expected from reformulation or raw-material substitution versus pricing? Does R&D carry a cost-down target?
2. Which raw materials besides VAM drove the "40-50%" basket inflation? For which of them would a qualified alternative have changed procurement leverage?
3. The FY27 launches (X-PER, M-Seal Advanced, Wonderproof, Kwik N Ezee, Araldite Wud-X): which were developed in-house, and which came from partners? What took longest in development: chemistry, stability or application testing?
4. For electronics adhesives, what is "R&D place" working on: local formulation, adapting CollTech grades, or new materials? What fails most often in customer qualification?
5. When a JV technology is localised (UnoFin, NioPro, Starlike), who owns the reformulation work, and what limits it (IP, raw-material availability, climate performance)?
6. How are the five Indian R&D centres and the Singapore centre split by mission? Where does computational or modelling work sit today, if anywhere?
7. Is low-VOC/solvent reduction driven by customers, by future regulation, or by the brand? Is there an internal roadmap?
8. What does "material variances" in manufacturing mean? Is batch-to-batch variability a chemistry problem (raw-material lots, side reactions), a process problem, or both?
9. In product-stability and shelf-life testing, which product families have the longest test cycles?
10. How does R&D work with outside partners today (universities, CROs, software vendors)? What has worked and what has not?

## Gaps

- **Analyst questions on R&D are absent.** No analyst asked about R&D in 11 calls, so this record shows how management talks to investors, not how R&D sees itself.
- **No numeric VAM sensitivity.** Management never gave a ₹-per-USD-of-VAM sensitivity. The ~380 bps figure above is our rough derivation.
- **Gross margin levels for Q4 FY24 and Q1 FY25 are derived and approximate.** The Q1 FY25 results PDF (`sources/pdf/concall-results-q1fy25.pdf`) is a scanned image. pdftotext extracted no P&L text and we did not run OCR.
- **Older presentations put the material-cost tables in images.** For Q4 FY24 to Q2 FY26, the text layer has no material-cost table. Gross margins for those quarters come from retrospective statements in later presentations.
- **Investor documents are silent on regulation.** Absence there does not prove absence of regulatory pressure. The BRSR (`sources/text/ar-2025-26-brsr.txt`) and the regulatory stream should be cross-checked.
- **Partner details are not disclosed.** The footwear-adhesive partner and the electronics sub-segment partners are unnamed. The CollTech headquarters is only described as "Chinese/German".
- **Audio and Q&A completeness.** The transcripts are marked "edited to improve readability". Verbatim fidelity to the audio is not guaranteed.
- **Blocked sources.** None. pidilite.com served every PDF directly. NSE/BSE archives and aggregators (Trendlyne, Screener, Quartr) were not needed. Google Scholar was out of scope for this stream.

## Leads not confirmed

- [UNVERIFIED] In the Q4 FY26 call, analyst Abneesh Roy said that Pidilite and JSW had "bidded against each other in paints to acquire Akzo". This is an analyst's assertion. Management neither confirmed nor denied it, and we did not verify it.
- [UNVERIFIED] The competitor that set up VAM/VAE (and PV) capacity is unnamed on the calls. Analysts describe it as "the largest paint company" (Q1 FY27). Its identity and the plant status were not verified in this stream.
- [UNVERIFIED] The exact chemistries behind X-PER ("anti-bending"), Wonderproof and Araldite Wud-X/White-X/Stone-X are not disclosed in the investor material.

## Sources

All documents were retrieved on 2026-12-02/03 from pidilite.com. The investor-relations index is https://www.pidilite.com/investor-relations/financials/quarterly-reports, and each file path below sits under the base `https://www.pidilite.com/content/dam/pidilitecorporatewebsite/financial/quarterly-reports/`. Local copies are in `research/industry/pidilite/sources/pdf/` (PDF) and `research/industry/pidilite/sources/text/` (pdftotext -layout), named `concall-<type>-<quarter>`.

| Key | Document | Path under base URL | Local text file |
|---|---|---|---|
| T-Q4FY24 | Transcript, call of 8 May 2024 | `fy-2023-24/q4/S-E-Intimation-Transcript-of-Earnings-Call-08.05.2024.pdf` | `concall-transcript-q4fy24.txt` |
| T-Q1FY25 | Transcript, 8 Aug 2024 | `fy-2024-25/S%20E%20Intimation-Transcript%20of%20Earnings%20Call-14.08.2024.pdf` | `concall-transcript-q1fy25.txt` |
| T-Q2FY25 | Transcript, 24 Oct 2024 | `fy-2024-25/q2/Analyst%20Call%20Transcript.pdf` | `concall-transcript-q2fy25.txt` |
| T-Q3FY25 | Transcript, 23 Jan 2025 | `fy-2024-25/q3/SE%20Intimation%20-%20Transcript%20of%20Earnings%20%20Call%20-%20Q3%20(1).pdf` | `concall-transcript-q3fy25.txt` |
| T-Q4FY25 | Transcript, 9 May 2025 | `fy-2024-25/q4/se-intimation-transcript-of-earnings-call-q4.pdf` | `concall-transcript-q4fy25.txt` |
| T-Q1FY26 | Transcript, 7 Aug 2025 | `fy-2025-26/q1/se-intimation-transcript-of-earnings-call-q1-fy26.pdf` | `concall-transcript-q1fy26.txt` |
| T-Q2FY26 | Transcript, 31 Oct 2025 | `fy-2025-26/q2/se-intimation%20-earnings-call-q2-%20transcript.pdf` | `concall-transcript-q2fy26.txt` |
| T-Q3FY26 | Transcript, 4 Feb 2026 | `fy-2025-26/q3/se-intimation-transcript-of-earnings-call-q3fy26.pdf` | `concall-transcript-q3fy26.txt` |
| T-Q4FY26 | Transcript, 8 May 2026 | `fy-2025-26/q4/se-intimation-transcript-of-earnings-call-q4fy2026.pdf` | `concall-transcript-q4fy26.txt` |
| T-Q1FY27 | Transcript, 5 Aug 2026 | `fy-2026-27/q1/se-intimation-transcript-of-earnings-call-q1fy2027.pdf` | `concall-transcript-q1fy27.txt` |
| T-Q2FY27 | Transcript, 29 Oct 2026 | `fy-2026-27/q2/se-intimation-transcript-of-earnings-call-q2fy2027.pdf` | `concall-transcript-q2fy27.txt` |
| P-Q4FY24 to P-Q2FY27 | Earnings presentations | e.g. `fy-2026-27/q2/se-intimation-investor-presentation-30th-september-2026.pdf`; `fy-2025-26/q4/se-intimation-earnings-presentation-31-03-2026.pdf`; `fy-2025-26/q3/se-intimation-investorpresentation-feb2026uploadfinal1.pdf`; `fy-2025-26/q2/SE_EarningsPresentation%20-%20Q2%20FY26.pdf`; `fy-2026-27/q1/se-intimation-earnings-presentation-30-06-2026.pdf` | `concall-presentation-<quarter>.txt` |
| PR-Q4FY24 to PR-Q2FY27 | Results press releases | e.g. `fy-2026-27/q2/se-intimation-press-release-30th-september-2026.pdf`; `fy-2024-25/q3/S%20E%20Intimation-Press%20Release-31.12.2024%20(1).pdf`; full list in `data/management-quarterly-headlines.csv` | `concall-press-release-<quarter>.txt` |
| AR-FY26 | Annual Report FY2025-26 (already in repo) | — | `ar-2025-26-full.txt` (R&D expenditure lines 3907-3918) |
| Results Q4 FY26 | Audited results filing, 7 May 2026 (already in repo) | `fy-2025-26/q4/quarterly-results.pdf` | `q4-fy26-results.txt` (standalone P&L lines 238-262) |

Every quote in this dossier appears verbatim in the cited source text; most also appear, with their line numbers, in `research/industry/pidilite/data/management-quotes.csv`. Every number in the headline table appears in `research/industry/pidilite/data/management-quarterly-headlines.csv`, together with a verifying text snippet.

## Verification log

Adversarial fact-check run on 2026-12-02 against the local `sources/text/` files and the pidilite.com URLs. All claims below were re-opened at source.

### Checked and confirmed

| Claim | Result |
|---|---|
| All 125 quotes in `data/management-quotes.csv` | Verbatim in the cited local text (whitespace-normalised match); speaker on every transcript row matches the preceding speaker turn |
| The 14 distinct source URLs in the quotes CSV | All return HTTP 206 `application/pdf` from pidilite.com (range request, 2026-12-02) |
| Call dates and management line-up for all 11 calls (incl. Amit Agarwal as "CFO Designate", Q2 FY27) | Match each transcript cover page |
| Quarterly VAM consumption rates (925, 1,022, 980, 884, ~880, 924, 883, ~830, ~840, 1,370, 1,630 USD/t) | Match CFO/MD remarks; Q1 FY26 figure comes from the Q1 FY27 call ("last year $924") |
| Q2 FY27: net sales ₹3,982 cr (+21.7%), material costs ₹2,106 cr, EBITDA 20.4%, "720 basis points" GM decline, consolidated ₹4,285 cr (+21.1%) / 20.5% | Match P-Q2FY27 L340-346, PR-Q2FY27 L71-99, T-Q2FY27 L114-119. Derived GM 47.1% vs 54.3% a year earlier = 714 bps, consistent with "720" |
| Headline table values sampled (Q4 FY24, Q1 FY25, Q3 FY25, Q1 FY26, Q3 FY26, Q4 FY26, Q1 FY27) and all "price/mix gap" subtractions | Match press releases; arithmetic correct |
| "under 10%" VAM share (CFO, Q4 FY26), "40% to 50%" basket inflation, 12-15% and 3-5% price rounds, Fevicol 5% + 7-9%, blended 4-5% + 7-8% | Match transcripts |
| FY26 R&D spend ₹117.41 cr (capital 7.23 + recurring 110.18) vs ₹104.90 cr FY25; 0.87% of ₹13,437 cr (derived) | Match `ar-2025-26-full.txt` L3907-3918; sales from P-Q4FY26 L313 |
| FY26 material costs ₹6,083 cr = 5,123.67 + 963.57 − 4.00 | Match `q4-fy26-results.txt` L238-262 |
| Shri Anubhav Saxena listed as Chief R&D Officer (KMP table) | `ar-2025-26-full.txt` L4080 and L12437; no mention of Saxena or "Chief R&D" in any of the 33 investor documents |
| "R&D" mentioned only three times in 11 transcripts | Confirmed (T-Q2FY25 L307-308, T-Q4FY25 L501, T-Q2FY26 L593); "research" otherwise only as "consumer research" |
| "5" R&D centres in India, "1" in Singapore | P-Q2FY27 "Company at a glance" slide, L668-682 |
| Segment mix (81.6% C&B, 18.0% B2B; product-group shares) and ESG KPIs (68%, 72%, 48.4%, 247%, 11%) | Match P-Q2FY27 L616-640 and L498-535 |
| Capex ₹570 cr vs ₹430 cr, "3% to 5%"; cash "roughly close to INR 3,000 crores" | Match T-Q4FY26 L863, L900; T-Q2FY26 L440 |
| Partner names (Jowat, CollTech "Chinese/German", Grupo Puma, Litokol, Tenax, ICA) and status quotes | Match transcripts |
| Analyst names and firms in section 6 | Match moderator introductions |
| No mention of CMR, formaldehyde, REACH or BIS | Confirmed by grep over all transcript, presentation and press-release text |

### Corrected

| Original | Problem | Fix |
|---|---|---|
| Every `L<n>` citation to a transcript, presentation or press release, in this file, in `management-quotes.csv` and in `management-quarterly-headlines.csv` | Numbers were counted with Python `splitlines()`, which treats pdftotext form-feeds (page breaks) as extra lines. They drifted up to about 40 lines past the `grep -n` line (one extra line per page break), so later pages were worse (e.g. "under 10%" cited L942, actually L927) | All converted to `grep -n` numbering (131 citations in this file, 125 rows in the quotes CSV, 117 rows in the headlines CSV). Each quotes-CSV row now points inside its quote's span. Annual-report and results-filing line numbers were already correct and were not changed |
| NioPro scaling "from 1 plant to 4 plants" (section 3) | Not verbatim | Now "going beyond 1 plant to 4 plants" [T-Q1FY27 L447] |
| "water-washable, low-smell" (Summary) | Not verbatim; two fragments joined | Replaced with the verbatim "water-washable medium bodied, low-smell" [P-Q1FY27 L175] |
| "Litokol (Italy)" | Country not stated in any of the 33 source documents | Marked [UNVERIFIED] |
| "Grupo Puma (Spain)" | Correct but uncited | Sourced to "a Spanish company" [T-Q1FY27 L623] |
| Nina "affected by pollution-related site stoppages" | Management said "environmental challenges in getting work front"; "pollution" is an inference | Quoted the source; inference marked [UNVERIFIED] |
| Analyst table: "40% to 50%" attributed to a Percy Panthaki question at L415 | The figure was first given to Sonali Salgaonkar (Jefferies); Panthaki asked a follow-up and got "Weighted average company" | Row rewritten with both analysts and correct lines |
| "the matches are listed in the Gaps section" (section 5) | The Gaps section listed no matches | The matches are now listed in section 5 itself, including one transcript use of "regulation" (Hyderabad construction rules, T-Q3FY25 L281) |
| "ESG slide from Q3 FY26 onward" | A sustainability slide already appears in the Q2 FY26 presentation | Wording corrected |
| Opportunity table: "reformulation is mentioned once" | Mentioned twice (T-Q1FY27 L649; T-Q2FY25 L1006) | Corrected |
| Closing note: every quote in the dossier is in the quotes CSV | Some quotes (e.g. "Weighted average company") are only in the source text | Softened to "verbatim in the cited source text; most also in the CSV" |

### Not changed, but note

- The Q4 FY24 and Q1 FY25 gross margins remain derived and approximate, as the dossier already says.
- The ~380 bps VAM sensitivity is the author's own upper-bound sketch. The arithmetic checks out (4.53% × 0.852 ≈ 3.86% of sales, which the dossier rounds to about 3.8%); it is labelled as a derivation.
- The opportunity-signal mappings to specific reactions (isocyanate-water competition, crosslinking, degradation) are hypotheses. The table already labels them as hypotheses; the chemistries behind X-PER, Wonderproof and Araldite Wud-X are not disclosed.
- Outside the scope of this stream, but seen while checking: AR FY26 Technology Absorption says imported "technology to manufacture polyurethane sealants and adhesives" was received in 2023-24 and fully absorbed by FY26 [`ar-2025-26-full.txt` L3902-3905].

