# 03 — STRATEGIC POSITION

**Pressure-testing the pivot: from "sell Kanad" to "find candidates and make them real"**
As-of 2026-09-11. All figures dated. Money in USD with year; INR added for Indian entities at ₹88/USD unless a source states otherwise.
Written for the founder. Assumes the reader knows the technology and does not need to be sold to.

---

## 0. The one-sentence verdict

The pivot is directionally right and its stated form is wrong in one specific way: **the two halves of "find credible candidates, then generate recipes" are not equally valuable, and you have them in the wrong commercial order.** Candidate generation is now a commodity with three trillion-dollar companies giving it away. The second half — turning a computed object into something a physical lab will actually run, and being able to tell whether what came out is what you predicted — is unowned, is where every audited claim in the field has collapsed, and is where your physics genuinely matters. Sell the second half first. Use the first half as a loss-leader.

---

## 1. The balance sheet, honestly

### 1.1 What is real

**A correct multireference electronic-structure engine.** `kanad-framework` (v0.1.2, 341 Python files, ~91k LOC, last touched 2026-07-08) is not scaffold and not marketing. It was executed during the audit: the committed LiH benchmark reproduced to eleven significant figures (CI = −7.882096599921144 Ha), H₂ CI matched PySCF FCI to ~2e-15, H₂O VQE landed 0.12 mHa from CI in 31 seconds. Five hundred test executions ran green, zero failures. Native integrals verify bit-correct against PySCF to under a microHartree. All seventeen HIGH-severity bugs in the team's own audit worklist are fixed, each with a named regression test. Underneath the VQE marketing the real deliverable is a working CASSCF/NEVPT2/selected-CI stack with automated active-space selection (AVAS recovers the textbook CAS(6,6) π space on benzene unattended) and a faithful reimplementation of IBM's SQD. This is genuinely good scientific software.

**Three real IBM Heron runs — under-evidenced.** On `ibm_marrakesh`, with citable job IDs: naphthalene (16e,16o)/cc-pVDZ at 32 qubits (`d8bk0bb8amns73bia0dg`, +0.244 mHa vs CASCI); [Fe₂S₂Cl₄]²⁻ (20e,20o) at 40 qubits (`d8bkloajki0s73aq2ong`, +119.5 mHa correlation over HF where N_FCI ≈ 34.1 billion determinants); N₂ dissociation across five geometries at 20 qubits (`d8bu8pajki0s73aqfdvg`, ≤0.51 mHa vs CASCI across the curve). The submission code is genuine `qiskit-ibm-runtime`. But **no raw counts, result JSON or manifest is committed anywhere**, and `results_scale.md` records that the M11a and M11b logs were lost from `/tmp`. Your single strongest external credibility asset currently exists as a hand-written markdown table. Re-polling three job IDs and committing the payloads is a day's work; it should happen before the number is used in another conversation.

**A working data-harvest pipeline with exactly one production artifact.** 3,019 LOC, ten source adapters, 85 tests green in 0.67s, one real run on 2026-06-04 that moved 319,538 raw records through enrich→score→quality→export in **19.8 seconds** and produced **269,774 deduplicated researcher rows** — not 400–500K. That larger number is an OpenAlex TAM estimate from an internal doc and it has been repeated externally; correct it everywhere. The dedup is genuinely sound (zero duplicate-ORCID groups survive) and the rate limiting worked (276,000 records, zero 429s).

**An incorporated Indian company.** CIN, PAN, TAN, GST authorisation, e-MoA, e-AoA, SPICe+ Part B, board resolution, DPIIT recognition, formation window December 2025. Not a footnote — it is the vehicle that signs an MSA and makes an Indian government grant application possible. Most people at this stage do not have it.

**An engineering-honesty culture, in code.** The team deleted `adme_calculator.py` because it predicted logP from molecular weight and labelled step functions "quantum ML". `deterministic_ci.py:192` sets `governance_protocol = None` mid-function with a comment explaining that the marketed governance path produced CI energies *above* HF — a variational violation. A `NO-MOCK-DATA` commit removed fabricated IR intensities. In a field where GNoME, A-Lab, deep-learning docking and AI affinity prediction have each been substantially walked back within eighteen months of publication, a documented habit of deleting your own fabricated features is a commercial asset, not a nicety.

**Two secondary engineering assets.** `rocm-planck` is the only thing in the estate that has produced a number on real accelerator hardware (68 commits, MI300X, GPU selected-CI). `kohn` is a verified Hartree–Fock code: 231 tests pass and H₂O/cc-pVDZ RHF matches PySCF to Δ = 1.3e-11 Ha.

### 1.2 What is not real, and must stop being said

**`kohn` is not a DFT engine.** `python/kohn/xc/__init__.py` is a six-line stub reading "Not implemented yet." Zero exchange-correlation functionals, zero grids. No gradients, no open shell (no radicals), no ECPs (no transition metals), no periodic boundary conditions (no solids). It is 61–78× slower than PySCF on the cases measured, its GPU path is s/p-only so it cannot run cc-pVDZ, its code generator blows up to 4.4 million lines of C++ at f-shells, and it has **zero git commits**. Calling it a DFT engine externally is the same class of error the team has twice caught and deleted internally.

**The "49× fewer circuit evaluations" claim is dead and still in circulation.** Your own strategy document banned it on 2026-07-11 — "No 49x efficiency figure, ever… It has no baseline and no job ID" — and it reappears in `resume.md` two days later. The mechanism it rested on was retracted by your own code. Relatedly, the four audit artefacts the framework README cites as evidence for "24 confirmed correctness bugs, all fixed" (`CORE_BUGS.md`, `RETEST_RESULTS.md`, `HARD_AUDIT.md`, `RETEST_MATRIX.json`) were never committed. The headline remediation evidence is uncitable.

**Be precise about the FeS run.** The system is [Fe₂S₂Cl₄]²⁻ — a small-ligand [2Fe-2S] *model* with LANL2DZ ECP on iron, not a [4Fe-4S] cofactor. And your own README concedes SQD "is not a novel quantum-sample advantage": the M11d recovery ladder shows drop-only post-processing gave 639 mHa *above* HF with 1.8% of shots surviving, so classical configuration recovery carries essentially all the value. Today the QPU is a seed for a classical selected-CI solve (see §2.4).

### 1.3 What is not owned at all

**No wet lab.** No XRD, no DSC, no LC-MS, no NMR, no pilot plant. No process chemist, no regulatory affairs person, no plant engineer. Nobody on the team has filed a regulatory dossier or run a GMP campaign.

**No capital.** Zero revenue anywhere in the corpus. `kanad.xyz` is live and billing Google Cloud with zero payment integration in the codebase — grep for `stripe|razorpay|checkout|invoice|payment` across `api/` and `web/src` returns nothing. Seventy-three accounts allocated, last signup 2026-07-10, zero paying users, zero community artefacts. The only equity datum anywhere is a ₹5 lakh-for-2% handshake — roughly ₹2.5 crore post-money, about US$284K, my arithmetic not a stated valuation — and it is blocked pending DIR-12 and a share transmission.

**No distribution, no domain trust, bus factor one.** Twenty-two personalised emails sent 2026-07-07, twenty-two accepted by Resend, **zero recorded replies** — no webhook, no bounce field, no reply log, no CRM. Whatever those emails produced was never captured. And 855 of 952 commits across the estate are the founder under two identities.

**The net position.** DeepRealm owns a correct physics engine, a working harvest pipeline, a real but under-evidenced hardware result, an Indian legal vehicle and an unusual honesty discipline. It owns no channel, no lab and no customer. Every strategic choice below follows from those two sentences.

---

## 2. The candidate→reality gap: where the wedge is, and where you get slaughtered

### 2.1 Where you lose head-on, and should not go

**Foundation potentials and generative crystal models.** Matbench Discovery's frontier is crowded and incremental: the Discovery Acceleration Factor has been stuck at **~6×** across the entire 2025–2026 field while F1 crept from 0.92 to 0.93. Meta (UMA, ~500M training structures; OMat24; OMol25; OMC25), Microsoft (MatterGen, MatterSim) and Google DeepMind (GNoME) are all resident, all publishing openly, all deliberately driving the model layer to zero cost in order to sell compute. A small Indian team cannot win a 0.01-F1-per-year race against three companies whose strategy is to give the output away.

**Retrosynthesis topology.** ASKCOS and AiZynthFinder are free, open and industrially used — AiZynthFinder v4.0 reports learnings from several hundred thousand targets across three years at AstraZeneca. SYNTHIA has twenty-one years of hand-coded expert rules and >12 million catalogued building blocks. And Enamine has already *solved* the practical synthesisability problem by brute constraint: 169 validated parallel-synthesis protocols × 202,620 in-stock reagents = 94.5 billion make-on-demand molecules, delivered in 3–4 weeks at >80% stated success. That is what a solved problem looks like, and it was solved by narrowing chemistry, not by predicting it.

**Binding affinity.** Boltz-2 claimed to approach FEP at ≥1000× lower cost; Coveney's group tested it on 16,780 compounds against 3CLPro and 21,702 against TNKS2 and found **no significant correlation on the top-100 compounds** — the ones you would actually make. That is a general law, not a Boltz-2 quirk: models trained to rank broad chemical space have no energetic resolution inside the shortlist. The shortlist is where physics should win, but FEP+ already owns that slot and Schrödinger's P&L (§3) shows what owning it is worth.

### 2.2 Where the gap actually is

Every audited failure since 2023 has the identical shape: a model produced a proposal in a representation that cannot express the thing that actually forms, and a measurement pipeline that could not tell the difference signed off on it.

- **GNoME**: 2.2M structures below hull, 381k on the final hull, 736 "independently experimentally realised". Cheetham & Seshadri (*Chem. Mater.* 36, 3490, 2024) found "scant evidence for compounds that fulfil the trifecta of novelty, credibility, and utility" — ordered stoichiometric structures that are in reality known disordered solid solutions.
- **A-Lab**: 36 of 57 targets in 17 days. Leeman et al. (*PRX Energy* 3, 011002, 2024) re-examined all 43 products and concluded "no new materials have been discovered in that work", roughly two-thirds being known compositionally-disordered versions of the predicted ordered compounds. *Nature* issued a formal Author Correction on **19 January 2026** conceding the materials were "new to the prediction platform, not necessarily new to science". Leeman et al. named the two community blockers: automated Rietveld analysis of powder XRD is not yet reliable, and disorder and site-sharing are systematically neglected because DFT databases put every element on a distinct site.
- **A-Lab's own failure taxonomy**: slow reaction kinetics caused **11 of 17 failures, all with every step below 50 meV/atom of driving force**. Every screening pipeline in existence ranks by thermodynamic stability. Nobody screens by *attainability*.

Making a sample is roughly solved by robotics. **Knowing what you made is not.** That is the gap.

### 2.3 Which sub-gap is yours

The candidate-to-reality dossier ranks the sub-gaps by ownability. I want to re-rank them by a second axis the dossier does not apply: *does DeepRealm's actual physics matter, and does the buyer have a P&L?*

| Sub-gap | Ownable? | Physics assets apply? | Buyer with budget? |
|---|---|---|---|
| **D.1** Automated PXRD phase verification | **Very** — nobody has shipped it | **No** — Rietveld is not an electronic-structure problem | Weak — academic labs, national labs; gated on paid ICSD + PDF-4+ |
| **D.2** Disorder as a first-class object | Very | Partly (configurational energetics) | Weak, same as above |
| **D.3** Attainability vs stability | Yes | Partly (reaction energies) | Materials research, not industry P&L |
| **D.4/D.5** Condition prediction, verified protocol DSL | Yes | No — LLM- and corpus-shaped | Real, but you have no eval infrastructure yet |
| **Reactive/degradation chemistry** — impurity formation, thermal hazard, nitrosamines | **Yes, and under-attacked** | **Yes, directly** — transition states, barriers, BDEs, α-hydroxylation | **Yes, and mandatory** |

D.1 is the best *scientific* moat in the field — owning "given this PXRD pattern, what is actually in the crucible, with calibrated uncertainty and an explicit disorder hypothesis" would hand you the referee's whistle for inorganic materials discovery. It is also the wrong *first business*: your quantum chemistry contributes nothing to it, the buyers are researchers rather than manufacturers, and the reference data (ICSD's ~300k curated experimental inorganic structures, PDF-4+ powder patterns) sits behind institutional licences you cannot afford.

The last row is where all three coincide. Reaction barriers, transition-state geometries, bond dissociation energies and decomposition energetics are exactly what a correct multireference engine computes — and Kanad already ships TS search, IRC, Eyring rate constants with Wigner tunnelling, and solver-agnostic dissociation scans with warm-starting. That machinery, 2,267 LOC in `reactions/`, has been sitting unused inside a product nobody bought.

### 2.4 The honest quantum position

Lee, Lee, Zhai, Tong, Dalzell et al. (*Nat. Commun.* 14, 2023; 249 citations, authors from inside the quantum effort at Google/Caltech/AWS) concluded that "evidence for such an exponential advantage across chemical space has yet to be found"; polynomial speedups may remain. And SQD's accuracy is validated against classical selected-CI **on the same active space** — the classical method is always still available.

So the defensible claim is narrow, and it is this and nothing more: *competitive on strongly-correlated transition-metal active spaces at usable cost, with hardware provenance.* Not "classically intractable", not "exponential advantage". What quantum buys commercially is not speed but **differentiated credibility on the hard 10% of cases**, plus a conversation-opener a competitor with a fine-tuned MACE checkpoint does not have. That framing survives contact with a sceptical process chemist. The other framing does not survive one search.

---

## 3. Business models, ranked by realistic time-to-first-revenue

Evidence first, ranking second.

**(a) Intelligence / data product.** Certara FY2025 sold $183.3M of software against **$235.6M of services** — the incumbent's own split says the data-and-expertise half is bigger. Chemical Watch/Enhesa charges roughly $5k–$50k/yr for regulatory horizon scanning whose core product is reproducible from the Federal Register API, EUR-Lex and data.europa.eu; NexantECA sells 2,100 plants monitored monthly. But the local counter-evidence is brutal: across twenty FY2025–26 Indian chemical annual reports there are **zero mentions** of Schrödinger, BIOVIA, Materials Studio, Gaussian or COMSOL. Indian plant R&D does not buy this. If you sell intelligence, sell it to investors, consultants and corporate BD — not to the R&D head at Aarti. **Time to first revenue: 3–6 months. Ceiling: low.**

**(b) Discovery-as-a-service, deliverable-priced.** The outsourced R&D layer is habituated: the five listed CROs alone took **$33.8bn in FY2025** (IQVIA $16.31B, ICON $8.25B, Charles River $4.02B, Fortrea $2.72B, Medpace $2.53B), and money paid to a CRO is *extramural* — it sits outside the intramural R&D budgets that make software look unaffordable. Real transacted prices are public: USAspending shows Schrödinger Suite licences to HHS at **$198,220–$683,974** and DoD computational-chemistry task orders at **$138K–$997K**. The procurement path is known and the real gate is a **retrospective blind benchmark against answers the customer already has**. **Time to first revenue: 4–9 months.**

**(c) Co-development with milestones.** High ceiling, low entry. Merck KGaA paid Exscientia **$20.1M upfront with a $73.0M per-project milestone cap** — the realistic template for a new entrant, not the headline deals. Isomorphic Labs, with Alphabet behind it and AlphaFold in hand, extracted only **$45M (Lilly) and $37.5M (Novartis) upfront** against $2.9B of biobucks; Recursion has banked >$500M against >$20bn of theoretical milestones, a **2.4% realisation rate**. Plan on upfronts, treat everything downstream as option value, and copy the structure of Roche/Genentech–Recursion: $150M upfront **plus $30.0M per accepted Phenomap**, paid twice. That is a deliverable-priced data contract, not a drug royalty, and it pays in quarters. **Time to first revenue: 12–24 months, and it needs (b) as proof first.**

**(d) Own the asset.** This is where the money is and you cannot reach it yet. Insilico's H1 2026: **$103.1M from drug licensing and pipeline (97%) against $2.70M from software (3%)**, producing its first net profit of $35.5M. Schrödinger's two largest cash events were equity, not licences — $147.2M in 2023 when Takeda acquired Nimbus. But asset ownership needs capital and a wet lab, and you have neither. **Time to first revenue: 3–7 years.** Keep the option open by taking equity instead of fees where a counterparty is capital-constrained and you have unusual conviction. Do not make it the plan.

**(e) Tooling for process chemistry and scale-up.** The most under-served buyer in this research base. Roughly **40% of R&D resources in process industries go to process development**, and BASF puts **87% of its R&D spend in the operating divisions** rather than corporate research. The industry's own diagnosis of tech transfer is that the process development report — the document explaining *why* parameters were chosen and what failure modes they prevent — is "**the most valuable and most frequently absent element**", and tech transfer alone is 15–20% of the total cost of outsourcing. Nobody sells the generation of that dossier. This is not really a separate business model — it is the **correct product shape for (b)**.

**(f) India-specific arbitrage.** Real tailwinds, low ceiling per deal. Indian chemical R&D intensity runs 0.14% (Coromandel) to 2.95% (UPL), most between 0.3% and 1.5% — which is precisely why a ₹10–50 lakh engagement fits inside a ₹40 crore R&D budget while a ₹5 crore platform licence does not. The pain is dated and quotable: NOCIL cut prices 9–10% under Chinese dumping in FY2026, revenue fell ₹1,393 cr → ₹1,303 cr and PAT halved ₹103 cr → ₹56 cr. India imports **US$15.08bn of organic chemicals against US$7.68bn of exports**. PLI bulk drugs carries ₹15,000 cr; ANRF and BIRAC offer non-dilutive funding an Indian entity can actually apply for. Decisive structural fact: these companies are promoter-controlled (Tatva Chintan promoters hold 72.02%; Aarti, Vinati, Balaji, Deepak Nitrite and Alkyl Amines are all founder-family run) — **one or two people decide, and the pitch must be a margin case, never a capability case**. **Time to first revenue: 3–9 months.**

### The ranking

1. **(b) fused with (e)** — deliverable-priced process-chemistry work, sold as a document, through existing services MSAs. The beachhead.
2. **(f)** — not a separate model, the *channel* for #1. India is where buyers are reachable, the decision is one person, and the relationship survives a small first cheque.
3. **(a)** — the sales instrument for #1 and a small standalone line. Build it because you need it internally (§6); monetise opportunistically.
4. **(c)** — the year-two conversion of the best two or three relationships from #1.
5. **(d)** — an option to be exercised, never a plan to be funded.

And a hard negative: **do not sell software licences.** Schrödinger — the category leader, whose tools all twenty of the top-20 pharma companies license — captured FY2025 ACV of **$198.5M growing 4%** from 27 customers paying ≥$1M on a 9–12 month sales cycle, and posted an **operating loss of $166.9M** against a $628.8M accumulated deficit. All twenty top-20 pharma companies together paid $80.8M, about **$4.0M each** — 0.030% of Eli Lilly's R&D. That is the empirical ceiling of the model you are leaving. Leaving it is correct.

---

## 4. The strongest counterargument, and the answer

**The counterargument, stated as strongly as I can make it.**

You are walking away from the one thing you demonstrably can do — correct multireference quantum chemistry, validated to eleven significant figures, run on real IBM hardware — toward a thing you have never done, in an industry where you have no lab, no domain hire, no customer, no capital and no regulatory experience. Between January and September 2026 you started at least eight substantial programmes — Kanad, the RL module, DiracLab, AtomInt, Chroma, Dewar/MOST, QGNN, Kohn — and finished none to revenue. Your own AtomInt note names the failure mode: *"the constant temptation to broaden before a region is mastered. One region at a time, or we lose."* The pivot changes the target and leaves the failure mode untouched; it may even feed it, because "industrial chemistry" is the broadest target yet.

Worse, the second half is the half where being wrong is expensive. A wrong outreach email is ignored. A wrong protocol wastes a campaign, or hurts someone. You are moving from a domain where your errors are invisible to one where they are auditable and, at scale, dangerous.

And the market signal you read as "nobody sells this" may simply be "nobody buys this". Twenty Indian chemical annual reports mention zero molecular-modelling vendors; the natural reading is not that there is a gap but that these companies do not want the product. Seventy-three researchers got free accounts to a working platform and produced zero artefacts between them. Twenty-two personalised emails produced zero recorded replies. The evidence you have *generated*, as opposed to researched, is uniformly negative.

**The answer, conceding what must be conceded.**

The discipline point is correct and the pivot does not fix it. Nothing fixes it except a single first problem narrow enough to finish, with a dated falsifier attached — which is why §5 names one problem and one test rather than a portfolio.

The "nobody buys this" point is half correct, and it changes the target rather than the thesis. It is true of plant R&D at Indian commodity chemical companies: they spend 0.3–1.5% of revenue on R&D, mostly on process de-bottlenecking and effluent handling, and they will not start buying molecular design. It is *not* true of the buyers named in §5, for a structural reason — their spend on impurity assessment is not discretionary R&D but a **mandatory, budgeted regulatory line item** that must be filled before a filing can proceed. You are not asking anyone to create a new budget. That is the difference between this pitch and every previous one.

The "abandoning what you can do" point is answered by the recommendation itself. The first problem below does not depart from the physics — it *consumes* the multireference engine, the transition-state search, the IRC and the Eyring machinery, pointed at a deliverable a regulator has already agreed to accept computationally. It is a narrowing, not an abandonment. The pivot is not "we stopped doing quantum chemistry"; it is "we stopped selling quantum chemistry to people who want to run it themselves, and started selling its answers to people who need the answer in a document."

The safety point is correct and should reshape the product. Do not ship an unqualified executable protocol. Ship a **risk assessment plus a falsification plan** — the cheapest single experiment that would prove the prediction wrong, with a pre-registered decision rule. That is advisory, it is what the regulator asks for, it is what a process-chemistry director needs to defend the purchase, and it does not require being right about everything.

The residual risk cannot be argued away: nobody on the team has ever filed a dossier or run a plant campaign. That is a hire or a named advisor, not a rebuttal, and it should be the first non-engineering spend.

---

## 5. The recommendation: one vertical, one first problem

**Vertical: pharmaceutical process chemistry and API manufacturing, with the Indian CRDMO and API base as the channel.**

**First problem: computational nitrosamine and mutagenic-impurity risk for API routes — formation propensity and potency — delivered as an ICH M7-format assessment.**

### Why this problem, against the four criteria

**(i) Incumbents feel real, quantified, recent pain.** In mid-2018 NDMA was found in valsartan API from Zhejiang Huahai, traced to a 2011–12 process change: a DMF-plus-sodium-nitrite quench in the tetrazole step let residual dimethylamine react with nitrous acid. It cascaded through losartan, irbesartan, metformin, rifampin and varenicline, and took ranitidine off the market entirely in April 2020. A process-chemistry decision made seven years earlier destroyed a global product line. EMA ran an Article 5(3) referral; FDA issued NDSRI acceptable-intake limits on 4 August 2023 and revised control guidance on 4 September 2024. Indian API and formulation makers were swept into those recalls as downstream users of the affected routes, and they now carry the ongoing assessment burden on every filing — Piramal alone hosted **209 customer site audits in FY2026**, up from 165, which is the general shape of the QA load this sits inside. The pain is not hypothetical and it is not going away.

**(ii) The public data is rich enough.** ICH M7(R2) mandates two complementary (Q)SAR methodologies against a 1.5 µg/day TTC. FDA's NDSRI limits are derived by the **Carcinogenic Potency Categorical Approach** — a rule-driven bin on α-hydrogen count and steric/electronic features at the α-carbons, sorting NDSRIs into five categories at roughly 1,500 / 400 / 100 / 26.5 / 18 ng/day. Every input is free and bulk-downloadable: the FDA DMF list, Drugs@FDA, the Orange Book, openFDA enforcement and label data, EPA ToxValDB v9.7.0 (249,071 toxicity records over 41,855 chemicals, EPA-stated free for commercial use), DSSTox, PubChem GHS, ORD (1.8M USPTO reactions) and patent Examples sections for the actual process conditions.

**(iii) Validation is cheap, fast and needs no lab.** The entire first test is retrospective and computational: take the published NDSRIs with assigned CPCA categories, the documented valsartan/ranitidine/metformin root causes, and the forced-degradation literature, hold them out, and predict. You will know inside 90 days whether the physics adds resolution over α-hydrogen counting. Compare that with any materials play, where the equivalent test needs a furnace and a diffractometer.

**(iv) The physics is genuinely load-bearing.** CPCA bins by α-hydrogen count *as a proxy for the α-hydroxylation activation barrier* — the actual mechanistic determinant of nitrosamine potency. That barrier is a transition-state calculation. Formation propensity is a competing-rate problem: nitrosating-agent formation thermodynamics, amine nucleophilicity, and the reaction barriers under the conditions actually used in the step. You already have TS search, IRC, Eyring rate constants with Wigner tunnelling, and a correct correlated-energy engine to anchor them. **Across everything in this research base, this is the one place where a regulator has pre-agreed to accept computation, the incumbent method is an admitted heuristic, and the missing capability is a barrier calculation.**

### Where this recommendation is weak, stated plainly

**There is an incumbent and you must not fight it.** Lhasa Limited owns the M7 dual-methodology market — Derek Nexus is the expert-rule system and Sarah Nexus the statistical one, and they are named in the guidance's own examples. Do not build a competing Ames (Q)SAR; you will lose and it is not the gap. The unowned parts are different problems:

1. **Formation propensity** — "will *this route*, with *this reagent set*, in *this excipient matrix*, generate a nitrosamine at all?" That is reaction prediction, not structure-activity prediction. Derek and Sarah answer a question about a molecule you already know you have.
2. **NDSRI potency beyond CPCA** — CPCA exists precisely because the (Q)SAR tools do not answer the potency-category question. A defensible mechanistic potency estimate is additive to Lhasa's output, not competitive with it, which also makes it easier to sell: you are not asking anyone to rip out a validated system.

**The second weakness**: the buyer's tolerance for a novel method is low and the qualification burden is real. Mitigate it by positioning the output as *supporting evidence inside an existing M7 expert review*, never as a replacement for the two mandated methodologies.

### The 90-day falsifiable test

Blind retrospective, pre-registered, no lab: given N published NDSRIs with FDA-assigned CPCA categories, held out, does a mechanistic α-hydroxylation-barrier model rank potency better than α-hydrogen counting? Separately: given the documented valsartan and ranitidine process contexts stripped of their outcomes, does a formation-propensity model flag them? Pre-register the decision rule before running it. If it fails, you have spent one quarter and you have built the impurity corpus anyway, which feeds the next attempt.

### What sits adjacent, and why the sequencing works

Two products are one step from the same machinery and the same buyer. **Thermal-hazard triage**: no CDMO runs above roughly one kilogram without DSC onsets, reaction calorimetry, MTSR versus MTT and a Stoessel criticality class — all measured, one step at a time, in a queue. A computed reaction enthalpy accurate to ±15% in kJ/kg of reaction mass is enough to *triage* which of 200 candidate steps deserve bench calorimetry. **Route makeability**: once impurity and hazard layers exist, ranking routes on nitrosamine risk, genotoxic alerts, ICH Q3C Class 1 solvents, chromatography dependence above 10 kg and precursor price is assembly, not new science. That is a coherent three-product line inside one vertical, sold to one buyer, on one physics stack — narrow enough to finish.

### The vertical held in reserve, and why not first

Materials — disorder-aware novelty adjudication and PXRD phase verification. Better long-term moat, and the field is openly asking for it. It is second because your quantum chemistry contributes nothing to it, the buyers are researchers rather than manufacturers, and it is gated on ICSD and PDF-4+ licences you cannot yet afford. Revisit it when there is revenue to fund reference data. Note that the cheapest entry — a database join flagging every GNoME on-hull "novel ordered compound" that is plausibly a known disordered phase in a higher-symmetry group — costs only compute and would be a high-visibility publication.

---

## 6. What the intelligence pipelines are actually for

The honest precedent is a warning: the last pipeline produced 269,774 rows, 22 emails, 76 dossiers, 537 citations and **zero recorded outcomes** — a research hobby with excellent engineering. Four conversions stop that repeating.

**1. Target selection becomes a named buyer and an opening sentence.** The FDA DMF list gives holder, type, subject and status for every filing through DMF 044443 — who is legally set up to manufacture which API, at which registered site. Join it to Drugs@FDA, the Orange Book and establishment registration, then run the nitrosamine structural screen across the API structures. The output is not a lead list, it is a sentence: *"You hold DMF NNNNN for [API]. Its published route runs a nitrite quench in step 4. Here is the NDSRI it can form and our estimate of its CPCA category."* That sentence is why a promoter takes the meeting. No lead-generation tool produces it, and it needs no data anyone charges for.

**2. Pricing and deal structure stop being guesses.** Every deal term in this research base was extracted by grepping EDGAR for "upfront payment", "eligible to receive up to $" and "tiered royalt"; every transacted software and services price came from USAspending. Both are free and neither is sold in clean form by anyone. Knowing that Merck KGaA's first AI-discovery upfront was $20.1M with a $73M per-project cap, and that a Schrödinger site licence transacts at $198K–$684K, tells you what to ask for and — more usefully — what not to. Maintain it as a table.

**3. The corpora are the product's training substrate, not background reading.** The impurity model eats ORD (1.8M USPTO reactions), patent Examples sections, ToxValDB and DSSTox; the hazard model eats reaction enthalpies mined from the same patents plus NIST WebBook and CSB incident reports; the makeability model eats Enamine, Mcule and eMolecules for buyability and lead time. Ingredients, not market research. The harvest pipeline is therefore a *manufacturing* asset — and it is the one thing DeepRealm has already shipped at scale.

**4. Credibility is manufactured, not asserted.** A claim-audit ledger — every "AI discovered X" claim linked to its structural evidence, replication status and any correction — costs only compute and makes every subsequent DeepRealm claim more believable to exactly the sceptical process chemist who must champion the purchase. In a field where four consecutive headline results have been walked back within eighteen months, being the party that publicly checks is a position nobody else wants.

**The rule that keeps this honest: every pipeline must have a named consumer inside the business within 90 days of its first row, or it is killed.** Three survive that test today — the DMF/Orange Book buyer graph (consumer: outbound), the reaction-and-impurity corpus (consumer: the model), the deal-terms ledger (consumer: pricing). The plant-capacity graph, the PARIVESH capex regression and the qualification-requirements graph are all genuinely valuable and all fail it right now. Build them when something downstream is waiting.

And instrument the output side from day one: an `outcome` table — contacted, replied, scoped, paid — is twenty lines of schema and it is the whole difference between the last pipeline and a useful one.

---

## 7. Stop doing, this week

- Delete the "49×" claim from `resume.md` and every deck; replace "~400–500K researchers" with "269,774 records, harvested 2026-06-04"; stop calling `kohn` a DFT engine until an XC functional exists.
- Re-poll the three IBM job IDs and commit the raw counts and manifests. One day of work protecting the only externally verifiable claim you have.
- Commit `kohn` to git today — zero commits, 27 untracked files, one `rm -rf` from gone.
- Fix the Cloud SQL authorized network of 0.0.0.0/0 in front of a live unattended service holding real user PII, and take the draft to-do notes off the live deeprealm.in pricing page.
- Pick the one problem in §5 and let the other seven programmes stay dead.
