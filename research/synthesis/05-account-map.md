# 05 — ACCOUNT MAP

**What the target-account database and the bottom-up model say about where to start, and what they do not yet say**
Recorded 2026-11-03. Evidence: `industry/target-accounts.md` (the database), `capability/market-size-bottom-up.md` (the model and its red-team review). Labels: *(derived)* = arithmetic or inference by this document; `[UNVERIFIED]` = unsupported.

---

## 0. The short version

1. **Start with S3 (agrochemical stability and degradation) and S5 (pharma process chemistry) together.** The model ranks S3 first (86.4) and S5 second (82.9), but the review found the 3.6-point gap is within the noise: the order flips at a fit weight of about 0.33, and S3's lead comes partly from having been researched most thoroughly.
2. **The market you can name today is a beachhead, not a venture-scale number.** At a 10-50 lakh price point, Indian accounts, each company counted once, come to roughly INR 2.4-3.1 crore a year at base *(derived; the three Indian once-each figures in the write-up disagree, see model section 11)*. The model's range runs from about INR 0.1 crore to INR 66 crore for the same accounts because the buy rate, engagement frequency and price are all unsourced.
3. **Do not quote group B (MNC India R&D centres) as market yet.** Seven of 35 were researched, 28 have no evidenced India R&D site, and the model's MNC price is 4x the Indian price with no source.
4. **The blind test is the right sales instrument, and the database tells you which properties to offer it on** (section 2).

## 1. Reconciling with `03-strategic-position.md`

| Earlier conclusion | What the account map adds |
|---|---|
| Vertical: pharma process chemistry, first problem nitrosamine/impurity risk (`03` §5) | Supported as a capability proof: S5 has the best decision-grade fit and price realism in the model (19 of 24 Indian S5 accounts with R&D data clear the 2%-of-R&D cap). Not supported as the *only* start: S3 has deeper account evidence (31 of 33 Indian accounts researched, 24 with a company-stated or patent-evidenced problem). Run both, with S5's nitrosamine retrospective as the no-lab proof and S3 as the account list |
| "Sell into the CRDMO layer first" (`industry/india-sector.md` §9) | Partly overridden by the data for sequencing, not for fit. The write-up's S3-first call departs from that advice; S5 is still where the largest R&D pool and the strongest accuracy argument sit. 28 S5 accounts, including the large API makers, are still unresearched |
| Indian pitch must be a margin case, not a capability case (`03` §3(f)) | Consistent with the price cap: 17 of 46 Indian accounts with R&D data fail the 2%-of-R&D test at 22.4 lakh, so the pitch to small spenders must be priced lower or framed as a saving |
| Do not sell software licences (`03` §3) | Unchanged. The blind test is a service sold as a document with a frozen prediction record (`04` §4) |

## 2. Which property to offer the blind test on, per segment *(derived, from `capability/accuracy-per-property.md`)*

The selling statement in `04` is a prediction written down before synthesis and measured after. That only works on properties where a method is decision-grade today.

| Segment | Offer the blind test on | Why | Avoid for now |
|---|---|---|---|
| S5 | Reaction barriers and nitrosamine alpha-hydroxylation ranking on molecules the account has already measured | Hybrid and double-hybrid DFT reach about 1.2-1.7 kcal/mol on barrier sets; a regulator accepts computation here | Anything needing polymorph ranking or binding free energies |
| S3 | Hydrolysis and photolysis step barriers for actives with known degradation data | Barrier accuracy is decision-grade on benchmark sets | The whole environmental-fate picture: soil and metabolic degradation involve enzymes and matrices, and the S3 claim has not been tested on agrochemical rate constants. Validate on about 10 hydrolysis rate constants first |
| S1, S2 | Bright/dark assignment, relative ordering of absorption maxima within a series, IR band assignment | Oscillator strengths 8-17%; scaled IR bands about 7.5 cm-1; absolute excitation energies are about 0.55-0.6 eV off experiment | Absolute colour prediction |
| S4 | Relative oxidation potentials in a series | The only property here with a usable method | Absolute electrochemical windows; ionic conductivity |

## 3. What the data does not yet support

- **Patent activity in the wedge:** not obtained for any researched account (sources refused automated access and were not bypassed).
- **Who owns the problems:** 227 people rows are listed, but only a minority are R&D, technology or process heads whose role is tied to a stated problem. Count owners, not names.
- **"No computational chemistry" claims:** 50 of 77 accounts show none found, but 73 of 77 records note exhausted search budget. Read it as "not found with the effort spent".
- **Willingness to pay:** no buyer conversation is in the evidence. The three drivers that set the market size (buy rate, frequency, price) have no measured source.

## 4. Decisions for the founder

1. **First wave:** S3 and S5 together, or S5 first? The data cannot separate them; fit with the nitrosamine proof argues for S5, account readiness for S3.
2. **Fund a second research pass?** The cheapest improvement is researching the 28 group-B and 28 S5 tier-B companies, re-running computational-capability detection under one equal budget, and obtaining patent counts for S2 and S4 (`industry/target-accounts.md` §8).
3. **Treat the first three blind tests as measurement, not sales.** Three conversions cannot pin a buy rate (a 95% interval at n=3 spans roughly 0-70%), but they can replace the unsourced price and frequency assumptions with real ones.

## Sources

`industry/target-accounts.md`, `industry/target-accounts.csv` and companion tables; `capability/market-size-bottom-up.md` (sections 4, 8, 11); `capability/accuracy-per-property.md` (sections 3.2, 3.5, 3.7, 3.8, 3.14, 6); `synthesis/03-strategic-position.md`; `synthesis/04-vision-and-stack.md`; `industry/india-sector.md`.
