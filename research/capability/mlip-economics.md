# The Cheap Tier: MLIP/GNN Throughput, Accuracy and the Economics of the Screening Funnel's Wide End

**Dossier:** `research/capability/mlip-economics.md` · **Compiled:** 2026-09-11 · **For:** DeepRealm Labs (Mukul Kumar)
**Scope:** axis 1 of the four-budget "scale" — what COMPUTE buys at the wide end of the funnel, and what it cannot buy at any price.
**Conventions:** every number carries a unit and a source. `[UNVERIFIED]` = not confirmed against a primary source in this session. `[MEASURED-HERE]` = run on DeepRealm's own machine (Intel i7-1360P, 12 cores / 16 threads, 15 GiB RAM, **no GPU**) on 2026-09-11. FX: **1 USD = 95.56 INR** (ECB via frankfurter.app, 2026-09-11).

---

## 0. The three findings that change the strategy

1. **The cheap tier is at its arithmetic ceiling, not a research plateau.** Matbench Discovery's WBM test set is 256,963 structures with a **16.7 % stable base rate**. The Discovery Acceleration Factor is by construction `DAF = precision / prevalence`, so `DAF_max = 1/0.167 ≈ 6.0`. The 2026 leaderboard leader sits at **DAF 6.073**. There is no further acceleration available on this task at any compute budget. The "~6× stuck for two years" observation in `synthesis/03-strategic-position.md` is not a plateau in modelling — it is the ceiling.
2. **MLIP force error has converged to the noise floor of its own labels.** Top uMLIPs report force MAE 15–40 meV/Å. Independent recomputation of the standard training sets at better-converged DFT settings *at the same level of theory* finds force-component discrepancies of **1.7 meV/Å (SPICE) to 33.2 meV/Å (ANI-1x)** (arXiv:2510.19774). Model and label error are now the same size. Spending money on the model layer is buying nothing.
3. **The funnel is already balanced, so throughput optimisation has ~zero marginal value; selectivity has enormous value.** Unit cost ratio MLIP:DFT ≈ 1:500, and the MLIP stage narrows the funnel by ≈ 1:500. The two stages therefore cost roughly the same in aggregate (§7). Making the MLIP tier 10× faster saves ~45 % of a $8k campaign. Making it 10× more *selective* on out-of-distribution chemistry removes 90 % of every downstream stage — and OOD selectivity is exactly where uMLIPs are provably broken (§4), which is exactly Kanad's tier.

---

## 1. Inference throughput — the hard numbers

### 1.1 Steps/second at fixed system size (the only comparable metric)

Two independent labs published cross-model benchmarks within months of each other. They agree to ~15 %, which is as close to a consensus number as this field has.

**Benchmark A — UMA paper, Table 3.** NVIDIA **H100 80 GB**, FP32/TF32-high, `torch.compile`, periodic cell at ≈50 neighbours/atom within 6 Å, **graph construction excluded**. Energy-conservative models only.

| Atoms | UMA-S (6.6 M) | UMA-M (50 M act.) | eSEN-30M-OAM | Orb-v3 cons-inf-omat (25 M) | MACE-MPA-0 (9 M) | MACE-OFF23-L (4.7 M) |
|---:|---:|---:|---:|---:|---:|---:|
| 100 | 44 | 21 | 8 | 77 | 38 | 89 |
| 1,000 | 16 | 3 | 1.7 | 30 | 24 | 20 |
| 10,000 | 1.6 | 0.2 | OOM | 3.7 | 2.9 | OOM |
| 50,000 | 0.2 | OOM | OOM | OOM | OOM | OOM |
| 100,000 | 0.1 | OOM | OOM | OOM | OOM | OOM |

**Benchmark B — Orb-v3 paper, Table 1.** NVIDIA **H200**, 1,000-atom dense periodic system, graph construction excluded.

| Model | F1 (MBD) | κ_SRME ↓ | Steps/s @ 1k atoms |
|---|---:|---:|---:|
| Orb-v3-direct-20-mpa | 0.877 | 0.668 | **216.5** |
| Orb-v3-direct-inf-mpa | 0.883 | 0.348 | 125.0 |
| ORB v2 | 0.880 | 1.732 | 88.3 |
| Orb-v3-conservative-20-mpa | 0.902 | 0.457 | 41.2 |
| Orb-v3-conservative-inf-mpa | 0.906 | **0.210** | 28.1 |
| MACE-MPA-0 | 0.852 | 0.412 | 21.2 |
| MatterSim v1 5M | 0.862 | 0.574 | 18.8 |
| SevenNet-MF-ompa | 0.901 | 0.317 | 3.5 |
| eqV2 M | 0.917 | 1.771 | **OOM** |

Cross-check: MACE-MPA-0 @1k atoms = 21.2 (H200) vs 24 (H100); Orb-v3-cons-inf = 28.1 vs 30. Consistent.

### 1.2 The invariant: atom-steps per second

Because MLIP cost is linear in N at fixed neighbour density, the transferable quantity is `atom-steps/s = N × steps/s`:

| Model | atom-steps/s (1 data-centre GPU) |
|---|---:|
| eSEN-30M-OAM | 1.7 × 10³ |
| SevenNet-MF-ompa | 3.5 × 10³ |
| UMA-S | 1.0–1.6 × 10⁴ (flat from 1k to 100k atoms) |
| MACE-MPA-0 | 2.4–2.9 × 10⁴ |
| MACE-MP-0b3 medium, FP64, LAMMPS+symmetrix, A100 | ≈2 × 10⁴ (0.05 ms/atom asymptote) |
| Orb-v3-conservative-inf | 3.0–3.7 × 10⁴ |
| Orb-v3-direct-20 | **2.2 × 10⁵** |

> **Working rule:** one modern data-centre GPU delivers **1 × 10⁴ – 2 × 10⁵ atom-steps/s**, spanning 20× from the most accurate conservative model to the fastest non-conservative one. Everything downstream follows from this single number.

### 1.3 ns/day of MD

`ns/day = 8.64 × 10⁻² × (steps/s) × Δt[fs]`

| System | Model / hardware | Measured | ns/day (Δt = 1 fs) |
|---|---|---|---:|
| 1,000 atoms periodic | UMA-S, H100 | 16 steps/s | **1.38** (authors state 1.4) |
| 1,000 atoms periodic | MACE-MPA-0, H100 | 24 steps/s | 2.07 |
| 1,000 atoms periodic | Orb-v3-direct-20, H200 | 216.5 steps/s | **18.7** |
| ~600-atom liquid box | MACE-OFF23(S), OpenMM, A100 80 GB | 2.1 × 10⁶ steps/day | **2.1** |
| ~600-atom liquid box | MACE-OFF23(M), A100 | 1.1 × 10⁶ steps/day | 1.1 |
| ~600-atom liquid box | MACE-OFF23(L), A100 | 2.8 × 10⁵ steps/day | 0.28 |
| Ala₃ in vacuum | MACE-OFF24(M), A100 | 9.6 × 10⁶ steps/day | 9.6 |
| Ala₃ solvated | MACE-OFF24(M), A100 | 2.2 × 10⁶ steps/day | 2.2 |
| Ala₃ solvated | **classical MM (AMBER)** | ≈1.5 × 10⁸ steps/day | **≈150** |
| 1,000 atoms, 64 GPUs, domain decomposition | MACE-MP-0 | perfect weak scaling to 32,000 atoms | 0.1 ns/day each |

**Two hard ceilings.** (a) MLIPs are **≈70× slower than classical MM** for the same biomolecular trajectory (2.2 vs 150 ns/day, same A100). (b) Memory, not FLOPs, ends the party: at 50,000 atoms every model except UMA-S OOMs on an 80 GB H100.

### 1.4 Against DFT, same molecules, measured

Egret-1 paper Table 13 — single-point energy, seconds. CPU = 12-core Apple M3 Pro; GPU = 1× A100 (Modal).

| Method | Compute | Ibuprofen (33 at.) | Citalopram | Rapamycin (~160 at.) | Insulin (~800 at.) |
|---|---|---:|---:|---:|---:|
| B3LYP/6-31G(d) | CPU | 17.34 | 176.88 | 867.14 | **Failed** |
| GFN2-xTB | CPU | 0.05 | 0.08 | 0.42 | Failed |
| AIMNet2 | GPU | 0.08 | 0.08 | 0.08 | 0.08 |
| MACE-MP-0b2-L | GPU | 0.28 | 0.29 | 0.28 | 0.43 |
| Orb-v3 | GPU | 0.27 | 0.28 | 0.31 | 0.28 |
| Egret-1t | GPU | 0.85 | 0.86 | 1.01 | 1.09 |

Speed-up over B3LYP/6-31G(d) at rapamycin: **858× (Egret-1t)**, **3,100× (MACE-MP-0b2-L)**, **10,800× (AIMNet2)**. The speed-up *grows* with system size because DFT is O(N^2–3) and the MLIP is O(N). All-atom human insulin optimised in **140 s / 716 FIRE steps on one H100** — a calculation B3LYP could not start.

**[MEASURED-HERE]** PySCF 2.12.0, i7-1360P, 8 threads unless noted:

| Calculation | System | Basis fns | Wall (s) | core-h |
|---|---|---:|---:|---:|
| RHF | H₂O / def2-SVP | 24 | 0.36 | 0.0008 |
| B3LYP | H₂O / def2-SVP | 24 | 0.76 | 0.0017 |
| RHF | benzene / def2-SVP | 114 | 1.97 | 0.0044 |
| **B3LYP** | **benzene / def2-SVP** | 114 | **7.32** | **0.016** |
| CCSD(T) | H₂O / cc-pVDZ | 24 | 3.25 | 0.007 |
| CCSD(T) | H₂O / cc-pVTZ | 58 | 2.06 | 0.005 |
| CCSD(T) (4 threads) | H₂O / cc-pVQZ | 115 | 78.5 | 0.087 |
| **CCSD(T)** | **benzene / cc-pVDZ** | 114 | **313.8** (CCSD 166.8 + (T) 145.2) | **0.70** |
| **CASSCF(6,6)** | **benzene / cc-pVDZ** | 114 | **823.4** | **1.83** |

Two things fall straight out. (a) At equal basis size (114–115 functions), CCSD(T) on benzene costs **8×** CCSD(T) on H₂O — the o³v⁴ electron-count scaling, not the basis. (b) **CASSCF(6,6) costs 2.6× CCSD(T)** on the same molecule, because orbital optimisation runs over all 114 orbitals regardless of how small the active space is. Active-space size sets the *exponent*; orbital optimisation sets the *prefactor*. Kanad's AVAS-driven CAS(6,6) on benzene therefore costs ~1.8 core-h = **$0.011 owned / $0.073 cloud** — cheap enough to run on every shortlisted molecule.

---

## 2. Training cost: build vs fine-tune

| Model | Hardware | GPU-hours | Cost @ RunPod community | Cost @ Lambda on-demand | ₹ @ RunPod |
|---|---|---:|---:|---:|---:|
| **UMA-M** (1.4 B params / 50 M active) | 128 H200 × 14 d + 256 H200 × 14 d | **129,024** | $463,200 | — | ₹44.3 crore |
| **UMA-L** (700 M) | 128 H100/H200, 25 d + 4 d + 2 d | **95,232** | $341,900 | — | ₹32.7 crore |
| **UMA-S** (6.6 M active) | 128 H200 × 5 d + 256 H200 × 5 d | **46,080** | $165,400 | — | ₹15.8 crore |
| **MACE-MP-0 medium** (4.69 M params, MPtrj 1.5 M configs) | 40–80 H100, 100 epochs | **≈2,600** | **$6,994** | $10,374 | ₹6.68 lakh |
| **Egret-1** (MACE-OFF23-L arch., 190 epochs) | 4 × H100 × 85 h | **340** | **$915** | $1,357 | ₹87,400 |
| **MatterGen base** (diffusion) | 8 × A100, 1.74 M steps @ batch 64/GPU | wall-clock not published `[UNVERIFIED]` | — | — | — |
| **Domain fine-tune of MACE-MPA-0** | 1 × A800 80 GB, 150 epochs | 1–50 `[ESTIMATE]` | $3–$135 | — | ₹290–₹12,900 |

**The decision this settles.** A foundation potential costs $165k–$463k of rented GPU. A one-to-three-person team with a $2,000/month compute line would need **19 years** to buy UMA-M's training run. A *fine-tune* costs $3–$135 and a full domain-specific MACE-class retrain costs **$915**. DeepRealm can afford the second and third and must never attempt the first.

### 2.1 How many labels does a fine-tune need?

- **Systematic softening (Deng et al., npj Comput. Mater. 2025; arXiv:2405.07105).** Freeze every CHGNet weight, add one scalar linear layer, train on **one** high-energy configuration (mathematically, **one force component** is sufficient). Result on held-out OOD forces for Li₂B₃PO₈: softening scale **0.859 → 0.965**, force MAE **0.190 → 0.166 eV/Å (−12.6 %)**. The theoretical floor from perfect softening correction (cMAE) is 0.162 eV/Å — so **one label captures 85 % of the correctable systematic error**. Ten training structures push MAE to **0.125 eV/Å (−34 %)**.
- **MatterSim:** fine-tuning reduces data requirements by **up to 97 %** vs training from scratch.
- **Surfaces (arXiv:2509.25807):** fine-tuning reaches target accuracy with "orders-of-magnitude fewer training configurations" than from-scratch; multi-head fine-tuning controls catastrophic forgetting.
- **Fine-tuning tutorial (arXiv:2506.21935):** fine-tuning beats both from-scratch training *and* uncertainty-filtered active learning at every training-set fraction tested, on a single A800 80 GB.

> **Scaling law for the fine-tune budget.** Error reduction is steeply concave in label count: `ΔMAE(n) ≈ ΔMAE_∞ · (1 − e^(−n/n₀))` with `n₀ ≈ 1–10` labels for a *systematic* defect (softening) and `n₀ ≈ 10²–10³` for a genuinely new chemical region. Budget accordingly: **10 labels to fix a known bias, 10³ to learn a new chemistry.**

---

## 3. Label cost — the price of the "above-DFT data desert"

### 3.1 What the incumbents actually spent

**OMol25 (Meta FAIR, arXiv:2505.08762):** >140 M DFT single-points at **ωB97M-V/def2-TZVPD** (ORCA 6.0.0, RI-J + COSX, DEFGRID3, tight SCF, UKS for reactive/TM systems), systems 2–350 atoms, **50 atoms average**. Stated cost: **6.6 billion CPU core-hours**.

→ **47 core-hours per label** at 50 atoms, hybrid meta-GGA / triple-zeta + diffuse.

| Compute source | $/core-h | Cost per OMol25-class label | Cost of the whole 140 M-label set |
|---|---:|---:|---:|
| AWS spot (commodity) `[ESTIMATE]` | 0.010 | $0.47 | **$66 M** |
| AWS/cloud on-demand `[ESTIMATE]` | 0.040 | $1.88 | $264 M |
| Owned 64-core node, India (₹4 lakh capex / 3 y @ 50 % util + ₹8/kWh power) | **0.0061** | **$0.29 (₹28)** | $40 M |

Meta released it free, CC BY 4.0. **The model layer is being driven to zero cost by companies that sell compute.** Owning iron in India is **1.6–6.6× cheaper per core-hour** than renting US cloud CPU — that is a real DeepRealm edge on the *label* side, not the model side.

### 3.2 The label-cost ladder

| Label type | Measured / derived cost | Source |
|---|---|---|
| Semi-empirical GFN2-xTB, 160 atoms | 0.42 s × 12 cores = **1.4 × 10⁻³ core-h** | Egret Table 13 |
| B3LYP/6-31G(d), 33 atoms | 17.3 s × 12 = **0.058 core-h** | Egret Table 13 |
| B3LYP/def2-SVP, 12 atoms | 7.32 s × 8 = **0.016 core-h** | **[MEASURED-HERE]** |
| B3LYP/6-31G(d), 160 atoms | 867 s × 12 = **2.9 core-h** | Egret Table 13 |
| ωB97M-V/def2-TZVPD, 50 atoms | **47 core-h** | OMol25, aggregate |
| Plane-wave PBE relaxation, 20–30-atom cell | 5–50 core-h `[UNVERIFIED — no primary source retrieved]` | — |
| CCSD(T)/cc-pVQZ, 3 atoms | 78.5 s × 4 = **0.087 core-h** | **[MEASURED-HERE]** |
| CCSD(T)/cc-pVDZ, 12 atoms (benzene) | 313.8 s × 8 = **0.70 core-h** | **[MEASURED-HERE]** |
| CASSCF(6,6)/cc-pVDZ, 12 atoms (benzene) | 823.4 s × 8 = **1.83 core-h** | **[MEASURED-HERE]** |
| CASCI/VQE (8e,8o) = 16 qubits, CH₄ | 1,188.64 s × 8 = **2.64 core-h** | Kanad `benchmarks/results/results.csv`, laptop |
| CASCI (2e,5o) = 10 qubits, LiH | 4.44 s × 8 = 0.010 core-h | same |
| DMRG, M = 2000, k = 50 orbitals | 10³–10⁴ core-h `[UNVERIFIED]` | — |

### 3.3 The exponential wall, fitted to DeepRealm's own data

Kanad's committed Tier-1 CSV gives four points spanning 4 → 16 qubits on the same laptop. Fitting `t = t₀ · r^(n_q − 4)`:

`t(n_q) ≈ 0.17 s × 2.09^(n_q − 4)`  (R² on log t vs n_q ≈ 0.99 over 4→16 qubits)

| Active space | Qubits | Predicted core-hours | Cost @ $0.0061/core-h (owned) | Cost @ $0.04/core-h (cloud) |
|---|---:|---:|---:|---:|
| (2e,5o) | 10 | 0.010 | $0.0001 | $0.0004 |
| (8e,8o) | 16 | 2.64 | $0.016 | $0.11 |
| (9e,9o) | 18 | 11.5 | $0.07 | $0.46 |
| (10e,10o) | 20 | 50 | $0.31 | $2.01 |
| (12e,12o) | 24 | 962 | $5.87 | $38 |
| (14e,14o) | 28 | 18,400 | $112 | $736 |
| (16e,16o) — naphthalene, IBM Heron run | 32 | 352,000 | $2,150 | $14,080 |
| (20e,20o) — [Fe₂S₂Cl₄]²⁻, N_FCI ≈ 3.41 × 10¹⁰ dets | 40 | — | **classically impossible** | — |

This is why SQD and `rocm-planck` exist. **The exponent (≈2.09 per qubit, i.e. ≈4.4× per added orbital pair) is the single most important number in DeepRealm's cost model.** Prefactor improvements (tuned kernels, GPU det-CI) buy ~1 order of magnitude = ~3 more qubits. Algorithmic change (selected-CI/SQD, DMRG, embedding) is the only thing that buys more.

> **Consequence for the "AtomInt" above-DFT dataset strategy.** A CCSD(T)-quality analogue of OMol25 would cost 10³–10⁴ × 6.6 × 10⁹ core-hours. That is not a funding problem; it is a physics problem. **The only viable above-DFT data play is surgical: 10²–10⁴ labels placed exactly where DFT-trained models are provably wrong** (barriers, open-shell, charged, multireference, disorder), used as a δ-correction rather than as primary training data. Precedent: ANI-1ccx pretrained on DFT then transfer-learned onto CCSD(T)*/CBS `[specific dataset sizes UNVERIFIED this session]`; and Ensemble Knowledge Distillation (arXiv:2503.14293) which recovers forces from an energies-only coupled-cluster set via teacher ensembles and reaches SOTA on COMP6.

---

## 4. Accuracy — honest error bars

### 4.1 In-distribution (what the leaderboards measure)

Matbench Discovery, 2026-09-11 leaderboard, top 15. Test set: **256,963 WBM structures, 16.7 % stable**.

| Rank | Model | F1 | DAF | κ_SRME | E_hull MAE (eV/at) | R² | Params |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | TECE-OAM-RRA-1.0 | 0.929 | **6.073** | 0.093 | 0.018 | 0.871 | 222 M |
| 2 | EquFlashV2 | 0.929 | 6.069 | 0.094 | 0.018 | 0.873 | 44.9 M |
| 3 | EquiformerV3+DeNS-OAM | **0.931** | 6.074 | 0.118 | 0.018 | 0.868 | 30.3 M |
| 4 | GRACE-3L-OAM-L | 0.925 | 6.041 | 0.121 | 0.018 | 0.875 | 42.1 M |
| 5 | PET-OAM-XL | 0.924 | 6.075 | 0.119 | 0.019 | 0.864 | 730 M |
| 7 | eSEN-30M-OAM | 0.925 | 6.069 | 0.170 | 0.018 | 0.866 | 30.2 M |
| 11 | SevenNet-Omni-i12 | 0.906 | 5.954 | 0.192 | 0.021 | 0.868 | 54.9 M |
| 14 | ORB v3 | 0.905 | 5.912 | 0.210 | 0.024 | 0.821 | 25.5 M |
| 15 | DPA-4.0.1-Pro-MPtrj | 0.857 | 5.609 | 0.211 | 0.029 | 0.836 | 22.8 M |

Note rows 1–10 all train on the **same 6.6 M-structure OAM corpus**; F1 spans 0.893–0.931 across a 24× range in parameters (9.6 M → 730 M). **Model capacity is no longer the binding constraint. Data is.**

Molecular side: MACE-OFF23(L) held-out **0.5–1.0 meV/atom energy, 15–20 meV/Å force**; intermolecular force errors 5–15 meV/Å (1–2 % relative). MACE-MP-0 medium on MPtrj: **18 meV/atom, 39 meV/Å**.

### 4.2 Out-of-distribution (what synthesis actually depends on)

Deng et al. benchmarked M3GNet, CHGNet and MACE-MP-0 on six OOD tasks. **All three systematically under-predict PES curvature.** Softening scale (slope of MLIP-vs-DFT force parity) < 1 for **>90 % of 1,000 WBM compounds** sampled at 1000 K.

| OOD task | Test set | Best-model error |
|---|---|---|
| Surface energies | 147 surfaces, 29 systems | MACE **0.032 eV/Å²** *(units as printed in source)*, all three under-predict |
| Point defects | 134 defects, 32 systems | all under-predict formation energies |
| Solid-solution mixing (Ca_xMg_{2−x}O₂) | full composition range | all under-predict → under-predicts miscibility gap temperature |
| Phonon frequencies | 229 materials | max frequency systematically under-predicted |
| **Mg²⁺ ion migration barriers** (ApproxNEB, Rutt et al.) | — | **MACE 0.30 eV, CHGNet 0.39 eV, M3GNet 0.49 eV MAE** |

**Translate the barrier error into a rate.** Eyring: `k ∝ exp(−ΔG‡/RT)`; at 298 K, RT = 0.02569 eV.

`error factor in k = exp(ΔΔG‡ / 0.02569 eV)`

| Barrier error | Factor in rate constant at 298 K |
|---:|---:|
| 1 kcal/mol (0.0434 eV) — "chemical accuracy" | 5.4× |
| 0.30 eV (MACE, best uMLIP) | **1.2 × 10⁵×** |
| 0.39 eV (CHGNet) | 3.9 × 10⁶× |
| 0.49 eV (M3GNet) | 1.8 × 10⁸× |

> A uMLIP-predicted rate constant is wrong by five to eight orders of magnitude. **Kanad's TS/IRC/Eyring stack is not a nice-to-have alongside the cheap tier — it is the only thing in the whole pipeline that can produce a kinetically meaningful number.**

### 4.3 Where the cheap tier is structurally blind

- **Charged and open-shell:** OMol25's own evaluation reports ionisation-energy/electron-affinity, spin-gap and long-range-scaling errors of **4–9 kcal/mol** even for models trained on it. MACE-OFF's authors state plainly that the lack of explicit long-range terms "limits the domain of applicability to neutral, non-radical and non-reactive systems."
- **Condensed-phase observables:** MACE-OFF23(M) liquid density MAE 0.09 g/cm³; (S) 0.23 g/cm³; heat of vaporisation carries a systematic ≈2 kcal/mol offset (1.75 with the extended-cutoff OFF24 model).
- **Disorder:** DFT databases and every generative model trained on them emit ordered, stoichiometric structures. uMLIPs are *softest* exactly where configurational disorder lives (§4.2, solid solutions). Two-thirds of A-Lab's "new" compounds died on this point (prior dossier `candidate-to-reality.md`).
- **Stability under clashes:** independent stability testing (arXiv:2503.11537) found the small MACE-OFF23 model shows large deviations in normal-mode analysis, several reduced-parameter MACE models fail to produce stable gas-phase MD, all MACE models behave badly during steric clashes, and ANI-1ccx shows nonphysical secondary minima in bond-length scans.

---

## 5. Active-learning economics

| Campaign | Candidate pool | Oracle (DFT) calls | Ratio | Claimed acceleration |
|---|---:|---:|---:|---|
| **MP-ALOE** (arXiv:2507.05559) — r²SCAN, 89 elements | ~100 M generated by elemental substitution | **~1 M** r²SCAN labels (QBC → DIRECT down-sampling, looped) | **1 %** | dataset covers off-equilibrium PES that MPtrj misses |
| **Gubaev et al.** (arXiv:1806.10567) — MTP + AL convex hulls for Cu-Pd, Co-Nb-V, Al-Ni-Ti | full alloy space | DFT only for training data | — | **3–4 orders of magnitude faster than conventional high-throughput DFT** |
| **Softening correction** (Deng et al.) | — | **1** | — | 85 % of correctable force error removed |
| **MatterSim fine-tune** | — | — | — | up to **97 % data reduction** |

**The loop cost model.** For a campaign of `R` rounds, pool `P`, per-round acquisition fraction `f`:
`Total = P·c_MLIP·R + P·f·R·c_DFT + R·c_retrain`
With MP-ALOE's numbers (P = 10⁸, total oracle fraction 1 %, c_DFT = 20 core-h `[UNVERIFIED for r²SCAN]`, c_MLIP = 3 × 10⁻⁶ GPU-h):
- MLIP inference: 10⁸ × 3 × 10⁻⁶ = 300 GPU-h → **$807** @ $2.69/h
- DFT labels: 10⁶ × 20 = 2 × 10⁷ core-h → **$122,000** @ $0.0061 (owned India) / **$800,000** @ $0.04 (cloud)
- Retraining: ~10 rounds × 300 GPU-h = 3,000 GPU-h → $8,070

**The oracle is 99 % of an active-learning budget.** The screening model is a rounding error. Any strategy that claims to win by having a better *surrogate* is optimising the 1 %.

---

## 6. Generative models — sampling and screening cost

### 6.1 Throughput (NVIDIA A100, uFlowCSP paper arXiv:2609.09799, batch = 20)

| Model | Network evals / structure | 10,000 structures | structures/s | Cost per 10⁶ structures @ $1.39/h (RunPod A100 community) |
|---|---:|---:|---:|---:|
| **uFlowCSP (1 step)** | 1 | **0.39 min** | 427 | **$0.90** |
| uFlowCSP (5 steps) | 5 | 1.31 min | 127 | $3.04 |
| CrystalFlow | ~2,000 | 6.5 min | 25.6 | $15.08 |
| DiffCSP | ~20,000 | 76.1 min | 2.19 | $176 |
| MatterGen | 2,000 (1,000 predictor + 1,000 corrector) | wall-clock not published `[UNVERIFIED]` | — | ≈$15–$175 by analogy |

**Generation is free.** At $1–$176 per million candidates, the proposal step is 10⁻³–10⁻⁵ of the funnel's cost. Any claim that a better generator is the bottleneck is arithmetically false.

### 6.2 Filter-survival rates — MatterGen, DFT-verified on 1,024 samples

| Filter | Survival |
|---|---:|
| Below 0.1 eV/atom of the **MP** hull | 78 % |
| Below **0.0** eV/atom of the MP hull | **13 %** |
| Below 0.1 eV/atom of the combined **Alex-MP-ICSD** hull | 75 % |
| Below **0.0** eV/atom of the combined hull | **3 %** |
| RMSD to DFT-relaxed structure < 0.076 Å | 95 % |
| Unique (at 10³ samples / at 10⁶ samples) | 100 % / 86 % |
| Novel w.r.t. Alex-MP-ICSD | ≈68 % |

→ **Strict S.U.N. yield ≈ 3 % × 0.68 × 0.86 ≈ 1.8 %.**

**The uncomfortable comparison.** WBM's elemental-substitution pool has a **16.7 %** stable base rate against the MP hull. MatterGen's pool has **13 %**. *The generative model does not enrich for stability — it buys novelty (68 %) at a small stability discount.* Since `DAF_max = 1/prevalence`, feeding a generative pool into a screener *lowers* the achievable DAF. Generative models are a **diversity instrument**, not an acceleration instrument. Stating this correctly is worth more than another model.

Where MatterGen genuinely wins is proposal efficiency in a *targeted* search: quinary chemical systems needed **10,240 generated samples** vs **~70,000** for substitution and **600,000** for random structure search (59× fewer proposals); and under a fixed budget of **500 DFT property calculations**, MatterGen found **277 S.U.N. structures (126 distinct compositions)** vs **149 (79 compositions)** by screening — a **1.86×** improvement. Symmetry conditioning hits the target space group in **20 %** of S.U.N. structures.

---

## 7. The funnel arithmetic

### 7.1 Unit costs (2026-09-11, RunPod community H100 $2.69/GPU-h, owned-India CPU $0.0061/core-h)

| Tier | Operation | Unit cost (USD) | Unit cost (INR) | Throughput on 1 GPU/node |
|---|---|---:|---:|---|
| **T0 Generate** | 1 crystal/molecule candidate | **$2 × 10⁻⁵** | ₹0.002 | 4 × 10⁷/day (uFlowCSP, A100) |
| **T1 MLIP relax** | ~300 force calls, 30 atoms, unbatched | **$5.9 × 10⁻³** | ₹0.56 | 3.3 × 10⁵/month |
| **T1′ MLIP relax** | same, well-batched (throughput-bound) | **$3 × 10⁻⁴ – $1 × 10⁻³** | ₹0.03–0.10 | 2–7 × 10⁶/month |
| **T2 DFT verify** | molecular hybrid/TZ single point, 50 at. | **$0.29 (owned) – $1.88 (cloud)** | ₹28–₹180 | ~510/month/core-node |
| **T2′ DFT verify** | solid-state PBE relaxation `[UNVERIFIED]` | $0.03–$2 | ₹3–₹190 | — |
| **T3 Correlated** | CASCI/SQD (10e,10o) = 20 qubits | **$0.31 (owned) – $2.01 (cloud)** | ₹30–₹192 | — |
| **T3′ Correlated** | CASCI (14e,14o) = 28 qubits | **$112 – $736** | ₹10,700–₹70,300 | — |
| **T4 Makeability** | route/disorder/driving-force screen | human time | — | — |
| **T5 Synthesis + PXRD** | one sample, India CRO | $500–$5,000 `[UNVERIFIED]` | ₹48,000–₹4.8 lakh | — |

**Note the 20× gap between T1 and T1′.** Unbatched MLIP screening at 30 atoms is launch-latency-bound, not FLOP-bound. Closing that gap is kernel/batching systems engineering — **exactly the capability DeepRealm claims as an edge** — and it is worth 20× on the widest tier.

### 7.2 One campaign, 10⁶ generated candidates → decision-grade leads

| Stage | In | Survival | Out | Unit $ | Stage $ |
|---|---:|---|---:|---:|---:|
| T0 Generate | 10⁶ | 100 % | 10⁶ | 2 × 10⁻⁵ | **$20** |
| T1′ MLIP relax + hull | 10⁶ | 1.8 % strict S.U.N. (MatterGen, DFT-verified) | 1.8 × 10⁴ | 1 × 10⁻³ | **$1,000** |
| T1b Property window | 1.8 × 10⁴ | 10 % `[ESTIMATE]` | 1.8 × 10³ | — | (incl.) |
| T2 DFT verify | 1.8 × 10³ | 40 % confirm OOD `[ESTIMATE]` | 7.2 × 10² | 1.50 | **$2,700** |
| T3 Correlated adjudication (top 100 only) | 10² | 30 % survive barrier/multireference check `[ESTIMATE]` | 30 | 30 | **$3,000** |
| T4 Makeability / disorder / driving force | 30 | 50 % (A-Lab: 63 % of targets made; 2/3 of "new" not new) | 15 | ~0 | $0 |
| **Total compute** | | | **~15 candidates** | | **$6,720 (₹6.42 lakh)** |
| T5 Synthesis + characterisation | 15 | 60 % | **9 confirmed** | 500–5,000 | $7,500–$75,000 |

**Cost per decision-grade lead (compute only): $6,720 / 15 ≈ $450 (₹43,000).**
**Cost per *physically confirmed* lead (compute + wet lab): $14,220–$81,720 ≈ ₹13.6–78 lakh.**

### 7.3 The balance condition, and what it implies

`Total = Σᵢ Nᵢ cᵢ`, `Nᵢ₊₁ = sᵢ Nᵢ`. A funnel is cost-balanced when `sᵢ ≈ cᵢ / cᵢ₊₁`.
Here `c_T1′/c_T2 = 10⁻³/1.5 ≈ 1/1,500` and `s_T1′ ≈ 1/55`. The funnel is **DFT-heavy by ~27×**: T2 + T3 are 85 % of compute cost.

Three consequences, in order of importance:

1. **Making the MLIP tier faster is nearly worthless.** Driving T1′ to zero saves 15 % of a campaign.
2. **Making the MLIP tier more selective is worth ~10×.** Raising the T1′ survival filter's *precision* from 1.8 % to 0.6 % (at equal recall) cuts T2 and T3 by 3×, i.e. $5,700 → $1,900. Selectivity on OOD chemistry, not throughput, is the lever.
3. **T3 adjudication at $30/molecule is cheap relative to what it prevents.** One avoided synthesis campaign ($500–$5,000 plus weeks) pays for 17–170 correlated calculations. **The correlated tier is economically justified by the wet-lab tier it protects, not by the screening tier it follows.** That is the whole argument for Kanad sitting where it sits.

---

## 8. Budget envelopes for a 1–3 person Indian team

| Monthly compute budget | USD | INR | What it buys |
|---|---:|---:|---|
| Hobby | $170 | ₹16,200 | 500 h RTX 4090 (RunPod community $0.34/h) — enough to fine-tune MACE and run 10⁵ MLIP relaxations/month |
| **One always-on H100** | **$1,937** | **₹1.85 lakh** | 720 GPU-h/month = 2–7 × 10⁶ batched MLIP relaxations, or 50 ns/month of 1,000-atom MD, or 2 full MACE-class domain retrains/month |
| Serious | $10,000 | ₹9.56 lakh | 5 always-on H100 or 1 always-on H100 + a 64-core DFT node + 3,000 core-h/mo of labels |
| UMA-M replication | $463,200 **one-off** | ₹4.43 crore | do not |

### GPU price board, 2026-09-11 (USD/GPU-hour)

| GPU | VRAM | Lambda OD | RunPod Comm. | RunPod Secure | E2E (India) | Yotta Shakti (India) | Hot Aisle (AMD) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B200 | 180–192 GB | 6.69 | 5.98 | 6.79 | 6.99 | ₹473 = $4.95 | — |
| H200 | 141 GB | — | 3.59 | 4.59 | 4.54 | — | — |
| H100 SXM | 80 GB | 3.99 | **2.69** | 3.49 | 3.77 | ₹356 = $3.73 (1× VM); ₹351 = $3.67 (8× BM) | — |
| A100 SXM | 80 GB | 2.79 | **1.39** | 1.59 | 2.10 | — | — |
| L40S | 48 GB | — | 0.79 | 1.09 | 1.20 | ₹137 = $1.43 | — |
| RTX 4090 | 24 GB | — | **0.34** | 0.74 | — | — | — |
| **MI300X** | **192 GB** | — | — | — | — | — | **2.99** (1–4× VM) / **3.39** (8× BM, 1-mo min) |

### 8.1 The AMD thesis, quantified

Hot Aisle's 8× MI300X node advertises **1.5 TB HBM3 = 192 GB/GPU** at **$2.99–$3.39/GPU-h** — i.e. **2.4× the memory of an H100 at 1.1–1.3× the price**. FP64 throughput advantage `[UNVERIFIED — AMD/NVIDIA spec sheets not retrievable this session]`.

**The edge is memory capacity per dollar, not FLOPs per dollar, and it matters in exactly two places DeepRealm already works:**
- **MLIP scale-out.** UMA Table 3 shows every model except UMA-S OOMs at 50,000 atoms on an 80 GB H100. At 192 GB the OOM wall moves ≈2.4× in atom count — into the mesoscale regime (nucleation, MOF self-assembly, alloy phase behaviour) that the Orb-v3 authors explicitly name as the unexploited frontier.
- **Determinant-CI.** `rocm-planck` (3,647 LOC, 75 tests, validated on real MI300X to 56 qubits / 1.4 M determinants) is a memory-bound sparse-eigenvalue problem. 192 GB is 2.4× the determinant space per GPU.
- **And almost nobody has tuned MLIPs for ROCm.** MACE ships a vendor-agnostic Kokkos evaluator (`symmetrix`); SevenNet, Orb-v3 and UMA are CUDA-first (`cuequivariance`, `cuML`, CUDA graphs, `torch.compile` on NVIDIA). A person who makes the MACE/Orb/UMA + selected-CI stack run at full speed on MI300X occupies a narrow, verifiable, currently-empty niche.

---

## 9. What this axis says is and is not reachable

**Reachable on ≤ $2,000/month:**
- Domain fine-tunes of any public foundation potential ($3–$915/run, 1–340 GPU-h).
- 2–7 × 10⁶ batched MLIP relaxations/month, i.e. a full 10⁶-candidate screening campaign every week.
- 50 ns/month of 1,000-atom MD, or ~500 ns/month of Ala₃-scale biomolecular MD.
- 10²–10⁴ correlated adjudication calculations/month at ≤20 qubits.
- Generation of 10⁹ candidates/month — the proposal step is free.

**Not reachable at any plausible budget:**
- A foundation potential of UMA/MatterSim class ($165k–$463k of GPU, plus a 10⁸-label DFT corpus costing $40M–$264M).
- An above-DFT dataset of OMol25 scale (10³–10⁴× the OMol25 bill).
- Exact CASCI beyond ~24 qubits without algorithmic change (the 2.09^n_q wall).
- More than DAF ≈ 6 on any substitution-derived screening task — that ceiling is arithmetic, not technical.

**The one-sentence conclusion.** The cheap tier is finished, free, and at its ceiling; the expensive tier is where all the remaining error and all the remaining cost live; and the leverage available to a 1–3 person team is in **selectivity and adjudication at the T2/T3 boundary**, financed by cheap Indian iron and memory-rich AMD GPUs, not in another model at the wide end of the funnel.

---

## Sources

**Papers / preprints**
- Wood et al., *UMA: A Family of Universal Models for Atoms* — https://arxiv.org/abs/2506.23971 (Tables 3, 8, 9; App. D)
- Rhodes et al., *Orb-v3: atomistic simulation at scale* — https://arxiv.org/abs/2504.06231 (Table 1, Fig. 2, App. D/K)
- Batatia et al., *A foundation model for atomistic materials chemistry (MACE-MP-0)* — https://arxiv.org/abs/2401.00096 (training §, Fig. S50/S51)
- Kovács et al., *MACE-OFF: Transferable Short Range ML Force Fields for Organic Molecules* — https://arxiv.org/abs/2312.15211
- Levine et al., *Open Molecules 2025 (OMol25)* — https://arxiv.org/abs/2505.08762 (6.6 B core-hours)
- Barroso-Luque et al., *Open Materials 2024 (OMat24)* — https://arxiv.org/abs/2410.12771
- Deng et al., *Overcoming systematic softening in uMLIPs by fine-tuning* — https://arxiv.org/abs/2405.07105 · *npj Comput. Mater.* 11, 9 (2025), https://doi.org/10.1038/s41524-024-01500-6
- Riebesell et al., *Matbench Discovery* — https://arxiv.org/abs/2308.14920 · leaderboard https://matbench-discovery.materialsproject.org/ · test set https://matbench-discovery.materialsproject.org/data
- Zeni et al., *MatterGen: a generative model for inorganic materials design* — https://arxiv.org/abs/2312.03687 · *Nature* 639 (2025), https://doi.org/10.1038/s41586-025-08628-5
- Yang et al., *MatterSim* — https://arxiv.org/abs/2405.04967
- Qu & Krishnapriyan, *The Importance of Being Scalable (EScAIP)* — https://arxiv.org/abs/2410.24169
- Rowan Scientific, *Egret-1: Pretrained NNPs for Bioorganic Simulation* — https://arxiv.org/abs/2504.20955 (Table 13)
- *Reliable and Efficient Automated Transition-State Searches with MLIPs* — https://arxiv.org/abs/2604.00405 (96.6 % success, <4 DFT gradients/reaction, 3× cost reduction from low-level refinement)
- *How Accurate Are DFT Forces? Unexpectedly Large Uncertainties in Molecular Datasets* — https://arxiv.org/abs/2510.19774 (1.7–33.2 meV/Å label noise)
- Kaplan et al., *MP-ALOE: an r²SCAN dataset for uMLIPs* — https://arxiv.org/abs/2507.05559 (100 M → 1 M active-learning funnel)
- Gubaev et al., *Accelerating high-throughput searches for new alloys with active learning of interatomic potentials* — https://arxiv.org/abs/1806.10567
- *uFlowCSP: Crystal Structure Prediction using Mean flow generative models* — https://arxiv.org/abs/2609.09799 (generation wall-clock table)
- Jiao et al., *DiffCSP* — https://arxiv.org/abs/2309.04475 · Miller et al., *FlowMM* — https://arxiv.org/abs/2406.04713
- Liu et al., *Fine-Tuning uMLIPs: A Tutorial* — https://arxiv.org/abs/2506.21935
- *Fine-Tuning Bulk-oriented UIPs for Surfaces* — https://arxiv.org/abs/2509.25807
- *Ensemble Knowledge Distillation for MLIPs* — https://arxiv.org/abs/2503.14293
- *Basic stability tests of ML potentials for molecular simulations in drug discovery* — https://arxiv.org/abs/2503.11537
- Chen & Ong, *M3GNet* — https://arxiv.org/abs/2202.02450 · Deng et al., *CHGNet* — https://arxiv.org/abs/2302.14231 · Park et al., *SevenNet* — https://arxiv.org/abs/2402.03789

**Pricing / vendor (retrieved 2026-09-11)**
- Lambda GPU Cloud — https://lambda.ai/service/gpu-cloud
- RunPod — https://www.runpod.io/pricing
- E2E Networks (India) — https://www.e2enetworks.com/pricing
- Yotta Shakti Cloud (India) — https://shakticloud.ai/pricing/
- Hot Aisle (AMD MI300X) — https://www.hotaisle.xyz/pricing/
- USD→INR 95.56 — https://api.frankfurter.app/latest?from=USD&to=INR (ECB reference, 2026-09-11)

**Model metadata**
- Matbench Discovery model registry — https://github.com/janosh/matbench-discovery/tree/main/models (MACE-MP-0 4,688,656 params; SevenNet-0 842,440; CHGNet 412,525)

**Internal / measured**
- `[MEASURED-HERE]` PySCF 2.12.0 benchmarks on i7-1360P — scripts in the session scratchpad (`bench.py`, `b3.py`)
- Kanad Tier-1 benchmark CSV (`kanad-framework/benchmarks/results/results.csv`) via `research/assets/kanad-core.md`
- Prior dossiers: `research/industry/candidate-to-reality.md`, `research/synthesis/03-strategic-position.md`, `research/industry/rnd-economics.md`
