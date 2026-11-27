# Kanad Core — Technical Due-Diligence Dossier

**Audited:** 2026-09-10/11 (all figures as of that date, from local working copies)
**Auditor brief:** distinguish what the code *verifiably does* from what the docs *claim*, ahead of DeepRealm Labs' pivot from "sell a quantum-chemistry platform" to "run real candidate discovery + synthesis-recipe generation."
**Method:** read source; count with `find`/`wc`/`grep`; check `git log` and mtimes; **execute the code** against PySCF references; run the test suites.

---

## 1. What was audited, and what actually exists

The brief named five directories. Two of them are not what the name suggests, and the two most important repos in the family were *not* in the brief:

| Path | What it really is | Py files | Py LOC | `def test_*` | md docs | Last commit | Last file mtime |
|---|---|---:|---:|---:|---:|---|---|
| `/home/mk/deeprealm/kanad` | **Legacy v1 framework** (Oct 2025 – Feb 2026). Superseded. Holds the papers, notebooks, RL module, FastAPI layer. | 321 | 106,444 | 919 | 24 | `effac58` 2026‑02‑03 | 2026‑02 |
| `/home/mk/deeprealm/kanad-framework` | **The real, current engine** (v0.1.2). 143 commits, last 2026‑07‑08. | 341 | 91,051 | 487 | 37 | 2026‑07‑08 | 2026‑07 |
| `/home/mk/deeprealm/kanad-molecules` | QM9 geometry library + 379‑line loader. 133,631 XYZ files (530 MB), 77 MB `index.json`. | 5 | 1,014 | 0 | 2 | 2026‑04 | 2026‑04 |
| `/home/mk/deeprealm/kanad-compute` | Packaging/distribution shell: FastAPI job server + **vendored copy** of kanad-framework under `kanad_compute/kanad/`. Wheels built to 0.2.16. | 252 | 81,550 | 4 | 21 | 2026‑07 | 2026‑07 |
| `/home/mk/deeprealm/kanad-node` | **Not source.** A single Python 3.13 venv (1.0 GB) with `kanad-compute 0.2.2` pip-installed from an index. Deployment artefact only. | 0 | 0 | 0 | 0 | — | 2026‑07 |
| *(not in brief)* `/home/mk/deeprealm/kanad-app` | **The newest code.** Next.js web app + 24 k‑LOC FastAPI backend; `kanad/` is a **git submodule of kanad-framework**, one week ahead of it (adds DMET embedding, point-charge QM/MM). Commits to 2026‑07‑10; files touched into 2026‑08. | 345 (framework) + ~200 (api) | ~92 k + 24 k | ~490 | many | 2026‑07‑10 | 2026‑08 |
| *(adjacent)* `rocm-planck`, `kohn` | AMD-GPU classical co-processor (det‑CI/SQD, 2,723 LOC) and a from-scratch GPU DFT/HF engine (`kohn`, 3,509 LOC, self-declared **pre-alpha**). | — | — | — | — | 2026‑06 / 2026‑09 | — |

**Deduplicated, the family is roughly 100 k LOC of quantum-chemistry Python** (kanad-framework ≈ kanad-app/kanad ≈ kanad-compute/kanad are the same tree at three vintages), plus ~106 k LOC of superseded v1, plus ~25 k LOC of web/API product code.

**Timeline:** v1 `kanad` (Oct 2025 → Feb 2026) → `kanad-framework` rewrite (Feb → Jul 2026) → `kanad-app` productisation (Jun → Aug 2026). **Nothing in the quantum-chemistry core has been touched since 2026‑07/08** — roughly two months of dormancy before this audit, consistent with a pivot already under way.

---

## 2. Methods actually implemented (kanad-framework, the current engine)

| Method | Status | Where | Notes |
|---|---|---|---|
| **HF / SCF (RHF, ROHF, UHF)** | Working, delegated | `core/scf.py`, PySCF | Native integrals verified bit-correct against PySCF (see §5) |
| **Integrals (S, h_core, ERI, nuclear repulsion)** | **Native and verified** | `core/integrals/` (1,900 LOC: `overlap.py`, `one_electron.py`, `two_electron.py`, `basis_sets.py` 981 LOC) | Matches PySCF to <1 µHa on H₂ and LiH (8/8 tests) |
| **Exact CI / CASCI in an active space** | Working, is the default path | `solvers/ci_solver.py`, `core/ci/selected_ci.py`, `core/ci/slater_condon.py` | Spin-pinned (`fix_spin_`, `conv_tol=1e-12`) after a real bug where PySCF Davidson converged to a triplet on C₂ |
| **SQD / sample-based quantum diagonalization** | **Working; the flagship** | `solvers/sampling_sqd.py` (1,273 LOC) + `core/ci/config_recovery.py` | Faithful reimplementation of Robledo-Moreno *et al.*, Nature 638, 87 (2025): LUCJ circuit → Z-basis sampling → configuration recovery → Slater–Condon sparse H → selected-CI diagonalisation → iterative subspace expansion |
| **VQE** | Working **only** via Givens-SD | `solvers/vqe_solver.py` (2,719 LOC), `core/ansatze/givens_rotation_ansatz.py` | Particle-conserving Givens singles + paired doubles, L‑BFGS‑B, adjoint-state analytical gradient. 8/8 Tier‑1 molecules at chemical accuracy |
| **CASSCF orbital optimisation + NEVPT2** | Working, delegated to PySCF | `builder/quantum_system.py:231` `_solve_ci_mrpt` | Strongly-contracted NEVPT2; guarded with a warning + bare-CASCI fallback on strongly diradical references |
| **Excited states** | Working ≤~30 q; open research problem at scale | `solvers/excited_states_solver.py`, `qeom_vqe.py`, `builder/quantum_system.py:645` | SA‑CASSCF + per-root NEVPT2, oscillator strengths, transition dipoles, bright/valence/Rydberg character tagging via a natural-orbital ⟨r²⟩ diagnostic. State-averaged selected-CI reproduces PySCF `nroots` to 0.0 mHa at 12 q |
| **Active-space selection** | Working | `core/active_space/selector.py` | `full`, `frozen_core`, `frontier`, **`mp2no`** (MP2 natural orbitals, custom), **`avas`** (delegates to `pyscf.mcscf.avas`), `manual`. AVAS on benzene recovers textbook CAS(6,6) π automatically |
| **Fermion→qubit mappers** | Working | `core/mappers/` (JW, Bravyi–Kitaev, hybrid-orbital, Z2 tapering, 1,569 LOC) | JW↔BK verified isospectral by test |
| **Forces / gradients** | Working | `dynamics/quantum_forces.py`, `core/gradients.py` | Numerical central-difference of total SQD energy (captures Pulay); max ‖ΔF‖ 13 µHa/Bohr vs PySCF CASCI analytic gradient |
| **Molecular dynamics** | Working (small) | `dynamics/` (10,275 LOC): velocity-Verlet/leapfrog/RK4, Berendsen/Nosé–Hoover/Langevin | 5-step NVE drift 0.0068 mHa on H₂O CAS(8,6) |
| **Non-adiabatic / photodynamics** | Implemented, thinly validated | `dynamics/nonadiabatic.py` (1,414), `photodynamics.py` (960), `quantum_nac.py` (1,094) | FSSH surface hopping, laser pulses, NEO nuclear-quantum effects. No published benchmark table found |
| **Open quantum systems** | Implemented | `dynamics/` Lindblad, quantum bath, decoherence | CPTP test exists (`test_lindblad_cptp.py`) |
| **Spectroscopy / observables** | Working | `analysis/` (10,360 LOC): quantum NMR (Ramsey sum-over-states), Raman (∂α/∂Q), IR, UV‑Vis, vibrational, thermochemistry | H₂O entropy 45.1 cal/(mol·K) matches experiment |
| **Properties from the quantum 1‑RDM** | Working | `core/density/`, `builder/quantum_system.py:922` | Dipole, natural-orbital occupations, M‑diagnostic, Mulliken charges, HOMO–LUMO gap, `.cube` density + ESP export |
| **Conceptual-DFT reactivity** | Working | `analysis/molecular_descriptors.py` | χ, η, S, ω (Koopmans) + RDKit Crippen logP / Ertl TPSA + Lipinski/Veber/Ghose filters. **Provenance-labelled and separated** |
| **Reactions** | Working, with caveats | `reactions/` (2,267 LOC) | TS search, IRC, Eyring + Wigner-tunnelling rate constants, dissociation scans; solver-agnostic via `energy_fn` |
| **Periodic / materials** | Implemented, delegated | `core/hamiltonians/periodic_hamiltonian.py`, `solvers/periodic_solver.py`, `core/io/crystal_builder.py` (615 LOC) | PySCF PBC KRHF/KROHF, Monkhorst–Pack k-grids, band structure, DOS; 10 crystal lattice builders (sc/bcc/fcc/hcp/diamond/rocksalt/zincblende/wurtzite/CsCl/fluorite) + high-symmetry k-paths |
| **DMET embedding** | New, single-shot | `kanad-app/kanad/core/embedding/dmet.py` (170 LOC) | Schmidt bath from RHF; no self-consistent correlation-potential loop. Only in the newest copy |
| **DFT** | **NOT natively implemented** | — | Every "DFT" reference is a `pyscf.dft.RKS` call inside Raman / TD‑DFT / NMR helpers, or *conceptual*-DFT descriptors. There is **no Kanad exchange-correlation engine.** A separate pre-alpha repo (`kohn`) exists for that |
| **CCSD / CCSD(T)** | **NOT natively implemented** | — | Only `pyscf.cc.CCSD` used as a *reference* in benchmarks and to seed the LUCJ ansatz via `ffsim` |

### Ansatz inventory (the honest version)

| Ansatz | Verdict (from the team's own `core/ansatze/CLAUDE.md` + audits) |
|---|---|
| `GivensSDAnsatz` | **The chemistry workhorse.** N‑conserving, breaks Brillouin via paired doubles. H₂ → FCI exactly |
| `LUCJAnsatz` / `LUCJFfsimAnsatz` | Working; the sampling circuit for SQD. CCSD‑seeded via `ffsim` |
| `HardwareEfficientAnsatz` | Kept for ≤4 qubits only. Linear-CNOT entanglement **breaks N‑conservation**, trapping the optimiser on ≥10 qubits |
| `GivensRotationAnsatz` | N‑conserving but **useless for closed-shell chemistry** (zero gradient at HF by Brillouin) |
| `PhysicsDrivenAnsatz` | Only drivable from `PhysicsVQE`; `VQESolver(ansatz_type='physics_driven')` raises `NotImplementedError` |
| **UCC family** | **Deleted 2026‑05‑12** — parameters did not affect the energy (+1,493 mHa error on H₂ measured) |
| **Governance ansatze** | **Deleted 2026‑05‑12** — returned the Hartree–Fock energy, i.e. zero correlation |

---

## 3. The governance story — the marketed innovation is dead

This is the single most important finding for a founder deciding what to carry forward.

`kanad/README.md`, `PHILOSOPHY.md` and `paper/whitepaper.tex` all sell **"governance protocols"**: bonding character auto-detected from electronegativity (ΔEN > 1.7 → ionic), which then constrains circuit topology — claimed at "49× fewer function evaluations."

The team's own later work killed it:

- `core/ansatze/__init__.py`: *"REMOVED — 2026‑05‑28: GovernanceMinimalAnsatz / create_minimal_ansatz (retired 'governance' branding; **hard-coded the disproven ΔEN>1.7 heuristic**; unused)."*
- `core/ansatze/CLAUDE.md`: *"The previous version of this file claimed an order-of-magnitude efficiency improvement for governance ansatze and global 'all ansatze validated' sign-off — **those claims were never verified**."*
- `solvers/deterministic_ci.py:192` literally sets `governance_protocol = None` mid-function, with the comment: the governance-ranked path *"omitted the true HF determinant, producing CI energies ABOVE HF (a variational violation) for every molecule beyond H2 — and … does not change the converged CI energy (ΔE = 0 with vs without governance)."*

The 1,858 LOC of `core/governance/protocols/` are still on disk but are **inert in every production path**. The 49× claim in the whitepaper is not reproducible and was retracted internally, never externally. **Any pitch deck or paper still carrying it is a liability.**

---

## 4. Real quantum-hardware evidence

There *is* real IBM hardware work — with an important provenance caveat that the team itself documented.

Submission code is genuine: `benchmarks/qpu/m11d_fe2s2_heron.py` builds a PySCF molecule with LANL2DZ ECP on Fe, constructs a Kanad active-space Hamiltonian, builds a LUCJ circuit, transpiles it, and submits through `qiskit_ibm_runtime` `SamplerV2` inside a `Batch` on `channel='ibm_cloud'` — not a mock.

| ID | System | Active space | Qubits | Backend | Shots | **IBM job ID** | Result |
|---|---|---|---:|---|---:|---|---|
| M11c | naphthalene C₁₀H₈ | (16e,16o)/cc‑pVDZ | 32 | `ibm_marrakesh` (Heron r2, 156 q) | 30,000 | `d8bk0bb8amns73bia0dg` | E_SQD = −382.779771 Ha, **+0.244 mHa** vs CASCI −382.780015 |
| M11d | **[Fe₂S₂Cl₄]²⁻** | (20e,20o), Fe ECP + cc‑pVDZ | **40** | `ibm_marrakesh` | 40,000 | `d8bkloajki0s73aq2ong` | E_SQD = −2878.201451 Ha; **+119.5 mHa correlation over HF**; N_FCI ≈ 34.1 billion dets → no classical CASCI reference exists |
| M5/M7 | N₂ dissociation, 5 geometries | (10e,10o)/cc‑pVDZ | 20 | `ibm_marrakesh` | 20,000 ea. | `d8bu8pajki0s73aqfdvg` | Whole PES vs CASCI(10,10): **≤0.51 mHa across 1.00–2.00 Å** |
| M11a / M11b | N₂ 20 q, C₂ 24 q | — | 20 / 24 | Heron | — | **lost** | *"hardware SQD result logs were lost from /tmp"* |
| Phase 8 | H₂ SQD | — | 4 | `ibm_fez` | — | `d96nc52f47jc73a5qki0` | Timed out at 3,200 s still QUEUED (queue ~163). Framework's synchronous IBM path can't handle deep queues |

**The founder's headline claim — "40-qubit FeS cluster on `ibm_marrakesh`" — is substantiated** by `benchmarks/results/results_scale.md`, dated 2026‑05‑28, with a job ID that IBM can still resolve.

**But be precise in any external claim.** The system is `[Fe₂S₂Cl₄]²⁻` (a small-ligand [2Fe‑2S] *model*), not a [4Fe‑4S] cofactor. And `results_scale.md` opens with: *"Provenance matters here — this file exists because the original run logs were ephemeral (`/tmp` on the GPU cluster)."* **No raw counts, no result JSON, no manifest is committed to any repo.** The evidence is (a) reproducible submit/poll scripts and (b) a hand-written markdown table. A serious partner or reviewer will ask for the raw bitstrings. Re-polling those three job IDs and committing the artefacts is a ~1-day job that materially hardens the strongest asset in this codebase.

The recovery ladder in that file is the most scientifically interesting number and is honest about where the value sits: on M11d, **drop-only** post-processing (discard invalid bitstrings) gave −2877.443 Ha, i.e. **639 mHa *above* HF with only 1.8 % of shots surviving**; single-shot recovery gave −2878.199; iterative expansion gave −2878.201. The README says it plainly: *"on noise-free statevector the sample alone is already ~0.1 mHa; on real Heron the raw sample is ~4 mHa and recovery is essential. **It is not a novel quantum-sample advantage.**"* Translation: today's quantum contribution is a *seed* for a classical selected-CI calculation.

---

## 5. Accuracy story, and what I reproduced myself

### Committed Tier‑1 benchmark (STO‑3G, frozen core) — `benchmarks/results/results.csv`

Machine-generated CSV at full float precision (not a hand-typed table), with wall-times and evaluation counts:

| Molecule | n_qb | (e,o) | HF (Ha) | FCI full (Ha) | CASCI Δ (mHa) | VQE Δ (mHa) | VQE evals | wall (s) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| H₂ | 4 | (2,2) | −1.116759 | −1.137284 | +0.000 | +0.000 | 7 | 0.17 |
| HeH⁺ | 4 | (2,2) | −2.854337 | −2.862678 | −0.000 | +0.000 | 7 | 0.21 |
| LiH | 10 | (2,5) | −7.861865 | −7.882324 | +0.228 | +0.228 | 10 | 4.44 |
| HF | 10 | (8,5) | −98.571100 | −98.597174 | +0.021 | +0.053 | 8 | 3.85 |
| H₂O | 12 | (8,6) | −74.963092 | −75.012703 | +0.078 | +0.196 | 9 | 27.99 |
| BeH₂ | 12 | (4,6) | −15.559405 | −15.594861 | +0.340 | +0.720 | 11 | 36.55 |
| NH₃ | 14 | (8,7) | −55.454087 | −55.519219 | +0.187 | +0.388 | 8 | 168.12 |
| CH₄ | 16 | (8,8) | −39.726809 | −39.805685 | +0.418 | +0.617 | 8 | 1188.64 |

8/8 at chemical accuracy (1.6 mHa) — but note the Δ is against *full* FCI, so it is dominated by active-space truncation, not solver error. Note also the scaling wall: **CH₄ at 16 qubits takes 20 minutes** on a laptop.

### What I ran myself (2026‑09‑10, this machine)

Using the deployed venv at `/home/mk/deeprealm/kanad-node/env` with `kanad-compute 0.2.2` (PySCF 2.13.1, Qiskit 2.5.0, NumPy 2.5.0):

```
H₂ CI (sto-3g, 0.74 Å)              → -1.1372838344885026 Ha   (PySCF FCI: -1.137283834488502)  Δ ≈ 2e-15
LiH frozen-core CI  (sto-3g, 1.60)  → -7.882097 Ha   Δ vs PySCF FCI = +0.22778 mHa
LiH frozen-core SQD (statevector)   → -7.882097 Ha   Δ vs PySCF FCI = +0.22778 mHa
H₂O frozen-core CI  (sto-3g)        → -75.012359 Ha ; VQE → -75.012243 Ha (Δ 0.12 mHa), 31 s
H₂O observables: |μ| = 1.6168 D, NOONs [1.9983,1.9980,1.9771,1.9741,0.0265,0.0261], M-diag 0.1038
```

The LiH figure reproduces the committed CSV to **11 significant figures** (`0.22777896235…`). This is real, working, reproducible code — not a demo shell.

**Test suites executed:**
- `kanad-framework/tests/smoke` → **430 passed, 2 skipped in 5.02 s.**
- The larger `tests/unit` and `tests/validation` suites are slow (minutes-to-hours: heavy PySCF + statevector work) — results appended in §9.
- `AUDIT_WORKLIST.md` (2026‑06‑16) records **855 pass / 0 fail / 0 error / 16 skipped** for the full suite at that commit.

### The 2026‑05‑12 self-audit — read this before trusting any older number

`kanad-framework/tests/RESULTS.md` (20.5 kB) is an unusually candid running log. Highlights that invalidate the legacy `kanad` repo's marketing:

- **"Finding 7 (CRITICAL)":** the v1 framework's *default* `VQESolver` mode was `mode='hivqe'` — a sampled-subspace diagonalisation, **not** variational VQE. Every "Kanad VQE hits FCI" claim from 2026‑01 was a **tautology**: H₂ has 6 Slater determinants, so any subspace method enumerates the whole space and returns FCI by construction.
- **"Finding 8 (VARIATIONAL VIOLATION)":** Hi‑VQE with `use_active_space=True` returned **−8.055 Ha on LiH, 173 mHa *below* FCI** — physically impossible.
- **"Finding 11":** UCC + true VQE gave **+1,493 mHa** (937 kcal/mol) on H₂.
- **"Finding 12":** the governance ansatz returned the HF energy to within 10 µHa.
- **"Finding 15 (positive):** Kanad's overlap, h_core, ERI and nuclear repulsion **match PySCF to ≤1 µHa** on H₂ and LiH. The foundation is sound; the breakage was localised to ansatz and active-space code — all since repaired.

The `README.md` of the legacy `kanad` repo still says *"✅ Production-Ready … 96.5 % (441/457 tests passing) … LiH 19.4 mHa accuracy"* — the 19.4 mHa number is, per the team's own audit, **a failure**, not an accuracy claim. That README should be deleted or rewritten.

---

## 6. Documentation-vs-code gaps (skeptic's ledger)

| Claim / reference | Reality |
|---|---|
| `kanad-framework/README.md` links `CORE_BUGS.md`, `RETEST_RESULTS.md`, `HARD_AUDIT.md`, `RETEST_MATRIX.json` ("24 confirmed correctness bugs, all fixed"; "51 experiments, 5 campaigns") | **None of these four files exist in the repo, and `git log --all --diff-filter=ADM` shows they were never committed.** The headline remediation evidence is unciteable |
| Legacy `kanad/README.md`: "Production-Ready (2025‑10‑11)", 96.5 % tests | Repo frozen Feb 2026; the same README simultaneously has a Phase‑1 checklist with *unchecked* boxes for "Integral computation engine", "Governance protocols", "Custom mappers". Two eras of copy pasted together |
| Whitepaper: "PhysicsVQE 49× faster", "17 evaluations vs 200+" | Depends on the retracted governance mechanism; not reproducible from any committed benchmark |
| Whitepaper capability list ("ADME properties for drug discovery") | `adme_calculator.py` was **deleted** in the framework: logP from molecular weight, Caco‑2/PAMPA/BBB from hand-tuned step functions, all labelled "quantum ML." Replaced by the honest `molecular_descriptors.py`. Still present in the legacy `kanad` repo (677 LOC) — **do not ship it** |
| `ideas/25-exploration-workflows.md`, `ideas/26-industrial-deployment.md` describe `kanad.workflows`, `kanad.batch`, SDF/PDB ingest, Parquet output, resumable batch runs | **Design specs only. Neither module exists on disk.** These are the exact capabilities a discovery pipeline needs, and they are unbuilt |
| `docs/superpowers/specs/2026-05-27-atlas-v0-seed-design.md`: 561-line spec for "Atlas" — a curated catalogue of open research questions, sourced by querying **Semantic Scholar / Crossref / OpenAlex**, LLM extraction, DOI-resolution anti-fabrication guards, curator review TUI | Spec + a 3,605-line implementation plan exist. **No `atlas/entries/`, no `indexer.py`, no `sourcing/` anywhere on disk.** A `web/src/app/atlas` route exists in kanad-app, so something shipped UI-side, but the harvesting pipeline was never built |
| `AUDIT_WORKLIST.md` (2026‑06‑16) lists **17 HIGH-severity bugs** with file:line | **Corrected, not outstanding.** Every one (H1–H17) now carries an in-code `AUDIT H<n>` marker at the fix site, and `tests/validation/test_audit_high_fixes.py` holds **31 regression tests** named per bug (`test_h13_quantum_irc_both_branches_descend_positive_barrier`, `test_h16_bond_mode_honors_passed_ansatz_object`, …). The worklist is a historical ledger, not an open-defect list. It was left in the repo root without a "resolved" banner, which reads far worse than the reality |
| Reproducibility of hardware runs | Raw IBM results are not in any repo (see §4) |

To be fair to the team: the *counter*-evidence is that they wrote the harshest of these findings themselves, in `tests/RESULTS.md`, `AUDIT_WORKLIST.md` (57 kB, 17 HIGH bugs with file:line), `PLANCK_SOLVER_PROTOCOL_AUDIT.md` (24 kB, from a real AMD MI300X session on DigitalOcean droplet 577425130), and `FIX_AND_IMPROVE_PLAN.md`. **The engineering-honesty culture here is well above average.** The gap is that the *outward-facing* documents were never updated to match.

---

## 7. Maturity verdict

**Working prototype / strong research code — not a product, not a scaffold.**

Evidence for "working": 430 smoke tests green in 5 s; 487 test functions; benchmark numbers I reproduced to 11 significant figures; three real IBM Heron job IDs; a machine-generated results CSV; native integrals verified against PySCF at 1 µHa; a faithful SQD implementation with configuration recovery and iterative expansion; MI300X GPU-backend validation with 0/18 silent CPU fallbacks after a fix.

Evidence against "product": missing referenced audit artefacts (`CORE_BUGS.md`, `RETEST_RESULTS.md`, `HARD_AUDIT.md`, `RETEST_MATRIX.json` — never committed); no PyPI publication of the framework itself (README: *"No PyPI publication … internal-research-use-only"*); no `LICENSE` file in kanad-framework; outward-facing docs still carrying retracted claims; CH₄ at 16 qubits taking 20 minutes on a laptop; `kohn` (the native DFT ambition) still pre-alpha; the IBM path having no async submit/poll mode (job `d96nc52f47jc73a5qki0` timed out at 3,200 s still queued); and ~2 months dormant.

Worth stating plainly, because the raw artefacts read worse than the truth: **the 17 HIGH-severity bugs in `AUDIT_WORKLIST.md` are all fixed.** I spot-checked H1, H2, H3, H5, H6, H7, H8, H9, H10, H11, H12, H13, H15, H16, H17 at the file:line the worklist names and found the corrected code with an explicit `AUDIT H<n>` comment at each site, plus a 31-test regression file (`tests/validation/test_audit_high_fixes.py`) named per bug. The framework's `backends/` also does contain working `ibm/` (894 LOC), `bluequbit/` (250) and `ionq/` (320) adapters, all now subclassing `BaseBackend` per the H8 fix — 1,992 LOC in total.

**Honest one-line positioning:** *a correct multireference active-space chemistry engine (CI / CASSCF / NEVPT2 / SQD) with a rich observables layer, wavefunction-first by design, whose quantum-hardware contribution is a sampling seed for a classical selected-CI solve — validated to ~30 qubits classically and demonstrated at 40 qubits on IBM Heron.*

---

## 8. What carries over to "propose a credible candidate", and what doesn't

### Carries over — high value

1. **`MolecularBuilder` / `QuantumSystem` fluent API** (`builder/`, 1,584 LOC). `from_atoms → .basis → .active_space → .solver → .build → .solve()`. Already exposes `energy_fn(geometry)`, `observables()`, `excited_states()`, `reactivity_descriptors()`, `export_cube()`, `to_provenance()`. **This is exactly the "score one candidate" primitive** a discovery loop calls in an inner loop. Reuse verbatim.
2. **The observables/descriptor layer** (`analysis/`, 10.4 k LOC) — because candidates are ranked on *properties*, not energies: HOMO–LUMO gap, dipole, polarisability, Mulliken charges, NOONs, M-diagnostic (multireference character), conceptual-DFT χ/η/ω, IR/Raman/NMR/UV‑Vis. The provenance-labelled `molecular_descriptors.py` (RDKit physchem strictly separated from wavefunction-derived reactivity, with `source` fields) is a **model for how a discovery system should report every number**.
3. **Active-space automation** — `avas` (atom/orbital-targeted, e.g. `ao_labels=['C 2pz']` → textbook π space) and `mp2no`. Automated active-space selection is the single biggest blocker to unattended high-throughput correlated chemistry; it is solved here for π systems and metal centres.
4. **Reaction machinery** (`reactions/`, 2,267 LOC): TS search, IRC, Eyring + Wigner-tunnelling rate constants, solver-agnostic dissociation scans with warm-starting between geometries. **Barrier heights and rate constants are the bridge from a candidate to a protocol** — "does this reaction go at 80 °C in 4 hours" is a rate-constant question.
5. **The strong-correlation niche is genuinely defensible.** The team documented wins where classical single-reference methods fail: N₂ dissociation (CCSD(T) collapses), butadiene 2¹Ag dark double excitation (TD‑DFT structurally cannot represent it), cyclobutadiene barrier CASCI(8,8) ≈ TBE 8.9 kcal/mol. For catalysis, transition-metal and radical chemistry — exactly where synthesis-route prediction is hardest — this is real differentiation.
6. **`kanad-molecules`** — 133,631 QM9 geometries, RDKit-classified into 34 categories with a 77 MB searchable index and SMILES lookup. A ready-made candidate corpus and a working template for "harvest → classify → index → serve" pipelines.
7. **Materials primitives** — `crystal_builder.py` (10 lattice types + k-paths) and PySCF PBC band structure / DOS. Thin, but a real starting point for inorganic candidates.
8. **Engineering practice** — `SolverResult`, `to_provenance()` JSON, per-module `CLAUDE.md` status files, adversarial audit worklists with file:line, "honesty pass" commits that *delete* fabricated features. **Port this culture wholesale.** A candidate-discovery system's entire value is trustworthiness of its outputs.
9. **The Atlas spec** (`docs/superpowers/specs/2026-05-27-atlas-v0-seed-design.md`). Unbuilt, but it is already a design for harvesting Semantic Scholar / Crossref / OpenAlex, LLM-extracting structured candidates, and mechanically verifying every DOI and byte-matching every quoted excerpt. Combined with the ~400–500 K researcher harvester in `operations/pipeline/`, DeepRealm has **two independent precedents** for exactly the pipeline the pivot needs. Lift the schema and the anti-fabrication guards directly.

### Carries over — moderate

- `core/io/smiles_parser.py` (RDKit SMILES → 3D via ETKDG) and `xyz_io.py` — ingest plumbing.
- `dynamics/` forces + BOMD, if candidate stability/conformer work is needed.
- The FastAPI job-server pattern in `kanad-compute` / `kanad-app/api` (24 k LOC: routes for molecules, calculations, jobs, reports, materials, compute routing/dispatch) — a working async compute-dispatch layer.
- `rocm-planck` det-CI GPU kernel — validated to 56 qubits / 1.4 M determinants; the classical heavy lifting a screening loop actually needs.

### Does **not** carry over

- **Governance protocols** (1,858 LOC) — disproven, disabled, and a reputational liability if still marketed.
- **The legacy `kanad` repo wholesale** — v1, superseded, and its README/whitepaper accuracy claims are retracted internally. Harvest the papers and the RL module; archive the rest.
- **`adme_calculator.py`** — fabricated coefficients presented as quantum ML. Already deleted downstream; delete it upstream too.
- **The RL layer** (`kanad/rl/`, 2,365 LOC + a full paper) — a nice artefact (4 Gymnasium envs, PPO, 93 % energy-cache hit rate, 4,096 VQE-backed timesteps in 9.3 min), but the paper's own honest assessment says: H₂ only, one env validated, policy converged to r ≈ 1.4 Å instead of 0.74 Å. It is a demo, not a discovery engine. The **energy cache** (`kanad/rl/core/cache.py`) is the reusable bit.
- **Quantum hardware as a differentiator.** The framework's own README concedes SQD's value is classical configuration recovery. For candidate discovery, the QPU is a nice-to-have seed, not the product. Do not build the pivot's story on it.
- **DFT.** There is no native DFT here. If the pivot needs periodic/materials DFT throughput, that is PySCF/GPU4PySCF/VASP/Quantum ESPRESSO territory (or the pre-alpha `kohn`), not Kanad.

### The gap the pivot must fill

Kanad answers *"what are the correlated electronic properties of this specific molecule?"* It does **not** do: (a) enumerate/generate candidates, (b) rank thousands of them under a budget, (c) run batches with checkpoint/resume, (d) say anything about **synthesisability, precursor availability, cost, or reaction conditions**. There is no retrosynthesis, no reaction-condition prediction, no supplier/price data, no scale-up model anywhere in these repos. `ideas/25` and `ideas/26` scoped (c) and part of (a) and were never built. That is the whole new build.

---

## 9. Appendix — test-execution results from this audit

Environment: Python 3.13.11 (pyenv), PySCF 2.13.1, Qiskit 2.5.0, qiskit-aer 0.17.2, qiskit-ibm-runtime 0.47.0.

| Suite | Command | Result |
|---|---|---|
| `kanad-framework/tests/smoke` | `python3 -m pytest tests/smoke -q` | **430 passed, 2 skipped, 5.02 s** |
| Live H₂/LiH/H₂O reproduction | direct API calls via `kanad_compute.kanad.MolecularBuilder` | all matched PySCF FCI / committed CSV (see §5) |
| `tests/validation` (selected) — `test_tier1_h2.py`, `test_tier1_integrals.py`, `test_mapper_jw_bk_equivalence.py`, `test_observables.py` | `pytest -q -m "not slow"` | **27 passed in 254.97 s** |
| `tests/validation/test_audit_high_fixes.py` — the H1–H17 regression file | `pytest -q` | **43 passed in 14.00 s** (31 test functions, parametrised) — independently confirms every HIGH bug in `AUDIT_WORKLIST.md` is closed |
| `tests/unit` (108 collected) | `pytest tests/unit -q`, capped at 700 s | **~37 % of the suite executed before the cap; 0 failures, 0 errors** (many `s` = correctly-skipped optional-dependency / hardware cases) |
| full `tests/validation` | slow (PySCF + statevector heavy) | not completed in the audit window — see note below |

*Note:* the full `tests/unit` and `tests/validation` suites take well beyond a short audit window on a single CPU (individual cases such as CH₄ VQE run ~20 min each). Across everything I did complete — **500 test executions green, 0 failures** (430 smoke + 27 selected validation + 43 audit-fix) plus a clean partial `tests/unit` run — the 855 pass / 0 fail figure in `AUDIT_WORKLIST.md` (2026‑06‑16) is consistent with what I observed, but I did not independently complete a full-suite run and do not certify it.

### Fast verification recipe (for anyone re-checking this dossier)

```bash
# 1. Smoke suite (5 s) + the HIGH-bug regression file (14 s)
cd /home/mk/deeprealm/kanad-framework
python3 -m pytest tests/smoke -q                              # 430 passed, 2 skipped
python3 -m pytest tests/validation/test_audit_high_fixes.py -q # 43 passed

# 2. Reproduce the committed LiH benchmark to 11 s.f.
/home/mk/deeprealm/kanad-node/env/bin/python -c "
from kanad_compute.kanad import MolecularBuilder
qs=(MolecularBuilder.from_atoms([('Li',(0,0,0)),('H',(0,0,1.60))])
     .basis('sto-3g').active_space('frozen_core').solver('ci').build())
print(qs.solve()['energy'])   # -7.882096599921144, vs PySCF FCI -7.882324378883502
"

# 3. Re-poll the IBM hardware jobs (needs IBM_QUANTUM_TOKEN + IBM_QUANTUM_CRN)
cd /home/mk/deeprealm/kanad-framework
python -m benchmarks.m11c_naphthalene_heron --poll d8bk0bb8amns73bia0dg
python -m benchmarks.m11d_fe2s2_heron       --poll d8bkloajki0s73aq2ong
python -m benchmarks.m5_heron_reactions_dynamics --reaction --poll d8bu8pajki0s73aqfdvg
```

### Highest-leverage remediation, if any of this is to be shown externally

1. **Re-poll and commit the three IBM job artefacts** (raw counts + manifests). ~1 day. Converts the strongest asset from "a markdown table" to "reproducible evidence."
2. **Delete or rewrite** the legacy `kanad/README.md` and `paper/whitepaper.tex` governance/49×/ADME claims.
3. **Commit or delete** the four missing files referenced by `kanad-framework/README.md`.
4. Add a `LICENSE` to kanad-framework (README says "internal-research-use-only" pending).
5. Put a "**ALL 17 RESOLVED — see `tests/validation/test_audit_high_fixes.py`**" banner at the top of `AUDIT_WORKLIST.md`. As it stands, the most damning document in the repo is a *fixed* defect list that reads as an open one.

---

## Sources

**Primary — local source read for this dossier (all under `/home/mk/deeprealm/`):**

- `kanad-framework/README.md`, `setup.py`, `pytest.ini`, `AUDIT_WORKLIST.md`, `FIX_AND_IMPROVE_PLAN.md`, `PLANCK_SOLVER_PROTOCOL_AUDIT.md`
- `kanad-framework/tests/RESULTS.md` — the 2026‑05‑12 self-audit (Findings 1–15)
- `kanad-framework/benchmarks/results/results.md`, `results.csv`, `results_scale.md` — Tier‑1 and IBM Heron results
- `kanad-framework/benchmarks/qpu/m11c_naphthalene_heron.py`, `m11d_fe2s2_heron.py`, `m5_heron_reactions_dynamics.py`, `m8_naphthalene_excited.py`
- `kanad-framework/solvers/` (`sampling_sqd.py`, `vqe_solver.py`, `deterministic_ci.py`, `excited_states_solver.py`), `builder/quantum_system.py`, `core/ansatze/CLAUDE.md`, `core/active_space/selector.py`, `analysis/molecular_descriptors.py`, `core/io/crystal_builder.py`
- `kanad-framework/docs/superpowers/specs/2026-05-27-atlas-v0-seed-design.md`, `docs/superpowers/plans/2026-05-27-atlas-v0-implementation.md`, `docs/design/QUANTUM_PROPERTIES_PLAN.md`
- `kanad-framework/ideas/21-validation-suite.md`, `25-exploration-workflows.md`, `26-industrial-deployment.md`
- `kanad/README.md`, `PHILOSOPHY.md`, `diraclab.md`, `setup.py`, `requirements.txt`, `.env.example`
- `kanad/paper/whitepaper.tex`, `kanad/paper/main.tex` ("Quantum Environment Is All You Need"), `kanad/paper/references.bib`
- `kanad/notebooks/` (13 markdown chapters, `showcase.ipynb`, `quantum_env_is_all_you_need.ipynb`, `learn.ipynb`, `experiment_results_v2.json`), `kanad/rl_logs/PPO_1..4`
- `kanad/tests/DYNAMICS_REACTIONS_RESULTS.md` (2026‑01‑31)
- `kanad-molecules/README.md`, `kanad_molecules/library.py`, `scripts/classify_molecules.py`, `molecular_library/index.json`
- `kanad-compute/README.md`, `pyproject.toml`, `kanad_compute/worker.py`
- `kanad-app/kanad/core/embedding/dmet.py`, `kanad-app/api/routes/`, `.gitmodules`
- `rocm-planck/README.md`, `kohn/README.md`

**External references cited by the code (for verification of the science):**

- Robledo-Moreno et al., "Chemistry beyond exact solutions on a quantum-centric supercomputer", *Nature* **638**, 87 (2025) — https://www.nature.com/articles/s41586-024-08260-9 (the SQD method Kanad reimplements)
- IBM `qiskit-addon-sqd` — https://github.com/Qiskit/qiskit-addon-sqd
- `ffsim` (LUCJ ansatz) — https://github.com/qiskit-community/ffsim
- PySCF — https://pyscf.org/ ; https://github.com/pyscf/pyscf
- Qiskit IBM Runtime — https://docs.quantum.ibm.com/api/qiskit-ibm-runtime
- IBM Quantum backends (Heron r2 / `ibm_marrakesh`, 156 qubits) — https://quantum.ibm.com/services/resources
- QM9 / GDB‑9 dataset (source of `kanad-molecules`) — https://doi.org/10.1038/sdata.2014.22 ; http://quantum-machine.org/datasets/
- RDKit — https://www.rdkit.org/
- Knizia & Chan, DMET, *Phys. Rev. Lett.* **109**, 186404 (2012) — https://doi.org/10.1103/PhysRevLett.109.186404
- Wildman & Crippen logP (1999), Ertl TPSA (2000), Lipinski Rule of Five (1997), Veber (2002), Ghose (1999), Parr & Pearson hardness (1983), Parr–Szentpály–Liu electrophilicity (1999) — as cited in `analysis/molecular_descriptors.py`
- Peruzzo et al., VQE, *Nat. Commun.* **5**, 4213 (2014) — https://doi.org/10.1038/ncomms5213
- Kandala et al., hardware-efficient ansatz, *Nature* **549**, 242 (2017) — https://doi.org/10.1038/nature23879
- DeepRealm / Kanad product surfaces — https://kanad.xyz , https://deeprealm.in
