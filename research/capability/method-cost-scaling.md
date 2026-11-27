# The Cost Law of Every Method in the Stack

**DeepRealm Labs — capability axis 1 of 4 (COMPUTE).**
Compiled 2026-09-11. Currency date 2026-09-11; **USD/INR = 95.51** (open.er-api.com, last update Fri 11 Sep 2026 00:02:31 UTC).
Companion to `research/assets/kanad-core.md`, `research/assets/kohn-dft.md`, `research/synthesis/02-pipeline-architecture.md`.

**What this file is for.** Every question of the form *"can DeepRealm explore configuration X to accuracy Y?"* reduces to
*"what does method M cost at size S, and can we pay it?"* This file is the cost side of that equation: formal scaling,
real prefactors, **measured** wall-clock on **named** hardware, and memory/disk footprints. The master table at the end
(§12) is the lookup table the four-budget calculus is built on.

**Reading rules used throughout.**
- Formal scaling is written as an explicit formula with the prefactor discussed, never bare big-O.
- Every wall-clock number names its hardware and its source. Measured ≠ theoretical; they are labelled.
- `N_bf` = number of contracted basis functions. `N_occ`, `N_virt` = occupied / virtual orbitals. `n_at` = atoms.
- For active-space methods the size parameters are **(n electrons, o spatial orbitals)**, written CAS(n,o).
- `[UNVERIFIED]` marks any number I could not trace to a primary source.

---

## 0. The three hardware reference points

Everything below is quoted against one of three machines. Do not mix them.

| Ref | Machine | Where it comes from |
|---|---|---|
| **L** (laptop) | Intel Core i7-1360P, 12C/16T, 5.0 GHz max, 15 GiB RAM, Iris Xe iGPU, no discrete GPU, Linux 6.18, PySCF 2.12.0 / NumPy 1.26.4 / system BLAS 3.12.0 | **Mukul's actual dev box**, probed 2026-09-11 |
| **C64** (CPU node) | 32–64 x86 cores, 128–512 GB RAM. Literature baselines: 2× Xeon Gold 6142 @2.6 GHz (32c, 192 GB); Xeon E5-2697v4 Broadwell 32c/128 GB; AWS `r7i.8xlarge` 32 vCPU/256 GiB @ **$2.117/hr** | PySCF paper; GFN benchmark paper; GPU4PySCF paper |
| **G1** (one GPU) | NVIDIA A100-80GB (literature standard) / AMD MI300X 192 GB HBM3 (DeepRealm's actual paid target, via DigitalOcean droplet 577425130, ROCm 7.2.0, gfx942) | GPU4PySCF paper; `rocm-planck/docs/benchmarks/results.md` |

### 0.1 Price of a compute-hour, 2026-09-11

| Provider | GPU | USD/GPU-hr | INR/GPU-hr | Note |
|---|---|---|---|---|
| RunPod (community) | RTX 4090 24 GB | 0.34 | 32.5 | cheapest fp32 dev box; fp64 ≈ 1/64 of fp32 on GeForce |
| RunPod (community) | L40S 48 GB | 0.79 | 75.5 | |
| RunPod (community) | A100 SXM 80 GB | 1.39 | 132.8 | secure $1.59 |
| RunPod (community) | H100 SXM 80 GB | 2.69 | 256.9 | secure $3.49 |
| RunPod (community) | H200 141 GB | 3.59 | 342.9 | |
| RunPod (community) | B200 | 5.98 | 571.2 | |
| DigitalOcean | **MI300X 192 GB** | **2.59** | **247.4** | 8-GPU node $20.72/hr |
| DigitalOcean | MI325X 256 GB | 3.80 | 363.0 | |
| DigitalOcean | MI355X (spot) | 4.50 | 429.8 | |
| DigitalOcean | H100 / H200 | 4.41 / 4.47 | 421.2 / 426.9 | |
| Lambda | A100 SXM 80 GB | 2.79 | 266.5 | |
| Lambda | H100 SXM | 3.99–4.29 | 381–410 | |
| **E2E Networks (India)** | H100 | 3.77 | 360.1 | INR-billed, Indian entity, GST-inclusive path |
| **E2E Networks (India)** | A100 80 GB | 2.10 | 200.6 | |
| **E2E Networks (India)** | L40S | 1.20 | 114.6 | |
| **E2E Networks (India)** | L4 | 0.57 | 54.4 | $357.70/month |
| **E2E Networks (India)** | CPU C3 series | 0.049 /hr | 4.7 | **cheapest legitimate CPU-hour available to an Indian entity** |
| AWS (2024 quote in GPU4PySCF paper) | p4de.24xlarge, 8×A100-80G | 40.966 /node-hr | 3,912 | = $5.12/GPU-hr |
| **IBM Quantum** | Heron QPU, pay-as-you-go | **$96 / minute = $5,760 / hour** | ₹550,157/hr | Open plan: 10 min/month free. Flex $72/min (≥400 min/yr = $28,800/yr). Premium $48/min (≥5,200 min/yr = $249,600/yr). |

**The single most important price fact in this document: one hour of IBM Heron costs the same as 2,224 hours of a DigitalOcean MI300X.**
A quantum-hour is ~2,200 classical-GPU-hours. Any SQD workflow must be designed around that ratio (§9).

---

## 1. Semi-empirical: GFN-FF, GFN0/1/2-xTB, PM6/PM7

**Formula.** GFN*n*-xTB solves a tight-binding secular problem in a minimal valence basis: ~1 basis function per H,
4 per second-row atom (s + 3p), 9 for d-block. So `N_bf ≈ 3.5 × n_at` for organics — roughly **3× smaller than STO-3G**
and **no two-electron integrals at all**. Cost is dominated by the diagonalisation:

```
t_xTB(n_at)  ≈  n_SCC · c3 · (3.5 n_at)^3      with n_SCC ≈ 10–30 SCC cycles
t_GFN-FF     ≈  c2 · n_at^2                     (no SCF at all; pure force field)
```
Scaling stated by the benchmark paper: **electronic GFN methods O(N³), GFN-FF O(N²)** (arXiv:2505.09606).

**MEASURED (C64: 2× Xeon Gold 6142 @2.6 GHz, 8 cores/task, 20 GB/core) — full geometry optimisation, not single point:**

| Method | QM9 set (~15–25 atoms) | CEP set (~100+ atoms) | growth factor |
|---|---|---|---|
| GFN-FF | **14.85 s** | **56.28 s** | 3.8× |
| GFN0-xTB | 40.97 s | 302.21 s | 7.4× |
| **GFN2-xTB** | **130.93 s** | **1,358.46 s** | 10.4× |
| GFN1-xTB | 168.13 s | 1,608.87 s | 9.6× |
| BP86/def2-SVP DFT | — | **9,931.45 s** | — |

**Crossover fact:** GFN-FF is **>170× faster** than BP86/def2-SVP on the CEP set; GFN2-xTB is **7.3×** faster than that DFT.
So the semi-empirical tier buys you ~1 order of magnitude over cheap DFT, not three — because the DFT baseline here is
itself a small-basis GGA. Against hybrid/triple-zeta DFT the gap is ~10²–10³.

**Memory:** trivial. GFN2-xTB on 1,000 atoms holds a 3,500² Fock matrix = 98 MB fp64. **A 16 GB laptop is not the binding
constraint for xTB; wall-clock is.**

**Practical ceiling:** GFN2-xTB routinely reaches ~1,000 atoms; GFN-FF reaches 10⁴–10⁵ atoms. PM6/PM7 (MOPAC) sit in the same
O(N³) tier with a similar prefactor; PM7's published accuracy for heats of formation is ~4–5 kcal/mol MAE `[UNVERIFIED — not
re-derived here]`, i.e. **useless for barrier heights, fine for conformer pre-screening.**

**DeepRealm reading:** this is the only tier where a single laptop can process 10⁵ structures. Kanad-molecules holds
**126,797 QM9 geometries**; at GFN2-xTB's 130.93 s/optimisation on 8 cores that is 4,610 core-hours ≈ **$226 at E2E C3 rates
(₹21,600)**. At GFN-FF's 14.85 s it is 523 core-hours ≈ **$26 (₹2,450)**. That is an affordable full-corpus pass. Full DFT on
the same corpus is 3.5×10⁵ core-hours ≈ **$17,150 (₹1.64 M)** — *not* affordable.

---

## 2. Hartree–Fock and DFT

### 2.1 The formula

```
t_SCF  =  n_iter · [ t_J + t_K + t_XC ]  +  t_diag · n_iter

t_J  (Coulomb)          : formal O(N_bf^4) ; Schwarz-screened → O(N_bf^2.0–2.5) asymptotically
t_K  (exact exchange)   : formal O(N_bf^4) ; screens far worse → O(N_bf^2.5–3.0)   [HYBRIDS ONLY]
t_XC (grid quadrature)  : O(N_grid · N_bf_local)  ≈ linear in n_at with ~7,000–15,000 grid pts/atom
t_diag                  : O(N_bf^3), prefactor ~2/3·N_bf^3 FLOPs, becomes dominant only for N_bf > ~3,000
n_iter ≈ 10–20 with DIIS (12 is the working default)
```

With **density fitting / RI** (the only sane choice on GPU):
```
t_J^RI = O(N_bf^2 · N_aux)          N_aux ≈ 2.5–3.5 × N_bf
t_K^RI = O(N_bf^2 · N_aux · N_occ) / with ~N_occ contraction → the hybrid penalty lives here
memory(3-centre) = N_bf(N_bf+1)/2 · N_aux · 8 bytes
```
**Worked memory example:** N_bf = 1,000, N_aux = 2,500 → 5.005×10⁵ × 2,500 × 8 B = **10.0 GB**. At N_bf = 2,000,
N_aux = 5,000 → **80.1 GB**. *This is the number that decides whether a molecule fits on one 80 GB A100 or needs the
192 GB MI300X.* **MI300X's 192 GB buys roughly N_bf ≈ 2,800 in-core DF-DFT where an A100-80 stops at N_bf ≈ 1,800.**
That is the honest statement of Mukul's hardware edge for DFT: **1.55× in linear size, ≈ (1.55)^2.5 ≈ 3.0× in reachable
system cost** — real, but not a moat by itself.

### 2.2 The exact-exchange (hybrid) penalty — the most abused number in the field

| Comparison | Ratio hybrid : semi-local | Hardware | Source |
|---|---|---|---|
| Gaussian-basis molecular, naive | 2–5× | any | folklore `[UNVERIFIED as a single number]` |
| Plane-wave, conventional PWSCF(Full) vs GGA | **78–247×** slower path eliminated by SeA | 1 Cori-Haswell node (16 MPI × 4 OMP), (H₂O)₆₄ = 192 atoms | arXiv:2208.06097 |
| Plane-wave, PWSCF(ACE) | SeA is 8–26× faster than this | same | arXiv:2208.06097 |
| PBE0 AIMD with MLWF-localised EXX | **≈1.0×** (comparable to semi-local) | HPC, (H₂O)₂₅₆ >750 atoms | arXiv:1911.10630 |

**The law:** the hybrid penalty is not a property of the functional, it is a property of **the exchange algorithm**.
Naive convolution EXX in a plane-wave code costs 10²×; localised-orbital EXX costs ~1×. In Gaussian bases with
density fitting the penalty is ~2–4×. Anyone quoting "hybrids are 10× more expensive" without naming the code is
quoting nothing.

### 2.3 MEASURED wall-clock — GPU (G1: NVIDIA A100-80GB), B3LYP/def2-TZVPP, def2-universal-JKFIT, (99,590) grid, density fitting

Source: GPU4PySCF v1.0, arXiv:2404.09452. `N_bf` estimated at ≈18.5 bf/atom for def2-TZVP-class on C/H/O/N (measured
on benzene, this machine: def2-TZVP = 222 bf / 12 atoms).

| Molecule | atoms | est. N_bf | **SCF** | **Gradient** | **Hessian** |
|---|---|---|---|---|---|
| Vitamin C | 20 | ~430 | **1.7 s** | **0.68 s** | **43 s** |
| Penicillin V | 42 | ~900 | — | — | — |
| Sphingomyelin | 84 | ~1,700 | — | — | **1,800 s (30 min)** |
| Azadirachtin | 95 | ~1,900 | — | — | CPSCF **did not converge** |
| Taxol | 113 | ~2,300 | — | — | CPSCF **did not converge** |
| **Valinomycin** | **168** | **~3,400** | **309 s** | **58 s** | not attempted |

Speedups over Q-Chem 6.1 on 32 CPU cores: **SCF 20× (avg), gradient modest, Hessian 50×**; with PCM solvent:
**SCF 40–80×, gradient 20–40×, Hessian 100–170×**. Cost saving vs `r7i.8xlarge` ≈ **90%** for most tasks, 70% for pure-DFT gradients.

**Derived scaling from the measured pair:** Vitamin C (20 at) → Valinomycin (168 at) is 8.4× in atoms; SCF went
1.7 s → 309 s = **182×**. That is an effective exponent of **log(182)/log(8.4) = 2.44** in atom count — i.e. **N^2.4,
not N^4**, because screening + DF + sparsity dominate at this size. **Use 2.4, not 4, when extrapolating GPU DFT.**
The Hessian is the exception: 43 s at 20 atoms → 1,800 s at 84 atoms is 41.9× over 4.2× in atoms = **exponent 2.60**,
and it hits a *convergence* wall (CPSCF) before a *time* wall at ~95 atoms.

### 2.4 MEASURED wall-clock — CPU node (C64: 32× Xeon E5-2697v4 Broadwell, 128 GB)

Source: PySCF, arXiv:2002.12531.

| Task | Size | Wall-clock |
|---|---|---|
| Fock build, SVWN (LDA) | (H₂O)₅₁₂, **25,600 basis functions** | **1,279 s** |
| Fock build, PBE (GGA) | (H₂O)₅₁₂, 25,600 bf | **4,823 s** |
| Fock build | 12,288 bf | **~7 hours** (single node) |
| Mean-field, routine | >10,000 AO bf | "without difficulty" |

### 2.5 MEASURED wall-clock — reference L (Mukul's laptop), direct SCF, no density fitting

Run 2026-09-11 with PySCF 2.12.0, `conv_tol=1e-9`, `grids.level=3`, `OMP_NUM_THREADS=8`.
**CAVEAT: the machine was under heavy concurrent load (load average 50–59 on 16 threads) during this run. Absolute times
are upper bounds contaminated by contention and by fixed Python/grid-construction overhead (~3–10 s floor). Use the
*ratios* and the *scaling exponents*, not the absolute seconds.**

Full measured table and its three surviving findings are in **§11**; the determinant-wall calibration is in **§11.1**.

### 2.6 Practical atom-count ceiling, per method, per machine

Derived by inverting the measured curves above. `[DERIVED]` = my arithmetic, not a literature measurement.

| Method | on **L** (laptop, 15 GiB, no GPU) | on **C64** (64 cores, 256 GB) | on **G1** (1× A100-80 / MI300X-192) |
|---|---|---|---|
| GFN-FF | 10⁴–10⁵ atoms | 10⁵ atoms | n/a (CPU code) |
| GFN2-xTB | ~300 atoms (minutes) | ~1,000 atoms | n/a |
| HF / GGA-DFT, def2-SVP | **~40 atoms** `[DERIVED]` | ~400 atoms | ~1,000 atoms |
| Hybrid DFT, def2-TZVP, single point | **~25 atoms** `[DERIVED]` | ~200 atoms | **168 atoms measured (309 s)** |
| Hybrid DFT, def2-TZVP, **analytic Hessian** | ~10 atoms | ~50 atoms | **84 atoms measured (30 min); fails ≥95 atoms** |
| MP2 / RI-MP2 | ~20 atoms | ~150 atoms | ~300 atoms |
| Canonical CCSD(T) | **~8 atoms** | ~25 atoms (≈500–600 bf) | **63 atoms / >1,000 bf, 8 h (TeraChem, arXiv:2512.01055)** |
| DLPNO-CCSD(T) | ~20 atoms | **565 atoms / 5,420 bf, 36 h on 4 cores** | — |

**The single hardest constraint on DeepRealm today: reference L cannot do hybrid-DFT vibrational analysis on anything
larger than a ~10-atom fragment. Frequencies are required for every Eyring rate constant. Therefore every rate-constant
claim in the pipeline is gated on renting compute.**

---

## 3. MP2 and RI-MP2

```
Canonical MP2 : t = c · N_occ^2 · N_virt^2 · N_bf          ~ O(N^5)
                AO→MO transform dominates: 4 quarter-transforms, each O(N_bf^4 · n)
RI-MP2        : t = c · N_occ^2 · N_virt^2 · N_aux         same formal order, ~5–10× smaller prefactor
memory (RI)   : N_occ · N_virt · N_aux · 8 bytes  (the (ia|P) tensor)
disk (canonical, out-of-core): N_occ^2 N_virt^2 · 8 bytes
```
**Worked memory:** N_occ=50, N_virt=450, N_aux=1,250 → 50×450×1,250×8 = **225 MB**. Cheap. At N_occ=200, N_virt=1,800,
N_aux=5,000 → **14.4 GB** — still fits an MI300X, not a laptop.

**Crossover fact:** RI-MP2's error vs canonical MP2 is ~0.02–0.05 kcal/mol for def2 auxiliary sets `[UNVERIFIED as a
specific number here]`; the speed gain is real and there is no reason to run canonical MP2 in 2026.

**Where MP2 fails:** it is the cheapest method that captures dispersion from first principles, and the cheapest that is
*qualitatively wrong* for anything multireference. For a DeepRealm screening funnel MP2 is a **poor middle rung** —
double-hybrid DFT or DLPNO-CCSD(T) dominate it on accuracy-per-second.

---

## 4. Coupled cluster: CCSD, CCSD(T), DLPNO-CCSD(T)

```
CCSD    : t = n_CC · c · N_occ^2 · N_virt^4          n_CC ≈ 20–50 iterations
          the (vv|vv) ladder term is the O(N_occ^2 N_virt^4) bottleneck
(T)     : t =        c' · N_occ^3 · N_virt^4          NON-iterative, one pass
          → (T)/CCSD_per_iteration ≈ N_occ ; (T)/CCSD_total ≈ N_occ / n_CC
storage : t2 amplitudes  N_occ^2 N_virt^2 · 8 B
          (vv|vv) integrals N_virt^4/8 · 8 B  ← the wall
```
**Worked storage:** N_virt = 400 → (vv|vv) = 400⁴/8 × 8 B = **25.6 GB**. N_virt = 600 → **129.6 GB**.
N_virt = 1,000 → **1.0 TB**. *Canonical CCSD(T) is a disk-bandwidth problem long before it is a FLOP problem.*

**MEASURED, CPU (C64: 32× Xeon E5-2697v4):** H₅₀ / cc-pVQZ, 50 electrons — **8,355 s for the first CCSD iteration**
(PySCF, arXiv:2002.12531). At 30 iterations that is **70 hours** for one energy. PySCF states CCSD with >1,500 basis
functions "can easily be treated" on that node.

**MEASURED, GPU:** TeraChem CCSD(T), **63 atoms, >1,000 basis functions, (T) correction in just under 8 hours on a
single node** (arXiv:2512.01055). This is the current state of the art for *canonical* CCSD(T) on one box.

### 4.1 DLPNO-CCSD(T) — measured size complexity ≈ 1.2

Local pair natural orbitals truncate the virtual space per electron pair. The result is **near-linear** scaling with a
large constant. MEASURED (open-shell DLPNO-CCSD(T)-F12, **4 CPU cores, 512 GB RAM**, arXiv:2008.03237):

| System | atoms | basis functions | **wall-clock (h)** |
|---|---|---|---|
| Dioxygenase (TS) | 22 | 545 | 4.8 |
| Dioxygenase (educt) | 22 | 545 | 5.4 |
| Vitamin E succinate | 80 | 1,371 | 16.9 |
| Cochineal carmine | 55 | 1,230 | 36.2 |
| CL-20 | 36 | 954 | **65.3** |
| **C₁₆₀H₃₂₂ n-alkane** | **482** | **6,892** | **36.2** |
| Bicarbonate (PSII model) | 180 | 4,007 | 36.3 |
| **[NiFe] hydrogenase** | **565** | **5,420** | **36.3** |

Authors' stated **measured size complexity ≈ 1.2**. Open-shell UHF-DLPNO costs only **1.5×** its closed-shell counterpart.

**Note the ordering anomaly and learn from it:** CL-20 (36 atoms, 954 bf) took **65.3 h** while [NiFe] hydrogenase
(565 atoms, 5,420 bf) took **36.3 h**. DLPNO cost is driven by **electronic structure density and pair count in the
correlated region**, not by atom count. A small, dense, high-nitrogen energetic molecule is *harder* than a large floppy
protein fragment. **Any cost model keyed on atom count alone will mis-predict by 2× in either direction.**

### 4.2 Crossover: where DLPNO-CCSD(T) beats canonical CCSD(T)

Canonical is O(N⁷); DLPNO is O(N^1.2) with a prefactor ~10²–10³ larger per "unit". Setting
`c_can · N^7 = c_dlpno · N^1.2` and using the two measured anchors above:

- Canonical: 63 atoms / >1,000 bf = 8 h on **one GPU node** (arXiv:2512.01055).
- DLPNO: 80 atoms / 1,371 bf = 16.9 h on **4 CPU cores** (arXiv:2008.03237).
Normalising the 4-core DLPNO run to a 32-core node (÷~6) gives ≈2.8 node-hours for a *larger* system.
→ **The practical crossover sits at roughly 400–600 basis functions / 20–30 atoms with a triple-zeta basis.**
Below that, canonical is simpler and gives the exact answer; above it DLPNO wins and the margin grows without bound.
The precise crossover basis-function count is `[UNVERIFIED]` as a single published number — the bracket above is derived
from the two measurements and is what should be used.

**Accuracy cost of the approximation:** DLPNO-CCSD(T) with TightPNO settings reproduces canonical CCSD(T) to
~0.2–0.5 kcal/mol for reaction energies `[UNVERIFIED — asserted from field consensus, not re-derived]`. That is
1–2× chemical accuracy, i.e. **good enough for thermochemistry, marginal for barrier heights where 1 kcal/mol = 5× in rate at 300 K.**

---

## 5. Active-space methods: the determinant wall

### 5.1 The determinant count formula

For CAS(n, o) with `n_α` alpha and `n_β` beta electrons in `o` spatial orbitals, the number of determinants is the
product of the alpha- and beta-string counts:

```
N_det(n, o)  =  C(o, n_α) · C(o, n_β)              [general]
N_det(n, o)  =  C(o, n/2)^2                        [closed-shell singlet, M_s = 0, n even]
N_CSF(n,o,S) =  (2S+1)/(o+1) · C(o+1, n/2 - S) · C(o+1, o - n/2 - S)     [Weyl–Paldus, spin-adapted]
```

### 5.2 The table (computed 2026-09-11, exact binomials, M_s = 0)

| CAS(n,o) | **N_det** | 1 CI vector, fp64 | Davidson working set (10 vectors) | verdict |
|---|---|---|---|---|
| (6,6) | **400** | 3 kB | 32 kB | instant |
| (8,8) | **4,900** | 39 kB | 392 kB | instant |
| (10,10) | **63,504** | 0.5 MB | 5 MB | instant |
| (12,12) | **853,776** | 6.8 MB | 68 MB | seconds |
| (14,14) | **11,778,624** | 94 MB | 0.94 GB | **laptop limit** |
| (16,16) | **165,636,900** | **1.32 GB** | **13.2 GB** | 1 node; PySCF FCI ≈ 8 s/iteration (C64) |
| (18,18) | **2,363,904,400** | 18.9 GB | **189 GB** | 1 fat node; PySCF FCI ≈ **156 s/iteration** (C64) |
| **(20,20)** | **34,134,779,536** | **273 GB** | **2.73 TB** | **exact CI impossible on any single node** |
| (22,22) | **4.976×10¹¹** | 3.98 TB | 39.8 TB | impossible |
| (24,24) | **7.312×10¹²** | 58.5 TB | 585 TB | impossible |
| (26,26) | 1.082×10¹⁴ | 866 TB | 8.7 PB | impossible |
| (30,30) | **2.406×10¹⁶** | 192 PB | 1.9 EB | impossible |
| (36,36) | 8.236×10¹⁹ | 659 EB | — | impossible |
| **(40,40)** | **1.900×10²²** | **1.52×10⁵ EB** | — | impossible |
| (54,54) | 3.791×10³⁰ | — | — | FeMoco-class |
| (76,76) | 4.75×10⁴³ | — | — | FeMoco full model |

**This table validates Kanad's own claim exactly:** CAS(20e,20o) → **3.4134×10¹⁰ = 34.1 billion determinants**, which is
the figure in the [Fe₂S₂Cl₄]²⁻ Heron run. That claim is arithmetically correct and is the correct thing to boast about:
*no classical CASCI is possible there, on any machine, at any price.*

**The three walls, stated as thresholds:**
1. **(14,14) = 1.18×10⁷ dets** — the last size that fits comfortably on reference **L** (0.94 GB Davidson set).
2. **(18,18) = 2.36×10⁹ dets** — the last size that fits on a 256 GB node. Exact CI ends here.
3. **(20,20) = 3.41×10¹⁰ dets** — beyond every classical exact method. **This is the boundary DeepRealm's SQD work sits on.**

### 5.3 CASSCF

```
t_CASSCF = n_macro · [ t_CI(N_det) + t_orbopt ]
t_CI     ≈ n_Davidson · N_det · o^2 · c_sigma     (sigma-vector build)
t_orbopt ≈ integral transform, O(N_bf^4 → N_bf^5) — often the *larger* half
n_macro  ≈ 10–50 macro-iterations
```
**MEASURED:** HCISCF on Fe-porphyrin model, **CAS(44e,44o)**, 28 cores: **412 s per macro-iteration**, of which
**185 s HCI + 227 s integral transformation** (arXiv:1708.07544). Note that **55% of the cost is the orbital/integral
side, not the CI side.** Any GPU acceleration effort that only targets the CI solver caps its own speedup at 1.8×
(Amdahl). **This is the single most actionable engineering fact in this document for rocm-planck.**

**Hard limit of exact-CI CASSCF: ~(14,14)–(18,18).** Confirmed independently: a v2RDM paper states CI-CASSCF was limited
to **[14,14]** while v2RDM reached **[30,30]** with O(r_act⁶) scaling (arXiv:1805.08746).

### 5.4 CASPT2 and NEVPT2 — the 4-RDM wall

Both need up to the **4-particle reduced density matrix** of the active space. Storage is `n_act^8 × 8 bytes`
(computed 2026-09-11):

| n_act | 3-RDM | **4-RDM** | verdict |
|---|---|---|---|
| 8 | 2 MB | 0.125 GiB | trivial |
| 10 | 7.5 MB | 0.75 GiB | trivial |
| 12 | 22 MB | 3.2 GiB | laptop-marginal |
| **14** | 56 MB | **11.0 GiB** | **laptop ceiling (15 GiB RAM)** |
| **16** | 125 MB | **32.0 GiB** | needs a node |
| 18 | 253 MB | 82.1 GiB | needs a fat node |
| **20** | 477 MB | **190.7 GiB** | **MI300X 192 GB — exactly at the edge** |
| 24 | 1.42 GiB | 820 GiB | out of core |
| 30 | 5.43 GiB | **4,888 GiB** | impossible |

**The law: CASPT2/NEVPT2 on a machine with M bytes of RAM is limited to n_act ≤ (M/8)^(1/8).**
For 15 GiB → n_act ≤ 14. For 192 GiB → n_act ≤ 20. For 1 TiB → n_act ≤ 25.
Kanad's strongly-contracted NEVPT2 therefore tops out near **CAS(14,14) on Mukul's laptop** and **CAS(20,20) on a single MI300X** —
and the (20,20) case needs the *whole* 192 GB for the 4-RDM alone, leaving nothing for integrals. **Realistic MI300X
NEVPT2 ceiling: n_act = 18.**

Escape routes, with measured cost:
- **Stochastic 4-RDM sampling (FCIQMC-NEVPT2):** Fe-porphyrin **CAS(24e,24o)**: phase 1 (RDM sampling) **4.3 h on 32 cores**;
  phase 2 (Ḡ¹ accumulation) **5.1 h per seed**; 80% time reduction vs deterministic promotion; 4-RDM promotion dominates
  80–90% of the deterministic baseline; converged with 5×10⁵–2×10⁶ walkers (arXiv:2007.11939).
- **Strongly-contracted NEVPT2** (what Kanad implements) needs only up to the 4-RDM in contracted form — same wall.
- **DMRG-NEVPT2** replaces the CI with an MPS and samples the RDMs.

---

## 6. DMRG

```
cost/sweep  =  O( K^3 D^3 + K^4 D^2 )       K = spatial orbitals, D = bond dimension
memory      ≈  O( K D^2 )  for the MPS + O(K^2 D^2) for the renormalised operators
accuracy    :  E(D) - E_exact ∝ discarded weight; extrapolate D → ∞
sweeps      ≈  10–30 to convergence
```
Source for the formula: Li & Chan, arXiv:2009.12573 ("the computational scaling of DMRG is O(K³D³+K⁴D²)").
block2 notes that **realised** scaling is *below* the formal O(D³) because of SU(2)/U(1) symmetry and block sparsity
(arXiv:2310.03920).

**DERIVED cost table** (my arithmetic; assumes 1 TFLOP/s *sustained* fp64, which is ~1.2% of MI300X peak fp64 vector
81.7 TFLOPS and is a deliberately conservative sparse-workload figure):

| K (orbitals) | D | FLOP proxy/sweep | s/sweep @1 TF/s | **20 sweeps** |
|---|---|---|---|---|
| 20 | 1,000 | 8.16×10¹² | 8.2 s | **0.05 h** |
| 30 | 2,000 | 2.19×10¹⁴ | 219 s | **1.2 h** |
| 36 | 4,000 | 3.01×10¹⁵ | 3,013 s | **16.7 h** |
| 50 | 6,000 | 2.72×10¹⁶ | 27,225 s | **151 h** |
| 54 | 4,000 | 1.02×10¹⁶ | 10,214 s | **56.7 h** |
| 76 | 2,000 | 3.65×10¹⁵ | 3,645 s | **20.3 h** |
| 108 | 1,000 | 1.40×10¹⁵ | 1,396 s | **7.8 h** |

**LITERATURE anchors (real runs):**
- Fe₂S₂ **CAS(30e,20o) at D=8,000**; Fe₄S₄ **CAS(54e,36o) at D=4,000**; FeMoco **CAS(54e,54o) at D=2,000–4,000**;
  FeMoco full model **CAS(113e,76o) at D=2,000**, FCI dimension ~**10³⁵** (arXiv:1809.10307). DMRG and SHCI agreed to **5 mHa** —
  *note: 5 mHa is 3× worse than chemical accuracy. At the FeMoco scale nobody has chemical accuracy.*
- block2: protonated Fe–S dimer **(48e,36o)** timed per-sweep vs D on **24 CPU cores**; benzene **(30e,108o)/cc-pVDZ**
  strong-scaled to **448 cores** (arXiv:2310.03920).

### 6.1 Crossover: where DMRG beats CASSCF

- Exact-CI CASSCF dies at **(18,18)** (2.36×10⁹ dets, 189 GB Davidson set; 156 s/iteration measured on 32 cores).
- DMRG at K=20, D=1,000 costs **0.05 h for 20 sweeps** `[DERIVED]` and is already near-exact for a 20-orbital space.
- **→ The crossover is at K ≈ 16–20 orbitals.** Below 16 orbitals, exact CI is simpler, exact, and faster.
  Above 20 orbitals, DMRG is the only deterministic option that still converges to a variational bound.
- DMRG's own wall is **entanglement, not size**: it is near-exact for quasi-1D orbital orderings (polyenes, chains) and
  degrades for 3D-entangled transition-metal clusters, where D must grow exponentially with the width of the system.
  That is why FeMoco at K=76 still only reaches 5 mHa.

---

## 7. Selected CI: SHCI / HCI / CIPSI / ASCI

```
Variational step : iteratively add determinants |D_a> with |H_ai c_i| > eps1
  cost/iteration ≈ N_var · n_occ^2 · n_virt^2 · c_screen   (heat-bath screening makes this O(N_var · n_selected))
Perturbative step: E_PT2 = sum_a |<D_a|H|Psi_var>|^2 / (E_0 - H_aa), screened by eps2
  semistochastic sampling keeps this sublinear in the external space
Davidson         : n_iter · nnz(H_var);  nnz/row ≈ 10^3–10^5 depending on (n,o)
memory           ≈ N_var · (16 B determinant + 8 B · n_Davidson_vectors) + sparse H
```

**MEASURED (single CPU core unless noted), arXiv:1606.07453:**

| System | active space | FCI dimension | N_var (dets) | ε₁ / ε₂ | **wall-clock** |
|---|---|---|---|---|---|
| C₂ / cc-pVDZ | full | 2×10¹⁰ | — | 1 mHa / 30 µHa | **13 ± 1 s per geometry** (24 ± 4 s near the crossing) |
| C₂ / cc-pVTZ | full | 3×10¹⁴ | — | — | **4–9 min** to <1 mHa of FCI |
| Cr₂ | (24e,30o) | 9×10¹⁴ | **42,945** | 1 mHa / 10 µHa | **~2 min** |
| Cr₂ | (48e,42o) | **2×10²²** | **63,592** | 1 mHa / 10 µHa | **~8 min** |

**MEASURED (28 cores), arXiv:1708.07544:** Fe-porphyrin **CAS(44e,44o)** HCISCF: **412 s/macro-iteration**
(185 s HCI + 227 s integral transform). Butadiene **(22e,82o)** at ε₁=1×10⁻⁵ Ha required **5.9×10⁷ determinants**.
Pentacene **(22e,22o)** on 2×14 cores / 128 GB: ~50–57 s orbital optimisation + 24–33 s HCI per iteration.

**The compression ratio is the whole story:** Cr₂ (48e,42o) has an FCI space of **2×10²²** and selected CI reaches
1 mHa with **63,592 determinants** — a compression of **3×10¹⁷**. That is why selected CI, not quantum computing, is
the incumbent for strongly-correlated active spaces.

**Where selected CI saturates.** The variational space must grow to hold every determinant with coefficient above ε₁.
Two regimes:
- **Sparse wavefunctions** (one dominant configuration + low-order excitations): N_var stays at 10⁴–10⁶ and sCI is
  effectively exact. Cr₂, C₂, most organic π systems.
- **Dense wavefunctions** (many near-degenerate configurations — polynuclear transition metals, FeMoco, metal oxide
  surfaces): N_var must grow to 10⁸–10⁹ before ε₁ is tight enough. At **10⁸ determinants** the Davidson working set is
  ~8 GB per vector × 10 vectors = **80 GB**, and the sparse Hamiltonian dominates. **10⁸–10⁹ determinants is the
  saturation point** — and MI300X's 192 GB is a genuine, if narrow, advantage exactly there.
- The FeMoco endgame confirms this: a 2026 paper reaching chemical accuracy on the FeMo-cofactor model did it with
  "systematic high-order coupled cluster and DMRG together with an extrapolation protocol," and concluded the problem
  is "ranking many competing, but largely simple, states" (arXiv:2601.04621) — i.e. **wide but not deep**, exactly the
  regime where sCI needs many determinants but each is simple.

---

## 8. Stochastic methods: FCIQMC and AFQMC

### 8.1 FCIQMC
```
cost/iteration ≈ N_walkers · <spawns per walker>       (spawns ∝ n_occ^2 n_virt^2 screened)
memory         ≈ N_occupied_determinants · (16 B key + ~24 B payload)
statistical error ∝ 1 / sqrt(N_iterations · N_walkers)
```
**MEASURED (arXiv:2106.07775):** Fe₂S₂ **CAS(22e,26o)** converged with **N_w up to 1×10⁹ walkers**; at N_w = 5×10⁸ the
number of *occupied* CSFs was **268–345 million**; deterministic space N_D = 5×10⁴. Fe₄S₄ **CAS(20e,20o)** converged at a
"very modest" **N_w = 1×10⁶**. Spin-free RDM sampling adds only **10–20% overhead**.

**Reading:** FCIQMC's memory is proportional to *occupied* determinants (3×10⁸ × ~40 B = **12 GB**), not to the
full Hilbert space. That is how (22e,26o) — an FCI space of ~10¹⁴ — is reachable at all. **FCIQMC is the method whose
memory profile best matches a 192 GB MI300X.**

### 8.2 AFQMC
```
force bias   : O( N_walkers · N_aux · M · N )
local energy : O( N_walkers · N_aux · N^2 · M )        (exchange-like term; dominant)
                                                        (arXiv:2209.04015, §III.2–III.3)
error        ∝ 1/sqrt(N_samples); phaseless bias is systematic, not statistical
```
**MEASURED (GPU, NVIDIA A100, arXiv:2406.08314):**

| System | space | trial dets | comparison | speedup |
|---|---|---|---|---|
| [Cu₂O₂]²⁺ | (32e,108o) | 10³ → 10⁶ | 1 A100 vs 1 CPU core, 10 walkers | 6× → **100×** |
| [Cu₂O₂]²⁺ | (32e,108o) | <10² → more | 1 A100 vs 32 CPU cores, 640 walkers | 4× → 6× |
| [Fe₂S₂(SCH₃)]²⁻ | (30e,20o) | >10⁴ | 1 A100 vs 32 CPU cores, 640 walkers | 2× → **10×** |

Chemical accuracy on [Fe₂S₂(SCH₃)]²⁻ was reached with **~3×10⁵ determinants** in the natural-orbital trial.
ipie (arXiv:2209.04015) reached **(52e, 290o)** with **10⁶ determinants** in the trial for Cu₂O₂ isomerisation;
V100 gave "roughly an order of magnitude" over CPU; typical settings Δt = 0.005 a.u., 640 walkers.

**Reading:** AFQMC's GPU speedup *grows with trial-wavefunction size* — 6× at 10³ determinants, 100× at 10⁶. **This is
exactly the shape of workload that rewards a big-memory fp64 accelerator, and it is a better fit to MI300X than
statevector simulation was.** rocm-planck's pivot thesis (sparse matvec + heavy fp64) is correct in kind; AFQMC is a
second, independent target for it.

---

## 9. SQD (sample-based quantum diagonalization) — the honest cost law

SQD's cost is **two budgets bolted together**:
```
t_total = [ N_shots / r_sample  +  t_transpile + t_queue ]_QUANTUM      +  [ n_recovery · (t_build_H + t_Davidson) ]_CLASSICAL
cost    = $5,760/hr · t_QPU                                             +  $2.59/hr · t_GPU
where r_sample ≈ 1,000 samples/s measured on IBM Heron (3×10^6 executions in 45 min, arXiv:2501.07231)
```

### 9.1 Measured quantum side

| Study | qubits | active space | shots | subspace dim `d` | classical resource | source |
|---|---|---|---|---|---|---|
| N₂ / cc-pVDZ | 58 | (10e,26o) | ~1×10⁵ | 16×10⁶ | K=10 batches, 10 recovery iters | arXiv:2405.05068 |
| [2Fe-2S] / TZP-DKH | 45 | (30e,20o) | 2.46×10⁶ | 2.5×10⁵ → 25×10⁶ | K=10 | arXiv:2405.05068 |
| **[4Fe-4S] / TZP-DKH** | **77** | **(54e,36o)** | 2.46×10⁶ | **100×10⁶** | **up to 6,400 Fugaku nodes, ~1.5 h** | arXiv:2405.05068 |
| Supramolecular dimers | 27–54 | (16e,12/16/24o) | 2–3×10⁵ | 2.45×10⁴ – 2.49×10⁷ | **10–20 CPU cores**, PySCF-SCI / Dice | arXiv:2410.09209 |
| Surface reactions | 14–76 | (6e,6o) – (16e,30o) | 1.5–2.0×10⁶ | 3.4×10⁵ – 1.4×10⁶ (Ext-SQD to 23×10⁶) | plain CPU, no parallelism | arXiv:2503.10923 |
| **DeepRealm / Kanad** | **32** | naphthalene (16e,16o)/cc-pVDZ | **30,000** | — | — | Kanad audit, ibm_marrakesh |
| **DeepRealm / Kanad** | **40** | [Fe₂S₂Cl₄]²⁻ (20e,20o) | **40,000** | N_FCI = 3.41×10¹⁰ | — | Kanad audit, ibm_marrakesh |

Circuit fidelity context: median 2-qubit gate fidelity **99.77%**, readout **98.37%** on the 77-qubit subset; largest
circuit **10,570 gates (3,590 two-qubit)**. Post-selection discards **~93.57% of samples** (surface-reaction study) and in
the worst reported case only **0.44% of samples had the correct particle number** before recovery.

### 9.2 The classical side is now GPU-tractable — and this is DeepRealm's lane

**MEASURED (NVIDIA H200, 96 GB HBM3, arXiv:2601.16637):** Fe₄S₄, **3.6×10⁷ determinants** built from only **6,000
quantum-sampled 36-bit configurations**:

| nodes | GPU s / matvec | CPU s / matvec | speedup |
|---|---|---|---|
| 1 | **8.25** | 288.05 | **34.90×** |
| 4 | — | — | 39.07× |
| 8 | — | — | 39.05× |
| 16 | **0.99** | 37.68 | 37.93× |

Determinant cache alone: **2.3 GB**; the whole Davidson iteration "fits comfortably within the 96 GB GPU memory."
Complexity quoted as **O(N · z̄)** where z̄ is the average excitation-neighbourhood size.

**This is the single most important paper in this dossier for DeepRealm.** A 35–39× per-node GPU speedup on selected-basis
diagonalization, on an H200, at a problem size (3.6×10⁷ dets, 2.3 GB) that **fits four times over in MI300X's 192 GB**.
rocm-planck's det-CI kernel is aimed at exactly this target. If MI300X's 81.7 TFLOPS fp64 vector / 5.3 TB/s HBM can match
H200 on this sparse-matvec workload, the cost per matvec at DigitalOcean's **$2.59/GPU-hr** is **$0.0059** versus
**$3.22/GPU-hr × 288 s = $0.257** for the CPU path — a **43× cost advantage**, not just a time advantage.

### 9.3 The sampling law — why SQD does not scale by itself

**MEASURED (arXiv:2501.07231), N₂:**

| samples drawn | distinct determinants found | determinants-per-sample |
|---|---|---|
| 10³ | — | 0.1 |
| 10⁶ | **15,000** | 0.01 |
| 10⁸ | **182,000** | — |
| 10⁹ | — | **0.0005** |

**A 100× increase in sampling bought a 12× increase in determinants.** Extrapolated requirement for micro-Hartree
precision on N₂: **4×10¹⁴ samples**. At the measured 1,000 samples/s that is **1.3×10⁴ years of QPU time**, or
**$2.3×10¹² of IBM pay-as-you-go**.

**Compactness comparison, [2Fe-2S], CASCI space 2.4×10⁸ determinants:** to reach 0.1 Ha, classical HCI needed **4,260
determinants**; QSCI needed **50,551** — **>10× less compact**.

**Crossover, (LiH)ₙ / STO-3G:** at current ~10³ samples/s, QSCI is **~500× slower** than classical HCI in the weakly
correlated regime and **19× slower** in the strongly correlated regime for (LiH)₅; reaching the (LiH)₇ crossover would
take **~40 years**. At a hypothetical 10⁶ samples/s (**3 orders of magnitude beyond current hardware**) QSCI becomes
competitive with HCI on weakly correlated cases.

**The cost law, stated plainly:**
> SQD's quantum step is a **sampler with a decaying yield curve**, not a solver. Its cost to reach accuracy ε grows
> super-polynomially in 1/ε because determinants-per-sample decays as more of the important space is already covered.
> It is competitive **only** where (a) the classical alternative is impossible (N_det > 10¹⁰, i.e. beyond CAS(18,18)),
> **and** (b) modest accuracy (~1 mHa, not µHa) is acceptable, **and** (c) shot count stays ≤ ~10⁶.

DeepRealm's own numbers sit exactly inside that window: naphthalene (16e,16o), 30,000 shots → **+0.244 mHa vs CASCI**;
N₂ dissociation, 20 qubits, 5 geometries → **≤0.51 mHa vs CASCI**. And [Fe₂S₂Cl₄]²⁻ (20e,20o) at 40,000 shots is the
condition (a) case — N_FCI = 3.41×10¹⁰, no classical CASCI exists. **The honest claim is: "SQD at ≤10⁵ shots gives
sub-mHa agreement where CASCI exists, and is the only available number where it does not." The dishonest claim is
"quantum advantage."** Lee et al., Nat. Commun. 14, 1955 (2023) already found no evidence of exponential quantum
advantage across chemical space; arXiv:2501.07231 supplies the QSCI-specific version of the same finding.

**Shot-cost arithmetic for DeepRealm's own runs (derived, 2026-09-11):**
At 1,000 samples/s, 40,000 shots = **40 s of QPU time** = **$64** at pay-as-you-go ($96/min), ₹6,113.
Ten geometries of a dissociation curve = **$640 (₹61,128)**. A 100-candidate screen at 5 geometries each =
**$32,000 (₹3.06 M)**. **The IBM Open plan's 10 free minutes/month = 600,000 shots/month = 15 [Fe₂S₂Cl₄]²⁻-class runs.**
That free tier, not the paid tier, is DeepRealm's realistic quantum budget.

---

## 10. Derived-property multipliers: what a "calculation" actually costs

A single-point energy is never the deliverable. Every real question is a multiple of single-point equivalents (SPE).

| Task | SPE multiplier | Basis for the number |
|---|---|---|
| Single-point energy | **1** | — |
| **Analytic** gradient | **0.3–0.5** | measured: GPU4PySCF Vitamin C SCF 1.7 s / grad 0.68 s = **0.40**; Valinomycin 309/58 = **0.19** |
| **Numerical** gradient (central diff) | **6·n_at** | Kanad `reactions/reaction_dynamics.py:428–453`, δ=0.001 Bohr |
| Geometry optimisation (analytic grad) | **15–40** | ~15–40 cycles × (1 SPE + 0.4 grad); GPU4PySCF torsion scan: "10–100 sequential QM calculations" per constrained optimisation |
| **Analytic** Hessian / frequencies | **10–40** | measured: Vitamin C 43 s / 1.7 s SCF = **25×**; Sphingomyelin 1800 s Hessian |
| **Numerical** Hessian from analytic gradients | **6·n_at** gradients | standard central-difference |
| **Numerical** Hessian from energies only | **(6·n_at)² / 2** | for a 20-atom system = **7,200 SPE** |
| Relaxed torsion scan, 1 dihedral, 10° steps | **1,089 SPE** | **MEASURED**, GPU4PySCF Enzalutamide, ωB97M-V/def2-TZVPP: 37 angles, **1,089 DFT evaluations, 34,679.9 s total = 31.8 s each** on A100-80G |
| Counterpoise-corrected interaction energy | **120 SPE** | **MEASURED**, Nirmatrelvir+His: 120 SPs, def2-TZVPPD, **11,892 s** on A100-80G |
| NEB / TS search | **n_images × n_iter** = **8 × 100 = 800 SPE+grad** | Kanad NEB default `max_iterations=100`, `reaction_dynamics.py:461` |
| IRC (both directions) | **21 SPE + 21 gradients** | Kanad default `n_points=21`, `step_size=0.1`, line 926–927 |
| Eyring rate constant with Wigner tunnelling | frequencies at reactant **and** TS | 2 × Hessian |
| **FULL reaction-path study** (see §10.1) | **≈ 1,000–1,300 SPE** (analytic derivatives) or **≈ 10,000+ SPE** (numerical) | derived below |
| AIMD, 10 ps, 0.5 fs step | **20,000 SPE** | — |
| MLIP-driven MD, 10 ns | ~0 QM cost; **2,600 GPU-hours** to train the model | MACE-MP-0, arXiv:2401.00096 |

### 10.1 The cost of one complete reaction-path study

Reactant optimisation + product optimisation + TS search + TS verification + IRC + frequencies at three stationary points:

```
N_SPE = 2·(30 opt cycles)·1.4      [reactant + product opt, analytic grad]      =    84
      + 800                        [NEB TS search, Kanad default 8×100]         =   800
      + 30·1.4                     [TS refinement]                             =    42
      + 3 · 25                     [three analytic Hessians]                   =    75
      + 21·1.4                     [IRC forward + backward]                    =    59
      ------------------------------------------------------------------------------
      ≈ 1,060 single-point equivalents
```

**Priced, 2026-09-11:**

| Level of theory | s / SPE | machine | wall-clock for 1,060 SPE | USD | INR |
|---|---|---|---|---|---|
| GFN2-xTB, 30 atoms | ~5 s | C64 (8 cores) | **1.5 h** | $0.39 (E2E C3) | ₹37 |
| ωB97M-V/def2-TZVPP, 45 atoms | **31.8 s (measured)** | A100-80G | **9.4 h** | **$24.30** (RunPod A100 $2.59... use $1.39 community) → **$13.06** | ₹1,247 |
| B3LYP/def2-TZVPP, 168 atoms | 309 s (measured SCF) | A100-80G | **91 h** | **$126** | ₹12,034 |
| DLPNO-CCSD(T), 80 atoms — **single points only on 20 geometries** | 16.9 h each (4 cores) | C64 | **338 h** (4-core) | $16.6 (E2E C3 ×4) | ₹1,585 |
| CASSCF(14,14)+NEVPT2, 30 atoms | ~minutes–hours | MI300X | **weeks** | $1,000s | ₹100,000s |

**The operative fact: a complete, publishable reaction-path study at hybrid-DFT/triple-zeta on a drug-sized molecule
costs roughly $13–130 (₹1,250–12,500) of rented GPU and 9–91 hours of wall-clock.** That is *affordable* for a
one-to-three person team. **What is not affordable is doing it 10,000 times.** At $13 each, 10,000 reaction paths =
**$130,000 (₹12.4 M)** and 10.7 GPU-years — i.e. 107 GPUs for a month.

### 10.2 MD and MLIP throughput

| Approach | Throughput | Hardware | Source |
|---|---|---|---|
| AIMD, PBE, ~100 atoms | ~1 SPE+grad per 0.5 fs step | 1 GPU | derived from §2.3 |
| Hybrid (PBE0) AIMD, 750 atoms | ≈ same walltime as semi-local | HPC, MLWF-EXX | arXiv:1911.10630 |
| **MACE-MP-0 MLIP** | **~1,000 atoms → ns/day on one GPU**; weak scaling perfect to **32,000 atoms / 64 GPUs at 0.1 ns⁻¹** | 1 GPU / 64 GPUs | arXiv:2401.00096 |
| MACE training | **~2,600 GPU-hours** (medium model), trained on 40–80 A100 across 10–20 nodes | A100 | arXiv:2401.00096 |
| NequIP/Allegro optimised | **205 timesteps/s** on 24k-atom DHFR; 4–18× single-rank speedup over TorchScript | **256 A100 nodes**, Perlmutter; also tested on AMD MI250X | arXiv:2504.16068 |

**MLIP training cost, priced:** 2,600 GPU-hours × $1.39/hr (RunPod A100 community) = **$3,614 (₹345,200)**.
At E2E A100 $2.10 = **$5,460 (₹521,500)**. **That is a single, affordable, one-time capital expense — and it is the
cheapest 10⁶× speedup available in this entire document.** But see the caveat: uMLIPs systematically underpredict PES
curvature (Deng et al., npj Comput. Mater. 2025), and Matbench Discovery's DAF has been pinned at **6.07** (F1 0.929,
top model TECE-OAM-RRA-1.0, leaderboard as of **2026-07-16**, 42 models ranked) across the whole 2025–26 frontier.
**Buying an MLIP buys you speed, not discovery rate.**

---

## 11. Reference L: what Mukul's own laptop actually does

Measured 2026-09-11 on the i7-1360P. **The machine was under heavy concurrent load (load average 50–59 on 16 logical
cores) during this run; there is a ~3–10 s fixed overhead floor from Python import and DFT grid construction. Treat
absolute seconds as contaminated upper bounds. The ratios and exponents are the usable content.**

| Molecule | basis | N_bf | method | wall (s) | peak RSS (MB) |
|---|---|---|---|---|---|
| H₂O | STO-3G | 7 | RHF | 3.76 | 113 |
| H₂O | STO-3G | 7 | PBE (GGA) | 10.56 | 129 |
| H₂O | STO-3G | 7 | B3LYP (hybrid) | 11.97 | 131 |
| H₂O | STO-3G | 7 | TPSS (meta-GGA) | 17.49 | 133 |
| H₂O | STO-3G | 7 | **ωB97X-V (RSH + VV10 NLC)** | **91.97** | 139 |
| H₂O | STO-3G | 7 | MP2 | 1.44 | 139 |
| H₂O | STO-3G | 7 | CCSD | 6.66 | 139 |
| H₂O | STO-3G | 7 | (T) only | 0.87 | 139 | 
| H₂O | 6-31G | 13 | RHF / PBE / B3LYP / TPSS | 3.17 / 11.86 / 10.68 / 18.41 | 139 |
| H₂O | 6-31G | 13 | ωB97X-V | **113.72** | 139 |
| H₂O | 6-31G | 13 | CCSD / (T) | 18.79 / 1.62 | 139 |
| H₂O | cc-pVDZ | 24 | RHF / PBE / B3LYP / TPSS | 3.47 / 13.57 / 10.22 / 14.15 | 140–147 |
| H₂O | cc-pVDZ | 24 | ωB97X-V | **100.40** | 147 |
| H₂O | cc-pVDZ | 24 | MP2 / CCSD | 0.71 / 29.18 | 147 |

### 11.1 MEASURED: the determinant wall on reference L

benzene / 6-31G (66 basis functions), CASCI(n,n) on a converged RHF reference, `OMP_NUM_THREADS=4`, PySCF 2.12.0,
i7-1360P, run 2026-09-11 (machine under concurrent load):

| CAS(n,o) | N_det | **wall (s)** | peak RSS (MB) | µs / determinant |
|---|---|---|---|---|
| (2,2) | 4 | 1.745 | 149 | 436,241 |
| (4,4) | 36 | 1.086 | 149 | 30,172 |
| (6,6) | 400 | 3.803 | 153 | 9,509 |
| (8,8) | 4,900 | 4.883 | 153 | 997 |
| (10,10) | 63,504 | 4.691 | 159 | 73.9 |
| **(12,12)** | **853,776** | **37.76** | **286** | **44.2** |
| **(14,14)** | **11,778,624** | **281.65** | **1,803** | **23.9** |

**The asymptotic cost of exact CI on this machine is 24 µs per determinant and 153 bytes per determinant**
(1,803 MB / 11.78 M determinants, including a ~150 MB SCF baseline → ≈140 B/det for the CI machinery alone, i.e. the
equivalent of ~17 fp64 vectors held simultaneously by Davidson + sigma + trial spaces). The µs/det column falls from
436,241 at (2,2) to 44.2 at (12,12) to **23.9 at (14,14)** — everything above ~100 µs/det is fixed overhead, and the
true asymptote is being approached from above as vectorisation and cache reuse improve with vector length.
**These two constants are the most useful calibration in the whole file**, because they convert the §5.2 determinant
table directly into wall-clock and RAM on hardware DeepRealm actually owns:

```
t_CASCI(n,o)   ≈  2.4×10⁻⁵ s   × C(o, n/2)²        [reference L, 66-bf reference, 4 threads]
mem_CASCI(n,o) ≈  153 bytes    × C(o, n/2)²        [same]
```

| CAS(n,o) | N_det | predicted wall | predicted RAM | verdict on reference L (15 GiB) |
|---|---|---|---|---|
| (14,14) | 1.18×10⁷ | **282 s (measured)** | **1.8 GB (measured)** | **runs** |
| (16,16) | 1.66×10⁸ | **1.1 h** | **25 GB** | **RAM-blocked** |
| (18,18) | 2.36×10⁹ | 15.7 h | 362 GB | impossible |
| (20,20) | 3.41×10¹⁰ | **9.4 days** | **5.2 TB** | impossible |
| (24,24) | 7.31×10¹² | 5.6 years | 1.1 PB | impossible |

**The memory wall arrives one full active-space step before the time wall.** At (16,16) reference L is blocked by RAM
(25 GB needed, 15 GiB present) while the time — 1.1 hours — would have been perfectly acceptable. That asymmetry is the
quantitative case for a 192 GB MI300X over a faster CPU: **192 GB / 153 B = 1.25×10⁹ determinants**, i.e. it moves the
exact-CI frontier from **(15,15) to (17,17)** and the selected-CI frontier (which needs only the *selected* determinants)
to **~10⁹**, which is precisely the saturation point identified in §7.

**Three findings that survive the contamination:**

1. **Range-separated + non-local-correlation functionals (ωB97X-V, ωB97M-V) carry an enormous *fixed* overhead.**
   ωB97X-V cost **92–114 s** on a 3-atom molecule where PBE cost 10–14 s — an **8–10× penalty that is independent of
   system size** because it comes from building the VV10 non-local correlation grid, not from the SCF. For small
   molecules this dominates everything. **Implication: never use RSH+NLC functionals for high-throughput screening of
   small fragments; the overhead is paid per molecule and does not amortise.** (It *does* amortise for large molecules —
   GPU4PySCF's ωB97M-V torsion scan averaged 31.8 s/SPE on a 45-atom drug.)
2. **The (T) correction is cheap relative to CCSD at small N_occ**: measured ratio (T)/CCSD = **0.13** (STO-3G, N_occ=5)
   and **0.09** (6-31G). The textbook claim that "(T) dominates" is a *large-molecule* statement: the ratio grows as
   N_occ/n_CC, so it only exceeds 1 when N_occ > ~30 occupied orbitals.
3. **Basis-set growth inside CCSD is brutal even at toy size**: N_bf 7 → 13 → 24 gave CCSD 6.66 → 18.79 → 29.18 s.
   From 13 to 24 basis functions (1.85×) the cost rose 1.55× at this scale — far below the asymptotic N⁶ because the
   run is overhead-bound. **This is the honest reason local benchmarking on reference L cannot establish scaling laws:
   the machine is too small to leave the overhead regime.**

**Standing conclusion for reference L:** Mukul's laptop is a *correctness box*, not a *throughput box* — exactly the
conclusion `kohn`'s own docs already reached ("the 4070 is a correctness box"). The `kohn` measurement in the prior
audit (H₂O/cc-pVDZ, 34 AOs, **77 seconds**, 61–78× slower than PySCF) is consistent with everything above:
34 basis functions at 77 s means **any dataset-labelling ambition on this hardware is off by 3–4 orders of magnitude.**

---

## 12. MASTER TABLE — method × system size → wall-clock → hardware → source

Ranked by cost per single-point energy. **M = measured, D = derived by me, L = literature statement.**

| # | Method | System | Size | **Wall-clock** | Hardware | Kind | Source |
|---|---|---|---|---|---|---|---|
| 1 | GFN-FF | QM9 organics | 15–25 at | **14.85 s** (full geom opt) | 8 cores of 2×Xeon Gold 6142 | M | arXiv:2505.09606 |
| 2 | GFN-FF | CEP π-systems | ~100 at | **56.28 s** (geom opt) | same | M | arXiv:2505.09606 |
| 3 | GFN2-xTB | QM9 organics | 15–25 at | **130.93 s** (geom opt) | same | M | arXiv:2505.09606 |
| 4 | GFN2-xTB | CEP π-systems | ~100 at | **1,358.46 s** (geom opt) | same | M | arXiv:2505.09606 |
| 5 | BP86/def2-SVP DFT | CEP π-systems | ~100 at | **9,931.45 s** (geom opt) | same | M | arXiv:2505.09606 |
| 6 | B3LYP/def2-TZVPP SCF | Vitamin C | 20 at | **1.7 s** | A100-80G | M | arXiv:2404.09452 |
| 7 | B3LYP/def2-TZVPP grad | Vitamin C | 20 at | **0.68 s** | A100-80G | M | arXiv:2404.09452 |
| 8 | B3LYP/def2-TZVPP Hessian | Vitamin C | 20 at | **43 s** | A100-80G | M | arXiv:2404.09452 |
| 9 | B3LYP/def2-TZVPP Hessian | Sphingomyelin | 84 at | **1,800 s** | A100-80G | M | arXiv:2404.09452 |
| 10 | B3LYP/def2-TZVPP Hessian | Azadirachtin / Taxol / Valinomycin | 95/113/168 at | **CPSCF does not converge** | A100-80G | M | arXiv:2404.09452 |
| 11 | B3LYP/def2-TZVPP SCF | Valinomycin | 168 at | **309 s** | A100-80G | M | arXiv:2404.09452 |
| 12 | ωB97M-V/def2-TZVPP SPE | Enzalutamide | ~45 at | **31.8 s/SPE**, 1,089 SPE = **34,680 s** | A100-80G | M | arXiv:2404.09452 |
| 13 | ωB97M-V/def2-TZVPPD, CP | Nirmatrelvir+His dimer | ~60 at | **11,892 s** for 120 SPE | A100-80G | M | arXiv:2404.09452 |
| 14 | SVWN Fock build | (H₂O)₅₁₂ | **25,600 bf** | **1,279 s** | 32× Xeon E5-2697v4 | M | arXiv:2002.12531 |
| 15 | PBE Fock build | (H₂O)₅₁₂ | 25,600 bf | **4,823 s** | 32× Xeon E5-2697v4 | M | arXiv:2002.12531 |
| 16 | DFT Fock build | generic | 12,288 bf | **~7 h** | 32× Xeon E5-2697v4 | L | arXiv:2002.12531 |
| 17 | CCSD, 1 iteration | H₅₀/cc-pVQZ | 50 e | **8,355 s** | 32× Xeon E5-2697v4 | M | arXiv:2002.12531 |
| 18 | CCSD(T), the (T) part | DNA base-pair tetramer | 63 at, >1,000 bf | **<8 h** | 1 GPU node (TeraChem) | M | arXiv:2512.01055 |
| 19 | DLPNO-CCSD(T)-F12 | Dioxygenase TS | 22 at, 545 bf | **4.8 h** | **4 CPU cores**, 512 GB | M | arXiv:2008.03237 |
| 20 | DLPNO-CCSD(T)-F12 | CL-20 | 36 at, 954 bf | **65.3 h** | 4 cores | M | arXiv:2008.03237 |
| 21 | DLPNO-CCSD(T)-F12 | Vitamin E succinate | 80 at, 1,371 bf | **16.9 h** | 4 cores | M | arXiv:2008.03237 |
| 22 | DLPNO-CCSD(T)-F12 | C₁₆₀H₃₂₂ | **482 at, 6,892 bf** | **36.2 h** | 4 cores | M | arXiv:2008.03237 |
| 23 | DLPNO-CCSD(T)-F12 | **[NiFe] hydrogenase** | **565 at, 5,420 bf** | **36.3 h** | 4 cores | M | arXiv:2008.03237 |
| 24 | FCI, per Davidson iter | any | **CAS(16,16)**, 1.66×10⁸ det | **~8 s** | 32× Xeon E5-2697v4 | M | arXiv:2002.12531 |
| 25 | FCI, per Davidson iter | any | **CAS(18,18)**, 2.36×10⁹ det | **~156 s** | 32× Xeon E5-2697v4 | M | arXiv:2002.12531 |
| 26 | FCI / CASCI | any | **CAS(20,20)**, 3.41×10¹⁰ det | **impossible** (273 GB/vector) | any | D | this file §5.2 |
| 27 | CASSCF exact-CI limit | — | **CAS(14,14)** stated | — | — | L | arXiv:1805.08746 |
| 28 | v2RDM | — | **CAS(30,30)**, O(r⁶) | — | — | L | arXiv:1805.08746 |
| 29 | HCI | C₂/cc-pVDZ | FCI 2×10¹⁰ | **13 ± 1 s** per geometry | **1 CPU core** | M | arXiv:1606.07453 |
| 30 | HCI | C₂/cc-pVTZ | FCI 3×10¹⁴ | **4–9 min** to <1 mHa | 1 core | M | arXiv:1606.07453 |
| 31 | HCI | Cr₂ (24e,30o) | FCI 9×10¹⁴, N_var 42,945 | **~2 min** | 1 core | M | arXiv:1606.07453 |
| 32 | HCI | **Cr₂ (48e,42o)** | **FCI 2×10²²**, N_var **63,592** | **~8 min** | 1 core | M | arXiv:1606.07453 |
| 33 | HCISCF | **Fe-porphyrin CAS(44e,44o)** | — | **412 s / macro-iter** (185 HCI + 227 integrals) | **28 cores** | M | arXiv:1708.07544 |
| 34 | HCI | butadiene (22e,82o) | N_var **5.9×10⁷** at ε₁=1e-5 | — | 28 cores | M | arXiv:1708.07544 |
| 35 | FCIQMC | Fe₂S₂ CAS(22e,26o) | N_w up to **1×10⁹**; 268–345 M occupied CSFs | — | HPC | M | arXiv:2106.07775 |
| 36 | FCIQMC | Fe₄S₄ CAS(20e,20o) | N_w = **1×10⁶** | — | HPC | M | arXiv:2106.07775 |
| 37 | FCIQMC-NEVPT2 | **Fe-porphyrin CAS(24e,24o)** | 5×10⁵–2×10⁶ walkers | **4.3 h (RDM) + 5.1 h/seed** | **32 cores** | M | arXiv:2007.11939 |
| 38 | AFQMC | [Cu₂O₂]²⁺ (32e,108o) | 10⁶ trial dets | **100× vs 1 CPU core** | 1× A100 | M | arXiv:2406.08314 |
| 39 | AFQMC | [Fe₂S₂(SCH₃)]²⁻ (30e,20o) | 3×10⁵ dets → chem. acc. | **10× vs 32 cores** | 1× A100 | M | arXiv:2406.08314 |
| 40 | AFQMC | [Cu₂O₂]²⁺ | **(52e, 290o)**, 10⁶ dets | order-of-magnitude over CPU | V100 | M | arXiv:2209.04015 |
| 41 | DMRG | Fe₂S₂ CAS(30e,20o) | **D = 8,000** | — | HPC | L | arXiv:1809.10307 |
| 42 | DMRG | Fe₄S₄ CAS(54e,36o) | D = 4,000 | — | HPC | L | arXiv:1809.10307 |
| 43 | DMRG | **FeMoco CAS(113e,76o)** | **D = 2,000**, FCI dim ~10³⁵ | — | HPC | L | arXiv:1809.10307 |
| 44 | DMRG (cost proxy) | K=36, D=4,000 | O(K³D³+K⁴D²) | **16.7 h / 20 sweeps @1 TF/s** | 1 GPU-equivalent | D | this file §6 |
| 45 | DMRG (cost proxy) | K=54, D=4,000 | — | **56.7 h / 20 sweeps** | 1 GPU-equiv | D | this file §6 |
| 46 | DMRG | benzene (30e,108o)/cc-pVDZ | strong scaling | — | **448 cores** | M | arXiv:2310.03920 |
| 47 | **SQD** | **[4Fe-4S] (54e,36o), 77 qubits** | d = **100×10⁶**, 2.46×10⁶ shots | **~1.5 h classical** | **6,400 Fugaku nodes** | M | arXiv:2405.05068 |
| 48 | SQD | N₂ (10e,26o), 58 qubits | d = 16×10⁶, ~10⁵ shots | — | K=10 batches | M | arXiv:2405.05068 |
| 49 | SQD | supramolecular (16e,24o) | d up to 2.49×10⁷ | — | **10–20 CPU cores** (!) | M | arXiv:2410.09209 |
| 50 | **SQD selected-basis diag.** | **Fe₄S₄, 3.6×10⁷ det** | 2.3 GB det cache | **8.25 s/matvec GPU** vs 288.05 s CPU | **1× H200 96 GB** | M | arXiv:2601.16637 |
| 51 | SQD selected-basis diag. | same | same | **0.99 s/matvec** (37.9× speedup) | 16× H200 | M | arXiv:2601.16637 |
| 52 | QSCI sampling | N₂ | 10⁶ → 10⁸ samples | 15,000 → 182,000 dets | IBM Heron @1,000 samples/s | M | arXiv:2501.07231 |
| 53 | QSCI, µHa target | N₂ | **4×10¹⁴ samples** = 1.3×10⁴ yr QPU | — | IBM Heron | D/L | arXiv:2501.07231 |
| 54 | **Kanad SQD** | **naphthalene (16e,16o), 32 qubits** | 30,000 shots | **+0.244 mHa vs CASCI** | **ibm_marrakesh** | M | Kanad audit |
| 55 | **Kanad SQD** | **[Fe₂S₂Cl₄]²⁻ (20e,20o), 40 qubits** | 40,000 shots, N_FCI = 3.41×10¹⁰ | **no classical reference exists** | ibm_marrakesh | M | Kanad audit |
| 56 | Kanad SQD | N₂, 20 qubits, 5 geometries | 1.0–2.0 Å | **≤0.51 mHa vs CASCI** | ibm_marrakesh | M | Kanad audit |
| 57 | Kanad VQE | CH₄, 16 qubits | — | **20 minutes** | reference **L** (laptop) | M | Kanad audit |
| 58 | `kohn` RHF | H₂O/cc-pVDZ | 34 AO | **77 s** (61–78× slower than PySCF) | reference L | M | kohn audit |
| 58b | **CASCI, benzene/6-31G** | **CAS(12,12)**, 8.54×10⁵ det | 66 bf reference | **37.76 s**, 286 MB | reference **L** (i7-1360P, 4 threads) | M | this file §11.1 |
| 58c | **CASCI, benzene/6-31G** | **CAS(14,14)**, 1.18×10⁷ det | 66 bf reference | **281.65 s**, **1,803 MB** → **24 µs/det, 153 B/det** | reference **L** | M | this file §11.1 |
| 58d | CASCI (extrapolated) | CAS(16,16) / (18,18) / (20,20) | — | **1.1 h / 15.7 h / 9.4 d**; **25 GB / 362 GB / 5.2 TB** | reference L constants | D | this file §11.1 |
| 59 | MACE-MP-0 MD | ~1,000 atoms | — | **ns/day** | 1 GPU | L | arXiv:2401.00096 |
| 60 | MACE-MP-0 MD | 32,000 atoms | — | 0.1 ns/day | 64 GPUs | M | arXiv:2401.00096 |
| 61 | MLIP training | MACE medium | — | **2,600 GPU-hours** = **$3,614 / ₹345,200** | 40–80× A100 | M/D | arXiv:2401.00096 |
| 62 | Allegro/NequIP MD | DHFR 24k atoms | — | **205 timesteps/s** | **256 A100 nodes** | M | arXiv:2504.16068 |

---

## 13. The cost law in one page

**Rule 1 — the four exponents.** Cost per single-point energy, in the size parameter that actually binds:
```
GFN-FF              N^2.0          xTB          N^3.0
HF / GGA-DFT (GPU)  N^2.4  MEASURED (GPU4PySCF, 20→168 atoms)
Hessian / CPSCF     N^2.6  MEASURED (GPU4PySCF, 20→84 atoms) — but fails on CONVERGENCE at ~95 atoms
MP2 / RI-MP2        N^5    CCSD  N^6    CCSD(T)  N^7    DLPNO-CCSD(T)  N^1.2  MEASURED
CASSCF/CASCI        C(o,n/2)^2 — EXPONENTIAL, wall at o = 18
CASPT2/NEVPT2       n_act^8 in MEMORY — wall at n_act = (RAM/8)^(1/8)
DMRG                K^3 D^3 + K^4 D^2 — polynomial in K, exponential in entanglement
selected CI         near-linear in N_var; N_var is the exponential that got compressed
SQD                 quantum: shots with DECAYING yield; classical: linear in subspace dim d
```

**Rule 2 — the three hard walls, in order of when DeepRealm hits them.**
1. **15 GiB of laptop RAM** → NEVPT2 ≤ CAS(14,14) (4-RDM = 11.0 GiB); exact CI ≤ CAS(14,14) (**MEASURED: 281.65 s, 1,803 MB**); hybrid-DFT frequencies ≤ ~10 atoms.
2. **192 GB of MI300X** → NEVPT2 ≤ CAS(18,18) (4-RDM = 82.1 GiB); exact CI ≤ **1.25×10⁹ determinants = CAS(17,17)** (at the measured 153 B/det); DF-DFT ≤ N_bf ≈ 2,800; selected CI ≤ ~10⁹ determinants.
3. **CAS(20,20) = 3.41×10¹⁰ determinants** → *nothing classical works*, for anyone, at any price. This is the only
   place where a quantum sampler is the *only* available instrument, and it is exactly where Kanad's Heron runs sit.

**Rule 3 — the money conversion.** At DigitalOcean MI300X ($2.59/GPU-hr, ₹247.4):
```
$1   (₹95.51)   = 0.39 GPU-hours = ~45 hybrid-DFT single points on a 45-atom drug molecule (at 31.8 s each)
$100 (₹9,551)   = 38.6 GPU-hours = ~4 complete reaction-path studies at ωB97M-V/def2-TZVPP
$1,000 (₹95,510)= 386 GPU-hours  = ~39 reaction paths, or 1/7 of an MLIP training run
```
Against IBM Heron pay-as-you-go ($96/min): **$1 buys 0.625 seconds of QPU = 625 shots.** A 40,000-shot Kanad run
costs **$64 (₹6,113)**; the free Open plan's 10 min/month = 600,000 shots = **15 such runs per month, free.**

**Rule 4 — the multiplier that kills projects.** Nobody is defeated by the single-point cost; they are defeated by the
**1,060× multiplier** for a complete reaction path, or the **1,089× multiplier** for one torsion scan, or the
**6·n_at** multiplier when gradients are numerical. Kanad's SQD forces are numerical finite-difference
(`reactions/reaction_dynamics.py:428–453`, δ = 0.001 Bohr, central differences) → **6·n_at SQD energies per gradient**.
For a 10-atom system that is **60 SQD evaluations per gradient step**, and an optimisation needs 30 of them:
**1,800 SQD runs = 72 million shots = 20 hours of QPU = $115,200 (₹11.0 M).**
> **The single highest-value engineering item in the entire Kanad stack is an analytic (or Hellmann–Feynman/1-RDM-based)
> gradient for SQD.** It converts a $115,200 geometry optimisation into a ~$2,000 one. Everything else is second-order.

---

## 14. Sources

1. Wu, X. *et al.*, "Enhancing GPU-acceleration in the Python-based Simulations of Chemistry Framework" (GPU4PySCF v1.0), arXiv:2404.09452. https://arxiv.org/abs/2404.09452
2. Sun, Q. *et al.*, "Recent developments in the PySCF program package", arXiv:2002.12531; J. Chem. Phys. 153, 024109 (2020). DOI:10.1063/5.0006074
3. Zhai, H. *et al.*, "Block2: a comprehensive open source framework to develop and apply state-of-the-art DMRG algorithms", arXiv:2310.03920; J. Chem. Phys. 159, 234801 (2023).
4. Li, Z. & Chan, G. K.-L., "Expressibility of comb tensor network states (CTNS) for the P-cluster and the FeMo-cofactor", arXiv:2009.12573. *(source of the DMRG scaling formula O(K³D³+K⁴D²))*
5. Li, Z., Li, J., Dattani, N. S., Umrigar, C. J., Chan, G. K.-L., "The electronic complexity of the ground-state of the FeMo cofactor of nitrogenase as relevant to quantum simulations", arXiv:1809.10307; J. Chem. Phys. 150, 024302 (2019).
6. "Classical computational simulation of the FeMo-cofactor model to chemical accuracy and its implications", arXiv:2601.04621 (2026).
7. Holmes, A. A., Tubman, N. M., Umrigar, C. J., "Heat-bath configuration interaction: An efficient selected CI algorithm inspired by heat-bath sampling", arXiv:1606.07453; J. Chem. Theory Comput. 12, 3674 (2016).
8. Sharma, S., Holmes, A. A., Jeanmairet, G., Alavi, A., Umrigar, C. J., "Semistochastic heat-bath configuration interaction method", arXiv:1610.06660; JCTC 13, 1595 (2017).
9. Smith, J. E. T., Mussard, B., Holmes, A. A., Sharma, S., "Cheap and near exact CASSCF with large active spaces" (HCISCF), arXiv:1708.07544; JCTC 13, 5468 (2017).
10. Anderson, R. J. *et al.* / Guther, K. *et al.*, "Spin-pure Stochastic-CASSCF via GUGA-FCIQMC applied to Iron Sulfur Clusters", arXiv:2106.07775.
11. Anderson, R. J., Shiozaki, T., Booth, G. H., "Improved Stochastic Multireference Perturbation Theory for Correlated Systems with Large Active Spaces" (FCIQMC-NEVPT2, 4-RDM cost), arXiv:2007.11939.
12. Jiang, T. *et al.*, "ipie: A Python-based Auxiliary-Field Quantum Monte Carlo Program with Flexibility and Efficiency on CPUs and GPUs", arXiv:2209.04015; JCTC 19, 109 (2023).
13. Jiang, T. *et al.*, "GPU-accelerated Auxiliary-field quantum Monte Carlo with multi-Slater determinant trial states", arXiv:2406.08314.
14. Robledo-Moreno, J. *et al.*, "Chemistry beyond exact solutions on a quantum-centric supercomputer" (SQD), arXiv:2405.05068; Sci. Adv. 11(25), eadu9991 (2025).
15. "Critical Limitations in Quantum-Selected Configuration Interaction Methods", arXiv:2501.07231. *(the definitive SQD sampling-cost analysis)*
16. "Scaling active spaces in simulations of surface reactions through sample-based quantum diagonalization", arXiv:2503.10923.
17. "Accurate quantum-centric simulations of supramolecular interactions", arXiv:2410.09209.
18. "GPU-Accelerated Selected Basis Diagonalization with Thrust for SQD-based Algorithms", arXiv:2601.16637. *(H200, 35–39× on selected-basis matvec — the closest published analogue to rocm-planck's det-CI target)*
19. Ma, Q., Werner, H.-J. / Semidalas, E. *et al.*, "Explicitly correlated coupled cluster method for accurate treatment of open-shell molecules with hundreds of atoms" (DLPNO-CCSD(T)-F12 timings, size complexity 1.2), arXiv:2008.03237; J. Chem. Phys. 153, 214115 (2020).
20. "Accelerating CCSD(T) on Graphical Processing Units (GPUs)" (TeraChem, 63 atoms / >1,000 bf in <8 h), arXiv:2512.01055.
21. Zhou, Y. *et al.* / "Comparative Analysis of GFN Methods in Geometry Optimization of Small Organic Semiconductor Molecules: A DFT Benchmarking Study", arXiv:2505.09606. *(GFN-FF/GFN0/1/2-xTB vs BP86 timings on named Xeon hardware)*
22. Batatia, I. *et al.*, "A foundation model for atomistic materials chemistry" (MACE-MP-0), arXiv:2401.00096.
23. "High-performance training and inference for deep equivariant interatomic potentials", arXiv:2504.16068.
24. Ko, H.-Y. *et al.*, "Enabling Large-Scale Condensed-Phase Hybrid Density Functional Theory Based Ab Initio Molecular Dynamics I", arXiv:1911.10630; J. Chem. Theory Comput. 16, 3757 (2020).
25. "High-Throughput Condensed-Phase Hybrid Density Functional Theory for Large-Scale Finite-Gap Systems: The SeA Approach", arXiv:2208.06097.
26. "Strong Electron Correlation in Nitrogenase Cofactor, FeMoco" (CI-CASSCF ≤[14,14] vs v2RDM ≤[30,30], O(r⁶)), arXiv:1805.08746.
27. Fdez. Galván, I. *et al.* / "Multiconfigurational quantum chemistry: The CASPT2 method", arXiv:2305.06678.
28. Matbench Discovery leaderboard, https://matbench-discovery.materialsproject.org/ — retrieved 2026-09-11, latest submission 2026-07-16; top CPS 0.908 (TECE-OAM-RRA-1.0), F1 0.929, DAF 6.073, 42 models.
29. IBM Quantum pricing, https://www.ibm.com/quantum/pricing — retrieved 2026-09-11.
30. DigitalOcean GPU Droplet pricing, https://www.digitalocean.com/pricing/gpu-droplets — retrieved 2026-09-11.
31. RunPod GPU pricing, https://www.runpod.io/pricing — retrieved 2026-09-11.
32. Lambda GPU cloud pricing, https://lambda.ai/pricing — retrieved 2026-09-11.
33. E2E Networks (India) pricing, https://www.e2enetworks.com/pricing — retrieved 2026-09-11.
34. USD/INR = 95.5137, https://open.er-api.com/v6/latest/USD — last update Fri 11 Sep 2026 00:02:31 UTC.
35. Lee, S. *et al.*, "Evaluating the evidence for exponential quantum advantage in ground-state quantum chemistry", Nat. Commun. 14, 1955 (2023). DOI:10.1038/s41467-023-37587-6
36. Deng, B. *et al.*, "Systematic softening in universal machine learning interatomic potentials", npj Comput. Mater. (2025). *(carried forward from prior DeepRealm dossiers)*
37. Local measurements, this file §2.5/§11: PySCF 2.12.0 on Intel Core i7-1360P, 15 GiB RAM, Linux 6.18, run 2026-09-11 under heavy concurrent load. Raw logs: `.../scratchpad/mcost/mc_bench.log` (HF/DFT/MP2/CCSD/(T)) and `.../scratchpad/mcost/cas.log` (CASCI determinant scaling).
38. Kanad source facts: `/home/mk/deeprealm/kanad-framework/reactions/reaction_dynamics.py` lines 428–453 (central-difference gradient, δ=0.001 Bohr), 461 (NEB `max_iterations=100`), 926–927 (IRC `n_points=21`, `step_size=0.1`).
39. Prior DeepRealm dossiers: `research/assets/kanad-core.md`, `research/assets/kohn-dft.md`, `research/synthesis/02-pipeline-architecture.md`, `research/synthesis/00-gaps.md`.
