# Product Surface Dossier — deeprealmweb + kanad-app

**Compiled:** 2026-09-11 · **Scope:** `/home/mk/deeprealm/deeprealmweb` (marketing site) and
`/home/mk/deeprealm/kanad-app` (the Kanad product: FastAPI backend + Next.js app), plus a
file-name-only inventory of `/home/mk/deeprealm/lab_docs/deeprealm-docs/`.
**Method:** source read (not docs-trusted), `git log` / branch diffing, file mtimes, LOC counts,
SQLite inspection, and **live HTTP probes of production** run 2026-09-11. Secrets in `.env` files
were listed by key name only; no secret values were opened or recorded.

> **Headline finding, stated once.** The customer-facing surface is **not one thing that needs a
> decision — it is two things in opposite states.** The DeepRealm marketing site *has already been
> torn down*: on **2026-08-29** `origin/main` of `deeprealmweb` was force-replaced with a static
> **voice-AI** marketing site, and `deeprealm.in` today serves "deeprealm — sovereign voice ai"
> (collections/sales/support calling for Indian NBFCs), byte-identical to that commit. The local
> working copy on this machine is the *stale* Kanad-era tree. Meanwhile **kanad.xyz is still live,
> still billing on Google Cloud, and still gated** — a fully built, 67K-LOC product with **26**
> featured researchers, **~73** allocated user IDs, and **zero community-generated content**, whose
> last code commit and last user signup are both from **10 July 2026**. Nothing has been shut off.

---

## 1. Asset inventory (measured, not claimed)

| Asset | Path | Stack | Size | Last commit | Live? |
|---|---|---|---|---|---|
| DeepRealm marketing site (Kanad era) | `/home/mk/deeprealm/deeprealmweb` | Next.js 16.1.4, React 19.2.3, Tailwind 4, framer-motion 12, KaTeX, Lenis | 3,821 LOC across 21 source files; 5.9 MB of PDFs in `public/` | local `main` @ `dc45966`, **2026-07-13** | **No — superseded** |
| DeepRealm marketing site (current) | same repo, `origin/main` @ `49e26eb` | Hand-written static HTML/CSS (`index.html`, `pricing.html`, `contact.html`, `styles.css`) | 51,131 bytes index | **2026-08-29** | **Yes** — `deeprealm.in`, `deeprealmweb.vercel.app` |
| Kanad backend API | `/home/mk/deeprealm/kanad-app/api` | FastAPI + SQLAlchemy + Alembic, PostgreSQL (Cloud SQL), JWT/OTP, WebSockets, optional Redis fan-out | 24,161 LOC across 71 `.py` files; **173 HTTP/WS endpoints** across 21 routers | **2026-07-10** | **Yes** — Cloud Run, `/api/health` → `{"status":"healthy","version":"0.2.0"}` |
| Kanad web app | `/home/mk/deeprealm/kanad-app/web` | Next.js 16.1.6, React 19.2.3, three.js + react-three-fiber, Monaco, Recharts, remark-math/KaTeX | 42,555 LOC across 108 `.ts/.tsx` files (28,723 in components alone) | **2026-07-10** | **Yes** — `kanad.xyz` (via `www.`), title `Kanad Quantum Lab` |
| Kanad framework (submodule) | `kanad-app/kanad` @ `daee88d` | Python | 8.2 MB, 345 `.py` files | pinned via `.gitmodules` → `deeprealm-labs/kanad` (private) | n/a |
| Applied research workloads | `kanad-app/research` | data + markdown | **9.8 GB** (chlorophyll 8.3 GB, Pyrimidone 1.5 GB, LHCII.pdb 16 MB) | Aug 2026 | n/a |
| Incumbent-workflow intelligence | `kanad-app/docs`, `kanad-app/research/*.md` | markdown | ~370 KB of sourced prose | Jun–Jul 2026 | n/a |

Repo activity: `kanad-app` has **372 commits, 2025-10-02 → 2026-07-10**. `deeprealmweb` has 18
commits on `origin/main`, **2026-01-24 → 2026-08-29**. Every `web/src` and `api` file mtime falls in
2026-02 … 2026-07; **nothing in the product has been touched in ~2 months.**

---

## 2. `deeprealmweb` — what it was, and what replaced it

### 2.1 The Kanad-era site (local `main`, dead)

Four routes: `/` (Hero → About → KanadPreview → Team → Footer), `/kanad` (1,130-line product page),
`/philosophy` (475 lines, backed by `philosophy.md`), `/blog` + `/blog/[slug]` (a hand-rolled 139-line
markdown→blocks renderer with KaTeX, **one post**). No API layer, no auth, no forms, no analytics,
no pricing page anywhere in the tree — a grep for `pricing|price|subscription|credits` across
`app components lib content` returns exactly **one** hit, in the blog post.

Positioning copy, verbatim:

- Metadata title: *"DeepRealm Labs - Real science on quantum."*
- Hero: **REAL SCIENCE on QUANTUM**; About: *"Instruments for the next century of science… We build
  open quantum laboratories for the scientists who actually need the answers — chemists, materials
  researchers, drug designers. Real quantum hardware. Real results. No quantum programming required."*
- Kanad page: *"A research commons for quantum chemistry"* — three surfaces: **Schrödinger Lab**
  (VQE/SQD ground states, NMR/IR-Raman/UV-Vis, thermochemistry, ADME drug-likeness), **Prigogine Lab**
  (MD, reactions/PES, photodynamics), **Workshop Studio** (browser VS-Code, sandboxed Python with
  "30+ pre-loaded modules", publish to a community library).
- Under-the-hood strip claims backends: *IBM Quantum, IonQ, BlueQubit, Statevector/Aer,
  kanad-compute (local)*. Badge on two pages: **"Live at kanad.xyz."**
- Footer: *"© 2026 Deeprealm Labs Pvt. Ltd."*, links to cal.com/mk0dz, lu.ma/deeprealm,
  mk@deeprealm.in, x.com/deeprealmlabs, linkedin.com/company/deeprealmlabs, t.me/deeprealmlabs, and a
  **downloadable `pitchdeck.pdf` (5.06 MB)** exposed publicly with no gate.
- Team: 2 people (Mukul Kumar, Founder & CEO; Vivek Pal, Co-founder & CTO). Git history shows a third
  and fourth (Manjeet Mehra "Co-Founder & Acting Director", Lochan Pokkali "Marketing & Community")
  were added and later removed.

The single blog post (`content/blog/blog1.md`, dated **2026-07-07**, authors Mukul Kumar + Vivek Pal)
is the most substantive marketing asset and is unusually honest: 16 multireference stress tests, 6 on
real IBM hardware, a scale-up to FeMoco's 152-qubit active space, and an explicit statement that it
includes *"the two claims we had to retract after our own review caught them."* Its only commercial
ask: *"a **free three-month access** window, and **compute credits can be granted on an availability
basis**."* **That is the entire monetisation story on the public site — there was never a price.**

### 2.2 What is live today at `deeprealm.in`

`https://deeprealm.in` → 307 → `https://www.deeprealm.in/` → **200**, `<title>deeprealm — sovereign
voice ai</title>`. Content: *"sovereign voice agents for collections, sales and support — in hindi,
english, and the mix of both. on your infrastructure, under india's rules"*, DPDP Act 2023 / RBI
outsourcing / TRAI-DLT / IRDAI compliance framing, "SOC 2 Type II — audit in progress", VPC /
on-prem / air-gapped deployment, a 4-week pilot→production timeline, and interactive formant/vowel
instruments. Trust badges: *"backed by [ iit deep-tech research ] [ google for startups ]"*.

`/pricing.html` publishes **three named tiers with no numbers**: *Pilot* (scoped 4-week, one use case,
one language pair), *Production* (per-minute all-in; billed on connected talk time per second after
the first 30s; AI leg only), *Collections* (performance-linked to kept promises-to-pay, bucket-wise
1–5). Its stated wedge: *"Not one Indian voice AI company publishes its pricing."*

**Two defects visible to any visitor right now:**

1. `pricing.html` line 88 renders an **internal to-do as body copy**: *"This is the draft revamp.
   Before launch, publish the actual pilot floor and the per-minute band here — the category research
   found 13 of 33 competitors with a broken or missing pricing page…"* — i.e. the page whose whole
   claim is "a price you can find without a sales call" publishes no price and says so.
2. `index.html` renders *"representative scenarios for this draft — swap in production figures
   (connect rate, ptp rate, kept-ptp, resolution %) from real deployments before launch"* directly
   beneath two case studies, while the hero badge reads **"live in production."** Verified live:
   `curl https://www.deeprealm.in/pricing.html | grep 'draft revamp'` → 1 match, not an HTML comment.

All Kanad-era paths are gone: `/kanad`, `/philosophy`, `/blog`, `/pitchdeck.pdf`, `/whitepaper.pdf`,
`/philosophy.pdf`, `/main.pdf` all return **404**. The Vercel project (`prj_TeBuAf86UI1eF0MpzXESL9Ny4iAM`,
org `team_KbR6i6B19WDmDbks1tuYtckb`, project `deeprealmweb`) now serves the voice-AI build.

---

## 3. `kanad-app` — the real product surface

### 3.1 Front door: gated, invite-only, no self-serve

`kanad.xyz` is **not a funnel** — it is an allowlist. `web/src/app/page.tsx` (507 lines) is a
three-state OTP machine: enter email → 6-digit code → dashboard. If the email is not already a `User`
row, it falls through to an **access-request form** (name, institution, academic/industry, "what
would you like to explore on Kanad?") and promises *"we'll review your profile and approve access
within 3 business days."* `api/models/access_request.py` and `routes/admin.py` implement the review
queue; approval creates an active user and emails them. `settings.require_access_key = True`.

Consequences worth naming: there is **no signup**, **no pricing page**, **no checkout**, **no trial**,
and **no product tour** on the live app. A visitor's only two public reads are `/library` (a curated
researcher directory) and `/atlas` (a curated idea board). Public marketing copy is one line:
*"Build · Explore · Discover — Quantum Native Digital Laboratory."*

### 3.2 Routes and what each actually does

| Route | LOC | State |
|---|---|---|
| `/` | 507 | **Live** — OTP gate + access request |
| `/dashboard` | 392 | **Live** — merges calculations + jobs + molecules; reconciles orphaned "running" cards against the server |
| `/(labs)/molecular` (Schrödinger Lab) | 17 → `MolecularLab.tsx` **5,079 LOC** | **Live** — the product's centre of mass |
| `/(labs)/environmental` (Prigogine Lab) | 24 → `PrigogineLab.tsx` 1,715 LOC | **Live**, several methods badge-flagged experimental |
| `/workshop` | 512 + `SolverForge` 1,073 + `AnsatzLab` 753 | **Live** — Monaco editor, custom solvers/ansätze, benchmark gate, fork/star/pull-request |
| `/library` | 14 → `LibraryView` | **Live** — public researcher directory |
| `/atlas` | 300 | **Live** — curated idea/discussion board |
| `/reports/[id]`, `/reports/shared/[token]`, `/shared/[token]` | — | **Live** — LLM-generated reports with share tokens |
| `/u/[id]` | — | **Live** — public researcher profile |
| `/admin` | 40 | **Live** — gated to `UserTier.ENTERPRISE` + `admin_role` |
| `/connect-device` | 146 | **Live UI**, but its backend target is `coming_soon` (§3.4) |
| `/docs` | 140 | **Live** — in-app docs renderer |
| `/api/copilot` (Next route handler) | — | **Live** — agentic tool-calling loop |

### 3.3 The backend: 173 endpoints, real science, no commerce

21 routers. Largest: `workshop` (33), `admin` (24), `compute` (18), `auth` (14), `operations` (10),
`campaigns` (9), `reports` (8), `dynamics` (8). Auth is bcrypt + JWT (HS256, **30-day** tokens) with
an `anonymous` fallback user, plus two hard-coded super-admin emails seeded at startup
(`mk@deeprealm.in`, one co-founder address). Users get `KND-####` platform IDs.

**There is no billing.** A full grep for `stripe|razorpay|paddle|paypal|checkout|invoice|payment`
across `api/` and `web/src/` returns **zero** payment integrations — every hit is `subscribe` in the
WebSocket manager or the word "billing" in a comment (`compute.py:267`: *"Billing math is applied
later"*). Tiers are `FREE | PAID | ENTERPRISE`, and a tier is changed **only** by an admin calling
`PATCH /api/admin/…` which sends a "subscription update" email. `jobs_this_month` exists as a column
and is **never written** — it is read once in `/auth/me` and that is all. `free_tier_max_jobs_per_month
= 50` is configured and **never enforced anywhere**. The only tier gate that actually fires is
`calculations.py:747` — free users are capped at `free_tier_max_qubits = 10` for statevector runs.

The one commercial mechanic that *is* implemented is credential trust, not money: **Bring-Your-Own-
Secrets** (2026-06). FREE users pass IBM/IonQ/BlueQubit tokens per request; they live in a
process-local `_transient_credentials[calc_id]`, are scrubbed from persisted config, and a startup
reaper purges any that leaked into terminal `compute_jobs.spec`. PAID users instead run on
Kanad-owned server credentials (`KANAD_IBM_TOKEN` etc.). A migration
(`20260602_01_drop_user_provider_credentials`) dropped the legacy per-user secret columns. The web
CSP is derived from the same env vars the client uses specifically so `connect-src` cannot drift and
leak those tokens. **This is genuinely careful engineering.**

### 3.4 Live vs stubbed — verified against the running server

Probing `GET /api/backends` on production (2026-09-11) returns the *current* truth, and it does not
match the marketing copy:

| Backend | Marketing site says | **Production API says today** |
|---|---|---|
| Statevector (Qiskit) | — | `available`, free, 25 qubits |
| Aer QASM | — | `available`, free, 25 qubits |
| **IBM Quantum** | "Run real quantum on IBM" | **`coming_soon`** — *"moving to Kanad Compute hybrid SQD"* (hard-coded in `backends.py`, with the reason: running VQE directly on QPUs "wastes user credits") |
| **BlueQubit** | "Run real quantum on … BlueQubit" | **`not_configured`** — no server-side token |
| IonQ | "…or IonQ" | `available` (simulator, 29 qubits — *not* trapped-ion hardware) |
| **Kanad Compute** | "kanad-compute (local)" | **`coming_soon`** |

So **the two hardware/GPU paths the public site sells are both switched off in production**, and the
`/connect-device` UI ships in front of a `coming_soon` backend. The framework's IBM results are real
(the blog's 6 hardware runs, the 40-qubit FeS work) — but *the live product cannot currently reach IBM
hardware from the browser.* That gap is the single largest claim-vs-reality delta in this audit.

Elsewhere the app is unusually honest about its own limits. A dedicated `ExperimentalBadge` component
exists *"to honestly mark features that run but are not validated"*, with per-item reasons written into
the UI: NEB *"is unvalidated and needs a product geometry"*; `bond_forming`/`substitution` reaction
types *"run the same bond-stretch PES scan"*; MP2 forces *"fall back to HF"*; VQE/HiVQE/SQD forces use
*"a frozen-parameter path that is inaccurate off-equilibrium."* The codebase enforces a **NO-MOCK-DATA
rule** — commit `3a112a9` (2026-07-08, *"honest quantum provenance + remove dead code & fabricated-data
hacks"*) and comments in `analysis.py` record the removal of hacks that synthesised IR intensities and
equal-height Raman peaks; progress bars were replaced with phase labels rather than fabricated
percentages. **This discipline is the most transferable asset in the repo.**

### 3.5 Tests — thinner than the README implies

`kanad-app/README.md` is a **stale framework README** that claims *"✅ Production-Ready (as of
2025-10-11) · Test Success Rate: 96.5% (441/457)"* while, four sections later, listing *"Currently
implementing Phase 1"* with 8 of 10 boxes **unchecked**. Both cannot be true. Measured reality: 78
test files, **992 `def test_` functions** — but `pytest.ini` sets `python_files = test_job_transitions.py`
and `norecursedirs = api hardware integration validation`, so **a default `pytest` run executes 7
tests.** Everything else requires the full qiskit/pyscf environment and is not wired to CI. The only
GitHub Actions workflows are two submodule-sync/auto-PR jobs — **there is no test or deploy CI.**
`.pytest_cache/v/cache/lastfailed` (2026-04-14) still lists 4 failing selections including
`tests/unit/test_vqe.py`.

---

## 4. Deployment, cost surface, and exposure

From `DEPLOYMENT_CREDENTIALS.md` plus live probes:

- **Backend:** Google Cloud Run `kanad-api`, `us-central1`, project `kanad-early` (number
  `640826962316`), image `gcr.io/kanad-early/kanad-api:latest`, deployed by hand via
  `gcloud builds submit` + `gcloud run deploy`. **Confirmed responding 2026-09-11.**
- **Database:** Cloud SQL PostgreSQL `kanad-pg`, db `kanad_db`, user `kanad_user`.
- **Frontend:** Vercel, `kanad-app.vercel.app` + custom domain `kanad.xyz` / `www.kanad.xyz`.
- **CORS allowlist** already names `kanad.xyz`, `www.kanad.xyz`, `kanad-app.vercel.app`, localhost.
- **Third-party runtime deps:** Resend (3 separate API keys — transactional OTP, marketing,
  full-access broadcast), Anthropic Claude (`claude-sonnet-4-5-20250929`) with Gemini fallback
  (`gemini-3-pro-preview` → `2.5-flash` → `2.0-flash-lite`), and **Xiaomi MiMo**
  (`api.xiaomimimo.com/v1`, `mimo-v2.5-pro`) for the Copilot agent.
- **Their own doc flags the exposure:** *"Cloud SQL authorized network is `0.0.0.0/0` — restrict to
  Cloud Run egress IPs for production."* Combined with a live, unattended service holding real user
  PII (names, institutions, emails) and, historically, transient third-party API tokens, this is the
  most urgent item in this dossier regardless of which direction the company takes.
- The local dev DB `kanad_local.db` (2026-06-02, 254 KB) is effectively empty — **1 user, 0 jobs,
  0 molecules** — so nothing about scale can be inferred from it. Production is the only truth.

---

## 5. Real traction, pulled live from production (2026-09-11)

| Metric | Value | Source |
|---|---|---|
| Featured researchers in public directory | **26** | `GET /api/auth/researchers` |
| Highest allocated platform ID | **KND-0073** → ≥73 user rows ever created | same |
| Directory composition | 22 academic, 2 industry, 2 unset; 23 with an institution | same |
| First / last directory signup | **2026-03-11** → **2026-07-10** | same |
| Atlas ideas | **6 — all `is_curated=1`, all authored "Kanad Team"**; newest 2026-07-03; **0 community posts** | `GET /api/atlas/ideas` |
| Public reports | **3 — all by Mukul Kumar**; newest **2026-04-05** | `GET /api/reports/public` |
| Public workshop solvers | **4 — all by Mukul Kumar**; newest 2026-07-06 | `GET /api/workshop/public/solvers` |
| Public workshop ansätze | **0** | `GET /api/workshop/public/ansatze` |

Institutions represented include **IISc, IIT Bombay, IISER Kolkata, IIT ISM Dhanbad, CDRI Lucknow,
SVNIT, REVA, RV University, M S Ramaiah, Saveetha, Chandigarh University**, plus **Mitsui-ICReDD Lab**
(Japan) and two industry accounts (ACKO, Robosoft). Note the directory is **curated** — `list_researchers`
skips anyone without `preferences.featured`, so 26 is the *shown* set, not the registered set.

**The honest read:** ~73 invited accounts, a credible academic guest list including two IIT/IISc
professors and one ICReDD lab, and **not a single artefact created by anyone other than the founder**
— zero community solvers, zero community ideas, zero third-party public reports. The community-commons
positioning ("publish to the community library", "a research commons") has **no community.** Last
sign of life anywhere in the system: **10 July 2026**.

### 5.1 What the company has claimed to investors

`deeprealmweb/ycombinaterapp.txt` (75 KB, Y Combinator application, undated but internally consistent
with early/mid-2026) states plainly: **"How many are paying?" → no paying users; revenue model still
being developed.** It projects *"10 to 20 enterprise deals this year using a SaaS subscription model…
roughly **$1M in revenue** (2026)"* (~₹8.8 crore at an assumed ₹88/USD — **rate assumed, verify**),
benchmarked against Schrödinger's *"tens to hundreds of thousands of dollars for licenses."* Its stage
plan asks **$1–2M seed → $25–50M pre-Series A → a $2B "Series A mega-round"**, and claims a
**"proprietary database of 848,671 mapped researchers across 7 high-value scientific fields."** Founder
equity stated at 84%. **None of these numbers are corroborated by anything in either codebase**, and the
848,671 figure is materially larger than the ~400–500K harvested-researcher figure used elsewhere — a
discrepancy to reconcile before any of it is repeated externally.

---

## 6. Corporate artifacts (`lab_docs/deeprealm-docs/`, file names only)

DeepRealm Labs is a **properly incorporated Indian private limited company** with a complete, standard
MCA formation packet on disk (11 PDFs, ~5.7 MB, all dated 2026-01-29 on disk; the SCN filename encodes
`18122025`, i.e. a Dec-2025 incorporation window):

| File | What it evidences |
|---|---|
| `CIN.pdf` | Corporate Identity Number — Certificate of Incorporation |
| `PAN.pdf` | Permanent Account Number (income-tax) |
| `TAN.pdf` | Tax Deduction & Collection Account Number |
| `gst authorization.pdf` | GST registration authorisation |
| `17575960389864_INC-33_1-*.pdf` | e-MoA (Memorandum of Association) |
| `17575960699136_INC-34_1-*.pdf` | e-AoA (Articles of Association) |
| `SPICE + Part B_DIN Approval Letter_AB6744196.pdf` | SPICe+ Part B / DIN approval |
| `AA091225093883S_SCN18122025.pdf` | RUN/SPICe+ name-approval correspondence |
| `Board resolution.pdf`, `Adobe Scan 07-Dec-2025.pdf`, `08012026…pdf` | board resolution + scanned supporting docs |

**Implication for the pivot:** the legal vehicle is real and reusable. CIN/PAN/TAN/GST, MoA/AoA and a
board resolution already exist — a change of business direction needs at most an object-clause check in
the MoA and (if the name is to change) a fresh RUN application. Nothing here needs to be rebuilt.
The footer string "Deeprealm Labs Pvt. Ltd." on both the old and new sites is therefore accurate.

---

## 7. Tear down · keep · repoint

| Verdict | Asset | Why |
|---|---|---|
| **Already torn down** | Kanad marketing site (`deeprealmweb` local `main`) | `origin/main` replaced 2026-08-29; all Kanad routes 404 in production. The local tree is a stale checkout. Preserve `philosophy.md` and `content/blog/blog1.md` as writing samples, then let the branch die. |
| **Tear down (urgent)** | Cloud SQL `0.0.0.0/0` authorized network | Live PII behind an open network ACL on an unattended service. Restrict or take the instance down this week — this is not a strategy question. |
| **Tear down (cost)** | Cloud Run `kanad-api` + Cloud SQL `kanad-pg` running 24/7 for a dormant product | Two months with zero new users. Snapshot the Postgres DB, then scale Cloud Run to min-instances 0 or delete; stop the SQL instance. |
| **Tear down (integrity)** | `pitchdeck.pdf` / `whitepaper.pdf` ungated in `public/` | Already 404 in production; do not re-publish them on any new site. |
| **Fix before anything else** | Visible draft notes on `deeprealm.in` `/pricing.html` and `index.html` | Two internal to-dos are rendering as body copy on a "live in production" page. One-line fix, real credibility cost. |
| **Keep + repoint** | The whole `api/` service skeleton | Auth (OTP + JWT + allowlist), admin console, job lifecycle (`_job_transitions.py`), WebSocket progress, Resend email, feedback tickets, share tokens — this is a generic *async scientific-job platform*. Swap solvers for retrosynthesis/candidate-scoring workers and 80% of it survives. |
| **Keep + repoint** | `services/report_generator.py` + `services/insights.py` | Claude-primary/Gemini-fallback LLM pipeline that turns structured computed results into per-section scientific commentary and shareable Markdown reports, with strict output contracts (JSON-only insight maps, KaTeX-safe math). **This is the nearest existing thing to a "synthesis recipe / experimental protocol generator."** |
| **Keep + repoint** | `web/src/app/api/copilot/route.ts` | A working agentic tool-calling loop (`MAX_STEPS = 8`) whose tools are real backend calls, with a system prompt that forbids inventing numbers. Retarget the tool catalog at candidate search / retrosynthesis / supplier lookup and the harness is done. |
| **Keep + repoint** | `api/routes/operations.py` (10 endpoints, `X-API-Key`) | The machine-to-machine GTM surface the `/operations` agent repo drives: bulk invite, bulk marketing email on a separate Resend stream, user/stats reads. Directly reusable to run outreach to chemical/pharma/materials contacts. |
| **Keep (highest value for the new direction)** | `kanad-app/docs/` + `kanad-app/research/*.md` | `painpoints.md` (80 KB): **365 sourced findings, 26 research cells, ~40 packages**, tabulated by severity × frequency with source URLs and a genuinely self-critical "Sourcing & confidence" section that names its own gaps (Reddit unfetchable, closed-vendor coverage skew, pricing figures "directional"). Plus `maestro-workflow-analysis.md` (Schrödinger), `avogadro-orca-workflow-analysis.md`, `UX_RESEARCH.md`. **This is a working template for the incumbent-operations intelligence base — same method, new domain.** |
| **Keep** | The NO-MOCK-DATA / `ExperimentalBadge` discipline | An institutionalised habit of shipping honest labels and deleting fabricated data. In a business that will publish *synthesis recipes people run in physical labs*, this is a safety property, not a style preference. |
| **Keep** | The 26-name researcher directory + ~73 account list | A warm, opt-in list including IISc/IIT/IISER/CDRI/ICReDD contacts who already agreed to talk to this founder about computational chemistry. Export it (with consent handling) before shutting the DB down. |
| **Repoint** | `kanad.xyz` domain + Vercel project | Either park it with an honest "Kanad is archived, here's what we learned" page linking the blog post, or keep the gated app frozen for reference. Do not leave a live login page in front of two `coming_soon` backends. |
| **Retire the claim** | "Run real quantum on IBM, IonQ, BlueQubit" | Production says IBM `coming_soon`, BlueQubit `not_configured`, IonQ = simulator. Any future deck reusing this line is repeating a claim the company's own API contradicts. |

---

## 8. Concrete carry-over for candidate discovery + recipe generation

1. **Job platform, not chemistry platform.** `Job`/`ComputeJob` + `_job_transitions.py` + WebSocket
   progress + stuck-job reaping is domain-agnostic async orchestration. A candidate-screening or
   route-planning run has the same lifecycle as a VQE run.
2. **Structured-result → prose generator.** `ReportGenerator` already has four system prompts
   (summary / comprehensive / comparison / per-figure insights) and a JSON-only mode. A
   "protocol" prompt family is an additive change, not a rewrite.
3. **Provenance-first results contract.** Reports carry solver, molecule, basis, and share tokens.
   A recipe must carry reagent, scale, source, hazard and provenance — the same shape.
4. **Sourced-intelligence method, already proven twice.** `painpoints.md` (comp-chem software) and
   the researcher-harvesting pipeline (OpenAlex/S2/ORCID/PubMed/CrossRef) are two independent
   demonstrations that this team can build and ship an evidence-graded intelligence corpus. The new
   corpus — how chemical/pharma/materials firms actually source, run, make and distribute — is the
   same craft pointed at trade registries, procurement catalogues, patents and regulatory filings.
5. **The outreach rail exists.** `operations.py` + three Resend streams + an admin console is a
   working, permissioned way to contact and track a list — no CRM purchase needed to start.
6. **The negative result is itself intelligence.** ~73 invited scientists, 26 featured, **zero**
   community artefacts. A self-serve research commons did not compound. Whatever is built next
   should not assume researcher-generated content as a growth mechanic.

---

## Sources

Local (read directly, 2026-09-11):
- `/home/mk/deeprealm/deeprealmweb/` — `package.json`, `app/{page,layout,kanad,philosophy,blog}`,
  `components/{sections,layout,ui,blog}`, `lib/blog.ts`, `philosophy.md`, `content/blog/blog1.md`,
  `ycombinaterapp.txt`, `.vercel/project.json`; `git log`, `git show origin/main:{index,pricing}.html`
- `/home/mk/deeprealm/kanad-app/` — `README.md`, `KANAD_APP_DESCRIPTION.md`, `ARCHITECTURE.md`,
  `DEPLOYMENT_CREDENTIALS.md`, `pytest.ini`, `.github/workflows/`, `api/**` (71 files),
  `web/src/**` (108 files), `web/next.config.ts`, `web/CLAUDE.md`, `docs/`, `research/painpoints.md`,
  `kanad_local.db`
- `/home/mk/deeprealm/lab_docs/deeprealm-docs/` — file listing only (11 PDFs; contents not opened)

Live probes (2026-09-11):
- https://kanad.xyz → https://www.kanad.xyz/ (200, "Kanad Quantum Lab")
- https://kanad-api-640826962316.us-central1.run.app/api/health · `/api/backends` ·
  `/api/auth/researchers` · `/api/atlas/ideas` · `/api/reports/public` · `/api/workshop/public/solvers`
- https://deeprealm.in → https://www.deeprealm.in/ (200, "deeprealm — sovereign voice ai") ·
  `/pricing.html` · https://deeprealmweb.vercel.app/

Company / product URLs referenced in the code and copy:
- https://kanad.xyz · https://deeprealm.in · https://mk.deeprealm.in/ · https://www.vi01.xyz/
- https://cal.com/mk0dz · https://lu.ma/deeprealm · https://x.com/deeprealmlabs ·
  https://www.linkedin.com/company/deeprealmlabs · https://t.me/deeprealmlabs
- https://github.com/mk0dz/kanad-app · https://github.com/mk0dz/deeprealmweb ·
  https://github.com/deeprealm-labs/kanad (private submodule)

Third-party services the live product depends on:
- https://resend.com · https://www.anthropic.com/api · https://ai.google.dev ·
  https://api.xiaomimimo.com · https://cloud.google.com/run · https://cloud.google.com/sql ·
  https://vercel.com · https://quantum.ibm.com · https://ionq.com · https://www.bluequbit.io

External pricing/licensing evidence cited inside `research/painpoints.md` (their sourcing, flagged
"directional" by its own authors — re-verify before external use):
- https://www.capterra.com/p/207300/Schrodinger · https://gaussian.com/pricing · https://www.molpro.net/info/ordering
- https://www.vasp.at/info/faq · https://www.scm.com/pricing-and-licensing · https://ambermd.org/GetAmber.php
- https://rowansci.com/pricing · https://www.scispot.com/blog/biovia-pricing-breakdown
