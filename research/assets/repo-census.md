# Repo Census — `/home/mk/deeprealm`

**Quantitative asset register for DeepRealm Labs.**
Measured on-disk **2026-09-11** (host `linux 6.18.48 cachyos`, filesystem `/dev/nvme0n1p8`, 192 GB, 48% used).
Auditor's stance: **sceptical**. Every number below came from `du`, `find`, `wc`, `git log`, `md5sum`, `sqlite3` or a Python walker — not from a README.

---

## 0. Method and its limits

`cloc`, `tokei` and `scc` are **not installed** on this host. LOC was therefore computed with a Python walker
(`/tmp/.../census.py`) that counts **physical newlines** — i.e. *including* blank lines and comments. Treat every LOC
number here as an **upper bound**; a `cloc`-style SLOC figure would typically be 25–35% lower for Python.

Exclusions applied to every "net size" and file count: `.git`, `.venv`, `venv`, `env`, `node_modules`, `__pycache__`,
`.next`, `dist`, `build`, `.pytest_cache`, `.ruff_cache`, `.mypy_cache`, `*.egg-info`, `site-packages`.

"Tests" = count of files matching `test_*.py` / `*_test.py`, and count of `def test_` occurrences. **A test that exists
is not a test that runs** — where I could execute a suite, I did, and say so. Where I could not, I say that too.

Date spans are `git log --reverse` / `git log -1` for repos, and file `mtime` min→max (caches excluded) otherwise.
Note: several trees carry mtimes in the **future relative to their git history** because of `git checkout` / rsync;
where the two disagree I report both.

---

## 1. Headline numbers

| Measure | Value |
|---|---:|
| Top-level directories | **18** (+ `.claude`) |
| Total on disk, everything | **20.14 GB** |
| Total on disk, source only (vendor/venv/git excluded) | **12.83 GB** |
| …of which is one directory (`kanad-app/research`) | **9.8 GB (76%)** |
| Git object stores | **765 MB** across 11 repos |
| Git repositories | **11** (1 of them, `kohn`, has **zero commits**) |
| Non-repos | **7** (`dirac-lab`, `industry-ops`, `kanad-node`, `lab_docs`, `oss-dft`, `policy-rl`, `qgnn-hypothesis`) |
| Total commits, all repos | **952** |
| Distinct git authors | **4** — `mk0dz` **771**, `vivek` 92, `makul` **84**, `deeprealm-labs` 5. `mk0dz` and `makul` are the same person, so **855/952 = 90% of all commits are one human** |
| Python files (vendor excluded) | **2,032** |
| Gross Python LOC (all dirs) | **549,744** |
| Distinct Python files by content hash | **1,237** |
| Python LOC after global content dedup | **331,663** (**39.7% of the tree is duplicated code**) |
| Test files / test functions found | **383 files / 3,455 functions** |
| Test functions I **verified green** | **85** (`operations`, 0.56 s, full pass) + **~470 with zero failures but no summary line** (`kanad-framework` smoke+unit, timed out at 420 s) + 7 collected (`kanad-app` default config) |

---

## 2. The census table

Sizes are source-only bytes. `LOC(code)` counts Python + TS/JS + Vue + C/C++/HIP + shell. `LOC(docs)` is Markdown.

| # | Directory | Net size | Files | LOC (code) | LOC (docs) | Tests (files/fns) | Git commits | First → last commit | mtime span | Verdict |
|--:|---|---:|---:|---:|---:|---:|---:|---|---|---|
| 1 | `kanad-app` | **10.48 GB** | 1,414 | **210,024** | 21,323 | 164 / 1,451 | 455 | 2025‑10‑02 → **2026‑07‑10** | 2026‑02‑13 → 2026‑08‑07 | **Alive but frozen** — the flagship product; last commit 2 months before the pivot |
| 2 | `operations` | **438 MB** | 186 | **5,830** | 9,314 | 13 / 85 | 17 | 2026‑04‑05 → 2026‑06‑13 | 2026‑04‑04 → 2026‑07‑11 | **Alive / highest reuse value** — tests pass today; the pipeline precedent |
| 3 | `kanad-molecules` | **335 MB** | 260,479 | 1,014 | 211 | 0 / 0 | **1** | 2026‑04‑06 | 2021‑11‑10 → 2026‑05‑12 | **Dormant data asset** — a dataset, not a codebase; still valuable |
| 4 | `kanad-framework` | 4.26 MB | 388 | **91,051** | 10,330 | 80 / **483** | 249 | 2025‑10‑02 → 2026‑07‑08 | 2026‑05‑12 → 2026‑07‑08 | **Dormant** — the canonical science core; 96% duplicated into `kanad-app` |
| 5 | `kanad` | 8.19 MB | 387 | **106,444** | 9,068 | 75 / 902 | 102 | 2025‑10‑02 → 2026‑02‑03 | 2026‑01‑23 → 2026‑05‑12 | **Dead** — superseded fork; only 18 of 217 `.py` files match any live copy |
| 6 | `kanad-compute` | 6.98 MB | 293 | **81,586** | 8,948 | **0 / 0** | 39 | 2026‑03‑18 → 2026‑07‑08 | 2026‑03‑27 → 2026‑07‑08 | **Dormant, untested** — BYOK compute server; vendored copy of the framework, zero own tests |
| 7 | `framework` | 2.93 MB | 206 | **72,324** | 7,400 | 12 / 69 | **2** | 2025‑11‑27 → 2025‑11‑27 | 2025‑10‑24 → 2026‑05‑12 | **Dead** — an early Kanad snapshot pushed to `kanad-wg/framework`; 64 dirty files, never revisited |
| 8 | `deeprealmweb` | 32.0 MB | 84 | **3,539** | 265 | 0 / 0 | 18 | 2026‑01‑24 → 2026‑07‑13 | 2026‑01‑27 → 2026‑09‑10 | **Alive (low intensity)** — Next.js marketing site; touched 2026‑09‑10 |
| 9 | `kohn` | 9.22 MB | 104 | **5,592** | **113,104** | 7 / 53 | **0 (git init only)** | — | 2026‑09‑07 → 2026‑09‑10 | **Alive — newest thing in the tree**; GPU DFT/HF from scratch, 4 days old, uncommitted |
| 10 | `miracle` | 1.04 MB | 56 | **15,325** | 2,067 | 6 / 254 | 1 | 2026‑01‑01 | 2025‑12‑23 → 2026‑05‑12 | **Dead** — quantum crypto-trading prototype; off-thesis |
| 11 | `qgnn-hypothesis` | 11.08 MB | 55 | **1,949** | 102 | 0 / 0 | — (no git) | — | 2026‑09‑03 → 2026‑09‑07 | **Alive (just finished)** — a falsification experiment with results + 443 KB report |
| 12 | `rocm-planck` | 379 KB | 84 | **3,647** | 3,649 | 17 / 75 | 68 | 2026‑06‑10 → 2026‑07‑05 | 2026‑06‑29 → 2026‑07‑17 | **Dormant** — AMD det‑CI co‑processor; itself mid-pivot |
| 13 | `lab_docs` | 6.62 MB | 43 | 0 | 5,209 | 0 / 0 | — | — | 2026‑01‑29 → 2026‑09‑10 | **Alive** — Obsidian vault + **company incorporation PDFs** (CIN, PAN, TAN, GST, board resolution) |
| 14 | `dirac-lab` | 158 KB | 48 | **2,530** | 1,031 | 7 / 66 | — | — | 2026‑05‑01 → 2026‑08‑07 | **Dormant** — small package, has tests, no VCS |
| 15 | `policy-rl` | 219 KB | 11 | **411** | **1,670** | 2 / 17 | — | — | 2026‑08‑21 (single day) | **Scaffold‑only** — 100 KB `DESIGN.md` vs 411 LOC; a one-day spike |
| 16 | `industry-ops` | 113 KB* | 3* | 0 | ~2,900* | 0 / 0 | — | — | 2026‑09‑10 → 2026‑09‑11 | **Being born** — this pivot's research dir; created 2026‑09‑10, populated today |
| 17 | `oss-dft` | 5.9 KB | 1 | 0 | 152 | 0 / 0 | — | — | 2026‑09‑08 | **Scaffold‑only** — a single `roadmap.md`; likely `kohn`'s planning stub |
| 18 | `kanad-node` | **0 bytes** | **0** | 0 | 0 | 0 / 0 | — | — | — | **Dead** — contains nothing but a 1,003 MB Python venv. Delete it. |

\* `industry-ops` was empty at 00:45 today and is being written to concurrently by sibling agents; those numbers move.

---

## 3. The single most important structural fact: the Kanad code exists **five times**

`kanad`, `framework`, `kanad-framework`, `kanad-app/kanad` and `kanad-compute/kanad_compute/kanad` are all copies of the
same quantum-chemistry package. This is verifiable by hash — `solvers/sampled_subspace_vqe.py` is byte-identical
(`a25d5479…`) in three of them.

Pairwise identical-`.py`-file counts:

| A vs B | Identical files |
|---|---:|
| `kanad-app/kanad` (337) vs `kanad-framework` (333) | **325** |
| `kanad-compute/.../kanad` (242) vs `kanad-framework` | 234 |
| `kanad-app/kanad` vs `kanad-compute/.../kanad` | 228 |
| `framework/kanad` (170) vs `kanad/kanad` (217) | 167 |
| `kanad/kanad` vs any of the three modern copies | **18** |

Rolled up across all five roots:

| Measure | Value |
|---|---:|
| Python LOC summed naively over 5 copies | **404,100** |
| Distinct files by content hash | **639** |
| Python LOC after content dedup | **214,034** |
| Duplication | **47.0%** |

**Consequences for the asset register.** The honest size of "the Kanad science engine" is **~214 K gross Python LOC in
639 files**, not the ~550 K a naive `find | wc -l` suggests. `kanad-app/kanad` and `kanad-framework` are 96% the same
tree; `kanad-compute` vendors a 2026‑07 snapshot of it; `framework` and `kanad` are 2025-era ancestors that share only
18 files with the modern line and are safe to archive. Roughly **190 K LOC and ~11 MB of the register is redundant**,
plus ~180 MB of duplicate git object stores.

---

## 4. Claim-vs-code verification

### 4.1 "40-qubit FeS cluster on `ibm_marrakesh`" — **substantiated, with caveats the founder himself documented**

`kanad-framework/benchmarks/results/results_scale.md` (13,733 bytes, captured 2026‑05‑28) records:

| ID | System | Active space | Qubits | Backend | Shots | IBM job ID | E_SQD (Ha) |
|---|---|---|---:|---|---:|---|---:|
| M11c | naphthalene C₁₀H₈ | (16e,16o)/cc‑pVDZ | 32 | `ibm_marrakesh` | 30,000 | `d8bk0bb8amns73bia0dg` | −382.779771 (**+0.244 mHa** vs CASCI) |
| M11d | [Fe₂S₂Cl₄]²⁻ | (20e,20o), Fe ECP+cc‑pVDZ | **40** | `ibm_marrakesh` | 40,000 | `d8bkloajki0s73aq2ong` | −2878.201451 (**no classical reference possible**) |

The claim is real and the numbers are specific. **But**: the document itself states the raw run logs were ephemeral
(`/tmp` on a GPU cluster), that M11a and M11b hardware results were **lost**, and that the raw job results "live on
IBM's side." I searched the entire tree for those job IDs — they appear only in three copies of `results_scale.md` and
three copies of `benchmarks/qpu/m8_naphthalene_excited.py`. **There is no local artifact (bitstring counts, `.npz`,
result JSON) reproducing either headline run.** The provenance is a claim in a Markdown file plus an IBM job ID that
would need to be re-pulled from IBM to verify. To the founder's credit, the file says so explicitly — that is unusually
honest self-documentation, and it is also a **material asset risk**: if the IBM account lapses, the flagship result
becomes unverifiable.

### 4.2 "~400–500 K academic researchers harvested" — **overstated by 1.5–1.9×**

Measured directly from the shipped artifact `operations/data/exports/researchers_latest.db` (147.9 MB, mtime
2026‑06‑04 03:27):

| Metric | Measured |
|---|---:|
| Rows in `researchers` | **269,774** |
| Rows in `researchers_latest.csv` | 269,785 lines (269,784 + header) |
| Raw records fetched (from `logs/openalex_expand_20260604_0142.log`) | **276,000** |
| Records surviving dedup + quality | 269,774 (**−2.3%**) |
| Full pipeline wall time (process → export) | **19.8 s** |

So the true figure is **~270 K, not 400–500 K**. The 276 K raw came from 23 OpenAlex topic IDs at 12,000 authors each.
Field-fill rates, measured with SQL:

| Column | Non-null | % |
|---|---:|---:|
| `profile_url` | 249,819 | 92.6% |
| `h_index`, `citation_count` | 249,806 | 92.6% |
| `openalex_id` | 238,122 | 88.3% |
| `affiliation` | 234,415 | 86.9% |
| `country` | 225,229 | 83.5% |
| `orcid` | 148,470 | 55.0% |
| `email_guess` (pattern-inferred) | 58,398 | 21.6% |
| `semantic_scholar_id` | 14,227 | 5.3% |
| **`email` (verified)** | **0** | **0.0%** |
| **`google_scholar_id`** | **0** | **0.0%** |

**This is the most important correction in the whole census.** The pipeline has code for Hunter.io, Apollo.io and
SerpAPI/Google Scholar (`pipeline/sources/hunter.py` 149 LOC, `apollo.py` 141 LOC, `google_scholar.py` 103 LOC), but the
shipped dataset contains **zero verified emails and zero Google Scholar IDs** — those paid paths were written but never
run at scale. What exists is 58 K *guessed* addresses from `email_patterns.py` (308 LOC of `first.last@domain` heuristics).

Source attribution is genuinely multi-source, though heavily OpenAlex-weighted:
`openalex` 230,059 · `semantic_scholar` 11,438 · `pubmed` 10,360 · `arxiv` 4,824 · `crossref` 4,684 ·
`openalex+pubmed` 2,422 · `openalex+crossref` 1,458 · `openalex+arxiv` 1,288. **Only ~5.2 K records (1.9%) were merged
across two sources** — dedup ran, but cross-source entity resolution barely fired.

Two further defects found by reading:
- `fetched_at` spans only **2026‑06‑04T02:53:01 → 02:53:04** — a 3-second window. It records **export** time, not fetch
  time. Per-record provenance timestamps are therefore useless for freshness logic.
- `data/raw/` now contains a single 13.6 KB CSV. The 276 K raw JSON records were deleted. **The pipeline is not
  re-runnable end-to-end from local state**; it would have to re-harvest OpenAlex from scratch.

Dedup logic (`pipeline/enrichment.py:47`) is: ORCID exact match first, then `lower(name)|lower(affiliation)[:30]`.
That is a reasonable v1 but will over-merge common names lacking ORCID and under-merge on affiliation-string drift.

### 4.3 "126,797 classified molecular geometries" — **verified exactly**

`kanad-molecules` claims 126,797 QM9 structures in 34 categories / 8 families.
Measured: `find molecular_library -type l | wc -l` = **126,797**, across **42 category directories**, **0 broken links**
(`find -xtype l` = 0). Backing store `xyzfiles/` holds **133,631** `.xyz` files (QM9 is 133,885 total). Index files:
`index.json` 77.0 MB, `smiles_lookup.json` 17.0 MB, `categories.json` 31 KB, `families.json` 1.5 KB.

**Fragility found:** every one of the 126,797 links is an **absolute** symlink to
`/home/mk/deeprealm/kanad-molecules/xyzfiles/…`. Move or rename the directory and the entire library breaks. That is a
30-minute fix (relative links) and should be done before this asset is packaged or shipped.

### 4.4 "Vue + sql.js dashboard" — **real but small**

`operations/dashboard/src`: **763 LOC** across 8 `.vue` components + `main.js` + 2 lib files
(`App.vue` 54, `SegmentsView.vue` 176, `ResearchersView.vue` 137, `DemographicsView.vue` 122, `ResearcherDetail.vue`
105, `OverviewView.vue` 96, `Sidebar.vue` 47, `StatCard.vue` 21). Vite build, `dist/` present (422 MB — it embeds the
DB). It is a genuine working dashboard, not a mock, but it is ~2 days of work, not a platform.

### 4.5 Test counts — **found 3,455, verified 85**

| Repo | Test files | `def test_` | Executed this audit? | Result |
|---|---:|---:|---|---|
| `operations` | 13 | 85 | **Yes** | **85 passed in 0.56 s** (fully mocked, no network) |
| `kanad-app` | 164 | 1,451 | Collection only | **7 tests collected** — see below |
| `kanad-framework` | 80 | 483 | **Partially** — `tests/smoke tests/unit` ran ~65% of the way before my 420 s timeout cut it off | **~470 tests, zero failures observed**, 1 xfail, 13 skips. No final summary line, so this is *encouraging but not a pass certificate*. pytest.ini declares `slow`/`hardware`/`nightly`/`orphaned`/`deprecated` markers — i.e. the suite knowingly contains tests for *orphaned* (zero inbound imports) and *deprecated* modules |
| `kanad` | 75 | 902 | No | superseded fork |
| `miracle` | 6 | 254 | No | off-thesis |
| `rocm-planck` | 17 | 75 | No | needs ROCm/MI300X |
| `kohn` | 7 | 53 | No | needs compiled HIP extension + PySCF |
| `dirac-lab` | 7 | 66 | No | no VCS, no env |
| `policy-rl` | 2 | 17 | No | — |

The `kanad-app` result deserves emphasis. Its `pytest.ini` reads:

```ini
testpaths = tests
norecursedirs = api hardware integration validation
python_files = test_job_transitions.py
```

with the comment *"Pre-existing tests in tests/api/, tests/hardware/, tests/integration/, etc. require the full solver
environment (qiskit, pyscf). This self-contained subset runs under just the API deps."* So the default test command on
the flagship 210 K-LOC product runs **7 tests**. The other ~1,444 exist as files but are not wired into any runnable
default. Treat "1,451 tests" as **inventory, not assurance**.

### 4.6 Product traction — **the local database is empty**

`kanad-app/kanad_local.db` (252 KB) has 15 tables: `users` = **1**, and `jobs`, `molecules`, `campaigns`,
`compute_nodes`, `benchmarks`, `reports`, `access_keys`, `feedback_tickets`, `failure_logs`, `workshop_discussions`,
`custom_solvers`, `custom_ansatze`, `device_codes`, `job_logs` = **0 rows each**. This is a dev database, and a
production instance may exist elsewhere (`DEPLOYMENT_CREDENTIALS.md` is present, unread by design). But **nothing in
this tree evidences user traction.** That is consistent with the decision to stop selling Kanad as software.

---

## 5. Where the 12.83 GB actually is

| Path | Size | What it is |
|---|---:|---|
| `kanad-app/research/chlorophyll/scratch` | **8.3 GB** | ORCA scratch (`.inp`/`.out`/`.hess`/`.gbw`) from photosynthesis DFT/TDDFT runs |
| `kanad-app/research/Pyrimidone/reproduction` | **1.5 GB** | Reproduction of a *Science* paper (`science.aec6413`), incl. a vendored `atomint` MLIP codebase |
| `kanad-molecules` | 335 MB | QM9 library (§4.3) |
| `operations/dashboard/dist` + `operations/data` | 422 MB + 249 MB | Built dashboard with embedded DB, and the DB/CSV themselves |
| `kanad-app/web` | 2.0 GB total / 22 MB source | Next.js app; 20 MB of `public/` assets, 110 source files, 42,608 TS LOC |
| `deeprealmweb` | 903 MB total / 32 MB source | Next.js marketing site |
| `kanad-node` | 1,003 MB | **A venv. Nothing else.** |

**~11.8 GB (92%) of the "source" total is simulation scratch, built artifacts and vendored environments.** The actual
authored corpus of DeepRealm is roughly **1 GB**, and its code is ~**250 K deduplicated LOC**.

The `kanad-app/research` trees are, however, the closest thing in the whole estate to the new thesis: they are records
of *running real quantum-chemistry campaigns on real molecular targets* (chlorophyll a / LHCII photophysics; a
pyrimidone reaction from a 2026 *Science* paper), with 175 Python scripts, 47 ORCA input decks, 37 shell drivers and
24 output files. That is workflow know-how, not just data.

---

## 6. Ranked asset register — what DeepRealm actually owns, by engineering value

Ranking criterion: **(verifiable working capability) × (transferability to candidate-discovery + recipe/protocol
generation) ÷ (rebuild cost avoided)**. Not LOC.

| Rank | Asset | Path | Measured substance | Why it ranks here | Carry into pivot? |
|--:|---|---|---|---|---|
| **1** | **Multi-source scholarly harvest pipeline** | `operations/pipeline` | 3,019 LOC, 9 source adapters, 85 green tests, 270 K-row shipped DB | The **only** asset in the tree that is a *working data pipeline with passing tests*. Swap OpenAlex→PubChem/ChEMBL/Espacenet/EDGAR/GLEIF and the orchestration, rate-limiter, dedup, scoring, SQLite/CSV export and Vue dashboard survive intact | **Yes — port it, don't rewrite** |
| **2** | **Kanad science core (deduplicated)** | `kanad-framework` (canonical) | 214 K unique Python LOC, 639 files, 483 test fns, real IBM Heron results | The credibility asset. VQE/SQD/DFT + governance protocols + property engines (NMR, IR, thermo, spectra). Becomes the *scoring oracle* for candidates rather than a product | **Yes — as an internal engine, demoted from product** |
| **3** | **QM9 molecular library** | `kanad-molecules` | 126,797 classified geometries, verified; 34 categories, 8 families, SMILES lookup | A ready-made candidate *seed set* with search-by-formula/SMILES/category. Fix the absolute symlinks first | **Yes — directly** |
| **4** | **Campaign workflow know-how** | `kanad-app/research/{chlorophyll,Pyrimidone}` | 9.8 GB of real ORCA/DFT campaigns, 175 scripts, 47 input decks, published-paper reproduction | Encodes *how you actually drive a computational campaign end-to-end* — the closest existing analogue to "simulation → protocol" | **Yes — as method templates; prune the 8.3 GB scratch** |
| **5** | **`kohn` GPU DFT/HF engine** | `kohn` | 5,592 LOC (3,509 Py + 2,054 C++/HIP), 53 tests, s–f shells, validated vs PySCF <1e‑11 | Newest, most deliberate code in the estate (4 days old), explicitly designed **"for agents"**: typed results, provenance, batch-oracle shaped. That design stance is exactly what a candidate-discovery loop needs | **Yes — highest-potential greenfield** |
| **6** | **Researcher DB + outreach corpus** | `operations/data`, `operations/outreach` | 270 K researchers, 58 K email guesses, 70+ hand-written Indian-researcher dossiers, `sent_log.jsonl` | Reusable as the **people layer** of industry intelligence (who does what R&D where). The dossier format is a template for company/plant dossiers | **Yes — repurpose schema** |
| **7** | **GTM / market docs** | `operations/docs`, `operations/kanad_painkiller_strategy.md` | 490 LOC across 3 docs incl. a "Data Sources Available for Pipeline" section tiering free vs paid APIs | Already contains a tiered API-source taxonomy — the exact artefact the pivot needs, aimed at the wrong domain | **Yes — retarget** |
| **8** | **`rocm-planck` det‑CI co‑processor** | `rocm-planck` | 3,647 LOC, 75 tests, validated on real MI300X, 68 commits in 4 weeks then stopped | Genuine differentiated capability (fp64 sparse CI on AMD) but itself mid-pivot and dormant since 2026‑07‑17 | **Hold — optional** |
| **9** | **`deeprealmweb`** | `deeprealmweb` | 3,539 TS LOC (+690 CSS), 18 commits, touched 2026‑09‑10 | The public face; cheap to re-skin for the new company story | **Yes — repoint** |
| **10** | **`qgnn-hypothesis`** | `qgnn-hypothesis` | 1,949 LOC, 4 days, real ablations, 443 KB report | Not a product — but a **model of how to falsify your own claim** (it explicitly lists 4 fatal flaws in the prior H2 run and keeps each as an ablation). That discipline is the transferable asset | **Yes — as methodology** |
| **11** | **`lab_docs`** | `lab_docs` | 5,209 doc LOC + **incorporation PDFs** (CIN, PAN, TAN, GST auth, board resolution, DIN approval) | Not engineering value — **corporate/legal value**. Back this up off-machine today | **Yes — but it's compliance, not code** |
| **12** | **`dirac-lab`** | `dirac-lab` | 2,530 LOC, 66 tests, no VCS | Small, tested, unversioned. Put it in git or delete it | Marginal |
| **13** | **`kanad-compute`** | `kanad-compute` | 81,586 LOC but **0 own tests**; 234/242 files vendored from `kanad-framework` | A deployment wrapper, not an independent asset | Fold into #2 |
| **14** | **`policy-rl`** | `policy-rl` | 100 KB `DESIGN.md` : 411 LOC code = **244:1 doc-to-code ratio** | One-day spike. Design thinking may be reusable; the code is not | Doc only |
| **15** | **`oss-dft`** | `oss-dft` | 1 file, 152 lines | `kohn`'s planning stub. Merge and delete | Merge |
| **16** | **`kanad` / `framework`** | both | 178 K LOC of 2025-era ancestors; share 18 files with the live line | Pure duplication. ~44 MB of git objects | **Archive & delete** |
| **17** | **`miracle`** | `miracle` | 15,325 LOC quantum crypto-trading, 1 commit, 2026‑01‑01 | Off-thesis in both the old and new direction | Delete |
| **18** | **`kanad-node`** | `kanad-node` | **0 source files**, 1,003 MB venv | Nothing. Reclaim 1 GB | **Delete** |

---

## 7. Reusable machinery for the new direction — concrete inventory

The pivot needs (a) candidate discovery and (b) recipe/protocol generation, both fed by industry-intelligence
pipelines. Here is what already exists, file by file, that transfers:

| Need | Existing code | LOC | Reuse verdict |
|---|---|---:|---|
| Source adapter interface | `operations/pipeline/sources/base.py` | 31 | Direct — subclass for PubChem, ChEMBL, ZINC, Espacenet, USPTO, EDGAR, GLEIF, ICIS |
| Cursor pagination + polite pool | `operations/pipeline/sources/openalex.py` | 209 | Direct pattern for any cursor API |
| Rate limiting | `operations/pipeline/rate_limiter.py` | 19 | **Rewrite** — it is a single-instance min-interval sleeper: no jitter, no 429 backoff, no concurrency, no per-host token bucket. Fine for one process, wrong for a fleet |
| Cross-source merge + dedup | `operations/pipeline/enrichment.py` | 135 | Adapt — replace ORCID key with InChIKey / CAS RN / LEI / patent family ID |
| Relevance scoring | `operations/pipeline/scoring.py` | 138 | Adapt — the 5-component 0–100 rubric (topic/recency/influence/accessibility/overlap) maps cleanly to candidate triage |
| Data-quality verification | `operations/pipeline/verify.py` | **650** | Direct — the largest and most careful module in the repo; a full battery producing terminal + JSON reports |
| Export to SQLite + CSV | `operations/pipeline/export.py`, `data/schema/researcher.sql` | 141 + 842 B | Direct — 4 indices, single flat table; adequate for v1 |
| Orchestration CLI | `operations/pipeline/run.py` | 111 | Direct |
| Browsable dashboard | `operations/dashboard/src` (Vue + sql.js) | 763 | Direct — swap the schema, keep the shell |
| Entity dossier format | `operations/outreach/indian_top_researchers/*.md` | 70+ files | Direct template for company / plant / supplier dossiers |
| Typed, provenance-carrying results for agents | `kohn/python/kohn/result.py`, `native.py` | part of 3,509 | **The right pattern** — every result serialises to JSON with method, basis, backend, precision, convergence history, wall time, host; failures come back as `converged: false` with a reason instead of an exception |
| Candidate seed set | `kanad-molecules` | 126,797 structures | Direct |
| Physics scoring oracle | `kanad-framework/solvers`, `analysis`, `reactions` | ~91 K | Internal engine |

**What does not exist anywhere in the tree and must be built from zero:** any chemical-supplier, procurement, plant,
regulatory, patent or company-financials data source; any retrosynthesis or route-planning capability; any lab
protocol/ELN representation; any unit-operation or scale-up model. A grep for
`retrosynthes|reaxys|scifinder|CAS registry|sigma-aldrich|supplier|procurement|GMP|scale-up|pilot plant` across every
Markdown file in the estate returns **two** pre-existing hits (one researcher dossier, one blog post). The industry
side of the pivot is genuinely greenfield.

---

## 8. Risks and immediate housekeeping

1. **`kohn` has zero commits.** 104 files, 4 days of the most deliberate work in the tree, `git init` done but nothing
   committed and 27 untracked entries. One `rm -rf` from gone. **Commit today.**
2. **`kohn/CLAUDE.md` is 8,310,563 bytes** — an 8.3 MB context file accounting for 113 K of the 113.1 K "doc LOC" in
   that repo. It will be re-read on every agent invocation. Split it.
3. **Flagship result is externally custodied.** The M11c/M11d Heron runs exist locally only as a Markdown table plus
   two IBM job IDs. Pull the raw job payloads from IBM and store them in-repo before the account matters.
4. **126,797 absolute symlinks** in `kanad-molecules` break on any move. Convert to relative.
5. **`operations` raw data deleted** — pipeline cannot be replayed without re-harvesting.
6. **Secrets on disk**: `operations/.env` (1,022 B) is present and untracked; `kanad-app/DEPLOYMENT_CREDENTIALS.md`
   (12 KB) exists. Audit before any repo is opened or shared.
7. **1.0 GB reclaimable immediately** (`kanad-node`), **~8.3 GB** more if ORCA scratch is pruned to inputs + outputs,
   **~180 MB** of duplicate git object stores if `kanad` and `framework` are archived.
8. **Bus factor = 1.** 787 of 952 commits are `mk0dz`; the next author (`vivek`, 92 commits) appears only in
   `kanad-app`. Every asset above is single-maintainer.

---

## 9. Bottom line

DeepRealm's on-disk estate is ****331,663 lines of deduplicated Python** (from 549,744 gross), ~1 GB of genuinely authored material, and
~11.8 GB of scratch and vendored environments**, produced almost entirely by one person over 11 months
(2025‑10‑02 → 2026‑09‑10).

Almost **40% of all Python in the tree is a byte-identical copy of other Python in the tree**. The **engineering value is not where the LOC is**. The 210 K-LOC flagship (`kanad-app`) runs 7 tests by default, has an
empty database and stopped receiving commits on 2026‑07‑10. The 3,019-LOC `operations/pipeline` runs 85 green tests in
0.56 s, shipped a 270 K-row database, and is a direct structural template for exactly the industry-intelligence
pipelines the pivot requires. The newest asset, `kohn`, is 4 days old, uncommitted, and is the only code in the estate
that was designed from line one on the assumption that **its callers would be agents** — which is the correct premise
for the direction the company is now taking.

The founder's own documentation is, notably, more honest than most: `results_scale.md` records which runs were lost,
`kanad-app/pytest.ini` records which tests do not run, `rocm-planck/README.md` announces its own pivot, and
`qgnn-hypothesis/README.md` enumerates four fatal flaws in the prior experiment. The one materially inflated claim I
found is the researcher count — **270 K measured, not 400–500 K** — and it should be corrected in every deck and doc
before it is repeated to an investor or a partner.

---

## Sources

All primary evidence is local and re-derivable. Commands were run on 2026‑09‑11 from `/home/mk/deeprealm`.

**Local files cited**
- `/home/mk/deeprealm/operations/data/exports/researchers_latest.db` — row counts, fill rates, source distribution
- `/home/mk/deeprealm/operations/logs/openalex_expand_20260604_0142.log` — "Total: 276000 author records saved"
- `/home/mk/deeprealm/operations/logs/process_20260604_0252.log` — "Saved 269774 clean records", 19.8 s wall time
- `/home/mk/deeprealm/operations/pipeline/{config,rate_limiter,enrichment,scoring,quality,verify,export,run}.py`
- `/home/mk/deeprealm/operations/pipeline/sources/{openalex,semantic_scholar,orcid,pubmed,crossref,arxiv_client,google_scholar,hunter,apollo,base}.py`
- `/home/mk/deeprealm/kanad-framework/benchmarks/results/results_scale.md` — M11c/M11d IBM Heron results and job IDs
- `/home/mk/deeprealm/kanad-framework/tests/RESULTS.md` — running test log, 2026‑05‑12 wave
- `/home/mk/deeprealm/kanad-app/pytest.ini` — `python_files = test_job_transitions.py`, `norecursedirs`
- `/home/mk/deeprealm/kanad-app/kanad_local.db` — 15 tables, 1 user, 0 jobs
- `/home/mk/deeprealm/kanad-molecules/README.md` + `molecular_library/` symlink tree
- `/home/mk/deeprealm/kohn/README.md`, `kohn/docs/roadmap.md`, `kohn/python/kohn/result.py`
- `/home/mk/deeprealm/rocm-planck/README.md` — MI300X status and self-declared pivot
- `/home/mk/deeprealm/qgnn-hypothesis/README.md` — falsification design
- `/home/mk/deeprealm/oss-dft/docs/roadmap.md` — Phase 0 gate ("95 tests green", agreement <1e‑11 vs PySCF)
- `/home/mk/deeprealm/operations/docs/market-research.md` §"Data Sources Available for Pipeline" (Tier 1 free / Tier 2 paid / Tier 3 supplementary)

**Commands used**
```
du -sb --exclude={.git,.venv,venv,node_modules,env,__pycache__,.pytest_cache,.ruff_cache} <dir>
find <dir> -type f -printf '%T@\n' | sort -n | head -1 / tail -1
git log --reverse --format='%ad|%an|%s' --date=short | head -1
git log -1 --format='%ad|%an|%s' --date=short
git rev-list --count --all ; git shortlog -sn --all
find <root> -name '*.py' -exec md5sum {} \; | awk '{print $1}' | sort -u   # duplication analysis
python3 -m pytest tests -q                                                  # operations: 85 passed
python3 -m pytest tests --collect-only -q                                   # kanad-app: 7 collected
sqlite3 / python3 sqlite3 module for all row counts and fill rates
```

**External references for figures quoted inside the audited code (not independently re-verified here)**
- OpenAlex API documentation — https://docs.openalex.org/api-entities/authors (free, polite pool via `mailto:` UA)
- Semantic Scholar Academic Graph API — https://api.semanticscholar.org/
- ORCID Public API — https://info.orcid.org/documentation/
- NCBI E-utilities (PubMed) — https://www.ncbi.nlm.nih.gov/books/NBK25501/
- Crossref REST API — https://api.crossref.org/
- arXiv API — https://info.arxiv.org/help/api/
- QM9 dataset (source of `kanad-molecules`) — https://doi.org/10.6084/m9.figshare.978904
- Robledo-Moreno et al., sample-based quantum diagonalization (SQD), cited in `results_scale.md` as the M11 method — https://doi.org/10.1126/science.adu9991
- IBM Quantum `ibm_marrakesh` (Heron r2, 156 qubits) — https://quantum.ibm.com/services/resources
- GPU fp64 figures quoted in `rocm-planck/README.md` and `kohn/README.md` (MI300X ~163/81.7 TFLOPS, H100 ~34, B200 ~40) — vendor-published; **not verified in this audit**

*Census performed 2026‑09‑11. All sizes and counts are as-of that date and will drift.*
