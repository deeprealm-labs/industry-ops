# HOW YOU ACTUALLY BUY A MOLECULE
## The reagent economy end-to-end: catalogs, building blocks, buyability, APIs, regulation

**Prepared for:** DeepRealm Labs (Mukul Kumar, mk@deeprealm.in) — Kanad pivot to end-to-end discovery + synthesis-recipe generation
**Research date:** 2026-09-10 / 2026-09-11. All figures carry an as-of date. Unverifiable claims are tagged `[UNVERIFIED]`.

---

## 0. Bottom line

Buyability is a **solved data problem with unsolved commercial access**. Every molecule you can realistically start a synthesis from lives in one of four pools:

1. **~5–8 million physically-in-stock catalog compounds** (Enamine ~300–370K building blocks + ~4.8M screening compounds; MolPort 5.8M in-stock; Mcule In-Stock 7.17M) — ship in 1–14 days.
2. **~140 million "catalog-listed but really make-on-demand" compounds** (Mcule Full = 140,523,943 as of 2026-08-01; eMolecules >83M part numbers) — weeks to months, non-trivial failure rate.
3. **~10^11–10^12 combinatorial make-on-demand spaces** (Enamine REAL Space 94.5B @ 2026-04; xREAL 4 trillion; Chemspace Freedom Space 296.4B) — these are *not enumerated inventory*, they are (reagent × validated-reaction) products with a stated ~80% success rate and a 3–4 week lead time.
4. **Everything else** — custom synthesis, quote-only, 6–16 weeks, price on request.

The commercial reality: **the free APIs give you structures, not prices.** PubChem, ZINC22, CAS Common Chemistry and mcule's public tier will tell you *who sells it*; getting **price / purity / pack size / lead time programmatically** requires a paid or key-gated relationship with MolPort, Chemspace, Mcule (auth tier), or eMolecules ePLUS. Budget for 2–4 such agreements. That is the single highest-leverage procurement decision for a "candidate → recipe → real lab" system.

---

## 1. The structure of the reagent economy

Five distinct layers, each with different economics:

| Layer | Who | What they actually sell | Margin/price behaviour |
|---|---|---|---|
| **Bulk / commodity** | Petrochemical & fine-chemical plants (BASF, Dow, Indian Oil, Deepak Nitrite, Aarti Industries) | Solvents, acids, bases by the tonne/drum | $1–20/kg |
| **Fine chemical manufacturers** | Enamine, TCI, BLD Pharm, Ambeed, Combi-Blocks, Apollo Scientific, Fluorochem, Strem | Actual synthesis of building blocks, 1 g – 25 kg | $1–50/g at gram scale |
| **Brand catalog houses** | Sigma-Aldrich (Merck KGaA), Thermo Scientific Chemicals (ex-Alfa Aesar/Acros), Avantor/J.T.Baker, Honeywell Fluka | Repackaging + QC + COA + logistics + liability | 5–50× the bulk price per gram |
| **Distributors / channel** | VWR (Avantor), Fisher Scientific (Thermo), Indian agencies (Jignesh, Kush Scientific, Lab Line, Airavata) | Local stock, credit, customs clearance, institutional rate contracts | 5–25% off list, taken from their own margin |
| **Aggregators / marketplaces** | eMolecules, MolPort, Mcule, Chemspace, ZINC22, Reaxys Commercial Substances | *Data* — the union of everyone's catalog + price + availability | Subscription / SaaS |

**Key structural fact:** the brand catalog houses (Sigma, Thermo) are *not* where the building blocks come from. They are a QC + logistics + brand layer. Roughly the bottom of the funnel: Enamine, WuXi, BLD, Ambeed, Bide, Aablocks, Fluorochem physically make most novel heteroaromatic building blocks; Sigma/Thermo resell a curated slice at a large multiple.

---

## 2. The majors — scale, catalog size, delivery

| Company | Ownership / listing | Revenue (as-of) | Market cap (as-of) | Catalog size | Delivery norms |
|---|---|---|---|---|---|
| **Merck KGaA Life Science / Sigma-Aldrich / MilliporeSigma** | Merck KGaA (ETR:MRK) | Life Science sector €8,980M FY2025 (2024: €8,916M). Science & Lab Solutions BU (this is the reagent catalog) **€4,536M FY2025**, down 2.9% from €4,672M FY2024. Process Solutions €3,785M; Life Science Services €659M | **$66.51B** (Sept 2026, companiesmarketcap) | **>300,000 products** (reagents, cell culture, enzymes, solvents, labware) | Next-day to 2 weeks in US/EU; 2–8 weeks into India |
| **Thermo Fisher Scientific** (Fisher Scientific, Thermo Scientific Chemicals ← Alfa Aesar + Acros Organics) | NYSE:TMO | **$44.56B FY2025**, +4% | **$223.05B** (2026-09-10, stockanalysis) | Alfa Aesar line alone: **46,000+ products in stock**; whole Fisher channel is millions of SKUs incl. third-party brands | Alfa Aesar rebranded into Thermo Scientific Chemicals in 2021; Fisher is the dominant US/EU institutional channel |
| **Avantor (VWR, J.T.Baker, Macron, RANKEM in India)** | NYSE:AVTR | **$6.55B FY2025** (2024: $6.78B). VWR Distribution & Services segment ~$4.7B rev / $543M adj. op. income; Bioscience & Medtech ~$1.8B / $486M | **$10.0B** (2026-09-10, stockanalysis). Note a May-2026 reading of $5.67B — the stock re-rated hard in 2026 on the "Revival" plan; treat cap as volatile | Distributor-scale; "product agnostic" channel strategy announced with FY2025 results | VWR is the largest pure distribution channel in Western labs |
| **TCI (Tokyo Chemical Industry)** | Private, Japan | TCI India Pvt Ltd ₹50–100 Cr (~$6–12M) FY ending 2025-03-31 (Tracxn band) | Private | **~30,000 products** (sources range 28,000–40,000) | Strong in synthetic-organic reagents: coupling reagents, fluorinating agents, chiral building blocks, protecting groups. Japan/India/US warehouses |
| **Enamine** | Private, Ukraine (Kyiv; screening stock relocated to Sokal) | Not disclosed `[UNVERIFIED]` | Private | **4,805,572 screening compounds**; **300,000+ building blocks in stock** (marketing also quotes 350–370K); MADE catalog **1.35 billion** reagents; produces ~225,000 new compounds/yr; 650+ chemists | In-stock 1–7 days from US/EU logistics hubs; US stock 2–3 days domestic; Fast MADE 7–10 business days; REAL make-on-demand 3–4 weeks |
| **Apollo Scientific** (UK, Stockport) | Private | `[UNVERIFIED]` | Private | **>92,000 chemicals**; specialist in fluorochemicals, aromatics, heterocycles | UK/EU next-day for stock |
| **ChemDiv** (San Diego) | Private | `[UNVERIFIED]` | Private | **1,522,032 compounds** collection | Screening plates |
| **Life Chemicals** | Private | `[UNVERIFIED]` | Private | Diversity Set PS4 **50,240**; ChemDiversity phenotypic **7,600**; BioDiversity phenotypic **15,900**; >50 med-chem filters applied | Pre-plated focused libraries |
| **OTAVA** | Private, Ukraine | `[UNVERIFIED]` | Private | General Fragment Library **11,726** fragments at ≥95% purity | |
| **ChemBridge** | Private, San Diego | `[UNVERIFIED]` | Private | Screening libraries + building blocks; CNS set 20,000 | |
| **Combi-Blocks, Ambeed, BLD Pharm, Fluorochem, Strem (Ascensus Specialties), Cayman Chemical, Santa Cruz Biotechnology** | All private | `[UNVERIFIED]` | Private | Boronic acids, heterocycles, catalysts/ligands, organometallics, bioactives. Counts not published on public pages — must be scraped `[UNVERIFIED]` | Combi-Blocks/Ambeed/BLD are the price-competitive tier that Sigma marks up |

### Indian domestic reagent suppliers

| Supplier | Founded/base | What they sell | Notes |
|---|---|---|---|
| **Loba Chemie Pvt Ltd** | 1975, Mumbai/Tarapur | Analytical reagents, HPLC buffer salts, AAS/GC standards, TLC plates, dyes & stains, acid/base synthesis, custom synthesis | Manufactures domestically — the closest India has to a Sigma-lite |
| **SRL (Sisco Research Laboratories) Pvt Ltd** | Mumbai | Chemicals & solvents, biochemicals, oligos, antibodies, media, plasticware | Broad line, main Indian institutional brand |
| **Spectrochem Pvt Ltd** | 1984, Mumbai | ACS/ISO reagents, amino acids, alcohols, elemental-analysis chemicals | |
| **Avra Synthesis Pvt Ltd** | Hyderabad | Chemicals, solvents, biochemicals; synthesis reagents | |
| **Central Drug House (CDH)**, **SD Fine-Chem**, **Molychem**, **Finar**, **HiMedia**, **Qualigens** (Thermo India brand), **RANKEM** (Avantor India brand) | Various | The everyday bench chemicals of Indian academic and CRO labs | |

**Chinese supply into India/global** is routed through **Molbase**, **ChemicalBook**, **Chemsrc**, **Guidechem** and 1688/Alibaba listings, plus branded exporters (BLD Pharm, Bide Pharmatech, Aablocks, Leyan, Energy Chemical). These are *listing sites*, not verified inventory — a listing on ChemicalBook is a lead, not a stock guarantee. Treat any Molbase/ChemicalBook price as a **quote request**, and expect 2–6 weeks plus customs.

---

## 3. Aggregators and APIs — the operational core

This is the part a pipeline actually consumes. Verified specifics:

| Source | Scale | API? | Endpoint / base URL | Auth | Rate limit | Cost / licence | Gives price? | Gives lead time? |
|---|---|---|---|---|---|---|---|---|
| **PubChem** | ~120M+ compounds; ~90+ chemical vendors listed per common compound | Yes, free | `https://pubchem.ncbi.nlm.nih.gov/rest/pug/...`; vendor list: `https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/categories/compound/{CID}/JSON` | None | **≤5 requests/sec**, ≤300 s server time per minute; dynamic throttling headers returned | Public domain, free | **No** | No |
| **CAS Common Chemistry** | **~500,000 substances** from CAS REGISTRY | Yes, free with registration | `https://commonchemistry.cas.org/api/` — 3 endpoints: `search`, `detail`, `export` (molfile) | API key by form request at cas.org/services/commonchemistry-api | Not published `[UNVERIFIED]` | Free; **CC BY-NC 4.0** (non-commercial!). Commercial use requires a separate CAS commercial licence | No | No |
| **ZINC22 / CartBlanche22** | **>37 billion** 2D tangible compounds; **>4.5B** in 3D ready-to-dock | Yes, free | `https://cartblanche22.docking.org/substances.txt`, `/smiles.txt`, `/catitems.txt`, `/substance/random.txt`. Also bulk via wget/rsync/Globus + tranche browser | None | Not published; be polite | Free, academic (UCSF Irwin/Shoichet lab) | **No price**, but gives `catalogs` + `supplier_code` = *which vendor catalog it is in* | No |
| **Mcule ULTIMATE API** | Full **140,523,943** (2026-08-01); In-Stock **7,174,166**; Building Blocks **7,341,168**; Virtual **133,136,088** | **Yes** | `https://ultimateapp.mcule.com/api/v1/` — `POST /searches/`, `GET /compounds/{inchikey}/`, `POST /compounds/export/`, `POST /pricing/`, `POST /iquote-queries/`, `GET /iquotes/{id}/`, `/download-pdf/`, `/download-excel/` | `Authorization: Token <token>` (email mcule for one) | **Anon: 10/min, 100/day. Auth: 100/min, 1000/day.** Max 10,000 queries per exact search; max 1,000 results; 1,000 compounds per export | Database files free to download; **supplier data behind subscription** | **Yes** — `/pricing/` takes InChIKeys + amount (1–100 mg default) + currency (USD/EUR/GBP), individual or collective | Via quote (iquote) workflow |
| **MolPort API v3** | **5.8M+ in-stock**; 70+ vetted suppliers (directory lists ~143: EU 55, NA 57, Asia 30, AU 1) | **Yes** | `https://api.molport.com/api/` — `GET molecule/load`, `POST chemical-search/search`, `GET orders`, `GET order/{key}` | `username`+`authenticationcode`, or `apikey`; order endpoints need `MOLPORT-API-ID` + `MOLPORT-API-KEY` headers | **10,000 requests/month**; max 3 concurrent chemical searches + 3 concurrent catalog searches; max 10,000 compounds per search | Account required; limits raisable via sales@molport.com | **Yes** — per-supplier stock in mg (verified/unverified), price by pack size, ISO currency, **delivery days**, regional shipping cost | **Yes, in days** |
| **Chemspace API** | Freedom Space 5.0 = **296,395,548,124** molecules (215,000 reagents, 15 suppliers). Categories: **CSSB** in-stock BBs, **CSSS** in-stock screening, **CSMB** MOD BBs, **CSMS** MOD screening, **CSCS** custom | **Yes** | `https://api.chem-space.com/` (interactive docs at `https://api.chem-space.com/docs/`); search types: exact, substructure, similarity | API key — sign up, then email "Key Request" | **40 requests/min per key**; up to **2,000 results per query** | Key-gated, terms not public `[UNVERIFIED]` | **Yes** — availability, suppliers, offers (pack + price), lead time | **Yes** |
| **eMolecules** | **>83 million** part numbers; >20M screening compounds from 15+ suppliers | **No public REST API** (as of 2026-09). Bulk download only; third-party tools just build search URLs | `https://www.emolecules.com/data-downloads`, `https://search.emolecules.com/` | Account | n/a | **Free monthly download** = SMILES + 2D SDF + eMolecules ID only. **ePLUS = paid annual subscription** and is what adds supplier, price, availability, CAS, MFCD, SKU/catalog number, pack size, shipping lead time. Price on request `[UNVERIFIED]` | Only under ePLUS | Only under ePLUS |
| **ChemSpider (RSC)** | ~100M+ structures | Yes (`developer.rsc.org` Compounds API v1), key-gated | `https://api.rsc.org/compounds/v1/...` | `apikey` header | Tiered; not publicly documented without login `[UNVERIFIED]` | Free tier + paid tiers `[UNVERIFIED]` | No | No |
| **Reaxys Commercial Substances (Elsevier)** | **269 suppliers** as of 2026-03. Tier 1 (>10M substances each): **Aurora Fine Chemicals, Chemspace, eMolecules, Enamine**. Tier 2 (1–10M): incl. Sigma-Aldrich, ChemDiv, Vitas-M. Tier 3 (100K–1M): incl. Biosynth, MolPort, Thermo Fisher. Tier 4 (10K–100K): incl. Alfa Aesar, Acros, WuXi AppTec. Tier 5: Tocris, Strem, Selleck. Tier 6: Bachem, Dalton, Frontier | Yes, but enterprise-licensed | Reaxys API | Institutional subscription | n/a | Expensive enterprise licence; Elsevier also loaded **43 million Enamine make-on-demand compounds** into Reaxys | Yes | Yes |
| **ChemPrice** (open-source Python) | Wrapper over **MolPort + Chemspace + Mcule** = >100 suppliers | Yes — it's a library | `pip install chemprice`; docs at chemprice.readthedocs.io | You supply each vendor's key | Inherits vendor limits | MIT-style open source; you still need three vendor keys | **Yes** — returns Input SMILES, Source, Supplier Name, **Purity**, Amount, Measure, Price_USD, **USD/g**, **USD/mol** | Partially |
| **Scitegrity Controlled Substances Squared (CS2)** | Legislation from **36+ countries** + international treaties | **Yes**, REST | Business plan REST webservice: POST SMILES/InChI in body, poll for completion; results as xml/sdf/json/txt | Commercial key | n/a | Commercial `[UNVERIFIED]` | n/a — it tells you if a structure is **controlled/regulated**, including Markush/analogue space | n/a |

### What this means for a DeepRealm pipeline

- **Free tier that actually works today, no contracts:** ZINC22 CartBlanche (catalog membership + supplier codes) + PubChem PUG-View (vendor list with `SourceRecordURL` deep links) + mcule anonymous `/pricing/` (10/min, 100/day) + mcule bulk database files. That gets you a *binary* buyable/not-buyable flag over ~140M compounds and rough price for a few hundred molecules per day.
- **The first paid step should be MolPort or Chemspace**, not eMolecules: both return price + pack + **delivery days** through a documented REST API. MolPort's 10,000 req/month is the binding constraint — batch aggressively (its search accepts up to 10,000 compounds per request).
- **eMolecules ePLUS is the right buy when you need a local, offline, monthly-refreshed price table** rather than per-query lookups — that suits a nightly enrichment job in exactly the shape DeepRealm already built for OpenAlex.
- **CAS Common Chemistry is CC BY-NC.** If DeepRealm is a commercial product, you cannot ship its data without a CAS commercial licence. Use PubChem for name↔CAS↔structure resolution instead.

---

## 4. Make-on-demand: the thing that actually changed the field

The single biggest shift 2018→2026 is that "buyable" stopped meaning "on a shelf".

**Enamine REAL Space** (the reference implementation):

| Date | Size | Reactions | In-stock reagents used |
|---|---|---|---|
| 2022 | ~31B | — | — |
| 2025-03 | 76B | — | — |
| 2025-09 | **83B** | 172 | 192,487 |
| 2026-04 | **94.5B** (BioSolveIT called it "the 95 billion update"; a headline elsewhere says 100B) | **173** | **202,620** |

- **Lead time: 3–4 weeks. Success rate: >80% delivered on time / synthesised successfully.**
- Priced **flat** in three tiers by confidence: **s-REAL ≥85% success (standard price)**, **m-REAL ≥75% (≈50% more expensive)**, **u-REAL ≥65%**. Actual dollar figures are quote-gated `[UNVERIFIED]` — public pages use a `$`–`$$$$` scale.
- **xREAL Space: 4 trillion molecules**, from **183,000 in-stock building blocks** × **172 validated parallel-synthesis protocols**. Integrated into Chemspace search Feb 2026.
- **Fast MADE building blocks: 7–10 business days**, >80% success, made by 1–3 proven protocols from in-stock reagents.
- Enamine's **MADE catalog = 1.35 billion reagents/building blocks** synthesisable in weeks.

**Chemspace Freedom Space 5.0: 296,395,548,124** products, built by selecting **215,000 reagents from the 15 most reliable suppliers, prioritising price and lead time** — i.e. the space is *constructed to be procurable*, which is precisely the design principle DeepRealm should copy.

**Practical consequence for recipe generation:** a retrosynthesis that terminates on an Enamine REAL/xREAL leaf is *not* terminating on something you can order tomorrow. It terminates on a 3–4-week, 80%-success promise. Any DeepRealm "recipe → lab" system must carry a **procurement-risk field per leaf node**: `in_stock_days` | `mod_weeks_p80` | `custom_quote`.

**Prior art for the stock-file abstraction:** ASKCOS's public web server uses a buyables set of **107,000 compounds priced under $100/g** from Sigma + eMolecules, plus a curated **176,564 Chemspace building blocks**. AiZynthFinder ships ZINC-derived and eMolecules-derived stock files. The AiZynthFinder 4.0 paper's own finding is blunt: **route quality depends more on the stock file than on the model** — public ZINC subsets are materially worse than commercial stocks. This is a direct, defensible wedge for DeepRealm: *own a better stock file than anyone's default*.

---

## 5. Purity grades — what you're actually paying for

| Grade | Typical assay | Governed by | Use |
|---|---|---|---|
| **ACS Reagent** | **≥95%**, plus a *compound-specific* impurity panel (heavy metals, chloride, sulfate, residue on ignition) | ACS Committee on Analytical Reagents, *Reagent Chemicals* | The North American default for analytical work; the label means it was tested against a published assay + impurity list, not "very pure" generically |
| **Reagent grade** | ~96–98% | Vendor, generally equal to ACS | General lab/analytical |
| **USP / NF** | Meets United States Pharmacopeia monograph | USP | Drug/food/medicinal; for many drugs equivalent to ACS |
| **EP / BP / JP** | European/British/Japanese Pharmacopoeia monographs | Respective pharmacopoeia | Regulatory filings in those geographies |
| **HPLC / LC-MS / spectrophotometric** | Purity defined by *interference* (UV cutoff, gradient baseline, residue) not assay | Vendor | Solvents |
| **Technical / practical** | **~80–90%** | Vendor, no external standard | Industrial, synthesis where you purify downstream |
| **Screening-compound purity** | **≥90% is the industry default** (Enamine standard QC); **95% / 97% available at extra cost** via supplemental HPLC | Vendor | HTS decks |

For a synthesis-recipe generator, **grade is a cost lever, not a footnote**: technical-grade toluene is a commodity, ACS-grade anhydrous toluene in a Sure/Seal bottle is 10–30× the price per litre for the same molecule. A recipe that specifies grades intelligently is worth real money to a lab.

---

## 6. Price structure: catalog vs bulk, and India specifics

**The catalog premium.** The list price of a research-quantity reagent is dominated by packaging, QC, COA generation, hazmat handling and liability, not the molecule. Ratios routinely seen:

- Bulk solvent by the 200 L drum vs 1 L ACS bottle: order 10–50× per litre.
- 1 g vs 100 g of a common heterocyclic building block: per-gram price typically drops 5–20×.
- The **same** building block from Sigma vs from Ambeed/BLD/Combi-Blocks direct: commonly 3–10× spread `[UNVERIFIED — pattern is well known in the field but I could not fetch live per-SKU price pairs to verify a number]`.
- ASKCOS uses **<$100/g** as its practical "cheap enough to be a starting material" threshold — a useful, citable industry heuristic.

**Indian institutional discounting is contractual, not negotiated per order.** Verified from a real rate contract — NIPER Raebareli RC Price List 2023–24 (public tender document), discount off list price:

| Supplier / brand on the RC | Discount off list |
|---|---|
| Merck Life Science Pvt Ltd (Merck brand) | **20%** |
| RANKEM–Avantor (via Kush Scientific Agencies) | **20%** |
| SD Fine-Chem Ltd (via Airavata) | **20%** |
| Sigma-Aldrich Chemicals Pvt Ltd (Sigma brand) | **10%** |
| Sisco Research Laboratories (SRL) | **10%** |
| Central Drug House (CDH) | **10%** |
| HiMedia Laboratories | **10%** |
| Tarsons (plasticware) | **10%** |
| Thermo Fisher Scientific (Qualigens, Fisher Chemicals, Thermo Scientific, Alfa Aesar) | **5%** |
| Loba Chemie | **5%** |
| Spectrochem | **5%** |
| Avra Synthesis | **5%** |
| Molychem | **5%** |
| TCI India | printed as "500.00%" — evidently a typo for **5%** |
| Biokart India (genomics) | 25% |

Read that table carefully: **Sigma discounts less than its own parent brand Merck, and Thermo/Loba/Spectrochem/Avra discount least** — because Indian domestic brands are already priced near the floor. The gap between a Sigma SKU at −10% and a Loba equivalent is often still 5–20×.

**Indian import duty — this is a landmine and it changed twice in 24 months.** Heading **9802 "Laboratory Chemicals"** (Chapter 98 is India-specific):

- Definition: all chemicals, organic or inorganic, **imported and intended only for own use** (not trading/resale), in packs **not exceeding 500 g or 500 ml**. Packs above that are classified under their normal chapter heading instead.
- Basic Customs Duty was **10%**, raised to **150% w.e.f. 24 July 2024** (Union Budget 2024-25).
- **Union Budget 2025-26** cut tariff BCD to **70% and added a 70% Agriculture Infrastructure Development Cess → 140% effective**.
- **BUT** Sr. No. 606A of the exemption notification keeps BCD at **10%** for goods imported for the importer's **own laboratory / R&D use, on an undertaking that they will not be sold or traded post-import**. Undenatured ethyl alcohol stays at 140%.
- Diagnostic/lab reagents under **HSN 3822** attract roughly **10% BCD + 12% IGST** (concessional 5% for certain diagnostic chemicals) `[approximate — from tariff aggregator sites, not the primary notification]`.

**Operational implication for an India-based lab:** an unregistered or careless import of a 1 kg bottle, or a pack imported without the actual-user undertaking, can attract 140% duty. Any DeepRealm procurement module operating in India must model: pack size ≤500 g, actual-user undertaking, and end-use certificate. Add 2–8 weeks and typically 30–45% landed-cost uplift over US list for anything not held in Indian stock.

---

## 7. Controlled, scheduled and precursor chemicals — the hard gate

A candidate/recipe generator that proposes a route through a scheduled precursor is worse than useless — it is a liability. Four overlapping regimes:

**United States — DEA listed chemicals (21 CFR Part 1310).** The Chemical Diversion and Trafficking Act 1988 and amendments placed **41 chemicals** under control. **List I** = chemicals *important* to manufacture of a controlled substance (e.g. ephedrine, pseudoephedrine, phenylacetic acid, iodine, red phosphorus, piperidine, N-methylephedrine…). **List II** = used in manufacture but not "important" (e.g. acetone, toluene, MEK, sulfuric acid, hydrochloric acid, potassium permanganate). Handlers must register (List I), keep records and file reports; **threshold quantities are per-chemical** (e.g. iodine 0.4 kg; hydrogen chloride gas 0.0 kg — i.e. any quantity). Cumulative-mixture rule: if any listed chemical in a mixture exceeds its threshold, the whole transaction is regulated. Authoritative list: 21 CFR 1310.02(a) and (b).

**European Union — drug precursors.** Reg **(EC) 273/2004** (intra-EU trade) + Reg **(EC) 111/2005** (trade with third countries). **Four categories**: Cat 1 highest diversion risk → licence required; Cat 2 → registration; Cat 3 → registration with an export de-minimis exemption (Annex II thresholds); Cat 4 = medicinal products containing ephedrine/pseudoephedrine. Cat 1/2 importers/exporters/intermediaries must appoint a named responsible officer. New substances are added by Delegated Regulation on a rolling basis (e.g. Delegated Reg (EU) 2025/1475 added two).

**India — NDPS (Regulation of Controlled Substances) Order, 2013**, under s.9A of the NDPS Act 1985. Five Schedule A controlled substances: **acetic anhydride, N-acetylanthranilic acid, ephedrine, pseudoephedrine, anthranilic acid**. Every manufacturer, distributor, seller, importer, exporter and **consumer** must keep a daily account in **Form C or Form D**, preserve it **5 years**, and file **quarterly returns to the Narcotics Control Bureau**. Import/export of several precursors additionally requires an **NCB No-Objection Certificate** under the EXIM policy. India is one of the world's largest legitimate producers of acetic anhydride, ephedrine and pseudoephedrine, so enforcement here is real and active.

**Chemical Weapons Convention (OPCW).** **Schedule 1** — essentially no legitimate non-CW use; production capped, all use declared, transfers to non-States-Parties banned. **Schedule 2** — small-scale legitimate uses; declarations + export restrictions. **Schedule 3** — widely used industrially; **plant sites producing >30 tonnes/yr must declare**, and may be inspected. The US has been progressively lowering the concentration threshold above which Schedule 2A mixtures require declaration (Federal Register, 2023).

**Also gating in practice, and often forgotten:** export-control lists (EU dual-use Annex I, US EAR/CCL, Australia Group), state-level restrictions (e.g. US state pseudoephedrine laws), radioactive/heavy-metal handling, and vendors' own internal "will not sell to non-institutional address" rules — which are frequently *stricter* than the law.

**The tooling that solves this:** **Scitegrity Controlled Substances Squared (CS2)** encodes legislation from **36+ countries** plus treaties, and — critically — evaluates **Markush/generic statements and analogue clauses**, not just named compounds, so it catches "a novel analogue of a scheduled substance" which a name/CAS lookup misses entirely. Its Business-plan REST webservice takes SMILES or InChI in the request body, is polled for completion, and returns xml/sdf/json/txt. For DeepRealm this is the reference behaviour to build or buy: **every generated candidate and every retrosynthetic leaf must be screened structurally, not by name.**

---

## 8. What DeepRealm should actually build

A **Buyability & Procurement Service** — the reagent-economy analogue of the OpenAlex researcher pipeline already built.

**Core table (one row per commercial offer, not per molecule):**

```
offer_id, inchikey, canonical_smiles, cas, mfcd,
supplier_name, supplier_country, supplier_tier,
catalog_number, pack_size_value, pack_size_unit,
purity_pct, purity_grade,           -- ACS / reagent / technical / USP / >=90% screening
price_value, price_currency, price_usd, usd_per_gram,
stock_qty_mg, stock_verified_bool,
lead_time_days_min, lead_time_days_max,
availability_class,                  -- in_stock | fast_made | make_on_demand | custom_quote
success_probability,                 -- 0.85 s-REAL / 0.75 m-REAL / 0.65 u-REAL / 1.0 in-stock
source_api, source_fetched_at, source_licence
```

**Ingestion layers, in build order:**

1. **Free spine (week 1):** mcule bulk database files (Full 140.5M / In-Stock 7.17M / Building Blocks 7.34M, monthly), ZINC22 tranches via wget/rsync (catalog + supplier_code fields), PubChem PUG-View vendor lists (≤5 req/s). Yields a binary buyable flag + vendor identity over >140M molecules with zero contracts.
2. **Priced layer (month 1–2):** MolPort API v3 (10,000 req/month — batch up to 10,000 compounds per `chemical-search/search` call) + Chemspace API (40 req/min, 2,000 results/query, CSSB/CSSS/CSMB/CSMS categories) + Mcule authenticated `/pricing/` (100/min, 1,000/day). Use **ChemPrice** as the reference implementation for normalising the three into a common USD/g schema — it already emits Purity, Amount, Measure, Price_USD, USD/g, USD/mol.
3. **Bulk price table (month 3+):** eMolecules **ePLUS** annual subscription — the only clean way to hold supplier + price + pack + lead time offline and refresh monthly.
4. **Compliance gate (parallel, non-negotiable):** structural screening against DEA List I/II, EU Cat 1–4, India NDPS Schedule A, CWC Schedules 1–3, plus analogue/Markush logic. Buy Scitegrity CS2 or reimplement its SMARTS-based approach.
5. **India landed-cost model:** pack ≤500 g rule, heading 9802, actual-user undertaking for 10% BCD vs 140% otherwise, IGST, freight, cold-chain, 2–8 week transit, plus the rate-contract discount schedule above.

**The defensible asset** is not the API plumbing — it is a **stock file that is better than the field's defaults**, with per-leaf procurement risk attached. AiZynthFinder 4.0's own conclusion is that stock quality dominates route quality; ASKCOS still ships a 107K-compound public buyables set. A DeepRealm stock file of, say, 3–5M genuinely-in-stock, price-known, India-landable building blocks with USD/g and lead-time-in-days is immediately more useful than anything public.

---

## 9. Open questions / things I could not verify

- **Actual dollar prices for Enamine REAL compounds** (per compound at 20 mg / 50 mg). Enamine publishes only "flat prices" and a `$`–`$$$$` scale; the s-/m-/u-REAL relative tiering (m-REAL ≈ +50%) is stated, the base is not. Needs a direct quote request.
- **eMolecules ePLUS annual subscription price** — quote-only.
- **Chemspace, MolPort, Mcule commercial licence fees and redistribution terms** — none published. Redistribution rights matter enormously if DeepRealm ships a product containing their price data.
- **SKU counts** for Combi-Blocks, Ambeed, BLD Pharm, Fluorochem, Strem, Cayman, Santa Cruz — not published on public pages; would need scraping of their own catalogs.
- **Enamine, ChemDiv, ChemBridge, Life Chemicals, Apollo, TCI global revenues** — all private, no filings.
- **Whether Sigma-Aldrich/MilliporeSigma or Fisher Scientific expose any real-time price/availability web service** to non-enterprise customers (both pages timed out on fetch). Working assumption: **no public API**; access is via cXML/OCI punchout, EDI 850/855/856/810 and eProcurement marketplaces (Jaggaer/SciQuest, Coupa, Ariba, Unimarket) under a negotiated account `[UNVERIFIED]`. This should be confirmed directly — if true, it means the *brand majors are unautomatable* for a startup and aggregators are the only programmatic route.
- **CAS Common Chemistry rate limits** — not published.
- **Avantor market cap discrepancy** — $5.67B (2026-05-07) vs $10.0B (2026-09-10) from two aggregators. Verify against the FY2026 10-Q before quoting.
- **A verified, sourced catalog-vs-bulk price pair** (same CAS, Sigma 1 g vs Ambeed 25 g) — I could not fetch live SKU pages; the 5–50× pattern is field knowledge, not a citation here.

---

## Sources

**Aggregators / APIs**
- Mcule ULTIMATE API docs — https://doc.mcule.com/ultimate-api
- Mcule database downloads (sizes, dates) — https://mcule.com/database/
- MolPort API v3 technical documentation — https://www.molport.com/shop/api-documentation-v-3-0
- MolPort screening compounds (5.8M in-stock, 70+ suppliers) — https://www.molport.com/shop/screening-compounds
- MolPort supplier directory by region — https://www.molport.com/shop/suppliers
- Chemspace API — https://chem-space.com/purchasing-saas/chemspace-api ; docs https://api.chem-space.com/docs/
- Chemspace MCP wrapper (category codes CSSB/CSSS/CSMB/CSMS/CSCS) — https://github.com/lukasmki/chemspace-mcp
- Chemspace Freedom Space 5.0 — https://chem-space.com/freedom-space
- eMolecules data downloads (free vs ePLUS) — https://www.emolecules.com/data-downloads
- eMolecules screening compounds — https://www.emolecules.com/products/screening-compounds
- ZINC22 searching / CartBlanche22 API — https://wiki.docking.org/index.php/Zinc22:Searching ; https://github.com/docking-org/cartblanche22
- ZINC-22 paper, J. Chem. Inf. Model. 2023, 63(4), 1166 — https://pubs.acs.org/doi/10.1021/acs.jcim.2c01253
- PubChem PUG-View vendor categories (verified live) — https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/categories/compound/2244/JSON
- PubChem PUG-REST update, Nucleic Acids Res. 46:W563 — https://academic.oup.com/nar/article/46/W1/W563/4990016
- CAS Common Chemistry API — https://www.cas.org/services/commonchemistry-api ; https://commonchemistry.cas.org/ ; IUPAC cookbook https://iupac.github.io/WFChemCookbook/datasources/cas_commonchem.html
- CAS Common Chemistry commercial licence — https://web.cas.org/marketing/pdf/common-chemistry-commercial-license.pdf
- Reaxys Commercial Substances supplier list (269 suppliers, Mar 2026) — https://www.elsevier.support/reaxys/answer/reaxys-commercial-substances-supplier-list
- Elsevier adds 43M Enamine MOD compounds to Reaxys — https://www.elsevier.com/about/press-releases/elsevier-adds-43-million-enamine-make-on-demand-compounds-to-reaxys-to
- ChemPrice (MolPort + Chemspace + Mcule) — https://chemprice.readthedocs.io/en/latest/user_manual/getting_started.html ; paper https://chemistry-europe.onlinelibrary.wiley.com/doi/pdf/10.1002/cmtd.202400005

**Make-on-demand spaces**
- Enamine REAL Space 94.5B update, BioSolveIT 2026-04-09 — https://www.biosolveit.de/2026/04/09/the-95-billion-update-access-the-real-space/
- Enamine REAL Space 83B update, BioSolveIT 2025-09-23 — https://www.biosolveit.de/2025/09/23/enamines-real-space-september-2025-update-now-83-billion/
- Enamine REAL Space 76B update, 2025-03 — https://www.biosolveit.de/2025/03/27/enamines-real-space-march-2025-update-now-76-billion/
- Enamine REAL compounds (s-/m-/u-REAL tiers, 3–4 weeks) — https://enamine.net/compound-collections/real-compounds
- Enamine screening collection (4,805,572 compounds, sub-collections, ≥90% purity, 50–150 mg) — https://enamine.net/compound-collections/screening-collection
- Enamine building blocks (300K+ in stock, MADE 1.35B) — https://enamine.net/building-blocks
- Enamine Fast MADE (7–10 business days) — https://enamine.net/news-press-releases/press-releases/enamine-fast-made-building-blocks-are-delivered-fast
- Chemspace × Enamine xREAL, trillion-scale — https://enamine.net/news-press-releases/press-releases/chemspace-platform-enables-exploration-of-chemical-space-on-a-trillion-scale ; https://chem-space.com/news/trillion-scale-online-search
- ASKCOS buyables / AiZynthFinder stock files — https://link.springer.com/article/10.1186/s13321-024-00860-x ; https://link.springer.com/article/10.1186/s13321-020-00472-1 ; https://chem-space.com/news/chemspace-askcos

**Company financials**
- Merck KGaA Annual Report 2025, Life Science — https://www.reports.emdgroup.com/en/annualreport/2025/management-report/report-on-economic-position/course-of-business-and-economic-position/life-science.html
- Merck KGaA market cap — https://companiesmarketcap.com/merck-kgaa/marketcap/
- Thermo Fisher FY2025 annual report (Form ARS) — https://www.sec.gov/Archives/edgar/data/97745/000009774526000083/a2025annualreportars.pdf
- Thermo Fisher market cap — https://stockanalysis.com/stocks/tmo/market-cap/
- Avantor FY2025 results — https://ir.avantorsciences.com/investors/news-and-events/news/news-details/2026/Avantor-Reports-Fourth-Quarter-and-Full-Year-2025-Results/default.aspx
- Avantor market cap — https://stockanalysis.com/stocks/avtr/market-cap/
- Alfa Aesar / Thermo Scientific Chemicals — https://www.thermofisher.com/us/en/home/chemicals/alfa-aesar.html
- Sigma-Aldrich (>300,000 products) — https://en.wikipedia.org/wiki/Sigma-Aldrich
- TCI product range — https://www.tcichemicals.com/OP/en/product/index ; TCI India financials https://tracxn.com/d/legal-entities/india/tokyo-chemical-industry-india-private-limited/
- Apollo Scientific (>92,000 chemicals) — https://chem-space.com/supplier/apollo-scientific ; https://store.apolloscientific.co.uk/
- Loba Chemie — https://www.lobachemie.com/
- Spectrochem profile — https://tracxn.com/d/companies/spectrochem/
- Life Chemicals screening libraries — https://lifechemicals.com/screening-libraries/phenotypic-screening-libraries
- Combi-Blocks — https://www.combi-blocks.com/ ; Ambeed — https://www.ambeed.com/

**Purity grades**
- Chemical grades: ACS vs USP vs reagent vs technical — https://casrai.org/guides/chemical-grades-acs-usp-reagent-technical-explained
- Lab Manager, most common grades of reagents and chemicals — https://www.labmanager.com/the-most-common-grades-of-reagents-and-chemicals-2655

**Pricing / India procurement**
- NIPER Raebareli Rate Contract Price List 2023-24 (supplier discounts, primary tender document) — https://niperraebareli.edu.in/tenders/RC%20Price%20List%202023-2024.pdf
- Laboratory chemicals and Budget 2025 (heading 9802, 150%→70%+70% AIDC, Sr. 606A at 10%) — https://www.lkslaw.com/insights/articles/laboratory-chemicals-and-budget-2025-examining-the-change
- Classification of laboratory chemicals under heading 9802 — https://taxguru.in/custom-duty/classification-laboratory-chemicals-heading-9802.html
- India Chapter 98 tariff text — https://www.dgciskol.gov.in/writereaddata/Downloads/20170602101252CHP_98.pdf
- HSN 3822 Indian customs duty — https://www.cybex.in/indian-custom-duty/diagnostic-laboratory-reagents-on-a-hs-code-3822

**Regulatory**
- DEA List I and List II chemicals — https://www.deadiversion.usdoj.gov/chem_prog/34chems.html ; codes list https://www.deadiversion.usdoj.gov/schedules/orangebook/g_chemlist_deacode.pdf
- 21 CFR Part 1310 — https://www.ecfr.gov/current/title-21/chapter-II/part-1310
- DEA Chemical Handler's Manual — https://www.deadiversion.usdoj.gov/GDP/(DEA-DC-054)(EO-DEA168)_Chemical_Handler's_Manual_Final_(OMB_Approved).pdf
- CRS, Listed Chemicals and Federal Regulation of Controlled Substance Precursors — https://www.congress.gov/crs-product/IF12311
- EU Regulation (EC) 273/2004 annexes — https://www.legislation.gov.uk/eur/2004/273/annexes
- EU Commission drug precursor control — https://taxation-customs.ec.europa.eu/customs/prohibitions-restrictions/drug-precursor-control_en
- New substances via Delegated Reg (EU) 2025/1475 — https://www.eqgest.com/en/blog/drug-precursors-regulated-by-the-european-union-2-new-substances-in-delegated-regulation-eu-20251475
- India: Import/Export of Acetic Anhydride (NACIN e-book) — https://www.nacin.gov.in/ZCLucknow/Images/Documents/E_Books/77_E-book%20No.06%20on%20Acetic%20Anhydride.pdf
- India precursor control / NDPS Controlled Substances Order 2013 — https://taxguru.in/custom-duty/legal-compliance-import-export-acetic-anhydride.html
- OPCW declaration requirements for scheduled chemicals — https://www.opcw.org/resources/declarations/declaration-requirements-scheduled-chemicals ; Annex on Chemicals https://www.opcw.org/chemical-weapons-convention/annexes/annex-chemicals/annex-chemicals
- OPCW Schedule 3 regime (30 t threshold) — https://www.opcw.org/chemical-weapons-convention/annexes/verification-annex/part-viii-regime-schedule-3-chemicals-and
- US Federal Register, Schedule 2A mixture concentration threshold (2023) — https://www.federalregister.gov/documents/2023/07/03/2023-13736/chemical-weapons-convention-regulations-reducing-the-concentration-level-above-which-mixtures
- Scitegrity Controlled Substances Squared API — https://blog.scitegrity.com/resources/controlled-substance-squared-api-information ; CWC compliance 101 https://blog.scitegrity.com/news/chemical-weapons-convention-compliance-101 ; whitepaper https://www.bio-itworld.com/docs/librariesprovider76/whitepapers/scitegrity-controlled-and-regulated-chemicals-whitepaper.pdf
