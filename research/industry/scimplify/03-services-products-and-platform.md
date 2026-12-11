# Scimplify: services, products and platform (ATOMS to Scinode)

Stream: services. Written 2026-12-11. The evidence is the live scimplify.com site (crawled through its sitemaps), the public catalogue API that the site's front end calls, 15 brochure PDFs, 13 Wayback snapshots (Mar 2024 to Oct 2026), and a few third-party articles.

Labels used here:
- **"Company"** means Scimplify says it about itself.
- **"Third-party"** means press or analysts. Founder quotes in press stay claims.
- *(derived)* marks my own arithmetic.
- `[UNVERIFIED]` marks anything without support.

Monetary figures are in USD as published; this stream converts nothing. Indian FY ends 31 March.

Data files:
- `data/services.csv`: 24 service lines, each with Scimplify's own wording.
- `data/products-catalogue.csv`: 297 product rows.
  - 204 come from a stratified random sample of product pages.
  - 54 come from category-page listings.
  - 39 come from brochures.
- `data/platform-claims-over-time.csv`: 48 dated metric claims.

Raw sources are in `sources/text/services-*.txt`, `sources/api/services-*.json` and `sources/pdf/services-brochure-*.pdf`.

---

## 1. Summary

**What it sells.** Scimplify presents itself as a "science-first manufacturing company" for specialty chemicals and advanced materials. Behind the marketing it has three businesses:

1. **Catalogue supply.** A trading/sourcing business with about 6,900 product URLs.
2. **Made-to-order chemistry.** A CRO plus CMO offer: route scouting and process development in its own labs, then tech transfer to partner plants.
3. **A two-sided network product.** First called **ATOMS** (launched Sep 2024), now **Scinode** (2026). It offers partner factories demand, QA and compliance support, and raw-material access "without locking up working capital" (the funding mechanism is not stated; see §4). It also routes R&D work to outside CROs and labs. Whether factories pay Scimplify for any of this is not disclosed; Sacra reports no "disclosed marketplace commission" (`sources/text/deals-sacra-company-profile-2026-10.txt` line 83).

**Assets.** No owned manufacturing plant is shown in any source I reviewed. The CMO page says "Our own plants sit alongside a network of audited manufacturing sites" (`sources/text/services-site-cmo.txt` line 28, as of 2026-12-11). Against that:
- Sacra says "the network of more than 500 manufacturing facilities is a partner network rather than a collection of Scimplify-owned factories" (third-party, `sources/text/deals-sacra-company-profile-2026-10.txt` line 75).
- In Mar 2025 the co-founder told TechCrunch the company was "considering acquiring one or two chemical factories" (`sources/text/deals-techcrunch-40m-2025-03-12.txt` line 23).

The physical assets that can be confirmed are **two R&D labs**: Hyderabad (Genome Valley) and Bengaluru (Attibele/Anekal). The site claims "3 R&D Labs" (Wayback 2026-07-17 counter), implying a third lab that is not named `[UNVERIFIED]`.

**The numbers keep inflating, and they disagree with each other on the same date:**
- **Factories:** 30+ (Mar 2024), then 145 (Dec 2024), 225 (Jul 2025), 250+ (Oct 2025), and 500+ (2026). TechCrunch in Mar 2025 wrote that ATOMS "lists specialty chemicals from more than 5,000 factories run by over 200 manufacturers across 10 countries" (company-supplied figure; `sources/text/deals-techcrunch-40m-2025-03-12.txt` line 14). The live `/atoms` page still says 150+.
- **Products:** 1,995, then 2,995, 3,000+, and 6,000+.
- **Countries:** "40+" (home counter), "30+" (CMO, Scinode and product pages, "Delivering to 30+ countries"), "20+" (Scinode for Researchers), "18+" (careers timeline, May 2025) and "10+" (older blog copy embedded in the /research page) all appear on the live site on 2026-12-11.

**Relevance to DeepRealm.** Scimplify publicly claims "Advanced computational modeling, retrosynthetic analysis, and kinetic profiling to design... synthetic routes with lower impurity profiles" (blog, 2025-02-13). It also lists "Computational Modelling" as a Scinode capability. That is the exact space DeepRealm works in, but I found no evidence of real first-principles capability behind those words (§8).

---

## 2. Company identifiers shown on the site

| Item | Value | Source (as of) |
|---|---|---|
| Legal entity | Cocreate Global Technologies Private Limited | site footer, https://www.scimplify.com (2026-12-11) |
| CIN | U21009KA2023PTC179006 (Karnataka, 2023) as printed in the footer. Registry aggregators now show **U20119KA2023PTC179006** (NIC code changed from 21009 pharma to 20119 basic chemicals); the footer carries the earlier CIN | site footer (2026-12-11); Tofler/Zaubacorp/GLEIF as cited in `01-corporate-and-financials.md` lines 39–40 |
| Incorporation (company claim) | "September 2023: Company Incorporated" (registry date 22 Sep 2023 per `01-corporate-and-financials.md` line 41) | https://www.scimplify.com/careers (2026-12-11) |
| HQ | L73, 15th Cross Rd, Sector 6, HSR Layout, Bengaluru 560102 | footer (2026-12-11) |
| Earlier registered address | FFK Towers, #445, 2nd Floor, 17th Cross Rd, Sector 4, HSR Layout, Bengaluru (2024-03-25 footer: "Registered Address - Cocreate Global Technologies Private Limited, FFK Towers, #445..."; 2025-07-12 footer: "Address: 2nd Floor, FFK Tower, 445...") | Wayback 2024-03-25, 2025-07-12 |
| Offices (contact page) | Bengaluru, Hyderabad, Gurugram, Mumbai, Vadodara (India); Ras Al Khaimah free zone (UAE); Lewes, Delaware (USA, a registered-agent style address); Tokyo (Japan); Jakarta (Indonesia) | https://www.scimplify.com/contact-us (2026-12-11) |
| Contact routing | info@ for products; research@ for "CDMO Projects"; cr@ for feedback | contact-us (2026-12-11) |
| Headcount | "250+ Curious Minds", "5+ Global Offices" (careers page). Third-party: "about 340 people, including roughly 70 scientists" | careers (2026-12-11); TechCrunch 2026-10-14 (`sources/text/deals-techcrunch-25m-2026-10-14.txt` line 31) |

---

## 3. How the offering changed, 2024 to 2026 (Wayback)

| Snapshot | Headline / positioning | Key numbers on the page | Notes |
|---|---|---|---|
| 2024-03-25 | "Science first manufacturing for specialty chemicals"; "Discover \| Develop \| Manufacture \| Scale" | "30+ plants in network"; "25+ reaction capabilities" | Lists **"Our Manufacturing Facilities"**: Yadgir, KA 570 KL; Karkapatla, Hyderabad 150 KL; Dahej, GJ 180 KL; Palghar, MH 150 KL. Total 1,050 KL *(derived)*. Investors shown: 3one4, Beenext. Industries: pharma, agro, F&F, personal care, food & feed, "Other: dyes, coatings". |
| 2024-08-04 | Same, with Products menu added | "30+ plants in network"; "WHO, GMP, cGMP and FDA approved facilities" | |
| 2024-12-03 | "R&D first manufacturing for Specialty Chemicals"; "full-stack platform" | "1,995 Products 145 Factories 20 Chemistries 1 Countries" | First ESG page and blogs |
| 2025-03-16 | Series B banner; menu CMO / CRO / ATOMS | "2,995 Products 145 Factories 20 Chemistries 10 Countries"; ATOMS "150+ trusted partners... more than 3000 products" | "For Laboratories" added |
| 2025-07-12 | "Leading Specialty Chemical Manufacturers & Suppliers"; adds Chemistries (reaction) pages | "2,995+ Products 225+ Factories... 10+ Countries" | "Delivering to 15+ countries" |
| 2025-10-09 | "R&D-First, Global Factory for Specialty Chemicals" | "225 Factories... 35 Scientists"; "3+ research labs, 40+ scientists, 25+ chemistries"; "250+ partner manufacturers" | One page carries three different factory counts |
| 2026-04-11 | Nav: CMO / CRO / **SciNode**; industries regrouped (Life / Crop / Advanced Materials / Industrial) | not rendered | Rename from ATOMS to Scinode under way |
| 2026-07-17 | "Global R&D-driven manufacturing - delivered transparently" | "30+ Countries 5 Global offices 40+ Chemistries 500+ Plants 3 R&D Labs"; "6000+ speciality chemicals"; "1000+ customers" | Scinode = **Ions** (R&D side, "200+ partners") + **Atoms** (manufacturing, "500+ partners, FDA / GMP certified"). "Case study in ATO manufacturing". The page does not expand "ATO"; antimony trioxide fits the antimony line on the critical-metals page, but ATO also commonly means antimony tin oxide `[UNVERIFIED]` |
| 2026-12-11 (live) | "We develop and manufacture the advanced materials and specialty chemicals, behind what's next." | "1000+ Customers 40+ Countries $80Mn Raised"; "600+ scientists, CROs, and advisors"; "500+ pre-audited factories" | Scinode branded "AI that powers every node from science to manufacturing". Critical metals, CASE and recycling metals now headline verticals. |

Sources: Wayback URLs in `data/platform-claims-over-time.csv`; text in `sources/text/services-wayback-home-*.txt`.

**The direction of travel:**
1. **2024, pharma/agro intermediates.** An Indian "factory network plus R&D" broker, selling largely to Indian pharma and agro buyers.
2. **2025, catalogue and platform.** A broad catalogue plus the ATOMS platform story, raised alongside the Series B (Mar 2025).
3. **2026, materials and AI.** A pivot towards "advanced materials" and critical metals, with an AI-platform narrative (Scinode, Scira). TechCrunch reports the co-founder's claim that energy, electronics and defence "now account for about 45% to 50% of Scimplify's revenue, up from less than 15% a year ago" (founder claim, not audited; TechCrunch 2026-10-14, `sources/text/deals-techcrunch-25m-2026-10-14.txt` line 27).

---

## 4. Service lines (how the company describes them)

All 24 lines, with verbatim wording, are in `data/services.csv`. The main ones:

| Service | Company wording (verbatim excerpt) | Who executes | First seen |
|---|---|---|---|
| Contract manufacturing (CMO) | "You bring the molecule, the specification and the demand. We bring qualified chemistry, capacity and quality systems – from gram-scale route work to hundreds of tonnes a month, without you owning a plant." | Partner plants; Scimplify is the seller | 2024-03 |
| CMO process | "Seven defined stages, every one gated by your approval". Requirement (NDA), then "SCINODE assessment: 100+ parameters scored", plant audit, pilot, sample, approval, commercial batches "with COA on every batch" | Scimplify plus partner | 2026 |
| CMO pitch | "~6 months to first batch" vs "18–24 months" in-house; "Zero CAPEX" | n/a | 2026 |
| CRO / R&D | "end-to-end R&D support from synthesizing key intermediates to optimizing synthetic routes" | Own labs plus network CROs | 2024-03 |
| Custom synthesis | "Gram to multi-ton, any complexity" | Own lab plus network | 2024-03 |
| Route design and feasibility | "We analyze synthetic pathways, impurity profiles, and scalability to design an optimized, cost-effective, and regulatory-compliant route." | Own lab | 2024-03 |
| Impurity profiling | "we prioritize diastereomeric and enantiomeric purity, impurity profiling, and cost-effective scale-up strategies"; blog adds "impurity fate studies" | Own lab | 2025 |
| **Computational modelling** | Scinode tile "Computational Modelling" (no text); blog: "Advanced computational modeling, retrosynthetic analysis, and kinetic profiling" | **Unspecified** | 2025-02 |
| Scale-up and tech transfer | "Senior process engineers embedded directly on-site at active production facilities to manage tech transfer, verify physical batch configurations, and mitigate scale-up risk." | Scimplify engineers inside partner plants | 2024-03 |
| Clinical-trial supplies | "Our robust cGMP-compliant facilities... manufacture clinical trial supplies, ensuring consistency from Phase I to Phase III." | Unnamed facilities `[UNVERIFIED]` | 2025 |
| Analytical, method development and validation | "Comprehensive analytical testing and characterization" (/research); "All products are verified by NABL accredited third-party labs" (critical-metals brochure only) | Own lab plus third-party labs | 2024-03 |
| Formulation development | Scinode tile; agro formulations (SC/EC/WG/WP) | Network | 2025 |
| Regulatory | "From FDA and EU-GMP to REACH and local certifications, Scinode manages the entire compliance journey."; blog: "IND, NDA, and CMC support", DMF and REACH dossiers | Compliance team | 2024-03 |
| Quality | "3-step quality inspection process"; CMO-page counter labelled "Batches independently tested" with value 100% (JS counter value, not a sentence on the page) | Central QA | 2024 |
| Catalogue supply / RFQ | "Typical first response within 24 hours"; MOQ "25 kg (pilot) · 1 MT (commercial)"; lead time "3 – 5 weeks ex-works"; "FOB · CIF" | Trading | 2024-08 |
| Logistics and export | "Documentation, customs and logistics handled end to end." | Scimplify entities | 2025 |
| **Private label (agro)** | "Launch Your Brand with Scimplify"; "No MOQ"; "Label Design"; "Pesticide Marketing License"; "Principle Certificate" | Partner formulators | 2025-04 |
| Factory-side services | "Scinode manages demand, compliance, research, and quality so you can focus on manufacturing." | Scimplify | 2024-03 |
| Raw-material access for factories | "Acquire raw materials without locking up working capital"; "Raw materials become available without upfront financial burden" | Scimplify procures raw materials for CMO jobs (inferred). Who funds it (Scimplify's balance sheet, credit terms, or a lender) is not stated `[UNVERIFIED]` | 2025 |
| R&D marketplace | "An orchestrated R&D engine for Researchers... with full IP protection"; CROs, contract labs, academics, "Scientific Writers" | External labs | 2025-03 |
| AI assistant (Scira) | "an intelligent R&D agent... across synthesis, patents, molecules, and literature" | Software | 2026 |
| Critical metals toll-processing | "our integrated manufacturing and toll-processing platform"; "established tungsten and molybdenum branches" | Partner plants (implied) | 2026-05 |
| Metal recycling | "an end-to-end metal recovery and critical material refining ecosystem" | Partner plants (implied) | 2026-11 |

### 4.1 Reaction ("Chemistries") pages

The sitemap lists 11 reaction pages: cyanation, Grignard, halogenation, hydrogenation, sulfonation, biocatalysis, fermentation, fluorination, Friedel-Crafts, Suzuki couplings and vapour-phase.

**Most of the headline statistics look like placeholders.** Eight of them show the identical "6 No of Manufacturers" and "426.2KL Reactor Capacity" (e.g. https://www.scimplify.com/hydrogenation, 2026-12-11). Only two pages carry specific claims:
- **Hydrogenation:** "Large hydrogenation reactors with working volumes up to 60KL designed to handle pressures of up to 25 kg and temperatures up to 180°C"; "95% precious metal recovery".
- **Grignard:** "Combined Grignard reactor capacity of 30KL".

The CMO page names 11 capabilities: halogenation, alkylation, Suzuki, cyanation, hydrogenation, nitration, acylation, substitutions, sulfonation, biocatalysis and Grignard. The CRO page lists:
- **Process technologies:** fermentation, high potency, cryogenic, flow chemistry, high pressure, vacuum distillation, nanotechnology, lyophilisation.
- **Chemistry capabilities:** oligonucleotide, GalNAc, phospholipids, nanolipids, organocatalysis, polymers, luminescent, pheromones, electronic chemicals, organic-inorganic hybrids.

None of these are tied to a named site.

---

## 5. Product catalogue

### 5.1 Size and taxonomy

**Product URLs.** robots.txt lists 13 industry product sitemaps. Together they hold **7,026 URL entries, 6,920 unique** *(derived; product sitemaps lastmod 2026-01-28; `sources/text/services-sitemap-product-url-counts.txt`)*. By industry:

| Industry | URLs |
|---|---|
| Pharmaceutical | 2,778 |
| Industrial chemicals | 1,560 |
| Agrochemicals | 842 |
| Dyes and pigments | 497 |
| Flavours and fragrances | 329 |
| Metallurgy chemicals | 289 |
| Food and nutrition | 202 |
| Beauty and personal care | 180 |
| Oleochemicals | 139 |
| Elemental derivatives | 75 |
| Flame retardants | 69 |
| Critical metals | 48 |
| Biologics | 18 |

The site claims "6,000+ products".

**Taxonomy.** The public front-end API (`awsprodapi2.scimplify.com/core/api/v1/`, fetched 2026-12-11) returns **16 industries, 99 categories and 395 sub-categories**. The API's `created_at` dates show when each industry was added:

| Date | Industries added |
|---|---|
| 2024-06-22 | Pharma, agro, F&F, industrial |
| Dec 2024 | Beauty & personal care, food & nutrition |
| 2025-10-02 | Oleochemicals, flame retardants, metallurgy |
| 2025-11-18 | Elemental derivatives |
| 2026-05-15 | Critical metals |
| 2026-07-17 | Advanced materials |
| 2026-09-02 | Biologics |
| 2026-11-13 | CASE, recycling metals |

The dates come from `sources/api/services-product-industries.json`. Dyes and pigments shows created 2026-12-02, probably a re-creation, since it appeared earlier.

**Search.** Elasticsearch-backed (`"search_type":"elasticsearch"`). Each record carries name, CAS, industries, categories, sub-categories, synonyms and an `is_exclusive` flag (`sources/api/services-search-chloro.json`).

### 5.2 What a product page contains

Each page carries name, CAS, formula, IUPAC/SMILES/InChI, GHS hazards, AI-style application text, FAQs, and a "Get a Quote" block. The quote block is identical on all 204 pages sampled:
- MOQ "25 kg (pilot) · 1 MT (commercial)"
- Lead time "3 – 5 weeks ex-works"
- Regions "India · EU · Middle East · Southeast Asia"
- Compliance badges "REACH registered*", "ISO 9001:2015 site*", "RoHS compliant*"

These are **templates, not product-specific commitments**. The catalogue works mainly as an SEO and lead-generation surface.

There are also data-quality errors:
- A sacubitril-type Boc-amino-acid intermediate (CAS 1012341-50-2) is filed under Agrochemicals > Herbicides.
- Strontium acetate shows formula C15H17NO2.

### 5.3 The sample (`data/products-catalogue.csv`)

The 204 product-page rows were drawn at random within each industry sitemap. Each sitemap got at least 8 rows; pharma and agro were oversampled. Every row has a CAS number. The 54 category-listing rows cover verticals that have no product sitemap (advanced materials, recycling metals, CASE) or very few products (critical metals, biologics). The 39 brochure rows come from the pharma and value-chain brochures.

Categories visible in the sample:

| Industry | What the sample shows |
|---|---|
| Pharma | APIs (pantoprazole sodium, desvenlafaxine succinate, sodium hyaluronate), intermediates, KSMs, excipients |
| Agro | Technical actives and **finished formulations** (lambda-cyhalothrin 2.5% EC, paclobutrazol 40% SC, captan 70% + hexaconazole 5% WP), halogenated heterocycle and fluoroaniline intermediates |
| Industrial | Acrylate monomers, minerals, explosive stabilisers (ethyl centralite) |
| Advanced materials | Tellurides/selenides for thermoelectrics and 2D materials |
| Recycling | Recovered Pd/Pt/Rh/Ru catalysts, NdPr oxide, mixed hydroxide precipitate |
| Critical metals | Ammonium metatungstate, ferro-alloys, zircon/ilmenite sands |
| CASE | House-coded resins (SCI-PA-1991, SCI-MJ-456) |

### 5.4 Brochures (15 PDFs, `sources/pdf/services-brochure-*.pdf`)

**Pharma brochure** (PDF created 2026-06-05) lists 17 APIs with pharmacopoeia, DMF status and "Plant Accreditation". Examples:
- Folic acid: "USFDA"
- Apremilast: DMF "Under-Filing", USFDA
- Valsartan and losartan: "WHO-GMP"

The plants are not named. The DMFs probably belong to the partner manufacturers (no Scimplify-owned GMP site is identified), which **suggests catalogue APIs are resold or co-marketed from specific GMP partners** `[UNVERIFIED]`. The brochure also lists 17 intermediates and 10 KSMs, each with its end-use API (ramipril, apremilast, vildagliptin, dapagliflozin, tapentadol, etoricoxib and others).

**Value Chain Chemistries** (undated; it cites the "$40M in Series B funding", so it postdates Mar 2025, derived) describes a "molecule-first approach" around P, Br, pyridine, I, F, B and phenol derivatives, with each product's status printed as "Commercial". Under "Manufacturing Partners" it prints "3000 KL Capacity Manufacturing sites" and a map of site counts by location, which sum to 30 sites in 10 Indian locations *(derived sum)*. Individual sites are not named, and the layout does not make clear whether 3,000 KL covers all 30 sites:

| Location | Sites |
|---|---|
| Gujarat | 7 |
| Mumbai | 4 |
| Kadechur | 4 |
| Bengaluru | 4 |
| Hyderabad | 3 |
| Delhi | 2 |
| Vizag (printed "Viazg") | 2 |
| Chennai | 2 |
| Rajasthan | 1 |
| Solapur | 1 |

**Agro "p2p" flyer** (2025-04-15) is the private-label offer to distributors.

**Biologics flyer** (2026-04-24) claims "2 L–60 KL fermenters... 532 KL total capacity" and "ISO, Halal, Kosher, and cGMP".

---

## 6. The platform: ATOMS, then Scinode

### 6.1 ATOMS (Sep 2024 to 2025; page still live)

ATOMS was launched in September 2024 (careers timeline). The `/atoms` page text is identical in snapshots from 2025-03-22, 2025-09-06 and 2026-06-06, and live on 2026-12-11. It describes "a smarter, faster way to source and manufacture specialty chemicals... factory match-making". The workflow:
1. Sign up.
2. Search the catalogue.
3. Request a quote or sample.
4. Order.
5. Track the order in real time "from R&D and manufacturing to final delivery".

| Claim | Value |
|---|---|
| Products | "3,000+ chemical products" |
| Manufacturing partners | "150+" |
| Reactions | "80+ unique chemical reactions" |
| Mapping | "200+ critical parameters" |

The ATOMS page makes **no AI claims**.

Supply-side sub-pages (`/atoms/*`) promise factories:
- utilisation "from 30% to 80%"
- idle time "cut... by up to 50%"
- "Procurement costs drop by 12%"
- "Margins improve by 15%"
- raw materials "without locking up working capital"

Subdomains referenced in the site's JavaScript: `atomsnode.scimplify.com/signup`, `ions.scimplify.com/signup`, `scinode.scimplify.com/auth/signup`.

### 6.2 Scinode (2026)

Scinode is described as "the agentic AI workspace for scientific execution" (https://www.scimplify.com/scinode, 2026-12-11). The company names four layers "unified by AI":
1. Scientific Intelligence ("600+ scientists, CROs, advisory board")
2. Physical Manufacturing Network ("500+ pre-audited factories... algorithmically matched to your science at the unit-operation level")
3. Right Expertise, On the Ground (embedded engineers)
4. Quality and Compliance Engine ("Automated, continuous ingestion of real-time batch analytics")

It also has a sign-up call, "Join the Launch Cohort".

| Side | Claims (company, 2026-12-11) |
|---|---|
| Researchers (`/scinode/researchers`) | "350+ enquiries per week"; "1000+ Research partners on board"; "20+ countries"; "98% partner satisfaction rate"; "90% Project match rate"; "Receive PO... Protect your project... payments" |
| Manufacturers (`/scinode/manufacturers`) | "500+ Manufacturing Partners"; "30%→80% Avg. Utilization Jump"; "50% Reduction in Idle Time"; case study 25%→70% utilisation, OTIF 40%→70%, "20% Cost Reduction" |
| Scira (AI agent) | "Ask any scientific Question... scientific reasoning, feasibility insights, and execution-ready outputs across synthesis, patents, molecules, and literature" |

**Third-party descriptions:**
- **TechCrunch (2026-10-14):** Scinode "helps coordinate the work by identifying suitable production routes and manufacturing" partners, with agents for research, manufacturing and QC. The co-founder says: "Each of these agents is basically solving for what [a customer] would want, working backward from the customer's requirement." About USD 2M of the latest round is earmarked for Scinode (local lines 18–19, 30).
- **Rupeia (2026-11-07):** "The software layer, SciNode, records process steps, batches and supplier data." Rupeia attributes the benefit to management: "Management says this lets it add factories quickly and swap suppliers without changing the product" (management claim; `sources/text/deals-rupeia-deep-report-2026-11-07.txt` line 67).

**My reading.** Scinode looks like a CRM/RFQ/project-tracking system over a capability-tagged factory database, with an LLM research assistant (Scira) bolted on. No source describes physics-based or quantitative chemistry models; that reading of the tooling is `[UNVERIFIED]`. The USD 2M Scinode earmark is about 8% of the USD 25M Oct 2026 round it came from *(derived: 2/25)*; TechCrunch gives no Scinode figure for earlier rounds, so a share of the cumulative USD 80M cannot be computed. My reading is that the platform is a cost centre that supports the trading margin (interpretation). It is not a separately sold product; Sacra agrees that revenue is not "a subscription fee for access to Scinode".

---

## 7. R&D labs, assets and people

| Asset | Detail | Source (as of) |
|---|---|---|
| Scimplify Center for Innovation (SCI), Hyderabad | Building No. 270, Touchstone Building, Genome Valley Rd, Turkapally 500078. "a dedicated team of more than 40 highly skilled scientists" | /research and /contact-us (2026-12-11); blog 2025-07-08 |
| SCI Bengaluru | "Scimplify, BLR District by Roach Lifescapes, Suites 03 & 04, Ground Floor, Block B... Attibele Hobli, Anekal 562106" | /research, /contact-us (2026-12-11) |
| Lab timeline | "January 2024: 1st SCI Lab Opened"; "December 2024: 2nd [lab] Opened" | /careers (2026-12-11) |
| Lab count | "3 R&D Labs" (2026 counters; the third is not named); "3+ research labs, 40+ scientists" (2025-10) | home snapshots |
| Lab infrastructure (claimed) | "Potent Compound Labs: Isolated containment (OEB 4/5)"; "Hydrogenation suites, enzymatic reactors, and chiral resolution"; "Peptide & Oligonucleotide Synthesis"; NMR "400-600 MHz", LC-MS, UPLC | blog 2025-02-13 (company; no site named, `[UNVERIFIED]`) |
| Manufacturing plants | None identified as owned. 2024 site showed four named sites as "Our Manufacturing Facilities" (1,050 KL derived). 2026 CMO page says "Our own plants sit alongside a network". Sacra: partner network, not owned | see §1 |
| "Acquisition" | "June 2025: Made 1st acquisition: 100 factories in Japan" | /careers (company); `[UNVERIFIED]`: meaning unclear, no third-party confirmation found |
| US manufacturing | Teknor Apex "will also serve as a manufacturing partner for its US expansion" | Open Magazine 2026-10-15 (third-party, `sources/text/deals-openmagazine-customers-buy-in-2026-10-15.txt` line 23) |
| Academic MoU | MoU with CSIR–IICT Hyderabad on agrochemicals: "Collaborative R&D", "joint IP creation" | Krishi Jagran 2026-04-28 (third-party, `sources/text/deals-krishijagran-csir-iict-mou-2026-04-28.txt` lines 7–14) |

**Named R&D leaders (company):**
- **Dr. Javed Iqbal.** Ex-Dr. Reddy's discovery chemistry; adviser or lead.
- **Dr. Prem Kumar.** "20+ patents and 8 publications... spearheading key research projects".
- **Dr. Ramasubramanian Shanmuganathan.** "VP of R&D"; organometallics for semiconductors, polymerisation catalysts, steroid APIs.
- **Dr. Ravi Ponniah.** Named as co-lead in the Feb 2025 blog only.

Sources: /research, /about-us (2026-12-11).

**Named testimonials on the CMO page (heading "What Partners Say"):** the page does not say whether these firms are plant partners or CMO customers. Laxmi Organic's wording ("the bridge between us and the larger manufacturing infrastructure") and Xenon's ("committing a product line to an outside plant") read more like buyers of the CMO service; their role is `[UNVERIFIED]`.
- Dr. Milind Vaidya, EVP Technology & Growth, **Laxmi Organic**: "They are the bridge between us and the larger manufacturing infrastructure".
- Mr. Dhruvil Lakhani, Head of Business, **Xenon Chem LLP**: "Responsive, technically credible, and consistent on specification – which is what matters when you are committing a product line to an outside plant."

---

## 8. Certifications and quality-system claims

| Claim | Where | Assessment |
|---|---|---|
| ISO 22301:2019 badge (business continuity) | Footer of home, scinode pages (2026-12-11) | Company-level badge. Certifier and scope not shown. |
| Great Place to Work Certified | Careers, footer | HR certification, not quality |
| "WHO, GMP, cGMP and FDA approved facilities" | Home 2024-03/08; agro flyer | These describe **partner** plants |
| "FDA / GMP certified" (Atoms) | Home 2026-07 | Network claim |
| "REACH registered*", "ISO 9001:2015 site*", "RoHS compliant*" | Every product page | Templated. Asterisk not explained in the extracted text. |
| "3-step quality inspection process"; COA per batch; "NABL accredited third-party labs" | About, critical-metals brochure | Plausible broker QC model |
| "ISO, Halal, Kosher, and cGMP" | Biologics flyer 2026-04-24 | Partner fermentation plants |
| "ISO, Kosher, Halal, USFDA registered, GRAS certified" | Fermentation page | Partner |
| "GMP-certified manufacturing that meets FDA, FMDA, EU GMP, and FSSAI standards" | Blog 2025-02-13 | Unsupported generality |

I found no own-site GMP certificate, USFDA establishment registration or EU-GMP certificate for any Scimplify entity `[UNVERIFIED]`. Quality is delivered by auditing and inspecting partners. TechCrunch relays the company's claim of semi-annual third-party audits: "The startup vets manufacturers, gets them audited by third-parties semi-annually" (company claim; TechCrunch 2025-03-12, `sources/text/deals-techcrunch-40m-2025-03-12.txt` line 15).

---

## 9. Customers, investors and partners shown on the site (for cross-reference)

- **Customer logos** (home page JS, 2026-12-11): Solvay, Coromandel, Coherent, TDK, BASF, Sanyo, Holcim, Dr. Reddy's.
- **Investor logos:** Accel, Hitachi, Mitsui Chemicals, Teknor Apex, 3one4 Capital, BEENEXT, Universal Materials Incubator, Omnivore, Bertelsmann India Investments, Henkel.
- **Press (company-sourced):** TechCrunch (2026-10-14) reports "The startup works with customers including Japanese electronics manufacturer TDK, German chemicals group BASF, and Hitachi" (line 29; Hitachi is also the lead investor through Hitachi Ventures, line 13). An Entrepreneur India profile (2026-02-28) lists "Major Clients: Dr. Reddy's Laboratories, Hetero Labs, Coromandel, Godrej Agrovet" (`sources/text/opmodel-entrepreneur-india-scaling.txt` lines 62, 107). Neither discloses volumes or contract values.

Funding and deals are verified in `02-funding-and-investors.md`. This stream only records that the site claims "$80Mn Raised"; TechCrunch (2026-10-14, line 15) reports the same figure as "total equity funding to $80 million, the startup said".

---

## What this teaches about the business model

1. **Scimplify sells molecules, not software.** Revenue is, by inference, the spread between buyer price and partner-factory price, plus development work. Sacra says: "Its reported revenue reflects a chemical supply business with production costs, rather than a subscription fee for access to Scinode or a disclosed marketplace commission" (line 83). The platform's job is to lower the cost of matching, qualifying and tracking, and to make the company fundable as "tech".
2. **The catalogue is a lead funnel.** About 6,900 SEO pages with templated MOQ and lead times capture RFQs cheaply. Conversion depends on sourcing desks and partner quotes. Catalogue breadth costs almost nothing; quality claims per SKU are generic.
3. **The scarce asset is qualification.** A buyer re-qualifying a plant is the switching cost. Scimplify's pitch is "No re-qualification from scratch", and its promise of embedded engineers is to reduce tech-transfer failures at variable SME plants. This is where process-chemistry risk sits, and where the margin is earned or lost.
4. **Supply-side incentives are real.** Indian SME plants run underused; the company's own claim is ~30% utilisation. Scimplify offers demand, QA upgrades and **raw-material access without upfront payment** (company page). If Scimplify funds those raw materials itself, working-capital risk sits on its balance sheet, making the business capital-hungry despite being "asset-light". The page does not say who funds them, so this is an inference `[UNVERIFIED]`.
5. **Network numbers are marketing.** Factory counts run 30 → 145 → 225 → 500+ (and "5,000" in press), with several values live on one date. Treat "factories in network" as "factories in a database", not active suppliers. The most specific capacity evidence is still company marketing: a brochure map of 30 unnamed partner sites in 10 locations under a "3000 KL" label, and the four named 2024 sites (1,050 KL derived). None of it is independently verified.
6. **Moving up-market means owning more.** Regulated pharma (DMF/GMP), critical metals and US defence/electronics buyers want auditable, controlled sites. Consistent with this (interpretation, not a stated rationale): the Mar 2025 "considering acquiring one or two chemical factories" remark, the Teknor Apex US manufacturing partnership reported by Open Magazine, and the "Our own plants" wording. Asset-light works best for non-regulated intermediates.
7. **R&D is a sales tool and a gate.** Two to three labs with a stated 30+ (Feb 2025 blog) to ~70 (TechCrunch, Oct 2026) scientists can plausibly scout routes and run lab and pilot batches for a few hundred projects (capacity estimate is my judgement, `[UNVERIFIED]`). The Scinode researcher marketplace outsources the rest to external CROs.

---

## Relevance to DeepRealm

The honest assessment, by role:

| Role | Assessment |
|---|---|
| **Customer** | Plausible but unproven. Scimplify's R&D (SCI Hyderabad/Bengaluru) does route scouting, impurity profiling and tech transfer into partner plants it does not control. Each failed pilot or rejected batch at a partner costs it margin and customer trust. A by-product/side-reaction triage before tech transfer fits the `synthesis/06-first-deal.md` offer: the Scinode case card is a Friedel-Crafts acylation re-optimisation at MT scale, and there are agro intermediates (halogenated heterocycles, fluoroanilines). The buyer would be the VP R&D or SCI head. **But** no evidence shows Scimplify pays external parties for computation, and it claims "computational modeling... kinetic profiling" in-house (blog only). |
| **Channel** | The most concrete option. Scinode for Researchers openly recruits "Contract Research Organizations... Independent R&D labs" and invites them to "List your services"; the main /scinode page lists "Computational Modelling" as a capability tile. DeepRealm could join as a computational-chemistry partner and receive project enquiries ("350+ enquiries per week", a company claim; the same page's "1000+ Research partners on board" conflicts with the home page's "600+ scientists, CROs, and advisors" on the same date). The costs: Scimplify owns the client relationship, issues the PO, and would set the price. Treat the volume as an unverified claim. |
| **Partner** | Possible as a white-labelled "computational route-risk" component inside Scimplify's CRO offer. This only makes sense if a pilot shows avoided failed batches. |
| **Competitor** | Weak. Scira is an LLM literature/patent agent, and "computational modelling" is a marketing line with no named method, team or output. If Scimplify hires a computational chemist or buys a commercial tool, it becomes a substitute for DeepRealm's offer on Scimplify's own projects, not in the wider market. |
| **Model to copy** | Partly. The transferable idea is "own the science layer, rent the execution layer": a few senior scientists, a partner network, and a tracking/qualification system. That is how DeepRealm could sell outcomes (route risk reduced, impurities predicted) through CDMOs/CMOs rather than selling compute. The non-transferable part is the trading P&L and working-capital lending. |

**Suggested next step (not done here):** identify the SCI Hyderabad head and Dr. Shanmuganathan's process team as named contacts in the account database, and check whether Scinode's researcher sign-up exposes a services taxonomy that includes computational chemistry. That needs signing up, which I did not do.

---

## Open questions

1. Does Scimplify own or lease any production asset? What does "Our own plants" (CMO page) refer to, and what was the "June 2025 1st acquisition: 100 factories in Japan"?
2. Were the four 2024 "Our Manufacturing Facilities" (Yadgir 570 KL, Karkapatla 150 KL, Dahej 180 KL, Palghar 150 KL) partners, leases or toll arrangements? Who operates them?
3. Where is the third R&D lab?
4. What does "Computational Modelling" mean in practice: which tools, who runs them, and is it outsourced through the Scinode researcher network?
5. How many catalogue SKUs have actually been sold? The API's `valid_product` flag is `true` for some search results and `false` for others (`sources/api/services-search-chloro.json`); what does it mean?
6. Is ATOMS/Scinode used by customers at all (logins, order tracking), or is it internal? The live `/atoms` page has not changed since Mar 2025.
7. Who holds the DMFs for the APIs in the pharma brochure, and is Scimplify the seller of record?

## Gaps

- **Search budget.** The session's web-search budget ran out after two searches. I could not independently search for the Japan "acquisition", the SCI lab openings, Scinode launch-date press, or ISO certificate registries. I used WebFetch on known URLs and peer-stream local copies instead.
- **Behind sign-up.** I did not sign up to Scinode/ATOMS, so the in-app features (matching, tracking, Scira) are unobserved.
- **Third lab.** The third R&D lab is not identified.
- **Certificates.** No certificate numbers or certifying bodies were found for ISO 22301 or any GMP claim.
- **Counter values.** Some counters render as "0+" in the HTML. Values were recovered from the JS bundle (CMO page) or Wayback; others (e.g. CRO-page counters on older snapshots) may be missing.
- **Sample scope.** The 204-row product sample is ~3% of URLs *(derived: 204/6,920)*. Pharma and agro are oversampled relative to quota, so the industry shares in the CSV are not the catalogue mix.
- **Forbes.** The Forbes article (2025-03-12) returned 403. A peer stream holds a Wayback copy (`sources/text/opmodel-forbes-prosser-2025-03-wayback.txt`) that I did not use.
- **Large PDFs.** Several brochures are image-heavy (F&F 286 MB, agro 141 MB, industrial 102 MB). pdftotext recovered only partial text. No OCR was run.

## Sources

Company site, all fetched 2026-12-11 (text copies in `sources/text/services-site-*.txt`):

| Area | Pages |
|---|---|
| Core | https://www.scimplify.com ; /about-us ; /cmo ; /research ; /labs ; /manufacturers ; /esg ; /careers ; /contact-us ; /brochures ; /products ; /en-us |
| ATOMS | /atoms ; /atoms/working-capital-optimization ; /atoms/increase-plant-utilization-rate ; /atoms/quality-and-compliance ; /atoms/market-intelligence ; /atoms/global-specialty-manufacturing-plants |
| Scinode | /scinode ; /scinode/researchers ; /scinode/manufacturers |
| Product categories | /products/advanced-materials ; /products/critical-metals ; /products/case ; /products/recycling-metals ; /products/biologics |
| Reaction pages | /hydrogenation ; /grignard ; /fluorination ; /biocatalysis ; /fermentation ; /vapour-phase ; /suzuki-couplings ; /cyanation ; /halogenation ; /sulfonation ; /friedel-crafts |
| Sitemaps | https://www.scimplify.com/robots.txt and the sitemaps it lists (counts in `sources/text/services-sitemap-product-url-counts.txt`) |

Blogs (`sources/text/services-blog-*.txt`):
- /blogs/why-scimplify-is-your-ideal-cdmo-partner (2025-02-13)
- /blogs/how-niti-aayog-report-fuels-scimplify-strategy (2025-07-08)
- /blogs/tech-transfer-2025 (2025-09-15)
- /blogs/chemistry-needs-ai-but-ai-alone-is-not-enough (2025-11-27)
- /blogs/the-second-ore-body (2026-07-15)

Public catalogue API (`sources/api/services-*.json`, 2026-12-11):
- https://awsprodapi2.scimplify.com/core/api/v1/product-industries
- https://awsprodapi2.scimplify.com/core/api/v1/product-categories
- https://awsprodapi2.scimplify.com/core/api/v1/product-sub-categories
- https://awsprodapi2.scimplify.com/core/api/v1/product/search/chloro?return_all=True

Brochures, 15 PDFs from https://prod-terraform-scimplify-public-bucket.s3.ap-south-1.amazonaws.com/brochure/ (local `sources/pdf/services-brochure-*.pdf`, text in `sources/text/services-brochure-*.txt`): pharma, value-chain chemistries, agrochemicals p2p flyer, biologics, critical metals, advanced materials, metal recycling, and others.

Wayback snapshots (`sources/text/services-wayback-*.txt`):
- Home: http://web.archive.org/web/{20240325120814, 20240804112607, 20241203092024, 20250316002958, 20250712011424, 20251009082659, 20260102153206, 20260411070527, 20260717151407, 20261009193440}/https://www.scimplify.com/
- /atoms: http://web.archive.org/web/{20250322160642, 20250906230930, 20260606110803}/https://www.scimplify.com/atoms

Third-party:
- TechCrunch, 2025-03-12: https://techcrunch.com/2025/03/12/scimplify-raises-40m-to-help-manufacturers-access-specialty-chemicals/ (via WebFetch; local copy `sources/text/deals-techcrunch-40m-2025-03-12.txt`)
- TechCrunch, 2026-10-14: https://techcrunch.com/2026/10/14/scimplify-raises-25m-to-challenge-chinas-grip-on-critical-materials-with-ai/ (`sources/text/deals-techcrunch-25m-2026-10-14.txt`)
- The AI Insider, 2026-10-15: https://theaiinsider.tech/?p=53182 (WebFetch summary; not saved)
- Product Hunt, Scinode, post date shown only as "8mo ago": https://www.producthunt.com/p/scinode/scinode
- Sacra, 2026-10: https://sacra.com/c/scimplify/ (`sources/text/deals-sacra-company-profile-2026-10.txt`)
- Rupeia, 2026-11-07: https://www.rupeia.com/aif/independent-report/rupeia-deep-report-03-scimplify (`sources/text/deals-rupeia-deep-report-2026-11-07.txt`)
- Open Magazine, 2026-10-15: https://openthemagazine.com/business/customers-buy-in-can-scimplify-make-the-chemistry-pay (`sources/text/deals-openmagazine-customers-buy-in-2026-10-15.txt`)
- Krishi Jagran, 2026-04-28: https://krishijagran.com/news/scimplify-and-csir-iict-partner-to-accelerate-agrochemical-innovation/ (`sources/text/deals-krishijagran-csir-iict-mou-2026-04-28.txt`)
- Indian Chemical News, founder interview, 2025-06: https://www.indianchemicalnews.com/interviews/our-ambition-is-to-take-molecules-from-india-to-the-world-495 (`sources/text/opmodel-icn-salil-interview-2025-06.txt`)
- Entrepreneur India: https://india.entrepreneur.com/entrepreneurs/chemistry-of-systematic-scaling (`sources/text/opmodel-entrepreneur-india-scaling.txt`)

Leads not confirmed:
- `[UNVERIFIED]` "1st acquisition: 100 factories in Japan" (company careers timeline only).
- `[UNVERIFIED]` The identity and ownership of the third R&D lab.
- `[UNVERIFIED]` Whether the 2024 "Our Manufacturing Facilities" were ever controlled by Scimplify.

## Verification log

Adversarial fact-check, 2026-12-11. Each claim below was re-checked against the cited local file (grep, with line numbers), the cited API JSON, the brochure PDF metadata (`pdfinfo`), or a fresh fetch of the live page (scimplify.com home, /cmo, /scinode, /scinode/researchers, /scinode/manufacturers, /careers, /research, six product pages) or of the raw Wayback snapshot.

### Confirmed as written

| Claim | How checked |
|---|---|
| Live home counters "1000+ Customers 40+ Countries $80Mn Raised"; "600+ scientists, CROs, and advisors"; "500+ pre-audited factories" | `sources/text/services-site-home.txt` lines 27–31, 88, 90 |
| Customer logos (Solvay, Coromandel, Coherent, TDK, BASF, Sanyo, Holcim, Dr. Reddy's) and investor logos (Accel, Hitachi, Mitsui Chemicals, Teknor Apex, 3one4, BEENEXT, UMI, Omnivore, Bertelsmann, Henkel) | Live home HTML refetched; `data-brand-kind="customers"` and `"investors"` arrays |
| ISO 22301:2019 badge (home, CMO, Scinode, careers); Great Place to Work (badge text "December 2025 to December 2026, India") | Live HTML alt text |
| Factory-count series 30+ / 145 / 225(+) / 250+ / 500+; products 1,995 / 2,995 / 3,000+ / 6,000+ | Wayback text files 2024-03 to 2026-10; the 2026-07-17 counters ("30+ Countries 5 Global offices 40+ Chemistries 500+ Plants 3 R&D Labs") confirmed from the raw `id_` snapshot |
| 2024 "Our Manufacturing Facilities" (Yadgir 570, Karkapatla 150, Dahej 180, Palghar 150 KL; sum 1,050 KL) | `services-wayback-home-202403.txt` lines 40–48 |
| CMO page wording ("Our own plants sit alongside...", "~6 months", "18–24 months", "Zero CAPEX", seven stages, "100+ parameters") | `services-site-cmo.txt` lines 22, 28, 34–52 |
| Sacra "partner network rather than a collection of Scimplify-owned factories" and "rather than a subscription fee" | `deals-sacra-company-profile-2026-10.txt` lines 75, 83 |
| TechCrunch 2025-03-12: "considering acquiring one or two chemical factories" | line 23 |
| TechCrunch 2026-10-14: ~340 staff / ~70 scientists, USD 2M Scinode earmark, ~90% manufacturing in India, 45–50% energy/electronics/defence (founder claim), TDK/BASF/Hitachi | lines 13–31 |
| Careers timeline (incorporated Sep 2023, 1st SCI lab Jan 2024, ATOMS Sep 2024, 2nd lab Dec 2024, "1st acquisition: 100 factories in Japan" Jun 2025, 250+ staff, 5+ offices) | `services-site-careers.txt` lines 33–100 |
| Lab addresses (Genome Valley; Attibele/Anekal) and offices list | `services-site-research.txt` lines 48–53; `services-site-contact-us.txt` lines 24–62 |
| Reaction pages: eight pages show "6" manufacturers and "426.2KL" (cyanation, fermentation, fluorination, Friedel-Crafts, halogenation, hydrogenation, sulfonation, Suzuki); hydrogenation 60 KL / 25 kg / 180°C / 95%; Grignard 30 KL | `services-site-*.txt` lines 25–28, 85–92 |
| Sitemap total 7,026 entries / 6,920 unique, per-industry counts (sum re-added) | `services-sitemap-product-url-counts.txt` |
| API taxonomy 16 / 99 / 395 and industry `created_at` dates | `sources/api/services-product-*.json` |
| Templated product-page quote block (MOQ, lead time, regions, badges) | Six live product pages refetched, all identical; strontium acetate shows C15H17NO2; CAS 1012341-50-2 page shows "Herbicides" |
| Pharma brochure (created 2026-06-05; 17 APIs, 17 intermediates, 10 KSMs; folic acid USFDA, apremilast "Under-Filing", valsartan/losartan WHO-GMP); agro flyer 2025-04-15; biologics flyer 2026-04-24 ("2 L–60 KL", "532 KL", "ISO, Halal, Kosher, and cGMP") | `pdfinfo`; brochure text files |
| Value-chain brochure location counts sum to 30 across 10 locations | brochure text lines 567–599 |
| Scinode, Scinode for Researchers/Manufacturers stats; Scira; "Computational Modelling" tile; Friedel-Crafts agro case card | `services-site-scinode*.txt` |
| Subdomains atomsnode / ions / scinode signup | Live HTML (/scinode/manufacturers, /research, all pages) |
| CDMO blog quotes (computational modelling, OEB 4/5, NMR 400–600 MHz, "IND, NDA, and CMC", "FMDA"), blog dates | `services-blog-*.txt` |
| Open Magazine (Teknor Apex manufacturing partner), Krishi Jagran MoU (2026-04-28), Entrepreneur India client list | cited lines confirmed |

### Corrected

| Original | Problem | Change |
|---|---|---|
| TechCrunch "printed '5,000+ factories run by 200+ manufacturers'" | Not verbatim | Replaced with the verbatim sentence and line 14; flagged as company-supplied |
| "'10', '30+' and '40+' all appear on the live site" | No bare "10" found on the live site; the "10+" is in older blog copy embedded in /research; also 20+ and 18+ exist | Rewritten with each value and where it appears |
| CIN U21009KA2023PTC179006 shown without caveat | Registries now show U20119KA2023PTC179006 (per `01-corporate-and-financials.md`) | Note added; incorporation date 22 Sep 2023 added |
| "Case study in ATO manufacturing (antimony trioxide)" | The expansion of ATO is not given on the page; antimony tin oxide is an equally common reading | Marked `[UNVERIFIED]` |
| "A third-party source puts energy... at 45–50%" | It is a founder claim reported by TechCrunch, not a third-party finding | Re-attributed |
| "USD 2M budget against an USD 80M raise (derived: 2.5%)" | Wrong denominator: the USD 2M is earmarked from the USD 25M Oct 2026 round | Changed to ~8% of USD 25M (derived); 2.5% removed |
| "Raw-material financing", "Scimplify balance sheet" (§1, §4, lesson 4, `data/services.csv` row 20) | The page never says "financing" or who funds the raw materials | Reworded to "raw-material access"; funding marked `[UNVERIFIED]` inference |
| "It sells partner factories demand, QA..." | No evidence factories pay; Sacra: no disclosed marketplace commission | "offers", with the Sacra line |
| Rupeia "lets the company add factories quickly..." | Rupeia attributes this to management | Labelled as a management claim, quote made verbatim |
| TechCrunch semi-annual audits "local line 21" | Wrong line; it is a company claim | Line 15; labelled as company claim |
| "Named manufacturing-partner testimonials" (Laxmi Organic, Xenon Chem) | The page says "What Partners Say"; both quotes read like CMO buyers | Role marked `[UNVERIFIED]`; Xenon quote added |
| "The DMFs must belong to the partner manufacturers" | Asserted as certain | "probably" |
| "The only hard local evidence of capacity is 30 named partner locations totalling 3,000 KL" | The sites are unnamed, the source is marketing, and the 3,000 KL scope is unclear | Rewritten |
| "so a third [lab] exists" | Inference stated as fact | "implying"; `[UNVERIFIED]` |
| Lesson 6 "Hence..." | Causal inference stated as fact | Marked as interpretation |
| Lesson 7 "~40–70 scientists can... few hundred projects" | Capacity estimate is unsourced | Source range given (30+ to ~70); estimate marked `[UNVERIFIED]` |
| Channel row: "Scinode for Researchers... lists 'Computational Modelling'" | The tile is on /scinode, not the researchers page | Corrected; added the 1000+ vs 600+ conflict |
| Open question 5: `valid_product` "false for the sample record" | The search JSON has both true and false values | Corrected |
| NABL quote attributed generally | It appears only in the critical-metals brochure | Source specified |
| "100% batches independently tested" in quotes | It is a JS counter label plus value, not a sentence | Reworded |
| Entrepreneur India undated; TechCrunch customer list called "third-party" | Profile is dated 2026-02-28; customer names are company statements | Date added; relabelled "press (company-sourced)" |

### Not changed but flagged

- All network, utilisation, enquiry and customer-count figures in this dossier are company claims. None is audited.
- I did not re-check the 204-row random sample row by row; six pages were spot-checked and matched.
- The Product Hunt and AI Insider items were not re-fetched; no load-bearing claim rests on them.
