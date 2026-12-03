# 06 — THE FIRST DEAL

**One problem, one deliverable, one price, sold with hardware you already own.**
Written 2026-11-29. Derived from `synthesis/03-strategic-position.md`, `synthesis/00-gaps.md` §4.8 and §5,
`synthesis/05-account-map.md`, `industry/target-accounts*.csv`, `capability/gpu-economics.md`,
`capability/accuracy-per-property.md`. *(derived)* = my arithmetic. `[UNVERIFIED]` = unsupported.

---

## 0. The call

**Sell by-product / side-reaction triage on ONE reaction step the customer has already run, to
agrochemical and specialty-API process R&D, fixed price ₹3–6 lakh, delivered in three weeks as a
document, with a retrospective blind check as the money-back clause.**

Not nitrosamine/ICH M7 first. Same physics, same code, but the M7 buyer sits in regulatory affairs
behind a validated incumbent (Lhasa Derek/Sarah are named in the guidance's own examples) and a
method-qualification burden. That is deal #2 or #3, at a higher price, once there is a reference
customer. It is not the deal you close this quarter.

---

## 1. Why this problem and not the one `03` picked

`03` §5 chose computational nitrosamine risk. `00-gaps.md` §4.8 found the hole in that reasoning:
the only motion that has ever converted for this team was **pain-first attachment to a named failure**
— 2 conversions out of 3 targeted approaches (Sirohiwal, Dutta; Singh refused *because DFT already
solved his problem*). `03` declared the generated evidence "uniformly negative" and invented a new
motion instead of extending the one that worked. This document extends it.

The same four criteria `03` applied, applied to by-product triage:

| Criterion | By-product triage | Nitrosamine / M7 |
|---|---|---|
| Pain is named by the buyer, in writing, dated | **Yes — 11 of 26 shortlisted accounts, company-stated or patent-evidenced** (§3) | Yes, but stated as a compliance burden, not a cost |
| Buyer is one person who can sign | **Yes — promoter / CTO / CSO, R&D budget** | No — QA/RA, and the spend is already committed to a CRO |
| Incumbent to displace | **None found: 20 of 26 shortlisted show `none_found` for computational chemistry** | Lhasa owns the mandated dual methodology |
| Provable with no lab, in 3 weeks, on owned hardware | **Yes** (§4) | Yes retrospectively, but the proof needs an NDSRI corpus that has never been counted (`00-gaps.md` §5 task 2) |
| Pitch is a margin case, not a capability case | **Yes — pilot campaigns and rejected batches are money** | No — it is a cost of compliance |

The last row is the one `03` §3(f) says decides every Indian deal, and the one M7 fails.

---

## 1A. Account-led or asset-led: the sequencing question

Two directions are on the table. **Account-led (A):** pick companies whose named problem you can
solve, go first, demo, get commitment, then spend compute. **Asset-led (B):** solve the problem and
build the candidates first, then take the finished answer to several tables at once.

### The scarcity model is wrong, and it changes the answer

The worry driving A is "don't spend GPU hours before a deal." That worry is misplaced:

| Resource | Actually scarce? | Marginal cost |
|---|---|---|
| i9-14th gen / 64 GB — TS searches, IRC, frequencies (ORCA has no GPU port; this is the critical path anyway) | **No.** Renewable, runs unattended for weeks | Electricity |
| RTX 4070 — DFT energies/gradients/opt via GPU4PySCF | **No.** Renewable | Electricity |
| 150 h MI300X | Finite and expiring — but **GPU4PySCF is CUDA-only with no ROCm fork**, so it cannot do the DFT work regardless (`capability/gpu-economics.md` §2) | Sunk |
| **Founder weeks and attention** | **Yes. This is the only scarce input.** | Everything |

So speculative *compute* is nearly free. Speculative *months* are what killed the last effort —
269,774 rows, 76 dossiers, 537 citations, **zero recorded outcomes** (`03` §6). That was direction B
run open-ended. Meanwhile the one motion that converted, 2 of 3, was pain-first attachment to a named
failure (`00-gaps.md` §4.8). The history favours A — but not for the reason that motivates it.

### The chicken-and-egg in "demo first"

Demo-before-spend is right in principle and has one hole: **you cannot demo on their step.** Their
route needs an NDA and compute, and a generic demo (a textbook active space, a benzene CAS) does not
move a process chemist. So exactly one pre-built asset is required — which is a bounded slice of
direction B, spent once and shown to every account.

### Direction B is right at one level only

**A route-specific answer has exactly one buyer. A molecule- or reaction-class-level answer has
several.** B fails when it means "generate candidates nobody asked for." It works when the same
question recurs across accounts. The database says where that is (`industry/target-accounts.csv`,
`product_chemistries`): lambda-cyhalothrin in **4** accounts (Bharat Rasayan, Dharmaj Crop Guard,
Rallis, Tagros), tebuconazole 3, thiamethoxam 3, bifenthrin 3, acetamiprid 3, pymetrozine 3.

### The target: cis/trans isomer control in cypermethric acid / CMAC

Two accounts have the same problem, evidenced independently, and it is the pyrethroid acid half that
feeds all four:

- **Tagros** *(inferred_from_patent)*: "Control of cis/trans isomer ratio
  (epimerisation/stereochemical outcome) in cypermethric acid for high-trans pyrethroids such as
  Renofluthrin; **trans content depends on isolation temperature**."
- **Dharmaj Crop Guard** *(inferred_from_product)*: "Stereochemical (cis/trans) control in pyrethroid
  acid-chloride intermediates (**CMAC, sold as high-cis and high-trans grades**) which feed
  alpha-cypermethrin, bifenthrin, cypermethrin, lambda-cyhalothrin; the R&D lab lists
  **epimerization and Favorskii rearrangement** among its process capabilities."

Why this is the right one-time build:

1. **The isomer ratio is the product spec.** Dharmaj *sells* high-cis and high-trans grades. Ratio is
   price. That is a margin case with no translation needed.
2. **Four buyers for one computation**, all making lambda-cyhalothrin or the cypermethrin family.
3. **Validation needs no customer.** Tagros's own patent states the direction — trans content depends
   on isolation temperature. Predict it blind, check against the patent.
4. **It is the best-conditioned question in the shortlist, technically.** A cis/trans ratio is a
   relative free energy between two diastereomers of the same molecule — same atoms, same basis, same
   functional — so error cancellation is far stronger than on an absolute barrier. The ~1.2–1.7
   kcal/mol figure in §2 is the *absolute* barrier error bar; an isodesmic comparison of this kind
   should sit well inside it. `[UNVERIFIED for this system — measure it on the published data before
   quoting any number to anyone.]`
5. **Both named mechanisms are computable**: epimerisation via enolisation at C1 (thermodynamic
   control) and Favorskii rearrangement (kinetic). *Which one sets the ratio is itself the finding* —
   and if it is kinetic, the full TS error bar returns. State that risk up front.

### The sequence

1. **Bounded B — 2 to 3 weeks, hard stop, cheap compute.** cis/trans landscape for cypermethric
   acid/CMAC: epimerisation barrier, diastereomer free-energy gap, temperature dependence of the
   ratio, solvent and base effects. Validate against the patent and published pyrethroid acid
   equilibrium data.
2. **Gate.** If the method cannot reproduce the known temperature dependence, you learned it for
   free and no customer saw it. Then move the property, not the account — to hydrolysis/degradation
   barriers, where the energy differences are larger (and where 98 of 198 recorded problems sit).
3. **A for cash.** Walk into the four accounts with the answer already computed. Not a capability
   demo — the actual answer to a problem two of them have in writing. Paid scope is then their
   variant, their conditions, under NDA, at the §2 price.
4. **B properly, later.** After 2–3 paid engagements name the question that repeats, pre-computing
   inventory is justified because the spec and the buyer list are both known. Not before.

The one-time build is the demo, the credibility artefact and the de-risking experiment at once. That
is the only form of B that earns its compute before there is revenue.

---

## 2. The deliverable, exactly

**Scope: one step. One question. Three weeks.**

The customer names a step in a route they run (or ran and abandoned) where an unwanted product forms
— wrong regio- or stereo-isomer, over-chlorination, dimer, hydrolysis product, residual precursor.
They state the observed outcome *only after the document is delivered*.

What ships:

1. **Competing-pathway map** for that step — every mechanistically plausible route to the unwanted
   product, with computed transition states, IRC confirmation, and ΔΔG‡ against the desired pathway.
2. **Ranked condition levers** — which of temperature, solvent, base/acid strength, order of
   addition, stoichiometry moves the computed selectivity, in which direction, and by roughly how
   much. This is the part they pay for: it turns 40 candidate bench experiments into 3.
3. **A falsification plan** — the single cheapest experiment that would prove the prediction wrong,
   with a decision rule written down before they run it.
4. **The frozen prediction record** — predictions date-stamped before the customer reveals the answer.

**What is explicitly NOT promised, in writing, in the document:** no ppm, no yield number, no
absolute rate constant. Hybrid and double-hybrid DFT land ~1.2–1.7 kcal/mol on barrier benchmark
sets (`capability/accuracy-per-property.md`); at 100 °C a 1.5 kcal/mol error is a **~7.6× uncertainty
on a selectivity ratio** *(derived: exp(1.5 / (0.001987 × 373)))*. So the honest contract is:

- **Ordering of pathways** — promised when the computed gap exceeds ~2.5 kcal/mol.
- **Direction of each condition lever** — promised.
- **Magnitude** — given as an order-of-magnitude band, never a number.

Writing the limit into the deliverable is the sales asset, not a weakness. Every competitor in this
field has had a headline walked back inside eighteen months (GNoME, A-Lab, Boltz-2); a process
chemist who has read those retractions will trust the vendor who states the error bar first.

**Risk reversal:** fixed price, 50% on signature, 50% on delivery, and the second 50% is waived if
the pathway ordering is wrong on the step they held out. One person can approve that without
procurement.

---

## 3. The shortlist, with the opening sentence already written

All quotes are in `industry/target-accounts-problems.csv` with source URL, verbatim quote and as-of,
verdict `confirmed`. R&D from `industry/target-accounts.csv`.

| Account | Why them | R&D (FY25-26) | Comp-chem incumbent | Named contact |
|---|---|---|---|---|
| **Tagros Chemicals** | Their own patents name the impurities: Renofluthrin route "results in the formation of impurities like Cypermethric acid a[nhydride]"; sulfentrazone route leaves unreacted amine precursors and a mono-chloro analogue "undesired due to their pote[ntial]" off-target crop injury | ₹2,523 cr revenue; R&D not disclosed | `none_found` | Jhaver family (3 whole-time directors); Rajaiah Srikrishnan & S. Ramesh, named inventors on the Renofluthrin process application |
| **Aarti Industries** | Already bought the thesis in print: "Integrated AI to predict reaction kinetics, drastically reducing the number of physical pilot trials and accelerating time-to-market" | ₹52.14 cr on ₹8,286 cr | `signals_only` | Prashant Potnis (CSO), Bhaskaran Rajagopalan (CTO) |
| **GSP Crop Science** | Prospectus states R&D is "complex chemistries including chiral induction[s]", route scouting, impurity profiling — barrier-governed, in their own words | ₹4.69 cr on ₹1,517 cr | `none_found` | Bhavesh Shah (CMD, speaks for the R&D pipeline on calls) |
| **Jubilant Ingrevia** | Warm: already "implemented AI-based retrosynthesis tools for faster route design and impurity prediction" — they believe the category and the retrosynthesis tool cannot answer the barrier question | ₹36.58 cr on ₹4,388 cr | `signals_only` | Deepak Jain (CEO/MD), V. K. Srivastava (Chief of Operations) |
| **Meghmani Organics** | States it runs "generation, isolation and characterization of process-relat[ed impurities]" for registration and GLP — i.e. pays to make impurities it would rather predict | ₹6.96 cr on ₹2,174 cr | `none_found` | — |
| **Indofil Industries** | "Refining synthetic routes to maximize yield while minimizing impurities" | ₹19.79 cr on ₹3,586 cr | `signals_only` | — |
| **Rallis** | B2B technicals: "optimising impurity profiles, and ensuring cost competitiveness" | ₹66.01 cr on ₹2,897 cr | `none_found` | — |
| **Divi's Laboratories** | S5 equivalent: impurity profiling across multi-step API synthesis at scale, stated | ₹92 cr on ₹10,560 cr | `none_found` | — |

Price check against `03` §3(f)'s 2%-of-R&D ceiling: ₹5 lakh is 0.10% of Aarti's R&D, 0.14% of
Jubilant's, 1.07% of GSP's, 0.72% of Meghmani's. All clear. GSP and Meghmani are the ones where
price sensitivity is real — open at ₹3 lakh there.

**Go hardest at Tagros.** It is the only account where the pain is quoted from the customer's own
patent text, naming the specific impurity in a specific step. The opening sentence writes itself and
needs no claim about DeepRealm at all:

> *Your 2015 Renofluthrin process application says the esterification sequence forms cypermethric
> acid anhydride and that removing it takes a tedious work-up. We compute which competing pathway
> produces it and which condition change suppresses it, before anyone runs a trial. Three weeks,
> fixed fee, and you keep the fee if we get the ordering wrong.*

**Aarti is the second, and strategically the better logo.** They have publicly committed to the
thesis in an annual report, so they cannot argue the category — only the vendor.

Run 8 in parallel. Expect 1. A 95% interval at n=3 conversions spans roughly 0–70%
(`05-account-map.md` §4), so treat the first three as measurement of price and cycle, not as a funnel.

---

## 4. The compute plan — and a correction about the MI300X

**The 150 MI300X hours are not the asset for this work.** `capability/gpu-economics.md` §2 is
explicit: `GPU4PySCF`, the molecular-DFT workhorse, is **CUDA-only and no HIP/ROCm fork exists**.
The MI300X's 163.4 FP64 matrix TFLOPS and 192 GB HBM3 are the best FP64-per-dollar in the market and
almost none of it reaches the code this deliverable runs on.

What actually does the work:

| Hardware | Role | Why |
|---|---|---|
| **RTX 4070 (CUDA)** | DFT energies, gradients, geometry optimisations via GPU4PySCF | 5.9–27× over 32 Xeon cores on DF-hybrid DFT; speedup rises with basis size. Agro/API-sized molecules (30–60 atoms) fit |
| **i9-14th gen / 64 GB** | TS searches, NEB, frequencies, IRC, implicit solvation in ORCA/PySCF | ORCA 6.1 has no GPU port at all — this is CPU work by necessity, and it is the critical path |
| **150 h MI300X** | **One** showcase case: a transition-metal or genuinely multireference step via `rocm-planck` / `kanad` selected-CI | This is the differentiator a competitor with a MACE checkpoint cannot match. It is also a wasting asset — if the hours expire, burn them on the showcase rather than on DFT they cannot accelerate |

A ₹5 lakh engagement at these specs is ~90%+ gross margin; compute is not the constraint, wall-clock
on TS searches is. Scope one step precisely because of that.

**Before the first hour is spent:** compute the cost of goods (`00-gaps.md` §5 task 10 — never done).
How many TS searches, at what active space, at what wall-time, to answer one step's question? Run it
on one case from the published literature where the answer is known. Until that number exists,
"three weeks, fixed fee" is a guess and the first deal can be sold at a loss.

---

## 5. Prerequisites — days, not weeks, and all blocking

1. **Decide and state which company this is.** `deeprealm.in` serves "deeprealm — sovereign voice ai"
   with a pricing page for NBFC collections calling (`assets/product-surface.md`). Any CTO who gets
   the Tagros email will look at the domain inside ten minutes and conclude the chemistry is a side
   project. Either put the chemistry business on its own domain and email identity, or put it on the
   front page. This is `00-gaps.md` §5 task 4 and it gates all outbound.
2. **Purge the dead claims before anything is sent.** No "49×" (banned by the team's own strategy doc
   2026-07-11, still in `resume.md`); `kohn` is not a DFT engine until an XC functional exists;
   "~400–500K researchers" becomes "269,774 records, harvested 2026-06-04". A process chemist checks
   one claim, finds it hollow, and the call ends.
3. **Re-poll the three IBM job IDs and commit the payloads.** `d8bk0bb8amns73bia0dg`,
   `d8bkloajki0s73aq2ong`, `d8bu8pajki0s73aqfdvg`. The strongest external credibility asset currently
   exists as a hand-written markdown table with the raw logs lost from `/tmp`. One day.
4. **Fix the live security exposure.** Cloud SQL authorized network `0.0.0.0/0` in front of an
   unattended service holding user PII. Nothing about the deal, everything about being a vendor
   anyone can sign an MSA with.
5. **Price discovery: five phone calls, not research.** `00-gaps.md` §5 task 1. Ask two Indian CRDMOs
   what they currently pay per programme for external route-scouting or impurity work, and whether it
   comes out of R&D or QA. Two weeks, and it replaces the single unsourced number the whole market
   model floats on.
6. **An NDA/MSA template.** The customer is handing over a route. The incorporated entity exists;
   use it.

---

## 6. The falsifier

**If eight accounts produce zero scoped conversations in six weeks, the problem is not the pitch.**
It is that these companies do not buy computation at all — the reading `03` §4 raised and half
conceded (zero mentions of Schrödinger, BIOVIA, Materials Studio, Gaussian or COMSOL across twenty
FY2025–26 Indian chemical annual reports). In that case the next move is not a different vertical:
it is the CDMO channel, where the work is billable to *their* customer and sits outside intramural
R&D — Sai Life (`in_house` comp chem) and Aragen sell process development and already own the
relationship. Write that decision rule down now, with the date, before the outreach starts.

---

## Sources

`synthesis/03-strategic-position.md` §§1, 3, 5; `synthesis/00-gaps.md` §4.8, §5 (tasks 1, 2, 4, 10);
`synthesis/05-account-map.md` §§2, 4; `industry/target-accounts-problems.csv`;
`industry/target-accounts.csv`; `industry/target-accounts-people.csv`;
`capability/gpu-economics.md` §§1, 2; `capability/accuracy-per-property.md`;
`assets/product-surface.md`.
