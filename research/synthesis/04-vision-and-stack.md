# 04 — VISION AND STACK

**A molecule-selling business built on predictions written down before synthesis, on one owned GPU wavefunction/DFT stack**
Recorded 2026-11-03 from the founder's statement of direction. Evidence cross-references are to dossiers dated 2026-09-10/11 and have **not been re-audited** since; `kohn`, `rocm-planck` and `atomint` may have moved in the intervening seven weeks.
Labels: *(founder)* = stated by the founder, recorded as direction rather than as established fact. *(derived)* = arithmetic or inference by this document. `[UNVERIFIED]` = no primary source seen.

---

## 0. The vision in one paragraph

Validate cheap discoveries with wavefunction methods on the region of a system that matters, using embedding (EWF and related) so that a fast, controllable DFT code treats the environment and Kanad's SQD/det-CI treats the active region. Own that DFT host (`kohn`) on the same GPU as `rocm-planck`, sharing integrals, so the whole thing is one stack that no outside DFT code can be wired into as deeply. Use the same stack as the oracle for AtomInt (cheap, high-volume DFT labels with correlated corrections where needed). Use it again as the production engine for an "imagined property → molecule" service that does thousands of DFT-level checks per request. On top of that infrastructure, build a **molecule-selling business**: chemicals and materials with advanced properties first, drugs later once established. The unique selling statement is **accurate prediction written down before synthesis, checkable by spectroscopy and other measurements.**

---

## 1. The founder's statement, verbatim

> The vision is to validate cheap discoveries with wavefunction methods on the region that matters, through EWF and embedding. Embedding needs a fast, controllable DFT host for the environment, with Kanad SQD/det-CI on the active region. Kohn on the same GPU, sharing integrals with rocm-planck, makes that one stack. An outside DFT code can't be wired in that deeply.
> It's an oracle for atomint. Cheap, high-volume DFT labels with correlated corrections where needed is exactly what training ML potentials requires. Kohn was designed "batch-first, for agents" with that in mind.
> It enables the service model. "Imagined property to molecule" at industrial scale means thousands of DFT-level checks per request. Owning the fastest engine on the cheapest fp64 hardware gives you the margin.
>
> With this infra we build a molecule selling business, molecule in form of chemicals and materials with advance properties (drugs later after establishment)
>
> our unique selling statements would be accurate prediction written down before synthesis, could be measured with spectropic and varous measurements

---

## 2. The stack

```text
 imagined property / target spec
            │
            ▼
   candidate molecule or material
            │
            ▼
 ┌────────────────────────── one GPU, fp64 ──────────────────────────┐
 │  kohn (DFT host: environment, geometry, integrals)                │
 │     │  (h1, eri) + active space                                   │
 │     ▼                                                             │
 │  rocm-planck det-CI  +  Kanad SQD / CASSCF / NEVPT2  (active region)│
 │     ▲                                                             │
 │     └── EWF / embedding glue: fragment, bath, energy reassembly   │
 └───────────────┬───────────────────────────────────────────────────┘
                 │ labels with provenance
                 ▼
          AtomInt (ML potential, trained on the stack's labels)
                 │ screening at volume, stack re-checks the shortlist
                 ▼
   PREDICTION RECORD written, timestamped, frozen  ◄── the selling statement
                 │
                 ▼
          synthesis  →  measurement (IR/Raman, NMR, UV-vis, XRD, …)
                 │
                 ▼
   outcome recorded (hit or miss) → calibrates stack and AtomInt
                 │
                 ▼
            molecule sold
```

The seam between `kohn` and `rocm-planck` is the `(h1, eri) → det-CI/SQD` handoff already specified in `kohn`'s `docs/architecture.md` §7 (per `assets/kohn-dft.md` §4.1 item 5).

---

## 3. The three roles of `kohn` *(founder's argument)*

### 3.1 Embedding host

**Embedding family, resolved 2026-11-03 *(founder)*: EWF/DMET** (active region in a Schmidt bath built from a mean-field 1-RDM; Vayesta lineage). Not projection-based WF-in-DFT. Consequences *(derived)*:

- The environment is represented by the mean-field step and the bath construction (MP2-BNO threshold η, cumulant energy reassembly), not by a DFT interface functional. The non-additive-XC theorem (arXiv 2603.05303) therefore does not apply; the fragmentation/bath error (110 kcal/mol in the FLiBe study) does.
- Hartree–Fock is the standard mean-field reference, and `kohn` already has a verified RHF. The missing XC functionals block the AtomInt-oracle and screening roles (§3.2, §3.3), not the embedding itself.
- What EWF/DMET needs that `kohn` and Kanad lack: localisation, an MP2-BNO bath, cumulant energy reconstruction, analytic gradients (published for EWF in July 2026, arXiv 2607.16410), and open-shell support. Kanad's current DMET is single-shot, RHF, closed-shell, with `n_bath = n_frag` (`capability/embedding-ewf.md` §8). Vayesta (Apache-2.0) has these except GPU.
- Whether a DFT orbital set is ever used as the mean-field reference is open. The dossier cites no published precedent.

- **Claim.** Embedding needs a DFT code that is fast and controllable. Only an owned code can be integrated that deeply with the correlated solver on the same device.
- **Mechanism.** Environment and geometry are handled by DFT on GPU. The active region is handed to det-CI/SQD as an exact active-space Hamiltonian. Both halves share integrals, so no host–device or file-format boundary sits between them.
- **Requires.** Exchange-correlation functionals, integration grids, analytic gradients, open-shell (UKS), ECPs for metals, d/f shells on GPU, density fitting, and a controllable interface functional for the embedding. None exists in `kohn` as of the 2026-09-11 audit (§6, row 1).

### 3.2 Oracle for AtomInt

- **Claim.** Cheap, high-volume DFT labels with correlated corrections where needed is what ML-potential training requires. `kohn` was designed batch-first, for agents.
- **Mechanism.** `kohn`'s `Provenance`/`SCFResult` data model (method, basis, backend, precision, convergence history, wall time, hostname; failure is a value, not an exception) is built for dataset assembly and active learning. AtomInt's three-box design (Oracle, Learning System, Monitor) names the Oracle role.
- **Requires.** The `kohn.oracle`, `kohn.agent` (MCP server) and `kohn.export` modules, which are 6–8 line stubs today (§6, row 5).

### 3.3 Service engine

- **Claim.** "Imagined property to molecule" at industrial scale means thousands of DFT-level checks per request. Owning the fastest engine on the cheapest fp64 hardware is the margin.
- **Mechanism.** FP64 hardware is where AMD's MI300X-class parts hold their lead (`capability/gpu-economics.md` §1), and `kohn` already targets `gfx942` (MI300X) and `sm_89`.
- **Requires.** A measured speed advantage over PySCF/GPU4PySCF on named hardware. None has been measured (§6, row 2).

---

## 4. The business and the selling statement *(founder)*

### 4.1 What is sold

| Dimension | Direction |
|---|---|
| Product | Molecules: chemicals and materials with advanced properties |
| Later | Drugs, "after establishment" |
| Infrastructure | The §2 stack, owned end to end |
| Selling statement | **Accurate prediction written down before synthesis, measurable with spectroscopy and other measurements** |

### 4.2 Why the selling statement is the strongest part of the vision *(derived)*

`candidate-to-reality.md` §D and `03-strategic-position.md` §2.2 find the same shape in every audited failure of AI-driven discovery since 2023 (GNoME, A-Lab, Boltz-2 affinity): a proposal in a representation that cannot express what actually forms, signed off by a measurement pipeline that could not tell the difference. Making a sample is roughly solved. Knowing what was made is not.

A prediction recorded and frozen *before* synthesis, then compared against an independent measurement, is the direct answer to that failure. It is also the product shape `03` §4 already recommends: a risk assessment plus a falsification plan with a pre-registered decision rule. The statement is credible to a sceptical buyer exactly because it can lose.

### 4.3 What a prediction record has to contain *(derived, proposed)*

Built from `kohn`'s `Provenance` fields and the `outcome` table recommended in `03` §6.

| Field | Content |
|---|---|
| Identity | Structure (SMILES/InChI or CIF), request id, timestamp, hash of the frozen record |
| Method | Level of theory, basis, embedding scheme and bath threshold, active space, code version, hardware, precision |
| Predicted observables | Value **with calibrated uncertainty** for each, in the units the instrument reports |
| Acceptance rule | Numeric threshold per observable, fixed before the measurement |
| Measurement plan | Instrument, conditions, solvent, reference compound, who runs it |
| Outcome | Measured value, pass/fail per observable, deviation, any retest |
| Disposition | Contacted → scoped → paid, for the sales side |

Misses are recorded with the same prominence as hits. The honest-negative-result reflex (`assets/strategy-docs.md` §10 item 7) is what makes the statement believable.

### 4.4 Which measurements can anchor a claim today *(from `capability/accuracy-per-property.md`)*

Verdict codes follow that dossier: **D** decision-grade, **T** triage-only, **X** not usable.

| Observable | Measured accuracy of best affordable method | Verdict |
|---|---|---|
| IR / Raman band positions | Scaled harmonic hybrid DFT: median 7.5 cm⁻¹ (three-region scaling), 15.9 cm⁻¹ (single factor 0.9617); unscaled hybrid ~22 cm⁻¹; bar is 10 cm⁻¹ to assign a band | **D** for band assignment, **T** for precise positions |
| NMR ¹H / ¹³C | Solid-state GIPAW DFT 0.49 / 2.3 ppm vs experiment; ML surrogate equal | **D** for organic assignment |
| NMR ¹⁵N site assignment | 5.8 ppm error against a 6.0 ppm signal | **X** |
| UV-vis vertical excitation | TD-DFT 0.20–0.34 eV vs high-level reference but ~0.55–0.6 eV vs experiment; PC-NEVPT2 0.14 eV vs QUEST reference | **T** against experiment; multireference is Kanad's strongest niche |
| Oscillator strength | 8–17 % | **D** for bright/dark, **T** for magnitude |
| Band gap (solids) | Best functional MAE 0.5 eV | **T** |
| Polymorph ranking | Experimental forms ranked 22 and 26 on electronic energy; 5 and 7 after free-energy correction | **X** / **T** |
| Spin-state splittings (3d) | CCSD(T) MAE 11.3 kcal/mol; density-corrected HF-DFT 2.5 kcal/mol on 4 molecules | **X** except HF-DFT, narrowly validated |

Consequence: the selling statement is honest today for molecules whose key properties are vibrational, ¹H/¹³C NMR or bright/dark absorption. For several of the properties most likely to be sold (band gaps, ionic conductivity, polymorphs, spin states) no affordable method yet reaches decision-grade, and the prediction record must say so in its uncertainty field.

---

## 5. Sequencing as stated *(founder)*

1. Chemicals and materials with advanced properties first.
2. Drugs after the business is established.

This differs from `03-strategic-position.md` §5, which recommends **pharmaceutical process chemistry** as the first vertical, with a nitrosamine/mutagenic-impurity assessment as the first problem. The two are not necessarily in conflict (§7), but the vertical choice is currently unreconciled.

---

## 6. Evidence check: what the existing dossiers say about each premise

Status is as of the dossiers' dates. "Not yet true" means the capability is absent from the audited repositories, not that it cannot be built.

| # | Premise | What the evidence base shows | Status |
|---|---|---|---|
| 1 | `kohn` is a DFT host | `python/kohn/xc/__init__.py` is a 6-line stub: zero functionals, zero grids. It is a verified Hartree–Fock code (231 tests pass; H₂O/cc-pVDZ RHF within 1.3e-11 Ha of PySCF). No gradients, no open shell, no ECPs, no periodic boundaries, no density fitting. 0 git commits. (`assets/kohn-dft.md` §1.3, 2026-09-11) | **Not yet true.** Required work is listed in §8 |
| 2 | It is fast | The pure-Python reference engine is 61× (H₂O/cc-pVDZ) to 78× (CH₄/cc-pVDZ) slower than PySCF. The GPU path is s/p-only and cannot run cc-pVDZ. The code generator emits 104,117 lines at d-shells and 4,394,546 lines at f-shells, and the audit calls the p-shell ceiling a research task. The GPU RHF gate (1.8e-11 Ha) was measured on a separate RTX 4070 box and not reproduced. No benchmark has ever been run. (`assets/kohn-dft.md` §1.4–1.6) | **Not yet true** |
| 3 | It is a controllable host for embedding | The dominant embedding error is at the interface. For projection-based WF-in-DFT it is the non-additive XC term, which no better functional removes (34 mHa ≈ 21.3 kcal/mol on a dissociating H-chain; arXiv 2603.05303). For EWF/DMET it is fragment/bath construction: 0.3 kcal/mol solver error against 110 kcal/mol embedding error in the FLiBe study (arXiv 2606.30402). The in-house chlorophyll run gave S₁ from 0.51 to 23.13 eV across four bath choices on one molecule. (`capability/embedding-ewf.md` §2, §4, §8) | **Argument is consistent with the literature.** Because the interface is the dominant error, controlling and instrumenting it is exactly what an owned host would give. Unproven as a product |
| 4 | Sharing integrals with `rocm-planck` makes one stack | The `(h1, eri)` seam is designed (`kohn` architecture §7). `rocm-planck`'s det-CI CPU reference matches PySCF FCI to 2.2e-16 (H₂) and 2.7e-15 (LiH); real MI300X numbers exist for the statevector core (2026-06-12). The "56 qubits / ~1.4M determinants" figure traces to private `kanad-compute` and was not audited, and `capability/kanad-measured.md` §6 notes a det-CI number came from `kanad-app/research` rather than `rocm-planck` itself. Dormant since 2026-07-17 (`assets/kohn-dft.md` §3) | **Seam designed, not demonstrated end to end** |
| 5 | Oracle for AtomInt, batch-first for agents | AtomInt's own note states the ceiling: a model trained on DFT can at best match DFT, and its differentiator is the multireference rung no public dataset covers (`assets/strategy-docs.md` §6.3). `kohn`'s README states the agent intent, and `result.py` is a good data model, but `kohn.oracle`, `kohn.agent` and `kohn.export` are stubs (`assets/kohn-dft.md` §1.3) | **Design intent confirmed; not implemented** |
| 6 | Owning the engine on cheap fp64 hardware gives the margin | The cheapest fp64 per dollar is E2E H100 spot at ₹70/h and DigitalOcean MI300X 12-month reserved at $1.91/h. A 40-atom DFT energy+gradient costs about $0.019 *(derived in the dossier, assuming GPU4PySCF on an A100; not `kohn`)*, and a full engineer-month of GPU time is $293–$764. At best rates compute is 11–22 % of one salary, so the team is people-constrained, not compute-constrained. GPU4PySCF (CUDA-only) is already 5.9–27× faster than 32 CPU cores. The accuracy dossier §7.4 says plainly that GPU acceleration of solved thermochemistry earns nothing. (`capability/gpu-economics.md` §3b, §5b, §6; `capability/accuracy-per-property.md` §7) | **No evidence that engine speed alone is the margin.** The case that survives is control and provenance (rows 3 and 5), not price. The one measured cost lever is det-CI: CASSCF(16,16) at ~$19 on CPU versus ~$0.42 on MI300X *(derived, kernel dormant)* |
| 7 | Prediction-before-synthesis is a differentiator | The candidate-to-reality gap is verification (`industry/candidate-to-reality.md`; `03` §2.2). Fits the pre-registered decision rule in `03` §5 and the claim-audit ledger in `03` §6 | **Supported**, subject to §4.4 |
| 8 | A molecule-selling business is reachable from the infrastructure | `03` §1.3: no wet lab, no process chemist, no regulatory hire, no capital, zero revenue. `capability/property-targets.md` gate G4 asks that one prediction be falsifiable for under US$5,000 and 8 weeks at a contract lab. Feedstock concentration (`capability/matter-availability.md`) can veto a design before any calculation runs | **No evidence yet.** Synthesis, characterisation and supply are not in the audited estate |

---

## 7. Reconciliation with `03-strategic-position.md` and the asset audit

Three earlier recommendations are affected by this direction. They are recorded here rather than silently overwritten.

| Earlier recommendation | Source | Effect of the 2026-11-03 direction |
|---|---|---|
| `kohn`: "keep as an internal validated component, do not publish, do not invest further in the GPU path" | `assets/kohn-dft.md` §4.3 | **Superseded by the founder's decision.** `kohn` becomes load-bearing. The evidence behind the old recommendation (rows 1–2 above) still stands and defines the work |
| "Do not build a DFT engine to compete on thermochemistry" | `capability/accuracy-per-property.md` §7.4 | **Still applicable as a performance warning.** The vision's case for `kohn` rests on control of the embedding and label provenance, not on thermochemistry speed |
| First vertical is pharma process chemistry; first problem is nitrosamine/impurity risk | `03` §5 | **Open.** The nitrosamine task is the cheapest available test of the selling statement: retrospective, computational, no lab, and the physics (transition-state barriers) is load-bearing. It can serve as the first pre-registered prediction set while the molecule business is built. Whether it remains the first vertical is the founder's call |

`03` §0 also advised selling the *second* half (making a computed object real and verifying it) before the first. The selling statement keeps that order: the product is the verified prediction, not the generator.

---

## 8. Gates implied by the vision *(derived, proposed — not founder-stated)*

Each gate has a falsifier, in the style of `03` §5. Targets are placeholders for the founder to set.

| Gate | Test | Falsified if |
|---|---|---|
| K1: DFT exists | `kohn` reproduces PySCF energies for a fixed reference set at one hybrid and one GGA functional | Any case differs by more than a pre-set tolerance, or the grid/XC work stalls |
| K2: fast on d-shells | `kohn` GPU runs cc-pVDZ-class molecules; speed measured against PySCF and GPU4PySCF on the same molecules and named hardware | No measured advantage over a free code, or the p-shell codegen ceiling is not broken |
| K3: chemistry coverage | Gradients, open shell, ECPs, density fitting pass the same PySCF comparison | Any of the four missing |
| E1: embedding is controlled | EWF/DMET on the `kohn` mean-field: the target observable as a function of MP2-BNO threshold η, against a full-system reference where affordable | The curve does not converge, or spreads of the 22.6 eV chlorophyll kind recur |
| I1: one stack | `kohn` integrals → `rocm-planck` det-CI on one MI300X, agreeing with PySCF CASCI | Handoff needs a file or host round-trip, or the numbers disagree |
| A1: oracle works | `kohn.oracle` batch run produces a labelled dataset with provenance, consumed by an AtomInt training run | Still stubs; or labels do not beat what PySCF/GPU4PySCF would give at the same cost |
| P1: first frozen predictions | N molecules, observables and acceptance rules recorded and hashed before synthesis; measured by a contract lab; hit rate and every miss published | Hit rate no better than a cheap baseline (for example scaled B3LYP) on the same molecules |
| B1: first sale | A buyer pays for a molecule delivered with its prediction record | No buyer within the period the founder sets |

---

## 9. Risks the evidence flags

1. **Breadth.** This direction touches `kohn`, `rocm-planck`, EWF/embedding, AtomInt and a new molecule business at once. The strategy dossier records eight programmes started and none taken to revenue, and AtomInt's own risk section reads "One region at a time, or we lose" (`assets/strategy-docs.md` §10).
2. **The engine is the longest pole.** Rows 1–2 are engineer-months of specialist work against PySCF, GPU4PySCF, ORCA and others that already do this; the cost is people, not GPU-hours (`capability/gpu-economics.md` §6, exception 2).
3. **The selling statement fails loudly.** A frozen prediction that misses is public evidence. That is the point, but it means P1 must use properties from §4.4 rated **D**.
4. **No wet side.** A molecule business needs synthesis, characterisation and supply (`03` §1.3). Contract labs can cover the first test; they do not cover a catalogue.
5. **Housekeeping debts that undercut a verification-first pitch.** `kohn` has 0 commits; the IBM job payloads are uncommitted; "49×" persists in `resume.md` (`03` §7).

---

## 10. Open questions for the founder

1. ~~Which embedding family?~~ **Resolved 2026-11-03: EWF/DMET** (§3.1). Still open: since EWF/DMET takes its environment from a mean-field 1-RDM, does the "controllable DFT host for the environment" mean HF orbitals from `kohn` (already verified), or DFT orbitals (no published precedent in the dossier)? The answer decides whether XC functionals are on the embedding's critical path or only on AtomInt's.
2. First product class within "chemicals and materials with advanced properties": which properties, and which buyer has a numeric spec? (Gate G1/G2 in `capability/property-targets.md`.)
3. Is the nitrosamine/impurity problem the first pre-registered test, or is the first test on the molecule business's own product?
4. Who owns synthesis and measurement for P1: a contract lab, an academic partner, or an owned lab?
5. Sequencing of `kohn` work (K1–K3) against `rocm-planck` finishing, given both have one maintainer and `rocm-planck` has been idle since 2026-07-17.

---

## Sources

Internal, all under `research/`:
- `assets/kohn-dft.md` — `kohn`, `oss-dft`, `rocm-planck` audit (2026-09-11)
- `assets/strategy-docs.md` — history of the pivot, AtomInt thesis, breadth warning
- `capability/embedding-ewf.md` — solver versus embedding error, non-additive XC theorem, in-house chlorophyll test
- `capability/gpu-economics.md` — fp64 hardware, price, per-label cost, determinant ceiling
- `capability/accuracy-per-property.md` — decision-grade methods per property, spectroscopic accuracy
- `capability/property-targets.md` — payer, numeric-spec, validation gates
- `capability/matter-availability.md` — feedstock concentration and availability
- `industry/candidate-to-reality.md` — the verification gap
- `synthesis/03-strategic-position.md` — vertical, first problem, pre-registration, outcome table

External, cited via the dossiers and not re-verified here:
- arXiv 2603.05303 — projection-based DMRG-in-DFT cannot be exact
- arXiv 2606.30402 — EWF + ext-SQD on molten salts (solver 0.3 vs embedding 110 kcal/mol)
- Cheetham & Seshadri, *Chem. Mater.* 36, 3490 (2024); Leeman et al., *PRX Energy* 3, 011002 (2024)
- GPU4PySCF — https://github.com/pyscf/gpu4pyscf; Vayesta — https://github.com/BoothGroup/Vayesta
