# Strategy Docs Dossier — The Intellectual History of the DeepRealm Pivot

**Compiled:** 2026-09-11 · **Auditor scope:** every strategy / positioning / thinking document
in `/home/mk/deeprealm/operations/` and `/home/mk/deeprealm/lab_docs/`, read in full, cross-checked
against the code, databases and git history that the documents claim as evidence.
**Skipped by instruction:** `lab_docs/keys.md` (secrets — not opened, not quoted).

> Method note: every date below is a filesystem mtime unless the document carries its own internal
> date, in which case both are given. The corpus is small (26 markdown files, ~215 KB of prose) but
> unusually dense, and it is *continuous* — one line of thought from January 2026 to 10 September 2026,
> not a pile of disconnected notes.

---

## 1. The through-line, stated once

Mukul Kumar spent 2025–2026 building **Kanad**, a hybrid quantum-classical quantum-chemistry
platform, and spent 2026 discovering — in a specific, documented sequence — that *the software is
not the product*. The sequence was:

1. **Sell the platform to researchers** (Jan–Jun 2026). Built a 269,774-row researcher database and
   an outreach API. Sent 22 cold emails. Got zero replies.
2. **Reframe from product to painkiller** (Jul 2026). Stop selling "a quantum chemistry tool";
   attach to the one failure classical tools cannot fix — strongly correlated, multireference
   active spaces.
3. **Realise the painkiller is a data asset, not a tool** (Jul 2026, AtomInt). If the quantum stack
   is the only thing that can *manufacture* above-DFT labels, then the moat is the dataset and the
   oracle, and the deliverable is a machine-learned potential, not a web app.
4. **Prove it on real chemistry** (Aug 2026). Two genuine applied studies — Dewar-pyrimidone solar
   thermal storage, and chlorophyll excited-state surrogates — both of which produced *honest
   negative results* about the founder's own designs.
5. **Conclude that even the model is not the product** (10 Sep 2026). The pivot: stop selling
   software entirely; build systems that find real candidates and generate the synthesis recipes
   and lab protocols that bring a simulation down to physical reality.

The founder's own words for step 5, verbatim from `lab_docs/promt-pyri.md` (mtime 2026-09-10):

> "now deeprealm is no more selling kanad as software now we will build systems for real matrial,
> chemical and drug discoveries like first looking for credible candidaite then genrating
> recipicies and protocols to bring down the simulation to reality in rela labs"

And the operational instruction, from `lab_docs/kanad-ind/thinking.md` (mtime 2026-09-10, 170 bytes,
unfinished mid-sentence):

> "build operation pipeline that brings up available raw chemicals and materials in the market and
> some even can be found in earth or space / then according to that you can"

That unfinished sentence is the brief this research programme exists to complete.

---

## 2. Timeline of the corpus

| Date (mtime) | Document | Size | What it is |
|---|---|---|---|
| 2026-01-29 | `lab_docs/deeprealm-docs/*.pdf` | 5.6 MB | Incorporation papers — CIN, PAN, TAN, INC-33/34, SPICe+ Part B DIN approval, board resolution, GST authorisation |
| 2026-01-29 | Luma guest CSV, "lets do our bioscientific research with quantum advantage" | 9.3 KB | **28 rows** (27 registrants) for a community event; attendees from MIT, National Taiwan Univ., Bangladesh Bank, etc. |
| 2026-02-13 | `rl-implementation.md` | 15.2 KB | "Quantum Environment Is All You Need" — RL agent learns chemistry by interacting with VQE |
| 2026-04-04 (internal date) | `operations/docs/market-research.md` | 6.0 KB | OpenAlex TAM sizing + data-source cost/rate-limit tables |
| 2026-05-01 | `brainstormin/diraclab.md` | 11.6 KB | QFT-native simulation layer beneath chemistry |
| 2026-06-02 / 06-04 | `todo phase 2.md` and `operations/milestones.md` | 3.3 KB each | **Byte-identical** (md5 `e5aac32c…`). Researcher Acquisition Engine plan |
| 2026-06-30 | `concept note.md` | 5.1 KB | National Quantum Mission facility proposal |
| 2026-07-06 | `operations/docs/kanad-gtm-api.md` | 8.5 KB | Back-office GTM API spec (invite, email, users, capabilities, showcase) |
| 2026-07-11 | `operations/kanad_painkiller_strategy.md` | 14.3 KB | **The hinge document.** Product→solution reframe |
| 2026-07-13 | `resume.md` | 2.4 KB | Founder CV |
| 2026-07-14 | `promt.md`, `chloro.md` (0 bytes) | 5.6 KB / 0 | AI copilot spec, pricing tiers, HPC proposal draft, pain-targeting |
| 2026-07-15 | `promtutility.md` | 6.9 KB | What "beating DMRG/SHCI" would actually have to mean |
| 2026-07-16 (internal) | `ai concept.md` — *AtomInt CONCEPT v0.2* | 16.8 KB | The MLIP thesis; vertical decided |
| 2026-07-18 (internal 07-16) | `concept-ai.md` — *AtomInt System B* | 15.2 KB | Learning architecture, BioEmu teardown |
| 2026-07-18 | `AtomInt.md` | 8.6 KB | Model/data/training status, honest ceiling statement |
| 2026-08-07 | `why mlips.md` | 40.0 KB | **Mislabelled.** Contains the Dewar-pyrimidone MOST research programme, not MLIP theory |
| 2026-08-08 | `dewar.md` | 16.5 KB | The executed computational reproduction + the founder's own molecule, assessed honestly |
| 2026-08-08 | `GNN for Chloro.md` | 8.4 KB | Chlorophyll excitation-energy GNN: debugging narrative |
| 2026-08-08 | `promt-plan.md` | 9.6 KB | SQD-as-entanglement-oracle idea + a brutal technical critique of the MLIP architecture |
| 2026-08-08 | `me.md` | 2.0 KB | YC-style application answers |
| 2026-08-21 | `learn.md` | 1.2 KB | Founder's own chemistry curriculum (electronic structure → kinetics → organic intuition) |
| 2026-08-25 | `Chroma explained.md` | 11.0 KB | LHCII benchmark: GNN vs excipy GPR, with the cross-chemistry failure |
| 2026-09-10 | `kanad-ind/thinking.md`, `promt-pyri.md` | 170 B / 722 B | **The pivot** |

---

## 3. Commercial hypotheses tried, and their verdicts

| # | Hypothesis | Where stated | What actually happened | Verdict in the docs |
|---|---|---|---|---|
| H1 | Sell Kanad as a web platform to ~400K computational researchers, freemium→Pro→institutional | `market-research.md`, `milestones.md` | DB built (269,774 rows); 22 cold emails sent; 0 replies | **Dead.** "20 cold emails through Resend produced zero replies" |
| H2 | Three-tier SaaS: Free / Research $20 seat-mo / Enterprise $280 mo | `promt.md` | Never priced against a paying customer in any document | Unvalidated; no revenue evidence anywhere in the corpus |
| H3 | AI copilot inside the app (Qwen3.6:35B fine-tune) that drives buttons, plans experiments, writes ansätze | `promt.md` | Spec only. No training code, no model artifacts found | Aspirational |
| H4 | "Painkiller": attach to multireference failure, not sell a tool | `kanad_painkiller_strategy.md` | 2 conversions (Sirohiwal, Dutta), 1 refusal (Singh) out of a targeted push | **The one thing that converted** |
| H5 | National HPC/quantum facility under NQM; DeepRealm supplies the orchestration layer | `concept note.md`, `promt.md` | Concept note written; endorsements "in progress" | Open, unresolved |
| H6 | AtomInt: sell the *potential and the dataset*, quantum as accuracy authority | `ai concept.md`, `AtomInt.md` | 9,459 files / ~3.5 KLOC in `src` at `/home/mk/Projects/atomint`; F0 milestone reached on rMD17 aspirin | Live at pivot time |
| H7 | Sell nothing as software; sell candidates + recipes + protocols | `promt-pyri.md` | 2026-09-10, one day before this audit | **Current** |

---

## 4. The painkiller analysis — the sharpest document in the corpus

`kanad_painkiller_strategy.md` (2026-07-11) is where the founder's commercial thinking becomes
rigorous. Its argument, in his own words:

> "A product sits apart and asks to be chosen. A researcher's default answer to any new choice is
> no… A solution attaches to an existing pain and removes it. There is no choice to make."

> "Prof. Sirohiwal did not evaluate Kanad as an option; he recognised it as relief for active spaces
> he cannot currently reach, and moved immediately toward collaboration."

The wedge is stated with unusual precision, and it is *not* "molecules with metal in them":

> "The culprit is strong multireference character: systems whose wavefunction cannot be described by
> a single dominant configuration… **The active space is the object, not the molecule size.**"

The "Coca-Cola vs painkiller" principle:

> "Coca-Cola: large-scale atom-count racing (the 12k+ atom milestone). Exciting, photogenic,
> satisfies no one's actual research need… **Do not chase the atom-count race. Let IBM have the
> number. Take the pain.**"

The workflow — "bring your failed simulation" — is the operational core, and the document is honest
that step 1 is the hard one:

> "'Figure out where it failed' is science, not preprocessing. A DFT or DLPNO calculation on a
> multireference system usually does not crash. It converges to a qualitatively wrong answer."

And §10, "Credibility discipline (non-negotiable)":

> "**No '49x efficiency' figure, ever**, in any material — not at events, not with VCs, not with
> academics. It has no baseline and no job ID, and this audience will shred it. It is not our number
> and never was."

**Audit finding (contradiction).** `resume.md`, mtime **2026-07-13 — two days after the ban** — says:
"Kanad … reaching chemical accuracy through a governance-driven VQE, using roughly **forty-nine times
fewer circuit evaluations** than generic approaches." The banned claim survived into the founder's own CV.
Any new fundraising or partnership material must be swept for it.

Other targeting content worth carrying forward: the **pain-map** table (six problem classes mapped to
application domains, to who is stuck, to honest scope), and the proof-artifact instruction —

> "not just a hard system solved, but a *specifically abandoned* one revived. 'This group shelved this
> system in 2021 because CASSCF could not handle the active space; here it is solved.'"

That instruction is directly transferable: for the pivot, the equivalent artifact is *a candidate a
company shelved because they could not find a route, revived with a working recipe*.

---

## 5. Market research — what it found, and where it overstates

`market-research.md` (internal date 2026-04-04) is a live-API TAM pull, not a report-scrape. Its
numbers:

| Field | OpenAlex topic | Unique authors | Priority |
|---|---|---|---|
| Drug discovery / computational | T10211 | 255,906 | 2 |
| DFT / chemical physics | T10002 | 198,406 | 1 |
| Protein structure / MD | T10044 | 128,400 | 2 |
| Bioinformatics & genomics | T10887 | 79,245 | 3 |
| Comp. biology education | T13937 | 75,943 | 3 |
| Comp. materials science / ML | T11948 | 72,338 | 2 |
| Quantum / computational chemistry | T12044 | 38,433 | **1 (exact match)** |
| Sum with overlap | | 848,671 | |
| Estimated deduped | | **400,000–500,000** | |

Market values quoted (all "2024 value → projection", as-of the doc's own 2026-04-04):
computational biology **$6.34B → $21.95B by 2034, 13.2% CAGR** (Precedence Research);
bioinformatics **$13.4B → $63.8B by 2035, 15.2% CAGR** (Spherical Insights);
quantum computing in chemistry **$1.3B → $5.3B by 2030, 25.7% CAGR** ("Various" — unsourced,
treat as unreliable). It also asserts a "35% workforce shortfall expected by 2030" with no citation.

**Audit finding.** The 400–500K figure is an *estimate of the addressable pool*, not of harvested
records. The actual artifact — `operations/data/exports/researchers_latest.db`, 148 MB, one table
`researchers` — contains **269,774 rows** (verified by direct SQLite count). The 112 MB CSV export
sits beside it. Both were last written 2026-06-04. So the honest precedent claim for the new
pipelines is: *~270K researcher records harvested, enriched, scored and shipped to a browser
dashboard*, not 400–500K.

The most reusable section is the **data-source table**, which is exactly the shape the new industry
pipeline needs:

| Tier | Source | What it yields | Limit / cost (as stated, 2026-04) |
|---|---|---|---|
| 1 (free) | OpenAlex | name, affiliation, h-index, topics, ORCID, citations | 100K/day |
| 1 | Semantic Scholar | papers, influence, fields | 1 RPS authenticated |
| 1 | ORCID | name, public email, affiliation | 10K results/query |
| 1 | PubMed | bio/med authors, MeSH | 3 req/sec |
| 1 | CrossRef | DOI metadata, affiliations | polite pool |
| 1 | arXiv | preprint authors | moderate |
| 2 | Google Scholar via `scholarly` | — | free, needs proxies |
| 2 | SerpAPI | Google Scholar API | **$75–275/mo** |
| 2 | ResearchGate | scraping | free, fragile |
| 3 | ChemRxiv, CSRankings, conference proceedings | supplementary | — |

`operations/CLAUDE.md` adds the budget constraint verbatim: "We do **not** have budget for Crunchbase
Pro, PitchBook, LinkedIn Sales Navigator, or ZoomInfo." Its free-source list for the *industrial*
track — USPTO PatentsView (free, no key), EPO OPS (free tier w/ registration), Lens.org free API,
ACS/AIChE/MRS/APS conference rosters, Apollo.io + Hunter.io free tiers, public LinkedIn, company
R&D/careers pages — is the direct ancestor of the pipelines the pivot now needs.

---

## 6. The applied-chemistry threads — these are real work, not slideware

### 6.1 The Dewar / MOST thread (`why mlips.md` + `dewar.md`)

Despite the filename, `why mlips.md` is a 40 KB research programme on **molecular solar thermal
(MOST) energy storage**, built off Nguyen, Han, Houk et al., *Science* **392**, eaec6413 (Feb 2026),
"Molecular solar thermal energy storage in Dewar pyrimidone beyond 1.6 megajoules per kilogram."
The founder read the paper (paywalled — he flags every claim as **[V]** verified from
abstract/Dryad/NSF-PAR or **[I]** inferred), deduced the molecule's formula from arithmetic
(227.6 kJ/mol ÷ 1.65 MJ/kg ⇒ MW ≈ 138.0 ⇒ C₇H₁₀N₂O), and then wrote a full mechanistic dissection.

Its central intellectual move — genuinely good chemistry thinking:

> "Every prior MOST class is trapped by a single coupled tradeoff: **the barrier that protects the
> stored energy is the same barrier you must climb to release it.** … Dewar pyrimidone breaks the
> curve because it decouples three levers that were previously one."

Those levers: (1) density from dearomatisation + ring strain, not configuration change;
(2) **metastability that is orbital-symmetry protected**, not sterically protected — "a
symmetry-imposed barrier that does not have to shrink when you raise ΔH"; (3) a trigger that
"works by *changing the reaction topology*, not by supplying the barrier height."

The document then quantifies the field's real bottleneck honestly, against the press narrative:

> "The '5% of the solar spectrum' figure in the press refers to the whole UV band. The material
> absorbs at 300 nm. Cumulative AM1.5G irradiance … ≤320 nm: **~0.5–1%**."
> Current overall solar-to-stored-heat efficiency: "0.01 × Φ × 0.57 ≈ **0.1–0.3%**."
> "at ~0.2% solar-to-heat efficiency the material is a beautiful *chemistry* result that is not yet
> an *energy technology*."

It carries a ranked low-hanging-fruit table (10 projects, cost/time/impact), a seven-work-package
sequential programme (WP0 benchmark → WP1 excited states → WP2 conical intersections → WP3 SHARC
nonadiabatic dynamics → WP4 ML excited-state surfaces → WP5 inverse design with **retrosynthetic
scoring inside the loop** (AiZynthFinder/ASKCOS) → WP7 closed-loop autonomous synthesis), an explicit
falsifier table, and a 90-day action list. **WP5 and WP7 are, in substance, the pivot already
written down a month early.**

Its quantum section is the most self-sceptical passage in the entire corpus:

> "**Be honest about this or it damages the proposal.** SQD does not currently beat classical
> selected-CI on general chemistry — see arXiv:2501.07231… So the correct framing is a
> benchmark-and-readiness program targeting the specific regime where classical methods are
> genuinely ambiguous — **not a claimed advantage.**"

`dewar.md` (2026-08-08) is the **executed** version: real ORCA 6.0.1 and PySCF 2.14 runs on an
AMD MI300X node, reproducing the paper's compound 3 at the paper's own levels of theory, then testing
the founder's own designed push–pull analogue.

| Observable | This work | Paper (calc) | Paper (exp) |
|---|---|---|---|
| ΔH_storage | 219.7 kJ/mol | 215 | 227.6 |
| Gravimetric density | 1.590 MJ/kg | 1.56 | 1.648 |
| λmax (STEOM-CCSD) | 304.1 nm | 305 | 307 |
| Transannular C6–N3 (Dewar) | 1.462 Å | 1.48 | — |

The verdict on his own molecule is a **documented negative result** — the single strongest evidence
of intellectual honesty in the corpus:

> "**Honest verdict on our design v1: it is not clearly better than the parent.** … it does **not
> red-shift** the absorption, it **costs ~19% gravimetric density**, and it introduces a **new
> visible (643 nm) absorption in the stored (Dewar) form** — a photostability liability. TD-DFT had
> misleadingly suggested a red-shift; the correlated method corrected it. This is exactly the kind of
> result the correlated calculations exist to catch."

He also documents where his own method fell short: restricted-DFT NEB-TS gave a 197 kJ/mol barrier
against the paper's broken-symmetry 137 and experiment's 113 — "restricted DFT overestimates by ~60
kJ/mol… only the electronic treatment of the TS is incomplete," with the broken-symmetry NEB deferred
on compute cost.

### 6.2 The chlorophyll / GNN thread (`GNN for Chloro.md`, `Chroma explained.md`, `chloro.md`)

`chloro.md` is **0 bytes** — an empty placeholder, created 2026-07-14 and never written.

The real work is in the other two. The problem: predict the **vertical excitation energy of one
chlorophyll molecule** as its geometry changes across MD frames, as a surrogate for running TDDFT
per frame. `GNN for Chloro.md` is a debugging narrative and it is excellent pedagogy:

- Ridge regression on bond lengths/angles/distances first: **RMSE ≈ 26.9 meV, R² ≈ 0.79.** "Geometry
  already contains most of the information."
- First GNN: **R² = 0.245.** "That immediately tells us *the network is broken*, not *the data is bad*."
- Feature-group ablation → **"Excitation energy controlled almost entirely by bond-length alternation"**
  (R² ≈ 0.79), *not* macrocycle bending/doming/saddling (R² ≈ 0), "which many chemists expected."
- Physics-driven architecture: 32 Gaussian RBFs give 0.16 Å resolution but the signal is 0.02 Å →
  **128 Gaussians, ≈0.028 Å resolution.**
- Sparse edges: 82×82 = 6,724 dense vs ≈150–200 real edges → **~30× memory reduction**.
- **The BatchNorm discovery.** Because every sample is the same molecule with the same atom order,
  double averaging (neighbours, then atoms) collapses the pooled representation: required across-sample
  variation ≈1, observed **5.4×10⁻⁴**. LayerNorm (within-sample) cannot fix it; BatchNorm (across-batch)
  can. Training MSE: none 1.0006 → LayerNorm 0.6195 → **BatchNorm 0.0538**.
- Coordinate-noise augmentation, standard practice elsewhere, **hurt** here (17.12 → 21.68 meV) because
  the 0.005 Å noise is a quarter of the 0.02 Å signal.
- Naive ensemble spread was a **useless** uncertainty estimate (correlation with actual error ≈ 0);
  replaced with heteroscedastic β-NLL + split-conformal calibration.
- Final: **RMSE 15.2 meV, MAE 11.8 meV, R² 0.933, 27.6 ms/frame for 42 pigments.**

`Chroma explained.md` (2026-08-25) is the tougher, later benchmark — a fair head-to-head against
**excipy** (Cignoni et al.) GPR on the LHCII dataset (10,080 samples = 14 pigments × 240 frames ×
3 monomers; labels TD-DFT M06-2X/6-31G(d); contiguous frame-block split; "Test is touched once").

| Model | TEST R² | RMSE |
|---|---|---|
| ChromaNet tiny GNN (12,609 params), *a*+*b* | **+0.912** | 17.3 meV |
| excipy GPR (Coulomb), Chl *a* only, train+val | +0.883 | 18.2 meV |
| excipy GPR (Coulomb), Chl *b* only, train+val | **+0.914** | 16.7 meV |
| Bond MLP (3.2k params) | +0.721 | 30.8 meV |

And the wall that matters:

| train → test | TEST R² |
|---|---|
| *b* → *b* | +0.914 |
| *a* → *a* | +0.883 |
| **a → b** | **−0.477** |
| **b → a** | **−0.652** |

> "**Cross-chemistry is the failure.** The formyl on the *b* ring is a different molecule."

He also reports a *failed* idea plainly: adding 1,750 unlabeled PS2 trajectory frames as a smoothness
prior moved the GNN by **+0.001 R²** and made the Bond MLP *worse* (−0.046). "It does not show that
unlabeled protein MD raises N_eff." Corroborated on disk: `/home/mk/Projects/chroma` (rebuilt
2026-08-17) and `/home/mk/Projects/chroma-old`.

### 6.3 The MLIP thread (`ai concept.md`, `concept-ai.md`, `AtomInt.md`)

**AtomInt** is the July 2026 attempt to convert the quantum stack into a defensible product. The thesis:

> "Every machine-learned interatomic potential in existence is trained on DFT data. DFT is
> systematically unreliable exactly where chemistry becomes interesting… **The multireference rung of
> that ladder is empty.** No large, training-scale, multireference-quality dataset exists. That empty
> rung is our room."

The commercial discipline is explicit and, in hindsight, is the sentence that made the September pivot
survivable:

> "**The role of quantum computing:** accuracy authority and data accelerant — **not** the product,
> and **never** the sales pitch. *The plan must win even if quantum computing underdelivers for a
> decade, and win bigger if it delivers.*"

Architecture: three decoupled systems — **A the Oracle** (DMRG / SHCI / CASPT2 / NEVPT2, SQD-in-embedding
via DMET/EWF, filters raw QM into curated region-tagged data), **B the Learning System** (E(3)-equivariant
MACE-class potential with an energy head + an **electronic head** trained on RDM-derived observables;
behavioural cloning of the oracle; MD + RL exploration on top), **C the Monitor** (off-distribution
detection, coverage, PES-smoothness). "Active learning is not a fourth box; it is this circulation."

The explicit NOT-list is as informative as the thesis:

> "**Not** a general-purpose ground-state foundation potential (MACE-MP, Orb, MatterSim own this).
> **Not** equilibrium conformational ensembles of proteins (BioEmu owns this). **Not** static structure
> prediction (AlphaFold). **Not** generic binding-affinity ML (crowded). **Not** 'quantum advantage for
> chemistry' as a claim (unproven; we stake nothing on it)."

Vertical **decided 2026-07-16: catalysis-first** — "polynuclear, genuinely multireference metal sites
(the part a cheap classical oracle — DLPNO-CCSD(T) — cannot commoditize)". Photochemistry is the
"earned expansion", and if forked, starts at "a single rigid chromophore with static absorption
spectra, not chlorophyll with non-adiabatic dynamics."

`AtomInt.md` states the ceiling with no spin:

> "**a model trained on DFT can, at best, match DFT.** DFT is its teacher. MACE-MP, Meta's UMA,
> Microsoft's MatterSim, Orbital's Orb, SevenNet — these are excellent generalists, and at DFT-level
> chemistry AtomInt is **not categorically better than them.**"

Status at F0: MACE on rMD17 aspirin, force Pearson r 0.99998 (RMSE 8.7 meV/Å), energy MAE 0.11
meV/atom, stable NVE/NVT MD — "a working proof of the pipeline end-to-end — **not yet the
differentiated model.**"

The **data-mapping exercise is the most directly transferable asset in the whole corpus** for the new
direction: "460 candidate datasets → 199 verified real → 69 catalogued", **1 fabrication caught** —
"a dataset whose DOI had been invented by analogy to real ones" — with the standing rule
"**Green-looking metadata is not truth; we verify.**" The completeness critic independently named the
two regions no public dataset covers: **heme-iron-oxo and chlorophyll chromophores.**

`promt-plan.md` (2026-08-08) is the counterweight: a long, hostile technical critique of that same
architecture (ACKS2 guarantees overstated; the "reserved correlation band" is not trainable; the RDM
head has four contradictions; external fields contradict force-conservation for charged systems; the
NAC/conical-intersection claim is wrong; dispersion subtraction does not homogenise mixed-functional
DFT data). The founder's closing line shows the working method:

> "i just want you to think more and more refine it… before that we need robust direction and
> architecture planing later we keep evolving as per learning."

### 6.4 The adjacent threads

- **RL** (`rl-implementation.md`, Feb 2026): `kanad/rl/` — "Quantum Environment Is All You Need."
  Four Gymnasium environments (dissociation, geometry opt, molecule builder, reaction explorer),
  50-dim observation, five composable rewards, LRU energy cache keyed on positions rounded to 0.01 Å
  (VQE is 1–5 s/call → 5–10× speedup), 4-level curriculum with auto-promotion, PPO/SAC via SB3, and a
  "Chemistry Report Card" that tests whether the agent found r(H₂)=0.74 Å and r(LiH)=1.595 Å.
  Successor: `/home/mk/deeprealm/policy-rl` (100 KB `DESIGN.md`, Aug 2026).
- **QGNN hypothesis** (`/home/mk/deeprealm/qgnn-hypothesis`, Sep 2026): a properly-designed falsification
  test — "Not 'is quantum better' — that framing is unfalsifiable at fixed budget" — targeting
  correlation energy E_FCI − E_RHF on H4/H6 clusters with five ablations. Exemplary experimental hygiene.
- **DiracLab** (`brainstormin/diraclab.md`, May 2026): a QFT layer beneath chemistry. Contains a
  self-administered correction — the framework must "**complement accelerators, not replace them**",
  and "QFT engine **feeds Kanad**, not replaces it."
- **P450** (`/home/mk/Projects/p450/P450-AI-GNN-landscape.md`, 267 KB, Jul 2026): a landscape survey
  of the heme-iron-oxo vertical AtomInt named as an uncovered region.

---

## 7. The India / NQM / government angle

Three documents carry it.

**`concept note.md`** (mtime 2026-06-30) — "**Toward a National Hybrid Quantum-Classical Computing
Facility**, prepared for discussion under the National Quantum Mission." Its argument is
infrastructure-shaped, not product-shaped: modern hybrid workflows (SQD) are dominated by *classical*
cost — integrals (FP64), Hamiltonian projection, subspace diagonalisation, SCF iteration — while the
QPU handles one small classically-hard kernel. India has HPC and has growing NQM quantum access, but

> "What is largely missing is infrastructure architected for the *hybrid workflow itself* … Today, a
> researcher attempting a hybrid workflow must manually bridge disconnected systems."

Proposed: a classical acceleration layer + a quantum access layer + an orchestration layer, with Kanad
supplying the third. It is disciplined about its own limits — "**What this note is not**… the detailed
facility architecture … is to be co-developed with C-DAC and HPC partners… the workloads are
FP64-dominated, which materially shapes hardware choice." The claim it rests on: "a 40-qubit
iron–sulfur cluster computed on IBM hardware (**ibm_marrakesh**) in a regime beyond conventional CASCI,
backed by a verifiable job ID."

**`promt.md`** contains the raw, unpolished version of the same ambition, and it is the clearest
statement of the founder's national motive:

> "if we build HPCs this could enable large scale simulations 10 to power 60 molecular simulations…
> give me 1 week i prepare overview… a signed review of dr. anajani priyadarshini and cdac or some
> people. deeprealm will just make a overview plan which you can pass to the entire FQCI commite…
> **what i get and why i will do it ?? becuase india have jsut 5% i want to push it and increase the
> awarnes and make ahead indian ecossytem and put it at the top. i want indians to yield molecular
> configuration maximum out of the pool of this scale**"

The "5%" traces directly to `market-research.md`'s geographic estimate (India ~5% of researchers vs
US/Canada ~35%, Europe ~30%, China ~20%). Named intended endorsers, spelled as written: "dr. sidique
from csir, prof. kashyap and prof. karamkar from delhi, some prof from here iisc", plus "dr. anajani
priyadarshini and cdac".

**`milestones.md` / `todo phase 2.md`** encode the India-first sequencing operationally: "Prioritise
Indian researchers first (IITs, IISERs, IISc, JNCASR, TIFR, NIPERs, CSIR labs, BHU pipeline), then
expand to international targets in Q3." That priority is visible in the artifacts — `operations/outreach/
indian_top_researchers/` holds **76 hand-corrected researcher dossiers** (git: "Add 76 Indian-researcher
Kanad-fit dossiers", then "Apply technical-accuracy corrections to 45 dossiers", then "Finish
technical-accuracy corrections on remaining 30").

**Corporate/legal reality (as of 2026-01-29 filings on disk):** DeepRealm Labs Pvt. Ltd. is
incorporated — CIN, PAN, TAN, SPICe+ Part B DIN approval (AB6744196), INC-33/34, board resolution, GST
authorisation all present as PDFs. `resume.md` states DPIIT recognition and bootstrapping "through
hackathon and freelance income", with co-founder **Vivek Pal**. `kanad_painkiller_strategy.md` §11.7
records the open governance item verbatim:

> "**Governance sequencing still holds:** DIR-12 and Manjeet's share transmission must close before any
> new equity is issued, including the **Rath 2%-for-5-lakh bridge**. Handshake stands; formal issuance
> waits for a clean cap table."

That is a ₹5,00,000 cheque for 2% — arithmetically an implied **₹2.5 crore post-money ≈ US$284K** at
~₹88/USD (Sept 2026 approximate rate; the valuation is my inference from the two stated numbers, not a
figure the document states). It is the only equity/valuation datum anywhere in the corpus.

---

## 8. What the founder has concluded does NOT work

Stated plainly in the documents, with the source for each:

1. **Cold outreach at volume to researchers.** "20 cold emails through Resend produced zero replies."
   (`kanad_painkiller_strategy.md`; corroborated — `outreach/sent_log.jsonl` has 22 entries.)
2. **Selling to someone whose current tools already work.** "Prof. Singh declined despite being
   impressed: DFT already solves his problem, so Kanad was a choice with no pain behind it."
3. **Atom-count / scale racing.** "Competes with IBM and Google on the one axis where they win."
4. **Waiting for ecosystem integration.** "ORCA, Gaussian, and Schrodinger will not formally integrate
   an outside tool on a young founder's proposal."
5. **Assuming incumbent tools are open source.** "'Most of these tools are open source' is not accurate
   and must not be assumed. ORCA: free for academics but closed source… Gaussian: fully commercial,
   aggressive about license enforcement."
6. **The 49× claim.** Banned outright (§10) — yet still present in `resume.md`.
7. **Claiming quantum advantage.** "SQD does not currently beat classical selected-CI on general
   chemistry." (`why mlips.md` §8; `promtutility.md` sets the four-level bar for what a real claim
   would require: fixed-resource error comparison, fixed-accuracy end-to-end cost including
   "QPU runtime and shots… CPU/GPU node-hours… Failed/repeated QPU jobs".)
8. **Beating generalist MLIPs at DFT-level chemistry.** "a model trained on DFT can, at best, match DFT."
9. **His own push–pull MOST design.** "not clearly better than the parent" (`dewar.md`).
10. **Cross-chemistry transfer of chlorophyll surrogates.** a→b R² = −0.477 (`Chroma explained.md`).
11. **Unlabeled MD as free training data.** ΔR² = +0.001 (`Chroma explained.md`).
12. **Coordinate-noise augmentation and naive ensemble uncertainty** in the tiny-signal regime
    (`GNN for Chloro.md`).

---

## 9. Verified vs claimed — the credibility ledger

| Claim | Where | Status |
|---|---|---|
| ~270K researcher DB, enriched/scored/exported, Vue+sql.js dashboard | `CLAUDE.md`, `milestones.md` | **VERIFIED.** 269,774 rows in a 148 MB SQLite; 112 MB CSV; `dashboard/public/researchers.db` + `sql-wasm.wasm`; 17-commit git history from "feat: Kanad researcher database pipeline" to LFS tracking |
| Pipeline covers OpenAlex / Semantic Scholar / ORCID / PubMed / CrossRef / arXiv / Apollo / Hunter with shared token-bucket rate limiter, dedup, scoring, quality, export | `pipeline/` | **VERIFIED** by directory listing: one module per source + `rate_limiter.py`, `enrichment.py`, `scoring.py`, `quality.py`, `verify.py` (21 KB), `export.py` |
| 22 personalised multireference-framed emails sent to named Indian researchers | `sent_log.jsonl` | **VERIFIED** (subjects e.g. "A multireference verdict on your noble-gas compounds") |
| 76 Indian researcher dossiers, technically corrected, QA-reported | `outreach/indian_top_researchers/` | **VERIFIED** (files + git log + `_QA_REPORT.md`) |
| Dewar/MOST reproduction on real ORCA/PySCF | `dewar.md` | **PLAUSIBLE-STRONG.** Cites inputs, logs, geometries, scripts, node IP, `/root/runs/pyrimidone`. Those artifacts are on a remote node, not verified here |
| AtomInt F0 (MACE on rMD17 aspirin, r=0.99998) | `AtomInt.md` | **PLAUSIBLE.** `/home/mk/Projects/atomint` is a real repo (80 first-party `.py`, ~3.5 KLOC in `src/`, checkpoints/, monitor/, tests/, last touched 2026-08-10). Numbers not re-run |
| Chroma LHCII results | `Chroma explained.md` | **PLAUSIBLE.** `/home/mk/Projects/chroma` + `chroma-old` exist; the doc names exact files and logs |
| **40-qubit Fe-S cluster on ibm_marrakesh, "verifiable job ID"** | `concept note.md`, painkiller doc | **UNVERIFIED HERE.** No job ID appears in any document in this corpus. Get it into a citable artifact before it is used again |
| "49× fewer circuit evaluations" | `resume.md` | **REPUDIATED by the founder's own strategy doc.** Remove |
| "first person to simulate antimatter molecules on a quantum computer" | `me.md` | **UNVERIFIED.** Points to ORCID 0009-0006-0292-9341 and antinature.dirac.fun |
| 400–500K researchers harvested | brief / `market-research.md` | **OVERSTATED.** 400–500K is the *estimated addressable pool*; 269,774 is the harvest |
| Quantum-chemistry market $1.3B→$5.3B by 2030 | `market-research.md` | **UNSOURCED** ("Various"). Do not reuse without a real citation |

**One live internal contradiction worth resolving.** `dirac-lab/PHILOSOPHY.md` — declared "identical
across every DeepRealm repo on purpose" — says: "Subspace bitstring methods (SQD, QSCI) are excellent
for energy on huge systems and **unsuitable for what we build. Reject them in our methods stack**;
respect them in others'." The painkiller strategy, written later, leads with SQD as the core wedge.
Both cannot be house doctrine. The reconciliation is probably PHILOSOPHY's own principle —
"**Wavefunction first. Observables follow. Energy is one observable among many.**" — which is
*exactly* the value system the new candidate→recipe direction needs, since a recipe needs properties,
not an energy.

---

## 10. What carries into the candidate-discovery + recipe/protocol direction

1. **The pipeline pattern, proven at ~270K rows.** Per-source adapter + shared token-bucket limiter +
   enrichment/dedup + relevance scoring + quality auto-fix + SQLite/CSV export + browser dashboard.
   Swap "researchers" for "chemicals / suppliers / plants / patents / regulatory filings" and the
   architecture holds unchanged.
2. **The dataset-verification discipline.** 460→199→69, with a fabricated DOI caught by an adversarial
   verifier. Applied to supplier catalogues, price lists and market-cap figures, this is the difference
   between an intelligence base and a hallucination archive.
3. **The pain-first targeting method.** Start from acute present-tense failure, then find who has it,
   then arrive with a specific artifact. Translates directly: start from *the compound a company cannot
   make economically*, not from *the company*.
4. **The abandoned-problem-revived proof artifact.** The pivot's version: a shelved candidate revived
   with a working, costed route.
5. **`why mlips.md` WP5 + WP7** — inverse design with **retrosynthetic scoring inside the optimisation
   loop** ("A generative model that proposes unmakeable azaprismanes has failed"), then closed-loop
   synthesis/characterisation. This is candidate-discovery-plus-recipe already specified.
6. **The mass/econ budget habit.** "an antenna is only worth it iff Δf·ΔΦ > m/(138+m)"; "each methyl
   costs ~10–15% gravimetric density." Reflexively converting a design choice into a quantitative
   penalty is precisely what a manufacturing-facing system must do.
7. **The honest-negative-result reflex.** Publishing that his own molecule lost is the strongest
   commercial asset here — it is what makes a *recipe* claim believable to a plant engineer.
8. **The India/NQM relationship map and the 76 dossiers** — real named relationships at IITs, IISc,
   CSIR, C-DAC, plus DPIIT recognition and a live corporate entity.
9. **The GTM API pattern** (`kanad-gtm-api.md`): a capabilities endpoint that outreach *reads before
   writing*, so claims stay accurate — "**read this before writing outreach**… don't overstate what
   the platform does." Reusable as the honesty guard on any new outbound motion.

**And one warning the corpus supplies about itself.** Between January and September 2026 this founder
started at least eight substantial programmes — Kanad, RL, DiracLab, AtomInt, Chroma, Dewar/MOST, QGNN,
Kohn — and finished none to revenue. The AtomInt note names the failure mode in its own risk section:

> "**Discipline risk:** the constant temptation to broaden before a region is mastered. One region at
> a time, or we lose."

The industry-intelligence programme should be scoped against that sentence.

---

## Sources

Documents audited (all absolute paths, all read in full):

- `/home/mk/deeprealm/operations/kanad_painkiller_strategy.md`
- `/home/mk/deeprealm/operations/docs/market-research.md`
- `/home/mk/deeprealm/operations/docs/kanad-gtm-api.md`
- `/home/mk/deeprealm/operations/milestones.md` (= `/home/mk/deeprealm/lab_docs/todo phase 2.md`)
- `/home/mk/deeprealm/operations/CLAUDE.md`, `/home/mk/deeprealm/operations/outreach/sent_log.jsonl`
- `/home/mk/deeprealm/lab_docs/{concept note,ai concept,concept-ai,AtomInt,why mlips,dewar,GNN for Chloro,Chroma explained,rl-implementation,promt,promt-plan,promt-pyri,promtutility,me,resume,learn,chloro}.md`
- `/home/mk/deeprealm/lab_docs/kanad-ind/thinking.md`, `/home/mk/deeprealm/lab_docs/brainstormin/diraclab.md`
- `/home/mk/deeprealm/dirac-lab/PHILOSOPHY.md`, `/home/mk/deeprealm/qgnn-hypothesis/README.md`
- `/home/mk/deeprealm/operations/data/exports/researchers_latest.db` (269,774 rows, verified)
- *Not opened, by instruction:* `/home/mk/deeprealm/lab_docs/keys.md`

External URLs cited inside the corpus (chemistry / method provenance):

- Nguyen, Han, Houk et al., *Science* 392, eaec6413 (2026) — https://doi.org/10.1126/science.aec6413
- Open data for the above — https://doi.org/10.5061/dryad.rxwdbrvqg
- Nishio, Ito et al., *J. Org. Chem.* 1987 — https://doi.org/10.1021/jo00202a005
- Valverde et al., *ChemPhotoChem* 2024 — https://doi.org/10.1002/cptc.202400070
- Bühler & Röhr, BN-naphthalene Dewar — https://arxiv.org/abs/2605.12186
- Moth-Poulsen et al., *Chem. Eur. J.* 2016 — https://doi.org/10.1002/chem.201602530
- Zähringer et al., *Angew. Chem.* 2025 — https://doi.org/10.1002/anie.202414733
- Axelrod, Gómez-Bombarelli et al., *Nat. Commun.* 2022 — https://doi.org/10.1038/s41467-022-30999-w
- Multi-state gap-driven active learning, *npj Comput. Mater.* 2025 — https://doi.org/10.1038/s41524-025-01636-z
- ML for nonadiabatic dynamics review, *Chem. Sci.* 2025 — https://doi.org/10.1039/d5sc05579b
- Extended SQD for excited states — https://arxiv.org/abs/2411.00468
- Critical limitations of quantum-selected CI — https://arxiv.org/abs/2501.07231
- SQD + ph-AFQMC — https://arxiv.org/abs/2503.05967 · SQD + amplitude amplification — https://arxiv.org/abs/2605.02565
- ACKS2 original — https://pubs.aip.org/aip/jcp/article/138/7/074108/192807
- Double-valued NAC learning — https://pubs.aip.org/aip/jcp/article/158/1/011102/2867431

Data sources and APIs named as the pipeline substrate (rate limits/costs as stated in the corpus,
as-of 2026-04-04 — re-verify before relying on them):

- OpenAlex — https://openalex.org (100K req/day) · Semantic Scholar — https://api.semanticscholar.org (1 RPS auth)
- ORCID — https://orcid.org (10K results/query) · PubMed E-utilities — https://eutils.ncbi.nlm.nih.gov (3 req/s)
- CrossRef — https://api.crossref.org (polite pool) · arXiv — https://arxiv.org/help/api
- SerpAPI (paid Google Scholar) — https://serpapi.com ($75–275/mo) · `scholarly` — https://github.com/scholarly-python-package/scholarly
- USPTO PatentsView — https://patentsview.org (free, no key) · EPO OPS — https://developers.epo.org (free tier, registration)
- Lens.org — https://www.lens.org (free API tier) · SEC EDGAR — https://www.sec.gov/edgar
- Hunter.io — https://hunter.io · Apollo.io — https://apollo.io (both free tiers only; no Crunchbase Pro / PitchBook / ZoomInfo budget)
- ChemRxiv — https://chemrxiv.org · CSRankings — https://csrankings.org
- SBIR.gov — https://www.sbir.gov · India DST — https://dst.gov.in · BIRAC — https://birac.nic.in
- Precedence Research — https://www.precedenceresearch.com · Spherical Insights — https://www.sphericalinsights.com

Company / founder:

- Kanad — https://kanad.xyz · DeepRealm Labs contact — mk@deeprealm.in
- Kanad operations API (live) — https://kanad-api-640826962316.us-central1.run.app
- Founder ORCID — https://orcid.org/0009-0006-0292-9341 · Antinature — https://antinature.dirac.fun
- GitHub — https://github.com/mk0dz
