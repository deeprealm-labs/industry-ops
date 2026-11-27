# SPACE SIZING — How big is the search space, per problem class, and how much of it is reachable

**Axis 2 of the DeepRealm feasibility scale ("the scale").**
**Prepared for:** DeepRealm Labs (Mukul Kumar). **As-of:** 2026-09-11. All counts live-retrieved on that date unless a different date is stated inline.
**Conventions:** `[UNVERIFIED]` = I could not re-confirm against a primary source in this session; treat as probe-before-you-build. Measured wall-clock is always labelled with the machine it ran on. Scaling is written as an explicit formula with the prefactor, never as bare big-O. USD at ₹88/USD.
**Relationship to prior work:** extends `research/industry/data-sources.md` (source atlas) and `research/industry/candidate-to-reality.md` (what survives to a real recipe). Does not repeat them.

---

## 0. The one-paragraph answer

Chemical space is not one number, it is five nested numbers, and only the innermost one is a budget. The **enumerated** space (GDB-17: 166 billion; the "10^60 drug-like" bound) is a statement about graph theory, not about matter. The **tangible** space (Enamine REAL Space: 94.5 billion; Chemspace Freedom: 296.4 billion; eMolecules eXplore: 8.3 trillion) is a statement about a vendor's building-block inventory crossed with a validated protocol list — it is real, priced, and delivered in 3–4 weeks at >80% success. The **known** space (CAS: 290M substances; PubChem: 124.7M compounds; CSD: 1.4M crystal structures; ICSD: 318k) is what has actually been made and characterised. The **reachable** space for a 1–3 person team is whatever fits inside its GPU-hours at the accuracy the customer will pay for. And the **hit** space — the number of candidates you must actually evaluate at each tier to have a real chance of one success — is the only number that converts to a compute bill. That last conversion is §8 and the master table in §9.

The central structural fact: **space size is almost never the binding constraint. Evaluation cost at the accuracy that matters is.** A ternary inorganic composition space is ~4.0×10^7 compositions — trivially enumerable on a laptop — and completely unaffordable to evaluate at DFT quality. Meanwhile a 94.5-billion-molecule tangible organic space is affordable to *screen* at docking accuracy and unaffordable to *evaluate* at CASCI accuracy by a factor of ~10^12. The whole game is choosing a corner where the space is small enough that your best accuracy tier can cover a decisive fraction of it.

---

## 1. Enumerated small-molecule space — a mathematical object, not a shopping list

The GDB series (Reymond group, Univ. Bern) enumerates every graph satisfying valence, stability and simple synthetic-feasibility rules up to an atom count.

| Database | Molecules | Heavy-atom limit | Element set | Source |
|---|---|---|---|---|
| GDB-11 | 26,400,000 (110.9M stereoisomers) | ≤11 | C, N, O, F | gdb.unibe.ch; JCIM 2007, 47, 342 |
| GDB-13 | **977,468,314** | ≤13 | C, N, O, S, Cl | gdb.unibe.ch; JACS 2009, 131, 8732 |
| GDB-17 | **166,000,000,000** (166.4B) | ≤17 | C, N, O, S, halogens | gdb.unibe.ch; JCIM 2012, 52, 2864 |
| GDB-20 | **12,092,137,338** assembled, as a *sample* of an estimated **32 trillion** | ≤20 | C,N,O,S,F,Cl,Br,I | gdb.unibe.ch; ChemRxiv 2026 |

Growth is super-exponential in heavy-atom count *n*. From the four points above, the empirical fit over n = 11→17 is

```
N_GDB(n) ≈ 26.4e6 × 10^(0.63·(n−11))      →  ×4.3 per added heavy atom
```

which reproduces GDB-13 (fit 4.9×10^8 vs actual 9.8×10^8) and GDB-17 (fit 1.6×10^11 vs actual 1.66×10^11) to within a factor of 2. Note GDB-20 breaks the fit downward only because it is a *generative sample*, not an exhaustive enumeration — the authors state the true GDB-20 is ~3.2×10^13, i.e. the fit extrapolates to 1.1×10^13, right order.

### The 10^60 number, and why it is nearly useless

Bohacek, McMartin & Guida (*Med. Res. Rev.* 1996, 16, 3–50) estimated ~10^60 for molecules with ≤30 heavy atoms drawn from C, N, O, S under standard valence rules. [DOI 10.1002/(SICI)1098-1128(199601)16:1<3::AID-MED1>3.0.CO;2-6 — **not re-fetched this session, publisher returned 403**.] Three reasons to never budget against it:

1. **It is an unconstrained graph count.** It applies no ring-strain, no tautomer/stereo de-duplication beyond the crude, no stability filter, no solubility, no synthetic accessibility. GDB-17 — which *does* apply such filters — is 166×10^9 at n=17. Extrapolating the measured ×4.3-per-atom law from GDB-17 to n=30 gives 1.66×10^11 × 4.3^13 ≈ 1.3×10^19, i.e. **~41 orders of magnitude below 10^60**. The gap is the filters.
2. **Nothing can index it.** At 10^60 entries × 30 bytes/SMILES you need 3×10^61 bytes. Total worldwide datasphere is ~10^23 bytes [UNVERIFIED]. Enumeration is not merely expensive, it is physically impossible, so 10^60 can never be a denominator in a coverage claim.
3. **It answers the wrong question.** Nobody is trying to cover chemical space. They are trying to find one molecule with a property. The relevant number is the *density of hits*, and that is measured empirically (§8), not derived from cardinality.

**Operational rule for DeepRealm: never quote 10^60 in a customer deck except to explain why you ignore it.** Quote 94.5B (what you can buy) and 10^6–10^9 (what you can evaluate) instead.

---

## 2. Purchasable / make-on-demand — the actually reachable organic space

This is the space that matters, because every molecule in it has a price and a lead time. Live vendor figures, 2026-09-11.

| Space | Vendor | Size | Type |
|---|---|---|---|
| eXplore | eMolecules | **8,336,928,869,958** (8.34 T) | combinatorial |
| xREAL | Enamine | **4.4 trillion** (infiniSee-only) | combinatorial |
| Freedom Space | Chemspace | **296,395,548,124** | combinatorial |
| AMBrosia | Ambinter/Greenpharma | **125,924,571,692** | combinatorial |
| REAL Space | Enamine | **94.5–95 billion** | combinatorial |
| CHEMriya | OTAVA | >55 billion | combinatorial |
| LifeCheMyriads | Life Chemicals | 53 billion | combinatorial |
| ZINC-22 | UCSF | ~37 billion [secondary source] | aggregated make-on-demand |
| GalaXi | WuXi LabNetwork | >25.8 billion | combinatorial |
| REAL Database | Enamine | **13.6 billion** | enumerated, Ro5+Veber-filtered |
| AuriVerse | Aurigene (India) | 4.86 billion | combinatorial |
| VAST | XtalPi | 4.66 billion | combinatorial |
| Mcule Full | Mcule | **140,523,943** (2026-08-01) | purchasable catalogue |
| eMolecules catalogue | eMolecules | >50M unique structures / 76M part numbers / 4.5M building blocks / 20.3M screening compounds / 210+ suppliers | in-stock + on-demand |

*(BioSolveIT's space list shows eXplore and Synple Space with the identical figure 8,336,928,869,958 — flag as a probable page conflation; treat Synple as [UNVERIFIED].)*

### The building-block × protocol arithmetic — do it yourself, it is diagnostic

Enamine states 94.5×10^9 products from **202,620 in-stock qualified building blocks × 169 validated parallel-synthesis protocols**, delivered in **3–4 weeks at >80% success**. Per-tier success is published as **s-REAL 85%+ (1–2 steps), m-REAL 75%+ (multistep / expensive BBs, ~1.5× price), u-REAL 65%+ (advanced, 1–3 steps)**. The full Enamine building-block catalogue is **2,827,624** items, of which **1,104,927 global stock**, **288,722 US stock (1–2 days)**, **57,496 EU stock**.

Naive two-component upper bound:
```
N_max(2-comp) = C(202,620, 2) × 169 = 2.053×10^10 × 169 = 3.47×10^12
```
Observed REAL Space is 94.5×10^9 = **2.7% of that bound**. That 97.3% loss is reactive-group compatibility: most BB pairs simply cannot be coupled by any of the 169 protocols. This is the single cleanest published measurement of what "synthesisability filtering" actually costs you, and it is a factor of ~37.

Per-protocol decomposition: 94.5×10^9 / 169 = **5.59×10^8 products per protocol**. If a protocol were symmetric 2-component it needs √(5.59×10^8) ≈ **23,650 compatible BBs per side**; if 3-component, ∛(5.59×10^8) ≈ **824 per side**. Both are consistent with a 202,620-BB inventory, confirming REAL Space is dominated by 2- and 3-component couplings. xREAL at 4.4×10^12 sits just above the 2-component bound — it must be mostly 3- and 4-component.

Physicochemical survival: REAL Database (Ro5 + Veber: MW ≤500, SlogP ≤5, HBA ≤10, HBD ≤5, RotB ≤10, TPSA ≤140) is 13.6B of 94.5B = **14.4% survival**. Remember that number; it is the drug-likeness discount on a tangible space.

---

## 3. Known compounds — what has actually been made

| Registry | Count | Date / source |
|---|---|---|
| CAS REGISTRY | **>290,000,000 substances** | cas.org, live 2026-09-11 |
| PubChem Compound | **124,663,543** | live SDQ query, 2026-09-11 |
| PubChem Substance | **349,330,330** | live SDQ query, 2026-09-11 |
| ChEMBL 37 | **2,921,148** distinct compounds; 24,527,044 activities; 1,970,438 assays; 18,552 targets | rel. 2026-01-05 (prior dossier) |
| CSD (CCDC) | **>1,400,000** experimental organic/metal-organic crystal structures; 14,909 polymorph families; 181,914 melting points; 30,275 bioactivity records | ccdc.cam.ac.uk, live |
| COD | **535,065** entries (CC0) | OPTIMADE live, 2026-09-11 |
| ICSD | **>318,000** inorganic crystal structures | Aug 2025 |

The ratio that matters: **290M substances ever registered vs 94.5B buyable-on-demand vs 166B enumerated at n≤17.** Humanity has made ~0.3% of the *tangible* space and ~0.17% of GDB-17. The tangible space is already ~325× larger than everything ever registered. **Novelty is free; the scarce thing is evidence.**

---

## 4. Inorganic / materials space

| Database | Entries | Retrieved |
|---|---|---|
| NOMAD | **18,837,290** structures (raw calculation archive) | OPTIMADE live |
| OQMD | **1,407,395** materials | OPTIMADE live |
| COD | **535,065** | OPTIMADE live |
| Alexandria (PBEsol) | **415,673** | OPTIMADE live |
| Alexandria (PBE 3D/2D/1D, rel. 2025-07-02) | counts not published on site; OPTIMADE PBE endpoint returned 0 — **[UNVERIFIED, endpoint appears broken]** | live probe |
| Materials Project (OPTIMADE view) | **154,387** structures | OPTIMADE live |
| Materials Project (full, incl. molecules) | ~130,000 inorganic + ~35,000 molecules [secondary] | Wikipedia, 2026-06 |
| AFLOW | ~3.5M compounds, ~700M+ properties **[UNVERIFIED]** | prior dossier |
| JARVIS-DFT | 77,096 materials | prior dossier |
| GNoME | **2,200,000** predicted crystals; **380,000** "most stable"; **736** independently made by external labs | DeepMind, Nature 2023 |
| WBM test set | **257,487** generated by 5 rounds of element substitution → **256,963** after cleaning; **~20,000 (~10%)** landed on the MP convex hull | matbench-discovery.materialsproject.org |
| MPtrj (MLIP training) | **1,580,395** structures / 49,295,660 forces / 14,223,555 stresses | matbench-discovery |
| OC20 | **1,281,040** DFT relaxations = **~264,890,000** single points (**206.8 SCF single-points per relaxation**) | arXiv:2010.09990 |

### Composition combinatorics — the formula

Take an allowed element set of size *E*. The number of distinct *r*-ary element combinations is C(E, r). For each, the number of distinct integer stoichiometries with each index ≤ *S* and gcd = 1 is a coprime-tuple count; for S = 8 I computed it exactly: 439 for ternary, 3,823 for quaternary.

```
N_comp(r, E, S) = C(E, r) × K_coprime(r, S)
```

With **E = 83** (elements through Bi, excluding noble gases and the radioactive/unavailable):

| r | C(83,r) | ×K_coprime(r,8) | Compositions |
|---|---|---|---|
| 2 (binary) | 3,403 | 41 (pairs ≤8, coprime) | ~1.4×10^5 |
| 3 (ternary) | 91,881 | 439 | **4.03×10^7** |
| 4 (quaternary) | 1,837,620 | 3,823 | **7.03×10^9** |
| 5 (quinary) | 29,034,396 | ~3×10^4 | ~9×10^11 |

Then multiply by structure prototypes. AFLOW-style prototype libraries hold O(10^3) prototypes; crystal-structure prediction over a fixed composition explores O(10^3–10^5) local minima. So:

```
N_struct(r) = N_comp(r) × N_prototypes       [N_prototypes ≈ 10^3 typical screening, 10^5 for full CSP]
```

**Ternary with 10^3 prototypes = 4.0×10^10 structures.** That is the real DFT workload behind the phrase "search ternary space", and it is ~2.6×10^5× larger than the entire Materials Project. Quaternary with prototypes is 7×10^12 — not reachable by anyone, including Google.

**Reality check on element availability:** of 118 elements, ~83 are practically usable; if you additionally exclude everything with a supply-criticality or cost problem (Pt-group, Re, Sc, Ga, Ge, In, Te, the heavy REEs, Hf, Ta) and everything radioactive, a realistic *industrial* set is **E ≈ 40–50**. At E = 45: ternary compositions drop to C(45,3)×439 = 14,190 × 439 = **6.2×10^6**, a factor of 6.5 smaller than E = 83. Element choice is a cheaper lever on space size than any algorithm.

---

## 5. Structured subspaces — where a 1–3 person team can actually own a corner

| Subspace | Enumerable size | Known / curated | Source |
|---|---|---|---|
| **MOFs (hypothetical)** | **137,953** from 102 building blocks (Wilmer 2011); later hypothetical sets O(10^5–10^6) | CoRE MOF ~14,000 experimental [UNVERIFIED count]; **QMOF 20,000+** DFT-computed | 10.1038/nchem.1192; QMOF GitHub |
| **Zeolites** | **>2,600,000** hypothetical (Deem); **~15% = ~390,000** within +30 kJ/mol-Si of α-quartz, the band where real zeolites live | **~260 IZA-approved framework types** [UNVERIFIED exact] | 10.1039/c0cp02255a |
| **COFs** | hypothetical sets O(10^5) [UNVERIFIED]; CURATED-COFs O(10^3) [UNVERIFIED] | — | — |
| **Polymers** | **PI1M ≈ 1,000,000** generated p-SMILES from **~12,000** PolyInfo polymers | PolyInfo ~12,000 curated | 10.1021/acs.jcim.0c00726 |
| **2D materials** | **C2DB: 17,001 entries** | ~80+ computed properties each | c2db.fysik.dtu.dk, live |
| **Catalyst surfaces** | **OC20: 1,281,040 relaxations / 265M single points**, ~10^4 unique bulk+surface+adsorbate combos | OC22 adds oxides | arXiv:2010.09990 |
| **HEAs / alloys** | C(30,5) × C(24,4) = **1.51×10^9** (5-of-30 metals × 5 at% composition grid) | — | derived, §5 formula |
| **Perovskites ABX₃** | 20 A × 40 B × 5 X = **4,000**; double A₂BB′X₆ = 20 × C(40,2) × 5 = **78,000**; hybrid organic-A = 10^3 A × 40 × 5 = **2×10^5** | — | derived |

Two observations a founder should act on:

- **Zeolites are the single most extreme "known ≪ feasible" gap in chemistry: ~260 made vs ~390,000 computed-feasible = 0.067%.** 99.93% of the feasible band has never been attempted in 70 years of zeolite science. That is either the best opportunity on this page or proof that feasibility-by-energy is a bad predictor of makeability. Both readings are defensible; adjudicating between them is exactly the "verification, not generation" gap identified in the prior synthesis dossier.
- **MOFs, perovskites and 2D materials are small enough to be exhausted at DFT quality.** 17,001 C2DB entries, 78,000 double perovskites, 137,953 hMOFs — these are 10^4–10^5 scale. At 1 GPU-hour per structure that is 10^4–10^5 GPU-hours, i.e. 6–60 nodes for a month. **This is the only class of problem where a 3-person team can credibly claim complete coverage of a named space at a real accuracy tier.** That claim — "we computed *all* of X at level Y" — is a defensible, citable asset. "We screened part of REAL Space" is not.

---

## 6. The combinatorics of a "small" design problem

For a fixed scaffold with *k* substitution sites and *m* allowed groups per site, the space is **m^k** (or Π m_i for unequal sites). The point of this section is that *k* is the killer and every medicinal chemist under-estimates it.

| Design problem | m | k | m^k |
|---|---|---|---|
| Trisubstituted heteroaryl core, modest R-group set | 100 | 3 | **1.0×10^6** |
| Kinase hinge-binder, realistic R-group libraries | 200 | 4 | **1.6×10^9** |
| Biaryl with two rich pockets | 1,000 | 2 | **1.0×10^6** |
| Macrocycle, six diversity points | 50 | 6 | **1.56×10^10** |
| Peptoid / oligomer, 8 residues from 20 | 20 | 8 | **2.56×10^10** |
| 12-mer from 10 monomers (polymer sequence) | 10 | 12 | **1.0×10^12** |

Add stereochemistry: each sp³ stereocentre multiplies by 2, each double bond by up to 2. A molecule with 4 stereocentres multiplies the space by 16. Add conformers: a ligand with 6 rotatable bonds has O(10^2–10^3) relevant conformers, so a *docking* workload is 10^2–10^3× the molecule count, and an *MD/free-energy* workload is larger still.

**The operational consequence.** Even the friendliest realistic design problem — three sites, a hundred groups — is 10^6 molecules. At the cheapest correlated-wavefunction tier DeepRealm owns today, a 16-qubit active-space calculation took **1,188.6 s measured** (§8). 10^6 × 1,188.6 s = 3.8×10^10 CPU-seconds = **10,574 CPU-core-hours per million molecules at 16 qubits.** On a 16-core laptop that is 27.5 core-months. Which is why the answer is never "run Kanad on the whole space" — it is "run a tiered funnel and spend Kanad's accuracy on the last 10–100".

---

## 7. The reachability discount — measured survival fractions

Each stage multiplies. Published/derived values, all from this session's retrievals:

| Filter | Survival | Evidence |
|---|---|---|
| Reactive-group compatibility (BB pair → real protocol) | **2.7%** | REAL Space 94.5B ÷ [C(202,620,2)×169] |
| Ro5 + Veber drug-likeness on a tangible space | **14.4%** | Enamine REAL DB 13.6B ÷ REAL Space 94.5B |
| Synthesis actually succeeds, on-demand, 3–4 wk | **65–85%** (u/m/s-REAL); **>80%** blended | Enamine published tiers |
| Inorganic: element-substitution candidate lands on the convex hull | **~10%** (~20k of 257,487) | WBM, matbench-discovery |
| Inorganic: ML-predicted crystal is "most stable" | **17.3%** (380k of 2.2M) | GNoME |
| Inorganic: predicted-stable crystal actually made by *anyone* | **0.19%** (736 of 380,000) | GNoME + DeepMind blog |
| Zeolite: hypothetical → energetically feasible band | **15%** (390k of 2.6M) | Deem, PCCP 2011 |
| Zeolite: energetically feasible → ever synthesised | **0.067%** (~260 of 390,000) | IZA vs Deem |
| hMOF: hypothetical → beats best-known material on target property | **0.22%** (>300 of 137,953) | Wilmer, Nat. Chem. 2011 |
| Ultra-large docking: tested top-ranked compound is a real hit | **~15%** (81 chemotypes / 549 tested, D4) | Lyu, Nature 2019 |
| Synthon-based docking (V-SYNTHES) hit rate, docking <0.1% of an 11B library | **33%** | Sadybekov, Nature 2022 |
| MLIP-ranked materials discovery acceleration vs random | **DAF ≈ 6.07** — *unchanged across the whole 2025–26 frontier* while F1 crept to 0.929–0.931 | Matbench Discovery leaderboard, live |

Composed end-to-end for organics: a naive combinatorial enumeration → buyable-and-drug-like → synthesised → confirmed hit gives
```
0.027 × 0.144 × 0.80 × 0.15 ≈ 4.7×10^-4
```
i.e. **~2,100 enumerated candidates per confirmed hit**, *provided your ranking is as good as a well-parameterised docking campaign against a crystal structure*. If your ranking is random, substitute the base hit rate (~10^-4–10^-6 for a typical target) and the requirement jumps by 3–4 orders of magnitude. **The entire value of a computational method is the ratio between those two numbers.** Matbench Discovery's stuck DAF of 6.07 is the materials-side measurement of exactly this ratio, and it says the field's best models buy you 6×, not 1000×.

**Elements and regulation are hard gates, not discounts.** An organic candidate containing a REACH Annex XIV/XVII substance, or an inorganic candidate requiring Re, Ir or a heavy REE at >1 wt%, is not "less likely" — it is out. Encode these as boolean admissibility, applied *before* any expensive tier, because they are free to evaluate and they remove 10–40% of a typical inorganic space [UNVERIFIED — measure it on your own candidate sets].

---

## 8. Evaluation cost per candidate — the conversion to a compute budget

### 8.1 Measured, on DeepRealm's own hardware

From `kanad-framework/benchmarks/results/results.csv` (machine-generated, full float precision), **measured on a 13th Gen Intel Core i7-1360P, 16 threads, 16 GB RAM, no GPU**:

| Molecule | active qubits | VQE wall-clock (s) |
|---|---|---|
| H₂ | 4 | 0.169 |
| HeH⁺ | 4 | 0.210 |
| HF | 10 | 3.854 |
| LiH | 10 | 4.444 |
| H₂O | 12 | 27.995 |
| BeH₂ | 12 | 36.547 |
| NH₃ | 14 | 168.118 |
| CH₄ | 16 | **1,188.641** |

Least-squares fit on ln T vs n_qubits over all 8 points:

```
T_VQE(n_q) = 7.76×10^-3 × 2.016^(n_q)   seconds        [i7-1360P, single node, no GPU]
           = 7.76×10^-3 × e^(0.7013·n_q)
```

Residuals: within a factor of 2 at every point. Extrapolations (these are *the* numbers that bound the exploration space):

| n_q | Predicted wall-clock | Candidates per 1,000 CPU-hours |
|---|---|---|
| 12 | 35 s | 103,000 |
| 16 | 580 s (measured 1,189 s) | 6,200 (measured 3,030) |
| 20 | 9.6×10^3 s = 2.7 h | 375 |
| 24 | 1.6×10^5 s = 44 h | 23 |
| 32 | 4.3×10^7 s = 1.4 yr | 0.07 |
| 40 | 1.2×10^10 s = 375 yr | — |

This prefactor-and-base form is the honest statement of the wall. **A ×2.016-per-qubit law means every 10 qubits costs 1,000×.** The 40-qubit [Fe₂S₂Cl₄]²⁻ result that ran on `ibm_marrakesh` is therefore not "a faster classical calculation" — it is a calculation with no classical counterpart at all (N_FCI ≈ 3.41×10^10 determinants). That is the correct framing for the QPU work: **access to otherwise-unreachable points, not throughput.**

### 8.2 Accuracy tiers and their costs

| Tier | Method | Target error | Cost per candidate | Basis |
|---|---|---|---|---|
| T0 | SMARTS/descriptor filters, Lipinski, PAINS | n/a | **10^-5–10^-4 s** | RDKit throughput, order-of-magnitude [UNVERIFIED] |
| T1 | uMLIP/GNN inference (energy, forces) | 20–60 meV/atom; **systematically under-predicts PES curvature** (Deng, npj Comput. Mater. 2025) | **10^-3–10^-2 s/GPU** [UNVERIFIED exact] | prior dossier |
| T2 | Docking / GCMC screen | enrichment only | **1–10 s/CPU-core** [UNVERIFIED] | Lyu 170M docked on a cluster |
| T3 | DFT single point / relaxation | 50–200 meV/atom formation energy | **~207 SCF single-points per relaxation** (OC20, measured ratio); 1–10 CPU-core-h per 30-atom cell [UNVERIFIED] | arXiv:2010.09990 |
| T4 | Kanad CASCI/NEVPT2 in an automated active space | <1.6 mHa vs FCI in-space | **T(n_q) = 7.76e-3 × 2.016^n_q s** (measured) | results.csv |
| T5 | SQD on IBM Heron | **+0.244 mHa** (naphthalene 16e,16o, 32 q, 30k shots); **≤0.51 mHa** across the N₂ curve (20 q) | QPU queue-bound: one job took 3,200 s and was still queued | results_scale.md |

`kohn`, the native HF code, is **61–78× slower than PySCF** on measured cases and has no XC functionals — it is not a screening tier and must not be presented as one.

### 8.3 The formula that converts space to budget

Let a funnel have tiers i = 0…T with pass fractions s_i and per-candidate costs c_i, starting from N₀ enumerated candidates. Then

```
Total cost  =  N₀ · Σ_i [ c_i · Π_{j<i} s_j ]
Candidates surviving to synthesis  =  N_synth = N₀ · Π_i s_i
```

and the number you must start with to have probability P of at least one confirmed hit, given a per-synthesised-candidate hit probability p:

```
N₀  =  ln(1 − P) / [ Π_i s_i · ln(1 − p) ]     ≈   2.303 / (p · Π s_i)    for P = 0.90, small p
```

| p (hit rate of what you synthesise) | N synthesised for 90% chance of ≥1 hit |
|---|---|
| 0.33 (V-SYNTHES, structure-based, strong target) | **6** |
| 0.15 (Lyu D4) | **15** |
| 0.05 | **45** |
| 0.01 | **230** |
| 10^-3 | **2,301** |
| 10^-4 | **23,000** |
| 10^-6 (blind HTS-like) | **2.3×10^6** |

**This is the whole scale in one line.** If your computation lifts p from 10^-4 to 0.15, you have converted a 23,000-compound synthesis programme into a 15-compound one — a ~1,500× reduction in wet-lab spend. That is the value proposition, and it is measurable. If your computation only achieves DAF ≈ 6, you have converted 23,000 into 3,800, which does not pay for a lab.

---

## 9. MASTER TABLE — space size → reachable subspace → candidates to evaluate per tier

"Cands @ tier" = the number that must actually pass through that tier for a realistic shot at one hit, using the survival fractions of §7 and the N₀ formula of §8.3. Costs assume the measured Kanad law for T4 and order-of-magnitude values elsewhere (flagged).

| Problem class | Raw space | Reachable subspace (buyable / stable / admissible) | T0 filter | T1 MLIP / T2 dock | T3 DFT | T4 Kanad CASCI | T5 SQD-QPU | Realistic synth N |
|---|---|---|---|---|---|---|---|---|
| **Drug-like small molecule, known target w/ structure** | GDB-17 1.66×10^11 | REAL Space 9.45×10^10 → Ro5 1.36×10^10 | 10^9–10^10 | **10^6–10^8 docked** | 10^3 (ligand-strain/QM-MM) | **10^1–10^2** (n_q ≤ 16) | 0–10 | **15–50** |
| **Focused analogue series (k=3, m=100)** | **1.0×10^6** | ~2.7×10^4 buyable | 10^6 | 10^4–10^5 | 10^2–10^3 | **10^1–10^2** | 1–5 | 20–100 |
| **Reaction / catalysis mechanism (the Kanad-native corner)** | 10^2–10^4 TS + IRC points per mechanism | all of it | n/a | n/a | 10^2–10^3 | **10^2–10^3 points at 12–20 q** | 1–20 geometries | 1–5 reactions |
| **Strongly-correlated TM cluster (FeS, Cu-oxo, Mn₄CaO₅)** | 10^1–10^3 structures of interest | all of it — **no classical CASCI exists above ~(20e,20o)** | n/a | n/a | 10^1–10^2 (broken-symmetry DFT, unreliable) | **fails: n_q 32–40 → 10^7–10^10 s** | **10^0–10^1 jobs** | 0 (this is a *method* deliverable, not a molecule) |
| **Inorganic crystal, ternary, E=83** | 4.03×10^7 compositions × 10^3 prototypes = **4.0×10^10** | E=45 industrial → 6.2×10^6 comps × 10^3 = 6.2×10^9; on-hull ≈10% | 10^9 | **10^6–10^8 MLIP relaxations** | 10^3–10^4 | 0 (periodic — Kanad has none) | 0 | 10^1–10^2 |
| **Inorganic, quaternary** | 7.0×10^9 comps × 10^3 = **7×10^12** | unreachable by anyone at any tier | — | 10^8 (ceiling) | 10^3 | 0 | 0 | 10^1 |
| **MOF (gas storage/separation)** | hypothetical 1.4×10^5–10^6 | **all of it** | 10^5 | 10^5 GCMC | 10^3–10^4 (QMOF-grade) | 10^1 (cluster models) | 0–2 | 5–20 |
| **Zeolite** | **2.6×10^6** hypothetical | **3.9×10^5** in feasible energy band; **~260** ever made | 10^6 | 10^5 | 10^3 | 10^1 | 0 | 2–10 |
| **2D material** | **C2DB 1.7×10^4** + prototype expansion 10^5 | all of it | 10^5 | 10^5 | **10^4 — full coverage feasible** | 10^1 | 0 | 1–10 |
| **Perovskite (ABX₃ / A₂BB′X₆)** | 4×10^3 / 7.8×10^4 | all of it | 10^5 | 10^5 | **10^4 — full coverage feasible** | 10^1 | 0 | 5–20 |
| **HEA (5 of 30 metals, 5 at% grid)** | **1.51×10^9** | ~10^7 after element-cost/criticality gate | 10^9 | 10^6 (SQS+MLIP) | 10^3 | 0 | 0 | 10^1 |
| **Polymer (sequence/repeat-unit)** | PI1M 10^6; 12-mer from 10 monomers **10^12** | 10^4 with real monomer supply | 10^6 | 10^5 | 10^2 | 10^1 (oligomer models) | 0 | 5–20 |
| **Catalyst surface + adsorbate** | OC20-scale 10^6 relaxations = 2.6×10^8 SCF | all of OC20 is public; new chemistry 10^4–10^5 | 10^6 | **10^6–10^7 MLIP** | 10^3–10^4 (207 SCF/relax) | 10^1–10^2 (cluster-model active site) | 1–5 | 5–20 |

---

## 10. What this means for a 1–3 person team with Kanad

1. **Do not compete on space size.** Every space above is either already enumerated by someone free (GDB, OC20, C2DB, Deem) or owned by a vendor (Enamine, Chemspace, eMolecules). There is no enumeration moat left.
2. **Compete where the space is 10^3–10^5 and the accuracy bar is high.** Zeolites (2.6M → 390k feasible → 260 made), MOFs (1.4×10^5), 2D materials (1.7×10^4), perovskites (7.8×10^4), and — the strongest fit — **reaction mechanisms and strongly-correlated active sites, where the "space" is 10^1–10^3 points and nobody else can compute them at all.**
3. **The measured ×2.016-per-qubit law is the binding constraint on the wavefunction tier.** Kanad is affordable to n_q ≈ 20 (2.7 h/candidate) on the current laptop; above 24 qubits you need the MI300X path (`rocm-planck`) or the QPU. A GPU speedup S moves the affordable ceiling only to n_q ≈ 20 + log₂(S)/1.012 — a 1,000× speedup buys ten qubits.
4. **Sell the adjudication, priced against the funnel.** §8.3 says lifting p from 10^-4 to 0.15 turns 23,000 syntheses into 15. At an Indian CRO cost of roughly ₹15,000–60,000 per novel compound synthesised [UNVERIFIED — quote it], 23,000 → 15 is a saving of order ₹35–140 crore per programme. That is the number to put on a slide, not 10^60.
5. **Every claim you make must be a coverage claim with a denominator.** "We computed all 17,001 C2DB monolayers at NEVPT2-quality on the 12 that matter" is a fundable sentence. "We searched chemical space" is not.

---

## Sources

- GDB-11/13/17/20 sizes — https://gdb.unibe.ch/downloads/ (live 2026-09-11); Fink & Reymond, *JCIM* 2007, 47, 342; Blum & Reymond, *JACS* 2009, 131, 8732; Ruddigkeit et al., *JCIM* 2012, 52, 2864; Buehler, Javor & Reymond, *ChemRxiv* 2026 (GDB-20)
- Bohacek, McMartin & Guida, *Med. Res. Rev.* 1996, 16, 3–50 — DOI 10.1002/(SICI)1098-1128(199601)16:1<3::AID-MED1>3.0.CO;2-6 [publisher 403 this session]
- Enamine REAL Space — https://enamine.net/compound-collections/real-compounds/real-space-navigator
- Enamine REAL Database — https://enamine.net/compound-collections/real-compounds/real-database
- Enamine REAL tiers/success rates — https://enamine.net/compound-collections/real-compounds/real-compound-libraries
- Enamine building blocks — https://enamine.net/building-blocks/building-blocks-catalog
- Commercial chemical space sizes (xREAL, Freedom, GalaXi, eXplore, AMBrosia, CHEMriya, VAST, AuriVerse, LifeCheMyriads) — https://www.biosolveit.de/chemical-spaces/
- eMolecules — https://www.emolecules.com/
- Mcule — https://mcule.com/database/
- ZINC-22 — https://cartblanche22.docking.org/ ; Tingle et al., *JCIM* 2023, DOI 10.1021/acs.jcim.2c01253
- CAS REGISTRY — https://www.cas.org/cas-data/cas-registry
- PubChem counts — live SDQ query, https://pubchem.ncbi.nlm.nih.gov/sdq/sdqagent.cgi (2026-09-11)
- CSD — https://www.ccdc.cam.ac.uk/solutions/about-the-csd/
- ICSD — https://en.wikipedia.org/wiki/Inorganic_Crystal_Structure_Database (Aug 2025 figure)
- COD / OQMD / Materials Project / NOMAD / Alexandria counts — OPTIMADE endpoints, live 2026-09-11: https://www.crystallography.net/cod/optimade/v1/structures ; https://oqmd.org/optimade/v1/structures ; https://optimade.materialsproject.org/v1/structures ; https://nomad-lab.eu/prod/v1/optimade/v1/structures ; https://alexandria.icams.rub.de/pbesol/v1/structures
- GNoME — Merchant et al., *Nature* 624, 80 (2023), DOI 10.1038/s41586-023-06735-9 ; https://deepmind.google/discover/blog/millions-of-new-materials-discovered-with-deep-learning/
- Matbench Discovery leaderboard + WBM/MPtrj dataset sizes — https://matbench-discovery.materialsproject.org/ and /data (live 2026-09-11)
- OC20 — Chanussot et al., arXiv:2010.09990
- C2DB — https://c2db.fysik.dtu.dk/ (live)
- QMOF — https://github.com/Andrew-S-Rosen/QMOF
- hMOF — Wilmer et al., *Nature Chemistry* 4, 83 (2012), DOI 10.1038/nchem.1192
- Hypothetical zeolites — Pophale, Cheeseman & Deem, *PCCP* 13, 12407 (2011), DOI 10.1039/c0cp02255a ; http://www.hypotheticalzeolites.net/
- IZA framework types — https://www.iza-structure.org/databases/
- PI1M — Ma & Luo, *JCIM* 60, 4684 (2020), DOI 10.1021/acs.jcim.0c00726 ; https://github.com/RUIMINMA1996/PI1M
- Ultra-large docking hit rates — Lyu et al., *Nature* 566, 224 (2019), DOI 10.1038/s41586-019-0917-9
- Synthon-based screening — Sadybekov et al., *Nature* 601, 452 (2022), DOI 10.1038/s41586-021-04220-9
- Kanad measured wall-clock — `/home/mk/deeprealm/kanad-framework/benchmarks/results/results.csv` and `results_scale.md`; hardware: 13th Gen Intel Core i7-1360P, 16 threads, 16 GB RAM, no GPU
- Prior DeepRealm dossiers — `research/industry/data-sources.md`, `research/industry/candidate-to-reality.md`, `research/assets/kanad-core.md`, `research/assets/kohn-dft.md`
