# ML / Research Repos — Audit Dossier

**Scope:** `/home/mk/deeprealm/{policy-rl, qgnn-hypothesis, dirac-lab, framework, miracle}`
**Auditor stance:** sceptical. Every claim below is either (a) read directly from source, (b) measured with `find`/`wc`/`git`, or (c) reproduced by executing the test suite. Doc claims that could not be verified are flagged as such.
**Audit date:** 2026-09-11. All test runs executed on that date on the local machine (Python 3.13.11, pyenv).
**Purpose:** assess what carries over to the DeepRealm pivot — automated *candidate discovery* + *synthesis-recipe / experimental-protocol generation*.

---

## 0. Executive summary

| Repo | What it really is | Alive? | Last real code | Code | Tests (verified) | Pivot value |
|---|---|---|---|---|---|---|
| **qgnn-hypothesis** | Rigorous ML research study: quantum vs classical message passing on FCI correlation energy | **Alive** (8 days old) | 2026-09-07 | 19 py / 1,926 LOC | 0 unit tests, but 484 logged training runs | **High** — property prediction + experimental methodology |
| **policy-rl** | 100 KB design spec for RL-over-quantum-chemistry; only PR1 (physics kernel) built | **Stalled** (3 weeks) | 2026-08-21 | 13 py / 1,665 LOC | 17/17 pass, 4.5 s | **Medium** — the *design method*, not the code |
| **dirac-lab** | Lattice-QFT simulation framework with a spec'd bridge into Kanad | **Dormant** (4 months) | 2026-05-12 | 36 py / 2,530 LOC | 61 pass / 5 fail | **Low** — wrong layer for the pivot |
| **framework** | Superseded snapshot of the Kanad quantum-chemistry framework | **Abandoned** (9 months) | 2025-12-04 | 188 py / 72,279 LOC | 46 collectable (README claims 457) | **Mixed** — one real asset, one liability |
| **miracle** | Quantum crypto-trading prototype | **Abandoned** (8 months), off-thesis | 2026-01-09 | 43 py / 15,325 LOC | **271 pass**, 22.8 s | **Low** (domain) / **Medium** (engineering patterns) |

**The single most important finding:** the deleted `kanad/applications/` module (drug discovery, materials scout, catalyst optimizer, alloy designer — 4,149 lines) is simultaneously the most pivot-relevant code in these repos *and* the least trustworthy. Section 4.2 documents specific defects where the code fabricates outputs while its docstrings assert "REAL QUANTUM CALCULATION (NOT PLACEHOLDER!)". This is the exact failure mode a candidate-discovery business cannot afford, and it is worth treating as a cultural lesson, not just a code cleanup.

Note: **none of these five repos does candidate generation, retrosynthesis, or experiment planning.** Four do forward property/energy calculation; one trades crypto. The pivot is a genuine greenfield on the generative side.

---

## 1. qgnn-hypothesis — the best research asset here

**Path:** `/home/mk/deeprealm/qgnn-hypothesis` · 11 MB · no git (filesystem only) · mtimes 2026-09-03 → 2026-09-07.

### What it is
A controlled computational experiment testing one falsifiable claim: *at equal parameter count, equal data and equal training budget, does entangled quantum message passing represent electron correlation more efficiently than classical message passing?*

The framing is deliberately Pareto-based rather than "is quantum better", because the latter is unfalsifiable at unspecified budget. That framing discipline is the transferable asset.

### What was actually built and run

| Component | File | Detail |
|---|---|---|
| Reference-data generator | `src/data.py` | PySCF RHF + **exact FCI**, STO-3G, H4/H6/H8/H10/H12 clusters (chains, dimerised chains, rings, rectangles, jittered). Records `S_nat` (FCI orbital entanglement entropy) and `w0` (leading CI weight) per geometry. |
| Quantum simulator | `src/qsim.py` | Batched statevector simulator written **directly in PyTorch** → exact analytic gradients, not parameter-shift. Validated against Qiskit `Statevector` / `SparsePauliOp` to float32; CPU/CUDA equivalent to 1.6e-6 rel. |
| Models | `src/models.py` (13.8 KB) | Shared front end (distances → Gaussian RBF → node descriptor). Classical `GNN`, `QGNN` (Cartan/KAK-coordinate entangling gates), `Hybrid`, plus `AngleHead` stabiliser. 12 architecture variants. |
| Sweep runner | `src/experiment.py` | Process-pool sweep, resumable, skips completed configs. |
| Studies | `locality.py`, `scaling.py`, `shots.py`, `sample_eff.py`, `curve.py` | k-NN graph depth study, size-extrapolation ladder, shot-budget curve. |
| Chlorophyll probe | `chroma_data.py`, `chroma_models.py`, `chroma_train.py` | LHCII real-molecule attempt (see below). |
| Report | `report.html` (443 KB, self-contained, base64 figures) | Full write-up with verdict table. |

**Datasets present on disk:** 1,800 H4/H6 training geometries with FCI (`train_h46.json`, 881 KB), plus held-out `ood_h8` (250), `ood_h10` (150), `ood_h12` (100). All with exact FCI references. This is a small but genuinely useful labelled quantum-chemistry dataset.

**Compute actually expended:** `results/sweep.log` records a 64-run sweep at **249.6 min**; `locality.log` a further **110.0 min**; additional `extra`/`scaling`/`fill` sweeps. Work was distributed to a second machine (`planck`) via `resume.sh` (ssh + tar + `setsid nohup`). Across all result JSONs: **484 run records** (excluding a deliberately discarded 26-run sweep and one 68-record backup). Two files, `sweep_s234.json` and `sweep_s234_planck.json`, are byte-identical duplicates (md5 `176e29c8…`), as are `sweep.json` and `sweep_backup_165246.json` — consistent with the report's own admission of a concurrent-writer bug. The report's headline "315 training runs" is the deduplicated figure and is credible.

### Results (from `report.html`, September 2026)

| Claim under test | Verdict | Evidence |
|---|---|---|
| Quantum message passing is more parameter-efficient | **No, but close** | Classical leads at every budget, but only 1.11–1.16× at matched params after the optimisation fix (was 1.43–1.48×) |
| Entanglement does real work | **Yes** | 1.28–1.58× over its own product-state control in three model families, 5 seeds each |
| Entangling must be geometry-steered | **Yes** | Frozen angles collapse to near product-state level (9.01 vs 6.86 mHa) |
| One entangling hop > one classical hop | **Yes** | 0.65× error at L=1, crossing 1.0 exactly at graph diameter — an over-squashing signature |
| Advantage grows with correlation strength | **Partly** | Disadvantage shrinks 1.41× → 1.00× across `S_nat` quartiles: parity, not advantage (Spearman ρ = −0.23, p = 1.6e-4) |
| Better size extrapolation | **No** | The *no-quantum* control extrapolates best (94.0 vs 102.6 mHa at H12) — the effect is architectural |
| Readout must measure 2-body correlators | **No** | Single-qubit readout is the *best* quantum model (5.79 ± 0.23 mHa) |

Best classical model: **3.48 mHa** at 23k params. Chemical accuracy is 1.6 mHa. Constant-per-atom baseline: 148.3 mHa.

### Why this repo matters for the pivot

It is not the physics — it is the **experimental hygiene**, which is exactly what a candidate-discovery pipeline needs and what almost nobody does:

1. **Negative results are reported and self-corrected.** An earlier draft claimed size extrapolation as a quantum win on 2 seeds (21.9 vs 33.1 mHa); three more seeds moved it to 35.6 ± 11.6 — statistically indistinguishable — and a no-quantum control then explained the residual entirely. Both corrections were published.
2. **The "5-seed minimum" rule.** Documented conclusion: on this task, 2-seed comparisons were not evidence in either direction. Directly portable to any screening pipeline that ranks candidates.
3. **The label-quality probe (the chlorophyll detour).** An attempt on 10,080 LHCII chlorophyll geometries (82 atoms, MD frames, QM excitation energies) was **killed by a data audit, not by modelling**:
   - predict-the-mean baseline 47.3 meV; trained GNN on its own *training* set 46.1 meV — it cannot even fit.
   - |ΔE| for the 2% geometrically *closest* pairs = 58.8 meV; for the 2% *farthest* pairs = 60.3 meV. **Ratio 1.03.** The same probe on radius of gyration gives ratio 6.2, so the probe works.
   - Conclusion: near-identical structures have as-different labels as maximally different ones → the labels, not the physics, are broken. Recommendation: audit the QM label pipeline before any further ML.

   **This geometry-consistency probe should become a standing gate on every labelled batch entering the new pipelines.** It is cheap, it is decisive, and it would have saved weeks here.
4. **Split discipline.** `chroma_data.py` splits by *frame block* and by *held-out chlorophyll site*, explicitly rejecting random splits because consecutive MD frames leak. Also chooses vacuum excitation energy over QM/MM because the QM/MM signal depends on atoms not in the input — an unknowable floor. Both choices are documented in the module docstring with reasoning.

**Caveats.** No version control. No unit tests (0 `def test_` functions) — validation is via cross-checks against Qiskit and analytic baselines rather than pytest. The chlorophyll dataset itself is **not in this repo** (`PATH = '/home/user/chroma/data/dataset.npz'` is a remote path; the local project appears to be `/home/mk/Projects/chroma`). Results files carry the scars of a concurrent-write bug, though the bug is documented in the report.

---

## 2. policy-rl — a magnificent spec with 8% of the code

**Path:** `/home/mk/deeprealm/policy-rl` · 608 KB · no git · every file mtime **2026-08-21, between 15:26 and 15:38**.

That timestamp span is the whole story: `DESIGN.md` written at 15:26, all code between 15:31 and 15:38, tests at 15:38. The repo has not been touched since (the only later mtime is a pytest cache file from a 2026-09-10 collection run). **Twelve minutes of implementation against a 14,000-word specification, then silence for three weeks.**

### The idea
Electronic-structure methods are already sequential decision procedures (SCF: guess density → build Fock → mix → occupy → repeat; CASSCF: choose active space → rotate → CI solve; selected CI: grow determinant space by |H·c|; SQD: sample configurations → diagonalise). The proposal: make that explicit as an MDP whose **action space is a typed chemical algebra** `A_QC` (orbital excitation, charge transfer, bond change, spin transition, geometry relaxation, configuration mixing, subspace expansion), whose **policy is a gated mixture of method-inspired experts** (π_HF, π_DFT, π_CASSCF, π_CC, π_SQD, π_DLPNO) routed by chemical diagnostics, and whose **hard physics constraints** (particle number, Pauli, M_S, E(3) covariance) are enforced by masks and projections rather than reward penalties — so unphysical states never enter replay.

### What exists

| Designed (repo layout §"Repository layout") | Built? |
|---|---|
| `env/{state,task,tasks}.py`, `env/backends/{base,hubbard}.py`, `train/seed.py` | **Yes** |
| `actions/{types,algebra,masks,vocab}.py` | No |
| `constraints/{particle,spin,pauli,symmetry,locality,geometry}.py` | No |
| `experts/{hf,dft,hsci,geometry,casscf,cc,dlpno,dmrg,sqd}.py` | No |
| `policy/{router,heads,mixture,sample}.py` | No |
| `mpnn/{rbf,layers,backbone,checks}.py`, `graph/`, `features/` | No |
| `reward/`, `train/{config,imitate,reinforce,ppo,rollout}.py` | No |
| `env/backends/{huckel,mock_qc,pyscf_backend}.py` | No |

The PR plan runs PR1 → PR13. **PR1 is done; PR2a onward is not started.** Grepping `policy_rl/` for `nn.Module`, `torch.nn`, `optim`, `backward()`, `requires_grad` returns **zero hits** — torch is present purely as a float64 tensor library. There is no machine learning and no reinforcement learning in this repository, only its specification.

### What PR1 actually delivers (and it is solid)
`policy_rl/env/backends/hubbard.py` (796 lines) is a competent small quantum-chemistry kernel: Jordan-Wigner sign bookkeeping, sector enumeration, dense FCI, connecting-space variance Var(H), analytic forces validated against finite differences, ⟨S²⟩ via ⟨S₋S₊⟩ (not the UHF γ^αβ shortcut), UHF Fock build, Aufbau, CI 1-RDM, Wiberg-style bond orders, pair-energy estimates, nuclear spring V_nn.

**Verified 2026-09-11: `pytest -q` → 17 passed in ~4.5 s.** Tests check analytic Hubbard-2 singlet energy `U/2 − √((U/2)² + 4t²)`, U=0 tight-binding limit, O(3) energy invariance, particle-number trace, FD-vs-analytic forces, and a normative worked episode from Appendix A. This is real, checkable physics.

### Assessment
Honest self-description in the doc — *"This is a research-and-practice codebase, not a product"* and *"Current state of the repo: empty greenfield"* — so the gap is disclosed, not hidden. But the design/implementation ratio (1,678 lines of markdown vs 1,665 lines of code, 12 minutes of coding) is a **process warning sign** for the pivot: the founder can produce extremely detailed specifications faster than they can be implemented, and the specification then becomes a sunk artifact rather than a plan.

**What carries over:** the *typed-action-algebra* idea is directly relevant to recipe/protocol generation. A synthesis recipe is exactly a sequence of typed, constrained operators (add reagent, heat to T, stir for t, quench, filter, recrystallise) with hard feasibility masks (thermodynamic, safety, equipment-availability). The `apply → validate → refresh_derived` call graph and the "illegal actions never mutate state, and `illegal_rate > 0` fails the run" discipline transfer almost verbatim from quantum chemistry to wet-lab protocol synthesis. **The design method is the asset; the Hubbard code is not.**

---

## 3. dirac-lab — well built, well documented, wrong layer, dormant

**Path:** `/home/mk/deeprealm/dirac-lab` · 672 KB · no git · code mtimes 2026-05-01 → 2026-05-12. The only later activity is 2026-08-07: an Obsidian vault (`.obsidian/`) and an **empty** `Untitled.md`. Effectively dormant for ~4 months.

**What it is.** A QFT-native lattice simulation framework: fields on a lattice, gauge symmetry, real-time dynamics, with a `bridge/` seam exporting effective Hamiltonians down to Kanad's chemistry layer. Layer 0 (QFT) → bridge → Layer 2 (chemistry).

**Phase status (from CLAUDE.md, corroborated by files and tests):**

| Phase | Scope | Status |
|---|---|---|
| 1 | 1+1D real scalar field, lattice ED + Trotter | done |
| 2a | φ⁴ spontaneous symmetry breaking | done (gap collapses 280×, ⟨φ²⟩ → 5.34 vs continuum 6.0, 11% off at N=4, Λ=6) |
| 2b | Digitised-boson qubit encoding + Aer Trotter circuits | done (Pauli decomp matches sparse ED to 2e-16) |
| 2c | Noisy Aer Estimator pipeline | done |
| 2d | Fermionic JW + 1+1D staggered Dirac field | done (ED matches Dirac-sea sum to 4e-16) |
| 2e | Bridge sandwich DiracLab → Kanad | done (Paths A and B give bit-identical 4-qubit spectra) |
| 3 | U(1) Schwinger model, Gauss law, physical subspace | done (7-qubit OBC, 5 physical states) |
| 4 | Out-of-equilibrium dynamics / asymmetry | **not started** |
| 5 | GUT-inspired models, CPT violation | **not started** |
| bridge | `extract()` | **spec only — raises `NotImplementedError`** |

**Test claim vs reality.** `CLAUDE.md` states "66/66 tests pass". Measured: 66 test functions exist; executing `pytest tests/` gives **61 passed, 5 failed**. All 5 failures are `tests/test_bridge_round_trip.py` raising `ImportError: to_kanad_pauli_op requires Kanad`. The claim is true *only with the optional `kanad-bridge` extra installed*; as the repo stands it is 61/66. Minor, and disclosed by the error message itself — but it is the kind of unqualified number that erodes trust.

**The genuinely valuable document.** `docs/encoding_decision.md` (322 lines, dated 2026-05-04, marked *normative*) is the most intellectually honest artifact in this entire audit. It performs the qubit arithmetic for the project's own anchor metric (paracetamol Form I/II polymorph splitting within 1 kJ/mol on ≤32 qubits) and concludes: *"The anchor success metric is **not directly reachable on any single encoding** known today… No path — not second-quantized Gaussian, not first-quantized plane-wave, not hybrid — fits paracetamol in 32 qubits at correlation accuracy. Pretending otherwise is dishonest."* CLAUDE.md follows through: *"The honest probability of hitting this anchor on the current trajectory is single-digit % over 3–5 years."*

It cites the concrete ceiling: for imatinib, a (4e,4o) active space captures only ~1.7 Ha of ~65 Ha of DFT correlation energy (~3%); DFT-competitive accuracy would need ~(60e,60o) = 120 qubits.

**Pivot relevance: low.** Lattice QFT is two layers below where candidate discovery and synthesis planning live. **But `docs/encoding_decision.md` and `bridge/CONTRACT.md` are templates worth reusing** — a normative decision doc that does the arithmetic against its own ambition and states the honest probability, plus a narrow typed wire contract (`h1e, h2e, E_nuc, n_active_orbitals, n_active_electrons`) with explicit non-guarantees and three documented *anti-examples*. That contract pattern is exactly what a candidate → recipe handoff needs.

---

## 4. framework — abandoned Kanad snapshot; one asset, one liability

**Path:** `/home/mk/deeprealm/framework` · 16 MB · 188 py / **72,279 LOC** · code mtimes 2025-10-24 → 2025-12-04. Git: **2 commits**, both 2025-11-27, with 33 modified and 12 deleted files uncommitted.

### 4.1 It is superseded

| Repo | py files | LOC | Newest file |
|---|---|---|---|
| `framework` | 188 | 72,279 | 2025-12-04 |
| `kanad` | 321 | 106,444 | 2026-05-12 |
| `kanad-framework` | 341 | 91,051 | 2026-07-08 |
| `kanad-compute` | 901 | 282,714 | 2026-07-08 |

`framework/` is a stale branch of the Kanad lineage, nine months behind. Treat it as an archive, not a codebase.

### 4.2 The documentation/reality gap

`README.md` asserts: **"✅ Production-Ready (as of 2025-10-11) · Test Success Rate: 96.5% (441/457 tests passing) · Core Validation: 100% (87/87)"**.

Measured:
- `git ls-tree -r HEAD | grep '^tests/.*\.py'` → **0 files**. No tests are committed at all.
- Working tree `tests/` → 17 py files, of which 7 are pytest-collectable; `pytest --collect-only` finds **46 tests**. The rest are `demo_*.py` and `validate_*.py` scripts.
- The pytest cache references `tests/unit/test_bonds.py`; **`tests/unit/` does not exist.**
- The same README also says *"Currently implementing Phase 1"* with most checkboxes **unchecked** (integral engine, representation layer, governance protocols, mappers, bond factory, testing framework all unticked) — directly contradicting "Production-Ready" three screens above.
- README links to `DOCUMENTATION_INDEX.md`, `PRODUCTION_STATUS_REPORT.md`, `BK_MAPPER_PRODUCTION_GUIDE.md`, `RESEARCH_APPLICATIONS_GUIDE.md`, `BUG_FIXES_SUMMARY.md`. **None exist** — the repo has exactly 4 top-level `.md` files.

**Verdict: the 441/457 / 96.5% / "production-ready" claims are unverifiable in this tree and should not be repeated to any investor, partner or customer.**

### 4.3 The deleted `applications/` layer — most relevant, least trustworthy

Deleted from the working tree but recoverable from `git show HEAD:kanad/applications/*`:

| Module | Lines | Stated competitive target |
|---|---:|---|
| `materials_scout.py` | 984 | Schrödinger Materials |
| `drug_discovery.py` | 955 | SwissADME, DataWarrior, Schrödinger |
| `catalyst_optimizer.py` | 787 | Materials Project |
| `alloy_designer.py` | 716 | CALPHAD, Thermo-Calc |
| `base.py` | 633 | — |
| `__init__.py` | 74 | claims TAM "$170–285M/year" |

This is the closest thing in the DeepRealm estate to a candidate-screening product. **It does not work.** Concrete, quotable defects in `drug_discovery.py`:

- `_get_binding_site_bond(ligand, target)` — despite its name — **returns the ligand's own primary bond** (`return self._get_primary_bond(ligand)`). So in `_quantum_binding`, `E_complex` and `E_ligand` are SQD energies of *the same bond*, differing only by `subspace_dim` (10 vs 8). The reported binding affinity is therefore a **subspace-size artifact**, not a binding energy.
- `E_target_classical = 0.0` — hardcoded, with the comment "target is much larger, dominated by ligand".
- `_find_hbonds()` returns **fabricated data**: `[("OH-1","ASP-25",1.8), ("NH-3","GLU-102",2.1)]`. `_find_hydrophobic()` likewise returns invented residue contacts. These flow into the user-visible `BindingResult`.
- `confidence=0.95` — hardcoded constant.
- `pose=np.zeros((10,3))` — a zero array presented as an atomic pose.
- `_get_smiles()` falls back to **aspirin's SMILES** (`CC(=O)Oc1ccccc1C(=O)O`) for any molecule lacking the attribute; `_get_mw()` falls back to 180.16.
- `_passes_quick_filter()` → `return True  # Placeholder` — the "Lipinski + PAINS filter" filters nothing.
- `_analyze_pH_dependence()` returns a hardcoded `(6.5, 8.5)`, under a docstring reading *"THIS IS OUR UNIQUE FEATURE - SwissADME doesn't have this!"*

All of this sits under a module docstring claiming *"Binding Affinity: <1 kcal/mol error (vs SwissADME ~3 kcal/mol)"*, and inside a function that logs `"Using REAL quantum SQD for binding (NOT PLACEHOLDER!)"`. Placeholder density across the layer: 18 flagged lines in `drug_discovery.py`, 12 in `alloy_designer.py`, 12 in `catalyst_optimizer.py`, 10 in `materials_scout.py`. `alloy_designer` hardcodes `Delta_H = -5.0 kJ/mol` for ternary+ alloys and `S_vib = 0.1`; `catalyst_optimizer` returns a "Placeholder TS result" with `geometry: np.zeros((10,3))`.

Someone deleted this layer from the working tree. **That was the right call, and it should stay deleted.** But it must be understood as a warning about how the estate generates marketing-shaped code: aspirational docstrings written first, physics stubbed, competitive claims attached to stubs.

### 4.4 The one genuine asset: `kanad/analysis/`

8,812 lines across 13 modules, and unlike `applications/` these are real implementations:

| Module | Lines | Content |
|---|---:|---|
| `spectroscopy.py` | 1,198 | UV-Vis / spectral simulation |
| `property_calculator.py` | 1,106 | general molecular properties |
| `raman_calculator.py` | 879 | Raman intensities |
| `configuration_explorer.py` | 833 | conformer/configuration enumeration |
| `nmr_calculator.py` | 776 | NMR shieldings |
| `thermochemistry.py` | 764 | ΔH, ΔG, entropy, partition functions |
| `dos_calculator.py` | 751 | density of states |
| **`adme_calculator.py`** | **677** | **logP, logD, logS, Caco-2, PAMPA, BBB, plasma protein binding, Lipinski / Veber / Ghose, TPSA, P-gp classification** |
| `energy_analysis.py` | 552 | energy decomposition |
| `vibrational_analysis.py` | 437 | normal modes, frequencies |
| `uncertainty.py` | 428 | error estimation |
| `bond_scanner.py` | 359 | PES scans |

`ADMECalculator` is a working empirical/QSAR-style descriptor and ADME engine that needs **no quantum computer at all** — it takes geometry, charge and multiplicity and returns a `MolecularDescriptors` + `ADMEProperties` pair. For a candidate-discovery pipeline this is directly reusable as a **cheap first-pass filter** on generated molecules, before anything expensive runs. Also present: `kanad/services/profiles/drug_discovery.py` (88 lines) — a declarative analysis-profile config mapping a domain ("drug discovery") to an ordered analysis list and default parameters (T = 310.15 K, PCM water, Lipinski/Ghose/Veber toggles). That **profile-as-config pattern** is a good skeleton for domain-specific candidate-screening recipes.

`framework` also carries `kanad/reactions/` (4,842 lines — product generator, pathway analysis, visualisation/movie). PHASE1_SUMMARY.md is explicit that this module's "core logic needs implementation", that valence checking "always returns True", and that valence limits are hardcoded. It is the nearest thing to retrosynthesis in the estate and it is a scaffold.

---

## 5. miracle — real engineering, wrong domain

**Path:** `/home/mk/deeprealm/miracle` · 5.7 MB · 43 py / **15,325 LOC** · 1 git commit (2026-01-01, message "Sure! Pl") · mtimes 2025-12-23 → 2026-01-09.

**What it is:** a quantum cryptocurrency trading prototype. Market data → 5-qubit encoding → market Hamiltonian (SparsePauliOp, 7 Pauli terms) → Trotter–Suzuki time evolution → measurement → BUY/SELL/HOLD signal with confidence. Plus QAE (Grover amplification, iterative QAE), QAOA (QUBO→Ising, ansatz, classical optimiser), VQE (parameterised ansatz, loss functions, hybrid optimiser), quantum phase estimation, an arbitrage detector, a portfolio optimiser, a signal generator, and a 23 KB DEX graph builder.

**Domain relevance to the pivot: essentially zero.** No chemistry, no materials, no molecules.

**Engineering relevance: notable.** Measured 2026-09-11: **271 tests pass in 22.83 s** across `test_primitives`, `test_qae`, `test_qaoa`, `test_vqe`, `test_trading`, `test_integration`, with a 13.9 KB `conftest.py` and three standalone validation scripts (`validate_trotter.py`, `validate_vqe.py`, `validate_qaoa.py`). The pytest cache preserves a `lastfailed` set of 8 (QAE edge cases, Pauli-rotation hermiticity) that were subsequently fixed. `requirements.txt` deliberately excludes deprecated `qiskit-algorithms` / `qiskit-machine-learning` / `qiskit-optimization` / `qiskit-finance` with the note *"All quantum algorithms are implemented from scratch"*.

**This is the highest test-per-LOC ratio in the estate — by a wide margin.** It demonstrates the team *can* build disciplined, well-tested software when the target is a self-contained algorithmic problem. The contrast with `framework` (72k LOC, 46 collectable tests, README claiming 457) is the sharpest signal in this audit: quality here is a function of *what is being built*, not of capability.

**One stale-doc note:** `CLAUDE.md` (written 2025-12-23 10:32) states *"Tests are planned but not yet implemented (tests/ directory is empty)"*. The tests were written the same day, 12:22–13:37. The doc was never updated. All data is mock (`MockCryptoMarketGenerator`, GBM with jump diffusion, `seed=42`); no live market API is wired.

---

## 6. Cross-cutting observations

**PHILOSOPHY.md is identical across six repos** (md5 `78e314ee962b73f97717fe2c12595ede`, all stamped 2026-05-12 03:29): `dirac-lab`, `framework`, `kanad`, `kanad-compute`, `kanad-molecules`, `miracle`. Its thesis — *"Wavefunction first. Observables follow. Energy is one observable among many"* — is coherent and defensible. It explicitly rejects subspace bitstring methods (SQD, QSCI) as "wavefunction-destroying", positions against IBM on richness rather than scale, and lists as a win condition *"a pharma BD lead emails because the polymorph differential matches their experimental data inside the error bar."* Note the tension with the pivot: this philosophy is a *simulation-richness* thesis, and it was pasted into `miracle`, a crypto-trading repo, where it is meaningless. **The new direction needs a new philosophy document; do not inherit this one by copy-paste.**

**Version control is largely absent.** Three of five repos (`policy-rl`, `qgnn-hypothesis`, `dirac-lab`) have **no git at all**. `framework` has 2 commits and 45 uncommitted changes; `miracle` has 1 commit titled "Sure! Pl". For pipelines that must be reproducible and auditable — which is the entire value proposition of a candidate-discovery service — this is the first thing to fix.

**Doc-to-code inflation is the recurring failure mode.** `policy-rl`: 1,678 markdown lines / 1,665 code lines, 12 minutes of implementation. `framework`: production claims with no committed tests and five missing linked documents. `dirac-lab`: 66/66 claimed, 61/66 measured. `applications/`: TAM figures and competitor comparisons attached to functions that return hardcoded residue names. Against that, `qgnn-hypothesis` and `dirac-lab/docs/encoding_decision.md` prove the opposite habit exists too — both publish results that undercut their own thesis. **The pivot's credibility depends on making the second habit the default.**

---

## 7. What actually transfers to candidate discovery + recipe/protocol generation

**Nothing in these repos generates candidates, plans syntheses, or designs experiments.** Four repos compute forward properties of a *given* structure; one trades crypto. The generative half of the pivot is greenfield.

### Reusable, ranked

1. **The qgnn experimental protocol** (`qgnn-hypothesis`) — Pareto framing over "is X better", 5-seed minimum, ablation ladders with their own controls, matched-budget comparisons, published negative results. Apply directly to candidate-ranking model evaluation.
2. **The geometry-consistency label probe** (`chroma_data.py` + report) — near-identical inputs must have near-identical labels; if the closest-pair/farthest-pair |Δy| ratio ≈ 1, the labels are noise. Make this a standing gate on every dataset the new pipelines ingest.
3. **Split discipline** — split by frame block / by held-out site, never at random; choose the target that is actually determined by the available inputs. Same reasoning applies to scaffold splits in molecular screening.
4. **`ADMECalculator`** (`framework/kanad/analysis/adme_calculator.py`, 677 lines) — a working, quantum-free ADME/druglikeness filter. Cheap first-pass screen on generated candidates.
5. **`kanad/analysis/` observables suite** (8,812 lines) — NMR, Raman, UV-Vis, thermochemistry, DOS, vibrational, PES scans. These map to *characterisation predictions* a wet lab can check against, which is precisely the simulation→reality bridge the pivot needs.
6. **The typed-operator MDP design** (`policy-rl/DESIGN.md`) — a synthesis recipe is a sequence of typed, hard-masked operators. Reuse the `validate → apply → refresh_derived` contract and the "illegal actions never mutate state" rule for protocol generation.
7. **The normative-contract pattern** (`dirac-lab/bridge/CONTRACT.md`) — a narrow typed wire format with explicit non-guarantees and three anti-examples. Use for the candidate → recipe handoff.
8. **The honest-arithmetic decision doc** (`dirac-lab/docs/encoding_decision.md`) — template for stating what a chosen approach cannot reach, with probabilities.
9. **Distributed-sweep infrastructure** (`resume.sh`, `experiment.py`) — resumable, idempotent, multi-machine parameter sweeps with per-config skip. Reusable for large screening campaigns, *with the concurrent-writer bug fixed*.
10. **Analysis-profile-as-config** (`kanad/services/profiles/`) — declarative domain profiles mapping a use case to an ordered analysis list plus defaults.
11. **Test discipline from `miracle`** — 271 tests, 22.8 s, conftest fixtures, standalone validators. Proof the bar can be met.
12. **The FCI dataset** (`qgnn-hypothesis/data/`) — 2,300 hydrogen-cluster geometries with exact FCI, RHF, `S_nat` and `w0`. Small, but a clean benchmark for any correlation-energy surrogate.

### Explicitly do NOT carry forward

- `kanad/applications/*` in its current form. Delete permanently or rewrite from zero. Never quote its accuracy or TAM claims.
- The `framework` README's "96.5% / 441 tests / production-ready" numbers.
- `miracle`'s domain (crypto) — keep the test patterns, drop everything else.
- The shared `PHILOSOPHY.md` — written for a simulation-software business that is being exited.

---

## Sources

All primary sources are local files, read directly during this audit on 2026-09-11.

**Repository files (primary evidence)**
- `/home/mk/deeprealm/policy-rl/DESIGN.md` (1,670 lines), `policy_rl/env/backends/hubbard.py`, `tests/test_hubbard_energy.py`, `tests/test_forces.py`, `pyproject.toml`
- `/home/mk/deeprealm/qgnn-hypothesis/README.md`, `report.html`, `src/{data,models,experiment,analyze,qsim,chroma_data,locality,scaling}.py`, `results/*.{json,log}`, `data/*.json`, `resume.sh`
- `/home/mk/deeprealm/dirac-lab/CLAUDE.md`, `README.md`, `docs/encoding_decision.md`, `diraclab/bridge/CONTRACT.md`, `setup.py`, `tests/`
- `/home/mk/deeprealm/framework/README.md`, `PHASE1_SUMMARY.md`, `requirements.txt`, `kanad/analysis/adme_calculator.py`, `kanad/services/profiles/drug_discovery.py`, and `git show HEAD:kanad/applications/{base,drug_discovery,materials_scout,catalyst_optimizer,alloy_designer,__init__}.py`
- `/home/mk/deeprealm/miracle/CLAUDE.md`, `README.md`, `docs/{idea,theory,usage}.md`, `src/`, `tests/`
- `/home/mk/deeprealm/*/PHILOSOPHY.md` (six identical copies, md5 `78e314ee962b73f97717fe2c12595ede`)

**Commands run for measurement**
`find -printf '%T+'` (mtimes), `wc -l`, `du -sh`, `git log/status/ls-tree/show`, `md5sum`, `grep -c 'def test_'`, `python -m pytest`

**Literature cited *inside* the audited repos** (not independently verified by this audit)
- IBM SQD on [4Fe-4S], `ibm_torino`, 2024 — cited in `dirac-lab/CLAUDE.md` as the ~77-qubit / 36-orbital hardware ceiling requiring 6,400 Fugaku nodes for classical post-processing
- Babbush et al. 2021; Georges et al. 2024 — first-quantized / plane-wave scaling, cited in `dirac-lab/README.md` and `docs/encoding_decision.md`
- arXiv `2512.18203` — imatinib active-space benchmark ((4e,4o) captures ~1.7 Ha of ~65 Ha correlation; ~(60e,60o) ≈ 120 qubits needed), cited in `dirac-lab/docs/encoding_decision.md` §2.1
- Lipinski et al. (1997), Rule of Five — cited in `framework/kanad/analysis/adme_calculator.py`
- JCIM 2023 "Quantum ML for ADME-Tox"; JCIM 2025 "Quantum Reservoir Learning" — cited in the same file
- PySCF (RHF, FCI) — https://pyscf.org — used as the reference-data engine in `qgnn-hypothesis/src/data.py`
- Qiskit / Qiskit Aer — https://qiskit.org — validation target for `qgnn-hypothesis/src/qsim.py`, runtime for `dirac-lab` and `miracle`
- SwissADME — http://www.swissadme.ch — named competitive target in `kanad/applications/drug_discovery.py`
- Materials Project — https://materialsproject.org — named competitive target in `kanad/applications/catalyst_optimizer.py`
- Thermo-Calc / CALPHAD — https://thermocalc.com — named competitive target in `kanad/applications/alloy_designer.py`
- Schrödinger — https://www.schrodinger.com — named competitive target in `drug_discovery.py` and `materials_scout.py`
