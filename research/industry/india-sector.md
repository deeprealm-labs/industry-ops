# India — The Home Market
### Chemicals, materials and pharma: how the Indian sector actually operates, and where a candidate-and-recipe engine plugs in
**A DeepRealm Labs intelligence dossier**

**Compiled:** 10–11 September 2026. Every figure carries its own as-of date. FY2026 = year ended 31 March 2026. Anything not verified against a primary or near-primary source in this session is marked `[UNVERIFIED]`.
**FX convention:** ₹88 = US$1 unless otherwise stated (2025–26 working range ₹86–90). 1 crore = 10 million.
**Method note:** company market caps and revenues from Screener.in (retrieved 10 Sep 2026). **R&D figures were extracted directly from the statutory "Conservation of Energy, Technology Absorption" annexure of each company's FY2026 (or FY2025) annual report PDF**, pulled programmatically from the BSE annual-report API and parsed with `pdftotext`. That pipeline is itself described in §8 — it works, it took about ten minutes, and it is the single highest-value harvest in this document.

---

## 0. Bottom line

India is a **~US$200–250 bn chemical industry that spends roughly 0.3%–1.5% of revenue on R&D**, versus 2.5–4% for Western specialty peers and 5–15% for pharma. The statutory disclosures are unambiguous: Clean Science 0.30%, Coromandel 0.14%, Aarti 0.29%, NOCIL 0.61%, Alkyl Amines 0.63%, Atul 0.73%, Tata Chemicals 0.74%, Fine Organics 0.77%, Balaji Amines ~0.90%, SRF ~1.05%, Laxmi Organic 1.4%, Navin Fluorine 1.47%, Tatva Chintan 1.55%. Only **UPL (2.95% consolidated)** and **PI Industries (2.91%)** behave like research companies. Gujarat Fluorochemicals and Jubilant Ingrevia formally disclose R&D expenditure as **"Nil"** in the statutory annexure — which is not credible as a description of what they do, and tells you disclosure quality is a variable, not a constant.

Second finding, and it is the commercial one: across **twenty FY2025–26 annual reports of the largest Indian chemical companies, there are ZERO mentions of Schrödinger, BIOVIA, Materials Studio, Gaussian, COMSOL, Pipeline Pilot or ChemDraw.** Not one. "AI" and "machine learning" appear frequently — but every single instance is plant operations: predictive maintenance, digital twins of reactors, supply-chain forecasting, CMMS. Molecular-level computational design is essentially absent from the disclosed activity of the Indian chemical industry.

That is simultaneously the market gap and the market risk. There is no incumbent software vendor to displace — and no existing budget line to capture. **Selling a molecule and a route is a sale into an existing budget (R&D + capex + procurement). Selling simulation software is a sale into a budget that does not exist.** The pivot is directionally correct for this market.

---

## 1. Size, growth, and the honest number

| Metric | Value | As of | Source |
|---|---|---|---|
| Indian chemical industry | **US$250 bn (₹21,50,750 cr)** | 2024 | IBEF |
| Same, cross-check | **US$200 bn, grew ~1% in 2025** | CY2025 | **Atul Ltd Chairman's statement, Annual Report FY2025-26** |
| Indian chemical sector (alt.) | US$260 bn → US$383 bn by 2030, 10% CAGR | 2025 | Invest India |
| Projection | US$300 bn by 2028; **US$1 trn by 2040** (McKinsey) | — | IBEF |
| Specialty chemicals segment | US$67 bn (₹5,83,972 cr) | 2025 | IBEF |
| Share of GDP | ~7% (IBEF) vs ~1.4% of GDP / ~9% of GVA (Invest India) | 2022–25 | conflicting; both published |
| Global rank | 6th producer worldwide, 3rd in Asia, ~3% of world output | 2024–25 | IBEF / Invest India |
| Chemicals & allied exports | **US$20.54 bn (₹1,81,568 cr)** | FY2026 | IBEF |
| Organic chemicals imports | **US$15.08 bn (₹1,33,254 cr)** | FY2026 | IBEF |
| Inorganic chemicals imports | US$7.28 bn (₹64,339 cr) | FY2026 | IBEF |
| Agrochemical exports | US$3.87 bn (₹34,211 cr); trebled from US$1.3 bn in FY15 | FY2026 / FY2025 | IBEF |
| FDI, chemicals (ex-fertilisers), cumulative | US$24.1 bn (₹1,50,340 cr) | Apr 2000–Mar 2026 | IBEF |
| Pharma domestic market / exports | US$60 bn / **US$31.11 bn** | FY2026 | IBEF / Pharmexcil |

**Reconcile these before you quote them.** IBEF (a Ministry of Commerce body promoting India) says $250 bn. Atul's chairman — running a chemical company, writing to shareholders, with liability attached — says **$200 bn growing 1%**, against China's $2.7 trn chemical industry growing 7% and the world's $6 trn growing 3.9%. The promotional number and the operator's number differ by 25% on level and by roughly 4× on growth. **Use the operator's number.** India's chemical industry is roughly **7.4% the size of China's**.

Note the trade asymmetry: India **exports $20.5 bn of chemicals and imports $22.4 bn of organic + inorganic chemicals alone**. On the specific chemistry that matters — organics — India is a net importer by a wide margin.

---

## 2. The players — market cap, revenue, R&D

Market caps and revenues: Screener.in, retrieved 10 Sep 2026. **R&D from statutory annual-report annexures (FY2026 unless noted).** ₹88/US$.

> **Read the R&D percentages carefully.** The statutory annexure sits in the *standalone* Board's Report, so the "% of turnover" a company discloses is usually against **standalone** revenue while the revenue column below is **consolidated**. Where the two diverge materially (Deepak Nitrite, Sudarshan, Atul, Pidilite, UPL) both bases are shown. Absolute ₹ crore figures are as disclosed.

| Company | Mkt cap (₹ cr) | Mkt cap (US$ bn) | FY26 revenue (₹ cr) | FY26 PAT (₹ cr) | **R&D (₹ cr)** | **R&D % of revenue** | What they make / sell to |
|---|---:|---:|---:|---:|---:|---:|---|
| **Reliance Industries** | 17,21,353 | 195.6 | 10,55,780 | 95,754 | n/d here | n/d | O2C: refining, crackers, polymers, polyester. Feedstock to everyone |
| **Pidilite** | 1,59,655 | 18.1 | 14,601 | 2,471 | 117.41 (standalone) | ~0.8% consol | Fevicol, Dr. Fixit, M-Seal, Araldite; adhesives, waterproofing, industrial resins. 68 plants in India, 8,835 employees |
| **SRF** | 74,818 | 8.5 | 15,787 | 1,835 | **165.09** | **1.05%** | Fluorochemicals, refrigerants (R32), agro/pharma fluoro-intermediates, packaging films, technical textiles. 521 patents filed |
| **Coromandel Intl** | 57,919 | 6.6 | 31,480 | 1,898 | **45.49** | **0.14%** | NPK/DAP/SSP fertilisers (88%), crop protection (12%); 1,200+ retail outlets, 5 m farmers. 190+ patents, ~100 researchers |
| **Gujarat Fluorochemicals** | 52,589 | 6.0 | 4,996 | 574 | **"Nil" as disclosed** | — | PTFE, PFA, FEP, FKM, PVDF, refrigerants, battery chemicals. Dahej + Ranjitnagar; captive fluorspar mine in Morocco |
| **UPL** | 48,440 | 5.5 | 51,839 | 2,220 | **1,534 (consol)** | **2.95%** | Agrochemical AIs + formulations, 140 countries, 43 plants. 3,200 patents granted, 1,000+ R&D team |
| **Navin Fluorine** | 44,541 | 5.1 | 3,314 | 664 | **48.71** | **1.47%** | Refrigerants, specialty fluorochemicals, CDMO. 3 R&D centres (Surat NRIC, Dewas, UK) |
| **PI Industries** | 35,851 | 4.1 | 6,714 | 1,321 | **220.1 (FY25)** | **2.91% (FY25)** | Agrochemical CSM/CDMO for Japanese & Western innovators; PI Health Sciences (CRDMO); electronic chemicals. **572 scientists, 200 PhDs, 212 patents.** R&D at Udaipur + Hyderabad; plants Panoli (3) + Jambusar (2) |
| **Deepak Nitrite** | 22,445 | 2.6 | 7,887 | 551 | **133.18** | **5.05% of standalone turnover** (FY25: 0.88%) | Phenol/acetone/cumene/IPA (68%), nitrites, xylidines, OBAs (32%). ~50% Indian phenol share. **FY26 spike is ₹102.85 cr of R&D *capex* — a one-off build, not a run-rate.** On consolidated revenue it is 1.69% |
| **Atul Ltd** | 18,725 | 2.1 | 6,274 | 689 | **40.45** | **0.73%** | 9 divisions: aromatics, colors, crop protection (2,4-D), phosgene derivatives, polymers, pharma. 400 formulations, 30 industries, 83 countries |
| **Aarti Industries** | 18,252 | 2.1 | 8,286 | 419 | **21 (FY25)** | **0.29%** | NCB/DCB/PDA, nitrotoluenes, sulphuric-acid chain. #1 globally in DCB. 16 plants. **250+ scientists, 19 PhDs**, 17 patents filed FY25 |
| **Chambal Fertilisers** | 16,733 | 1.9 | 20,794 | 1,953 | n/d | n/d | Urea (own plants), DAP/MOP/NPK trading, specialty nutrients; phosphoric acid JV in Morocco |
| **Fine Organic** | 15,815 | 1.8 | 2,366 | 417 | **18.26** | **0.77%** | Oleochemical additives: polymer slip/anti-fog agents, food emulsifiers, feed, personal care |
| **DCM Shriram** | 15,719 | 1.8 | 13,538 | 856 | n/d | n/d | Chlor-alkali (Bharuch), chloro-vinyl + fertiliser + cement (Kota), sugar (42,400 TCD), distilleries (560 KLD) |
| **Tata Chemicals** | 15,557 | 1.8 | 14,584 | (1,715) | **33 (FY25)** | **0.74% (FY25)** | Soda ash (#3 globally ex-China), sodium bicarbonate (#5), salt, bromine, silica. **209+ R&D professionals, 445 patents filed.** FY26 was a loss year |
| **Vinati Organics** | 13,569 | 1.5 | 2,227 | 444 | not disclosed | — | World's largest ATBS and IBB producer; butyl phenols, antioxidants, anisole, MEHQ, guaiacol. Mahad/Lote/Kurkumbh |
| **Jubilant Ingrevia** | 10,622 | 1.2 | 4,388 | 278 | **"Nil" as disclosed** | — | Pyridine & beta-picoline chain, vitamin B3, acetic anhydride, CDMO. 130+ products, 35+ chemistry platforms, 1,600+ customers in 63 countries. **3 R&D centres, 150 scientists (Greater Noida)** |
| **Sudarshan Chemical** | 10,122 | 1.2 | 9,787 | 41 | **32.5 (standalone)** | ~1.4% standalone / 0.33% consol | Organic + inorganic + effect pigments. **#3 globally after the Heubach acquisition** — revenue jumped from ₹3,346 cr (FY25) to ₹9,787 cr (FY26) |
| **Alkyl Amines** | 9,829 | 1.1 | ~1,524 (derived) | — | **9.60** | **0.63%** | Aliphatic amines, methylamines, specialty amines → pharma, agro, water treatment, rubber |
| **Clean Science & Tech** | 9,014 | 1.0 | 957 | 230 | **2.41** | **0.30%** | MEHQ, BHA, TBHQ, ascorbyl palmitate, guaiacol, DCC, 4-MAP, anisole. #1 globally in most. **64+ scientists, 7 PhDs** |
| **GNFC** | 8,393 | 1.0 | 7,773 | 809 | n/d | n/d | Methanol, formic acid, acetic acid, **TDI**, nitric acids, ethyl acetate, ammonium nitrate + urea. Gujarat state JV |
| **Galaxy Surfactants** | 7,967 | 0.9 | 5,245 | 267 | **37.13 (consol)** | **0.71%** | 205+ surfactant/specialty grades for HPC; India's largest oleo-based surfactant maker; sells to global FMCG |
| **Balaji Amines** | 7,590 | 0.9 | 1,419 | 169 | **12.73** | **~0.90%** | Aliphatic amines, methylamines, specialty chemicals; only Indian company with indigenous amines technology |
| **Neogen Chemicals** | 6,568 | 0.7 | 862 | 29 | n/d | n/d | Bromine and lithium compounds; electrolytes; largest Indian importer of Li carbonate/hydroxide for 30 years |
| **GSFC** | 6,390 | 0.7 | 10,946 | 673 | n/d | n/d | Fertilisers + industrial chemicals; caprolactam / nylon-6 value chain. Gujarat state PSU |
| **Laxmi Organic** | 4,740 | 0.5 | 2,847 | 79 | **39.43** | **1.4%** | Ethyl acetate (top-3 globally ex-China), acetic acid, diketene derivatives |
| **GHCL** | 3,913 | 0.4 | 3,064 | 472 | n/d | n/d | Soda ash + raw salt, integrated; ~272 customers |
| **Tatva Chintan** | 3,886 | 0.4 | 506 | 42 | **7.83** | **1.55%** | **Structure-directing agents for zeolites (#2 globally)**, phase-transfer catalysts, glymes (#1 India), electrolyte salts. 214 products |
| **NOCIL** | 3,260 | 0.4 | 1,303 | 56 | **7.81** | **0.61%** | Rubber chemicals — accelerators, antidegradants (Pilflex, Pilcure, Pilnox, Pilgard) to tyre makers |
| **Rossari Biotech** | 2,487 | 0.3 | 2,396 | 149 | n/d | n/d | Textile specialty chemicals, HPPC, animal health; 4,280+ products |

**The CRDMO / pharma layer — the natural first customer for a route-design engine:**

| Company | Mkt cap (₹ cr / US$ bn) | FY26 revenue (₹ cr) | What they do |
|---|---|---:|---|
| Divi's Laboratories | 2,50,701 / 28.5 | 10,560 | 30 large-volume generic APIs (world's largest for 10), custom synthesis for 12 of top-20 pharma, nutraceuticals |
| Laurus Labs | 1,05,295 / 12.0 | 6,813 | World's largest third-party ARV API supplier; CDMO Synthesis (70+ projects, 10 commercial); Laurus Bio fermentation |
| Sai Life Sciences | 33,799 / 3.8 | 2,192 | Integrated CRDMO, discovery → commercial |
| Syngene International | 15,515 / 1.8 | 3,739 | India's first CRO; **6,000+ scientists**, 1.9 m sq ft; 13 of top-15 global pharma |
| Aragen Life Sciences (private) | — | — | **3,412 scientific staff incl. 479 PhDs; 591 customers in FY26**, 16 of top-20 big pharma. Hyderabad (2), Vizag, Bengaluru, Pune, Morgan Hill CA |

---

## 3. Structure: China+1, and whether it actually delivered

**The thesis:** Western and Japanese buyers, burned by COVID and by Chinese environmental shutdowns, would dual-source out of China; India, with English, IP-treaty membership, chemistry PhDs and a cost base, would take the share.

**What actually happened, from the operators' own FY2026 reports:**

- **NOCIL (rubber chemicals), FY2026:** *"China ... accounts for about 80% of World's Rubber Chemical production and consumes about 41% ... resulting in significant exportable surplus. The subdued demand in international markets, including China itself, has resulted in a surge in supply from China thereby exerting pressure on volume and price ... India, being the second largest market for Rubber Chemicals and in the absence of any trade barriers, is exposed to continual aggressive dumping of finished goods, as well as its penultimate intermediates."* NOCIL cut prices 9–10%; revenue fell from ₹1,393 cr to ₹1,303 cr; PAT halved from ₹103 cr to ₹56 cr. It also flags competitors importing at **nil duty via FTA route-of-origin arbitrage** with questionable 35% value-addition compliance — costing ~2% of revenue.
- **Deepak Nitrite:** notes capacity additions in China/Korea compressing phenolics margins, and positions on the *"shift towards 'China+1' and multi-country"* sourcing — i.e. the thesis is a marketing frame while the P&L absorbs Chinese oversupply. Revenue fell FY25→FY26 (₹8,282 cr → ₹7,887 cr); PAT fell 21%.
- **Atul Ltd** flags *"dumping from China"* directly, and its chairman's macro table shows **Indian chemicals +1% vs Chinese chemicals +7% in 2025**.
- Counter-example: **Navin Fluorine** runs an explicit **"China Supply Chain Hub"** as a sourcing strategy — Indian specialty players buy Chinese intermediates to stay cost-competitive. China+1 for the customer is China-dependent for the supplier.

**Verdict:** China+1 delivered *order enquiries and capex*, not sustained margin. Indian capacity got built into a Chinese oversupply cycle. The companies that did well — PI Industries (CSM for innovators), Navin (fluorine CDMO), Divi's, Laurus, Sai Life — won on **process chemistry and IP-safe custom synthesis**, not on commodity displacement. **That is exactly the wedge for a candidate-and-route engine: the winning Indian business model is already "you give me a target molecule, I give you a manufacturable route."**

**Import dependence on China (KSMs and intermediates):** the most-cited figure is that **China supplied ~66% of India's API imports by volume (~US$2.4 bn)** — but that datum is from **2016-17** (via Wikipedia's pharma-industry article) and is routinely recycled as current. `[Current-year China share of Indian KSM/API imports: UNVERIFIED — I could not confirm a 2024–26 figure from a primary source in this session. Treat the commonly quoted "~70%" as unsourced.]` What is verifiable: India imports **US$15.08 bn of organic chemicals in FY2026** against US$7.68 bn of organic chemical exports — a ~2:1 deficit.

---

## 4. The clusters, physically

| Cluster | State | What sits there |
|---|---|---|
| **Dahej PCPIR** | Gujarat | ₹1,28,509 cr (US$15.42 bn) invested; **2,079 chemical units; 245,000+ employed**. Petronet LNG 17.5 MTPA terminal, OPaL cracker, Birla Copper, Reliance, Torrent. SEZ under development over 30,000 ha |
| **Vapi / Ankleshwar / Jhagadia / Panoli / Vatva / Nandesari / Sachin** | Gujarat | The specialty chemical spine. GIDC operates **239 industrial estates** statewide. Aarti (Vapi, Jhagadia, Dahej, Kutch, Tarapur), Atul (Valsad, Ankleshwar), PI (Panoli ×3, Jambusar ×2), Deepak Nitrite (Nandesari, Dahej) |
| **Odisha PCPIR (Paradip)** | Odisha | ₹1.44 lakh cr (US$17.3 bn); ~40,000 jobs |
| **Maharashtra: Mahad, Lote, Kurkumbh, Roha, Taloja, Tarapur** | Maharashtra | Vinati (Mahad, Lote, Kurkumbh), Alkyl Amines, Deepak Nitrite (Roha, Taloja), Laxmi Organic (Mahad) |
| **Hyderabad / Genome Valley / Vizag** | Telangana, AP | **Genome Valley: 2,000 acres**, Phase III; Novartis, GSK, Sandoz, Roche, BMS, Amgen, Sanofi, Dr. Reddy's, Aurobindo, Bharat Biotech, Biocon; ICRISAT, CCMB, NIN. Neovantage/MN Park adds 1 m sq ft Grade-A R&D. Aragen HQ + 2 sites; PI Industries' second R&D centre |
| **Bulk Drug Parks** | AP, Gujarat, Himachal Pradesh | ₹3,000 cr (US$349.6 mn) scheme, three states selected |

**Getting a plant approved is the actual bottleneck, and it is fully digital — therefore harvestable.** The stack: **PARIVESH** (parivesh.nic.in) for environmental clearance / EIA / CRZ; **GPCB XGN** (gpcbxgn.gujarat.gov.in) for Consent to Establish / Consent to Operate; **Gujarat single-window IFP** (ifp.gujarat.gov.in); **SEIAA Gujarat**; **National Single Window System** (nsws.gov.in, 100+ central approvals, 14 states); **GPCB OCEMS** (gpcboms.gpcb.gov.in) for live continuous emissions/effluent telemetry.

---

## 5. Effluent and the licence to operate

**Zero Liquid Discharge is not aspirational — it is the operating constraint.** Across the twenty FY2026 annual reports harvested, "Zero Liquid Discharge"/"ZLD" appears **190 times** and "CETP" 18 times. Representative disclosures: PI Industries' Udaipur R&D and Panoli formulation site are ZLD units; Aarti reports 3 of its manufacturing facilities ZLD with the rest "in process of becoming ZLD ready"; Aarti holds CDP Leadership Band "A" and EcoVadis Gold.

Mechanics: red-category chemical units need Consent to Establish then Consent to Operate from the State PCB; effluent goes to a **CETP** (common effluent treatment plant) in estates like Vapi and Ankleshwar, or to captive **MEE (multiple-effect evaporator) + RO** trains for ZLD. CPCB maintains the **Comprehensive Environmental Pollution Index (CEPI)** and a **Critically Polluted Areas** list, historically driving moratoria on new/expanded units in Vapi, Ankleshwar, Vatva and Patancheru. `[The current CEPI scores and live moratorium status could not be retrieved in this session — CPCB's CEPI sub-pages were not fetchable. UNVERIFIED as to 2026 status.]`

**Why this matters to a route-design engine:** in India, a synthesis route's viability is decided as much by *what goes down the drain* as by yield. A route with high inorganic salt load blows the MEE energy budget and kills ZLD economics; a route generating a halogenated aqueous stream may be un-consentable in a CETP-served estate. **Effluent load per kg of product is a first-class objective function for Indian route selection, and essentially no Western route-design tool optimises for it.** This is a defensible, India-native differentiator.

---

## 6. What an Indian chemical R&D centre actually does

Synthesised from the annual reports harvested (all FY2025-26 unless noted):

**Headcount is small and the ratio is telling.** PI Industries: 572 scientists and researchers including 200 PhDs — the largest disclosed. Jubilant Ingrevia: 150 scientists across 3 R&D centres (main one at Greater Noida), against 2,198 employees and 5 plants. Aarti Industries: 250+ scientists, **19 PhDs**. Tata Chemicals: 209+ R&D professionals against 4,789 employees. Clean Science: **64+ scientists, 7 PhDs**. Coromandel: ~100 researchers. UPL: 1,000+ R&D team. So a top-20 Indian chemical company typically runs **60–300 bench scientists with 5–20% PhDs**, in **1–3 centres**, on **₹8–170 crore a year (US$1–19 m)**.

**What they work on — verbatim themes from the annexures:**
1. **Process intensification and cost-down on existing products** — Alkyl Amines: *"develop continuous process (process intensification) for existing batch processes in Production to enhance process efficiency and reduce waste"*; NOCIL, Balaji Amines and Atul all describe catalyst substitution and yield improvement on the existing slate.
2. **Effluent and safety engineering as R&D** — Balaji Amines lists *"better handling of effluents from various plants"* as an R&D objective. Navin Fluorine cites continuous-flow reactions for high-energy functional chemistry (i.e. flow chemistry adopted for *safety*, not novelty).
3. **Import substitution / de-risking a Chinese input** — Tata Chemicals: manufactured highly dispersible silica from **rice husk ash from an Indian supplier in Nagpur**, to reduce variable cost.
4. **New-molecule work, where it exists, is customer-driven** — Coromandel's synthesis team developed commercial-scale processes for **5 technicals/intermediates** and lab-scale for **11**, plus 23 new combination formulations, 4 commercialised, 6 developed for CDMO customers, 4 GLP samples submitted to CDMO customers. PI Industries commercialised **6 new export products and 7 domestic** and filed 44 patents.
5. **Genuine novel chemistry is rare and specific.** Tatva Chintan developed a **zeolite-based adsorptive separation system for recovering used solvent mixtures in continuous mode**. Clean Science is developing a HALS series to enter polymer/paint customers. Deepak Nitrite reported 3 patent filings.

**The software budget: near zero for molecular design.** Zero mentions of Schrödinger, BIOVIA, Materials Studio, Gaussian, COMSOL, Pipeline Pilot or ChemDraw across all twenty reports. Four mentions of "Aspen" (process simulation), one "SciFinder", two "Reaxys" — i.e. literature/reaction search and flowsheet simulation, no electronic structure, no molecular modelling, no cheminformatics platform. Every AI/ML disclosure is operational: *"predictive analytics, digital twin models, AI-powered"* plant optimisation; *"ML-driven digital twins"*; CMMS replacement; supply-chain forecasting. Aarti explicitly: *"AIL is harnessing Digital Twin technology"* — for predictive maintenance.

**How R&D decisions get made.** Practically all of these are **promoter-controlled** companies (Tatva Chintan promoters 72.02%; Aarti, Vinati, Balaji, Deepak, Alkyl Amines all founder-family run). R&D direction is set by the promoter/MD and a technical head, not by a portfolio committee. Consequences for selling into them: (a) the decision-maker is one or two people; (b) the pitch must be a **product/margin case, not a capability case**; (c) *"reduce my dependence on this Chinese intermediate"* and *"get me a route with lower effluent load"* are the two sentences that get a meeting.

---

## 7. Government programmes, and how a startup actually reaches them

| Programme | Body | Substance | How to access |
|---|---|---|---|
| **Anusandhan National Research Foundation (ANRF)** | Statutory, ANRF Act 2023 | Apex research funder; 21+ programmes incl. Advanced Research Grant, PM Early Career Research Grant, **AI for Science & Engineering**, Convergence Research Centres of Excellence | Proposals via the **EPPMS portal, anrfonline.in**; SERBONLINE credentials carry over. Support: support@anrfonline.in, 011-26552179 |
| **BIRAC** (DBT) | Autonomous | **5,000+ startups supported; ₹4,200 cr deployed; ₹8,000+ cr follow-on raised.** Schemes: BIG (ideation/early), SBIRI and BIPP (to late stage), SEED Fund and LEAP Fund (equity) | "Call for Proposal" section, birac.nic.in |
| **National Quantum Mission** | DST | Four thematic hubs (computing, communication, sensing & metrology, materials & devices) `[outlay ₹6,003.65 cr over 2023-24 to 2030-31 and hub host institutions — UNVERIFIED, the DST/NQM pages did not resolve in this session]` | DST |
| **CSIR** | 37–39 labs, ~4,600 scientists, ~14,000 staff, ₹7,144 cr budget (FY2021-22) | Chemistry-relevant: **NCL Pune, IICT Hyderabad, CSMCRI Bhavnagar, NEERI Nagpur, CLRI Chennai**. Holds 1,592 Indian + 2,971 international patents in force | Contract research, technology licensing via the **Compendium of Technologies** and CSIR Patent Portal; Innovation Management Directorate |
| **CSIR-NCL Pune** | Themes: clean energy, **C1 chemistry**, biomass, agritech, circular economy, biotherapeutics, sustainable chemical industry. Recently recognised for a sustainable paracetamol process | NCL Innovations (licensing), contract research, MOU framework, CSR-funded projects |
| **CSIR-IICT Hyderabad** | Founded 1944. Five divisions incl. **Analytical & Molecular Modeling** and **Chemical Processes & Industrial Engineering**. Runs **pilot plants** and offers analytical/testing services to industry | Direct contract research; AcSIR PhD route |
| **Venture Center, NCL Pune** | DST-NSTEDB incubator | **750+ science-based startups since Dec 2006; 85% still active; ~100 products to market.** Shared labs, Protoshop prototyping, analytical support, medtech cleanroom, open-access equipment; runs NIDHI, EIR, BIRAC BIG | "Incubate with us" form; frontdesk@venturecenter.co.in |
| **DSIR** (in-house R&D unit recognition) | DST | Recognition of in-house R&D units / SIROs unlocks tax and customs benefits — the reason Indian companies formally constitute "R&D centres" at all | dsir.gov.in `[site returned 403 in this session]` |
| **PLI — bulk drugs / KSM / DI / API** | Dept. of Pharmaceuticals | Pharma PLI outlay **₹15,000 cr (US$2.04 bn), 2020-21 to 2028-29**; H1 FY25 disbursement ₹604 cr. **Bulk Drug Parks ₹3,000 cr** (AP, Gujarat, HP) | pharmaceuticals.gov.in `[DNS did not resolve in this session]` |
| **Other DCPC schemes** | Dept. of Chemicals & Petrochemicals | PCPIR, Plastic Park, **Chemical Production Development Scheme (CPDS)**, Centre of Excellence. Union Budget 2026-27 gave the Ministry ₹185.72 cr; separate **Rare Earth Permanent Magnets scheme ₹7,280 cr** for 6,000 MTPA | chemicals.gov.in |

**Who buys, and how.** Public procurement runs through two channels. **GeM (gem.gov.in)** — Department of Commerce — carries **10,677 product categories, 349 service categories and ₹20,44,280 crore (~US$232 bn) of cumulative order value as of Sep 2026**, with direct purchase, bidding and reverse auction, plus a startup outlet store. **CPPP (eprocure.gov.in)** publishes tenders for ministries and CPSEs, refreshed every 15 minutes, searchable by organisation/location/classification, with free tender-document download. For a chemistry startup, GeM registration is the practical route to selling services or products to CSIR labs, PSUs and state agencies; CPPP is where large process/EPC and analytical-services tenders appear. Private-sector procurement is entirely relationship- and qualification-driven: vendor registration, CoA/GMP/DMF documentation, plant audits.

---

## 8. Data sources for the pipeline — what actually worked

Ranked by verified accessibility, with what each yields.

| Source | Access | What it gives | Cost / limits |
|---|---|---|---|
| **BSE annual-report API** — `api.bseindia.com/BseIndiaAPI/api/AnnualReport_New/w?scripcode=NNNNNN` | **Free JSON, no key.** Needs a browser User-Agent + `Referer: https://www.bseindia.com/`. Serial requests only — parallel bursts get throttled; ~3 s delay works | Every listed Indian company's full annual report PDF, by year, back to 2012. **This is the single richest Indian corporate dataset.** Yields: statutory R&D spend + % of turnover, scientist/PhD headcount, patent counts, plant lists, ZLD status, segment revenue, product slate, China commentary | Free. PDFs 2–25 MB. `pdftotext -layout` then regex on "Expenditure on R&D" / "Technology Absorption" |
| **Screener.in** company pages | Free HTML, `/company/<TICKER>/consolidated/` | Market cap, 10-year P&L, shareholding, **plus a Documents section listing annual report / investor presentation / concall-transcript URLs** | Free tier; some fields premium-gated |
| **PARIVESH** (parivesh.nic.in) | Public portal | Environmental clearance and EIA filings — **product-wise capacity, effluent load, raw material lists for every proposed and expanded chemical plant in India** | Free. Highest-value untapped source for plant-level capacity intelligence |
| **GPCB XGN** (gpcbxgn.gujarat.gov.in) / **GPCB OCEMS** (gpcboms.gpcb.gov.in) | Public | Consent to Establish/Operate records for Gujarat; **live continuous emission and effluent telemetry** | Free |
| **NSWS** (nsws.gov.in) | Public | 100+ central approvals and 14 states — the approval graph for setting up a plant | Free |
| **CPCB** (cpcb.gov.in) | Public | CETP status, CEPI critically-polluted-areas reports and action plans | Free; sub-pages awkward to fetch, needs a crawler not a fetcher |
| **GeM** (gem.gov.in) | Registration | Government demand signal: 10,677 product categories, ₹20.4 lakh cr cumulative orders | Free to register |
| **CPPP** (eprocure.gov.in) | Public | Live and archived tenders by organisation/classification; free tender documents | Free; no documented bulk export |
| **CDSCO** (cdsco.gov.in) + **SUGAM** (cdscoonline.gov.in), **statedrugs.gov.in**, **cdlkasauli.gov.in** | Public | Approved drugs, manufacturing licences, clinical-trial and quality-complaint data | Free |
| **DGFT** (dgft.gov.in) | Public | **Import Export Data Bank**, ITC-HS codes, SCOMET restricted list, trade dashboards | Free |
| **DGCIS** (official Indian trade data) | Paid | Full annual bulk trade data | **₹3,50,000/yr Indian users / US$7,500/yr foreign users** (per the feedstock dossier) |
| **Volza / Zauba / Export Genius** | Paid, scrapable | Shipment-level Indian bills of entry: HS code, product description, quantity, unit price, port, date, counterparty | Both returned **HTTP 403** to automated fetches — they actively block. Pricing not obtainable in-session `[UNVERIFIED]` |
| **IP India** (iprsearch.ipindia.gov.in/PublicSearch) | Public search UI | Indian patents by title/abstract/spec, IPC, applicant, inventor; published vs granted | **No API and no bulk download documented** — needs scraping. CSIR Patent Portal is a separate, curated licensing catalogue |
| **ChemIndia** (chemindia.chemicals.gov.in) | Login | DCPC's unit registry: ~**1,260 chemical units, 144 petrochemical units, 88 mixed**; state-wise/group-wise/product-wise directories | Registration required; no public API |
| **IBEF** (ibef.org) / **Invest India** | Free | Aggregated market size, exports, FDI, scheme outlays — **promotional bias, cross-check against operator statements** | Free |
| **Pharmexcil / CHEMEXCIL** | Membership | Export performance dashboards, member directories, panel-wise export statistics | Membership-gated |
| **BSE/NSE corporate filings + concall transcripts** | Free via BSE | Quarterly guidance, capex plans, customer commentary — the highest-frequency signal on who is building what | Free |

**Blocked in this session, for planning purposes:** bseindia.com HTML pages and PDF URLs return **403 to naive fetchers but succeed via curl with a browser UA + Referer**; pib.gov.in, trade.gov, dsir.gov.in, volza.com and zauba.com returned 403; pharmaceuticals.gov.in and nqm.gov.in failed DNS; srf.com and navinfluorine.com present certificate-chain problems (use `curl -k`). Most Indian corporate IR pages are JavaScript-rendered, so link-scraping needs a headless browser — **but the BSE API makes that unnecessary.**

---

## 9. Where DeepRealm can win here

1. **Sell a molecule and a route, not a licence.** Confirmed: there is no molecular-modelling software budget in Indian chemicals. There *is* an R&D budget (₹8–1,534 cr per company), a capex budget, and a procurement budget for intermediates.
2. **Optimise for effluent and consentability, not just yield.** ZLD appears 190 times across twenty annual reports. A route ranked by kg-salt-per-kg-product and CETP-compatibility is an India-native objective no incumbent tool computes.
3. **Attack import substitution by name.** Pull the top imported organic chemicals by HS code from DGFT/DGCIS, cross them against Indian plants that consume them (from PARIVESH filings and annual reports), and generate a domestic route. That is a fully automatable target-selection pipeline and it maps onto stated government priority.
4. **Sell into the CRDMO layer first, not the commodity layer.** PI Industries (2.91% R&D, 572 scientists), Navin Fluorine, Divi's, Laurus, Sai Life, Syngene (6,000+ scientists), Aragen (3,412 staff, 479 PhDs) already sell "give me a target, I'll give you a route." A route-design engine is a *margin tool* for them, not a new category.
5. **Use CSIR-IICT and CSIR-NCL as the wet-lab.** IICT runs pilot plants and has an Analytical & Molecular Modeling division; NCL has NCL Innovations plus Venture Center next door (750+ startups, shared labs, Protoshop, open-access equipment, NIDHI/BIRAC BIG administration). This is the cheapest credible path from simulation to a validated bench result without owning a lab.
6. **The BSE annual-report API is a productisable asset on its own.** Nobody has assembled a structured, longitudinal database of Indian corporate R&D spend, scientist headcount, patent counts, plant lists and ZLD status. It took ten minutes to build the first version. It is a defensible dataset, a lead-generation engine, and a credibility artefact in every sales conversation.
7. **Expect promoter-led, single-decision-maker sales cycles** with 60–300-scientist R&D organisations. Price accordingly: a ₹10–50 lakh engagement is inside a ₹40 cr R&D budget; a ₹5 cr platform licence is not.

---

## 10. Open questions

- Current-year (2024–26) China share of Indian KSM/API and advanced-intermediate imports, from a primary source. The ubiquitous "~70%" traces to 2016-17 data.
- National Quantum Mission: confirmed outlay, hub host institutions, and whether any chemistry/materials-simulation call exists that DeepRealm could bid into.
- Live CEPI scores and moratorium status for Vapi, Ankleshwar, Vatva, Patancheru.
- PLI bulk-drugs realised outcomes: investment committed vs realised, production achieved, which of the 53 identified molecules actually got made in India.
- Whether Gujarat Fluorochemicals and Jubilant Ingrevia genuinely spend nothing classifiable as R&D, or classify it as manufacturing overhead — a phone call answers this and it changes the addressable-market model.
- Whether PARIVESH exposes a queryable API or requires full scraping, and how far back its EC filings run.
- Volza / Export Genius / Zauba commercial terms for Indian shipment-level trade data.

---

## Sources

**Company primary filings (FY2025-26 annual reports, retrieved 10–11 Sep 2026 via the BSE annual-report API):** UPL (scrip 512070), Pidilite (500331), Deepak Nitrite (506401), Gujarat Fluorochemicals (542812), Vinati Organics (524200), Atul (500027), Alkyl Amines (506767), Clean Science (543318), Fine Organic (541557), Galaxy Surfactants (540935), Coromandel International (506395), Sudarshan Chemical (506655), Jubilant Ingrevia (543209), NOCIL (500730), Balaji Amines (530999), Tatva Chintan (543321), Laxmi Organic (543277), Aarti Industries (524208, FY2025), SRF (503806), Navin Fluorine (532504).
API pattern: `https://api.bseindia.com/BseIndiaAPI/api/AnnualReport_New/w?scripcode=<code>`

- PI Industries Integrated Annual Report 2024-25 — https://www.piindustries.com/wp-content/uploads/2025/08/Integrated-Annual-Report_2024-25-2.pdf
- PI Industries annual reports index — https://www.piindustries.com/investor/financial-performance/annual-reports/
- Navin Fluorine Annual Report 2025-26 — https://www.nfil.in/uploads/investor/financial/nfil-annual-report-2025-26.pdf
- SRF Annual Report — https://www.srf.com/storage/files/annual-report/1780720588_file.pdf
- Tata Chemicals Integrated Annual Report FY2024-25 — https://www.tatachemicals.com/tata/sites/default/files/2025-09/integrated-annual-report-fy-2024-25_2.pdf
- Jubilant Ingrevia Annual Report 2025-26 — https://www.jubilantingrevia.com/Uploads/pdf/annual-report-2025-26.pdf

**Market data:** Screener.in company pages, retrieved 10 Sep 2026 — https://www.screener.in/company/SRF/consolidated/ (and PIDILITIND, UPL, NAVINFLUOR, PIIND, FLUOROCHEM, DEEPAKNTR, AARTIIND, VINATIORGA, ATUL, ALKYLAMINE, BALAMINES, CLEAN, FINEORG, NEOGEN, JUBLINGREA, GALAXYSURF, SUDARSCHEM, TATACHEM, COROMANDEL, GNFC, GSFC, NOCIL, LXCHEM, GHCL, DCMSHRIRAM, CHAMBLFERT, ROSSARI, TATVA, DIVISLAB, LAURUSLABS, SYNGENE, SAILIFE, RELIANCE)

**Industry and government:**
- IBEF, Chemical Industry in India — https://www.ibef.org/industry/chemical-industry-india
- IBEF, Pharmaceutical Industry in India — https://www.ibef.org/industry/pharmaceutical-india
- IBEF, Agriculture in India (agrochemical exports) — https://www.ibef.org/industry/agriculture-india
- Invest India, Chemicals sector — https://www.investindia.gov.in/sector/chemicals
- Department of Chemicals & Petrochemicals — https://chemicals.gov.in/
- ChemIndia portal — https://chemindia.chemicals.gov.in/
- ANRF — https://anrfonline.in/
- BIRAC — https://www.birac.nic.in/
- CSIR — https://www.csir.res.in/
- CSIR-NCL Pune — https://www.ncl-india.org/
- CSIR-IICT Hyderabad — https://www.iictindia.org/
- Venture Center, Pune — https://www.venturecenter.co.in/
- GeM — https://gem.gov.in/
- CPPP eProcurement — https://eprocure.gov.in/eprocure/app
- CDSCO — https://cdsco.gov.in/opencms/opencms/en/Home/ ; SUGAM — https://cdscoonline.gov.in/CDSCO/homepage ; NSWS — https://nsws.gov.in
- DGFT — https://www.dgft.gov.in/CP/
- GPCB — https://gpcb.gujarat.gov.in/ ; XGN — https://gpcbxgn.gujarat.gov.in ; OCEMS — https://gpcboms.gpcb.gov.in/dashboard
- PARIVESH — https://parivesh.nic.in/
- SEIAA Gujarat — https://seiaa.gujarat.gov.in/
- CPCB — https://cpcb.gov.in/
- GIDC — https://gidc.gujarat.gov.in/
- IP India Public Search — https://iprsearch.ipindia.gov.in/PublicSearch/
- Pharmexcil — https://pharmexcil.com/
- CHEMEXCIL — https://chemexcil.in/
- Indian Chemical Council — https://www.indianchemicalcouncil.com/
- Wikipedia, Pharmaceutical industry in India — https://en.wikipedia.org/wiki/Pharmaceutical_industry_in_India
- Wikipedia, Council of Scientific and Industrial Research — https://en.wikipedia.org/wiki/Council_of_Scientific_and_Industrial_Research
- Wikipedia, Genome Valley — https://en.wikipedia.org/wiki/Genome_Valley
- Wikipedia, Chemical industry in India — https://en.wikipedia.org/wiki/Chemical_industry_in_India
- Aragen Life Sciences — https://www.aragen.com/
- Gujarat Fluorochemicals — https://www.gfl.co.in/ ; Aarti Industries — https://www.aarti-industries.com/ ; Vinati Organics — https://www.vinatiorganics.com/ ; Atul — https://www.atul.co.in/ ; Pidilite — https://www.pidilite.com/ ; PI Industries — https://www.piindustries.com/ ; Jubilant Ingrevia — https://www.jubilantingrevia.com/
