# THE ACCURACY LAW — which method is actually good enough for which property

*DeepRealm Labs capability dossier. Compiled 2026-09-11. Every number below carries a unit and a
source. Numbers I could not verify from a primary source are marked `[UNVERIFIED]`.*

---

## 0. Headline

**Compute is not the binding constraint for most of the exploration space. Accuracy is.** For 8 of
the 19 properties audited below there is *no* method at any price that reaches decision-grade
accuracy, and for another 6 the only method that clears the bar costs 10^2–10^5 CPU-hours per data
point — which means the property can be *adjudicated* one candidate at a time but never *screened*.

The single most important structural fact: **the accuracy ladder is not monotone in cost.** On
Fe(II) spin-state gaps, CCSD(T) (MAE 0.49 eV vs diffusion Monte Carlo) is *twice as bad as CCSD*
(0.20 eV) and four times worse than a $5-of-CPU HF-PBE density-corrected calculation (0.12 eV)
[Song 2018]. Buying a more expensive method is not a strategy. Knowing *which* method is right for
*which* property is the strategy — and that knowledge is what this file encodes.

---

## 1. The unit ladder, and what "decision-grade" means

Chemical accuracy convention, exact:

| 1 kcal/mol | = 1.59360 mHa | = 0.043364 eV | = 349.755 cm⁻¹ | = 4.184 kJ/mol |
|---|---|---|---|---|
| 1 eV | = 23.0605 kcal/mol | 1 kJ/mol | = 0.2390 kcal/mol | |
| 13 kJ/mol ("TM chemical accuracy") | = 3.107 kcal/mol | 0.05 eV (QUEST threshold) | = 1.153 kcal/mol | |

Decision thresholds are **not** 1 kcal/mol everywhere. They are set by the derivative of the
decision with respect to the number. At T = 298.15 K:

- `RT = 0.5925 kcal/mol`
- `RT·ln10 = 1.3642 kcal/mol` → **one order of magnitude in any equilibrium or rate constant**
- 1 pKa unit = 1.3642 kcal/mol; 1 V (one-electron redox) = 23.0605 kcal/mol
- an error ε in a barrier changes the rate by `exp(ε/RT)`: ε = 1.36 → 10×; ε = 3.0 → 158×;
  ε = 11.3 (the CCSD(T) spin-gap error) → 1.9 × 10⁸×
- an error ε in a binding free energy changes K_d by `exp(ε/RT)`: ε = 1.73 → 18.5×; ε = 2.44 → 61.5×
- an error ε in a migration barrier changes ionic conductivity by `exp(ε/k_BT)`; at 300 K,
  k_BT = 0.02585 eV, so ε = 0.10 eV → **48× in σ**

**Working definition used throughout:** a method is **decision-grade** for a property if its MAE
against a *trusted external reference* is below the threshold at which the decision the property
feeds would flip. It is **triage-only** if it ranks correctly but cannot size. It is **not usable**
if the systematic error exceeds the dynamic range of the property.

---

## 2. The method ladder and its cost law

Formal scaling with number of basis functions N (n_occ occupied, n_vir virtual):

| Tier | Method | Formal cost | Practical prefactor note |
|---|---|---|---|
| 0 | GFN2-xTB / ML potential | O(N³) / O(N) | µs–ms per structure; MLIP inference ~10⁻³ s/atom |
| 1 | GGA/meta-GGA DFT | O(N³)–O(N⁴) | with density fitting + screening ≈ O(N²·⁵) in practice |
| 2 | Hybrid DFT | O(N⁴) | exact-exchange build dominates; 3–10× a GGA |
| 3 | MP2 / RI-MP2 | O(N⁵) | RI cuts prefactor ~5–10×, not the exponent |
| 4 | Double-hybrid DFT | O(N⁵) | = hybrid + one MP2 step |
| 5 | CCSD | O(n_occ² n_vir⁴) ≈ O(N⁶) | |
| 6 | CCSD(T) | O(n_occ³ n_vir⁴) ≈ O(N⁷) | the (T) step is non-iterative but memory-bound |
| 6' | DLPNO-/LNO-CCSD(T) | ~O(N) asymptotically | prefactor enormous; threshold-dependent error 0.05–2 kcal/mol |
| 7 | CASSCF/CASCI(n,m) | `C(m, n/2)²` determinants | see table below |
| 8 | NEVPT2/CASPT2 | CASSCF + up to 4-RDM | 4-RDM storage is m⁸ |
| 9 | FN-DMC | O(N³) per sample | **200 000–400 000 core-hours per compound** for 25 meV [Song 2018] |

Active-space combinatorics (the hard wall Kanad already lives against):

| CAS | determinants | CI vector, fp64 |
|---|---|---|
| (6e,6o) | 4.00 × 10² | — |
| (10e,10o) | 6.35 × 10⁴ | — |
| (16e,16o) | 1.656 × 10⁸ | 1.33 GB |
| (20e,20o) | **3.413 × 10¹⁰** | 273 GB |
| (24e,24o) | 7.31 × 10¹² | 58 500 GB |

(The (20e,20o) figure reproduces exactly the 34.1-billion-determinant claim in the DeepRealm
[Fe₂S₂Cl₄]²⁻ Heron run — that number is correct.)

### Measured wall-clock, this machine

Hardware: 13th Gen Intel Core i7-1360P, 12 cores / 16 threads, 15 GB RAM, no GPU.
Software: PySCF 2.12.0, Python 3.13.11, cc-pVDZ, linear (H₂O)_n chains, 3.0 Å spacing.
Measured 2026-09-11, this session.

| n | N_bf | n_elec | t(RHF) s | t(CCSD) s | t((T)) s |
|---|---|---|---|---|---|
| 1 | 24 | 10 | 1.96 | 11.33 | 1.36 |
| 2 | 48 | 20 | 1.94 | 14.58 | 5.24 |
| 3 | 72 | 30 | 6.59 | 42.91 | 18.38 |
| 4 | 96 | 40 | 8.05 | 112.93 | 44.43 |

Local log–log exponents over the last doubling (N = 48 → 96): CCSD ≈ N^2.95, (T) ≈ N^3.08;
over N = 72 → 96: CCSD ≈ N^3.36, (T) ≈ N^3.07. **The asymptotic N⁶/N⁷ laws do not bite below
~150 basis functions** — interpreter overhead, integral transformation and DIIS dominate. Quoting
"N⁷" for a 30-atom molecule therefore overstates cost by an order of magnitude. Anchoring the true asymptote at the largest measured point gives
`t_(T) ≈ 5.9 × 10⁻¹³ · N⁷ seconds` on this CPU → N = 200 ⇒ 2.1 h; N = 400 ⇒ 11 days.
Treat that as an upper bound (the anchor point is pre-asymptotic).

The n = 5 case (N_bf = 120) was **still running after 16 minutes of wall-clock** when this dossier
was closed, against 157 s total for n = 4 — i.e. **≥6× cost for a 1.25× increase in N**, a local
exponent ≥ 8. On a 15 GB laptop with 9 GB already committed, the practical wall is **memory, not the
formal exponent**: the CCSD amplitude array scales as n_occ²·n_vir², and once it no longer fits in
cache-friendly memory the measured exponent exceeds the theoretical one. Any cost model DeepRealm
quotes to a customer must state the RAM, not just the core count.

---

## 3. Property by property

### 3.1 Atomisation energies, reaction energies, thermochemistry

**(i) Decision bar.** 1 kcal/mol to predict an equilibrium constant to better than a factor of 4.7;
1.36 kcal/mol for one decade in K_eq. For total atomisation energies (TAEs) of molecules that
routinely exceed 1000 kcal/mol, a *relative* error of 0.1 % already breaches 1 kcal/mol
[Raisuddin 2025].

**(ii) Measured errors.** GMTKN55 (1505 data points, 55 subsets; Goerigk 2017). WTMAD-2 absolute
values, reconstructed from Santra & Martin's ratios against M06-2X, whose absolute WTMAD-2 is
4.79 kcal/mol:

| Method | rung | WTMAD-2 (kcal/mol) |
|---|---|---|
| LDA (SPW92) | 1 | 22.7 |
| PBE-D3BJ | 2 | 10.4 |
| B97-D3BJ | 2 | 8.6 |
| SCAN-D3BJ | 3 | 8.0 |
| B3LYP-D3BJ | 4 | 6.5 |
| PBE0-D3BJ | 4 | 6.6 |
| B97M-V | 3 | 6.4 |
| M06-2X | 4 | 4.79 |
| ωB97X-V | 4 | 4.0 |
| **ωB97M-V** | 4 | **3.3** |
| revDSD-PBEP86-D4 | 5 | 2.35 |
| **ωB97M(2)** | 5 | **2.20** |

GSCDB137 (137 datasets, 8377 entries, 2025): main-group thermochemistry MAEs "typically fall
between 1 and 5 kcal/mol, indicating that even the best hybrid functionals still fail to reach
chemical accuracy (1 kcal/mol) for most sets"; double hybrids cut the mean error ~25 % vs the best
hybrids. Wavefunction tier: DLPNO-CCSD(T) and localised ph-AFQMC both achieve RMSD < 1 kcal/mol
against W4/experiment across 259 main-group molecules, with maximum deviations held under
2 kcal/mol — ozone the sole outlier [Rudshteyn 2024].

**(iii) Failure modes.** Multireference systems (O₃, C₂, BN, FOOF): post-CCSD(T) contributions
reach 10+ kcal/mol. Once the functional is good, dispersion-correction quality becomes the limiting
error — D4 measurably beats D3BJ at the double-hybrid level.

**(iv) Best affordable.** ωB97M-V/def2-QZVP for anything under ~80 atoms (3.3 kcal/mol, hybrid
cost); revDSD-PBEP86-D4 (2.35 kcal/mol) when a double hybrid fits; DLPNO-CCSD(T)/CBS when a single
number has to be defended (<1 kcal/mol, ~10²–10³ core-hours for 50 atoms).

### 3.2 Reaction barrier heights

**(i) Bar.** 1.36 kcal/mol = one decade in rate. For selectivity between two competing pathways,
what matters is ΔΔG‡, where errors partially cancel; 1 kcal/mol is the usual working target.

**(ii) Measured.** BH9 (898 barrier heights, 91 functionals; Prasad 2022), MAD in kcal/mol:

| Functional | MAD | Functional | MAD |
|---|---|---|---|
| PBE | 7.41 | PBE0 | 2.66 |
| PBE-D3BJ | 10.09 | r²SCAN0 | 2.12 |
| r²SCAN | 6.61 | TPSS0 | 2.86 |
| TPSS | 6.51 | PBE32 (32 % HFX) | 2.18 |
| TPSSh | 4.68 | ωB97X-D | 1.50 |
| r²SCAN-D3BJ | 7.93 | ωB97M(2) | 1.32 |
| PBE0-D3BJ | 4.40 | ωDOD40-PBEP86 | **1.23** |

The optimal exact-exchange fraction for barriers is ~33 %; for reaction energies 30–45 %. **Adding
D3BJ to a GGA makes barriers worse** (PBE 7.41 → 10.09) because the dispersion correction
preferentially stabilises the compact transition state.

Transition-metal barriers, MOBH35 (35 metal-organic barrier heights; Iron & Janes 2019), MAD
kcal/mol: PBE-D3BJ 5.00, B3LYP-D3BJ 3.90, M06-2X 2.90, PBE0-D3BJ 2.70, SCAN0 2.00,
**ωB97M-V 1.70** (best), revDOD-PBEP86-D4 1.80. Surface barriers, SBH17: PBE 11.6 kJ/mol
(2.8 kcal/mol) — but RPA@PBE 84.7 kJ/mol (20 kcal/mol) on the N₂-dissociation subset.

**(iii) Failure modes.** The *reference values themselves* are unstable: re-evaluating MOBH35 with
canonical CCSD(T) shifted the published references by 1.70 kcal/mol RMS, with two outliers at 5.3
and 7.0 kcal/mol; on reaction 9 the errors amplified to **12.3 kcal/mol** in ΔE_r
[Semidalas & Martin 2022]. DLPNO-CCSD(T) itself can deviate ~2 kcal/mol from canonical CCSD(T) when
static correlation is moderate. So "CCSD(T)-quality barrier" is not a safe claim for organometallics
unless the localisation thresholds were tightened and reported.

**(iv) Best affordable.** ωB97M-V (main group and TM, one functional, hybrid cost); ωB97X-D when
analytic Hessians are required for TS optimisation. Do **not** use a dispersion-corrected pure GGA.

### 3.3 Bond dissociation curves and homolytic cleavage

**(i) Bar.** For a BDE feeding a radical mechanism, 1–2 kcal/mol. For a *curve* that will be fitted
to a reactive force field, the shape matters as much as the depth.

**(ii) Measured.** W4-11 contains 83 bond-dissociation processes; best DFT ~2–3 kcal/mol mean with
8–10 kcal/mol maxima. Single-reference CC methods fail progressively along a stretch: RCCSD(T)
becomes non-variational and UCCSD(T) develops a spurious hump. DeepRealm's own N₂ dissociation on
ibm_marrakesh (20 qubits, 5 geometries, 1.0–2.0 Å) reproduced CASCI to ≤ 0.51 mHa = **0.32 kcal/mol
across the whole curve** — a genuinely strong result *within the active space*.

**(iii) Failure modes.** The dominant error for a CAS-based curve is **not** the CI solver, it is
active-space truncation plus basis incompleteness, which is 10–50 kcal/mol in absolute energy and
only partially cancels along a curve. Reporting 0.51 mHa vs CASCI without also reporting the
CASCI-vs-experiment gap is the single most common way to overstate a quantum-chemistry result.

**(iv) Best affordable.** CASSCF+NEVPT2 in an AVAS-selected space for the curve shape (Kanad has
this); DLPNO-CCSD(T) for the asymptote; splice the two.

### 3.4 Spin-state splittings in 3d transition-metal complexes — **the honest failure**

**(i) Bar.** A spin-crossover decision needs ΔE_HS–LS to ~2 kcal/mol (0.09 eV); for *catalysis*,
where the reactive state is picked by the spin ordering, getting the *sign* right is the whole
question.

**(ii) Measured.** Four small-ligand Fe(II) complexes, adiabatic HS–LS gap, referenced to
all-electron fixed-node DMC [Song, Kim, Sim, Benali, Heinonen, Burke, JCTC 2018]:

| Method | MAE (eV) | MAE (kcal/mol) |
|---|---|---|
| HF | 2.88 | 66.4 |
| SVWN (LDA) | 2.81 | 64.8 |
| PBE | 1.69 | 39.0 |
| BP86 | 1.68 | 38.7 |
| TPSS | 1.70 | 39.2 |
| TPSSh | 1.20 | 27.7 |
| B3LYP | 0.68 | 15.7 |
| PBE0 | 0.48 | 11.1 |
| **CCSD(T)** | **0.49** | **11.3** |
| CCSD | 0.20 | 4.6 |
| HF-BP86 (density-corrected) | **0.11** | **2.5** |
| HF-PBE (density-corrected) | 0.12 | 2.8 |
| Self-consistent GGA+hybrid average | 1.28 | 29.5 |
| …RMSD across that functional set | 0.49 | **11.3 (the "functional spread")** |

**The functional spread is 11.3 kcal/mol RMSD, and the range LDA → PBE0 spans 2.3 eV = 53 kcal/mol
on the same four molecules.**

Two further results make the consequence concrete:

- **The spread flips decisions, not just numbers.** Across hundreds of mononuclear octahedral 3d
  complexes, **over one-third change their predicted spin ground state** when the exact-exchange
  fraction is varied over the ordinary range **a_HF ≈ 0.0–0.3** — i.e. within the span from PBE to
  PBE0. (Almost no 4d complexes do; second-row spin-state energetics are markedly less exchange-
  sensitive.) [Kulik group, *PCCP* 2020, DOI 10.1039/d0cp02977g]
- **SCO-95**, 95 experimentally characterised Fe(II) spin-crossover complexes curated from the CSD
  with both low- and high-temperature structures and measured transition temperatures T₁/₂, tested
  against 30 functionals [Kulik group, *J. Chem. Phys.* 2023, DOI 10.1063/5.0157187]: only three
  functionals — B3LYP with a_HF = 0.10, M06-L and TPSSh — predict SCO behaviour for the majority of
  complexes; **MN15-L fails to predict SCO behaviour for every single complex**; double hybrids with
  high a_HF strongly over-stabilise the high-spin state. And even for the three winners, the
  predicted T₁/₂ values, while mutually consistent, **show limited correlation with experiment** —
  the residual is crystal packing and counter-anions, which the gas-phase calculation omits
  entirely.

**(iii) Failure modes.** (a) Self-consistent semilocal DFT has a *density-driven* error — the HS
state gets an anomalously small HOMO–LUMO gap (<1 eV, some as small as 0.4 eV) and the density
itself is wrong. Evaluating the same functional on an HF density (HF-DFT) collapses the GGA error
from 1.68 eV to 0.11 eV. (b) CCSD(T) is *worse than CCSD* here — the perturbative triples amplify
the multireference character; D1 diagnostics are far above the 0.02 reliability threshold.
(c) DMC is the only trustworthy reference and costs **200 000–400 000 core-hours per compound** on
512 Intel KNL nodes for 25 meV.

**(iv) Best affordable.** HF-BP86 or HF-PBE (density-corrected DFT) — **2.5 kcal/mol at pure-GGA
cost**. This is the highest accuracy-per-rupee result in this entire dossier and it is almost
unused in industry. It is also directly implementable on top of Kanad's existing HF.

### 3.5 Redox potentials

**(i) Bar.** 0.05 V to distinguish two candidate redox mediators (≈ 1.15 kcal/mol); 0.1 V for
coarse screening.

**(ii) Measured.** Protein redox potentials, 10 proteins, 500-atom QM cluster models, DFT vertical
reduction energies + Marcus theory, **no calibration**: MAE **0.12 V** (2.77 kcal/mol). The same
systems with QM/MM energies: MAE **0.36 V** (8.3 kcal/mol) [Bim & Kaila-type protocol, JCTC 2026].
The paper states 0.12 V is "only slightly larger than the previously estimated intrinsic DFT error".

**(iii) Failure modes.** Non-polarisable force fields make QM/MM unreliable for charge-changing
processes — a 3× error penalty. Cluster truncation below ~500 atoms introduces errors larger than
the DFT error itself. Reference-electrode and solvation-model choices can shift absolute potentials
by >0.2 V, so only *relative* potentials within one protocol are defensible.

**(iv) Best affordable.** Hybrid DFT on a ≥500-atom cluster from MD snapshots, reported as a
*relative* potential within a congeneric series. Decision-grade for ranking, triage-only for
absolute values.

### 3.6 pKa

**(i) Bar.** 0.5 pKa units to decide a formulation salt form; 1 unit to get the dominant protonation
state right at pH 7.4 (which then gates logD, permeability and every binding calculation
downstream).

**(ii) Measured.** SAMPL6 pKa blind challenge: 24 drug-like molecules, 11 groups, 37 methods.
**Top macroscopic RMSE 0.7–1.0 pKa units** (both QM and empirical methods reached this); a large
number of submissions spanned **1–3 pKa units**. SAMPL7 (22 N-acylsulfonamides): "accuracy remains
unchanged" vs SAMPL6.

**(iii) Failure modes.** SAMPL7's finding is the alarming one: macroscopic pKa values were often
reasonable, but **methods disagreed about which microscopic transitions produced them — sometimes
even on the sign of the free energy change**. A right answer for the wrong microstate propagates a
wrong tautomer into every downstream calculation. Sulfur-containing heterocycles and iodo/bromo
substituents are systematically worse.

**(iv) Best affordable.** Empirical/ML predictor for triage (same accuracy as QM at 10⁻⁶ the cost);
QM microstate enumeration only when the microstate identity is itself the deliverable. 1 pKa unit
= 1.364 kcal/mol, so 0.7–1.0 units is *already* at the thermodynamic limit of what a solvation model
can deliver.

### 3.7 Vertical and adiabatic excitation energies

**(i) Bar.** The community threshold is **0.05 eV = 1.153 kcal/mol** (QUEST's "chemical accuracy"
for excitation energies). To predict a colour to within a perceptible difference you need
~0.1 eV; to assign a spectrum, ~0.2 eV.

**(ii) Measured.** QUEST (1009 excited states, main + chromophore + biomolecule subsets,
aug-cc-pVTZ, vs CC3/CCSDT-quality theoretical best estimates), MAE in eV and % of states within
0.05 eV (%CA):

| Method | MAE (eV) | %CA | Method | MAE (eV) | %CA |
|---|---|---|---|---|---|
| CASSCF | 0.49 | 7.3 | ADC(2) | 0.21 | 10.3 |
| EOM-MP2 | 0.30 | 9.5 | ADC(3) | 0.23 | 8.2 |
| CIS(D) | 0.23 | 15.4 | ADC(2.5) | 0.08 | 40.0 |
| CC2 | 0.15 | 21.4 | CASPT2 | 0.11 | 36.1 |
| CCSD | 0.14 | 21.1 | **SC-NEVPT2** | **0.16** | 16.8 |
| STEOM-CCSD | 0.11 | 29.1 | **PC-NEVPT2** | **0.14** | 26.6 |
| CCSD(T)(a)* | 0.06 | 51.8 | CASPT3 | 0.13 | 43.4 |
| CCSDT-3 | 0.06 | 53.8 | **CC3** | **0.02** | **93.5** |
| | | | CCSDT | 0.02 | 92.1 |

TD-DFT against the same class of references (large organic chromophores): **TD-PBE0 0.34 eV,
CAM-B3LYP 0.25 eV, BMK 0.20 eV**; the best global/range-separated/local hybrids reach
**0.15–0.20 eV**; the best double hybrids (SOS-ωB88PP86, SOS-ωPBEPP86) ≤ 0.15 eV
[Loos & Jacquemin 2024].

Against **experiment**, the same functionals are far worse: TD-PBE0 **0.55 eV**, CAM-B3LYP
**0.59 eV**; an early large-dye study found TD-DFT MAE **0.48 eV with R = 0.60** vs experimental
λ_max. The gap between "0.25 eV vs CC3" and "0.59 eV vs experiment" is the vibronic/solvation/
excited-state-geometry error that a vertical calculation structurally cannot contain.

**(iii) Failure modes.** (a) CCSD *degrades with molecular size* — MAE 0.19 eV (small) → 0.36 eV
(medium) → **0.46 eV (large)**, with a systematic +0.46 eV overestimation; CC2 does not
(0.10 eV for large). Do not use CCSD as a reference for big chromophores. (b) Double excitations:
CC3 and CCSDT errors "can easily reach 1 and 0.5 eV" when %T₁ < 80 %. (c) Charge-transfer states:
global hybrids fail structurally; range separation is mandatory. (d) CASPT2 without the IPEA shift
degrades from 0.11 to 0.28 eV.

**(iv) Best affordable.** Triage: TD-ωB97X-D or CAM-B3LYP (0.20–0.25 eV vs TBE, ~0.6 eV vs
experiment). Decision: CC3 (0.02 eV) where it fits; **PC-NEVPT2 (0.14 eV) for anything
multireference — which Kanad already has, and which is the single most defensible excited-state
capability in the estate.**

### 3.8 Oscillator strengths

**(i) Bar.** A factor of 2 in f is usually enough to call a state bright or dark; for quantitative
extinction coefficients, 20 %.

**(ii) Measured.** Against near-FCI references: the best exchange-correlation functionals reach
**MAE 8 % in the length gauge**; all others fall in the **13–17 %** range. Excited-state dipole
moments: MAEs 0.11–0.62 D depending on method and formalism [Loos & Jacquemin 2021].

**(iii) Failure modes.** Length- vs velocity-gauge disagreement is itself the diagnostic: a gap
above ~20 % means the wavefunction is unconverged.

**(iv) Best affordable.** TD-DFT with a range-separated hybrid, length gauge, reported to one
significant figure. Decision-grade for bright/dark; triage-only for magnitudes.

### 3.9 Band gaps in solids

**(i) Bar.** 0.1–0.2 eV to pick a photovoltaic absorber or an LED emitter; 0.3 eV to sort
metal/semiconductor/insulator.

**(ii) Measured.** Borlido et al., **472 non-magnetic solids, 12 functionals**, MAE (eV) / MAPE (%)
vs experiment: LDA 1.2/50.7, PBE 1.1/46.4, PBEsol 1.1/48.9, SCAN 0.8/38.0, BJ 0.8/36.6,
PBE0 0.8/60.9, HLE16 0.6/32.4, HSE14 0.6/36.0, **mBJ 0.5/29.6**, **HSE06 0.5/30.8**.

**(iii) Failure modes.** The best available functional still has **MAE 0.5 eV = 11.5 kcal/mol** and
~30 % relative error. PBE0 has a *low* MAE (0.8 eV) but the *worst* MAPE (60.9 %) — it is
catastrophically wrong on small-gap materials while looking fine on average. Any screening funnel
that sorts by gap with a percentage criterion must use MAPE, not MAE. Spin-orbit coupling, electron-phonon renormalisation and the optical-vs-fundamental gap
distinction are all uncontrolled in these numbers.

**(iv) Best affordable.** mBJ (semilocal cost, 0.5 eV). HSE06 gives no accuracy gain for ~30× the
cost on this set. G₀W₀ is not evaluated here and its starting-point dependence is a separate
`[UNVERIFIED]` liability.

### 3.10 Magnetic exchange couplings J

**(i) Bar.** A factor of 2 in J, and the correct sign, to assign a magnetic ground state.

**(ii) Measured.** Broken-symmetry DFT systematically overestimates |J|, with the error governed by
the same exact-exchange dependence as spin-state gaps `[UNVERIFIED — no primary MAE table
retrieved]`. State-average DSRG-PT2 on top of DMRG, with AVAS-selected active spaces covering metal
3d/4d and the superexchange ligand orbitals, is reported as delivering "quantitative" J on 21 3d
bimetallic complexes (Inorg. Chem. 2026).

**(iii) Failure modes.** J is a difference of two large numbers (often 10⁴ cm⁻¹ apart) that is itself
10–100 cm⁻¹ — i.e. a 0.03–0.3 kcal/mol observable extracted from a 30 kcal/mol calculation. Nothing
in the semilocal-DFT toolbox has that resolution.

**(iv) Best affordable.** None that is both affordable and decision-grade. **Not usable** except as
sign/ordering triage.

### 3.11 Protein–ligand binding free energies

**(i) Bar.** 1 kcal/mol (a factor of 5.4 in K_d) is the number medicinal chemists will act on;
2 kcal/mol (61×) is not actionable for lead optimisation.

**(ii) Measured — the best number in the field, 2026.** Open Free Energy large-scale collaborative
assessment: **15 pharmaceutical companies, >1700 ligands**, one open-source MIT-licensed RBFE
protocol.

| Dataset | systems | weighted RMSE (kcal/mol) | systems reaching sub-kcal |
|---|---|---|---|
| Public | 58 | **1.73** [1.53, 1.96] | 10 / 58 (17 %) |
| **Private, blinded** | 37 | **2.44** [1.94, 3.06] | **2 / 37 (5 %)** |

1.73 kcal/mol = **18.5× in K_d**; 2.44 kcal/mol = **61.5× in K_d**.

**(iii) Failure modes.** The public-vs-private gap *is* the failure mode: the retrospective number
everyone quotes (≈1.1 kcal/mol for FEP+ on curated congeneric series) is not what the method
delivers on real programme chemistry. The paper's own diagnosis: "performance was system-dependent,
with no single dominant error source… accuracy is primarily influenced by input quality and
transformation type." No amount of compute fixes a wrong protonation state, a wrong binding pose or
a missing water network.

**(iv) Best affordable.** Nothing clears 1 kcal/mol prospectively. **Not usable** for absolute
affinity; **triage-only** for rank-ordering inside a congeneric series.

### 3.12 Solvation free energies

**(i) Bar.** 1 kcal/mol for neutral small molecules; 3 kcal/mol for ions is the practical ceiling.

**(ii) Measured.** MNSol vs experiment, SMD-class implicit solvation: MAD **1.1 kcal/mol** for
neutral solutes. FreeSolv with a physics-descriptor GNN: MAE **0.54 ± 0.04**, RMSE
**0.75 ± 0.03 kcal/mol** — but FreeSolv's own experimental uncertainty is ~0.6 kcal/mol, so this is
at the noise floor. Solvation free energies *of activation* for H-abstraction via tc-PR/COSMO-RS:
**~0.2 kcal/mol**.

**(iii) Failure modes.** Ionic and multiply charged solutes: errors 4–10 kcal/mol, uncontrolled.
Non-aqueous and mixed solvents are far weaker than water. Collapsing the solution conformer ensemble
to one geometry is a silent 1–2 kcal/mol error for flexible solutes.

**(iv) Best affordable.** COSMO-RS or SMD on a conformer ensemble for neutrals — decision-grade.
Anything charged — triage-only.

### 3.13 NMR chemical shifts

**(i) Bar.** ¹H: 0.2 ppm to distinguish two candidate structures; ¹³C: 2 ppm; ¹⁵N: 5 ppm.

**(ii) Measured.** Solid-state GIPAW DFT vs experiment: ¹H MAE **0.49 ppm**, ¹³C **2.3 ppm**,
¹⁵N **5.8 ppm**. A trained ML surrogate (ShiftML3) matches it: 0.53 / 2.4 / 7.2 ppm vs experiment,
and 0.43 / 2.3 ppm vs the DFT it emulates. ¹³C principal-axis-system tensor RMSE: DFT 5.85 ppm,
ML 5.20 ppm.

**(iii) Failure modes.** The ChemPhysChem study of ¹⁵N shift tensors in guanosine dihydrate is the
canonical warning: method uncertainties of **5.6–6.2 ppm** could confidently assign only **1 of 5
sites**, even though the experimental resonance pairs differed by **>6.0 ppm**. The error is the
same size as the signal. This is a general pattern for structure *assignment* from computed shifts.

**(iv) Best affordable.** ML surrogate (ShiftML-class) for ¹H/¹³C at 10⁻⁴ the cost of GIPAW with no
accuracy loss. Decision-grade for ¹H/¹³C organic assignment; **not usable** for ¹⁵N site assignment.

### 3.14 IR / Raman frequencies

**(i) Bar.** 10 cm⁻¹ to assign a band; 30 cm⁻¹ to identify a functional group.

**(ii) Measured.** GSCDB137 puts the typical harmonic-frequency MAE at **~30 cm⁻¹**, with the best
hybrid (PBE0-D4) at **22 cm⁻¹** and the best double hybrid (revDSD-PBEP86-D4) at **10 cm⁻¹**.
Against experimental *fundamentals*, VIBFREQ1295 (1295 modes): a **single global harmonic scaling
factor of 0.9617(3)** gives median |Δν| = **15.9(5) cm⁻¹**; three frequency-region scaling factors
(0.987 below 1000 cm⁻¹, 0.9727 for 1000–2000, 0.9564 above 2000) give median |Δν| = **7.5(5) cm⁻¹**.
The authors state this "sets a lower bound" for scaled-harmonic approaches. Computed harmonic
frequencies from good composite methods sit within 3–4 cm⁻¹ of CCSD(T).

**(iii) Failure modes.** The residual is anharmonicity; better scaling cannot remove it, so
7.5 cm⁻¹ is the floor. Low-frequency modes (<1000 cm⁻¹) are worst — and are exactly the modes
carrying the vibrational free-energy corrections polymorph ranking depends on (§3.18).

**(iv) Best affordable.** B3LYP or ωB97X-D harmonic frequencies with three-region scaling.
Decision-grade for band assignment; triage-only for precise mode positions.

### 3.15 Polarisability and dielectric constant

**(i) Bar.** 5 % on a molecular polarisability to parameterise a polarisable force field; 10 % on a
dielectric constant to screen a gate or capacitor dielectric.

**(ii) Measured.** GSCDB137 (Pol130: 130 small systems, 296 entries; HR46: 46; T144: 144 medium
molecules). Standard mean absolute regularised error (MARE) for **static polarisabilities: 2.4 % on
Pol130, ~1.3 % on HR46 and T144** — Pol130 is harder because it contains spin-polarised and exotic
species. Dipole moments: **~3.5 %**. Under an **oriented external electric field the MARE rises to
8.8 %** — stronger fields amplify functional error.

**(iii) Failure modes.** The energy-best functionals are *not* the response-best functionals:
**ωB97M-V and CF22D "clearly underperform other hybrids" on electric-field properties**, which the
GSCDB137 authors read as evidence of overfitting to energy-based training sets. A functional
selected on GMTKN55 alone is the wrong instrument for a response property. For solids, DFPT
dielectric constants inherit the band-gap error of §3.9 through the sum-over-states, so gap error
and ε error are *correlated* and cannot be treated as independent evidence
`[UNVERIFIED — no primary solid-state ε benchmark retrieved]`.

**(iv) Best affordable.** Molecular polarisabilities: **decision-grade already at hybrid level
(1.3–2.4 %)** — pick the functional on a response benchmark, not an energy benchmark. Field-response
energies and solid dielectric constants: triage-only.

### 3.16 Thermal conductivity

**(i) Bar.** 20 % to select a thermal-interface or thermoelectric material.

**(ii) Measured.** Matbench Discovery's κ_SRME (symmetric relative mean error on mode-resolved
lattice thermal conductivity, scale 0 = perfect to 2 = maximal; methodology of Póta et al. 2024).
Leaderboard as of 2026-07-05: TECE-OAM-RRA-1.0 **0.093**, EquFlashV2 0.094,
EquiformerV3+DeNS-OAM 0.118, PET-OAM-XL 0.119, GRACE-3L-OAM-L 0.121. Older MLIPs exceed 1.0.

**(iii) Failure modes.** κ_SRME ≈ 0.1 means ~10 % error **against the DFT-PBE reference, not against
experiment**. The DFT-BTE reference itself carries its own error vs measured κ, and the whole
chain inherits the phonon-softening bias of §3.17. A 10 % surrogate error on top of an unquantified
20–50 % physics error is not a 10 % prediction.

**(iv) Best affordable.** A top-of-leaderboard uMLIP + phono3py. **Triage-only**, and only for
relative ranking within a chemically similar family.

### 3.17 Ionic conductivity and migration barriers

**(i) Bar.** At 300 K, `σ ∝ exp(−E_a/k_BT)` with k_BT = 0.02585 eV, so **0.06 eV error = 10× in σ;
0.10 eV = 48×**. To claim a superionic conductor you need E_a to ±0.05 eV.

**(ii) Measured.** Universal MLIPs against DFT-NEB: **MACE MAE 0.30 eV, CHGNet 0.39 eV,
M3GNet 0.49 eV**, all **systematically under-predicting** the barrier [Deng et al., npj Comput.
Mater. 2025]. Fine-tuning on system-specific data collapses this: CHGNet NEB barrier MAE
**0.24 → 0.07 eV** (train) and **0.23 → 0.09 eV** (test), with energy MAE 2 meV/atom and force MAE
13 meV/Å. DFT-NEB itself vs experiment for LATP: computed 0.38 eV vs AIMD 0.22–0.28 eV vs
experimental activation energy ~0.28 eV — a **0.10 eV** spread inside the *ab initio* tier alone.

**(iii) Failure modes.** The uMLIP potential-energy surface is **systematically softened**: >90 % of
materials show under-predicted phonon frequencies; the force parity slope is 0.859 instead of 1.
Barriers, surface energies, defect energies and mixing energies are all under-predicted, in the
same direction, for the same reason — the pre-training data is dominated by near-equilibrium
relaxation trajectories. A linear softening correction recovers most of it. Surface energy MAE
0.032 eV/Å².

**(iv) Best affordable.** Out-of-the-box uMLIP: **not usable** (0.30 eV = 10⁵× in σ). Fine-tuned
MLIP on ~10²–10³ system-specific DFT frames: **0.07–0.09 eV — triage-grade, borderline
decision-grade**. This is a real, cheap, defensible workflow and it is the clearest MLIP
opportunity in the whole dossier.

### 3.18 Polymorph energy ranking

**(i) Bar.** The **polymorph window is <7.2 kJ/mol (1.72 kcal/mol) above the global minimum in 95 %
of cases**, and competing forms are routinely separated by **<1 kJ/mol (0.24 kcal/mol)**. That is
the required resolution.

**(ii) Measured.** Seventh CSP blind test, energy-ranking stage with DFT + XDM dispersion:

| Target | rank on electronic energy | rank with vibrational free energy |
|---|---|---|
| XXVII (rigid) | 2nd, <1.5 kJ/mol above min | success |
| XXVIII (Cu complex) | **1st** | success |
| XXXI (agrochemical) form B | 16th, 4.7 kJ/mol | **1st (global min)** |
| XXXII (pharmaceutical) forms A/B | **22nd and 26th**, 6–7 kJ/mol | 5th and 7th, 4.6–5.9 kJ/mol |
| XXXIII (organic salt) form B / A | 1st / 6th (~4.6 kJ/mol) | success |

Earlier PBE0+MBD+F_vib work placed all five experimental polymorphs of blind-test target XXIII
within 4.3 kJ/mol, with the vibrational approximation itself contributing MAD 0.4 kJ/mol
(max 0.8 kJ/mol).

**(iii) Failure modes.** Vibrational free energy is **not optional** — it moved the pharmaceutical
target from rank 22 to rank 5. Its importance grows with the number of rotatable bonds. And the
low-frequency modes that dominate F_vib are exactly the modes with the worst frequency errors
(§3.14). Errors compound rather than cancel.

**(iv) Best affordable.** DFT+XDM or PBE0+MBD electronic energies plus quasi-harmonic vibrational
free energies. Cost: 10³–10⁴ CPU-hours per compound for a full landscape. **Triage-only for
pharmaceuticals** (rank 5 of many is not "predicted"); decision-grade for small rigid molecules.

### 3.19 Adsorption energies on surfaces

**(i) Bar.** **13 kJ/mol = 3.107 kcal/mol = 0.135 eV**, the community's "transition-metal chemical
accuracy" for catalysis, because a scaling-relation-based activity volcano shifts a full order of
magnitude in turnover for ~0.2 eV.

**(ii) Measured.** CE39 (39 experimental adsorption energies on transition-metal surfaces, ZPE-
corrected, spanning >200 kJ/mol), MAD per product formed:

| Method | total | chemisorbed | physisorbed |
|---|---|---|---|
| dhBEEF-vdW@BEEF-vdW (2026) | **11.8 kJ/mol** | 13.4 | 9.1 |
| hBEEF-vdW@BEEF-vdW | 16.9 | — | — |
| RPA@PBE | 16.9 | — | 20.6 |
| BEEF-vdW | 18.8 | — | — |
| optPBE-vdW | — | — | 8.8 |

Before 2026, **no density functional achieved <20 kJ/mol on both subsets simultaneously.**

**(iii) Failure modes.** CO adsorption site preference on Pt(111) is the textbook density-driven
error. RPA@PBE inherits and amplifies PBE's N₂-dissociation failure: **MAD 84.7 kJ/mol** on that
subset of SBH17. Any functional that is good for chemisorption is usually bad for physisorption and
vice versa — the balanced-performance requirement is the real constraint, not the mean.

**(iv) Best affordable.** BEEF-vdW for screening with its built-in error ensemble (which at least
*reports* its own uncertainty); dhBEEF-vdW@BEEF-vdW when a number must be defended. Borderline
decision-grade, for the first time, as of 2026.

---

## 4. What SQD actually buys — and what it does not

DeepRealm's own SQD results on ibm_marrakesh are real and good: naphthalene (16e,16o)/cc-pVDZ,
32 qubits, 30 k shots → **+0.244 mHa (0.153 kcal/mol) vs CASCI**; N₂ across 1.0–2.0 Å, 20 qubits →
**≤0.51 mHa (0.32 kcal/mol) vs CASCI**; forces to 13 µHa/Bohr vs analytic CASCI gradients.

They must be read against the only large-scale systematic SQD benchmark that exists
[Raisuddin, Zhang, Motta & Faulstich, arXiv:2512.01012, Nov 2025], run on **745 W4-11 reactions**
(124 TAE, 83 BDE, 20 ISO, 505 HAT, 13 SN) using **16.85 h of ibm_rensselaer (127-qubit Eagle) plus
724.22 node-hours of the AiMOS supercomputer**:

- Raw SQD total-energy error vs CCSD(T): mean **0.10 → 0.03 E_h (62.7 → 18.8 kcal/mol)** as the
  subspace grows, with outliers to **0.30 E_h (188 kcal/mol)**.
- SQD at 100 % of the CCSD subspace size is **worse than CISD** at comparable subspace size —
  "indicating the sub-optimality of the SQD configurations".
- After GEV extrapolation: mean **0.005 E_h (3.1 kcal/mol)**, outliers to **0.050 E_h
  (31 kcal/mol)**.
- On reaction energies SQD sits **between CISD and CCSD**; only extrapolated SQD reaches
  CCSD-comparable accuracy. It never reaches CCSD(T).
- For nucleophilic substitution, accuracy gets **worse** as the subspace grows.
- Largest circuit: 54 qubits, two-qubit depth 122, 2 638 two-qubit gates, 10⁶ shots.

**The reconciliation:** DeepRealm's 0.244 mHa is the error of the *CI solver inside a fixed active
space*, measured against CASCI in that same space. The RPI/IBM study measures the error of the
*whole method* against CCSD(T) in a real basis. Both are true. The first is a genuine technical
achievement; the second is the number a customer will use. **Any external claim must state which
one it is.** Active-space truncation for a (16e,16o) space on naphthalene omits tens of kcal/mol of
dynamic correlation; the 0.244 mHa does not bound it.

---

## 5. The blunt list — properties with NO affordable decision-grade method

Ranked by commercial consequence:

1. **Protein–ligand binding free energy.** Best-in-world, 2026, blinded, industrial: **RMSE 2.44
   kcal/mol = 61× in K_d**, 2 of 37 systems sub-kcal. Not usable for absolute affinity at any price.
2. **Spin-state splittings in 3d complexes.** Functional spread 11.3 kcal/mol RMSD; CCSD(T) MAE
   11.3 kcal/mol; **>1/3 of 3d complexes flip their predicted ground state over a_HF = 0.0–0.3**;
   on SCO-95 one popular functional (MN15-L) fails on 95 of 95 complexes, and the best three
   correlate only weakly with measured T₁/₂. Only DMC is trustworthy, at 200–400 k core-hours per
   compound. *Partial escape: density-corrected HF-DFT at 2.5 kcal/mol — but note this is validated
   on 4 molecules, not 95.*
3. **Magnetic exchange couplings J.** A 0.03–0.3 kcal/mol observable extracted from a 30 kcal/mol
   calculation. Sign-only.
4. **Band gaps in solids.** Best functional MAE 0.5 eV / MAPE 30 %. No affordable method reaches
   0.2 eV.
5. **Ionic conductivity from uMLIP barriers.** 0.30 eV out-of-the-box = 10⁵× in σ. *Escape:
   system-specific fine-tuning to 0.07–0.09 eV.*
6. **Pharmaceutical polymorph ranking.** Experimental forms at rank 22 and 26 on electronic
   energies; rank 5 and 7 after free-energy corrections. Required resolution ~1 kJ/mol.
7. **Charge-transfer and double excitations.** TD-DFT structurally cannot represent a double
   excitation; CC3 errors reach 1 eV when %T₁ < 80 %.
8. **¹⁵N NMR site assignment in solids.** Method uncertainty 5.6–6.2 ppm vs a 6.0 ppm signal.

And two systemic caveats that apply across the whole table:

- **The references move.** MOBH35's published barriers shifted by 1.70 kcal/mol RMS on
  re-evaluation, with outliers at 5.3, 7.0 and 12.3 kcal/mol. S66x8's references shifted by
  0.1 kcal/mol RMS. A method "validated to 1 kcal/mol" against a reference with 1.7 kcal/mol
  uncertainty is validated to nothing.
- **The ML surrogate inherits and softens.** Matbench Discovery, 2026-07-05 leaderboard: F1 0.925–
  0.931, formation-energy MAE 0.018–0.019 eV/atom, RMSD 0.058–0.060 Å — and **DAF still 6.04–6.08**,
  unchanged across the entire 2025–26 frontier. The 0.018 eV/atom MAE is 36 % of the 0.05 eV/atom
  E_hull decision threshold; that ratio, not the MAE, is why DAF is stuck.

---

## 6. Property × method matrix

Cells are measured MAE against the stated reference. **D** = decision-grade, **T** = triage-only,
**X** = not usable. Costs are order-of-magnitude per data point on commodity CPU.

| Property (decision bar) | MLIP / ML | GGA | Hybrid DFT | Double hybrid | CCSD(T)-class | Multiref (NEVPT2/CASPT2/DMRG) | SQD (Kanad) | Best affordable verdict |
|---|---|---|---|---|---|---|---|---|
| **Thermochem / reaction E** (1.0 kcal/mol) | — | **X** 10.4 (PBE-D3BJ) | **T** 3.3 (ωB97M-V) | **T** 2.2 (ωB97M(2)) | **D** <1.0 (DLPNO/AFQMC) | — | **T** ≈CCSD after extrapolation | DLPNO-CCSD(T)/CBS |
| **Barrier heights** (1.4 kcal/mol) | — | **X** 7.4 (PBE, BH9) | **T** 1.50 (ωB97X-D) | **D** 1.23 (ωDOD40) | **D** ~1 | — | — | ωB97M-V; ωB97X-D for Hessians |
| **TM barriers** (3.1 kcal/mol) | — | **X** 5.0 (PBE-D3BJ) | **D** 1.70 (ωB97M-V) | **D** 1.80 (revDOD-D4) | **T** ±2 (DLPNO drift) | — | — | **ωB97M-V** |
| **Organometallic reaction E** (2 kcal/mol) | — | **X** 4.9 (BP86-D3BJ) | **T** 2.2 (ωB97X-V) | **D** 1.6–1.9 (PWPB95-D4) | **D** ref level | — | — | PWPB95-D4 or r²SCAN-3c (2.9) |
| **Bond dissociation curves** (1 kcal/mol) | **X** softened | **X** | **T** | **T** | **X** near dissociation | **D** in-space | **D** 0.32 vs CASCI | CASSCF+NEVPT2 spliced to DLPNO |
| **Spin-state Δ_HS–LS** (2 kcal/mol) | **X** | **X** 39.0 (PBE) | **X** 11.1 (PBE0) / 15.7 (B3LYP) | — | **X** 11.3 (CCSD(T)) | — | — | **HF-PBE / HF-BP86, 2.5 kcal/mol** |
| **Redox potential** (0.05 V) | — | — | **T** 0.12 V (500-atom cluster) | — | — | — | — | Cluster DFT, relative only |
| **pKa** (0.5 unit) | **T** 0.7–1.0 | — | **T** 0.7–1.0 | — | — | — | — | ML for triage; QM for microstates |
| **Vertical excitations** (0.05 eV) | — | **X** | **T** 0.20–0.34 eV | **T** ≤0.15 eV | **D** 0.02 (CC3) | **T** 0.14 (PC-NEVPT2) | — | CC3 where it fits; **PC-NEVPT2** otherwise |
| **CT / double excitations** (0.1 eV) | — | **X** | **X** | **X** | **X** up to 1 eV | **T** NEVPT2 | — | none clean |
| **Oscillator strengths** (20 %) | — | — | **D** 8–17 % | — | **D** near-FCI | — | — | RSH TD-DFT, length gauge |
| **Band gap, solids** (0.2 eV) | **T** | **X** 1.1 eV (PBE) | **T** 0.5 eV (HSE06) | — | — | — | — | **mBJ, 0.5 eV — triage only** |
| **Magnetic J** (factor 2) | — | **X** | **X** | — | — | **T** SA-DSRG-PT2/DMRG | — | none affordable |
| **Binding free energy** (1 kcal/mol) | **X** | — | — | — | — | — | — | **FEP 2.44 blinded — X** |
| **Solvation ΔG, neutral** (1 kcal/mol) | **D** 0.54 (FreeSolv) | **D** 1.1 (MNSol/SMD) | **D** | — | — | — | — | COSMO-RS / SMD on ensemble |
| **Solvation ΔG, ionic** (3 kcal/mol) | **T** | **T** | **T** | — | — | — | — | triage only |
| **NMR ¹H / ¹³C** (0.2 / 2 ppm) | **D** 0.53 / 2.4 ppm | — | **D** 0.49 / 2.3 ppm (GIPAW) | — | — | — | — | **ML surrogate — same accuracy, 10⁻⁴ cost** |
| **NMR ¹⁵N assignment** (5 ppm) | **X** 7.2 ppm | — | **X** 5.8 ppm | — | — | — | — | none |
| **IR frequencies** (10 cm⁻¹) | — | **T** | **T** 22 cm⁻¹ harmonic / **D** 7.5 cm⁻¹ 3-region scaled | **D** 10 cm⁻¹ | **D** 3–4 cm⁻¹ | — | — | scaled hybrid harmonic |
| **Polarisability (molecular)** (5 %) | — | **T** | **D** 1.3–2.4 % MARE | **D** | **D** | — | — | hybrid chosen on a *response* benchmark |
| **Dielectric const. (solid)** | **T** | **X** | **T** | — | — | — | — | triage only |
| **Thermal conductivity** (20 %) | **T** κ_SRME 0.093 vs DFT | — | — | — | — | — | — | top uMLIP + phono3py, triage |
| **Migration barrier / σ_ionic** (0.05 eV) | **X** 0.30 eV raw / **T** 0.07–0.09 fine-tuned | **T** DFT-NEB ±0.10 eV | — | — | — | — | — | **fine-tuned MLIP-NEB** |
| **Polymorph ranking** (1 kJ/mol) | **X** | **X** | **T** +F_vib (rank 5 of many) | **T** | — | — | — | DFT+XDM/MBD + quasi-harmonic |
| **Adsorption energy** (13 kJ/mol) | **X** softened | **X** 18.8 (BEEF-vdW) | **T** 16.9 | **D** 11.8 (dhBEEF-vdW, 2026) | **T** 16.9 (RPA@PBE) | — | — | BEEF-vdW ensemble → dhBEEF |
| **Stability / E_hull** (0.05 eV/atom) | **T** 0.018 eV/atom, DAF 6.07 | ref | — | — | — | — | — | uMLIP triage; DAF capped at ~6 |

---

## 7. What this means for a one-to-three-person team with Kanad

1. **The properties where Kanad's existing, verified stack is already best-affordable are:
   multireference excitation energies (PC-NEVPT2, 0.14 eV, 26.6 % chemically accurate — beats every
   TD-DFT variant on CT and double excitations) and bond-dissociation curve *shape* in an active
   space (0.32 kcal/mol vs CASCI).** These are two real, defensible niches. Neither is large, but
   both are ones the big players systematically under-serve because they route everything through
   TD-DFT.
2. **The highest accuracy-per-rupee result in this entire dossier is density-corrected DFT
   (HF-DFT) for 3d spin-state gaps: 2.5 kcal/mol at pure-GGA cost, versus 11.3 kcal/mol for
   CCSD(T).** It is four lines of code on top of an existing HF (which `kohn` already has, verified
   to 1.3 × 10⁻¹¹ Ha). It is barely used in industry. This is the cheapest credible differentiator
   available.
3. **The second-cheapest is fine-tuned MLIP-NEB for migration barriers:** 0.23 eV → 0.09 eV on
   ~10²–10³ system-specific DFT frames. This converts a *not usable* property into a *triage-grade*
   one, and it sits exactly at the intersection of the MLIP/GNN work and the GPU capability.
4. **Do not build a DFT engine to compete on thermochemistry.** ωB97M-V at 3.3 kcal/mol WTMAD-2 is
   free in ORCA/Q-Chem/PySCF and the frontier has been flat for five years. GPU acceleration of a
   solved problem earns nothing.
5. **Never quote an SQD error against CASCI without the active-space truncation error beside it.**
   The published large-scale SQD benchmark puts the method between CISD and CCSD on real
   thermochemistry; a customer who discovers that after being shown 0.244 mHa will not come back.
6. **Every deliverable needs an error bar the customer can act on.** BEEF-vdW's built-in ensemble is
   the model to copy: it is not the most accurate functional, but it is the only one that reports
   its own uncertainty, and that is why it survives in catalysis. Adjudication — the prior
   dossiers' conclusion — means shipping a *calibrated* number, not a *precise* one.

---

## Sources

**Benchmarks and primary papers**

- Goerigk, Hansen, Bauer, Ehrlich, Najibi, Grimme, "A look at the density functional theory zoo with
  the advanced GMTKN55 database", *Phys. Chem. Chem. Phys.* **19**, 32184 (2017).
  DOI 10.1039/C7CP04913G. https://www.chemie.uni-bonn.de/grimme/de/software/gmtkn/gmtkn55
- Santra & Martin, "Some Observations on the Performance of the Most Recent Exchange-Correlation
  Functionals for the Large and Chemically Diverse GMTKN55 Benchmark", arXiv:1905.06172 (2019).
  *(source of the WTMAD-2 ratios and the MOBH35 column)*
- Iron & Janes, "Evaluating Transition Metal Barrier Heights with the Latest Density Functional
  Theory Exchange–Correlation Functionals: The MOBH35 Benchmark", *J. Phys. Chem. A* **123**, 3761
  (2019); corrigendum ibid. **123**, 6379 (2019).
- Semidalas & Martin, "The MOBH35 metal-organic barrier heights reconsidered", arXiv:2111.04777.
- Dohm, Hansen, Steinmetz, Grimme, Checinski, "Comprehensive Thermochemical Benchmark Set of
  Realistic Closed-Shell Metal Organic Reactions" (MOR41), *J. Chem. Theory Comput.* **14**, 2596
  (2018). DOI 10.1021/acs.jctc.7b01183
- Maurer, Bursch, Grimme, Hansen, "Assessing Density Functional Theory for Chemically Relevant
  Open-Shell Transition Metal Reactions" (ROST61), *J. Chem. Theory Comput.* **17**, 6134 (2021).
  DOI 10.1021/acs.jctc.1c00659
- Prasad, Wang, Head-Gordon et al., "Benefits of Range-separated Hybrid and Double-Hybrid Functionals
  for a Large and Diverse Dataset of Reaction Energies and Barrier Heights" (BH9), arXiv:2206.02710.
- Rudshteyn et al., "Scalable Ab Initio Electronic Structure Methods with Near Chemical Accuracy for
  Main Group Chemistry", arXiv:2405.01400.
- "Gold-Standard Chemical Database 137 (GSCDB137)", arXiv:2508.13468.
- Kesharwani, Martin et al., "S66x8 Noncovalent Interactions Revisited", arXiv:2208.01500; "The S66
  noncovalent interactions benchmark reconsidered", arXiv:1712.09395.
- Song, Kim, Sim, Benali, Heinonen, Burke, "Benchmarks and Reliable DFT Results for Spin Gaps of
  Small Ligand Fe(II) Complexes", *J. Chem. Theory Comput.* **14**, 2304 (2018).
  DOI 10.1021/acs.jctc.7b01196; preprint arXiv:1708.08425.
- Vennelakanti, Kulik et al., "Assessing the performance of approximate density functional theory on
  95 experimentally characterized Fe(II) spin crossover complexes" (SCO-95), *J. Chem. Phys.* **159**,
  024120 (2023). DOI 10.1063/5.0157187
- Taylor, Kulik et al., "Large-scale comparison of 3d and 4d transition metal complexes illuminates
  the reduced effect of exchange on second-row spin-state energetics", *Phys. Chem. Chem. Phys.*
  **22**, 18374 (2020). DOI 10.1039/d0cp02977g
- Loos, Jacquemin et al., "The QUEST Database of Highly-Accurate Excitation Energies",
  arXiv:2506.11590 (2025); "QUESTDB", arXiv:2011.14675.
- Loos & Jacquemin, "Reference CC3 Excitation Energies for Organic Chromophores: Benchmarking TD-DFT,
  BSE/GW and Wave Function Methods", arXiv:2407.09060.
- Loos & Jacquemin, "Benchmarking TD-DFT and Wave Function Methods for Oscillator Strengths and
  Excited-State Dipole Moments", arXiv:2011.13233.
- Borlido, Aull, Huran, Tran, Marques, Botti, "Large-Scale Benchmark of Exchange–Correlation
  Functionals for the Determination of Electronic Band Gaps of Solids", *J. Chem. Theory Comput.*
  **15**, 5069 (2019). DOI 10.1021/acs.jctc.9b00322; PMC6739738.
  Follow-up: *npj Comput. Mater.* **6**, 96 (2020), DOI 10.1038/s41524-020-00360-0.
- Open Free Energy consortium, "Large-Scale Collaborative Assessment of Binding Free Energy
  Calculations for Drug Discovery Using OpenFE", *J. Chem. Inf. Model.* (2026).
  DOI 10.1021/acs.jcim.6c00089
- Işık, Rustenburg, Mobley, Chodera et al., "Overview of the SAMPL6 pK_a challenge",
  *J. Comput.-Aided Mol. Des.* **35**, 131 (2021). DOI 10.1007/s10822-020-00362-6
- Bergazin, Mobley et al., "Evaluation of log P, pK_a and log D predictions from the SAMPL7 blind
  challenge", *J. Comput.-Aided Mol. Des.* **35**, 771 (2021). DOI 10.1007/s10822-021-00397-3;
  PMC8224998.
- "Reliable Redox-Potential Simulations of Proteins", *J. Chem. Theory Comput.* (2026).
  DOI 10.1021/acs.jctc.5c01656
- Zubatyuk, Smith, Leszczynski, Isayev, "Accurate and transferable multitask prediction of chemical
  properties with an atoms-in-molecules neural network", *Sci. Adv.* **5**, eaav6490 (2019).
  DOI 10.1126/sciadv.aav6490 *(MNSol 1.1 kcal/mol)*
- "Hydration-Free Energies for Small Molecules With Physics-Based Descriptors", *J. Comput. Chem.*
  (2025). DOI 10.1002/jcc.70278 *(FreeSolv 0.54 kcal/mol)*
- "A deep learning model for chemical shieldings in molecular organic solids including anisotropy"
  (ShiftML3), arXiv:2506.13146.
- "Modeling Small Structural and Environmental Differences in Solids with ¹⁵N NMR Chemical Shift
  Tensors", *ChemPhysChem* **22**, 1 (2021). DOI 10.1002/cphc.202000985
- "VIBFREQ1295: A New Database for Vibrational Frequency Calculations", arXiv:2302.03824.
- "Practical and accurate density functionals for transition-metal heterogeneous catalysis"
  (CE39 / SBH17 assessment), arXiv:2602.14962; CE39 originally Wellendorff et al., *Surf. Sci.*
  **640**, 36 (2015).
- Deng, Ceder et al., "Overcoming systematic softening in universal machine learning interatomic
  potentials by fine-tuning", arXiv:2405.07105; *npj Comput. Mater.* (2025).
- "High-Throughput NEB for Li-Ion Conductor Discovery via Fine-Tuned CHGNet Potential",
  arXiv:2507.02334.
- Hoja, Reilly, Tkatchenko et al., "Reliable and Practical Computational Prediction of Molecular
  Crystal Polymorphs", arXiv:1803.07503; *Sci. Adv.* **5**, eaau3338 (2019).
- Johnson et al., "Assessment of the exchange-hole dipole moment dispersion correction for the
  energy ranking stage of the seventh crystal structure prediction blind test", *Acta Cryst. B*
  **80**, 246 (2024). DOI 10.1107/S2052520624002774; PMC11789164.
- Raisuddin, Zhang, Motta, Faulstich, "From Promise to Practice: Benchmarking Quantum Chemistry on
  Quantum Hardware", arXiv:2512.01012 (30 Nov 2025). *(SQD on W4-11)*
- Matbench Discovery leaderboard, https://matbench-discovery.materialsproject.org/ — figures read
  2026-09-11, leaderboard entries dated 2026-07-05. κ_SRME methodology: Póta et al. (2024).
- "Toward Quantitative Computations of Exchange Coupling Constants in Transition-Metal Complexes via
  Multireference Driven Similarity Renormalization Group", *Inorg. Chem.* (2026).
  DOI 10.1021/acs.inorgchem.5c05829

**Locally measured**

- CCSD(T) wall-clock scaling table in §2: measured 2026-09-11 in this session on 13th Gen Intel Core
  i7-1360P (12C/16T, 15 GB RAM, no GPU), PySCF 2.12.0, Python 3.13.11, cc-pVDZ, linear (H₂O)_n.
  Script: `/tmp/claude-1000/bench/scale.py`.
- Determinant-count and unit-conversion tables computed in-session; the CAS(20e,20o) value
  3.4135 × 10¹⁰ reproduces the [Fe₂S₂Cl₄]²⁻ figure in the DeepRealm asset audit exactly.
