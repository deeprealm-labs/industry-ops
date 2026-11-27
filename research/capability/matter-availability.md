# THE MATTER AXIS
### What forms of matter are actually obtainable — in the ground, in the market, and in space
**DeepRealm Labs capability dossier · compiled 2026-09-11 · FX: US$1 = ₹95.51, £0.7397, A$1.3947 (open.er-api.com, 2026-09-11)**

Scope: this closes the gap flagged in `synthesis/00-gaps.md` §"Mining and primary extraction" — *"the founder asked for it in writing"*, zero hits for `mining`, `ore body`, `reserve`, `assay`, `ISRU`, `USGS` across the three synthesis documents. It extends, and does not repeat, `industry/materials-sector.md` §5 (rare earths, gallium, graphite/Li/Co) and `industry/reagent-catalog.md` (the buyable layer).

Primary source for all production, reserve and price data below unless otherwise stated: **USGS Mineral Commodity Summaries 2026, Version 1.3, May 2026** — fetched in full (17.6 MB PDF, `pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf`, HTTP 200, 2026-09-11) and parsed locally. All 2025 figures are USGS estimates (`e`) unless marked.

---

## 0. Bottom line

1. **Crustal abundance predicts almost nothing about availability.** Gallium is 17.5 ppm in the upper crust — 625× more abundant than silver — and world production is 900 t/yr against silver's 26,000 t/yr, because Ga has no ore mineral and exists only as a 0.007% impurity in bauxite. The correct availability variable is **annual flow (t/yr)**, not stock.
2. **The binding constraint on any material design is annual production, not price.** A candidate containing 1 wt% scandium cannot address a market larger than ~8,000 t/yr of finished material, because world Sc production is 80 t/yr. That is a hard, computable veto, and it is cheap to evaluate — one lookup, one multiply — before any SQD calculation runs.
3. **Six elements are effectively single-country monopolies** (computed HHI > 6,000 from USGS 2025 production): gallium 9,804; niobium 8,652; magnesium metal 7,499; tungsten 6,255; graphite 6,114; and the heavy rare earths (separation, not mining). A design that needs these is a design that needs Beijing's or Brasília's permission.
4. **Space resources are a 2040 consideration, not a 2026–2029 one.** The total mass of extraterrestrial material processed into a usable product to date is **122 grams of oxygen** (MOXIE, 16 runs, ended 2023-08-07). Total returned sample mass across all missions is of order a few hundred kilograms. Nothing in ISRU changes a terrestrial materials-design decision this decade. It belongs in the dossier as a scored *zero*, not as an opportunity.
5. **India's own critical-minerals state capacity is small and was just cut.** The National Critical Mineral Mission line in Demand No. 69 (Ministry of Mines) was **budgeted ₹410.00 crore for FY2025-26 and revised down to ₹90.00 crore** (≈US$9.4 M) — a 78% cut — against ₹440.00 crore budgeted for FY2026-27. Total Ministry of Mines net expenditure BE 2026-27 is ₹3,806.45 crore (≈US$398 M), of which GSI establishment is ₹1,018.29 crore. *Source: Union Budget 2026-27, Notes on Demands for Grants, Demand No. 69, p. 239.* A one-to-three person team should not plan around Indian state critical-minerals money arriving on schedule.

---

## 1. The element ledger

### 1.1 Production, concentration, price, criticality

HHI below is **computed by this dossier** as Σ(country share of world mine/refinery production × 100)², from USGS MCS 2026 country tables for 2025e. It is not published by USGS. Interpretation: <1,500 unconcentrated; 1,500–2,500 moderate; >2,500 concentrated; >5,000 a de facto duopoly or monopoly.

| Element | World prod. 2025e | Leading producer (share) | **HHI (computed)** | Price 2025 (US$/kg) | UCC abundance | US NIR | USGS'25 | EU CRM | India'23 |
|---|---:|---|---:|---:|---:|---:|:--:|:--:|:--:|
| **Gallium** (low-purity) | 900 t | China 99.0% | **9,804** | 580 (import UV) | 17.5 ppm | 100% | ✔ | ✔ | ✔ |
| **Niobium** | 112,000 t | Brazil 92.9% | **8,652** | 26 (FeNb) | 12 ppm | 100% | ✔ | ✔ | ✔ |
| **Magnesium** (smelter) | 1,100,000 t | China 86.4% | **7,499** | — | 1.50 wt% | >75% | ✔ | ✔ | — |
| **Tungsten** | 85,000 t | China 78.8% | **6,255** | ~48 (W in conc.) | 1.9 ppm | >50% | ✔ | ✔ | ✔ |
| **Graphite** (natural) | 1,800,000 t | China 77.8% | **6,114** | — | (C, n/a) | 100% | ✔ | ✔ | ✔ |
| **Vanadium** | 110,000 t | China 74.5% | **5,965** | 11.07 (V₂O₅) | 97 ppm | 41% | ✔ | ✔ | ✔ |
| **Cobalt** | 310,000 t | DR Congo 74.2% | **5,729** | 46.30 | 17.3 ppm | 79% | ✔ | ✔ | ✔ |
| **Platinum** | 170,000 kg | South Africa 70.6% | **5,248** | 38,580 | 0.5 ppb | 89% | ✔ | ✔ | ✔ |
| **Rare earths** (mine) | 390,000 t | China 69.2% | **5,054** | see §1.2 | ΣREE ~150 ppm | 67% | ✔ | ✔ | ✔ |
| **Nickel** | 3,900,000 t | Indonesia 66.7% | **4,601** | 15.00 | 47 ppm | 41% | ✔ | ✔(SRM) | ✔ |
| **Fluorspar** | 10,000,000 t | China 60.0% | **4,078** | — | (F 557 ppm) | 100% | ✔ | ✔ | — |
| **Strontium** | 450,000 t | Iran 55.6% | **3,916** | 0.16 (celestite) | 320 ppm | 100% | ✔ | ✔ | ✔ |
| **Beryllium** | 430 t | USA 53.5% | **3,615** | 1,600 (BeCu alloy) | 2.1 ppm | net exp. | ✔ | ✔ | ✔ |
| **Palladium** | 190,000 kg | Russia 44.2% | **3,458** | 35,365 | 0.52 ppb | 57% | ✔ | ✔ | ✔ |
| **Tantalum** | 2,500 t | DR Congo 52.0% | **3,284** | 220 (Ta in Ta₂O₅) | 0.9 ppm | 100% | ✔ | ✔ | ✔ |
| **Chromium** | 51,000,000 t | South Africa 45.1% | **2,649** | — | 92 ppm | 79% | ✔ | — | — |
| **Antimony** | 110,000 t | China 36.4% | **2,616** | 55.12 | 0.4 ppm | 91% | ✔ | ✔ | ✔ |
| **Zircon** | 1,200,000 t | Australia 33.3% | **2,007** | 1.80–1.90 (/kg zircon) | Zr 193 ppm | <25% | ✔ | — | ✔ |
| **Iron ore** (usable) | 2,600,000,000 t | Australia 37.7% | **2,003** | 0.089 | Fe 3.92 wt% | — | — | — | — |
| **Lithium** | 290,000 t (Li content) | Australia 31.7% | **2,024** | 9.00 (Li₂CO₃); ≈47.9 /kg Li | 24 ppm | >50% | ✔ | ✔ | ✔ |
| **Potash** | 49,000,000 t K₂O | Canada 30.6% | **1,765** | 0.60 (MOP) | K 2.32 wt% | 92% | ✔ | ✔ | ✔ |
| **Zinc** | 13,000,000 t | China 31.5% | **1,580** | 3.29 | 67 ppm | 73% | ✔ | — | — |
| **Tin** | 290,000 t | China 24.5% | **1,437** | 35.27 | 2.1 ppm | 77% | ✔ | — | ✔ |
| **Copper** | 23,000,000 t | Chile 23.0% | **1,207** | 10.80 | 28 ppm | 57% | ✔ | ✔(SRM) | ✔ |
| **Phosphate rock** | 250,000,000 t | China 44.0% | ~2,300† | — | P 655 ppm | 16% | ✔ | ✔ | ✔ |

† Phosphate HHI recomputed to include China's 110 Mt, which the automated table parse missed; treat as approximate.
UCC = upper continental crust, **Rudnick & Gao (2014)**, *Treatise on Geochemistry* 2nd ed. Vol. 4 Ch. 4.1, DOI 10.1016/B978-0-08-095975-7.00301-6. R&G state ±30% or worse for many trace elements; do not over-read the third significant figure.

### 1.2 Byproduct and minor-metal prices (2025 averages, US$/kg, MCS 2026)

| Element | 2025 price | World production 2025e | Note |
|---|---:|---:|---|
| Germanium metal | **4,100** (GeO₂ 2,500) | not reported | +106% YoY on metal; USGS: "global production data were limited" |
| Scandium metal (99.999%) | **5,200** | ~80 t (capacity >90 t) | Sc₂O₃ powder **640**; China leading producer |
| Rhenium metal | **2,600** (APR 2,300) | 81 t | +91% YoY; Russia 86% of *mine* Re-in-Mo |
| Hafnium, unwrought | **3,800** | (with Zr) | was 781 in 2021 — 4.9× in four years |
| Thallium metal | **9,300** | tiny | |
| Indium | **370** (US warehouse) | 1,100 t | China 69% of refinery output |
| Tellurium | **120** (US), 150 (EU) | 1,000 t | +61% YoY; China 80% |
| Selenium | **28** (US) | ~9,000 t (partial) | |
| Terbium oxide | **1,010** | — | Heavy-REE; 100% Chinese separation |
| Lutetium oxide | **888** | — | |
| Dysprosium oxide | **239** | — | |
| Neodymium oxide | **73** / NdPr oxide 69 | — | |
| Praseodymium oxide | **74** | — | |
| Gadolinium oxide | **30**; Europium 27; Holmium 70; Erbium 46; Ytterbium 15 | — | |
| Lanthanum oxide | **1.00**; Cerium oxide 1.71; Samarium oxide 2.82 | — | the "cheap" light REEs |
| Yttrium (Y₂O₃ 5N) | **9**; Y metal 40 | — | US NIR 100% |
| Rhodium | **186,474** ($5,800/tr.oz) | ~24 t globally | |
| Iridium | **141,462** ($4,400/tr.oz) | ~7–8 t/yr *[UNVERIFIED — USGS does not publish separate Ir mine production; US imports were 2,200 kg in 2025]* | |
| Ruthenium | **22,184** ($690/tr.oz) | — | +53% YoY, driven by HDD and chemical catalysis |
| Gold | **106,097** ($3,300/tr.oz) | — | |
| Silver | **1,222** ($38/tr.oz) | 26,000 t | |
| Helium, Grade-A | **~67/kg** ($12/m³, US base price 2025) | 81 M m³ US sales | surcharges are posted *on top of* base price |

### 1.3 The elements a design should avoid, and the number that justifies it

| Element | The disqualifying number |
|---|---|
| **Ir** | ~7–8 t/yr world production; $141,462/kg. A 1 wt% Ir loading means a $1,415/kg raw-material floor and a global material ceiling of ~800 t/yr at 10% of world Ir supply. |
| **Rh** | $186,474/kg — the most expensive element in industrial use. 2025 price rose 24% YoY. |
| **Ru** | +53% in one year (2024→2025) on hard-disk and catalyst demand. Price signal says the market is inelastic. |
| **Pt** | HHI 5,248, South Africa 70.6%, US NIR 89%, deep-level mining with chronic electricity disruption (USGS: SA output −9% in 2025). |
| **Sc** | **80 t/yr world production.** Produced *exclusively* as a byproduct of Ni and Ti process streams. Recycling: "None." No independent supply response is possible. |
| **Ga** | China 99.0%, HHI 9,804, US primary production zero since 1987, NIR 100%, price +30% YoY to $580/kg. Old-scrap recycling: "none." |
| **Ge** | China leading producer, US NIR >50%, metal price 1,187 → 4,100 US$/kg in four years (3.5×). |
| **In** | 1,100 t/yr; China 69% refinery share; NIR 100%; recovery is entirely from Zn residues, so supply is set by zinc demand, not indium demand. |
| **Te** | 1,000 t/yr world total. Recycling from CdTe modules is real but "limited"; a 1 GW/yr CdTe line is already a material fraction of world supply (see §2.2). |
| **Co** | DRC 74.2%, HHI 5,729. Add artisanal-mining due-diligence exposure (SEC Form SD conflict-minerals regime). |
| **REEs** | Mining HHI 5,054, but the real chokepoint is separation/metallisation/magnet-making at ~90% Chinese (`materials-sector.md` §5). Tb, Ho, Lu are 100% Chinese-separated. April-2025 Chinese export controls on Sm/Gd/Tb/Dy/Lu/Sc/Y remain in force. |
| **He** | Non-renewable on human timescales; escapes to space when vented; US base price $12/m³ with surcharges; imports 47% Canada, 28% Qatar. A process design that consumes helium is a process design with a structurally rising, supply-shocked input. |

---

## 2. Three formulas a design engine can actually evaluate

### 2.1 Enrichment factor — "does an ore for this even exist?"

    E(e) = g_ore(e) / C_UCC(e)

where `g_ore` is typical exploited head grade and `C_UCC` the upper-crust abundance. Measured values:

| Element | Typical head grade | C_UCC | **E** |
|---|---|---|---:|
| Al (bauxite, 45% Al₂O₃) | 23.8 wt% Al | 8.15 wt% | **2.9×** |
| Fe (DSO/pellet feed) | 60 wt% | 3.92 wt% | **15×** |
| Cu (porphyry) | 0.5 wt% | 28 ppm | **179×** |
| Li (spodumene 1.5% Li₂O) | 0.70 wt% Li | 24 ppm | **292×** |
| REE (Mountain Pass, 7% TREO) | 7 wt% | ~150 ppm ΣREE | **~470×** |
| Au | 1 g/t | 1.5 ppb | **667×** |
| Ir (PGM reef, Ir ≈5% of 4 g/t PGM) | 0.2 g/t | 0.022 ppb | **~9,100×** |

**Reading:** E is a direct proxy for the energy and capital intensity of supply, and for how brittle it is. Elements with E > 300 are hosted in a handful of geologically improbable deposits. Skinner's mineralogical-barrier argument (1976) applies: below ~0.1 wt% crustal abundance most of an element sits substituted into common silicates, not in a discrete mineral, so once the discrete-ore deposits are worked out the energy cost of extraction jumps by one to two orders of magnitude. There is no smooth supply curve past that point.

### 2.2 Deployment ceiling — the one that kills candidates

For a target material deployed at `M` tonnes/yr containing mass fraction `m_e` of element `e`:

    M_max(e) = f · P(e) / m_e            [tonnes of finished material per year]

with `P(e)` = world annual production (t/yr) and `f` = the share of world supply you can plausibly claim. **Use f = 0.05 for a startup, f = 0.30 as the absolute physical ceiling for a mature global industry.** Above f ≈ 0.05 you are the price.

Worked examples, all with USGS 2026 production:

| Design | m_e | P(e) | M_max at f=0.05 | M_max at f=0.30 |
|---|---:|---:|---:|---:|
| Sc-stabilised alumina, 1 wt% Sc | 0.01 | 80 t/yr | **400 t/yr** | 2,400 t/yr |
| Ir-containing OER catalyst, 5 wt% Ir | 0.05 | ~7.5 t/yr | **7.5 t/yr** | 45 t/yr |
| CdTe PV, Te at ~50 t/GW *[intensity approximate]* | — | 1,000 t/yr | **1.0 GW/yr** | 6.0 GW/yr |
| NdFeB magnet, 30 wt% (Nd+Pr+Dy) | 0.30 | NdPr from 390,000 t/yr TREO, of which NdPr ≈20% | **13,000 t/yr** | 78,000 t/yr |
| Nb-microalloyed steel, 400 ppm Nb | 4×10⁻⁴ | 112,000 t/yr | **14 Mt/yr** | 84 Mt/yr |

The Nb row is the important one: **Nb has the worst HHI in the whole table (8,652) and is still not a constraint**, because the loading is 400 ppm. Concentration risk and quantity risk are independent axes. Score them separately.

### 2.3 Raw-material cost floor — exact, and it costs nothing to compute

    C_floor = Σ_e ( m_e · price_e )      [US$/kg of finished material, elemental basis]

This is a rigorous *lower bound*: it ignores conversion, purification, yield, forming and QC, all of which only add. It is the single most useful early filter because it is exact arithmetic on a table you already have. Empirically, for specialty chemicals and advanced materials the delivered price is typically **3–30× C_floor**; for bulk commodities 1.2–3×. Reject any candidate whose C_floor already exceeds the target market's price point.

Example: a 5 wt% Ir / 95 wt% TiO₂ electrode. C_floor = 0.05 × 141,462 + 0.95 × ~3 = **$7,076/kg**. Against a PEM-electrolyser cost target of order $100–300/kW, this is disqualifying before any electronic-structure calculation is run.

---

## 3. Primary extraction — who actually holds the matter

### 3.1 Market capitalisation, 2026-09-11 (stockanalysis.com last close; FX above)

| Company | Listing | Market cap | US$ equiv. | What it actually supplies |
|---|---|---:|---:|---|
| BHP | NYSE:BHP | $221.89 B | 222 | Fe ore, Cu, met coal, Ni, potash (Jansen) |
| Rio Tinto | NYSE:RIO | $171.49 B | 171 | Fe ore, Al/bauxite, Cu, B (Rio Tinto Borates ≈ world's other Boron source), Li (Rincon/Jadar) |
| Glencore | LON:GLEN | £70.39 B | ~95 | Cu, Co, Zn, Ni + the world's largest metals **trading** book |
| Vale | NYSE:VALE | $65.31 B | 65 | Fe ore, Ni, Cu, PGM byproduct |
| Anglo American | LON:AAL | £42.56 B | ~58 | PGMs (Amplats), Cu, Fe ore, diamonds, polyhalite |
| SQM | NYSE:SQM | $20.43 B | 20 | Li (Atacama brine), iodine (world #1), K, specialty nitrates |
| Albemarle | NYSE:ALB | $14.08 B | 14 | Li, bromine, refining catalysts |
| Lynas Rare Earths | ASX:LYC | A$14.46 B | ~10.4 | The only significant **non-Chinese** separated NdPr; Mt Weld + Kuantan + Kalgoorlie |
| MP Materials | NYSE:MP | $9.11 B | 9.1 | Mountain Pass bastnäsite; US heavy-REE separation build-out (DoW $150 M loan) |
| Sibanye-Stillwater | NYSE:SBSW | $8.93 B | 8.9 | PGMs (SA + Montana), Au, Li/Ni diversification |
| **Coal India** | NSE:COALINDIA | ₹2.63 T | 27.5 | ~80% of Indian coal; the largest single Indian mining balance sheet |
| **Hindustan Zinc** | NSE:HINDZINC | ₹2.51 T | 26.3 | Zn, Pb, **Ag** (India's silver producer); Vedanta group |
| **Vedanta** | NSE:VEDL | ₹1.05 T | 11.0 | Al, Zn, Cu, Fe ore, O&G |
| **NMDC** | NSE:NMDC | ₹724.89 B | 7.6 | Iron ore (Bailadila, Donimalai) — India's largest iron-ore miner |
| **Hindustan Copper** | NSE:HINDCOPPER | ₹510.06 B | 5.3 | The only Indian integrated copper-ore miner |
| **IREL (India) Ltd** | unlisted PSU | — | — | **State monopoly on Indian monazite → rare earths.** Units: OSCOM, Chavara, Manavalakurichi, Aluva; a Rare Earth Extraction Plant and a "Rare Earth Theme Park" (Bhopal) under implementation. India mined 2,900 t REO in 2025 — 0.74% of world. |
| Codelco, Norilsk Nickel, Ganfeng | state / RUS / SHE | — | — | Codelco: Chile state Cu. Norilsk: Ni + world's largest Pd. Ganfeng: Li chemicals. |

### 3.2 Reserve-reporting standards — free, SEC-filed, and full of engineering data

Three CRIRSCO-family codes govern what a miner may publicly claim:

- **JORC Code 2012** (Australasia) — *effective 20 December 2012*, mandatory for ASX/NZX. Classifies Mineral Resources as Inferred → Indicated → Measured, and Ore Reserves as Probable → Proved; every public statement must be signed by a named **Competent Person**. PDF free at jorc.org (1.18 MB, fetched 2026-09-11).
- **NI 43-101** (Canada, CSA) — Qualified Person; technical reports filed on SEDAR+.
- **SEC Regulation S-K subpart 1300** (US, mandatory for fiscal years from 2021) — replaced Industry Guide 7. Requires a **Technical Report Summary (TRS)** filed as **Exhibit 96.x** to the 10-K/20-F for each material property.

**Why this matters operationally:** SEC TRSs are free, full-text-searchable, and contain grade–tonnage tables, cut-off grades, metallurgical recoveries and process flowsheets. Verified live via the EDGAR full-text-search API (`efts.sec.gov/LATEST/search-index`, no key, descriptive User-Agent required):

- Query `"Technical Report Summary"` restricted to 2024-01-01 → 2026-09-11 returns **5,050 hits**, of which 1,064 in 10-K, 373 in 20-F, 597 in 8-K.
- Query `"metallurgical recovery" AND "Technical Report Summary"` in 10-Ks since 2025-01-01 returns **101 hits**.
- Sample document pulled: Newmont's **Cadia TRS (EX-96.2, filed 2026-02-19)** — 569 KB, ~529,000 characters of text, containing verbatim: *"Cadia East gold recovery rates are forecast at approximately 80%, copper recovery rates at approximately 86%"*, NSR cut-off methodology, and the named Qualified Person.

That is a free, structured, machine-readable corpus of real metallurgical process data — grades, recoveries, reagent consumptions — which almost nobody in the ML-for-materials world harvests. It is the mining-side analogue of the reaction corpora in `data-sources.md` §2.

---

## 4. Geochemical data sources for a pipeline

All verified live 2026-09-11 from this environment.

| Source | Endpoint | Access | Content / size | Licence |
|---|---|---|---|---|
| **USGS MCS 2026** | `pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf` | HTTP 200, no key | 17.6 MB; ~89 commodity chapters; production, reserves, prices, import sources, NIR, tariffs | US Gov't public domain |
| **USGS MRDS** | `mrdata.usgs.gov/mrds/mrds-csv.zip` | HTTP 200, no key | **25.79 MB zip → 137 MB CSV, 304,632 records, 46 fields** (lat/lon, commodity, deposit type, host rock, alteration, ore controls, production, references). Last-Modified **2022-08-23**. 266,599 US records; then Mexico 4,763, Chile 4,081, Peru 3,055. Top commodities: Au 69,940; sand+gravel 45,837; Cu 25,554; Ag 24,443; Pb 21,373 | US Gov't public domain |
| MRDS live services | WMS `mrdata.usgs.gov/services/mrds`, WFS `.../wfs/mrds` | OGC, no key | subset of fields | public domain |
| **USGS MRData geochemistry** | `mrdata.usgs.gov/general/map-us.html` | free layers | NGDB rock/sediment/soil/concentrate geochemistry, NURE sediment + water, Shacklette soils, SGMC geologic units, magnetic + gravity + gamma-ray (K/U/Th) | public domain |
| **Mindat** | `api.mindat.org/v1/` | **HTTP 401 without token**; free token on registration | ~450k localities, ~6k mineral species *[counts not verifiable in-session — site returns 403 to non-browser clients]* | non-commercial; commercial use needs permission |
| **EarthChem / PetDB 2.0** | `earthchem.org` | free, JS-rendered UI; REST behind it | igneous/metamorphic whole-rock + mineral geochemistry, LEPR/TraceDs experimental phase equilibria | CC-BY, NSF-funded (LDEO) |
| **GEOROC** | `georoc.eu/georoc/new-start.asp` | free (moved from uni-goettingen.de; old host **no longer resolves**) | geochemistry of igneous rocks and mantle xenoliths | free academic |
| **OneGeology** | `onegeology.org` | ⚠ **"After 18 years in operation, the OneGeology Initiative is now closed."** | legacy portal only | — |
| **GSI Bhukosh (India)** | `bhukosh.gsi.gov.in/Bhukosh/Public` | **connection timed out (25 s) from this environment**; `gsi.gov.in` returns an interstitial "Verifying secure session" | NGCM geochemical + geophysical baselines, borehole and mineral-block data | Gov't of India; terms unclear |
| **SEC EDGAR FTS** | `efts.sec.gov/LATEST/search-index?q=...` | free, no key, needs descriptive UA | S-K 1300 TRSs (see §3.2) | public |
| **BGS World Mineral Statistics**, **IEA Critical Minerals Data Explorer**, **UN Comtrade** | see `materials-sector.md` §6 | free | already covered — do not rebuild | — |

**Practical note:** MRDS is frozen (USGS ceased systematic updates in 2011) and Bhukosh is not reachable from a generic cloud host. For a one-person pipeline, MRDS-CSV + MCS-PDF + EDGAR-FTS is the whole viable stack: three files, no keys, ~180 MB, parseable in minutes with `curl` + `pdftotext` + `csv`.

---

## 5. In-situ resource utilisation and space — an honest zero for this decade

**Lunar regolith.** Composition is well characterised from Apollo and Luna samples. *Lunar Sourcebook* (Heiken, Vaniman & French, 1991), Ch. 8 §8.3.1, verbatim: *"Oxygen concentrations are nearly constant at about 45% (by weight) in all common lunar materials"*; *"Silicon is still second, at 21%. Aluminum is third at about 13% for the highlands, although only about 5% for the maria. Calcium is next, at about 10% for the highlands and 8% for the maria. Iron contributes about 6% to the highlands, but 15% to the maria. Magnesium comes next at 5.5% for both types… the average Ti concentration exceeds 1% and may be as high as ~5% in the maria."* The regolith is therefore a plausible source of **O, Si, Fe, Al, Ti, Mg** and nothing else at scale. Chang'e-5 (2020) returned 1,731 g of ~2.0 Ga mare basalt, confirming young, high-FeO, intermediate-Ti volcanism (Li et al., *Nature* 2021, DOI 10.1038/s41586-021-04100-2; Che et al., *Science* 2021, DOI 10.1126/science.abl7957).

**Lunar water.** LCROSS detected water in the Cabeus ejecta plume (Colaprete et al., *Science* 330, 2010, DOI 10.1126/science.1186986) — the quantitative basis for all polar-ice ISRU architectures. It is a *detection*, not a reserve statement; there is no JORC- or S-K-1300-equivalent resource estimate for any extraterrestrial body.

**Mars.** Rocknest regolith (Curiosity CheMin/APXS; Blake et al., *Science* 341, 2013, DOI 10.1126/science.1239505) is basaltic, ~40 wt% amorphous, with perchlorate — chemically a hazard as much as a resource. Jezero crater-floor regolith characterised in JGR Planets 2023 (DOI 10.1029/2022JE007437).

**What has actually flown.** **MOXIE** on Perseverance: solid-oxide electrolysis of atmospheric CO₂. *Total oxygen produced across the entire mission: 122 grams, in 16 runs; peak rate 12 g/hr; purity ≥98%; final run 2023-08-07 produced 9.8 g* (NASA/JPL, 2023-09-06; instrument paper Hoffman et al., *Science Advances* 8, 2022, DOI 10.1126/sciadv.abp8636). Sample return totals are of the same order: OSIRIS-REx returned ~121.6 g from Bennu (2023); Hayabusa2 ~5.4 g from Ryugu; Chang'e-5 1,731 g.

**Asteroids.** Taxonomy: Bus–DeMeo (DeMeo et al., *Icarus* 202, 2009, DOI 10.1016/j.icarus.2009.02.005). C-complex ≈ carbonaceous, hydrated, the target class for water/volatiles; S-complex ≈ silicate/ordinary-chondrite-like; M/X-complex ≈ metal-rich, the notional PGM and Fe-Ni target. NASA's **Psyche** mission (launched 2023-10-13) arrives at (16) Psyche in **2029** and is a *science* mission — it returns data, not mass.

**Verdict for a 2026–2029 plan: score ISRU as 0.** The cumulative extraterrestrial production record is 122 g of gas. No price, no lead time, no purity spec, no supplier, no regulatory path. Where it *does* belong is as a **scientific validation target**: lunar and martian regolith compositions are published, bounded, and small enough that Kanad-class wavefunction treatment of ilmenite reduction (FeTiO₃ + H₂ → Fe + TiO₂ + H₂O) or molten-regolith electrolysis is a legitimate, fundable, publishable computational problem with a real customer (ISRO, NASA STMD, ESA) and *no matter-procurement requirement at all* — an unusually good fit for a compute-only team.

---

## 6. From element to reagent — the buyable layer

The element ledger above sets what is *physically* obtainable. The purchasable layer — catalogs, make-on-demand, purity grades, Indian import duty, controlled-substance screening — is fully covered in **`/home/mk/deeprealm/industry-ops/research/industry/reagent-catalog.md`**. Do not re-derive it. The three facts from that dossier that bind on *element choice* specifically:

1. **Indian import duty on lab chemicals (HSN 9802)** is 70% BCD + 70% AIDC = **140% effective**, unless the actual-user undertaking under Sr. No. 606A keeps it at 10%, and only for packs ≤500 g/500 ml. Any element that must come in as a >500 g pack of a specialty compound falls out of Chapter 98 and is classified under its normal heading — different duty, different paperwork. Budget **+30–45% landed-cost uplift and 2–8 weeks** over US list for anything not held in Indian stock.
2. **Structural screening, not name matching.** Every generated candidate and every retrosynthetic leaf must be screened against DEA 21 CFR 1310, EU 273/2004 + 111/2005, India's NDPS Controlled Substances Order 2013 (acetic anhydride, N-acetylanthranilic acid, ephedrine, pseudoephedrine, anthranilic acid), and CWC Schedules 1–3 — using Markush/analogue-aware logic.
3. **The ASKCOS heuristic, <$100/g, is the buyability threshold** already in use in the field. Combine it with §2.3: a candidate passes the matter filter if `C_floor < $100/g` *and* every element passes the deployment-ceiling test.

Mapping element → purchasable form is a small, finite table, and it is where supply risk actually lands. Examples: Sc is bought as **Sc₂O₃ 99.99%** ($640/kg, 5–100 kg lots) or **Sc metal ingot 99.999%** ($5,200/kg, 1–10 kg lots) — USGS publishes the lot sizes, which is unusual and useful. Tb and Dy are bought as oxides ($1,010 and $239/kg). Ga is bought as 4N/6N/7N metal; the 7N premium over the $580/kg import unit value is where the real electronics cost sits.

---

## 7. THE ELEMENT ADMISSIBILITY FILTER

A computable rejection test that runs in microseconds, before any integral is evaluated. Everything it needs is in the tables above.

### 7.1 Per-element supply-risk index

For each element `e`, with all inputs from MCS 2026 unless noted:

    Ĥ(e) = clip( HHI(e) / 10000, 0, 1 )                                     # concentration
    Ŝ(e) = clip( (8 − log10 P(e)) / 7, 0, 1 )                               # scarcity; P in t/yr, spans 10 → 10^8
    P̂(e) = clip( (log10 price(e) + 1) / 6, 0, 1 )                           # price; US$/kg, spans 0.1 → 10^5
    Ê(e) = 1 if an export control / ban / quota was in force in the last 36 months, else 0
    R̂(e) = 1 − EOL_recycling_rate(e)                                        # 1.0 where USGS says "none"

    SRI(e) = 0.35·Ĥ + 0.25·Ŝ + 0.20·P̂ + 0.10·Ê + 0.10·R̂        ∈ [0,1]

Worked values (rounded):

| e | HHI | P (t/yr) | price ($/kg) | Ĥ | Ŝ | P̂ | Ê | R̂ | **SRI** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Fe | 2,003 | 2.6×10⁹ | 0.089 | 0.20 | 0.00 | 0.00 | 0 | 0.15 | **0.09** |
| Al | — | 7.2×10⁷ | 3.97 | 0.25* | 0.07 | 0.27 | 0 | 0.25 | **0.18** |
| Cu | 1,207 | 2.3×10⁷ | 10.80 | 0.12 | 0.17 | 0.34 | 0 | 0.30 | **0.19** |
| Ni | 4,601 | 3.9×10⁶ | 15.00 | 0.46 | 0.30 | 0.36 | 1 | 0.40 | **0.45** |
| Li | 2,024 | 2.9×10⁵ | 47.9 (Li) | 0.20 | 0.49 | 0.45 | 0 | 0.95 | **0.38** |
| Co | 5,729 | 3.1×10⁵ | 46.30 | 0.57 | 0.49 | 0.45 | 0 | 0.75 | **0.49** |
| Nd | 5,054 | ~7.8×10⁴ | 73 | 0.51 | 0.55 | 0.48 | 1 | 0.99 | **0.58** |
| Ta | 3,284 | 2.5×10³ | 220 | 0.33 | 0.77 | 0.55 | 0 | 0.70 | **0.49** |
| In | ~5,000* | 1.1×10³ | 370 | 0.50 | 0.81 | 0.59 | 1 | 0.99 | **0.60** |
| Te | ~6,400* | 1.0×10³ | 120 | 0.64 | 0.81 | 0.51 | 1 | 0.95 | **0.62** |
| Ga | 9,804 | 9.0×10² | 580 | 0.98 | 0.83 | 0.62 | 1 | 1.00 | **0.85** |
| Sc | ~5,000* | 8.0×10¹ | 5,200 (metal) | 0.50 | 0.99 | 0.69 | 1 | 1.00 | **0.66** |
| Ir | — | ~7.5 | 141,462 | 0.60* | 1.00 | 0.86 | 0 | 0.30 | **0.68** |

\* estimated where USGS does not publish country-level splits; flag in code as `hhi_estimated=True`.

### 7.2 Candidate-level test

Given a candidate material with mass fractions `{m_e}`, a target annual deployment `M` (t/yr) and a target price point `π` (US$/kg):

```python
def admissible(comp, M_target, price_point, f=0.05, sri_cap=0.45):
    # 1. HARD VETO: deployment ceiling
    for e, m in comp.items():
        if m * M_target > f * P[e]:
            return REJECT(f"{e}: needs {m*M_target:.1f} t/yr = "
                          f"{100*m*M_target/P[e]:.1f}% of world production")
    # 2. HARD VETO: raw-material cost floor
    C_floor = sum(m * price[e] for e, m in comp.items())
    if C_floor > price_point:
        return REJECT(f"C_floor ${C_floor:.0f}/kg exceeds price point ${price_point}/kg")
    # 3. SOFT VETO: mass-weighted supply risk
    SRI_mat = sum(m * SRI[e] for e, m in comp.items())
    if SRI_mat > sri_cap:
        return FLAG(f"SRI_mat = {SRI_mat:.2f}")
    # 4. ADVISORY: criticality-list count (0–3) and any single element with SRI > 0.8
    crit = sum(any_list_flags(e) for e in comp if comp[e] > 0.001)
    return ACCEPT(C_floor=C_floor, SRI=SRI_mat, crit=crit,
                  headroom={e: f*P[e]/(m*M_target) for e, m in comp.items()})
```

**Calibration.** With `f = 0.05`, `sri_cap = 0.45`: Fe/Al/Cu/Si/Ca/Mg/Na/K/O/N/C-based designs pass trivially; Li- and Ni-based battery chemistries pass with a flag; anything with >0.5 wt% Ga, Ge, In, Te, Sc, Ir, Rh, or heavy REE fails on the deployment ceiling or the cost floor before the SRI term is even consulted. That is the correct behaviour — the ceiling and the floor are *arithmetic*, the SRI is a *judgement*.

**Report the headroom, not just the verdict.** `f·P(e)/(m_e·M)` is the multiple by which the design could scale before hitting the supply wall. A headroom of 1.2 is a different business from a headroom of 400, and both "pass".

### 7.3 What to encode, and where

A single JSON table of ~60 elements × 8 fields (`P_tpy`, `hhi`, `price_usd_kg`, `price_date`, `nir_pct`, `usgs_crit`, `eu_crm`, `india_crit`, `eol_rr`, `export_control_36mo`) is the entire artefact. It is ~15 KB. It should be refreshed **once a year, in February**, when USGS publishes the next MCS — the extraction is `curl` + `pdftotext -layout` + ~80 lines of Python, demonstrated in this dossier. This is the cheapest defensible capability in the whole DeepRealm stack: it is *adjudication*, which `synthesis/00-gaps.md` already identifies as the defensible layer, applied to matter rather than to energies.

---

## 8. What this means for a one-to-three person team in India

1. **Build the admissibility filter first.** Two days of work, verifiable against a public annual document, and it rejects candidates that no generative model in the field currently rejects — GNoME-style output lists contain Sc/Ir/Te/Hf weight fractions that are physically un-deployable. A cheap, citable contribution.
2. **Design into the elements India actually has.** India is a top-3 world producer of **barite (37%)**, **iron ore (11.9%)**, **chromium (5.9%)**, **graphite (17,000 t)**, **zinc (870 kt via Hindustan Zinc)**, **silver (byproduct of the same)**, **salt (11%)**, **titanium mineral concentrates** (beach-sand ilmenite/rutile via IREL), and **monazite-hosted light REEs**. It is ~100% import-dependent for Li, Co, Ni, Nb, Ta, Ga, Ge, In, Re and the heavy REEs. A candidate built on Fe–Al–Ti–Zn–Ba–Cr–C is a candidate an Indian partner can actually source.
3. **The rare-earth white space is real but narrow.** India mined 2,900 t REO (0.74% of world) through a single state monopoly, IREL, and has no commercial heavy-REE separation. The *computational* opportunity — separation-chemistry thermodynamics for Ln³⁺ extractants, where CASSCF/NEVPT2-grade f-electron treatment is genuinely required and DFT is genuinely inadequate — is a place where Kanad's existing verified capability (exact CI in an active space, SA-CASSCF, SC-NEVPT2) is on the right side of the method boundary. That is a rare alignment of a national priority, a hard-science gap, and an already-built tool.
4. **Do not build a mining-data product.** MRDS frozen since 2011, Bhukosh unreachable, OneGeology closed. Harvest these as *inputs to the filter*, not as a product.
5. **Space is a calculation market, not a supply chain.** 122 grams, total, ever.

---

## Sources

**Primary datasets fetched and parsed 2026-09-11**
- USGS, *Mineral Commodity Summaries 2026*, Version 1.3, May 2026 — https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf (17,646,709 bytes, HTTP 200). Table 6 (Final 2025 Critical Minerals List, 60 entries, published 2025-11-07, **90 FR 50494**); Table 7 (Estimated Salient Critical Minerals Statistics in 2025); per-commodity chapters.
- USGS Mineral Resources Data System — https://mrdata.usgs.gov/mrds/mrds-csv.zip (25,791,223 bytes, Last-Modified 2022-08-23) → 304,632 records, 46 fields. Landing page https://mrdata.usgs.gov/mrds/ ; map services https://mrdata.usgs.gov/services/mrds (WMS 1.3.0), https://mrdata.usgs.gov/services/wfs/mrds (WFS 1.1.0).
- SEC EDGAR full-text search API — https://efts.sec.gov/LATEST/search-index (no key; descriptive User-Agent required). `"Technical Report Summary"` 2024-01-01→2026-09-11 = 5,050 hits.
- Newmont Corp., *Cadia Technical Report Summary*, EX-96.2 to FY2025 10-K, filed 2026-02-19 — https://www.sec.gov/Archives/edgar/data/1164727/000116472726000010/q425ex962cadia.htm
- Government of India, Union Budget 2026-27, *Notes on Demands for Grants*, **Demand No. 69 — Ministry of Mines**, p. 239 — https://www.indiabudget.gov.in/doc/eb/sbe69.pdf
- Ministry of Mines (India), *Critical Minerals for India — Report of the Committee on Identification of Critical Minerals*, June 2023 — https://mines.gov.in/admin/download/649d4212cceb01688027666.pdf (30 minerals: Antimony, Beryllium, Bismuth, Cobalt, Copper, Gallium, Germanium, Graphite, Hafnium, Indium, Lithium, Molybdenum, Niobium, Nickel, PGE, Phosphorous, Potash, REE, Rhenium, Silicon, Strontium, Tantalum, Tellurium, Tin, Titanium, Tungsten, Vanadium, Zirconium, Selenium, Cadmium).
- European Commission, Critical Raw Materials Act — Regulation (EU) 2024/1252, OJ L_202401252; CRM list of 34 materials, with copper and nickel added as strategic raw materials — https://single-market-economy.ec.europa.eu/sectors/raw-materials/areas-specific-interest/critical-raw-materials_en
- JORC Code 2012, effective 20 December 2012 — https://www.jorc.org/docs/jorc_code2012.pdf
- *Lunar Sourcebook: A User's Guide to the Moon*, Heiken, Vaniman & French (eds.), Cambridge UP / LPI, 1991, Ch. 8 "Lunar Chemistry" §8.3.1 and Appendix Table A8.1 — https://www.lpi.usra.edu/publications/books/lunar_sourcebook/pdf/Chapter08.pdf
- NASA/JPL, "NASA's Oxygen-Generating Experiment MOXIE Completes Mars Mission", 2023-09-06 — https://www.jpl.nasa.gov/news/nasas-oxygen-generating-experiment-moxie-completes-mars-mission/
- Market capitalisations, last close 2026-09-11 — stockanalysis.com (BHP, RIO, VALE, MP, ALB, SQM, GLEN.L, AAL.L, SBSW, LYC.AX, NMDC.NS, HINDZINC.NS, VEDL.NS, COALINDIA.NS, HINDCOPPER.NS). FX from open.er-api.com, 2026-09-11.
- OneGeology closure notice — https://onegeology.org/ ("After 18 years in operation, the OneGeology Initiative is now closed.")
- EarthChem / PetDB 2.0 — https://earthchem.org/ ; GEOROC — https://georoc.eu/georoc/new-start.asp ; Mindat API — https://api.mindat.org/v1/ (HTTP 401, token required); GSI Bhukosh — https://bhukosh.gsi.gov.in/Bhukosh/Public (timed out from this environment); IREL — https://www.irel.co.in/

**Literature (DOIs verified via Crossref, 2026-09-11)**
- Rudnick, R.L. & Gao, S. (2014) "Composition of the Continental Crust", *Treatise on Geochemistry* 2nd ed. — 10.1016/B978-0-08-095975-7.00301-6
- Anders, E. & Grevesse, N. (1989) "Abundances of the elements: Meteoritic and solar", *GCA* 53 — 10.1016/0016-7037(89)90286-X
- Hoffman, J.A. et al. (2022) "Mars Oxygen ISRU Experiment (MOXIE) — Preparing for human Mars exploration", *Science Advances* 8 — 10.1126/sciadv.abp8636
- Colaprete, A. et al. (2010) "Detection of Water in the LCROSS Ejecta Plume", *Science* 330 — 10.1126/science.1186986
- Blake, D.F. et al. (2013) "Curiosity at Gale Crater, Mars: Characterization and Analysis of the Rocknest Sand Shadow", *Science* 341 — 10.1126/science.1239505
- Li, Q.-L. et al. (2021) "Two-billion-year-old volcanism on the Moon from Chang'e-5 basalts", *Nature* — 10.1038/s41586-021-04100-2
- Che, X. et al. (2021) "Age and composition of young basalts on the Moon, measured from samples returned by Chang'e-5", *Science* — 10.1126/science.abl7957
- DeMeo, F.E. et al. (2009) "An extension of the Bus asteroid taxonomy into the near-infrared", *Icarus* 202 — 10.1016/j.icarus.2009.02.005
- Glavin, D.P. et al. (2025) "Abundant ammonia and nitrogen-rich soluble organic matter in samples from asteroid (101955) Bennu", *Nature Astronomy* — 10.1038/s41550-024-02472-9
- "Regolith of the Crater Floor Units, Jezero Crater, Mars", *JGR Planets* (2023) — 10.1029/2022JE007437

**Internal cross-references (do not duplicate)** — `research/industry/reagent-catalog.md` (buyable layer, HSN 9802 duty, controlled-substance screening); `research/industry/materials-sector.md` §5–6 (REE/Ga/graphite/Li/Co concentration, export controls, computational materials data); `research/industry/feedstock-supply.md` (petrochemical chain, PRAs, HS codes); `research/synthesis/00-gaps.md` (the gap this closes).

**Explicitly unverified in this session**
- Iridium world annual production (~7–8 t/yr) — USGS publishes no separate Ir mine-production figure.
- Te intensity of CdTe PV (~50 t/GW) — taken as an order-of-magnitude industry figure, not sourced here.
- UNEP IRP (2011) *Recycling Rates of Metals* end-of-life band assignments — resourcepanel.org returned HTTP 403; the `R̂` column above uses MCS 2026 per-commodity recycling paragraphs instead (e.g. Ga old scrap "none"; Sc "None"; Se "Insignificant"; Nb "may have been as much as 20% of apparent consumption"; Ta "as much as 30%"; Co "25% of estimated consumption").
- Mindat locality and species counts — site blocks non-browser clients (HTTP 403).
- NCMM programme-level targets (exploration project counts, recycling capacity, overseas acquisitions) — only the budget line items were obtainable from a primary source; the widely-quoted ₹16,300 crore headline outlay could not be verified against a government document in this session.
