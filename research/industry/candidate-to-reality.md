# From Computed Candidate to Real Recipe: State of the Art and the Defensible Gap

**Prepared for:** DeepRealm Labs (Mukul Kumar, mk@deeprealm.in) — post-Kanad pivot intelligence base
**Scope:** Part A candidate generation · Part B synthesisability & routes · Part C protocol generation · Part D verdict
**As of:** 2026-09-10. All figures dated. Unverified items are explicitly marked `[UNVERIFIED]`.
**Method note:** WebSearch quota was exhausted at session start; research was done by direct API/primary-source retrieval (OpenAlex API, arXiv, publisher PDFs, vendor sites) via curl/WebFetch. This actually improved source quality — nearly everything below traces to a DOI or a vendor's own page.

---

## 0. Headline

The **candidate-generation** half of the problem is now genuinely industrialised: universal ML interatomic potentials, diffusion generative models, and co-folding networks are real, fast, and measurably good on their own benchmarks. The **candidate-to-reality** half is not. Every large public claim of end-to-end autonomous discovery published since 2023 that has been independently audited has been substantially walked back — GNoME's novelty claims (Cheetham & Seshadri, 2024), the A-Lab's novelty claims (Leeman et al. 2024; formal *Nature* Author Correction issued **January 2026**), and Boltz-2's affinity resolution (Coveney group, JCTC 2026). The defensible technical gap is not "better generative models". It is **the verification, characterisation and condition-transfer layer** that sits between a proposed structure and a validated physical sample.

---

## Part A — Candidate Generation: what actually works

### A.1 Universal MLIPs / foundation potentials (inorganic)

Matbench Discovery is the only leaderboard with a **prospective-style** protocol (train on Materials Project / OMat24 / sAlex, predict the WBM discovery set). Fetched 2026-09-10:

| Rank | Model | CPS | F1 | DAF | E-above-hull MAE (eV/at) | κ_SRME | Date |
|---|---|---|---|---|---|---|---|
| 1 | TECE-OAM-RRA-1.0 | 0.908 | 0.929 | 6.073 | 0.018 | 0.093 | 2026-07-05 |
| 2 | EquFlashV2 | 0.907 | 0.929 | 6.069 | 0.018 | 0.094 | 2026-06-11 |
| 3 | EquiformerV3+DeNS-OAM | 0.902 | 0.931 | 6.074 | 0.018 | 0.118 | 2026-04-07 |
| 4 | GRACE-3L-OAM-L | 0.900 | 0.925 | 6.041 | 0.018 | 0.121 | 2026-07-02 |
| 7 | eSEN-30M-OAM (Meta) | 0.888 | 0.925 | 6.069 | 0.018 | 0.170 | 2025-03-17 |
| 10 | MatRIS-10M-OAM | 0.877 | 0.921 | 6.039 | 0.019 | 0.218 | 2025-10-29 |

**Read the DAF, not the F1.** Discovery Acceleration Factor has plateaued at **~6×** across the entire 2025–2026 frontier while F1 crept from ~0.92 to ~0.93. Six-fold enrichment over random screening is useful, not transformative. The MAE of 0.018 eV/atom is comfortably below the ~0.024 eV/atom scale of a typical stability decision — but that is DFT-vs-DFT agreement, **not** DFT-vs-experiment.

**Honest failure mode (the important one):** Deng et al., *npj Computational Materials* 11 (2025) 9 — "Systematic softening in universal machine learning interatomic potentials" (137 citations by 2026). M3GNet, CHGNet and MACE-MP-0 all **systematically underpredict potential-energy-surface curvature**, hence underpredict energies and forces on surfaces, defects, solid-solution energetics, ion-migration barriers, phonon modes and general high-energy states. Cause: pre-training datasets are biased toward near-equilibrium relaxation trajectories. The good news for a builder — the error is *systematic*, and the authors show fine-tuning on as little as **a single additional data point** substantially rectifies it. Practical implication: **any uMLIP result about a barrier, a surface, an interface or a defect is suspect until fine-tuned**, and those are exactly the quantities that govern synthesis.

Frontier models and their honest positioning:
- **MACE-MP-0** (arXiv:2401.00096): stable MD across solids, liquids, gas phase, reactions, interfaces, even a small protein; authors claim "qualitative and at times quantitative" ab initio accuracy — note the hedge.
- **MatterSim** (Microsoft, arXiv:2405.04967): 0–5000 K, up to 1000 GPa; Gibbs free energies to **15 meV/atom vs experiment up to 1000 K**; up to 97% data reduction on fine-tuning. This is the only foundation potential that seriously targets *finite-temperature free energies*, which is what synthesis actually depends on.
- **UMA** (Meta FAIR, arXiv:2506.23971): trained on **~500 million** unique 3D structures; UMA-medium is 1.4 B parameters with ~50 M *active* per structure via a mixture-of-linear-experts; a single model without fine-tuning matches domain specialists.
- **OMC25** (*Sci Data* 2026): 27 M molecular-crystal structures from ~230 k relaxations of ~50 k organic molecules at PBE+D3 — the first dataset large enough to train MLIPs for organic solid-form work.

### A.2 Generative models for crystals and molecules

- **GNoME** (Merchant et al., *Nature* 624, 80, 2023): **2.2 M** structures below the then-current convex hull, **381,000** on the final hull, **736** independently experimentally realised.
- **The audit:** Cheetham & Seshadri, *Chem. Mater.* 36 (2024) 3490 — "we examine the claims of this work here, unfortunately finding **scant evidence for compounds that fulfil the trifecta of novelty, credibility, and utility**." Their diagnosis: the pipeline generated ordered stoichiometric structures that in reality are known disordered solid solutions, and lacked crystallographic/synthetic domain expertise.
- **MatterGen** (Microsoft, arXiv:2312.03687): diffusion over atom types + coordinates + lattice, with adapter modules for property conditioning. Reported: **>2× more likely to be novel *and* stable** and **>15× closer to the local energy minimum** than prior generative models. That "15× closer to the local minimum" number is a tell — prior generative crystal models were producing structures so far off-minimum that they were physically meaningless.

**Net:** generative models have solved *proposal diversity*. They have not solved *credibility*. The bottleneck moved from "can we enumerate?" to "can we tell which of these 2.2 million things is a real, distinct, orderable phase?"

### A.3 Structure, docking and affinity (molecules / drug discovery)

| Capability | Best-in-class 2025–26 | Measured reality |
|---|---|---|
| Complex structure | AlphaFold3, Boltz-1/2, Chai-1, Protenix | Beat classical docking on most VS benchmarks, but degrade sharply on novel-target classes (GPCRs under-represented in training) — Shen et al., *Chem. Sci.* 2026, D5SC06481C |
| Pose physicality | PoseBusters test suite | Buttenschoen, Morris & Deane, *Chem. Sci.* 2024: **no DL docking method outperformed AutoDock Vina / CCDC GOLD** on combined physical plausibility + generalisation to novel sequences |
| Physics fidelity | — | Masters, Mahmoud & Lill, *Nat. Commun.* 16 (2025) 63947: co-folding models fail adversarial tests built on established physical/chemical principles → **overfitting to training-corpus features, not learned physics** |
| Affinity (AI) | Boltz-2 (bioRxiv 2025.06.14.659707) | First AI model to *approach* FEP performance, **≥1000× cheaper** |
| Affinity (AI) — audit | Coveney group, *JCTC* 2026, 10.1021/acs.jctc.6c01334 | 16,780 cpds (3CLPro) + 21,702 (TNKS2): only weak-to-moderate global correlation; on the **top-100 compounds — the ones you would actually make — no significant correlation** with ESMACS free energies; frequent saturation-state errors. Verdict: "lacks the energetic resolution required for lead identification." |
| Affinity (physics) | FEP+ (Schrödinger) | Schindler et al., *JCIM* 60 (2020) 5457 — first large-scale **prospective** industrial deployment (Merck KGaA) plus an 8-target public benchmark. Community-accepted working accuracy ~1 kcal/mol RMSE retrospectively; prospective project accuracy is materially worse and system-dependent. [Exact prospective RMSE per project: UNVERIFIED — get the paper.] |

The Coveney result is the single most important sceptical data point in Part A: **AI affinity models are good at the ranking task you benchmark and bad at the ranking task you need** (discriminating among the top ~100 nominees).

### A.4 Crystal structure prediction / polymorphs

CCDC's **seventh blind test** (Hunnisett et al., *Acta Cryst. B* 80, 2024, two papers — structure generation and structure ranking; 22 groups on ranking):
- Many methods succeeded on a small flexible agrochemical; **few groups succeeded on the higher-complexity systems** (Si/I-containing molecule, Cu coordination complex, flexible polymorphic drug candidate, morpholine salt).
- Periodic **DFT-D** methods agreed with experiment within expected error margins; system-specific **AIMNet** ML potentials matched in many cases — the first credible signal that MLIPs can replace DFT-D for solid-form ranking.
- **Crystallographic disorder was the recurring theme** — both a challenge for analysis and the headline achievement (two groups blindly predicted disorder for the first time).
- Free-energy corrections at ambient temperature helped only on some targets.
- A PXRD-assisted exercise succeeded in solving a structure from a *low-quality* powder pattern — directly relevant to autonomous characterisation.

CSP is therefore near-usable for small rigid-to-moderately-flexible organics and not usable for coordination complexes, salts/hydrates of real complexity, or anything disordered.

### A.5 What DFT/quantum adds, and where quantum advantage is real

**DFT adds:** absolute energetics anchored to a functional, reaction/decomposition energies for phase-diagram construction, and the training labels that every MLIP eats. It does *not* add finite-temperature entropy, kinetics, disorder, or defect chemistry without substantial extra machinery.

**Quantum computing — the honest position.** Lee, Lee, Zhai, Tong, Dalzell et al., *Nat. Commun.* 14 (2023) 1955, "Evaluating the evidence for exponential quantum advantage in ground-state quantum chemistry" (249 citations): after numerical study of state preparation and empirical complexity analysis of classical heuristics, **"evidence for such an exponential advantage across chemical space has yet to be found"**; polynomial speedups may still exist. This paper is from authors *inside* the quantum-computing effort (Google/Caltech/AWS), which is why it carries weight.

What *is* real on hardware, as of 2026:
- **SQD (sample-based quantum diagonalization)** is the credible near-term workhorse: largest electronic-structure quantum simulation to date at **77 qubits** (Robledo Moreno et al.); extended-SQD for excited states, applied to N₂ in a correlation-consistent basis and to a **[2Fe-2S] cluster** (*Quantum Sci. Technol.* 2025, 10.1088/2058-9565/adb781); CH₂ as a (6e, 23o) active space on **52 qubits** with post-SQD orbital optimisation (*JCTC* 2025, 10.1021/acs.jctc.5c00075) — where the authors themselves report the **triplet state was less reliable** than the singlet.
- **Krylov diagonalization** of large many-body Hamiltonians on a quantum processor (*Nat. Commun.* 2025, s41467-025-59716-z).

**Assessment for DeepRealm:** your 40-qubit FeS-cluster SQD run on ibm_marrakesh is on exactly the frontier the field considers legitimate — strongly correlated transition-metal active spaces where CASSCF/DMRG struggle. But note the load-bearing caveat: **SQD's accuracy is validated against classical selected-CI on the same active space**, which means the classical method is still available. The defensible claim is "competitive on hard active spaces at usable cost", never "classically intractable". Marketing that claims exponential advantage for generic molecular ground states is contradicted by the field's own best evidence.

---

## Part B — Synthesisability and routes

### B.1 Organic retrosynthesis: what the tools actually are

| Tool | Owner | Method | Availability | Notable measured facts |
|---|---|---|---|---|
| **ASKCOS** | MIT (Coley/Jensen/Green) | 4 one-step models (template-based + template-free), MCTS + Retro* tree search, Interactive Path Planner; condition rec., forward outcome, impurity/regio/site-selectivity, solubility, QM descriptors | Open source | *Acc. Chem. Res.* 2025 (5c00155) / arXiv:2501.01835; "has assisted hundreds of medicinal, synthetic and process chemists" |
| **AiZynthFinder** | AstraZeneca | MCTS + NN template policy + filter policy | Open source (MIT) | *J. Cheminform.* 12 (2020) 70: solution typically **<10 s**, full search **<1 min**. v4.0 (*J. Cheminform.* 2024, 00860-x): large-scale analysis over **several hundred thousand targets** from 3 years of industrial use |
| **SYNTHIA** (ex-Chematica) | Merck KGaA / Sigma-Aldrich | **Expert-coded rules**, 21 years of development | Commercial SaaS | Catalogue of **>12 M commercially available building blocks**; returns **>50 pathways** per query with conditions, publications, protecting-group handling |
| **IBM RXN** | IBM | Transformer forward/retro, cloud + RoboRXN hardware | Free web tier | Widely used as a baseline; not benchmarkable in controlled frameworks (see Syntheseus) |
| **Molecule.one "Maria"** | Molecule.one (Warsaw/SF) | Agentic frontier models + **micro-litre-scale HTE lab** + proprietary data | Commercial | CAS strategic collaboration (Aug 2023); **OpenAI collaboration on Chan-Lam coupling, June 2026** — GPT-5.4 + Maria chose the research area, generated and rated proposals, and ran the experiments; company claims "10× higher hit rates at 3–10× lower cost" *(vendor claim, not independently verified)* |
| **Spaya** (Iktos), **Manifold** (PostEra), **Chemical.AI**, **ICSynth** | various | template/ML hybrids | Commercial | Public head-to-head accuracy data essentially absent `[UNVERIFIED]` |

### B.2 The benchmark problem — read this before believing any success rate

- **Syntheseus** (Maziarz, Tripp et al., *Faraday Discuss.* 2024, D4FD00093E; arXiv:2310.19796): "imperfect benchmarks and inconsistent comparisons mask systematic shortcomings of existing techniques." Under controlled evaluation **the ranking of state-of-the-art models changes**. Documented pathologies: top-*k* accuracy on USPTO-50K is a poor proxy for planning utility; duplicate handling in top-*k* can inflate GLN by **up to 5.8%**; multiple incompatible versions of "USPTO-FULL" circulate under one name; stereochemistry handling is inconsistent; and reported USPTO-50K results were later found flawed.
- **PaRoutes** (Genheden & Bjerrum, *Digital Discovery* 2022, D2DD00015F): patent-derived multi-step route benchmark with route-quality and route-diversity metrics — the least-bad multi-step benchmark available.
- **"Models Matter"** (Torren-Peraire et al., *Digital Discovery* 2024, D3DD00252G): the single-step model choice materially changes the routes a planner produces — you cannot evaluate the search algorithm independently of the one-step model.
- **The upstream lesson:** Chuang & Keiser, *Science* 362 (2018) eaat8603 — in the flagship C–N cross-coupling yield-ML study, models trained on **random-valued features** could not be distinguished from models trained on chemical features under the original experimental design. (Doyle et al. responded, eaat8763, defending out-of-sample performance.) The controversy is the point: **chemistry ML routinely ships without classical ML controls.**

**Consequence:** there is no trustworthy published number for "what fraction of routes proposed by tool X are executable in a real lab." The nearest honest industrial proxy is Enamine's REAL Space: **169 well-validated parallel-synthesis protocols × 202,620 in-stock building blocks = 94.5 billion make-on-demand molecules, delivered in 3–4 weeks at a stated success rate of >80%.** That is what a *solved* synthesisability problem looks like — and it is solved by radically constraining chemistry, not by predicting it.

### B.3 Synthetic accessibility scores

SAscore (fragment-frequency + complexity penalty), SCScore (learned from reaction-corpus complexity ordering), SYBA (Bayesian), RAscore (trained on AiZynthFinder solvability). Critical assessment: Skoraczyński et al., *J. Cheminform.* 15 (2023) 6 — these scores "in most cases well discriminate feasible molecules from infeasible ones" and can be used as pre-retrosynthesis heuristics to prune search, **but they must be crafted for the specific planner** they are boosting; they are not planner-agnostic. Buyability-constrained search (stock file = eMolecules / Enamine / MCule / in-house inventory) remains the single most effective practical constraint.

### B.4 Inorganic synthesis prediction — the weak link

There is no Corey-style retrosynthesis for solids. What exists:

| Resource | Size | Source |
|---|---|---|
| Kononova et al. text-mined solid-state recipes | **19,488** synthesis entries from 53,538 paragraphs | *Sci. Data* 6 (2019) 203 |
| He et al. precursor-recommendation knowledge base | **29,900** solid-state recipes | *Sci. Adv.* 9 (2023) adg8180 |
| Solution/sol-gel/hydrothermal text-mined sets | thousands each | Ceder group follow-ons |
| SynthDB | community synthesis DB | `[UNVERIFIED — could not confirm current size/licence]` |

**Best published precursor-selection result:** He et al. learn chemical similarity between materials from literature and refer a new target to precedent syntheses of similar materials. Proposing **five** precursor sets for each of **2,654 unseen targets** gives a success rate of **at least 82%**.

**Read the definition of "success" carefully:** it means one of the five proposed precursor sets *matches what the literature used*, not that the synthesis works. It is a literature-recall metric. There is no published model that predicts temperature/time/atmosphere/heating profile for a genuinely novel target with validated accuracy. The A-Lab's own results (below) are the closest thing to a prospective test, and they show what happens.

---

## Part C — Protocol generation: what the literature actually shows

### C.1 Chemputer / XDL / Chemify

- Steiner et al., *Science* 363 (2019) eaav2211: an abstraction mapping reported methodological instructions to discrete automatable unit operations, implemented in a modular robotic platform via **χDL (XDL)**. Validated on **three** pharmaceuticals — diphenhydramine·HCl, rufinamide, sildenafil — with yields/purities comparable to or better than manual.
- Angelone et al., *Nat. Chem.* 13 (2021) 63: "universally programmable chemical synthesis machine" converging multiple synthetic paradigms.
- Rohrbach et al., *Science* 377 (2022) abo0058: a database of **100 molecules** encoded as XDL covering transition-metal couplings, heterocycle formation, FGIs and multicomponent reactions. **"More than 50 entries from the database have been downloaded and robotically run in seven modular chemputers"** with yields/purities comparable to an expert chemist, plus automated chromatographic purification.
- Commercial vehicle: **Chemify** (Glasgow; ARC + "Maryhill Chemifarm" production units, per chemify.io as of 2026-09).

**The honest reading.** This is the strongest evidence anywhere that a *machine-readable protocol language* is viable. But: (a) the demonstrated set is ~100 curated literature reactions in solution phase, hand-encoded, not auto-generated from a retrosynthesis output; (b) only ~half were actually run robotically; (c) the reaction classes are those the module set supports — no glovebox chemistry, no deep-cryogenic work, no heterogeneous solid dosing beyond what the hardware handles; (d) I found **no independent third-party reproduction of the ChemPU results outside Cronin-affiliated labs** `[UNVERIFIED — absence of evidence, searched OpenAlex for Matters Arising / Comments and found none]`. Treat vendor throughput and generality claims as unvalidated until an outside group publishes.

### C.2 LLM-driven protocol writing

- **Coscientist** (Boiko, MacKnight, Kline & Gomes, *Nature* 624, 570, 2023): GPT-4 + internet search + documentation search + code execution + experimental automation; six tasks including successful **Pd-catalysed cross-coupling reaction optimisation**. The paper's own framing is "(semi-)autonomous".
- **ChemCrow** (M. Bran, Cox, Schilter, White, Schwaller, *Nat. Mach. Intell.* 6, 525, 2024): GPT-4 + **18 expert-designed tools**; autonomously planned and executed syntheses of an insect repellent and three organocatalysts, and guided discovery of a novel chromophore. Its central finding is architectural and important: **the bare LLM is bad at chemistry; the tools do the chemistry; the LLM does the orchestration.**
- **CLAIRify** (Yoshikawa, Skreta et al., *Auton. Robots* 2023): natural language → XDL via **iterative prompting + program verification** in a data-scarce DSL, then execution through PDDLStream task-and-motion planning to avoid spills and collisions. This is the correct engineering shape — *verified* generation into a constrained language, not free-form generation.
- **ChemAgents** (Song, Luo et al., *JACS* 147 (2025), 4c17738): on-board Llama-3.1-70B, hierarchical multi-agent (Task Manager + Literature Reader, Experiment Designer, Computation Performer, Robot Operator) over a Literature DB, Protocol Library, Model Library and automated lab; seven tasks.

**Documented error rates:** the published autonomous-chemistry papers **report successes, not error rates**. None of Coscientist, ChemCrow or ChemAgents publishes a per-step protocol error rate, a hallucinated-reagent rate, or a hazard-miss rate against a held-out protocol corpus. This is a genuine hole in the literature and a genuine opportunity. Safety was addressed in Coscientist and ChemCrow only as red-teaming anecdotes on refusal to synthesise controlled/chemical-weapons agents — necessary, but not a quantified safety evaluation.

### C.3 A-Lab — the most instructive result in the whole field

Szymanski, Rendy, Fei et al., *Nature* 624 (2023) 86. Workflow: Materials Project + DeepMind hull screening → air-stability filter → NLP-model recipe proposal from text-mined literature → temperature model → robotic powder dosing → box furnaces → XRD → ML phase ID → **automated Rietveld refinement** → ARROWS³ active learning on computed reaction energies.

- **Result as published in the current PDF: 36 of 57 targets in 17 days (63%).** (The originally circulated figure was 41 of 58.)
- **Failure modes, quantified by the authors:** *slow reaction kinetics* — **11 of the 17** failures, all containing steps with driving forces <50 meV/atom; *precursor volatility* (disrupted all phosphate-target experiments); *product amorphisation* (melting suppressing crystallisation); *computational inaccuracy* (e.g. a target the hull predicted at 120 meV/atom above hull; errors in the computed energy of LaMnO₃ distorting the local hull).
- **The audit:** Leeman, Liu, Stiles, Lee, Bhatt & Schoop, *PRX Energy* 3 (2024) 011002 (103 citations). They re-examined **all 43** claimed products and identified four common analytical shortfalls, concluding: **"no new materials have been discovered in that work."** Two specific findings: (i) **automated Rietveld analysis of powder XRD is not yet reliable**; (ii) **two-thirds of the claimed successes are likely known compositionally-disordered versions of the predicted ordered compounds** — because DFT databases represent everything as ordered structures with elements on distinct crystallographic sites, whereas real solids share sites, raising symmetry and landing you on a known alloy or solid solution.
- **The resolution:** *Nature* **Author Correction, 19 January 2026** (10.1038/s41586-025-09992-y): "concerns were raised about the unambiguous identification of the compound structures using diffraction as well as the original claims of material novelty. We acknowledge that the original claims of material novelty were subject to misinterpretation — their intention was to indicate that the materials were **new to the prediction platform, not necessarily new to science**."

---

## Part D — The Verdict: where the real, defensible gap is

**The gap is not generation. The gap is adjudication.**

Every audited failure in this dossier has the same shape. A model produced a *proposal* in a representation that cannot express the thing that actually forms (ordered crystal vs disordered solid solution; a single converged pose vs a conformational ensemble; a topological route vs a route with conditions), and then a *measurement pipeline that could not tell the difference* signed off on it. GNoME, A-Lab and Boltz-2 all failed at the same joint: **the interface between a computed object and a physical observable.**

Here are the specific unsolved sub-problems, ranked by how ownable they are.

**D.1 — Automated structure verification from powder diffraction. This is the single highest-value unsolved problem in inorganic materials.**
The A-Lab correction exists *because* automated Rietveld refinement is unreliable, and Leeman et al. named this as improvement item (i) for the whole community. Nobody has shipped a trustworthy AI Rietveld system. The problem is well-posed, has abundant training data (ICSD, COD, PDF-4+, plus simulated patterns), has an unambiguous success criterion, and its absence currently invalidates every autonomous inorganic-synthesis claim. **A company that owns "given this PXRD pattern, what is actually in the crucible, with calibrated uncertainty and an explicit disorder hypothesis" owns the referee's whistle for the entire field.** This is a data + verification play, which fits DeepRealm's demonstrated pipeline capability far better than another generative model does.

**D.2 — Disorder, off-stoichiometry and site-sharing as first-class computational objects.**
Leeman et al.'s improvement item (ii). DFT databases and every generative model trained on them emit ordered, stoichiometric, distinct-site structures. Real solids are disordered. Two-thirds of A-Lab's "new" compounds evaporated on this single point. Nobody has an economical way to represent and rank partially-occupied structures at scale — special quasirandom structures and cluster expansions exist but do not run at screening throughput. Note that uMLIPs make this worse: they are *softest* exactly where configurational disorder lives.

**D.3 — Kinetics and reaction pathway, not thermodynamics.**
A-Lab's dominant failure mode was slow kinetics: **11 of 17 failures had all-step driving forces below 50 meV/atom**. Every screening pipeline in existence ranks by thermodynamic stability (E above hull). Nobody screens by *attainability*. The unsolved problem: given a target and a precursor set, predict whether a pathway with adequate driving force at each step exists, and at what temperature. ARROWS³ is the only serious attempt and it is an in-loop optimiser, not a predictor. Combine this with D.2 and you get the real question: **"is this phase reachable?" — which is not the same question as "is this phase stable?"**

**D.4 — Condition prediction and transfer, for both organics and inorganics.**
Retrosynthesis gives you a *topology*. A recipe is topology + reagent equivalents + solvent + temperature + time + atmosphere + workup + purification + scale-dependent mixing/heat-transfer. ASKCOS has a condition-recommendation module; no one has published prospective accuracy on novel chemistry. For inorganics, He et al.'s 82% is precursor *recall from literature*, not condition prediction. The scale transfer problem — mg → g → kg — is barely addressed computationally at all, and it is where industrial value concentrates.

**D.5 — Executable-protocol semantics with verification, not free-form LLM text.**
CLAIRify's architecture is right: generate into a constrained DSL, then *verify the program* before execution. XDL is the only serious candidate DSL and it is Cronin-adjacent, incompletely open, and covers only solution-phase organic unit operations. There is no XDL for solid-state ceramics, no XDL for formulation, no XDL for biology. And there is **no published per-step error rate for LLM-generated protocols anywhere** — which means anyone who builds the eval set defines the metric for the field.

**D.6 — The measurement bottleneck generally.**
The pattern generalises past XRD: NMR structure elucidation, LC-MS purity assignment, in-line Raman/IR reaction monitoring, thermogravimetry interpretation. In every autonomous lab published, the analytical-interpretation step is the least automated and least reliable component, and it is where the false positives are generated. Making a sample is roughly solved by robotics; *knowing what you made* is not.

**D.7 — Discriminating among the top 100, not the top 10,000.**
Coveney's Boltz-2 finding is a general law, not a Boltz-2 quirk: models trained to rank broad chemical space have **no energetic resolution inside the shortlist**. Every screening funnel therefore has an unmanaged discontinuity right before the expensive step. The gap between a cheap ranker and FEP/DFT is the most commercially valuable few kcal/mol in the industry, and Boltz-2's own claim — approaching FEP at 1000× less cost — is precisely the claim that failed the top-100 test.

### What this means for DeepRealm specifically

1. **Do not compete on foundation potentials or generative models.** Matbench Discovery shows the frontier is a crowded, well-funded, incrementally-improving leaderboard (DAF stuck at ~6× while a dozen labs push F1 by 0.01/year). Meta, Microsoft, Google and Radical AI are all there.
2. **Compete on adjudication and verification.** D.1 (AI Rietveld / phase identification with uncertainty), D.3 (attainability vs stability), and D.5 (protocol eval sets and verified DSL generation) are unowned, are data-and-pipeline problems, and are exactly the shape of the OpenAlex/PubMed harvester already built.
3. **The quantum asset is a wedge, not a product.** SQD on strongly-correlated transition-metal active spaces is defensible where classical CASSCF/DMRG is strained — catalysis with 3d metals, magnetic exchange couplings, spin-state ordering in FeS/Mn clusters. Position it as *one adjudicator among several* inside a verification stack, benchmarked honestly against selected-CI. Never claim exponential advantage; the field's own best evidence (Lee et al., *Nat. Commun.* 2023) says it isn't there.
4. **Assume any published success rate is 2–3× optimistic** until an independent group with wet-lab expertise has audited it. That has now been true of GNoME, A-Lab, DL docking, and AI affinity prediction, in every case within 18 months of publication.

---

## Data sources for the pipelines (harvestability, cost, licence)

| Source | Access | What it gives | Cost / limits |
|---|---|---|---|
| **Materials Project API** (`api.materialsproject.org`, `mp-api`) | Free API key | ~170k+ DFT structures, energies, hulls, phonons, elasticity, MPtrj trajectories | Free, key-rate-limited; CC-BY 4.0 |
| **OQMD / AFLOW / NOMAD / Alexandria (Materials Cloud)** | Free REST + bulk | Millions of DFT entries; NOMAD has raw calculation inputs/outputs | Free; CC-BY |
| **GNoME structures** | Free bulk (Google DeepMind release) | 381k hull structures + 2.2M below-hull | Free, CC-BY |
| **OMat24 / OMol25 / OMC25 / OpenCatalyst OC20-22** (Meta FAIR) | Free bulk download | 100M+ DFT force/energy labels; OMC25 = 27M molecular-crystal structures | Free; permissive |
| **COD (Crystallography Open Database)** | Free bulk + REST | ~500k experimental crystal structures | Free, public domain |
| **ICSD** | Paid licence (FIZ Karlsruhe) | ~300k curated *experimental* inorganic structures — the gold standard for phase ID | Institutional subscription `[UNVERIFIED pricing]` |
| **CSD** (Cambridge Structural Database) | Paid licence (CCDC) | ~1.3M organic/metal-organic experimental crystal structures + CSD Python API | Institutional; academic discount `[UNVERIFIED pricing]` |
| **PDF-4+ / ICDD** | Paid | Reference powder patterns for phase ID | Commercial `[UNVERIFIED pricing]` |
| **Text-mined inorganic synthesis recipes** (Ceder group) | Free download | 19,488 solid-state recipes (Kononova 2019); 29,900-recipe knowledge base (He 2023); solution/hydrothermal sets | Free, CC-BY |
| **Open Reaction Database (ORD)** | Free; GitHub + Hugging Face LFS mirror | Structured reaction records with conditions/outcomes in protobuf schema | Free; CC-BY (data), Apache (code) |
| **USPTO reaction corpus** (Lowe) | Free bulk | ~1.8M–3.7M patent reactions — the substrate for every open CASP model | Free, public domain |
| **Pistachio / Reaxys / CAS SciFinder-n** | Paid | 40M–150M+ curated reactions with conditions and yields; the real industrial corpus | High five-to-six-figure USD/yr `[UNVERIFIED pricing]` |
| **PubChem / ChEMBL / BindingDB / PDBbind / Polaris** | Free API + bulk | Bioactivity, assays, affinities; ChEMBL is CC-BY-SA 3.0 | Free; ChEMBL FTP bulk |
| **PDB / AlphaFold DB** | Free | Experimental + predicted structures | Free |
| **Enamine REAL / REAL Space, Mcule, eMolecules, ZINC-22** | Free catalogue search; paid compounds | **94.5B** make-on-demand molecules from **169 protocols × 202,620 building blocks**; delivery 3–4 weeks, **>80% synthesis success** | Catalogue free; per-compound purchase |
| **protocols.io** | Free API | Human-written, versioned, DOI'd experimental protocols — the best available training corpus for protocol generation | Free API; CC-BY for public protocols |
| **OpenAlex / Crossref / PubMed / Semantic Scholar / ORCID** | Free API | The literature graph — DeepRealm already operates this pipeline | Free; polite-pool rate limits |
| **Matbench Discovery / PaRoutes / Syntheseus / PoseBusters / SAMPL** | Free, open source | Evaluation harnesses — build on these rather than inventing metrics | Free |

---

## Sources

- Matbench Discovery leaderboard — https://matbench-discovery.materialsproject.org/ (fetched 2026-09-10)
- Merchant et al., "Scaling deep learning for materials discovery", *Nature* 624, 80 (2023) — https://doi.org/10.1038/s41586-023-06735-9
- Cheetham & Seshadri, *Chem. Mater.* 36, 3490 (2024) — https://doi.org/10.1021/acs.chemmater.4c00643
- Szymanski et al., "An autonomous laboratory for the accelerated synthesis of inorganic materials", *Nature* 624, 86 (2023) — https://doi.org/10.1038/s41586-023-06734-w
- Author Correction to the above, *Nature* (19 Jan 2026) — https://doi.org/10.1038/s41586-025-09992-y
- Leeman et al., "Challenges in High-Throughput Inorganic Materials Prediction and Autonomous Synthesis", *PRX Energy* 3, 011002 (2024) — https://doi.org/10.1103/PRXEnergy.3.011002
- Deng et al., "Systematic softening in universal machine learning interatomic potentials", *npj Comput. Mater.* (2025) — https://doi.org/10.1038/s41524-024-01500-6
- Batatia et al., MACE-MP-0 — https://arxiv.org/abs/2401.00096
- Yang et al., MatterSim — https://arxiv.org/abs/2405.04967
- Wood et al., UMA (Meta FAIR) — https://arxiv.org/abs/2506.23971
- Zeni et al., MatterGen — https://arxiv.org/abs/2312.03687 (and *Nature* 2025)
- Gharakhanyan et al., OMC25, *Sci. Data* (2026) — https://doi.org/10.1038/s41597-026-06628-2
- Hunnisett et al., 7th CSP blind test — structure generation https://doi.org/10.1107/S2052520624007492 ; structure ranking https://doi.org/10.1107/S2052520624008679
- Buttenschoen, Morris & Deane, PoseBusters, *Chem. Sci.* 15, 3130 (2024) — https://doi.org/10.1039/D3SC04185A
- Masters, Mahmoud & Lill, *Nat. Commun.* 16 (2025) — https://doi.org/10.1038/s41467-025-63947-5
- Shen et al., "Unlocking the application potential of AlphaFold3-like approaches in virtual screening", *Chem. Sci.* (2026) — https://doi.org/10.1039/D5SC06481C
- Passaro et al., Boltz-2, bioRxiv (2025) — https://doi.org/10.1101/2025.06.14.659707
- Wan, Zhang, Xiao & Coveney, "Reliability of AI Methods in Drug Discovery: Evaluation of Boltz-2", *JCTC* (2026) — https://doi.org/10.1021/acs.jctc.6c01334
- Schindler et al., "Large-Scale Assessment of Binding Free Energy Calculations in Active Drug Discovery Projects", *JCIM* 60, 5457 (2020) — https://doi.org/10.1021/acs.jcim.0c00900
- Lee, Lee, Zhai, Tong, Dalzell et al., *Nat. Commun.* 14, 1952 (2023) — https://doi.org/10.1038/s41467-023-37587-6
- Barison, Robledo Moreno & Motta, extended SQD for excited states, *Quantum Sci. Technol.* (2025) — https://doi.org/10.1088/2058-9565/adb781
- Liepuoniute et al., "Quantum-Centric Computational Study of Methylene Singlet and Triplet States", *JCTC* (2025) — https://doi.org/10.1021/acs.jctc.5c00075
- Yoshioka et al., "Krylov diagonalization of large many-body Hamiltonians on a quantum processor", *Nat. Commun.* (2025) — https://doi.org/10.1038/s41467-025-59716-z
- Tu et al., ASKCOS — https://arxiv.org/abs/2501.01835 ; *Acc. Chem. Res.* https://doi.org/10.1021/acs.accounts.5c00155
- Genheden et al., AiZynthFinder, *J. Cheminform.* 12, 70 (2020) — https://doi.org/10.1186/s13321-020-00472-1 ; v4.0 https://doi.org/10.1186/s13321-024-00860-x
- Maziarz, Tripp et al., "Re-evaluating retrosynthesis algorithms with Syntheseus", *Faraday Discuss.* (2024) — https://doi.org/10.1039/D4FD00093E ; arXiv:2310.19796
- Genheden & Bjerrum, PaRoutes, *Digital Discovery* (2022) — https://doi.org/10.1039/D2DD00015F
- Torren-Peraire et al., "Models Matter", *Digital Discovery* (2024) — https://doi.org/10.1039/D3DD00252G
- Skoraczyński et al., "Critical assessment of synthetic accessibility scores", *J. Cheminform.* 15, 6 (2023) — https://doi.org/10.1186/s13321-023-00678-z
- Chuang & Keiser, Comment, *Science* 362, eaat8603 (2018) — https://doi.org/10.1126/science.aat8603 ; Response eaat8763
- Kononova et al., "Text-mined dataset of inorganic materials synthesis recipes", *Sci. Data* 6, 203 (2019) — https://doi.org/10.1038/s41597-019-0224-1
- He et al., "Precursor recommendation for inorganic synthesis by machine learning materials similarity", *Sci. Adv.* 9, adg8180 (2023) — https://doi.org/10.1126/sciadv.adg8180
- Steiner et al., "Organic synthesis in a modular robotic system driven by a chemical programming language", *Science* 363, eaav2211 (2019) — https://doi.org/10.1126/science.aav2211
- Angelone et al., *Nat. Chem.* 13, 63 (2021) — https://doi.org/10.1038/s41557-020-00596-9
- Rohrbach et al., "Digitization and validation of a chemical synthesis literature database in the ChemPU", *Science* 377, 172 (2022) — https://doi.org/10.1126/science.abo0058
- Boiko, MacKnight, Kline & Gomes, "Autonomous chemical research with large language models", *Nature* 624, 570 (2023) — https://doi.org/10.1038/s41586-023-06792-0
- M. Bran et al., ChemCrow, *Nat. Mach. Intell.* 6, 525 (2024) — https://doi.org/10.1038/s42256-024-00832-8
- Yoshikawa, Skreta et al., CLAIRify, *Auton. Robots* (2023) — https://doi.org/10.1007/s10514-023-10136-2
- Song, Luo et al., ChemAgents, *JACS* (2025) — https://doi.org/10.1021/jacs.4c17738
- Abolhasani & Kumacheva, "The rise of self-driving labs", *Nat. Synth.* 2, 483 (2023) — https://doi.org/10.1038/s44160-022-00231-0
- Jayatunga et al., "How successful are AI-discovered drugs in clinical trials?", *Drug Discov. Today* (2024) — https://doi.org/10.1016/j.drudis.2024.104009
- Enamine REAL Space — https://enamine.net/compound-collections/real-compounds/real-space-navigator (fetched 2026-09-10)
- SYNTHIA — https://synthiaonline.com/ (fetched 2026-09-10)
- Molecule.one / Maria — https://www.molecule.one/ (fetched 2026-09-10)
- Chemify — https://chemify.io/ (fetched 2026-09-10)
- Open Reaction Database — https://open-reaction-database.org/ ; https://github.com/open-reaction-database/ord-data
- ChEMBL — https://www.ebi.ac.uk/chembl/
