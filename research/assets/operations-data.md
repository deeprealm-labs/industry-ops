# Asset audit — `/home/mk/deeprealm/operations`

**What this is:** a forensic inventory of the data the Kanad "operations" repo actually
collected, verified by reading the source, querying the SQLite files, re-running the test
suite and the verification module, and recovering deleted artifacts from git history.

**Audit date:** 2026-09-10 (filesystem inspected 2026-09-10/11 IST).
**Auditor's rule:** every number below came from `sqlite3`, `wc`, `du`, `git`, `python` or
`pytest` executed against the tree. Claims from `CLAUDE.md`, `AGENTS.md` and
`docs/market-research.md` are labelled as claims and checked against the data.

---

## 1. Headline findings

| # | Finding | Evidence |
|---|---------|----------|
| 1 | The researcher database is **real and substantial**: 269,774 deduplicated researcher rows in a 148 MB SQLite file, queryable today. | `SELECT COUNT(*)` on `data/exports/researchers_latest.db` |
| 2 | **Zero (0) of those 269,774 rows carry a verified email address.** `email`, `email_source` and `email_confidence` are 100 % NULL. | three `SUM(... IS NOT NULL)` aggregates |
| 3 | The 58,398 `email_guess` values that do exist are **produced by a broken substring matcher** and are largely wrong. 0 of 22 guesses matched the address actually used for that person. | `pipeline/email_patterns.py:198-208`, join of segment CSV against `sent_log.jsonl` |
| 4 | **The industrial track collected no data at all.** `industrial/` was a hand-written `targets.yaml` plus an empty `sources/`. `data/industrial/` only ever contained a `.gitkeep`. | `git ls-tree -r 0106d4c \| grep data/industrial` |
| 5 | Both `industrial/targets.yaml` and `investors/targets.yaml` — plus all investor scraper code and scraped data — **were deleted from the working tree** on 2026-06-04 (commit `066ff22`) and survive only in git history. | `git show --stat 066ff22` |
| 6 | `data/processed/` is **empty**; all 51 raw source JSONs are **gone**. The pipeline cannot be re-run from its intermediate state; `pipeline/verify.py` errors out on a missing input. | `ls data/processed`, live run of `python -m pipeline.verify` |
| 7 | **`quality_report.json` has never existed** — not on disk, not anywhere in git history. The "quality report" in the record is 3 lines of log output. | `find /home/mk -name 'quality_report*'`; `git log --all --name-only` |
| 8 | **22 outreach emails were sent**, on 2026-07-07, all accepted by the Resend API. There is **no reply, open, click or bounce tracking of any kind**. Response signal: none recorded. | `outreach/sent_log.jsonl`, `outreach/send_outreach.py` |
| 9 | The "~400–500K researchers" figure is a **TAM estimate from a market-research doc**, not a harvest count. The harvest was 319,538 raw → 269,774 deduped. | `docs/market-research.md`; `logs/process_20260604_0252.log` |
| 10 | Everything data-bearing is **frozen at 2026-06-04**. No scheduler runs this repo; the cron/OpenClaw schedules in `AGENTS.md` are aspirational. | `crontab` absent, `systemctl --user list-timers` shows only `dirac-*` |

---

## 2. Repository shape and freshness

`du -sh` on the tree: **1.8 GB**, but that number is misleading.

| Path | Size | Notes |
|------|------|-------|
| `dashboard/` | 422 MB | includes `node_modules/` (~130 MB) and a duplicate DB in both `public/` and `dist/` |
| `data/exports/` | 249 MB | one CSV (112 MB) + one SQLite (148 MB) |
| `outreach/` | 1.6 MB | 76 dossiers + campaign JSON + workflow scripts |
| `logs/` | 576 KB | two files, both 2026-06-04 |
| `pipeline/` | 372 KB | 18 Python modules incl. `__pycache__` |
| `docs/` | 124 KB | mostly one 88 KB plan file |
| `tests/` | 228 KB | 14 test files |
| `data/processed/` | **4.0 KB (empty)** | |
| `data/raw/` | 20 KB | a single 13.6 KB CSV |

The 148 MB SQLite exists **three times** — `data/exports/researchers_latest.db`,
`dashboard/public/researchers.db`, `dashboard/dist/researchers.db` — all with identical
MD5 `b735dd8e0d4c6612e864453d8965fe37`. That is 444 MB of the 1.8 GB. A stale 27 MB
`data.json` (from the older 100,028-row era) also ships in both `public/` and `dist/`
although nothing reads it any more (`useData.js` fetches `/researchers.db` only).

**Timeline (mtimes and git):**

| Date (2026) | Event |
|-------------|-------|
| Apr 05 | 12 commits in one night: pipeline, sources, scoring, quality, verify, Hunter/Apollo, first dashboard, first 100 K DB |
| May 11 | `0106d4c` — industrial + investor tracks added; investor scrape run; 450-invite CSV |
| Jun 04 01:42–02:52 | OpenAlex expansion run (23 topics × 12,000 authors) |
| Jun 04 02:52–02:53 | 20-second enrich→score→quality→export run producing today's DB |
| Jun 04 14:45 | `066ff22` — pipeline expanded to 270 K; **industrial/investor code and data deleted**; large artifacts untracked |
| Jun 11 21:07 | `data/raw/kanad_segment_76.csv` written (the 76-person Indian shortlist) |
| Jun 13 | 76 researcher dossiers generated + 3 correction sweeps + QA report (last commit `b6641ab`, 22:50 IST) |
| Jul 07 01:30 | 22 outreach emails sent |
| Jul 11 01:07 | `kanad_painkiller_strategy.md` last edited — last write of any kind |

**Data age as of 2026-09-10: 98 days.** OpenAlex author records (h-index, works count,
last publication year, affiliation) drift continuously, so every metric in the DB should be
treated as a June 2026 snapshot.

---

## 3. The researcher database — the one real asset

### 3.1 Physical facts

- File: `/home/mk/deeprealm/operations/data/exports/researchers_latest.db`
- 147,947,520 bytes (36,120 pages × 4,096 B), written 2026-06-04 03:27
- One table `researchers`, 22 columns, 4 indexes (`kanad_score`, `primary_field`, `country`, `h_index`)
- **269,774 rows**
- CSV twin: `researchers_latest.csv`, 112,139,678 bytes, 269,785 physical lines (header + embedded newlines inside quoted affiliation blobs)
- Schema DDL lives at `data/schema/researcher.sql` (842 B) and matches the DB exactly

### 3.2 Field fill rates (n = 269,774)

| Column | Non-empty | Fill % | Comment |
|--------|----------:|-------:|---------|
| `name` | 269,774 | 100.0 % | |
| `topics` | 269,774 | 100.0 % | JSON array, always present |
| `kanad_score` | 269,774 | 100.0 % | |
| `profile_url` | 249,819 | 92.6 % | almost all `openalex.org/A…` |
| `works_count` | 249,818 | 92.6 % | |
| `h_index` > 0 | 239,880 | 88.9 % | |
| `citation_count` > 0 | 239,880 | 88.9 % | |
| `openalex_id` | 238,122 | 88.3 % | |
| `primary_field` | 234,614 | 87.0 % | 35,160 null |
| `affiliation` | 234,415 | 86.9 % | 27,512 distinct strings |
| `country` | 225,229 | 83.5 % | 44,545 blank; 190 distinct codes |
| `orcid` | 148,470 | 55.0 % | |
| **`email_guess`** | **58,398** | **21.6 %** | pattern-generated, see §3.5 |
| `semantic_scholar_id` | 14,227 | 5.3 % | |
| `last_publication_year` | 13,675 | 5.1 % | **breaks the recency score, see §3.4** |
| **`email`** | **0** | **0.0 %** | |
| **`email_source`** | **0** | **0.0 %** | |
| **`email_confidence`** | **0** | **0.0 %** | |
| `google_scholar_id` | 0 | 0.0 % | the `scholarly` path never produced anything |

Derived: 146,285 rows (54.2 %) have ORCID **and** affiliation **and** h-index > 0 — that is
the genuinely usable, identity-resolved core.

### 3.3 Provenance and source mix

`fetched_at` is useless as provenance: **every row carries a timestamp inside a 2.8-second
window** (`2026-06-04T02:53:01.659721` → `02:53:04.480098`). It records the moment of
export, not the moment of fetch. There is no per-record acquisition date anywhere.

`sources` (JSON array) distribution:

| Sources | Rows | Share |
|---------|-----:|------:|
| `["openalex"]` only | 230,059 | 85.3 % |
| `["semantic_scholar"]` only | 11,438 | 4.2 % |
| `["pubmed"]` only | 10,360 | 3.8 % |
| `["arxiv"]` only | 4,824 | 1.8 % |
| `["crossref"]` only | 4,684 | 1.7 % |
| **≥ 2 sources (all combos)** | **8,409** | **3.1 %** |

So the "multi-source cross-referenced" framing is thin: 96.9 % of records are
single-source, and 85 % come from OpenAlex alone. The intake run confirms it — the
`openalex_expand` log ends with `Total: 276000 author records saved` across 23 topics at a
flat 12,000 cap each; the other five sources contributed 43,538 records combined.

**Enrichment arithmetic** (from `logs/process_20260604_0252.log`):
`319,538 raw → 269,774 deduped` (15.6 % collapse), 51 raw JSON files loaded, whole
enrich→score→quality→export chain ran in **19.8 seconds**.

Dedup logic (`pipeline/enrichment.py:47`) is ORCID-first, then `name|affiliation[:30]`.
I checked whether it left obvious misses: **0 duplicate-ORCID groups remain**, and 0
same-name groups mix an ORCID-bearing row with an ORCID-less row. The 6,953 repeated
lowercase names (18,550 rows) are overwhelmingly genuine homonyms — e.g. three distinct
`A. Ghosh` records at SVNIT Surat, GB Pant University and IACS, each with its own ORCID.
**The dedup is sound.** This is the one place where the code is better than it looks.

### 3.4 Scoring

`kanad_score` (0–100) = topic tier (40) + recency (20) + influence (20) + accessibility (10)
+ quantum-keyword overlap (10), per `pipeline/scoring.py`.

| Bucket | Rows |
|--------|-----:|
| 80–100 | 78 |
| 60–79 | 19,940 |
| 40–59 | 134,693 |
| 20–39 | 110,153 |
| 0–19 | 4,910 |

Max observed score is **88** (17 rows); nothing reaches 90+. Two structural defects:

1. **Recency is fictional for 94.9 % of rows.** `last_publication_year` is populated for
   only 13,675 records, and only 5,668 are ≥ 2024. The scorer's `else` branch grants a flat
   **+8 of 20** to every record with no year — so 256,099 researchers received a recency
   score that encodes nothing about whether they are still active.
2. **Accessibility is dead weight.** `+5 if record.get("email")` never fires, because no
   record has an email. Max achievable accessibility is 5/10 (ORCID +3, profile_url +2).

Net effect: the score is roughly "topic tier + h-index band + a constant". It is a usable
coarse filter, not a ranked lead list.

Actionable slices:

| Slice | Rows |
|-------|-----:|
| score ≥ 60 | 20,018 |
| score ≥ 60 **and** has an affiliation | 19,999 |
| score ≥ 60 **and** has an `email_guess` | 6,152 |
| country = IN | 9,035 |
| country = IN **and** score ≥ 60 | 550 |
| last publication ≥ 2024 | 5,668 |

### 3.5 The email problem — the single biggest defect

There are no emails. There is an `email_guess` column, and it is worse than empty because
it looks like data.

`pipeline/email_patterns.py:198-208` maps affiliation → domain by naive substring match over
an insertion-ordered dict of ~170 institutions:

```python
for inst, domain in INSTITUTION_DOMAINS.items():
    if inst.lower() in affiliation.lower():
        return domain
```

Consequences I verified in the DB:

| Pathology | Rows affected |
|-----------|--------------:|
| `"Indian Institute of Technology": "iitb.ac.in"` — a blanket rule sending **every** IIT to IIT Bombay | 757 non-Bombay IIT rows guessed `@iitb.ac.in` |
| `"UCL"` matches the substring in **nuc·l·ear** — "Saha Institute of *Nuclear* Physics" → `ucl.ac.uk` | 823 of 1,104 `@ucl.ac.uk` guesses; 924 (84 %) have no "University College London" in the affiliation at all |
| `"MIT"` matches **A·mit·y** and "MIT World Peace University" | 68 Amity rows → `@mit.edu`; only 533 of 1,239 `@mit.edu` guesses have MIT/Massachusetts in the affiliation (**57 % wrong**) |
| `"NIST"` matches **Mi·nist·ry** — "Ministry of Education", "Ministry of Agriculture and Rural Affairs", "Ministry of Health and Welfare" | only 511 of 1,523 `@nist.gov` guesses are real NIST (**66 % wrong**) |

The decisive test: the 76-row Indian shortlist (`data/raw/kanad_segment_76.csv`) has 76
guesses, **69 of them `@iitb.ac.in`**. Joining it against the 22 addresses actually emailed:

| Person | Pipeline guess | Address actually used |
|--------|----------------|-----------------------|
| Pratim Kumar Chattaraj | `pratim.chattaraj@iitb.ac.in` | `pkc@chem.iitkgp.ac.in` |
| Thalappil Pradeep | `thalappil.pradeep@iitb.ac.in` | `pradeep@iitm.ac.in` |
| G. Narahari Sastry | `narahari.sastry@iitb.ac.in` | `gnsastry@bt.iith.ac.in` |
| Sourav Pal | `sourav.pal@ucl.ac.uk` | `sourav.pal@ashoka.edu.in` |
| Shaikh M. Mobin | `shaikh.mobin@iitb.ac.in` | `xray@iiti.ac.in` |
| … (all 22) | … | … |

**Exact matches: 0 / 22.** Every working address was found by the *dossier agents* doing web
research on individual people — not by the pipeline. The pipeline's contact-discovery layer
has a demonstrated 0 % hit rate on its own flagship segment.

`sources/hunter.py` and `sources/apollo.py` exist (5.0 KB and 4.7 KB, both dated
2026-04-05), are wired to write `email`/`email_source`/`email_confidence`, and both gate on
`kanad_score >= 50`. `HUNTER_API_KEY` and `APOLLO_API_KEY` are present in `.env`. But
`email_source` is NULL in all 269,774 rows: **neither finder has ever been run against the
corpus.** Same for ORCID's public-email field — `orcid.py` normalises `"email": None`.

### 3.6 Quality — claimed vs. measured

The record in `logs/process_20260604_0252.log` is three lines:

```
Quality report: 269774 total, 229 with issues, 269774 clean
  name_too_short: 227
  name_too_long: 2
```

`pipeline/quality.py` only checks three things (empty name, `len(name) < 3`, `len(name) > 100`,
missing `sources`) and only *drops* a record for a missing name — which is why "229 with
issues" and "269774 clean" are both true and the report is nearly vacuous.

The serious module is `pipeline/verify.py` (21.6 KB, 11 checks, A–F grade, JSON report). It
has **never produced its report**: `quality_report.json` appears nowhere on disk or in git,
and running it today fails immediately —

```
ERROR Input file not found: .../data/processed/researchers_scored.json
```

So I reconstructed the 269,774 records from the SQLite and ran `run_verification()` directly.
**Result — the first real quality report this dataset has ever had:**

```
Grade: A       Total issues: 1,224   (critical 0 / warning 1,224 / info 0)

[PASS] schema           269,774 ok /       0 bad
[FAIL] names            269,724 ok /      50 bad
[FAIL] affiliations     233,726 ok /     689 bad
[FAIL] orcid            148,431 ok /      39 bad
[PASS] scores           269,774 ok /       0 bad
[FAIL] duplicates       269,344 ok /     430 bad
[FAIL] primary_fields   108,124 ok / 161,650 bad
[PASS] country_codes    225,229 ok /       0 bad
[PASS] h_index          249,806 ok /       0 bad
[PASS] emails                 0 ok /       0 bad
[PASS] cross_source       8,409 ok /       0 bad
```

Reading it honestly:

- **Grade A is real but shallow.** 0 critical issues, and the warnings are 0.45 % of rows.
- **`primary_fields` 161,650 "bad" is a stale-code artifact, not a data defect.**
  `verify.py:29` still lists only the original 7 topic names; the June run classifies into
  23. Sixteen legitimate field labels are flagged as unexpected. Fix the constant, the
  check passes.
- **`emails 0 ok / 0 bad (0.0 %)` is the tell** — the email check has nothing to grade.
- 50 non-person names survived: `"LIGO Scientific Collaboration"`, `"The MolSSI QCArchive
  Team"`, `"Department of Materials Science"`, `"International Advisory Committee"`,
  `"Nuffield Advanced Physics team"`, `"Basov Group"`, plus mojibake (`"E. JULIÃ"`,
  `"Bjarni Ãsgeirsson"` — Latin-1/UTF-8 double-decoding).
- 4,088 affiliations exceed 120 characters because OpenAlex hands back the whole raw address
  block — Chattaraj's affiliation string includes his postal address, phone numbers *and his
  real email* (`pkc@chem.iitkgp.ac.in`). **An affiliation-string email extractor would have
  beaten the entire pattern-guessing module.** That is a free, immediate win for any future
  pipeline.

---

## 4. `data/raw/`, `data/processed/`, `data/exports/` — what survives

| Directory | State |
|-----------|-------|
| `data/raw/` | **1 file**: `kanad_segment_76.csv` (13,598 B, 2026-06-11) — 76 Indian researchers, scores 50–80, h-index 30–106 (mean 39.7), 0 emails, 76 guesses, 8 with no `primary_field`. All 51 raw source JSONs (~8 M lines: 23 OpenAlex topic files @ 12,000 authors, 7 Semantic Scholar, 6 PubMed, 8 CrossRef, 7 arXiv) were deleted at commit `066ff22`. |
| `data/processed/` | **Empty.** `researchers_enriched.json`, `researchers_scored.json`, `researchers_clean.json` all gone. `quality_report.json` never existed. |
| `data/exports/` | 2 files, both 2026-06-04 03:27: the 148 MB SQLite and the 112 MB CSV. No JSON export, no dated snapshots, no history. |
| `data/schema/` | `researcher.sql`, 842 B — accurate. |
| `data/investors/` | **Does not exist on disk.** Recoverable from `git show 0106d4c:…` (see §5). |
| `data/industrial/` | **Does not exist on disk**, and in git contained only `.gitkeep`. |

`.gitignore` now excludes `data/raw/`, `data/processed/`, `data/exports/`, `logs/` and the
investor sub-trees. `CLAUDE.md` still says the opposite ("**Gitignore reality:** … `data/raw/`,
`data/processed/`, `data/exports/` are currently **tracked in git**") — that paragraph is
stale by three months.

**Practical consequence:** the pipeline is not restartable from its own state. Re-deriving
`researchers_scored.json` means re-fetching ~319 K records from five APIs, or reconstructing
it from the SQLite (which is what I did — it works, and is the cheap path).

---

## 5. The curated target lists — the seed of the new direction

Both files were deleted from the working tree on 2026-06-04. Recover with:

```bash
cd /home/mk/deeprealm/operations
git show 0106d4c:industrial/targets.yaml > industrial-targets.yaml   # 428 lines, 79 entries
git show 0106d4c:investors/targets.yaml  > investors-targets.yaml    # 660 lines, 96 entries
```

### 5.1 `industrial/targets.yaml` — 79 companies, 9 sectors

This is the closest thing in the repo to the new direction: a hand-picked map of who
actually does computational chemistry and materials R&D. Every entry carries
`country`, `priority` (1–3), and most carry `domains` (for email enrichment); the
higher-priority ones carry `rationale` and `patent_keywords`.

| Sector | n | Companies |
|--------|--:|-----------|
| **pharma** | 17 | Pfizer, Merck (MSD), Eli Lilly, Bristol-Myers Squibb, J&J Innovation, Vertex, Moderna, Roche/Genentech, Novartis, AstraZeneca, GSK, Sanofi, Boehringer Ingelheim, Bayer, Takeda, **Sun Pharma (IN)**, **Dr. Reddy's (IN)** |
| **biotech_ai** | 8 | Schrödinger *(flagged "competitive intel, not buyer")*, Recursion, Isomorphic Labs, Insilico Medicine, Atomwise, Exscientia, Iambic Therapeutics, Valence Labs |
| **aerospace** | 6 | Boeing, Lockheed Martin, Northrop Grumman, Airbus, Rolls-Royce, Safran |
| **gov_labs** | 4 | NASA (Ames/Glenn/JPL), DLR, **ISRO**, US national labs (ORNL, LANL, NREL, Argonne, LBNL, NIST) |
| **materials** | 14 | BASF, Dow, DuPont, 3M, Corning, Covestro, Evonik, Solvay, Saint-Gobain, Mitsubishi Chemical, Sumitomo Chemical, Asahi Kasei, **Reliance Industries (IN)**, **Tata Chemicals (IN)** |
| **catalysis** | 4 | Johnson Matthey, Honeywell UOP, Clariant, Albemarle |
| **semiconductors** | 6 | Intel, TSMC, Samsung SAIT, Applied Materials, Lam Research, ASML |
| **batteries_energy** | 6 | QuantumScape, Solid Power, Sila Nanotechnologies, Form Energy, CATL, LG Energy Solution |
| **quantum_hardware** | 14 | IBM Quantum, Google Quantum AI, Quantinuum, IonQ, PsiQuantum, Rigetti, Atom Computing, QuEra, Pasqal, Xanadu, D-Wave, Quantum Brilliance, Alpine Quantum Technologies, **QpiAI (IN)** |

Priority-1 (highest fit, 20 entries): Pfizer, Merck, Eli Lilly, Roche/Genentech, Novartis,
AstraZeneca, GSK, Boehringer Ingelheim, Schrödinger, Recursion, Isomorphic Labs, Lockheed
Martin, US national labs, BASF, Dow, Johnson Matthey, IBM Quantum, Google Quantum AI,
Quantinuum, IonQ.

The file's header block also names the intended free enrichment sources — **USPTO
PatentsView API** (free, no key, `search.patentsview.org`), **EPO OPS** (free tier,
registration), **Lens.org** free API, company R&D/careers pages, conference speaker rosters
(ACS, AIChE, MRS, APS, ICQE), Apollo.io/Hunter.io free tiers, public LinkedIn. **None of
these were ever implemented** — `industrial/sources/` contained a single `.gitkeep`.

**Assessment for the pivot:** this list is a decent seed of *who to study*, but it was built
as a "who might buy quantum-chemistry software" list. The pivot needs a different axis —
who buys/makes/ships *molecules and materials*, their plants, their supply chains, their
CDMO/CRO partners. Reliance, Tata Chemicals, Sun Pharma, Dr. Reddy's are in here; Aarti
Industries, Divi's Labs, SRF, PI Industries, UPL, Deepak Nitrite, Lonza, Catalent, Thermo
Fisher, Merck KGaA/MilliporeSigma, Sigma-Aldrich, TCI, Evotec, WuXi are not. Treat it as a
40 %-complete starting frame, not a finished universe.

### 5.2 `investors/targets.yaml` — 96 entries, 14 groups

| Group | n | Examples |
|-------|--:|----------|
| quantum_specialist | 5 | Quantonation, QDNL Participations, 2048 Ventures, Quantum Wave Fund *(flagged: domain parked/for sale)*, Quantum.Tech Capital |
| deep_tech_us | 14 | Lux Capital, DCVC, Playground Global, Founders Fund (Seed), Khosla, 8VC, NfX, Pillar, Pear, Susa, Refactor, Fifty Years, Initialized, Boost VC |
| deep_tech_eu | 13 | Plural, Atomico, IQ Capital, Amadeus, Hoxton, Octopus, LocalGlobe, Hadron, HV Capital, HTGF (€600 K typical), Cherry, Speedinvest, EQT Ventures |
| deep_tech_asia | 11 | **Speciale Invest (IN, $500K–$2M, QNu Labs)**, **pi Ventures (IN)**, Endiya, IvyCap, Blume, Prime VP, 3one4, Inflection Point, Indian Angel Network, Walden Intl, SBVA |
| deep_tech_other | 3 | Real Ventures, Radical Ventures, Australian Quantum Capital |
| strategic_pharma | 8 | Pfizer Ventures, Merck GHI Fund, Novartis Venture Fund, Roche Venture Fund, Bayer Leaps, Boehringer Ingelheim VF, AstraZeneca BioVentures, GV Life Sciences |
| strategic_materials_chem | 3 | BASF Venture Capital, Dow Venture Capital, Mitsubishi Chemical CVC |
| strategic_aerospace_defense | 5 | In-Q-Tel, Airbus Ventures, Lockheed Martin Ventures, Boeing HorizonX, Booz Allen Ventures |
| strategic_tech | 4 | Intel Capital, Samsung NEXT, Samsung Catalyst, M Ventures (Merck KGaA) |
| accelerators | 8 | Y Combinator ($500 K), Techstars ($120 K), CDL Quantum, Duality (UChicago+Argonne), IndieBio ($525 K), Berkeley SkyDeck, Hardware Club, Antler |
| grants_us | 6 | NSF SBIR/STTR ($275 K Ph-I / $1–2 M Ph-II), DOE SBIR QIS ($200 K / $1.6 M), DARPA, ARPA-H, ARPA-E, NIH SBIR |
| grants_eu | 6 | EIC Accelerator (up to €2.5 M grant + €15 M equity), Horizon Europe Cluster 4, EUREKA Eurostars, Innovate UK, BMBF Quantum, France 2030/Bpifrance |
| grants_other | 4 | Israel Innovation Authority, NEDO (JP), NRF Singapore, NRC IRAP (CA) |
| **grants_india** | 6 | BIRAC (₹50 L–₹1 Cr typical), DST TDB/NIDHI Prayas/SEED, MeitY TIDE 2.0, ANRF, iDEX, **National Quantum Mission (₹6,000 Cr)** |

The check-size and grant-quantum figures are as recorded in the file (as of 2026-05-11) and
were not independently re-verified in this audit.

### 5.3 What the investor scraper actually harvested

Commit `0106d4c` contains 76 raw HTML/XML captures across **25 organisations**, and three
processed outputs:

| Artifact | Content | Yield |
|----------|---------|-------|
| `data/investors/processed/team_pages.json` | 147 people scraped from fund team pages | names + titles; a handful of LinkedIn/Twitter |
| `data/investors/processed/edgar.json` | SEC EDGAR Form D officers | Lux Capital (Peter Hebert, Josh Wolfe), Playground Global (Andrew E. Rubin, Peter Barrett), Merck GHI |
| `data/investors/exports/investors_contacts.csv` | merged contact sheet | **153 person-rows across only 13 of 96 funds (13.5 % coverage)** |
| `data/investors/manual_review/*.txt` | 13 failure stubs — "No structured people extracted. Likely JS-rendered" | Plural, pi Ventures, Speciale Invest, Novartis VF, BI VF, Merck GHI, NSF SBIR, DOE SBIR, DST-TDB, EIC, CDL, Quantum Wave, BASF VC |

Fill rates on `investors_contacts.csv` (153 rows): **email 0**, LinkedIn 8, Twitter 5,
title 103. Coverage was concentrated: Playground Global 40, Founders Fund 28, IQ Capital 20,
Lux 12, Airbus Ventures 10 — with junk rows like `"Get Connected"` surviving the name filter.

**Lesson for the new pipelines:** the generic team-page scraper (`team_pages.py`, 528 lines,
BeautifulSoup + heuristics + junk-name/junk-email blocklists + 1 RPS + polite UA) works on
static marketing sites and fails on modern JS-rendered ones — 13 of 25 targets fell through
to manual review. Any industrial-intelligence scraper aimed at corporate sites will hit the
same wall and needs a headless-browser tier from day one.

---

## 6. Outreach — what was actually sent, and what came back

### 6.1 The 76 dossiers (2026-06-13)

`outreach/indian_top_researchers/` — 76 markdown dossiers (7.1–12.0 KB each, ~740 KB total),
a 228 KB `index.json`, a 18.6 KB `README.md` and a 10.6 KB `_QA_REPORT.md`.

| Metric | Value |
|--------|------:|
| Dossiers | 76 / 76 complete |
| Total cited sources | **537** (min 4, max 11, mean 7.1 per dossier) |
| Kanad-fit rating | strong 4 · moderate 14 · adjacent 44 · weak 14 |
| Confidence | high 73 · medium 3 |
| **Affiliation corrections found** | **26 of 76 (34 %)** — the DB's affiliation was wrong or stale |
| QA outcome | 70 clean · 7 flagged (all 7 later resolved by 2 correction sweeps) |

The QA report is unusually honest and is the strongest process artifact in the repo. It
caught, in the model's own generated dossiers: a wrong ORCID resolving to a different
person; an OpenAlex record conflating 3+ authors; a paper misattributed; an invented
`MolecularBuilder.lattice()` API; a claimed "charge-transfer character tagging" feature that
does not exist in Kanad; and a genome-assembly claim unsupported by its own cited arXiv
paper. Corrections were applied across 45 + 30 dossiers and verified by grep.

**The 34 % affiliation-error rate is a hard number worth carrying into the pivot:** OpenAlex
"last known institution" was wrong or out-of-date for one researcher in three. Any
industrial dataset built on a similar single source will need the same
verify-before-you-act discipline.

### 6.2 The campaign

- `outreach/campaign_recipients.json` — 64,441 B, **22 recipients**, all `confidence: high`,
  mean body length 175 words. Built by `build_recipients.py`, which scrapes drafted emails
  out of four Claude Code agent transcripts in `/tmp/…/tasks/*.output` — a fragile,
  non-reproducible provenance chain (those temp files are almost certainly gone).
- Only 22 of the 76 dossiers became emails, because only four drafting-agent output files
  were listed. Slugs sent: 01, 02, 03, 05, 07, 09, 10, 12, 13, 18, 19, 20, 21, 23, 24, 25,
  27, 29, 31, 33, 34, 35.
- `outreach/sent_log.jsonl` — 22 lines, 4,330 B, written 2026-07-07 01:30 IST.
  **22 sent, 0 failed, 22 unique addresses**, each with a Resend message UUID.
- Transport: `send_outreach.py` → `POST https://api.resend.com/emails`, 1.5 s delay,
  dry-run by default, resumable via the log. From/reply-to `mk@deeprealm.in`.

### 6.3 Response signal: **none**

This is unambiguous. `ok: true` in the log means *Resend accepted the API call* — it is not
delivery, not an open, not a reply. There is:

- no Resend webhook handler anywhere in the repo;
- no `delivered` / `opened` / `clicked` / `bounced` / `complained` field in any file;
- no reply log, no IMAP poller, no CRM record, no follow-up file;
- no second send, no sequence, no unsubscribe list.

The `EMAIL_GUIDE.md` says "Reply-To is a monitored inbox" — monitored by a human in Gmail,
with nothing written back into the repo. **Whatever the 22 emails produced, it was never
captured. There is zero measurable outcome data from the entire outreach effort.**

### 6.4 A second, larger channel (recoverable from git only)

`git show 0106d4c:data/exports/kanad_launch_invites_450.csv` — **450 rows** with **real
email addresses** (not guesses): 103 US, 39 CN, 30 DE, 28 IT, 24 JP, 20 FR, 19 IN;
fields dft_chemical_physics 211, computational_materials_science 200,
quantum_computational_chemistry 39. 56 are free-mail (50 gmail.com). Provenance is
unexplained — the current DB has no emails, and no source module extracts them, so these
most likely came from an ad-hoc extraction (plausibly from CrossRef/PubMed corresponding-author
fields or affiliation strings) that was never folded back into the pipeline. There is no log
of whether these 450 were ever invited via the Kanad Operations API. **This CSV is the only
bulk list of verified real academic emails in the entire repo and it is sitting in a deleted
git blob.**

---

## 7. Dashboard

`dashboard/` — Vue 3 + Vite + `sql.js`, no backend. `useData.js` fetches
`/researchers.db` (148 MB) plus `sql-wasm.wasm` (660 KB) into the browser and runs SQL
client-side, deliberately avoiding pulling 270 K rows into JS memory. Six components
(Overview, Researchers, Segments, Demographics, ResearcherDetail, Sidebar), 335 KB built JS,
20 KB CSS, last built 2026-06-04 14:31.

It works, and it is the right architecture for a static intelligence dashboard. Two defects:
the **148 MB initial download** is punishing on anything but a fast connection, and the
**stale 27 MB `data.json` (100,028 records, superseded) still ships in `dist/`** — 27 MB of
dead payload that nothing reads.

---

## 8. Code and tests

| Module | LOC-ish | State |
|--------|--------:|-------|
| `pipeline/verify.py` | 21.6 KB | Most thorough module. 11 checks, A–F grade. **Never run to completion; input file gone; `EXPECTED_PRIMARY_FIELDS` stale.** |
| `pipeline/email_patterns.py` | 11.3 KB | **Broken** (§3.5) |
| `pipeline/sources/*.py` | 8 modules, ~37 KB | openalex/semantic_scholar/pubmed/crossref/arxiv used; orcid, google_scholar, hunter, apollo effectively unused |
| `pipeline/enrichment.py` | 4.4 KB | Correct; dedup verified sound |
| `pipeline/scoring.py` | 4.1 KB | Works, but two inputs are structurally missing (§3.4) |
| `pipeline/quality.py` | 3.2 KB | Near-vacuous (3 name checks) |
| `pipeline/export.py` | 4.7 KB | Works |
| `pipeline/rate_limiter.py` | 537 B | Simple, correct min-interval limiter. Configured: OpenAlex 10 RPS, CrossRef 5, PubMed 3, ORCID 2, Semantic Scholar 1, arXiv 1, Scholar 0.2 |
| `investors/sources/team_pages.py` | 528 lines *(git only)* | Generic team-page scraper, 13/25 failure rate |
| `investors/sources/edgar.py` | 313 lines *(git only)* | SEC EDGAR Form D officer extraction — works |

**Tests: 85 collected, 85 passed in 0.82 s** (`pytest tests -q`, run 2026-09-11). 14 test
files. But every test runs against synthetic in-memory fixtures — **no test touches the real
269 K DB, no test hits a live API, no test would have caught the `iitb.ac.in` bug.** Green
suite, unguarded product.

Dependencies (`requirements.txt`, 8 lines): httpx, pandas, scholarly, python-dotenv, pytest,
beautifulsoup4, lxml, pyyaml. `.env` holds 10 keys: OpenAlex email, Semantic Scholar,
SerpAPI, Hunter, Apollo, Kanad Ops API URL + key, Resend key, outreach from/reply-to.

---

## 9. Claim-vs-reality ledger

| Claim (and where it's made) | Reality |
|---|---|
| "~400–500 K researchers harvested" (founder brief; `docs/market-research.md` estimates 848,671 with overlap, ~400–500 K deduped) | **269,774 rows.** The 400–500 K is an OpenAlex TAM estimate, never a harvest. Actual harvest: 319,538 raw → 269,774 deduped. |
| "rate-limiting, enrichment, dedup, relevance scoring, SQLite/CSV export" | **All true and verifiable.** Dedup is genuinely good; export works; rate limiter is correct. |
| "Vue + sql.js dashboard" | **True and working.** |
| "email verification stats" (commit `a4715fe`) | No email was ever verified. 0 emails, 0 `email_source`. |
| `AGENTS.md`: weekly cron fetch + daily quality reprocess | **No scheduler runs this repo.** No `crontab`; the only user timers on the box are `dirac-health` / `dirac-daily`. |
| `CLAUDE.md`: three parallel tracks — pipeline, industrial, investors | Only the pipeline exists on disk. Industrial and investor code + data were deleted 2026-06-04. |
| `CLAUDE.md`: "`data/raw/`, `data/processed/`, `data/exports/` are currently tracked in git" | Contradicted by the actual `.gitignore`, which excludes all three. |
| `data/processed/…/quality_report.json` (documented in `CLAUDE.md`) | Has never existed. |
| Kanad's own capabilities as pitched in dossiers | The QA sweep caught invented APIs and an invented "charge-transfer tagging" feature — a useful precedent for how aggressively generated content must be checked. |

---

## 10. What carries over to candidate discovery + recipe/protocol generation

**Reuse directly**

1. **The pipeline skeleton** — `config.py` (typed config, topic map, per-source rate limits) →
   `sources/*.py` (uniform `BaseSource` with `fetch_by_topic` / `fetch_by_query` / `normalize`)
   → `enrichment.py` (ID-first dedup + field merge) → `scoring.py` → `export.py`. This shape
   moves to a materials/chemicals domain unchanged; only the source modules and the score
   change. It demonstrably moved 319 K records end-to-end in 20 seconds.
2. **`rate_limiter.py`** and the polite-UA + `mailto:` convention. Trivial code, but it is
   why the OpenAlex run of 276,000 authors completed in 70 minutes with zero 429s.
3. **`verify.py`** — 11 checks, severity levels, A–F grade, JSON report, non-zero exit on
   D/F. Wire this into CI *and actually run it* on the new pipelines. Fix
   `EXPECTED_PRIMARY_FIELDS` to be data-driven rather than a hard-coded constant.
4. **The sql.js dashboard pattern** — ship a SQLite file + WASM, query in-browser, no
   backend. Keep it; add a pre-aggregated summary table so the first paint doesn't require
   the full DB.
5. **`investors/sources/edgar.py`** — SEC EDGAR is free, structured, rate-limit-friendly and
   full of chemical/pharma corporate data (10-K R&D spend, segment revenue, subsidiaries,
   plant locations). The working EDGAR client is a real head start.
6. **`team_pages.py`'s heuristics** — the junk-name/junk-email blocklists, the manual-review
   fallback, the "dump the HTML when extraction fails" discipline.
7. **The dossier + QA pattern** — generate → cite (mean 7.1 sources) → independently QA →
   flag with severity → correction sweep → verify by grep. This is exactly the loop a
   synthesis-recipe generator will need, where a wrong claim is a wasted experiment or a
   safety incident rather than a bad email.
8. **`industrial/targets.yaml`** as a seed list of 79 named companies, and the header block
   naming free enrichment sources (PatentsView, EPO OPS, Lens.org).

**Do not reuse**

- `email_patterns.py` — the substring matcher is actively harmful. If contact discovery is
  needed, extract emails from affiliation strings (they are already in the data) and verify
  via MX/SMTP or a paid verifier. Never ship an unverified guess in a column named like data.
- `quality.py` — three name-length checks is not quality control. `verify.py` supersedes it.
- The `fetched_at` convention — stamp acquisition time per record at fetch, not at export.

**Structural lessons to design against**

- **Provenance is not optional.** One export timestamp for 269,774 rows means you can never
  tell what is stale. Recipes and protocols will need per-fact source URL + retrieval date +
  a confidence, or they are unciteable.
- **A single source becomes a single point of failure.** 85 % OpenAlex → a 34 % affiliation
  error rate on the one segment anyone checked by hand. Budget for cross-verification.
- **Measure outcomes or the work is invisible.** 22 emails, 76 dossiers, 537 citations, and
  not one recorded reply. Whatever the new pipelines produce, instrument the downstream
  result (did the candidate synthesise? did the protocol work?) from day one.
- **Delete data at your peril.** `066ff22` removed 8,040,486 lines of raw source JSON and
  the entire industrial/investor tracks. It is all recoverable from git today, but only
  because the repo was never GC'd or re-cloned.

**Immediate salvage actions (cheap, high value)**

```bash
cd /home/mk/deeprealm/operations
git show 0106d4c:industrial/targets.yaml                    > ~/salvage/industrial-targets.yaml
git show 0106d4c:investors/targets.yaml                     > ~/salvage/investors-targets.yaml
git show 0106d4c:data/exports/kanad_launch_invites_450.csv  > ~/salvage/launch-invites-450.csv
git show 0106d4c:investors/sources/edgar.py                 > ~/salvage/edgar.py
git show 0106d4c:investors/sources/team_pages.py            > ~/salvage/team_pages.py
git show 0106d4c:data/investors/exports/investors_contacts.csv > ~/salvage/investors-contacts.csv
```

Then, on the surviving DB: run an affiliation-string email extractor (`EMAIL_RE` over the
4,088 long affiliation blobs and the rest), which will recover real addresses the guesser
never had; and drop the `email_guess` column rather than let it be mistaken for contact data.

---

## Sources

Everything above was measured on the local tree. External URLs referenced by the code and
config files being audited:

- OpenAlex API — https://api.openalex.org (`pipeline/sources/openalex.py`; 23 topic IDs in `pipeline/config.py`)
- Semantic Scholar API — https://api.semanticscholar.org
- PubMed / NCBI E-utilities — https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
- CrossRef REST API — https://api.crossref.org
- arXiv API — https://export.arxiv.org/api/query
- ORCID Public API — https://pub.orcid.org
- Hunter.io Email Finder — https://api.hunter.io/v2/email-finder · https://hunter.io/api/email-finder
- Apollo.io People Enrichment — https://api.apollo.io
- SerpAPI (Google Scholar) — https://serpapi.com
- Resend Email API — https://api.resend.com/emails
- SEC EDGAR — https://www.sec.gov/edgar (Form D officer extraction, `investors/sources/edgar.py`)
- USPTO PatentsView API — https://search.patentsview.org (named in `industrial/targets.yaml`; never implemented)
- EPO Open Patent Services — https://ops.epo.org (named; never implemented)
- Lens.org API — https://www.lens.org (named; never implemented)
- Kanad Operations API — `https://kanad-api-640826962316.us-central1.run.app/api/operations/…` (`docs/kanad-gtm-api.md`)
- Kanad platform — https://kanad.xyz
- sql.js — bundled at `dashboard/public/sql-wasm.wasm`

Local files cited in this dossier (all absolute):

- `/home/mk/deeprealm/operations/data/exports/researchers_latest.db` · `.csv`
- `/home/mk/deeprealm/operations/data/raw/kanad_segment_76.csv`
- `/home/mk/deeprealm/operations/data/schema/researcher.sql`
- `/home/mk/deeprealm/operations/logs/process_20260604_0252.log` · `openalex_expand_20260604_0142.log`
- `/home/mk/deeprealm/operations/outreach/sent_log.jsonl` · `campaign_recipients.json` · `EMAIL_GUIDE.md` · `send_outreach.py` · `build_recipients.py`
- `/home/mk/deeprealm/operations/outreach/indian_top_researchers/{index.json,_QA_REPORT.md,README.md,01-76*.md}`
- `/home/mk/deeprealm/operations/pipeline/{config,scoring,quality,export,enrichment,verify,email_patterns,rate_limiter}.py`
- `/home/mk/deeprealm/operations/pipeline/sources/{openalex,semantic_scholar,pubmed,crossref,arxiv_client,orcid,google_scholar,hunter,apollo}.py`
- `/home/mk/deeprealm/operations/dashboard/src/composables/useData.js`
- `/home/mk/deeprealm/operations/{CLAUDE.md,AGENTS.md,SKILLS.md,milestones.md,.gitignore}` · `docs/market-research.md` · `docs/kanad-gtm-api.md`
- Git-only (commit `0106d4c`, 2026-05-11): `industrial/targets.yaml`, `investors/targets.yaml`, `investors/{config,run}.py`, `investors/sources/{team_pages,edgar}.py`, `data/investors/{raw/*,processed/{team_pages,edgar}.json,exports/investors_contacts.csv,manual_review/*}`, `data/exports/kanad_launch_invites_450.csv`
- Reconstructed during this audit: `/tmp/claude-1000/-home-mk-deeprealm-industry-ops/3cad10ee-a361-45e8-81de-b0b9b4000c4e/scratchpad/quality_report_reconstructed.json` (the first real `verify.py` output this dataset has ever had — copy it somewhere durable if you want to keep it)
