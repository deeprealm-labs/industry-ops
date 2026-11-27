# Prior Art on "The Scale"

**Has anyone already built a calculation framework that states what computational discovery can reach as a function of compute, matter, money and time?**

Research date: 2026-09-11. All retrievals this date unless stated.
Method note: `WebSearch` quota was exhausted at call 1; everything below came from direct
`WebFetch`, `curl` + `pdftotext` on primary PDFs, the arXiv Atom API, and the OpenAlex API.
24 distinct retrievals. Every number carries a source. Unverifiable numbers are marked
`[UNVERIFIED]`.

---

## 0. Verdict in one paragraph

**Five of the seven components of the scale already exist as citable, reusable artefacts.
Two do not exist anywhere.** The acceleration metric exists (two independent formalisms, both
published, both with code). The screening-funnel decision theory exists and is 10 years old.
The fidelity-switching rule ("when do I run the expensive calculation") exists with numeric
thresholds. The method-selection benchmark layer exists and is enormous. The compute→accuracy
scaling law exists for the ML layer with fitted prefactors. What does **not** exist is (a) any
formalism that converts *energy error in mHa* into *decision value*, and (b) any treatment of the
**matter axis** at all — the entire reviewed literature's state of the art for "can this be
obtained" is a five-element blacklist in one Microsoft paper. Those two gaps are where DeepRealm
has something genuinely new to build. Everything else should be adopted, not rebuilt.

---

## 1. The scale decomposed into seven components

| # | Component | Question it answers | Prior art? |
|---|---|---|---|
| C1 | Acceleration metric | "How much faster than random/baseline?" | **Exists ×2**, adopt |
| C2 | Screening-funnel economics | "How many survivors per N screened, per $?" | **Exists**, adopt |
| C3 | Fidelity-switch rule | "When do I run the expensive calculation?" | **Exists**, adopt |
| C4 | Compute→accuracy law | "What does 10× GPU-hours buy me?" | **Exists (ML only)**, partial |
| C5 | Method-selection tree | "Which method for this system, at what error?" | **Exists (DFT); missing for multireference** |
| C6 | Benchmark/adjudication harness | "Is the answer right?" | **Exists, large**, adopt wholesale |
| C7 | Matter / obtainability axis | "Does this substance exist and can I get it?" | **Does not exist** |

---

## 2. C1 — Acceleration metrics. Two formalisms, both published, both converge on ~6

### 2.1 Matbench Discovery's Discovery Acceleration Factor

The DAF is **not** documented on the leaderboard page. It is defined in source code
(`matbench_discovery/metrics/discovery.py`, v1.3.1), verbatim:

```
prevalence = n_total_pos / n_total          # fraction of stable materials in the test set
precision  = TP / (TP + FP)
DAF        = precision / prevalence
```

with `STABILITY_THRESHOLD = 0` eV/atom above the convex hull, and the denominator computed over
"canonical WBM unique prototypes" from unrounded hull distances.

**The formula has a hard ceiling that nobody states: `DAF ≤ 1 / prevalence`, reached at
precision = 1.0.**

Leaderboard, fetched 2026-09-11 (42 models, last submission 2026-07-16, BAM-MP-core):

| Rank | Model | F1 | DAF | Precision | κ_SRME |
|---|---|---|---|---|---|
| 1 | TECE-OAM-RRA-1.0 | 0.929 | 6.073 | 0.928 | 0.093 |
| 2 | EquFlashV2 | 0.929 | 6.069 | 0.928 | 0.094 |
| 3 | EquiformerV3+DeNS-OAM | 0.931 | 6.074 | 0.928 | 0.118 |
| 5 | PET-OAM-XL | 0.924 | 6.075 | 0.929 | 0.119 |
| 9 | Nequip-OAM-XL | 0.906 | 5.869 | 0.897 | 0.125 |

Inverting the formula on rows 1, 3 and 5 gives a consistent **prevalence = 0.1528 ± 0.0001**,
therefore:

```
DAF_max  = 1 / 0.1528 = 6.54
DAF_obs  = 6.075
headroom = 6.54 / 6.075 = 1.077  →  7.7% remaining, forever, on this benchmark
```

**This corrects the prior corpus.** `synthesis/03-strategic-position.md` reads the ~6× plateau as
*"the frontier is crowded and incremental… F1 crept from 0.92 to 0.93"*. That framing is wrong in
an important way: DAF is not stagnating because models stopped improving, it is **saturating
against an arithmetic ceiling set by the test set's stable fraction**. At 92.8% precision the
field is already at 92.9% of the maximum value the metric can take. No model will ever report
DAF 12 on Matbench Discovery. The strategic conclusion (do not compete here) is *strengthened*,
and the reason is now a one-line proof rather than a trend observation.

### 2.2 Self-driving-lab Acceleration Factor and Enhancement Factor

Bartel/Sparks-style review, *Benchmarking Self-Driving Labs*, arXiv:2508.06642 (2025-08-08),
gives the two metrics explicitly (eqs. 2 and 3):

```
AF(y_t) = n_ref(y_t) / n_AL(y_t)      # experiments to reach target y_t, reference ÷ active-learning
EF(n)   = y*_AL(n) / y*_ref(n)        # best value found after n experiments, AL ÷ reference
```

Both defined against a reference strategy, usually uniform-random sampling. The review's
literature survey (its Table 1, 31+ cases) yields:

| Statistic | Value | Source |
|---|---|---|
| Median AF across all reported studies | **6** | arXiv:2508.06642 abstract |
| AF range observed | **1.3 – 100** | ibid. Table 1 (cases 10 and 21) |
| AF trend with dimensionality | increases with *d* ("blessing of dimensionality") | ibid. |
| EF spread | **>2 orders of magnitude** | ibid. |
| EF peak | **10–20 experiments per dimension** | ibid. |

Selected rows, verbatim: Bateni et al. AF 37.5 (d=9, photoluminescence QY, GP-EI vs LHS);
Gongora et al. AF 18 and 56.25 (d=4, structure toughness); Liu et al. AF 61 (d=6, film PCE);
MacLeod et al. AF 100 (d=4, film conductivity, qEHVI vs random); Dave et al. AF **1.3** for
*random search vs human* (d=3, electrolyte conductivity).

**Do not read the two "6"s as the same fact.** DAF=6.07 is a saturated ratio bounded by
1/prevalence on one fixed dataset. AF median 6 is an unbounded ratio over 31 heterogeneous
campaigns with a 77× spread. The coincidence is numerological. What *is* transferable is the
**functional form**: every credible acceleration claim in this field is a ratio against a declared
baseline, on a declared budget. DeepRealm should adopt eqs. (2)/(3) verbatim rather than invent a
third notation.

---

## 3. C2 — Screening-funnel economics. Solved in 2016, still under-used

**Scannell & Bosley, *PLoS ONE* 11(2): e0147215 (2016), "When Quality Beats Quantity: Decision
Theory, Drug Discovery, and the Reproducibility Crisis".** This is the closest existing artefact
to what Mukul is asking for, and it is a decade old.

Model: candidates live in a multidimensional measurement space; a screen produces decision
variable *Y*; truth is reference variable *R*; **predictive validity is operationalised as the
correlation coefficient ρ(Y,R)**. Under bivariate normality, PPV (fraction of "yes" decisions that
are true positives) is computed in closed form from ρ, the decision threshold, and prevalence.

The headline quantitative result, verbatim from the paper:

> *"an absolute 0.1 change in ρ_Y,R (e.g. from 0.4 to 0.5) has a larger effect on PPV than a 10×
> change in throughput."*

and the interaction: at ρ ≥ 0.9 throughput buys a great deal; at ρ < 0.3 more throughput is
**"minimal positive effect"**. A 0.1 drop in ρ can offset 10× or even 100× more screening.

**Consequence for DeepRealm's scale:** the compute axis is worth almost nothing until the
predictive-validity axis is measured. Kanad's distinctive asset — *measured* deviations
(+0.244 mHa vs CASCI on naphthalene 16e/16o; ≤0.51 mHa across the N₂ curve; 13 µHa/Bohr force
agreement) — is an ingredient in ρ, which is the term the whole model is most sensitive to. Nobody
in the materials literature has instantiated Scannell's model with quantum-chemistry error bars as
the input. That is a paper and a product, not a re-derivation.

The macro-context numbers that make the model matter:

| Fact | Value | Source |
|---|---|---|
| Eroom's Law: inflation-adjusted cost per new drug | **doubles ≈ every 9 years** | Scannell et al., *NRDD* 11:191–200 (2012) |
| Researchers now needed for one Moore's-Law density doubling vs early 1970s | **>18×** | Bloom, Jones, Van Reenen, Webb, *AER* 110(4):1104 (2020) |

Research productivity per researcher is falling across every sector measured. Any scale that
promises acceleration must be stated against that decline, not against a flat baseline.

---

## 4. C3 — "When should I run the expensive calculation?" — numeric thresholds exist

**Mroz, Hernández-García et al., *Best Practices for Multi-Fidelity Bayesian Optimization in
Materials and Molecular Research*, arXiv:2410.00544v3.** Full text extracted. This is a directly
usable decision rule, with numbers:

Define ρ = c_LF / c_HF (cost ratio, budget unit = one high-fidelity evaluation) and R² = variance
of HF explained by LF.

| Rule | Threshold | Evidence in paper |
|---|---|---|
| LF source must be cheap enough | **ρ ≲ 0.1**, optimum near **ρ = 0.05** | all experimental benchmarks used ρ < 0.167; synthetic optimum at 0.05; independent bandgap study best at 5% |
| LF source must be informative enough | **R² > 0.80** | all experimental LF sources had R² > 0.85; degrading to R² 0.49 while raising ρ 0.167→0.5 destroyed the advantage; **R² ≤ 0 always gave negative MFBO performance** |
| Query allocation | **LF:HF ≈ 4:1** (prior work 5:1) | observed optimum in experimental benchmarks |
| Budget split at start | 50% HF / 50% LF of the SFBO reference budget | Methods section |
| Benchmark budget sizes used | 50 HF queries (synthetic); 30 HF queries (COFs, polarizability) | Methods |

**This is exactly the "when do I run SQD instead of the MLIP" rule, already parameterised.**
Applied to Kanad: an MLIP or a DFT-class surrogate is a legitimate low-fidelity feeder into SQD
**only if** it costs ≤10% of an SQD evaluation *and* correlates with SQD/CASCI at R² > 0.80 on
the target property. Both are measurable on DeepRealm's own benchmark set in a week. Note the
adverse direction: uMLIPs systematically under-predict PES curvature (Deng et al., *npj Comput.
Mater.* 2025, already in the corpus) — which is a statement that R² on barriers is low, i.e. that
the MFBO precondition **fails** precisely on the reaction-pathway problem DeepRealm wants to sell.
That is a testable, falsifiable claim, and testing it is cheap.

---

## 5. C4 — Compute→accuracy scaling laws. They exist for the ML layer, with prefactors

**Is there an LLM-style scaling law for simulation → discovery?** No for discovery. **Yes for the
neural-potential layer**, and the exponents are published.

*Scaling Laws and Symmetry, Evidence from Neural Force Fields*, arXiv:2510.09768v2. Dataset:
OpenMol neutral-molecule subset, **34M training samples / 27K validation**, D ≈ 9.2×10⁸ tokens,
single-epoch. Fitted form: `L(X) = L_∞ + F·X^(−γ)` with `L_∞ ≈ 0`.

| Law | Fitted expression (best→worst architecture) | Units of X |
|---|---|---|
| Compute | `L(C) = 0.70 C^−0.40` … `0.49 C^−0.25` … `0.78 C^−0.17` … `0.93 C^−0.14` | PFLOPs |
| **GPU-hours** | `L(H) = 0.36 H^−0.45` … `0.36 H^−0.33` … `0.69 H^−0.27` … `0.75 H^−0.21` | **GPU-hours** |
| Data | `L(D) = 1.3×10³ D^−0.75`, `1.8×10³ D^−0.50`, `5.6×10² D^−0.39`, `1.6×10² D^−0.31` | tokens |
| Params | `L(N) = 5.8×10³ N^−0.82`, `1.3×10² N^−0.52`, `3.8×10¹ N^−0.39`, `2.3×10¹ N^−0.28` | parameters |

Exponents rise monotonically with the **order of equivariance** (body order ν, tensor order).
Compute-optimal allocation mirrors Chinchilla: scale N and D in tandem, with
`a = β/(α+β)`, `b = α/(α+β)`, `γ_c = αβ/(α+β)`.

**The number DeepRealm actually needs**, derived from the GPU-hour law — GPU-hours required to
halve validation loss:

```
H_factor = 2^(1/γ_h)
γ_h = 0.45 (high-order equivariant) → 4.7×  GPU-hours per halving
γ_h = 0.21 (unconstrained MPNN)     → 27.1× GPU-hours per halving
```

A one-to-three person team on rented GPUs cannot buy 27×. It *can* buy the right inductive bias,
which is a 5.8× difference in capital efficiency for free. This is the single most actionable
compute-axis number found in this survey.

There is **no published analogue for discovery rate**. Nobody plots discoveries per FLOP. The
nearest artefacts are the ECP figure-of-merit contracts (§6) and the Chen et al. funnel (§7).

---

## 6. C4b — The ECP KPP pattern: the only institutional "scale" contract that exists

DOE Exascale Computing Project, 2016–2024, **$1.8B**, **≈2,800 people** (exascaleproject.org).
From the ASCAC status deck (science.osti.gov, Sept 2023), the KPP structure, verbatim:

| KPP | Definition | Threshold |
|---|---|---|
| **KPP-1** | "demonstrate Figure of Merit improvement **≥50** on their base challenge problem" | **6 of 11** apps on Frontier |
| **KPP-2** | demonstrate exascale science/mission **capability** on base challenge problem | **5 of 10** apps on Frontier |

Design principles the deck states outright, and which DeepRealm should copy:

- *"Base FOM on **scientific work rate**, not hardware utilization."*
- *"Tie FOM to challenge problem, not toy benchmark."*
- *"Calculate a formal **baseline** value on 20PF systems."*
- Known failure modes they document: *"more optimized codes at inception are penalized"*;
  *"not everything fits in the FOM model"* (hence KPP-2 as a capability demonstration);
  *"very difficult to strike the right balance between specificity and flexibility."*
- Process cost: *"The process of finalizing each application's FOM took several years."*

**This is the closest thing in existence to the artefact Mukul is describing, and it cost $1.8B
and several years of committee work to define 21 figures of merit.** The transferable lesson is the
shape, not the scale: one FOM per capability, expressed as a work-rate ratio against a *declared,
frozen* baseline, plus a second track (KPP-2) for capabilities that have no baseline because
nothing could do them before. DeepRealm's KPP-2 analogue is already sitting in the asset
inventory: [Fe₂S₂Cl₄]²⁻ (20e,20o), N_FCI ≈ 3.41×10¹⁰ determinants, **no classical CASCI possible** —
a capability demonstration with no baseline, which is exactly what KPP-2 was invented for.

---

## 7. C2b — The only end-to-end funnel with published stage counts and compute

**Chen, Nguyen, Troyer et al., *JACS* 146 (2024); arXiv:2401.04070.** Microsoft Azure Quantum
Elements. Full PDF extracted. This is the reference implementation of a screening funnel with
both survival counts and compute reported.

| Stage | Filter | Survivors | Survival |
|---|---|---|---|
| 0 | generated candidates | 32,598,079 | — |
| 1 | ML E_hull < 50 meV/atom | 589,609 | 1.81% |
| 2 | Li mole fraction ≥ 0.1 | 197,744 | 33.5% |
| 3 | ML band gap > 3 eV | 8,795 | 4.45% |
| 4 | ML E_red < 1.0 V, E_ox > 3.0 V | 771 | 8.77% |
| 5 | **DFT** E_hull < 50 meV/atom | 583 | 75.6% |
| 6 | ML-MD diffusivity (800 K / 1200 K) | 147 | 25.2% |
| 7 | cost proxy: remove Be, Sc, Cs, Rb, Hf | 74 | 50.3% |
| 8 | ML K_vrh, G_vrh < 30 GPa | 64 | 86.5% |
| 9 | ρ < 2.5 g/cm³ | 23 | 35.9% |
| 10 | filter known compositions | **18 novel** | 78.3% |

```
overall survival = 18 / 32,598,079 = 5.5 × 10⁻⁷   →  1 novel candidate per 1.81 M screened
compute          ≈ 1,000 VMs × <80 h  =  <80,000 VM-hours
                 ≈ 2.45 × 10⁻³ VM-hours per candidate screened
                 ≈ 4,440 VM-hours per novel candidate surviving
```

Hardware stated: ND40rs_v2 (8× V100 32 GB) for MP training data, HC44rs for ML relaxation,
HB120rs_v2 (120-core) for DFT. Dollar cost is **not** stated in the paper `[UNVERIFIED]`; at the
verified RunPod on-demand anchors below it is a five-to-six-figure USD campaign.

**Note stage 7.** The entire "matter axis" of the best-funded end-to-end computational materials
campaign published to date is *"remove Be, Sc, Cs, Rb, Hf"*, described in the paper as a proxy for
mineral abundance. That is the state of the art. §10 returns to this.

Verified GPU price anchors, RunPod Secure Cloud on-demand, 2026-09-11: H100 SXM **$3.49/h**,
H100 PCIe $2.89/h, H200 $4.59/h, A100 SXM $1.59/h, L40S $1.09/h, RTX 5090 $0.99/h, RTX 4090
$0.74/h. **MI300X is not listed by RunPod** — AMD FP64 capacity pricing was not obtainable from
RunPod, Vultr (403) or TensorWave (404) on this date `[UNVERIFIED]`.

---

## 8. C4c — Cost-per-answer tables for correlated methods: one exists, for one system

**Goings, White, Lee, … Babbush, Rubin, arXiv:2202.01244 (Google Quantum AI / Boehringer
Ingelheim), cytochrome P450.** This is the single best published example of the exact table
DeepRealm wants, and it covers exactly one molecule family.

Classical DMRG scaling, stated in the paper: **CPU time O(k³M³), memory O(k²M²), disk O(k³M²)**
for k active orbitals and bond dimension M.

| Active space | M | CPU time (h) | Memory (GB) | Disk (GB) |
|---|---|---|---|---|
| G, 43 orbitals (measured) | 1500 | 1,800 | 48 | 235 |
| X, 58 orbitals (estimated) | 1500 | 4,570 | 87 | 572 |
| X, 58 orbitals (estimated) | 3000 | 36,564 | 348 | 2,288 |

With the paper's own caveat: the 58-orbital, M=3000 run is *"approximately one month of wall time"*
with *"significant investment"*, and *"there is no guarantee that M = 3000 will be sufficient"*.
For non-quasi-1D systems like Cpd I, required M grows so that the method becomes
*"weakly exponential"* and *"active spaces larger than the X active space quickly become
intractable."*

Quantum side, same paper, phase estimation compiled into the surface code:

| Physical error rate | Physical qubits | Runtime |
|---|---|---|
| 0.1% | **≈ 4.6 million** | **73 hours** |
| 0.001% | **≈ 500,000** | **25 hours** |

Read alongside Lee et al., *Nat. Commun.* 14, 1955 (2023) — no evidence of exponential quantum
advantage across chemical space — this is the honest ceiling of the quantum axis: a 58-orbital
active space, at millions of physical qubits, for a 73-hour answer. DeepRealm's verified Heron
runs (32 and 40 qubits, 30–40k shots) are three to five orders of magnitude below that in
resources and are **sampling-based, not fault-tolerant** — a different product entirely, and one
whose honest claim is "usable now" rather than "advantage".

---

## 9. C5 + C6 — Method selection and adjudication: a very large existing estate

Do not rebuild any of this. Adopt it.

| Artefact | Scale (verified) | What it settles | Licence/cost |
|---|---|---|---|
| **GMTKN55** (Goerigk/Grimme, *PCCP* 19, 32184, 2017) | **55 subsets** in 5 categories (18 basic / 9 large-system / 7 barriers / 12 inter-molecular NCI / 9 intra-molecular NCI); subsets enumerated on the Bonn site | DFT functional ranking, WTMAD-1/-2 | Free |
| **WTMAD-4** (Bryenton & Johnson, *PCCP* 28, 1463–1469, 2026; arXiv:2509.23498) | re-weighting of the above | **WTMAD-1/-2 under-weight some component benchmarks "by orders of magnitude"** — use WTMAD-4 | Free |
| **QUEST** (Loos/Jacquemin, arXiv:2506.11590) | **1,489 aug-cc-pVTZ vertical transition energies** — 731 singlets, 233 doublets, 461 triplets, 64 quartets; molecules of 1–16 non-H atoms; plus transition-metal extension (arXiv:2309.17311) | Excited-state method adjudication | Free |
| **Matbench** (Dunn et al., *npj Comput. Mater.* 6, 138, 2020) | 13 tasks, **312 → 132,752 samples**; **28 property algorithms + 9 discovery** submitted | Property-regression ranking | Free |
| **Matbench Discovery** | **42 models**, WBM prospective-style protocol; DAF, F1, κ_SRME | Stability screening | Free |
| **Open Catalyst** (OC20, arXiv:2010.09990) | **1,281,040 DFT relaxations ≈ 264,890,000 single points**; OC20+OC22 combined **1.3 M / 260 M** | Catalysis surfaces | CC BY |
| **PoseBusters** (Buttenschoen, Morris, Deane, *Chem. Sci.* 15, 3130, 2024) | RDKit-based physical validity suite; **no DL docking method outperformed AutoDock Vina / CCDC GOLD** | Pose physicality | Free |
| **Polaris** (polarishub.io) | consortium: Recursion, AstraZeneca, Relay, Pfizer, Merck, Nimbus, Blueprint, J&J, Novartis, Bayer, Valence | ML drug-discovery benchmarks | Free |
| **Therapeutics Data Commons** (NeurIPS 2021; arXiv:2102.09548) | 8 leaderboard groups (ADMET, DrugCombo, Docking, DTI-DG, single-cell DTI, protein–peptide, counterfactual, trial-outcome) | ADMET/DTI | Free |
| **Olympus** (arXiv:2010.04153) | benchmarking framework for **experiment-planning strategies**, emulated from real chemistry datasets via probabilistic DL surrogates | Which optimiser, at what budget | Free |

Gap inside C5: **there is no GMTKN55 for multireference methods.** GMTKN55 ranks density
functionals. QUEST ranks excited-state methods on small molecules. Neither answers "for this
transition-metal cluster, at this active-space size, which of CASSCF / NEVPT2 / DMRG / SQD gives
me what error for what cost." Goings et al. did it for one enzyme. That table, generalised, is a
real and unclaimed artefact — and Kanad is already the machine that emits every column of it
(AVAS-selected active space, exact CASCI reference, NEVPT2, SQD deviation, wall-clock).

---

## 10. C7 — The matter axis: prior art does not exist

This is the most important negative finding in this dossier. Across every formalism surveyed —
DAF, AF/EF, WTMAD, ECP KPPs, MFBO cost ratios, NNIP scaling laws, Matbench, Olympus, TDC —
**not one contains a term for whether the substance can be obtained.**

The state of the art, in the highest-resource published campaign (Chen et al., §7), is:
`remove Be, Sc, Cs, Rb, Hf`. Five elements, as a proxy for mineral abundance, applied at stage 7
of 10, reducing 147 candidates to 74.

Institutional roadmaps assert acceleration targets without an obtainability term either:

| Programme | Stated target | Source |
|---|---|---|
| Acceleration Consortium (U. Toronto) | **"10–100× faster rate of discovery"**, **"10–100× lower cost"**; **30+ SDLs globally**; **$42.2M** funding 2025–26; 404 papers; 200+ members; 60+ partners; 4 spin-outs | acceleration.utoronto.ca, fetched 2026-09-11 |
| BATTERY 2030+ | 7 thematic areas incl. "Accelerated Materials Discovery", MAP and Battery Interface Genome | battery2030.eu/research/roadmap (numeric targets are in the PDF deliverable, not the page) `[UNVERIFIED]` |
| Mission Innovation IC6 MAP report (Jan 2018) | PDF is image-scanned; quantitative targets not machine-extractable on this date | mission-innovation.net `[UNVERIFIED]` |
| NIST Materials Genome Initiative | "reduce the cost and development time of materials discovery"; **no quantitative target or progress metric published on the MGI landing page** | nist.gov/mgi, fetched 2026-09-11 |

None of these publishes a measured acceleration factor achieved against their own target. The
Acceleration Consortium's own claim (10–100×) sits an order of magnitude above the median AF of 6
that its community's own benchmarking review measures.

**Conclusion: the matter axis is unbuilt, and DeepRealm's prior corpus already contains most of
the raw material for it** — `industry/feedstock-supply.md`, `industry/reagent-catalog.md`,
`industry/scaleup-manufacturing.md`, `industry/regulatory.md`. Attaching an obtainability term to
an acceleration metric has, as far as this search can determine, never been published.

---

## 11. Commercial analogues — does anyone *sell* the scale?

| Seller | What they actually sell | Evidence |
|---|---|---|
| Schrödinger | Software licences + own pipeline. FY2025 ACV **$198.5M, +4%**, 27 customers ≥$1M; all top-20 pharma combined **$80.8M (~$4.0M each)**; operating loss **$166.9M** | prior corpus, `synthesis/01`, `03` (SEC) |
| Schrödinger (transacted services) | Suite licences to HHS **$198,220–$683,974**; DoD computational-chemistry task orders **$138K–$997K** | prior corpus, USAspending |
| Citrine Informatics | Enterprise SaaS (DataManager / VirtualLab / Catalyst) + Professional Services onboarding; marketing claim **"5 times faster"** product development | citrine.io, fetched 2026-09-11 |
| Microsoft Azure Quantum Elements | **Capacity** — 1,000 VMs on demand plus a reference workflow. They published the funnel (§7) as marketing for the capacity | arXiv:2401.04070 |
| CROs | Outcomes, not scoping: five listed CROs took **$33.8bn in FY2025** | prior corpus, `synthesis/03` |

**Nobody sells the scale itself.** Vendors sell capacity (Azure), tools (Schrödinger, Citrine), or
outcomes (CROs). The scoping calculation is given away free as pre-sales, or embedded in a
Professional Services onboarding line item. No published price exists for "tell me what my budget
can reach" `[UNVERIFIED]`. That is simultaneously the opportunity and the warning: a thing given
away free by everyone who has it is hard to charge for on its own, and is most plausibly the
*front end of a paid adjudication engagement* rather than a product.

---

## 12. Adopt / build ledger

| Component | Adopt this exact artefact | Build only this |
|---|---|---|
| Acceleration metric | AF/EF eqs. (2)(3), arXiv:2508.06642; DAF = precision/prevalence, `matbench_discovery/metrics/discovery.py` | State the `DAF ≤ 1/prevalence` ceiling explicitly — no one does |
| Screening economics | Scannell & Bosley bivariate-normal PPV model, PLoS ONE 11(2):e0147215 | Instantiate ρ(Y,R) with **quantum-chemistry error bars** as Y — never been done |
| Fidelity switch | ρ ≲ 0.1, R² > 0.80, LF:HF 4:1, arXiv:2410.00544 | Measure ρ and R² for MLIP→SQD on DeepRealm's own systems |
| Compute→accuracy | `L(H) = F·H^−γ`, arXiv:2510.09768 | Fit γ for Kanad's own SQD/rocm-planck stack on MI300X |
| Compute contract | ECP KPP-1 (FOM ≥50 vs frozen 20PF baseline) + KPP-2 (capability with no baseline) | One FOM per Kanad capability; baseline = PySCF CASCI, one CPU node |
| Cost-per-answer table | Goings et al. Table II format (k, M → CPU-h, GB, GB) | **Generalise it** across CASSCF/NEVPT2/DMRG/SQD × active-space size |
| Method selection | GMTKN55 + **WTMAD-4** (not WTMAD-2); QUEST 1,489 VTEs | A multireference analogue — does not exist |
| Adjudication harness | Matbench, Matbench Discovery, OC20, PoseBusters, Polaris, TDC, Olympus, SAMPL | Nothing. Wire into them. |
| Matter axis | — nothing exists — | **Entirely new**, from the existing feedstock/reagent/regulatory dossiers |

---

## 13. What this means for a one-to-three person team in India

1. **Do not build a new acceleration metric.** Two exist with code and citations. Inventing a third
   costs credibility and buys nothing.
2. **Do not chase DAF.** The headroom is 7.7% and it is arithmetically capped. 42 models, three
   hyperscalers resident.
3. **Do not replicate the Acceleration Consortium.** $42.2M/yr, 30+ SDLs, 200+ members. Their own
   community's measured median AF is 6, against their advertised 10–100×.
4. **The unclaimed artefact is the cost-per-answer table for correlated methods.** Goings et al.
   built one, for one enzyme, with Google and Boehringer. It has three rows. Kanad can emit
   hundreds — AVAS active space, exact CASCI reference, NEVPT2, SQD deviation in mHa, wall-clock,
   memory, disk — and that table is simultaneously the scale's compute axis, the method-selection
   tree that GMTKN55 does not cover, and a publishable benchmark.
5. **The second unclaimed artefact is Scannell's ρ, measured in Hartrees.** Nobody has connected
   "my method is accurate to 0.5 mHa" to "therefore my PPV on the shortlist is X". Kanad produces
   the left-hand side; Scannell supplies the right-hand side; nobody has written the bridge.
6. **The third is the matter axis**, which does not exist anywhere and for which DeepRealm already
   holds most of the input data.
7. **Cheapest capital-efficiency lever found:** inductive bias, not GPUs. γ_h = 0.45 vs 0.21 is a
   **5.8× difference** in GPU-hours per halving of loss (§5). For a team that cannot buy 27×,
   this is the whole game.

---

## Sources

1. Matbench Discovery leaderboard — https://matbench-discovery.materialsproject.org/ (42 models; fetched 2026-09-11)
2. DAF source definition — https://raw.githubusercontent.com/janosh/matbench-discovery/main/matbench_discovery/metrics/discovery.py (v1.3.1)
3. Riebesell et al., *Matbench Discovery* — https://arxiv.org/abs/2308.14920
4. Dunn, Wang, Ganose, Dopp, Jain, *Benchmarking materials property prediction methods: the Matbench test set and Automatminer reference algorithm*, npj Comput. Mater. 6, 138 (2020) — https://doi.org/10.1038/s41524-020-00406-3 ; leaderboard https://matbench.materialsproject.org/
5. *Benchmarking Self-Driving Labs* — https://arxiv.org/abs/2508.06642 (AF/EF eqs. 2–3; Table 1)
6. Scannell & Bosley, *When Quality Beats Quantity*, PLoS ONE 11(2):e0147215 (2016) — https://doi.org/10.1371/journal.pone.0147215
7. Scannell, Blanckley, Boldon, Warrington, *Diagnosing the decline in pharmaceutical R&D efficiency*, Nat. Rev. Drug Discov. 11, 191–200 (2012) — https://doi.org/10.1038/nrd3681
8. Bloom, Jones, Van Reenen, Webb, *Are Ideas Getting Harder to Find?*, Am. Econ. Rev. 110(4):1104–1144 (2020) — https://doi.org/10.1257/aer.20180338
9. Mroz, Hernández-García et al., *Best Practices for Multi-Fidelity Bayesian Optimization in Materials and Molecular Research* — https://arxiv.org/abs/2410.00544
10. *Applying Multi-Fidelity Bayesian Optimization in Chemistry: Open Challenges and Major Considerations* — https://arxiv.org/abs/2409.07190
11. *Scaling Laws and Symmetry, Evidence from Neural Force Fields* — https://arxiv.org/abs/2510.09768
12. DOE ECP status deck, ASCAC Sept 2023 (KPP-1/KPP-2 definitions, thresholds) — https://science.osti.gov/-/media/ascr/ascac/pdf/meetings/202309/ASCAC-ECP-Update-Sep-2023-rev5.pdf
13. Exascale Computing Project ($1.8B, 2016–2024, ~2,800 people) — https://www.exascaleproject.org/
14. Chen, Nguyen, Troyer et al., *Accelerating Computational Materials Discovery with Machine Learning and Cloud High-Performance Computing*, JACS (2024) — https://arxiv.org/abs/2401.04070 ; https://doi.org/10.1021/jacs.4c03849
15. Goings, White, Lee, Tautermann, Degroote, Gidney, Shiozaki, Babbush, Rubin, *Reliably assessing the electronic structure of cytochrome P450…* — https://arxiv.org/abs/2202.01244 ; PNAS 119(38) e2203533119
16. Lee et al., *Evaluating the evidence for exponential quantum advantage in ground-state quantum chemistry*, Nat. Commun. 14, 1955 (2023) — https://doi.org/10.1038/s41467-023-37587-6
17. Goerigk, Hansen, Bauer, Ehrlich, Najibi, Grimme, GMTKN55, PCCP 19, 32184 (2017) — https://doi.org/10.1039/C7CP04913G ; subset listing https://www.chemie.uni-bonn.de/grimme/de/software/gmtkn/gmtkn55
18. Bryenton & Johnson, *WTMAD-4: A Fair Weighting Scheme for GMTKN55*, PCCP 28, 1463–1469 (2026) — https://arxiv.org/abs/2509.23498
19. Loos & Jacquemin et al., *The QUEST Database of Highly-Accurate Excitation Energies* — https://arxiv.org/abs/2506.11590 ; transition-metal extension https://arxiv.org/abs/2309.17311
20. Chanussot et al., *Open Catalyst 2020 (OC20) Dataset and Community Challenges* — https://arxiv.org/abs/2010.09990 ; https://opencatalystproject.org/
21. Buttenschoen, Morris, Deane, *PoseBusters*, Chem. Sci. 15, 3130 (2024) — https://doi.org/10.1039/D3SC04185A ; https://arxiv.org/abs/2308.05777
22. Häse et al., *Olympus: a benchmarking framework for noisy optimization and experiment planning* — https://arxiv.org/abs/2010.04153
23. Polaris benchmarking platform — https://polarishub.io/
24. Huang et al., *Therapeutics Data Commons*, NeurIPS 2021 — https://arxiv.org/abs/2102.09548 ; https://tdcommons.ai/
25. Acceleration Consortium, University of Toronto — https://acceleration.utoronto.ca/ (fetched 2026-09-11)
26. BATTERY 2030+ roadmap — https://battery2030.eu/research/roadmap/
27. Mission Innovation IC6, *Materials Acceleration Platform* report (Jan 2018) — https://mission-innovation.net/wp-content/uploads/2018/01/Mission-Innovation-IC6-Report-Materials-Acceleration-Platform-Jan-2018.pdf
28. NIST Materials Genome Initiative — https://www.nist.gov/mgi
29. Citrine Informatics — https://citrine.io/
30. RunPod GPU pricing (Secure Cloud on-demand, fetched 2026-09-11) — https://www.runpod.io/pricing
31. Deng et al., *Systematic softening in universal machine learning interatomic potentials*, npj Comput. Mater. (2025) — cited via prior corpus `industry/candidate-to-reality.md`
