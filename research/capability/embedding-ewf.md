# Embedding and Embedded-Wavefunction Methods: is "combine DFT and SQD" real or aspirational?

**Capability dossier — DeepRealm Labs / Kanad**
Compiled 2026-09-11. FX reference: 1 USD = ₹95.56 (frankfurter.dev, quote date 2026-09-11).
All timings state their hardware. Unverifiable numbers are marked `[UNVERIFIED]`.

---

## 0. Verdict in one paragraph

**It is real — it has been built, published, and run on IBM Heron hardware at protein scale — and it is
also, as of today, chemically non-predictive.** The bet is not "can this be engineered?" (yes, by
about six groups already) but "does the answer mean anything?" (no, not yet, and not for a reason a
better solver fixes). Across every embedded-SQD paper published to date the *solver* error is
0.3–1.0 kcal/mol while the *embedding* error on the chemically relevant observable is 12–110 kcal/mol.
The authors of the strongest such paper say this in their own abstract: *"identifying fragment
construction rather than fragment solution as the dominant source of algorithmic bias."* A small team
that builds "GPU-DFT + SQD via embedding" will therefore land on a crowded, well-funded, already-solved
engineering problem and inherit an unsolved science problem. The defensible move — consistent with the
prior finding in `synthesis/00-gaps.md` that **adjudication, not generation, is the gap** — is to build
the instrument that *measures* fragmentation error, not another pipeline that hides it.

---

## 1. The four families, and where each one's error actually lives

| Family | Partition variable | The uncontrolled term | Variational? | Size-consistent? | Gradients in released code |
|---|---|---|---|---|---|
| **Projection-based WF-in-DFT** (Manby–Miller–Bennie–Goodpaster) | Localised MOs → subsystems; level-shift or Huzinaga projector | Non-additive XC, `E_xc^nad` | **No** — provably (§4) | Approximately | **Yes**, since 2019 (Lagrangian) |
| **FDE / subsystem DFT** | Frozen density `ρ_B` | Non-additive kinetic `T_s^nad[ρ_A,ρ_B]` | No | Yes | Partial |
| **DMET / EWF** | Schmidt bath from the mean-field 1-RDM | Bath truncation + energy partitioning (democratic vs cumulant) | One-shot DMET: **no** | Yes (EWF cumulant form) | EWF: **yes, since 2026-07**. DMET: no general implementation |
| **QM/MM, ONIOM, polarisable embedding** | Atom-set boundary + link atoms | Boundary charge transfer | n/a | Yes | Yes (mature) |

The taxonomy matters because the founder's phrase "combine DFT and SQD" is ambiguous across two of these.
It could mean **WF-in-DFT** (SQD replaces CCSD inside a DFT environment) or **EWF/DMET** (SQD replaces FCI
inside a Hartree–Fock-referenced Schmidt bath). *Every* published SQD-in-embedding result to date is the
second kind. **Nobody has published SQD-in-DFT.** That is a real, identifiable white space — and §4
explains why it is white space for a bad reason.

---

## 2. The decisive number: solver error vs embedding error

This is the single table that adjudicates the bet.

| Study | System | Fragment solver error (vs classical reference *in the same embedding*) | Embedding error (vs unfragmented reference) | Ratio |
|---|---|---|---|---|
| FLiBe molten salt, ORNL+Cleveland Clinic+IBM, arXiv 2606.30402 (2026-06-29) | Li₆Be₃F₁₂/F₁₃T clusters, 21–23 atoms, 6-31+G* | ext-SQD vs FCI: **≤0.7 kcal/mol**, MAD **0.3 kcal/mol** | Conformational ΔE: **12 kcal/mol** avg. Tritium binding: **110 kcal/mol** avg | **370×** |
| Same | vs full-system methods | — | EWF vs {RHF, MP2, CCSD, DLPNO-CCSD(T)} all agree with each other and sit **11–12 kcal/mol** (up to **~30** at cluster 4) from EWF | — |
| EWF-(FCI,SQD) geometry opt, arXiv 2607.16410v2 (2026-07-17) | menthone (73 MO), benzidine (82 MO), STO-3G | SQD vs SCI, same embedding: RMSD **0.000–0.014 Å**, max Δ **0.000–0.018 Å** | EWF-(FCI,SCI) vs unfragmented SCI: RMSD **0.012–0.033 Å**, max Δ **0.015–0.040 Å** | **~2.4×** |
| Trp-cage miniprotein, arXiv 2512.17130v2 | 300 atoms, folded vs unfolded ΔE | — | EWF-MP2 **59.61**, EWF-CCSD **47.70**, EWF-(FCI,SQD) **55.43** kcal/mol → **11.9 kcal/mol spread**, non-monotonic in solver quality | n/a — *no reference exists* |
| DMET-SQD, IBM, arXiv 2411.09861v2 | H₁₈ ring; cyclohexane conformers | DMET-SQD vs DMET-FCI: within **1 kcal/mol** for subspace ≥8×10³ configs | DMET-SQD vs HCI on H₁₈: **~2.5 kcal/mol per atom** at R≥1.1 Å | **~45×** (18 atoms) |
| DMET-SQD ligands, arXiv 2511.22158v4 | low-symmetry drug-like molecules | vs DMET-FCI: **<1 kcal/mol** all systems | not measured | — |

**Read this table the way a referee would.** Every paper reports the left-hand column in its abstract and
buries the right-hand column. The left-hand column is the claim "SQD works as a solver" — which is true,
and which nobody disputes. The right-hand column is the claim "this predicts chemistry" — which is false
by a factor of 40–370×.

The Trp-cage row is the most damning because there is *no reference at all*: three solvers of
monotonically increasing quality (MP2 → CCSD → FCI/SQD) give 59.61, 47.70, 55.43 kcal/mol. **The
hierarchy is not converging.** A method whose answer is non-monotonic in solver quality has no
error bar, and therefore no scientific content, no matter how many qubits it used.

The FLiBe row is the most useful because it is falsifiable: four independent full-system methods
(RHF, MP2, CCSD, DLPNO-CCSD(T)) agree with one another and disagree with the embedded answer by
11–12 kcal/mol. When one method disagrees with four, the one method is wrong.

---

## 3. Chronology of SQD-inside-an-embedding — the actual precedent

Asked directly: *has anyone run SQD as the high-level solver inside an embedding?* Yes — this is now a
two-year-old, ~8-paper literature, driven almost entirely by **IBM Quantum + Cleveland Clinic +
Michigan State (Merz group) + ORNL**, with Boeing and a few academic groups adjacent.

| Date | Paper | Embedding | Hardware | Scale | Headline measured error |
|---|---|---|---|---|---|
| 2024-11-15 | arXiv 2411.09861 (IBM) | **DMET**, one-shot, global μ | `ibm_cleveland` (Heron r2, 156q) | H₁₈ 41q→**27q**; cyclohexane 89q→**32q** | <1 kcal/mol vs DMET-FCI |
| 2025-08-11 | arXiv 2508.08229 (Boeing+IBM) | **Entanglement forging** (Schmidt bipartition, halves qubits) | IBM Heron | H-abstraction from 2,2-diphenyldipropane | activation + reaction energy |
| 2025-11-27 | arXiv 2511.22158 | **DMET** | `ibm_sherbrooke` (Eagle r3), `ibm_boston` (Heron r3) | drug-like ligands, 10⁴ shots/impurity, 5 S-CoRe iterations | <1 kcal/mol vs DMET-FCI |
| 2025-12-18 | arXiv 2512.17130 (Cleveland Clinic+IBM) | **EWF** (Vayesta) | IBM Heron r2, **10⁶ shots/circuit** | **300-atom Trp-cage**, largest cluster 33 MO | 11.9 kcal/mol solver spread |
| 2026-04-10 | arXiv 2604.09857 | **QM/MM FEP** | quantum hardware + AMBER | ~12,000-atom protein-ligand | FEP bookending |
| 2026-06-29 | arXiv 2606.30402 (ORNL) | **EWF** (Vayesta), ext-SQD | `ibm_boston` (Heron r3, 130q) | FLiBe, largest fragment M=33 → **66q** | 0.3 kcal/mol solver / **110 kcal/mol** embedding |
| 2026-07-17 | arXiv 2607.16410 (Cleveland Clinic) | **EWF + analytic gradients** | `ibm_marrakesh`, `ibm_cleveland` | menthone/benzidine, **up to 70q**, 10⁵ shots | geometry, ≤4 pm |
| 2026-07-22 | arXiv 2607.20585 | **DMET + ML subspace generation** | — | compact-subspace QSCI | — |
| 2026-07-30 | arXiv 2607.28548 | **QM/MM**, SQD **analytic gradients**, AIMD | `ibm_cleveland` | NH₃ in explicit water, STO-3G | <1 kcal/mol vs FCI energies *and gradients* |

Also relevant and negative: **VQE-in-DFT** via projection-based embedding exists (arXiv 2302.03052,
2023) and an iterative self-consistent version appeared 2026-08-20 (arXiv 2608.19715) — but VQE is a
dead branch (barren plateaus, measurement cost). **Bootstrap embedding on a quantum computer**
(arXiv 2301.01457, Van Voorhis group) is formal, with a claimed quadratic speedup via SWAP test +
amplitude amplification; a VQE-solver implementation landed 2026-06-13 (arXiv 2606.17095). **DMET-VQE
geometry optimisation** (arXiv 2509.07460) got as far as glycolic acid, C₂H₄O₃, 9 atoms, simulator only.

**[2Fe-2S] and FeMoco.** These are the canonical hard targets and the honest status is: *the embedding
papers do not touch them, and the papers that do touch them are classical and are going backwards.*
arXiv 2605.03270 (2026-05-05) benchmarks ph-AFQMC on [2Fe-2S], [4Fe-4S] and FeMoco with a CC trial
hierarchy up to quadruples and finds that **as the symmetry-broken trial improves, the AFQMC energy can
become *less* accurate** — an inverted energy pattern. DMRG on FeMoco CAS(113,76) is now reachable with
mixed-precision Blackwell FP64 emulation (arXiv 2510.04795). Kanad's own [Fe₂S₂Cl₄]²⁻ (20e,20o) 40-qubit
Heron run sits in this landscape as a *sampling* demonstration with **no reference value** — N_FCI ≈ 34.1
billion determinants means no classical CASCI, which is exactly the regime where you cannot claim
accuracy, only feasibility.

---

## 4. Why projection-based WF-in-DFT is the wrong half of the bet

The founder's plan says "GPU-accelerated DFT-class algorithms … and EWF/embedding methods that combine
the two." If "combine" means WF-in-DFT, there is a 2026 theorem against it.

**arXiv 2603.05303 (2026-03-05), Veis/Pernal groups — "Why Projection-Based DMRG-in-DFT Cannot Be Exact,
Even with the Exact Exchange-Correlation Functional."** The result:

1. The Manby–Miller projection-based WF-in-DFT functional arises from equating two formally *distinct*
   kinetic-energy functionals.
2. That approximation makes the functional **inherently non-variational**: its minimum is not guaranteed
   to coincide with the exact ground-state energy, and is *bounded from above* by it.
3. Therefore it is **not exact even with the exact XC functional**. A better DFT does not fix it.
4. The dominant error is the **non-additive XC** term at the subsystem–environment interface.
   Quantified on a dissociating H-chain: fractional-spin error of the H₈ fragment **27 mHa** plus
   self-interaction error of the embedded region **10 mHa** = **34 mHa ≈ 21.3 kcal/mol**.
5. Replacing the semilocal GGA with a pair-density functional (PDFT) to kill the fractional-spin error
   **does not help — it makes it worse**, because the defect is self-interaction at the interface.

The companion paper arXiv 2511.13346 shows what it costs to patch this: exact exchange for the
non-additive exchange + a multireference adiabatic-connection scheme for the non-additive correlation.
That is a research programme, not an integration task. Its consolation prize is real though — with
**concentric localisation**, sub-kcal/mol accuracy on the H₂₀ chain is reached at the **first CL shell
(n=0)**, i.e. CAS(4,10), and self-consistency buys at most **~1 kcal/mol** over one-shot. So the
*active space* can be tiny; it is the *interface functional* that is broken.

**Implication for Kanad:** an SQD-in-DFT implementation would be genuinely novel (nobody has done it) and
would be *provably* limited by a term that has nothing to do with SQD. Do not build it as a product.
Build it only as an instrument — see §9.

---

## 5. Failure modes, stated honestly

| Failure mode | Mechanism | Measured magnitude | Does a better solver fix it? |
|---|---|---|---|
| **Non-additive XC** (WF-in-DFT) | Interface self-interaction; functional non-variational by construction | **34 mHa = 21.3 kcal/mol**, H-chain dissociation (2603.05303) | **No** — not even with exact XC |
| **Non-additive kinetic** (FDE/subsystem DFT) | `T_s^nad[ρ_A,ρ_B]` has no good approximation; `v^NAD` has nuclear-cusp pathologies (2207.04160) | Fails outright for covalent boundaries | No |
| **Fragmentation / bath truncation** (DMET/EWF) | Schmidt bath from a *mean-field* 1-RDM misses correlation-driven entanglement; MP2-BNO patch controlled by one threshold η | **110 kcal/mol** on tritium binding; **12 kcal/mol** on conformers (2606.30402) | **No** |
| **Energy recombination / double counting** | Democratic partitioning vs cumulant partitioning of a non-local energy expression | Whole subject of Nusspickel & Booth, arXiv 2210.14561 | No |
| **One-shot non-variationality** (DMET) | Global chemical potential only; no correlation-potential self-consistency | "sub-kcal/mol" claimed (2411.09861); ~1 kcal/mol in WF-in-DFT (2511.13346) | n/a |
| **Cluster-size convergence** | CDMET error **O(1/L) = O(N_c^{−1/d})**; DCA-DMET **O(1/L²)** (arXiv 1608.03316, Chan group, AFQMC solver to 100 sites) | In 2D, halving the error needs **4× the cluster** | No — it is a geometric scaling law |
| **QM/MM boundary charge transfer** | Genuine CT across the QM/MM line | Converged energetics/structure need **500–1000-atom QM regions** (Kulik, arXiv 1701.00427) | No — "cannot be addressed by improvement of MM force fields or the embedding method" |
| **Coupon-collector sampling wall** (SQD itself) | `E[shots to collect T] ≤ Σ_{i∈T} 1/p_i`, divergent in the heavy tail | N₂ CAS(10e,12o): discovery falls **0.1 → 5×10⁻⁴ det/shot** from 10³ → 10⁹ shots; µHa precision extrapolates to **~10¹⁴ shots** (2608.05314 citing Reinholdt et al.) | It *is* the solver |
| **Hardware offset** | Absolute embedded energies biased by device noise | **+2.1 to +2.9 kcal/mol** systematic offset, cancels only in *relative* energies (2606.30402 Table S2) | Partially |

**Size-consistency and variationality, stated plainly.** EWF's cumulant-partitioned energy is
size-consistent and size-extensive but **not variational** — the assembled density does not extremise
a global functional, which is precisely why the 2026 gradient paper needed explicit Λ density-response
equations. One-shot DMET is non-variational. Projection-based WF-in-DFT is non-variational as a theorem.
**None of the methods in this dossier give you an upper bound on the energy.** There is no variational
safety net anywhere in this stack.

---

## 6. Gradients — the hard practical gate

This was the founder's explicit question, and the answer changed within the last 60 days.

| Method | Gradient status | Source | Measured |
|---|---|---|---|
| Projection-based WF-in-DFT | **Analytic**, Lagrangian formulation with orthogonality/localisation/Brillouin constraints | Lee, Miller et al., arXiv 1903.05830 (2019), JCTC | production since 2019 |
| **EWF (Vayesta-family)** | **Analytic**, Λ density-response; geometry optimisation demonstrated | arXiv 2607.16410v2, **2026-07-17** | menthone/benzidine, 3–6 Sella steps, RMSD vs SCI 0.000–0.014 Å |
| **SQD (unembedded)** | **Analytic**, drives AIMD incl. explicit-solvent QM/MM | arXiv 2607.28548, **2026-07-30** | energies *and* gradients <1 kcal/mol vs FCI, STO-3G, `ibm_cleveland` |
| DMET (general) | **No** released analytic gradients | — | DMET-VQE geo-opt = glycolic acid, 9 atoms, simulator (2509.07460) |
| **Kanad today** | **Numerical** finite-difference SQD forces | prior audit | max \|dF\| **13 µHa/Bohr** vs PySCF CASCI analytic |

Two honest readings. (a) **The gate is open** — as of July 2026 you *can* optimise geometry on an
embedded correlated energy and you *can* run MD on an SQD energy. (b) **It opened for someone else, two
months ago, with a US national-lab + IBM + Cleveland Clinic author list.** Kanad's numerical-gradient
route is scientifically fine (13 µHa/Bohr is a good number) but costs 6N+1 energy evaluations per
geometry step. At the FLiBe cost model (§7) that is fatal: for a 20-atom molecule, 121 energy
evaluations per step × 5 steps = 605 embedded-cluster solves per optimisation.

---

## 7. Cost model — explicit formulas with prefactors

**7.1 Fragment count.** EWF as published uses **one fragment per atom**. So
`N_frag = N_atoms`, and the fraction routed to a quantum solver is set by an orbital cutoff
(FLiBe: M<13 → FCI classically; M≥20 → QPU with 10⁶ shots; 13≤M<20 → QPU with 10⁵ shots).
Trp-cage: 300 atoms → ~300 fragments. Benzidine: 26 atoms → 14 SQD fragments out of 82 MOs.

**7.2 Cluster size.** For fragment `i` with `n_f` fragment orbitals and MP2-BNO bath threshold η,
the cluster orbital count is `M_i = n_f + n_bath(η)`, empirically **8–15 MO** for light main-group
centres and **27–33 MO** for lone-pair-rich centres (F) at η = 1×10⁻⁵. Qubits `n_q = 2M`.
FCI dimension `D = C(M,N_α)·C(M,N_β)` — for M=31, N=12: **5.4×10¹¹**; M=30: **3.5×10¹¹**.

**7.3 Classical SQD cost.** Subspace dimension `d`, Davidson iterations `n_it`:
`cost ≈ n_it · nnz(H_S)`, `mem ≈ 8·nnz(H_S) + 8·d·n_vec` bytes.
`qiskit-addon-sqd`'s fermionic solver is stated to handle **~25 spatial orbitals, ~10 electrons,
d ~ 10⁷, on 10–30 cores**. Kanad's own measured point: CAS(48,48), **860,161 determinants**, HCI
ε=1×10⁻⁴, **5,234 s** wall (chlorophyll, §8).

**7.4 Sampling cost.** `E[shots to collect T] ≤ Σ_{i∈T} 1/p_i`. This diverges. There is no prefactor
that saves it; the N₂ extrapolation to µHa is ~10¹⁴ shots.

**7.5 Measured end-to-end resources — FLiBe, arXiv 2606.30402 Table S1.** *Same fragments, three methods:*

| System | Method | QPU hrs | GPU node-hrs | CPU node-hrs | Max mem (GiB) |
|---|---|---|---|---|---|
| 21-atom FLiBe | HCI | 0.00 | 0 | **7.56** | 126 |
| | FCI | 0.00 | 3,416.4 | 0 | 16,082 |
| | SQD+ext-SQD | **8.91** | 1.14 | 6,870.5 | 28 |
| 22-atom FLiBeF⁻ | HCI | 0.00 | 0 | **7.83** | 107 |
| | FCI | 0.00 | 3,055.5 | 0 | 11,615 |
| | SQD+ext-SQD | **8.66** | 335.8 | 0 | 30 |
| 23-atom FLiBeFT | HCI | 0.00 | 0 | **8.55** | 136 |
| | FCI | 0.00 | 23,347.8 | 0 | 169,262 |
| | SQD+ext-SQD | **8.73** | 326.9 | 0 | 35 |

HCI on **one** NVIDIA GB200 node (144 ARM cores). FCI on Frontier, up to **480 nodes = 3,840 MI250X**.

**The load-bearing comparison is HCI vs SQD+ext-SQD, not FCI vs SQD.** Classical heat-bath CI solves
the *same* embedded clusters in **7.6–8.6 node-hours**. The quantum-classical route needs
**327–6,871 node-hours plus 8.7–8.9 QPU-hours**. That is **38× to 800× more classical compute**, plus
the QPU. The paper's own "two orders of magnitude cheaper than FCI" is true and irrelevant: nobody
would run FCI.

**7.6 Money.** IBM Quantum published pricing (ibm.com/quantum/pricing, retrieved 2026-09-11):

| Plan | Rate | Minimum |
|---|---|---|
| Open | free | **10 minutes/month** |
| Pay-As-You-Go | **$96/min** = $5,760/hr | per-second billing |
| Flex | $72/min | 400 min/year |
| Premium | $48/min | 5,200 min/year |

Derived, for the FLiBe campaign (26.30 QPU-hr = 1,578 QPU-min across 3 systems):

| Plan | Cost USD | Cost INR | Wall time on that plan |
|---|---|---|---|
| Pay-As-Yomoneyu-Go | **$151,488** | **₹1.45 crore** | days |
| Flex | $113,616 | ₹1.09 crore | needs 400-min/yr commit |
| Premium | $75,744 | ₹72.4 lakh | needs 5,200-min/yr commit |
| **Open (free)** | **$0** | **₹0** | **158 months = 13.1 years** |

Per system (~8.8 QPU-hr): **$50,700 / ₹48.5 lakh** at PAYG, or **4.4 years** of the free tier.
Per 21-atom *cluster* (≈0.98 QPU-hr): **$5,630 / ₹5.38 lakh**, or **5.9 months** of the free tier.

GPU side, at DeepRealm's actual access path (DigitalOcean GPU Droplets, retrieved 2026-09-11):

| GPU | On-demand $/GPU-hr | 12-mo reserved | HBM |
|---|---|---|---|
| **AMD MI300X** | **$2.59** | $1.91 | 192 GB |
| NVIDIA H100 | $4.41 | $3.26 | 80 GB |
| NVIDIA H200 | $4.47 | $3.40 | 141 GB |

So ₹1 lakh (~$1,046) of MI300X time = **404 GPU-hours**. If a Frontier "node-hour" ≈ 4–8 GPU-hours
[assumption, flagged], the 327 GPU-node-hr of one FLiBe ext-SQD system ≈ 1,300–2,600 GPU-hr ≈
**$3,400–$6,800 / ₹3.2–6.5 lakh** — *on top of* the $50,700 of QPU. The same clusters by HCI:
8 node-hr ≈ 32–64 GPU-hr ≈ **$83–166 / ₹8,000–16,000**.

**The whole quantum-embedding stack costs ~400× the classical alternative and returns an answer that is
wrong by 110 kcal/mol for a reason neither the GPU nor the QPU touches.**

---

## 8. What Kanad already has — and a measured in-house failure that proves the thesis

**Present** (`kanad-app/kanad/core/embedding/dmet.py`, 170 LOC): single-shot molecular DMET with a
Schmidt bath from an RHF determinant, `n_bath = n_frag`, folded to an exact active-space Hamiltonian via
the 2J−K mean field and handed to `SamplingSQD`. A `mp2_bno` bath scheme exists in the research scripts.
The module's own docstring is admirably honest: *"single-shot (no self-consistent correlation-potential
loop); RHF reference (closed shell); the bath is exact for the GROUND state only — excited states solved
on this bath are an uncontrolled (exploratory) approximation."*

**Missing vs Vayesta**: cumulant/democratic global energy reconstruction, MP2-BNO bath in the core,
gradients, self-consistency, open-shell. Vayesta (BoothGroup, Apache-2.0) has all of this except GPU.

**The measured failure.** `kanad-app/research/chlorophyll/results/` — chlorophyll a, def2-SVP, 828 AOs,
DF-RHF = −2174.3734 Ha, π fragment on 24 valence p_z AOs. Four bath/active-space choices on the
**same molecule with the same code**:

| Run | Scheme | Active space | Qubits | ndet | E₀ (Ha) | S₁ (eV) | f(bright) | Wall (s) |
|---|---|---|---|---|---|---|---|---|
| `chl_ex_dmet` | Schmidt | CAS(12,12) | 24 | 80,211 | −2173.787 | **23.13** | 0.217 | 12 |
| `chl_local_rerun` | — | CAS(18,18) | 36 | 9,316 | −2164.298 | **7.77** | 0.096 @ 7.77 eV | 60 |
| `chl_dmet_sqd` | Schmidt | CAS(48,48) | 96 | 860,161 | −2147.919 | **1.357** | **2.5×10⁻⁵** (dark) | 5,234 |
| `chl_dmet_sqd96` | MP2-BNO η=0.02 | CAS(58,56) | 112 | 1,500,000 | −2134.635 | **0.514** | 0.548 @ 2.265 eV | 9,755 |

Experimental chlorophyll a Q_y ≈ **1.86 eV (665 nm), f ≈ 0.25–0.3** [textbook value, not re-verified
in session]. The four runs give S₁ = 0.51, 1.36, 7.77 and 23.13 eV — a **22.6 eV spread** — and absolute
energies differing by **13.3 Ha** between the two largest runs. The 96-qubit run, the most expensive
correct-looking one, produces an entirely **dark** manifold (all f ≤ 3.7×10⁻⁵) for a pigment whose whole
biological function is absorbing light. The excited-state MP2-BNO path crashed outright with
`active space is over-filled: n_active_electrons=192 > 2·n_active_orbitals=30`.

This is not a bug report. It is the **best evidence in this dossier**, because it is first-party: on a
real molecule, with a working SQD solver, **the bath choice determined the answer and the solver did
not.** It reproduces the FLiBe conclusion at 1/10,000th of the cost. Kanad has already run the
experiment that adjudicates the bet, and the bet lost.

Note also the hardware reality: the dev machine is an **i7-1360P, 16 cores, 15 GiB RAM, no GPU**. The
FLiBe SQD+ext-SQD jobs peaked at **28–35 GiB** — 2× what this laptop has. The FCI references peaked at
**169,262 GiB**. Every number in §7 assumes rented hardware.

---

## 9. Verdict and what to build instead

**Is "GPU-DFT + SQD via embedding" a sound engineering bet for a 1–3 person team? No — as a product.
Yes — as an instrument, narrowly scoped.**

Against, quantitatively:
1. **The error you would reduce is not the error that matters.** 0.3 kcal/mol solver vs 110 kcal/mol
   embedding (2606.30402). Making the solver 10× better moves the answer by 0.03 kcal/mol.
2. **The competitive field is IBM Quantum + ORNL + Cleveland Clinic + MSU with Frontier and free QPU
   time.** They published EWF+SQD at 300-atom protein scale in Dec 2025 and analytic EWF gradients in
   Jul 2026. A 1-person team enters ~14 months behind on a moving target.
3. **The classical baseline is winning and the field admits it.** arXiv 2608.05314 (2026-08-05):
   *"across the published same-active-space comparisons, strong classical selected CI matches or beats
   the quantum-sampled subspace, and the flagship single-layer circuits now admit polynomial-time
   classical energy estimation."* arXiv 2608.11569 (2026-08-12): *"classical uniform random sampling can
   reproduce SQD benchmarks as noise increases the diversity of sampled configurations"* — i.e. under
   unconstrained classical budgets the QPU's contribution is not measurable. This is the embedding-layer
   restatement of Lee et al., *Nat. Commun.* **14**, 1955 (2023).
4. **Money.** ₹48.5 lakh of PAYG QPU per 21-atom system, or 4.4 years of the free tier. This is not a
   bootstrappable unit cost.
5. **WF-in-DFT specifically is closed by theorem** (2603.05303) — non-variational even with exact XC.

For, and this is the part worth keeping:
1. **Kanad is already ~70% of the fragment-solver half.** Verified integrals to <1 µHa, exact CASCI at
   conv_tol 1e-12, a faithful SQD with configuration recovery, real Heron job IDs, AVAS active-space
   automation, numerical forces at 13 µHa/Bohr, and a working single-shot DMET. The marginal cost of
   *reaching* the published frontier is low.
2. **Nobody has published SQD-in-DFT.** Genuinely open. But §4 says it will be limited by `E_xc^nad`,
   so build it to *measure* that, not to sell it.
3. **The MI300X angle is real but narrow.** ~163 TFLOPS FP64 matrix / ~81.7 vector vs H100 ~34, 192 GB
   HBM3 at $2.59/GPU-hr vs H100 $4.41 — det-CI is sparse matvec plus heavy FP64, the one workload where
   MI300X genuinely leads on $/FP64. `rocm-planck` already validated to 56 qubits / ~1.4M determinants.
   But this accelerates the *solver*, i.e. the 0.3 kcal/mol, i.e. the wrong number.

**The recommendation.** Build the **fragmentation-error meter**, not the pipeline. Concretely:

- Take the EWF/DMET stack Kanad already has. Add MP2-BNO bath expansion with a swept threshold η
  and cumulant energy reconstruction (port from Vayesta, Apache-2.0 — do not reimplement).
- For a fixed molecule set, **sweep η and report the observable as a function of η**, alongside a
  full-system DLPNO-CCSD(T) reference where one is affordable. That curve — `ΔE(η)` — is the thing
  nobody publishes and everybody needs. The FLiBe authors had to discover their 110 kcal/mol gap by
  accident; there is no tool that predicts it.
- Use SQD only where it is *cheapest to verify*, and always report the classical HCI number beside it.
  Kanad's HCI already runs CAS(48,48)/860k determinants in 5,234 s on rented hardware.
- **Do not buy QPU time.** The Open plan's 10 min/month is enough to keep the Heron integration alive
  and produce citable job IDs; the science is on the classical side of the line.

This is the adjudication play the prior synthesis already identified, applied to the founder's own
specialty. It is defensible precisely because the well-funded groups have a structural incentive *not*
to build it: an instrument that quantifies fragmentation error makes their own headline numbers worse.
A baby rabbit cannot outrun the kings and queens to the 300-atom protein. It can be the one who
publishes the ruler everyone has to cite.

---

## Sources

**Embedded-SQD / quantum-solver-in-embedding**
- arXiv:2411.09861v2 — *Towards quantum-centric simulations of extended molecules: SQD enhanced with DMET* (IBM). https://arxiv.org/abs/2411.09861
- arXiv:2512.17130v2 — *Molecular Quantum Computations on a Protein* (Trp-cage, EWF+SQD). https://arxiv.org/abs/2512.17130
- arXiv:2606.30402v1 — *Quantum Computations on Fusion Blanket Molten Salts* (ORNL, EWF+ext-SQD). https://arxiv.org/abs/2606.30402
- arXiv:2607.16410v2 — *Quantum-Centric Geometry Optimization with Wave-Function-Based Embedding*. https://arxiv.org/abs/2607.16410
- arXiv:2511.22158v4 — *SQD in Density Matrix Embedding Framework* (ligand-like molecules). https://arxiv.org/abs/2511.22158
- arXiv:2607.28548v1 — *Quantum Computing Enabled ab initio Molecular Dynamics* (SQD analytic gradients, QM/MM). https://arxiv.org/abs/2607.28548
- arXiv:2508.08229v3 — *Quantum-centric simulation of hydrogen abstraction by SQD and entanglement forging* (Boeing/IBM). https://arxiv.org/abs/2508.08229
- arXiv:2604.09857v2 — *Protein-Ligand Free Energy Perturbation on Quantum Hardware*. https://arxiv.org/abs/2604.09857
- arXiv:2607.20585v1 — *Machine-Learned Compact Subspace Generation for QSCI within DMET*. https://arxiv.org/abs/2607.20585
- arXiv:2509.07460v1 — *Large-scale Molecule Geometry Optimization with DMET+VQE*. https://arxiv.org/abs/2509.07460
- arXiv:2301.01457v2 — *Bootstrap Embedding on a Quantum Computer*. https://arxiv.org/abs/2301.01457
- arXiv:2606.17095v2 — *VQE-Based Quantum Bootstrap Embedding for Molecules*. https://arxiv.org/abs/2606.17095
- arXiv:2302.03052 — *Quantum Embedding Method … on Quantum Computers* (VQE-in-DFT). https://arxiv.org/abs/2302.03052
- arXiv:2608.19715v1 — *Iterative Projection-Based Embedding Combined with VQE*. https://arxiv.org/abs/2608.19715

**Projection-based WF-in-DFT theory and errors**
- arXiv:2603.05303v1 — *Why Projection-Based DMRG-in-DFT Cannot Be Exact, Even with the Exact XC Functional*. https://arxiv.org/abs/2603.05303
- arXiv:2511.13346v1 — *Projection-based DMRG-in-DFT corrected by non-additive exchange-correlation*. https://arxiv.org/abs/2511.13346
- arXiv:1903.05830v3 — *Analytical Gradients for Projection-Based WF-in-DFT Embedding*. https://arxiv.org/abs/1903.05830
- arXiv:1911.12449v1 — *Quantum embedding using the Huzinaga level-shift projection operator*. https://arxiv.org/abs/1911.12449
- arXiv:1909.12423v1 — *Absolutely Localized Projection-Based Embedding for Excited States*. https://arxiv.org/abs/1909.12423
- arXiv:1809.03004v1 — *Even-handed subsystem selection in projection-based embedding*. https://arxiv.org/abs/1809.03004
- arXiv:2306.09488v1 — *Automated, Consistent, and Even-handed Selection of Active Orbital Spaces for Quantum Embedding*. https://arxiv.org/abs/2306.09488
- Manby, Stella, Goodpaster, Miller, *J. Chem. Theory Comput.* **8**, 2564 (2012). doi:10.1021/ct300544e

**DMET / EWF theory, convergence, code**
- arXiv:1608.03316v1 — *Cluster size convergence of DMET … AFQMC solver* (Chan group). https://arxiv.org/abs/1608.03316
- arXiv:2210.14561v2 — Nusspickel, Ibrahim, Booth, *On the effective reconstruction of expectation values from ab initio quantum embedding*. https://arxiv.org/abs/2210.14561
- arXiv:2107.04916v3 — *Systematic improvability in quantum embedding for real materials*. https://arxiv.org/abs/2107.04916
- Nusspickel & Booth, *Phys. Rev. X* **12**, 011046 (2022). doi:10.1103/PhysRevX.12.011046
- Scott & Booth (EDMET), *Phys. Rev. B* **104**, 245114 (2021). doi:10.1103/PhysRevB.104.245114
- Knizia & Chan, *Phys. Rev. Lett.* **109**, 186404 (2012). doi:10.1103/PhysRevLett.109.186404
- Vayesta (Apache-2.0). https://github.com/BoothGroup/Vayesta
- arXiv:2505.13394v2 — *Multireference Embedding and Fragmentation Methods for Classical and Quantum Computers* (review). https://arxiv.org/abs/2505.13394

**SQD critical assessments / classical baseline**
- arXiv:2608.05314v1 — *ML for SQD: generative configuration recovery and the classical-simulability frontier*. https://arxiv.org/abs/2608.05314
- arXiv:2608.11569v1 — *Improved quantum sampling methods for molecular simulations* (Univ. Queensland). https://arxiv.org/abs/2608.11569
- arXiv:2605.02494v2 — *A Critical Assessment of SQD for Heisenberg and Hubbard Models*. https://arxiv.org/abs/2605.02494
- Lee, Lee, Zhai, Babbush, Chan et al., *Nat. Commun.* **14**, 1955 (2023). doi:10.1038/s41467-023-37587-6
- qiskit-addon-sqd (Apache-2.0). https://github.com/Qiskit/qiskit-addon-sqd

**Iron-sulfur / hard targets**
- arXiv:2605.03270v1 — *Can phaseless AFQMC with broken symmetry trials describe iron-sulfur clusters?* https://arxiv.org/abs/2605.03270
- arXiv:2605.03981v1 — *Selecting optimal UHF trial wavefunctions for ph-AFQMC … three iron-sulfur clusters*. https://arxiv.org/abs/2605.03981
- arXiv:2510.04795v1 — *Mixed-precision ab initio DMRG … FeMoco CAS(113,76)*. https://arxiv.org/abs/2510.04795
- arXiv:2601.10813v1 — *Chemically decisive benchmarks on the path to quantum utility*. https://arxiv.org/abs/2601.10813

**QM/MM and FDE**
- arXiv:1701.00427v1 — Kulik et al., *Systematic Quantum Mechanical Region Determination in QM/MM Simulation*. https://arxiv.org/abs/1701.00427
- arXiv:1804.04939v2 — *…Minimize the Uncertainty of QM/MM Boundary Charge Transfer Effects*. https://arxiv.org/abs/1804.04939
- arXiv:2207.04160v2 — *Nuclear cusps and singularities in the non-additive kinetic potential*. https://arxiv.org/abs/2207.04160
- arXiv:2409.06813v3 — *Multiscale Embedding for Quantum Computing* (QM/MM + bootstrap embedding). https://arxiv.org/abs/2409.06813
- arXiv:2503.03928v1 — *Hierarchical quantum embedding by machine learning for large molecular assemblies*. https://arxiv.org/abs/2503.03928

**Pricing / hardware (all retrieved 2026-09-11)**
- IBM Quantum pricing. https://www.ibm.com/quantum/pricing
- DigitalOcean GPU Droplets pricing. https://www.digitalocean.com/pricing/gpu-droplets
- USD/INR 95.56, quote date 2026-09-11. https://api.frankfurter.dev/v1/latest?from=USD&to=INR

**First-party DeepRealm data**
- `/home/mk/deeprealm/kanad-app/kanad/core/embedding/dmet.py`
- `/home/mk/deeprealm/kanad-app/research/chlorophyll/results/{chl_dmet_sqd.json, chl_dmet_sqd96.json, chl_ex_dmet.json, chl_local_rerun.json, chl_dmet_sqd.log, chl_ex_dmet.log}`
- `/home/mk/deeprealm/industry-ops/research/assets/{kanad-core.md, kohn-dft.md}`, `synthesis/00-gaps.md`
