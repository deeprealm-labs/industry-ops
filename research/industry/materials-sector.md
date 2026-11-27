# ADVANCED MATERIALS — Sector Intelligence Dossier

**Prepared for:** DeepRealm Labs (Mukul Kumar, mk@deeprealm.in) — pre-build intelligence base for candidate-discovery + synthesis-recipe systems
**As of:** 2026-09-10 (all market caps and TTM figures quoted at this date unless stated otherwise)
**Scope:** Semiconductors materials, batteries, catalysts, polymers, alloys, magnets, technical ceramics/glass — who physically supplies modern technology, how they operate, and why *qualification*, not discovery, is the binding constraint.
**FX used:** ¥150 = US$1 (Shin-Etsu's own FY2024 convenience rate); other JPY/EUR/KRW/CNY figures left in local currency with approximate USD noted.

---

## 0. Bottom line

The advanced-materials industry is not a discovery business. It is a **qualification, purity-control and capacity-financing business**. A handful of firms — mostly Japanese, German, Belgian, Korean and Chinese — hold near-monopoly positions in narrow slices (silicon wafers, photoresists, CMP slurries, MLCC ceramics, NdFeB magnets, PGM catalysts, LFP/NMC cathode). Their moat is not the molecule; it is (a) 2–10 year customer qualification cycles that lock incumbents in, (b) ppt-level (parts per trillion) impurity control that only decades of process learning delivers, and (c) multi-billion-dollar capex. Shin-Etsu spends **6× more on capex (¥434.6bn) than on R&D (¥73.1bn)**. Carpenter Technology, a $22bn-market-cap aerospace alloy leader, spends **$26.1M/yr on R&D — 0.9% of sales**. ATI spends **0.46%**. The industry does not have a candidate-generation problem; it has a *time-to-qualified-supply* problem.

**Implication for DeepRealm:** a system that only proposes candidates competes for the smallest budget line in the sector. A system that shortens or de-risks *qualification* — predicting impurity/defect signatures, generating scale-up and synthesis protocols, mapping which incumbent spec a new material must beat, forecasting which qualification tests it will fail — attacks the actual cost centre.

---

## 1. Market shape (verified 2025 figures)

| Sub-market | 2025 size | Source |
|---|---|---|
| Global semiconductor materials | **$73.2bn** (+6.8% YoY) | SEMI MMDS, May 2026 |
| — wafer fab materials | $45.8bn (+5.4%) | SEMI |
| — packaging materials | $27.4bn (+9.3%) | SEMI |
| SiC substrates (N-type) | $1.04bn in 2024 (**−9%**, price collapse) | TrendForce |
| Photoresist | ~$5.4bn (2025 est.) | market-research consensus (marketsandmarkets / skyquest) — treat as estimate |
| Chemical distribution (all chemicals) | ~$307bn (2024) | GMInsights |

Two structural facts: (1) the entire *global* materials input to a ~$700bn semiconductor industry is only $73bn — materials are ~10% of chip cost but 100% of chip yield risk; (2) SiC shows what happens when a materials market commoditises — 2024 revenue fell 9% on volume growth because prices collapsed ~30%.

---

## 2. The players — top 15 by strategic weight

All market caps as of **2026-09-10** (stockanalysis.com). Revenue is company fiscal-year unless "TTM".

| # | Company | Mkt cap | Revenue | R&D | What they actually sell | To whom |
|---|---|---|---|---|---|---|
| 1 | **Shin-Etsu Chemical** (TYO:4063) | ¥10.72tn (~$71bn) | FY2024 (to Mar-25) ¥2,561.2bn ($17.07bn); OP ¥742.1bn (**29.0% margin**) | ¥73.1bn ($488M, 2.9%) | 300mm/200mm silicon wafers (Shin-Etsu Handotai), ArF/KrF/EUV photoresist, photomask blanks, synthetic quartz, **NdFeB rare-earth magnets**, silicones, PVC, cellulose ethers | TSMC, Samsung, Intel, Micron, SK hynix; HDD & auto OEMs (magnets); construction (PVC) |
| 2 | **Murata Manufacturing** (6981) | ¥13.70tn (~$91bn) | TTM ¥1.92tn; NI ¥265.5bn | n/d here | MLCCs (**~40% global share**), SAW/BAW filters, inductors, ceramic dielectric powders (in-house) | Apple, Samsung, auto tier-1s, AI server power stages |
| 3 | **Corning** (NYSE:GLW) | $141.4bn | TTM $16.96bn | **$800M** (2025) | Optical fibre & cable, Gorilla Glass, display glass substrates (Gen 10.5), ceramic substrates/DPFs for auto catalysts, pharma glass (Valor) | Verizon (80M+ fibre-mile deal 2027-32), Apple, Samsung Display, BASF/JM (catalyst substrates) |
| 4 | **CATL** (SHE:300750) | ¥1.59tn CNY (~$223bn) | 2025 RMB 423.7bn (+17%); NI RMB 72.2bn (+42.3%) | **RMB 22.1bn (5.2%)** | LFP & NMC cells, Shenxing/Qilin packs, ESS containers; 661 GWh shipped 2025; **39.2% global power-battery share** (SNE) | Tesla, BMW, VW, Ford (LRS licence), Hyundai, grid ESS |
| 5 | **Merck KGaA Electronics / EMD** (ETR:MRK) | €57.7bn group | Electronics FY2025 **€3,515M** (−7.1%); EBITDA pre €833M (23.7%) | group R&D large; segment n/d | Semiconductor Solutions €2,494M (71%) — dielectrics, metal-organic precursors, CMP slurries, deposition materials, Directed Self-Assembly; Optronics €772M (22%) — liquid crystals, OLED, Unity-SC metrology | Every leading-edge fab; display makers. Surface Solutions divested 31-Jul-2025 |
| 6 | **Sumitomo Metal Mining** (5713) | ¥2.74tn (~$18bn) | TTM ¥1.90tn; NI ¥236.8bn | n/d here | Copper/nickel/gold smelting; **NCA cathode** for Panasonic-Tesla cells; battery-grade nickel sulphate; crystal/semiconductor materials | Panasonic Energy, Toyota, electronics |
| 7 | **TDK** (6762) | ¥5.41tn (~$36bn) | TTM ¥2.71tn; NI ¥234.8bn | n/d here | Ferrites & magnetic materials, MLCC, inductors, HDD heads, **~50%+ of small Li-ion polymer cells via ATL** | Apple, smartphone OEMs, auto, AI data-centre power |
| 8 | **Entegris** (NASDAQ:ENTG) | $21.0bn | 2025 **$3,196.6M**; 2024 $3,241.2M | **$329.0M (10.3%)** | CMP slurries & pads, advanced deposition materials, specialty gases, FOUPs, liquid filtration, wafer-handling purity | TSMC, Samsung, Intel, Micron — sold direct into fabs |
| 9 | **Qnity Electronics** (NYSE:Q) | ~$17bn (Dec-25) | 2025 **$4,754M**; 2024 $4,335M | **$354M (7.4%)** | Spun out of DuPont 1-Nov-2025. Semiconductor Technologies 56% (CMP pads/slurries, photolithography, OLED); Interconnect Solutions 44% (laminates, EMI/thermal shielding, Kapton, Pyralux) | Fabs, OSATs, PCB makers, AI server builders |
| 10 | **Kyocera** (6971) | ¥4.50tn (~$30bn) | TTM ¥2.12tn | n/d here | Technical ceramics (alumina, AlN, SiN, zirconia), semiconductor packages, ceramic IC substrates, cutting tools, solar | Semiconductor equipment makers, medical implants, auto |
| 11 | **Resonac** (4004, ex-Showa Denko) | ¥3.04tn (~$20bn) | TTM ¥1.38tn; **Semiconductor & Electronic Materials segment ¥506.3bn (+14%)** in FY2025; back-end materials ¥245.0bn (+17%) | n/d here | CMP slurries, epoxy moulding compounds, die-bonding films, copper-clad laminates, photosensitive dry films, high-purity gases, SiC epi | OSATs (ASE, Amkor), substrate makers, fabs. Leader in **advanced-packaging materials** |
| 12 | **Umicore** (EBR:UMI) | €5.54bn | FY2025 revenues **€3.6bn** (ex-metal) (+3%); adj EBITDA €847M (24.0%) | capex €310M | Catalysis €1,668M (auto three-way + heavy-duty PGM catalysts); Recycling €947M (Hoboken — world's largest complex PM recycler); Specialty Materials €558M; Battery Materials €436M (NMC cathode, EBITDA breakeven) | VW, BMW, Stellantis, PGM miners, electronics recyclers |
| 13 | **Johnson Matthey** (LON:JMAT) | £2.67bn | TTM £12.57bn (incl. PGM pass-through); net −£96M | n/d here | Clean Air (auto catalysts, being sold to Honeywell), **PGM Services** (>180 t PGM-equivalent secondary material processed FY2025), Hydrogen Technologies (CCM/electrolysers), Catalyst Technologies (methanol, ammonia, syngas licences) | Auto OEMs, refiners, ammonia/methanol plant licensees |
| 14 | **Albemarle** (NYSE:ALB) | $14.58bn | 2025 **$5.14bn**; TTM $5.91bn | **$51.4M (2025)** — down from $86.7M in 2024 | Battery-grade LiOH/Li2CO3 (Greenbushes JV, Salar de Atacama, Kings Mountain); Ketjen FCC/hydroprocessing catalysts; bromine flame retardants | LG Chem, Panasonic, Tesla, Albemarle-Ketjen refinery customers |
| 15 | **Carpenter Technology** (NYSE:CRS) | $22.22bn | FY2025 (to Jun-25) ~$2.86bn; adj op income $525.4M | **$26.1M (0.9%)** | Premium melt (VIM-VAR) nickel/cobalt/titanium superalloys, PH stainless, tool steel, medical-grade alloys, soft magnetics. **A&D $1,768.6M = 62%**, Medical $351.2M, Energy $200.3M | GE Aerospace, RTX, Safran, Boeing/Airbus supply chain, orthopaedic implant makers |

**Also material (next tier):**

| Company | Mkt cap | Revenue | Note |
|---|---|---|---|
| SUMCO (3436) | ¥1.07tn | TTM ¥419.3bn; **NI −¥27.7bn** | ~23% of 300mm wafer market; ending 200mm at Miyazaki by late 2026. With Shin-Etsu >50% of global 300mm capacity |
| Tokyo Ohka Kogyo (4186) | ¥998.4bn | TTM ¥265.1bn; NI ¥40.1bn | Photoresist pure-play; ¥20bn Korean resist plant announced (ops 2030) |
| JSR | private (Japan Investment Corp, 2024) | FY-Mar-2024 ¥404.6bn (~$2.9bn), 60.4% overseas | Leading ArF/EUV resist + Inpria (metal-oxide EUV resist). Nationalised to protect a chokepoint |
| Coherent (COHR) | $57.7bn | FY2026 (to Jun-26) **$7,118M**; R&D **$723M (10.2%)** | Optical transceivers, SiC substrates (13.9% share 2024), laser crystals, rare-earth doped fibre |
| Wolfspeed (WOLF) | $1.35bn | FY2025 $757.6M; R&D $175.1M (**23% of sales**) | 33.7% SiC substrate share 2024; Chapter 11 in 2025 — the cautionary tale of capex-financed materials scale-up |
| ATI Inc | $26.83bn | 2025 $4,587.4M; R&D **$21.3M (0.46%)** | Ti/Ni superalloy, ~62% aerospace & defence |
| POSCO Holdings | ₩25.64tn | 2025 ₩69.09tn | Steel + POSCO Future M (cathode/anode; landed ~$470M US anode deal Oct-2025) |
| LG Chem | ₩20.78tn | 2025 ₩45.93tn; **net −₩1.64tn** | NCM cathode (₩3.8tn US cathode contract to Nov-2025→Jul-2029, likely Panasonic/Tesla), separators, petchem |
| SQM | $20.60bn | TTM $6.73bn; NI $1.39bn | Atacama brine lithium + iodine + specialty nutrients |
| Ganfeng Lithium (002460) | RMB 92.2bn | TTM RMB 37.8bn; NI RMB 6.4bn | ~185,000 t LCE sold 2025 (+42.5%). Note: some trade press reported "RMB 230.8bn revenue" — **that figure is wrong by ~6×**; use the filing-based figure |
| BASF | €45.4bn | TTM €61.6bn | Catalysts now under **BASF Environmental Catalyst and Metal Solutions (ECMS)**; also battery cathode (Schwarzheide) |
| Saint-Gobain | €34.98bn | TTM €46.2bn | Ceramics, abrasives, high-performance solutions, glass |
| 3M | $83.8bn | 2025 $24,948M; R&D ~$700M | Fluoropolymers, adhesives, abrasives, thermal interface, optical films |
| Sandvik | SEK 481.7bn | TTM SEK 129.1bn | Cemented carbide, powder metallurgy, Sandvik Coromant tooling |
| DuPont (post-spin) | $17.19bn | 2025 $6,849M; R&D $193M | Water, healthcare, Tyvek — electronics gone to Qnity |
| AMG Critical Materials | €1.11bn | TTM €1.62bn | Vanadium, lithium concentrate, tantalum, silicon metal, antimony |
| MP Materials | — | 2025 $224.4M | Mountain Pass; Independence 3,000 t/yr magnets → +7,000 t/yr "10X" from 2028 = 10,000 t/yr US capacity |
| Linde | — | 2025 ~$34bn | On-site electronic gases; **$1bn Phoenix ASU expansion** announced 2026 |

Privately held / subsidiary but strategically central: **Proterial** (ex-Hitachi Metals, Bain-controlled — NdFeB magnets, specialty steel), **Element Six** (De Beers/Anglo American — synthetic diamond & CVD diamond), **Höganäs** (metal powders, Lindsay Goldberg/FAM), **Panasonic Energy** (Panasonic Holdings subsidiary — 2170/4680 NCA cells for Tesla), **Shintech** (Shin-Etsu's US PVC arm).

---

## 3. How this industry actually operates, day to day

### 3.1 Raw material arrangement
- **Metal pass-through, not metal risk.** Umicore and Johnson Matthey report "revenues" *excluding* the metal value they buy and resell; JM's £12.57bn "sales" collapses to a low-single-digit-billion managed business. PGMs and precious metals are **leased, consigned or tolled** — the refiner never really owns them. Any DeepRealm cost model that treats headline revenue as addressable market will be wrong by 3–5×.
- **Long-term offtake with price floors/ceilings.** Lithium, cathode and anode deals run 3–8 years with volume commitments (e.g. LG Chem's ₩3.8tn US cathode contract runs 15-Nov-2025 → 31-Jul-2029). Cathode is usually priced as *metal cost + conversion fee*, so the cathode maker's real margin is the conversion tolling fee, not the lithium price.
- **On-site gases.** Bulk N2/O2/Ar/H2/He for a fab is not shipped — Linde/Air Liquide/Air Products/Taiyo Nippon Sanso **build, own and operate** air separation units on the fab campus under 15–20 year take-or-pay contracts. Linde is spending **$1bn** on two additional SPECTRA ASUs in Phoenix on top of three existing units.
- **Bulk liquid chemicals** (H2SO4, HF, NH4OH, IPA, TMAH, slurries) go through **SEMI F40 / F41-qualified bulk chemical distribution systems**, with point-of-use filtration and continuous particle/metals monitoring. The chemical supplier is often responsible for the whole delivery loop inside the fab.
- **Purity is the product.** Semiconductor-grade means 5N–7N+ metals purity with individual metal contaminants specified in **parts per trillion**, plus particle counts by size bin. SEMI's M-series (materials/substrates) and C-series (liquid chemicals) define these grades; SEMI F57 governs impurity release from PFA/PTFE wetted parts. A supplier who can make the molecule but not the *purity distribution* is not a supplier.

### 3.2 Running experiments and scaling up
- The R&D ladder is **bench → lab-scale synthesis → pilot line → qualification line → production line**, mapping onto NIST/MGI's four stages (see §4.5). Each rung costs roughly an order of magnitude more than the last.
- Most incumbent "R&D" is **application engineering embedded at the customer**: Entegris, Merck EMD, Resonac and Qnity all staff engineers inside customer fabs to co-develop the material against that fab's specific integration flow. This is why R&D-to-sales ratios look modest (Entegris 10.3%, Qnity 7.4%, Shin-Etsu 2.9%) — the spend is customer-specific, not exploratory.
- **Change control is the dominant operational discipline.** Once qualified, every change to raw material source, plant, route, catalyst batch, filter media, or even shipping container triggers a **PCN (Process/Product Change Notification)** and possible requalification. Certificates of Analysis (CoA) are issued per lot with full traceability. This is why incumbents *can't* casually adopt a better material either — their own customers won't let them.

### 3.3 Delivery and distribution
- **Direct** for the top 20 accounts (fabs, cell makers, OEMs) — often consignment/VMI stock held at the customer.
- **Distributors** for the long tail: Brenntag (~$18.5bn, 2023), Univar Solutions (~$11.5bn), Tricon (~$10.6bn), Nagase (~$6.4bn), IMCD (~$5.1bn), plus Azelis, Helm. Nagase in particular is the channel into Japanese electronics materials.
- **Metals** move through service centres/distributors (Carpenter reports a "Distribution" end-market line of $84.2M) and are cut, tested and certified to AMS/ASTM before reaching an aerospace machine shop.

---

## 4. THE QUALIFICATION PROBLEM — the real barrier

Discovery is cheap and getting cheaper. **Getting designed in is the moat.** Concrete, sourced timelines:

### 4.1 Semiconductors — 2 to 5 years
- Material approval (qualification) by a semiconductor manufacturer **typically takes 2 to 5 years before mass-production adoption** — the single greatest barrier to a new supplier (industry strategy analysis, May 2026).
- The practical entry rule: you must engage **at the launch of the customer's next-generation process development, usually 2–3 years before** that node ramps. Miss that window and you wait a full node.
- Structurally, this locks in supply concentration: even when a Western alternative to a Chinese-sourced input exists, a fab cannot switch without **months of requalification** — by which time the disruption that motivated diversification has usually passed.
- A typical fab equipment purchase order references **more than 20 SEMI standards**. Bulk chemical delivery systems are qualified per **SEMI F41**; component preparation per **SEMI F40**; polymer impurity release per **SEMI F57**.
- Practical consequence: new materials enter through **mature nodes and general-purpose applications first**, then step up to advanced nodes after a supply track record. Almost nobody debuts at N2.

### 4.2 Automotive electronics — 9 to 18 months *after* the material is ready
- **AEC-Q100** (ICs) / **AEC-Q101** (discretes) / **AEC-Q200** (passives): full qualification from start to finish runs **9–18 months**, requiring **3 separate production lots** spaced to demonstrate process stability, each running the full stress matrix — HTOL 1,000 h (~6 weeks), temperature cycling 1,000 cycles (6–8 weeks), plus HAST, THB, ESD, biased HTS.
- Then **PPAP/APQP** under IATF 16949 with the OEM/tier-1. PPAP Level 1 documentation is same-day; higher levels take 2–4 weeks *of paperwork* on top of the physical qualification.
- **Any** significant change to silicon, packaging or test flow after approval requires requalification and customer re-approval.
- Net: from "material works in a lab" to "part shipping in a car" is typically **3–5 years**, and a mid-programme material change is commercially near-impossible.

### 4.3 Batteries — the A/B/C/D sample gauntlet
| Stage | Meaning | Volume | Notes |
|---|---|---|---|
| **A sample** | Cell design intent, prototype tooling | ~100 cells | Capacity, OCV, discharge current, basic safety |
| **B sample** | **Design frozen**, process intent, production tools | thousands of cells | Electro-thermal + ageing models, part-to-part variability, **UN38.3** shipping qualification |
| **C sample** | Final design, series production tools | full-line at controlled rate | Re-runs performance/lifetime/safety. **"Process duration: several months"** |
| **D sample** | PPAP complete, line running at rate | full rate | Commercially deployable |

The killer clause: **"Any changes to chemistry, supply, material pre-processing or production process will reset the cell back to B Sample status and require re-qualification."** A new cathode additive is not a tweak — it is a restart.

Lucid's cell qualification specialist: cell development for automotive "happens years in advance"; qualification takes **several years**. Cell counts escalate roughly: hundreds (R&D screening) → thousands (durability) → 10× more (module/pack) → **100×+ initial R&D volumes** at vehicle production. Representative packs are needed **months before SOP** for fleet, climate and durability testing.

### 4.4 Aerospace — up to 10 years, $2M–$10M per alloy
- Developing a **novel aerospace alloy costs roughly $2M–$10M and can take up to 10 years**, dominated by the design-allowables testing needed for certification.
- The gate is **MMPDS** (Metallic Materials Properties Development and Standardization, Battelle): statistically derived A/B-basis design allowables that FAA/EASA accept. Getting into MMPDS requires hundreds of specimens across heats, orientations, thicknesses and temperatures. MMPDS published its **first-ever additively manufactured alloy specification (Inconel 718) only in 2022** — a decade after AM entered aerospace.
- Then **SAE AMS** specifications (composition ranges, tensile/yield/elongation by section thickness and orientation), **NADCAP** accreditation of the special processes (heat treat, NDT, welding, chem processing), and OEM-specific specs (GE, RTX, Boeing, Airbus each maintain their own).
- Carpenter's 10-K states it plainly: "Many of our products are generally required to meet complex customer product specifications and **often require the materials to be qualified prior to supplying the customer**." That sentence is the entire competitive moat of a $22bn company.

### 4.5 The generic framework — NIST/MGI four stages
NIST's *Quantitative Benchmark for Time to Market (QBTM) for New Materials Innovation* defines four stages with TRL/MRL mapping and a proposed **MatRL** scale:

| Stage | Activity | TRL/MRL | MatRL |
|---|---|---|---|
| **1. Design** (originally "Discovery") | Modelling + bench experimentation → candidate composition identified | TRL 1–3 / MRL 1–3 | MatRL 1 |
| **2. Development** | Lab + pilot-scale synthesis and evaluation → route identified for commercial scale | TRL 4–6 / MRL 4–6 | MatRL 2 |
| **3. Manufacturing** | Production-scale trials, process modification → **standards/specifications established** | TRL 7–8 / MRL 7–8 | MatRL 3 |
| **4. Deployment** | Application-specific tailoring + supporting tech → first commercial application | TRL 9 / MRL 9–10 | MatRL 4 |

NIST's own case studies were **Ferrium M54** (structural steel) and **Gorilla Glass 3** (functional glass). A key finding: the "Discovery" label was wrong — in both real cases the earliest stage was *targeted design from existing data*, not serendipity. **Kanad's simulation stack sits entirely in Stage 1, which is where the least money and the least time are.**

Consensus lab-to-market for a genuinely new material: **10–20 years**; ~20 years from basic research to commercialised product; some argue ~50 years for transformative materials.

### 4.6 What this means strategically
1. **The scarce artefact is not a candidate — it is a qualified spec + a change-controlled process.** Value accrues to whoever can produce, from a simulation, an experimental protocol *and* the predicted qualification evidence package.
2. **Attack the requalification event, not the greenfield.** Fabs and OEMs are forced into requalification anyway by PFAS substitution, export controls, second-sourcing mandates and node transitions. Those are the moments a newcomer's data is welcome.
3. **Enter through mature nodes, non-safety-critical parts, and secondary/recycled feedstock** where the qualification burden is lower.
4. **Medical and aerospace are the slowest but stickiest**; consumer electronics chemistry is the fastest-turning. Battery is in between but resets brutally on any change.

---

## 5. Rare earths, critical minerals and supply concentration

All figures from **USGS Mineral Commodity Summaries 2026** (2025 estimates), retrieved 2026-09-10.

### Rare earths (REO equivalent, metric tons)
| Country | 2024 | 2025e | Reserves |
|---|---|---|---|
| **China** | 270,000 | **270,000 (69%)** | **44,000,000 (~59%)** |
| United States | 45,500 | 51,000 | 1,900,000 |
| Australia | 29,000 | 29,000 | 6,300,000 |
| Burma | 27,000 | 22,000 | NA |
| Thailand | 2,100 | 4,800 | NA |
| India | 2,900 | 2,900 | NA |
| Russia | 2,600 | 2,600 | 3,800,000 |
| Madagascar | 1,400 | 2,700 | NA |
| Brazil | 560 | 2,000 | 11,000,000 |
| Nigeria | 1,500 | 1,500 | NA |
| **World** | **380,000** | **390,000** | **>75,000,000** |

Mining is 69% Chinese; **separation, metallisation and magnet-making rise toward ~90%** (IDTechEx). Global rare-earth magnet demand ~**385,000 t/yr** (2025).

- **US net import reliance:** 67% for RE compounds/metals (2025); **100% for every heavy rare earth**. Import sources 2021–24: China 71%, Malaysia 13%, Japan 5%, Estonia 5%.
- **Heavy REE single-source risk:** terbium 100% China, holmium 100% China, lutetium 100% China, ytterbium 86% China.
- **Prices 2025:** Tb oxide $1,010/kg (from $812 in 2024), Dy oxide $239/kg, NdPr oxide $69/kg, Nd oxide $73/kg, Ce oxide $1.71/kg, La oxide $1.00/kg.
- **Export-control timeline:** Apr-2025 China controls Sm, Gd, Tb, Dy, Lu, Sc, Y; Oct-2025 expands to Eu, Ho, Er, Tm, Yb (all HREE); **Nov-2025 China suspends the October controls for 1 year**; the April controls remain in force with general licences to selected exporters. Also Apr-2025: export restrictions on NdFeB and SmCo magnet materials.
- **US response:** $150M DoW loan for a heavy-REE separation facility at Mountain Pass; $80M loan to a magnet recycler in Marion, IN; $5.1M to a Houston recycler; $465M DFC loan to a Brazilian ionic-clay producer (Nov-2025).

### Gallium — the sharpest chokepoint
- **China = 99% of world primary low-purity gallium.** 2025 production 900,000 kg of ~909,000 kg world total; Chinese capacity **1,600,000 kg**. Only other producers: Japan (3,000 kg) and Russia (6,000 kg).
- **US primary production: zero since 1987.** Net import reliance 100%. Average import unit value **$580/kg in 2025, +30% YoY**. GaAs wafer imports fell 24%.
- Aug-2023 China export controls → **Dec-2024 total ban on gallium exports to the US** → **Nov-2025 ban lifted for one year**. DOE announced up to $6M for domestic gallium recovery R&D; DoW granted $29.9M (DPA Title III) for a Louisiana Ga+Sc recovery demonstration plant.

### Graphite, lithium, cobalt
| Commodity | World 2025e | Top producer | Concentration |
|---|---|---|---|
| Natural graphite | 1,800,000 t | **China 1,400,000 t** | **78%**; US production zero, NIR 100%; imports 2021–24: China 46%, Canada 13%, Mozambique 13%, Mexico 12% |
| Lithium (content) | 290,000 t | Australia 92,000 t | Then China 62,000, Chile 56,000, Zimbabwe 28,000, Argentina 23,000, Brazil 12,000, Mali 9,400. Reserves 37Mt |
| Cobalt | 310,000 t | **DRC 230,000 t** | **74%**; Indonesia 44,000 t and rising fast; reserves 12Mt (DRC 6Mt) |

**India:** 2,900 t REO mined in 2025 (USGS) — under 1% of world — through the state monopoly IREL (India) Ltd. India has monazite-rich beach sands but no commercial heavy-RE separation or NdFeB magnet capacity at scale. This is a genuine white space, though the qualification and purity barriers described above apply in full. (INR context: US$1 ≈ ₹88 in 2026 — approximate, not from a cited source.)

---

## 6. Data sources a pipeline can actually harvest

**Live-verified 2026-09-10** unless marked otherwise.

### Computational / structural materials data (free)
| Source | Access | Content | Verified |
|---|---|---|---|
| **OPTIMADE federation** — `https://providers.optimade.org/v1/links` | Free REST, one query language across providers | **28 registered providers, 21 live, 45 sub-databases, 27,271,308 structures** aggregated | 200 OK |
| **Materials Project** — `https://optimade.materialsproject.org/v1/structures`, `https://api.materialsproject.org` | Free, API key for the native API; CC-BY 4.0 | **154,387 structures** via OPTIMADE; formation energies, band gaps, elastic tensors, phase diagrams, XRD | count verified live |
| **OQMD** — `https://oqmd.org/optimade/v1/` | Free REST + full SQL dump download | **1,407,395 entries**; DFT thermodynamics + structures | count verified live |
| **AFLOW** — `aflow.org` (OPTIMADE + AFLUX) | Free | ~3.5M compounds, ~700M+ calculated properties [count unverified here] | provider listed |
| **NOMAD** — `https://nomad-lab.eu/prod/v1/api/v1` | Free REST, upload-and-share | Largest raw-DFT archive; ingests MP/AFLOW/OQMD | 200 OK |
| **Alexandria** (RUB) | Free OPTIMADE | ~5M PBE/PBEsol/SCAN structures [count unverified] | provider listed |
| **JARVIS** (NIST) | Free | DFT + ML + 2D materials + FF | provider listed |
| **Crystallography Open Database** | Free, public domain, bulk CIF download | ~500k+ experimental structures | 200 OK |
| **OMat24** (Meta FAIR) — HuggingFace `fairchem/OMAT24` | **CC-BY 4.0**; code MIT (`FAIR-Chem/fairchem`) | **110M DFT calculations**; pretrained checkpoints | published |
| **Open Catalyst OC20/OC22/ODAC23** | Free | OC20: **1,281,040 DFT relaxations ≈ 265M single-point evaluations** across surfaces/adsorbates | published |
| **Matbench Discovery** | Free leaderboard | Standard benchmark for stability/formation-energy models | published |
| Materials Cloud, 2DMatpedia, MPDD, Matterverse, TCOD | Free OPTIMADE | Specialist sets | provider list |

### Paid / gated materials + engineering data
- **ICSD** (FIZ Karlsruhe) — experimental inorganic crystal structures; institutional licence.
- **CSD** (CCDC) — organic/metal-organic; listed as an OPTIMADE provider but gated.
- **MPDS** (Materials Platform for Data Science) — paid API, Pauling-File-derived.
- **Ansys Granta MI / Selector**, **Total Materia**, **ASM Materials Data**, **MatWeb** (~180k datasheets, scrapable in practice, licence required for redistribution), **Matmatch** (free supplier-facing).
- **MMPDS** (Battelle) — the aerospace metals design-allowables handbook; paid per seat. **CMH-17** for composites.
- **Standards:** SAE **AMS** (paid per spec), **ASTM** (paid), **SEMI** M/C/F series (paid), **JEDEC** JESD22/JESD47/JESD94 (free with registration), **AEC-Q100/Q101/Q200** (free download from aecouncil.com). *The AEC and JEDEC documents are free and machine-readable — a qualification-test knowledge graph can be built from them at zero data cost.*

### Synthesis, reactions and protocols
- **Open Reaction Database (ORD)** — free, CC-BY, structured reaction records.
- **USPTO reaction corpus (Lowe)** — ~1.8M–3.7M text-mined organic reactions, free.
- **Text-mined inorganic synthesis recipe datasets** (Kononova et al., *Sci Data* 2019: 19,488 solid-state recipes; plus solution-based and precursor datasets) — free on figshare/GitHub. **This is the closest existing public analogue to what DeepRealm wants to generate.**
- **PubChem PUG-REST** — free, no key; throttling is advertised in the `X-Throttling-Control` response header (verified live) — respect ~5 req/s.
- **Reaxys / SciFinder-CAS** — paid, the real industrial corpora (100M+ substances, 60M+ reactions).
- **NIST Chemistry WebBook**, **NIST-ACerS Phase Equilibria Diagrams** (paid), **NIMS MatNavi / PoLyInfo** (free with registration; polymer property data).

### Trade, price and supply-chain concentration
- **USGS Mineral Commodity Summaries** — free annual PDFs at `pubs.usgs.gov/periodicals/mcs2026/`, one per commodity, plus USGS Minerals Yearbook and ScienceBase data releases. **Directly scrapable and parseable — this dossier's §5 was built by curl + pdftotext in seconds.**
- **UN Comtrade API** — `https://comtradeapi.un.org/public/v1/preview/C/A/HS` returns 200 **without a key** for preview queries (verified live); full access needs a free-tier or paid subscription key. HS codes to track: 2805.30 (RE metals), 2846.10/2846.90 (RE compounds), 2853.90/3818.00 (GaAs wafers), 8112.92 (gallium metal), 2504 (graphite), 2836.91/2825.20 (lithium carbonate/oxide), 8505.11 (permanent magnets).
- **USITC DataWeb** (free, registration) — US HS-10 imports/exports. **Eurostat Comext/Prodcom** (free API). **ITC Trade Map** (free tier).
- **BGS World Mineral Statistics** (free), **IEA Critical Minerals Data Explorer** (free), **EU CRM Act list** (free), **DOE Critical Materials Assessment** (free).
- Paid price references: Fastmarkets, Benchmark Mineral Intelligence, Argus, S&P Global Platts, SMM (Shanghai Metals Market — publishes some free daily prices), Asian Metal, CRU, Wood Mackenzie.
- Paid market/capacity data: **SEMI MMDS** and **World Fab Forecast**, **TechInsights**, **Yole Group**, **TrendForce**. Their press releases are free and carry the headline numbers (as used in §1).

### Corporate, financial and filings
- **SEC EDGAR XBRL APIs** — free, no key, requires a descriptive `User-Agent`. `data.sec.gov/api/xbrl/companyconcept/CIK{cik}/us-gaap/{Tag}.json` and `/companyfacts/`. **Verified live** — every US R&D and revenue figure in §2 came from this in one script.
- **EDINET v2 API** (Japan FSA) — `https://api.edinet-fsa.go.jp/api/v2/documents.json` returned 200 live. Covers Shin-Etsu, SUMCO, TOK, Resonac, Murata, TDK, Kyocera, Sumitomo Metal Mining in XBRL.
- **DART OpenAPI** (Korea FSS, free key) — LG Chem, POSCO, Samsung SDI, EcoPro BM, SKIET, L&F.
- **SSE/SZSE/HKEX disclosure portals** — CATL, Ganfeng, Tianqi.
- **SEC Form SD (conflict minerals)** — free, names actual smelters/refiners in a company's supply chain. Underused and highly structured.
- **GLEIF LEI** (free bulk), **OpenCorporates** (paid tiers).
- Scrapable aggregators: stockanalysis.com, companiesmarketcap.com (no official API; used here for market caps).

### Patents and literature
- **USPTO PatentsView API** and Open Data Portal bulk (free; note the `search.patentsview.org` host did not resolve from this environment — use `api.patentsview.org` or the bulk downloads).
- **EPO OPS** (free tier ~4GB/week with registration), **Google Patents Public Data on BigQuery** (free dataset, pay for query compute), **Lens.org** (free non-commercial; paid API).
- **OpenAlex / Semantic Scholar / Crossref / PubMed** — DeepRealm already has this pipeline; the same infrastructure retargeted at materials-science venues (Adv. Mater., Chem. Mater., J. Mater. Chem., Acta Mater., JES) plus patent assignee resolution gives a full innovation graph.

### Regulatory / EHS (matters enormously for "recipe → real plant")
- **ECHA REACH registered substances** (public web database; note `echa.europa.eu` returned 403 to a plain curl — needs browser-like headers or the ECHA dissemination bulk downloads).
- **EPA CompTox Chemicals Dashboard API**, **TSCA Chemical Data Reporting**, **ChemView** — free.
- **PFAS restriction dockets** (ECHA universal PFAS restriction; EPA) — the single largest forced-requalification event in materials right now.
- **FDA DMF list / 510(k) database** — free, for medical-grade materials.

---

## 7. Pipeline opportunities for DeepRealm (concrete)

1. **Qualification-Requirements Graph.** Harvest AEC-Q100/Q101/Q200 (free), JEDEC JESD22/JESD47 (free), IATF 16949 PPAP element lists, UN38.3, ISO 10993, SEMI M/C/F indices (titles/scopes free), AMS spec index. Build a machine-readable map: *material class → application → mandatory test battery → duration → sample count → failure modes*. Nothing like this exists publicly. It converts "here is a candidate" into "here is the 14-month, 3-lot evidence plan and the three tests it will probably fail."
2. **Critical-mineral chokepoint monitor.** Nightly: USGS MCS PDFs (annual), UN Comtrade + USITC DataWeb (monthly HS flows for the ~15 HS codes listed above), Chinese MOFCOM export-control announcements, SEC Form SD smelter lists. Output: per-element concentration index, import-reliance deltas, and an alert when a licence regime changes. Directly monetisable to anyone building in batteries, magnets or compound semis.
3. **Materials-supplier ↔ customer design-in graph.** Join SEC/EDINET/DART segment disclosures + press releases + Form SD + patent co-assignment + job postings to infer which supplier is qualified into which fab/OEM programme. This is the map of where a new material can and cannot enter.
4. **Synthesis-recipe corpus at scale.** Extend the existing OpenAlex pipeline to text-mine inorganic synthesis procedures (precursors, stoichiometry, atmosphere, ramp rates, dwell, milling, calcination) from full-text + patents, seeded by the Kononova/Ceder datasets and ORD schema. Target 10⁶ recipes with provenance. This is the training substrate for a recipe generator and is a defensible asset independent of the model.
5. **Spec-gap engine.** For each incumbent product (e.g. a specific CMP slurry, a KrF resist, an NCA cathode), assemble the public spec envelope from datasheets, SEMI grades, patent claims and CoA-style disclosures. Then score any Kanad-generated candidate against the *actual* spec it must beat, not against a DFT formation energy.
6. **Requalification-trigger watcher.** PFAS dockets, export-control changes, plant closures (SUMCO Miyazaki 200mm exit by late 2026), bankruptcies (Wolfspeed 2025), divestitures (Merck Surface Solutions, JM Clean Air) — each forces customers to open a qualification slot. Selling into an *open* slot is the only realistic go-to-market for a newcomer.
7. **Price/tolling-economics model.** Separate metal pass-through from conversion margin for cathode, PGM catalyst and precious-metal recycling, so candidate economics are computed on the fee, not the headline price.

---

## 8. Where DeepRealm could win

- **Own the "simulation → protocol → qualification evidence" bridge.** Every incumbent's bottleneck is Stage 3 (Manufacturing) and Stage 4 (Deployment) of the NIST framework. Nobody sells software there. Kanad's quantum-chemistry stack is Stage 1 — necessary, not sufficient, and not where the money is.
- **Sell into forced requalification.** PFAS substitution alone will requalify thousands of fluoropolymer, surfactant and etch-chemistry SKUs across semis, medical and auto over the next decade. A system that proposes a PFAS-free candidate *and* its qualification plan has a buyer with no alternative.
- **Recycling and secondary feedstock is the low-qualification-barrier entry.** PGM recycling (Umicore Hoboken; JM's >180 t/yr secondary PGM) and magnet recycling (US DoW-funded recyclers) work with variable feedstock where predictive chemistry has direct value and the qualification burden is far lower than a virgin material.
- **India as a manufacturing base is credible for magnets and battery materials, not for leading-edge semis.** India mines 2,900 t REO/yr with zero heavy separation. Any Indian entrant must solve separation chemistry and 5N+ purity before qualification even begins — which is exactly a chemistry-simulation problem.
- **Free, structured, under-exploited data is abundant.** USGS PDFs, SEC/EDINET/DART XBRL, UN Comtrade, AEC/JEDEC standards, OPTIMADE's 27M structures, OMat24's 110M calculations, Form SD smelter lists. The pipeline expertise DeepRealm already proved on OpenAlex transfers directly.

## 9. Open questions to close next

1. Exact R&D spend for Murata, TDK, Kyocera, Resonac, Sumitomo Metal Mining, SUMCO — pull from EDINET XBRL rather than press coverage.
2. Merck KGaA Electronics-segment R&D (not disclosed separately in the 2025 annual report excerpt).
3. Actual purchased-material cost as % of a fab's or cell plant's COGS — needed to size the addressable value of a materials improvement.
4. Whether Materials Project's native API imposes a hard daily request cap (the terms page is Cloudflare-gated); the OPTIMADE mirror has no advertised cap.
5. Real qualification durations by material class, from primary supplier disclosures rather than trade-press generalisation — best source is supplier investor days (Entegris Investor Day, 9-Nov-2026) and fab supplier-quality manuals.
6. Ganfeng's audited 2025 revenue — trade press reported RMB 230.8bn, which is inconsistent with the RMB 37.8bn TTM from exchange data. Reconcile against the SZSE annual report.
7. India: IREL production/capacity, and whether any Indian NdFeB sintering capacity exists beyond pilot scale.

---

## Sources

**Primary filings and company reports**
- Shin-Etsu Chemical, *Annual Report 2025 — Financial Section* (FY ended 31 Mar 2025): https://www.shinetsu.co.jp/wp-content/uploads/2025/07/Financial-Section.pdf
- Shin-Etsu Chemical IR library: https://www.shinetsu.co.jp/en/ir/ir-data/ir-annual/
- Carpenter Technology, Form 10-K FY2025: https://www.sec.gov/Archives/edgar/data/17843/000001784325000021/crs-20250630.htm
- Carpenter Technology FY2025 results: https://ir.carpentertechnology.com/news-events/news/news-details/2025/Carpenter-Technology-Reports-Fourth-Quarter-and-Fiscal-Year-2025-Results/default.aspx
- SEC EDGAR XBRL company-concept API (Entegris, Corning, Albemarle, 3M, DuPont, Qnity, Wolfspeed, Coherent, MP Materials, ATI): https://data.sec.gov/api/xbrl/companyconcept/
- Merck KGaA Annual Report 2025 — Electronics: https://www.reports.emdgroup.com/en/annualreport/2025/management-report/report-on-economic-position/course-of-business-and-economic-position/electronics.html
- Umicore Full Year Results 2025: https://www.umicore.com/en/media/newsroom/full-year-results-2025/
- CATL 2025 Annual Report release: https://www.catl.com/en/news/6773.html
- Resonac consolidated results 2025: https://www.resonac.com/sites/default/files/2026-02/e_shiryo2025q4.pdf
- Qnity Electronics separation: https://www.qnityelectronics.com/news/qnity-launches-independent-co.html
- Johnson Matthey results and reports: https://matthey.com/investors/financial-results-and-reports
- MP Materials 2025 Annual Report to Shareholders: https://www.sec.gov/Archives/edgar/data/0001801368/000180136826000022/annualreporttoshareholders.pdf

**Market caps / TTM financials (as of 2026-09-10)**
- stockanalysis.com quote pages: /stocks/entg/, /stocks/glw/, /stocks/alb/, /stocks/sqm/, /stocks/cohr/, /stocks/crs/, /stocks/ati/, /stocks/mmm/, /stocks/dd/, /stocks/wolf/, /quote/tyo/4063/, /quote/tyo/3436/, /quote/tyo/6981/, /quote/tyo/6762/, /quote/tyo/6971/, /quote/tyo/4004/, /quote/tyo/4186/, /quote/tyo/5713/, /quote/she/300750/, /quote/she/002460/, /quote/krx/051910/, /quote/krx/005490/, /quote/ebr/UMI/, /quote/lon/JMAT/, /quote/etr/BAS/, /quote/etr/MRK/, /quote/epa/SGO/, /quote/sto/SAND/, /quote/ams/AMG/

**Critical minerals (USGS Mineral Commodity Summaries 2026)**
- Rare earths: https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rare-earths.pdf
- Rare earths (heavy): https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rare-earths-heavy.pdf
- Gallium: https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-gallium.pdf
- Graphite (natural): https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-graphite.pdf
- Lithium: https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-lithium.pdf
- Cobalt: https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-cobalt.pdf

**Market sizing**
- SEMI, *Global Semiconductor Materials Market Revenue Reaches Record $73.2 Billion in 2025*: https://www.semi.org/en/semi-press-release/global-semiconductor-materials-market-revenue-reaches-record-73.2-billion-dollars-in-2025-semi-reports
- TrendForce via Semiconductor Today, SiC substrate 2024: https://www.semiconductor-today.com/news_items/2025/may/trendforce-120525.shtml
- IDTechEx, *Rare Earth Magnets 2026-2036*: https://www.idtechex.com/en/research-report/rare-earth-magnets/1112
- GMInsights, chemical distribution market: https://www.gminsights.com/industry-analysis/chemical-distribution-market

**Qualification**
- NIST, *Quantitative Benchmark for Time to Market (QBTM) for New Materials Innovation: An Analytical Framework*: https://www.nist.gov/system/files/documents/2018/06/26/qbtm_final_analytical_framework_011216.pdf
- Battery Design, *Cell Sample Maturity* (A/B/C/D definitions): https://www.batterydesign.net/cell-sample-maturity/
- Charged EVs, *Battery cell qualification for EVs: Lucid's cell specialist*: https://chargedevs.com/features/battery-cell-qualification-for-evs-lucids-cell-specialist-discusses-the-complicated-process/
- AEC-Q100 timeline and requalification triggers: https://j2sourcing.com/brief/automotive-semiconductors-aec-q-lead-times-ev-demand.html ; https://www.silabs.com/documents/public/application-notes/an1421-aec-qualifications-vs-auto-grade.pdf
- Panasonic on AEC-Q200: https://industrial.panasonic.com/ww/ds/ss/technical/b17
- Semiconductor materials qualification 2–5 years: https://note.com/tanakaconsul/n/nb1baf404aab7?hl=en-US
- Speciality Chemicals Magazine on US fab chemical supply chains: https://www.specchemonline.com/news/feature-article-americas-semiconductor-facilities-are-being-built-speciality-chemical-supply
- Aerospace alloy $2M–$10M / up to 10 years, and MMPDS first AM alloy spec (2022): https://3dprint.com/313116/additive-manufacturing-for-aerospace-standards-as-a-path-forward/ ; https://insidemetaladditivemanufacturing.com/2025/05/23/how-leading-aerospace-companies-benchmark-am-materials-before-they-print/
- AIA, *Recommended Guidance for Certification of AM Components*: https://www.aia-aerospace.org/wp-content/uploads/AIA-Additive-Manufacturing-Best-Practices-Report-Final-Feb2020.pdf
- SEMI Liquid Chemical Standards (F40/F41/F57, M-series): https://www.semi.org/en/products-services/LiquidChemicalStandards ; https://www.semi.org/en/products-services/standards
- Nature Materials, *Accelerating advanced-materials commercialization*: https://www.nature.com/articles/nmat4625
- Works in Progress, *Getting materials out of the lab*: https://worksinprogress.co/issue/getting-materials-out-of-the-lab/

**Data infrastructure (probed live 2026-09-10)**
- OPTIMADE providers dashboard: https://www.optimade.org/providers-dashboard/ ; index: https://providers.optimade.org/v1/links
- Materials Project OPTIMADE: https://optimade.materialsproject.org/v1/structures (154,387) ; native API: https://api.materialsproject.org/docs
- OQMD OPTIMADE: https://oqmd.org/optimade/v1/structures (1,407,395) ; https://oqmd.org/
- NOMAD: https://nomad-lab.eu/prod/v1/api/v1/info
- Crystallography Open Database: https://www.crystallography.net/cod/
- OMat24 dataset (CC-BY 4.0): https://huggingface.co/datasets/fairchem/OMAT24 ; paper: https://arxiv.org/pdf/2410.12771 ; code (MIT): https://github.com/FAIR-Chem/fairchem
- Open Catalyst OC20: https://arxiv.org/pdf/2010.09990
- OPTIMADE spec paper: https://www.nature.com/articles/s41597-021-00974-z
- UN Comtrade API: https://comtradeapi.un.org/public/v1/preview/C/A/HS
- EDINET v2 API (Japan): https://api.edinet-fsa.go.jp/api/v2/documents.json
- PubChem PUG-REST: https://pubchem.ncbi.nlm.nih.gov/rest/pug/
- SEC EDGAR XBRL: https://data.sec.gov/api/xbrl/

**Other**
- Linde $1bn Phoenix semiconductor gas expansion: https://www.linde.com/news-and-media/2026/linde-to-invest-$1-billion-to-support-major-u,-d-,s,-d-,-semiconductor-facility-expansion
- TrendForce on Japanese photoresist investment for 2nm: https://www.trendforce.com/news/2025/11/06/news-japan-ramps-up-photoresist-investment-for-2nm-chips-tokyo-ohka-kogyo-jsr-lead-the-charge/
- Ganfeng 2025 results (trade press; figure disputed — see §2 note): https://autonews.gasgoo.com/articles/news/ganfeng-lithium-2025-net-profit-surges-17777-yoy-2039336877868359680
- LG Chem US cathode contract: https://www.kedglobal.com/batteries/newsView/ked202511140002
- POSCO Future M US anode deal: https://www.kedglobal.com/batteries/newsView/ked202510150003

---

### Verification notes
- Every figure in §2 tagged to a filing (SEC XBRL, Shin-Etsu AR2025, Merck AR2025, Umicore FY2025) is primary-sourced. Market caps and TTM revenues are from stockanalysis.com at 2026-09-10 and are market-data aggregations, not filings.
- **[UNVERIFIED]**: photoresist market size (market-research estimate only); "Japanese producers ~91% of global photoresist" (market-research claim, not filing-based); AFLOW and Alexandria structure counts; Materials Project native-API rate limits; USD/INR rate; Proterial, Element Six, Höganäs and Panasonic Energy standalone financials (not publicly filed).
- **Corrected in-line**: trade press reporting Ganfeng 2025 revenue as RMB 230.8bn conflicts with exchange-derived TTM of RMB 37.8bn; the latter is used.
- Murata's reported market cap of ¥13.70tn at 2026-09-10 reflects a very large 12-month re-rating (+195.7% per the source) on AI/MLCC demand — flagged because it is unusual, not because it is doubted.
