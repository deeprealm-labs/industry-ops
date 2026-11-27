# Target-account database: who pays, what they spend, which problems keep them stuck

**Built 2026-11-03.** Companies that make molecules whose value depends on a reaction or decomposition barrier, an excited state, or stability, in five segments, for two groups: Indian companies (A) and foreign-owned multinationals with an R&D centre in India (B). Every figure carries a source URL, a verbatim quote and an as-of; a blank cell means unsourced, never zero. Currency is kept as the source states it (INR crore, USD million, EUR million, JPY million) and is never converted inside the database. Calculations are labelled derived, unsupported figures `[UNVERIFIED]`.

This is the company counterpart of the researcher database described in `assets/operations-data.md`. The bottom-up market model that reads it is `capability/market-size-bottom-up.md`.

---

## 0. What is in it

| File | Rows | What it holds |
|---|---:|---|
| `target-accounts.csv` | 140 | One row per company, 43 columns (section 2) |
| `target-accounts-problems.csv` | 198 | Known technical problems, one per row, with the source quote and verdict |
| `target-accounts-people.csv` | 227 | Named people (name, role, what they own, source). Professional name and role only; no emails, phones or social profiles |
| `target-accounts-evidence.csv` | 1,171 | Every claim behind the other tables, including refuted ones, with its verdict |
| `segment-summary.csv` | 16 | Counts per segment and group |
| `target-accounts.xlsx` | 7 sheets | The same data as a shared sheet, plus the `Assumptions` and `Model` sheets of the market model (893 live formulas, recalculated with no errors) |
| `account-db/final/` | 79 | One JSON record per researched company: the source of truth the tables are built from |
| `account-db/discovery/`, `patents/` | 15, 5 | Raw discovery lists per segment and group, and the patent-agent output |
| `account-db/tools/` | 9 | Validator, claim lister, verdict merger, table builder, annual-report extractor, researcher-DB and OpenAlex helpers |
| `account-db/qa-report.md` | | Counts, completeness, claims by verdict, probable duplicates, headline flags |

Rebuilding the CSVs from `account-db/final/` with `tools/build_tables.py` reproduces the delivered CSVs byte for byte (checked 2026-11-03).

## 1. Scope, segments and tiers

| Segment | Decisive property | Researched (tier A) | Discovery-only (tier B) |
|---|---|---:|---:|
| S1 Dyes, pigments and OLED / organic-electronic materials | excited states | 24 | 14 |
| S2 Photoinitiators and UV absorbers / light stabilisers | excited states, photostability | 12 | 8 |
| S3 Agrochemical actives: stability and environmental degradation | stability, hydrolysis/photolysis barriers | 34 | 9 |
| S4 Battery electrolytes: salts, solvents, additives | stability, decomposition barriers | 10 | 4 |
| S5 Pharma process chemistry: APIs, intermediates, CRDMO | barriers, impurity formation, degradation | 33 | 28 |

A company counts once in each segment it has valid, non-refuted evidence for (176 memberships for 139 segment-counted companies; the 140th, Sharda Cropchem, lost its only segment when the verifier refuted its evidence).

| Tier | Meaning | Group A | Group B | Total |
|---|---|---:|---:|---:|
| A | Researched by an enrichment agent, then every claim re-checked by an adversarial verifier | 70 | 7 | 77 |
| B | Found in discovery with segment evidence and a source; not researched further | 35 | 28 | 63 |

Group B tier A: BASF, Bayer (Bayer CropScience), Evonik, Merck KGaA, Sumitomo Chemical India, Syensqo, Artience. Notable tier-B names: 3M, Clariant, Corteva, Syngenta, FMC, ADAMA, DIC, Arkema, Eli Lilly, Novartis, Pfizer (group B); Laurus Labs, Piramal Pharma, Aurobindo, Hetero, MSN, Neuland, Cohance, Solara, Orchid (group A, S5). Filter `tier = B` for the full list.

## 2. Columns of `target-accounts.csv`

Identity: `company_id`, `canonical_name`, `legal_entity`, `group`, `parent`, `exchange`, `bse_scrip`, `nse_symbol`, `cin`.
Position: `segments`, `segment_names`, `product_chemistries`, `wedge_properties`.
Money: `revenue_value/unit/period/basis/verdict`; `rd_spend_value/unit/period/basis`, `rd_pct_of_revenue`, `rd_verdict`. `basis` records consolidated versus standalone; R&D is often standalone and sometimes includes capex, so read the `gaps` column before comparing.
India footprint: `rd_sites_india`, `india_rd_headcount_stated`.
Computation: `comp_chem_status` (in_house, outsourced_or_partnered, signals_only, none_found, unknown), `comp_chem_signals`, `openalex_n_works_5y`, `researcher_db_matches`.
Chemistry: `patents_by_segment_2016_2026`, `n_technical_problems`, `technical_problems`.
People: `n_named_people`, `named_people`, `trusted_node_links` (ties to CSIR-NCL, ICT Mumbai, IISc, CSIR-IICT, IITs).
Provenance: `tier`, `claims_confirmed/refuted/corrected/unverifiable`, `gaps`, `as_of`.

Verdicts: **confirmed** (the quote is in the source and supports the value), **corrected** (the verifier found a different number in the source), **unverifiable** (source dead, blocked, paywalled or lacks the quote), **refuted** (never shown in a value cell; kept only in the evidence table).

## 3. How it was built

1. **Discovery.** Ten agents (five segments x two groups) listed companies with a source URL and quote for each. Five completeness critics then searched independently for missing names and added 24. 143 unique companies resulted.
2. **Selection.** The top 79 by a simple score (segments hit, evidence quality, listing, prior dossier data), with at least 10 per segment, went to deep research. The rest stay as tier B.
3. **Enrichment.** One agent per company filled the record: segment truth, revenue and R&D spend (annual-report annexures, rating-agency documents, parent filings), technical problems, named people, computational-capability signals, India R&D sites, trusted-node links. Each value needed a fetched URL and a verbatim quote; a validator rejected anything else.
4. **Verification.** A second agent per company tried to refute every claim by re-opening the source: quote present, unit and period right, standalone versus consolidated, capex versus revenue R&D, person's role, "makes it" versus "distributes it".
5. **Patents** were attempted per segment (section 5, caveat 3).
6. **Assembly** into the tables by `tools/build_tables.py`, with duplicate merging and a QA report.

The verification stage earned its keep. Of 1,104 claims it confirmed 958, marked 83 unverifiable and refuted 63 (44 of them technical-problem rows). It caught, among others, a Kiri Industries revenue and R&D figure taken from a different company's annual report (Bhageria), and a Pesticides India figure taken from Divi's Laboratories' report. Those cells are blank in the tables.

## 4. What the data says

- **Coverage of the money columns (all 140 rows):** revenue 67, R&D spend 52, named people 74, trusted-node links 36, technical-problem text 66. For tier A alone: revenue 67 of 77, R&D 52 of 77.
- **Computational capability (77 researched accounts):** in_house 7, outsourced_or_partnered 1, signals_only 14, none_found 50, unknown 5. Group A: 4 in_house, 12 signals_only, 50 none_found, 4 unknown. Group B: 3 in_house, 1 outsourced_or_partnered, 2 signals_only, 1 unknown, so the seven MNC accounts show proportionally far more in-house capability.
- **R&D intensity** confirms the earlier India dossier: most Indian accounts disclose well under 2% of revenue. R&D figures are frequently standalone while revenue is consolidated, and some include one-off capex (Deepak Nitrite: INR 133.18 crore of which INR 102.85 crore is the new R&D centre, recurring INR 30.33 crore; confirmed from the company's annual report). Several flags of this kind are in `account-db/qa-report.md` section 7.
- **Segment ranking** from the market model: S3 agrochemical stability first, S5 pharma process chemistry a close second, then S4, S2, S1. See `capability/market-size-bottom-up.md` section 8 and the review in section 11 before relying on the order.

## 5. Known weaknesses

1. **Group B is thin.** Only 7 of 35 MNC accounts were researched, and 28 have no evidenced India R&D site. Of the seven, Merck KGaA has no India site and Bayer's is a formulation lab in a separate entity. Treat group B as unfinished.
2. **Computational capability is under-searched.** 73 of 77 researched accounts record exhausted search budget or credits in `gaps`, 24 have no OpenAlex count, and 49 of the 50 `none_found` results carry such a note. `none_found` means not found with the effort spent, not absent.
3. **Patent counts are missing for all 77 researched accounts.** Patent sources refused automated access or asked for keys, and the agents were told not to bypass that. Only 18 problem rows come from patent text, 12 of them unverified. "Patent activity in our wedge" from the original brief is therefore not delivered.
4. **"Named owner" is generous.** Any listed person counts in `n_named_people`, and the `owns` field is blank in 90 of 227 people rows. The rows include a CIO, quality heads and a seed-research head. Only rows whose `owns` text names a problem area, held by an R&D, technology or process head, are real problem owners. 17 of 36 trusted-node links are an alumnus in a leadership biography, which is not an introduction path.
5. **Problem rows are mixed in kind.** 83 of 198 are inferred from a product list or a regulation rather than stated by the company, and many stated ones are formulation or process-engineering items. Use `problem_type` to filter.
6. **Segment tags are loose in places** (for example Hikal and Anupam Rasayan in S2, Eurofins in S3). The red-team list is in `capability/market-size-bottom-up.md` section 11.
7. **Some sources could not be opened.** SRF's and Zydus's annual-report hosts fail TLS verification, so their figures (SRF R&D INR 165 crore, Zydus INR 2,273 crore) are marked unverifiable and should be replaced from an exchange archive. The EU Industrial R&D Investment Scoreboard (2025 edition) returned HTTP 403, so group-B parent R&D comes from annual reports instead (`account-db/eu_scoreboard.SOURCE.txt` has the one-line manual fix). The current DSIR list of recognised R&D units was blocked; the 2024 directory used for the universe estimate was read from a university mirror of the DSIR publication.
8. **Single snapshot.** Everything is as of 2026-11-03. Leadership roles change; re-verify a person before any outreach.

## 6. Access and compliance notes

Agents were instructed to use ordinary, honestly identified requests and to record a blocked source as blocked, never to disguise a client, create accounts or solve CAPTCHAs. Two things happened that you should know:
- Ten of the 186 agents each had at least one tool call refused by the permission classifier as bot-check circumvention. They were typically retries against a site that had already refused automated access, some with altered User-Agent strings (the EU Scoreboard download is one), some plain WebFetch or Firecrawl retries. I have not audited every refused call. A refused call returns nothing, so none of them contributed data.
- One red-team agent fetched about ten public annual-report PDFs and two dataset PDFs (Sun, Dr. Reddy's, Lupin, PI, Alembic, Divi's, Coromandel, Aarti, Sumitomo, Atul, the DSIR directory mirror and the PLI report) with a Chrome-style User-Agent string, to spot-check database rows. None of those sources had blocked it first and nothing was refused, but it is not what the instructions said. Those fetches fed only the review; the database values come from the researcher and verifier agents.

Personal data: only professional name, role and the public source for that role are stored. The validator rejects emails and phone numbers; none appear in any output.

## 7. Updating it

- **Add or refresh a company.** Write a record in the shape of any file in `account-db/final/`, run `python3 -I tools/validate_record.py <file>` until it prints OK, have a second pass check every claim (`tools/list_claims.py`, then `tools/merge_verdicts.py`), and save it in `account-db/final/`.
- **Rebuild the tables.** `tools/build_tables.py` reads `final/`, `raw/`, `discovery/` and `patents/` relative to the folder above `tools/`, and writes `out/`. Its spreadsheet step needs a Python with openpyxl at `account-db/venv/bin/python`.
- **Do not overwrite `target-accounts.xlsx` blindly.** The build writes a fresh workbook with the data sheets only; the `Assumptions` and `Model` sheets live in the delivered file. Copy the new CSVs over, or re-add those two sheets after a rebuild.
- **Re-run a source.** `tools/annual_report.py` fetches an annual-report PDF from a URL you found and extracts R&D and revenue lines; `tools/researcher_db.py` and `tools/openalex_company.py` produce the computational-chemistry counts.

## 8. What to do next, in order

1. Research the 28 group-B and 28 S5 tier-B companies to the same standard, starting with the S5 names that are large API and CDMO makers (Laurus, Piramal Pharma, Aurobindo, Hetero, MSN, Neuland, Cohance).
2. Re-run computational-capability detection for all accounts under one equal budget, and obtain patent counts for S2 and S4 first.
3. Replace the unverifiable SRF and Zydus figures from exchange filings, and drop the inferred-only problem rows from any "strict" count.
4. Use the trusted-node links that are real collaborations (not alumnus-only) to order warm introductions through CSIR-NCL and ICT Mumbai, before any blind-test offer goes out.

## Sources

Per-claim sources are in `target-accounts-evidence.csv`. Method inputs: `industry/india-sector.md` (annual-report annexure method, R&D benchmarks), `industry/data-sources.md` (source atlas), `industry/rnd-economics.md` (buyer map), `assets/operations-data.md` (researcher database). Segment definitions and decisive properties follow the user brief of 2026-11-03.
