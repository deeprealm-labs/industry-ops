# Scimplify 08: Market Structure and the Economics of Managed Chemical Manufacturing

**Stream:** market structure and business-model economics (the "learn this kind of business" stream).
**Compiled:** 2026-12-11. All figures carry their own as-of date. Indian FY ends 31 March (FY2026 = April 2025 to March 2026).
**Units:** 1 crore = 10 million INR. FX uses ECB reference rates (`sources/api/market-fx-usd-inr-eur.json`, `sources/api/corpfin-usd-inr-frankfurter.json`): USD/INR 85.44 (2025-03-31), 93.83 (2026-03-31), 95.16 (2026-10-14). USD/EUR 0.85106 (2025-12-31).
**Labels:** *(derived)* means my arithmetic. `[UNVERIFIED]` means unsourced. "Third-party snippet" means a search-result excerpt; I could not open the page. "Company claim" means a founder or press-release statement that no filing confirms.
**Data file:** `data/market-benchmarks.csv` (76 rows, one fact per row, with `source_url` and `as_of`).
**Method limit:** the session's shared web-search budget ran out partway through this stream. After that I used only direct fetches of URLs I already had, plus files saved by the other Scimplify streams in `sources/text/`. The gaps this caused are listed in [Gaps](#gaps).

---

## 0. Bottom line

1. **The market tailwind is real, but it is a story about import substitution and diversifying away from China, not about margins.** India consumed about **$220 bn** of chemicals in 2023 and accounts for **3–3.5%** of global consumption. It ran a **~$31 bn chemical trade deficit**, and **30–35%** of its chemical imports come from China (NITI Aayog, July 2025). Policy pushes toward import substitution: PLI for bulk drugs, three chemical parks, and anti-dumping duties. US tariffs went from 50% (Aug 2025) to an 18% reciprocal rate (Feb 2026), and then into legal limbo after the Supreme Court's IEEPA ruling (20 Feb 2026). Ind-Ra put the tariff hit at a "single-digit" revenue decline for the Indian chemical sector.
2. **The money is in owning the chemistry, not in moving the drums.** Indian custom-synthesis and CDMO businesses earn **23–33% EBITDA** on **~60% gross margins**: Divi's 32.6%, Navin Fluorine 32.6%, Sai Life ~30%, Laurus 26.8%, Anupam 23%, all FY2026 (gross margin is known only for Divi's, 61.2% *derived*, and Laurus, 60.4%). Global specialty distributors earn **23.6–25.3% gross margin and 6.1–10.4% EBITA** (Brenntag, IMCD, Azelis, 2025). Indian B2B trading and managed-manufacturing platforms earn **1–8% EBITDA**: Zetwerk's marketplace segment 1.24%, its manufacturing segment 6.03% (FY2026), Infra.Market 7.97% (FY2025). Molbase, a Chinese chemical marketplace, ran a **0.83% gross margin** (H1 2021; a stale data point).
3. **A managed-manufacturing platform is economically a distributor that also takes some manufacturing risk.** It takes title to the goods, pays the contract manufacturer, carries the working capital and owns the quality claim. Its revenue is GMV, not a commission. The way out of distributor margins, which every successful example has taken, is to **move up the value chain** into proprietary processes, owned plants or lending. Zetwerk raised its share of in-house plant GMV from 8.3% to 13.9%. OfBusiness now earns about 55% of its segment profit before tax from lending. Mstack sells under its own brand.
4. **Process chemistry matters more to an intermediary than to anyone else, because the intermediary's margin is thin.** A 5% cut in raw-material cost is worth ~2 points of EBITDA to a Divi's-like CDMO, where raw materials are 38.8% of sales. To a platform with an *assumed* 18% gross margin, a 5% cut in what it pays the partner plant is worth **~+23% of gross profit** *(derived, §6; the two cases use different cost bases, and the platform keeps the saving only if it is not passed on to the plant or the customer)*. One failed scale-up or rejected batch can wipe out the gross profit on several orders. So the intermediary is the buyer with the strongest economic reason to pay for route, impurity and by-product work.
5. **For DeepRealm,** Scimplify-type platforms are most plausibly a **channel or a partner**: a supplier of technical work into their process-development step. They are a weaker direct customer, and they are not a business model to copy wholesale. §9 has the detail.

---

## 1. The market: specialty chemicals and India's position

### 1.1 Size and trade

| Metric | Value | Period | Source |
|---|---|---|---|
| Indian domestic chemicals market | **$220 bn** | CY2023 | NITI Aayog, `sources/text/market-niti-aayog-chemical-industry-2025.txt` L191 |
| India's share of global chemicals consumption | **3–3.5%** | 2023 | NITI L209 |
| Chemical imports / exports | **$75 bn / $44 bn**, deficit **~$31 bn** | 2023 | NITI L625–628 |
| China's share of India's chemical imports | **30–35%** | 2023 | NITI L642: "India imports its highest volume of chemicals from China (30 to 35 percent)" |
| 2030 aspiration | 5–6% of the chemicals global value chain; net-zero trade balance; **specialty exports ~$45 bn** | 2030 | NITI L814, L835–836 |
| India chemical exports | **$34.6 bn**, US share "roughly 13%" (the ~15% figure in the same article is the US share of India's *total* exports) | FY2025 | Ind-Ra via Indian Chemical News, 2025-10-08 |
| India share of US chemical imports | **3.5–4%**; China's share fell to ~10% | 2018–2024 | same |
| Indian chemical sector EBITDA margin | **~14%** (13% average over 4QFY24–3QFY25) | 4QFY25–1QFY26 | same |

NITI Aayog writes that "a high reliance on imports, particularly in petrochemicals intermediates and specialty chemicals, has resulted in a trade deficit of approximately $31 billion" (L217–220). The existing corpus (`research/industry/india-sector.md` §1) already reconciles the competing size estimates: IBEF's $250 bn against Atul's chairman's ~$200 bn growing ~1% in 2025. I do not repeat that here.

### 1.2 China+1: what actually happened

The corpus verdict in `research/industry/india-sector.md` §3 still holds: **China+1 produced enquiries and capex, not sustained margin.** NOCIL, Deepak Nitrite and Atul all reported Chinese dumping and price pressure in their FY2026 annual reports. Three newer data points support it:

- **ICRA's specialty-chemicals update (31 Aug 2026)** describes a recovery led by domestic volumes and capped by "global overcapacity, aggressive competition from Chinese suppliers, tariff-related uncertainties". ICRA projects TD/OPBDITA at 1.3x for FY2027, against 1.5x in FY2026 (https://www.icra.in/Research/ViewResearchReport/7086).
- **Destocking hit the CDMO layer in FY2026.** Cohance's revenue fell ~13% and Aarti Pharmalabs' consolidated revenue fell ~14% (third-party snippets). Even "China+1 beneficiaries" are cyclical.
- **The winners were the companies with proprietary process capability:** Divi's custom synthesis (+20%), Navin's CDMO (+59%) and Laurus' CDMO (+36%), all FY2026 (§2.2). This matches the corpus finding.

For an intermediary like Scimplify, China+1 shows up mainly as **demand from buyers outside India who want a non-Chinese second source**. TechCrunch, interviewing Scimplify's co-founder Sachin Santhosh (2026-10-14), reports that Scimplify "helps customers establish alternative sources for materials whose supply is concentrated in China and a few other countries". Customers outside India rose from under 5% to over half of revenue in ~18 months (company claim; `sources/text/opmodel-techcrunch-2026-10-14.txt` L140–146).

### 1.3 Policy: PLI, parks, anti-dumping

| Instrument | Status | Source |
|---|---|---|
| **No chemicals PLI.** NITI Aayog instead proposes an opex subsidy scheme for 16 import-substitution chemicals plus export targets | Recommendation, July 2025 | NITI L3215–3260 |
| **PLI for bulk drugs (KSMs/APIs)** | Outlay **₹6,940 crore**, FY23–FY29. 38 projects for 28 products commissioned, ~56,800 MTPA, as of Dec 2025. ₹5,210.74 crore invested across 39 projects by June 2026 | PIB / PSU Watch (third-party snippets) |
| **Chemical parks (BHAVYA Rasayan)** | Budget 2026–27: ₹600 crore for three parks, chosen by challenge. Cabinet approved in July 2026: FY27–FY31, outlay **₹3,030 crore** | Business Standard, Deccan Chronicle (third-party snippets) |
| **Anti-dumping (DGTR)** | June 2025: five-year duties on Chinese PEDA, acetonitrile, vitamin-A palmitate and insoluble sulphur. Further probes into ethylene diamine, beta-naphthol and 6-APA | Herald Goa, Mondaq (third-party snippets) |

Anti-dumping duties on Chinese inputs **raise Indian buyers' input costs** and **protect Indian makers' domestic prices**. For a sourcing intermediary they cut both ways: Chinese-origin arbitrage gets harder, and demand for qualified Indian second sources grows.

### 1.4 US tariffs, 2025–2026

| Date | Event | Source |
|---|---|---|
| 2025-08-27 | **50%** on most Indian goods (25% reciprocal + 25% Russia-oil penalty). Pharma exempt. Organic chemicals (~$2.3–2.7 bn exported to the US) at an effective ~54% | NPR, Al Jazeera (third-party snippets) |
| 2025-10-08 | Ind-Ra: "nearly half" of US-bound chemical exports are exempt. Sector impact a "single-digit decline in revenue", up to low teens for some companies. Direct EBITDA impact "limited to 10%-15% of EBITDA margins" | ICN |
| 2026-02-09 | Interim deal: "lower the Reciprocal Tariff on India from 25% to 18%"; extra 25% removed | White House fact sheet (primary) |
| 2026-02-20 | Supreme Court rules 6–3 that IEEPA does not authorise tariffs. Section 122 surcharge of 10% (15% threatened) from 2026-02-24 for 150 days, to ~2026-07-24 | DLA Piper, Thomson Reuters (third-party snippets) |
| After July 2026 | One third-party snippet says a 10% Section 301 duty on India replaced the Section 122 surcharge | `[UNVERIFIED, low confidence]` |

**Effect on India sourcing:** the 50% period (Aug 2025 to Feb 2026) hit organic-chemical and agrochemical exporters, the two biggest US-bound segments. Pharmaceutical inputs were exempt. How India's US tariff position compared with China's after February 2026 is `[UNVERIFIED]`: no source for it was fetched. Scimplify's US run-rate grew **six-fold, from ~$10 M to ~$60 M**, over the year to October 2026, through the tariff turmoil (company claim, TechCrunch). I could not verify the tariff regime in force in December 2026 (see Gaps).

---

## 2. The value chain and where margin sits

### 2.1 The chain

```text
discovery / med-chem      -> process development      -> scale-up / tech transfer -> commercial manufacturing      -> distribution / sourcing
(FTE contracts; CROs)        (route scouting, impurity    (kilo lab, pilot,           (per-kg, per-campaign;          (buy-sell spread; title,
                              control, FTE + per-kg)       validation batches)         CDMO / custom synthesis)        credit, logistics, QA)
```

The corpus (`research/industry/specialty-cdmo.md` §1, §3; `research/industry/scaleup-manufacturing.md` §2) describes the units of work: FTE-month, per-study, per-kg and per-campaign. This section adds **where the margin sits at each step**.

### 2.2 Margin by layer (FY2025–FY2026 actuals)

| Layer | Company | Revenue | Gross margin | EBITDA / EBITA margin | Source / as-of |
|---|---|---|---|---|---|
| Integrated CRDMO (discovery → commercial) | Sai Life Sciences | ₹2,192 cr FY26 | n/a | **~30%** (25% FY25) | third-party snippet, 2026-05 |
| Custom synthesis + generic API | **Divi's** | ₹10,560 cr FY26 | **61.2%** *(derived: raw material 38.8% of sales)* | **32.6%** | PL broker note 2026-05-25 (`sources/text/market-pl-divis-q4fy26.txt`) |
| Fluoro specialty + CDMO | **Navin Fluorine** | ₹3,314 cr FY26; CDMO 16% (+59%) | n/a | **32.6%**, guide "30%+" | ICICI Securities note dated 2026-04-30 (`sources/text/market-icicidirect-navin-q4fy26.txt` L28–37, L59) |
| Generic API + CDMO | **Laurus Labs** | ₹6,813 cr FY26; CDMO ₹2,080 cr (+36%) | **60.4%** | **26.8%** | Indian Pharma Post 2026-05-01 |
| Custom synthesis (agro, pharma, performance) | **Anupam Rasayan** | ₹2,384 cr FY26 (+65%) | n/a | **23%** incl. other income (28% FY25) | ICN 2026-05-25 |
| API + CDMO | Aarti Pharmalabs | ~₹1,819 cr FY26 (−14%); CDMO ₹276 cr | n/a | Q4 standalone 23.1% (31.2% a year earlier) | third-party snippet |
| CDMO (ex-Suven) | Cohance | ~₹2,270 cr FY26 (−13%) | 70.8% | ~21% adj.; Q1 FY27 2.2% (single source) | third-party snippet |
| Indian chemicals, sector average | — | — | — | **~14%** | Ind-Ra, 2025-10 |
| Global specialty distributor | **Brenntag** | €15.2 bn 2025 | **25.3%** *(derived)* | EBITA **6.1%** *(derived)* | annual report |
| Global specialty distributor | **IMCD** | €4.78 bn 2025 | **25.0%** | EBITA **10.4%** *(derived)* | release (snippet) |
| Global specialty distributor | **Azelis** | €4.1 bn 2025 | **23.6%** | adj. EBITA **10.0%** | press release 2026-02-19 |
| Managed manufacturing (owned + partner plants) | **Zetwerk, manufacturing segment** | ₹9,375 cr FY26 | n/a | **6.03%** | Inc42 2026-10-23 |
| B2B trade / marketplace | **Zetwerk, ecosystem segment** | ₹6,539 cr FY26 | n/a | **1.24%** | Inc42 2026-10-23 |
| B2B construction-materials platform | Infra.Market | ₹18,472 cr FY25 (gross revenue) | n/a | **7.97%** | Entrackr 2026-01-12 |
| Chemical marketplace (China) | Molbase | RMB 1,461 m H1 2021 | **0.83%** | loss | SEC 6-K (`sources/text/competitors-molbase-6k-h1-2021.txt`) |
| Chemical managed-manufacturing platform | **Scimplify** | ₹204.3 cr FY25 (~$23.9 M *(derived)*) | not disclosed | net margin **−12.4%**; est. EBITDA −₹21.1 cr | Inc42 DataLabs (MCA-derived), `sources/text/corpfin-inc42-financials.txt` |

**How to read this table:**

- **Gross margin is ~60% where the company owns the process and the plant**, ~24% where it owns the customer relationship and the technical service but not the molecule, and **low teens or less** where it resells undifferentiated goods. For Zetwerk, purchases of stock-in-trade plus materials consumed were ~87% of FY2026 revenue *(derived crude spread ~13%, ignoring inventory change)*. For FY2025 the figure was 87.8% *(derived: Entrackr cost of materials ₹11,232 cr / gross revenue ₹12,798 cr)*, or 86.8% on Inc42's restated continuing-operations basis *(derived: (₹6,800 + ₹3,036 cr) / ₹11,331 cr)*.
- **Distributors turn 24–42% of gross profit into EBITA** (Brenntag 24.3%, IMCD 41.7% *(derived)*, Azelis 42.4%). If a managed-manufacturing platform's gross margin is in the high teens, its mature EBITDA should land at about **4–8%** *(derived: 18% × 24–42%)*. Zetwerk's 6.03% manufacturing margin and Infra.Market's 7.97% fall in that range.
- **Valuation follows margin structure.** Divi's trades at **17.0x EV/sales** (FY26, PL note at CMP ₹6,887; 16.9x in the note's own financials table). Scimplify's October 2026 round was valued at a **reported** $250 M post-money: TechCrunch cites "a person familiar with the transaction", and the company "declined to disclose its valuation". Sacra restates that figure as **~1.25x the claimed $200 M run-rate** (third-party, fetched 2026-12-11). Both numerator and denominator are unconfirmed. Investors are paying distributor-like multiples for the platform and CDMO-like multiples for owned chemistry.

### 2.3 Who captures the step-up

Moving from "trading" to "making the molecule" roughly **multiplies the gross margin by 2.5–4.5x** (≈13–25% to ≈60%) *(derived)*. Two things gate that step: process know-how and regulatory or customer qualification of the site. That is why each platform in §5 tries to move up the chain, and why Scimplify publicly offers route scouting and process development (§7).

---

## 3. Why buyers use an intermediary, and why manufacturers accept one

### 3.1 Buyer side

| Reason | Evidence | Strength |
|---|---|---|
| **Supplier-qualification cost and time** | Qualifying one cGMP supplier takes 2–6 months (Thermo Fisher flyer). A specialty-chemical qualification was cut from 14 to 9 months (consultancy case). Distributor estimate for routine switches: 4–12 weeks (TCC). Quality, procurement, operations and regulatory or EHS each sign off | Third-party snippets from vendors with an interest. Directionally consistent |
| **Cost to serve small or low-volume buyers** | BCG (2016): suppliers "have realized that low-volume customers have a high cost to serve (after taking into account factors such as sales, stocking and transportation costs, and credit risks)" | Consultancy, dated |
| **Technical service that producers will not provide** | BCG (2018): distributors offer "technical support, formulation services, proprietary compounds, laboratory access". Azelis has "over 70 specialised application" labs (`sources/text/market-azelis-integrated-report-2025.txt` L513, L686; the lab network first reached 70 in 2023, L361–362) | Medium |
| **China dependency / second sourcing** | 30–35% of India's chemical imports come from China (NITI). Over 70% of bulk-drug needs are imported from China (government estimate cited by India Briefing, third-party snippet). Scimplify positions itself as an alternative source for China-concentrated materials (TechCrunch) | High for the fact; the buyer motive is a company claim |
| **Documentation, quality and compliance** | `[UNVERIFIED as a buyer motive]`. The only cited evidence is supplier-facing: Scimplify's lab-network page promises *partner labs* "expert assistance with documentation and compliance certification" (`sources/text/opmodel-site-labs.txt` L48) | Company claim; supplier-side, not buyer-side |
| **Credit** | OfBusiness built a lending arm, Oxyzo: AUM ₹10,706 cr (Mar 2026), >60,000 borrowers, ~55% of segment PBT, FY26 (Inc42 2026-10-30). An earlier Inc42 report (2026-07-29, `sources/text/competitors-ofbusiness.txt`) gives Oxyzo AUM ₹11,822 cr: unreconciled. Commerce volume and credit come as a bundle | Medium |
| **Minimum order quantity (MOQ)** | The intermediary aggregates small orders against a plant's minimum batch | `[UNVERIFIED]`. I found no sourced data |

### 3.2 Manufacturer side

| Reason | Evidence |
|---|---|
| **Fill idle capacity / demand** | Scimplify co-founder (ICN interview, June 2025): the company "enabled multiple manufacturing units to reach profitable utilization levels" (company claim, `sources/text/opmodel-icn-salil-interview-2025-06.txt` L88). Atomgrid says it uses "underused MSME capacity" (third-party snippet; not found in any saved source file, `[UNVERIFIED]`). Hitachi Ventures' MD, investing in Scimplify, said India's capacity "sits underused" (investor claim, `sources/text/funding-globalventuring-2026-10-hitachi.txt` L105) |
| **Export access** | Customers outside India are >50% of Scimplify revenue (company claim). Atomgrid derives "over 50% of its revenue from exports" (company claim via Entrackr 2026-01-13, `sources/text/competitors-atomgrid-entrackr-2026-01.txt`). Elchemy calls itself a "marketplace and distribution platform" for Indian manufacturers (`sources/text/competitors-elchemy-inc42.txt`) |
| **Working capital / prompt payment** | Scimplify's partner-lab page repeats "Get paid promptly" (`sources/text/opmodel-site-labs.txt` L71). The platform pays the small manufacturer early, waits for the foreign buyer to pay and funds the gap |
| **Outsourced sales and marketing** | Azelis: growth is "driven by increased outsourcing from principals to distributors, as well as an increasing demand for technical support and reformulation services" (L797–801). BCG: distributors help suppliers "reach new customers" and "enter new markets" |

**Implication:** the intermediary sells three things: **trust** (qualification, QA, documents), **liquidity** (credit both ways) and **matching** (finding the right plant). Only the first creates defensible margin. Liquidity is a lending business. Matching gets disintermediated (§4).

---

## 4. How B2B industrial marketplaces and managed-manufacturing platforms fail

| Failure mode | Mechanism | Evidence |
|---|---|---|
| **Disintermediation (leakage)** | Once buyer and plant know each other, the platform's fee is pure cost to both | a16z (Li Jin, 2020-02-18): users "complete the transaction outside of the platform". Point Nine (2020-10-22): "buyers have a tendency to fall back on their established supplier base" and "since the average order values are so high there is a reluctance to pay high take rates". **Knowde** began by taking "a commission on each transaction" (snippet). By Aug 2020 suppliers paid "a flat fee to create its online storefront" (Digital Commerce 360, quoted by Contrary), and by Dec 2023 it was "free for buyers" with all revenue from sellers plus a premium tier (Contrary Research) |
| **Low take rate / no margin** | Commodity matching earns a tiny spread | **Molbase**: 0.83% gross margin in H1 2021 (0.10% in H1 2020); revenue fell 67% *(derived)*, RMB 4,438 m → 1,461 m. **Zetwerk ecosystem segment:** 1.24% adjusted EBITDA. a16z: take rates range from "low single digits to the mid-30s", higher for managed marketplaces |
| **Working capital** | The platform takes title and pays suppliers before it collects from buyers | **Zetwerk** FY26 operating cash *outflow* ₹682 cr (₹386 cr FY25) despite 40% growth. **Infra.Market** finance cost +45% to ₹805 cr in FY25. Distributor benchmarks: Azelis NWC 14.1% of revenue (51 days); Brenntag working capital 12.5% of sales *(derived)* |
| **Growth before unit economics** | GMV can be bought | **Udaan**: revenue −40% in FY23 (Inc42 2026-10-15; Entrackr's figures imply ~−43% on gross revenue), losses ₹4,805 cr over FY23–FY25 *(derived: ₹2,075.9 + ₹1,674.1 + ₹1,055.4 cr, Entrackr and Inc42; FY22 loss not verified)*. **Moglix** FY26: ₹6,129 cr revenue, ₹160 cr loss, ~99% product sales. **Zetwerk** FY26 loss ₹1,606 cr, including ₹836 cr exceptional charges and a ₹453 cr impairment of a discontinued unit |
| **Platform shutdowns** | Even corporates with buyers and suppliers in-house could not make a chemical marketplace pay | **CheMondis** (Lanxess) closed its marketplace on 1 May 2026 (CHEManager 2026-05-06, `sources/text/competitors-chemondis-shutdown-chemanager.txt`) |
| **Quality liability** | In a managed model the platform is the "only contractual supplier" (Point Nine on Laserhub), so it owns the claim when a partner plant fails spec | Sacra on Scimplify: "winning an initial development project does not guarantee those orders will reach commercial scale". I found **no public case** of a chemical platform's quality write-off: gap |
| **Customer concentration (and supplier concentration)** | B2B demand is concentrated, and buyers push take rates down | Point Nine: "B2B marketplaces risk having a much more concentrated demand base". **Syngene** Q1 FY27 revenue −16% after losing one large-molecule client (`research/industry/specialty-cdmo.md` §2). **Azelis**: 33.3% of revenue from its top-10 principals. **Zetwerk**: top-10 suppliers were 38.18% of FY26 expenses |
| **Cycle and destocking** | Intermediaries carry inventory into downturns | Cohance FY26 revenue −13% and Aarti Pharmalabs −14% on destocking (snippets). IMCD's gross margin fell partly from "higher additions to provisions for slow-moving stocks" (call snippet) |

**The pattern that survives:** every surviving platform has **moved one layer up the value chain**:

- **Zetwerk** cut third-party-sourced revenue from 96.51% to 80.46% of manufacturing revenue (FY24→FY26) and raised in-house plant GMV from 8.3% to 13.9%.
- **OfBusiness**: "Trading brings scale, manufacturing helps improve margins" (Inc42), and its lending arm earns more pre-tax profit than commerce.
- **Mstack**: "We are building our own brand where buyers come to the Mstack platform and buy chemicals under the Mstack brand". It says ~20% of revenue comes from its own IP-generated chemicals (company claim, Inc42 2024-10-03).
- **Knowde** moved to supplier software.

---

## 5. What investors underwrite

### 5.1 The metrics

| Metric | What it tests | Public benchmark found |
|---|---|---|
| **GMV / revenue growth** | Demand and supply liquidity | Scimplify FY25 revenue +1,018.7% (₹18.3 → ₹204.3 cr, MCA-derived). Run-rate "tripled" to ~$200 M by Oct 2026 (company claim) ≈ **₹1,903 cr annualised** *(derived at 95.16)* |
| **Gross margin / take rate** | Value added per transaction | Distributors 23.6–25.3%. Zetwerk crude ~13% *(derived)*. Molbase 0.83%. Scimplify: not disclosed (Sacra: revenue reflects "a chemical supply business with production costs") |
| **Contribution margin** (gross margin minus freight, testing, packaging, payment and financing costs) | Whether each order makes money | Not publicly disclosed by any Indian platform I found. Illustrative model in §6 |
| **Repeat revenue / cohort retention** | Stickiness; protection against disintermediation | Zetwerk: **80.15%** of FY26 revenue from repeat customers. Scimplify: "repeat orders from global players" (company claim) |
| **Working capital and cash conversion** | Whether growth consumes cash | Zetwerk OCF −₹682 cr FY26. Azelis NWC 14.1%. IMCD cash conversion 91.4% |
| **EBITDA path** | Operating leverage | Scimplify: "EBITDA-positive for the past two months", PAT-positive expected Oct 2026 (company claim, TechCrunch 2026-10-14; no filing confirms it). FY25 expenses were 112% of revenue *(derived: 229.7 / 204.3)* |
| **Customer concentration / end-market mix** | Fragility | Scimplify: energy, electronics and defense ~45–50% of revenue, up from <15% (company claim) |

### 5.2 What the multiples say

| Business | Multiple | Source |
|---|---|---|
| Divi's (custom synthesis + API) | EV/sales **17.0x** FY26 | PL note 2026-05-25 |
| Scimplify (managed manufacturing) | ~**1.25x** claimed run-rate (reported $250 M post / claimed $200 M) | Valuation: TechCrunch 2026-10-14, unnamed source, company declined to confirm; ratio computed by Sacra (third-party) |
| Mstack | $90–100 M valuation at the Oct 2024 Series A (Reuters via Entrackr, unconfirmed by company) | `sources/text/competitors-mstack-2024-2025.txt` |
| Zetwerk IPO, 2026-10-23 | "the listing itself was not at a massive premium" | Inc42 |

**Reading:** investors underwrite these platforms as **fast-growing distributors with an option on becoming CDMOs**. The option has value only if the platform builds proprietary process capability or owned capacity. Distributor multiples (Brenntag, IMCD, Azelis EV/sales) were not fetched in this pass: gap.

---

## 6. Unit economics of a managed-manufacturing order (illustrative)

**Every line below is an assumption** anchored to the benchmarks above. It is a thinking tool, not Scimplify's actual P&L.

| Per ₹100 of revenue | Value | Anchor |
|---|---:|---|
| Paid to partner plant (raw materials + conversion) | 82 | Zetwerk materials ~87% of revenue *(derived, FY25–FY26)*; distributors ~75% |
| **Gross margin** | **18** | Between Zetwerk's ~13% and distributors' 23.6–25.3% |
| Freight, testing/QC, packaging, insurance | 4 | `[UNVERIFIED assumption]` |
| **Contribution margin before financing** | **14** | derived |
| Working-capital carry: 20% of revenue × 11% cost of funds | 2.2 | `[UNVERIFIED assumption]`. Azelis NWC 14.1%; exporters carry longer receivables |
| **Contribution after financing** | **~12** | derived |
| Opex (scientists, sales, tech, G&A) at maturity | 10–14 | Distributor conversion of 24–42% means opex is 58–76% of gross profit |
| **Mature EBITDA** | **~4–8** | Matches Zetwerk manufacturing 6.03% and Infra.Market 7.97% |

**Sensitivities** *(all derived from the assumptions above)*:

- **+1 point of gross margin = +5.6% gross profit** (1/18).
- **A 5% reduction in partner cost of goods** (better route, yield or solvent recovery; 82 → 77.9) lifts gross margin from 18% to 22.1%: **+23% gross profit**. At a Divi's-like CDMO, raw materials are 38.8% of sales, so the same 5% saving on raw materials alone adds ~1.9 points of EBITDA. The **relative** value to the thin-margin intermediary is several times higher.
- **One failed batch:** on a ₹1 crore order at 18% gross margin (₹18 lakh gross profit), a rejected batch that costs ₹50 lakh to remake wipes out **~2.8 orders' worth of gross profit**. Partner-plant execution risk is the platform's largest single unit-economics exposure. This links directly to §7.
- **Working capital:** each extra 30 days of receivables on ₹100 of annual revenue adds ~₹8.2 of working capital (100 × 30/365), costing ~0.9 points of margin at 11% *(derived)*. That is why platforms add lending (OfBusiness) or trade credit insurance.

---

## 7. Where technical services create value, and who pays for them today

### 7.1 Where molecular-scale chemistry sits in the chain

| Step | Technical problem | Who pays today | Unit of payment | Source |
|---|---|---|---|---|
| Route scouting | Find a manufacturable route, choose the regulatory starting material | Innovator (pharma or agro) pays a CDMO or CRO. Generic and specialty makers do it in-house | FTE-month + per-kg deliverable. Typically 2–6 months, 1–3 FTE | `research/industry/specialty-cdmo.md` §1; `research/industry/scaleup-manufacturing.md` §2.1 |
| Process development and optimisation | Yield, cycle time, solvent and catalyst recovery: cost of goods | Same; also **bundled free** by CDMOs and platforms to win manufacturing | FTE or fixed fee; often a loss-leader | Sacra on Scimplify ("earn a margin for solving process development, factory selection, quality assurance, and delivery together") |
| Impurity control / by-products | Spec failures, genotoxic impurities, batch rejection | Whoever holds the quality claim: the CDMO, or in a managed model the **platform** | Usually internal cost; rarely an explicit purchase | `research/synthesis/06-first-deal.md` §0–1 |
| Tech transfer | Package a process that a stranger's plant can run | The sponsor (CDMO side) or the platform (when it moves an order to a partner plant) | Per-project | `research/industry/specialty-cdmo.md` §5 |
| Application / formulation | Make the ingredient work in the customer's product | **Distributor or producer, free to the buyer**, recovered in gross margin | Embedded in price | Azelis ~70 labs; BCG 2018 |

### 7.2 How big is the prize per project?

- **Cost-of-goods structure:** raw materials are often 25–50% of API cost of goods, and conversion cost 20–50%. Conversion cost is usually the largest single line (`research/industry/scaleup-manufacturing.md` §2.4; partly `[UNVERIFIED]` rules of thumb). Divi's actual raw-material share is 38.8% of sales (FY26).
- **Savings from route changes:** 2–5% for niche drugs and 5%+ for generics, per Neuland slides (vendor figure, third-party snippet). A EUROAPI case cut costs by >50% by switching from a homogeneous precious-metal catalyst to a recyclable heterogeneous one (vendor case study, third-party snippet).
- **Indian chemical R&D budgets are small.** R&D runs 0.3–1.5% of revenue at most listed Indian chemical companies, and none of 20 FY2025–26 annual reports mention molecular-modelling software (`research/industry/india-sector.md` §0). The buyer that most needs process insight often has the least budget for it.

### 7.3 What the platforms themselves do

- **Scimplify** markets CRO services: "Our R&D capabilities include route scouting, process optimization, and advanced analytical support", plus "impurity profiling, and cost-effective scale-up strategies" (company site, `sources/text/opmodel-site-research.txt` L53 and L50). It employs "about 340 people, including roughly 70 scientists" (TechCrunch 2026-10-14, citing the company; `sources/text/opmodel-techcrunch-2026-10-14.txt`). It also runs an external **lab network** that onboards third-party labs onto projects and pays them ("Get paid promptly", `sources/text/opmodel-site-labs.txt`).
- **Mstack** built "Chemstack AI", which includes a retrosynthesis ranker, "MSTACK RetroRank", with company-claimed 72.6% top-1 accuracy, plus Bayesian experiment optimisation. It runs Hyderabad labs with 25+ scientists (company claim, `sources/text/competitors-mstack-2024-2025.txt`).
- **NuSynth** (seed ₹36.5 cr, Oct 2026) pitches "proprietary processes from India that can deliver superior economics" on an asset-light partner model (`sources/text/competitors-nusynth-inc42-2026-10.txt`).

**Conclusion:** in this business, technical services are **the mechanism for climbing out of distributor margins**. They are mostly **funded internally as cost of sales or R&D**, not bought as a separate product. The platform pays for them because each failed scale-up or rejected batch lands on its own thin margin (§6).

---

## What this teaches about the business model

1. **Revenue is GMV, so judge it on gross profit.** A $200 M run-rate (company claim) at an *assumed* 18% gross margin is ~$36 M of gross profit *(derived; Scimplify's gross margin is not disclosed)*. That is a distributor-scale business, not a software-scale one.
2. **The economic engine is a spread plus services, financed by working capital.** The margin structure converges on the distributor's: ~20–25% gross, 6–10% EBITA. It falls below that if the platform cannot differentiate on quality and technical service.
3. **Defensibility comes from moving up the chain:** proprietary processes, qualified owned or dedicated capacity, documentation and quality systems, or credit. Pure matching gets disintermediated: Knowde moved to seller fees, CheMondis shut, Molbase earned <1% gross margin.
4. **Concentration of end-markets and customers is the hidden risk.** Scimplify's move to energy, electronics and defense (45–50% of revenue, claimed) is a strength in demand terms and a concentration in risk terms.
5. **India-specific tailwinds** (China+1, anti-dumping, parks, PLI for KSMs) feed *demand* for qualified Indian second sources. They do not repair the margins of commoditised Indian chemistry, which faces Chinese overcapacity (ICRA Aug 2026; NOCIL, Deepak and Atul in `research/industry/india-sector.md` §3).
6. **Process chemistry is worth most to the party with the thinnest margin and the quality liability.** In a managed model, that party is the platform.

---

## Relevance to DeepRealm

The honest options, ranked:

| Role | Assessment |
|---|---|
| **Channel / partner (most plausible)** | Scimplify already outsources lab work to a vetted external lab network and sells route scouting and impurity profiling to its customers. DeepRealm could act as a **computational "lab" inside that network**, supplying reaction-barrier, by-product and impurity-pathway triage on platform projects before a partner plant runs the batch. The platform's economics (§6) make the failed batch its own loss, so pre-batch triage has a clear buyer inside the platform. The ₹3–6 lakh fixed-price triage in `research/synthesis/06-first-deal.md` equals ~17–33% of the gross profit on a ₹1 crore order at 18% *(derived)*. The pitch must therefore target **one high-value or high-risk scale-up**, not routine reorders. |
| **Direct customer (possible, narrower)** | The process-development teams at Scimplify, Mstack, Atomgrid and NuSynth are the internal buyers. Risk: Mstack is building its own AI retrosynthesis stack, and route-ranking ML is becoming a feature platforms build themselves. DeepRealm's first-principles barriers and side-reaction pathways sit **below** that ML layer, which differentiates them but needs to be proven on a named failure. |
| **Competitor** | Weak overlap. DeepRealm does not take title, run plants or carry working capital. Overlap exists only if a platform markets "AI-designed processes" as its own differentiation. |
| **Model to copy** | **No, not wholesale.** The managed-manufacturing model is a capital- and working-capital-heavy distribution business with 4–8% mature EBITDA (§6). The part worth copying is the **climb**: use technical work to earn the right to an outcome-linked share, for example a fee per qualified process or a royalty per kg on a route DeepRealm improved. That is how platforms escape distributor margins. |
| **None** | If DeepRealm cannot show a retrospective hit on a real batch failure, platforms will treat it as optional R&D spend. Indian chemical R&D budgets are 0.3–1.5% of revenue. |

---

## Open questions

1. What is Scimplify's actual gross margin? Its FY2026 MCA filing (year to March 2026) was not available on any aggregator I could reach.
2. Who bears a rejected batch under Scimplify's partner contracts, the platform or the partner plant? Is there a quality agreement template?
3. How much of Scimplify's revenue is technical services (CRO and process development fees) versus product supply? Is process development charged or bundled?
4. What US tariff regime applies to Indian organic chemicals in December 2026: the 18% reciprocal rate, MFN plus a Section 301 duty, or a signed BTA tranche?
5. Do Indian managed-manufacturing platforms use trade credit insurance or receivable financing, and at what cost?
6. What EV/sales and EV/EBITDA multiples do Brenntag, IMCD and Azelis trade at as of December 2026? These benchmark the "distributor floor" valuation.

## Gaps

- **Web-search budget exhausted mid-stream.** Not obtained as a result: distributor EV multiples; Indian chemical distributor margins (listed Indian traders); a primary FY2026 chemical export figure from the Commerce Ministry; the current US tariff on Indian chemicals; any analyst essay from The Ken, Bessemer or NFX; and Sacra's managed-marketplace research beyond the Scimplify page.
- **CDMO figures for Aarti Pharmalabs, Cohance, Sai Life and PI Industries** are third-party aggregator snippets with unit inconsistencies. Verify against NSE/BSE filings.
- **IMCD 2025** figures come from release snippets. The Euronext page body was not retrievable.
- **PIB and Business Standard returned 403.** PLI and chemical-park figures are third-party snippets of those releases.
- **India FTE rates for chemistry CROs** remain `[UNVERIFIED]`, the same gap as `research/industry/specialty-cdmo.md` §13.
- **No public chemical-platform quality write-off** was found to quantify quality liability.
- **Contribution margin** is not disclosed by any Indian platform. §6 is an assumption-based model.

### Leads not confirmed `[UNVERIFIED]`

- India's MSME payment rule (Income Tax Act s.43B(h), 45-day payment to registered MSMEs, effective FY2024) may push platforms to pay small manufacturers faster, which worsens working capital. `[UNVERIFIED]`, from memory; not fetched.
- A US Section 301 duty of ~10% on India after July 2026 (third-party snippet only). `[UNVERIFIED]`
- Bizongo had a layoff of 100 people in January 2026 (layoff-tracker snippet, no source). `[UNVERIFIED]`

## Sources

Local files (fetched 2026-12-11 unless stated):

- `sources/text/market-niti-aayog-chemical-industry-2025.txt` (PDF `sources/pdf/market-niti-aayog-chemical-industry-2025.pdf`): https://www.niti.gov.in/sites/default/files/2025-07/NITI-Aayog-Chemical-industry-report.pdf (July 2025)
- `sources/text/market-pl-divis-q4fy26.txt`: https://plindia.com/ResReport/DIVI-25-5-26-PL.pdf (2026-05-25)
- `sources/text/market-icicidirect-navin-q4fy26.txt`: https://www.icicidirect.com/mailcontent/idirect_navin_q4fy26.pdf (dated 2026-04-30)
- `sources/text/market-azelis-integrated-report-2025.txt`: https://a.storyblok.com/f/329380/x/b88fba9c03/azelis-group-nv-integrated-report-2025.pdf
- `sources/text/market-brenntag-fy2025.txt`, `market-imcd-fy2025.txt`, `market-azelis-fy2025.txt`, `market-zetwerk.txt`, `market-ofbusiness-infra-market.txt`, `market-cdmo-results-fy26.txt`, `market-policy-tariffs.txt`, `market-point-nine-b2b.txt`, `market-a16z-glossary.txt`, `market-bcg-distribution.txt`, `market-knowde.txt`, `market-scimplify-unit-signals.txt`
- `sources/api/market-fx-usd-inr-eur.json`: https://api.frankfurter.dev/
- Other-stream files cited: `sources/text/corpfin-inc42-financials.txt`, `opmodel-techcrunch-2026-10-14.txt`, `opmodel-site-research.txt`, `opmodel-site-labs.txt`, `opmodel-icn-salil-interview-2025-06.txt`, `competitors-molbase-6k-h1-2021.txt`, `competitors-chemondis-shutdown-chemanager.txt`, `competitors-mstack-2024-2025.txt`, `competitors-elchemy-inc42.txt`, `competitors-nusynth-inc42-2026-10.txt`
- Corpus: `research/industry/india-sector.md`, `research/industry/specialty-cdmo.md`, `research/industry/scaleup-manufacturing.md`, `research/synthesis/06-first-deal.md`

Web (as-of dates as given in the text):

- Brenntag key figures: https://annualreport.brenntag.com/en/to-our-shareholders/key-financial-figures; preliminary FY2025: https://corporate.brenntag.com/en/media/news/brenntag-se-publishes-preliminary-results-for-the-fiscal-year-2025.html
- IMCD FY2025: https://live.euronext.com/en/products/equities/company-news/2026-02-18-imcd-reports-ebita-eur-498-million-2025; https://www.european-coatings.com/news/markets-companies/imcd-reports-2025-ebita-decline-despite-revenue-growth-and-acquisitions/
- Azelis FY2025: https://www.azelis.com/en/news/full-year-2025-results-azelis-delivers-strong-cash-flow-growth-challenging-markets-0
- Laurus Labs FY26: https://www.indianpharmapost.com/biopharma/laurus-labs-fy26-revenue-rises-23-to-rs-6813-crore-ebitda-surges-64-20017
- Anupam Rasayan FY26: https://www.indianchemicalnews.com/chemical/anupam-rasayan-delivers-record-fy26-revenue-surge-as-global-expansion-gains-pace-30534
- Aarti Pharmalabs (snippets): https://www.sovrenn.com/knowledge/aarti-pharmalabs-concall-summary-key-highlights-and-q4-fy-26-results; https://scanx.trade/stock-market-news/companies/aarti-pharma-labs-q4-results-net-profit-declines-to-611m-rupees-ebitda-margin-contracts-to-19-42/41292561
- Cohance (snippet): https://quartr.com/events/cohance-lifesciences-limited-cohance-q4-25-26_F6GQ9EnY
- Sai Life (snippet): https://www.multibagg.ai/market-pulse/articles/sai-life-sciences-fy26-results-cmpc2jlmspkacnv0jp11ibo3s
- PI Industries (snippet): https://tradebrains.in/pi-industries-shares-drop-7-on-16-fy26-revenue-decline-holds-ebitda-margin-at-25/
- Ind-Ra tariff impact: https://www.indianchemicalnews.com/policy/indian-chemical-industry-to-see-single-digit-revenue-decline-due-to-us-tariffs-ind-ra-27759
- ICRA specialty chemicals, Aug 2026: https://www.icra.in/Research/ViewResearchReport/7086
- White House fact sheet: https://www.whitehouse.gov/fact-sheets/2026/02/fact-sheet-the-united-states-and-india-announce-historic-trade-deal
- 50% tariff: https://www.npr.org/2025/08/27/nx-s1-5518809/india-us-tariffs-trump-modi-exports; https://aljazeera.com/economy/2025/8/27/trumps-india-tariffs-take-effect-which-sector-will-be-hit-whats-exempt
- SCOTUS IEEPA: https://www.dlapiper.com/en/insights/publications/2026/02/us-supreme-court-holds-ieepa-does-not-authorize-tariffs; https://www.thomsonreuters.com/en-us/help/onesource-global-trade/regulatory-insights/2026/february-20th/supreme-court-rejects-ieepa-as-a-tariff-statute
- Chemical parks: https://www.business-standard.com/budget/news/budget-2026-rs-600-crore-chemical-parks-scheme-three-dedicated-clusters-126020100412_1.html; https://www.deccanchronicle.com/nation/govt-launches-rs-3030-cr-plan-to-build-3-chemical-parks-1973607
- PLI bulk drugs: https://psuwatch.com/amp/story/newsupdates/total-investment-of-rs-5210-crore-made-under-pli-scheme-for-bulk-drugs-till-june-2026-govt; https://www.india-briefing.com/news/india-pli-bulk-drug-scheme-2025-41138.html/
- Anti-dumping: https://www.freepressjournal.in/business/india-imposes-five-year-anti-dumping-duties-targets-four-chinese-chemicals-to-protect-local-industry
- Zetwerk: https://inc42.com/features/zetwerk-makes-its-market-debut-can-scale-alone-widen-its-thin-margins/; https://inc42.com/features/zetwerks-ipo-test-can-revenue-growth-outrun-its-cash-flow-pressure/; https://entrackr.com/fintrackr/zetwerks-gmv-slips-11-in-fy25-posts-rs-371-cr-loss-10991308
- OfBusiness: https://inc42.com/?p=578616
- Infra.Market: https://entrackr.com/fintrackr/inframarket-reports-over-2-bn-gross-revenue-in-fy25-profit-falls-42-10991551
- Udaan: https://inc42.com/buzz/udaans-fy26-revenue-rises-13-to-₹5134-cr-loss-narrows-to-₹852-cr/; https://entrackr.com/fintrackr/udaans-growth-stalls-mid-flight-losses-down-19-in-fy24-7452166
- Moglix: https://entrackr.com/fintrackr/moglix-posts-rs-6129-cr-revenue-and-rs-160-cr-loss-in-fy26-12818948
- Knowde: https://research.contrary.com/company/knowde
- Point Nine: https://writing.pointnine.com/p/a-primer-on-b2b-marketplaces-challenges; https://writing.pointnine.com/p/mum-why-the-f-did-i-launch-a-b2b
- a16z glossary: https://a16z.com/the-marketplace-glossary/
- BCG: https://www.bcg.com/publications/2018/why-specialty-chemical-distributors-need-to-raise-their-game; https://www.bcg.com/publications/2016/supply-chain-management-specialty-chemical-distribution-north-america
- Supplier qualification (snippets): https://thechemco.com/what-to-expect-when-switching-chemical-suppliers/; https://assets.thermofisher.com/TFS-Assets/BPD/Flyers/develop-cgmp-chemical-sourcing-strategy-flyer.pdf
- Route-change savings (snippets): https://www.slideshare.net/SaharshDavuluri/api-synthetic-route-scouting-strategies; https://www.euroapi.com/sites/default/files/2025-06/2025_euroapi_cdmo_case_study_driving-continuous-improvement.pdf
- Scimplify: https://sacra.com/c/scimplify/; https://globalventuring.com/corporate/asia/hitachi-ventures-leads-25m-strategic-round-in-chemicals-platform-scimplify/; https://techcrunch.com/2026/10/14/scimplify-raises-25m-to-challenge-chinas-grip-on-critical-materials-with-ai/; https://inc42.com/company/scimplify/financials/
- Mstack: https://inc42.com/buzz/speciality-chemical-startup-mstack-raises-40-mn-to-bolster-rd-in-india-middle-east
- Atomgrid (snippet): https://inc42.com/buzz/speciality-chemicals-startup-atomgrid-raises-7-mn-to-increase-exports/

## Verification log

**Date:** 2026-12-11. An adversarial fact-check of this dossier and `data/market-benchmarks.csv`. I grepped each cited local file and re-opened the web pages that had no saved copy: Inc42 Zetwerk, Entrackr Zetwerk, Entrackr Moglix, Entrackr and Inc42 Udaan, Ind-Ra via ICN, and ICRA 7086. I added no new research beyond verification.

### Confirmed (no change)

| Claim | Check |
|---|---|
| NITI Aayog: $220 bn (2023), 3–3.5%, $75/$44/$31 bn, China 30–35%, 5–6% GVC, ~$45 bn specialty exports, opex-subsidy proposal | Matches local text at L191, L209, L217–220, L625–642, L814, L835 and L3148–3247 |
| Divi's FY26: sales ₹1,05,600 m, EBITDA ₹34,410 m (32.6%), raw material 38.8%, custom synthesis ₹58,080 m vs ₹48,200 m (+20%), EV/sales 17.0x | PL note L59, L73, L192–195, L440 (L429 shows 16.9x) |
| Navin FY26 ₹3,314 cr, CDMO 16% (+59%), EBITDA 32.6%, "30%+" guidance | ICICI note L28–37, L59, L149 |
| Brenntag, IMCD and Azelis ratios (25.3%, 6.1%, 24.3%, 12.5%; 25.0%, 10.4%, 41.7%; 23.6%, 10.0%, 42.4%, 14.1%, 33.3%) | Arithmetic re-run. Azelis 33.3% at integrated report L2449–2455 |
| Zetwerk FY26: revenue ₹15,913 cr, segment margins 6.03% and 1.24%, operating cash outflow ₹682 cr, ₹836 cr exceptional charge, ₹453 cr impairment, 80.46%/96.51%, 8.3%→13.9%, listing remark | Inc42 2026-10-23 re-fetched |
| Scimplify FY25 ₹204.3 cr (+1,018.7%), expenses ₹229.7 cr, PAT −₹25.4 cr, estimated EBITDA −₹21.1 cr; $23.9 M at 85.44 | `corpfin-inc42-financials.txt` L62–126; ECB rate in `corpfin-usd-inr-frankfurter.json` |
| TechCrunch 2026-10-14: $200 M run-rate tripled, US $10 M→$60 M, >50% of revenue from outside India (from <5%), energy/electronics/defense 45–50%, EBITDA-positive for two months, >500 facilities | `opmodel-techcrunch-2026-10-14.txt`. All are founder claims, and the dossier labels them that way |
| Molbase H1 2021 0.83% gross margin, RMB 4,438 m→1,461 m (−67%) | `competitors-molbase-6k-h1-2021.txt` |
| CheMondis closed 2026-05-01 | `competitors-chemondis-shutdown-chemanager.txt` |
| Mstack $40 M Series A, Oct 2024, $90–100 M valuation (Reuters, unconfirmed); RetroRank 72.6%; 25+ scientists | `competitors-mstack-2024-2025.txt` |
| NuSynth ₹36.5 cr seed (13 Oct 2026) | `competitors-nusynth-inc42-2026-10.txt` |
| Moglix FY26: ₹6,129 cr revenue, ₹160 cr loss, 99% product sales | Entrackr re-fetched |
| Ind-Ra: $34.6 bn, 14% (13% earlier average), "single-digit decline", 3.5–4% share | ICN re-fetched (2025-10-08) |
| ICRA 31 Aug 2026: TD/OPBDITA 1.3x FY27 vs 1.5x FY26; quoted risks | icra.in re-fetched |
| Corpus cross-references: R&D 0.3–1.5%, no molecular-modelling software, NOCIL/Deepak/Atul on dumping, Syngene Q1 FY27 −16%, ₹3–6 lakh triage | `india-sector.md` L13, L102–104, L151; `specialty-cdmo.md` L66; `06-first-deal.md` L13 |
| All §6 sensitivities: 22.1%/+23%, 1.94 points, 2.8 orders, ₹8.2 and 0.9 points, 17–33%, $36 M, ₹1,903 cr | Arithmetic re-run |

### Corrected

| Original | Problem | Change |
|---|---|---|
| "US share ~13–15%" of chemical exports (§1.1, CSV) | In the source, 15% is the US share of India's *total* exports | Now "roughly 13%", with a note on the 15% |
| Scimplify $250 M post-money / 1.25x attributed to "Sacra" (§2.2, §5.2) | The original source is TechCrunch, citing "a person familiar with the transaction". The company "declined to disclose its valuation". Sacra restates the figure | Reattributed, with both figures flagged as unconfirmed |
| "~70 scientists (third-party snippet)" (§7.3) | Comes from the opened TechCrunch article, citing the company: "about 340 people, including roughly 70 scientists" | Source and wording corrected |
| Udaan "losses ~₹7,880 cr over FY22–FY25" | FY22 loss not found in any fetched source | Replaced with ₹4,805 cr over FY23–FY25 *(derived)*. FY22 marked unverified |
| "Since February 2026 India's US tariff disadvantage relative to China has been restored" | Garbled and unsourced | Replaced with `[UNVERIFIED]` |
| "roughly quadruples the gross margin (≈13–25% to ≈60%)" | 60/25 = 2.4x | Now "2.5–4.5x" *(derived)* |
| Bottom line: distributors "6–10% EBITA" | IMCD is 10.4% *(derived)* | Now 6.1–10.4% |
| Bottom line: CDMOs "on ~60% gross margins" | Gross margin is known only for Divi's and Laurus | Caveat added |
| Bottom line §0.4: the 5% saving compares "raw materials" at Divi's with "all partner COGS" at the platform, and assumes an 18% margin | Mixed cost bases; margin is an assumption | Caveat added |
| Zetwerk FY25 87.8% | Supported only on Entrackr's gross-revenue basis. On Inc42's restated basis it is 86.8% | Both bases shown (§2.2, CSV) |
| Atomgrid "underused MSME capacity" | Not in any saved source | Marked `[UNVERIFIED]`. The Hitachi Ventures "sits underused" quote added as an investor claim |
| Atomgrid ">50% exports (snippet)" | The opened Entrackr page contains it | Relabelled as a company claim via Entrackr |
| "Documentation" listed as a buyer motive | The cited evidence is aimed at partner labs (supply side) | Relabelled |
| Knowde "by Dec 2023 ... storefront fees and subscriptions" | The storefront-fee quote dates from Aug 2020. Contrary says "premium tier", not "subscriptions" | Reworded |
| Azelis "~70 application labs" L361–362 | L361 is the 2023 milestone. The current claim is at L513/L686 ("over 70") | Citation fixed |
| Navin note "May 2026" | The note is dated 2026-04-30 | Date fixed (text and CSV) |
| OfBusiness Oxyzo AUM ₹10,706 cr | Another Inc42 report in the corpus (2026-07-29) says ₹11,822 cr | Conflict noted, not resolved |

### Not re-verified (left as labelled)

- Third-party snippets for Laurus, Anupam, Aarti Pharmalabs, Cohance, Sai Life, PI, PLI, chemical parks, DGTR, tariffs (NPR/Al Jazeera/DLA Piper), IMCD, BCG 2016, Thermo Fisher, Neuland and EUROAPI. The local notes match the dossier, but I did not re-open the pages.
- Infra.Market and OfBusiness FY26 segment figures. The local notes match the dossier; pages not re-opened.
- Sacra's page date "2026-10-15" is not visible in the saved copies. It is treated as fetch-dated 2026-12-11.

---

## Addendum: Primary-source unit economics of listed managed-manufacturing platforms (Zetwerk RHP/prospectus, OfBusiness DRHP)

**Compiled:** 2026-12-11 (gap-fill stream, prefix `market-`). **Scope:** replace the assumed gross margins and working-capital figures in §6 with audited, offer-document numbers, and test the quality-liability failure mode that §4 could not quantify.
**Units:** the prospectus reports **INR million** (₹10 million = ₹1 crore, so INR 93,746.76 m = ₹9,374.7 cr). The investor presentation reports ₹ crore. Indian FY ends 31 March (FY2026 = Apr 2025–Mar 2026; Q1 FY2027 = Apr–Jun 2026; H1 FY2027 = Apr–Sep 2026). Where a USD figure is given, it uses USD/INR 93.83 (ECB, 2026-03-31, from this dossier's header).
**Citations:** "Prospectus p.N LM" means the printed page N of the Zetwerk Prospectus dated 2026-10-19 and line M of `sources/text/market-zetwerk-prospectus-final-2026-10.txt`. "IP LM" is `sources/text/market-zetwerk-investor-presentation.txt` (Q2/H1 FY2027, 2026-11-13). "Call LM" is `sources/text/market-zetwerk-earnings-call.txt` (call of 2026-11-13). Download URLs are in `sources/text/market-zetwerk-offer-docs-index.txt`.
**Status of the sources:** the Prospectus figures are **restated, audited consolidated figures in a SEBI offer document** (primary, highest standard available). The investor-presentation and call figures are **company statements by a listed company** (primary, but not audited; the segment gross margins appear only there).

### A.0 Bottom line

1. **Measured, not assumed:** Zetwerk's manufacturing segment earned a **19% gross margin in FY2026** (13% FY2024, 18% FY2025; 24.5% in H1 FY2027). Its commodity-trading ("ecosystem", brand Terra91) segment earned **2–5%** (IP L169, L173). The company-wide audited gross margin was **12.13%** (Prospectus p.556 L36381). The 18% gross margin assumed in §6 turned out to be close for managed manufacturing. It is 3.5–6x too high for the trading side *(derived: 18 ÷ 5 to 18 ÷ 3)*.
2. **Model matters, and so does market:** in FY2026, managed manufacturing at **third-party plants** earned **17%** gross margin and **own ("captive") plants** earned **23%**. **International** customers earned **28%**, against **15% for Indian** customers (IP L223–232; Call L242–252). Most of the climb out of thin margins came from mix and geography, and only partly from owning plants.
3. **Working capital is ~30 days, financed by suppliers' banks:** cash conversion cycle **31.7 days** in FY2026 *(derived: inventory 28.66 + receivables 53.44 − payables 50.44 days, Prospectus p.40 L3005–3007)*. It was 8.3 days in FY2024, when payables ran 88.9 days. Another ₹1,014 cr of **supplier-finance "acceptances"** sits outside trade payables (p.491 L30032). Finance costs were **2.30% of revenue**, or 1.49% net of interest income *(derived)*.
4. **Quality liability barely shows up as a warranty cost, but failure shows up elsewhere.** The warranty provision was **INR 2.80 m** at FY2026 (≈0.002% of revenue, *derived*). No material product-liability claim arose in three years (p.38 L2875). The booked losses come instead from **impaired advances to suppliers** (29.7% of gross supplier advances credit-impaired at Mar 2026, *derived*), **credit losses and unbilled revenue**, **onerous contracts**, and the **exit of trading categories**. That exit cost INR 4,406.95 m in FY2024, ≈47% of that year's gross profit *(derived)*. Zetwerk's contracts push spec failures back to the supplier, through fixed-price POs, liquidated damages, "risk purchase" rights and supplier warranties (p.338 L19546–19554).
5. **Two figures in this dossier were mislabelled by the press source and are corrected here (§A.3).** "96.51%→80.46%" is the third-party-sourced share of **combined** segment revenue, not of manufacturing revenue. "8.3%→13.9%" is the **ODM (design-led) share of manufacturing GMV**, not in-house plant GMV. The true own-plant share of manufacturing revenue rose **7.10% → 28.82% → 33.17%** (FY24→FY26), and reached 52.58% in Q1 FY2027.
6. **OfBusiness: no DRHP is public as of 2026-12-11** (§A.8). The ₹3,663 cr vs ₹2,592 cr chemicals conflict in 07 **remains unresolved**.

### A.1 Documents obtained

| Document | Date | Local file | Status |
|---|---|---|---|
| Zetwerk **Prospectus** (final, post-pricing; 631 pp.; restated financials FY2024–FY2026 + Q1 FY2027) | 2026-10-19 | `sources/pdf/market-zetwerk-prospectus-final-2026-10.pdf` → `.txt` | Primary; used for all audited figures |
| Zetwerk **UDRHP-I** | 2026-08-13 | `sources/pdf/market-zetwerk-udrhp1-2026-08.pdf` → `.txt` | Primary; used to check what Inc42 read |
| Zetwerk Draft Abridged Prospectus (SEBI-hosted) | 2026-08 | `sources/pdf/market-zetwerk-udrhp1-abridged-dap-2026-08.pdf` → `.txt` | Primary |
| Zetwerk Q2/H1 FY2027 investor presentation, earnings-call transcript, results press release, board outcome | 2026-11-13 / -18 | `sources/pdf/market-zetwerk-{investor-presentation,earnings-call,press-release-results,board-outcome-results}.pdf` → `.txt` | Listed-company statements; the source of segment gross margins |
| Zetwerk **RHP** (2026-10-11) | — | not downloaded | The Prospectus supersedes it |
| **OfBusiness / OFB Tech DRHP** | — | not available | See §A.8 and `sources/text/market-ofbusiness-drhp-status-2026-12-11.txt` |

**What Zetwerk is, for context:** its manufacturing segment does "Design, Manufacturing, Supply and/or installation of custom-made goods" in energy, precision components and capital goods, "includ[ing] products sourced/ manufactured at third party facilities and accounted in the books as procurement and sale of products". Its ecosystem segment is "Selling of industrial and other commodities used primarily as raw materials" (note 50, L33689–33693). Ecosystem service: "Our primary ecosystem service is Terra91, a raw material aggregation and sourcing platform" (p.338 L19522). This confirms the Terra91 label that 07 marked `[UNVERIFIED]`. Scale in FY2026: 1,802 customers (p.37 L2827) and 6,979 suppliers (p.315 L18506). Engineered goods are **not chemicals**, so every transfer to Scimplify below is an analogy, not a measurement.

### A.2 Segment revenue and gross margin, FY2024–FY2026

| Metric | FY2024 | FY2025 | FY2026 | Q1/H1 FY2027 | Source |
|---|---:|---:|---:|---:|---|
| Revenue from operations, continuing (INR m) | 123,643.72 | 113,318.56 | **159,133.23** (≈₹15,913 cr; ≈$1.70 bn *derived*) | Q1: 41,178.77 | Prospectus p.556 L36371 |
| Manufacturing segment revenue (INR m) | 60,818.51 | 62,491.02 | **93,746.76** | Q1: 19,018.82 | p.30 L2347–2352; note 50 |
| Ecosystem (Terra91) segment revenue (INR m) | 62,825.21 | 50,827.54 | **65,386.47** | Q1: 22,159.95 | same |
| **Gross margin, company (audited, restated)** | 7.66% | 12.06% | **12.13%** | Q1: 12.05% | p.556 L36381 |
| **Gross margin, manufacturing segment** | 13% | 18% | **19%** (18.8% *derived* from GP ₹1,762 cr) | H1: **24.5%** | IP L169, L221–226; press release L97 |
| **Gross margin, ecosystem segment** | 3%* | 5% | **3%** (≈2.6% *derived*) | H1: 2% | IP L173 (*FY24 excludes exited categories, IP L177) |
| Contribution margin, manufacturing (GM − direct wages, subcontracting, freight) | 10.80% | 13.43% | **12.40%** | Q1: 16.04% | p.322 L18786 |
| Contribution margin, ecosystem *(derived)* | 1.77% | 3.75% | **2.11%** | — | derived from p.570 L37288 and p.322 L18786 |
| Segment EBITDA margin, manufacturing | 5.68% | 6.40% | **6.03%** | Q1: 6.56% | p.323 "Manufacturing Business EBITDA Margin" |
| Segment result / revenue, ecosystem *(derived)* | −0.22% (−7.2% after INR 4,406.95 m exceptional) | 2.35% | **1.23%** | — | note 50, L33812–33916 |
| Adjusted EBITDA margin, company | 0.78% | 2.85% | **2.65%** | H1: 3.1% | p.556 reconciliation (L36409); press release L57–59 |
| Unallocated corporate expenses / revenue *(derived)* | 1.90% | 1.75% | 1.41% | — | note 50 L33814, L33870, L33916 |

**Gross-margin splits in FY2026 (company statements, IP L223–232; Call L242–252):**

| Cut | FY2026 | H1 FY2027 |
|---|---:|---:|
| Marketplace (third-party plants) | **17%** | 24% |
| Captive (own plants) | **23%** | 25% |
| India customers | **15%** | 19% |
| International customers | **28%** | 32% |

The CEO frames it as: "Gross margin increase will happen through 3M approach. 3M stands for mix, model, and market" (Call L539). On EBITDA: "EBITDA is an output, gross margin is an input" (Call L532).

**Reconciliation check *(derived)*:** at the presentation's rounded margins, manufacturing 19% × ₹9,375 cr ≈ ₹1,781 cr plus ecosystem 3% × ₹6,539 cr ≈ ₹196 cr gives ≈ ₹1,977 cr. The audited gross profit is ₹1,930.5 cr (INR 19,305.10 m), 2.4% lower, which is within the rounding of whole-percent margins. The ~2.6% ecosystem figure in the table is the residual: audited GP minus the ₹1,762 cr manufacturing GP from the presentation chart (IP L221–226).

**Cost lines (audited, p.556 L36371–36379; ratios *derived*):** materials consumed (own plants and project inputs) were 17.9% / 26.8% / **24.9%** of revenue (FY24/25/26). Purchases of stock-in-trade (bought-in finished goods and traded commodities) were 76.3% / 60.0% / **62.1%**. In note 35 (other expenses), subcontracting was INR 2,287.07 m and freight INR 2,540.33 m in FY2026 (L30308–30310).

### A.3 Third-party vs own plants, and the reconciliation of 08's two figures

| Share of **manufacturing** segment revenue | FY2024 | FY2025 | FY2026 | Q1 FY2027 | H1 FY2027 |
|---|---:|---:|---:|---:|---:|
| Own manufacturing facilities | 7.10% | 28.82% | **33.17%** | 52.58% | 60% ("captive" ₹2,672 cr) |
| Third-party suppliers | 92.90% | 71.18% | **66.83%** | 47.42% | 40% ("marketplace" ₹1,776 cr) |
| Source | Prospectus p.325 L18954–18956 | | | | IP L275–279 |

| Share of **combined** (manufacturing + ecosystem) segment revenue from third-party-sourced products | 96.51% | 84.11% | **80.46%** | 75.71% | — |
|---|---:|---:|---:|---:|---|
| Source | Prospectus p.30 L2347 | | | | |

| Manufacturing GMV share from **ODM (design-led) contracts** | 8.12% | 8.34% | **13.93%** | 13.66% | — |
|---|---:|---:|---:|---:|---|
| Source | Prospectus p.322 L18782; UDRHP-I L17807 | | | | |

**Reconciliation of §0.3 and §4 of this dossier, which quote Inc42:**

- "Third-party-sourced revenue 96.51%→80.46% **of manufacturing revenue**" has the **wrong denominator**. The prospectus column header reads "(Percentage of segment revenue from Manufacturing and Ecosystem Business)", wrapped over p.30 L2336–2346. The figures equal third-party manufacturing revenue **plus all ecosystem revenue**. Check *(derived)*: FY2026 INR 62,646.28 m + 65,386.47 m = 128,032.75 m, which is the 128,032.74 m in the table; FY2024 56,500.90 + 62,825.21 = 119,326.11 exactly.
- "In-house plant GMV **8.3%→13.9%**" is the **ODM share of manufacturing GMV** (FY2025 8.34% → FY2026 13.93%), in both the UDRHP-I and the Prospectus. It does not measure plant ownership.
- **Corrected statement:** Zetwerk raised own-plant revenue from **7.1% to 33.2% of manufacturing revenue** between FY2024 and FY2026, and to 52.6% in Q1 FY2027. It raised its design-led (ODM) share of manufacturing GMV from 8.1% to 13.9%. The two numbers now fit together: one measures who makes the product, the other who designs it.
- **Two caveats on "own plants".** (a) The facilities "primarily provide assembly and finishing operations for parts and components sourced mainly from our third-party suppliers" (p.321 L18738–18739), so captive revenue still carries heavy bought-in content. (b) They were acquired "through a combination of greenfield investments ... and acquisitions of operating facilities" (p.321 L18739–18740). Part of the jump is therefore M&A (Kryfs Power, Sharp Tanks, Unimacts and Winsharp appear in note 51), not organic conversion.
- **Interpretation (not a company statement):** as the own-plant share rose, the gap between manufacturing gross margin and contribution margin widened from 2.2 to 4.6 to 6.4 points (FY24→FY26, *derived*). That fits own-plant direct wages sitting below gross profit. Manufacturing contribution margin *fell* from 13.43% to 12.40% in FY2026 even as gross margin rose from 18.1% to 18.8%. Owning plants raises gross margin by more than it raises contribution.

The CSV row in `data/market-benchmarks.csv` carrying the old label has been annotated, not deleted. The corrected rows are tagged `primary_offer_doc`.

### A.4 Working capital, supplier finance and interest

| Metric | FY2024 | FY2025 | FY2026 | Q1 FY2027 | Source |
|---|---:|---:|---:|---:|---|
| Inventory days | 34.71 | 29.99 | **28.66** | 31.31 | p.40 L3005 |
| Trade receivable days | 62.51 | 56.46 | **53.44** | 47.38 | p.40 L3006 |
| Trade payable days | 88.92 | 62.98 | **50.44** | 42.31 | p.40 L3007 |
| **Cash conversion cycle** *(derived)* | 8.30 | 23.47 | **31.66** | 36.38 | derived |
| Payable days on COGS basis *(derived)* | 96.3 | 71.6 | **57.4** | — | payables ÷ total COGS × days |
| Net working capital, company definition (INR m) | 3,887.28 | 7,348.58 | **7,106.15** | 13,742.05 | p.39 L2972 |
| NWC / revenue *(derived)* | 3.1% | 6.5% | **4.5%** (≈16 days) | — | derived |
| Acceptances (supplier finance, INR m) | 11,148.36 | 10,150.07 | **10,144.50** | 7,712.85 | p.491 L30032 |
| Current borrowings (INR m) | 11,585.58 | 17,054.69 | **14,608.34** | 15,097.34 | p.39 L2972 |
| Finance costs (INR m) / % of revenue *(derived)* | 3,230.89 / 2.61% | 3,368.70 / 2.97% | **3,662.24 / 2.30%** | 1,264.43 | note 33, p.495 L30282–30291 |
| of which supplier-finance, bill-discounting and other borrowing costs / % of revenue *(derived)* | 2,724.88 / 2.20% | 2,267.26 / 2.00% | **2,386.84 / 1.50%** | 646.63 | L30290, L30293 |
| Net finance cost (net of interest income) / revenue *(derived)* | 1.35% | 1.76% | **1.49%** | — | note 50 |
| Net cash used in operating activities (INR m) | (2,815.40) | (3,862.85) | **(6,815.29)** | (5,061.81) | p.40 L3039 |

**Notes on definitions:** the company computes all three day metrics on **revenue**, including payables (p.40 L3009–3017). The CCC therefore understates payables relative to a COGS-based convention. Its NWC definition includes unbilled revenue and supplier advances and nets off acceptances and customer advances (p.39 L2982–2983), so it is much lower than the CCC suggests. The investor presentation reports "Working capital days" of 31/35/33 (Q2 FY26 / Q1 FY27 / Q2 FY27) without a definition (IP L127). The CFO said "it is around 30, 31 days" (Call L1062).

**Supplier finance is the hidden lever:** "banks and financial institutions make direct payments to suppliers/ vendors on or before the due date ... The banks and financial institutions are subsequently repaid by the Group at a later date ... which is generally up to 90 days" (note 24, L30039–30041). The platform pays small suppliers quickly through its own bank lines, which is the same "Get paid promptly" offer Scimplify makes to partner labs (§3.2). The cost sits in finance costs, not COGS.

**Rates:** "Overdraft facilities, cash credits and working capital demand loan carries floating rate of interest which varies from 5% to 13%" (p.488 L29673). Recourse factoring runs 6.29–13.90% (L29667). Crude all-in: FY2026 finance costs ÷ (current borrowings + acceptances) ≈ 14.8% *(derived; overstates, because the numerator includes lease and NCD interest)*.

**Cash generation:** operating cash flow was negative in every period disclosed. By H1 FY2027 it improved to −₹97 cr on a TTM basis (IP L125–126). The H2 FY2026 working-capital release (+₹291 cr, IP L710) shows how seasonal the cash cycle is.

### A.5 Concentration and repeat business

| Metric | FY2024 | FY2025 | FY2026 | Q1 FY2027 | Source |
|---|---:|---:|---:|---:|---|
| Top-10 customers, % of revenue | 22.37% | 26.89% | **35.90%** | 29.39% | p.37 L2805 |
| Top-1 / top-5 customers | not disclosed | | | | — |
| Top-5 suppliers, % of total expenses | 26.65% | 29.41% | **26.93%** | 30.33% | p.34 L2594 |
| Top-10 suppliers, % of total expenses | 36.87% | 39.59% | **38.18%** | 40.71% | p.34 L2595 |
| Manufacturing revenue from repeat customers | 78.11% | 84.80% | **80.15%** | 89.26% | p.37 L2836 |
| Manufacturing net revenue retention | 137.46% | 87.13% | **120.24%** | — | p.318 L18616 |
| Customers / suppliers | — / 6,088 | — / 6,731 | **1,802 / 6,979** | — / 3,735 | p.37 L2827; p.315 L18506 |

**Reading:** concentration rose on the customer side, with the top 10 at 35.9% in FY2026, and stayed flat at ~27% for the top 5 suppliers. With ~7,000 suppliers, the top 10 still carry ~38% of all spend. The "fragmented supply" story is true of the long tail, not of the spend. Top-10 customers "have been with us for an average of 2.8 years" (p.318 L18613–18614). In the FY2025 slowdown NRR fell to 87%, so even high repeat rates do not protect against a demand dip.

### A.6 Quality failure, liability, write-offs: what the filing actually books

| Item | FY2024 | FY2025 | FY2026 | Q1 FY2027 | Source |
|---|---:|---:|---:|---:|---|
| Warranty provision, year-end balance (INR m) | 14.41 | 0 | **2.80** (from an acquisition) | 2.80 | note 21, p.490 L29857 |
| Product-liability claims | "not ... any product liability claims in a manner that materially affected" results | | | | p.38 L2875–2877 |
| Provision for impairment of supplier advances, operating (INR m) | 252.26 | 185.53 | **359.36** (0.23% of revenue *derived*) | 163.90 | cash flow p.86 L5967 |
| Same, exceptional (INR m) | 1,365.20 | 236.23 | 370.00 (in discontinued ops) | — | p.86 L5980 |
| Credit-impaired share of gross supplier advances *(derived)* | 21.5% | 30.8% | **29.7%** | — | note 17, L28713–28722 |
| ECL allowance created on receivables (INR m) | 3,008.10 (2,849.27 exceptional) | 385.97 | **234.30**; bad debts written off 662.55 | 60.42 | note 10, p.473 L28504–28510 |
| Slow/non-moving inventory provision, balance (INR m) | 202.00 | 273.00 | **290.50** (2.3% of gross inventory *derived*) | **1,180.55** | p.474 L28571 |
| Onerous contracts and unbilled revenue (legacy storage-tank exit) (INR m) | — | 93.13 + 525.23 written off + 193.89 doubtful debts | **273.61** | — | note 54 fn 6 |
| Exit of trading businesses (ecosystem), exceptional (INR m) | **4,406.95** (≈47% of FY24 gross profit *derived*) | — | — | — | note 50; note 54 fn 4 (p.547 L35403) |
| Discontinued civil infrastructure: provision for unbilled revenue (INR m) | — | — | **4,160.00** | loss from discontinued ops 6,688.54 | p.517 L32801–32804; p.29 L2244–2255 |
| Interest on delayed payments to MSME vendors (INR m) | 12.12 | 39.82 | 39.81 | 41.91 | note 33 L30288 |
| US litigation expense inside H1 FY2027 adjusted EBITDA | — | — | — | ~₹32 cr, "settled in Sep'26" | IP L137 (nature not stated) |

**Reading.** In engineered-goods managed manufacturing, the quality failure mode does **not** appear as a warranty or recall cost. Three things explain that:

- **Contracts push it back to the supplier:** "standard purchase orders executed on a fixed-price basis, which do not permit price escalations ... We enforce strict adherence to delivery schedules through liquidated damages, price reductions for delays, and 'risk purchase' rights that allow us to procure materials from alternative sources at the defaulting supplier's cost. Furthermore, our suppliers provide warranties regarding product quality and indemnify us against third-party claims" (p.338 L19546–19554). Suppliers are also bound by "non-circumvention, and non-compete obligations" (L19549), which is the contractual answer to disintermediation (§4).
- **The platform's real losses come from paying or extending credit before delivery:** impaired **supplier advances**, **receivables** and **unbilled revenue**. When a supplier fails, the advance becomes a credit loss.
- **The largest losses were strategic exits:** commodity-trading categories in FY2024 and civil infrastructure in FY2026. Both were low-margin or project-type businesses where receivable and unbilled-revenue risk accumulated.

This is a measured answer to the §4 gap, with a caveat: it is **engineered goods**. A chemical spec failure (impurity, polymorph, residual solvent) may be harder to attribute to a supplier and slower to detect, so supplier recourse may be weaker. That difference is `[UNVERIFIED]`: no chemical platform discloses it.

### A.7 Risk factors, verbatim (Prospectus)

| Topic | Quote | Location |
|---|---|---|
| Control over supplier quality | "our ability to control their maintenance of quality control and assurance is limited" | p.30–31 L2369–2370 |
| Consequence of supplier failure | "Any disruption to our suppliers' processes or any failure by our suppliers to meet our standards could lead to increased lead times, delays in deliveries to our customers, reputational damage, legal claims, loss of business and additional costs, including for remediation or sourcing replacement materials." | L2370–2373 |
| Liability to customers regardless of fault | "Failures to meet customer requirements or delivery schedules, whether due to us or our suppliers, may result in delayed shipments, returns, reductions, cancellations, non‑renewal of orders, or refusals to accept delivery, which may cause reputational harm, regardless of fault." | p.38 L2861–2863 |
| Weak recourse | "Even where customers or third parties, such as suppliers, are responsible for defects, they may dispute or be unable to assume responsibility or reimburse us for related costs ... our practical recourse against certain suppliers may be limited." | p.38 L2868–2872 |
| Dependence on supplier plants / no commitments | "we typically procure products from third parties through purchase orders, which are typically short-term, without fixed long-term commitments ... suppliers are not obligated to sell to us and may divert supply to their other customers." | p.31 L2379–2381 |
| Just-in-time exposure | "Our just‑in‑time procurement model and limited buffer inventories further increase our susceptibility to disruptions from supplier delays, production outages, or quality failures." | p.31 L2381–2383 |
| Customer contracts are short | "Our short-term agreements do not oblige customers to place orders or maintain minimum purchase volumes." | p.39 L2941 |
| Track record claim | "While we have not ... experienced any instances of suppliers failing to meet quality specifications or delivery timelines ... that has materially affected our results of operations" | p.31 L2396–2398 (abridged) |

### A.8 OfBusiness (OFB Tech): DRHP status and the chemicals conflict

- **No public DRHP as of 2026-12-11.** I fetched the first page of SEBI's "Draft Offer Documents filed with SEBI" listing on 2026-12-11. It covers filings from October to December 2026 (PhonePe, Razorpay, MSEDCL, Hindustan Coca-Cola and others) and has no OFB Tech entry. SEBI's listing-search endpoint returned HTTP 530. The latest press items are pre-filing: Inc42, "OfBusiness Set To File DRHP For $800 Mn IPO By Mid-November", and Kotak Neo (Aug 2026), "aiming to submit its draft red herring prospectus (DRHP) as early as November" (`sources/text/market-ofbusiness-drhp-status-2026-12-11.txt`). A **confidential pre-filing**, which stays private until a UDRHP-I, cannot be ruled out. Zetwerk took that route (filed confidentially in March 2026; UDRHP-I public on 2026-08-13).
- **The chemicals conflict stays open.** Inc42 (2026-10-30), quoting no named document but referring to "the FY26 annual report": "Chemicals grew just 4% to ₹3,663 Cr". It adds that the FY26 report "identifies in-house manufacturing for eight of 26 chemical products ... with annual capacity exceeding 80,000 tonnes" (`sources/text/market-ofbusiness-inc42-2026-10-30-chemicals.txt`). The blog's FY2025 figure of ₹2,592 cr ("chemicals & petroleum") still conflicts with the ~₹3,522 cr that Inc42's +4% implies *(derived)*. Neither source is primary, and neither gives a chemicals margin.
- **What "chemicals" means at OfBusiness** (company website, fetched 2026-12-11): agrochemicals, bitumen, bulk chemicals (methanol), coal, lubricants and polymers (PVC). These are mostly petroleum-derived bulk commodities, not specialty or custom synthesis. Whatever the true number, this line is closer to Zetwerk's 2–5% gross-margin ecosystem segment than to Scimplify's custom manufacturing. That comparison is an *interpretation*; no OfBusiness margin is available.
- **Action:** re-check SEBI's listing and https://www.sebi.gov.in/filings/public-issues for "OFB Tech" in January 2027.

### A.9 §6 restated with measured inputs

**Column A** is Zetwerk's manufacturing segment in FY2026, measured. **Column B** is §6's original assumptions. **Column C** restates §6 for a chemical managed-manufacturing platform, using Zetwerk's measured *marketplace* economics as the anchor. Column C is still an illustration. Scimplify discloses none of these lines.

| Per ₹100 of revenue | A: Zetwerk mfg FY26 (measured) | B: §6 original (assumed) | C: §6 restated (chemical platform, illustrative) | Basis for C |
|---|---:|---:|---:|---|
| Paid to plants / goods (COGS) | 81.2 | 82 | **83** | Zetwerk marketplace GM 17% (IP L223) |
| **Gross margin** | **18.8** (company 19; marketplace 17, captive 23) | 18 | **17** | measured, third-party-plant model |
| Direct costs: freight, testing/QC, packaging, subcontracting, direct wages | 6.4 *(derived: 18.8 − 12.4)* | 4 | **5** | Zetwerk's 6.4 includes own-plant wages; a pure marketplace has fewer, but chemical QC/testing is heavier `[UNVERIFIED]` |
| **Contribution before financing** | **12.4** | 14 | **12** | — |
| Working-capital carry | 1.5 (net finance ÷ total revenue, company-wide) | 2.2 (20% of revenue × 11%) | **1.0–2.0** | CCC 32 days ≈ 8.7% of revenue × ~12% = 1.0; an exporter with 60–90-day receivables is nearer 2.0 *(derived)* |
| **Contribution after financing** | ~10.9 | ~12 | **~10–11** | — |
| Segment opex (sales, engineering, supply chain, QA) | 6.4 *(derived: 12.4 − 6.03)* | 10–14 (total opex) | **6–8** at scale | Zetwerk segment opex |
| Corporate overhead | 1.4 (company-wide) | (inside opex) | **1.5–3** | Zetwerk 1.41–1.90%; higher at sub-scale `[UNVERIFIED]` |
| **Mature EBITDA** | **6.0** (segment); company 2.65 with trading mix | ~4–8 | **~2–5** | — |

**What changed:**

- **Gross margin held, contribution margin fell.** The 18% assumption was close for managed manufacturing (18.8% measured). Measured direct costs, however, were 6.4 points, not 4, and contribution was 12.4, not 14. Mature EBITDA for a third-party-plant chemical model is better put at **~2–5%** than 4–8%. Zetwerk reaches 6% only with a third of revenue from its own plants and ₹9,375 cr of scale.
- **Working capital is cheaper than assumed when supplier finance carries it.** The measured working-capital day count was ~32 days, against the ~73 days implied by §6's "20% of revenue" assumption. Finance cost was ~1.5% of revenue net. The catch is that Zetwerk's payable days fell from 89 to 50 over two years, so the cushion from suppliers shrinks as the platform pays SME suppliers faster. MSME late-payment interest of INR 39.8 m in FY2026 is a sign of that pressure.
- **Trading revenue dilutes everything.** A blended company with ~40% commodity trading at a 2–3% gross margin shows a ~12% company gross margin and ~2.7% adjusted EBITDA, even with a healthy manufacturing segment. For Scimplify, the mix between catalogue/sourcing and custom manufacturing therefore matters as much as either margin. That mix is not disclosed.

**Sensitivities, re-run on column C** *(all derived)*:

- **+1 point of gross margin = +5.9% gross profit** (1/17).
- **5% lower partner cost** (83 → 78.85) lifts gross margin to 21.15%: **+24% gross profit**. Zetwerk's measured marketplace gross margin rose from 17% (FY26) to 24% (H1 FY27) through mix, so moves of this size are observed. For Zetwerk they came from category and geography, not from process chemistry.
- **One failed batch:** on a ₹1 cr order at 17% (₹17 lakh gross profit), a ₹50 lakh remake wipes out **~2.9 orders' gross profit**, *if the platform bears it*. The Zetwerk evidence (§A.6) suggests a well-contracted platform passes most of the direct cost back to the supplier. What remains is delay, liquidated damages to the customer, re-sourcing and churn risk, plus the credit risk on any advance it paid the supplier.
- **Working capital:** each extra 30 days of receivables adds ₹8.2 of working capital per ₹100 of revenue, which costs **~1.0 point** of margin at 12%.
- **Measured "failure event" scale:** exiting the wrong trading categories cost Zetwerk INR 4,406.95 m in FY2024, ≈3.6% of revenue and ≈47% of gross profit. In a 1–3% EBITDA business, one bad category can erase about two years of EBITDA.

### A.10 Corrections to earlier sections (recorded here; earlier text not rewritten)

| Where | Earlier statement | Primary-source position |
|---|---|---|
| §0.3, §4 "pattern that survives" | Zetwerk "raised its share of in-house plant GMV from 8.3% to 13.9%" | That figure is the **ODM share of manufacturing GMV** (FY25→FY26). The own-plant share of manufacturing revenue went 7.10%→28.82%→33.17% (FY24→FY26) (§A.3) |
| §4 | "cut third-party-sourced revenue from 96.51% to 80.46% of manufacturing revenue (FY24→FY26)" | The denominator is **combined** segment revenue. Manufacturing-only: 92.90%→66.83% |
| §2.2 table | Zetwerk segment gross margin "n/a"; crude spread ~13% | Audited company GM 12.13%; manufacturing GM 19%; ecosystem GM 3% (FY26) |
| §4 "Quality liability": "no public case of a ... quality write-off" | — | Still true for **chemicals**. For engineered-goods managed manufacturing, the warranty cost is negligible and the losses appear as supplier-advance impairments, credit losses and category exits (§A.6) |
| §5.1 "Contribution margin ... Not publicly disclosed by any Indian platform" | — | Zetwerk discloses it: manufacturing 12.40%, company 8.17% (FY26) |
| 07 | "Terra91" brand `[UNVERIFIED]` | Confirmed by the Prospectus (p.338 L19522) |

### What this teaches about the business model (addendum)

1. **Manage on gross margin, not GMV.** The listed peer runs its manufacturing business on gross margin and says so ("EBITDA is an output, gross margin is an input"). The levers it names are **mix** (category), **market** (international 28% vs India 15%) and **model** (captive 23% vs marketplace 17%).
2. **The trading side is a 2–3% gross-margin feeder, kept for control of inputs.** The CEO calls it a way to "control the input which goes into the products we make" (Call L515). It should be valued as distribution, not as manufacturing.
3. **The platform's real balance-sheet risk is advances and receivables, not product warranties.** Supplier advances, unbilled revenue and receivables are where failures turn into losses. A chemical platform that pre-pays small plants for raw materials carries the same exposure.
4. **Working capital is ~1 month, financed largely by banks through supplier-finance programmes.** It worsens as supplier payable days compress. Growth consumed cash in every period disclosed.
5. **Owning plants lifts gross margin but adds costs below the gross line**, and it was partly bought. It is a margin strategy, not free operating leverage.

### Relevance to DeepRealm (addendum)

- **This sharpens the channel thesis but changes the pitch.** The measured evidence does not support "a failed batch wipes out the platform's margin" as the main argument: a well-contracted platform passes direct batch cost back to the plant. The stronger, evidenced arguments are three:
  - **Gross-margin uplift from a better route at the partner plant.** +5% on partner cost ≈ +24% gross profit at a 17% gross margin.
  - **Faster supplier qualification and order-book conversion.** Zetwerk calls itself "supply-constrained" (Call L225).
  - **Fewer supplier failures that turn into impaired advances and lost customers.**
- **Who pays:** the platform's process-development or supplier-quality team, as a pre-award check on a new plant or route. A per-project fee should be sized against gross profit per order, not revenue (§A.9).
- **Customer:** possible, but the evidence that chemical spec failures cost platforms money is still missing (`[UNVERIFIED]`). Zetwerk's disclosures are about engineered goods.
- **Model to copy:** no. The measured economics (company EBITDA 2.65%, negative operating cash flow) confirm that this is a capital-hungry distribution business.

### Open questions (addendum)

1. Does Scimplify use supplier-finance programmes (acceptances) or pre-pay partner plants? Its FY2026 MCA balance sheet would show supplier advances versus trade payables.
2. What is Scimplify's split between custom/contract manufacturing and catalogue/sourcing revenue? That mix decides whether its blended gross margin looks like Zetwerk's 19% or 12%.
3. In chemical managed manufacturing, do partner-plant quality agreements carry back-to-back warranties and "risk purchase" rights like Zetwerk's? How enforceable are they against small Indian plants?
4. When will OFB Tech's DRHP or UDRHP-I become public, and does it split chemicals gross margin and working capital?
5. What drove Zetwerk's Q1 FY2027 jump in slow/non-moving inventory provision, from INR 290.50 m to 1,180.55 m?

### Gaps (addendum)

- **OfBusiness DRHP not available**, so the 07 chemicals conflict and OfBusiness segment margins remain unresolved. SEBI's search endpoint failed (HTTP 530); only the first listing page was checked.
- **Web-search budget exhausted** during this gap-fill. No search could be run for OFB Tech's FY2026 annual report or for other listed comparables (Moglix, Infra.Market and Udaan are unlisted; no other managed-manufacturing offer document was sought).
- **Segment-level gross margin and the marketplace/captive split** come from the investor presentation, not the audited prospectus.
- **Top-1 and top-5 customer shares** are not disclosed; only the top 10.
- The Zetwerk **RHP** (2026-10-11), the **Redseer industry report** and the **standalone financial statements** listed on ir.zetwerk.com were not downloaded.
- **No chemical-specific quality-loss data**: the transfer from engineered goods to chemicals is an analogy.

### Leads not confirmed `[UNVERIFIED]` (addendum)

- That chemical spec failures (impurities, residual solvents) are harder to attribute to the supplier than engineered-goods defects, which would leave a chemical platform more of the liability. `[UNVERIFIED]`, reasoning only.
- That OfBusiness filed its offer document confidentially in Nov 2026. `[UNVERIFIED]`, no source.

### Sources (addendum)

Fetched 2026-12-11 with curl, `-A "Mozilla/5.0 (X11; Linux x86_64) research-client"`, and converted with `pdftotext -layout`:

- Zetwerk Prospectus (2026-10-19): https://ir.zetwerk.com/wp-content/uploads/Zetwerk-Manufacturing-Businesses-Limited-Prospectus-Final.pdf → `sources/pdf/market-zetwerk-prospectus-final-2026-10.pdf`, `sources/text/market-zetwerk-prospectus-final-2026-10.txt`
- Zetwerk UDRHP-I (2026-08-13): https://ir.zetwerk.com/wp-content/uploads/Updated-Draft-Red-Herring-Prospectus-1.pdf → `sources/pdf/market-zetwerk-udrhp1-2026-08.pdf`, `.txt`
- Zetwerk Draft Abridged Prospectus (SEBI): https://www.sebi.gov.in/sebi_data/commondocs/aug-2026/Zetwerk%20Manufacturing%20Businesses%20Limited%20-%20DAP_p.pdf → `sources/pdf/market-zetwerk-udrhp1-abridged-dap-2026-08.pdf`, `.txt`
- Zetwerk Q2/H1 FY2027 investor presentation: https://ir.zetwerk.com/wp-content/uploads/Investorpresentation.pdf → `sources/text/market-zetwerk-investor-presentation.txt`
- Zetwerk earnings-call transcript (call 2026-11-13): https://ir.zetwerk.com/wp-content/uploads/Earningcallsfile.pdf → `sources/text/market-zetwerk-earnings-call.txt`
- Zetwerk results press release (2026-11-13): https://ir.zetwerk.com/wp-content/uploads/Pressreleasefinaltofile.pdf → `sources/text/market-zetwerk-press-release-results.txt`
- Zetwerk board outcome / results: https://ir.zetwerk.com/wp-content/uploads/Outcomefinal.pdf → `sources/text/market-zetwerk-board-outcome-results.txt`
- Document index: `sources/text/market-zetwerk-offer-docs-index.txt`; IR listing https://ir.zetwerk.com/financials/
- SEBI draft offer documents listing: https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=3&ssid=15&smid=10 → `sources/text/market-ofbusiness-drhp-status-2026-12-11.txt`
- Inc42 OfBusiness (2026-10-30): https://inc42.com/?p=578616 → `sources/text/market-ofbusiness-inc42-2026-10-30-chemicals.txt`; Inc42 DRHP plan: https://inc42.com/buzz/ofbusiness-set-to-file-drhp-for-800-mn-ipo-by-mid-november/ ; Kotak Neo: https://www.kotakneo.com/news/ipos/ofbusiness-ipo-plans-800-million/
- OfBusiness website category navigation: https://www.ofbusiness.com/ (fetched 2026-12-11)
- Data: 125 rows appended to `data/market-benchmarks.csv` (tagged `primary_offer_doc` or `derived`; one OfBusiness row); 3 rows appended to `data/competitors.csv`; existing row "Share of manufacturing revenue from third-party suppliers" annotated as corrected.
