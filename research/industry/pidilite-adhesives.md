# Pidilite Industries — adhesives chemistry and where DeepRealm's physics does and does not apply

**Account dossier. Segment: adhesives / sealants / construction chemicals — a segment with no prior coverage in this corpus.**
Recorded 2026-12-02. Entry reason: warm inbound route to senior leadership.
Labels: quotes marked **[AR]** are verbatim from Pidilite's FY2025-26 statutory filings (sources at end).
*(derived)* = my arithmetic. **[DOMAIN]** = general polymer/adhesive science, **not** verified against a
Pidilite source and **not** a claim about Fevicol's actual proprietary formulation.
`[UNVERIFIED]` = unsupported and needs checking before use.

---

## 0. The short version

1. **The three properties that prompted this — thermoplasticity, coalescence, thixotropy — are the
   three where DeepRealm's technology contributes essentially nothing.** They are bulk-polymer and
   colloidal properties at length scales 100–10,000× larger than a quantum-chemistry calculation
   reaches. Leading with them loses the room on first technical contact.
2. **One of Pidilite's four stated R&D sustainability priorities is a barrier-chemistry problem and
   it is the same shape as the nitrosamine wedge in `synthesis/03-strategic-position.md` §5:**
   "Continuing to develop products meeting CMR compliance standards" **[AR]**, alongside "Replacing
   hazardous solvent-based products with safer alternatives" **[AR]**.
3. **They say in print that they want outside help.** "The R&D team proactively seeks collaborations
   with domain experts and academic institutions to foster the development of advanced technological
   capabilities" **[AR]**. They also import technology outright (§3).
4. **R&D is ₹117.41 crore (FY2025-26)** **[AR]** — larger than any account on the current shortlist.
5. **Build nothing for Pidilite until they name a problem.** The warm route is worth one
   conversation, and one conversation is all it should cost.

---

## 1. What is actually in a Fevicol-class PVAc wood adhesive **[DOMAIN]**

Fevicol's own recipe is proprietary and is **not** in any source read here. What follows is the
standard composition of a white PVAc woodworking emulsion of that class, by function. Use it to ask
informed questions, never to assert what Pidilite makes.

| Function — the industry term | Typical chemistry |
|---|---|
| **Binder / resin** (the adhesive itself) | Polyvinyl acetate (PVAc), made by emulsion polymerisation of vinyl acetate monomer (VAM); ~40–55% solids |
| **Protective colloid** | Partially hydrolysed polyvinyl alcohol (PVOH), typically 85–89% hydrolysis. Governs rheology, wet tack and — critically — water sensitivity |
| **Surfactant / emulsifier** | Nonionic ethoxylates plus anionic (e.g. sodium lauryl sulfate) |
| **Initiator** | Persulfate (ammonium/potassium), often redox-paired with bisulfite or ascorbate |
| **Coalescing aid / plasticiser** ("external plasticisation") | Historically dibutyl phthalate; now non-phthalates — Texanol, TXIB, dibenzoate esters |
| **Internal plasticisation comonomer** | Ethylene (giving VAE), vinyl versatate (VeoVa), butyl acrylate, dibutyl maleate, 2-EHA |
| **Rheology modifier / thickener** | Hydroxyethyl cellulose, associative HEUR/HASE thickeners, fumed silica, attapulgite or bentonite clay |
| **Crosslinker** (for water resistance class) | N-methylolacrylamide (NMA) comonomer; glyoxal or glutaraldehyde; external Al(III) or Zr salts; isocyanate in 2-part EPI systems |
| **Biocide / preservative** | Isothiazolinones (CMIT/MIT, BIT) |
| **Defoamer**, **pH buffer**, **filler/extender** | Silicone or mineral oil; sodium acetate/bicarbonate; calcium carbonate, china clay |

Other Pidilite adhesive platforms are chemically unrelated and worth not confusing: **Fevi Kwik** is an
ethyl cyanoacrylate (anionic chain polymerisation, ~15 atoms per monomer); **Fevicol SR** is
polychloroprene in solvent; the imported **polyurethane** sealant/adhesive platform is isocyanate
chemistry (§3).

---

## 2. The property names, and what actually governs them

The user-supplied list, corrected and completed. The last column is the one that decides whether
DeepRealm can help.

| Named informally | Proper term | What governs it | Length scale | DeepRealm's physics applies? |
|---|---|---|---|---|
| Thermoplasticity | **Glass transition temperature, Tg**; "heat creep" in service | Chain segmental mobility, free volume, cooperative motion over ~10–100 monomer units. PVAc homopolymer Tg ≈ 30–35 °C **[DOMAIN]** — which is why unmodified PVAc creeps in Indian summer | 1–100 nm, bulk | **No.** Predicted by group contribution (van Krevelen, Bicerano), QSPR or coarse-grained MD |
| Coalescence | **Film formation**; characterised by **MFFT** (minimum film-formation temperature) | Capillary pressure and surface tension deforming particles against polymer modulus, then chain interdiffusion across particle boundaries | 100 nm – 1 µm, seconds to hours | **No.** Continuum viscoelastics and colloid mechanics |
| Thixotropy / pseudoplasticity (shear-thinning) | **Pseudoplastic** = viscosity falls with shear *rate*; **thixotropic** = time-dependent recovery after shear. Distinct properties, routinely conflated | Colloidal interactions (DLVO, electrosteric), associative thickener network dynamics, particle volume fraction, hydrodynamics | 10 nm – 10 µm | **No.** Colloidal rheology |
| — | **Open time, wet tack, green strength** | Water loss rate, PVOH surface chemistry, substrate porosity | µm–mm | No |
| — | **Water resistance class** (EN 204 D1–D4; D3 ≥ 2 N/mm², D4 ≥ 4 N/mm²) and **heat resistance** (EN 14257 / WATT 91) | Crosslink density and hydrolytic stability of the crosslink | molecular **and** network | **Partly — yes on the crosslink chemistry** (§4) |
| — | **Shelf life, pH drift, viscosity drift** | Hydrolysis of the acetate group to PVOH + acetic acid | **molecular** | **Yes** (§4) |
| — | **Residual monomer and VOC/CMR emissions** | Monomer conversion, and decomposition pathways generating formaldehyde or acetaldehyde | **molecular** | **Yes** (§4) |
| — | **Creep resistance** (EN 14256) | Molecular weight distribution and long-chain branching, set by chain transfer during polymerisation | **molecular → network** | **Yes on the branching energetics** (§4) |

**The pattern: everything the user named sits in the rows where the answer is "No". Everything in the
rows where the answer is "Yes" is something they did not name.** That inversion is the whole finding
of this dossier. It is the same trap `03` §2.3 catches for PXRD phase verification — best scientific
problem in the field, wrong business, because the quantum chemistry contributes nothing to it.

---

## 3. What Pidilite says, verbatim

From the **BRSR, Principle 2, Leadership Indicators** — R&D was **6.9%** of total R&D and capex
investment in environmental/social improvement in FY2025-26, up from 5.3%, delivered through:

> "1. Identifying, developing and replacing sustainable raw materials,
> 2. Replacing hazardous solvent-based products with safer alternatives such as 100% solid products,
> hot melts and water-based products,
> 3. Replacing non-recyclable plastic packaging with recyclable plastics,
> 4. **Continuing to develop products meeting CMR compliance standards.**" **[AR]**

**CMR = Carcinogenic, Mutagenic, Reprotoxic.** Item 4 is a regulatory-driven substitution programme,
stated by the company, in a statutory filing. Note that `industry/target-accounts-problems.csv`
records the identical signal at Atul ("of carcinogenic, mutagenic and reprotoxic-free inputs") — so
this is a segment-wide driver, not a one-account quirk, which makes it a candidate for the
molecule-class-level asset described in `synthesis/06-first-deal.md` §1A.

From **Technology Absorption**:

> "R&D tracks market, technology and application trends regularly to develop new technology platforms,
> and upgrades core technologies for products like adhesives, sealants, tile and stone solutions,
> resins, pigments, dispersions, intermediates, coatings, waterproofing, construction chemicals, etc."
>
> "**The R&D team proactively seeks collaborations with domain experts and academic institutions** to
> foster the development of advanced technological capabilities."
>
> "R&D continues to prioritize efforts to develop safe, sustainable products and product systems." **[AR]**

On **imported technology** — they buy technology from outside rather than always developing it:

> "The technology to manufacture polyurethane sealants and adhesives, received by the Company during
> the year 2023-24, the sealant part was fully absorbed during the Financial Year i.e. 2024-25. The
> Adhesive part was absorbed during the Financial Year 2025-26." **[AR]**

**R&D expenditure** **[AR]**: FY2025-26 ₹117.41 cr (capital ₹7.23 cr + recurring ₹110.18 cr);
FY2024-25 ₹104.90 cr. Consolidated ₹114.63 cr vs ₹102.46 cr.

**Import exposure** **[AR]**: foreign exchange used ₹1,450.69 cr against ₹839.68 cr earned — a net
outflow of ₹611.01 cr *(derived)*. VAM is not named in anything read here; the net-importer position
is consistent with monomer import dependence but **does not evidence it**. `[UNVERIFIED — VAM cost
exposure needs the MD&A or the cost-of-materials note, neither of which was read.]`

**Named officer:** Shri **Anubhav Saxena**, **Chief R&D Officer** (listed among KMP remuneration)
**[AR]**. This is the technical gatekeeper any warm introduction will be routed to.

**Not found in what was read:** no "specific areas in which R&D was carried out" list (the annexure
text is generic), no VAM or raw-material price discussion, no stated product failure or quality
problem, no R&D headcount or site count, and **no mention of computational chemistry, modelling or
simulation anywhere in R&D**. The only AI reference is a Fevikwik marketing campaign. Read the
absence as "not found in the annexure and BRSR" — the full 10 MB report and the MD&A were not read.

---

## 4. Where DeepRealm's physics is genuinely load-bearing

Four problems. All molecular, all barrier or bond-energetics questions, all reachable with the
transition-state search, IRC and Eyring machinery in `reactions/` plus hybrid DFT. Ranked by
closeness to a Pidilite stated priority.

### 4.1 The formaldehyde–water-resistance trade-off — maps directly onto stated priority 4

This is the strongest candidate and it is a genuine, unresolved industry conflict:

- Water resistance class D3/D4 is conventionally bought with a **self-crosslinking
  N-methylolacrylamide comonomer**, or with glyoxal/glutaraldehyde, or with acidic Al(III)/Cr(III)
  salts, or with a 2-part isocyanate (EPI) system.
- **NMA crosslinking releases formaldehyde** and needs an acid catalyst that can discolour wood.
  Formaldehyde is CLP **Carc. 1B / Muta. 2**; acrylamide is **Carc. 1B / Muta. 1B**. So the standard
  route to the water-resistance spec **is** the CMR problem the company says it is working on.
- The isocyanate route trades it for pot life: D4 performance comes with a formulation stable only a
  few hours, which is why D4 is sold two-component. Al/Cr salts bring their own burden — Cr(VI) is a
  CMR substance and Cr(III) formulations invite scrutiny.

**The computable question:** for a candidate formaldehyde-free crosslinker, what is the barrier for
crosslink formation with PVOH hydroxyls (and so the cure rate and pot life), what is the barrier for
hydrolysis of the resulting crosslink (and so the hot-water resistance that defines D3 vs D4), and
what is the barrier for any pathway that liberates a CMR-classified small molecule? Those are three
transition states on fragment models — well inside what the i9 and the 4070 can do.

The commercial shape is identical to the pyrethroid-grade logic in `06-first-deal.md` §1A: **the
water-resistance class is the product spec and the price grade**, so moving it is a margin case, not
a compliance cost. And the question is *molecule-class-level*, not route-specific, so the same
computation serves every adhesive maker facing the same substitution — which is the only form of
asset-led work that earns its compute (§1A).

### 4.2 Hydrolytic shelf life and pH drift

PVAc's acetate group hydrolyses to PVOH plus acetic acid, accelerated at low pH and at the
temperatures an Indian warehouse reaches. The consequences are viscosity drift, pH drift, odour and
shelf-life failure. The ester hydrolysis barrier with explicit solvation and general
acid/base catalysis is a textbook TS calculation. **Caveat:** hydrolysis of a simple ester is
well-studied and a literature model may already predict this adequately — run the prior-art check
before proposing it, the way `00-gaps.md` §5 task 2 demands.

### 4.3 Chain transfer and grafting during VAc emulsion polymerisation

Vinyl acetate has an unusually high chain-transfer-to-polymer constant **[DOMAIN]** — radicals
abstract from the acetoxy methyl group and the backbone — producing long-chain branching that sets
the molecular weight distribution, and so the cohesive strength and creep resistance. The radical
also grafts onto the PVOH protective colloid, which governs particle stabilisation, rheology and wet
tack. These are **H-abstraction barriers and bond dissociation energies**: squarely DeepRealm's
machinery, and they connect molecular energetics to two properties (creep, rheology) that
formulation science currently reaches only empirically.

This is the most scientifically interesting of the four and the hardest to sell, because the chain
from barrier to measured creep passes through a polymerisation kinetics model DeepRealm does not
have. Do not promise it; it is a research collaboration, which is the form their annexure says they
seek.

### 4.4 Cyanoacrylate stabiliser/accelerator balance (Fevi Kwik)

The most tractable problem in the whole account. Ethyl cyanoacrylate polymerises anionically, started
by trace surface water or hydroxide. Shelf life demands acidic stabilisers (SO₂, methanesulfonic
acid); cure speed demands the opposite. The entire trade-off is an initiation barrier on a ~15-atom
monomer with explicit water and the stabiliser present — a calculation that fits comfortably in hours
on hardware already owned, including the correlated methods that are DeepRealm's actual edge.

It is also where the 150 MI300X hours could go: a genuinely multireference treatment of the
initiation step would be the showcase case `06-first-deal.md` §4 reserves them for.

---

## 5. How to spend the connection

A warm route to a company with ₹117 crore of R&D is worth more than eight cold emails, and it costs
one conversation to test. That is cheap enough not to violate the focus discipline in
`00-gaps.md` — *provided nothing gets built for Pidilite before they name a problem.*

**The rule: the connection buys a question, not a pitch.** The introduction gets a meeting; the
meeting gets routed to the Chief R&D Officer; and a capability pitch about thermoplasticity and
thixotropy dies there, because those are the things his formulation team has understood for decades
and DeepRealm cannot compute. The corpus already has the cautionary case: Prof. Singh refused
because "DFT already solves his problem, so Kanad was a choice with no pain behind it"
(`00-gaps.md` §4.8). Pitching coalescence to Pidilite is that mistake with a bigger audience.

What to ask instead, in roughly these words:

> Your BRSR says R&D is working on CMR compliance and on replacing solvent-based products. In
> adhesives the usual collision is that the crosslinker which buys you D3/D4 water resistance is also
> the one that liberates formaldehyde. Is that collision live for you — and if it is, how do you
> currently choose between candidate crosslinkers? We compute the cure barrier, the hydrolysis
> barrier of the resulting crosslink, and whether any pathway liberates a CMR species, before anyone
> runs a bench trial.

That question is answerable "yes, that hurts" or "no, solved" in one sentence, and either answer is
worth the meeting. If the answer is no, ask the same question about shelf life and about Fevi Kwik
stabiliser balance, then stop and go back to the pyrethroid plan.

**Two things to fix before the conversation**, both from `06-first-deal.md` §5: `deeprealm.in` serves
a voice-AI product with an NBFC pricing page, and the dead claims (49×, `kohn` as a DFT engine) are
still in circulation. A Chief R&D Officer at a company this size will have someone check both.

---

## 6. What this dossier does not establish

- **Whether Pidilite has this pain.** Nothing read states a product failure, a quality problem or a
  technical blocker. Priority 4 is a stated programme, not a stated failure. The gap between those
  two is exactly what the conversation is for.
- **Whether they already have the capability.** No computational chemistry was found in the annexure
  or BRSR, but the full report and MD&A were not read, and `00-gaps.md` §2 warns that "none found"
  under an exhausted search budget means only "not found with the effort spent."
- **VAM cost exposure**, which would be the strongest margin lever if it is real. Needs the MD&A and
  the cost-of-materials note.
- **Any price point.** No comparable exists for this kind of work in adhesives anywhere in this corpus.
- **Whether adhesives should be a segment at all.** This is a 9th account in a 6th segment, entered
  because of a relationship rather than because the data pointed here. That is precisely the
  broadening the corpus warns against ("One region at a time, or we lose"). It is justified only as
  one conversation. If it becomes a programme, it must *replace* something, not be added.

---

## Sources

**[AR]** quotes, all FY2025-26, retrieved 2026-12-02:
- Annexure to the Board's Report (Section 134(3)(m), Companies Act 2013 / Rule 8(3)):
  `https://annual-reports.pidilite.com/Annual-Report-2025-26/pdf/AR%20Annexure%20to%20the%20Board%E2%80%99s%202026.pdf`
  — Technology Absorption; R&D expenditure; Foreign Exchange; KMP remuneration table.
- BRSR FY2025-26, Principle 2 Leadership Indicators:
  `https://annual-reports.pidilite.com/Annual-Report-2025-26/pdf/AR%20BRSR%202026.pdf`
- The full annual report PDF (>10 MB) and the MD&A were **not** read.

Internal: `synthesis/03-strategic-position.md` §§2.3, 5; `synthesis/00-gaps.md` §3.1, §4.8, §5;
`synthesis/06-first-deal.md` §1A, §4, §5; `industry/target-accounts-problems.csv` (Atul CMR row).

External standards and trade data referenced in §2 and §4.1 come from EN 204 / EN 205 / EN 14257
(WATT 91) / EN 14256 as cited in supplier datasheets and patents; these were read via search result
summaries, not primary documents, and the numeric thresholds (D3 ≥ 2 N/mm², D4 ≥ 4 N/mm²) should be
confirmed against the standards before being quoted externally. `[UNVERIFIED]`
