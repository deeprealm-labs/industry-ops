# PROPERTY TARGETS — which imagined properties are actually worth money, and what spec must be hit

**Axis:** *Value × computational tractability × validation cheapness* for a 1–3 person team with a
wavefunction stack (Kanad), an MLIP intent, AMD-GPU skill, and **no wet lab**.
As-of **2026-09-11**. USD with date; INR at ₹88/USD. `[UNVERIFIED]` marks anything I could not pull
to a primary source in this session. Web-search quota was exhausted; everything below came from
WebFetch against primary sources (arXiv API, EPA, DOE, SEC XBRL, EUR-Lex, Matbench Discovery),
from the prior dossiers in `../industry/` and `../synthesis/`, or from reading the Kanad source.

---

## 0. The filter — four gates, all of which must pass

"Imagine a property" is unbounded. It becomes a business only where **all four** gates hold:

| Gate | Test | Why it kills most ideas |
|---|---|---|
| **G1 Payer** | A named firm has a P&L line that shrinks if the property is not hit | Indian specialty chemical R&D budgets are ₹8–170 cr/yr (US$1–19M) and there is *no* molecular-modelling software line in them (`industry/india-sector.md`). Somebody must be buying an *outcome*. |
| **G2 Public numeric spec** | A threshold exists in a regulation, a DOE target table, or a customer qualification document | Without a number there is no pass/fail, so there is no product, only a slide. |
| **G3 Spec-resolving quantity is computable** | The decisive physical quantity is an energy, a barrier, a spectrum or a transport coefficient that a tier ≤T4 calculation resolves **to the tolerance the spec demands** | This is where 70% of "AI for materials" dies. See §2. |
| **G4 Cheap third-party validation** | One prediction can be falsified for <US$5,000 and <8 weeks by a contract lab or a public dataset | No wet lab. If confirmation costs a pilot plant, the team cannot close the loop. |

**The forcing multiplier.** A fifth factor dominates timing: is somebody *legally obliged* to
requalify by a dated deadline? Selling into an open requalification slot is the only realistic
go-to-market for a newcomer (`industry/materials-sector.md`). Two such forcings are live now: the
**EPA AIM Act Technology Transitions** GWP schedule, and the **EU universal PFAS restriction**
(RAC final opinion 2 Mar 2026, full ban, 18-month transition).

---

## 1. Unit algebra — the conversions every verdict below rests on

```
1 kcal/mol = 4.184 kJ/mol = 43.36 meV = 1.5936 mHa = 349.75 cm^-1
RT (298.15 K)        = 0.5924 kcal/mol = 25.69 meV
RT·ln10 (298.15 K)   = 1.3642 kcal/mol      <- a factor 10 in any rate or equilibrium
kT·ln10 (300 K)      = 59.5 meV             <- a factor 10 in ionic conductivity
1 V per electron     = 23.061 kcal/mol = 96.485 kJ/mol
```

Sensitivity formulas used throughout:

```
(F1) Arrhenius transport:  sigma(T) = (sigma0/T)·exp(-Ea/kT)
     d(ln sigma) = dEa/kT      ->  factor-2 in sigma needs dEa <= 17.9 meV at 300 K
                                   factor-10 in sigma needs dEa <= 59.5 meV
(F2) Eyring/TST:           k(T) = kappa·(kB T/h)·exp(-dG‡/RT)
     d(ln k) = ddG‡/RT      ->  factor-10 in k needs d(dG‡) <= 1.364 kcal/mol at 298 K
(F3) Redox:                E° = -dG/(nF)
     0.1 V on a 1e- couple = 2.31 kcal/mol   <- LOOSER than chemical accuracy
(F4) Separation factor:    ddG = RT·ln(beta)
     beta = 2 needs ddG resolved to well under 0.41 kcal/mol
(F5) GWP:  GWP_H  ~  [RE_x · tau_x · (1 - e^(-H/tau_x)) · (M_CO2/M_x)] / AGWP_CO2(H)
           tau_x  ~  1 / (k_OH · [OH]),   [OH] ~ 1e6 molecules/cm^3
     dGWP/GWP  ~  dRE/RE + d(dG‡_OH)/RT
```

**(F3) is the most commercially important line in this document.** Electrochemical-window and
redox-window specs are quoted in volts. A 0.1 V tolerance is 2.3 kcal/mol — *four times looser*
than chemical accuracy. Anything specified in volts on a one-electron couple is the friendliest
class of target a wavefunction team can attack. Anything specified as a rate, a lifetime or a
selectivity is four to ten times harder.

---

## 2. Method tiers and their honest cost

| Tier | Method | Cost formula | Error on a well-behaved closed-shell organic | Error on a 3d transition metal |
|---|---|---|---|---|
| **T0** | SMARTS / rules / group contribution | ~1e-4 CPU-s per molecule | n/a (classification only) | n/a |
| **T1** | uMLIP (MACE/ORB/eSEN class) | ~1e-3–1e-2 GPU-s per structure | force RMSE **197.3 meV/Å**, energy RMSE **6 meV/atom** best zero-shot (ORB-v3, ZrO2 cross-geometry benchmark, arXiv 2608.xxxxx, 2026-08-07) | worse; systematic PES softening |
| **T2** | GFN2-xTB / semi-empirical | O(N^3), ~1 CPU-s at 100 atoms | 2–5 kcal/mol on relative energies `[UNVERIFIED prefactor]` | unreliable |
| **T3** | Hybrid DFT (RI-wB97X-D/def2-TZVPP) | t_SCF ≈ n_iter · c · N_aux · N_bf² ; ~1 CPU-h at ~450 basis fns `[prefactor UNVERIFIED — measure on the actual box]` | ~2.8 kcal/mol is the *best-in-class* GMTKN55 number reported for a learned functional (Skala, arXiv 2506.xxxxx) | 5–15 kcal/mol |
| **T4** | DLPNO-CCSD(T)/CBS | near-linear in N; canonical is t ∝ N_occ³·N_virt⁴ | **<1 kcal/mol** | 2–5 kcal/mol, sometimes worse |
| **T5** | CASSCF / NEVPT2 / SQD / DMRG / AFQMC | N_det = C(M,Nα)·C(M,Nβ) | required for bond-breaking, biradicals, excited states | ph-AFQMC with CISD trial: **<2 kcal/mol** on 22 3d complexes (arXiv 2510.xxxxx, 2025-10-10) |

**Canonical CCSD(T) is not an option at product scale.** For a 12-heavy-atom fluorocarbon in
def2-TZVPP (N_bf ≈ 450, N_occ ≈ 60 correlated, N_virt ≈ 390):
`N_occ³·N_virt⁴ = 2.16e5 × 2.31e10 ≈ 5.0e15` primitive operations for the (T) term alone.
**DLPNO is mandatory, and Kanad does not have it** — `grep -rlE "dlpno|DLPNO"` over
`/home/mk/deeprealm/kanad-framework` returns nothing, and PySCF does not ship it. Either wrap ORCA
(free for academic use; a commercial licence is required for paid work) or accept T3 accuracy.

**Numerical Hessians are the hidden cost, not the electronic structure.** Kanad's SQD forces are
finite-difference of the SQD energy. A central-difference gradient is 6·N_at energy evaluations;
a Hessian built from FD gradients is therefore **36·N_at² energy evaluations**. For a 12-atom
molecule that is **5,184 SQD single points**. At ~30 s each that is ~43 hours for one Hessian.
*Consequence: every thermochemistry workflow must take its Hessian from an analytic DFT Hessian
(PySCF has RHF/RKS analytic Hessians) and use the correlated method only for single-point
energetics.* This is a design constraint on the "scale", not a nicety.

**Verified capability in the Kanad tree (read in-session):**
- `reactions/kinetics.py` — Wigner-corrected Eyring, `κ_W = 1 + (1/24)(h|ν‡|/kBT)²`, CODATA-2018 constants.
- `analysis/raman_calculator.py:595` — numerical ∂μ/∂Q, `ir_intensities = Σ(∂μ/∂Q)²`. **Radiative efficiency is already computable.**
- `builder/quantum_system.py:167` — `ΔG_solv = E_PCM(HF) − E_gas(HF)` via `pyscf.solvent.pcm`. Real PCM, but HF-level.
- `reactions/_irc.py`, TS search, SA-CASSCF with oscillator strengths, NEVPT2, AVAS.

**Verified defect (fix before shipping target #1):** `reactions/kinetics.py` docstring states
*"molecularity: 1 for a unimolecular rate (units 1/s). (>1 would need a standard-state
concentration factor; not applied here)"*. **OH + halocarbon is bimolecular.** Every atmospheric
lifetime the current code would produce is wrong by the standard-state factor. One day of work.

---

## 3. The targets

Ordered by the shortlist rank derived in §5. Every row: property + numeric spec, incumbent + value,
market, buyer, why the incumbent is failing, decisive computational quantity, tier verdict.

### T-01 — Low-GWP working fluids (refrigerants, blowing agents, aerosol propellants)

**Spec (US EPA AIM Act Technology Transitions, binding, dated):**

| Subsector | GWP limit | Date |
|---|---|---|
| Household refrigerators/freezers, vending, retail-food standalone, **all rigid PU / XPS / phenolic / PIR / polyolefin foams**, consumer aerosols | **150** | 1 Jan 2025 (in force) |
| Light-duty motor-vehicle A/C (MY2025); medium/heavy-duty (MY2028); nonroad (2028) | **150** | 2025–2028 |
| Residential & light-commercial A/C and heat pumps, comfort chillers, ice rinks, dehumidifiers | **700** | 1 Jan 2025 |
| Industrial process refrigeration: ≥200 lb charge / <200 lb / cascade high side (≥−30 °C) | **150 / 300 / 300** | 1 Jan 2026 |
| Commercial ice machines (batch ≤1,000 lb/24h; continuous ≤1,200 lb/24h) | **150** | 1 Jan 2026 |
| Data-centre and computer-room cooling; VRF systems | **700** | 1 Jan 2027 |
| Supermarket systems and remote condensing units | **1,400** then **150 / 300** | 1 Jan 2027 → 1 Jan 2032 |
| Cold-storage warehouses | **700** then **150 / 300** | 27 Jul 2026 → 1 Jan 2032 |
| Semiconductor-manufacturing chillers and process refrigeration (≤100 lb) | **700 / 300** | 1 Jan 2030 |
| Technical aerosols | **150** | 1 Jan 2028 |

Plus co-constraints: ODP = 0, ASHRAE A1 or A2L flammability class, NBP and critical temperature
inside the equipment envelope, COP within a few % of incumbent, and — new — **no TFA-forming
degradation route**, because HFO breakdown to trifluoroacetic acid collides with the EU PFAS
restriction (ECHA RAC final opinion 2 Mar 2026 backs a full ban, 18-month transition, no
derogation for "degradable PFAS").

**Incumbent and value.** R-410A (GWP 2088) and R-134a (GWP 1430) are being displaced by HFO-1234yf
(GWP 4) and R-1233zd/R-1336mzz. Chemours FY2025 group revenue **US$5.8bn** flat, adj. EBITDA
**$742M (12.8%)**; Thermal & Specialized Solutions (Opteon) posted **record annual sales with
double-digit growth** while TiO2 and APM were weak — the whole company's growth is this one line
(`industry/chem-majors.md`). Honeywell Solstice is the mirror position.

**Why the incumbent is failing.** The HFO answer to F-gas is now itself a PFAS-restriction target.
The industry needs **non-fluorinated** working fluids that are simultaneously GWP<150, non-toxic,
at worst A2L, and thermodynamically usable. That is a genuinely open, poorly-explored chemical space
(oxygenates, olefins, iodides, siloxane-lights, CO2/hydrocarbon blends).

**Decisive computational quantity.** GWP_100 from first principles, per (F5): radiative efficiency
RE from the computed IR band strengths in the 0–2500 cm⁻¹ atmospheric window, and atmospheric
lifetime τ from k_OH via Wigner-corrected TST on the H-abstraction (or OH-addition) transition state.
**Kanad already computes both halves.**

**Tolerance analysis — the crux.** To keep GWP within a factor 2 you would need δΔG‡ ≤ RT·ln2 =
0.41 kcal/mol, which is beyond T4. But the *screening* question is coarser: discriminate
"GWP < 150" from "GWP > 700", a 4.7× separation, across candidates whose lifetimes span days to
centuries. **±1.5 kcal/mol on ΔG‡ (a factor ~12 in τ) cleanly separates a 12-day HFO from a 14-year
HFC.** T3 hybrid DFT with a T4 single-point gets there. Boundary cases (GWP 120 vs 180) do not
resolve and must be flagged as such — that honesty is the product.

**Why this is the best target on the list.** The published ML state of the art for GWP prediction is
**RMSE 481.9 on GWP_100, R² = 0.918** (arXiv, 2024-11-28, PCA + quantile transform + ensemble on
RDKit/Mordred/alvaDesc descriptors). An RMSE of 482 GWP units **cannot resolve a 150 threshold from
a 300 threshold from a 700 threshold.** The descriptor-ML lane is demonstrably closed. The physics
lane — RE × τ — is open and it is exactly the physics Kanad has.

**Validation cheapness: exceptional.** A retrospective validation set exists for free: ~250
halocarbons with measured RE, τ and GWP in the WMO/IPCC assessment tables, plus NASA/NIST kinetics
databases of k_OH. **A publishable, credibility-establishing benchmark can be run with zero wet lab
and zero reagent spend.** Forward validation of a novel candidate needs a smog chamber
(~US$20–60k) `[UNVERIFIED]` — but you do not need that to sell the screen.

**Verdict: BUILD. Tier T3+T4 single-points, analytic DFT Hessians, fix the bimolecular
standard-state bug first.**

---

### T-02 — PFAS destruction and PFAS replacement

**Spec.** *Destruction:* >99.9% defluorination, no volatile short-chain byproducts, at <US$1/kg
treated `[UNVERIFIED cost threshold]`. *Replacement:* match the incumbent function — for
fluorosurfactants, surface tension ≤20 mN/m at CMC; for fluoropolymer binders (PVDF in Li-ion),
electrochemical stability to 4.5 V and >150 °C service; for photoresist PAGs, EUV quantum yield.

**Incumbent and value.** The EU restriction covers **>10,000 substances** under the OECD definition
(any substance with ≥1 fully fluorinated methyl or methylene carbon), with **no derogation for
food-contact materials or cosmetics** and only 6.5–23.5-year time-limited derogations for medical
devices (`industry/regulatory.md`). US TSCA §8(a)(7) reporting — **no de minimis, no R&D exemption**
— is due **13 Oct 2026** for most manufacturers and **13 Apr 2027** for small importers.
In scope: PTFE, PVDF, FEP, PFA, fluorinated refrigerants, fluorosurfactants, semiconductor
photoresists, Li-ion binders and salts (LiFSI/LiTFSI), aerospace seals, chrome-mist suppressants.

**Why the incumbent is failing.** It is being banned. This is the single largest forced
requalification event in materials.

**Decisive computational quantity.** *Destruction:* ΔG‡ of the rate-determining C–F cleavage from
the radical anion or the photoexcited/hydrated-electron adduct. C–F is ~485 kJ/mol (116 kcal/mol) in
a saturated fluorocarbon — the strongest single bond in organic chemistry. The reduced intermediate
is an **open-shell, often multireference radical anion**. This is T5 territory and it is precisely
Kanad's differentiated capability. *Replacement:* surface energy / γ, which requires MD + COSMO-RS,
not wavefunctions — a different and weaker fit.

**Brutal note.** The *replacement* half is a formulation problem, not an electronic-structure
problem, and a small team without a lab will lose it. The *destruction-mechanism* half is a genuine
wavefunction problem where the incumbent literature is thin and DFT alone is known to mis-order
radical-anion states. **Attack destruction mechanism, not replacement formulation.**
Separately, the *deterministic PFAS substructure screen* (a SMARTS query, T0) should be a free
pre-filter on every candidate the pipeline ever emits — cheap, defensible, immediately saleable
(`industry/regulatory.md` §"cheapest, fastest, most defensible first product").

**Verdict: BUILD (destruction mechanism only). T5.**

---

### T-03 — MOST / photoswitch solar-thermal fuels

**Spec.** Storage density ≥0.3 MJ/kg (competitive), absorption onset ≥400 nm so the switch charges
under *solar*, not UV; isomerisation quantum yield Φ ≥ 0.5; thermal back-barrier giving t½ ≥ 1 year
at 298 K (ΔG‡ ≈ 30 kcal/mol by F2); ≥1,000 cycles without photodegradation.

**Founder's prior work.** Dewar pyrimidone at a claimed **1.65 MJ/kg** — energy density is not the
problem; **UV-only charging is the stated bottleneck**. That is exactly a vertical-excitation-energy
problem: the S0→S1 onset must be red-shifted past 400 nm without collapsing the back-barrier.

**Decisive computational quantity.** (a) Vertical S0→S1 excitation energy and oscillator strength —
need the onset placed to ±0.15 eV (3.5 kcal/mol) to know whether a substituent crosses 400 nm;
(b) conical-intersection topology governing Φ; (c) thermal back-barrier ΔG‡ on the ground state.
TD-DFT systematically fails on the Dewar/valence-isomer class (double-excitation character);
**SA-CASSCF + NEVPT2 is the right method and Kanad has it, with oscillator strengths.** An
independent group used exactly this stack on a closely adjacent system — *"Asymmetric Planar-to-Dewar
Isomerisation in BN-Doped Naphthalene: Mechanistic Implications for Molecular Solar Thermal Storage"*
(arXiv, 2026-05-12) with DFT/TD-DFT, NEB and **state-averaged XMS-CASPT2**. The method choice is
validated by the field; the chemistry is the founder's own.

**Why it is only rank 3.** Market is speculative — there is no MOST industry and therefore no G1
payer. Value here is **scientific credibility and publication**, not revenue. Validation is cheap
(UV-vis and DSC at any Indian university, ~₹5–20k per sample) `[UNVERIFIED]`.

**Verdict: BUILD as the flagship *scientific* result, not as a revenue line. T5.**

---

### T-04 — Li-ion electrolyte additives and high-voltage stability

**Spec.** Oxidative stability onset ≥4.5 V vs Li/Li⁺ for NMC811, ≥4.8 V for high-voltage
spinel/Li-rich; reductive stability forming a stable SEI; ≥80% capacity at 1,000 cycles; and — now —
**PVDF/LiFSI/LiTFSI are PFAS-restricted**, forcing a binder and salt requalification.

**Value and buyer.** CATL 2025 revenue RMB 423.7bn (+17%), NI RMB 72.2bn (+42.3%), R&D **RMB 22.1bn
(5.2%)**, 661 GWh shipped, 39.2% global power-battery share. DOE pack-cost target **<$100/kWh,
ultimately $80/kWh**; 300-mile range; **15-minute charge**. India has an ACC PLI and a ₹7,280 cr
rare-earth-magnet scheme; battery-materials work is politically funded.

**Decisive computational quantity.** Oxidation potential of the additive in solvent:
`E_ox = (G_cation,solv − G_neutral,solv)/F`. By **(F3) a ±0.1 V spec tolerance = 2.31 kcal/mol** —
looser than chemical accuracy. Hybrid DFT + PCM typically lands **0.2–0.3 V MAE** against experiment
`[UNVERIFIED — an arXiv query for redox/DFT/electrolyte returned zero hits this session; this figure
must be established from the team's own benchmark before it is quoted]`. Kanad has PCM at HF level
only (`builder/quantum_system.py:167`); a DFT-level PCM ΔG_solv is a required upgrade.

**Brutal note.** Absolute potentials are not the discriminator — *relative* potentials within a
congeneric series cancel most of the systematic error and land ~0.05–0.1 V. **Sell ranking within a
series, never an absolute number.** The real failure mode of an additive is the SEI film it forms,
which is a multi-step interfacial decomposition cascade, not a single HOMO energy. Anyone selling
"HOMO/LUMO screening for electrolytes" is selling a descriptor, not a prediction.

**Verdict: BUILD, narrowly — relative oxidation potentials within a series, plus the first
decomposition step's TS. T3 (+T4 singles).**

---

### T-05 — Solid electrolytes (Li and Na)

**Spec.** σ_RT ≥ **10 mS/cm** (sulfide argyrodite class already at ~9.9 mS/cm for
Li₆₊ₓSiₓSb₁₋ₓS₅I, arXiv 2026-07-22); intrinsic electrochemical window ≥ 0–4 V; critical current
density ≥ 3 mA/cm² against Li metal; interfacial resistance < 10 Ω·cm²; and non-negotiably,
**no H₂S evolution on moist air**.

**Decisive computational quantity.** Li⁺ migration barrier Ea. By **(F1) a factor-2 answer on σ
needs Ea to 17.9 meV; a factor-10 answer needs 59.5 meV.** The best zero-shot uMLIP force RMSE
measured across geometries is **197.3 meV/Å** with 6 meV/atom energy RMSE (arXiv 2026-08-07). NEB
barriers from a uMLIP at that force error are not reliably inside 60 meV — and uMLIPs *systematically
soften* PES curvature (Deng et al., npj Comput. Mater. 2025), which biases barriers **downward**,
i.e. toward false positives, on exactly the migration paths that matter.

**Brutal note.** A fine-tuned, system-specific MLIP (MTP, ACE, NEP) trained on a few thousand DFT
frames *does* reach the required barrier accuracy — the literature above is full of them
(Li₃YCl₆/ACE, ZrO₂–Li₂ZrCl₆/NEP, Ga-LLZO/MTP). But that is a **per-chemistry, 2,000–10,000 DFT-frame
investment**, roughly 5,000–50,000 GPU-hours per system `[UNVERIFIED prefactor]` — not a screen.
**Off-the-shelf uMLIP screening of solid electrolytes does not meet spec. Say so publicly; it is a
differentiating statement.**

**Verdict: DO NOT lead with this.** Revisit only as a fine-tuned-MLIP service on a customer's single
chemistry, paid per system.

---

### T-06 — CO₂ capture sorbents (amine-functionalised solids, DAC and point source)

**Spec.** Working capacity ≥1.5 mmol CO₂/g at 400 ppm and 25 °C; ΔH_ads in the **−60 to −90 kJ/mol**
band (below −60 the capture is weak, below −90 regeneration is unaffordable); regeneration energy
**<2.5 GJ/tCO₂** (a fetched DAC paper reports ~2.5 MJ/kg CO₂ = 2.5 GJ/t for vacuum-moisture-swing,
arXiv 2606.26438, with productivity 0.2–0.6 kg CO₂/kg sorbent/day); ≥10,000 cycles under humid,
oxidising air.

**Decisive computational quantity.** ΔH_ads of CO₂ on the amine (carbamate/carbamic-acid formation)
— to discriminate inside a 30 kJ/mol window you need ~**5 kJ/mol = 1.2 kcal/mol**, which is a T4
cluster-model problem, feasible. *And* the degradation chemistry: urea formation and oxidative
amine loss, both of which are TS-barrier problems — **Kanad's strength, and the thing the field
actually fails on.** No public screening pipeline ranks sorbents by *degradation rate*; they all rank
by capacity.

**Brutal note.** The G1 payer is weak. DAC economics are subsidy-driven; the buyers are venture-funded
and slow. Point-source amine scrubbing has real buyers but is a solvent-and-process business.

**Verdict: BUILD only as the "degradation-barrier" niche — screen sorbents by how fast they die,
not by how much they hold. T4.**

---

### T-07 — Halogen-free flame retardants  *(build, narrowly)*

**Spec.** UL-94 **V-0** at ≤1.6 mm, LOI ≥28%, pHRR reduction ≥40%, at ≤15 wt% loading, **no halogen and no Sb₂O₃**. Fetched reference points: DOPO at 3 wt% → LOI 27.8% (from 21.7% neat) and V-0; PHA/APTES coating → LOI 31.4%, −36% pHRR; disulfide epoxy + 4 wt% DOPO → −43.5% pHRR.
**Decisive quantity.** P–O and P–C bond dissociation energies plus the gas-phase PO•/H•/OH• scavenging path and condensed-phase char barriers. ±2 kcal/mol on a BDE is routine T3/T4.
**Brutal note.** The *measurable* is a flame test on a 1.6 mm bar. The map from BDE to UL-94 rating runs through dripping, char morphology and melt rheology and is **not a computable function**. You can rank chemistries; you cannot predict the rating. Cone calorimeter: US$60–120k capital or ~US$300–800/sample at a contract lab `[UNVERIFIED]`.
**Verdict: a ranking service for an Indian polymer compounder. T3. Never call it discovery.**

### T-08 — Green solvent substitution (ICH Q3C Class 1 / Class 2)  *(cash, not capability)*

**Spec.** Displace an ICH Q3C Class 1 solvent (benzene, CCl₄, 1,2-dichloroethane, 1,1-dichloroethene, 1,1,1-trichloroethane — ppm-limited, effectively prohibited) or a Class 2 (DCM, DMF, NMP, MeCN, THF, toluene — each with a PDE in mg/day) while holding yield ±5%, purity and crystallisation behaviour. `[The ppm and PDE tables could not be fetched — the ICH Q3C(R9) PDF and both EMA pages failed this session. Retrieve before quoting numbers.]`
**Buyer.** Indian pharma/specialty: **US$250bn** industry (2024, IBEF), **US$67bn** specialty segment (2025), FY2026 chemicals exports **US$20.54bn**. NMP and DMF are REACH-restricted. Engagement that fits the budget: **₹10–50 lakh** inside a ₹40 cr R&D line (`industry/india-sector.md`).
**Decisive quantity.** Activity coefficient / solubility (COSMO-RS class) — **not wavefunctions. Kanad contributes nothing.**
**Verdict: high commercial fit, low technical fit. Take it as pipeline-funding consulting on open COSMO-RS tooling; never book it as a Kanad capability.**

### T-09 — Vitrimers / recyclable thermosets  *(skip)*

Spec: bond-exchange Ea **60–120 kJ/mol**, Tv above service and below processing, τ* <10 min at process T, ≥5 reprocessing cycles at >90% retention. The exchange TS barrier is a clean T3 problem (±2–4 kJ/mol) — **but the fetched literature is unanimous that the barrier is not the controlling variable**: a large negative activation entropy dominates (arXiv 2025-08), reaction/diffusion competition drives an Arrhenius→super-Arrhenius crossover (2025-09), and sticker microphase separation sets relaxation (2025-06). **The decisive quantity is entropic and mesoscale. A wavefunction number does not move the spec.**

### T-10 — Thermoelectrics (zT)  *(skip)*

Spec: zT ≥2 at use temperature from earth-abundant, non-Te, non-Pb elements; module efficiency >10%. `zT = S²σT/(κ_e+κ_L)`. The **κ_L half is solved**: best Matbench uMLIPs reach **κ_SRME = 0.093** (~9.3% error). The **electronic half is not**: S and σ need electron–phonon-limited transport, and constant-relaxation-time BTE errs 2–5× on σ `[UNVERIFIED magnitude]`. The published gap between a DFT zT of 2.4 (K₂SnGeI₆, 1000 K) and a measured module zT of ~0.3 (Fe₂VAl Heusler) is an order of magnitude, and it lives entirely on the side computation cannot resolve.

### T-11 — OER/HER electrocatalysts, Ir thrifting  *(skip — the clearest method failure on the list)*

DOE targets, verbatim: PGM loading **3.0 → 0.5 mg/cm² by 2026 → 0.125 ultimate** (0.8 → 0.1 → 0.03 g/kW); performance **2.0 A/cm² @1.9 V → 3.0 @1.8 → 3.0 @1.6**; efficiency **51 → 48 → 43 kWh/kg H₂** (65 → 69 → 77% LHV); stack capex **$450 → $100 → $50/kW**; H₂ cost **>$3 → $2.00 → $1.00/kg**. A 6× PGM reduction by 2026 with a named buyer is a genuine materials mandate.
**But** the decisive quantity is the CHE overpotential `η = max(ΔG_i)/e − 1.23 V`, and ranking two catalysts 50 mV apart needs **1.15 kcal/mol per electron**. GGA adsorption energies carry systematic errors of **0.2–0.3 V (4.6–6.9 kcal/mol)** `[UNVERIFIED magnitude]`, the CHE ignores electrolyte, field and barrier, and scaling relations mean every descriptor screen reproduces the same volcano the field has had since 2004. The ML error floor confirms it: **0.26 eV (N₂), 0.39 eV (N₂H), 0.17 eV (NH₃)** adsorption MAEs (arXiv 2026-07-20). **The method is 4–6× away from the spec.**

### T-12 / T-13 / T-14 / T-15 / T-16 — assessed and rejected, with the killing number

| # | Target | Spec | Killing number | Verdict |
|---|---|---|---|---|
| T-12 | CO₂ reduction electrocatalysts | FE ≥90% to one product at ≥200 mA/cm², EE ≥40%, 1,000 h | Best fetched: 92% FE to CO at 558 mA/cm², 3.2 V, 39% EE (arXiv 2025-11-19). Cu–Pd C2 selectivity turns on CO surface coverage and local pH, which no single-site DFT descriptor captures; same 0.2–0.3 V CHE error as T-11 | **SKIP** |
| T-13 | Electrochemical ammonia (eNRR) | rate, FE, energy/NH₃ | Dissociative electrochemical route floors at **~9.12 eV per NH₃** via Li electrodeposition (arXiv 2025-07-18). "100% theoretical FE" SAC claims (Re@Sb, Tc@Sb) are computed, and the field's measured FEs have repeatedly proven to be N-contamination artifacts | **SKIP, hard** |
| T-14 | EUV photoresists | ≤20 mJ/cm² at 16 nm HP, LWR ≤2 nm, stochastic defects <~1e-4/cm² | The RLS trilemma is set by **photon shot noise**, not by an energy. One useful wavefunction datum exists (tin-oxo cage: ~60% of Sn–C bonds cleave on exposure, arXiv 2020-03-24). Market is real — semiconductor materials **US$73.2bn** in 2025 (+6.8%, SEMI MMDS May 2026), photoresist ~$5.4bn `[market-research estimate]`, Entegris FY2025 **US$3,196.6M** (SEC XBRL) — but the moat is 2–10 yr qualification and ppt impurity control, not the molecule | **SKIP** |
| T-15 | API polymorph / solid form | rank the experimental form with a **1–2 kJ/mol** margin | **FastCSP: ~8,400 CPU-h per molecule, accuracy "within 9 kJ/mol", 74 polymorphs recovered** (arXiv 2025-08). 9 kJ/mol is **4.5× looser** than the spec. Lavo-NN matching all 110 Z'=1 polymorphs is structure *matching*, an easier task than landscape *ranking* | **SKIP (4.5× gap)** |
| T-16 | Rare-earth separation ligands | β(Nd/Pr) or β(Dy/Tb) > 2, ideally >5 | By **(F4)** β=2 is **ΔΔG = 0.41 kcal/mol** between two Ln differing by 0.02 Å in ionic radius, in water, with scalar-relativistic + SOC effects, 4f near-degeneracy and explicit second-sphere solvation — **~1/4 of chemical accuracy on an f-element in solution.** India's ₹7,280 cr rare-earth-magnet scheme makes the policy pull real; the tolerance makes the physics impossible | **SKIP, hardest on the list** |

### Also assessed and rejected in one line each

| Target | Spec | Why rejected |
|---|---|---|
| Low-k ILD (k<2.5) / high-k (EOT) | k to ±0.1 | DFPT gives ε to ~10% and the failure mode is *mechanical* (modulus >6 GPa) and plasma-damage, not dielectric |
| Thermal interface materials | κ >5 W/mK, R_th <0.05 cm²K/W | Decisive quantity is contact resistance and filler percolation — mesoscale, not quantum |
| CMP slurries | removal-rate selectivity, ppt metals | Moat is particle-size distribution and purity control; Entegris/Fujimi own it |
| Wide-bandgap semis (SiC/GaN) | defect density /cm² | 2024 SiC revenue fell 9% on volume growth (prices −30%) — a commoditising market |
| Methane activation | selective CH₃OH, >10% conversion | 60-year-old unsolved selectivity problem; ΔG‡ tolerance far beyond DFT |
| Cathode capacity/voltage | >220 mAh/g, >4.3 V | DFT voltage errors 0.2–0.4 V; degradation is interfacial |

---

## 4. The accuracy-vs-spec ledger (the single most useful table here)

| # | Target | Decisive quantity | Spec tolerance → energy | Best achievable today | Gap |
|---|---|---|---|---|---|
| 01 | Refrigerant GWP class | ΔG‡(OH+RH), IR band strengths | GWP 150 vs 700 = 4.7× in τ ≈ **1.5 kcal/mol** | T3+T4: ~1–2 kcal/mol | **PASS** |
| 02 | PFAS defluorination route | ΔG‡ of C–F cleavage in radical anion | rank-order only, ~**2 kcal/mol** | T5 (CASSCF/NEVPT2/SQD) | **PASS** |
| 03 | MOST absorption onset | vertical S0→S1 | 400 nm boundary ≈ **0.15 eV = 3.5 kcal/mol** | SA-CASSCF/NEVPT2: 0.1–0.2 eV | **PASS** |
| 04 | Electrolyte E_ox (relative) | ΔG(cation)−ΔG(neutral) in PCM | 0.1 V = **2.31 kcal/mol** | T3+PCM, series-relative: ~0.1 V | **MARGINAL PASS** |
| 06 | Sorbent ΔH_ads | CO₂–amine binding | 30 kJ/mol window / 5 = **1.2 kcal/mol** | T4 cluster: ~1 kcal/mol | **PASS** |
| 07 | FR bond dissociation | P–O, P–C BDE | rank-order, **2 kcal/mol** | T3/T4: 1–2 kcal/mol | **PASS (ranking only)** |
| 05 | Solid-electrolyte σ | Li⁺ migration Ea | factor-10 = **59.5 meV** | uMLIP zero-shot force RMSE 197 meV/Å, softened PES | **FAIL (zero-shot)** |
| 10 | zT | S, σ, κ_L | ~15% on zT | κ_L to 9.3% ✔ but σ to 2–5× ✘ | **FAIL (electronic half)** |
| 11/12 | OER/CO2RR overpotential | adsorption ΔG | 50 mV = **1.15 kcal/mol** | GGA systematic 0.2–0.3 V; ML 0.17–0.39 eV | **FAIL (4–6×)** |
| 15 | Polymorph ranking | lattice energy | **1–2 kJ/mol** | FastCSP 9 kJ/mol @ 8.4k CPU-h | **FAIL (4.5×)** |
| 16 | Ln separation factor | ΔΔG(Nd/Pr) | β=2 = **0.41 kcal/mol** | no method | **FAIL (hard)** |

---

## 5. Ranked shortlist

Score = **V** (value, 0–5: log-scaled addressable spend × existence of a named payer)
× **T** (tractability, 0–1: from §4)
× **C** (validation cheapness, 0–1: 1.0 if a free public reference set exists, 0.5 if <US$5k/sample,
0.2 if capital equipment needed, 0.05 if pilot plant)
× **F** (forcing multiplier, 1.0–1.5: 1.5 if a dated legal deadline exists).

| Rank | Target | V | T | C | F | **Score** | First 90 days |
|---|---|---|---|---|---|---|---|
| **1** | **Low-GWP working fluids (T-01)** | 4.5 | 0.85 | **1.0** | **1.5** | **5.74** | Fix the bimolecular standard-state bug; reproduce measured k_OH and RE for 40 known halocarbons from public tables; publish the parity plot |
| **2** | **PFAS destruction mechanism (T-02)** | 4.5 | 0.7 | 0.5 | **1.5** | **2.36** | CASSCF/NEVPT2 on the PFOA radical-anion C–F cleavage; compare against the published hydrated-electron kinetics |
| **3** | **MOST / Dewar photoswitch (T-03)** | 2.0 | 0.8 | 1.0 | 1.0 | **1.60** | SA-CASSCF/NEVPT2 substituent scan to push the onset past 400 nm while holding ΔG‡ ≥ 30 kcal/mol |
| **4** | **CO₂-sorbent degradation barriers (T-06)** | 3.0 | 0.7 | 0.5 | 1.0 | **1.05** | Urea-formation and oxidative-degradation TS for 10 amine motifs; rank by lifetime not capacity |
| **5** | **Electrolyte additive ranking (T-04)** | 4.0 | 0.5 | 0.5 | 1.0 | **1.00** | DFT-level PCM; blind-rank a published congeneric series before claiming anything |
| **6** | **Halogen-free FR ranking (T-07)** | 3.0 | 0.6 | 0.5 | 1.0 | **0.90** | BDE ladder for DOPO analogues; sell to an Indian compounder as a ranking, not a rating |
| 7 | Green-solvent substitution (T-08) | 4.0 | 0.2 | 1.0 | 1.0 | 0.80 | Cash-generating consulting only; not a Kanad claim |
| — | Solid electrolytes (T-05) | 4.0 | 0.25 | 0.2 | 1.0 | 0.20 | Only as a paid per-chemistry fine-tuned-MLIP service |
| — | OER/CO2RR/eNRR, EUV, polymorph, Ln separation, zT, TIM, low-k | — | ≤0.25 | — | — | <0.2 | **Refuse** |

**The recommendation in one sentence.** Build the **atmospheric-fate calculator**: given a candidate
working fluid, return radiative efficiency, OH lifetime, GWP_100 with an honest error bar, a
pass/fail against each dated EPA/EU threshold, a TFA-formation flag, and a PFAS-substructure verdict.
It is the only target on this list where the spec is legally mandated with dates, the decisive
quantity is exactly the physics already in the repository, the descriptor-ML incumbent is
demonstrably inadequate (RMSE 481.9 on GWP_100), and **the entire validation set is free and
public** — meaning a team with no wet lab can establish credibility in one paper.

---

## 6. Compute and cost model for target #1

Per candidate, ≤12 heavy atoms:

```
conformer search (GFN2-xTB, ~50-200 conformers)              ~0.2 CPU-h
wB97X-D/def2-TZVPP opt + ANALYTIC Hessian x 3 stationary pts ~3   CPU-h   [prefactor UNVERIFIED]
DLPNO-CCSD(T)/CBS single points x 3                          ~2   CPU-h
IRC + Eyring + Wigner + IR intensities (reuse the Hessian)   ~1   CPU-h
------------------------------------------------------------------------
TOTAL                                                        ~6-8 CPU-h/candidate
```

Throughput on one 32-core workstation: `32 cores x 720 h/month = 23,040 core-h/month`
→ **~2,900–3,800 candidates/month**. At a spot cloud rate of ~US$0.02/core-hour `[UNVERIFIED]`,
8 core-h = **US$0.16/candidate**; a 10,000-molecule campaign is **~US$1,600 (₹1.41 lakh)**.

Contrast with the trap: if the Hessian were built from FD gradients of a correlated energy,
`36·N_at² = 36 × 144 = 5,184` single points per Hessian — a ~700× cost multiplier that turns a
US$0.16 candidate into a US$110 candidate. **The scale must forbid numerical Hessians at screening
tier.**

GPU relevance: this workload is CPU-bound small-molecule DFT, so the MI300X edge does **not** apply
to target #1. AMD-GPU capability pays off in T5 (rocm-planck's GPU selected-CI) for target #2 and in
MLIP fine-tuning for the T-05 service line — not in the flagship. `[MI300X FP64 spec not fetched this
session — the vendor page timed out; do not quote TFLOP/s numbers until re-verified.]`

---

## 7. Sources

- US EPA, *HFC Restrictions by Sector* (AIM Act Technology Transitions sector tables) — https://www.epa.gov/climate-hfcs-reduction/sector-tables
- US EPA, *Technology Transitions Program* — https://www.epa.gov/climate-hfcs-reduction/technology-transitions
- EU Regulation (EU) 2024/573 on fluorinated greenhouse gases — https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32024R0573
- US DOE EERE, *Technical Targets for Proton Exchange Membrane Electrolysis* — https://www.energy.gov/eere/fuelcells/technical-targets-proton-exchange-membrane-electrolysis
- US DOE, *Batteries* (VTO targets: <$100/kWh → $80/kWh, 300 mi, 15 min) — https://www.energy.gov/eere/vehicles/batteries
- Matbench Discovery leaderboard, retrieved 2026-09-11 (DAF 6.07, F1 0.929, κ_SRME 0.093) — https://matbench-discovery.materialsproject.org/
- SEC EDGAR XBRL, Entegris Inc. CIK 0001101302, FY2023–FY2025 revenue — https://data.sec.gov/api/xbrl/companyconcept/CIK0001101302/us-gaap/RevenueFromContractWithCustomerExcludingAssessedTax.json
- SEC EDGAR, Entegris 10-K filing index (FY2025 filed 2026-02-11, accession 0001101302-26-000012) — https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=ENTG&type=10-K
- arXiv API, 18 distinct queries run 2026-09-11 (solid electrolytes, MOST, thermoelectrics, CO₂RR, PFAS, vitrimers, EUV resist, eNRR, FEP, GMTKN55, MLIP transferability, SSB interfaces, flame retardants, CSP, CC on TM, refrigerant GWP, dielectrics, Ln ligands) — http://export.arxiv.org/api/query
- *Deep Learning for GWP Prediction: A Framework Using PCA, Quantile Transformation, and Ensemble Modeling*, arXiv 2024-11-28 (RMSE 481.9, R² 0.918 on GWP_100)
- *Asymmetric Planar-to-Dewar Isomerisation in BN-Doped Naphthalene*, arXiv 2026-05-12 (XMS-CASPT2 + NEB)
- *Sample-based quantum diagonalization approach for open-shell transition-metal complexes*, arXiv 2026-07-17 (≤9 mHa vs CC/HCI, to 50 qubits)
- *Evaluating Multiconfigurational Trials for ph-AFQMC on 3d Transition Metal Complexes*, arXiv 2025-10-10 (<2 kcal/mol, 22 complexes)
- *Cross-Geometry Transferability Assessment of Universal MLIPs*, arXiv 2026-08-07 (force RMSE 197.3 meV/Å, energy RMSE 6 meV/atom, 26 models on ZrO₂)
- *FastCSP*, arXiv 2025-08 (~8.4k CPU-h/molecule, within 9 kJ/mol, 74 polymorphs recovered)
- *Fundamental Limits of Dissociative Electrochemical Ammonia Synthesis*, arXiv 2025-07-18 (~9.12 eV/NH₃)
- *Going Beyond the d-band Center*, arXiv 2026-07-20 (adsorption ML errors 0.17–0.39 eV)
- Deng et al., *Systematic softening in universal machine learning interatomic potentials*, npj Comput. Mater. (2025), DOI 10.1038/s41524-025-01535-3 `[paywall redirect; cited from prior dossier]`
- SEMI, *Global Semiconductor Materials Market Revenue Reaches Record $73.2 Billion in 2025* — https://www.semi.org/en/semi-press-release/global-semiconductor-materials-market-revenue-reaches-record-73.2-billion-dollars-in-2025-semi-reports
- Chemours FY2025 results — https://investors.chemours.com/news-releases/news-release-details/chemours-company-reports-fourth-quarter-and-full-year-2025
- ECHA, *Perfluoroalkyl chemicals (PFAS)* hot topic `[HTTP 403 this session; RAC 2 Mar 2026 opinion cited from ../industry/regulatory.md]` — https://echa.europa.eu/hot-topics/perfluoroalkyl-chemicals-pfas
- EPA TSCA §8(a)(7) PFAS reporting — https://www.epa.gov/assessing-and-managing-chemicals-under-tsca/tsca-section-8a7-reporting-and-recordkeeping
- ICH Q3C(R9) residual solvents `[PDF and EMA page both failed this session — ppm/PDE tables NOT verified]` — https://www.ema.europa.eu/en/ich-q3c-r8-residual-solvents-scientific-guideline
- Prior DeepRealm dossiers: `../industry/materials-sector.md`, `../industry/chem-majors.md`, `../industry/india-sector.md`, `../industry/regulatory.md`, `../synthesis/03-strategic-position.md`
- Kanad source read in-session: `/home/mk/deeprealm/kanad-framework/reactions/kinetics.py`, `analysis/raman_calculator.py`, `builder/quantum_system.py`, `reactions/_irc.py`

### Explicitly [UNVERIFIED] in this document
CPU-hour prefactors for the T3 cost model; cloud spot core-hour price; MI300X FP64 throughput;
DFT+PCM redox MAE of 0.2–0.3 V; GGA adsorption-energy systematic error of 0.2–0.3 V; cone-calorimeter
and smog-chamber service costs; per-system MLIP fine-tuning GPU-hour cost; photoresist market size;
ICH Q3C numeric limits; the PFAS-destruction cost threshold of US$1/kg.
