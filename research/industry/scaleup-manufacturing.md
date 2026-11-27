# LAB → PILOT → PLANT

### What it actually takes to make a discovery real at scale
*Research dossier for DeepRealm Labs — prepared 2026-09-10. Currency note: INR→USD converted at ≈₹95/USD (approximate mid-2026; Wikipedia-sourced conversions quoted below imply ≈₹97/USD — treat all USD conversions as ±5%).*

---

## 0. Bottom line

A simulation produces a **structure**. A plant consumes a **process**. The distance between the two is not a chemistry problem, it is a *physics-of-scale plus documents-plus-liability* problem, and it is where 90% of the money and 100% of the calendar time go. The discovery route is almost never the manufacturing route because the two are optimised against orthogonal objectives: the med chemist optimises **time-to-first-milligram and analogue diversity**; the process chemist optimises **cost of goods, volume efficiency (L/kg), safety margin, and the number of times a human has to open a vessel**.

The single most under-served layer in the entire AI-for-chemistry stack is **manufacturability**: given a candidate structure, produce a scored, sourced, costed, safety-annotated, plant-fitted process package. Everyone is competing on step (1) — find the molecule. Almost nobody sells step (2). That is DeepRealm's opening.

---

## 1. The scale ladder

Wikipedia's pilot-plant article gives the canonical pharma batch bands: bench ≤1–20 kg, pilot 20–100 kg, demonstration = full commercial feed rates over extended periods. For continuous/petro processes the bands are catalyst-volume based: bench <1,000 mL, pilot 1–100 L, demo 100–1,000 L. In practice the industry works to a finer ladder:

| Stage | Batch size | Typical vessels | Who runs it | Calendar | Purpose |
|---|---|---|---|---|---|
| **Discovery / med chem** | 1 mg – 5 g | Round-bottom flasks 10 mL–2 L, microwave, parallel blocks | Medicinal chemist | Days | Get the compound at all |
| **Process route scouting** | 1 – 20 g | 100 mL–2 L jacketed glass, Mettler EasyMax/OptiMax, Radleys | Process chemist (1–3 FTE) | 2–6 months | Find a route that *could* be run |
| **Scale-up lab / development** | 20 – 200 g | 1–20 L jacketed glass + circulator, RC1 calorimeter | Process chemist + analytical | 3–9 months | Define CPPs, PARs, safety data |
| **Kilo lab** | 0.5 – 20 kg | 20–100 L glass / Hastelloy C276 / SS316L, ANFD or Nutsche, tray/vacuum oven; often cGMP | Kilo-lab team (4–10) | 4–8 wk/campaign | Tox batches, first GMP material |
| **Pilot plant** | 10 – 500 kg | 100–2,000 L glass-lined steel (GLS), centrifuge or ANFD, filter dryer, thin-film evaporator | Pilot plant crew + process engineer (10–30) | 6–12 wk/campaign | Clinical supply, engineering data for the plant |
| **Demonstration** | 0.5 – 5 t | 2,000–6,000 L, near-commercial train | Manufacturing + tech transfer | 3–9 months | Prove the commercial train; often the PPQ batches |
| **Commercial** | 1 t – 100 kt | 4,000–25,000 L GLS/SS reactors in a multipurpose block, or a dedicated continuous train | Operations, 24/7 shifts | Forever | Make money |

**Scale factor between rungs is 5–20×.** Anything above ~30× in one jump is where the industry has its accidents.

---

## 2. Process chemistry — why the discovery route dies

### 2.1 Route selection and route scouting

Route scouting is a deliberate, funded exercise (typically 2–6 months, 1–3 FTE) that enumerates 5–30 candidate routes, filters them, and takes 2–4 into the lab. Filters, in roughly the order applied:

1. **Convergence.** A linear 8-step route with 85% per step gives 27% overall; a convergent route that joins two 4-step arms gives ~52% on the same step yields. Convergence is worth more than any individual yield improvement.
2. **Longest linear sequence (LLS).** The metric process chemists actually optimise. LLS ≤5 is good for an API; LLS ≥8 usually kills the economics.
3. **Regulatory Starting Material (RSM) position.** ICH Q11 governs where the GMP boundary sits. Every step *before* the RSM can be bought from a low-cost supplier; every step *after* must be GMP, documented, inspected. Moving the RSM one step later can halve COGS — and agencies push back hard, so the justification is a negotiated document, not a calculation.
4. **Reagent/catalyst availability at scale.** n-BuLi at 100 kg is routine; a specific Buchwald ligand at 100 kg may not exist and may cost more than the product.
5. **Safety class.** Any step with a Stoessel criticality class 4/5 (see §5) needs a redesign or an engineered control.
6. **Freedom to operate.** Routes, intermediates, catalysts and even polymorphs are patented separately from the compound.
7. **Volume efficiency (L/kg).** The single largest lever on plant cost. A step run at 10 L/kg makes 400 kg in a 4,000 L reactor; the same step at 60 L/kg makes 67 kg. Same reactor, same cycle time, 6× the cost.
8. **Chromatography.** Any route requiring preparative chromatography above ~10 kg is a red flag; SMB is possible but capital-heavy.

### 2.2 Green/efficiency metrics — the actual definitions

| Metric | Formula | Typical pharma value |
|---|---|---|
| **Atom economy** (Trost 1991) | MW(desired product) / Σ MW(all reactants) × 100% | 20–60% for multistep API steps |
| **Yield** | actual / theoretical | 70–95% per step in a developed process |
| **Reaction mass efficiency (RME)** | mass product / mass of all reactants × 100% | combines the two above |
| **E-factor** (Sheldon) | mass total waste / mass product | **Pharma 25–100**; fine chem 5–50; bulk chem <1–5; oil refining ~0.1 |
| **PMI (Process Mass Intensity)** — ACS GCI Pharmaceutical Roundtable's preferred metric | total mass in (incl. water & solvent) / mass API | **Median ~120 kg/kg for a launched API; best-in-class <50; early clinical routes routinely 300–2,000** [figures widely quoted in ACS GCI PR benchmarking; not re-verified in this session] |
| **EcoScale** (2006) | 100 minus penalties for cost/safety/conditions | 0–100 |

E-factor and PMI are near-inverses: PMI ≈ E-factor + 1 when water is counted. **Solvent is typically 56–80% of the mass in an API process**, which is why solvent selection and recovery dominate green metrics and, separately, dominate operating cost.

### 2.3 Solvent selection guides

Two guides matter and both are free:

- **ACS GCI Pharmaceutical Roundtable Solvent Selection Guide** (acs.org/greenchemistry) — member-company consensus rankings.
- **CHEM21 selection guide of classical and less classical solvents** — Prat, Wells, Hayler, Sneddon, McElroy, Abou-Shehada, Dunn, *Green Chem.* **2016**, 18, 288. Scores each solvent 1–10 on **S**afety (flash point, autoignition, peroxide/static risk), **H**ealth (H-statements, OEL) and **E**nvironment (boiling point/ease of recovery, VOC, aquatic tox, persistence), then bins into **Recommended / Problematic / Hazardous / Highly Hazardous**.

Indicative placements (verify against Prat et al. 2016 before use — the RSC page 403'd in this session, so these are from memory and are **[UNVERIFIED]**): *Recommended* — water, EtOH, i-PrOH, n-BuOH, EtOAc, i-PrOAc, n-BuOAc, anisole, sulfolane. *Problematic* — MeOH, acetone, MEK, MIBK, toluene, xylenes, heptane, MeCN, THF, 2-MeTHF, DMSO, AcOH, Ac₂O, cyclohexane. *Hazardous* — DCM, DMF, DMAc, NMP, dioxane, DME, pyridine, MTBE, hexane. *Highly hazardous* — benzene, CCl₄, chloroform, 1,2-DCE, CS₂, nitromethane, diethyl ether, HMPA.

Layered on top is **ICH Q3C(R8)** residual-solvent limits, which are regulatory, not advisory: Class 1 solvents to be avoided (benzene 2 ppm, CCl₄ 4 ppm, 1,2-dichloroethane 5 ppm), Class 2 limited (DCM 600 ppm, MeOH 3000 ppm, MeCN 410 ppm, THF 720 ppm, toluene 890 ppm, DMF 880 ppm, NMP 530 ppm), Class 3 ≤5000 ppm (acetone, EtOAc, EtOH, IPA, heptane, MTBE). *[ppm values approximate — verify against current ICH Q3C revision.]*

### 2.4 Cost of goods build-up

For an API or fine chemical, COGS decomposes as:

```
COGS/kg =  Σ(raw material kg/kg × $/kg)                    ← often 25–50%
         + solvents net of recovery (recovery 60–90%)       ← 5–20%
         + catalyst / precious metal (Pd, Rh, Ru, Ir)       ← 0–30%, recovery critical
         + waste disposal ($/kg by stream & halogen content)← 3–15%
         + CONVERSION COST = reactor-days × $/reactor-day   ← 20–50%  ← usually the biggest single line
         + QC/analytical release
         + QA / regulatory / stability overhead
         + yield loss (divide everything by overall yield)
```

The dominant term is almost always **conversion cost**, which is `(number of steps) × (cycle time per step) / (batch size)`. Batch size is set by volume efficiency. Therefore: **L/kg and cycle time, not reagent price, decide whether a route is commercial.** Order-of-magnitude occupancy rates **[UNVERIFIED — these are industry rules of thumb, not sourced figures]**: Western multipurpose cGMP train ~$8,000–20,000 per reactor-day; Indian/Chinese equivalent 30–50% of that; HPAPI (OEB4–5) containment suites 3–10× a standard train.

---

## 3. Scale-down effects — the physics that breaks the recipe

This is the part a language model will get wrong unless it is explicitly modelled.

**Heat transfer.** Heat generation scales with volume (r³); heat removal scales with jacket area (r²). Specific cooling capacity therefore falls as 1/L. A 1 L lab flask has ~30–50 m² of heat-transfer area per m³; a 6,000 L reactor has ~1–2 m²/m³ — a **20–40× loss**. Consequences:
- A 30-minute addition in the lab becomes a 4–8 hour dose-controlled addition in plant, which means the reagent sits in the mass longer, which changes the impurity profile.
- Reflux is a *safety device* at scale (latent heat is the last line of cooling) and its capacity must be calculated.
- Wikipedia's thermal-runaway article records the 2007 T2 Laboratories case: a 2,400-gallon reactor run "charge all and mix" — safe in the lab — exploded during metalation, killing four and throwing reactor parts 400 ft.

**Mixing.** You cannot simultaneously hold constant power-per-volume (P/V), constant impeller tip speed, and constant Reynolds number on scale-up. Pick one:
- constant P/V → tip speed rises → shear damage, crystal attrition
- constant tip speed → P/V falls ~by the scale ratio → blend time rises, mass-transfer-limited steps stall
Blend time in a 6,000 L vessel is typically 30–120 s vs <2 s in a flask. Any reaction where selectivity depends on local concentration (Grignard additions, diazotisations, fast acylations, pH-sensitive hydrolyses) will give a different impurity profile at scale. This is a *mixing-sensitive* step and must be flagged.

**Mass transfer.** kLa for gas–liquid (hydrogenation, oxidation, carbonylation) falls sharply on scale-up. A hydrogenation that is kinetically controlled at 1 L becomes mass-transfer controlled at 2,000 L, which typically means lower selectivity, over-reduction, or catalyst deactivation.

**Hold times.** A plant has overnight holds, weekend holds, and queue time in front of the filter that a lab never has. Solution stability of every intermediate stream must be demonstrated (typically 24–72 h at process temperature).

**Filtration and drying — the most common scale-up failure.** A 5-minute lab filtration becomes an 18-hour filtration on an agitated Nutsche filter dryer (ANFD) if the crystal size distribution shifts fine or the habit goes needle-like. Cake resistance is not predictable from first principles. Drying introduces agglomeration, attrition, desolvation of solvates, and **polymorph conversion in the dryer** — a documented cause of recalls.

**Distillation and solvent swaps.** A rotovap is not a plant. Jacket ΔT limits, foaming, thermal degradation during long strip-downs, and residual-solvent specs all bite.

---

## 4. Crystallisation and polymorph control

The isolation step controls purity, form, particle size, filterability, drying behaviour, bioavailability and often the patent. Elements of a real crystallisation design:

- **Solubility curve** in the chosen solvent/antisolvent system across the operating temperature range.
- **Metastable zone width (MSZW)** — the supersaturation band where crystals will grow but will not spontaneously nucleate. Seeding *must* happen inside it. Measured by FBRM/turbidity, not calculable.
- **Seeding**: form of seed, wt% loading (typically 0.5–5%), seed temperature, whether seed is milled.
- **Supersaturation control** — cooling profile is usually cubic (slow at first, fast at the end), or antisolvent addition is profiled; the goal is growth-dominated, not nucleation-dominated, crystallisation. Per Wikipedia: high nucleation gives many small crystals, favouring growth gives fewer, larger ones — and "large crystals with uniform size are important for washing, filtering, transportation and storage".
- **Mode**: cooling, evaporative, antisolvent, reactive (pH swing / salt formation), or a combination.
- **Polymorph screen** — typically 200–1,000 experiments across solvents, cooling rates, antisolvents, slurries, and grinding, run by a specialist (Solid Form Solutions, Crystallics, CRO polymorph groups). Outputs: form map, thermodynamic stability ranking, XRPD reference patterns, solvate/hydrate map, phase diagram vs water activity.
- **Form-control statement** in the batch record: "if the slurry is held below X °C for more than Y h, Form II may appear."

Different polymorphs of the same compound have different dissolution rate, melting point, shape — hence different clinical performance. Ritonavir's 1998 Form II appearance is the canonical industrial disaster.

**Crystal structure prediction (CSP)** has improved substantially but is not a substitute for the screen; it is useful for *how many forms should I expect to find* and for late-appearing-form risk, not for a filing.

---

## 5. Process safety — the calorimetry package

Nothing scales past ~5 kg in a competent organisation without this.

**Reaction calorimetry (RC1 / RC1mx, Mettler Toledo)** — heat-flow or heat-balance calorimetry in a 0.25–2 L jacketed reactor, run under the intended process profile. It produces:
- ΔH_r, total heat of reaction (kJ/mol and, critically, **kJ/kg of reaction mass**)
- q(t), instantaneous heat release rate (W) → required cooling duty vs available jacket duty
- **Accumulation** of unreacted reagent as a function of time (is the addition dose-controlled or is it piling up?)
- **ΔT_ad** = Q / (m·c_p), the adiabatic temperature rise if cooling fails
- **MTSR** — Maximum Temperature of the Synthesis Reaction = T_process + (accumulation × ΔT_ad)
- U and UA (overall heat-transfer coefficient), specific heat c_p, viscosity proxy
- Gas evolution rate (mol/mol, peak L/min) → relief and vent-line sizing

**Thermal stability screening** — DSC on every isolated solid and every reaction mass (onset temperature, exothermic energy), then adiabatic testing (ARC, VSP2, Phi-TEC) on anything with >50–100 J/g near the process window, giving **T_D24** (the temperature at which time-to-maximum-rate under adiabatic conditions = 24 h).

**Stoessel criticality classes 1–5** rank the process by the relative ordering of T_process, **MTT** (max technical temperature — usually boiling point or the vessel's pressure rating), MTSR and T_D24. Class 1–2 are benign; **class 4 and 5 mean a cooling failure reaches decomposition and the process must be redesigned or given an engineered protection layer** (dose control with an interlock, emergency quench/dump tank, sized relief).

**Wider process-safety assessment adds**: dust explosivity of isolated solids (K_st, MIE, MIT, LOM), minimum ignition energy and static/ESD assessment, oxygen limiting concentration for solvent handling, shock/friction sensitivity for energetic functional groups (azides, diazoniums, nitro compounds — oxygen-balance and "rule of six" screens), chemical incompatibility matrix, relief-system sizing by **DIERS** two-phase methodology, and a **Basis of Safety** document naming which layer of protection prevents which scenario.

---

## 6. Batch vs continuous / flow

Flow chemistry's advantages are structural, not fashionable: small reactor volume means high surface-to-volume, so mixing happens in milliseconds-to-seconds and heat is removed essentially instantly. This lets you run above the solvent's normal boiling point under pressure, run genuinely dangerous chemistry (nitration, diazotisation, azide, ozonolysis, organolithium at ambient) with a tiny inventory at risk, generate-and-consume unstable intermediates without isolating them, and automate parameter sweeps far more cheaply than in batch. Scale is achieved by *running longer* or *numbering up*, not by scaling the vessel — so the scale-down effects of §3 largely disappear.

Where it loses: solids handling (the number-one killer — any precipitate plugs a channel), long residence times (>1 h means an impractically large reactor), heterogeneous/multiphase systems, high-viscosity streams, campaign flexibility in a multi-product plant, and the capital/skills to run a plant that has no operator "look in the vessel" step.

**Regulatory position is settled.** ICH **Q13, "Continuous Manufacturing of Drug Substances and Drug Products"**, was finalised by FDA in **March 2023** (Docket FDA-2021-D-1047), covering development, implementation, operation and lifecycle management, including how a "batch" is defined for a continuous process, state of control, residence time distribution, material traceability and diversion of non-conforming material. Approved CM products include Vertex's Orkambi (2015, first), Janssen's Prezista (switched 2016) and Eli Lilly's Verzenio — *[widely reported; not re-verified in this session]*.

Enabling technology is **PAT** (FDA's Process Analytical Technology initiative, part of "Pharmaceutical cGMPs for the 21st Century"): in-line NIR, Raman, FBRM, in-line UV, plus multivariate data analysis and knowledge management, aiming at reduced cycle time, prevention of batch rejection, **real-time release testing**, and continuous processing.

---

## 7. The documents — what is actually in them

### 7.1 Process Flow Diagram (PFD)
Major equipment with tag numbers; numbered process streams; a **stream table** giving for each stream the mass flow, molar flow, composition, temperature, pressure, phase and enthalpy; major control loops only; utility summary; and the overall **mass and energy balance**. The PFD is hierarchically superordinate to the P&ID.

### 7.2 Piping & Instrumentation Diagram (P&ID)
Every mechanical item (pumps, compressors, heat exchangers, tanks, furnaces, reactors) with tag; **every** line with size, material spec, insulation and line number; every valve including manual isolation, control, and check valves; every instrument with an ISA-5.1 tag identifier; sensor inputs and control outputs; interlocks and trip logic references; relief devices with set pressures; drains, vents, sample points, line slopes; equipment nozzles; and continuation references to adjacent sheets. This is the document HAZOP is run against.

### 7.3 Mass and energy balance
Per unit operation and overall: in/out/accumulation for every component, heat duties per step (reaction, heat-up, cool-down, distillation, drying), utility loads (steam, chilled water, brine, hot oil, nitrogen), solvent recovery loops with recovery percentages, vent loads, and every waste stream itemised in kg per batch by category (aqueous, organic, halogenated organic, solid, spent catalyst).

### 7.4 HAZOP
Run against the P&ID after it is essentially frozen. The plant is divided into **nodes**. Standard guidewords — **No/None, More, Less, As well as, Part of, Reverse, Other than** — are applied systematically to parameters (flow, temperature, pressure, level, composition, reaction, time, phase, viscosity). For each credible deviation the team records **cause / consequence / existing safeguards / risk ranking / recommended action / action owner**. Minimum team of five: independent facilitator, scribe, design engineer, operator, maintainer, plus specialists; contractor and client both present. Scale: **a medium chemical plant with ~1,200 equipment items needs roughly 40 HAZOP meetings.** Output is the HAZOP worksheet register plus an action tracker; where risk gaps remain, **LOPA** and **SIL determination** follow. HAZOP sits inside the wider PSM framework (CCPS's four pillars: commit, understand hazards, manage risk, learn from experience) alongside FTA, QRA and What-If.

### 7.5 Batch record
Two documents, per 21 CFR 211.186 and 211.188 *[cited from the regulation; the eCFR page redirected in this session, so not re-verified verbatim]*:

**Master Production Record (211.186)** — product name, strength, dosage form; the complete list of components with names and exact weights/measures; statement of theoretical yield with acceptable percentage limits; description of containers/closures; **complete manufacturing and control instructions**, sampling and testing procedures, specifications, special notations and precautions.

**Batch Production and Control Record (211.188)** — an exact reproduction of the master record, checked for accuracy, plus, for each batch: dates and times of each significant step; identity of major equipment and lines used; specific identification of each component lot with weight/measure actually used; in-process and laboratory control results; statement of **actual yield and percentage of theoretical yield** at appropriate phases; complete labelling control records; sampling performed; **the identity (signature/initials) of the person performing and of the person checking or supervising each significant step**; and full investigation of any unexplained discrepancy or failure to meet specification. In practice a commercial API batch record runs 60–300 pages, and is increasingly an **electronic batch record (EBR)** in an MES with ALCOA+ data-integrity and 21 CFR Part 11 audit trails.

### 7.6 Technology transfer package
From sending unit to receiving unit (WHO TRS 961 Annex 7 is the reference framework). Contents: development report with route history and rationale; process description and draft batch record; batch formula and mass balance with L/kg and solvent usage per kg; equipment train specification and an **equipment equivalence assessment** (sending vs receiving); list of CPPs with **proven acceptable ranges** and the DoE data behind them; full analytical package (methods, validation reports, system suitability, reference and impurity standards, method transfer protocol); specifications for RSM, intermediates and API; impurity fate-and-purge study; safety data package (§5); cleaning validation limits and methods; stability data and protocol; container/closure; RSM justification (ICH Q11); risk assessment (usually FMEA); training plan; sampling plan; and acceptance criteria for engineering/demonstration batches.

### 7.7 Quality Target Product Profile (QTPP) — ICH Q8(R2)
"A prospective summary of the quality characteristics of a drug product that ideally will be achieved to ensure the desired quality, taking into account safety and efficacy." Typical elements: **dosage form and strength; route of administration; dosage regimen / delivery system; container closure system; therapeutic moiety release or delivery and attributes affecting pharmacokinetics (dissolution, aerodynamic performance); and drug product quality criteria appropriate for the intended marketed product (sterility, purity, stability, drug release).** From the QTPP flow the **CQAs** (properties that must be within limits), then the **CPPs**, the **design space** (the demonstrated multidimensional combination of input variables and process parameters providing assurance of quality) and the **control strategy**.

### 7.8 CMC / Module 3 (CTD)
For the drug substance, **3.2.S**: S.1 general information (nomenclature, structure, general properties); S.2 manufacture — S.2.1 manufacturer(s) and sites, S.2.2 **description of manufacturing process and process controls** (flow diagram, batch formula, step-by-step narrative, operating ranges), S.2.3 control of materials, S.2.4 controls of critical steps and intermediates, S.2.5 process validation/evaluation, S.2.6 manufacturing process development; S.3 characterisation (structure elucidation, impurity discussion); S.4 control of drug substance (specification, analytical procedures, validation, batch analyses, justification of specification); S.5 reference standards; S.6 container closure; S.7 stability. **3.2.P** mirrors this for the drug product. Mutagenic impurities are assessed under **ICH M7**, which explicitly accepts **two complementary in-silico (Q)SAR systems** (typically an expert rule-based and a statistical model) in place of a bacterial mutagenicity test — the one place a computed prediction is legally sufficient in a filing.

### 7.9 Process validation
FDA's 2011 *Process Validation: General Principles and Practices* defines three stages: **Stage 1 Process Design**, **Stage 2 Process Qualification** (facility/utility/equipment qualification plus **PPQ** — conventionally three consecutive successful commercial-scale batches, though the guidance is explicitly risk-based, not "three"), and **Stage 3 Continued Process Verification** (ongoing statistical monitoring of CPPs and CQAs for the product's life).

---

## 8. Capex, contractors and timelines

### 8.1 Estimate classes (AACE International)

| Class | Name | Project definition | Typical accuracy *(range from AACE 18R-97; not in the source fetched — [UNVERIFIED])* | Used for |
|---|---|---|---|---|
| 5 | Order of magnitude | 0–2% | −20/−50% to +30/+100% | Screening / feasibility |
| 4 | Intermediate | 1–15% | −15/−30% to +20/+50% | Concept study |
| 3 | Preliminary | 10–40% | −10/−20% to +10/+30% | Budget authorisation (**FID**) |
| 2 | Substantive | 30–70% | −5/−15% to +5/+20% | Control / bid |
| 1 | Definitive | 50–100% | −3/−10% to +3/+15% | Check estimate / tender |

Escalation between periods uses the **CEPCI** (Chemical Engineering Plant Cost Index, base 100 = 1957–59, four components: equipment/bulks, construction labour, buildings, engineering & supervision; monthly with ~3-month lag; current values paywalled) or the Marshall & Swift index (base 1926). Capacity scaling uses the **six-tenths rule**: Cost₂ = Cost₁ × (Cap₂/Cap₁)^0.6 (exponent 0.5–0.8 depending on equipment class). Equipment-to-total-installed-cost uses **Lang factors**: ≈3.1 for solid processing, ≈3.6 solid-fluid, ≈4.7–5.0 for fluid processing.

### 8.2 Capex per tonne of capacity — order of magnitude

**[UNVERIFIED — these are industry rules of thumb, not sourced figures. Use them for triage only.]**

| Plant type | Capex per annual tonne of capacity |
|---|---|
| Bulk petrochemical (phenol, acetone, cumene) | $500 – 2,000 /t |
| Commodity intermediate (nitro-aromatics, chlorobenzenes, dye intermediates) | $2,000 – 8,000 /t |
| Fine chemical / agro active ingredient | $10,000 – 50,000 /t |
| API, non-potent, multipurpose cGMP | $50,000 – 300,000 /t |
| HPAPI (OEB 4–5) containment suite | $0.5M – 2M /t |

What *is* verifiable is capital intensity from Indian balance sheets, which is a defensible proxy: **gross block ≈ 0.8–1.5× annual revenue for Indian specialty chemicals/API, with capex running 10–25% of revenue during an expansion cycle.**

| Company | Market cap | FY26 sales | FY26 PAT | Capital signal |
|---|---|---|---|---|
| **Aarti Industries** | ₹18,252 Cr (~$1.9B) | ₹8,286 Cr | ₹419 Cr | Fixed assets ₹6,399 Cr; **CWIP ₹2,187 Cr** (Mar-26); quarterly capex ₹267 Cr; Zone IV Jhagadia Phase I commissioned Sep 2026 |
| **Deepak Nitrite** | ₹22,445 Cr (~$2.4B) | ₹7,887 Cr | ₹551 Cr | Fixed assets ₹2,457→₹3,270 Cr in one year; **CWIP ₹1,828 Cr**; ~50% India phenol share |
| **Navin Fluorine** | ₹44,541 Cr (~$4.7B) | ₹3,314 Cr | ₹664 Cr | CWIP ₹711 Cr (Mar-24); 60+ fluorinated compounds; 33% OPM |
| **Divi's Laboratories** | ₹2,50,701 Cr (~$26B) | ₹10,560 Cr | ₹2,568 Cr | 6 units (Telangana + AP); 30 generic APIs; custom synthesis for 12 of top-20 pharma; near debt-free |
| **Laurus Labs** | ₹1,05,295 Cr (~$11B) | ₹6,813 Cr | ₹890 Cr | 70+ CDMO projects, 10 commercial; Laurus Bio 400 KL fermentation, Vizag (₹120 Cr equity, Dec 2024) |
| **Neuland Labs** | ₹30,463 Cr (~$3.2B) | ₹2,023 Cr | ₹364 Cr | ~15 Prime APIs (levetiracetam, mirtazapine) + CMS |
| **Syngene** | ₹15,515 Cr (~$1.6B) | ₹3,739 Cr | ₹317 Cr | 1.9M sq ft; 6,000+ scientists; 400+ customers incl. 13 of top-15 pharma |

*(Market caps and financials as of 2026-09-10, screener.in.)*

Global comparators: **Lonza** — market cap CHF 37.37B, TTM revenue CHF 6.87B (+25.6%), 18,000 employees, >30 sites across 12 countries; became a pure-play CDMO after divesting 60% of Capsules & Health Ingredients to Lone Star in March 2026, having bought Genentech's Vacaville site from Roche in October 2024.

### 8.3 EPC contractors

| Contractor | Market cap / scale (Sep 2026) | Relevance |
|---|---|---|
| **Larsen & Toubro** (India) | FY26 revenue ₹2,90,860 Cr (~$30B), PAT ₹18,954 Cr, 407,438 employees | L&T Energy Hydrocarbon; won $4B QatarEnergy LNG offshore contract Mar 2025 — largest in company history. The default Indian EPC for chemical/refinery blocks |
| **Fluor** (NYSE: FLR) | Mkt cap $7.16B; TTM revenue $15.54B; backlog ~$27B; 22,995 employees | Urban/Energy/Mission Solutions; explicitly serves life sciences, advanced manufacturing |
| **Jacobs Solutions** (NYSE: J) | Mkt cap $16.43B; TTM revenue $14.22B | Advanced Facilities segment = pharma/biotech plant design |
| **Technip Energies** (EPA: TE) | Mkt cap €5.12B; 2025 revenue €7.20B | Technology, Products & Services + Project Delivery; petrochemical and SAF |
| **Wood Group, Toyo Engineering, thyssenkrupp Uhde, Worley, KBR, Linde Engineering** | **[UNVERIFIED — figures not fetched this session]** | Uhde: ammonia/fertiliser/chlorine licensed technology. Toyo: strong in Indian and SE Asian chemical EPC |

### 8.4 Timeline, FID to startup

**[Partly UNVERIFIED — composite of standard industry practice.]**

| Phase | Duration | Deliverable |
|---|---|---|
| FEL-1 / concept (AACE Class 5) | 2–4 months | Block flow diagram, order-of-magnitude capex |
| FEL-2 / feasibility (Class 4) | 3–6 months | PFD, preliminary M&EB, plot plan, ±30% estimate |
| FEL-3 / FEED (Class 3) | 6–12 months | P&IDs, equipment datasheets, layout, HAZOP-1, ±15% estimate → **FID** |
| Detailed engineering (Class 2/1) | 9–15 months | Issued-for-construction drawings, HAZOP-2, procurement |
| Procurement + long-lead items | 12–24 months (overlaps) | Reactors, columns, compressors, DCS |
| Construction | 12–24 months | Mechanical completion |
| Commissioning, qualification, PPQ | 3–12 months | IQ/OQ/PQ, validation batches, regulatory inspection |
| **Total greenfield specialty/API plant** | **30–48 months FID→saleable product** | |
| **Brownfield block in an existing plant** | **15–26 months** | |

Add, for a *pharmaceutical* plant, 6–18 months of regulatory review after the first commercial batches before revenue.

---

## 9. Data sources for automated pipelines

Ranked by ratio of (intelligence value) to (effort + cost).

### Tier 1 — free, structured, high value, under-mined

| Source | Access | What it gives |
|---|---|---|
| **FDA Drug Master File list** — fda.gov | Free quarterly **XLS (~2 MB)**; current edition covers DMFs received to 30 Jun 2026, through DMF 044443, published 21 Jul 2026. Fields: DMF number, activity status (A/I), type, holder name, subject | Who holds an API/excipient/packaging DMF, i.e. *who actually manufactures what*. The cleanest free map of the global API supply base |
| **India MoEFCC PARIVESH** environmental-clearance portal | Free web, scrapable PDFs | **The most under-exploited dataset in this space.** EIA/EC applications contain plant capacity in TPA per product, product-by-product lists, raw material consumption per tonne, water balance, effluent quantity and composition, block flow diagrams, and **project capital cost**. Effectively a public mass balance for hundreds of Indian chemical plants |
| **State PCB consent orders** (GPCB Gujarat, MPCB Maharashtra, TSPCB) | Free web | Consent-to-Establish / Consent-to-Operate: product-wise permitted capacity, effluent limits |
| **Open Reaction Database** (`open-reaction-database/ord-data`) | Free. Data **CC-BY-SA-4.0**, code Apache-2.0. Parquet files of serialised protobuf; Git LFS + Hugging Face mirror. USPTO grants file alone = **1.8M reactions in 1.1 GB** | Structured reaction records: inputs, conditions, workups, outcomes, provenance (incl. `Reaction.provenance.patent`) |
| **USPTO Open Data Portal** (data.uspto.gov; PatentsView migrated here) | Free, API key required; bulk downloads | Patent full text. **Patent Examples sections are the only large public corpus containing plant-relevant charge lists and L/kg** |
| **PubChem PUG-REST** | Free, no key. Documented policy caps ~5 requests/s and 400 requests/min *(verify current policy)*; full FTP bulk mirrors | 100M+ compounds, GHS hazard classifications, vendor links, properties |
| **ChEMBL** (EBI) | **CC BY-SA 3.0**; REST API + bulk Oracle/MySQL/SQLite dumps | Bioactivity, assays, targets; ELIXIR Core Data Resource |
| **SureChEMBL** (EBI) | Free | Chemical structures text- and image-mined from patents — links compounds to patent families |
| **EPA TSCA CDR + TRI** | Free API/bulk | US **production volumes by site and chemical** (CDR, 4-yearly) and releases by facility (TRI, annual) |
| **CAS Common Chemistry** | ~500,000 CAS RNs under an open licence (released 2022); free API | CAS RN ↔ structure ↔ name mapping, the join key for everything else |
| **CSB investigation reports**, CAMEO Chemicals (NOAA) | Free | Incident causation corpus; reactive-group compatibility matrix |
| **SEC EDGAR full-text search API**, BSE/NSE corporate announcements | Free | Capex announcements, capacity in TPA, plant commissioning dates |
| **EudraGMDP** | Free web | EU GMP certificates and manufacturing authorisations by site and dosage form |

### Tier 2 — free but harder

| Source | Notes |
|---|---|
| **ECHA registered substances / C&L inventory** | ~23,000 REACH-registered substances **[UNVERIFIED count]** with tonnage bands, identified uses, classification. Portal returns **403 to naive fetching** — needs a proper client and the bulk dissemination download |
| **EPO Open Patent Services (OPS)** | Free tier with a weekly volume quota **[exact quota UNVERIFIED]**; registration required; Espacenet coverage |
| **UN Comtrade** (comtradeplus.un.org, comtradedeveloper.un.org on Azure APIM) | Free tier + paid premium subscription. HS-6 trade flows; relevant codes: 29xx organic chemicals, 2933/2934 heterocyclics, 2941 antibiotics, 3004 formulated medicaments, 3808 agrochemicals. **[Tier limits UNVERIFIED — the docs pages required sign-in]** |
| **NIST Chemistry WebBook** | Free web, no official bulk API — thermochemistry, phase-change data, IR/MS |
| **Google Patents public dataset on BigQuery** | Free query tier; full-text patents |

### Tier 3 — paid, and worth it for specific jobs

| Source | Cost signal | What it gives |
|---|---|---|
| **Reaxys** (Elsevier) | Annual site licence, no public pricing; API available under separate contract | Reactions and properties abstracted from ~400 journals plus patents in IPC C07, A61K, A01N, C09B, covering "more than 200 years of chemistry" |
| **CAS SciFinder-n / CAS Content Collection** | Annual licence; CAS Registry holds **>200M substances and ~70M sequences (2023)**; described as having substantially more relevant sources than WoS or Scopus+Reaxys | Reaction search, retrosynthesis, supplier data |
| **Pistachio / LeadMine** (NextMove Software) | Commercial | Text-mined patent reactions in a clean schema; the standard training corpus for retrosynthesis models |
| **ICIS, Argus, S&P Global Commodity Insights (Platts), Tecnon OrbiChem, ChemAnalyst** | $20k–200k/yr | Contract and spot price assessments per chemical per region — the input to any real COGS model |
| **Volza / Export Genius / Zauba** (India), Panjiva/ImportGenius (US) | $2k–30k/yr | **Shipment-level bill-of-lading data with quantities and declared values** — landed price per kg per intermediate per supplier. This is how you learn what things really cost |
| **ICIS / Chemical Week plant-construction databases** | Subscription | Announced, under-construction and cancelled plants with capacity and capex |
| **Enamine REAL Space / Mcule / Molport / eMolecules** | Mixed free/paid | Purchasable and make-on-demand building blocks with price-vs-quantity curves. **ZINC22 / REAL are in the tens of billions of enumerable compounds [UNVERIFIED]** |
| **Solid-form CROs** (Solid Form Solutions, Crystallics, CrystalPharmatech) | ~$50k–250k per polymorph screen **[UNVERIFIED]** | Form maps, XRPD, phase diagrams |

### Reusable from the existing 400–500K researcher pipeline
OpenAlex / Semantic Scholar / ORCID / PubMed / CrossRef already give the author graph. The high-value extension is a **role classifier**: separate process chemists / chemical engineers / crystallisation specialists / plant engineers from medicinal chemists, using publication venue (*Organic Process Research & Development*, *Green Chemistry*, *Chemical Engineering Science*, *Crystal Growth & Design*, *Journal of Loss Prevention in the Process Industries*), patent assignee, and affiliation type. That is the buyer list *and* the labelling workforce for a manufacturability model.

---

## 10. What a computationally generated recipe must contain to be executable

A "protocol" that is a paragraph of prose is worthless. Here is the minimum executable spec. Anything missing is a place where a human process chemist has to do the work anyway.

**A. Identity and provenance.** Target as SMILES + InChIKey with stereochemistry explicit; salt/co-crystal form; target polymorph with a reference XRPD pattern; the QTPP (or the materials-equivalent target property spec); model version, training data, and a calibrated confidence per claim.

**B. Route.** Full synthetic tree with every intermediate as an InChIKey and a decision on isolate-vs-telescope; for every starting material a **CAS RN, a real vendor SKU, a price at 1 g / 100 g / 1 kg / 100 kg, a lead time, and the number of qualified suppliers**; RSM designation with ICH Q11 justification; FTO screen on route, intermediates and catalysts; and 2–4 ranked alternatives with the reason the chosen route wins.

**C. Per-step operating instructions.** Charge list in mass, moles, volume *and* equivalents, **in addition order**; concentration expressed as **L/kg of limiting reagent**; temperature profile with ramp rates and hold times; addition time and an explicit statement of whether the addition is **dose-controlled or accumulating**; atmosphere (inert, O₂ ppm limit) and moisture spec (KF limit); agitation spec (impeller type, tip speed or P/V) plus a flag for mixing sensitivity; the in-process control method with its acceptance criterion **and the branch to take if it fails**; quench (direct or reverse) and workup with expected phase behaviour, rag layer, wash sequence and pH; crystallisation protocol with solvent system, seed form, seed wt%, seeding temperature relative to the measured MSZW, cooling profile, ageing, and expected d10/d50/d90 and habit; filtration with expected cake behaviour, wash volumes and whether wash is displacement or slurry; drying with temperature, vacuum, endpoint criterion and a form-stability statement; and expected yield **with uncertainty** and expected impurity profile.

**D. Safety.** ΔH_r per step in kJ/mol *and* kJ/kg of reaction mass; ΔT_ad; accumulation; **MTSR**; decomposition onset and energy for the reaction mass and each isolated solid; **T_D24**; gas evolution in mol/mol and peak rate; the resulting **Stoessel criticality class and the control it mandates**; incompatibility matrix and explicitly forbidden combinations; energetic-functional-group flags with oxygen balance; OEB/OEL band; and every waste stream by mass and disposal category.

**E. Plant fit.** Materials of construction per step (GLS vs Hastelloy C276 vs SS316L vs PTFE-lined); required jacket services and temperature range; **the cooling-duty-versus-available-duty calculation at the worst point, shown, not asserted**; cycle time per batch and per campaign; batch size in a nominated reactor volume derived from L/kg; PMI and E-factor; solvent recovery loops with assumed recovery %; and a COGS build-up at target scale.

**F. Analytics.** For every IPC and release test: column, mobile phase, gradient, detector, run time, RRT and RRF of known impurities; reference standards needed and how to obtain or synthesise them; impurity fate-and-purge design with spiking experiments; ICH M7 assessment with the two complementary (Q)SAR outputs and purge-factor calculation.

**G. Falsification plan.** The single cheapest experiment that would prove the prediction wrong, with a pre-registered decision rule. **This is the item that separates a research artefact from an engineering deliverable, and it is the one almost no AI-chemistry product provides.**

---

## 11. Where software can displace or accelerate — honestly

### It can lead (build here)
- **Route enumeration + multi-objective ranking.** Retrosynthesis engines exist (Synthia, ASKCOS, AiZynthFinder, IBM RXN, Manifold). *None* rank simultaneously on real vendor prices at real quantities, FTO, PMI, computed ΔH_r, criticality class and plant fit. That combined objective function is genuinely unbuilt.
- **Sourcing and cost.** Building-block price/lead-time/supplier-count graphs are a pure data-engineering problem — exactly the pipeline competence DeepRealm already demonstrated.
- **Deterministic green and engineering metrics.** Atom economy, RME, PMI, E-factor, solvent scores, mass and energy balance, jacket-duty check, first-pass vent sizing, six-tenths capacity scaling, Lang-factor capex — all computable from a charge list.
- **Hazard pre-screening with real quantum chemistry.** ΔH_r and decomposition energetics from DFT is a *legitimate* use of DeepRealm's existing stack, and the industry currently gets these numbers only by measuring them. A predicted ΔH_r that is right to ±15% is enough to triage which of 200 candidate steps need RC1 time. **This is the sharpest technical wedge available to a quantum-chemistry team.**
- **Solvent and crystallisation-solvent selection** via computed solvation free energies (the COSMO-RS niche) — solubility curves are the input to every crystallisation design and are expensive to measure.
- **ICH M7 (Q)SAR.** Already regulatorily accepted in silico. Precedent that computed predictions *can* enter a filing.
- **Document generation.** PFD, stream table, mass and energy balance, draft master batch record, draft CMC 3.2.S.2.2, HAZOP node worksheet skeletons. Low technical risk, enormous time saving, and it is how you get into the customer's workflow.

### It can assist, human verifies
- **Condition optimisation.** Bayesian optimisation over a robotic platform (Chemspeed, Unchained, flow rigs) is proven and beats grid DoE. Requires hardware.
- **Impurity prediction.** Side-reaction and degradation prediction is partially solved; fate-and-purge still needs spiking experiments.
- **Polymorph risk.** CSP tells you how many forms to hunt for; it does not replace a 500-experiment screen.
- **Continuous-process design.** RTD modelling and reactor sizing are tractable; solids handling is not.

### It cannot displace (say this plainly to customers)
- **Filtration and drying behaviour.** Cake resistance, agglomeration, attrition, dryer-induced form conversion — no predictive model exists. This is the most common scale-up failure and it will still be discovered on a filter.
- **Rag layers, emulsions, foaming, fouling, plating-out.** Empirical, mixture- and impurity-specific.
- **Measured thermal stability.** Regulators, insurers and internal safety committees require DSC/ARC data, not calculations. A computed number is a *triage tool*, never a *basis of safety*.
- **The GMP signature.** A batch record is a legal document; a named human performs and a named human checks each significant step. Software can pre-fill it; it cannot sign it.
- **Tacit plant knowledge.** "That slurry always goes gummy in the 4 kL vessel on a humid day."
- **Regulatory acceptance of an unvalidated computed process.** No agency accepts a process without PPQ batches at commercial scale.
- **Supply-chain reality.** A reagent that exists at 5 g may not exist at 500 kg; a single Chinese supplier is a single point of failure; some precursors are export-controlled (CWC schedules, NDPS precursor rules in India).

**The honest positioning:** software compresses the *front* of the funnel — route selection, sourcing, costing, safety triage, documentation — from months to days, and it can eliminate perhaps 60–80% of route-scouting laboratory work. It compresses the *back* of the funnel — filtration, drying, PPQ, inspection — almost not at all. Sell the front. Partner or acquire for the back.

---

## 12. Open questions to close next

1. Real per-reactor-day occupancy rates for Indian vs Western multipurpose cGMP plants (needed for a credible COGS model). Sources: CDMO quotes, Divi's/Laurus segment disclosures, industry consultants.
2. Actual PMI benchmark distribution from the ACS GCI Pharmaceutical Roundtable — the published median and quartiles, with the year.
3. Exact CHEM21/ACS solvent category assignments (Prat et al., *Green Chem.* 2016, 18, 288) — needs full-text access.
4. Verified capex-per-tonne data points: pull 20–50 Indian environmental-clearance filings and regress project cost against permitted TPA by product class. **This alone would produce a proprietary dataset nobody else has.**
5. UN Comtrade and EPO OPS actual free-tier limits and paid pricing.
6. Whether Reaxys and CAS offer machine-readable API licences at a price a startup can pay, and what the redistribution terms are.
7. Enamine REAL / ZINC22 current enumerable counts and the realistic synthesis success rate on make-on-demand orders (the gap between "enumerable" and "deliverable" is the whole game).
8. FDA/EMA precedent for any process parameter justified by computation alone beyond ICH M7 (Q)SAR.

---

## Sources

- Pilot plant scales — https://en.wikipedia.org/wiki/Pilot_plant
- E-factor and the Sheldon table — https://en.wikipedia.org/wiki/Environmental_factor_(green_chemistry)
- Green chemistry metrics (atom economy, RME, E-factor, EcoScale) — https://en.wikipedia.org/wiki/Green_chemistry_metrics
- Atom economy — https://en.wikipedia.org/wiki/Atom_economy
- Thermal runaway, r³/r² scaling, T2 Laboratories 2007 — https://en.wikipedia.org/wiki/Thermal_runaway
- HAZOP guidewords, team, ~40 meetings for 1,200 items — https://en.wikipedia.org/wiki/Hazard_and_operability_study
- Process safety, CCPS four pillars, LOPA/FTA/QRA — https://en.wikipedia.org/wiki/Process_safety
- P&ID vs PFD contents — https://en.wikipedia.org/wiki/Piping_and_instrumentation_diagram
- Chemical reactors (batch/CSTR/PFR/semi-batch) — https://en.wikipedia.org/wiki/Chemical_reactor
- Crystallisation, nucleation vs growth, seeding, polymorphs — https://en.wikipedia.org/wiki/Crystallization
- Flow chemistry advantages, residence time, microreactors — https://en.wikipedia.org/wiki/Flow_chemistry
- Retrosynthetic analysis and CASP tools — https://en.wikipedia.org/wiki/Retrosynthetic_analysis
- Process Analytical Technology — https://en.wikipedia.org/wiki/Process_analytical_technology
- GMP documentation and batch traceability — https://en.wikipedia.org/wiki/Good_manufacturing_practice
- CDMO industry — https://en.wikipedia.org/wiki/Contract_development_and_manufacturing_organization
- ICH Q8(R2) Pharmaceutical Development (QTPP, CQA, design space, control strategy) — https://www.fda.gov/media/71535/download
- ICH Q13 Continuous Manufacturing, final March 2023, Docket FDA-2021-D-1047 — https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products
- FDA Process Validation: General Principles and Practices (Jan 2011) — https://www.fda.gov/regulatory-information/search-fda-guidance-documents/process-validation-general-principles-and-practices
- FDA Drug Master File list (quarterly XLS, through DMF 044443, 21 Jul 2026) — https://www.fda.gov/drugs/drug-master-files-dmfs/list-drug-master-files-dmfs
- AACE cost estimate classes — https://en.wikipedia.org/wiki/Cost_estimate
- CEPCI and Marshall & Swift indexes — https://en.wikipedia.org/wiki/Chemical_plant_cost_indexes ; https://www.chemengonline.com/pci-home
- Open Reaction Database (licences, Parquet/protobuf, 1.8M USPTO reactions) — https://github.com/open-reaction-database/ord-data ; https://docs.open-reaction-database.org/en/latest/
- Reaxys scope and licensing — https://en.wikipedia.org/wiki/Reaxys
- CAS Registry >200M substances, CAS Common Chemistry ~500k open — https://en.wikipedia.org/wiki/CAS_Common_Chemistry
- ChEMBL licence and access — https://www.ebi.ac.uk/chembl/
- PubChem PUG-REST — https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest
- USPTO Open Data Portal / PatentsView transition — https://data.uspto.gov/support/transition-guide/patentsview
- EPO Open Patent Services — https://www.epo.org/en/searching-for-patents/data/web-services/ops
- UN Comtrade — https://comtradeplus.un.org/ ; https://comtradedeveloper.un.org/
- ECHA registered substances (403 on fetch) — https://echa.europa.eu/information-on-chemicals/registered-substances
- Lonza Group — https://en.wikipedia.org/wiki/Lonza_Group ; https://stockanalysis.com/quote/swx/LONN/
- Fluor — https://stockanalysis.com/stocks/flr/
- Jacobs Solutions — https://stockanalysis.com/stocks/j/
- Technip Energies — https://stockanalysis.com/quote/epa/TE/
- Larsen & Toubro — https://en.wikipedia.org/wiki/Larsen_%26_Toubro
- Divi's Laboratories — https://en.wikipedia.org/wiki/Divi%27s_Laboratories ; https://www.screener.in/company/DIVISLAB/consolidated/
- Laurus Labs — https://www.screener.in/company/LAURUSLABS/consolidated/
- Neuland Laboratories — https://www.screener.in/company/NEULANDLAB/consolidated/
- Syngene International — https://www.screener.in/company/SYNGENE/consolidated/
- Navin Fluorine — https://www.screener.in/company/NAVINFLUOR/consolidated/
- Aarti Industries — https://www.screener.in/company/AARTIIND/consolidated/ ; https://www.aarti-industries.com/investors
- Deepak Nitrite — https://www.screener.in/company/DEEPAKNTR/consolidated/
- Piramal Pharma Solutions (route scouting, non-GMP kilo lab, HPAPI, peptides, bioconjugates) — https://www.piramalpharmasolutions.com/services/
- CHEM21 solvent guide (fetch blocked, 403) — Prat et al., *Green Chem.* 2016, 18, 288 — https://pubs.rsc.org/en/content/articlelanding/2016/gc/c5gc01008j
- ACS GCI green chemistry tools — https://www.acs.org/greenchemistry/research-innovation/tools-for-green-chemistry.html

*Items marked [UNVERIFIED] in the body could not be confirmed against a primary source in this session and should be re-checked before they enter any customer-facing document or financial model. This session's WebSearch quota was exhausted before research began; all findings above were obtained by direct WebFetch against named URLs, which limited coverage of paywalled and search-discovered primary sources.*
