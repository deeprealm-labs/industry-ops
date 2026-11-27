# 02 — PIPELINE ARCHITECTURE

**Build plan for the DeepRealm industry-intelligence pipelines**
Target repo: `/home/mk/deeprealm/industry-ops`
Predecessor: `/home/mk/deeprealm/operations` — 3,019 LOC, 10 source adapters, 85 tests green, one production run on 2026-06-04 producing 269,774 rows.
As-of 2026-09-11. Engineer-facing. One full-time engineer, 22 working days/month, unless stated.

---

## 0. What we inherit, and what we fix

`operations/pipeline` is a working five-stage file-staged pipeline — `fetch → enrich → score → quality → export` — with a `BaseSource` ABC, a per-source limiter, ORCID-first dedup, an additive 0–100 score, and a Vue 3 + sql.js dashboard that queries an exported SQLite in the browser with no backend. It moved 319,538 raw records through enrich+score+quality+export in **19.8 seconds**. The skeleton is right and gets ported.

**Port verbatim — five things**

1. `sources/base.py`, the `BaseSource` ABC. Rename `fetch_by_topic → fetch_facet` and it is entity-neutral.
2. The **file-staged contract** with `--skip-fetch`. Re-scoring a frozen corpus in 20 s instead of re-fetching for 70 minutes is the best ergonomic property of the old pipeline. Keep it as `make resolve score verify export`.
3. `verify.py` — 650 LOC, 11 checks, three severity levels, A–F grade, JSON report, non-zero exit on D/F. It is the best-engineered module in `operations` and **`run.py` never imports it** (verified: `grep -n verify pipeline/run.py` returns nothing). Wire it in on day 5.
4. **Raw-directory-as-accumulator** — sources land asynchronously, resolution reconciles later.
5. The sql.js dashboard shape: one SQLite file over HTTP, queried in-browser.

**Fix before porting — seven named bugs, each verified in the source today**

| # | Bug in `operations` | Fix here |
|---|---|---|
| 1 | `cross_reference()` (`enrichment.py:79-93`) stamps an ORCID onto every ORCID-less record sharing a lowercased name, and runs *before* `deduplicate()`. Corroborated downstream: "the OpenAlex record is a conflation of 3+ authors." | Delete the function. Identity propagates only through the scored resolver (§3), never by name equality. **Never merge two records carrying different values of the same authoritative scheme.** |
| 2 | `openalex.py:62-65` catches `HTTPError`, sleeps 5 s and `continue`s — without advancing the cursor and without an attempt counter. A persistent 5xx never terminates. | Retry budget in `pipeline/http.py`: max 5 attempts/page, exponential backoff + jitter, `Retry-After` honoured, then raise and checkpoint. |
| 3 | Dead scoring component: `last_publication_year` is hard-coded `None` at `openalex.py:174`, so the documented 20-pt Recency term is inert for 94.9% of rows. Max observed score 88; nothing reached 90. | Every scoring component ships a coverage assertion; input <60% populated fails CI. |
| 4 | **No per-fact provenance.** One `fetched_at` per record, identical to within 2.8 s across all 269,774 rows — it records export time, not fetch time. | The `fact` table (§1). Every time-varying number carries value + unit + currency + period + `as_of` + `source_url` + `retrieved_at` + method + confidence. Biggest schema change in the plan. |
| 5 | `email_guess` used a naive substring matcher: `'MIT' in 'Amity'` → 57% of `@mit.edu` guesses wrong; `'NIST' in 'Ministry'` → 66% of `@nist.gov` wrong. **0 of the 22 addresses actually emailed came from it.** | **No inferred value ever occupies a canonical column.** Inferences become rows with `method` + `confidence`, excluded from exports by default. |
| 6 | No checkpointing — `openalex.py:81` writes raw JSON only after an entire topic completes. A 70-minute sweep killed at minute 69 loses everything. | `pipeline/checkpoint.py`: page-level write, `watermark` table, `--resume` on every source. |
| 7 | `rate_limiter.py` is documented as a token bucket but is a single-process fixed-delay spacer: no burst, no jitter, no thread safety, no `Retry-After`, no retry budget. | Real `TokenBucket` (§2), plus a credits ledger for metered APIs. |

**One architectural change: the working store is DuckDB, not SQLite.** ChEMBL alone ships as a 5.4 GB SQLite; the old 148 MB export already had to be downloaded whole into browser WASM. DuckDB gives one file, no server, native Parquet reads (ORD ships Parquet), `ATTACH` for SQLite *and* Postgres, and joins at ChEMBL scale. **SQLite stays the export format** — as pre-aggregated per-view slices under 20 MB, never the warehouse.

---

## 1. The entity model

Fourteen tables, three design rules.

**Rule A — surrogate keys; external identifiers in a side table.** Every entity gets an opaque ULID. All external identifiers (LEI, CIK, CIN, InChIKey, DTXSID, mp-id, FEI, DOCDB) live in one generic `identifier` table. That table *is* the day-one crosswalk; without it you have ten disconnected silos.

**Rule B — attributes that change over time are facts, not columns.** Revenue, R&D spend, market cap, plant capacity, production volume, price/kg, verified CO₂, headcount, utilisation → `fact`, keyed `(entity, metric, period)`, each with its own provenance. *Definitional* attributes (a substance's InChIKey, a site's coordinates) stay as columns.

**Rule C — typed tables for high-volume attribute-rich relationships; one generic `edge` for the rest.** `reaction_component`, `supplier_offer`, `site_product`, `composition` are typed because they carry payload and are queried constantly. Ownership, succession, affiliation, sponsorship go in `edge`.

| Entity | Grain | Primary external keys |
|---|---|---|
| `company` | one legal entity (BASF SE ≠ BASF Corporation; linked by `edge`) | LEI, CIK, CIN, DUNS, ticker, registrable domain |
| `site` | one physical facility | FDA FEI, EPA FRS/TRI, EU ETS installation, GEM plant id, PARIVESH proposal no., geohash |
| `product` | one commercial grade/SKU a company sells | vendor catalog no., NDC, trade name |
| `substance` | one chemical structure | **InChIKey (primary)**, PubChem CID, ChEMBL, DTXSID, UNII, EC; CAS licence-flagged |
| `material` | one crystalline phase | mp-id, COD, OQMD, reduced formula + spacegroup |
| `reaction` | one transformation *instance with conditions* | canonical reaction-SMILES hash, ORD id, (patent, example no.) |
| `patent` | one publication | DOCDB publication no., INPADOC family id |
| `person` | one human | ORCID, OpenAlex — **reuse the existing 269,774-row corpus, do not re-harvest** |
| `supplier_offer` | one *offer*: supplier × substance × pack × purity × price — **not** one molecule | vendor SKU |
| `instrument` | one capability at a site (reactor train, filter-dryer, HPLC, RC1) | none; synthesised |
| `regulatory_record` | one filing/registration/authorisation | DMF, ANDA/NDA, REACH reg no., TSCA status, CEP, GMP cert |
| `trade_flow` | one reporter × partner × HS6 × flow × period | none; composite |
| `program` | one unit of R&D intent: trial, grant, tender, announced capex, patent-family cluster | NCT, NIH project no., CORDIS, GeM bid |

### 1.1 `data/schema/001_core.sql` — the provenance spine

```sql
-- Source registry. Nothing is fetched from a source not registered here.
CREATE TABLE source (
  src_id          VARCHAR PRIMARY KEY,          -- 'chembl_37','sec_xbrl','comtrade'
  display_name    VARCHAR NOT NULL,
  base_url        VARCHAR NOT NULL,
  access_mode     VARCHAR NOT NULL CHECK (access_mode IN ('bulk','api','scrape','headless','manual')),
  auth_kind       VARCHAR NOT NULL CHECK (auth_kind IN ('none','ua_header','api_key','oauth','account')),
  licence_class   VARCHAR NOT NULL CHECK (licence_class IN
                    ('public_domain','permissive_attrib','share_alike','noncommercial','proprietary')),
  redistributable BOOLEAN NOT NULL,             -- may a derived row leave the building?
  rps             DOUBLE,                       -- steady-state requests/sec
  burst           INTEGER,                      -- token-bucket capacity
  daily_cap       BIGINT,
  cadence         VARCHAR,                      -- 'daily','weekly','quarterly','on_demand'
  robots_ok       BOOLEAN NOT NULL DEFAULT TRUE,
  licence_note    VARCHAR
);

-- Content-addressed record of every artefact downloaded. Makes runs replayable.
CREATE TABLE snapshot (
  snapshot_id    VARCHAR PRIMARY KEY,           -- sha256 of the payload
  src_id         VARCHAR NOT NULL REFERENCES source(src_id),
  url            VARCHAR NOT NULL,
  local_path     VARCHAR NOT NULL,
  bytes          BIGINT  NOT NULL,
  retrieved_at   TIMESTAMP NOT NULL,
  source_version VARCHAR,                       -- vendor's own release tag
  http_status    INTEGER,
  etag           VARCHAR
);

-- Resume state. Killing a 12-hour crawl at hour 11 must cost minutes, not hours.
CREATE TABLE watermark (
  src_id     VARCHAR NOT NULL REFERENCES source(src_id),
  facet      VARCHAR NOT NULL,                  -- topic id, HS code, CIK bucket, letter range
  cursor     VARCHAR,                           -- opaque, source-specific
  page_no    INTEGER DEFAULT 0,
  rows_seen  BIGINT  DEFAULT 0,
  last_ok_at TIMESTAMP,
  attempts   INTEGER DEFAULT 0,
  status     VARCHAR DEFAULT 'pending'
             CHECK (status IN ('pending','running','done','failed','exhausted')),
  PRIMARY KEY (src_id, facet)
);

-- Metered APIs: MolPort is 10,000 requests per MONTH. Spend it deliberately.
CREATE TABLE credit_ledger (
  src_id   VARCHAR NOT NULL REFERENCES source(src_id),
  window   VARCHAR NOT NULL,                    -- '2026-09' or '2026-09-11'
  spent    BIGINT  NOT NULL DEFAULT 0,
  cap      BIGINT  NOT NULL,
  PRIMARY KEY (src_id, window)
);
```

### 1.2 `data/schema/002_entities.sql`

Abridged to the load-bearing columns.

```sql
CREATE TABLE company (
  company_id    VARCHAR PRIMARY KEY,
  canonical_id  VARCHAR REFERENCES company(company_id),  -- NULL ⇒ this row IS canonical
  name          VARCHAR NOT NULL,               -- display name, as filed
  name_norm     VARCHAR NOT NULL,               -- §3.1 normalisation, used for scoring
  name_block    VARCHAR NOT NULL,               -- §3.1 blocking key
  country       VARCHAR(2),                     -- ISO 3166-1 alpha-2
  domain        VARCHAR,                        -- registrable domain (eTLD+1)
  entity_kind   VARCHAR CHECK (entity_kind IN
                  ('operating','holding','subsidiary','jv','institute','agency','distributor','supplier')),
  sic VARCHAR, nace VARCHAR, naics VARCHAR,
  is_seed       BOOLEAN DEFAULT FALSE,          -- from data/seed/companies.csv
  resolved_from INTEGER DEFAULT 1,              -- how many source records merged in
  created_at TIMESTAMP, updated_at TIMESTAMP
);
CREATE INDEX ix_company_block ON company(name_block);
CREATE INDEX ix_company_domain ON company(domain);

CREATE TABLE site (
  site_id      VARCHAR PRIMARY KEY,
  operator_id  VARCHAR REFERENCES company(company_id),
  name VARCHAR, country VARCHAR(2), state VARCHAR, city VARCHAR, address VARCHAR,
  lat DOUBLE, lon DOUBLE, geohash6 VARCHAR,     -- ~1.2 km cell; blocking key
  site_kind    VARCHAR CHECK (site_kind IN
                 ('plant','pilot','rnd','kilo_lab','qc_lab','warehouse','mine','refinery')),
  gmp_status   VARCHAR,                         -- 'fda_registered','eu_gmp','none'
  zld          BOOLEAN,                         -- India: zero liquid discharge
  last_inspection_class VARCHAR                 -- 'NAI','VAI','OAI'
);
CREATE INDEX ix_site_geo ON site(geohash6);

CREATE TABLE substance (
  substance_id VARCHAR PRIMARY KEY,
  inchikey     VARCHAR UNIQUE,                  -- 27-char standard InChIKey
  skeleton     VARCHAR,                         -- first 14 chars; groups salts/tautomers/stereo
  parent_id    VARCHAR REFERENCES substance(substance_id),  -- free base / parent
  smiles VARCHAR, formula VARCHAR, mw DOUBLE, pref_name VARCHAR,
  is_pfas      BOOLEAN DEFAULT FALSE,           -- OECD/ECHA SMARTS gate, §4
  control_flags JSON,                           -- {"dea":"listI","ndps":true,"cwc":"sched2"}
  licence_class VARCHAR NOT NULL
);
CREATE INDEX ix_substance_skeleton ON substance(skeleton);

CREATE TABLE product (                          -- what a company actually SELLS
  product_id  VARCHAR PRIMARY KEY,
  seller_id   VARCHAR REFERENCES company(company_id),
  name        VARCHAR NOT NULL,                 -- 'Ti-Pure R-706','Opteon YF'
  grade       VARCHAR,                          -- 'ACS','USP','technical','semiconductor'
  form        VARCHAR,                          -- 'powder','solution','pellet','formulation'
  application VARCHAR,                          -- 'coatings','refrigerant','cathode'
  substance_id VARCHAR REFERENCES substance(substance_id),  -- NULL for true formulations
  is_formulation BOOLEAN DEFAULT FALSE
);

CREATE TABLE composition (                      -- formulation → components, from SDS §3
  product_id   VARCHAR NOT NULL REFERENCES product(product_id),
  substance_id VARCHAR NOT NULL REFERENCES substance(substance_id),
  pct_min DOUBLE, pct_max DOUBLE, role VARCHAR,
  src_id VARCHAR NOT NULL, retrieved_at TIMESTAMP NOT NULL,
  PRIMARY KEY (product_id, substance_id)
);

CREATE TABLE material (
  material_id VARCHAR PRIMARY KEY,
  formula_reduced VARCHAR, spacegroup INTEGER, nsites INTEGER,
  e_above_hull DOUBLE, band_gap DOUBLE,
  is_ordered BOOLEAN,                           -- FALSE ⇒ partial occupancies present
  disorder_flag VARCHAR,                        -- 'ordered','site_shared','solid_solution','unknown'
  licence_class VARCHAR NOT NULL                -- GNoME rows land here as 'noncommercial'
);

CREATE TABLE patent (
  patent_id      VARCHAR PRIMARY KEY,
  pub_number     VARCHAR NOT NULL,              -- DOCDB, e.g. 'US-10683274-B2'
  family_id      VARCHAR,                       -- INPADOC simple family
  title          VARCHAR,
  priority_date  DATE,                          -- lead indicator: 12-24 mo ahead of publication
  pub_date       DATE,
  cpc            VARCHAR[],                     -- C07D, B01J31, H01M4 ...
  jurisdiction   VARCHAR(2),
  licence_class  VARCHAR NOT NULL
);
CREATE INDEX ix_patent_family ON patent(family_id);
CREATE INDEX ix_patent_priority ON patent(priority_date);

CREATE TABLE reaction (
  reaction_id VARCHAR PRIMARY KEY,
  rxn_hash    VARCHAR NOT NULL,                 -- sha1 of canonical reaction SMILES
  rxn_smiles  VARCHAR,
  template_id VARCHAR,                          -- RDChiral-extracted retro template
  temp_c DOUBLE, time_h DOUBLE, pressure_bar DOUBLE, atmosphere VARCHAR,
  scale_g DOUBLE, yield_pct DOUBLE,
  volume_l_per_kg DOUBLE,                       -- volume efficiency: the plant-relevant number
  workup VARCHAR, isolation VARCHAR,
  provenance_kind VARCHAR CHECK (provenance_kind IN ('ord','patent','literature','internal')),
  patent_id VARCHAR REFERENCES patent(patent_id), example_no VARCHAR,
  licence_class VARCHAR NOT NULL
);
CREATE INDEX ix_reaction_hash ON reaction(rxn_hash);
CREATE INDEX ix_reaction_template ON reaction(template_id);

CREATE TABLE reaction_component (
  reaction_id  VARCHAR NOT NULL REFERENCES reaction(reaction_id),
  substance_id VARCHAR NOT NULL REFERENCES substance(substance_id),
  role         VARCHAR NOT NULL CHECK (role IN
                 ('reactant','reagent','solvent','catalyst','ligand','base','acid','product','byproduct')),
  equivalents DOUBLE, mass_g DOUBLE, volume_l DOUBLE, concentration_m DOUBLE,
  is_limiting BOOLEAN DEFAULT FALSE,
  PRIMARY KEY (reaction_id, substance_id, role)
);

CREATE TABLE person (                           -- thin; the researcher corpus is ATTACHed, not copied
  person_id  VARCHAR PRIMARY KEY,
  full_name  VARCHAR NOT NULL,
  name_norm  VARCHAR NOT NULL,
  orcid      VARCHAR,
  openalex_id VARCHAR,                          -- joins to operations' researchers_latest.db
  role_class VARCHAR,                           -- 'process_chem','med_chem','cryst','chem_eng','plant'
  role_conf  DOUBLE
);

CREATE TABLE supplier_offer (                   -- OFFER grain, not molecule grain
  offer_id     VARCHAR PRIMARY KEY,
  supplier_id  VARCHAR REFERENCES company(company_id),
  substance_id VARCHAR NOT NULL REFERENCES substance(substance_id),
  catalog_no   VARCHAR,
  pack_size DOUBLE, pack_unit VARCHAR,
  purity_pct DOUBLE, purity_grade VARCHAR,      -- 'acs','reagent','usp','technical','screening'
  price DOUBLE, currency VARCHAR(3), usd_per_gram DOUBLE,
  stock_qty DOUBLE, stock_verified BOOLEAN,
  lead_days_min INTEGER, lead_days_max INTEGER,
  availability VARCHAR CHECK (availability IN
                 ('in_stock','fast_made','make_on_demand','custom_quote','unavailable')),
  success_prob DOUBLE,                          -- 1.0 in-stock / .85 s-REAL / .75 m-REAL / .65 u-REAL
  ships_to_in  BOOLEAN,                         -- deliverable into India
  landed_inr_per_gram DOUBLE,                   -- after the §4 duty model
  src_id VARCHAR NOT NULL, retrieved_at TIMESTAMP NOT NULL
);
CREATE INDEX ix_offer_substance ON supplier_offer(substance_id, availability);

CREATE TABLE regulatory_record (
  reg_id       VARCHAR PRIMARY KEY,
  jurisdiction VARCHAR NOT NULL,                -- 'US','EU','IN','CN','JP'
  record_type  VARCHAR NOT NULL,                -- 'dmf','anda','nda','reach','tsca_active','cep','gmp','snur','pmn'
  record_no    VARCHAR,
  holder_id    VARCHAR REFERENCES company(company_id),
  site_id      VARCHAR REFERENCES site(site_id),
  substance_id VARCHAR REFERENCES substance(substance_id),
  status VARCHAR, tonnage_band VARCHAR,
  filed_on DATE, effective_on DATE, expires_on DATE
);

CREATE TABLE trade_flow (
  reporter VARCHAR(3), partner VARCHAR(3), hs6 VARCHAR(6),
  flow   VARCHAR CHECK (flow IN ('import','export')),
  period VARCHAR(7),                            -- 'YYYY' or 'YYYY-MM'
  qty DOUBLE, qty_unit VARCHAR, value_usd DOUBLE,
  unit_value_usd_per_kg DOUBLE,                 -- computed: the free price proxy
  src_id VARCHAR NOT NULL, retrieved_at TIMESTAMP NOT NULL,
  PRIMARY KEY (reporter, partner, hs6, flow, period, src_id)
);

CREATE TABLE program (
  program_id VARCHAR PRIMARY KEY,
  kind VARCHAR NOT NULL CHECK (kind IN ('trial','grant','tender','capex','patent_family','collaboration')),
  external_id VARCHAR, title VARCHAR,
  sponsor_id VARCHAR REFERENCES company(company_id),
  status VARCHAR, phase VARCHAR,
  start_date DATE, end_date DATE, value_usd DOUBLE
);

CREATE TABLE instrument (
  instrument_id VARCHAR PRIMARY KEY,
  site_id VARCHAR NOT NULL REFERENCES site(site_id),
  class VARCHAR NOT NULL,                       -- 'reactor','filter_dryer','hplc','rc1_calorimeter','dsc'
  vendor VARCHAR, model VARCHAR,
  capacity_value DOUBLE, capacity_unit VARCHAR, -- 6000 'L'
  moc VARCHAR,                                  -- 'glass_lined','hastelloy_c276','ss316l'
  temp_min_c DOUBLE, temp_max_c DOUBLE, pressure_bar DOUBLE,
  containment_oeb INTEGER,
  evidence_kind VARCHAR                         -- 'accreditation_scope','filing','site_page','inferred'
);
```

### 1.3 `data/schema/003_facts_edges.sql` — the provenance-carrying layer

```sql
CREATE TABLE identifier (
  entity_type VARCHAR NOT NULL,                 -- 'company','substance','site','patent','person','material'
  entity_id   VARCHAR NOT NULL,
  scheme      VARCHAR NOT NULL,                 -- lei,cik,cin,duns,ticker,domain,inchikey,pubchem_cid,
                                                -- chembl,dtxsid,unii,ec,cas,mp_id,cod,fei,frs,ets,docdb,orcid
  value       VARCHAR NOT NULL,
  is_primary  BOOLEAN DEFAULT FALSE,
  confidence  DOUBLE  DEFAULT 1.0,
  method      VARCHAR NOT NULL CHECK (method IN ('authoritative','exact_join','resolved','inferred')),
  src_id VARCHAR NOT NULL, source_url VARCHAR, retrieved_at TIMESTAMP NOT NULL,
  licence_class VARCHAR NOT NULL,
  PRIMARY KEY (entity_type, entity_id, scheme, value, src_id)
);
CREATE INDEX ix_ident_lookup ON identifier(scheme, value);   -- the crosswalk direction

CREATE TABLE fact (
  fact_id     VARCHAR PRIMARY KEY,
  entity_type VARCHAR NOT NULL, entity_id VARCHAR NOT NULL,
  metric      VARCHAR NOT NULL,                 -- revenue, rnd_expense, rnd_intensity_pct, market_cap,
                                                -- capacity_tpa, production_volume_kg, price_per_kg,
                                                -- employees, rnd_headcount, verified_co2_t,
                                                -- utilisation_pct, patent_count
  value_num DOUBLE, value_text VARCHAR,
  unit VARCHAR, currency VARCHAR(3),
  period_start DATE, period_end DATE,
  basis   VARCHAR,                              -- 'consolidated','standalone','segment','site'
  segment VARCHAR,
  as_of   DATE NOT NULL,                        -- the date the VALUE describes
  method  VARCHAR NOT NULL CHECK (method IN
            ('authoritative_filing','authoritative_api','bulk_dataset','parsed_pdf',
             'scraped_html','llm_extracted_span','llm_extracted','computed','inferred')),
  span_quote VARCHAR,                           -- byte-exact excerpt; required for llm_extracted_span
  confidence DOUBLE NOT NULL,
  evidence   DOUBLE,                            -- §4.3, staleness-decayed
  src_id VARCHAR NOT NULL, source_url VARCHAR,
  snapshot_id VARCHAR REFERENCES snapshot(snapshot_id),
  retrieved_at TIMESTAMP NOT NULL,
  licence_class VARCHAR NOT NULL
);
-- COALESCE is not optional: NULLs compare distinct in a unique index, so
-- without it every consolidated (segment IS NULL) fact would duplicate on re-run.
CREATE UNIQUE INDEX ux_fact ON fact(
  entity_type, entity_id, metric, period_end,
  COALESCE(basis,''), COALESCE(segment,''), src_id
);
CREATE INDEX ix_fact_entity ON fact(entity_type, entity_id, metric, period_end DESC);

CREATE TABLE edge (
  edge_id VARCHAR PRIMARY KEY,
  src_type VARCHAR NOT NULL, src_ent VARCHAR NOT NULL,
  rel VARCHAR NOT NULL,                         -- owns, subsidiary_of, succeeds, operates, assignee_of,
                                                -- inventor_of, affiliated_with, sponsors, supplies,
                                                -- distributes, licensed_from
  dst_type VARCHAR NOT NULL, dst_ent VARCHAR NOT NULL,
  qualifiers JSON,                              -- {"pct":51.0,"role":"jv_partner"}
  valid_from DATE, valid_to DATE,
  confidence DOUBLE DEFAULT 1.0,
  src_id VARCHAR NOT NULL, retrieved_at TIMESTAMP NOT NULL
);
CREATE INDEX ix_edge_out ON edge(src_type, src_ent, rel);
CREATE INDEX ix_edge_in  ON edge(dst_type, dst_ent, rel);

CREATE TABLE site_product (                     -- what a plant is permitted / known to make
  site_id VARCHAR NOT NULL REFERENCES site(site_id),
  subject_type VARCHAR NOT NULL CHECK (subject_type IN ('substance','product')),
  subject_id   VARCHAR NOT NULL,                -- substance_id or product_id
  capacity_value DOUBLE, capacity_unit VARCHAR, -- 'tpa','tpm','kta'
  permitted BOOLEAN, operating BOOLEAN,
  as_of DATE NOT NULL, src_id VARCHAR NOT NULL, confidence DOUBLE,
  PRIMARY KEY (site_id, subject_type, subject_id, as_of, src_id)
);

CREATE TABLE resolution_log (                   -- every merge decision, auditable and reversible
  pair_id VARCHAR PRIMARY KEY,
  entity_type VARCHAR NOT NULL,
  left_id VARCHAR NOT NULL, right_id VARCHAR NOT NULL,
  block_reason VARCHAR NOT NULL,
  score INTEGER NOT NULL,
  components JSON NOT NULL,                     -- {"name_exact":45,"domain":25,"country_mismatch":-30}
  decision VARCHAR NOT NULL CHECK (decision IN ('merge','review','reject','blocked_by_id')),
  reviewed_by VARCHAR, reviewed_at TIMESTAMP, decided_at TIMESTAMP NOT NULL
);
```

`identifier` + `fact` + `resolution_log` is what `operations` did not have, and is the reason its outputs are uncitable.

---

## 2. Source modules, in build order

Every module subclasses `BaseSource` (API) or `BulkSource` (snapshot), registers in `source`, writes raw to `data/raw/<src_id>/<facet>/<page>.jsonl`, and writes a `watermark` row per page. Days are calendar days for one engineer, tests included.

### Wave 0 — the spine (week 1)

| # | Module | Endpoint / file | Auth | Limit | Volume | Yields | d |
|---|---|---|---|---|---|---|---|
| 1 | `chembl` | `ftp.ebi.ac.uk/pub/databases/chembl/ChEMBLdb/latest/chembl_37_sqlite.tar.gz` (5.4 GB) | none | n/a | 2,921,148 compounds · 24,527,044 activities · 18,552 targets | `substance`, `identifier(chembl)`, activity facts | 1 |
| 2 | `sec_xbrl` | `data.sec.gov/api/xbrl/companyfacts/CIK##########.json`; nightly `companyfacts.zip` @03:00 ET | UA header naming company + email (**mandatory**) | 10 rps | ~8k filers × ~40 metrics | `company`, `identifier(cik,ticker)`, `fact(revenue, rnd_expense, employees…)` per FY | 2 |
| 3 | `gleif` | Golden Copy L1 (LEI-CDF 3.1) + L2 (RR-CDF 2.1); 3 full sets daily + 8h/24h/7d/31d deltas | none | n/a | ~2.6M LEIs, filtered to NACE 20/21 + seed | `company`, `identifier(lei)`, `edge(subsidiary_of, owns)` | 2 |
| 4 | `pubchem_xwalk` | `ftp.ncbi.nlm.nih.gov/pubchem/Compound/Extras/` — `CID-InChI-Key.gz`, `CID-Synonym-filtered.gz`, `CID-Patent.gz` | none | bulk | ~120M CIDs | `identifier(pubchem_cid, cas*, ec)`, `edge(patent↔substance)` | 2 |

\* CAS RNs scraped from PubChem synonyms are stored `method='inferred'`, `licence_class='proprietary'` — internal join hints, never redistributed.

Week 1 also ships `store.py`, `ratelimit.py`, `http.py`, `checkpoint.py`, migrations 001–005 and the ported `verify.py`.

### Wave 1 — joins and intent (weeks 2–4)

| # | Module | Endpoint | Auth | Limit | Volume | Yields | d |
|---|---|---|---|---|---|---|---|
| 5 | `ord` | `huggingface.co/datasets/…/ord-data` Parquet (Git-LFS redirects to the HF CDN) | none | n/a | USPTO-grants 1.8M reactions / 1.1 GB | `reaction`, `reaction_component` with conditions and yields | 2 |
| 6 | `clinicaltrials` | `clinicaltrials.gov/api/v2/studies?countTotal=true` | none | undocumented — throttle 2 rps | 602,345 studies (246,714 with a drug intervention), ~17 KB each | `program(kind='trial')`, `edge(sponsors)`, intervention→substance | 2 |
| 7 | `optimade` | `providers.optimade.org/v1/links` → 21 live providers | none | per-provider | 27,271,308 structures (MP 154,387 · OQMD 1,407,395 · COD 534,914 · NOMAD 19.4M) | `material`, `identifier(mp_id, cod, oqmd)` — **one client, seven databases** | 5 |
| 8 | `fda_reg` | DMF quarterly XLS (~2 MB, to DMF 044443) · Orange Book ZIP · DECRS daily ZIP · openFDA | free key (openFDA) | 240/min + 120k/day keyed | DECRS 334,839 · Orange Book 48,664 · Drugs@FDA 29,323 | `regulatory_record`, `site`, `identifier(fei)` | 3 |
| 9 | `comtrade` | `comtradeapi.un.org/data/v1/get/C/A/HS` | free-tier key (subscribe to the "Free APIs" product) | 500 calls/day, 100k rows/call | HS 28/29/30/32/38/39 × ~200 reporters | `trade_flow` incl. `unit_value_usd_per_kg` | 3 |
| 10 | `epa_industrial` | TSCA Inventory CSV · CDR bulk · TRI Envirofacts REST · CompTox CTX API | CTX key by email to `ccte_api@epa.gov` | unpublished — throttle 2 rps | TSCA 42,698 active / 44,043 inactive · CompTox 1,376,722 · TRI >21,000 facilities | `regulatory_record(tsca_active)`, `site`, `site_product`, `identifier(dtxsid)` | 4 |

### Wave 2 — differentiation (months 2–3+)

| # | Module | Endpoint / note | d |
|---|---|---|---|
| 11 | `surechembl` | `ftp.ebi.ac.uk/pub/databases/chembl/SureChEMBL/bulk_data/` — written ~daily (last 2026-09-08). Patent↔structure, free. Feeds #12. | 3 |
| 12 | `patent_graph` | Google Patents BigQuery `patents.publications` + `assignee_harmonized`; USPTO ODP for deltas. Roll up by CPC (C07, C08, C09, C01, B01J, H01M, C25B, A61K, G16C) **by priority date** — 12–24 months of lead over publication. Free 1 TB/mo then ~$6.25/TB. **`search.patentsview.org` is DNS-dead; `patentsview.org/apis/*` 301s to `data.uspto.gov`.** | 10 |
| 13 | `supplier` | MolPort v3 (`MOLPORT-API-ID`/`MOLPORT-API-KEY`; **10,000 req/month**, 3 concurrent, 10k compounds/search) · Chemspace (40 rpm, 2k results) · Mcule bulk SDF (In-Stock 7,174,166; Building Blocks 7,341,168) · Enamine catalogue. **Batch aggressively** — the monthly cap makes per-compound lookups impossible; drive it off `credit_ledger`. | 8 |
| 14 | `parivesh_in` | `parivesh.nic.in` EC/EIA filings + GPCB/MPCB/TSPCB consent orders. Headless + OCR + span-anchored extraction + human QA on a 5% sample. Yields **per-product plant capacity in TPA, raw-material consumption per tonne, effluent balance and declared project capex.** The most under-mined dataset in the atlas. | 12 |
| 15 | `bse_reports` | `api.bseindia.com/BseIndiaAPI/api/AnnualReport_New/w?scripcode=NNNNNN`. Browser UA **plus** `Referer: https://www.bseindia.com/`, serial only, ~3 s delay. `pdftotext -layout`, then regex the statutory "Conservation of Energy, Technology Absorption" annexure → R&D spend, % of turnover, scientist/PhD headcount, patents, ZLD status. 20 companies ≈ 10 minutes. | 5 |
| 16 | `grants` | NIH RePORTER v2 (1 rps; projects offset ≤14,999, publications ≤9,999, ≤500/req) · CORDIS bulk · SBIR.gov (⚠ flagged under maintenance) · USAspending POST. `program(kind='grant')` — a 1–3 year leading indicator. | 5 |
| 17 | `uspto_miner` | USPTO bulk full-text XML → experimental-paragraph extraction → ORD schema. **The moat.** Lowe's free corpus stops Sep 2016; Pistachio (21M reactions) is proprietary — a nine-year open gap. Extract equivalents, **L/kg**, addition time, ramp, workup, isolation, yield. | 20 |
| 18 | `eu_ets` | DG CLIMA annual XLSX · EEA ETS viewer · EEA Industrial Emissions Portal. Installation-level verified CO₂ is a capacity/utilisation proxy and a reliable shutdown detector (37 Mt / 9% of EU capacity closed 2024–25). | 4 |

**Deferred with a reason, not forgotten.** ECHA direct — Azure WAF returns 403 to curl *and* to the Internet Archive crawler; route via `data.europa.eu` (1,173 ECHA datasets, clean JSON API) plus PubChem's C&L mirror. Volza/Panjiva — paid and 403. NSE — timeouts. `zinc.docking.org` — captcha; use `cartblanche22.docking.org`. RCSB FTP — discontinued; rsync/HTTPS only.

### 2.1 The source interface

```python
# pipeline/sources/base.py
class BaseSource(ABC):
    src_id: str
    licence_class: str
    redistributable: bool

    def __init__(self, cfg: Config, store: Store):
        self.cfg, self.store = cfg, store
        self.http = HttpClient(self.src_id, cfg)      # retry budget + token bucket live here
        self.ck   = Checkpoint(store, self.src_id)

    @abstractmethod
    def facets(self) -> list[str]:
        """Units of work: topic ids, HS codes, CIK buckets, letter ranges."""

    @abstractmethod
    def fetch_facet(self, facet: str, resume: bool = True) -> Iterator[list[dict]]:
        """Yield ONE PAGE at a time. The caller persists and checkpoints per page."""

    @abstractmethod
    def normalise(self, raw: dict) -> list[Row]:
        """Emit typed Rows: Entity | Identifier | Fact | Edge."""

    def run(self, facets=None, resume=True):
        for facet in (facets or self.facets()):
            if resume and self.ck.done(facet):
                continue
            self.ck.start(facet)
            try:
                for page_no, page in enumerate(self.fetch_facet(facet, resume)):
                    self.store.write_raw(self.src_id, facet, page_no, page)   # bug #6
                    self.ck.advance(facet, page_no, len(page))
            except RetryBudgetExhausted as e:
                self.ck.fail(facet, str(e))    # do NOT continue silently — bug #2
                continue
            self.ck.finish(facet)
```

```python
# pipeline/provenance.py — every row that lands in the warehouse is one of these
@dataclass(frozen=True)
class Prov:
    src_id: str; retrieved_at: datetime; licence_class: str
    source_url: str | None = None; snapshot_id: str | None = None

@dataclass(frozen=True)
class Entity: kind: str; key: dict; attrs: dict; prov: Prov
@dataclass(frozen=True)
class Identifier: entity_type: str; entity_key: dict; scheme: str; value: str
                  method: str; confidence: float; prov: Prov
@dataclass(frozen=True)
class Fact: entity_type: str; entity_key: dict; metric: str; value_num: float | None
            unit: str | None; currency: str | None; period_end: date; as_of: date
            basis: str | None; segment: str | None; method: str
            span_quote: str | None; confidence: float; prov: Prov
@dataclass(frozen=True)
class Edge: src_type: str; src_key: dict; rel: str; dst_type: str; dst_key: dict
            qualifiers: dict; prov: Prov

Row = Entity | Identifier | Fact | Edge
```

`entity_key` is a natural key (`{"cik": "0000029915"}`), not a ULID — the source does not know our surrogate ids. `store.upsert(rows)` resolves natural keys to ULIDs, minting new entities when needed, and is the only writer.

### 2.2 A complete module, end to end

```python
# pipeline/sources/sec_xbrl.py
TAGS = {                      # us-gaap tag -> our metric name
    "Revenues": "revenue", "RevenueFromContractWithCustomerExcludingAssessedTax": "revenue",
    "ResearchAndDevelopmentExpense": "rnd_expense",
    "OperatingIncomeLoss": "operating_income",
}

class SecXbrl(BaseSource):
    src_id, licence_class, redistributable = "sec_xbrl", "public_domain", True

    def facets(self) -> list[str]:
        # CIKs for SIC 28xx/29xx + every seed company already resolved to a CIK.
        return self.store.q("SELECT value FROM identifier WHERE scheme='cik'").col(0)

    def fetch_facet(self, cik: str, resume=True):
        url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{int(cik):010d}.json"
        # UA is MANDATORY; SEC blocks the default httpx UA outright.
        yield [self.http.get_json(url, headers={"User-Agent": self.cfg.sec_ua})]

    def normalise(self, raw: dict) -> list[Row]:
        p = Prov(self.src_id, utcnow(), self.licence_class,
                 source_url=f"https://data.sec.gov/cgi-bin/browse-edgar?CIK={raw['cik']}")
        key = {"cik": f"{raw['cik']:010d}"}
        rows: list[Row] = [
            Entity("company", key, {"name": raw["entityName"], "country": "US"}, p),
            Identifier("company", key, "cik", key["cik"], "authoritative", 1.0, p),
        ]
        for tag, metric in TAGS.items():
            for unit, series in raw.get("facts", {}).get("us-gaap", {}).get(tag, {}).get("units", {}).items():
                for e in series:
                    if e.get("form") not in ("10-K", "20-F") or e.get("fp") != "FY":
                        continue                       # quarterly and amended noise
                    rows.append(Fact(
                        "company", key, metric, float(e["val"]),
                        unit="USD", currency=unit[:3], period_end=date.fromisoformat(e["end"]),
                        as_of=date.fromisoformat(e.get("filed", e["end"])),
                        basis="consolidated", segment=None,
                        method="authoritative_filing", span_quote=None, confidence=1.0, prov=p))
        return rows
```

That is the whole shape: ~60 lines, no bespoke storage, no bespoke retry, no bespoke rate limiting. Every subsequent module is the same three methods.

### 2.3 The limiter

```python
# pipeline/ratelimit.py — a real token bucket, not a fixed-delay spacer
class TokenBucket:
    def __init__(self, rps: float, burst: int = 1, jitter: float = 0.1):
        self.rps, self.cap, self.jitter = rps, burst, jitter
        self.tokens, self.ts = float(burst), time.monotonic()
        self.cv = threading.Condition()
        self.retry_after_until = 0.0

    def acquire(self, n: int = 1):
        with self.cv:
            while True:
                now = time.monotonic()
                if now < self.retry_after_until:              # server said wait
                    self.cv.wait(self.retry_after_until - now); continue
                self.tokens = min(self.cap, self.tokens + (now - self.ts) * self.rps)
                self.ts = now
                if self.tokens >= n:
                    self.tokens -= n
                    break
                self.cv.wait((n - self.tokens) / self.rps)    # releases the lock while waiting
        time.sleep(random.uniform(0, self.jitter / self.rps)) # de-sync outside the lock

    def penalise(self, retry_after_s: float):
        with self.cv:
            self.retry_after_until = max(self.retry_after_until,
                                         time.monotonic() + retry_after_s)
            self.cv.notify_all()
```

`Condition.wait` releases the lock, so a 429 handled on one thread can call `penalise()` immediately instead of blocking behind another thread's sleep. That is the difference between a limiter and a queue.

---

## 3. Entity resolution

Where `operations` failed outright. Four tiers, strictly ordered; every decision written to `resolution_log` with its score breakdown.

### 3.1 Normalisation

```python
# pipeline/resolve/normalise.py
LEGAL_SUFFIX = {"inc","incorporated","corp","corporation","co","company","ltd","limited",
  "llc","lp","llp","plc","gmbh","mbh","ag","kgaa","se","nv","bv","sa","sas","sarl","spa",
  "srl","ab","as","oy","oyj","kk","pte","pvt","private","pty","bhd","sdn","holdings","group",
  "holding","international","intl","worldwide","na","usa"}
GENERIC = {"chemical","chemicals","chemie","industries","industrial","laboratories","labs",
  "laboratory","pharma","pharmaceutical","pharmaceuticals","technologies","technology","tech",
  "sciences","science","solutions","materials","specialties","products","enterprises"}

def name_norm(raw: str) -> str:
    s = unicodedata.normalize("NFKD", raw)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = s.replace("&", " and ").replace("+", " and ")
    s = re.sub(r"[^\w\s]", " ", s)
    toks = [t for t in s.split() if t]
    while toks and toks[-1] in LEGAL_SUFFIX:        # iterative: "…Inc Holdings Ltd"
        toks.pop()
    if toks and toks[0] == "the":
        toks.pop(0)
    return " ".join(toks)

def name_block(norm: str, country: str | None) -> str:
    sig = [t for t in norm.split() if t not in GENERIC] or norm.split()
    return f"{''.join(t[:4] for t in sig[:2])}|{country or '??'}"
```

`name_norm` is what we **score**. `name_block` — which drops generic industry words — is what we **block on**. Dropping "Chemicals" from the compare string would happily merge Aarti Industries with Aarti Pharmalabs; dropping it from the block key only widens recall.

### 3.2 Blocking

Emit a candidate pair if **any** predicate holds. Cheap and high-recall; precision comes from scoring.

- same `domain` (registrable, eTLD+1 via `publicsuffix2`)
- same `name_block`
- same sorted-token-set hash of `name_norm`
- same double-metaphone of the first significant token (`jellyfish.metaphone`) **and** same `country`
- same `geohash6` **and** first significant token sharing a 4-char prefix (sites)
- co-assignees on ≥3 INPADOC families

On ~50k company records this yields ~400k pairs — a few seconds in DuckDB as a self-join on the block keys.

### 3.3 Scoring

```python
# pipeline/resolve/score.py
AUTHORITATIVE = {"lei", "cik", "cin", "duns"}

def score_company_pair(a, b, ids_a, ids_b) -> tuple[int, dict]:
    c = {}
    # HARD BLOCK: two different values of the same authoritative scheme are two companies.
    for sch in AUTHORITATIVE:
        va, vb = ids_a.get(sch), ids_b.get(sch)
        if va and vb and va != vb:
            return -999, {"blocked_by_id": sch}
        if va and vb and va == vb:
            return 100, {f"{sch}_exact": 100}

    if a.name_norm == b.name_norm:
        c["name_exact"] = 45
    else:
        r = rapidfuzz.fuzz.token_set_ratio(a.name_norm, b.name_norm)
        if   r >= 92: c["name_fuzzy_high"] = 30
        elif r >= 85: c["name_fuzzy_mid"]  = 15
        elif r <  70: c["name_weak"]       = -20

    if a.domain and a.domain == b.domain:        c["domain"] = 25
    if a.country and b.country:
        if a.country == b.country:
            if a.geohash6 and a.geohash6 == b.geohash6: c["geo"]  = 20
            elif a.city and a.city == b.city:           c["city"] = 12
        else:                                           c["country_mismatch"] = -30
    if shared_family_count(a, b) >= 3:           c["copatent"] = 15
    if shared_officers(a, b):                    c["officers"] = 10
    if known_different_parent(a, b):             c["parent_conflict"] = -25
    return sum(c.values()), c
```

Thresholds: **≥70 auto-merge · 45–69 → review queue · <45 reject.** The review queue is a table the dashboard renders; a human clears it in batches. Accepted pairs feed a union-find; each cluster elects a canonical record (most authoritative identifiers, then most facts, then longest filed name) and the others get `company.canonical_id` set. Nothing is deleted, so a bad merge is one `UPDATE` away from being undone.

**The traps this must survive, all real:**

- *BASF SE* / *BASF Corporation* / *BASF Coatings GmbH* — different LEIs, hard-blocked, correctly. Linked by `edge(subsidiary_of)` from GLEIF Level 2 Relationship Records.
- *E I du Pont de Nemours* → *DuPont de Nemours Inc* → *Qnity Electronics* (spun out 2025-11-01) — a **succession**, not a merge: `edge(rel='succeeds', valid_from=…)`. Facts stay attached to the entity that filed them.
- *Sun Pharmaceutical Industries Ltd* vs *Sun Pharma Advanced Research Company* — same block key, different CIN → blocked.
- Patent assignees: use Google Patents `assignee_harmonized` as a pre-normaliser, then run the same resolver. Harmonisation collapses spelling, not corporate structure; it is not resolution.

### 3.4 Substance and site

**Substance** is nearly free: key on the full 27-char standard InChIKey. Two derived groupings matter. `skeleton` (first 14 chars) collapses stereoisomers, tautomers and isotopologues — use it for "is this the same molecule commercially". `parent_id` points a salt/hydrate/solvate at its free base, sourced from ChEMBL `molecule_hierarchy` and FDA UNII parent relationships. **Never** resolve a substance through a name or a scraped CAS: a CAS RN frequently denotes a group, and the hydrate and the anhydrous share nothing structurally. Name→structure mappings enter as `identifier(method='inferred')` and never as `is_primary`.

**Site** resolution is geospatial, because the identifier systems (FDA FEI, EPA FRS, EU ETS installation, GEM plant id, PARIVESH proposal no.) never overlap. Block on `geohash6`; score distance <500 m (+40), <2 km (+20); operator resolves to the same company cluster (+30); shared NAICS/NACE 4-digit (+10); name-token overlap (+15); different operator with no ownership edge (−25). Merge ≥60.

---

## 4. Scoring

`kanad_score` was one additive number with a dead component and no explanation. Replace it with **three scores answering three different questions**, each writing a `*_explain` JSON column with per-component contributions so nobody ever reverse-engineers why a row scored 88.

### 4.1 `makeability` — per candidate substance or route (0–100)

*Can this be made, by someone, at a price?*

| Component | Max | Rule |
|---|---|---|
| Precursor availability | 30 | all leaves `in_stock` **30** · all ≤4 weeks make-on-demand **20** · catalogue-only **10** · any leaf unbuyable **0** |
| Route precedent | 20 | ≥3 close analogues in `reaction` **20** · 1–2 **12** · template only **6** · none **0** |
| Process safety | 20 | no ICH M7 alert, no energetic motif (azide / diazonium / peroxide / nitro-rich), no cryogenic organometallic, no chromatography-dependent purification above 10 kg → **20**; each violation −5 |
| Regulatory clearance | 15 | TSCA-active **and** REACH-registered **15** · one of the two **10** · clean new-substance path (PMN/LVE/polymer exemption) **5** |
| Effluent / consentability | 15 | <2 kg inorganic salt per kg product **8** · no halogenated aqueous stream **4** · solvent recovery ≥70% **3** |

**Hard gates — score forced to 0 with the reason recorded:** PFAS substructure (deterministic SMARTS: ≥1 fully fluorinated methyl or methylene carbon); DEA List I/II, EU Reg 273/2004 Cat 1–4, India NDPS Schedule A, or CWC Schedule 1–3 structural match; any input row with `licence_class='noncommercial'`.

```python
def makeability(cand, ctx) -> tuple[int, dict]:
    if ctx.pfas.matches(cand.smiles):       return 0, {"gate": "pfas"}
    if ctx.controlled.matches(cand.smiles): return 0, {"gate": "controlled_substance"}
    if any(r.licence_class == "noncommercial" for r in cand.evidence):
        return 0, {"gate": "licence_noncommercial"}
    c = {"precursors": _precursor_pts(cand, ctx),   # 0..30
         "precedent":  _precedent_pts(cand, ctx),   # 0..20
         "safety":     _safety_pts(cand, ctx),      # 0..20
         "regulatory": _reg_pts(cand, ctx),         # 0..15
         "effluent":   _effluent_pts(cand, ctx)}    # 0..15
    return min(sum(c.values()), 100), c
```

### 4.2 `opportunity` — per (company × substance) pair (0–100)

*Should we approach this company about this molecule, this quarter?*

| Component | Max | Signal and source |
|---|---|---|
| Capability fit | 25 | operates a site permitted for this chemistry class — `site_product` from PARIVESH / EPA CDR / DMF / REACH tonnage |
| Budget | 20 | `fact(rnd_expense)` absolute **and** `rnd_intensity_pct`, banded: ≥10% → 20 · 2.5–10% → 14 · 1–2.5% → 8 · <1% → 3 (SEC XBRL, BSE annexure) |
| Pain | 20 | import concentration on a single partner country for a key input (Comtrade HHI) **plus** margin compression in filings and concalls |
| Timing | 15 | an open requalification window: turnaround (EU ETS YoY dip), announced capex, patent cliff (Orange Book expiry), forced substitution (PFAS docket, export control, plant closure) |
| Access | 10 | a named person in the existing 269,774-row corpus affiliated here, with a topic vector matching the chemistry |
| Absorptive capacity | 10 | scientist headcount, PhD count, patent filings/yr (BSE annexure, `patent_graph`) |

The India realities the dossiers verified fall out correctly: Coromandel at 0.14% R&D intensity scores 3 on budget; PI Industries at 2.91% with 572 scientists and 200 PhDs scores 14 + 10; NOCIL — which cut prices 9–10% under Chinese dumping and halved PAT — scores high on **pain** and **timing** despite 0.61% intensity. A flat additive score cannot produce that ranking.

### 4.3 `evidence` — per fact (0–100, not a ranking)

A method lattice decayed by staleness, not a weighted sum.

```python
BASE = {"authoritative_filing":95, "authoritative_api":90, "bulk_dataset":85,
        "parsed_pdf":70, "scraped_html":60, "llm_extracted_span":55,
        "llm_extracted":35, "computed":50, "inferred":25}
HALF_LIFE_DAYS = {"price_per_kg":30, "market_cap":7, "utilisation_pct":90,
                  "revenue":400, "rnd_expense":400, "capacity_tpa":730,
                  "production_volume_kg":730}          # structural facts: no decay

def evidence(f) -> float:
    b  = BASE[f.method]
    hl = HALF_LIFE_DAYS.get(f.metric)
    if hl is None:
        return b
    age = (date.today() - f.as_of).days
    return round(b * math.exp(-math.log(2) * age / hl), 1)
```

`llm_extracted_span` outranks `llm_extracted` by 20 points solely because the extraction carries a **byte-exact quote from the source document**. That guard — every excerpt byte-matches, every DOI resolves via Crossref — is lifted from the Atlas spec and the 76-dossier QA loop, which measurably caught invented APIs, an invented product feature and a misattributed paper. In a system that will emit synthesis recipes, it is a safety property, not a style preference.

A fourth number, `coverage` (% of expected fields populated per entity), drives the dashboard's "what should we go get next" view.

---

## 5. Repo layout

```
industry-ops/
├── CLAUDE.md                  # purpose, structure, invariants — every claim a make target
├── AGENTS.md                  # cron + OpenClaw configs + troubleshooting table
├── SKILLS.md                  # file-map per task, source interface, scoring weights
├── Makefile                   # db fetch resolve score verify export dash
├── requirements.txt           # httpx duckdb rapidfuzz jellyfish rdkit polars publicsuffix2
│                              # pygeohash tenacity ulid-py pyyaml python-dotenv pytest
├── .env.example
├── pipeline/
│   ├── config.py              # dataclass config; NO secrets, only env-var names
│   ├── registry.py            # SOURCES: dict[src_id -> SourceSpec]; the licence gate lives here
│   ├── run.py                 # thin orchestrator: fetch → resolve → score → verify → export
│   ├── http.py                # shared client: retry budget, Retry-After, backoff+jitter, UA
│   ├── ratelimit.py           # TokenBucket + credit_ledger (§2.3)
│   ├── checkpoint.py          # watermark read/write, --resume
│   ├── store.py               # DuckDB handle, migrations, upsert(rows) — the only writer
│   ├── provenance.py          # Row types: Entity | Identifier | Fact | Edge
│   ├── verify.py              # PORTED, EXPECTED_* made data-driven from data/seed/metrics.csv
│   ├── export.py              # DuckDB → SQLite slices, Parquet, CSV; licence filter enforced
│   ├── resolve/  normalise.py block.py score.py cluster.py company.py substance.py site.py
│   ├── score/    makeability.py opportunity.py evidence.py coverage.py
│   ├── chem/     inchi.py gates.py templates.py
│   └── sources/  base.py bulk.py
│                 chembl.py sec_xbrl.py gleif.py pubchem_xwalk.py
│                 ord.py clinicaltrials.py optimade.py fda_reg.py comtrade.py epa_industrial.py
│                 surechembl.py patent_graph.py supplier.py parivesh_in.py bse_reports.py
│                 grants.py uspto_miner.py eu_ets.py
├── data/
│   ├── schema/001_core.sql … 005_indexes.sql
│   ├── seed/  companies.csv hs_codes.csv cpc_classes.csv metrics.csv licence_classes.csv
│   ├── raw/<src_id>/<facet>/<page>.jsonl     # gitignored, immutable
│   ├── snapshots/<sha256>                    # gitignored, content-addressed
│   ├── warehouse/industry.duckdb             # gitignored
│   └── exports/                              # SQLite slices + Parquet + quality reports
├── dashboard/                 # Vue 3 + Vite + sql.js, ported; loads a SLICE, not the warehouse
├── tests/                     # one test_*.py per module + tests/fixtures/<src_id>/*.json
├── docs/
└── .openclaw/agents/*.json
```

**The stage contract** (`operations`' best property, preserved):

```make
db:      ; python -m pipeline.store migrate
fetch:   ; python -m pipeline.run fetch --sources $(SOURCES) --resume
resolve: ; python -m pipeline.run resolve            # reads data/raw, writes warehouse
score:   ; python -m pipeline.run score              # 20 s over a frozen corpus
verify:  ; python -m pipeline.verify --fail-under B  # non-zero exit gates export
export:  ; python -m pipeline.export --slices all
dash:    ; cd dashboard && npm run build
all: db fetch resolve score verify export
```

Every source is independently runnable: `python -m pipeline.sources.comtrade --facet 2933 --resume`. In practice you re-run one source, never all of them.

**Testing.** `operations` had 85 green tests that guarded nothing — all synthetic in-memory fixtures, none touching the real DB or a live API, and none would have caught the `iitb.ac.in` bug. Fix: every source module commits **one real captured page** to `tests/fixtures/<src_id>/page_000.json`, and `test_<src>.py` asserts `normalise()` on it produces exact expected Rows. That is a golden-file test against real vendor JSON, so a schema change upstream breaks CI. Plus: `test_export_licence.py` (no `noncommercial`/`proprietary` row reaches `data/exports/`), `test_resolve_traps.py` (the four named traps in §3.3 all resolve correctly), and one coverage assertion per scoring component.

**Recover before anything else** — the git blobs in `operations` are intact but one `git gc` from gone:

```
git show 0106d4c:industrial/targets.yaml         > data/seed/_industrial_targets.yaml  # 79 companies, 9 sectors
git show 0106d4c:investors/sources/edgar.py      > docs/ref/edgar_ref.py               # 313 lines, working
git show 0106d4c:investors/sources/team_pages.py > docs/ref/team_pages_ref.py          # 528 lines, junk-name blocklists
```

---

## 6. Phased delivery

### Week 1 — the spine ships; nothing is browsable

| Day | Deliverable |
|---|---|
| 1 | Repo skeleton; `config`, `registry`, `ratelimit`, `http`, `checkpoint`, `store`, migrations 001–005. `make db` produces an empty warehouse with the full schema. |
| 2 | `chembl` bulk load — `ATTACH` the 5.4 GB SQLite in DuckDB, project into `substance` + `identifier`. **~2.9M substances.** Defer the 24.5M activities to month 1. |
| 3 | `sec_xbrl` + `gleif`. **~8k US filers with revenue/R&D fact series; ~40k chemical/pharma LEIs.** |
| 4 | `pubchem_xwalk` + CompTox DTXSID. The crosswalk goes live: InChIKey ↔ CID ↔ ChEMBL ↔ DTXSID ↔ UNII. |
| 5 | `verify.py` ported and **wired into `run.py`** — the thing `operations` never did. First quality report with a letter grade. `export.py` writes a SQLite slice. Golden-file smoke tests. |

**Exit test:** `SELECT` a substance by InChIKey and get its ChEMBL + PubChem + DTXSID identifiers with per-row provenance; `SELECT` Dow's R&D expense for FY2023–2025 with a `source_url` per fact. If both work, the architecture is proven.

### Month 1 — the joins work

Weeks 2–4, in order: `ord` (2d) · `clinicaltrials` (2d) · **`resolve/company` (6d — the hard one)** · `fda_reg` (3d) · dashboard port (3d) = 16 days against 17 available.

`optimade` (5d) and `comtrade` (3d) **slip to month 2** — say so now rather than discovering it in week 4. Materials structures block nothing else; company resolution blocks everything.

**Exit test:** given "Aarti Industries", return its resolved LEI/CIN, its sites, its R&D-expense series with per-fact provenance, its top imported HS codes, and its `opportunity` score with a component breakdown — rendered in the dashboard from a <20 MB slice.

### Month 3 — differentiation

Weeks 5–12, ~40 days available. Planned: `optimade` (5d) · `comtrade` (3d) · `epa_industrial` (4d) · `surechembl` (3d) · `patent_graph` (10d) · `supplier` (8d) · `bse_reports` (5d) = **38 days**, leaving 2 days of slack and pushing `makeability` and `eu_ets` to month 4.

`parivesh_in` (12d) and `uspto_miner` (20d) **do not fit and must not be started half-resourced.** They are the two highest-value differentiated assets in the plan. `parivesh_in` alone needs a headless tier, OCR, span-anchored extraction and a human QA loop — four things that each fail independently.

**Exit test:** take one real candidate molecule and return a costed route where every leaf carries a supplier, a price in USD *and* INR-landed, a lead time in days, a success probability, and a `makeability` score with its gates evaluated. That artefact is the product.

---

## 7. What NOT to build

1. **No email-pattern guessing.** `operations` produced 58,398 guesses of which `@mit.edu` was 57% wrong (matched inside "Amity") and `@nist.gov` 66% wrong (matched inside "Ministry"), and **0 of the 22 addresses actually emailed came from it.** If contacts are needed, regex them out of affiliation strings (OpenAlex returns whole address blocks; 4,088 rows exceed 120 chars and many contain a literal address) or buy verified data.
2. **No column that looks like data but is a guess.** Drop `email_guess` and everything shaped like it. Inferences live in rows with `method` + `confidence`, excluded from exports by default.
3. **No DrugBank main dataset and no GNoME subset of Materials Project.** Both CC BY-NC. Enforce it in `registry.py` so it cannot happen by accident; make `licence_class` a `NOT NULL` filter in `export.py`. A non-commercial row in a customer deliverable is a legal incident, not a bug.
4. **No Reaxys / CAS / Pistachio in phase 1.** Revisit only after `uspto_miner` demonstrably fails. Buying the corpus first removes the reason to build the moat.
5. **No ICIS / Platts / Argus scraping.** Contractually non-redistributable. Comtrade + USITC unit values (customs value ÷ quantity) carry us; ChemAnalyst's free trend pages sanity-check direction.
6. **No general-purpose crawler.** Named-source fetchers only, each registered, each with a licence class and a robots check. A generic crawler is how you get a legal problem and an uncitable database at the same time.
7. **No LLM extraction without span anchoring.** Every extracted fact carries the byte-exact quote; every DOI resolves via Crossref; every number is range-checked for unit plausibility. `method='llm_extracted'` without a span scores 35 and is quarantined from exports.
8. **No API service, no Postgres, no Kubernetes in phase 1.** A DuckDB file plus exports. Nothing to operate. Add a service when an external consumer exists.
9. **No 148 MB SQLite shipped to the browser again.** Pre-aggregated per-view slices under 20 MB; the warehouse stays server-side. The old dashboard also shipped a dead 27 MB `data.json` read by nothing — do not recreate it.
10. **No monolithic `run.py`.** Each source independently runnable; the orchestrator is a thin loop.
11. **No documentation ahead of the code.** `operations`' `CLAUDE.md` documented two tracks deleted in commit `066ff22`, a `quality_report.json` that never existed anywhere in git history, and DNS/MX verification `verify.py` never performed. Every claim in `CLAUDE.md` here must be executable as a `make` target or it does not go in the file.
12. **No re-harvesting researchers.** `ATTACH '/home/mk/deeprealm/operations/data/exports/researchers_latest.db'` and expose it as a DuckDB view feeding `person`. 269,774 rows, already deduped and scored. Extend it with a role classifier (process chemist vs medicinal chemist, by publication venue) — do not rebuild it.

---

## 8. Invariants

Six rules that hold everywhere. Any PR breaking one is rejected.

1. Every row carries `src_id`, `retrieved_at`, `licence_class` — including computed rows, which inherit the minimum licence class of their inputs.
2. Two records carrying different values of the same authoritative identifier scheme are never merged.
3. Every scoring component ships a coverage assertion; a component whose input is <60% populated fails CI.
4. Every long-running fetch is resumable at page granularity.
5. Nothing marked `noncommercial` or `proprietary` reaches `data/exports/`, enforced in `export.py` and asserted in `tests/test_export_licence.py`.
6. Every source module commits one real captured page as a fixture, and its `normalise()` is tested against it. A green suite that touches no real payload is the failure mode we are correcting, not repeating.
