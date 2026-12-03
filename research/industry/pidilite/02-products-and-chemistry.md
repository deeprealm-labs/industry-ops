# Pidilite Industries: Product Portfolio and Underlying Chemistry

Stream: product portfolio and chemistry. Prepared 2026-12-02/03 for a listen-first introductory meeting with Pidilite R&D leadership. The companion dataset is `data/products-chemistry.csv`, with 125 rows, one product or product family per row, each with a source URL and an as-of date.

## 1. Scope, method and evidence labels

**Sources, in order of authority.**

1. Pidilite's own annual reports: FY2025-26 at `sources/text/ar-2025-26-full.txt` and FY2024-25 at `sources/text/ar-2024-25-full.txt`.
2. Pidilite-published technical data sheets (TDS):
   - 121 Dr. Fixit TDS PDFs downloaded from the drfixit.co.in technical-data library.
   - 9 Feviseal and Fevicol TDS from sealants.pidilite.com.
   - 11 TDS from Pidilite MEA (pidilitemea.com).
3. Pidilite TDS copies hosted by third parties: IndiaMART and Crown Paints Kenya.
4. Pidilite brand and category web pages.
5. Trade press.

All downloaded PDFs are in `sources/pdf/products-*.pdf`, and their text is in `sources/text/products-*.txt`.

**Labels used in this document.**

| Label | Meaning |
|---|---|
| (TDS) | The chemistry is stated in a Pidilite technical data sheet |
| (brand page) | Stated on a pidilite.com or brand web page |
| [DOMAIN-INFERRED] | The chemistry is assigned from the product category, not from a Pidilite document |
| [UNVERIFIED] | A lead or memory that no source in this stream confirmed |
| derived | A calculation made here from sourced numbers |

**SDS finding.** No Pidilite safety data sheet with a Section 3 composition table (CAS numbers, hazard classes) could be retrieved from any public source.

- Pidilite TDSs say "refer MSDS" or "MSDS is available on request". An example is `products-tds-mea-fevicol-pedestal-glue.txt`: "A detailed MSDS is available on request."
- The one SDS URL found through search returned HTTP 404: a Dr. Fixit East Africa "USPRO Construction Foam" SDS issued by Pidilite MEA Chemicals LLC in 2016.

As a result, CAS-level composition in the CSV is either taken from TDS text (for example "Contains Diphenylmethane-4,4'-diisocyanate", "Diluent: Toluene") or marked [DOMAIN-INFERRED].

## 2. Portfolio structure (what the company says)

Pidilite reports two segments. The figures below are standalone shares of FY2025-26 sales, from AR FY26 lines 1413-1550.

| Segment / category | Share of standalone sales FY26 | Growth FY26 | Products named by the company |
|---|---|---|---|
| Consumer & Bazaar (C&B) | 81.6% | 12.0% | Adhesives, sealants, art & craft, construction and paint chemicals |
| - Adhesives & Sealants (adhesives, sealants & tapes) | 53.4% | 9.4% | Fevicol, Fevikwik, M-Seal, Feviseal, Araldite, Steelgrip |
| - Construction & Paint Chemicals | 22.6% | 20.3% | Dr. Fixit, Roff, Haisha, Unitint |
| - Art & Craft Materials etc. | 5.6% | 7.4% | Fevicryl, Fevistik, Fevicol MR, Rangeela |
| Business to Business (B2B) | 18.0% | 9.4% | Industrial adhesives, resins, projects, pigments |
| - Industrial Adhesives | 4.9% | 6.6% | "packaging, footwear, cigarette, automotive industry and joinery" (line 1531) |
| - Industrial Resins, Construction Chemicals (Projects), etc. | 9.7% | 18.9% | Polymer emulsions, Nina Percept projects, PPS |
| - Pigments & Preparations | 3.4% | -8.1% | Organic pigments (Vapi), dispersions (Sarigam) |

Source: `sources/text/ar-2025-26-full.txt` lines 1496-1550 (as of 31 March 2026). One quote: "Adhesives & Sealants category (adhesives, sealants & tapes) contributed 53.4% of the sales of the Company and grew by 9.4%."

The BRSR (business responsibility and sustainability report) section of the same report classifies turnover by NIC code (National Industrial Classification), at AR FY26 lines ~4250-4258:

- Adhesives and sealants, NIC 20295: 58.3%.
- "Pigments and preparations, paint chemicals, industrial resins etc.", NIC 20297: 35.7%.

The FY26 technology-absorption note lists R&D platforms as "adhesives, sealants, tile and stone solutions, resins, pigments, dispersions, intermediates, coatings, waterproofing, construction chemicals" (AR FY26 line 3888-3889). The FY25 version adds "synthetic resins ... thickeners, dispersants" (AR FY25 line ~2543).

**Company self-description (as of 2026-12-02).**

- pidilite.com/about says "two thirds of our sales come from in-house innovations".
- The same page lists "three fully equipped Pidilite R&D centres in India, two Pidilite Subsidiary R&D centres in Baroda (R&D ICA) and Kishangarh (R&D Groupopuma) and a cutting edge technical and research centre in Singapore."
- The industrial-adhesives site claims "a multidisciplinary team of over 270 experts" in R&D for Pidilite Industrial Products. It says the business invests in "rheology, chromatography, surface analysis, dynamic mechanical analysis, and particle characterization systems to understand chemistry at the molecular level" (https://industrial-adhesives.pidilite.com/about-us, accessed 2026-12-02).
- That 270 figure is for the industrial business only. This stream did not reconcile it against the group's total R&D headcount.

## 3. Brand map and chemistry platforms

### 3.1 Woodworking adhesives (Fevicol and acquired white-glue brands)

| Product | Chemistry | Basis | Key claims / standards |
|---|---|---|---|
| Fevicol SH | Water-based "synthetic resin" emulsion; PVAc homopolymer | TDS says synthetic resin; PVAc is [DOMAIN-INFERRED] | 200-300 poise, pH 4-6, "non-flammable and non-toxic" |
| Fevicol Marine | Water-resistant white glue (crosslinkable PVAc or VAE) | [DOMAIN-INFERRED] | Launched 2003. No Pidilite source for an EN 204 D3 rating [UNVERIFIED] |
| Hi-per Star, Hi-Per, SpeedX | White glues | [DOMAIN-INFERRED] | Hi-per Star launched 2022, "highest anti-bubble"; GreenPro certified |
| Relam, Plastiklok, Probond / Edgelok | Laminate-on-laminate, WPC and PVC adhesives | Undisclosed | "Category-first" variants (brand page) |
| Ezeespray | Spray white adhesive | Undisclosed | "India's first spray white adhesive" (company claim) |
| HeatX | Solvent-borne synthetic-rubber contact adhesive | TDS | Heat resistance to 170 C; diluent toluene; flash point 0-4 C; "Free from Benzene" |
| SR 998 | Synthetic-rubber contact adhesive (polychloroprene) | Brand page; polychloroprene is [DOMAIN-INFERRED] | Also sold to footwear (SR 998 FW/TF) |
| 1K PUR | Moisture-curing PU prepolymer | TDS (Crown Paints Kenya copy) | DIN EN 204 D4, tested by ift Rosenheim (report 505 32054/2e); WATT 91 |
| FevicolJowat / Jowatherm | Thermoplastic and reactive hot-melts | Company timeline | Jowat partnership 2017; local manufacture 2023 |

Pidilite also acquired regional white-glue brands: Falcofix in 2013 and Bluecoat in 2014 (brand pages).

**Chemistry note.** Pidilite's core is vinyl-acetate emulsion chemistry. The industrial site lists "Styrene Acrylates, VAM Copolymers, Hot Melt Adhesives, PU Sealants, Lamination Grades" as manufactured technologies at Mahad, Vapi and Dahej, with "a total installed capacity of 15,000 MT per month" (https://industrial-adhesives.pidilite.com/about-us).

**Vinyl acetate monomer (VAM) supply.** Pidilite's associate Vinyl Chemicals (India) Ltd (40.64% held) is described as "Trading in chemicals" (AR FY26 line 16562). Standalone "Purchase of Goods" from it was ₹558.39 crore in FY26, against ₹570.10 crore in FY25 (AR FY26 line 10599).

Derived: those purchases are about 4.8 times the FY26 standalone R&D spend of ₹117.41 crore. That the purchases are mainly VAM is [UNVERIFIED]. The AR does say that in 2008 the "VAM Manufacturing Unit of VCIL" was demerged into Pidilite (line 19192).

### 3.2 Instant, epoxy and repair (Fevikwik, M-Seal, Araldite, Fevitite)

- **Fevikwik.** Cyanoacrylate. The TDS says only "instant bonding multipurpose cyanoacrylate adhesive", and the brand page names no ester. That it is the ethyl ester is [DOMAIN-INFERRED].
  - The Fevikwik 495 TDS gives 40-50 cP viscosity, fixture in under 15 s, a -50 to +80 C operating range and a 9-month shelf life.
  - Four variants (Precision Pro, Gel, Advanced, Craft) launched in April 2024 (Hans India, 3 April 2024).
  - The ethyl cyanoacrylate CAS number 7085-85-0 and the H315/H319/H335 hazard statements come from non-Pidilite SDSs [DOMAIN-INFERRED for Fevikwik].
- **M-Seal.**
  - Epoxy putties: "Mix the resin and hardener in equal volumes" (mseal.in). The bisphenol-A epoxy and amine hardener assignment is [DOMAIN-INFERRED].
  - PV Seal solvent cements for PVC, uPVC and CPVC since 1995; Coex packs from 2019.
  - PTFE tape and plumber liquid sealant.
  - Ezyseal elastomeric sealant and an acrylic bathroom/kitchen sealant (the sealants entry was in 2020).
- **Araldite.**
  - Acquired in 2020. The pidilite.com/about timeline says "Pidilite acquired Araldite, Huntsman Group's Indian subsidiary". The Araldite brand page itself does not mention the acquisition. Variants: Standard, Klear 5/20/120, the "newly launched" Klad-X and Easy Fix.
  - Positioned for stone fixing: 65k dealers and 60k contractors (brand page).
  - No Pidilite TDS or SDS found. Bisphenol-A resin appears only in retailer listings [UNVERIFIED].
- **Fevitite.** Epoxy adhesives (brand page). It is also named under "Structural Adhesives: High-performance epoxy, acrylic, polyurethane (PU), and hybrid adhesive systems" (industrial R&D page).

### 3.3 Sealants (Feviseal, Fevicol construction adhesives, Dr. Fixit)

| Product | Cure chemistry (TDS) | Notes |
|---|---|---|
| Feviseal GP, GP Pro / Acetoxy | One-part acetoxy (acetic) cure silicone | Releases acetic acid. TDS: "Do not inhale the vapors of the sealant released directly during curing" |
| Feviseal Neutral Pro, Weatherproof Pro | One-part neutral-cure RTV silicone | -40 to +150 C (both TDSs). ISO 11600 F-20HM is stated only in the Weatherproof Pro TDS; Neutral Pro is described as "medium modulus". Crosslinker (oxime or alkoxy) not disclosed |
| Feviseal Multipurpose, Bathroom & Kitchen | Siliconised water-based acrylic | ASTM C834; antifungal ASTM G21 (fungicide undisclosed) |
| Feviseal HY 100 | Silyl-modified polymer (SMP) | "new generation isocyanate-solvent free sealant"; ASTM C920, ISO 11600 |
| Feviseal HY 200 | "hybrid polyurethane" (isocyanate-free) | ASTM C920 |
| Feviseal HY 300 | High-modulus hybrid sealant-adhesive; TDS "Chemical base: Silyl Modified Polyurethane Technology" | Paintable; ISO 11600 F25HM, ASTM C920 |
| Fevicol Nail-free Ultra | Moisture-cure elastic adhesive | "does not contain any solvents or isocyanates" |
| Fevicol ACP FIXX | Contact adhesive-sealant | Cleanup with acetone, mineral turpentine or toluene; composition undisclosed |
| Dr. Fixit Pidiseal PS43 | Two-part polysulphide | Fuel-resistant (airports); curing agent undisclosed |
| Dr. Fixit PU Sealant (MEA) | One-part PU | ASTM C920, F25LM |

**Imported technology (company statement).**

- AR FY25 (line ~2559): "The technology for manufacture of Silicone Sealant, received by the Company during the year 2021-22, was fully absorbed during the Financial Year i.e. 2022-23."
- AR FY26 (line 3903): "The technology to manufacture polyurethane sealants and adhesives, received by the Company during the year 2023-24, the sealant part was fully absorbed during the Financial Year i.e. 2024-25. The Adhesive part was absorbed during the Financial Year 2025-26."
- AR FY25 (line ~2562) also records a "technology to manufacture adhesives for leather applications" received and absorbed in 2023-24.
- The licensor is not named in either report.

### 3.4 Waterproofing and construction chemicals (Dr. Fixit, about 200 products)

The category page claims "200+ Products", "1 L+ Trained Contractors" and "Over 1000 Cr Sq.Ft. Waterproofed In Last 25 Years" (https://www.pidilite.com/categories/waterproofing). The TDS library shows that Dr. Fixit is a multi-chemistry portfolio, not a single technology.

| Chemistry family | Products (TDS-backed) | Reactive or hazard-relevant species |
|---|---|---|
| Plasticiser/polymer admixtures | LW+, LW+ Super, Plaster Master, Powder Waterproof (IS 2645), Hyproof SW (corrosion inhibitor) | Surfactants; inhibitor undisclosed |
| Crystalline | Krystalline, Polyplus CP, Polyplus CP Admix (EN 934-2) | Reacts with "calcium hydroxide ... formation of billions of needles like non-soluble crystals" |
| Acrylic polymer-modified cementitious | Pidifin 2K, Fastflex/Ultra, Hydrocem/Super, Crack-X Powder | Acrylic emulsion plus cement |
| SBR latex | Pidicrete URP, Super Latex | Styrene-butadiene |
| Acrylic and acrylate-hybrid coatings | Raincoat Classic ("Reactive Acrylate Copolymer"), Raincoat Select ("Acrylate and Flutyne"), Raincoat Star, Raincoat Neo, Roofseal Classic ("Acrylate PU hybrid emulsion ... nanofibers"), Roofseal Select ("Acrylate-Silicon"), Roofseal Ultra ("polyurethane hybrid ... Flutyne"), Cool Roof ("APEO free ... UV cross-linkable polymer", SRI 108), Bathseal Select (EN 14891) | Biocides; possible fluorochemistry in "Flutyne" [UNVERIFIED] |
| Moisture-cure and 2K PU / polyurea / polyaspartic | Flexi PU 270(I) (ASTM C836), FlexiPU 500 GC ("coal tar free, urethane/polyurea"), Superseal 500/900 (PU-polyurea hybrid), Superseal 4500 PUH ("Part A ISO and Part B AMINE", 100% solids), TC 1000 Ultra (polyaspartic), TankPro W ("US FDA 175.300" potable), Wonderproof 100 | Isocyanates |
| Silane-terminated | Triflex SmartTec ("STPE ... Solvent-free & Isocyanate-free") | Alkoxysilane |
| PMMA reactive resins | Triflex ProTect, ProDetail, Cryl Primer 222 plus Triflex Catalyst ("oxygen-rich chemical product which functions as an initiator") | MMA monomer; peroxide initiator [DOMAIN-INFERRED] |
| Epoxy | Epoxy Injection Grout (BS 6319, ASTM C881), Epoxy Bonding Agent, Pidigrout EG-3, Cipoxy 16D, Superseal P 200 WB (water-based epoxy primer), Zinc Rich Primer (BS 4652), Coal Tar Epoxy | Bisphenol-A diglycidyl ether (BADGE) and amines [DOMAIN-INFERRED]; coal-tar pitch |
| PU injection and foams | PU Plain / Foam Injection, Inject PU 200, Foamshield / Blueseal ("polymeric MDI based"), USPRO Foam (Pidilite MEA TDS, verbatim with its typo: "Contains Diphenylmethane – 4’4 – diisocyaante") | MDI |
| Acrylate gel injection | Inject AC 300-HP ("non-hazardous, Hydrophilic acrylate based gel") | Acrylate, not acrylamide |
| Bitumen | Torchshield (APP), Samshield (SBS; PS 3500 AR with the "Preventol" anti-root additive), Bitufix emulsion, Torchshield Primer (solvent, flash point 38 C), Bathseal Tape | Bitumen fumes and polycyclic aromatic hydrocarbons (PAH) during torching [DOMAIN-INFERRED] |
| Thermoplastic sheets | Prebond (HDPE plus pressure-sensitive adhesive), Flexshield TPO ("chlorine free and plasticizer free"), FiberTite (KEE) | None notable |
| Cementitious repair | Micro Concrete and Polymer Mortar HB (EN 1504-3 R4), Pidigrout 10M, Instant Leak Plug, Piditop 333 | Cement alkalinity |
| Botanical biocide | Terminator ("Anacardium Pericarp extract") | Cashew-nut-shell-liquid phenolics are skin sensitisers [DOMAIN-INFERRED] |

Sources: `sources/text/products-tds-drfixit-*.txt`, downloaded 2026-12-02 from https://www.drfixit.co.in/resources/library/technical-data/. The TDSs are undated.

### 3.5 Tile and stone (Roff, partners)

- **Roff cementitious adhesives.** Roff tile adhesives are polymer-modified cementitious: "highly polymer modified water resistant, single component, cement based adhesive" (Roff Tile NSA TDS, Pidilite MEA).
  - Classified to ISO 13007-1 / EN 12004 C2TE and ANSI 118.4.
  - "VOC Content <1% (complies to EMICODE EC1)".
- **Roff epoxy products.** Roff Tile EP and Grout EP are "three component, solvent free water cleanable epoxy", classified EN 13888 RG and ISO 13007-1 R2T.
- **Roff Starlike.** An epoxy grout co-developed with Litokol Italy, launched pan-India in 2021, "with patented quartz tech". The tile page also says "Flagship offerings like Starlike are patent-protected" (https://www.pidilite.com/categories/tile-and-stone-fixing).
- **Joint ventures.**
  - Litokol (60:40): "from epoxy to urethane to ground and specific epoxy adhesives".
  - Grupo Puma (50:50): technical mortars and plasters.
  - Tenax (70%): stone adhesives, surface treatments, coatings, abrasives.
  - Per the company timeline, Litokol and Tenax "transferred technology to Pidilite in the Joint Venture" in 2023.
- **Tenax Mastic.** Claimed as "India's First Marble Joint Filler". Its unsaturated-polyester and styrene chemistry is [DOMAIN-INFERRED].
- **Scale.** The tile page claims "over 80 specialized products", "100,000+ contractors" and 14 manufacturing units.

### 3.6 Paints, wood finishes, colourants

- **Haisha Paints.** Interior emulsions, primer and floor coat, launched 2023-24.
- **ICA Pidilite.** A 50:50 JV with ICA Italy for wood finishes, with an R&D centre at Baroda.
- **Wudfin.** "Wudfin PU11 and Wudfin Melamine" top coats.
- **Unitint and Piditint.** Stainers.
- **Industrial business.** Sells water-based polymer emulsions and polyurethane dispersions (PUDs) for wood coatings "meeting low-VOC and REACH compliance standards". It also sells road-marking emulsions said to be accredited by AETEC, BASt and CSIRO (industrial-adhesives.pidilite.com polymer-solutions pages).

### 3.7 Organic pigments (B2B)

The pigment business is the most "synthesis-chemistry" part of Pidilite (https://pigments.pidilite.com/about-us, accessed 2026-12-02).

- **Plants.** Vapi units manufacture "Azos, Dioxazine Violet (PV23), Quinacridones and HP-Azos". A dispersion plant at Sarigam opened in 2020.
- **REACH registrations.** "Violet 23, Violet 19, Red 122, Red 112, Red 188, Orange 34, Orange 64, Yellow 74, Yellow 191 and Yellow 83".
- **Milestones.**
  - 1973: "First in India to produce Violet 23".
  - 2005: quinacridones PR 122 and PV 19.
  - 2016-17: benzimidazolones.
  - 2019-20: PY 183 and PY 191.
- **Stated R&D chemistry.** "Chemical reactions expertise in processes like Ethylation, Nitration, Reduction, Diazotization, Condensation, and Cyclization". Also "Development of synergists and pigment solid solutions".
- **Performance.** Pigments & Preparations declined 8.1% in FY26 and are 3.4% of standalone sales (AR FY26 line 1546).
- **Leadership.** A dedicated "Chief Business Officer - Pigments" is listed among key personnel (AR FY26 line 4084).

### 3.8 Industrial adhesives and specialities (B2B)

- **Platforms.** The industrial R&D page lists eight:
  - Structural (Fevitite, Zorrik).
  - Hot-melt (Ultramelt, Jowatherm).
  - Water-based (Fevicol, Pidivyl, Pidicol, Pidilam).
  - Solvent-based (SP and PL series).
  - 1K and 2K reactive / dual cure.
  - Sealants (Feviseal, Autopro, SIMP).
  - Coatings, cleaners, anaerobics and RTV (Zorrik).
  - Polymer solutions.
- **Markets.**
  - Footwear and leather goods; leather chemicals (retanning agents, acrylic binders, PU base and top coats).
  - Packaging and converting.
  - Electronics and e-mobility: thermal interface materials, potting, conformal coatings, EV battery structural bonding.
  - Solar: junction-box potting, frame sealing.
  - Dental: the Wizdent brand with Kuraray, whose Panavia range has "a proprietary built-in silane coupling agent and 10-MDP monomer".
- **Product card.** "Pidiprimer EP 294 ... Flammability: Flammable ... Facilitates the adhesion of polyurethane adhesive to difficult substrates".

### 3.9 Art and craft, other consumer products

| Brand | Products and chemistry | Basis | Claims |
|---|---|---|---|
| Fevicol MR | PVAc white glue | [DOMAIN-INFERRED] | 2023 "New shape of Fevicol MR" (brand page). The "India's First Ergonomic Adhesive Bottle" claim is not on the brand page; a search snippet attributes it to pidilite.com/fevicol-mr, which returned HTTP 404 on 2026-12-03 [UNVERIFIED] |
| Fevistik / Fevistik Power | Glue sticks | Chemistry undisclosed | Power (2022) is "The First multisubstrate gluestick in India" |
| Fevigum | Synthetic gum | Brand page | EN 71 |
| Fevicryl | Water-based acrylic, fabric and glass colours; Mould It epoxy compound | Brand page | "India's first brand to launch pastel acrylic colour kits" |
| Rangeela | Tempera, dough, glitter | Brand page | None |

Other consumer brands:

- Motomax (auto care) and Steelgrip ("fire retardant (self-extinguishing)" PVC tape).
- Holdtite (solvent cement, PTFE tape, liquid sealants) and Zorrik 88 (penetrant).
- D-Klog, Brite-O and Stain Off (household).
- WD-40 is distributed for WD-40 Company.

## 4. Hazard and regulatory landscape (molecular level)

Pidilite states its direction of travel in the BRSR (business responsibility and sustainability report), AR FY26 lines ~4943-4947 and `ar-2025-26-brsr.txt` lines ~505-513. The R&D sustainability work includes:

- "Identifying, developing and replacing sustainable raw materials".
- "Replacing hazardous solvent-based products with safer alternatives such as 100% solid products, hot melts and water-based products".
- "Replacing non-recyclable plastic packaging with recyclable plastics".
- "Continuing to develop products meeting CMR compliance standards."

The share of R&D spend on such environmental and social technologies was 6.9% in FY26, up from 5.3% in FY25 (BRSR P2 table).

Hazard-relevant chemistries found in the portfolio:

| Hazard class | Where it occurs | Evidence |
|---|---|---|
| Aromatic and aliphatic solvents | Fevicol HeatX (toluene), contact adhesives (SR 998, Fevibond), Torchshield Primer, Pidiprimer EP 294, PVC solvent cements | HeatX TDS: "Diluent: Toluene"; flash points 0-4 C and 38 C |
| Isocyanates (MDI; HDI-type [DOMAIN-INFERRED]) | 1K PUR, Pedestal Glue, USPRO foam, Foamshield/Blueseal, PU injections, Flexi PU, Superseal, TankPro, PU sealant | USPRO TDS: "Contains Diphenylmethane – 4’4 – diisocyaante" (sic); Foamshield/Blueseal TDS: "polymeric MDI based system" |
| Isocyanate-free replacements (already in market) | Feviseal HY 100/200, Nail-free Ultra, Triflex SmartTec | TDS: "isocyanate-solvent free" |
| Epoxy (BADGE sensitisation) | M-Seal, Araldite, Fevitite, Roff EP, Dr. Fixit epoxies, Fevicryl Mould It | [DOMAIN-INFERRED] |
| Coal-tar pitch (PAH) | Dr. Fixit Coal Tar Epoxy | TDS: "dehydrated coal tar, liquid epoxy resins and curing agent ... and solvent" |
| Cure by-products | Acetoxy silicones (acetic acid); oxime silicones possibly MEKO, EU Carc. 1B [UNVERIFIED which crosslinker]; methoxysilane hybrids (methanol) [DOMAIN-INFERRED] | Feviseal GP TDS |
| Formaldehyde sources | NMA-crosslinked D3 PVAc [DOMAIN-INFERRED]; melamine wood finish (Wudfin) [DOMAIN-INFERRED] | None from Pidilite |
| In-can biocides and fungicides | Water-based coatings and sealants ("additives & biocides", Raincoat Waterproof Coating TDS; ASTM G21 antifungal) | Identity not disclosed |
| APEO | Cool Roof Coating claims "APEO free" | TDS |
| Pigment impurities | PY 83 and other diarylides (possible 3,3'-dichlorobenzidine above ~200 C); PCBs in PV23 | [DOMAIN-INFERRED] |

## 5. Launches and "first" or patent claims, 2023-2026

| Year | Launch / claim | Source |
|---|---|---|
| 2023 | Dr. Fixit Raincoat Star (10-year warranty coating) | Dr. Fixit brand timeline, pidilite.com/consumer-brands/dr-fixit |
| 2023 | Fevicol MR new shape; Fevicol Gluedrops revamp. The "India's First Ergonomic Adhesive Bottle" wording is [UNVERIFIED] (not on the brand page) | Brand page, pidilite.com/consumer-brands/fevistik-and-fevicolmr |
| 2023 | Litokol and Tenax technology transfer; FevicolJowat hot-melts made in India | pidilite.com/about timeline |
| 2023-24 | PU sealant and adhesive technology received (absorbed FY25 and FY26); leather adhesive technology received | AR FY25 ~2559-2567; AR FY26 3903 |
| 2024 | Haisha Paints interior range | pidilite.com/about timeline |
| April 2024 | Fevikwik Precision Pro, Gel, Advanced, Craft | Hans India, 3 April 2024 |
| FY25 | New Roff tile-adhesive plants at Jadcherla (Telangana) and in Bangladesh | AR FY25 lines ~485-553 |
| Feb 2025 | Paper coatings (water and grease resistance, cold seal) | PrintWeek India, 4 February 2025 |
| Oct 2025 | Pidilite Professional Solutions (PPS) vertical; Building Envelope Solutions "reduce energy costs by up to 50%" | ACETECH press release, 14 October 2025 |
| Dec 2025 | "India's first hot-melt adhesive capable of running at sub-100°C" (leveraging the Jowat partnership); "It is also launching Bio-based hotmelts" and "a mineral-oil-free (MOAH) adhesive grade" (described as launches under way, no date given) | Packaging South Asia, 2 December 2025 (third-party report) |
| FY26 | Fevikwik "KwikGPT", an AI-inspired campaign to "engage young audiences" (marketing, not a product); Pidilite Insignia Limited, Tanzania, incorporated as a "joint venture company" "to carry on business of construction chemicals and waterproofing material", 55% held by Pidilite International Pte Ltd and consolidated as a subsidiary w.e.f. 24 February 2026 | AR FY26 lines 677-689, 2141-2148, 4393, 17943 |
| June 2026 | Fevicryl YUDU children's art range | Search snippet only [UNVERIFIED] |

Earlier claims still in use:

- Raincoat, 2008: "India's first external wall waterproof coating brand".
- Roofseal: "India's 1st Waterproofing Solution Without Reconstruction" [UNVERIFIED]: not on the Dr. Fixit brand page, not in the Roofseal TDSs, and not found by web search on 2026-12-03. The brand page's 2019 entry describes Roofseal as "a high performance, 2 component acrylic polymer that bonds well with roof slabs".
- Roff Starlike: "patented quartz tech" (tile category page) and "patented Quartz technology" (Roff brand page); pan-India launch 2021.
- Fevistik Power, 2022: "first multisubstrate gluestick in India".
- PV23 in 1973.

The FY25 and FY26 annual reports do not list individual product launches. The quarterly press releases for Q4 FY26 and Q1 FY27 mention "innovation" only in general terms (`sources/text/products-pr-q4fy26-2026-03-31.txt`, `products-pr-q1fy27-2026-06-30.txt`).

## Opportunity signals for DeepRealm

These are places where molecular-scale chemistry (barriers, degradation pathways, cure kinetics, stability, by-products, substitution) plausibly matters. Weak signals are flagged as weak. None of this is evidence that Pidilite has asked for such work.

1. **Isocyanate-free and solvent-free substitution (strong signal).** The BRSR names solvent replacement and "CMR compliance" as R&D priorities. The portfolio already spans silyl-terminated polymers (HY 100/200, Nail-free, SmartTec) alongside many MDI-based products.
   - Cure mechanisms are computable: alkoxysilane hydrolysis and condensation barriers, tin versus amine catalysis, methanol versus ethanol release.
   - So are isocyanate reactions with water, polyol and amine (urea/urethane selectivity, CO2 foaming), and blocked- or latent-amine design for damp concrete (FlexiPU 500 GC).
2. **Silicone cure by-products (medium).** Pidilite received imported "technology for manufacture of Silicone Sealant" in 2021-22 (AR FY25; the licensor is not named) and sells acetoxy and neutral-cure grades. If the neutral grades use oxime crosslinkers, MEKO is an EU Carc. 1B concern. Comparing alkoxy, oxime and other leaving groups by hydrolysis barrier and by-product is a classic computational screen. Whether it applies depends on the actual crosslinker [UNVERIFIED].
3. **Formaldehyde-free water-resistant white glue (medium, needs confirmation).** If Marine and Hi-per are crosslinked PVAc using N-methylol acrylamide, formaldehyde release and alternative crosslinkers (Al/Zr salts, silanes, isocyanate-free) are a known industry problem. Pidilite's actual chemistry is unconfirmed. Ask before assuming.
4. **Pigment synthesis chemistry (strong for molecular work, small in revenue).** The pigment R&D statement lists nitration, diazotization, condensation and cyclization, plus "pigment solid solutions" and "synergists". This is the most natural fit for first-principles tools:
   - Reaction barriers and regioselectivity in azo coupling and quinacridone or dioxazine cyclization.
   - Impurity formation (PCBs in PV23; dichlorobenzidine from diarylides). Both are industry-level concerns [DOMAIN-INFERRED]; no Pidilite source mentions them.
   - Thermal and photostability, which bears on high-performance pigment grades.
   - Caveat: pigments are only 3.4% of standalone sales and declined in FY26.
5. **Durability and weathering of exterior and roof coatings (medium).** The 10-12 year warranties on Raincoat and Roofseal (10 years for Raincoat Classic, Raincoat Star and Roofseal Classic; 12 years for Raincoat Select and Roofseal Select), the Roofseal Ultra claim of "excellent weathering resistance (up to 15 years) when reinforced" (a performance claim, not a warranty), "UV cross-linkable polymer", "Flutyne" and acrylate-silicone hybrids all rest on photo-oxidation, hydrolysis and dirt-pickup chemistry. Bond dissociation energies (BDE), radical pathways and hydrolysis barriers can rank candidate binders. Field ageing, however, is dominated by formulation and morphology, so the computational contribution is partial.
6. **Cyanoacrylate stability and shelf life (medium).** Fevikwik's TDS gives a 9-month shelf life with refrigeration recommended. Modelling anionic initiation and stabiliser (acid, radical inhibitor) chemistry is tractable.
7. **Cementitious and crystalline admixtures (weak for quantum chemistry).** The crystalline, SBR and acrylic-cement products depend on hydration chemistry and microstructure. These are better suited to empirical or mesoscale methods. Do not lead with this.
8. **Bitumen, TPO, HDPE and KEE membranes (weak).** Mostly sourced or licensed membrane technologies. Little molecular-design leverage.
9. **Biocide and in-can preservative substitution (medium, speculative).** Biocides are present but undisclosed. If isothiazolinones are used, regulatory pressure (sensitisation) creates a substitution problem. Confirm first.
10. **Raw-material substitution and price volatility.** The AR says key raw materials "are derivatives of commodities such as crude oil" and that "prices of all major inputs have risen steeply" due to the West Asia conflict (AR FY26 lines ~1575-1585, 12985). A trade report says bio-based hot-melts are being launched (Packaging South Asia, 2 December 2025). Computing property equivalence for bio-based monomers (reactivity ratios, Tg contributions) is plausible, but the value would be modest without experimental partners.

## Open questions to ask in the meeting

1. Which platform teams own which chemistries? For example, emulsion polymers (VAM, acrylic, SBR), reactive systems (PU, epoxy, silane), silicones, pigments. Where does the Singapore centre (Pidilite Innovation Centre Pte Ltd) fit?
2. For the 2023-24 PU sealant and adhesive technology licence, now absorbed, what problems remain open? These could include cure speed, bubbling, adhesion to damp concrete, or shelf stability.
3. What does "products meeting CMR compliance standards" mean in practice? Which substances are on Pidilite's internal restricted list (for example toluene, MEKO, NMA/formaldehyde, isothiazolinones, coal tar)?
4. Do Fevicol Marine and Hi-per Star rely on a crosslinker? Is formaldehyde release a customer or regulatory concern, for example for export markets or GreenPro?
5. Which neutral-cure crosslinker do the Feviseal Neutral and Weatherproof grades use? Is there a programme to move away from oximes?
6. In pigments, which steps limit yield, purity (PCB or amine impurities) or cost? Is computational screening of solid solutions or synergists of interest?
7. How does R&D currently use simulation (molecular modelling, DFT, cheminformatics)? Is it in-house, with academic partners, or with vendors? Which past collaborations worked?
8. How are the 10-12 year coating warranties (and the "up to 15 years" weathering claim) validated? Is accelerated-ageing correlation a bottleneck?
9. Which raw-material substitutions became urgent after the 2026 input-price spike?
10. Would Pidilite share non-proprietary model problems, for example a published monomer or crosslinker, for a paid pilot under an NDA?

## Gaps

- **No SDS composition data.** No public Pidilite SDS with CAS numbers was found. All CAS-level and hazard-class assignments, apart from the few compounds named in TDSs (MDI, toluene), are [DOMAIN-INFERRED]. Google, Scribd (blocked from fetch) and distributor sites were tried.
- **Fevicol white-glue TDS gaps.** No official TDS was found for Marine, Hi-per Star, SpeedX, Relam, Plastiklok, Probond or SR 998. fevicol.in product pages are JavaScript-rendered and returned no content. fevicol.com did not resolve. Product and SDS copies on Scribd were not fetched.
- **Missing brand-site TDS.** There are no TDSs for Araldite India (araldite.co.in refused connection), M-Seal (mseal.in has claims but no TDS), Roff India variants (Roff rows use Pidilite MEA TDSs for equivalent products), Haisha, ICA, Wudfin, Fevicryl or Fevikwik consumer grades.
- **Industrial catalogue.** Product cards on industrial-adhesives.pidilite.com load dynamically, so the SKU-level industrial catalogue (Pidivyl, Pidicol, Ultramelt, SP/PL series, electronics grades) was not enumerated.
- **Missing Dr. Fixit TDSs.** Three Dr. Fixit library entries returned HTML instead of PDF: Pidicrete WP, Pidiproof LW, Repellin WR.
- **Undated sources.** TDS revision dates are mostly absent. "As of" means access date.
- **Unmapped licences and partners.** The AR does not name the licensors of the silicone (2021-22) or PU (2023-24) technology. The Triflex partner relationship is not described in the AR.
- **No product-level revenue.** Pidilite reports only category shares, so the CSV cannot be weighted by revenue.

### Leads not confirmed

All items below are [UNVERIFIED].

- Vinyl Chemicals (India) Ltd's ₹558 crore of sales to Pidilite is mostly imported VAM.
- Fevicol Marine meets EN 204 D3.
- "Flutyne" in Raincoat Select and Roofseal Ultra is a fluorinated additive.
- Feviseal Neutral Pro is oxime-cured.
- Araldite Standard and Klear use bisphenol-A epoxy (retailer listings only).
- Fevistik is a PVP / sodium-stearate stick.
- Fevicryl YUDU launched in June 2026 (search snippet of a PTI release, not fetched; the Fevicryl brand page does not mention YUDU as of 2026-12-03).
- Roofseal is "India's 1st Waterproofing Solution Without Reconstruction" (no source found).
- Fevicol MR is "India's First Ergonomic Adhesive Bottle" (search snippet only; the cited page returns 404).
- Fevikwik is ethyl (not methyl or other) cyanoacrylate.

## Sources

All web sources were accessed 2026-12-02 unless another date is given. TDSs are undated.

**Company reports (local)**
- `research/industry/pidilite/sources/text/ar-2025-26-full.txt`: lines 1413-1550 (segments), 1575-1585 (inputs), 3886-3916 (technology absorption, R&D ₹117.41 crore), 4084 (pigments CBO), 4250-4258 (NIC split), 4351-4396 (subsidiaries/JVs), ~4943-4947 (BRSR sustainable R&D), 10599 (VCIL purchases), 12984-12991 (commodity risk), 16562 (VCIL activity), 19192 (VAM unit demerger).
- `research/industry/pidilite/sources/text/ar-2024-25-full.txt`: lines ~2540-2567 (technology absorption; silicone, leather and PU licences), ~320-553 (Roff plants, Haisha).
- `research/industry/pidilite/sources/text/ar-2025-26-brsr.txt`: lines ~505-513.
- `research/industry/pidilite/sources/text/products-pr-q4fy26-2026-03-31.txt`, `products-pr-q1fy27-2026-06-30.txt`, `products-pr-q3fy26-2026.txt`, `products-pr-q2fy26-2025.txt`, `products-pr-q1fy26-2025.txt`, downloaded from https://www.pidilite.com/media/press-release.

**Company web pages**
- https://www.pidilite.com/about
- https://www.pidilite.com/about/domestic-jvs-and-subsidiaries
- https://www.pidilite.com/consumer-brands/{fevicol, dr-fixit, mseal, roff, fevicryl, fevikwik, araldite, haisha-paints, motomax, wd40, wudfin, terminator, rangeela, steelgrip, fevigum, fevistik-and-fevicolmr, tenax, unitint, fevitite, holdtite, zorrik-88, stain-off, brite-o, piditint, fevibond, dklog, falcofix, bluecoat}
- https://www.pidilite.com/categories/{woodworking-adhesives, waterproofing, tile-and-stone-fixing, maintenance-and-repair, arts-stationery-and-fabric-care}
- https://industrial-adhesives.pidilite.com/about-us, /research-and-innovation, /industries/{footwear, leather-chemicals, dental, electronics/e-mobility-electronics, electronics/solar, polymer-solutions/road-markings, polymer-solutions/wood-coating, advanced-packaging-and-converting/end-of-line-packaging-beverages}
- https://pigments.pidilite.com/about-us
- https://mseal.in/fix-leakage/, /gap-fill/, /pipe-joining/
- ACETECH press release (14 October 2025): https://www.pidilite.com/content/dam/pidilitecorporatewebsite/news/2025/press-release-pidilite-industries-showcases-comprehensive-construction-interior-solutions-at-acetech-bengaluru-2025.docx

**Technical data sheets (Pidilite-authored; local text in `sources/text/`)**
- Dr. Fixit library, 121 PDFs: https://www.drfixit.co.in/resources/library/technical-data/large-projects/ and /home-owners/. Local files: `products-tds-drfixit-*.txt`.
- Pidilite sealants: https://sealants.pidilite.com/assets/pdf/ (TDS_Fevicol_ACP_FIXX.pdf, TDS_Fevicol_Nail_Free_Ultra-Revised.pdf, Feviseal_GP_TDS.pdf, TDS_Feviseal_GP_Pro.pdf, Feviseal_Neutral_Pro_TDS.pdf, Feviseal_Weatherproof_Pro_TDS.pdf, TDS_Feviseal_Multipurpose_Clear.pdf, TDS_Feviseal_Multipurpose_White.pdf, Feviseal_Bathroom_Kitchen _Provisional_TDS.pdf).
- Pidilite MEA: https://pidilitemea.com/media/ (roff-tile-c1, roff-tile-c2, roff-tile-nsa, roff-tile-ep, roff-grout-ep, fevicol-supertac, tds-pedestal-glue, stauf-fs, dr-fixit-pu-sealant, rokbond-pva, dr-fixit-uspro-foam).
- Third-party-hosted Pidilite TDS copies:
  - Fevicol HeatX: https://5.imimg.com/data5/SELLER/Doc/2023/2/NV/JJ/XF/162153828/pidilite-fevicol-heatx.pdf
  - Fevikwik 495: https://2.imimg.com/data2/UE/EX/MY-4000578/fevikwik.pdf
  - Fevicol SH: https://5.imimg.com/data5/SELLER/Doc/2024/8/446494841/BZ/QD/VY/2777996/fevicol-sh.pdf
  - Fevicol 1K PUR: https://www.crownpaints.co.ke/public/storage/products/documents/spec_sheet/tds-fevicol-1k-pur.pdf

**Third-party reports**
- Packaging South Asia, 2 December 2025: https://packagingsouthasia.com/application/pidilite-hotmelt-adhesives/
- PrintWeek India, 4 February 2025: https://www.printweek.in/article/printpack-2025-pidilite-industries-expands-into-coatings/4yg3731x4j1xnv127v1wjewjn7
- The Hans India, 3 April 2024: https://www.thehansindia.com/business/fevikwik-rolls-out-new-products-869840

**Blocked or failed**
- Scribd (Fevicol SR 998 SDS, Fevicol SH TDS copies): not fetched.
- https://www.drfixiteastafrica.com/uploads/product_msds/... : HTTP 404.
- www.araldite.co.in: connection refused.
- fevicol.com: DNS failure.
- fevicol.in product pages: rendered by JavaScript, so no content was returned.
- marketscreener.com: empty page.

## Verification log

An adversarial fact-check was run on 2026-12-02/03. Local annual-report and TDS text was re-grepped at the cited lines, and web pages were re-fetched on 2026-12-03.

**Confirmed without change**

| Claim | Checked against |
|---|---|
| Segment shares and growth (C&B 81.6%/12.0%; A&S 53.4%/9.4%; CPC 22.6%/20.3%; Art & Craft 5.6%/7.4%; B2B 18.0%/9.4%; IA 4.9%/6.6%; Resins/Projects 9.7%/18.9%; Pigments 3.4%/-8.1%) | `ar-2025-26-full.txt` lines 1489-1550 |
| NIC split 58.3% (20295) and 35.7% (20297) | AR FY26 lines 4250-4256 |
| R&D spend ₹117.41 crore FY26 and ₹104.90 crore FY25 (standalone, capital plus recurring); R&D platform list; PU sealant and adhesive technology received 2023-24 | AR FY26 lines 3886-3916 |
| Silicone sealant technology (2021-22, absorbed 2022-23) and leather-adhesive technology (2023-24); FY25 platform list adds thickeners and dispersants | AR FY25 lines ~2540-2567 |
| VCIL 40.64% associate, "Trading in chemicals"; purchases ₹558.39 crore FY26 and ₹570.10 crore FY25 (standalone); 2008 VAM-unit demerger. Derived ratio 558.39 / 117.41 = 4.76, about 4.8 | AR FY26 lines 16562, 10599, 19189-19192 |
| Chief Business Officer - Pigments (Shri Surendra Gupta) | AR FY26 line 4084 |
| BRSR sustainable-R&D share 6.9% (FY26) and 5.3% (FY25), and the four initiatives quoted | AR FY26 lines 4934-4947 |
| West Asia input-price and commodity-risk quotes | AR FY26 lines ~1575-1585 and 12984-12991 |
| Roff Jadcherla and Bangladesh plants | AR FY25 lines 485-553 |
| Two-thirds of sales from in-house innovation; three R&D centres in India plus Baroda, Kishangarh and Singapore; Jowat 2017; FevicolJowat 2023; Litokol/Tenax technology transfer 2023; Haisha 2024; Araldite 2020 | https://www.pidilite.com/about |
| 270 experts; analytical techniques; Mahad, Vapi, Dahej; 15,000 MT per month | https://industrial-adhesives.pidilite.com/about-us |
| Eight industrial platforms; Structural Adhesives sentence | https://industrial-adhesives.pidilite.com/research-and-innovation |
| Wizdent, Kuraray, Panavia "silane coupling agent and 10-MDP monomer" | https://industrial-adhesives.pidilite.com/industries/dental |
| Road-marking accreditations; PUD and low-VOC/REACH wording | industrial-adhesives polymer-solutions pages |
| Pigment plants, REACH list, milestones, reaction list, synergists | https://pigments.pidilite.com/about-us |
| JV splits (Litokol 60:40, Grupo Puma 50:50, Tenax 70%, ICA 50:50) | pidilite.com/about/domestic-jvs-and-subsidiaries; AR FY26 lines 4355-4363 |
| Fevicol Marine 2003, Hi-per Star 2022, GreenPro, Falcofix 2013, Bluecoat 2014, Ezeespray "first" claim, Fevistik Power 2022, Fevicryl pastel claim, Starlike "patented quartz tech" and "patent-protected", Araldite 65k+ dealers and 60k+ contractors, Dr. Fixit 200+ products and 1 L+ contractors, Raincoat 2008 "first" claim, M-Seal 1995/2019/2020 | The pidilite.com brand and category pages cited |
| TDS quotes and values: Fevicol SH, HeatX, 1K PUR, Fevikwik 495; Feviseal GP, Neutral Pro, Weatherproof Pro, HY 100/200/300; Multipurpose and Bathroom & Kitchen; Nail-free Ultra, ACP FIXX; PS43; Dr. Fixit coatings, PU, STPE, PMMA, epoxy, foam, TPO, Terminator; Roff NSA and EP | `sources/text/products-tds-*.txt` |
| Trade-press dates and content (Hans India 3 April 2024; PrintWeek 4 February 2025; Packaging South Asia 2 December 2025; ACETECH press release 14 October 2025 with PPS and "up to 50%") | The URLs cited; the ACETECH .docx was unzipped and read locally |

**Corrected**

| Original claim | Problem | Change |
|---|---|---|
| Fevikwik is "Ethyl cyanoacrylate" (section 3.2 and CSV P038) | The TDS and brand page say only "cyanoacrylate" | The ester is marked [DOMAIN-INFERRED] |
| USPRO quote "Contains Diphenylmethane-4,4'-diisocyanate" | Not verbatim; the TDS reads "Contains Diphenylmethane – 4’4 – diisocyaante" | Replaced with the verbatim text (sic) in sections 3.4 and 4 and CSV P021 |
| "10-15 year warranties on Raincoat and Roofseal" (opportunity 5, question 8) | The TDSs give 10- and 12-year warranties. "Up to 15 years" is a Roofseal Ultra weathering claim, not a warranty | Rewritten with the per-product figures |
| Fevicol MR "India's First Ergonomic Adhesive Bottle" (brand page) | Not on the cited brand page; the only lead (pidilite.com/fevicol-mr) returns 404 | Marked [UNVERIFIED] in sections 3.9 and 5, CSV P118 and Leads |
| Roofseal "India's 1st Waterproofing Solution Without Reconstruction" | Not on the brand page or TDS, and not found by search | Marked [UNVERIFIED]; added to Leads |
| Feviseal Neutral Pro row with "ISO 11600 F-20HM" | That rating is only in the Weatherproof Pro TDS | Attributed to Weatherproof Pro |
| "Bio-based hot-melts are already launched"; CSV P015 "Launched at PackMach Asia 2025" | The source says "It is also launching"; no venue or date is given | Reworded; the venue is marked [UNVERIFIED] |
| "Pidilite licensed silicone technology" | The AR says the technology was "received" as imported technology; licence terms are not stated | Reworded |
| Fevikwik "KwikGPT AI pack" | The AR describes a campaign, not a pack | Reworded |
| "Pidilite Insignia JV" at AR lines 2134-2141 | Wrong line range. The AR calls it a "joint venture company", but it is 55% held via PIPL and consolidated as a subsidiary | Lines corrected to 2141-2148, 4393 and 17943, and the structure clarified |
| PCB and dichlorobenzidine impurities in opportunity 4 | Presented as fact; these are industry-level concerns | Labelled [DOMAIN-INFERRED] |
| Araldite "acquired ... from Huntsman's Indian subsidiary" | The timeline says Pidilite "acquired Araldite, Huntsman Group's Indian subsidiary"; the brand page does not mention it | Quoted and attributed to the about page |

**Not re-checked:** the individual CSV rows beyond those named above, the Q4 FY26 and Q1 FY27 press-release statements, and the ASTM and EN references for every Dr. Fixit product. A sample of 9 standards was checked, and all matched.

## 6. In-house manufacturing chemistry by plant

*This section is the addendum for the gap-fill task "Map which chemical reactions Pidilite runs in-house, plant by plant, and what the raw-material basket beyond VAM contains". It was added 2026-12-03 and does not change sections 1 to 5. Row-level data is in `data/manufacturing-chemistry.csv`, with 25 rows, one plant-product fact per row, each with a source URL and an as-of date. The new primary documents are in `sources/pdf/mfg-*.pdf`, and their text is in `sources/text/mfg-*.txt`.*

### 6.1 Bottom line

- **Pidilite runs real synthesis, but at only a few sites.** Regulatory filings show reactors and synthesis chemistry at **MIDC Mahad**, **GIDC Dahej-III**, **SEZ Dahej**, **Shirwal** and **Vapi**. This is the full list of sites where a document shows synthesis. The other named plants either have documents that show only blending, converting or formulation, or have no public document at all (section 6.4).
- **What is synthesised.** Four chemistries appear:
  - Water-borne emulsion polymers: PVAc homopolymer, acrylic, styrene-acrylic and VAE.
  - Small-volume speciality chemistry: a maleic anhydride/di-isobutylene dispersant, Mannich-base epoxy hardeners (phenalkamines), polyamide and polyamine adducts, polyester polyols, and PU dispersions.
  - Organic pigments at Vapi: azo, PV23 and quinacridone.
  - Formerly, VAM and speciality acetates at Mahad A-21.
- **Polymer hubs supply the blending plants.** The 2024 Dahej SEZ filing says the PVAc homopolymer it blends "will be supplied from PIL's other units" (`sources/text/mfg-dahej-sez-parivesh-form1-2024.txt` L617-621). A Mahad plot (C-59) was consented for adhesives "manufactured by blending and mixing process only" (`mfg-mpcb-consent-2015-05-29-16-06.txt` L30-34).
- **Polychloroprene was never made.** The plant bought in 2008 never ran. Pidilite wrote its plant and machinery down to scrap value in FY2019-20. The Dahej SEZ unit now **buys** chloroprene rubber, 60 MT/month (section 6.3).
- **The raw-material basket beyond VAM can now be partly itemised from plant filings.** It contains acrylic and styrenic monomers, isocyanates and polyether polyols, epoxy resins (imported), amines and polyamides, maleic anhydride and di-isobutylene, cardanol and formaldehyde, chloroprene rubber, phenolic resin, and solvents. No filing gives company-wide shares (section 6.5).

### 6.2 Plant-by-plant evidence

Labels follow section 1. "Stated" means the document says it in words. In the "Synthesis?" column, a parenthesis gives the plant's status.

| Plant | Document (date) | What is made | Synthesis? | Key evidence (verbatim where quoted) |
|---|---|---|---|---|
| MIDC Mahad A-22/1 (Raigad, MH) | MPCB consent 2014-09-03; EIA executive summary, Oct 2014 | "Polymer based on VAM, Acrylate, Styrene, Ethylene Monomers & adhesive based on PVA", 34,644 MT/yr; expansion to 41,100 MT/yr proposed | **Yes**: emulsion polymerisation, category 5(f) "Synthetic Organic Chemical manufacture" | SEAC: "this, being Speciality Polymer Industry, hazard potential of raw material and the process is of concern", so a risk assessment and HAZOP were ordered (`mfg-mahad-a22-eia-exec-summary.txt`). Ethylene in the monomer list implies VAE under pressure **[DOMAIN-INFERRED]**. The consent gives 34,644 and the EIA gives 34,664: one of the two is a typo |
| MIDC Mahad C-58 | Form V environmental statement for FY2018-19, filed 2019-09-13 and hosted on pidilite.com | "polymer of vinyl acetate and poly vinyl alcohol and additive based on vinyl acetate", consented 30,000 MT/yr, **actual 21,135 MT/yr** | **Yes, plus blending** | FY19 inputs: VAM 9,007 t, "POLY VINYL ACETATE" 10,136 t, "CATAYALYST" 9.85 t, "ACTIVATOR" 2.12 t, emulsifier 7.9 t, preservatives 122 t, IPA 33 t (`mfg-mahad-c58-form5-2018.txt`). A catalyst plus activator points to redox initiation **[DOMAIN-INFERRED]**. Industry type is "O75 Synthetic resins" |
| MIDC Mahad C-59 | MPCB CTE 2015; re-issued 2016 | Adhesives from VAM and PVA, 5,000 MT/month, "[manufactured by blending and mixing process only]" | No | The 2016 consent is addressed to "M/s. Dharia Impex Pvt. Ltd. (formerly M/s. Pidilite Industries Ltd,)", so the plot left Pidilite (`mfg-mpcb-consent-2016-01-12-13-03.txt` L12-13) |
| MIDC Mahad A-21 (ex-Vinyl Chemicals) | MPCB consents 2012-2014; ARs FY14-FY19 | VAM 2,703 MT/month, or allyl alcohol, or isopropyl acetate. A 2014 product-mix change added n-propyl acetate, di-isopropyl ether, isopropanol, O2, N2 and soft PVC film "By Mixing Process" | **Yes (historical)** | AR FY14: "it was viable to import VAM rather than manufacture in-house ... Manufacture of speciality acetates in this plant is continuing" (`rnd-ar-2013-14.txt` L1105-1113). AR FY19: "The VAM plant has been modified to make a range of Speciality Acetates and Isopropyl Alcohol" (`rnd-ar-2018-19.txt` L376-380). From FY22 the "Others" segment no longer names speciality acetates (`rnd-ar-2022-23.txt` L8661). Whether acetates are still made: **[UNVERIFIED]** |
| Mahad A-21/1, A-21/2, A-22/1 (combined) | MPCB CAC minutes, 20 Oct and 3 Nov 2022 | Two briquette-fired boilers to replace coal-fired boilers | n/a | Confirms the Mahad site is still active and now consented as one unit (`mfg-mpcb-cac-9th-2022-23-minutes.txt` L404-430) |
| GIDC Dahej-III D-3/16/2 (Bharuch, GJ) | SEIAA EC 2017-04-24; Form 1 and PFR on PARIVESH, Oct 2023 (status "GRANTED") | "Speciality Chemicals [Polymers based on Vinyl Acetate Monomer, Acrylates, Styrene and Adhesives based on PVA.]" 8,000 MT/month under the EC, 4,000 under the 2022 CTO; Pidicryl 120V dispersant, 1,000 MT/month, proposed | **Yes** | Monomers per month: butyl acrylate 875, styrene 400, MMA 200, ethyl acrylate 150, acrylic acid 100, acrylamide 60, methacrylic acid 40, acrylonitrile 20, 2-EHA 20. **VAM does not appear** in the raw-material table even though it is in the product name. The EC requires an "LDAR program" (`mfg-dahej-gidc-ec-letter-2017.txt`, manual transcription). Pidicryl process: "Charge DI-ISOBUTYLENE and then maleic anhydride ... maintain reaction temperature 118 Degree C to 122 Degree C ... should not cross 125 Degree C, this may lead to eruption", then vacuum strip, caustic neutralisation and xylene steam-distillation (`mfg-dahej-gidc-parivesh-form1-2023.txt` L736-806) |
| SEZ Dahej Z/2 | GPCB CCA AWH-117047 (issued 2022-12-14, valid to 2026-12-16); Form 1 and PFR on PARIVESH 2024 (linked from BRSR FY25) | Consented: VAM/polyol adhesives 8,400 MT/yr and "Synthetic solvent based rubber adhesive" 3,600 MT/yr. Proposed: PVAc-PVOH emulsion 18,000 MT/yr and PU resin 2,400 MT/yr | **Blending today; synthesis proposed** | Today: blends PVAc "supplied from PIL's other units". Rubber adhesive: "Solvents ... & grades of natural or poly-chloroprene rubber along with fillers are blended". Proposed emulsion: VAM 600 kg and catalyst 1.17 kg per t of product; the catalyst CAS is 10028-22-5, ferric sulphate. PU: "Polyol+Isocyanate Reaction → Neutralization with amine → Dispersion in water and chain extension" (`mfg-dahej-sez-parivesh-form1-2024.txt` L610-716). The PFR calls 16,000 MT/yr "existing", but the CCA says 8,400: a discrepancy |
| Shirwal 1D/2 (Satara, MH) | Form 1 and PFR, 2022-12-22, on PARIVESH; EC status "GRANTED"; disclosed in BRSR FY24 | New synthesis line, 2,160 TPA: modified phenalkamine 108, modified polyamide 384, modified polyamine 312, modified polyol 216, modified PU hardener 360, polyester polyol 780. Existing epoxy and PU coatings 9,600 → 12,000 TPA "By mixing and Blending process only" | **Yes (small, new)** | Phenalkamine: "Liquid cardanol and polyamines are charge into reactor ... Slowly charge paraformaldehyde ... Heat to 120 – 160oC ... with removal of condensate water". This is a Mannich condensation. Material balance: cardanol 600 kg, polyamines 300 kg and paraformaldehyde 100 kg give 944.7 kg of product. Raw-material storage includes imported epoxy resin at 198 MT/month, MDI, pMDI, IPDA, aromatic diamine, PTHF-2000 and o-xylene at 43 TPM (`mfg-shirwal-parivesh-pfr-2022.txt` L773-1110) |
| Vapi (pigments) | pigments.pidilite.com/about-us (accessed 2026-12-03); US Federal Register 2018 | "four main production units manufacturing Azos, Dioxazine Violet (PV23), Quinacridones and HP-Azos"; pilot plant on site | **Yes** (company statement) | R&D lists "Ethylation, Nitration, Reduction, Diazotization, Condensation, and Cyclization". US Commerce calls Pidilite "a producer/exporter of carbazole violet pigment 23 (CVP 23) from India", POR Dec 2015 to Nov 2016; the scope includes crude pigment (`mfg-fr-cvp23-2018-07616.txt`). No EC or consent document with capacities or raw materials was retrieved |
| Sarigam | pigments.pidilite.com/about-us | "state-of-the-art pigment dispersion manufacturing plant in Sarigam, Gujarat" (2020) | Probably not (dispersion) **[DOMAIN-INFERRED]** | The FY25 and FY26 ARs impair unusable CWIP at "Dahej SEZ and Sarigam-Vapi" (`ar-2025-26-full.txt` L11849-11852) |
| MIDC Taloja Plot 19 | MPCB CTO 2014 (valid to 2019-02-28) | "Formulated products of Construction", 1,700 MT/month | No | `mfg-mpcb-consent-2014-07-23-16-28.txt` L24-26 |
| MIDC Karad D-5 | MPCB CTE 2014 | "PVC Self Adhesive insulated tape", 165 lakh rolls/month | No (coating and converting) **[DOMAIN-INFERRED]** | `mfg-mpcb-consent-2014-01-13-17-23.txt` L35-42 |

**Derived per-tonne figures**, from the material balances above:

| Product | Input per tonne of product (derived) |
|---|---|
| Phenalkamine (Shirwal) | cardanol 0.64 t, polyamine 0.32 t, paraformaldehyde 0.11 t |
| PVAc emulsion (Dahej SEZ, proposed) | VAM 0.60 t, PVOH 0.032 t, catalyst 1.2 kg |
| PU dispersion (Dahej SEZ, proposed) | PPG-2000 0.42 t, isocyanate prepolymer 0.57 t, DMDEE 4.8 kg |
| C-58 Mahad, FY19 | VAM 0.43 t and bought-in PVAc 0.48 t per t of output |

The C-58 split shows that about half of that plant's output by mass was blended from PVAc it did not polymerise that year.

### 6.3 Settled: the 2008 polychloroprene plant never operated

Section 6.1 of `04-patents-and-ip.md` quotes ERJ (20 May 2008): Pidilite "has bought the former Distugil polychloroprene factory from Polimeri Europa" and was "re-building it in India". Pidilite's own annual reports trace what happened next. Each entry is company-stated (AR):

| Year | What the AR says | Source |
|---|---|---|
| FY2013-14 | "Synthetic Elastomer Project ... the Company is yet to finalize a partner ... total investment in the project stands at ` 3696.5 million" (INR 369.65 crore) | `rnd-ar-2013-14.txt` L900-911 |
| FY2015-16 | Still no strategic partner; "the Company intends to utilize Dahej site for manufacturing Adhesives and other products for the export market" | `rnd-ar-2015-16.txt` L997-1006 |
| FY2016-17 | "Synthetic Elastomer Project at Dahej. The Company has initiated manufacturing of adhesives for export market at Dahej site". At Ind AS transition the plant and machinery "alongwith integrated patents, designs and drawings at Dahej" was fair-valued, cutting CWIP by INR 242.08 crore | `rnd-ar-2016-17.txt` L957-965, L11690-11697 |
| FY2019-20 | "decided to sell plant and machinery pertaining to Synthetic Elastomer project located at Dahej having a carrying value of 60.52 crores ... In absence of buyer ... fair valued at estimated realizable scrap value". The exceptional item was an "impairment loss on plant and machinery at Dahej Elastomer Project amounting to ` 55 crores" | `rnd-ar-2019-20.txt` L760-780, L10305-10316 |
| 2022 and 2024 | The Dahej SEZ unit is consented for "Synthetic solvent based rubber adhesive" and buys "Chloroprene Rubber" at 60 MT/month | `mfg-dahej-sez-gpcb-cca-renewal-awh-117047.txt`; `mfg-dahej-sez-parivesh-pfr-2024.txt` L123 |

**Conclusion.** No chloroprene, 2,3-dichlorobutadiene or CR polymerisation is run today. The plant was never commissioned and was written down to scrap. That the elastomer site is the SEZ Z/2 plot, and that the FY25-26 "Dahej SEZ" CWIP impairments are leftover elastomer equipment, are both plausible but **[DOMAIN-INFERRED]**. The ARs say only "Dahej".

### 6.4 Plant coverage check

- **Count.** BRSR FY26 reports "National 33" plants (`ar-2025-26-full.txt` L4262-4265). The AR's "Major Plant locations" list names 21 places (L12957-12966).
- **Named places with at least one document found:**
  - Mahad, Shirwal, Taloja, Karad (Maharashtra).
  - Dahej, covering two sites, and Vapi, from the web page and US records only (Gujarat).
- **Sarigam.** It does not appear in the AR list, but it is named in the pigment web page and in the impairment note.
- **No public EC, consent or EIA document was found for:**
  - Atchutapuram, Vizag/Visakhapatnam (AP).
  - Daman.
  - Amod and Paria (Gujarat).
  - Baddi, Kala Amb and Nalagarh (HP).
  - Kathua (J&K).
  - Kamothe (MH).
  - Ludhiana, Alwar, Coimbatore, Jadcherla, Secunderabad and Lucknow.
  - The Vapi pigment plant itself. The only trace is a Gujarat SEAC schedule listing "Pidilite Industries limited, Plot No: 23, Phase 1, GIDC Notified Industrial Area, Vapi" (SIA/GJ/IND2/20968/2017, heard 19 January 2018), and its content was not retrieved.
- **Inference [DOMAIN-INFERRED].** These are mostly consumer-adhesive, sealant, construction-chemical and Roff plants that are probably blending plants. That status is not documented.
- **What blocked the search.**
  - The PARIVESH search API is not public.
  - The Gujarat and HP pollution-board consent portals were not searchable by company.
  - The environmentclearance.nic.in TLS chain was incomplete; this was fixed by supplying the issuing CA's certificate.
  - Two Pidilite Gujarat proposals were found by number but their documents were not opened: SIA/GJ/IND3/450826/2023, a "Fresh ToR" filed 2023-11-10 and probably the SEZ project, and the 2018 Vapi proposal.

### 6.5 Raw-material basket beyond VAM

**What the company says.**

- CFO, Q4 FY26 call: "VAM would be under 10% of our raw material consumption for the company" in FY26 (`concall-transcript-q4fy26.txt` L925-927).
- Q2 FY27 call: "bulk of our raw materials would be linked to crude, be it raw materials or packaging materials" (`concall-transcript-q2fy27.txt` L308-309).
- Q4 FY26 call: inflation "on our weighted average raw material basket ... anywhere between 40% to 50%" (`concall-transcript-q4fy26.txt` L409).
- AR FY26: "key raw materials and packing materials ... are derivatives of commodities such as crude oil, paper, aluminium" (`ar-2025-26-full.txt` L12984-12986).

**History.** Standalone ARs before Ind AS split materials consumed into three buckets, in INR million:

| Year | VAM | Other raw materials | Packing material | Total | VAM share (derived) | Packing share (derived) |
|---|---|---|---|---|---|---|
| FY2013-14 | 2,536.30 | 12,911.69 | 4,574.85 | 20,022.84 | 12.7% | 22.8% |
| FY2014-15 | 3,668.86 | 14,041.88 | 4,977.39 | 22,688.13 | 16.2% | 21.9% |
| FY2015-16 | 3,088.84 | 12,669.85 | 4,836.42 | 20,595.11 | 15.0% | 23.5% |

Sources: `rnd-ar-2013-14.txt` L2741-2750, `rnd-ar-2014-15.txt` L3815-3824, `rnd-ar-2015-16.txt` L4508-4518. From FY17 the split is no longer reported. FY26 standalone cost of materials consumed was INR 5,123.67 crore, with no breakdown (`ar-2025-26-full.txt` L9940-9958).

**Plant filings, which itemise what the company does not.** All are company-stated quantities.

- **Acrylic and styrenic monomers, Dahej GIDC, existing per month:** butyl acrylate 875, styrene 400, MMA 200, ethyl acrylate 150, acrylic acid 100, acrylamide 60, methacrylic acid 40, acrylonitrile 20, 2-EHA 20. The proposed expansion doubles most of these. This is the largest non-VAM monomer block found.
- **PU chain:** MDI isomers and polymeric MDI at Shirwal; Suprasec/Desmodur prepolymers and PPG-2000 at Dahej SEZ; castor oil and PTHF-2000.
- **Epoxy chain:** epoxy resin, the largest single Shirwal input at 198 MT/month and imported; IPDA, polyamides, aromatic diamine, Mannich base adduct, benzyl alcohol, cardanol, paraformaldehyde.
- **Dispersant chain:** maleic anhydride, di-isobutylene, xylene, TBPB.
- **Solvent adhesives:** chloroprene rubber 60, phenolic resin 30, toluene 60 KL, SBP 45 KL, acetone 30 KL, hexane 30 KL, MgO and ZnO.
- **Emulsion auxiliaries:** PVOH, catalysts and activators, emulsifiers, isothiazolinone and other biocides.

**Still not itemised anywhere public.** These are inputs that probably carry much of the "other raw materials" value **[DOMAIN-INFERRED]**:

- Cement, sand and fillers for Roff and Dr. Fixit powders.
- Redispersible polymer powders.
- Silicone polymers.
- Bitumen.
- TiO2.
- Pigment intermediates, such as carbazole and chloranil.
- Packaging: paper, aluminium, plastics.

### 6.6 Opportunity signals from this section

1. **Emulsion polymerisation is the main in-house reaction class.** It runs at Mahad A-22/1 and C-58, Dahej GIDC, and soon Dahej SEZ. Molecular questions that matter here:
   - Residual-monomer reduction. The EC requires LDAR, and acrylonitrile, acrylamide and VAM are toxic **[DOMAIN-INFERRED]**.
   - Redox-initiator radical generation rates.
   - Chain transfer to PVOH and grafting.
   - Acetaldehyde from VAM hydrolysis.
   
   DeepRealm-style barrier and rate work fits here.
2. **Small, new synthesis lines are the easiest first projects.** Shirwal's Mannich-base phenalkamines and amine adducts and the Dahej Pidicryl 120V line both handle formaldehyde, a free-radical reaction and a runaway limit. The Pidicryl filing says that above 125 C "this may lead to eruption of material". This is a stated thermal-safety constraint, so radical copolymerisation kinetics and heat release are a concrete topic. For phenalkamines, the useful work is Mannich selectivity, residual free formaldehyde, and cardanol side-chain oxidation.
3. **Substitution targets inside the basket.** DeepRealm could screen bio-based or lower-cost replacements, but only with Pidilite's experimental partners. Candidates:
   - Imported epoxy resin.
   - Isocyanates and PPG.
   - Acrylic monomers.
   - Aromatic and chlorinated solvents in CR adhesives (toluene, hexane).
4. **Pigments at Vapi are true multistep synthesis.** The steps are ethylation, nitration, reduction, diazotisation, condensation and cyclisation. Impurity formation in PV23 and azo coupling is a credible quantum-chemistry topic. Pidilite has published nothing about it.
5. **Where it does not fit.** Most of the 33 plants appear to be formulation sites. For them the realistic offer is degradation, cure and compatibility modelling, not reaction engineering **[DOMAIN-INFERRED]**.

### 6.7 Open questions for the meeting

1. Which Pidilite sites polymerise today, and which only blend? Is Mahad still the main PVAc and VAE hub feeding the consumer plants?
2. Is VAE made in-house at Mahad, or bought in?
3. After VAM, which three inputs moved the Q2 FY27 margin most: acrylates, isocyanates, epoxy, or packaging?
4. Has the Pidicryl 120V line or the Dahej SEZ PVAc and PU expansion been commissioned? What were the scale-up problems: heat release, residual monomer, or viscosity?
5. Does Mahad A-21 still make speciality acetates or IPA?
6. At Vapi, which pigment steps are most yield- or impurity-limited, and are any intermediates bought in?

### 6.8 Gaps in this section

- **No capacities or raw materials for:**
  - The Vapi pigment units.
  - The HP, J&K, Punjab, Rajasthan, Tamil Nadu, Telangana, UP and AP plants.
  - Amod and Paria.
- **Status of the 2023-24 EC expansions.** PARIVESH says "GRANTED", but whether production has started is [UNVERIFIED].
- **VAM missing at Dahej GIDC.** The Dahej GIDC raw-material table leaves out VAM although the product name includes it. Whether this is an omission or a sign that the site runs only acrylics is [UNVERIFIED].
- **Mahad documents are 2014 to 2022 vintage.** No current CTO product list was found.
- **Unexplained raw material.** "NAMAN", a C-58 FY19 raw material of 138 t, is not identified.
- **Lead not confirmed [UNVERIFIED].** A third-party Dahej firm, Maheshraj Chemicals, lists "Carbazole Dioxazine Violet Pigment (Pidilite)" among its 2023 EC products (`mfg-gj-seac-658th-minutes-2023-07-21.txt` L340-341). This may mean toll manufacture for Pidilite, or simply a product-grade name.
- **Applicant contacts not reproduced.** Personal names and contacts of plant staff in the regulatory filings are deliberately left out.

### 6.9 Sources for this section

| Source | URL | Local file | As of |
|---|---|---|---|
| Mahad A-22/1 EIA executive summary | https://mpcb.gov.in/sites/default/files/public_hearing/exe_summary/2019-07/PH_ExeSum_Pidilite.pdf | `mfg-mahad-a22-eia-exec-summary.txt` | Oct 2014 |
| Mahad C-58 Form V | https://pidilite.com/content/dam/pidilitecorporatewebsite/news/2019/Mahad-C-58-Env-Statement-Form-5-for-2018.pdf | `mfg-mahad-c58-form5-2018.txt` | 2019-09-13 |
| MPCB consents: A-21 (2012, 2013, 2014 ×2), A-22/1, C-58, C-59 ×2, Taloja 19, Karad D-5 | https://mpcb.gov.in/sites/default/files/envtdata/demoCMS/php/consentpdf/Consent_<date>.pdf | `mfg-mpcb-consent-*.txt` | 2012-2016 |
| MPCB 9th CAC minutes 2022-23 | https://mpcb.gov.in/sites/default/files/cac-meetings/minutes/9th_cac_booklet_number_47.pdf | `mfg-mpcb-cac-9th-2022-23-minutes.txt` | 2022-11-03 |
| PARIVESH Shirwal report and PFR | https://parivesh.nic.in/newupgrade/#/report/ec?proposalId=4665056 | `mfg-shirwal-parivesh-pfr-2022.txt` | 2022-12-22 |
| PARIVESH Dahej GIDC report, PFR, Form 1 and 2017 EC letter | https://parivesh.nic.in/newupgrade/#/report/ec?proposalId=10362536 | `mfg-dahej-gidc-parivesh-*.txt`, `mfg-dahej-gidc-ec-letter-2017.txt` | 2023-10-23; EC 2017-04-24 |
| PARIVESH Dahej SEZ report, PFR, Form 1 and GPCB CCA | https://parivesh.nic.in/newupgrade/#/report/ec?proposalId=104004116&legacyApplicationId=0 | `mfg-dahej-sez-*.txt` | 2022-12-14; 2024 |
| PARIVESH proposal status (public track-your-proposal lookup) | https://parivesh.nic.in/newupgrade/#/trackYourProposal/V1 | none (statuses recorded in text) | 2026-12-03 |
| Gujarat SEAC and SEIAA agendas and minutes; Maharashtra SEAC-1 agenda | https://environmentclearance.nic.in/writereaddata/FormB/agenda/ (files `0605202439511960Agenda14-05-2024.pdf`, `1708202467433812AugustAgenda-2024.pdf`, `15052024987414761208.pdf`, `09012018B1OGLE94369thmeting19012018.pdf`, `1708202384915864SEACMinutesofthe658VCTHI.pdf`, `1510202477634216Generate_Agenda1.pdf`) | `mfg-gj-*.txt`, `mfg-mh-seac1-283rd-agenda-2024-10-08.txt` | 2018-2024 |
| US Federal Register, CVP-23 AD final results; 2004 CVD final | https://www.govinfo.gov/content/pkg/FR-2018-04-12/pdf/2018-07616.pdf ; https://www.govinfo.gov/content/pkg/FR-2004-11-17/pdf/E4-3196.pdf | `mfg-fr-cvp23-*.txt` | 2018-04-12; 2004-11-17 |
| Pidilite pigments and industrial-adhesives web pages | https://pigments.pidilite.com/about-us ; https://industrial-adhesives.pidilite.com/about-us | none | 2026-12-03 (accessed) |
| Pidilite ARs FY14-FY26 and calls | As listed in `data/rnd-spend-history.csv`; FY26 at `ar-2025-26-full.txt` | `rnd-ar-*.txt`, `ar-2025-26-full.txt`, `concall-transcript-*.txt` | As cited |

**Method notes.**

- Two scanned PDFs were transcribed by hand on page 1 only; OCR language data was not available. These are the 2017 EC letter and the 2022 CCA, and both transcriptions are marked as such.
- The PARIVESH report pages were rendered in a headless browser. Documents were fetched through the same public download links the page uses.
