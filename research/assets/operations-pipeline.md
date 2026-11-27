# Dossier: `/home/mk/deeprealm/operations` — the Kanad researcher-harvest pipeline

**Audit date:** 2026-09-10 · **Auditor:** code-read + execution + DB measurement, not doc-reading
**Purpose of this dossier:** establish, factually, what this pipeline *does* (vs. what its docs *claim*), and mark exactly which parts port verbatim to a "companies / chemicals / suppliers / patents" industry-intelligence pipeline.

---

## 1. Repository at a glance (measured)

| Metric | Value | How measured |
|---|---|---|
| Non-data files (excl. `.git`, `.venv`, `node_modules`, `dist/`, `public/`) | 186 | `find … \| wc -l` |
| Pipeline Python LOC (`pipeline/*.py` + `pipeline/sources/*.py`) | 3,019 | `cat … \| wc -l` |
| Test LOC (`tests/*.py`) | 895 | same |
| Dashboard source LOC (Vue/JS + `generate.py`) | 1,235 | same |
| Outreach + workflow LOC (`outreach/*.py`, `.wf/*.py`, `.wf/*.mjs`) | 1,058 | same |
| Markdown docs (CLAUDE/AGENTS/SKILLS/milestones/docs) | 3,833 lines | same |
| Generated dossiers (`outreach/indian_top_researchers/*.md`) | 5,185 lines, 76 files + QA report | same |
| Tests | **85, all pass in 0.67 s** (`.venv/bin/python -m pytest tests/ -q`) | executed |
| Git history | 17 commits, **2026-04-05 → 2026-06-13** | `git log` |
| Source mtimes | 34 files @ 2026-04-05, 13 @ 2026-06-04, 7 @ 2026-06-13, 2 @ 2026-07-07 | `ls --time-style` |
| Production artifact | `data/exports/researchers_latest.db` — **147.9 MB, 269,774 rows**, written 2026-06-04 02:53 | `sqlite3` count |

**Maturity verdict: working prototype that produced one real 270K-row production artifact, then stopped.** It is not abandoned scaffolding (there is a real DB, real logs, 22 real emails sent), and it is not production infrastructure (no scheduler is actually installed, no checkpointing, no retries budget, no incremental/delta runs, no provenance columns). Last substantive pipeline code change: 2026-06-04. Last repo activity of any kind: 2026-07-07.

---

## 2. The orchestration contract

`pipeline/run.py` is the only orchestrator. Five stages, each a pure function over files on disk:

```
fetch  →  data/raw/*.json           (one file per source × topic/query)
enrich →  data/processed/researchers_enriched.json
score  →  data/processed/researchers_scored.json
quality→  data/processed/researchers_clean.json
export →  data/exports/researchers_YYYYMMDD_HHMM.{csv,json,db}
```

- `run_fetch()` — `pipeline/run.py:23-54`. Holds a hard-coded registry of 5 source classes (`run.py:28-34`): `openalex`, `semantic_scholar`, `pubmed`, `arxiv`, `crossref`. It iterates `config.openalex_topics` and calls `source.fetch_by_topic(...)`; **it never touches the return value** — each source writes its own raw JSON (e.g. `openalex.py:79-82`). Non-OpenAlex sources get `max_per_topic // 5` (`run.py:53`).
- `run_full_pipeline()` — `run.py:57-88`. Sequential, no parallelism, no error isolation between stages, no resume.
- CLI — `run.py:99-104`: `--sources`, `--max`, `--format {csv,json,sqlite}`, `--skip-fetch`.

**Not wired into the orchestrator** (all standalone CLIs, run by hand): `pipeline/verify.py`, `pipeline/email_patterns.py`, `pipeline/sources/orcid.py`, `google_scholar.py`, `hunter.py`, `apollo.py`. That is a real architectural fact, not a nit: 650 of the 3,019 pipeline lines (verify.py) and the entire email-acquisition path sit outside the automated flow.

**Measured throughput** (`logs/process_20260604_0252.log`): enrich+score+quality+export over **319,538 raw → 269,774 deduped records in 19.8 seconds** wall-clock, single process, all in RAM as Python dicts. Fetch is the slow part: `logs/openalex_expand_20260604_0142.log` shows the OpenAlex sweep running 01:42 → 02:52 (~70 min) for 23 topics × 12,000 authors = 276,000 records at ~1.4 s per 200-record page.

---

## 3. The `BaseSource` interface — the reusable core

`pipeline/sources/base.py` (31 lines, the single most portable file in the repo):

| Line | Member | Signature |
|---|---|---|
| `base.py:7` | `class BaseSource(ABC)` | `__init__(self, config: PipelineConfig)` at `:10` |
| `base.py:13-15` | `fetch_by_topic` (abstract) | `(topic_id: str, max_results: int = 10000) -> list[dict]` |
| `base.py:17-19` | `fetch_by_query` (abstract) | `(query: str, max_results: int = 1000) -> list[dict]` |
| `base.py:21-23` | `normalize` (abstract) | `(raw_record: dict) -> dict` |
| `base.py:25-30` | `fetch_all_topics` (concrete) | loops `self.config.openalex_topics` |

The contract each source honours in practice:
1. Construct a `RateLimiter` from `config.rate_limits[<name>]` in `__init__`.
2. `fetch_by_topic` maps the OpenAlex topic ID → a source-native query via a module-level `FIELD_QUERIES` / `FIELD_CATEGORIES` / `FIELD_KEYWORDS` dict, then delegates to `fetch_by_query`.
3. `fetch_by_query` paginates, calls `self.normalize()` per record, dedupes in-memory by a natural key, **writes the whole batch to `RAW_DIR/<source>_<slug>.json` at the end**, returns the list.
4. `normalize` emits the flat 16-key standard record.

**The leak in the abstraction:** `base.py:28` and every `fetch_by_topic` implementation key off `config.openalex_topics`, so OpenAlex's taxonomy is the universal join key for all seven sources. For an industry pipeline you replace this with your own controlled vocabulary — the interface shape survives, the vocabulary does not.

### Source module inventory (measured)

| Module | LOC | Endpoint | Pagination | Configured RPS | Rows in prod DB |
|---|---|---|---|---|---|
| `openalex.py` | 209 | `api.openalex.org/authors` | cursor, `per_page=200` (`:38`, `:76`) | 10.0 | 238,122 have `openalex_id` (88.3%) |
| `semantic_scholar.py` | 169 | `graph/v1/paper/search` | offset, capped `< 5000` (`:55`) | 1.0 | 14,227 (5.3%) |
| `pubmed.py` | 163 | E-utilities esearch+efetch, XML, batches of 200 (`:101-113`) | PMID batching | 3.0 | ~10,360 pubmed-only |
| `crossref.py` | 114 | `api.crossref.org/works` | offset, capped `< 5000` (`:50`) | 5.0 | ~4,684 |
| `arxiv_client.py` | 115 | `export.arxiv.org/api/query`, Atom XML | `start`, capped `< 5000` (`:54`) | 1.0 | ~4,824 |
| `orcid.py` | 118 | `pub.orcid.org/v3.0` search + per-ID `/person` | rows≤1000 (`:47`) | 2.0 | 148,470 have ORCID (55.0%) — mostly *from* OpenAlex, not this module |
| `google_scholar.py` | 103 | `scholarly` lib, lazy-imported (`:25-33`) | generator | 0.2 | **0 rows** — never ran |
| `hunter.py` | 149 | `api.hunter.io/v2/email-finder` | 1 person/call | 10.0 hard-coded (`:46`) | **0 rows** |
| `apollo.py` | 141 | `api.apollo.io/api/v1/people/bulk_match` | 10 people/call (`:91`) | 5.0 hard-coded (`:38`) | **0 rows** |

`orcid.py:42-87` costs **2 HTTP calls per person** (search hit → `/person` fetch) at 2 RPS — that is ~1 person/second, which is why it was never run at scale.

---

## 4. Rate limiting — what it actually is

`pipeline/rate_limiter.py` is 19 lines. `RateLimiter.__init__` stores `min_interval = 1.0 / requests_per_second` (`:10`); `wait()` (`:13-19`) sleeps the remainder of the interval using `time.monotonic()`.

It is **not** a token bucket despite the docstring at `:7`. It is a fixed-delay spacer. Properties, measured from the code:

| Property | Reality |
|---|---|
| Burst allowance | None — no accumulated tokens |
| Scope | Per-`RateLimiter`-instance, therefore per-source-object, therefore per-process. Two concurrent processes (SKILLS.md line "can run sources in parallel", `SKILLS.md` §"Re-run the full pipeline") **double the real request rate** |
| Thread safety | None |
| Jitter | None |
| Adaptive backoff on 429 | Not in the limiter. Hard-coded `time.sleep(60)` inside three call sites: `semantic_scholar.py:73-76`, `hunter.py:66-69`, `apollo.py:58-61` |
| Retry budget | **None.** `openalex.py:62-65` catches `HTTPError`, sleeps 5 s and `continue`s **without advancing the cursor and without a retry counter** — a persistent 5xx becomes an infinite loop |
| Politeness identification | `openalex.py:31-32` sets `User-Agent: mailto:<email>`; `crossref.py:37-38` sets `KanadPipeline/1.0 (mailto:…)`. Correct and free — this is how you get OpenAlex's polite pool and CrossRef's polite pool |
| Credit/cost accounting | None. Hunter/Apollo consume paid credits with no ledger; only a 402 log line at `hunter.py:70-72` |

**Verdict for reuse:** keep the interface (`limiter.wait()` before every request), rewrite the implementation. For an industry pipeline hitting PatentsView, EPO OPS, GLEIF, SEC EDGAR, ECHA and company sites concurrently you need: a shared cross-process limiter (Redis or a SQLite token table), per-host buckets, jitter, exponential backoff with a max-attempt budget, `Retry-After` header honouring, and a credits ledger per paid API.

---

## 5. Dedup and entity resolution

Three functions in `pipeline/enrichment.py`, 135 lines total, run in this order by `run_enrichment()` (`:115-130`):

**`load_all_raw()` — `:96-112`.** Globs `data/raw/*.json` and concatenates. This makes the raw directory an **accumulator**: the June run mixed 23 fresh OpenAlex files with April's Semantic Scholar / PubMed / CrossRef / arXiv files (51 files, 319,538 records — visible in the log). There is no per-file TTL, no source stamping, no "as-of" date. Good for incremental accumulation; bad for freshness guarantees.

**`cross_reference()` — `:79-93`.** Builds `{lowercased_name: orcid}` from every record that has an ORCID, then **stamps that ORCID onto every ORCID-less record with the same lowercased name**. Global exact-name match, no affiliation check, no year check.

**`deduplicate()` — `:47-76`.** Two-pass:
1. Bucket by ORCID → `merge_records` on collision (`:52-59`).
2. Everything without an ORCID → bucket by `f"{name.lower()}|{affiliation.lower()[:30]}"` → merge (`:64-72`).

**`merge_records()` — `:13-44`.** Field-level policy: longest `name` wins (`:17-18`); 12 listed fields fill only if empty (`:20-29`); `h_index` / `citation_count` / `works_count` take `max()` (`:30-32`); `topics` and `sources` union as sets (`:34-42`).

### The entity-resolution defect

Because `cross_reference` runs **before** `deduplicate`, a name collision propagates an ORCID and the two records then merge into one person. On a corpus that is 9,035 Indian researchers deep, with names like "Ashok Kumar" and "Prashant Singh", this is a live hazard — and it is **independently corroborated downstream** in `outreach/indian_top_researchers/_QA_REPORT.md`: entry #4 records that A. K. Rajagopal's "ORCID … does NOT belong to this person" and "the OpenAlex record is a conflation of 3+ authors"; the Ashok Chatterjee dossier carries a "name-collision caveat".

Measured merge yield in the production DB (`sources` column): 230,059 records are `["openalex"]` alone; only ~7,400 records carry two or more sources. Cross-source entity resolution is therefore *implemented but barely exercised* — the dataset is ~85% single-source OpenAlex.

**Reusable verbatim:** the two-pass strong-ID-then-fuzzy-key pattern, and `merge_records`' field-level provenance policy (longest-string, fill-if-empty, max-numeric, set-union). That maps directly onto companies (strong IDs: LEI, CIK, CIN, DUNS, VAT; fuzzy key: normalized legal name + country) and chemicals (strong IDs: CAS RN, InChIKey, PubChem CID, EC number; fuzzy key: canonical SMILES).
**Must be replaced:** `cross_reference`'s name-only ID propagation, and the 30-character affiliation truncation.

---

## 6. The scoring model

`pipeline/scoring.py:30-90`, `compute_kanad_score()`. Five additive components, clipped to 100 at `:90`.

| # | Component | Max | Implementation | Reality in the 270K DB |
|---|---|---|---|---|
| 1 | Topic match | 40 | `TIER_SCORES = {1:40, 2:25, 3:12}` (`:27`); best tier over `primary_field` + `topics` (`:34-46`) | Works. 87% of rows have a `primary_field` |
| 2 | Recency | 20 | `:48-60` — ≤2 y → 20, ≤5 y → 12, ≤10 y → 5, **missing → flat 8** | **Effectively dead.** `openalex.py:174` hard-codes `last_publication_year: None`; only PubMed populates it. Only **5.1%** of rows have the field, so 94.9% of the corpus takes the flat 8 |
| 3 | Influence | 20 | `:62-71` — h≥60→20, ≥30→15, ≥15→10, ≥5→5 | Works. 92.6% of rows have `h_index` |
| 4 | Accessibility | 10 | `:73-79` — email 5 + ORCID 3 + profile_url 2 | Partly dead. `email` is **0% populated**; 55% have ORCID, 92.6% have `profile_url` |
| 5 | Quantum overlap | 10 | `:81-88` — 25 keywords (`:19-25`) substring-matched against `primary_field` + `topics`, `min(hits*3, 10)` | Works but shallow: matches slugs, not abstracts |

`score_all()` (`:93-113`) sorts descending and logs a 5-bucket histogram.

**Measured distribution** (from `logs/process_20260604_0252.log` and the DB): `{90-100: 0, 70-89: 4,640, 50-69: 56,632, 30-49: 163,592, 0-29: 44,910}`. **Max observed score is 88** (17 records). Nothing reached 90+ — a direct consequence of the two dead components. `tests/test_scoring.py:5-18` asserts a synthetic record scores ≥85, which passes only because the test supplies `last_publication_year` and `email` that the real pipeline never produces. **This is the single clearest example in the repo of tests validating the documented model rather than the delivered data.**

---

## 7. Two quality layers, one of them orphaned

**`pipeline/quality.py` (105 lines, in the orchestrator).** `validate_record` (`:11-27`) checks 4 things: missing name, name <3 chars, name >100 chars, no `sources`. `fix_record` (`:30-52`) strips whitespace→None, title-cases all-lowercase names, uppercases country, strips the `orcid.org/` prefix. `run_quality` (`:55-93`) drops **only** records with `missing_name`. The June run logged "269774 total, 229 with issues, 269774 clean" — i.e. zero records were actually removed; "clean" is a rename, not a filter.

**`pipeline/verify.py` (650 lines + 54 tests, NOT in the orchestrator).** This is the genuinely valuable, genuinely domain-agnostic asset. Eleven registered checks in `ALL_CHECKS` (`verify.py:451-464`): `schema`, `names`, `affiliations`, `orcid`, `scores`, `duplicates`, `primary_fields`, `country_codes`, `h_index`, `emails`, `cross_source`. Each returns `{passed, failed, issues[]}` where every issue carries a `severity ∈ {critical, warning, info}`. `run_verification` (`:484-533`) aggregates, caps issues at 50/check for report size, and produces a JSON report plus a **letter grade** via `_compute_grade` (`:466-482`) computed from *issue density*: A if critical <0.1% and warning <2%; F if critical ≥5%. `main()` (`:601`) exits non-zero on grade D or F — i.e. it is CI-gate-shaped. Notable detectors worth stealing: `_MOJIBAKE_PATTERNS` (`:73-78`) catching double-encoded UTF-8; `_BAD_NAME_PATTERNS` (`:80-86`) catching "et al", "consortium", "collaboration", org-names-in-person-fields; department-only affiliation detection (`:155-200`); the full ISO 3166-1 alpha-2 set (`:48-71`).

---

## 8. Export and schema

`pipeline/export.py:15-21` defines a flat 22-column `EXPORT_COLUMNS`. `prepare_record` (`:24-36`) mints a UUID4 `id` if absent, stamps `fetched_at`, and JSON-encodes the `topics` and `sources` lists. Three writers: `export_csv` (`:39-46`), `export_json` (`:49-53`), `export_sqlite` (`:56-101`). SQLite prefers `data/schema/researcher.sql` if present (`:60-62`), else an inline `CREATE TABLE`. Inserts use `INSERT OR REPLACE` (`:96`) keyed on the UUID — which means re-export is **not** idempotent across runs, because a fresh UUID is minted whenever `id` is empty.

`data/schema/researcher.sql` adds four indexes: `kanad_score DESC`, `primary_field`, `country`, `h_index DESC` — chosen precisely for the dashboard's group-by and sort queries.

**Production coverage, measured on the 269,774-row DB:**

| Column | Populated | % |
|---|---|---|
| name | 269,774 | 100.0 |
| topics / sources | 269,774 | 100.0 |
| h_index / citation_count / works_count / profile_url | 249,806-249,819 | 92.6 |
| openalex_id | 238,122 | 88.3 |
| primary_field | 234,614 | 87.0 |
| affiliation | 234,415 | 86.9 |
| country | 225,229 | 83.5 |
| orcid | 148,470 | 55.0 |
| **email_guess** (unverified pattern guess) | 58,398 | 21.6 |
| semantic_scholar_id | 14,227 | 5.3 |
| last_publication_year | 13,675 | 5.1 |
| **email** (verified) | **0** | **0.0** |
| email_source / email_confidence / google_scholar_id | **0** | **0.0** |

Top countries: US 54,746 · (null) 44,545 · CN 31,606 · JP 15,023 · DE 14,809 · FR 10,978 · GB 10,856 · **IN 9,035**.

The email path is the biggest doc-vs-reality gap. `pipeline/email_patterns.py` holds a hand-curated map of 164 institution→domain entries (`:23-195`), generates 7 candidate patterns per person (`:214-235`), and writes only a *guess*. Hunter (`hunter.py:89-133`) and Apollo (`apollo.py:71-125`) both gate on `kanad_score >= 50` and would write `email` + `email_source` + `email_confidence` — but produced **zero** rows in the shipped DB. `dashboard/src/composables/useData.js:84, 128, 152, 186` count `email_guess` as "withEmail", so the dashboard presents 58,398 unverified guesses as contactable.

---

## 9. How the dashboard consumes the data

Vue 3 + Vite 8 + Tailwind v4 + Chart.js, **no backend**. `dashboard/package.json` pins `sql.js ^1.14.1`.

- `useData.js:30-44` `loadDb()` — `Promise.all` of `initSqlJs({locateFile: () => '/sql-wasm.wasm'})` and `fetch('/researchers.db').then(r => r.arrayBuffer())`, then `new SQL.Database(new Uint8Array(buf))`. **The whole 147.9 MB SQLite file is downloaded and held in WASM memory in the browser.**
- `computeOverview()` (`:46-102`) runs ~10 aggregate SQL statements at load: counts, non-null coverage per column, h-index/citation aggregates, `CASE`-based score and h-index bucketing, per-`primary_field` stats, top-25 countries.
- `buildWhere(f)` (`:141-161`) is a small parameterised WHERE-clause builder over field-multiselect, country, min score / h / citations, contact-availability, and a `LIKE` name/affiliation search. It feeds three consumers: `queryTable` (`:163-177`, paginated + sortable via a `SORT_COLS` whitelist at `:136-139`), `segmentStats` (`:179-203`, GTM segment sizing with by-country / by-institution / by-field breakdowns), and `segmentCsv` (`:206-223`, client-side CSV export capped at 50,000 rows).
- Four views wired in `App.vue`: Overview, Demographics, Segments, Researchers. Field labels, groups and a hand-picked colour per field live in `dashboard/src/lib/labels.js` (`FIELD_META`, 24 entries covering all 23 config topics).
- **Legacy path:** `dashboard/generate.py` (106 lines) still emits a 27 MB `public/data.json` and its `FIELD_LABELS` (`:11-19`) knows only the **original 7** fields, not the 23 in `config.py`. It has been superseded by direct sql.js loading but was never deleted; `dist/data.json` (27 MB, 2026-06-04) is dead weight in the build.
- Refresh ritual is manual: `cp data/exports/researchers_latest.db dashboard/public/researchers.db` (`dashboard/README.md`), and the DB is tracked through **Git LFS** (`.gitattributes`: `dashboard/public/researchers.db filter=lfs`).

---

## 10. How cron and agents drive it — and whether they actually do

Three OpenClaw agent definitions exist as JSON under `.openclaw/agents/`:

| Agent | Commands | Declared schedule | Timeout |
|---|---|---|---|
| `researcher-fetcher.json` | `full_fetch`, `quick_fetch`, `single_source` (parameterised `$SOURCE`/`$MAX`) | `full_fetch`: `0 2 * * 0` (Sun 02:00) | 14,400 s |
| `researcher-quality.json` | `reprocess`, `export_all`, `health_check` | `reprocess`: `0 6 * * *` | 600 / 300 / 30 s |
| `researcher-monitor.json` | `status` (inline Python that walks `RAW_DIR`/`PROCESSED_DIR`/`EXPORTS_DIR` mtimes and record counts) | `status`: `0 8 * * *` | 30 s |

Each command is literally `cd /home/mk/deeprealm/operations && source .venv/bin/activate && python -m pipeline.<x>`. Env is declared as `env_required: ["OPENALEX_EMAIL"]`, `env_optional: ["SEMANTIC_SCHOLAR_API_KEY", "SERPAPI_KEY"]`. `AGENTS.md` additionally prints a copy-paste crontab.

**Sceptical finding:** `crontab` is not even installed on this machine (`crontab -l` → command not found), and the file mtimes show a single manual production run on 2026-06-04, not a weekly cadence. **The scheduling layer is a specification, not a deployment.** The agent JSON is nonetheless a clean, reusable command-catalogue format.

---

## 11. The *second* pipeline: `outreach/.wf/` — LLM agent fan-out

This is the part most directly relevant to the pivot, and it is barely mentioned in CLAUDE.md.

`outreach/.wf/gen_wf.py` (11 KB) is a **workflow-script generator**: it reads a 76-row CSV segment (`data/raw/kanad_segment_76.csv`, exported from the pipeline DB), bakes the rows into a JS Workflow script (`indian_dossiers.mjs`, 30 KB), and fans out one research agent per researcher. Each agent prompt (`gen_wf.py:~90-140`) instructs: confirm identity via ORCID → web-research real position, actual systems and methods, 2-4 recent works with URLs → map honestly to a **capability brief that is pasted in verbatim as ground truth** (`KANAD_BRIEF`) → rate fit `strong|moderate|adjacent|weak` → write a Markdown dossier to an exact path. Output is constrained by a JSON Schema (`ROW_SCHEMA`, `gen_wf.py`) with `additionalProperties: false` and enum-typed fit/confidence fields. A second phase runs QA in batches against `QA_SCHEMA`.

Then a **correction sweep**: `gen_sweep.py` → `indian_sweep.mjs` re-runs one agent per dossier with a hardened `FACTS` block ("Kanad has NO charge-transfer classifier"; "lattice_type ONLY 1d_chain/2d_square/3d_cubic"; "NO electron-phonon term") and an explicit `API` allow-list plus a `DO NOT use (these are NOT real)` deny-list, to strip hallucinated capabilities and invented API calls.

Measured results (`outreach/.wf/run_main.json`, 207 KB run record): **83 agents, 76 targets, 67 returned on the first pass, 9 lost to upstream rate-limiting**, then a retry sweep (`run_retry.json`) completed the rest. Final: 76/76 dossiers, `_QA_REPORT.md` records **70 clean / 7 flagged, all 7 later resolved** across commits `32e4adc` + `232df96`. Fit distribution: 4 strong · 14 moderate · 44 adjacent · 14 weak · 26 affiliation corrections · 73 high-confidence.

**This is the working precedent for "generate synthesis recipes and experimental protocols."** The pattern — *structured input row → agent with web tools → pasted ground-truth capability brief → JSON-schema-constrained output → independent QA phase → targeted correction sweep with an explicit deny-list of things that don't exist* — is exactly the control loop a recipe/protocol generator needs, and it demonstrably caught real hallucinations (invented `.lattice('kagome')` API, fabricated charge-transfer tagging, a mis-cited arXiv paper).

Downstream, `outreach/build_recipients.py` scrapes agent transcripts for `{name,email,subject,text}` objects via brace-matched JSON extraction, regenerates clean HTML, and writes `campaign_recipients.json` (22 recipients). `outreach/send_outreach.py` sends them one-by-one through **Resend** with: dry-run by default (`--send` to arm), an append-only `sent_log.jsonl` for resumability, per-recipient error isolation, and a `--to` redirect for sampling. `sent_log.jsonl`: **22 sends, 22 ok, 0 failures.** A separate first-party GTM API is documented in `docs/kanad-gtm-api.md` (invite / bulk-invite / email / bulk-email / user segmentation endpoints on Cloud Run, `X-API-Key` auth).

---

## 12. Documentation claims vs. measured reality

| Claim | Where | Verified? |
|---|---|---|
| "~400,000-500,000 unique researchers" addressable | `CLAUDE.md` | **Partially.** Delivered: 269,774. The topic-level author counts quoted are OpenAlex's, not fetched |
| `investors/` and `industrial/` tracks with `targets.yaml`, `edgar.py`, `team_pages.py` | `CLAUDE.md` (whole section) | **False for the working tree.** Both directories were **deleted** in commit `066ff22`. They exist only in git history (`0106d4c`), which also shows 13 real `data/investors/manual_review/*.txt` files and scraped fund HTML |
| "`data/raw/`, `data/processed/`, `data/exports/` are currently tracked in git" | `CLAUDE.md` §Gitignore reality | **False now.** `.gitignore` excludes all three; `git ls-files data` returns only `data/schema/researcher.sql` |
| `verify.py` = "Email/data verification (DNS, MX, syntax)" | `CLAUDE.md` file map | **False.** No DNS or MX lookup anywhere in the file; `check_emails` (`verify.py:392`) is a regex format check only |
| "Token-bucket rate limiter" | `rate_limiter.py:7`, `CLAUDE.md` | **False.** Fixed-delay spacer, no bucket |
| "Recency (20 pts): Published 2024-2026 → 20" | `SKILLS.md`, `CLAUDE.md` | **Effectively false in production** — 94.9% of rows have no publication year |
| "Influence 20: h-index percentile within field" | `SKILLS.md` scoring table | **False.** `scoring.py:62-71` uses absolute global thresholds, not percentiles |
| "Email column (verified emails in green)", "100K table" | `dashboard/README.md` | Table is 270K; verified emails = 0, the column shows pattern guesses |
| Weekly cron + daily quality cron | `AGENTS.md` | **Not deployed.** No crontab on the host; one manual run on 2026-06-04 |
| 85 tests pass | implied | **True, verified by execution.** But all 85 are offline/mocked — no test makes a network call, and `test_integration.py` is an in-memory 3-record flow |

---

## 13. Reuse map for a companies / chemicals / suppliers / patents pipeline

### Port verbatim (domain-agnostic)

| Asset | Ref | Why it ports |
|---|---|---|
| `BaseSource` ABC + per-source `RateLimiter` + `normalize()`-to-flat-dict | `pipeline/sources/base.py:7-30` | Entity-type-neutral. Rename `fetch_by_topic` → `fetch_by_facet` and it is unchanged |
| File-based 5-stage contract (raw JSON → processed JSON → export) | `run.py:57-88` | Each stage independently rerunnable; `--skip-fetch` reprocess is exactly right for iterating scoring on a fixed corpus |
| Raw-directory-as-accumulator + glob-and-concat load | `enrichment.py:96-112` | Lets sources land asynchronously and dedup reconcile later |
| `merge_records` field-level policy (longest-string / fill-if-empty / max-numeric / set-union) | `enrichment.py:13-44` | Directly reusable for company records (revenue, employee count, market cap take max or newest; aliases union) |
| Two-pass dedup: strong-ID bucket then fuzzy-composite-key bucket | `enrichment.py:47-76` | Swap ORCID → LEI/CIK/CIN/DUNS for companies, CAS RN/InChIKey for chemicals, `patent_id`/family ID for patents |
| **`verify.py` check registry + severity model + `_compute_grade` letter grade + non-zero exit** | `verify.py:451-464, 466-482, 601` | The most valuable single file. The 11 checks are ~70% generic (schema, mojibake, non-person/org names, ID-format regex, score range, duplicates, country codes, numeric sanity, email format, cross-source consistency) |
| Additive weighted 0-100 scoring with a tier map and a bucketed distribution log | `scoring.py:27-113` | Structure ports exactly; only the components change |
| `EXPORT_COLUMNS` + `prepare_record` + 3 writers + indexed SQLite schema | `export.py:15-101`, `data/schema/researcher.sql` | Column list is the only domain-specific part |
| **sql.js dashboard**: load one SQLite over HTTP, query in-browser, `buildWhere` filter builder, segment sizing, client-side CSV export | `useData.js:30-223` | Entity-agnostic. A "suppliers matching these filters" segment view is the same code with different columns |
| OpenClaw agent JSON command catalogue + monitor script pattern | `.openclaw/agents/*.json` | Command names change; the shape does not |
| **Workflow agent fan-out**: row→prompt generator, pasted ground-truth brief, JSON-Schema-constrained output, QA phase, correction sweep with an explicit "these do not exist" deny-list | `outreach/.wf/gen_wf.py`, `gen_sweep.py`, `run_main.json` | The direct template for candidate dossiers and for synthesis-recipe / protocol generation |
| Resend send layer: dry-run default, append-only `sent_log.jsonl` resume, per-recipient isolation, `--to` sampling | `outreach/send_outreach.py:76-131` | Unchanged for supplier/vendor outreach |

### Researcher-specific — rewrite

| Asset | Ref | Replace with |
|---|---|---|
| 23 OpenAlex topic IDs + `topic_priority` as the universal join key | `config.py:25-80`, `base.py:28` | Your own taxonomy: NAICS/SIC/HS/CN codes, IPC/CPC patent classes, ECHA/REACH substance groups, an internal application taxonomy |
| Every `FIELD_QUERIES` / `FIELD_CATEGORIES` / `FIELD_KEYWORDS` dict | `semantic_scholar.py:22-30`, `pubmed.py:23-31`, `crossref.py:20-28`, `arxiv_client.py:21-29`, `orcid.py:20-28` | Per-source query maps for your taxonomy |
| All seven academic source clients | `pipeline/sources/*.py` | PatentsView, EPO OPS, Lens.org, Google Patents BigQuery; SEC EDGAR (`company_facts`, 10-K), GLEIF LEI, UK Companies House, India MCA/CIN; PubChem, ChEMBL, CAS Common Chemistry, ECHA CHEM, EPA CompTox; ClinicalTrials.gov, DrugBank, Orange Book; ICIS/Argus/Platts (paid) for chemical pricing; company IR/product/SDS pages |
| `kanad_score` components (h-index, ORCID, quantum keyword list) | `scoring.py:19-90` | Candidate/supplier fit: TRL, patent-family strength and recency, capex/plant footprint, regulatory status, feedstock availability, price-per-kg, supplier count, lead time, hazard class |
| 164-entry institution→domain map + 7 academic email patterns | `email_patterns.py:23-235` | Company domain resolution (from registry/website/LEI), and corporate patterns — which differ from academic ones |
| Hunter/Apollo academic-email gating on `kanad_score >= 50` | `hunter.py:99-103`, `apollo.py:80-83` | Same gate, different score; Apollo is actually a *better* fit for corporate contacts than for academics |
| `EXPECTED_PRIMARY_FIELDS`, ISO-country check tuned to author records, `h_index > 300` sanity rule, ORCID regex | `verify.py:30-40, 202-226, 352-390` | Domain checks: CAS RN checksum, InChIKey format, LEI ISO 17442 checksum, CIK zero-padding, HS-code length, unit sanity (kt/yr, $/kg), currency+as-of-date presence |
| `dashboard/generate.py` legacy JSON path | whole file | Delete; the sql.js path replaced it |

### Must be *added* (absent here, mandatory for industry intelligence)

1. **Provenance and as-of dates per field.** The current schema has a single `fetched_at` per record. Market caps, prices and capacities need `value + unit + currency + as_of + source_url + retrieved_at` per datum. This is the single biggest schema change.
2. **Licensing/ToS ledger per source.** OpenAlex is CC0 and PubChem is public domain; Lens.org, EPO OPS, ICIS and Crunchbase are not. Record the licence and redistribution right alongside every source module, because this data will be resold as intelligence.
3. **Checkpointing + resume.** Sources write raw JSON only after the *entire* topic completes (`openalex.py:79-82`). A 70-minute sweep killed at minute 69 loses everything.
4. **Retry budget + circuit breaker.** `openalex.py:62-65` can loop forever.
5. **Incremental/delta fetch.** Everything is a full re-sweep today. Company and patent data need watermark-based deltas (`filter=from_updated_date`, EDGAR `?action=getcompany&datea=`).
6. **Cost accounting** for metered APIs.
7. **A real scheduler** (systemd timers or an orchestrator), since cron was never installed.
8. **Async/concurrent fetch.** `httpx` is already a dependency but every call is synchronous; the 70-minute OpenAlex sweep was almost entirely `RateLimiter.wait()` plus serial round-trips.

---

## 14. Defect list (file:line, verified by reading)

| Severity | Defect | Location |
|---|---|---|
| High | `cross_reference` assigns ORCIDs by exact lowercased-name match, then `deduplicate` merges on that ORCID → distinct people with the same name silently merge | `enrichment.py:79-93` (runs before `:47`) |
| High | Persistent HTTP error → infinite retry loop (cursor never advances, no attempt counter) | `openalex.py:62-65` |
| High | Recency scoring component is dead for ~95% of the corpus because the primary source never populates the field | `openalex.py:174` vs `scoring.py:48-60` |
| Medium | `verify.py` (650 LOC, 54 tests) is never called by the orchestrator | `run.py:9-18` imports |
| Medium | Dashboard reports unverified pattern guesses as "withEmail" | `useData.js:84, 128, 152, 186` |
| Medium | Fresh UUID minted on every export → `INSERT OR REPLACE` is not idempotent across runs | `export.py:29-30, 96` |
| Medium | No mid-topic checkpointing; raw JSON written only after the full topic completes | `openalex.py:79-82` and every peer source |
| Low | `run_quality` labels all survivors "clean" while dropping only `missing_name` records | `quality.py:80-93` |
| Low | `dashboard/generate.py` `FIELD_LABELS` covers 7 of 23 configured fields | `dashboard/generate.py:11-19` |
| Low | `sources` set-union produces order-unstable JSON strings (`["openalex","semantic_scholar"]` and the reverse both appear in the DB) | `enrichment.py:38-42` |

---

## 15. Bottom line for the pivot

The transferable asset is **the shape, not the content**: a `BaseSource`-per-API contract, a file-staged fetch→enrich→score→quality→export pipeline that reprocesses in 20 seconds over 270K records, a two-pass entity-resolution scheme, a severity-graded verification battery with a CI-style letter grade, a flat indexed SQLite export, and a zero-backend sql.js dashboard that does real segment sizing and CSV export in the browser. All of that is entity-type-neutral and can be lifted with renames.

The genuinely novel second asset — and the one that maps onto "generate synthesis recipes and experimental protocols" rather than "find candidates" — is the `outreach/.wf/` agent-fan-out harness: schema-constrained LLM research at 76-target scale, with a pasted ground-truth capability brief, an independent QA phase, and a correction sweep carrying an explicit deny-list of non-existent capabilities. It measurably caught fabricated APIs and mis-citations. That control loop is the piece worth rebuilding first.

What must not be carried over is the optimism: this repo's documentation describes a scheduled, multi-track, email-verified, 500K-researcher system, and the working tree contains a single manually-run 270K-row snapshot from 2026-06-04 with zero verified emails, two deleted tracks, and no installed scheduler.

---

## Sources

Primary (read directly, all under `/home/mk/deeprealm/operations`): `CLAUDE.md`, `AGENTS.md`, `SKILLS.md`, `milestones.md`, `requirements.txt`, `.env.example`, `.gitignore`, `.gitattributes`, `pipeline/{config,run,rate_limiter,enrichment,scoring,quality,export,verify,email_patterns}.py`, `pipeline/sources/{base,openalex,semantic_scholar,pubmed,crossref,arxiv_client,orcid,google_scholar,hunter,apollo}.py`, `tests/*.py` (85 tests, executed), `data/schema/researcher.sql`, `data/exports/researchers_latest.db` (queried), `logs/openalex_expand_20260604_0142.log`, `logs/process_20260604_0252.log`, `dashboard/{generate.py,package.json,vite.config.js,README.md,index.html}`, `dashboard/src/**`, `.openclaw/agents/*.json`, `outreach/{build_recipients.py,send_outreach.py,sent_log.jsonl,campaign_recipients.json}`, `outreach/.wf/{gen_wf.py,gen_sweep.py,build_index.py,indian_dossiers.mjs,indian_sweep.mjs,run_main.json,run_retry.json}`, `outreach/indian_top_researchers/{README.md,_QA_REPORT.md,index.json,01-…76-*.md}`, `docs/market-research.md`, `docs/kanad-gtm-api.md`, `docs/superpowers/plans/2026-04-04-researcher-database-pipeline.md`, `git log`.

External APIs referenced by the code (URLs as hard-coded in the source):
- OpenAlex authors API — https://api.openalex.org/authors · docs https://docs.openalex.org/api-entities/authors
- Semantic Scholar Graph API — https://api.semanticscholar.org/graph/v1 · docs https://api.semanticscholar.org/api-docs/
- ORCID public API v3.0 — https://pub.orcid.org/v3.0 · docs https://info.orcid.org/documentation/api-tutorials/
- NCBI E-utilities — https://eutils.ncbi.nlm.nih.gov/entrez/eutils/{esearch,efetch}.fcgi · docs https://www.ncbi.nlm.nih.gov/books/NBK25497/
- CrossRef REST API — https://api.crossref.org/works · docs https://www.crossref.org/documentation/retrieve-metadata/rest-api/
- arXiv API — https://export.arxiv.org/api/query · docs https://info.arxiv.org/help/api/index.html
- Hunter.io Email Finder — https://api.hunter.io/v2/email-finder · docs https://hunter.io/api/email-finder
- Apollo.io bulk match / people search — https://api.apollo.io/api/v1/people/bulk_match · docs https://apolloio.github.io/apollo-api-docs/
- Resend send API — https://api.resend.com/emails
- Kanad Operations GTM API — https://kanad-api-640826962316.us-central1.run.app (see `docs/kanad-gtm-api.md`)
- Google Scholar via the `scholarly` Python library (no official API; requires proxies)

Sources named in `CLAUDE.md` for the deleted industrial/investor tracks, useful as a starting list for the new pipeline: USPTO PatentsView API (free, no key), EPO OPS (free tier, registration), Lens.org free API, SEC EDGAR Form D filings, SBIR.gov, EU Funding & Tenders portal, India DST/BIRAC grant portals, OpenVC, NfX Signal, AngelList/Wellfound, conference speaker rosters (ACS, AIChE, MRS, APS).
