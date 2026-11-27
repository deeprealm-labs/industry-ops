# Asset audit — `kohn`, `oss-dft`, `rocm-planck`

**Auditor:** automated code audit, hands-on (files read, tests executed, binaries compiled, GitHub API queried).
**Audit date:** 2026-09-11. **Machine:** the founder's CachyOS workstation (`Linux 6.18.48-1-cachyos-lts`), Python 3.13.11, NumPy 1.26.4, SciPy 1.17.0, PySCF 2.12.0. **No GPU, no CUDA, no ROCm toolchain present on this box** (`nvidia-smi`, `nvcc`, `hipcc`, `rocminfo` all absent).
**Purpose:** decide which of these three are load-bearing engineering assets for a candidate-discovery + synthesis-recipe/protocol business, and which are experiments.

---

## 0. Executive verdict

| Asset | What it actually is | Maturity | Load-bearing for the pivot? |
|---|---|---|---|
| **`kohn`** | A from-scratch Gaussian-basis Hartree–Fock code (Python reference engine + a code-generated HIP/C++ ERI kernel engine), with a full OSS-project shell around it. **Zero DFT implemented.** | **Working prototype, verified correct at small scale.** 231 tests pass. Pre-alpha, unpublished, **0 git commits**. | **Partially.** The correctness harness, the codegen pattern and the provenance/oracle data model carry over. The physics engine itself does not, on its own, discover candidates. |
| **`oss-dft`** | A single file: `docs/roadmap.md`, 5,943 bytes — an **earlier snapshot of `kohn`'s roadmap** (Phase 0 only marked done). 116 diff lines from the live one. | **Abandoned stub / accidental directory.** One file, one day of existence (2026-09-08). | **No.** Delete or fold into `kohn`. Zero information not already in `kohn`. |
| **`rocm-planck`** | A GPU quantum-simulation co-processor: a validated HIP statevector core + a selected-CI (det-CI) diagonalizer, **benchmarked on real MI300X hardware**. 68 commits, real GitHub repo (private). | **The most mature of the three.** Real hardware results, real ops tooling, intellectually honest self-correcting benchmark log. Stalled ~2026-07-17. | **Indirectly.** The det-CI/SQD engine is chemistry-accuracy machinery, not a discovery engine. Its **operational discipline and cloud-GPU tooling are directly reusable**. |

**One-line answer:** `rocm-planck` is the only one of the three that has ever produced a number on real accelerator hardware. `kohn` is a competently-built, genuinely-validated but *very young* HF code that has never been published, never been committed to git, and has never run a benchmark. `oss-dft` is noise.

---

## 1. `kohn` — what it is

### 1.1 Identity and scale

Located at `/home/mk/deeprealm/kohn`. Self-described as *"GPU-native density functional theory and Hartree–Fock — built from scratch, built for agents."* Apache-2.0. Version string `0.0.1.dev0`.

| Measure | Value |
|---|---|
| Real files (excl. `.git`, caches) | **104** |
| Hand-written source (Python + C++/HIP/headers, excl. generated) | **4,047 lines** |
| Machine-generated ERI source (checked in) | **1,650 lines** |
| Documentation + governance Markdown (excl. `CLAUDE.md`) | **1,299 lines** |
| Bundled basis-set JSON (Basis Set Exchange, CC-BY-4.0) | **16,333 lines / 7 basis sets** |
| Tests | **237 collected; 231 pass, 7 skip, 133 s wall** (my run) |
| Git commits | **0** — repo initialised, everything untracked, no remote |
| Activity window | **2026-09-07 → 2026-09-10** (4 days) |
| `github.com/deeprealm/kohn` (README, pyproject, CITATION.cff, REUSE.toml all point here) | **404 — does not exist.** The `DeepRealm` GitHub org exists (id 36658517, created 2018) with **0 public repos** |

### 1.2 What it verifiably computes — I ran it

Stack: pure-NumPy/SciPy reference engine (`python/kohn/reference/`) + a portable HIP/C++ engine (`src/kohn/`) exposed via pybind11 as `kohn._core`, with `codegen/` emitting the kernels.

Verified by execution on this machine:

| Check | My measured result |
|---|---|
| Full test suite (`pytest tests`) | **231 passed, 7 skipped, 133.6 s** |
| H₂O / cc-pVDZ RHF total energy | `-76.02676567313033` Ha — **exactly the README's advertised `-76.026765673`** |
| Same energy vs an independent PySCF 2.12 run | **Δ = 1.3e-11 Ha** |
| Generated kernels regenerated from `codegen/` and byte-diffed against the checked-in artefacts | **IDENTICAL** — the determinism claim holds |
| `tests/native` (compiles the generated HIP kernels as host C++ with `g++ -O2 -std=c++17` and checks them against the Python oracle) | **Ran and passed here, with no GPU.** This is the single smartest thing in the repo |

The physics implemented is real and non-trivial: McMurchie–Davidson Hermite `E` coefficients and Hermite Coulomb `R` tables; a numerically-stable Boys function (Taylor series below T=1 to avoid the `1 − gammaincc` cancellation, downward recursion above); overlap / kinetic / nuclear-attraction / two-electron integrals with 8-fold permutational symmetry; Cartesian→real-spherical-harmonic transformation matching libcint for l = 0–4; general-contraction handling (cc-pVXZ); the Pople fused-SP-shell quirk; libcint's `CINTcommon_fac_sp` normalisation; RHF with Löwdin symmetric orthogonalisation, canonical linear-dependency dropping, and Pulay DIIS.

The test methodology is unusually rigorous and worth stealing: `python/kohn/testing.py::pyscf_basis` feeds PySCF **kohn's own exponents and coefficients**, so a comparison tests *mathematics*, not basis-file precision. Their stated reason — PySCF's bundled basis files carry fewer significant figures, so a naive comparison "bottoms out around 1e-6, which is enough room to hide a real bug" — is correct, and I confirmed the effect: comparing against PySCF's *own* STO-3G data gives Δ = 2.4e-08, versus 1.3e-11 for cc-pVDZ where the data agree.

### 1.3 What it does **not** do

- **There is no DFT.** `python/kohn/xc/__init__.py` is a 6-line docstring stub saying "Not implemented yet." The name, the README headline and the CITATION.cff abstract all say "density functional theory." **The repository contains zero exchange-correlation functionals, zero Becke grids, zero Lebedev quadrature.** This is the single largest claim/reality gap in the tree.
- No gradients/forces, no geometry optimisation, no UHF/UKS (no open shell → no radicals), no ECPs (→ **no transition metals**), no periodic boundary conditions (→ **no solid-state materials**), no MP2/CCSD, no density fitting.
- `kohn.oracle`, `kohn.agent` (MCP server), `kohn.export` are all 6–8 line "Not implemented yet" stubs. The entire "built for agents" layer — the batch queue, dedup, dataset writers, active-learning hooks — **does not exist in code**. What exists is a good *data model* for it (`result.py`, 104 lines: `SCFResult` + `Provenance` carrying method/basis/backend/precision/convergence-history/wall-time/hostname/notes, `to_dict()` JSON-safe).

### 1.4 Performance story: there is none

`benchmarks/` and `docs/benchmarks/` each contain **exactly one file: an empty `.gitkeep`.** No benchmark has ever been run. The docs are honest about this ("No performance claim. The 4070 is a correctness box").

I measured the reference engine myself against PySCF on identical molecules:

| Case | AOs | kohn (pure Python) | PySCF | kohn is slower by | ΔE |
|---|---:|---:|---:|---:|---:|
| H₂O / STO-3G | 7 | 0.82 s | 0.63 s | 1× | 2.4e-08 |
| H₂O / 6-31G | 13 | 3.17 s | 0.58 s | 5× | 7.0e-09 |
| H₂O / cc-pVDZ | 24 | 27.6 s | 0.45 s | **61×** | 1.3e-11 |
| CH₄ / cc-pVDZ | 34 | 77.2 s | 0.99 s | **78×** | 6.1e-12 |

The gap widens as O(N⁴) work moves into Python loops. **Practical consequence: today, on this hardware, `kohn` cannot label a dataset at any useful rate.** 34 basis functions costs 77 seconds; the "10,000-geometry labelled dataset" gate (Phase 6) would take months. The GPU path that would fix this is s/p-only, so it cannot even run cc-pVDZ (which has d functions) — `native.py`/the engine raise a clear error instead of silently mis-handling it, which is the right behaviour but is still a hard blocker.

### 1.5 The code generator — real, and I found its wall

`codegen/kohn_codegen/` (606 lines of Python) emits one fully-unrolled McMurchie–Davidson kernel per angular-momentum quartet class. This is the genuinely interesting engineering idea in the repo: contributors (human or AI) fix one generator instead of 55 near-identical kernels.

I ran the generator at each angular momentum to measure the scaling the docs only describe qualitatively:

| `--lmax` | Shells | Quartet classes | Generated source | On-disk size |
|---:|---|---:|---:|---:|
| 1 (committed) | s, p | 6 | **1,605 lines** | 60 KB |
| 2 | + d | 21 | **104,117 lines** | **9.6 MB** |
| 3 | + f | 55 | **4,394,546 lines** | **416 MB** |

That is a ~2,700× blow-up from the shipped scope to the f-shell scope the roadmap targets. 4.4 million lines of straight-line fp64 C++ is not a build; it is a compiler denial-of-service. ADR 0005 ("one thread per shell quartet, for now") correctly identifies the register pressure — `(dd|dd)` needs 1,296 accumulators per thread — and is marked *"accepted, with a known expiry."* **The honest read: the codegen approach as implemented has a hard ceiling at p-shells and needs a different work decomposition (a wavefront per quartet, lanes over components) before d/f are reachable.** That is a research task, not a scheduling task.

### 1.6 GPU status — real code, unverifiable here

`src/kohn/` contains 2,530 lines of C++/HIP: `engine_host.cpp` (shell-pair construction, Schwarz bounds, class bucketing, a single-threaded CPU path running the *same* generated kernels), `engine_device.hip`, `engine_nogpu.cpp` (a graceful stand-in that throws an explanatory error), `boys.hpp`, `scatter.hpp` (dense-tensor scatter writes all 8 permutations; the J/K scatter de-duplicates at shell-tuple level), a HIP→CUDA compat shim, and pybind11 bindings. CMake targets `gfx942` (MI300X) on AMD and `sm_89` (RTX 4070) on NVIDIA.

The claimed Phase-1 gate — GPU RHF within **1.8e-11 Ha** of the reference, ERI tensor to 2.8e-15 — was measured on `ssh planck`, a separate RTX 4070 box. **I could not reproduce it: no compiled `_core.so` exists anywhere on this filesystem, and no GPU toolchain is installed.** The 1 GPU-marked test skipped with `native extension unavailable`. The claim is plausible (the same kernels demonstrably pass the g++-compiled host check here) but is **not independently verified by this audit**.

### 1.7 OSS / governance / licensing posture — strong on paper, unshipped

Present and genuinely well-written: Apache-2.0 `LICENSE` (11,358 bytes, full text), `NOTICE` with proper Basis Set Exchange CC-BY-4.0 attribution and the Pritchard 2019 / Feller 1996 citations, `CITATION.cff`, `GOVERNANCE.md` (explicit BDFL, explicit path to a TSC at "three or more sustained independent contributors", explicit DeepRealm conflict-of-interest disclosure), `MAINTAINERS.md`, `CODE_OF_CONDUCT.md` (Contributor Covenant 2.1), `SECURITY.md`, `CONTRIBUTING.md` (DCO not CLA), `REUSE.toml` (REUSE 3.2), `.pre-commit-config.yaml`, 5 ADRs, 4 GitHub Actions workflows (CI, CodeQL, Scorecard, release with PyPI Trusted Publishing + PEP 740 attestations + SLSA provenance), Dependabot, issue/PR templates. `docs/oss-certification.md` is a careful, self-aware ledger of which credentials are earned versus deferred, with the correct reasoning: *"A badge asserting quality on a pre-alpha library with no GPU code is not a credential, it is decoration."*

**But none of it has ever executed.** Concrete defects I verified:

1. **Zero git commits.** `git log` → `fatal: your current branch 'main' does not have any commits yet`. Every file is untracked. No remote. So: no CI has ever run, no Scorecard, no CodeQL, no DCO sign-off, no branch protection. The entire OSS apparatus is untested configuration.
2. **CI job `generated-kernels-are-current` is broken.** Its first step runs `python -m kohn_codegen.generate` **without** `PYTHONPATH: codegen` (the `env:` block is attached only to the *second* step), and `codegen/` is not installed by `pip install -e .` (hatchling packages only `python/kohn`). I reproduced it: `ModuleNotFoundError: No module named 'kohn_codegen'`. That job would fail on the first push.
3. **REUSE compliance would fail.** 12 files carry no SPDX header and are not covered by `REUSE.toml` annotations: `CLAUDE.md`, `CODE_OF_CONDUCT.md`, `LICENSE`, `.github/dependabot.yml`, `.github/PULL_REQUEST_TEMPLATE.md`, both issue templates, and others.
4. **`CLAUDE.md` is corrupted.** 8,310,563 bytes / 111,813 lines containing only **108 unique lines** — one ~10-line paragraph about CUDA separable compilation and J/K scatter de-duplication, repeated **10,147 times**. This is an agent write-loop artefact. It also exceeds the repo's own `check-added-large-files --maxkb=2048` pre-commit limit, so `git add` would be rejected. It is 84% of the repository by bytes.
5. **`pyproject.toml` maintainer email is `rohit.jain@formantai.com`**, not `mk@deeprealm.in`. If published as-is this misattributes the project.
6. **Stale self-contradiction:** `CHANGELOG.md` documents the Phase-1 GPU kernels in detail and then, four lines later under "Notes", states *"No GPU code exists yet."* `CMakeLists.txt`'s header comment likewise says *"Status: scaffold… the Python package is pure Python and needs no build."*

None of these is hard to fix (a day of work), but collectively they mean **`kohn` is not an open-source project; it is an open-source project's costume.**

---

## 2. `oss-dft` — nothing to see

`/home/mk/deeprealm/oss-dft` contains exactly one file: `docs/roadmap.md`, 5,943 bytes, mtime 2026-09-08 12:34. No git repo, no code, no tests, 16 KB total.

I diffed it against `kohn/docs/roadmap.md`: **116 changed lines, same document.** The `oss-dft` copy is an earlier state — Phase 0 marked done, Phase 0.5 and Phase 1 still unchecked, `nanobind` named as the binding library (the live one says `pybind11`), no SPDX header, one broken Markdown link. It is a snapshot taken mid-flight, almost certainly a working-title directory abandoned when the project was renamed `kohn`.

**Verdict: delete it.** It contains zero information not present in `kohn`, and its existence creates a false impression of a second DFT effort.

---

## 3. `rocm-planck` — the real engineering asset

### 3.1 Identity and scale

`/home/mk/deeprealm/rocm-planck`. Python package `planck`, C++/HIP cores `hipStateVec` and `hipDetCI`.

| Measure | Value |
|---|---|
| Real files | **84** |
| Code (Python + C++/HIP) | **3,990 lines** |
| Shell ops scripts | **649 lines** |
| Documentation | **3,649 lines** across 14 Markdown files |
| Tests | 19 test files, ~1,307 lines |
| Git | **68 commits**, 2026-06-10 → 2026-07-05, author `mk0dz` |
| Remote | `github.com/deeprealm-labs/rocm-planck` — **exists but is PRIVATE**, 0 stars, 0 forks, created 2026-06-15, last push 2026-07-08, license "Other" |
| Last local file activity | 2026-07-17 (`scripts/phase1/provision_atomint.sh`, uncommitted); `det_ci.hip` has 12 uncommitted added lines |
| License | **Not actually licensed.** `LICENSE` reads *"Intended license: Apache License 2.0 … This is a placeholder … Until then, all rights reserved by the authors."* |

### 3.2 What is verified on real hardware

This is the crucial difference from `kohn`. `docs/benchmarks/results.md` (184 lines) records sessions on an **AMD Instinct MI300X VF, gfx942, ROCm 7.2.0, 192 GB HBM, DigitalOcean AMD Developer Cloud, region atl1**:

| Result | Value | Date |
|---|---|---|
| Max statevector, complex128 (fp64) | **33 qubits / 137.4 GB**, 68.7 ms per 1q gate, **~4.00 TB/s effective** (~75% of ~5.3 TB/s HBM3 peak) | 2026-06-12 |
| Max statevector, complex64 | **34 qubits / 137.4 GB** | 2026-06-12 |
| Bandwidth plateau | flat from n≈27 upward — the textbook memory-bound signature | 2026-06-12 |
| Correctness on hardware | full suite green on gfx942 (30 → 56 → 86 → 98 tests across sessions); complex128 bit-identical to CPU, complex64 to ~1e-5 | 2026-06-12 |
| General-circuit speedup vs Qiskit CPU statevector (RY+CX, depth 4n, identical to 1e-10) | 18q: **126×** · 20q: **131×** · 22q: **202×** · 24q: **462×** · 26q: **572×**; crossover ≈16 qubits | 2026-06-12 |
| Graceful OOM at n=34 fp64 (275 GB) | `RuntimeError: out of memory` — the abort→exception fix working on hardware | 2026-06-12 |

**The benchmark log is unusually honest, and that is itself an asset.** It contains an explicit retraction: an earlier draft claimed "27×/18×" VQE speedups; the file now says those were *artifacts* of the CPU baseline silently falling back to parameter-shift gradients, and reports the corrected, humbling numbers (H₂/6-31g: **0.7× — slower**; LiH/STO-3G: **0.7× — slower**), with a diagnosis (per-gate kernel-launch latency ~10–80 µs + Python orchestration dominates a 64 KB state) and a reprioritised roadmap. It also lists five named weaknesses found by deliberately stressing the code, including an allocator that does not recover from a failed over-allocation. **An engineering organisation that retracts its own headline numbers in writing is a rare and valuable thing.**

### 3.3 What I reproduced myself

The compiled `planck._core` is absent here, so all 10 statevector test modules fail to import. But the **det-CI CPU reference runs**, and I validated it independently against PySCF full CI:

| System | Orbitals | Determinants | `planck.det_ci` | PySCF FCI | Δ |
|---|---:|---:|---:|---:|---:|
| H₂ / STO-3G | 2 | 4 | −1.1372838345 | −1.1372838345 | **2.2e-16** |
| LiH / STO-3G | 6 | 225 | −7.8823243789 | −7.8823243789 | **2.7e-15** |

So the Slater–Condon bit-level engine (`python/planck/_det_ci_cpu.py`) is **correct to machine precision**, and it is genuinely framework-free (numpy + scipy only). `src/hipstatevec/kernels/det_ci.hip` (626 lines) is the GPU counterpart: dense CI Hamiltonian build (one thread per matrix element) + hipSOLVER eigensolve, plus CSR nnz-count / fill / SpMV kernels, plus a hand-rolled **256-bit determinant type** (`u256` with operators, popcount, msb) so active spaces up to **128 spatial orbitals / 256 spin-orbitals** fit — sized explicitly for FeMoco (76 orbitals / 152 qubits) and the Photosystem-II oxygen-evolving complex.

### 3.4 The pivot already recorded here

`docs/superpowers/specs/2026-06-21-rocm-planck-hybrid-pivot-design.md` documents a *previous* pivot, dated 2026-06-21, and its reasoning is a good model for the current one. Summary: the original "MI300X is the best statevector device" thesis died because **AMD themselves shipped it** — AMD + Qibo/Qibojit reached 34 qubits on MI300X and 35 on MI355X (data measured May 2026), and AMD + BlueQubit independently did 34 on MI300X. The qubit count is *arithmetic* (192 GB → 137 GB usable → 34q fp32 / 33q fp64 — the same for everyone), statevector is bandwidth-bound so all optimised implementations converge on the HBM ceiling, and MI300X is not even the bandwidth leader (B200 at 7.7 TB/s vs 5.3). The stated partner bar — attributed in the doc to AMD's Daniel Wang — was *"surpass benchmark numbers OR demonstrate true novelty,"* and statevector cleared neither.

The replacement thesis: det-CI is **sparse matvec + heavy fp64**, where MI300X leads (~163 TFLOPS fp64 matrix / ~81.7 vector vs H100 ~34), and 192 GB holds the sparse Hamiltonian plus Krylov vectors for 50+ qubit-equivalent active spaces. The algorithmic prototype is claimed validated to **56 qubits / ~1.4M determinants** in the private `kanad-compute` stack; I confirmed that `kanad-compute/kanad_compute/kanad/solvers/deterministic_ci.py` and `sampling_sqd.py` exist and that its benchmark results file references `ibm_marrakesh` (IBM Heron r2, 156 qubits) and a (20,20) space with ≈34.1 billion FCI determinants — but validating those numbers was outside this audit's scope.

**Status: stalled.** Phase A (det-CI core) is marked "active" but the last commit is 2026-07-05 and the last file touch 2026-07-17 — roughly **two months idle** as of this audit. Phase C is hard-blocked: the DigitalOcean account is provisioned for a single MI300X (`gpu-mi300x1-192gb`) but not the 8× node, which returns "exceed your droplet limit" even at zero droplets.

### 3.5 The under-rated asset: `scripts/phase1/`

649 lines of shell that are, for the pivot, arguably worth more than the kernels:

- `lib.sh` — DigitalOcean API wrapper, no `jq` dependency, resilient to transient failures, reads a gitignored `.env`.
- **`grab.sh` / `grab8.sh`** — a polling loop that retries the **credit-covered `-devcloud` SKU only** until DigitalOcean has capacity, grabs the first one, records its id, and exits. *"Beats manual console-racing for contended MI300X capacity."* This encodes hard-won knowledge (a missing `vpc_uuid` in the payload was why earlier grabs failed).
- `do_create.sh` / `do_destroy.sh` / `do_list.sh` — with the comment *"Cost discipline: these exist so a paid session is spin-up → run → DESTROY. Never leave an instance running. `do_destroy.sh` is the most important script here."*
- `check_rocm_compile.sh` — a compile-only gfx942 gate that must pass locally, for free, **before any instance is launched**.
- `remote_session.sh` / `run_session.sh` / `remote_adapter_validate.sh` — scripted remote sessions so a paid hour is never spent typing.

Security hygiene checks out: `.env` holds a live DigitalOcean personal access token, it is correctly gitignored (`.gitignore:49`), and only `.env.example` is tracked. **Do rotate that token anyway — it has sat in a plaintext file since 2026-06-29.**

The governing discipline, stated in both repos, is: **"Develop free, benchmark paid."** Write and correctness-test on free/cheap NVIDIA hardware via portable HIP; spend paid MI300X hours only on validated, unchanged source. That principle is directly transplantable to any wet-lab or pilot-plant work, where the paid resource is a reactor, an HPLC or a chemist's week rather than a GPU hour.

---

## 4. Relevance to the new direction (candidates → recipes/protocols)

### 4.1 What genuinely carries over

1. **The correctness-gate culture, made executable.** *"No number enters this codebase without being validated against a reference."* Both repos implement this literally: a deliberately-slow, obviously-correct oracle (`kohn/python/kohn/reference/`, `planck/_det_ci_cpu.py`) that the fast path is diffed against to machine precision, in CI, with no GPU required. **For recipe/protocol generation this is the whole problem restated:** a generated synthesis route needs an oracle (literature precedent, thermodynamic feasibility, a reaction-prediction model) it is checked against before it is handed to a human who will buy reagents.
2. **The provenance-first result object.** `kohn/python/kohn/result.py` — every computed number ships with method, basis, backend, precision, convergence history, wall time, hostname, timestamp, and free-text notes, and **failure is a value, not an exception** (`converged: false` plus a reason, because active-learning loops need the failures). Port this shape verbatim to candidate records and protocol records. It is the difference between a dataset you can filter by label quality and a pile of numbers.
3. **Deterministic code generation with a CI byte-diff.** The pattern — generate artefacts, check them in, have CI regenerate and fail on any difference — is exactly right for **generating protocol documents, batch records and recipe variants** from a structured source. I verified the determinism holds. Reuse the pattern; the ERI-specific parts are irrelevant.
4. **Portability-and-cost discipline plus the cloud-GPU tooling.** `scripts/phase1/` is a working, battle-tested pattern for grabbing scarce, credit-covered accelerator capacity and destroying it promptly. Any pipeline doing large-scale screening (ML potentials, docking, DFT sweeps) will need this on day one.
5. **The `(h1, eri) → det-CI/SQD` interface.** `kohn`'s `docs/architecture.md` §7 defines a clean handoff — molecule → HF/DFT → integrals + active space → correlated solver. That boundary is the right seam between "propose a candidate" and "compute its properties accurately," and both halves partly exist.
6. **A demonstrated ability to kill a thesis in writing.** The 2026-06-21 pivot spec and the retracted VQE numbers show the team can distinguish *"we built something"* from *"we built something that wins."* That judgement is the scarcest input to a discovery business.

### 4.2 What does **not** carry over

- **`kohn` is not a materials code and cannot become one soon.** No periodic boundary conditions (its own open question #4 concedes PBC is "close to a second code"), no ECPs → **no transition metals**, no open shell → **no radicals or most catalysis**, no DFT at all. Every one of those is on the critical path for real materials and chemicals discovery. The realistic distance from here to a usable materials engine is measured in years of specialist work, against PySCF, GPU4PySCF, VASP, Quantum ESPRESSO, CP2K, ORCA and FHI-aims — all of which already do this, several of them free.
- **The GPU codegen has a measured hard ceiling at p-shells** (§1.5). Nothing chemically interesting is s/p-only.
- **The "sell the engine" framing.** Both repos are shaped for ecosystem/partner credibility (AMD, ROCm, JOSS, OpenSSF, conda-forge). Under the new strategy that packaging is overhead, not asset. Keep the discipline; drop the badges.
- **`oss-dft`** — nothing.

### 4.3 Recommendation

- **`kohn`:** *keep as an internal validated component, do not publish, do not invest further in the GPU path.* Immediately: fix `CLAUDE.md` (it is a corrupted 8.3 MB loop artefact), fix the maintainer email, make the first git commit, and either fix the CI/REUSE defects or strip the OSS apparatus. Then treat it as a *reference implementation and teaching asset* — and for any real chemistry, call PySCF/GPU4PySCF/ORCA, which are mature, free and 60–80× faster today.
- **`rocm-planck`:** *the det-CI/SQD engine and the ops tooling are worth keeping and finishing*, but only if accurate correlated energies for specific hard candidates (metalloenzyme active sites, catalysts) are actually on the product roadmap. Otherwise archive the kernels and **harvest `scripts/phase1/` and `docs/benchmarks/results.md` immediately** — those are the transferable artefacts. Decide the license (it is currently "all rights reserved") and rotate the DigitalOcean token.
- **`oss-dft`:** delete.

---

## 5. Claim-vs-evidence ledger

| Claim (source) | Evidence found | Verdict |
|---|---|---|
| "GPU-native **density functional theory** and Hartree–Fock" (kohn README, CITATION.cff) | `xc/` is a 6-line stub. Zero functionals, zero grids | **False as stated.** It is a Hartree–Fock code |
| "231/237 tests pass, machine precision vs PySCF" | Ran it: 231 passed, 7 skipped, 133 s | **True** |
| "H₂O cc-pVDZ = −76.026765673 Ha" | Reproduced exactly; Δ vs PySCF = 1.3e-11 | **True** |
| "The generator is byte-for-byte deterministic" | Regenerated and diffed: identical | **True** |
| "Generating through (ff\|ff) is 55 classes and a large build" | Measured: 55 classes, **4,394,546 lines / 416 MB** | **True but severely understated** |
| "GPU RHF matches the reference to 1.8e-11 Ha" (kohn README/roadmap) | No compiled extension, no GPU on this box; measured on a separate RTX 4070 box | **Unverified.** Plausible — the same kernels pass the g++ host check here |
| "kohn is built and maintained largely by AI agents" | `CLAUDE.md` is 111,813 lines with 108 unique — an agent write-loop artefact | **True, with visible failure modes** |
| OSS credentials: REUSE-compliant, CI-enforced, Scorecard, CodeQL | Zero commits, no remote, `deeprealm/kohn` 404s, one CI job would fail, 12 files fail REUSE | **Configured, never executed** |
| "33 qubits / 137 GB / ~4.0 TB/s on MI300X" (rocm-planck) | Recorded with hardware, date, region, ROCm version, method | **Credible; not re-runnable here** |
| "planck 126–572× faster than Qiskit CPU for n ≥ 18" | Table with matching-to-1e-10 caveat and a stated ~16q crossover | **Credible and appropriately caveated** |
| "kanad VQE 12–27× speedup" (earlier drafts) | **Retracted in-repo**; corrected to 0.7× (slower) at chemistry scale | **Correctly withdrawn by the authors** |
| "det-CI validated to 56 qubits / ~1.4M determinants" | Traces to private `kanad-compute`; solver files exist; numbers not audited | **Out of scope — unverified here** |
| "developed in the open toward a deeper AMD/ROCm partnership" (rocm-planck README) | GitHub repo is **private**, 0 stars, license placeholder | **Aspirational, not current fact** |

---

## Sources

**Primary (this filesystem, read and executed 2026-09-11):**
- `/home/mk/deeprealm/kohn/` — README.md, CHANGELOG.md, CMakeLists.txt, pyproject.toml, CITATION.cff, GOVERNANCE.md, MAINTAINERS.md, NOTICE, REUSE.toml, SECURITY.md, CONTRIBUTING.md, CODE_OF_CONDUCT.md, .pre-commit-config.yaml, .github/workflows/ci.yml, docs/architecture.md, docs/roadmap.md, docs/oss-certification.md, docs/adr/0001–0005, codegen/kohn_codegen/{classes,emit_eri,generate}.py, python/kohn/{__init__,native,result,testing}.py, python/kohn/gto/{basis,molecule,spherical}.py, python/kohn/reference/{md,integrals}.py, python/kohn/scf/{rhf,diis}.py, src/kohn/{eri,include,bindings,compat}/, tests/{unit,validation,native,gpu}/, scripts/phase1_gate.py, examples/
- `/home/mk/deeprealm/oss-dft/docs/roadmap.md`
- `/home/mk/deeprealm/rocm-planck/` — README.md, CLAUDE.md, LICENSE, docs/architecture.md, docs/roadmap.md, docs/benchmarks/results.md, docs/benchmarks/phase1-handoff.md, docs/superpowers/specs/2026-06-21-rocm-planck-hybrid-pivot-design.md, python/planck/{det_ci,_det_ci_cpu,statevector,circuit}.py, src/hipstatevec/kernels/det_ci.hip, scripts/phase1/*, tests/
- `/home/mk/deeprealm/kanad-compute/kanad_compute/kanad/solvers/{deterministic_ci,sampling_sqd}.py` and `benchmarks/results/results_scale.md` (existence check only)

**Commands whose output is quoted above:** `pytest tests -q` (both repos), `python -m kohn_codegen.generate --lmax {1,2,3}`, `diff -r`, `git log/status/remote`, `ruff check`/`ruff format --check`, direct PySCF 2.12.0 cross-runs, `gh repo view` / `gh api /orgs/deeprealm`, `find -printf '%T'`, `wc -l`, `du -sh`.

**External (verified during this audit):**
- https://github.com/deeprealm/kohn — HTTP 404 (does not exist), checked 2026-09-11
- https://github.com/deeprealm-labs/rocm-planck — exists, **private**, 0 stars, created 2026-06-15, last push 2026-07-08 (via authenticated `gh` API as user `mk0dz`)
- https://api.github.com/orgs/deeprealm — org `DeepRealm` exists (id 36658517, created 2018-02-20), **0 public repos**

**External (cited by the repos, not independently re-verified in this audit — treat as claims):**
- https://www.basissetexchange.org — bundled basis-set data, CC-BY-4.0; Pritchard, Altarawy, Didier, Gibson & Windus, *J. Chem. Inf. Model.* **2019**, 59, 4814–4820, doi:10.1021/acs.jcim.9b00725; Feller, *J. Comput. Chem.* **1996**, 17, 1571–1586
- https://pyscf.org — PySCF (Apache-2.0), the correctness oracle for both repos; version 2.12.0 used here
- https://github.com/pyscf/gpu4pyscf — GPU4PySCF, the retrofitted GPU acceleration `kohn` positions against
- https://www.faccts.de/orca/ — ORCA, the CPU incumbent `kohn` positions against
- https://www.tddft.org/programs/libxc/ — libxc (LGPL-3.0), deliberately avoided per ADR 0003
- https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html — MI300X specs quoted by both repos (~81.7 TFLOPS fp64 vector / ~163 matrix, 192 GB HBM3, ~5.3 TB/s)
- AMD + Qibo/Qibojit single-GPU statevector article (data measured May 2026), 34 qubits on MI300X / 35 on MI355X; AMD + BlueQubit, 34 qubits on MI300X — cited in `rocm-planck/docs/superpowers/specs/2026-06-21-rocm-planck-hybrid-pivot-design.md` §1
- https://www.digitalocean.com/products/gpu-droplets — the AMD Developer Cloud path used for MI300X sessions (`gpu-mi300x1-192gb`, region atl1); **the credit-covered `-devcloud` SKU pricing was not verified in this audit**
- https://bestpractices.dev, https://securityscorecards.dev, https://zenodo.org, https://joss.theoj.org, https://reuse.software — the certification programmes `docs/oss-certification.md` targets
