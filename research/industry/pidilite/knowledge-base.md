# Pidilite knowledge base: quick-reference facts

As of 2026-12-06. A condensed reference built by reading every Markdown dossier in this folder (00 to 09 and `../pidilite-adhesives.md`) and the source files that are in the repository. It adds no new research: each fact points to the dossier section that cites the primary source. When this file and a dossier disagree, the dossier wins; when dossiers disagree, use the conflict table in [00-index.md](00-index.md#how-this-index-settles-the-conflicts-between-dossiers).

Conventions: ₹ crore (1 cr = 10 million INR; 1 lakh = 0.01 cr). FY ends 31 March (FY26 = Apr 2025 to Mar 2026; Q2 FY27 = Jul to Sep 2026). "Standalone" = Pidilite Industries Ltd alone (~92% of group); "consolidated" = group. *(derived)* = arithmetic on sourced numbers. `[UNVERIFIED]` = not sourced.

**What is in the repository and what is not.** The dossiers cite about 66 `.txt`, `.pdf` and `.csv` files (`sources/text/*.txt`, `sources/pdf/*.pdf`, `data/*.csv`). `.gitignore` excludes those extensions, so they were never pushed and are not in this checkout. Present: the 11 Markdown files, 12 JSON API pulls in `sources/api/`, 2 Google Patents JSON captures in `sources/text/`, and 2 press-release `.docx` files in `sources/pdf/`. Answers below therefore rest on the dossiers' quotations of those sources, not on re-reading them.

## 1. Company at a glance

| Item | Value | Where |
|---|---|---|
| What it is | Consumer-brand adhesives, sealants and building-chemicals company that makes its own formulations; brand since 1959; NSE PIDILITIND, BSE 500331 | [01 §1-2](01-business-and-financials.md#2-company-snapshot-company-stated) |
| FY26 consolidated revenue / PAT | ₹14,600.83 cr (+11.1%) / ₹2,470.72 cr (attributable ₹2,448.92 cr; diluted EPS ₹24.01 after 1:1 bonus) | [01 §3.1](01-business-and-financials.md#31-consolidated-fy20-to-fy26-audited) |
| FY26 consolidated EBITDA *(derived)* | ₹3,519.00 cr, 24.1%; gross margin 55.6% | same |
| FY26 standalone revenue / EBITDA / PAT | ₹13,487.59 cr (+11.7%) / ₹3,300.38 cr (24.5%) / ₹2,384.30 cr; gross margin 54.9% | [01 §3.2](01-business-and-financials.md#32-standalone-fy24-to-fy26-audited) |
| H1 FY27 consolidated | Net sales ₹8,826 cr (+21.2%), EBITDA ₹2,071 cr (23.5%), PAT ₹1,510 cr (+19.6%); about half of growth is price, UVG ~11% | [01 §3.4](01-business-and-financials.md#34-current-year-fy27-to-date-company-press-releases) |
| Q1 / Q2 FY27 consolidated | Sales ₹4,541 cr (+21.3%) / ₹4,285 cr (+21.1%); EBITDA margin 26.3% / 20.5%; PAT ₹884 cr / ₹626 cr | same |
| Guidance (2026-10-29 call) | Double-digit UVG; EBITDA "corridor of 20% to 24%" | same |
| Market cap / debt | ₹1,30,859 cr at 2026-03-31; no borrowings; CRISIL AAA / A1+ | [01 §2](01-business-and-financials.md#2-company-snapshot-company-stated) |
| Promoter holding | 69.19% (Sep 2026, screener.in, third party) | same |
| Employees (standalone) | 8,835 on rolls at 2026-03-31 (8,153 a year earlier); 8,614 permanent employees, 6% women, 11% attrition | [01 §9](01-business-and-financials.md#9-people) |
| Products | 850+ products, 6,200+ SKUs; "80+" countries (BRSR: 74) | [01 §2](01-business-and-financials.md#2-company-snapshot-company-stated) |
| Distribution | 89% of sales via 8,955 dealers and distributors; top 10 take 3%; no customer ≥10% | [01 §8](01-business-and-financials.md#8-distribution-and-customers) |
| Advertising vs R&D | A&P ₹561.43 cr = 4.8× standalone R&D *(derived)* | [01 §10](01-business-and-financials.md#10-rd-spend-in-financial-context) |
| Capex | Standalone ₹561.53 cr FY26 (4.2% of revenue); band "3% to 5%" | [01 §7](01-business-and-financials.md#7-manufacturing-capex-and-operations) |
| Board / leadership (FY26) | M B Parekh (Exec Chairman), A N Parekh (Exec Vice Chairman), Sudhanshu Vats (MD from 2025-04-01), Kavinder Singh (JMD), Sandeep Batra (ED Finance & CFO), Swaminathan K (Director Operations from 2025-08-01). Former MD: Bharat Puri | [01 §2](01-business-and-financials.md#2-company-snapshot-company-stated) |

### Consolidated history (₹ cr)

| FY | Revenue | Gross margin | EBITDA % | PAT |
|---|---|---|---|---|
| FY20 | 7,294.47 | 53.4% | 21.6% | 1,122.05 |
| FY21 | 7,292.71 | 53.7% | 23.0% | 1,126.13 |
| FY22 | 9,920.96 | 45.1% | 18.6% | 1,206.76 |
| FY23 | 11,799.10 | 42.7% | 16.8% | 1,288.87 |
| FY24 | 12,382.99 | 51.6% | 21.9% | 1,747.42 |
| FY25 | 13,140.31 | 54.4% | 22.9% | 2,096.17 |
| FY26 | 14,600.83 | 55.6% | 24.1% | 2,470.72 |

FY22 jump = first full year of Araldite (Huntsman India, bought 2020-11-03 for ₹2,196.46 cr). FY22-23 margin collapse coincides with VAM at $2,250-2,420/t.

## 2. Segments and categories

- **Segments, FY26 consolidated:** Consumer & Bazaar (C&B) revenue ₹11,573.75 cr, EBIT ₹3,546.30 cr (30.6%); B2B ₹3,211.10 cr, EBIT ₹529.31 cr (16.5%). C&B earns ~6.7× B2B's EBIT. Standalone FY26: C&B 31.2% margin, B2B 18.3% ([01 §5.1](01-business-and-financials.md#51-the-two-reporting-segments)).
- **Filing error:** FY26 standalone segment "Net Revenue" row adds instead of subtracting inter-segment sales; correct net C&B ₹10,829.61 cr, B2B ₹2,599.65 cr.
- **Standalone category shares FY26 (growth):** Adhesives & Sealants 53.4% (+9.4%; ~₹7,175 cr); Construction & Paint Chemicals 22.6% (+20.3%; ~₹3,037 cr; was 19.3% in FY23); Art & Craft 5.6% (+7.4%); Industrial Adhesives 4.9% (+6.6%); Industrial Resins & Construction Chemicals (Projects) 9.7% (+18.9%); Pigments & Preparations 3.4% (−8.1%). C&B total 81.6%, B2B 18.0% ([01 §5.2](01-business-and-financials.md#52-product-categories-standalone--of-company-sales)).
- **NIC split (BRSR):** adhesives and sealants 58.3%; pigments, paint chemicals, resins 35.7%.
- **Portfolio frame:** Core (1-2× GDP growth), Growth (2-4× GDP), Pioneer ("100 Crores revenue in 3 years"). MD wants core:growth ~50:50.
- **Paints (Haisha):** first launched in select states Q4 FY23; "Rurban" doing okay, "small town India" model "still work in progress"; revenue undisclosed.
- **Exports:** outside-India revenue 10.0% of consolidated FY26 (11.7% FY24); standalone exports 7.01%; Q4 FY26 B2B export UVG −21.8% (tariffs).

## 3. Raw materials and margins

- **VAM** (vinyl acetate monomer) is the "single biggest raw material" but "under 10%" of FY26 RM consumption. Weighted RM basket inflation "40% to 50%" (Q4 FY26 call). No commodity hedging ([01 §4](01-business-and-financials.md#4-raw-materials-and-input-costs)).
- **VAM consumption cost, $/t (management):** Q4 FY22 2,420; Q1 FY23 2,250; Q4 FY23 ~1,300; Q1 FY24 1,150; Q4 FY24 925; Q1 FY25 1,022; Q2 FY25 ~980; Q3 FY25 ~884; Q4 FY25 ~880; Q1 FY26 924; Q2 FY26 883; Q3 FY26 ~830; Q4 FY26 ~840; **Q1 FY27 1,370; Q2 FY27 1,630** ("nearly double"). Spot spiked to "almost $2,000" after the West Asia conflict. Saudi supply disrupted; exploring China.
- **Q2 FY27:** standalone gross margin −720 bps YoY; consolidated material cost 51.6% of sales vs 45.1%. Pricing is the lever: Q1 price rises, mid-Q2 "rebate", then a round on Fevicol and Dr. Fixit on 2026-10-01, possibly another.
- **No backward integration into VAM:** "from a pricing point of view, we see no advantage ... India does not have natural advantage on either ethylene or acetic acid" (MD, 2026-10-29). Pidilite once made VAM (VCIL's VAM unit demerged into Pidilite 2008; Mahad A-21 plant later converted to speciality acetates and IPA).
- **Vinyl Chemicals (India) Ltd (VCIL):** 40.64% associate, "Trading in chemicals"; M B Parekh is its MD and Chairman; Pidilite bought ₹558.39 cr from it in FY26 (10.8% of RM purchases *(derived)*).
- **Procurement:** 20% via 206 trading houses (top 10 = 74%); related-party purchases 9.73%; supply-risk mitigation includes "an alternative formulation".
- **Rest of the basket (plant filings):** acrylic and styrenic monomers (Dahej per month: butyl acrylate 875 t, styrene 400, MMA 200, ethyl acrylate 150, acrylic acid 100, acrylamide 60, methacrylic acid 40, acrylonitrile 20, 2-EHA 20); MDI, pMDI, PPG-2000, PTHF-2000, castor oil; imported epoxy resin (198 t/month at Shirwal), IPDA, polyamides, cardanol, paraformaldehyde; maleic anhydride, di-isobutylene; chloroprene rubber 60 t/month, phenolic resin, toluene, hexane, acetone; PVOH, isothiazolinone biocides ([02 §6.5](02-products-and-chemistry.md#65-raw-material-basket-beyond-vam)). Historic VAM share of materials: 12.7-16.2% (FY14-FY16).

## 4. Group structure, partners and imported technology

- 34 subsidiaries, 7 associates, 1 JV (Q4 FY26).
- **Domestic JVs/subsidiaries (FY26 turnover):** ICA Pidilite 50%, wood finishes, Italy, ₹395.55 cr; Nina Percept 100%, waterproofing projects, ₹319.17 cr; Pidilite Litokol 60:40, epoxy grouts, Italy, ₹113.01 cr; Tenax Pidilite 70:30, stone care, Italy, ₹55.72 cr; Building Envelope Systems 60%; Pidilite Grupo Puma 50%, mortars, renders, C2 tile adhesives, Spain, ₹22.60 cr (loss ₹10.69 cr); Pidilite Ventures 100%; Pargro Investments (NBFC, small retail loans to the channel; subsidiary from 2024-08-13) ([01 §6.1](01-business-and-financials.md#61-domestic-subsidiaries-15-including-1-partnership-firm)).
- **International:** Pidilite MEA (UAE) ₹253.54 cr; Bangladesh ₹221.16 cr; Sri Lanka, Kenya, Thailand (Bamco), Egypt; Pidilite Innovation Centre Pte Ltd, Singapore (2006, turnover ₹19.74 cr, PAT ₹2.99 cr); Pidilite Insignia (Tanzania, 55%, from 2026-02-24); PidilitePuma MEA JV (UAE, 50%). Americas fully exited March 2024 (Brazil/Pulvitec sold).
- **Associates / ventures:** VCIL; Aapkapainter 47.67%; Kaarwan 28.88%; Buildnext 36.20%; Finemake 36.45%; Constrobot Robotics 23.72%; Imagimake 26.15% (from 2025-10-17). Ventures back channel and home-improvement adjacencies, not chemistry.
- **Imported technology (Technology Absorption, ARs):** hot melts (Jowat, 2018-19; FevicolJowat made in India from 2023); silicone sealant (received 2021-22, absorbed 2022-23); leather adhesives (2023-24); PU sealants and adhesives (received 2023-24; sealant absorbed FY25, adhesive FY26). Licensors not named.
- **Partners:** Jowat (Germany), CollTech (electronics adhesives; management called it "a Chinese/German company"; 2023-24), Hwaseung Chemical (Korea, footwear, 2026-09-28), Syn-Bios (Italy, leather, 2024-01-15), Kuraray (dental, Wizdent), GCP Applied Technologies (waterproofing membranes, 2022). Basic Adhesives LLC (USA) technology asset purchase 2023-04-18.
- **Araldite:** ₹2,196.46 cr cash for Huntsman Advanced Materials Solutions Pvt Ltd, completed 2020-11-03 (the "~₹2,100 cr" figure is pre-adjustment).
- Technical know-how intangible ₹17.77 cr; trademarks ₹1,334.31 cr; royalty income ₹6.95 cr.
- Company stance: "Most of the products have been developed through strong in-house R&D"; "two thirds of our sales come from in-house innovations". New categories usually arrive via a partner and are absorbed.

## 5. Products and chemistry

- **Woodworking (Fevicol):** PVAc emulsion white glues (SH, Marine 2003, Hi-per Star 2022, SpeedX, Ezeespray); HeatX solvent synthetic-rubber contact adhesive (toluene, heat to 170 C); SR 998 polychloroprene contact adhesive; 1K PUR moisture-cure (EN 204 D4); FevicolJowat hot melts. Acquired Falcofix (2013), Bluecoat (2014) ([02 §3.1](02-products-and-chemistry.md#31-woodworking-adhesives-fevicol-and-acquired-white-glue-brands)).
- **Instant/epoxy:** Fevikwik cyanoacrylate (ester undisclosed; 9-month shelf life, refrigeration recommended; Precision Pro, Gel, Advanced, Craft April 2024); M-Seal epoxy putty, PV Seal solvent cements; Araldite (Standard, Klear, Klad-X, Easy Fix; White X, Wud X, Stone-X launched Q2 FY27); Fevitite.
- **Sealants:** Feviseal GP (acetoxy silicone), Neutral Pro and Weatherproof Pro (neutral-cure; crosslinker undisclosed), acrylic Multipurpose, HY 100 (SMP), HY 200 ("hybrid polyurethane", isocyanate-free), HY 300 (silyl-modified PU); Fevicol Nail-free Ultra (no solvents or isocyanates); Dr. Fixit PS43 polysulphide.
- **Dr. Fixit (200+ products):** admixtures (LW+), crystalline (Krystalline), acrylic-cement (Pidifin 2K, Fastflex), SBR latex, acrylic coatings (Raincoat, Roofseal, Cool Roof; 10- and 12-year warranties), PU/polyurea/polyaspartic (Flexi PU, FlexiPU 500 GC, Superseal, TC 1000 Ultra, TankPro, Wonderproof), STPE (Triflex SmartTec), PMMA (Triflex), epoxies, MDI foams, bitumen membranes (Torchshield, Samshield), TPO/HDPE/KEE sheets, Terminator (cashew-nut-shell biocide).
- **Tile and stone:** Roff cementitious C2TE adhesives, Roff epoxy grouts; Roff Starlike (with Litokol, "patented quartz tech", 2021); NioPro (Grupo Puma); UnoFin plaster; Tenax Mastic.
- **Pigments (Vapi):** azo, Dioxazine Violet PV23 (first in India 1973), quinacridones (2005), benzimidazolones (2016-17), PY 183/191 (2019-20); Sarigam dispersion plant (2020). Steps: ethylation, nitration, reduction, diazotisation, condensation, cyclisation.
- **Industrial:** eight platforms (structural, hot-melt, water-based, solvent-based, 1K/2K reactive, sealants, coatings/anaerobics, polymer solutions); markets: footwear, leather, packaging, electronics and e-mobility, solar, dental. "Over 270 experts" in industrial R&D; 15,000 MT/month capacity at Mahad, Vapi, Dahej.
- **Art & craft:** Fevicryl, Fevistik, Fevicol MR, Fevigum, Rangeela. Others: M-Seal, Motomax, Steelgrip, Holdtite, WD-40 (distributed).
- **No Pidilite SDS with CAS composition is public.** Fevikwik ester, organotin in commercial products, oxime crosslinkers, NMA, cobalt driers, biocide identity are all `[UNVERIFIED]`.
- **Hazard-relevant chemistries:** toluene and other solvents; MDI isocyanates; BADGE epoxies; coal-tar epoxy; acetic acid from acetoxy silicones; possible MEKO from oxime silicones; formaldehyde (NMA PVAc, melamine finishes, phenalkamine route); biocides ([02 §4](02-products-and-chemistry.md#4-hazard-and-regulatory-landscape-molecular-level)).

## 6. Manufacturing

- **Plant counts conflict:** 33 national plants (BRSR FY26; 23 zero liquid discharge); 32 plants + 29 co-makers + 6 international set-ups + 45 warehouses (Q2 FY27 deck); "68 Manufacturing Units" (website, probably includes co-makers).
- **Real synthesis at few sites** ([02 §6](02-products-and-chemistry.md#6-in-house-manufacturing-chemistry-by-plant)): MIDC Mahad A-22/1 (VAM, acrylate, styrene, ethylene polymers, 34,644 MT/yr) and C-58 (PVAc/PVOH, actual 21,135 MT in FY19, half blended from bought-in PVAc); GIDC Dahej-III (acrylic/styrene emulsions; Pidicryl 120V maleic anhydride/di-isobutylene dispersant, must not exceed 125 C or "eruption"); SEZ Dahej (blending today; PVAc-PVOH emulsion 18,000 MT/yr and PU dispersion 2,400 MT/yr proposed; ferric sulphate catalyst); Shirwal (new 2,160 TPA line: phenalkamines by Mannich reaction of cardanol, polyamines and paraformaldehyde; polyamides, polyamines, polyester polyols, PU hardeners); Vapi pigments.
- **Polychloroprene plant (Distugil, bought 2008) never ran;** written down to scrap FY2019-20 (₹55 cr impairment). Dahej SEZ now buys chloroprene rubber.
- Most other plants appear to blend. New West India Fevicol plant commissioning Q1 FY27; Roff plants at Jadcherla and Bangladesh (FY25); automated Roff plant at Sandila, UP (2024).

## 7. R&D organisation and spend

- **Standalone R&D (₹ cr, total; % of revenue):** FY13 17.36 (0.52%); FY14 22.88; FY15 25.43 (0.58%); FY16 32.17; FY17 36.54; FY18 55.86 (1.02%, +53%, "Technology Platform and Synthesis group"); FY19 64.54; FY20 71.22; FY21 72.91 (1.17%, peak); FY22 84.27 (1.01%); FY23 82.36 (0.78%); FY24 90.39 (0.81%); FY25 104.90 (0.87%); **FY26 117.41 (capital 7.23 + recurring 110.18; 0.87%)**. CAGR FY15-FY26 14.9% vs revenue 10.7%. Under 1% for four years ([03 §1](03-rnd-organisation-and-spend.md#1-rd-spend-history)).
- **Consolidated R&D:** FY26 ₹114.63 cr (0.79%); below standalone since FY21, unexplained (probably intra-group eliminations `[UNVERIFIED]`).
- Recurring = 93.8% of R&D; 0.5% of recurring R&D ≈ ₹55 lakh; ₹50 lakh/yr ≈ 0.45% of recurring *(derived)*. Spend per R&D head ≈ ₹78 lakh/yr if 150 people.
- **Centres:** 5 in India + 1 Singapore. India = 3 own (DSIR-recognised TU/IV-RD/962: Marol and Ramkrishna Mandir Road, Andheri East, Mumbai; MIDC Mahad A-22; valid to 31 Mar 2027) + 2 subsidiary centres (ICA Pidilite at Baroda; Grupo Puma at Kishangarh). Older website claims of Thailand, Brazil, Dubai, USA centres are legacy; Americas exited March 2024 ([03 §2.4](03-rnd-organisation-and-spend.md#24-reconciliation-table-added-2026-12-03-by-the-gap-fill-stream)).
- **Singapore (Pidilite Innovation Centre Pte Ltd):** incorporated 2006-12-20; 61 Science Park Road, The Galen; registry activity "R&D chemical and technical consultancy"; parent paid ₹12.77 cr for "services received" in FY26 (₹11.28 cr FY25), ~11% of standalone R&D; remit: green raw materials and coatings for construction. FY25 mismatch: PICPL turnover ₹7.25 cr < parent's ₹11.28 cr payment.
- **Headcount:** only company-wide figure is "150+ R&D scientists with 2000+ years of cumulative experience" (March 2024 deck) / "Over 150 professionals" (website 2017-2024): a stale floor. "Over 270 experts" is the industrial (B2B) unit only, incl. application and process staff. TheOrg: 57 (crowd-sourced). ~25% of R&D product team trained in LCA.
- **People:** Anubhav Saxena joined 2018 as President - R&D, Chief R&D Officer from FY24 (Senior Management Personnel, not KMP). Predecessor Atul Bhatia (President - R&D FY17-18; "Chief R & D Officer" in FY19 ESOP list). Anil Bendale: Sr VP R&D CC (FY19), President R&D - CC (FY24). Shreerang Nabar: President R&D (Subsidiary), FY17.
- **Strategy wording (Technology Absorption):** FY14 "continue along present lines"; FY15 technology platform group; FY16 collaborations with CSIR-NCL, University of New Hampshire, Lehigh (emulsion polymers); FY18 Synthesis group; FY19 technology roadmap; FY20 "safe and sustainable products"; FY25 "new technology platforms"; FY26 "proactively seeks collaborations with domain experts and academic institutions" ([03 §3](03-rnd-organisation-and-spend.md#3-stated-rd-strategy-year-by-year-technology-absorption-boards-report-annexure)).
- **Sustainability R&D share:** 3% (FY22), 6%, 4.6%, 5.3%, **6.9% FY26 (~₹8.1 cr)**. FY25 and FY26 priorities: sustainable raw materials; replace solvent-based products with 100% solids, hot melts, water-based; recyclable packaging; reduce batch cycle time (FY25); **"Continuing to develop products meeting CMR compliance standards"** (first in FY25 BRSR). CMR handling safety guidelines in plants. LCA gate-to-gate, in-house, 22% of turnover in FY26 (4.2% FY25). QRA and LOPA started FY26. Fevicol Green "up to 98% natural ingredients" ([03 §5](03-rnd-organisation-and-spend.md#5-sustainability-cmr-and-lca-work-in-rd)).
- **Digital/AI:** no computational chemistry, molecular modelling or simulation in any AR, BRSR, SR, transcript or deck searched; AI use cases are marketing, HR, finance, manufacturing material variances (Q2 FY27). Only "simulation" mention: pigments QC web page.
- **Innovation statements:** "two thirds of our sales come from in-house innovations" (website); pioneer+growth vs core went 20:80 → 55:45 (May 2024); "2/3rd of our growth should come out of growing the core and 1/3rd ... innovation" (Oct 2024); pilot success "over 70%-75%" is great; pioneer = ₹100 cr in 3 years; "around 20 categories or 10 categories" in pioneering (Oct 2026): electronics, auto/EV, footwear, renders. Innovation share of sales never disclosed (declined twice).
- **IP:** "Intellectual Property Infringement" a key risk from FY25; labs use biometric entry, restricted phones, data-loss prevention; "Patent filing frameworks have been established". No patent counts disclosed ([03 §7](03-rnd-organisation-and-spend.md#7-intellectual-property)).
- **Other leads:** Cipy Polyurethanes amalgamated 2022 (not the PU import); Basic Adhesives (USA) assets 2023 possibly the leather technology `[UNVERIFIED]`; ICA UV-technology licence June 2024 `[UNVERIFIED]`.

## 8. Patents and IP

- **Visible portfolio:** 29 international families (Lens: 80 records). 20 Pidilite-originated; 9 acquired (8 expired polychloroprene families from Enichem/Polimeri Europa, 1 Sargent Art design). GreyB (third party): 127 patents, 86 families, 92 active, India 78 filings, so ~57 Indian-only families unseen (InPASS and PATENTSCOPE behind CAPTCHA) ([04 §1](04-patents-and-ip.md#1-summary)).
- **Filing style:** 1986-2020, 12 of 13 families name only founders (M B Parekh on 12, sole on 11; F15 soy binder with Mohanlal Digar). From Dec 2022 R&D scientists are named.
- **2024-06-11 burst:** five Indian applications IN202421045127-131 → PCT June 2025 → published 2025-12-18.
- **Key families:** F18 hybrid latex for traffic paint (EP3441434B1, 18 publications, 10 jurisdictions, inventor M B Parekh; most internationally protected); **F23 WO2025257731A1** spreadable SMP woodworking adhesive (Saxena, Kishor Pawar, Meenu Vijay, Rupesh Bhavsar, Shrikant Raut; claims DBTDL/dioctoate tin, amine, "guanidyl containing silanes" catalysts, moisture scavenger, aminosilane promoter; background "release of formalin", PVAc "susceptible to water and heat exposure"); F24 WO2025257744A1 1K polyurea dispersion; F25 WO2025257772A1 polyaspartic-polyurea hybrid ("VOC ... from incomplete monomer conversion"); F26 WO2025257763A1 1K alkyd-PUD self-crosslinking grout (soybean, linseed, tung, dehydrated castor; "cost-effectiveness"); F27 WO2025257733A1 silicone-modified alkyd polyaspartate ("silanes are very sensitive to moisture, hence limiting the shelf life"; "hardener stability"); F22 WO2024141823A1 high-solids self-thickening sealant latex; F28 WO2026180999A1 fluoro-acrylic emulsion with oligosaccharide (perfluorooctyl/decyl chains); F15 IN2013MU03712A soy-protein formaldehyde-free binder; F14 WO2011058575A1 2,3-dichlorobutadiene process.
- **Bench leaders from patents:** Anil Bendale and Samadhan Deore (F24-F27: PU, polyurea, polyaspartic, alkyd dispersions, grout); Santanu Roy (F22, F25, F28) and Indrajit Bramhecha (F25, F28: emulsions, fluoro-acrylic); Saxena's SMP team; Sandeep Magdum, Rajesh Manave (F22); Dinesh Salunke (F26); Swapan Kumar Ghosh (F25); Rituparna Kakati (F28).
- **No international families** on cyanoacrylate, epoxy, PVAc white glue, cementitious tile adhesive, pigments: Indian-only or trade secrets.
- **Acquired/inflows:** Basic Adhesives LLC (USA) assets 2023-04-18, USD 3 m, ₹24.91 cr intangibles, supplied luxury leather-goods brands (likely the leather-adhesive import); CIPY Polyurethanes 70% for ₹96.4 cr (2018), 100% in 2021 (₹60.49 cr), amalgamated 2022: floor coatings in PU, epoxy, polyurea, polyaspartic (overlaps F25, F27); Huntsman/Araldite (trademark; no technology licence found).
- **Money flows FY26:** know-how intangible ₹17.77 cr; royalty income ₹6.95 cr (Bangladesh ₹2.92 cr, MEA ₹1.36 cr); royalty paid ₹0.09 cr.
- **Enforcement:** Pidilite v Astral (Bombay HC, 2024-06-13), ad-interim injunction on design 310662 (M-Seal PV Seal container). Only case found.
- **Pain points in the company's own patent words** ([04 §7](04-patents-and-ip.md#7-chemistry-pain-points-stated-in-the-patents)): formaldehyde ("release of formalin"); PVAc water/heat weakness; cure kinetics tuning; organotin catalysts; 2K→1K (pot life, hardener stability); silane moisture sensitivity and shelf life; VOC from incomplete monomer conversion; emulsion stability at high fluoro-monomer load; UV/humidity durability and grout colour stability; siliconate CO2 precipitate; long dehydrochlorination; cost reduction.

## 9. People: R&D leadership and business owners

### Anubhav Saxena (Chief R&D Officer)

- **Role:** "Chief Research & Development Officer", Senior Management Personnel (AR26 L12437), not KMP (BRSR KMP = MD, JMD, ED-Finance & CFO, Company Secretary). FY26 ESOP grant 2,040 options (FY25: 950). Joined 2018-09-12 (ORCID) as President - R&D; website bio still says "President of Pidilite's Research & Development division". Reporting line not public; he is at most one level below the executive directors ([05](05-people-rnd-leadership.md#key-takeaways)).
- **Education:** PhD Chemistry IIT Delhi (1998-2002; thesis on polysilanes with carbosilyl side chains; supervisor likely Ravi Shankar and/or A. S. Brar `[UNVERIFIED]`); MTech IIT Delhi; MSc IIT Roorkee. Grew up in Meerut, studied in Bareilly (IndiSight).
- **Career:** NAIST/JST Japan postdoc 2002-04 (Michiya Fujiki group, helical polysilanes); GE India Technology Centre, Bangalore 2004-12; Momentive Technology Manager 2012-14; Momentive Global Technology Director, Corporate R&D 2014-18; Pidilite 2018-.
- **Record:** ~44 high-confidence publications (42 peer-reviewed; Macromolecules ×6); h-index ~17-20, ~800-1,100 citations; ~45 patent families (45 Momentive rows 2007-2018, 7 JST 2003-05, 1 SABIC 2007, 1 Pidilite: F23). FRSC; advisory boards of C&EN, ACS Omega, IAS Academy Trust (company-stated).
- **Research themes:** Si-H reactivity and hydrosilylation, siloxane microstructure "and its impact on their reactivity", hydrolysis-resistant carbosiloxane linkages, LSR cure kinetics, weak non-covalent Si···F-C and van der Waals interactions, silicone ionomers, hydrogels, demulsifiers, thermal-interface silicones. No computational-chemistry papers.
- **Pidilite-era papers:** epoxy filler composites with IIT Kharagpur (2026 ×3), natural-rubber electronics review (Small 2025), RP-HPLC method for PVP in adhesives (2024), nanofillers and adhesion review (ACS Omega 2022, 193 citations).
- **His views:** R&D measured by "conversion" (usable knowledge, "defensible value", future position); portfolio of incremental/cost-saving, near-future, and longer-horizon platform work; suggested split "20-30% futuristic", "40-50% new market-driven", "30-40% renovation and cost-optimization"; "Tools such as AI, data analytics, and simulation software are enhancing every stage of R&D"; "predictive modeling and IoT-enabled sensors are now being used to optimize formulations" (SiliconIndia, published by 2025-11-07); AI-led discovery needs internal maturity first (IndiSight 2026-06-10); "milestone-based research"; industry "must co-own" academic partnerships; IP is a friction point; values strategic IP and grant rates over filing counts; "Your product has to be idiot-proof"; "My Passion Project" scheme; design thinking (Zardosi fabric-glue example).
- **Talks:** Doon University summit (2025-03-01); NextGen Chemicals summit panel (2025-06-19); IIT Bombay Sarla Doshi lecture (~April 2026); ChemPharma R&D Summit panel (2026-10-27/28); IISER Kolkata colloquium and MoU (2026-10-14/15, `[UNVERIFIED]`); upcoming AMMES 2027 (IIT Kharagpur, Jan 2027) and CII Surface & Coating Expo (Chennai, June 2027).

### Other R&D and technical people

| Name | What is known | Latest evidence |
|---|---|---|
| Dr Anil Bendale | Sr VP R&D CC (FY19), President R&D - CC (FY24); lead inventor F24-F27 | PCT 2025-12-18 |
| Samadhan Deore | Co-inventor F24-F27 (dispersions) | 2025-12-18 |
| Santanu Roy, Indrajit Bramhecha | Emulsion polymers (F22, F25, F28) | 2026 |
| Dr Sandip Rajput | "Group Head - R&D FV" (FV probably Fevicol `[UNVERIFIED]`); water-based adhesives | 2026-11-09 |
| Dr Alok Khullar | "Senior Technology Leader"; spoke on formulation R&D data and digitalisation | 2025-12 |
| Dr Mohanlal Digar | Advisory role in R&D, IP, tech transfer; 32+ years; PVAc-tannin, cyanoacrylate PEI activator, epoxy papers | 2026 paper |
| Kanchan Nautiyal | First "Technology Leader - Analytical Laboratory R&D" | SR FY26 |
| Pradeep Gadekar, Vidula Ramdugwar, Hubert Fernandes | 2022 formaldehyde-scavenger paper (phenolic resins in CR contact adhesives) | 2022-2026 |
| Nihar Kundu, Aparna Guchait, Anand Gupta, Sadanand Sawant, Praneeta Shetty | Epoxy, rubber/nanofillers, analytical, emulsions (ICT dual), cyanoacrylate | 2021-2026 |
| Rajesh Chidambaram | Group Head - Technical Services (Industrial Products) | 2027 speaker list |
| Mehul Parikh | Advisor - CC business; CC R&D works on "indigenisation and value engineering" | 2026-06-23 |
| Dr Dien Pandiman | Executive Director, Singapore centre (stale, c.2016); no current head found | 2016 |
| Former: Manivannan Ramanujachary (R&D head PU technology 2018-23, now SABIC), Atul Bhatia, Shreerang Nabar, Ramnarayan Mohanty (President - Technology FY16-19) | | |

### Board and business owners

- Board: M B Parekh (Exec Chairman; Pidilite since 1972; UDCT, Wisconsin), A N Parekh (Exec Vice Chairman; "fostering innovation"; director of Pidilite Ventures), A B Parekh (Non-Exec Vice Chairman), Sudhanshu Vats (MD from 2025-04-10; ex-HUL, EPL, Viacom18), Kavinder Singh (JMD; ex-ITC, Asian Paints, Mahindra Holidays), Sandeep Batra (CFO from 2022-06), Swaminathan K (Operations), Bharat Puri (non-exec; MD until 2025-04-09), independents incl. Dr Vivek Raghavan (Sarvam AI co-founder, 2025-01-22) and Dr Naushad Forbes (2026-01-21).
- Senior management FY26: Manisha Shetty (CS), Vishal Malhan (CBO Emerging India), Yogesh Anand (CBO International), Sanjay Bahadur (Chief Growth Officer, CC), Rahul Kumar Sinha (CBO Consumer Products: Fevikwik, M-Seal, Araldite), Pankaj Bhargava (Chief Procurement Officer), Surendra Gupta (CBO Pigments), Manish Dubey (CBO Fevicol), Vivek Sharma (CIDO), Sandeep Tanwani (CMO), Durai Babu Sreenivasan (CBO Industrial Products, ex-Henkel, 2025-04-01), Rajesh Joshi (CBO New Businesses), Ami Parikh (President - Legal), Manish Airee (CBO CC Retail) and Huzefa Kanchwala (CBO Roff) elevated Oct 2026. Resigned FY26: Salil Dalal (CBO CC), Rahul Leo Gama (CHRO).
- **Academic links:** IIT Kharagpur (Rubber Technology Centre: Titash Mondal, Santanu Chattopadhyay; Materials Science Centre: Susanta Banerjee); ICT Mumbai (S. T. Mhaske, R. N. Jagtap, S. U. Mestry: emulsions, cyanoacrylate, tannin PVAc); historic CSIR-NCL, U New Hampshire, Lehigh (FY16). No computational collaborator found.

## 10. News timeline highlights (2022-2026)

Full timeline: [06 §1](06-news-and-strategic-moves.md#1-dated-timeline).

- **2022:** Cipy Polyurethanes merged (NCLT 2022-04-13); GCP Applied Technologies partnership for Dr. Fixit membranes (PREPRUFE, SILCOR, 2022-04-28); Meher Pudumjee joins board; Sandeep Batra CFO from 2022-06-01; Buildnext investment; 100X.VC venture partner; Q2 FY23 "input costs at an all-time high" (VAM ~$2,500/t).
- **2023:** Jowat hot melts at Vapi (FevicolJowat); Finemake; Solstice incorporated; Basic Adhesives assets (2023-04-18); Sargent Art (USA) wound down; Haisha launched; MEA to 100%; Litokol and Tenax JV plants at Amod with technology transfer (2023-06-20); Nina Percept to 100% (₹37.75 cr); Pepperfry (cumulative ₹93.56 cr, 2.47%); Imagimake; PidilitePuma MEA JV (UAE); NBFC (Pargro) announced; Vikas Kulkarni CBO Industrial Products.
- **2024:** Syn-Bios leather partnership (01-15); ICA SHA amended; Roff automated plant at Sandila (02-05); Vats/Singh named MD/JMD designate (02-29); March 2024 deck: "150+ R&D scientists", R&D spend up ">200% since 2015"; Pulvitec (Brazil) sold to Soprema (03-28; Americas exit); Q4 FY24: 10 new plants in FY24; RBI approves Pargro; CollTech exclusive distribution + Bangalore application lab (Sep-Oct 2024); Wify; bid for Akzo Nobel India (JSW Paints won).
- **2025:** Analyst Day (03-18): electronics, UnoFin, Haisha as pioneers; AI in procurement, lead management, audit, customer service; SBTi roadmap 2027-29. Vats MD, Singh JMD from 2025-04-10; Durai Babu Sreenivasan CBO Industrial; 1:1 bonus + ₹10 special dividend (Aug); ET interview: about a fifth of turnover from businesses small five years ago; Imagimake Series B (up to ₹34 cr); Piyush Pandey (Fevicol ads) died 2025-10-24; C-Techos to 100%; MagicDecor.
- **2026:** Rajesh Joshi CBO New Businesses (02-02); Q3 FY26 exports −13.5%; Pidilite Insignia Tanzania (02-24); West Asia conflict input spike (March); Fevicol Professional at IndiaWood with Jowat; Buildnext stake swapped for JSW One shares (04-29); FY26 AR (05-07); Q1 FY27 price increases across categories; Hwaseung footwear partnership (09-28, REACH/SVHC/Prop 65 compliant); Amit Agarwal CFO-designate (10-09; Batra retires 2027); Airee and Kanchwala SMP (10-27); Q2 FY27 margin squeeze; Sandip Rajput Group Head R&D FV (11-09).
- **Quarterly UVG (standalone):** Q4 FY24 15.2%; FY25 quarters 9.6%, 8%, 9.7%, 9.8%; FY26 9.9%, 10.3%, 9.3%, 15.3%; Q1 FY27 11.3%; Q2 FY27 10.7%. Standalone net sales: Q1 FY27 ₹4,237 cr (+22.2%), Q2 FY27 ₹3,982 cr (+21.7%); EBITDA margin Q2 FY27 20.4%; gross margin ~47.1% *(derived)*.
- **Regulatory:** only small GST input-tax-credit penalties (e.g. ₹16.03 cr, Feb 2025); no product-safety or environmental enforcement found.
- No acquisition of a research-led company in 2022-2026.

## 11. Management commentary (11 earnings calls, Q4 FY24 to Q2 FY27)

Full detail: [07](07-management-commentary.md).

- **Speakers:** Bharat Puri (MD to Q3 FY25), Sudhanshu Vats (MD from Q4 FY25), Kavinder Singh (JMD), Sandeep Batra (CFO), Amit Agarwal (CFO designate, Q2 FY27).
- **R&D barely mentioned:** three times in 11 calls (CollTech's "20% of the manpower is on R&D"; "Pidilite's strengths ... R&D and our solutioning approach"; "started work at R&D place" on electronics). Chief R&D Officer never appears. No analyst asked about R&D spend, headcount or reformulation.
- **CMR, formaldehyde, REACH, BIS never discussed.** VOC appears only as a product benefit (M-Seal Advanced "low on VOC and solvents").
- **Margin corridor:** EBITDA 20-24%, reiterated every call; won't exceed the ceiling ("open up the segments for competitors"); margins once fell "into the high teens".
- **Pricing mechanics:** replacement-margin pricing; pass through absolute rupee increase first; Fevicol +5% April 2026 and +7-9% May; company blended +4-5% April and +7-8% May; first round 12-15% on high-inflation items; Fevicol and Dr. Fixit round 2026-10-01, a further 3-5% planned; "competition tends to follow us almost to a T"; 60-75 days RM cover; "price in 2x of the cost increase" to hold a 50% gross margin.
- **Derived sensitivity:** VAM <4.5% of net sales; VAM +85% adds at most ~380 bps of gross-margin pressure, so non-VAM inputs caused at least half of the 720 bps fall.
- **Innovation framework:** core/growth/pioneer; 80:20 → 55:45; 1/3 of growth from innovation; pioneer success 70-75%; launch judged in 12-18 months; two former business CEOs scout new businesses full-time; new categories must match portfolio gross margin. Innovation share of sales declined twice.
- **Launches named:** Nail-free Ultra ("a different chemistry"), Hiper Star, Fevikwik extensions (Q4 FY24); Fevicol Relam (Q4 FY25); professional Fevikwik, NeoPro tile adhesive "from the Grupo Puma technology" (Q2 FY26); Fevicryl YUDU, screed additive, Fevicol Shoefix, FeviSeal (Q3 FY26); footwear adhesive, any-substrate adhesive (Q4 FY26); Fevicol X-PER ("anti-bending"), Multi Lock, M-Seal Advanced Solvent Cement (Q1 FY27, "fundamental innovations"); Araldite Wud-X, White-X, Stone-X, Dr. Fixit Kwik N Ezee (PU patch coating), Wonderproof (moisture-tolerant), Stainoff (Q2 FY27).
- **Partnership model (CFO):** "you get a foreign partner to India, where you contribute your knowledge of the Indian market, your distribution and the partner brings in maybe technology"; JMD: helps "to be an early mover"; JV products "gained very good market traction". CollTech "not material" in 6-12 months, "meaningful ... in 3 to 5 years"; electronics "could be a billion-dollar market by 2030"; qualification 12-24 months. UnoFin "has not delivered in line with our expectations" (Oct 2025), then "green shoots"; NioPro going from 1 to 4 plants.
- **Construction chemicals:** Roff tile adhesive grew 8-9× in 4 years to FY24; tile adhesive penetration "not more than 25%, at best 30%"; "4 out of 10 homes" do waterproofing; demand 70% repair/renovation, 30% new build; Pidilite Professional Solutions sells "systems" to architects.
- **Capital allocation:** cash "roughly close to INR 3,000 crores" (Oct 2025); capex 3-5% of revenue; M&A only at "substantial value", three tests: customer, channel, chemistry; VAM integration ruled out three times; Akzo bid; Haisha still a pilot.
- **AI:** manufacturing "material variances", marketing, HR, finance; top-30 leader AI workshop and hackathons (Q2 FY27). Not R&D.

## 12. Research ecosystem and peer benchmark (source: 08)

- **No public computational chemistry at Pidilite.** All 15 product papers found (2019-2026) are experimental. Examples: formaldehyde-scavenger paper 2022 (Gadekar, Ramdugwar, Fernandes; doi 10.1016/j.ijadhadh.2022.103122); PEI as cyanoacrylate activator with ICT, 2021 (doi 10.1016/j.ijadhadh.2021.102840); wattle tannin in PVAc, 2020; PVAc-VAE and PU-VAc papers with ICT (Prof. Mhaske), 2023 and 2026; a 2019 paper credits "Pidilite USA Innovation Center, Raleigh".
- **Academic links:** Pidilite is named funder on 7 ICT Mumbai chemical-engineering papers 2017-2025 (incl. BON-acid purification, 2017); Somaiya S4P symposium (Saxena on committee); IIChE Pidilite award since 2002.
- **Data culture signal:** Dr Alok Khullar on a Revvity Signals panel (6 Nov 2025) spoke of scattered legacy data and multivariate formulation data.
- **Technology inflows:** ICA UV licence (15 Jun 2024); Grupo Puma licenses technology to the JV (2019); Tenax 70% for ~₹80 cr (28 May 2020); Kuraray Wizdent (Jan 2025).
- **Hiring signals:** Head Technical Services R&D (Cipy, Pune); Senior Data Scientist (sales analytics). PeopleStrong portal showed "No Jobs Available".
- **R&D intensity vs peers:** Pidilite 0.87% / 0.79%; Asian Paints 0.41% (₹124.87 cr); Berger 0.25% (₹26.45 cr); Astral 0.03% (₹1.66 cr); H.B. Fuller 1.79% (USD 62.15 m); Saint-Gobain ~1.3%; Sika 2.5% (CHF 280.8 m); Arkema 3.1% (Bostik ~2.6%); Henkel 3.1% (Adhesive Technologies ~3.4%); BASF 3.3%; 3M 4.7%.
- **R&D headcount vs peers:** Henkel ~2,800; Sika 1,841; Arkema 1,800+; BASF ~9,000; Asian Paints 250+; Berger 97.
- **Peer computation:** Henkel AI (38% vs 8% success claim); Arkema MixAI; Sika Nuage; 3M computational chemistry; BASF supercomputer; Saint-Gobain with Microsoft Discovery. No peer shows public QM barrier work on adhesives, so DeepRealm's pitch is "ahead of what peers show publicly", **not** "proven at peers". In India only Tata Chemicals and Reliance mention computation. FOSROC (Saint-Gobain) competes with Dr. Fixit.

## 13. Earlier adhesives dossier (source: ../pidilite-adhesives.md, 2026-12-02)

- **Not QM-addressable:** thermoplasticity (Tg), coalescence (MFFT), thixotropy. Do not pitch these.
- **White glue (PVAc) by function:** PVAc; PVOH (85-89% hydrolysed) protective colloid; surfactants; persulfate/redox initiators; plasticisers; VAE/VeoVa comonomers; HEC/HEUR thickeners; crosslinkers (NMA, glyoxal, Al/Zr salts, EPI); isothiazolinone biocides.
- **QM-relevant problems:**
  1. *Formaldehyde vs water resistance (§4.1):* the crosslinker that buys EN 204 D3 (≥2 N/mm²) / D4 (≥4 N/mm²) water resistance often liberates formaldehyde. NMA releases formaldehyde (Carc 1B / Muta 2); acrylamide is Carc 1B / Muta 1B. Three TS calcs: cure barrier, crosslink hydrolysis barrier, CMR-liberating pathway barrier. Thresholds [UNVERIFIED], confirm against standards.
  2. *Hydrolytic shelf life / pH drift (§4.2):* acetate hydrolysis to PVOH + acetic acid; textbook TS, but check prior art first.
  3. *Chain transfer and grafting in VAc emulsion polymerisation (§4.3):* H-abstraction barriers/BDEs → branching → creep and rheology; research collaboration only, needs a kinetics model DeepRealm lacks.
  4. *Fevikwik cyanoacrylate stabiliser/accelerator balance (§4.4):* "most tractable problem in the whole account"; ~15-atom initiation barrier with water and stabiliser; candidate showcase for the 150 MI300X hours.
- **Forex (FY26):** used ₹1,450.69 cr vs earned ₹839.68 cr (net outflow ₹611.01 cr). Atul shows the same CMR signal.
- **Rule:** "the connection buys a question, not a pitch"; build nothing for Pidilite until they name a problem. Fix `deeprealm.in` (serves a voice-AI/NBFC page) and dead claims (49×, `kohn` as DFT engine) before the meeting.
- **Not established:** whether Pidilite has the pain; whether they already have the capability; any price point; whether adhesives should be a segment at all (it must replace something, not be added).

## 14. Opportunity map, meeting facts and gaps (sources: 09, 00)

**Ranked opportunities (E×F score):** 1 formaldehyde / toxic residuals (9); 2 tin-free (CMR-free) catalysts (6); 3 isocyanate cure selectivity / moisture tolerance (6); 4 silane shelf life vs cure (6); 5 cyanoacrylate initiation / stabiliser (6); 6 alkyd autoxidation / driers (6); 7 pigment impurities / photostability (6); 8 emulsion residual monomer (4); 9 epoxy cure / discolouration (4); 10 exterior weathering (4); 11 silicone cure by-products (3); 12 raw-material substitution (3); 13 thermal hazard (3); 14 electronics outgassing (2); 15 fluoro-acrylic (2); 16 biocides (1).

**First engagement shape:** one question, one sponsor, ranked shortlist; success = bench iterations / weeks saved; calibrate on a known result first; ~₹50 lakh/yr (≈0.45% of recurring R&D); NDA, surrogate molecules, can run on Pidilite infrastructure.

**Where DeepRealm does NOT help:** rheology, Tg, film formation, DoE/ML formulation, cement chemistry, colloids, adhesion mechanics, membranes, VAM procurement, LCA, generic "AI for R&D" pitch.

**Conflict settlements (00-index):** R&D headcount "150+" is stale; VAM figures for Q1/Q2 FY27 are company-stated; Atul Bhatia (not other spellings); Saxena is SMP, not KMP; CollTech described as "Chinese/German"; Haisha is Q4 FY23; Litokol is Italian; Araldite deal ₹2,196.46 cr; R&D centres 5+1; partner dependence is partial.

For the ten meeting facts, seven open meeting questions and the full gaps list, read `00-index.md` directly.

---

## How to use this file

When asked anything about Pidilite: answer from this file and the dossiers (00-09, `../pidilite-adhesives.md`), cite the dossier section, keep the [AR] / derived / [UNVERIFIED] labels, and say plainly when something is not in the research rather than filling from memory.
