# Who Already Sells Computation Into Chemicals, Materials and Pharma — The Competitive Map

**Prepared for:** DeepRealm Labs (Mukul Kumar, mk@deeprealm.in) — Kanad pivot to end-to-end discovery + synthesis
**As-of date:** 10–11 September 2026. All market caps and share prices are as of **10 Sep 2026** unless stated.
**FX:** USD/INR = **95.44** (10 Sep 2026, Frankfurter/ECB reference).
**Confidence markers:** figures without a marker are from primary filings, company press releases or exchange data reached directly. `[UNVERIFIED]` means I could not reach a primary source and the number should not be quoted externally.

---

## 0. The bottom line, stated bluntly

**The entire global market for "sell physics/AI molecular simulation software to industry" is roughly a quarter of a billion dollars a year, growing at single digits, and the market leader loses money on it.** Schrödinger — the best company in this category, the one every DeepRealm pitch will be compared to — booked **$198.5M of Annual Contract Value in FY2025, up 4%**. All twenty of the world's largest pharmaceutical companies combined paid it **$80.8M** that year. It has **27 commercial customers paying ≥$1M/yr, down from 29**. Its operating loss in FY2025 was **-$166.9M**.

Meanwhile the same company's **drug discovery** line — co-development, milestones, and equity in spinouts — went from $27.2M (2024) to **$56.4M (2025)**, is guided to **$65–75M for 2026**, and threw off a **$48.2M mark-to-market gain on a single equity stake (Structure Therapeutics)**. And Insilico Medicine, which sells almost no software at all, earned **$106.3M in six months (H1 2026) and turned its first profit**, of which **97% came from drug licensing and milestones and 3% from software**.

That is the whole strategic argument for DeepRealm's pivot, written in other people's audited numbers. **Selling the computation is a bad business. Owning or co-owning the output of the computation is where the money is.** The rest of this document is the evidence.

The second finding matters just as much: **the "AI discovers new materials/drugs" claim has a poor verification record**, and where it has been checked hard by domain experts it has largely failed. Two peer-reviewed teardowns — one of DeepMind's GNoME, one of Berkeley's A-Lab — concluded, respectively, "scant evidence" of credible novel compounds and "**no new materials have been discovered in that work**." DeepRealm's differentiator (going all the way to synthesis recipes and validated protocols) is exactly the gap those critiques identify. That is a real opening, but it also means the bar for *proof* is now much higher than it was in 2023.

---

## 1. The established computational software incumbents

### 1.1 Schrödinger (NASDAQ: SDGR) — the single most important comparable

**Scale (10 Sep 2026):** share price **$18.79**, market cap **$1.41B**, 74.81M shares outstanding, revenue TTM $259.0M.

**Revenue history (from SEC XBRL companyfacts, CIK 0001490978 — authoritative):**

| FY | Total revenue | Software revenue | Drug discovery revenue | Gross profit | Blended GM | R&D expense |
|---|---|---|---|---|---|---|
| 2021 | $137.9M | — | — | $65.6M | 47.6% | $90.9M |
| 2022 | $181.0M | — | — | $101.0M | 55.8% | $126.4M |
| 2023 | $216.7M | $159.1M | $57.5M | $140.7M | 64.9% | $181.8M |
| 2024 | $207.5M | $180.4M | $27.2M | $132.1M | 63.6% | $201.8M |
| 2025 | $255.9M | $199.5M | $56.4M | $142.6M | 55.7% | $173.1M |

**The software business, decomposed (FY2025 10-K, filed 25 Feb 2026):**
- Software revenue **$199.5M, +11%**. But **ACV was $198.5M, only +4%** vs $190.8M — ACV is the truer demand signal; the 11% revenue figure is flattered by point-in-time recognition of on-premise renewals.
- **Software gross margin is falling as they move to hosted:** cost of software revenue was $29.5M (2023) → $36.9M (2024) → **$51.0M (2025)**, i.e. software GM **81.5% → 79.5% → 74.4%**, and **71% in Q2 2026**. Hosted revenue: $20.4M → $35.3M → **$45.1M**. Cloud compute is a real COGS line — this is what happens to a physics-simulation vendor that moves to SaaS.
- **Customer concentration:** top-20 pharma cohort = **$73.7M of software revenue (37%)** and **$80.8M of ACV (41%)**. Commercial cohort ACV $177.4M (2025) vs $165.8M (2024).
- **Only 27 commercial customers with ACV ≥$1.0M** in 2025, down from 29 in 2024 (two were acquired); average ACV among them rose $3.3M → **$3.9M**. Software used at **>1,750 academic institutions** (essentially free/cheap seeding).
- Schrödinger **changed its disclosed operating metrics in FY2025**, dropping "active customers" and old ACV cohorts. Read that as a leader whose seat-count story stopped working.

**Q2 2026 (reported 5 Aug 2026):** total revenue **$58.9M (+8%)**; software **$32.5M (−10%)**; drug discovery **$23.0M (+65%)**; contribution revenue $3.4M (−30%). OpEx $74.0M (R&D $41.0M, S&M $10.3M, G&A $22.7M). **Net income +$6.0M** (vs −$43.2M). Cash + restricted + marketable securities **$418.8M**. Quarterly ACV $29.6M (+27%), trailing-four-quarter ACV $208M. FY2026 guidance: **ACV $218–228M (10–15%)**; **drug discovery revenue raised to $65–75M** (from $55–65M) on an Ajax milestone.

**Their own drug pipeline strategy — study this closely, it is the template:**

| Program | Target | Indication | Stage |
|---|---|---|---|
| SGR-1505 | MALT1 | Oncology / immunology | Phase 1 |
| SGR-3515 | Wee1 / Myt1 | Oncology | Phase 1 |
| SGR-6016 | NLRP3 | Neurodegeneration | Preclinical |
| SDGR-3907 | NLRP3 | Inflammation / CVM | Preclinical |
| SDGR-4281 | MALT1 | Inflammation / immunology | Preclinical |
| SDGR-1820 | Oral cytokine | Inflammation / immunology | Preclinical |
| SDGR-2290 | SL degrader | Oncology | Preclinical |

Alongside this they run a **structured equity-in-spinouts model**: Nimbus Therapeutics (TYK2 → Takeda's TAK-279, Phase 3; ACC programme → Gilead), Morphic Therapeutics (α4β7, acquired by Eli Lilly), Structure Therapeutics (GLP-1R, APJR, DACRA, LPA1R), Ajax Pharmaceuticals (JAK2, Phase 1), and — announced **9 Sep 2026** — **Tectora Therapeutics**, co-founded with NEA and RA Capital, into which Schrödinger contributed SDGR-4594 and SDGR-8139 for equity. Named collaborators: Lilly, Takeda, BMS, Novartis, Otsuka, Bright Angel, Simcere.

The returns show up as investment gains, not revenue: **$48.2M mark-to-market gain on Structure Therapeutics in FY2025**, and in **January 2026 they sold part of that stake for $20.98M cash**. That single position outperformed a year of software ACV growth.

**Newest move — agentic AI:** **Bunsen**, "an AI co-scientist for molecular discovery," launched into early access **27 July 2026**, general release expected end-2026, sold on a **throughput-based licensing model** (not per-seat). Five business days later, **5 Aug 2026, a strategic collaboration + software agreement with Bristol Myers Squibb to deploy Bunsen across BMS research.** Note the pricing shift: the incumbent is abandoning seats for consumption because seats stopped growing.

### 1.2 The rest of the public comparables

| Company | Ticker | Mkt cap (10 Sep 2026) | Revenue | Growth | Margin | Notes |
|---|---|---|---|---|---|---|
| **Schrödinger** | SDGR | **$1.41B** | $255.9M FY2025 / $259.0M TTM | +23% FY25, +8.9% TTM | 55.7% blended GM; software 74.4% | ACV only +4% in FY2025 |
| **Certara** | CERT | **$1.12B** (−34.5% y/y) | $418.8M FY2025; $421.8M TTM | +8.75% FY25 | Q2-26 adj EBITDA $26.2M (~28%) | Net loss $1.6M FY2025; TTM net −$68.4M |
| **Simulations Plus** | SLP | **$372.6M** | $82.1M TTM (Software $45.1M / Services $36.9M) | +2.1% | **63.4% GM, 15.4% op margin, 9.9% net** | Only consistently profitable pure-play. **Being taken private by Altaris at $18.50/sh cash**; HSR expired 13 Aug 2026 |
| **Cadence** (owns OpenEye) | CDNS | **$78.4B** | $5.84B TTM | +14.7% | Net income $1.38B | Bought OpenEye Scientific for **~$500M**, closed 1 Sep 2022; now Cadence Molecular Sciences |
| **Synopsys** (owns QuantumATK, Ansys) | SNPS | **$76.2B** | $9.42B TTM; $7.05B FY2025 | +46.3% TTM (Ansys) | — | Closed **$35B Ansys** acquisition 17 Jul 2025; announced ~10% workforce cut (~2,000 roles) Nov 2025 |
| **Dassault Systèmes** (BIOVIA, Medidata) | DASTY | **$31.4B** | $7.09B TTM | −1.7% (USD) | Net income $1.51B | Agreed to buy **ArisGlobal for up to $2B** (Jul 2026); Q2-26 +4% revenue |

**Read the table again.** The two companies whose *entire business* is selling molecular computation into life sciences — Schrödinger and Certara — have a **combined market cap of $2.5B**, less than 2% of Cadence's. Simulations Plus, the only profitable one, is being bought for **$372M**. The category is being consolidated, not scaled.

### 1.3 Private and specialist vendors — the long tail

| Vendor | Product | Model | Status / notes |
|---|---|---|---|
| **Chemical Computing Group** | MOE, MOEsaic, PSILO; distributes Discngine | Annual licence, laptop→cluster→cloud, Windows/Linux/macOS | Private (Montreal). No public pricing. Financials not disclosed |
| **OpenEye / Cadence Molecular Sciences** | OMEGA, ROCS, FRED, Orion cloud platform | Subscription; Orion is consumption-priced on AWS | Inside Cadence since 2022; revenue not broken out |
| **Materials Design** | **MedeA** | Integrated environment wrapping third-party codes; contract research + services | **Exclusive worldwide commercial distributor of VASP** — this is the key mechanism: academic VASP is direct, industrial VASP goes through Materials Design |
| **QuantumATK** | Atomistic/DFT for semiconductors | Inside Synopsys | Sold as part of the EDA/TCAD stack, not as chemistry software |
| **BIOVIA** (Dassault) | Materials Studio, Pipeline Pilot, Discovery Studio, ELN/LIMS | Enterprise licence on 3DEXPERIENCE | Not separately disclosed in Dassault reporting |
| **COMSOL** | COMSOL Multiphysics | Perpetual + maintenance, per-module | Private, Swedish. Revenue not disclosed `[UNVERIFIED]` |
| **Gaussian, Inc.** | Gaussian 16, GaussView 6 | **One-time fee, 20-year term** | See hard pricing below |
| **Q-Chem** | Q-Chem QC package | Academic/commercial licence + IQmol/free GUI | Private; pricing on request `[UNVERIFIED]` |
| **VASP Software GmbH** | VASP 6.x | **One-time permanent fee per research group**, covers release + minor upgrades 3 yrs, wire transfer only, non-transferable between institutions | Group-based, not institutional; group leader is the only downloader |
| **CASTEP / BIOVIA** | Plane-wave DFT | Academic via UK consortium; commercial via BIOVIA Materials Studio | — |
| **Wavefunction** | Spartan | Per-seat perpetual | Small, education-heavy `[UNVERIFIED]` |
| **Cresset** | Flare, Forge, Spark | Annual subscription + CRO services | Private (Cambridge UK) |
| **Optibrium** | StarDrop, Cerella | Annual subscription | Private (Cambridge UK) |
| **Chemaxon** | Marvin, JChem, Instant JChem, Design Hub | Per-user annual; free academic tier historically | **Acquired by Certara** — announced 9 Jul 2024, closed 2 Oct 2024. `chemaxon.com/pricing` now 301-redirects to `certara.com/cxn/pricing` |

### 1.4 What people actually pay — hard price points

These are real, published list prices, which are rare in this industry and therefore worth quoting exactly. From Gaussian's own price PDFs (page last updated 11 Jan 2023):

| Item | USA commercial | India commercial | India academic |
|---|---|---|---|
| Gaussian 16 **site licence** | **$35,000** | **$48,700** (≈ ₹46.5 lakh) | **$6,950** (≈ ₹6.6 lakh) |
| Upgrade from G09 (site) | $25,000 | $34,800 | $6,250 |
| Single computer, 64-bit | $15,000 (+$5,000/extra machine) | $20,875 (+$6,950/extra) | $3,475 (+$1,400/extra machine type) |
| TCP Linda (required for cluster/LAN parallel) | $7,500 per machine type | $10,425 | $2,775 |
| GaussView 6 site licence | $10,000 | $13,925 | $4,875 (Windows) |

All licences are **one-time fees with a twenty-year term**. Note that **India commercial pricing is ~39% *above* US commercial pricing** while India academic is ~80% below — a deliberate arbitrage-blocking structure that also tells you a lot about how these vendors view the Indian industrial market.

**Mechanism facts worth internalising:**
1. The economics are **perpetual-fee + maintenance** for the old codes (Gaussian, VASP, COMSOL) and **annual ACV** for the platforms (Schrödinger, CCG, Certara). The platforms are moving to **hosted/consumption** (Schrödinger hosted = 47% of software revenue in Q2 2026 vs 30% trailing), which *destroys gross margin* (81% → 71%).
2. Distribution for the academic codes is often **outsourced to a commercial partner** (VASP → Materials Design; CASTEP → BIOVIA). That is a template: you can own the science and let someone else own the industrial channel.
3. **Academic seeding is universal and free-ish.** Schrödinger: 1,750+ academic institutions. Gaussian India academic is 1/7th the commercial price. The funnel is: train the PhD, they take it to industry.

---

## 2. The AI-native cohort

### 2.1 Drug discovery

| Company | What they actually sell | Model | Funding / scale | Real validated output |
|---|---|---|---|---|
| **Isomorphic Labs** (Alphabet) | Nothing yet, publicly. Co-development of drug programmes | Upfront + milestones + royalties; no software product | **$600M Series A** (Mar 2025, Thrive lead, GV + Alphabet); **$2.1B Series B** (12 May 2026, Thrive lead) — second-largest biotech round ever; **~$2.7B total** | **Lilly: $45M upfront, up to $1.7B milestones + royalties. Novartis: $37.5M upfront, up to $1.2B, 3 targets, expanded by 3 more in 2024.** No disclosed clinical candidate as of the $2.1B raise — press explicitly noted they "raised $2B without disclosing a single detail about its drugs" |
| **Recursion** (RXRX) | Own pipeline + partnered discovery; Recursion OS | Own-the-asset + partner milestones | Mkt cap **$1.70B**; FY2025 revenue **$74.7M**; TTM **$54.9M (−15.1%)**; FY2025 operating loss **−$648.1M**; cash ~$545.7M (Jun 2026); **opex cut 40%** in 2026 guidance | **5 clinical programmes**: REC-4881 (MEK1/2, FAP, Ph2), REC-617 (CDK7, Ph1/2), REC-1245 (RBM39, Ph1), REC-3565 (MALT1, Ph1), REC-4539 (LSD1, Ph1). Partnerships: **Roche/Genentech up to $12B**, **Sanofi up to $5.2B ($30M earned)**, Bayer, Merck KGaA. >$500M partnership inflows; 5 milestones achieved |
| **Exscientia** | — (gone) | — | Acquired by Recursion for **$688M all-stock**, announced 8 Aug 2024, closed Nov 2024 | See §3.3. Founder/CEO Andrew Hopkins **fired Feb 2024** over inappropriate relationships with two employees; pipeline had already been cut to two oncology programmes in Oct 2023 |
| **Insilico Medicine** (HKEX) | Drug assets + Pharma.AI software (Chemistry42 etc.) | **Primarily licence-out: upfront + milestones.** Software is 3% of revenue | **HK IPO Dec 2025, ~$293M** — 2025's largest HK biotech IPO. **H1 2026 revenue $106.3M (+287%), net profit $35.5M** (adj. $51.2M) — **first profit** | **Rentosertib (ISM001-055, TNIK)**: Phase 2a published in **Nature Medicine, Jun 2025**; **Phase 3 started in China 2026**. Deals: **Lilly up to $2.75B** (Mar 2026), **SK Biopharmaceuticals $2.5B** (Jun 2026), **Takeda ~$600M** (Jul 2026); ~$7.3B "up to" contract value announced in 2026 |
| **Iktos** | Generative chemistry (Makya) + synthesis planning (Spaya) | Software licence **and** co-discovery with milestones | **€15.5M raised 2023**; small | **Servier: €1B+ multi-target deal (Jan 2026)**; **Pierre Fabre oncology collaboration (Jan 2026)** |
| **Chai Discovery** | Chai-1 / Chai-2 structure + antibody design models | Freemium models + partnerships | **$70M Series A** (Aug 2025) → **$130M Series B at $1.3B** (Dec 2025) → **$400M at $3.8B** (Jul 2026), OpenAI- and Jobs-family-backed | Novartis deal preceded the $400M round. Chai-2 zero-shot antibody design claims are the strongest technical asset |
| **EvolutionaryScale** | ESM3 protein language model | Model licences / API | **$142M seed** (Jun 2024, Nvidia + Amazon) | **Wound down — team hired by CZ Biohub, Nov 2025**, described as "apparent end of AI startup." A $142M-seed cautionary tale |
| **Xaira Therapeutics** | Own pipeline | Own-the-asset | **>$1B launch funding, Apr 2024** (ARCH, Foresite) | No disclosed clinical asset as of 2026 `[UNVERIFIED — no primary confirmation reached]` |
| **Genesis Molecular AI** | Structure prediction + generative chemistry | Co-development | Claims a model beating AlphaFold 3 using synthetic physics data (Oct 2025); funding not confirmed here `[UNVERIFIED]` | — |

### 2.2 Materials, chemicals, autonomous labs

| Company | What they sell | Model | Funding | Reality check |
|---|---|---|---|---|
| **Periodic Labs** | "AI scientist" + autonomous physical labs; targeting superconductors | Pre-product | **$300M seed**, announced ~30 Sep 2025 — record seed. Founders **Liam Fedus** (ex-OpenAI VP) and **Ekin Dogus Cubuk** (ex-Google Brain, a GNoME author); Bezos-backed | Nothing shipped. The single biggest bet that "AI + robot lab" is the right unit |
| **Lila Sciences** (Flagship) | "Scientific superintelligence" + autonomous labs | Pre-product | **$350M Series A** total incl. **$115M Nvidia-backed extension Oct 2025**; **>$1.3B valuation** | Nothing shipped publicly |
| **CuspAI** | Search engine for materials (started with carbon capture / MOFs) | Discovery-as-a-service + coalition model | **$30M seed** (Jun 2024) → **$450M Series B at $2.6B** (Jul 2026), Bezos Expeditions co-lead. Founded by **Max Welling** | Launched an "AI Materials Coalition." Valuation went $520M → $2.6B in 9 months |
| **Orbital Materials → Orbital Industries** | **Pivoted.** Now sells data-centre cooling hardware and a PFAS-free dielectric fluid, via "Orbital IT"; **Orb** simulation engine underneath | **Sells physical product**, not software | **$50M Series B** (28 May 2026) led by Plural; NVentures, Radical Ventures, Compound, Fly Ventures | **The most instructive data point in this document.** An "AlphaFold for materials" concluded it could not monetise discovery and moved down the stack to hardware. Amazon carbon-removal pilot Dec 2024 |
| **Chemify** (Lee Cronin, Glasgow) | **Chemputers** — programmable synthesis hardware + χDL chemical description language | **Sells machines + digital chemistry services** | **>$50M Series B** (21 Oct 2025); **Zeon corporate investment Feb 2026** | Three validation papers published **Apr 2026**. Closest existing analogue to DeepRealm's "simulation → recipe → physical lab" ambition |
| **Citrine Informatics** | Materials informatics platform (now **Omni** and **Apex**, Dec 2025) | Enterprise SaaS to chemicals/materials firms | **Only $16M Series C (Jan 2023)** after a decade | The oldest pure-play materials-informatics vendor is still sub-scale. That is a market signal |
| **Uncountable** | R&D data / experiment management for chemicals & materials | Enterprise SaaS | **$27M Series A (Jun 2025)** | Sells the *system of record*, not the discovery. Quietly the most defensible small business in the category |
| **Kebotix** | Self-driving lab for chemicals | — | — | No recent activity found `[UNVERIFIED — likely dormant or absorbed]` |
| **Enthought** | Scientific Python consulting + digital transformation for R&D | **Services / consulting** | Private | Profitable services model; no product risk |
| **Radical AI** | AI + autonomous labs for materials | — | Funding not confirmed here `[UNVERIFIED]` | — |
| **"Emerald AI"** | Ambiguous name — Emerald AI is a **data-centre energy** company, not a lab company. If Emerald Cloud Lab was meant: cloud-lab-as-a-service, remote wet lab | — | — | `[UNVERIFIED]` — no 2025/26 primary source reached for either under this name |

### 2.3 Big tech and the model layer (they give it away — this is your cost floor)

- **Google DeepMind:** **GNoME** (Nature, Nov 2023) — 2.2M predicted crystals, 380k claimed stable. **AlphaFold 3** (2024). Both released free/limited-licence. Spun out **Isomorphic Labs** to capture value in drugs, not software.
- **Microsoft:** **MatterGen** (Nature, Jan 2025) — generative inorganic materials design; **MatterSim** (2024) — universal ML force field; **Azure Quantum Elements**; **Microsoft Discovery** agentic R&D platform (May 2025). Sold as *Azure consumption*, i.e. the model is a loss-leader for cloud.
- **Meta FAIR Chemistry:** **OMat24** (Oct 2024) — open inorganic materials dataset + models; **OMC25** open molecular crystals (Nature, Feb 2026). Free, open-licensed. Meta has no monetisation intent — pure commoditisation play.
- **NVIDIA:** **ALCHEMI** (materials/chemistry microservices) and **BioNeMo** (biology). Free-to-cheap microservices that sell GPUs. **Certara–NVIDIA BioNeMo Agent Toolkit partnership, 7 Jul 2026.** NVentures is also an equity investor in **Lila Sciences** and **Orbital**.

**Implication for DeepRealm:** the *model* layer and the *dataset* layer are being deliberately commoditised to zero by four companies with combined trillions in market cap. Do not plan to sell a model. Plan to sell what a model cannot produce: a verified physical outcome.

---

## 3. The critical read — what actually worked, what didn't

### 3.1 Materials: the two teardowns you must know by heart

**GNoME.** Anthony K. Cheetham and Ram Seshadri, *Chemistry of Materials* **2024, 36, 3490–3495**, DOI 10.1021/acs.chemmater.4c00643 (155 citations as of Sep 2026), reviewed DeepMind's claim of millions of new materials and concluded: *"we examine the claims of this work here, unfortunately finding **scant evidence for compounds that fulfill the trifecta of novelty, credibility, and utility**. While the methods adopted in this work appear to hold promise, there is clearly a great need to incorporate domain expertise in materials synthesis and crystallography."* In plain terms: most of the 380k "stable" structures were combinatorial elemental substitutions into known structure types.

**A-Lab.** Josh Leeman, Yuhan Liu, Joseph Stiles, Scott B. Lee, Prajna Bhatt, Leslie M. Schoop and Robert G. Palgrave, *PRX Energy* **3, 011002 (2024)**, reviewed **all 43** compounds the Berkeley autonomous lab (Szymanski et al., *Nature* **624**, 86, 2023) claimed to have discovered. Their conclusion, verbatim from the abstract: *"We discuss all 43 synthetic products and point out four common shortfalls in the analysis. These errors unfortunately lead to the conclusion that **no new materials have been discovered in that work**."* Their two named root causes are directly relevant to DeepRealm's product: **(i) automated Rietveld refinement of powder XRD is not yet reliable**, and **(ii) disorder is systematically neglected in predictions** — predicted compounds put each element on a distinct crystallographic site, whereas real materials share sites. The *Nature* paper was **formally corrected in January 2026**, and C&EN reported that questions remain unanswered.

**What this means commercially:** the industry has now been burned twice on "AI found N new materials." Any DeepRealm claim of a novel candidate will be met by exactly these two objections. **Conversely: whoever solves reliable automated structure verification and disorder-aware prediction owns the credibility layer of this entire field.** That is a harvestable, defensible position — and it is a *validation* product, not a *discovery* product.

### 3.2 Drugs: the numbers are better than the materials story, but the money is in the wrong place

The most rigorous public read (ProMarket, 2 Jul 2026, citing a Boston Consulting Group analysis of **~24 AI-discovered molecules**):

| Phase | AI-discovered molecules | Historical industry norm | Approx. cost per trial |
|---|---|---|---|
| Phase 1 (safety) | **80–90% success** | ~50% | ~$4M |
| Phase 2 (efficacy) | **~40%** — no better than industry | ~40% | ~$13M |
| Phase 3 | **No data yet** | ~60% | $20M+ |

Net effect: end-to-end approval odds improve from ~5–10% to ~9–18% — **but every gain is in the cheapest stage.** The ~$2.6B cost of bringing a drug to market is dominated by Phase 2/3 failures, and AI has moved none of that. The article's framing is the correct one: **AI conquered molecular design (the cheap problem) and left target validation and efficacy prediction (the expensive problems) untouched.**

This is confirmed by outcomes, not just analysis. Endpoints News, Oct 2023: *"After years of hype, the first AI-designed drugs fall short in the clinic."*

### 3.3 The specific failures, honestly catalogued

- **Exscientia.** Cut its "rapidly emerging pipeline" to two oncology programmes (Oct 2023) after EXS-21546 (A2A) was dropped. **CEO and founder Andrew Hopkins fired February 2024** after an investigation into inappropriate relationships with two employees; subsequently faced legal action over the dismissal. Sold to Recursion for **$688M all-stock** (Aug 2024, closed Nov 2024) — a fraction of its peak valuation. **More layoffs immediately after closing (Nov 2024).**
- **Recursion.** **May 2025: halted four programmes at once.** REC-994 (cerebral cavernous malformation, Ph2) — long-term SYCAMORE extension showed the treatment arm "did not sustain initial promising results and was indistinguishable from natural history." REC-2282 (NF2 meningioma, Ph2) — "limited tumour shrinkage and clinical activity." REC-3964 (*C. difficile*, Ph2) — dropped strategically. REC-4209 (IPF, preclinical) — dropped. FY2025 operating loss **−$648.1M** on **$74.7M** revenue; **TTM revenue is now falling (−15.1%)**; opex being cut **40%** in 2026. Share price **$3.17**, down from a 52-week high of $7.18.
- **EvolutionaryScale.** $142M seed in Jun 2024 from Nvidia and Amazon; **team absorbed by CZ Biohub in Nov 2025** — effectively wound down in ~17 months.
- **Orbital Materials.** Rebranded to **Orbital Industries** and pivoted out of materials discovery into **data-centre cooling hardware** by May 2026.
- **Simulations Plus.** The one profitable pure-play: **cut guidance in summer 2026**, drew multiple securities-law investigations over the guidance cut and accounting disclosures, and **agreed to be taken private by Altaris at $18.50/share**.
- **Certara.** Market cap down **34.5% year-on-year** to $1.12B; TTM net loss $68.4M; divesting its Regulatory/Medical Writing business (Apr 2026); CFO transition (Jun 2026).
- **Citrine Informatics.** Ten-plus years in materials informatics, last disclosed raise **$16M (2023)**.

### 3.4 So which business model has actually generated revenue?

Ranked by evidence, best to worst:

1. **Licence-out the asset — upfront + milestones + royalties.** *This is the only model with proven, large, growing cash receipts.* Insilico: **$103.1M in H1 2026 from drug discovery/pipeline vs $2.7M from software**, and it is **profitable**. Recursion: >$500M partnership inflows, $30M earned from Sanofi alone. Schrödinger's fastest-growing line is drug discovery (+65% in Q2 2026). Iktos, with a tiny €15.5M balance sheet, signed a **€1B+ headline deal with Servier**.
2. **Equity in spinouts.** Schrödinger's **$48.2M Structure Therapeutics MTM gain (FY2025)** and **$20.98M realised in Jan 2026** exceeded its entire ACV growth. Low cash cost, long duration, lumpy.
3. **Enterprise software subscription.** Real but structurally capped: Schrödinger ACV **$198.5M growing 4%**; Certara software **$48.8M/quarter growing 4%**; SLP software **$45M/yr**. Nobody in this category has ever earned an operating profit at scale except Simulations Plus, at $82M revenue.
4. **Selling physical product / instruments.** Chemify (chemputers), Orbital Industries (cooling hardware). Early, but note that two credible teams independently concluded hardware was easier to sell than discovery.
5. **Own the asset alone, to approval.** **Zero AI-native company has an approved drug.** Insilico's rentosertib entering Phase 3 in China is the furthest anyone has got, and that took from ~2019 to 2026.

**Headline caveat on all "up to $X billion" deal values:** almost every number in the AI-pharma press is a *biobucks* maximum. Isomorphic's actual cash from Lilly and Novartis was **$82.5M of upfronts** against $2.9B of announced potential. Insilico's ~$7.3B of 2026 announcements produced $103.1M of actual H1 revenue. **When building a pipeline to track this market, store upfront and biobucks as separate fields — they differ by 20–40×.**

---

## 4. Where DeepRealm could win

1. **Do not sell simulation software.** The leader captures <$200M ACV globally at 4% growth with 27 customers ≥$1M. There is no venture-scale outcome there, and Microsoft/Meta/NVIDIA are pushing the model layer to zero.
2. **Attack the credibility gap the critiques named.** Cheetham/Seshadri and Leeman/Palgrave both fault the field for (a) unreliable automated Rietveld/XRD verification and (b) ignoring disorder and site-sharing. A system that outputs *"here is the candidate, here is the recipe, here is the diffraction pattern you should see, and here is how we distinguish it from the known phase"* directly answers the standing objection to every competitor.
3. **Sell the recipe, not the candidate.** Chemify and Orbital both concluded discovery alone doesn't monetise. The recipe/protocol layer between simulation and a physical lab is unoccupied by any large incumbent — BIOVIA and Certara sell the *record* of experiments, not the *design* of them.
4. **Copy Schrödinger's equity-in-spinout structure, not its software P&L.** Their best return in FY2025 was an equity position. India-specific angle: co-development with Indian CDMOs, specialty chemical makers and generics formulators, taking milestones and equity rather than licences.
5. **Quantum is a differentiator only where correlation matters.** Kanad's FeS-cluster work maps to exactly the chemistry (transition-metal catalysis, magnetic materials, battery cathodes) where DFT is known to be unreliable and where classical ML force fields have no training signal. That is a narrow but real wedge nobody in the table above occupies.
6. **The verification/benchmarking business is a real standalone product.** The field has no trusted referee. Being the referee is a defensible position and a natural on-ramp to being the discoverer.

---

## 5. Data sources for a competitive-intelligence pipeline

Practical notes from building this document — this is what worked and what didn't, today.

**Worked, free, no key, machine-readable:**
- **SEC EDGAR** — `data.sec.gov/api/xbrl/companyfacts/CIK##########.json` (full financial history), `data.sec.gov/submissions/CIK##########.json` (filing index), and the raw 10-K/10-Q HTML under `sec.gov/Archives/edgar/data/...`. Requires a descriptive `User-Agent` with a contact email. **~10 req/s limit.** Public domain. This gave the authoritative Schrödinger revenue split that no press release contained.
- **Google News RSS** — `news.google.com/rss/search?q=<urlencoded>&hl=en-US&gl=US&ceid=US:en`. Returns ~15–20 items with titles, sources, pubDates. Free, no key, no visible rate limit at low volume. **This was the single most productive discovery tool in this research.** Terms of use restrict redistribution — use it for lead generation, then fetch the primary source.
- **CrossRef REST API** — `api.crossref.org/works/<DOI>`. Free, no key, polite pool with a mailto. Gave exact authors/journal/pages for both critique papers.
- **Semantic Scholar Graph API** — `api.semanticscholar.org/graph/v1/paper/DOI:<doi>?fields=...`. Free (100 req/5min unauthenticated; API key raises it). **Returned the full Cheetham/Seshadri abstract that the ACS site blocked.**
- **Frankfurter** (`api.frankfurter.dev`) — free ECB FX rates, no key.
- **stockanalysis.com** — clean per-ticker financials and market caps; scrapable via a rendering fetch. Not licensed for redistribution; use as a cross-check, anchor on EDGAR.
- **stocktitan.net** — full press-release text for US tickers at stable slugs; excellent for quarterly detail that IR sites hide behind Cloudflare.
- **Vendor price PDFs** — e.g. `gaussian.com/wp-content/uploads/dl/{in_com,in_acad,us_com}.pdf`. Extractable with zlib-decompressed PDF stream parsing. Rare, high-value public pricing.

**Blocked or degraded (as of 10–11 Sep 2026):**
- **Bing, DuckDuckGo, Mojeek, SearX, Marginalia** — all either CAPTCHA-gated or (Bing) silently truncate multi-word queries to the first term for bot traffic. Do **not** build a pipeline on scraped web search.
- **Wikipedia** — `en.wikipedia.org/wiki/...` returned 404 via the fetch tool; the MediaWiki API worked from curl but has no articles for Recursion or Exscientia.
- **Cloudflare-protected IR sites** (`ir.schrodinger.com`) — curl blocked, browser-emulating fetch worked. Use EDGAR instead.
- **Publisher sites** — ACS (403), APS (403), Nature (auth redirect), PitchBook (403), C&EN (406). Route around via CrossRef/Semantic Scholar/PMC.

**Additional sources to add for a production pipeline (not exercised here):**
- **ClinicalTrials.gov API v2** (`clinicaltrials.gov/api/v2/studies`) — free, no key. Ground truth on every pipeline claim in §2.1; lets you detect silent discontinuations before press releases.
- **EU CTIS**, **WHO ICTRP**, **CTRI (India)** for non-US trials — Insilico's rentosertib Phase 3 is a China trial and will not appear in ClinicalTrials.gov.
- **PatentsView API** (free, USPTO), **EPO OPS** (free tier, 4GB/month), **Google Patents BigQuery** (paid, bulk) — track what these companies actually file, which leads press by 18 months.
- **Materials Project API** (free, key required, ~5,000 req/day), **OQMD**, **NOMAD**, **AFLOW**, **ICSD** (paid, ~€3–6k/yr institutional `[UNVERIFIED]`), **COD** (free, CC0) — the reference sets you need to *rebut or confirm* novelty claims, which is precisely the Cheetham/Palgrave test.
- **ChEMBL** (free, CC BY-SA, REST + bulk), **PubChem PUG-REST** (free, 5 req/s), **Reaxys**/**SciFinder** (paid, per-seat, ~$10–40k/yr `[UNVERIFIED]`), **USPTO reaction corpus / ORD (Open Reaction Database, free CC BY-SA)** — the synthesis-recipe training data.
- **Crunchbase API** (paid, from ~$49/mo basic to enterprise), **Dealroom**, **PitchBook** (enterprise, ~$25k+/yr `[UNVERIFIED]`) for funding rounds; **UK Companies House API** (free) and **EDGAR Form D** (free) as no-cost substitutes for private-company signals.
- **HuggingFace Hub API** (free) — model download counts for MatterGen, ESM3, OMat24, Chai-1. A genuine adoption signal for the model layer.
- **GitHub API** (free, 5k req/hr authenticated) — stars/forks/contributors on the open codes (ASE, pymatgen, PySCF, Psi4) to map the open-source substitution threat.
- **Company IR RSS + press-release feeds**, and **conference exhibitor lists** (ACS, MRS, CPHI, Informex) for the long tail of private vendors that never appear in news.

---

## Sources

- Schrödinger FY2025 Form 10-K (filed 2026-02-25): https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm
- Schrödinger SEC XBRL company facts: https://data.sec.gov/api/xbrl/companyfacts/CIK0001490978.json
- Schrödinger Q2 2026 results (5 Aug 2026): https://www.stocktitan.net/news/SDGR/schrodinger-reports-second-quarter-2026-financial-v0wupd2sr7kj.html
- Schrödinger introduces Bunsen (27 Jul 2026): https://www.stocktitan.net/news/SDGR/schrodinger-introduces-bunsen-an-ai-co-scientist-for-molecular-omj6xgrbdsjz.html
- Schrödinger pipeline: https://www.schrodinger.com/pipeline/
- Schrödinger products: https://www.schrodinger.com/
- SDGR market data: https://stockanalysis.com/stocks/sdgr/ and /financials/
- Certara market data: https://stockanalysis.com/stocks/cert/ and /financials/
- Certara news and Q2 2026 results: https://www.stocktitan.net/news/CERT/
- Simulations Plus market data: https://stockanalysis.com/stocks/slp/ and /financials/
- Recursion market data: https://stockanalysis.com/stocks/rxrx/ and /financials/
- Recursion pipeline: https://www.recursion.com/pipeline
- Recursion halts four programmes (GEN, 5 May 2025): https://www.genengnews.com/topics/artificial-intelligence/recursion-halts-four-pipeline-programs-sharpening-cancer-rare-disease-focus/
- Isomorphic Labs $600M Series A and Lilly/Novartis terms (GEN, 31 Mar 2025): https://www.genengnews.com/topics/artificial-intelligence/deepmind-spinout-isomorphic-labs-raises-600m-toward-ai-drug-design/
- Isomorphic Labs: https://www.isomorphiclabs.com/
- Insilico Medicine H1 2026 results: https://www.unite.ai/insilico-medicine-posts-first-profit-106-3m-revenue-in-first-half-of-2026/
- "Pharma's AI Boom Has Bet on the Wrong Bottleneck" (ProMarket, 2 Jul 2026): https://www.promarket.org/2026/07/02/pharmas-ai-boom-has-bet-on-the-wrong-bottleneck/
- Cheetham & Seshadri, *Chem. Mater.* 2024, 36, 3490–3495 (GNoME critique): https://doi.org/10.1021/acs.chemmater.4c00643 — abstract via https://api.semanticscholar.org/graph/v1/paper/DOI:10.1021/acs.chemmater.4c00643
- Leeman, Liu, Stiles, Lee, Bhatt, Schoop & Palgrave, *PRX Energy* 3, 011002 (2024) (A-Lab critique): https://doi.org/10.1103/PRXEnergy.3.011002 — metadata via https://api.crossref.org/works/10.1103/PRXEnergy.3.011002
- Orbital Industries $50M Series B and pivot (tech.eu, 28 May 2026): https://tech.eu/2026/05/28/orbital-industries-secures-50m-to-scale-data-centre-infrastructure-systems/
- Cadence market data: https://stockanalysis.com/stocks/cdns/
- Synopsys market data: https://stockanalysis.com/stocks/snps/
- Dassault Systèmes market data: https://stockanalysis.com/quote/otc/DASTY/
- Gaussian pricing index: https://gaussian.com/pricing/ ; India commercial https://gaussian.com/wp-content/uploads/dl/in_com.pdf ; India academic https://gaussian.com/wp-content/uploads/dl/in_acad.pdf ; US commercial https://gaussian.com/wp-content/uploads/dl/us_com.pdf
- VASP licensing FAQ (Materials Design as exclusive commercial distributor): https://www.vasp.at/info/faq/ ; https://www.vasp.at/sign_in/registration_form/
- Chemical Computing Group products: https://www.chemcomp.com/en/Products.htm
- Materials Design MedeA: https://www.materialsdesign.com/medea-software
- Chemaxon → Certara redirect observed at: https://chemaxon.com/pricing → https://www.certara.com/cxn/pricing
- FX rate: https://api.frankfurter.dev/v1/latest?base=USD&symbols=INR
- Headlines used as leads and cross-checks (via Google News RSS): Fierce Biotech "Alphabet's AI biotech Isomorphic Labs bags $2.1B series B" (12 May 2026); Reuters "Biotech firm Recursion to buy smaller peer Exscientia for $688 million" (8 Aug 2024); STAT "Recursion cuts more jobs after finalizing Exscientia merger" (26 Nov 2024); GEN "Exscientia Fires CEO for 'Inappropriate' Relationships with Two Employees" (13 Feb 2024); Endpoints News "After years of hype, the first AI-designed drugs fall short in the clinic" (19 Oct 2023); Endpoints News "Zuckerberg-backed Biohub hires EvolutionaryScale team in apparent end of AI startup" (6 Nov 2025); TechCrunch "Former OpenAI and DeepMind researchers raise whopping $300M seed" (30 Sep 2025); Reuters "AI lab Lila Sciences tops $1.3 billion valuation with new Nvidia backing" (14 Oct 2025); Tech Funding News "Bezos Expeditions co-leads CuspAI's $450M Series B" (20 Jul 2026); C&EN "AI drug synthesizer Chemify raises $50 million" (21 Oct 2025); C&EN "'Nature' robot chemist paper corrected, but some questions remain unanswered" (29 Jan 2026); The Register "Boffins deem Google DeepMind's material discoveries rather shallow" (11 Apr 2024); NYT "Chai Discovery, an A.I. Drug Start-Up, Raises $400 Million" (14 Jul 2026); GEN "Lilly Grows AI Footprint with Up-to-$2.75B Insilico Collaboration" (30 Mar 2026); pharmaphorum "Servier signs €1bn-plus AI pact with Iktos" (8 Jan 2026); pharmaphorum "Insilico ends 2025 with $293m Hong Kong IPO" (31 Dec 2025); Synopsys "Synopsys Completes Acquisition of Ansys" (17 Jul 2025); Reuters "Synopsys plans 10% job cuts after Ansys deal closure" (12 Nov 2025); Business Wire "Cadence Completes Acquisition of OpenEye Scientific" (1 Sep 2022); Investing.com "Simulations Plus agrees to $18.50 per share Altaris buyout" (16 Jun 2026); Business Wire "Uncountable Secures $27M in Series A" (17 Jun 2025); Business Wire "Citrine Informatics Raises $16M in Series C" (4 Jan 2023); Nature Medicine "A generative AI-discovered TNIK inhibitor for idiopathic pulmonary fibrosis: a randomized phase 2a trial" (3 Jun 2025); Microsoft Research "MatterGen: A new paradigm of materials design with generative AI" (16 Jan 2025); Nature "A generative model for inorganic materials design" (16 Jan 2025); Nature "Open Molecular Crystals 2025 (OMC25) dataset and models" (4 Feb 2026).
