# THE DATA SOURCE ATLAS
### Every dataset, API and scrapable source a pipeline can harvest to build intelligence on chemicals, materials, drugs, companies and their R&D

**Prepared for:** DeepRealm Labs (Mukul Kumar, mk@deeprealm.in) — post-Kanad pivot to end-to-end candidate discovery + synthesis-recipe generation
**As-of date:** 2026-09-11. All counts were pulled live on that date unless a different date is stated inline.
**Verification convention:** figures fetched live this session are stated plainly. Figures I could not re-verify against a primary source in this session are tagged **[UNVERIFIED]** — treat those as "probe before you build."
**FX convention:** USD figures at ~₹88/USD where INR conversion is given.

---

## 0. The three rules that should govern every harvester you build

**Rule 1 — The commercial-use trap is the single biggest design constraint.** DeepRealm is a *commercial* entity generating *commercial* candidates. A large fraction of the best chemistry/materials data is deliberately fenced off from exactly that use:

| Source | Licence | Can DeepRealm use it commercially? |
|---|---|---|
| PubChem | NCBI: "no restrictions on use or distribution", **but submitters may hold IP in submitted records** | Yes, with per-depositor caution |
| ChEMBL | CC BY-SA 3.0 | Yes — **but share-alike is viral on derived databases** |
| Open Reaction Database | Data CC-BY-SA-4.0; code Apache-2.0 | Yes — share-alike again |
| Crystallography Open Database | CC0 | Yes, unconditionally |
| NOMAD | CC-BY-4.0 | Yes |
| OQMD | CC-BY-4.0 | Yes |
| OMat24 (Meta FAIR) | CC BY 4.0 | Yes |
| **GNoME structures inside Materials Project** | **CC BY-NC** — explicit accept-gate | **No.** Must be excluded from any commercial model/product |
| **DrugBank (main dataset)** | **CC BY-NC 4.0** | **No** — needs a paid commercial licence. Only *DrugBank Open Data* (CC0) is free-and-commercial |
| Reaxys / CAS SciFinder / Pistachio / ICSD / CSD | Proprietary, negotiated | Only under paid contract |

Practical consequence: build a `licence_class` column on **every** ingested record (`public_domain` / `permissive_attrib` / `share_alike` / `noncommercial` / `proprietary`) and make it a first-class filter in the candidate-generation layer. A CC BY-NC row that leaks into a customer deliverable is a legal incident, not a bug.

**Rule 2 — Prefer bulk snapshots over APIs wherever a snapshot exists.** You already learned this on the 400–500K researcher pipeline. ChEMBL SQLite (5.4 GB), PubChem FTP, OpenAlex S3, SEC `companyfacts.zip`, ORD Parquet and NOMAD dumps all remove rate limits entirely and turn a 3-week crawl into a 3-hour download. Use APIs only for (a) deltas, (b) sources with no dump, (c) live enrichment at query time.

**Rule 3 — Build an identifier crosswalk table on day one.** The entire value of this atlas is *joins*. The crosswalk keys are: `InChIKey` (chemical identity — the universal join key), `CAS RN` (industry/commerce identity, but proprietary to CAS so store only what you legally obtained), `PubChem CID`, `ChEMBL ID`, `DSSTox DTXSID` (EPA — the best public regulatory bridge), `UNII` (FDA substance), `EC number` (ECHA), `mp-id` (Materials Project), `COD ID`, `PDB ID`, `UniProt`, `HS code` (trade), `LEI` (legal entity), `CIK` (SEC), `CIN` (India MCA), `ORCID`, `OpenAlex ID`, `patent publication number` (DOCDB format). Without this table you have ten disconnected silos; with it you have the thing nobody else has.

---

## 1. CHEMICAL STRUCTURE + PROPERTY

| Source | URL | Contents / scale | Access | Auth | Rate limit | Licence | Cost |
|---|---|---|---|---|---|---|---|
| **PubChem** | pubchem.ncbi.nlm.nih.gov; ftp.ncbi.nlm.nih.gov/pubchem | Compound, Substance, BioAssay, Target, RDF dirs; plus an `Other/` dir carrying **chemical–patent links from Google Patents and IBM**. ~119M compounds / ~330M substances **[UNVERIFIED]** | PUG-REST API + PUG-View + **full FTP bulk** | None | Docs state ~5 req/s, 400 req/min, 300 s cumulative request-time/min **[UNVERIFIED — page is JS-rendered]**; dynamic throttling headers returned | NCBI: no restrictions; submitter-IP caveat | Free |
| **ChEMBL 37** (rel. 2026-01-05) | ftp.ebi.ac.uk/pub/databases/chembl/ChEMBLdb/latest/ | **2,921,148 distinct compounds; 3,824,604 compound records; 24,527,044 activities; 1,970,438 assays; 18,552 targets; 101,100 documents** | Bulk (SQLite 5.4 GB, PostgreSQL 1.9 GB, MySQL 2.0 GB, SDF 888 MB, chemreps 279 MB) + REST API | None | Generous; use the dump | CC BY-SA 3.0 + REQUIRED.ATTRIBUTION file | Free |
| **SureChEMBL** | surechembl.org; ftp.ebi.ac.uk/pub/databases/chembl/SureChEMBL/bulk_data/ | Structures machine-extracted from patent full text (US, EP, WO, JP). **bulk_data/ last written 2026-09-08** → effectively daily | Bulk FTP + web UI | None | n/a for FTP | Open (EBI terms) | Free |
| **DrugBank 5.1.22** (2026-06-27) | go.drugbank.com | Approved/experimental/investigational/nutraceutical drugs, targets, interactions, ADMET | Gated download + commercial API | Account; academic downloads noted as **temporarily paused** | — | Main dataset **CC BY-NC 4.0**; *DrugBank Open Data* CC0 | Academic free; commercial quoted |
| **BindingDB** | bindingdb.org | **3.2M binding measurements, 1.4M compounds, 11.5K protein targets** (1.6M/772K/4.8K curated in-house) | Downloads (SDF/TSV) + RESTful API | None | Unstated | Open, cite | Free |
| **RCSB PDB** | rcsb.org; files.wwpdb.org; rsync://rsync.rcsb.org | **259,747 experimental/integrative structures + 1,062,058 computed structure models**. mmCIF, BinaryCIF, SDF chem components | REST (data.rcsb.org, search API) + rsync/HTTPS bulk. **FTP discontinued** | None | Unstated | CC0 | Free |
| **Enamine REAL Database** | enamine.net/compound-collections/real-compounds/real-database | **13.6B** Ro5+Veber-compliant make-on-demand molecules (SMILES/SDF) | Download on request + Enaminestore search | Request | — | Vendor terms | Free files; compounds cost money |
| **Enamine REAL Space** | enamine.net/.../real-space-navigator | **94.5B** molecules from **202,620 in-stock building blocks × 169 validated parallel-synthesis protocols**. Whole space fits in "a few hundred megabytes" as a combinatorial encoding. **3–4 week synthesis, >80% success rate** | infiniSee / FTrees / SpaceLight / SpaceMACS; Pharos-3D, Hyperspace, exaScreen | Vendor | — | Vendor | Tooling paid |
| **ZINC22** | cartblanche22.docking.org | ~37B make-on-demand, tranched by MW/logP **[UNVERIFIED]** | Tranche download + Cartblanche | zinc.docking.org now sits behind a **captcha redirect** — plan for it | — | Free for research | Free |
| **COCONUT 2.0** | coconut.naturalproducts.net | ~695K natural products aggregated from 50+ sources **[UNVERIFIED]** | REST API + bulk | None | — | Open | Free |
| **ChemSpider** | chemspider.com | ~130M structures, RSC **[UNVERIFIED]** | API via RSC developer portal | API key | Tiered | RSC terms | Free tier |
| **CAS Registry / SciFinder / CASREACT** | cas.org | >250M substances, >150M reactions **[UNVERIFIED]**. The commercial gold standard, and the *only* place CAS RNs are authoritative | Subscription UI + CAS Content Collection licensing | Seat licence | — | Proprietary | 5–6 figures USD/yr **[UNVERIFIED]** |
| **Reaxys** | elsevier.com/products/reaxys | "**1B+ chemistry data points**"; substances, reactions, documents, bioactivity, from journals + **105 global patent offices**. Offers **API, MCP server, and flat-file** as a *separate* licence line | Subscription | Seat/API licence | — | Proprietary | Quoted |
| **PDBbind / PDBbind+** | pdbbind.org.cn / pdbbind-plus.org.cn | Protein–ligand binding affinities mapped to PDB entries; ~23K complexes **[UNVERIFIED]** | Registered download | Account | — | Academic free / commercial tier | Mixed |

**Highest-value first builds:** ChEMBL SQLite dump (one download → full relational bioactivity graph, immediately joinable); PubChem FTP Compound + the `Other/` patent-chemistry links; SureChEMBL bulk (this is the cheapest route to "what chemistry is in patents"); PDB rsync. Skip DrugBank until you have budget — ChEMBL + FDA sources cover 80% of it commercially-cleanly.

---

## 2. REACTIONS + SYNTHESIS RECIPES

This is the family that matters most to the pivot. Point (2) of the DeepRealm thesis — *generate synthesis recipes and protocols* — lives or dies on reaction-procedure text, not on structures.

| Source | URL | Contents / scale | Access | Licence | Cost |
|---|---|---|---|---|---|
| **USPTO reaction corpus (Daniel Lowe)** | figshare.com — "Chemical reactions from US patents (1976–Sep2016)" | ~1.8M–3.3M reactions text-mined from USPTO grants + applications, with **paragraph-level experimental procedure text**, in CML and reaction-SMILES | Bulk download | CC0 / public domain **[UNVERIFIED for the exact deposit]** | Free |
| **Open Reaction Database (ORD)** | open-reaction-database.org; github.com/open-reaction-database/ord-data | Structured reaction records: reactants, conditions, workups, outcomes, yields. Now stored as **Parquet, one serialised Protobuf message per row** (migrated off `.pb.gz`); Git-LFS reads redirect to a **Hugging Face mirror**. The USPTO-grants dataset alone is **1.8M reactions in 1.1 GB** | Bulk (HF/GitHub) + `ord-schema` Python | **Data CC-BY-SA-4.0**, code Apache-2.0 | Free |
| **Pistachio (NextMove Software)** | nextmovesoftware.com/pistachio.html | "**over 21 million** chemical reactions extracted from US & EPO patents", version **2026-06-30 (2026Q2)**. Mined with LeadMine, ChemicalTagger, Praline, Indigo atom-mapping. Ships as **JSON with full reaction detail + a denormalised PostgreSQL-ready table** | Commercial licence (info@nextmovesoftware.com) | Proprietary | Quoted — commonly the industry default for retrosynthesis training data |
| **ORDerly** | github.com / HF | Cleaned, ML-ready derivative of ORD + USPTO with consistent atom mapping and condition normalisation | Bulk | Open | Free |
| **Reaxys reactions** | reaxys.com | Largest curated reaction set with conditions/yields; the flat-file/API licence is the only way to get it into a pipeline | Paid API/flat file | Proprietary | Quoted |
| **CASREACT** | cas.org | Reaction records inside SciFinder | Subscription | Proprietary | Quoted |
| **Patent full text (raw)** | data.uspto.gov bulk; EPO; WIPO | The *source* of all the above. Full-text grants and applications contain the literal "To a solution of X in Y at 0 °C…" paragraphs | Bulk XML | Public domain (US) | Free |

**Highest-value first builds:** ORD Parquet from Hugging Face (structured, schema'd, free) → Lowe USPTO corpus (free, huge, has raw procedure prose) → then a **your-own text-mining harvester over USPTO/EPO bulk full-text XML**, because that is the only way to get *fresh* procedures without paying NextMove or Elsevier. Budget for Pistachio only once you can prove your own extractor is materially worse.

**Note the strategic gap:** there is *no* open equivalent of Pistachio maintained past 2016 for US+EP at scale. Building "ORD-for-2017-2026" from USPTO/EPO bulk XML is a defensible, publishable moat asset and is squarely in DeepRealm's stated capability set.

---

## 3. MATERIALS

| Source | URL | Scale | Access | Licence | Cost |
|---|---|---|---|---|---|
| **Materials Project** (v2026.04.13) | next-gen.materialsproject.org; docs.materialsproject.org | Inorganic crystals + band structures, DOS, elasticity, piezo, dielectric, phonons, XAS, EOS, battery electrodes, MPContribs. **Core data now backed by Delta tables on S3** with local `MPDatasets` + Arrow integration. Includes **117k GNoME materials** | `mp-api` Python client; S3/Delta bulk; MPContribs | Mostly CC BY 4.0 **[UNVERIFIED for every collection]**; **GNoME subset is BY-NC and requires explicit acceptance** | Free, API key |
| **NOMAD** | nomad-lab.eu | **19,425,275 entries / 4,346,100 materials / 129.3 TB** — by far the largest raw-calculation archive | API + OPTIMADE + bulk | **CC-BY-4.0 across the board** | Free |
| **OQMD** | oqmd.org | **1,407,395 materials** with DFT properties | REST + **OPTIMADE**; SQL dump | CC BY 4.0 | Free |
| **AFLOW** | aflowlib.org | ~3.5M compounds, ~700M+ properties **[UNVERIFIED]** | REST + AFLUX search API + OPTIMADE | Open, cite | Free |
| **NIST JARVIS** | jarvis.nist.gov | **JARVIS-DFT 77,096 materials** ("80000+", millions of properties, OptB88vdW + TBmBJ); **JARVIS-FF 2,538**; **JARVIS-ML 1,429,605 predictions**; **JARVIS-Leaderboard >300 benchmarks / 9M data points** | `jarvis-tools` PyPI, JARVIS-OPTIMADE API, Figshare | US Govt / NIST — effectively public domain **[UNVERIFIED]** | Free (registration) |
| **Crystallography Open Database** | crystallography.net/cod | **534,914 entries** | rsync, full SQL/CIF dump, REST | **CC0** | Free |
| **ICSD** (FIZ Karlsruhe) | icsd.products.fiz-karlsruhe.de | ~300K curated inorganic crystal structures **[UNVERIFIED]** — the authoritative experimental set | Subscription; API in some tiers | Proprietary | €thousands/yr **[UNVERIFIED]** |
| **CSD** (CCDC) | ccdc.cam.ac.uk | ~1.3M small-molecule organic/metal-organic crystal structures **[UNVERIFIED]**. **CSD Python API** is excellent | CSD-System licence; free *Access Structures* for single-entry lookup | Proprietary; academic discount | Quoted |
| **Alexandria** | alexandria.icams.rub.de | DFT-relaxed inorganic crystals across **PBE, PBEsol, SCAN and MatPES geometries**, plus convex hulls, phonons, benchmarks, and the generative models trained on them. Unreleased data available on direct request | Download + OPTIMADE **[UNVERIFIED]** | See About page | Free |
| **OMat24** (Meta FAIR) | huggingface.co/datasets/fairchem/OMAT24 | **~101.8M training + 1.025M validation structures**; non-equilibrium single points + relaxations; labels = total energy (eV), forces (eV/Å), stress (eV/Å³). ASE-DB-compatible **LMDB**; subsets 3.9–21.3 GB. Matbench-Discovery-compatible splits | HF download; `fairchem` `AseDBDataset` | **CC BY 4.0** | Free |
| **Open Catalyst OC20 / OC22** | fair-chem.github.io | ~1.3M relaxations / ~265M single points (OC20); OC22 adds oxides **[UNVERIFIED]** | HF / S3 | CC BY 4.0 **[UNVERIFIED]** | Free |
| **MPtrj / MatPES** | MPContribs; matpes.ai | MPtrj = MP relaxation trajectories (parquet bulk on MPContribs); MatPES = PBE + r2SCAN potential-energy surfaces **[UNVERIFIED]** | Download | Open | Free |
| **MatBench / Matbench Discovery** | matbench.materialsproject.org | Benchmark tasks, **312 to ~132,000 entries** per task | Python | Open | Free |
| **OPTIMADE** | optimade.org | The *federation layer*: one query grammar across MP, OQMD, AFLOW, COD, NOMAD, JARVIS, Alexandria and ~30 more | Open API | Open | Free |

**Highest-value first builds:** COD (CC0, small, instant) → OQMD + NOMAD via **OPTIMADE** (one harvester, many providers — this is the single highest leverage engineering decision in this family) → Materials Project via `mp-api`/S3 Delta **with GNoME excluded by licence filter** → OMat24 if you are training an interatomic potential.

---

## 4. PATENTS → COMPANY R&D

**Critical 2025–26 operational change: PatentsView has been folded into the USPTO Open Data Portal at `data.uspto.gov`.** `patentsview.org/apis/*` now 301-redirects to `data.uspto.gov/support/transition-guide/patentsview`, and **`search.patentsview.org` no longer resolves in DNS.** Any harvester written against the old PatentsView Search API must be repointed. Treat this as the first thing to verify before writing code.

| Source | URL | Contents | Access | Cost |
|---|---|---|---|---|
| **USPTO Open Data Portal (ODP)** | data.uspto.gov | Patent file wrapper, bulk grant/application full text XML, assignments, PTAB, search API. Successor to PatentsView + PEDS + Bulk Data Storage System | API (key required) + bulk | Free |
| **USPTO bulk full text** | data.uspto.gov/bulkdata | Weekly grant and application XML back to 1976 — the raw material for reaction mining and for R&D-direction signals | Bulk HTTPS | Free |
| **EPO OPS v3.2** | developers.epo.org / epo.org | Bibliographic, abstracts, full text, **INPADOC family**, **legal status**, images | OAuth2; free weekly data allowance (~4 GB/wk) then paid tiers **[UNVERIFIED]** | Free tier + paid |
| **Espacenet** | worldwide.espacenet.com | 150M+ documents, UI + classification browsing | Scrape (rate-limited, ToS-constrained) or use OPS instead | Free |
| **PATSTAT Global** | epo.org / data.epo.org | The academic/analyst standard: normalised bibliographic + citation + family + applicant tables for ~100M+ families | Subscription (online + bulk DB) | ~€5k/yr **[UNVERIFIED]** |
| **Google Patents Public Datasets (BigQuery)** | console.cloud.google.com — `patents-public-data` | `patents.publications`, CPC, citations, **Google Patents Research** (embeddings, top terms), plus **`patents-public-data.uspto_oce_*`** enrichments. Best tool on earth for "which companies are patenting in <CPC class> and when" | BigQuery SQL | Free 1 TB query/month, then ~$6.25/TB **[UNVERIFIED]** |
| **Lens.org** | lens.org | 150M+ patent records + 270M+ scholarly works, linked. PatCite, patent-to-paper linkage | Web free; **Lens API is paid/gated** | Free UI; API quoted **[UNVERIFIED]** |
| **WIPO PATENTSCOPE** | patentscope.wipo.int | PCT applications + 80+ national collections | UI + limited bulk | Free |
| **Indian Patent Office (InPASS)** | iprsearch.ipindia.gov.in/publicsearch | Published applications, grants, e-register status. Searchable by applicant, inventor, IPC, PCT numbers, full specification text. **No API, no bulk download — form-POST scrape only** | Scrape | Free |

**How to map patents → company R&D (the actual method):**
1. Normalise assignee strings → legal entity. Chain: raw assignee → cleaned string → **GLEIF LEI** / **SEC CIK** / **India CIN**. Assignee normalisation is the hard part; USPTO ODP disambiguated assignee tables and Google Patents' `assignee_harmonized` field do most of the work.
2. Roll up by **CPC subclass** — for this domain: `C07` (organic chem), `C08` (polymers), `C09` (dyes/adhesives/coatings), `C01` (inorganic), `B01J` (catalysts), `H01M` (batteries), `C25B` (electrolysis/electrolysers), `A61K` (pharma preparations), `C12N/C12P` (biotech), `C40B` (combinatorial), `G16C` (computational chemistry/materials informatics — **this is where your competitors file**).
3. Time-series the **priority date** (not publication date) to get a 12–24-month-leading indicator of R&D direction; publication lags filing by 18 months.
4. Cross the **continuation/divisional families** to spot which programmes a company is *doubling down* on — a large family with many continuations is a commercially serious asset, a lone unrenewed grant is not.
5. Join **patent → paper** via Lens or OpenAlex to get the named scientists, then join to your existing 400–500K researcher table. This is where your prior pipeline becomes a compounding advantage rather than a sunk cost.

---

## 5. COMPANY + FINANCIAL

| Source | URL | Contents | Access | Rate limit | Cost |
|---|---|---|---|---|---|
| **SEC EDGAR** | sec.gov; **data.sec.gov** | `/submissions/CIK##########.json`; `/api/xbrl/companyconcept/`; `/api/xbrl/companyfacts/`; `/api/xbrl/frames/`. Full-text search (efts.sec.gov). Form D for private raises | **No auth, no API key.** Bulk `companyfacts.zip` + `submissions.zip` refreshed nightly ~03:00 ET | **10 requests/second**, and a `User-Agent: Company Name admin@domain.com` header is **required** | Free |
| **EDGAR full-text search** | efts.sec.gov/LATEST/search-index?q=... | Search inside filings — e.g. every 10-K mentioning "green hydrogen electrolyser" | JSON API | Same 10 rps | Free |
| **EU Industrial R&D Investment Scoreboard** | iri.jrc.ec.europa.eu (redirects into knowledge4policy.ec.europa.eu) | Top ~2,000 global R&D spenders with **absolute R&D €, R&D intensity, sector, country** — the single best free source for "what is this chemical company's R&D actually worth". Downloadable Excel | Bulk XLSX | — | Free |
| **GLEIF LEI Golden Copy** | gleif.org | **Level 1 (LEI-CDF 3.1)** = who is who; **Level 2 (RR-CDF 2.1)** = who owns whom; plus reporting exceptions. **Three full sets published daily**, with delta files at 8h / 24h / 7d / 31d. Also RDF via data.world | Bulk download + GLEIF API | — | Free (CC0-style) |
| **OpenCorporates** | opencorporates.com | ~200M+ companies across 140+ jurisdictions **[UNVERIFIED]**, incl. India | API, tiered/paid; ODbL on much of the data | Tiered | Free tier + paid |
| **Wikidata** | query.wikidata.org | Company ↔ LEI ↔ ISIN ↔ CIK ↔ stock exchange ↔ subsidiary graph; also chemical entities (P231 CAS, P662 PubChem CID). SPARQL endpoint | SPARQL + dumps | 60 s query timeout | Free (CC0) |
| **India MCA21** | mca.gov.in | CIN, registered address, directors (DIN), charges, annual returns (MGT-7), financials (AOC-4). **Per-document paid downloads; no API** | Scrape + pay-per-doc | — | ₹100–₹300/doc **[UNVERIFIED]** |
| **BSE / NSE corporate filings** | bseindia.com; nseindia.com | Annual reports (PDF), quarterly results, shareholding patterns, board meeting outcomes, corporate announcements — for Indian chemical/pharma majors | Scrape; NSE requires cookie/session priming and blocks naive clients | Aggressive bot blocking | Free |
| **Screener.in** | screener.in | 10 years of standardised financials for Indian listeds, custom screens, commodity price tracking, document AI. **No public API documented** | Scrape / manual export | — | Free tier + premium |
| **Yahoo Finance / Alpha Vantage / FMP** | — | Market cap, share count, price history for global listeds | `yfinance` (unofficial); Alpha Vantage free 25 req/day; FMP paid | Varies | Free–$50/mo **[UNVERIFIED]** |
| **Annual reports / investor decks** | company IR pages | The **only** place you get segment-level R&D spend, pipeline slides, capex on new plants, and capacity in kTPA | Scrape PDFs | — | Free |

**Highest-value first builds:** SEC XBRL `companyfacts.zip` (one nightly file → `ResearchAndDevelopmentExpense` time series for every US filer, no crawling) → EU R&D Scoreboard XLSX (covers the European and Japanese chemical majors that don't file with SEC) → GLEIF Golden Copy (free entity resolution backbone) → a BSE/NSE annual-report PDF harvester for the Indian set.

---

## 6. TRADE + SUPPLY CHAIN

| Source | URL | Contents | Access | Cost |
|---|---|---|---|---|
| **UN Comtrade Plus** | comtradeplus.un.org; comtradedeveloper.un.org | Bilateral goods trade by **HS 6-digit**, ~200 reporters, back to 1962. HS chapters 28/29 (inorganic/organic chemicals), 30 (pharma), 32 (dyes), 38 (misc chemical), 39 (plastics) | API keys issued through the **Developer Portal**; free product tier requires an explicit subscribe step; premium tier for higher volume | Free tier + premium |
| **USITC DataWeb** | dataweb.usitc.gov | US imports/exports at **HTS 10-digit** — far finer than HS6; includes country, district, customs value, quantity | Free account, web + API | Free |
| **Eurostat Comext / easy-comext** | ec.europa.eu/eurostat | EU trade at CN 8-digit | Bulk + API | Free |
| **India DGFT / ICEGATE** | dgft.gov.in; icegate.gov.in | Indian export-import policy, ITC-HS codes, licence data | Scrape | Free |
| **Volza / Zauba / ExportGenius / Panjiva / ImportGenius / Datamyne** | volza.com; zauba.com | **Shipment-level bills of lading**: exporter, importer, product description, HS code, quantity, unit value, port. This is the closest thing to seeing a competitor's actual supply chain | Paid subscription; Volza returns HTTP 403 to naive fetchers — expect anti-bot | ~$1k–$10k+/yr **[UNVERIFIED]** |
| **HS/ITC-HS taxonomy** | wcoomd.org; WITS | The code taxonomy itself — required to make any of the above joinable | Bulk | Free |

**Why this matters for the pivot:** shipment-level data is how you answer "if we design this catalyst, can anyone actually source the precursor, at what price, from whom, at what volume?" A candidate whose key precursor has three suppliers and 40 tonnes/yr of global trade is not a candidate — it is a research project. Wiring **HS-code trade volume → precursor availability score** into the candidate ranker is a genuinely differentiated feature.

**Highest-value first build:** UN Comtrade for HS 28/29/38 (free, global, sufficient for feasibility scoring), plus USITC DataWeb for the 10-digit detail. Defer paid shipment data until a customer needs supplier-level answers.

---

## 7. REGULATORY

| Source | URL | Contents | Access | Cost |
|---|---|---|---|---|
| **ECHA / ECHA CHEM** | echa.europa.eu; chem.echa.europa.eu | REACH registered substances + dossiers, C&L Inventory, SVHC candidate list, Annex XIV/XVII restrictions, biocides, PACT. ECHA CHEM replaced the old dissemination portal | Web + downloads; **echa.europa.eu returns 403 to plain fetchers** — needs a real browser UA | Free |
| **eChemPortal (OECD)** | echemportal.org | Federated search across ECHA, EPA, Japan, Canada dossiers | Web; limited programmatic | Free |
| **EPA CompTox Chemicals Dashboard (DSSTox)** | comptox.epa.gov/dashboard | **1,376,722 chemicals** (v2.8.0, updated Oct 2025). DTXSID identifiers, experimental + predicted physchem, ToxCast/Tox21 bioactivity, exposure predictions | Web + **CTX APIs** (key by request to ccte_api@epa.gov) + bulk downloads on the EPA FTP | Free |
| **openFDA** | open.fda.gov | Drug labels (SPL), NDC, adverse events (FAERS), enforcement/recalls, Drugs@FDA, device and food endpoints. Elasticsearch-backed JSON | **240 req/min + 1,000/day per IP without a key; 240 req/min + 120,000/day with a free key.** Bulk JSON downloads per endpoint | Free |
| **Drugs@FDA / Orange Book / Purple Book** | fda.gov | Approvals, patent + exclusivity listings (Orange Book), biologics + biosimilars (Purple Book), **DMF list** (who files drug master files = who actually makes the API) | Bulk CSV/ZIP | Free |
| **ClinicalTrials.gov API v2** | clinicaltrials.gov/api/v2/studies | **602,345 studies** as of 2026-09-11. Full protocol modules, sponsors, interventions, outcomes, results | Open REST, no key, `countTotal=true`, paging | Free |
| **EU CTIS / EudraCT** | euclinicaltrials.eu; clinicaltrialsregister.eu | EU clinical trials; CTIS superseded EudraCT | Web + partial bulk | Free |
| **CDSCO (India)** | cdsco.gov.in | Indian drug approvals, clinical trial permissions, manufacturing licences, banned drugs | Scrape (PDF-heavy, no API) | Free |
| **EU CosIng / GRAS / FCN** | ec.europa.eu; fda.gov | Cosmetic ingredient inventory; food-contact and GRAS substances — the *formulation* regulatory surface | Bulk/scrape | Free |

**Why this is under-rated:** the DMF list plus the Orange Book plus Drugs@FDA together tell you, for any drug substance, *who is legally set up to manufacture it and where*. That is direct input to "generate a route someone can actually execute." Similarly, ECHA REACH registration volumes tell you the tonnage band a substance is registered at in the EU — a free, hard signal on industrial scale.

**Highest-value first builds:** ClinicalTrials.gov v2 full harvest (open, no key, clean JSON, 602K records — a weekend build); openFDA with a key; EPA CTX API for DTXSID crosswalk + physchem; ECHA scrape last (hardest, most anti-bot).

---

## 8. PEOPLE + RESEARCH  *(you already own this layer — extend, don't rebuild)*

| Source | Scale / limits | Notes |
|---|---|---|
| **OpenAlex** | **42,236,244 works** carry the Chemistry concept (`C185592680`) as of 2026-09-11. Full **S3 snapshot** at `s3://openalex` — now laid out as `data/jsonl/<entity>/manifest.json`, **release notes last written 2026-06-27** | The API response now includes a **`cost_usd` field (0.0001 on a trivial query)** — metering exists, so confirm the current free-tier ceiling before a full crawl. Polite pool via `mailto=`. Free bulk snapshot remains the right ingest path |
| **Crossref** | **186,464,145 records** as of 2026-09-11 | Free REST, polite pool via `mailto`; full metadata dumps available |
| **PubMed / NCBI E-utilities** | **3 req/s without an API key, 10 req/s with one** (higher on request). `tool=` and `email=` params required; register at eutils@ncbi.nlm.nih.gov | For anything bulk, NCBI explicitly tells you to take the **PubMed baseline FTP** instead of the API |
| **Semantic Scholar** | Academic Graph API + Recommendations API + **Datasets API** (bulk snapshots) | Free key by request; unkeyed traffic is heavily throttled |
| **ORCID** | Public API (`/read-public` scope) via a registered public client; **annual ORCID Public Data File** | Public API free to anyone; data file for record-level bulk |
| **arXiv / ChemRxiv** | arXiv API + full-text bulk on S3 (requester-pays); ChemRxiv REST | Preprints lead journals by 6–12 months — best early R&D-direction signal |
| **Conference rosters** | ACS national meetings, AIChE, MRS, APS March Meeting, Gordon Research Conferences | Abstract books/programmes are scrapable HTML/PDF; **who speaks in which symposium is a precise map of who works on what**, and GRC attendee lists reveal pre-publication direction |
| **LinkedIn public** | — | High signal on team composition, but **scraping is against ToS and actively litigated** — treat as manual-research-only, never as a pipeline |

---

## 9. PRICE + MARKET — what is genuinely free vs paywalled

**Blunt answer: real chemical price assessments are paywalled, without exception.** ICIS, S&P Global Platts, Argus Media and Tecnon OrbiChem all sell subscription price assessments; none publish a free API, and their headline numbers are contractually non-redistributable. Assume **five-figure USD annual** per commodity-suite seat **[UNVERIFIED]**.

| Source | What's free | What's paid |
|---|---|---|
| **ICIS** | Occasional headline news, methodology docs | Price assessments, supply/demand databases, plant capacity database |
| **S&P Global Platts / Argus / Tecnon OrbiChem** | Press releases | Everything |
| **ChemAnalyst** | Free-to-view **price-trend pages for 400+ chemical and petrochemical products** (feedstocks, bulk, elastomers, polymers, specialties, pharma APIs, metals) — directional, often chart-only, no pricing page published | Full data + reports |
| **Echemi / Molbase / Made-in-China / IndiaMART / TradeIndia** | Vendor-quoted spot listings, scrapable | — |
| **UN Comtrade / USITC / Eurostat** | **Unit value = customs value ÷ quantity is a free, defensible price proxy** at HS6/HTS10 granularity, monthly, global | Premium tiers only for volume |
| **Government tenders** | Awarded prices for reagents and equipment (see §10) | — |
| **Company annual reports** | Realisation per tonne, segment revenue ÷ volume | — |

**Recommended free stack:** UN Comtrade/USITC unit values as the backbone + Echemi/IndiaMART scraped listings for spot sanity-checks + tender award prices for lab-scale reagent costs. This gets you within a defensible band for feasibility scoring without paying ICIS.

---

## 10. JOBS, TENDERS AND GRANTS AS R&D SIGNALS

| Source | URL | Signal | Access |
|---|---|---|---|
| **NIH RePORTER API v2** | api.reporter.nih.gov | Every NIH + partner federal award: PI, institution, abstract, funding, FY. Publications endpoint links awards → PMIDs (**from 2011-01-01**) | No API key. **~1 req/s advised**; projects offset max 14,999, publications offset max 9,999, limit max 500/request. Free |
| **SBIR.gov** | sbir.gov/api | `/api/awards`, `/api/company`, `/api/solicitation` — US small-business R&D awards, i.e. **exactly the startups in your competitive set**. 100 rows default, max 400, offset paging, JSON/XML | No key. **Flagged as "undergoing maintenance"** — verify before building. Free |
| **CORDIS** | cordis.europa.eu | Horizon Europe / H2020 projects, participants, deliverables, reported results — CSV/XML/JSON bulk under EU open-data terms | Free |
| **NSF Award Search API** | api.nsf.gov | US materials/chemistry basic-research direction | Free |
| **DST / SERB / BIRAC / CSIR (India)** | dst.gov.in; birac.nic.in | Indian public R&D funding direction; BIRAC specifically funds biotech/deep-tech startups. PDF-heavy, scrape | Free |
| **GeM (India)** | gem.gov.in | India's public procurement marketplace: **10,677 product categories, 349 service categories, cumulative order value ₹20,44,280 crore (~$232B)**. Includes lab reagents, instruments, consumables — award data reveals real institutional purchase prices and who supplies government labs | Integration Toolkit; bid dashboards. Free |
| **TED (EU) / data.europa.eu** | ted.europa.eu | EU public tenders incl. research equipment and chemical supply contracts; open bulk via data.europa.eu | Free |
| **SAM.gov** | sam.gov | US federal contract opportunities + awards (national labs buying instruments/services) — API with a free key | Free |
| **Job postings** | company careers pages, Naukri, LinkedIn Jobs, Indeed | The **fastest** R&D-direction signal that exists. A chemical major posting 12 electrochemistry PhDs in one quarter has committed to a programme 18 months before the first patent publishes. Scrape company career sites directly (cleanest legally); aggregators have hostile ToS | Free/grey |

---

## RANKED BUILD ORDER — 15 CONCRETE HARVESTERS

Ranked by (value to the pivot) ÷ (effort + legal risk). Each is a discrete, testable module.

| # | Harvester | Source & mode | Why now | Effort |
|---|---|---|---|---|
| 1 | **`chembl_bulk`** | Download ChEMBL 37 SQLite (5.4 GB), load, expose | 24.5M activities + 2.9M compounds + 18.5K targets in one file. Zero rate limiting. Instant chemical backbone | 1 day |
| 2 | **`identifier_crosswalk`** | PubChem FTP + EPA CTX (DTXSID) + ChEMBL + UNII + Wikidata SPARQL | Nothing else joins without it. Build it second, never later | 3–5 days |
| 3 | **`ord_reactions`** | ORD Parquet from Hugging Face + `ord-schema` | Structured reactions **with conditions and yields** — the literal raw material for recipe generation. CC-BY-SA | 2 days |
| 4 | **`uspto_procedure_miner`** | USPTO bulk full-text XML (data.uspto.gov) → experimental-paragraph extraction | The moat. Free, fresh past 2016 where Lowe stops, and the only open path to Pistachio-class data | 3–4 weeks |
| 5 | **`clinicaltrials_v2`** | `clinicaltrials.gov/api/v2/studies`, `countTotal=true` | 602,345 studies, no key, clean JSON. Maps sponsors → indications → molecules | 2 days |
| 6 | **`sec_xbrl_rnd`** | Nightly `companyfacts.zip` + `submissions.zip`; 10 rps, UA header | R&D spend time series for every US filer, zero crawling | 2 days |
| 7 | **`optimade_materials`** | One OPTIMADE client → COD, OQMD, NOMAD, MP, AFLOW, JARVIS, Alexandria | One harvester, seven+ databases, ~25M+ entries. Best leverage in the atlas | 1 week |
| 8 | **`patent_assignee_graph`** | Google Patents BigQuery + USPTO ODP; roll up by CPC (C07/C08/B01J/H01M/C25B/A61K/G16C) and priority date | Turns patents into a company-R&D-direction map. BigQuery avoids all crawling | 1–2 weeks |
| 9 | **`surechembl_patent_chem`** | EBI FTP `SureChEMBL/bulk_data/` (updated 2026-09-08) | Patent↔structure links, free, near-daily. Complements #8 | 3 days |
| 10 | **`comtrade_hs_trade`** | UN Comtrade API (dev-portal key) for HS 28/29/30/32/38/39 + USITC HTS-10 | Precursor availability + free unit-value price proxy → feeds the feasibility scorer | 1 week |
| 11 | **`regulatory_substance`** | openFDA (keyed: 240/min, 120K/day) + Orange/Purple Book + DMF list + EPA CompTox (1.38M chemicals) | Who may legally make what, where. Turns a route into a *manufacturable* route | 1–2 weeks |
| 12 | **`entity_resolver`** | GLEIF Golden Copy (3× daily) + SEC CIK + Wikidata + MCA CIN | The company-side twin of #2. Everything in §4–§6 joins through it | 1 week |
| 13 | **`grants_and_tenders`** | NIH RePORTER v2 (1 rps, offset≤14,999) + CORDIS bulk + SBIR.gov + GeM + SAM.gov | Leading indicator of R&D direction, 1–3 years ahead of patents | 1 week |
| 14 | **`india_corporate`** | BSE/NSE filings + annual-report PDFs + Screener.in + DGFT ITC-HS | The home-market layer; nobody else is building it well. Expect anti-bot on NSE | 2 weeks |
| 15 | **`hiring_signal`** | Company career-page scrapers for the ~150 named chemical/pharma/materials majors | Cheapest, fastest R&D-direction signal; scrape first-party sites only, never LinkedIn | 1–2 weeks |

**Deliberately deferred:** DrugBank (CC BY-NC — blocked commercially until licensed), GNoME subset of MP (CC BY-NC), Pistachio/Reaxys/CAS (paid; revisit only after #4 proves inadequate), Volza/Panjiva shipment data (paid; only on customer demand), ICIS/Platts/Argus (paid; the Comtrade unit-value proxy carries you for now).

---

## ENGINEERING NOTES CARRIED OVER FROM THE OPENALEX PIPELINE

- **Rate-limit budgets to encode as config, not code:** SEC 10 rps + mandatory UA; NCBI 3 rps → 10 rps with key; openFDA 240/min and 1,000/day → 120,000/day with key; NIH RePORTER 1 rps with offset caps at 14,999/9,999; PubChem ~5 rps / 400 per min **[UNVERIFIED — probe headers]**.
- **Anti-bot reality check:** `echa.europa.eu`, `volza.com`, `next-gen.materialsproject.org` and `opencorporates.com` all returned **HTTP 403** to plain programmatic fetches during this survey; `zinc.docking.org` redirects to a **captcha**; `nseindia.com` timed out. Budget a headless-browser fallback tier for exactly these, and respect robots.txt on all of them.
- **Dead endpoints to avoid:** `search.patentsview.org` (DNS gone), `patentsview.org/apis/*` (301 → data.uspto.gov), RCSB **FTP** (discontinued; use rsync/HTTPS), `docs.materialsproject.org/downloading-data/using-the-api/api-keys` (404 — use `llms-full.txt`).
- **Snapshot-first:** ChEMBL, PubChem, ORD, OpenAlex, SEC, GLEIF, CORDIS and OMat24 all ship dumps. Only ClinicalTrials.gov, Comtrade, RePORTER, openFDA and the patent APIs genuinely need crawlers.
- **Delta strategy:** GLEIF ships 8h/24h/7d/31d deltas; SEC refreshes nightly at 03:00 ET; SureChEMBL writes to `bulk_data/` roughly daily; OpenAlex publishes dated snapshots. Store `source_version` + `fetched_at` on every row so you can replay.

---

## SOURCES

- PubChem FTP README — https://ftp.ncbi.nlm.nih.gov/pubchem/README
- PubChem programmatic access — https://pubchem.ncbi.nlm.nih.gov/docs/programmatic-access
- ChEMBL 37 release notes / FTP — https://ftp.ebi.ac.uk/pub/databases/chembl/ChEMBLdb/latest/
- SureChEMBL bulk data — https://ftp.ebi.ac.uk/pub/databases/chembl/SureChEMBL/bulk_data/
- DrugBank releases — https://go.drugbank.com/releases/latest
- BindingDB — https://www.bindingdb.org/rwd/bind/index.jsp
- RCSB PDB file download services — https://www.rcsb.org/docs/programmatic-access/file-download-services
- RCSB holdings API — https://data.rcsb.org/rest/v1/holdings/current/entry_ids
- Enamine REAL Database — https://enamine.net/compound-collections/real-compounds/real-database
- Enamine REAL Space — https://enamine.net/compound-collections/real-compounds/real-space-navigator
- Open Reaction Database data repo — https://github.com/open-reaction-database/ord-data
- ORD docs — https://docs.open-reaction-database.org/en/latest/
- NextMove Pistachio — https://www.nextmovesoftware.com/pistachio.html
- Reaxys — https://www.elsevier.com/products/reaxys
- Materials Project docs (llms-full) — https://docs.materialsproject.org/llms-full.txt
- NOMAD — https://nomad-lab.eu/nomad-lab/
- OQMD — https://oqmd.org/
- NIST JARVIS — https://jarvis.nist.gov/
- Crystallography Open Database — https://www.crystallography.net/cod/
- Alexandria — https://alexandria.icams.rub.de/
- OMat24 — https://huggingface.co/datasets/fairchem/OMAT24
- CCDC CSD — https://www.ccdc.cam.ac.uk/solutions/software/csd/
- USPTO PatentsView transition guide — https://data.uspto.gov/support/transition-guide/patentsview
- Indian Patent Office InPASS — https://iprsearch.ipindia.gov.in/publicsearch
- SEC EDGAR APIs — https://www.sec.gov/search-filings/edgar-application-programming-interfaces
- SEC webmaster FAQ (10 rps, User-Agent) — https://www.sec.gov/os/webmaster-faq
- GLEIF Golden Copy — https://gleif.org/en/lei-data/gleif-golden-copy/download-the-golden-copy
- UN Comtrade API keys — https://uncomtrade.org/docs/api-subscription-keys/
- EPA CompTox Chemicals Dashboard — https://comptox.epa.gov/dashboard/
- openFDA authentication & rate limits — https://open.fda.gov/apis/authentication/
- openFDA APIs — https://open.fda.gov/apis/
- ClinicalTrials.gov API v2 — https://clinicaltrials.gov/api/v2/studies
- Crossref API — https://api.crossref.org/works
- OpenAlex API — https://api.openalex.org/works
- OpenAlex S3 snapshot — https://openalex.s3.amazonaws.com/
- NCBI E-utilities guidelines — https://www.ncbi.nlm.nih.gov/books/NBK25497/
- ORCID integration guide — https://info.orcid.org/documentation/integration-guide/getting-started-with-your-orcid-integration/
- NIH RePORTER API — https://api.reporter.nih.gov/
- SBIR.gov API — https://www.sbir.gov/api
- GeM India — https://gem.gov.in/
- ChemAnalyst pricing pages — https://www.chemanalyst.com/Pricing/pricingoverview
- Lowe USPTO reactions (Figshare) — https://figshare.com/articles/dataset/Chemical_reactions_from_US_patents_1976-Sep2016_/5104873
