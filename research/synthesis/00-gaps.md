# 00 — GAPS

**A hostile completeness review of `01-how-the-industry-operates.md`, `02-pipeline-architecture.md`
and `03-strategic-position.md`, against the 22 dossiers they were built from.**
Written 2026-09-11. Every criticism below is anchored to a quote from the synthesis and, where the
corpus contradicts it, to a quote from the corpus. Nothing here is praise. Where I could not check
something, §7 says so.

Read order: §1 is what the founder asked and did not get. §2 is what the synthesis says that is
wrong. §3 is what is missing. §4 is where the writing stops being evidence. §5 is what to do next.

---

## 1. Questions the founder asked that are still not answered

### 1.1 "some even can be found in earth or space" — zero coverage

The founder's own operational instruction, quoted verbatim in `assets/strategy-docs.md` §1:

> "build operation pipeline that brings up available raw chemicals and materials in the market
> **and some even can be found in earth or space** / then according to that you can"

The same dossier calls that unfinished sentence "the brief this research programme exists to
complete." It was not completed. Search the three synthesis documents for `mining`, `ore body`,
`reserve`, `assay`, `space`, `ISRU`, `USGS`: **zero hits**, except one ASCII-diagram cell in 01 §1
reading `Ore / brine / REE / PGM`.

Concretely missing, across the whole corpus:

- **Primary extraction as a sector.** No BHP, Rio Tinto, Glencore, Vale, Anglo American, Codelco,
  Sibanye-Stillwater; no IREL, NMDC, Hindustan Zinc, Coal India, Vedanta on the Indian side. 01 §2
  maps chemical majors, distributors, materials, pharma, CDMOs and instrument vendors — and starts
  the value chain at "SUBSURFACE / FEEDSTOCK" as a box with no companies in it.
- **Reserve and resource reporting standards** — JORC, NI 43-101, SEC **S-K 1300**. S-K 1300
  technical report summaries are SEC-filed, free, and contain grade, tonnage, metallurgical
  recovery and process flowsheets. `02` builds an entire `sec_xbrl` module and never touches them.
- **Mineral occurrence and geochemistry databases**: USGS **MRDS**, **Mindat** (~450k localities),
  **GEOROC / EarthChem / PetDB**, **OneGeology**, and India's **GSI Bhukosh**. None appear in
  `industry/data-sources.md` — a document whose subtitle is "*Every* dataset, API and scrapable
  source a pipeline can harvest."
- **In-situ resource utilisation / space resources**, which is what the founder literally wrote.
  Not addressed, not dismissed, not even named as out of scope.

`industry/materials-sector.md` §5 uses **USGS Mineral Commodity Summaries 2026** and says so
plainly — "this dossier's §5 was built by curl + pdftotext in seconds" — but only for country-level
production and price statistics. Nobody asked the question the founder asked: *which element or
mineral can I actually obtain, from which deposit, at what grade, from whom, at what price*.

### 1.2 "formulations" as a candidate class

The pivot brief says candidates are "molecules / materials / compounds / **formulations**." A
formulation is a mixture with no InChIKey, no single structure, and a design space of ratios and
processing conditions. The corpus treats it as a footnote:

- `02` has a `composition` table sourced "from SDS §3" — and **no SDS harvester module** among its
  eighteen. The table has no producer.
- `industry/specialty-cdmo.md` §6 ends: "For **materials/formulations** there is no equivalent
  standard. That is a gap and an opportunity" — and its §13 open question 8 is "What a
  materials/formulation 'tech transfer package' should contain — there is no ICH equivalent, and
  defining it may be a product in itself." Neither synthesis picks this up.
- `03` §5 chooses a small-molecule API vertical and never says why formulation was dropped, despite
  §8 of the same dossier documenting that formulation-led specialty (Croda NPP 35% of sales,
  Elementis 32.4% Personal Care margin, IFF H&B 26% EBITDA) is where the margins in chemicals
  actually are.

### 1.3 What a route is worth — promoted to "the single most important gap" and then left there

`01` §9, the document's own uncertainty table:

> "| What a chemical company will pay for a *route* (as opposed to a candidate) | There is **no
> public comparable anywhere** | **Unknown** — the single most commercially important gap |"

`industry/rnd-economics.md` §11.9 and `industry/scaleup-manufacturing.md` §12.1 flag the same hole.
And `03` — the document whose job is to decide the business — never quotes a price for the thing it
recommends selling. §3 gives "Time to first revenue: 4–9 months" for the beachhead and no number.
§5 specifies a product (ICH M7-format nitrosamine assessment) and no number. The only price anchors
in the entire corpus are USAspending awards for *someone else's* software ($198K–$684K) and DoD
computational-chemistry task orders ($138K–$997K). Nobody called a CRO.

### 1.4 Compute economics of DeepRealm's own product

Never computed anywhere. The corpus contains the inputs and nobody multiplied them:

- `assets/kanad-core.md`: "**CH₄ at 16 qubits takes 20 minutes** on a laptop"; the 40-qubit FeS run
  has "no classical CASCI reference".
- `assets/kohn-dft.md`: kohn is **61–78× slower than PySCF** and its GPU path is s/p-only, so
  "today, on this hardware, `kohn` cannot label a dataset at any useful rate."
- `assets/strategy-docs.md`: the Dewar work deferred broken-symmetry NEB "on compute cost."

`03` §5 proposes screening "200 candidate steps" for thermal hazard and ranking NDSRIs by computed
α-hydroxylation barriers. How many transition-state searches, at what active space, at what
wall-time, at what $/molecule, on what hardware? There is no figure. "Deliverable-priced" is not a
pricing model until you know your cost of goods.

### 1.5 Maintenance of the synthesis's own tables

`01` publishes league tables for Japanese, Korean, Chinese and European companies. `02`'s only
financial source module is `sec_xbrl` — US filers. There is no EDINET (Japan FSA), no DART (Korea
FSS), no HKEX, no SSE/SZSE, no ESEF/European annual-report harvester, and no market-cap producer at
all despite `fact` carrying `market_cap` with a 7-day staleness half-life. **The pipeline as
designed cannot refresh the document it was designed to support.**

### 1.6 Smaller unanswered asks

- **R&D composition outside chemicals and Indian pharma.** `materials-sector` open question 1 is
  "Exact R&D spend for Murata, TDK, Kyocera, Resonac, Sumitomo Metal Mining, SUMCO — pull from
  EDINET XBRL." Not carried into the synthesis, not scheduled.
- **What CDMO/CRO R&D consists of.** Divi's, Syngene, Aragen and Lonza are mapped as sellers of
  capacity. Nobody asked what their own R&D budget buys — which matters, because `03` §3 recommends
  selling into exactly them.
- **Whether Gujarat Fluorochemicals and Jubilant Ingrevia really spend nothing on R&D.**
  `india-sector` open question 5 says "a phone call answers this and it changes the addressable-market
  model." Nobody made the call, and `03` §3(f) sizes the Indian opportunity anyway.

---

## 2. Claims in the synthesis that are unsupported, stale, or likely wrong

### 2.1 The FX rate is wrong by ~8.5%, systematically, in both documents

`01` header: "FX used: … **₹88/$**." `03` header: "INR added for Indian entities at **₹88/USD**
unless a source states otherwise."

The only dossier that fetched a live rate says otherwise. `industry/ai-incumbents.md` header:

> "**FX:** USD/INR = **95.44** (10 Sep 2026, Frankfurter/ECB reference)."

And `industry/scaleup-manufacturing.md` header: "INR→USD converted at **≈₹95/USD**". So the corpus
holds ₹88, ₹88.5, ₹95 and ₹95.44 for the same week, the two dossiers that actually checked both say
~₹95, and the synthesis silently adopted ₹88 without reconciling. Every INR→USD figure in `01` §2.4,
§2.5, §7 and in `03` §1.3 and §3(f) is inflated by ~8.5%.

`industry/chem-majors.md` even warns against exactly this: "**Any pipeline that ingests this data
must fetch dated FX itself; do not hard-code these.**" The synthesis hard-coded them.

### 2.2 Sun Pharma's market cap does not survive its own arithmetic

`01` §2.4: "| **Sun Pharma** (India) | **₹4.63 lakh cr ($46.8bn)** |"

₹4.63 lakh crore = ₹4.63 × 10¹². At the document's own ₹88 that is **$52.6bn**; at ₹95.44 it is
**$48.5bn**. $46.8bn implies ₹98.9/USD. The source dossier is internally inconsistent too:
`pharma-discovery.md` §4 states "₹1 lakh crore ≈ $11.3B at ₹88.5/USD" (which gives 4.63 × 11.3 =
**$52.3bn**) and then prints "$46.8B" three lines later. The synthesis copied the wrong half.

### 2.3 "A chemical major spends 1.9–3.3% of sales on R&D" is the top of a range presented as the range

`01` §0 and again §7: "**Budget level.** Chemicals 1.9–3.3% of sales (Dow 1.88%, Covestro 2.65%,
PPG 2.66%, Clariant ~3%, BASF 3.34%)."

`industry/rnd-economics.md` §1.1 computed R&D/revenue directly from SEC XBRL for FY2025 and got:
LyondellBasell **0.45%**, Linde **0.43%**, Air Products **0.80%**, Albemarle **1.00%**, Ecolab
**1.26%**, Celanese **1.31%**. Its own §1.2 conclusion: "'commodity chemicals ~2%' is generous — Dow
is the *high* end of commodity at 1.88%, and the gases majors are under 1%."

The synthesis dropped the bottom half of its own evidence and used the truncated band as a headline.
This matters commercially: the difference between "1.9–3.3%" and "0.4–3.3%" is the difference
between a thin R&D budget and, at the gases majors, effectively none.

### 2.4 Seven R&D figures marked [UNVERIFIED] that the corpus verified

`01` §2.1 prints "n.d. **[UNVERIFIED]**" or "—" for the R&D of Linde, Air Liquide, Shin-Etsu, Air
Products, SABIC, Wanhua and LyondellBasell. But:

- `rnd-economics.md` §1.1, computed from `data.sec.gov` `companyfacts`: **Linde $0.147B (0.43%)**,
  **Air Products $0.096B (0.80%)**, **LyondellBasell $0.136B (0.45%)**.
- `materials-sector.md` §2, from Shin-Etsu's own AR2025 Financial Section: **¥73.1bn ($488M, 2.9%)**.

The synthesis discarded primary-source data from its own corpus and labelled the gap unverified.
That is worse than not knowing: it tells the reader the number does not exist.

### 2.5 DuPont's R&D is stale by 2.75×

`01` §2.1: "| DuPont (post-Qnity) | … | **$531m (FY24 basis)** | **~7.8%** |"

`rnd-economics.md` §1.1 (SEC XBRL, FY2025): **$0.193B on $6.85B = 2.82%**. `materials-sector.md` §2
(next tier table): "DuPont (post-spin) | $17.19bn | 2025 $6,849M; **R&D $193M**". The synthesis
published a pre-spin FY2024 figure against a post-spin FY2025 revenue line, producing an intensity
ratio (7.8%) that describes no company that exists.

### 2.6 BASF's own numbers are mixed across two report years without saying so

`01` §7: "**BASF: ~9,000 of 112,000 staff (8%) in R&D**" and "**BASF filed 898 patents in 2025**"
and "**~€11bn of sales from products launched in the last five years**".

`chem-majors.md` (BASF Report 2025): 898 patents, 45% sustainability-related, ~9,000 of 112,000.
`rnd-economics.md` (BASF Report 2024): "**~10,000 R&D employees**", "**1,159 new patents** filed,
44.5% sustainability-related", "~€11bn of **2024** sales came from products launched in the previous
five years."

So the headcount and patent count are FY2025, the €11bn vitality figure is FY2024, and the corpus
also carries a 10,000-headcount figure the synthesis silently overrode. Nothing is labelled.

### 2.7 The two synthesis documents disagree with each other on Enamine

`01` §4: "**Enamine REAL Space is 94.5 billion molecules generated from 173 validated
parallel-synthesis protocols × 202,620 in-stock reagents**"

`03` §2.1: "**169 validated parallel-synthesis protocols × 202,620 in-stock reagents = 94.5 billion**"

Written the same day, from the same corpus, differing on the same number. (For the record:
`reagent-catalog.md` — the freshest source, tracking the space quarter by quarter — says **173** as
of 2026-04; `data-sources.md` and `candidate-to-reality.md` say 169; `specialty-cdmo.md` hedges
"169–173". Nobody resolved it, and `03` used the stale one in a load-bearing sentence about why not
to compete in retrosynthesis.)

### 2.8 A licence contradiction that `02` turns into a CI gate

`02` §7.3: "**No DrugBank main dataset and no GNoME subset of Materials Project.** Both CC BY-NC.
Enforce it in `registry.py` so it cannot happen by accident."

`industry/data-sources.md` agrees. `industry/candidate-to-reality.md`, "Data sources for the
pipelines" table, does not: "**GNoME structures** | Free bulk (Google DeepMind release) | 381k hull
structures + 2.2M below-hull | **Free, CC-BY**".

Two dossiers, opposite licences, on a dataset that `02` makes a hard, test-enforced export gate and
that `03` §5 proposes building "a high-visibility publication" on top of ("a database join flagging
every GNoME on-hull 'novel ordered compound' that is plausibly a known disordered phase"). Nobody
checked which is right. If GNoME is BY-NC, that publication plan is a licence breach; if it is BY,
`02`'s gate is over-restrictive. Either way the synthesis is asserting a legal fact it has
contradictory evidence for.

### 2.9 "Selling computation is a bad business" is argued on FY2025 and the corpus has FY2026

`01` §8: "The category leader captures under $200m of ACV, growing 4%, **while losing $167m at the
operating line**."

`industry/ai-incumbents.md` §1.1, same corpus, on the *next* fiscal year:

> "**Q2 2026 (reported 5 Aug 2026):** total revenue **$58.9M (+8%)**… drug discovery **$23.0M
> (+65%)**… **Net income +$6.0M** (vs −$43.2M)… Quarterly ACV $29.6M (+27%), trailing-four-quarter
> ACV $208M. FY2026 guidance: **ACV $218–228M (10–15%)**"

Plus the Bunsen consumption-pricing launch (27 Jul 2026) and a BMS deployment agreement five
business days later. The conclusion may still be correct. But presenting a FY2025 loss and 4% growth
as the structural ceiling of the category, while the same corpus records a profitable quarter, 27%
quarterly ACV growth and 10–15% forward guidance, is selective. If the pivot's premise is "the
software market is capped", the reader is entitled to the counter-evidence in the same paragraph.

### 2.10 Market cap quoted as transaction value

`01` §8: "Simulations Plus, the only profitable pure-play, **is being taken private for $373m**."

`ai-incumbents.md`: market cap **$372.6M**; the deal is "**$18.50/share cash**" (Altaris; HSR expired
13 Aug 2026). A market capitalisation is not a purchase price. Small, but this is the kind of error
that ends a diligence conversation.

### 2.11 A preprint presented as a finding

`01` §5: "**A 2026 head-to-head found GPT-5.1 reasoned 35× faster and ~1,900× cheaper** than human
chemists in a 25-dimensional closed-loop catalysis optimisation **and still lost**."

`lab-operations.md` §4.4 identifies it: "Research Square **preprint**, 2026, DOI
10.21203/rs.3.rs-10032842/v1." A document that flags aggregator market caps as [UNVERIFIED] should
flag a non-peer-reviewed preprint, especially one it uses to make a structural claim about where
autonomous labs fail.

### 2.12 The China-dependence number is contradicted inside the corpus and the synthesis reports only half of it

`01` §9 correctly lists as open: "The ubiquitous '~70%' traces to **2016-17** data and is being
recycled as current."

But `industry/feedstock-supply.md` §1.4 states it as fact, with a citation: "**China supplies ~44%
of India's organic chemical imports and ~70% of bulk drug imports** — the single largest structural
vulnerability in Indian chemistry." And `india-sector.md` §3 explicitly rebuts it: "that datum is
from **2016-17** … Treat the commonly quoted '~70%' as unsourced."

So one dossier publishes the disputed number as verified, another says it is unsourced, and the
synthesis records the doubt without recording the conflict — while never resolving a figure that is
the numerical basis of the strongest Indian go-to-market wedge in the entire corpus (import
substitution, named in `india-sector` §9.3 and `feedstock-supply` §5.3 and absent from `03`).

### 2.13 Brenntag's gross margin drifts between documents

`01` §2.2 and §8: group "**25.0%**", Essentials "26.3%", and "roughly a quarter of the delivered
price of a drum is channel margin (Brenntag group gross margin 25.0%)".

`chem-majors.md` §1 and §3.5: "€15.2bn, −3.7% | operating gross profit €3.8bn; **gross margin
25.3%**" and "(Essentials **26.4%**, Specialties 22.9%)". `feedstock-supply.md` §3.1 gives 25.0% /
26.3%. Two dossiers, two numbers, and the synthesis picked one and used it twice as a load-bearing
claim without noting the other. 0.3 points is immaterial; publishing a contested figure as settled
in a document that elsewhere brands things [UNVERIFIED] is not.

### 2.14 `03` says the dedup is sound; `02` says it is a HIGH-severity identity bug

`03` §1.1: "The dedup is genuinely sound (**zero duplicate-ORCID groups survive**) and the rate
limiting worked (276,000 records, zero 429s)."

`02` §0, bug #1: "`cross_reference()` (`enrichment.py:79-93`) **stamps an ORCID onto every ORCID-less
record sharing a lowercased name**, and runs *before* `deduplicate()`. Corroborated downstream: 'the
OpenAlex record is a conflation of 3+ authors.' **Delete the function.**"

Zero surviving duplicate-ORCID groups is not evidence the dedup worked — it is the *mechanical
consequence* of a function that assigns ORCIDs by name and then merges on them. `assets/operations-pipeline.md`
§5 spells it out and names the casualty (A. K. Rajagopal's "ORCID … does NOT belong to this person").
`03` cites the artefact of the bug as proof of quality.

Same paragraph, same problem: "the rate limiting worked". `02` bug #7: "`rate_limiter.py` is
documented as a token bucket but is a **single-process fixed-delay spacer**: no burst, no jitter, no
thread safety, no `Retry-After`, no retry budget." One serial run producing no 429s is not a
validated limiter.

### 2.15 `02` reuses the corpus it just condemned

`02` §7.12: "**No re-harvesting researchers.** `ATTACH
'/home/mk/deeprealm/operations/data/exports/researchers_latest.db'` and expose it as a DuckDB view
feeding `person`. **269,774 rows, already deduped and scored.**"

You cannot delete `cross_reference()` as unsafe (bug #1) and then ATTACH its contaminated output as
clean, with no remediation, no re-resolution pass, and no confidence field. The plan does exactly
that, and `02`'s own §1 `person` table has `orcid` as a plain column with no `method` or
`confidence` — so the known-bad identities enter the new warehouse as authoritative.

### 2.16 The flagship outbound sentence depends on a join the architecture forbids

`03` §6.1: "The FDA DMF list gives holder, type, subject and status for every filing through DMF
044443 … **Join it to Drugs@FDA, the Orange Book and establishment registration, then run the
nitrosamine structural screen across the API structures.** The output is … *'You hold DMF NNNNN for
[API]. Its published route runs a nitrite quench in step 4…'*"

The DMF list's `subject` field is a free-text substance name. Getting from there to a structure
requires name→structure resolution. `02` §3.4: "**Never** resolve a substance through a name or a
scraped CAS: a CAS RN frequently denotes a group, and the hydrate and the anhydrous share nothing
structurally. Name→structure mappings enter as `identifier(method='inferred')` and never as
`is_primary`." And "its published route runs a nitrite quench in step 4" requires patent-Examples
extraction — module #17 `uspto_miner`, which `02` §6 explicitly does not schedule (below).

### 2.17 `02` and `03` are not the same plan

`03` §5 names one product (computational nitrosamine / mutagenic-impurity risk) and a 90-day test.
`03` §6.3 names its inputs: "The impurity model eats **ORD (1.8M USPTO reactions), patent Examples
sections, ToxValDB and DSSTox**; the hazard model eats reaction enthalpies mined from the same
patents plus **NIST WebBook and CSB incident reports**."

`02` §6, month 3: "`parivesh_in` (12d) and **`uspto_miner` (20d) do not fit and must not be started
half-resourced.**" And `02`'s eighteen modules contain no ToxValDB bulk, no NIST WebBook, no CSB
reports, and no nitrosamine/impurity artefact of any kind. `02`'s own month-3 exit test is a
different product entirely: "take one real candidate molecule and return a **costed route** … That
artefact is the product."

Two documents written the same day for the same company propose two different products and two
different data foundations, and neither acknowledges the other's plan.

### 2.18 The regulatory-acceptance claim is an overreach, and the corpus says so

`03` §5(iv): "**Across everything in this research base, this is the one place where a regulator has
pre-agreed to accept computation, the incumbent method is an admitted heuristic, and the missing
capability is a barrier calculation.**"

What ICH M7(R2) actually accepts, per `industry/regulatory.md` §2.2, is "**two complementary
methodologies — one expert-rule-based (e.g. Derek Nexus) and one statistical (e.g. Sarah Nexus /
Leadscope)**" against the bacterial mutagenicity endpoint. A mechanistic α-hydroxylation-barrier
model is neither of those two mandated classes. It cannot fill either slot.

Worse, `scaleup-manufacturing.md` §12, open question 8, is literally: "**FDA/EMA precedent for any
process parameter justified by computation alone beyond ICH M7 (Q)SAR.**" Unresolved. `03` converts
an explicitly open question into the load-bearing premise of its recommendation. Its own weakness
section half-concedes this — "positioning the output as *supporting evidence* inside an existing M7
expert review, never as a replacement for the two mandated methodologies" — without retracting the
§0 and §5 claims that depend on the stronger reading.

### 2.19 "the missing capability is a barrier calculation" — asserted with no prior-art search

There is **no literature search anywhere in the corpus** on computational nitrosamine potency or
formation. No mention of Lhasa's own nitrosamine work beyond "Derek and Sarah exist"; no published
DFT/QM studies of nitrosamine α-hydroxylation barriers; no FDA CPCA validation dataset; no
Instem/Leadscope, no Nelson Labs, no nitrosamine working groups; no count of how many NDSRIs
actually carry an assigned CPCA category (the N on which the 90-day test depends).

`03` §2.1 rejects binding affinity on the strength of an audit — "Coveney's group tested it on
16,780 compounds against 3CLPro and 21,702 against TNKS2 and found **no significant correlation on
the top-100 compounds**". It accepts nitrosamine barriers on the strength of a mechanism story with
no audit, no benchmark, no error bar and no check for whether it has already been done. That is the
exact asymmetry the same corpus condemns in GNoME and A-Lab: `candidate-to-reality.md` §D closing
rule — "**Assume any published success rate is 2–3× optimistic** until an independent group with
wet-lab expertise has audited it."

### 2.20 The corpus says process route selection is not bought as computation

`industry/pharma-discovery.md` §5, "Where physics/quantum chemistry does *not* currently sit":

> "**Reaction mechanism prediction for process chemistry route selection** — done empirically by DoE
> and HTE, not by computation."

`03` §3(e) and §5 build the beachhead on precisely that. The synthesis never engages with the
sentence. It may be beatable — the argument would be that the *impurity* sub-problem is regulated
and the *route* sub-problem is not — but the argument is not made.

### 2.21 "Route makeability… is assembly, not new science"

`03` §5: "**Route makeability**: once impurity and hazard layers exist, ranking routes on nitrosamine
risk, genotoxic alerts, ICH Q3C Class 1 solvents, chromatography dependence above 10 kg and
precursor price **is assembly, not new science**."

You cannot rank routes without generating them. `assets/repo-census.md` §7: "**What does not exist
anywhere in the tree and must be built from zero:** … **any retrosynthesis or route-planning
capability**; any lab protocol/ELN representation; any unit-operation or scale-up model." `02` has no
ASKCOS/AiZynthFinder integration module. "Assembly" is doing a great deal of work in that sentence.

### 2.22 "the pipeline reprocesses in 19.8 seconds" describes data that no longer exists

`02` §0: "It moved 319,538 raw records through enrich+score+quality+export in **19.8 seconds**. The
skeleton is right and gets ported." §"Port verbatim" 2: "Re-scoring a frozen corpus in 20 s instead
of re-fetching for 70 minutes is the best ergonomic property of the old pipeline."

`assets/repo-census.md` §4.2 and `assets/operations-data.md` §4: "`data/raw/` … All 51 raw source
JSONs (~8 M lines) were deleted at commit `066ff22`" and "**the pipeline is not restartable from its
own state**". The 19.8 s figure is a one-time in-RAM reprocess of a corpus that has been deleted.
Presented as a durable ergonomic property, it is misleading.

### 2.23 "bus factor one" ignores a named co-founder and an unresolved cap table

`03` §1.3: "**No distribution, no domain trust, bus factor one.** … And 855 of 952 commits across
the estate are the founder under two identities."

`assets/repo-census.md` §1: four git authors — "mk0dz **771**, **vivek 92**, makul **84**,
deeprealm-labs 5." `assets/product-surface.md` §2.1: the team page lists "Mukul Kumar, Founder & CEO;
**Vivek Pal, Co-founder & CTO**", and git history shows two more people added and later removed
(Manjeet Mehra "Co-Founder & Acting Director", Lochan Pokkali). The commit-concentration point is
fair. "Bus factor one" as a description of the company is not, and `03` never mentions that the
₹5-lakh bridge it does cite is blocked on "DIR-12 and **Manjeet's share transmission**" — i.e. an
unresolved shareholder, which is a materially different governance problem from a solo founder.

---

## 3. What was missed entirely

### 3.1 Sectors and players with no coverage

| Missing | Why it should have been there |
|---|---|
| **Mining and primary extraction** | §1.1. The founder asked for it in writing. |
| **Agrochemicals as a market** | UPL, PI Industries, Coromandel appear only as Indian R&D data points. Syngenta, Bayer CropScience, FMC, Adama, Sumitomo Chemical Ag are absent. Agrochem is the closest analogue to pharma process chemistry with a cheaper regulatory path (CIB&RC/EPA/EFSA, not FDA), documented pain (Chinese dumping, EU renewals, patent cliffs), the same promoter-controlled Indian buyers, and — unlike API nitrosamines — firms that the corpus already shows *buying route development* (`india-sector` §6: Coromandel "developed commercial-scale processes for **5 technicals/intermediates** and lab-scale for **11** … 6 developed for CDMO customers"). It was never evaluated as an alternative beachhead. |
| **Flavour, fragrance, cosmetics, food ingredients** | Givaudan (CHF 7.47bn, 23.4% EBITDA), IFF, Symrise, Croda, Elementis are described in `specialty-cdmo` §8 as the formulation-led model with the sector's best margins and *no GMP burden* — INCI/GRAS/food-contact instead. Never considered as a vertical. |
| **Catalysis as a business** | Johnson Matthey, BASF ECMS, Clariant Catalysts, Albemarle-Ketjen, Topsoe, Axens, Honeywell UOP appear only in passing. `assets/strategy-docs.md` records that the founder's own AtomInt work **decided catalysis-first on 2026-07-16** — "polynuclear, genuinely multireference metal sites (the part a cheap classical oracle cannot commoditize)". `03` neither adopts nor refutes that prior decision. |
| **Water treatment, mining reagents, oilfield, electronics cleaning** | Ecolab, Solenis, Kemira, Nalco — the highest-frequency reformulation market in chemicals. Absent. |
| **Instrument and consumable vendors as *customers*** | Agilent, Waters, Bruker, Mettler are mapped as a razor/blade business extracting rent. Nobody asked whether the buyer for a predicted-spectrum or method-development product is the vendor, not the lab. |
| **Insurers and standards bodies** | `scaleup-manufacturing` §11 says "Regulators, **insurers** and internal safety committees require DSC/ARC data". Insurers never appear again — not as gatekeepers, not as customers, not as a liability constraint on shipping protocols. |

### 3.2 Data sources named in the dossiers and dropped from `02`

Free, bulk, and named by the corpus as high-value — with no module in the eighteen:

- **Global Energy Monitor Global Chemicals Inventory** — "**868 chemical plants, 80 countries, 751
  owners**… location, ownership, primary + secondary products, feedstocks. Free, cite GEM"
  (`chem-majors` §4.1). `02` has `site` and `site_product` as core tables and budgets **12 days for
  `parivesh_in` (India only)** with no global plant layer at all.
- **Eurostat PRODCOM + COMEXT** — production sold in physical volume and value by 8-digit code, per
  EU country. The only public physical-production series for Europe. Absent.
- **EPA Chemical Data Reporting** — US production/import volumes by chemical and site. Named in
  three dossiers; appears only as a phrase inside `epa_industrial`'s endpoint cell, with no
  acknowledgement that the current cycle covers **CY2020–2023** and the next is **2028**.
- **EDINET (Japan), DART (Korea), HKEX, SSE/SZSE** — §1.5. No module.
- **EU Industrial R&D Investment Scoreboard** — `data-sources` calls it "the single best free source
  for 'what is this chemical company's R&D actually worth'"; `rnd-economics` flags it 403 and says
  "re-check". No module, no substitute.
- **CEFIC Facts & Figures** — the source of `01`'s own €10.4bn / €635bn headline. No module.
- **USGS Mineral Commodity Summaries** — free annual PDFs, parseable in seconds. No module.
- **SEC Form SD (conflict minerals)** — "names actual smelters/refiners in a company's supply chain.
  **Underused and highly structured**" (`materials-sector` §6). No module.
- **ISO/IEC 17025 accreditation scopes** (NABL, A2LA, UKAS, ANAB, DAkkS) — `lab-operations` §7 Tier 2:
  "**Scraping these gives you a global map of protocol → lab that can physically execute it, with
  method-level granularity. I am not aware of anyone having built this.** It is the closest thing to
  an 'execution layer index' and it is free." `02`'s `instrument` table has
  `evidence_kind = 'accreditation_scope'` **in its enum** and no module produces it. `03` never
  mentions it at all.
- **FDA inspection classifications, Form 483s, Warning Letters** — "the single best proxy for 'will
  this CDMO pass'" (`specialty-cdmo` §10). `02`'s `site` table declares
  `last_inspection_class VARCHAR -- 'NAI','VAI','OAI'` and **no source writes it**.
- **Open Targets (CC0), AACT (a free live PostgreSQL mirror of all of ClinicalTrials.gov), DepMap,
  BindingDB, UniChem, Guide to Pharmacology, DrugCentral, DailyMed** — `pharma-discovery` §7 Tier 1
  in full. `02` takes the ClinicalTrials REST API and skips AACT, which is strictly better for bulk.
- **Organic Syntheses** — "**independently checked, reproducible procedures — the gold standard of
  executable protocol text**" (`specialty-cdmo` §10) — and **protocols.io** (free API, versioned,
  DOI'd, CC-BY). The two highest-quality protocol corpora in the corpus, absent from a pipeline plan
  whose stated purpose is protocol generation.
- **NIST Chemistry WebBook, CSB investigation reports, CAMEO Chemicals** — named by
  `scaleup-manufacturing` §9 and by `03` §6.3 as model inputs. No module.
- **ToxValDB v9.7.0 (249,071 records / 41,855 chemicals), ToxRefDB v3.0, DSSTox bulk** — "the single
  richest free tox-endpoint corpus in existence and it is trivially bulk-downloadable"
  (`regulatory` §4). `epa_industrial` covers the CTX API, not these Figshare bulk sets.
- **Kononova (19,488) and He (29,900) text-mined inorganic synthesis recipes** — "the closest
  existing public analogue to what DeepRealm wants to generate" (`materials-sector` §6). Absent.
- **Federal Register API, EUR-Lex, regulations.gov, EMA medicine XLSX** — `regulatory` §4 Tier 1, and
  the explicit basis of `03`'s own model (a) ("reproducible from the Federal Register API, EUR-Lex
  and data.europa.eu"). No module.
- **AEC-Q100/Q101/Q200 (free from aecouncil.com) and JEDEC JESD22/47/94 (free with registration)** —
  `materials-sector` §7 pipeline opportunity #1, explicitly free and machine-readable: "*The AEC and
  JEDEC documents are free and machine-readable — a qualification-test knowledge graph can be built
  from them at zero data cost.*" Absent.
- **India, beyond BSE**: DGFT/TRADESTAT, ICEGATE, GeM, CPPP, ChemIndia registry, GPCB XGN/OCEMS,
  CPCB CEPI, CDSCO/SUGAM, IP India InPASS. `02` has `bse_reports` and `parivesh_in` only. The "India
  is the channel" thesis in `03` §3(f) has almost no pipeline behind it.

And one deferral justified by an obstacle the corpus says is gone:

> `02` §2: "**Deferred with a reason, not forgotten.** ECHA direct — Azure WAF returns 403 to curl
> *and* to the Internet Archive crawler; route via `data.europa.eu`…"

`chem-majors` §4.1: "**ECHA CHEM** … Free; **full bulk download of registered-substance factsheets**
available (**full list downloadable as of 2026-02-12**); also released in pools."

### 3.3 The one asset both audits call "the working precedent" and neither synthesis builds

`assets/operations-pipeline.md` §11, on `outreach/.wf/`:

> "**This is the working precedent for 'generate synthesis recipes and experimental protocols.'** The
> pattern — *structured input row → agent with web tools → pasted ground-truth capability brief →
> JSON-schema-constrained output → independent QA phase → targeted correction sweep with an explicit
> deny-list of things that don't exist* — is exactly the control loop a recipe/protocol generator
> needs, and it demonstrably caught real hallucinations."

§15 of the same dossier: "That control loop is **the piece worth rebuilding first**." Measured
results: 83 agents, 76 targets, 76/76 dossiers, 70 clean / 7 flagged, all 7 resolved.

`assets/product-surface.md` §7 independently names the same shape in the product: `report_generator.py`
+ `insights.py` is "**the nearest existing thing to a 'synthesis recipe / experimental protocol
generator'**", and `web/src/app/api/copilot/route.ts` is "a working agentic tool-calling loop
(`MAX_STEPS = 8`) whose tools are real backend calls, with a system prompt that forbids inventing
numbers."

`02` builds a pure data warehouse with no agent harness whatever — the only trace is the
`llm_extracted_span` provenance tier. `03` mentions the "claim-audit ledger" and never the harness.
The two independent audits agree on what to build first; the build plan does not contain it.

### 3.4 The protocol representation question is never asked

`lab-operations.md` §5 catalogues **XDL 2.0** (the only DSL that "describes *chemistry as a program*",
with its full step vocabulary, blueprints, equivalents-based scaling), **SiLA 2** (gRPC + protobuf +
reference SDKs in three languages), **AnIML**, **ISA-Tab**, **Allotrope** — and concludes: "A
DeepRealm protocol object should compile down to **XDL** for the chemistry, **SiLA 2** calls for the
devices, and **ISA-Tab/AnIML** for the record."

`candidate-to-reality.md` §D.5 names the gap: "There is no XDL for solid-state ceramics, no XDL for
formulation, no XDL for biology. And there is **no published per-step error rate for LLM-generated
protocols anywhere**."

`assets/ml-repos.md` §7.6 names the design already on disk: "**the typed-operator MDP design**
(`policy-rl/DESIGN.md`) — a synthesis recipe is a sequence of typed, hard-masked operators. Reuse the
`validate → apply → refresh_derived` contract and the '**illegal actions never mutate state**' rule
for protocol generation."

`specialty-cdmo.md` §6 gives the fourteen content classes a protocol must carry to be executable by a
CDMO. `scaleup-manufacturing.md` §10 gives seven (A–G) for a route.

None of `XDL`, `SiLA`, `AnIML`, `ISA-Tab`, `Allotrope` or the typed-operator design appears anywhere
in the three synthesis documents. The founder's stated half #2 is "generate synthesis recipes and
experimental protocols that bring a simulation down to reality in actual physical labs" — and the
synthesis never decides what a protocol *is*, as an object.

### 3.5 Failure modes never raised

- **Data-protection law over the 269,774-row personal-data corpus.** Named researchers, affiliations,
  inferred emails, cold outreach into the EU and UK. No mention anywhere of India's **DPDP Act 2023**,
  GDPR Art. 6/14, ePrivacy, or CAN-SPAM. `02` §7.1 forbids email guessing on *accuracy* grounds and
  never mentions lawfulness. The irony is sharp: `product-surface` records that
  **deeprealm.in today markets DPDP Act 2023 compliance as a product feature** while the researcher
  database has no stated legal basis.
- **Export control over DeepRealm itself.** `rnd-economics` §6.1 mentions it once — "export control
  (relevant for you: quantum hardware access and Indian entity status)" — and drops it. An Indian
  entity using IBM Quantum, generating routes through regulated chemistry, and shipping structures
  into the EU/US touches EAR, EU dual-use Annex I, the Australia Group, CWC Schedules and India's
  SCOMET. `reagent-catalog` §7 catalogues all of these as gates on *candidates* and never as gates on
  the company.
- **Liability and insurance for a shipped protocol.** `03` §4 concedes "A wrong protocol wastes a
  campaign, or hurts someone" and answers with a falsification plan. No dossier mentions professional
  indemnity, MSA limitation-of-liability clauses, or the fact that `scaleup-manufacturing` §11 says a
  computed thermal number is "**a triage tool, never a *basis of safety***". A CDMO's procurement asks
  for a certificate of insurance before it asks for physics.
- **The IBM account as a single point of failure.** `repo-census` §8.3: "if the IBM account lapses,
  the flagship result becomes unverifiable." Also unchecked: whether an Indian commercial entity's IBM
  Quantum terms permit using results in a paid customer deliverable.
- **Revenue lumpiness on the sell side.** `specialty-cdmo` documents Syngene **−16% in a quarter** on
  one client's absence and Neuland swinging ₹293cr → ₹514cr → ₹440cr → ₹776cr across FY26 — "the
  clearest public illustration that CDMO revenue is **campaign-lumpy, not subscription**". `03`
  recommends selling into exactly that layer and models no cash-flow consequence.
- **The `kanad/applications/` liability.** `assets/ml-repos.md` §4.3 documents 4,149 lines
  (drug_discovery, materials_scout, catalyst_optimizer, alloy_designer) that fabricate outputs —
  `_find_hbonds()` returning invented residue contacts, `confidence=0.95` hardcoded,
  `pose=np.zeros((10,3))`, aspirin's SMILES as a fallback for any molecule, `_passes_quick_filter()`
  → `return True  # Placeholder`, a TAM claim of "$170–285M/year" in `__init__.py`, all under a
  function logging "*Using REAL quantum SQD for binding (NOT PLACEHOLDER!)*" and a docstring claiming
  "Binding Affinity: <1 kcal/mol error (vs SwissADME ~3)". It is deleted from the working tree and
  **recoverable from git**. `03` §1.2 lists `adme_calculator.py` and the 49× claim and omits this
  entirely — the largest single body of fabricated-capability code in the estate.
- **Other live external claims not swept.** `product-surface` §5.1 records the Y Combinator
  application asserting "**a proprietary database of 848,671 mapped researchers**" (against a
  measured 269,774), "$1M in revenue (2026)" with no paying users, and a "$2B Series A mega-round"
  plan; `assets/strategy-docs.md` §9 records `me.md`'s "**first person to simulate antimatter
  molecules on a quantum computer**" as UNVERIFIED. `03`'s "Stop doing, this week" list catches the
  49× and the 400–500K and misses all of these.
- **A live doctrinal contradiction.** `PHILOSOPHY.md` — copied byte-identically into six repos
  including a crypto-trading one — says "Subspace bitstring methods (SQD, QSCI) are … **unsuitable
  for what we build. Reject them in our methods stack.**" `03` §2.4 builds the entire credibility
  argument on SQD. Both cannot be house doctrine, and `strategy-docs` §9 flags this explicitly. `03`
  does not resolve it.

---

## 4. Where the analysis is promotional rather than evidential

### 4.1 The company is already running a different business, and `03` treats it as a typo

`assets/product-surface.md`, headline finding, first paragraph:

> "The DeepRealm marketing site *has already been torn down*: on **2026-08-29** `origin/main` of
> `deeprealmweb` was force-replaced with a static **voice-AI** marketing site, and **deeprealm.in
> today serves 'deeprealm — sovereign voice ai'** (collections/sales/support calling for Indian
> NBFCs)"

That is twelve days before the pivot brief. It has a pricing page with three named tiers, a stated
4-week pilot→production timeline, DPDP/RBI/TRAI-DLT/IRDAI compliance framing, and a "live in
production" hero badge.

`03` §4 states the discipline counterargument: "Between January and September 2026 you started at
least **eight substantial programmes** — Kanad, the RL module, DiracLab, AtomInt, Chroma, Dewar/MOST,
QGNN, Kohn — and finished none to revenue." It omits `miracle` (15,325 LOC of quantum crypto
trading, `repo-census` #17) and it omits the voice-AI business **running on the company's own primary
domain right now**. The count is at least ten, and the tenth is live.

`03`'s only reference to it is a housekeeping bullet in "Stop doing, this week":

> "…and take the draft to-do notes off the live deeprealm.in pricing page."

A strategy document that treats an active, differently-named, differently-marketed business at
`deeprealm.in` as a copy-editing task is not pressure-testing the pivot. It is helping it avoid the
only question that actually matters first: **which company is this, and who is working on it?** Every
time-to-revenue estimate in `03` §3 assumes an answer that has never been stated.

### 4.2 The counterargument is staged and then disarmed

`03` §4 makes the case against, well, and then concedes nothing that changes the recommendation.
"The discipline point is correct and the pivot does not fix it. Nothing fixes it except a single
first problem narrow enough to finish" — which is the recommendation. There is no scenario anywhere
in the document under which the correct answer is *don't*. No condition is named under which the
founder should take a job, licence or sell the framework, run the voice-AI business instead, or stop.
A pressure test that cannot fail is a pitch.

### 4.3 "What is real" is an inventory of strengths; the register of live false claims is missing

`03` §1.1 reads: "not scaffold and not marketing", "**This is genuinely good scientific software**",
"**An engineering-honesty culture, in code**", "Most people at this stage do not have it."

The engineering-honesty claim is defensible for `tests/RESULTS.md`, the NO-MOCK-DATA commit and the
`ExperimentalBadge` component. It is not a fair summary of a corpus that also contains: the
`applications/` fabrication layer, the YC application's 848,671 and $1M, the `framework` README's
"96.5% (441/457) production-ready" against zero committed tests, the antimatter priority claim, and
`PHILOSOPHY.md` pasted into a crypto repo. Presenting the honesty as an asset while omitting the
inventory of claims still in circulation is the promotional move. The two belong in the same section.

### 4.4 The thesis and the admitted largest unknown are the same object

`01` §0 asserts the answer: "the scarce, monetisable artefact is the same thing — **a complete,
costed, sourced, hazard-classified, change-controlled process package**". §8 monetises it: "**The
money sits between a candidate and a qualified, change-controlled, shipping product** — in the
process-development 40%, the tech-transfer 15–20%, the +30–40% of change orders…"

§9 admits: "What a chemical company will pay for a *route* … There is **no public comparable
anywhere** … the single most commercially important gap."

The document's central claim and the document's confessed largest unknown are the same thing. That is
allowed — but then it must be written as a hypothesis, with the test attached, not as a finding in
bold in the first paragraph.

### 4.5 "Nobody has built this," seven times, in a corpus that lists who sells it

The phrase or its equivalent appears for: the identifier crosswalk, the buyability oracle, the
qualification-requirements graph, the accreditation index, the deal-terms ledger, the "will a CDMO run
this" screen, and the auto-generated tech-transfer dossier. The same corpus documents that **Reaxys
ships an MCP endpoint and a flat-file licence**; **PharmaCompass sells DMFs, CEPs, GMP inspections,
API prices and India export price data**; **Citeline/Cortellis sell the competitive-landscape
product**; **Industrial Info Resources sells project-level capex and turnaround schedules**;
**NexantECA monitors 2,100 plants monthly**; **GlobalData holds 13,000+ plant profiles**.

"No free version exists" and "nobody has built this" are different claims. The synthesis uses the
second where the evidence supports only the first.

### 4.6 `02`'s invariants cannot hold under `02`'s own schedule

`02` §8, invariant 3: "**Every scoring component ships a coverage assertion; a component whose input
is <60% populated fails CI.**"

`makeability` (§4.1) needs: precursor availability (module #13, month 3+), route precedent (#5,
month 1), a **PFAS + DEA List I/II + EU Reg 273/2004 Cat 1–4 + India NDPS Schedule A + CWC Schedule
1–3 structural gate** (**no module, no SMARTS library, no budget line anywhere**), TSCA/REACH status
(#10, with ECHA deferred), and effluent load per kg (**no source**). `opportunity` (§4.2) needs
concall transcripts (no module), an open PFAS docket (no module — the Federal Register API is not in
the plan), and `site_product` (which depends on the plant layer that isn't built).

On `02`'s own delivery schedule, both flagship scores would fail CI at nearly every component on the
day they are written. And invariant 6 — "Every source module commits one real captured page as a
fixture" — cannot be satisfied for ECHA, MolPort, Chemspace or Volza, all of which `02` itself
records as auth- or WAF-gated.

The controlled-substance gate deserves its own line. `reagent-catalog.md` §7 explains why it is hard:
Scitegrity CS2 "evaluates **Markush/generic statements and analogue clauses**, not just named
compounds, so it catches 'a novel analogue of a scheduled substance' which a name/CAS lookup misses
entirely", and it is commercial. `02` writes `if ctx.controlled.matches(cand.smiles): return 0` and
never says where `ctx.controlled` comes from. For a system that will emit synthesis routes, an
unimplemented controlled-substance screen is not a backlog item.

### 4.7 The kill rule is applied circularly

`03` §6: "**every pipeline must have a named consumer inside the business within 90 days of its first
row, or it is killed.** Three survive that test today… The plant-capacity graph, the PARIVESH capex
regression and the **qualification-requirements graph** are all genuinely valuable and all fail it
right now."

The three killed are the three that the dossiers rate highest and that serve a *different* vertical
(materials). The three spared are the three that serve the vertical `03` had already chosen. The rule
is sound; its application here selects for the conclusion rather than testing it.

### 4.8 The only positive commercial signal in the corpus is suppressed

`03` §4: "Twenty-two personalised emails produced zero recorded replies. **The evidence you have
*generated*, as opposed to researched, is uniformly negative.**"

`assets/strategy-docs.md` §3, hypothesis H4:

> "| H4 | 'Painkiller': attach to multireference failure, not sell a tool | `kanad_painkiller_strategy.md`
> | **2 conversions (Sirohiwal, Dutta), 1 refusal (Singh)** out of a targeted push | **The one thing
> that converted** |"

And the mechanism, quoted in the same dossier: "Prof. Sirohiwal did not evaluate Kanad as an option;
**he recognised it as relief for active spaces he cannot currently reach, and moved immediately
toward collaboration.**" Prof. Singh's refusal is equally informative: "DFT already solves his
problem, so Kanad was a choice with no pain behind it."

That is a 2-for-3 conversion rate on a targeted, pain-first motion with a named mechanism and a named
negative control — the single most useful commercial datum in the entire corpus. `03` omits it,
declares the generated evidence "uniformly negative", and then invents a new sales motion (ICH M7
assessments to CDMO regulatory groups) rather than extending the one that demonstrably worked. That
is not scepticism; it is a conclusion looking for support.

---

## 5. The ten highest-value follow-up research tasks, ranked

Ranked by (decision unblocked) ÷ (cost to answer). Tasks 1, 2 and 4 should start this week.

**1. Price discovery on the actual deliverable. Five phone calls, not research.**
Ask three providers what a nitrosamine / mutagenic-impurity risk assessment for one API route costs
today and who signs for it (a European M7 consultancy, an Indian CRDMO's regulatory affairs group, a
tox CRO). Ask two Indian CRDMOs (Sai Life, Neuland, Aragen) what they currently pay for external
route-scouting or impurity work per programme, and whether it comes out of R&D or QA. This is the
corpus's own #1 unknown — "no public comparable anywhere" — and `03` §3's entire ranking floats on
it. Two weeks. Unblocks: whether the business exists at all.

**2. Prior-art audit of computational nitrosamine potency and formation — before any code.**
Systematic search (Reaxys/SciFinder trial, Google Scholar, FDA and EMA dockets, Lhasa publications,
the ICH M7 Q&A) for existing DFT/QM α-hydroxylation-barrier models, existing formation-propensity
models, and the FDA's CPCA derivation and validation set. Establish: (i) has the barrier calculation
already been published; (ii) does it correlate with CPCA; (iii) what N of NDSRIs with assigned
categories actually exists — because `03`'s 90-day test presumes that N without ever counting it. If
a published model already tracks CPCA, one week of searching saves a quarter. This is the check `03`
skipped while applying it ruthlessly to everyone else.

**3. Rebuild `01`'s tables on one dated FX source and one financial pipeline.**
Adopt the ECB/Frankfurter rate already in the corpus; recompute every INR figure; replace aggregator
market caps with `dei:EntityCommonStockSharesOutstanding` × a dated close for SEC filers; backfill
R&D from `companyfacts` for Linde, Air Products, LyondellBasell, DuPont, Celanese, Huntsman; and add
**EDINET + DART** modules to reach Shin-Etsu, Murata, TDK, Kyocera, Resonac, SUMCO, LG Chem, POSCO.
One engineer-week. Converts `01` from internally directional to externally quotable, and gives the
pipeline a maintenance path for its own document.

**4. A one-page memo answering "which company is this?"**
Facts to gather, not opinions: the voice-AI business's real status (pilots, customers, revenue, who
builds it, time allocated); the cap-table blockers (DIR-12, Manjeet's share transmission); the
co-founder's role and commitment; cash runway in months; and whether the MoA object clause covers
either direction. Every estimate in `03` §3 assumes an answer nobody has written down, and the
corpus's own discipline warning — "*the constant temptation to broaden before a region is mastered.
One region at a time, or we lose*" — cannot be acted on until this exists.

**5. Evaluate agrochemical process chemistry as the alternative beachhead, against the same four criteria.**
UPL (2.95% R&D, 1,000+ R&D staff, 3,200 patents, 43 plants), PI Industries (2.91%, 572 scientists,
200 PhDs, CSM for Japanese innovators, 44 patents filed), Coromandel (5 technicals + 11 lab-scale
processes commercialised in one year, "4 GLP samples submitted to CDMO customers"), plus
Syngenta/Corteva/FMC/Adama. Cheaper regulatory path, documented pain, the same promoter-controlled
single decision-maker, and — unlike API nitrosamines — buyers the corpus already shows purchasing
route development. Three days of desk work to decide where the 90-day test should run.

**6. Build the free global plant/site layer that `02` skipped.**
GEM Global Chemicals Inventory (868 plants, 751 owners) + EPA CDR + TRI + EU ETS installation-level
verified CO₂ + EEA Industrial Emissions + Eurostat PRODCOM, resolved onto `site`. Entirely free, all
bulk, roughly 8–10 engineer-days against PARIVESH's 12. It makes `site_product`,
`opportunity.capability_fit` and `opportunity.timing` computable — none of which they are today — and
demotes PARIVESH from sole source to enrichment.

**7. Get a written licence opinion on ChEMBL share-alike, GNoME, and CAS-derived identifiers, before writing code.**
Two dossiers contradict each other on GNoME (CC BY vs CC BY-NC) and `02` makes it a hard export gate.
ChEMBL is **CC BY-SA 3.0** and `02` makes it the Wave-0 substance backbone — share-alike is viral on
derived databases, and `02` §7.3 treats only non-commercial as a legal incident. CAS RNs scraped from
PubChem synonyms are correctly flagged proprietary, but the crosswalk that contains them is described
as the product. One lawyer's paragraph per item. The cost of skipping this is an unsellable
deliverable.

**8. Make the protocol-representation decision, in writing, with the arithmetic done.**
Choose between XDL 2.0 (solution-phase organic only, Cronin-adjacent, incompletely open), a
DeepRealm typed-operator algebra (the `policy-rl` design, transferable per `ml-repos` §7.6), SiLA 2
for device calls, and plain eCTD 3.2.S.2.2 prose for a human reader — and state what each *cannot*
express, against `specialty-cdmo` §6's fourteen mandatory content classes and
`scaleup-manufacturing` §10's A–G. Model it on `dirac-lab/docs/encoding_decision.md`, the document
`ml-repos` calls "the most intellectually honest artifact in this entire audit" precisely because it
concluded its own anchor metric was unreachable. This is the missing centre of both synthesis
documents.

**9. Build the label-quality gate and the evaluation set before the model.**
Port the `qgnn-hypothesis` geometry-consistency probe — near-identical inputs must have
near-identical labels; if the closest-pair / farthest-pair |Δy| ratio ≈ 1 the labels are noise — as a
standing gate on every labelled batch entering the pipeline. It killed a chlorophyll modelling effort
by data audit rather than by failed training, and it is cheap and decisive. Then construct the
held-out benchmark `03` §5 presumes exists: published NDSRIs with FDA-assigned CPCA categories, the
documented root causes (valsartan, ranitidine, metformin, rifampin, varenicline), and the
forced-degradation literature, with a pre-registered decision rule. `candidate-to-reality` §C.2:
"there is **no published per-step error rate for LLM-generated protocols anywhere** — which means
**anyone who builds the eval set defines the metric for the field**." The eval set is publishable
whether or not the model works, and it is the cheapest credibility artefact available.

**10. Compute the cost of goods of DeepRealm's own product.**
How many transition-state searches, at what active space, at what wall-time, at what $/molecule, to
screen one API route's impurity space? Anchors already in the corpus: CH₄ at 16 qubits = 20 minutes
on a laptop; `kohn` is 61–78× slower than PySCF with a GPU path that cannot run cc-pVDZ; the Dewar
work deferred broken-symmetry NEB on compute cost. One week with PySCF/ORCA on a rented GPU node
produces the number. Until it exists, "deliverable-priced" is a slogan and every margin in `03` §3
is unfalsifiable.

**Runners-up, so they are not lost:** the accreditation-scope harvest as an execution-layer index
(free, nobody has built it, and `02`'s schema already has the enum value); the FDA 483 / Warning
Letter corpus as a protocol-risk model; the DPDP/GDPR basis for the 269,774-row researcher corpus;
rebuilding the `outreach/.wf/` agent fan-out harness as the recipe generator's control loop; and
defining the materials/formulation tech-transfer package, which `specialty-cdmo` says "may be a
product in itself".

---

## 6. Contradictions to resolve before anything is quoted externally

| # | The conflict | Where |
|---|---|---|
| 1 | ₹88 vs ₹95 vs ₹95.44 per USD, same week | `01`/`03` hdr vs `ai-incumbents` hdr vs `scaleup` hdr |
| 2 | Sun Pharma ₹4.63 lakh cr = $46.8bn (implies ₹98.9) | `01` §2.4, `pharma-discovery` §4 |
| 3 | Chemicals R&D "1.9–3.3%" vs 0.43–3.3% computed | `01` §0/§7 vs `rnd-economics` §1.1 |
| 4 | DuPont R&D $531m/7.8% vs $193m/2.82% | `01` §2.1 vs `rnd-economics` §1.1, `materials-sector` §2 |
| 5 | BASF 9,000 vs 10,000 R&D staff; 898 vs 1,159 patents | `01` §7 vs `chem-majors` §3.6 vs `rnd-economics` §1.3 |
| 6 | Enamine 173 vs 169 protocols | `01` §4 vs `03` §2.1 vs four dossiers |
| 7 | GNoME CC BY-NC vs CC BY | `02` §7.3, `data-sources` §3 vs `candidate-to-reality` |
| 8 | China share of Indian API imports: ~70% asserted vs unsourced-2016 | `feedstock-supply` §1.4 vs `india-sector` §3 |
| 9 | Brenntag gross margin 25.0% vs 25.3% | `01` §2.2 vs `chem-majors` §3.5 |
| 10 | ZINC-22 size: 37B vs 37B+ vs **54.9B** | `data-sources`, `candidate-to-reality` vs `feedstock-supply` §4.1 |
| 11 | Shin-Etsu market cap $67.8bn vs ~$71bn; Avantor $5.67bn vs $10.0bn | `chem-majors` vs `materials-sector`; `reagent-catalog` §9 (flagged, never resolved) |
| 12 | Sinopec FY2025 chemicals loss: RMB −14.58bn vs −19.9bn (36% apart) | `chem-majors` §5.1, carried into `01` §9 unresolved |
| 13 | SQD "reject in our methods stack" vs SQD as the wedge | `PHILOSOPHY.md` vs `kanad_painkiller_strategy.md`, flagged in `strategy-docs` §9 |
| 14 | "Dedup genuinely sound" vs "delete `cross_reference()`, HIGH severity" | `03` §1.1 vs `02` §0 bug #1 |
| 15 | ECHA "WAF-blocked, deferred" vs "full bulk download available 2026-02-12" | `02` §2 vs `chem-majors` §4.1 |
| 16 | Researcher corpus: 269,774 vs 400–500K vs **848,671** (in the YC application) | `repo-census` §4.2 vs `market-research.md` vs `product-surface` §5.1 |

---

## 7. What this review did not check

Stated so it is not mistaken for coverage:

- I read the 22 dossiers and the three synthesis documents. I did **not** re-verify any external
  source, re-run any code, re-poll the IBM job IDs, or query any of the APIs named. Every
  contradiction above is *internal* to the corpus.
- I did not read `assets/quality_report_reconstructed.json` (49,889 bytes) in full, only the
  narrative account of it in `assets/operations-data.md` §3.6.
- I read `assets/operations-data.md` and `assets/kohn-dft.md` in part, not in full — enough to check
  the claims `03` makes about them, not enough to audit them.
- I have not checked whether the market-cap aggregator figures in `01` §2 are individually right.
  `chem-majors` §0 already warns they carry no as-of stamp and should be used "for *rank ordering*,
  not for valuation work". `01` repeats that warning in its header and then prints them in six
  tables anyway.
- I have not assessed whether the nitrosamine recommendation is *wrong*. I have assessed that the
  case made for it is not evidenced to the standard the same documents apply to everyone else's
  claims. Those are different findings, and only the second one is established here.
