# Pidilite Research Ecosystem: Collaborations, Publications, Partners and Computational Tools

As of 2026-12-03. Scope: who Pidilite Industries Ltd (NSE: PIDILITIND) does research with, what its scientists publish, where its technology comes from, and whether there is any public evidence of computational chemistry, simulation or AI in its R&D.

Companion data:

- `data/ecosystem-publications.csv`: 24 rows. These are papers with a Pidilite affiliation, plus papers that name Pidilite as funder.
- `data/ecosystem-partners-and-signals.csv`: 46 rows. These cover academic links, technology partners, imported technology, group R&D entities, computational and digital signals, and job postings.

Local primary sources are cited as `file:...#L<line>`. AR26 means `sources/text/ar-2025-26-full.txt` (Annual Report FY2025-26, year ended 31 March 2026). AR25 means `sources/text/ar-2024-25-full.txt`. All money is in INR crore (1 crore = 10 million INR).

## Bottom line

1. **No public evidence of in-house or vendor computational chemistry at Pidilite.**
   - The search found no quantum chemistry, DFT, molecular dynamics, reaction-barrier or kinetics modelling at the molecular scale.
   - It found no computational-chemist job posting.
   - It found no customer story from Schrödinger, BIOVIA/Dassault, Citrine, Uncountable, Albert Invent, Polymerize or MaterialsZone.
   - Every one of the 15 product-related papers with a Pidilite affiliation (2019-2026) is experimental, analytical or a review.
   - The only explicit "simulation" wording is one sentence on the Pigments business website, with no stated scope.
   - Treat this as absence of public evidence, not proof of absence. Pidilite keeps tight IP controls (AR26 L2477).
2. **The R&D model is in-house formulation and application work, plus heavy in-licensing.**
   - The FY25 and FY26 Annual Reports (each covering imports in the preceding three years) together disclose three imported technologies, received in FY2021-22 and FY2023-24: silicone sealant, leather adhesives, and PU sealants and adhesives.
   - Joint ventures and licences bring in further chemistry: ICA (UV wood finishes), Litokol (epoxy grouts), Grupo Puma (mortars), Tenax (marble and granite care), Jowat (hot melts), Hwaseung (footwear) and Kuraray (dental).
   - On the domestic subsidiaries, management said "most of the new products that have come through this joint venture route have gained very good market traction" (Q2 FY27 call, 29 Oct 2026, `concall-transcript-q2fy27.txt` L395-396).
3. **The academic links are real but small and personal.**
   - Two clusters account for most of them: IIT Kharagpur, which is linked to the Chief R&D Officer, and ICT Mumbai polymer engineering.
   - Separately, Crossref names Pidilite as funder on seven chemical-engineering papers (2017-2025), whose authors are ICT Mumbai faculty and students (ICT affiliation is in the metadata for three; inferred from author names for four). Some of these involve modelling at the process scale.
   - The search found no MoU, chair, sponsored lab or hackathon with IITs, NCL or CSIR on product R&D.
4. **R&D data and digital tools are a live topic internally.** In November 2025, a Pidilite "Senior Technology Leader" spoke on a panel run with an ELN vendor (Revvity Signals). He described scattered legacy data, multivariate formulation data, non-standard formats across labs, and weak links between instrument data and experiments. This is the clearest opening for a "listen first" conversation.

## 1. What the company says about collaboration

| Claim | Period | Verbatim | Source |
|---|---|---|---|
| Collaboration policy | FY26 | "The R&D team proactively seeks collaborations with domain experts and academic institutions to foster the development of advanced technological capabilities." | AR26 L3892 |
| Same, prior year | FY25 | "R&D scouts continuously for domain experts and academic institutes for developing new technology capabilities." | AR25 L2548 |
| Platforms covered | FY26 | "adhesives, sealants, tile and stone solutions, resins, pigments, dispersions, intermediates, coatings, waterproofing, construction chemicals" | AR26 L3888-3889 |
| R&D spend (standalone) | FY26 / FY25 | Total 117.41 / 104.90 (capital 7.23 / 4.42; recurring 110.18 / 100.48) | AR26 L3907-3918 |
| R&D share on sustainability technology | FY26 / FY25 | 6.9% / 5.3%. Includes "Replacing hazardous solvent-based products with safer alternatives" and "products meeting CMR compliance standards" | AR26 L4941-4949 |
| LCA built in-house | FY26 | "About 25% of the R&D product team members have received training in undertaking detailed LCA studies" | AR26 L5018 |
| IP control in labs | FY26 | "biometric entry systems and restricted mobile phone usage in laboratories. Data loss prevention measures" | AR26 L2477-2483 |
| Industrial adhesives technical team (under "R&D Excellence"; not purely R&D) | page live Dec 2026 | "a multidisciplinary team of over 270 experts across science, application engineering, and process support" | [industrial-adhesives.pidilite.com/about-us](https://industrial-adhesives.pidilite.com/about-us) |

The Annual Report names no university, institute or external R&D partner. "Collaborations" stays a generic statement there.

## 2. Publications with a Pidilite affiliation

### Method

- **OpenAlex.**
  - Searching institutions for "Pidilite" returns 0, so Pidilite has no OpenAlex institution ID.
  - A works search on raw affiliation strings (`raw_affiliation_strings.search:Pidilite`) returned 25 works. These were retrieved through WebFetch because direct OpenAlex calls from this machine had used up the keyless daily budget.
- **Crossref.** Affiliation queries confirmed 10 of the same works. A funder-name query found seven papers that acknowledge Pidilite funding.
- **Europe PMC.** An affiliation query found 2 papers and 7 patent records.
- **Semantic Scholar.** Author lookups covered three R&D staff.
- **Google Scholar.** Not used, because it blocks automated access.

Of the 25 OpenAlex works (re-counted 2026-12-02 against the same query):

- 15 relate to products or chemistry (all listed in the table below).
- 7 come from the CSR agriculture centre at Manar, Bhavnagar (seaweed, cotton, mango, nigella, makhana, crop diversification).
- 3 are unrelated (a construction-industry GST survey, a finance conference, and a bioethanol biorefinery economics note on Zenodo).

### Product-related papers, 2019-2026

| Year | Title (short) | Venue | Pidilite authors | Co-affiliation | Chemistry |
|---|---|---|---|---|---|
| 2026 | Glass flakes in bisphenol-A epoxy | Polym Eng Sci | N.R. Kundu, M. Digar, A. Saxena | IIT Kharagpur, Materials Science Centre | epoxy |
| 2026 | Fibrillated HDPE fibres in BPA epoxy | Polym Eng Sci | same | IIT Kharagpur | epoxy |
| 2026 | Inorganic fillers in BPA epoxy | Polym Eng Sci | same | IIT Kharagpur | epoxy |
| 2026 | PVAc-VAE hybrid polymers, in situ vs blending | J Adhes Sci Technol | S. Sawant, P.T. Gadekar | ICT Mumbai, Polymer and Surface Eng. (S.T. Mhaske) | vinyl acetate emulsions |
| 2025 | Natural rubber in flexible electronics (review) | Small | A. Guchait, A. Saxena | IIT Kharagpur, Rubber Technology Centre | elastomers |
| 2024 | RP-HPLC-UV method for PVP in adhesives | J Anal Chem | A. Gupta, K.S. Nautiyal, A. Saxena | none (Pidilite Analytical Laboratory, Kondivita) | analytical |
| 2024 | ZnO nanoplatelets on textiles | Mater Res Bull | J. Jadhav | LNMIIT Jaipur | textile finishing |
| 2023 | PVAc and PU-VAc hybrid emulsion | Iran Polym J | S.B. Sawant, P.T. Gadekar | ICT Mumbai (Mhaske) | VAc + polyurethane |
| 2023 | Tank polyurea lining failure case | CoatingsPro | V. Yuvaraj | Saipem India; TCG CREST; Colossal Consultants | polyurea |
| 2022 | Formaldehyde scavengers in phenolic resins for polychloroprene contact adhesives | Int J Adhes Adhes | V. Ramdugwar, H. Fernandes, P.T. Gadekar | none (in-house) | polychloroprene/phenolic |
| 2022 | Nanofillers and adhesion (review) | ACS Omega | A. Saxena | IIT Kharagpur | adhesion |
| 2022 | Conjugated polymers in bioelectronics (chapter) | Elsevier | A. Saxena | IIT Kharagpur | conducting polymers |
| 2021 | PEI surface activator for cyanoacrylate on low-surface-energy substrates | Int J Adhes Adhes | M. Digar | ICT Mumbai (R.N. Jagtap) | cyanoacrylate |
| 2020 | Wattle tannin in PVAc emulsion for wood bonding | SN Appl Sci | M. Digar | ICT Mumbai (Jagtap) | PVAc, bio-based |
| 2019 | Lignin-modified phenolic foam | J Dispers Sci Technol | B. Zhang | Chinese Academy of Forestry | phenolics |

Source for all rows: [OpenAlex query](https://api.openalex.org/works?filter=raw_affiliation_strings.search:Pidilite), cross-checked against Crossref and Europe PMC (DOIs are in the CSV).

The 2019 paper lists a "Pidilite USA Innovation Center, Raleigh, NC, USA". The search found no other public trace of a Raleigh site. Pidilite's own pages list a US technical centre without naming a city [UNVERIFIED].

### What the publication record shows (derived)

- **Output is small.** About 2 product papers a year (15 papers over 2019-2026, derived) for a company spending INR 117 crore a year on R&D (standalone, FY26). Publishing is not how Pidilite R&D signals its strength.
- **Topics match the core franchises:**
  - vinyl acetate emulsions (Fevicol)
  - cyanoacrylate (Fevikwik)
  - polychloroprene contact adhesives
  - epoxy (Araldite and M-Seal type chemistries; the product mapping is [UNVERIFIED])
  - analytical methods
- **No paper uses computational methods.**
- **Most visible R&D people in print:**
  - Dr Anubhav Saxena, Chief R&D Officer (AR26 L4080, L12437)
  - Dr Mohanlal Digar. By about October 2024 he held "an advisory position at Pidilite R&D" and had "facilitat[ed] technology transfers from international partners" (`file:research/industry/pidilite/sources/text/ecosystem-somaiya-polymer-symposium-abstracts-2024.txt#L1268-1273`).
  - Dr Pradeep T. Gadekar. The Semantic Scholar profile "P. Gadekar" (author ID 51878514) lists 35 papers, many on PVA, starch and lignin wood adhesives. The profile is merged with at least one other person (it includes a 2013 fish-biology paper on *Labeo rohita* and 1990-92 liquid-membrane papers), so 35 is an upper bound and the attribution of every record is [UNVERIFIED].
- **Earlier work by the Chief R&D Officer (not necessarily computational).** His work at Momentive and GE included cure kinetics and network structure (2010) and van der Waals cooperativity in polysiloxanes (2018, Macromolecules). See `data/people-anubhav-saxena-publications.csv` and `05-people-rnd-leadership.md` from the people stream. Whether those papers used computation is [UNVERIFIED] here.

### Pidilite as a funder of ICT Mumbai chemical-engineering research

Crossref funder metadata names Pidilite (as "Pidilite Industries Ltd", "Pidilite Industries Limited" or "Pidilite Industries") on seven papers (re-queried 2026-12-02: total-results 7). The senior authors are ICT Mumbai chemical-engineering faculty: A.W. Patwardhan, A.V. Patwardhan, C.S. Mathpati, J.B. Joshi, P.D. Vaidya and V.H. Dalvi. ICT affiliation appears in the metadata for three papers (2025, 2023, 2017 Pt recovery); for the other four it is inferred from the author names (derived).

| Year | Topic | Modelling? |
|---|---|---|
| 2025 | Lateral-exchange model of residence-time distribution in flow reactors | yes, process scale |
| 2023 | NOx absorption with ozone, techno-economics (Ind Eng Chem Res) | partly |
| 2021 | Dual fluidised-bed gasifier cold-flow DoE | partly |
| 2020 | Mathematical model of tea-bag infusion kinetics | yes, process scale |
| 2019 | Ethanol dehydration by temperature-swing adsorption, scale-up | partly |
| 2017 | Purification of 3-hydroxy-2-naphthoic acid (BON acid) by supported liquid membrane | no |
| 2017 | Pt recovery by solvent extraction (co-funded with UGC) | no |

Source: [Crossref funder query](https://api.crossref.org/works?query.funder-name=Pidilite), retrieved 2026-12-03.

Interpretation (derived):

- The topics are mostly unrelated to adhesives. This looks like doctoral or fellowship-style support for ICT chemical engineering rather than product projects. The mechanism is [UNVERIFIED].
- The founder's family has long ties to ICT. The Chairman, M.B. Parekh, "is a Gold medallist alumnus of the Institute of Chemical Technology (ICT), formerly the University Department of Chemical Technology (UDCT)" (`sources/text/people-pidilite-leadership-page-2026-12-02.txt` L90, saved copy of [pidilite.com/leadership-team](https://pidilite.com/leadership-team/), 2026-12-02). IIChE's "Pidilite Industries Best Student Chapter Award" is also sponsored by M.B. Parekh (see section 3).
- The BON-acid paper stands out. BON acid (3-hydroxy-2-naphthoic acid) is a coupling component for azo pigments (general chemistry background, not from a Pidilite source), which plausibly connects it to the Pigments business [link UNVERIFIED].
- Pidilite has already paid for modelling work, but at reactor and process scale. No funded molecular-scale modelling was found (absence of public evidence, derived).

### Leads not confirmed

- A Pidilite-sponsored PhD project and a "Joint research programme ICT Pidilite March, 2011, Professor M.M. Sharma" appear in an AICTE disclosure reproduced on [Scribd](https://www.scribd.com/document/788684546/AICTE-Mandatory-Disclosure-updated). The text is garbled and was not fetched. [UNVERIFIED]
- A 2022 student recommendation letter in a public IIT Kharagpur application folder mentions "a collaboration project with Pidilite and IITD" (IIT Delhi). It is a single personal document, so the student is not named here. [UNVERIFIED]
- Patents: Europe PMC (re-queried 2026-12-02: 9 hits, 2 papers and 7 patent records) lists Pidilite applications including WO2011058575, "An improved process for the preparation of 2,3-dichloro-1,3-butadiene from 1,3-butadiene" (priority 10 Nov 2009; sole inventor M.B. Parekh, not Saxena). 2,3-dichlorobutadiene is a comonomer used with chloroprene in polychloroprene (background chemistry). This patent is row F14 of `data/patents.csv`; it is not in `data/people-anubhav-saxena-patents.csv`.

## 3. Academic, institutional and outreach links

| Counterparty | Nature | Period | Evidence strength | Source |
|---|---|---|---|---|
| IIT Kharagpur (Rubber Tech Centre: S. Chattopadhyay, T. Mondal; Materials Science Centre: S. Banerjee) | co-authored papers with the Chief R&D Officer | 2022-2026 | high (6 papers) | OpenAlex / Crossref |
| ICT Mumbai, Polymer and Surface Engineering (S.T. Mhaske, R.N. Jagtap) | co-authored papers on emulsions and cyanoacrylate | 2020-2026 | high (4 papers) | OpenAlex |
| ICT Mumbai, Chemical Engineering | Pidilite named as funder | 2017-2025 | high (7 papers) | Crossref |
| Somaiya Vidyavihar Univ., S4P polymer symposium | Saxena on scientific committee; Digar invited talk "Evolution of Adhesive Technologies" | 4th edition (abstract book dated 2024-10-11) | high | `sources/text/ecosystem-somaiya-polymer-symposium-abstracts-2024.txt` L144, L1288, L3108 |
| CSIR-CSMCRI Bhavnagar | seaweed papers through the CSR agriculture centre (not product R&D) | 2024-2026 | high | OpenAlex; AR26 L2925-2940 also names a partnership with "Aquaagri" |
| IIChE | "Pidilite Industries Best Student Chapter Award", "Instituted in the year: 2002", sponsored by M B Parekh; awarded through 2025 | 2002-2025 | high | [iiche.org.in](https://iiche.org.in/studentchapterawards) |
| VNR VJIET Hyderabad; HP Directorate of Technical Education; ITIs | MoUs for applicator and craftsman skills (Dr. Fixit Institute etc.) | 2022-2025 | medium | [bizzbuzz](https://www.bizzbuzz.news/investment/vnrvjiet-signs-mou-with-pidilites-dr-fixit-institute-1363086), [Tribune](https://www.tribuneindia.com/news/himachal/tech-education-dept-pidilite-sign-pact-380858) |
| NCL Pune, NCL Venture Center, IIT Bombay, IISc | none found | n/a | absence | searches 2026-12-03 |

The Somaiya symposium series is a small but useful signal. It began in 2021 with "Recent Trends in Computational Chemistry", and its 2023 edition focused on "Simulations in Polymers, Materials, and Biomolecules" (`ecosystem-somaiya-polymer-symposium-abstracts-2024.txt` L60-L71). Pidilite's Chief R&D Officer sat on the Scientific Committee for the 4th edition (L138, L144). Inference (derived): Mumbai's polymer-simulation community is likely one introduction away from him. Committee membership does not by itself show that he or Pidilite has an interest in simulation.

Startup and innovation outreach:

- **Pidilite Ventures** has been the corporate VC arm since about 2020 (third-party databases such as Inc42 give 2020; Pidilite's own 12 Sep 2022 press release announces a CVC partnership with 100X.VC, `sources/text/news-press-release-100xvc-2022-09-12.txt`). It invests in home improvement, construction tech, crafts and education (for example Imagimake). The search found no chemistry holdings; the nearest deep-tech stake is robotics (Constrobot, below) ([YourStory, Jan 2024](https://yourstory.com/2024/01/whats-driving-pidilites-close-bond-with-startups-pidilite-ventures); fetch returned 403, so the sector list rests on search snippets).
- **Constrobot Robotics** is a 23.72% associate, described as "Research & Development, Manufacturing and Trade of Robotic Equipment and related software for Construction" (AR26 L16573).
- **Fevicreate Idea Labs** is a school-students contest, not an R&D hackathon ([ThePrint, 30 May 2025](https://theprint.in/ani-press-releases/pidilite-announces-fevicreate-idea-labs-2025-winners/2642233)).
- **Internal AI hackathons** were mentioned on the Q2 FY27 earnings call (29 Oct 2026). These are general and not R&D-specific (`sources/text/concall-transcript-q2fy27.txt` L538-540).

## 4. External technology partners, licensors and group R&D entities

### Imported technology disclosed in Annual Reports (licensors not named)

| Technology | Received | Absorbed | Source |
|---|---|---|---|
| Silicone sealant | FY2021-22 | FY2022-23 | AR25 L2559 |
| Adhesives for leather applications | FY2023-24 | FY2023-24 | AR25 L2562 |
| Polyurethane sealants and adhesives | FY2023-24 | sealant FY25; adhesive FY26 | AR26 L3902-3905 |

A related deal: in April 2023, Pidilite bought assets from Basic Adhesives LLC (USA) "comprising technology, design, trademark, copyright, domain name and trade dress" ([ICICI Direct, 19 Apr 2023](https://icicidirect.com/research/equity/trending-news/pidilite-enters-into-agreement-with-basic-adhesives)). Whether this is one of the FY24 imported technologies is [UNVERIFIED].

### Named partners

| Partner | Arrangement | Chemistry | Date | Source |
|---|---|---|---|---|
| Jowat SE (Germany) | 7 Mar 2018: exclusive sales and distribution of Jowat adhesives in India and neighbouring countries, plus "a technical collaboration encompassing the high growth, specialised category of Hot Melt adhesives"; 2023: co-branded "Fevicol Jowat" hot melts made at Vapi "With support from Jowat's team" | thermoplastic hot melts (PUR not mentioned in the 2018 release or the 2023 article [UNVERIFIED]) | 7 Mar 2018; 10 Mar 2023; IndiaWood 2026 | `sources/text/rnd-press-jowat-2018-03-07.txt`; [Wood & Panel](https://www.woodandpanel.com/woodnews/article/pidilite-to-locally-manufacture-for-jowat-in-india/); [PrintWeek](https://www.printweek.in/news/pidilite-teams-germany-jowat-adhesive-technology-collaboration-28868); AR26 L867 |
| ICA SpA (Italy) | JV ICA Pidilite (50%, AR26 L4358); "licensing of certain UV technology from ICA" | UV-cure wood finishes | 15 Jun 2024 | [The Machine Maker](https://themachinemaker.com/news/pidilite-industries-jv-inks-uv-technology-licensing-pact-with-italian-partner/) |
| Litokol (Italy) | JV Pidilite Litokol (60%), incorporated 7 Oct 2019; "Litokol SPA Italy and Tenax SPA Italy have transferred technology to Pidilite as part of the Joint Venture"; plant at Amod, Gujarat | quartz-based epoxy grouts (Starlike) | JV 2019; plant launch 20 Jun 2023 | `sources/text/rnd-ar-2019-20.txt` L1282-1287; `sources/text/news-press-release-2023-06-20.txt` L54-72; AR26 L4359 |
| Grupo Puma (Spain) | JV (50%); "Grupo Puma will license the technology to the JV" | technical mortars | 2019 | [Business Standard, 13 Aug 2019](https://www.business-standard.com/article/pti-stories/pidilite-forms-two-joint-ventures-119081301500_1.html) (snippet); `rnd-ar-2019-20.txt` L1302-1305; AR26 L4361 |
| Tenax (Italy) | 70% of Tenax India Stone Products Pvt Ltd acquired from Tenax S.p.A. for about INR 80 crore, completed 28 May 2020 (now Tenax Pidilite India Pvt Ltd); technology transferred and Amod plant launched June 2023 | products "for the installation and upkeep of marble and granite stones"; epoxy grouts | acquisition 28 May 2020; plant 20 Jun 2023 | `sources/text/rnd-ar-2019-20.txt` L1294-1305 (directors' report, item g); `news-press-release-2023-06-20.txt` L63-70; AR26 L4362 |
| Huntsman (USA) | acquired Indian Araldite consumer business (100% of Huntsman Advanced Materials Solutions Pvt Ltd, now Pidilite Adhesives Pvt Ltd), about INR 2,100 crore, with trademark licence for MEA and ASEAN | epoxy | Oct 2020 | [Business Standard](https://business-standard.com/article/companies/pidilite-acquires-consumer-bazaar-business-of-araldite-for-rs-2-100-cr-120102900415_1.html) (snippet); `rnd-ar-2020-21.txt` L2143-2148 (100% stake); INR 2,100 crore is also cited by an analyst on the Q2 FY24 call (`news-concall-q2-fy24-transcript.txt` L830), not confirmed by the company in the text checked |
| Hwaseung Chemical (Korea) | "strategic partnership"; "Developed as low-VOC and non-flammable formulations" | footwear adhesives | 28 Sep 2026 | company press release `sources/text/news-press-release-hwaseung-2026-09-28.txt` L86; [Free Press Journal](https://www.freepressjournal.in/business/pidilite-partners-with-hwaseung-chemical-to-introduce-advanced-footwear-adhesives-in-india) |
| CollTech | exclusive distribution; management says the partnership is "envisaged in phases. Our current phase is basically as a distributor" | thermal management, electronics adhesives | Sep 2024 | [Angel One](https://www.angelone.in/news/share-market/pidilite-collabs-with-colltech-for-distribution-deal); `concall-transcript-q2fy25.txt` L311-312 |
| Kuraray (Japan) | "official licensee" for chairside dental materials (Wizdent) | dental composites, bonding agents | Jan 2025 | [Free Press Journal](https://www.freepressjournal.in/amp/press-release/pidilite-secures-cdsco-licenses-for-the-wizdent-kuraray-chairside-clinical-dental-materials) |

Management's own framing, from the Q2 FY27 call on 29 Oct 2026:

- On domestic subsidiaries: "most of the new products that have come through this joint venture route have gained very good market traction" (`concall-transcript-q2fy27.txt` L395-396).
- On electronics and auto: "we are looking at partnerships in those sub-segments" (L714).

### Group R&D entities

| Entity | What the filings show | Source |
|---|---|---|
| Pidilite Innovation Centre Pte Ltd (Singapore), 100% subsidiary | Pidilite standalone paid it INR 12.77 crore for "Expense for services received" in FY26 (11.28 in FY25). The entity's FY26 turnover was INR 19.74 crore and profit after tax 2.99 crore. Incorporated or acquired 20 Dec 2006. Earlier website text: "now a member of Singapore Chemical Industry Council (SCIC)". | AR26 L10621, L18730; [archived page, 30 May 2024](http://web.archive.org/web/20240530010732/https://pidilite.com/about-pidilite/about-innovation/) |
| Other centres | Third-party summaries of pidilite.com mention "three fully-equipped in-house R&D centres in India" and centres in Singapore, Thailand, Brazil, Dubai and USA. Another Pidilite page names subsidiary R&D at Baroda (ICA) and Kishangarh (Grupo Puma). The DSIR list of recognised in-house R&D units (as of 31 Jul 2024) shows Pidilite Industries Ltd (TU/IV-RD/962, valid to 31.03.2024) with three units: two in Andheri (East), Mumbai, and one at MIDC Mahad, which is consistent with "three" Indian centres. | search snippets of pidilite.com/about-pidilite (live page now 404) [overseas centres UNVERIFIED]; `sources/text/rnd-dsir-recognised-rd-units-2024-07-31.txt` L1266-1275 |

Derived observation: Pidilite already pays a wholly owned subsidiary, the Singapore Innovation Centre, about INR 13 crore a year under "Expense for services received". The filing does not say the services are R&D; that is inferred from the entity's name and website description. The amount equals about 12% of standalone recurring R&D spend (12.77 / 110.18, derived), but whether it is counted inside that R&D figure is not disclosed. Paying a captive entity for technical services is a model the company already uses; paying an unrelated vendor for R&D services is not evidenced here.

## 5. Computational chemistry, simulation, AI and digital lab tools

This section covers item (d) of the brief, in detail.

| Question | Finding | Evidence |
|---|---|---|
| Any Pidilite paper using DFT, MD, QM or kinetic modelling? | **None found** among 15 product papers (2019-2026), judged from titles, venues and paper type; full texts were not read | publication table above (derived) |
| Any computational-chemist, molecular-modelling or R&D data-scientist job posting? | **None found.** The only data-science posting is in Sales & Marketing Analytics. The company ATS (PeopleStrong) showed "No Jobs Available" when checked on 2026-12-02. | [iimjobs listing](https://www.iimjobs.com/j/pidilite-senior-data-scientist-senior-manager-sales-and-marketing-analytics-1724869) (snippet); [PeopleStrong](https://pidilitecareers.peoplestrong.com/job/joblist) |
| Any vendor case study (Schrödinger, BIOVIA/Materials Studio, COSMO-RS, Citrine, Uncountable, Albert, Polymerize, MaterialsZone)? | **None found** | web searches 2026-12-03 |
| Any company statement on simulation? | One line on the Pigments site: "Digital Simulation Models and data-driven IT systems support this rigorous testing process." Scope not stated; plausibly colour-matching or QC software [interpretation UNVERIFIED]. | [pigments.pidilite.com](https://pigments.pidilite.com/research-and-innovation) |
| How does R&D describe "molecular-level understanding"? | Through experiment: "rheology, chromatography, surface analysis, dynamic mechanical analysis, and particle characterization systems" | [industrial-adhesives.pidilite.com/about-us](https://industrial-adhesives.pidilite.com/about-us) |
| R&D data and ELN maturity | Dr Alok Khullar, "Senior Technology Leader, Pidilite Industries", spoke on an Indian Chemical News e-conference "in association with Revvity Signals" (6 Nov 2025). His quotes are in the list below the table. This is not evidence that Pidilite uses Revvity. | [Indian Chemical News, 12 Dec 2025](https://www.indianchemicalnews.com/digitization/data-is-the-new-catalyst-in-formulation-rd-experts-28522); [Indian Pharma Post, 5 Nov 2025](https://www.indianpharmapost.com/news/lite/ipp-organises-webinar-on-transforming-formulation-rd-data-digitalization-and-beyond-on-november-6-2025-18149) |
| Enterprise AI | "IT-focused learning and AI-related capability building were prioritized" (FY26). The MD describes AI hackathons and use cases in marketing, HR and finance. The Joint MD describes AI "to improve the material variances, particularly in manufacturing". R&D is not mentioned. | AR26 L1649; `concall-transcript-q2fy27.txt` L525-578 |
| Digital leadership | Shri Vivek Sharma, Chief Information & Digital Officer. He is listed as Senior Management Personnel and received FY26 ESOP grants under "Senior Managerial Personnel (including Key Managerial Personnel)"; he is not one of the KMP. | AR26 L4041, L4088, L12442 |
| Board | Dr Vivek Raghavan, Independent Director since 22 Jan 2025 | AR26 L10456. His AI background is a lead, not sourced here [UNVERIFIED]. |

Dr Khullar's quotes from the November 2025 panel (Indian Chemical News, 12 Dec 2025):

- "One of the most significant challenges is managing unstructured and scattered legacy data."
- "Compounding this is the complexity of multivariate data inherent in formulations, where numerous variables—from raw materials and resins to fillers and additives—interact uniquely."
- "Protecting proprietary scientific information generated both in India and globally is critical."
- "when multiple labs operate across various locations, each team often uses different templates and formats".
- "The integration and connectivity between analytical instrument data and experimental results is also a weak link".

**Conclusion for item (d):** No public source shows Pidilite using computational chemistry, in-house or through a vendor. Molecular understanding comes from analytical instruments and application testing. New chemistry comes mostly from licensors and joint-venture partners. The digital agenda that is visible covers enterprise AI, marketing and manufacturing variance, plus R&D data management. Inference (derived): Pidilite would most likely be a first-time buyer of quantum-chemistry services, not a team swapping one simulation vendor for another. This rests on absence of public evidence; the meeting should test it.

## 6. Job postings (R&D)

The public trail is thin. LinkedIn, Indeed and Instahyre blocked automated access, and LinkedIn scraping was not attempted further.

| Title | Location | Date | Skills / requirements | Source |
|---|---|---|---|---|
| Head - Technical Services - R&D - Cipy | Pune | page says "Posted: 12/02/2026" (read as 12 Feb 2026; the format is not stated, so 2 Dec 2026 is also possible) | "BE / B. Tech / M.Sc. / M. Tech - Chemistry"; body says 15-20 yrs, header says 5-10 yrs (page is inconsistent); "Lead all new Products field trials at customer site"; TDS; competitor benchmarking | [getmereferred](https://getmereferred.com/job-listing/head-technical-servies-rd-cipy-pidilite-industries-limited-pune-5-to-10-years-experience-d8650190-c9a3-44fd-a6bf-9524228066bc) |
| Senior Data Scientist / Sr Manager, Sales & Marketing Analytics | Mumbai | listing last active 18 Aug 2026 (snippet) | AI/ML for sales and marketing; 8-15 yrs | [iimjobs](https://www.iimjobs.com/j/pidilite-senior-data-scientist-senior-manager-sales-and-marketing-analytics-1724869) |
| (Company ATS) | n/a | checked 2 Dec 2026 | "No Jobs Available" | [PeopleStrong portal](https://pidilitecareers.peoplestrong.com/job/joblist) |

The R&D hiring signal comes indirectly from public staff profiles in search snippets. These describe senior scientists in hot melts and polymer emulsions using rheometers, DSC, FTIR and viscometers. This is consistent with a formulation and characterisation skill base, with no sign of modelling skills [third-party, individual profiles not cited by name].

## Opportunity signals for DeepRealm

These are ranked by how directly molecular-scale chemistry bears on a problem Pidilite has itself written about or disclosed.

1. **Formaldehyde and other toxic residuals.** Pidilite's own 2022 paper studies formaldehyde scavengers in phenolic resins for polychloroprene contact adhesives. FY26 R&D also targets "CMR compliance".
   - Fit: computed scavenger-formaldehyde reaction barriers, equilibrium constants and by-product formation could rank scavengers before lab trials. This is a direct match to DeepRealm's capability.
2. **Solvent replacement and VOC reduction.** The BRSR section of AR26 (L4941-4949) lists "Replacing hazardous solvent-based products with safer alternatives such as 100% solid products, hot melts and water-based products". The Hwaseung partnership stresses "low-VOC and non-flammable".
   - Fit: solvation and compatibility modelling, and degradation pathways of new resin systems. Moderate fit; much of this problem is formulation physics, not barrier chemistry.
3. **Cure chemistry in newly absorbed technologies.** The PU sealant technology was absorbed in FY2024-25 and the PU adhesive part in FY2025-26; the silicone sealant in FY2022-23 (AR26 L3902-3905; AR25 L2559). Hypothesis (not sourced): licensed technology often comes as a recipe without full mechanistic understanding. Open question 1 tests this.
   - Fit: catalyst and isocyanate-moisture kinetics, side reactions (CO2 bubbling, allophanate/biuret formation), and silane hydrolysis and condensation barriers. Useful for cost-down or raw-material substitution that does not depend on going back to the licensor.
4. **Cyanoacrylate (Fevikwik) initiation and stability.** The 2021 ICT-Pidilite paper studies polyethyleneimine "as a surface activator for low surface energy substrates bonded with cyanoacrylate adhesives" (title). That PEI works by initiating anionic CA polymerisation, and that the substrates are PP/PE, are inferences; the abstract was not available through Crossref or OpenAlex [UNVERIFIED].
   - Fit: barriers for amine-initiated anionic polymerisation, and stabiliser (acid) chemistry for shelf life.
5. **Vinyl acetate emulsions (Fevicol core).** The 2023 and 2026 ICT papers cover PVAc-VAE and PU-VAc hybrids.
   - Fit: radical grafting and chain-transfer barriers, and hydrolysis of acetate groups. Moderate; emulsion performance is dominated by colloid science.
6. **Epoxy systems (IIT Kharagpur work; Araldite, M-Seal, Litokol grouts).**
   - Fit: epoxy-amine cure barriers and accelerator effects. Low to moderate, because the published work is filler mechanics, not cure chemistry.
7. **Pigment intermediates.** Crossref lists Pidilite as funder of a 2017 ICT paper on removing 2-naphthol impurity from BON acid. Whether this was for Pidilite's own pigment production is [UNVERIFIED].
   - Fit: impurity formation pathways in coupling or intermediate synthesis, and pigment photostability. Plausible but unconfirmed.
8. **Format precedent.** The wholly owned Singapore centre is paid about INR 13 crore a year for "services received" (nature not stated), and Pidilite is named as funder on ICT research. A scoped service contract would resemble both, but neither is an arm's-length purchase of R&D from an unrelated company (derived).
9. **Where molecular-scale work probably does not matter much:** application and field-trial work (the Cipy technical-services role), tile mortars, distribution partnerships (CollTech, Kuraray), CSR agriculture, and consumer-craft products. DeepRealm should not overreach here.
10. **Where DeepRealm should not compete:** R&D data infrastructure (ELN/LIMS). This is the problem Pidilite describes most openly, but it belongs to informatics vendors such as Revvity Signals. A computed dataset that plugs into whatever ELN they adopt is a complement, not a competitor.

## Open questions to ask in the meeting

1. When a licensed technology arrives (for example the PU sealant and adhesive technology received in 2023-24), how much mechanistic understanding comes with it? Where did absorption take longest?
2. Which reformulation projects (CMR substitution, formaldehyde or VOC reduction, raw-material swaps) are blocked by not knowing why a chemistry fails, rather than by not having tried enough recipes?
3. What does the Singapore Innovation Centre work on today, and how is its work divided from the three Indian R&D centres?
4. Has anyone at Pidilite or its partners (Jowat, ICA, Litokol, Grupo Puma) used molecular modelling? If it was tried, why did it not stick?
5. How do academic collaborations with IIT Kharagpur and ICT get set up? Sponsored project, PhD fellowship or consultancy? Who owns the IP?
6. Where is the R&D data effort that Dr Khullar described heading? Would computed descriptors (barriers, BDEs, stability rankings) be useful inputs to it?
7. For shelf-life and stability complaints (cyanoacrylate, PU moisture-cure, silicone), what are the top failure modes today, and how are they diagnosed?
8. What would a small, confidential pilot need to look like to clear Pidilite's IP and data controls (lab access, DLP)?

## Gaps

- **OpenAlex direct API.** Blocked by the keyless daily rate limit on this machine. Queries were run through WebFetch instead. The institution search returns no Pidilite entity, so coverage relies on raw affiliation strings and may miss papers before about 2015 or papers with abbreviated affiliations.
- **Google Scholar, LinkedIn, Indeed, Instahyre, YourStory, Business Standard (2023 article), community.angelone.in.** Blocked (403, DNS failure or policy). One attempt to query LinkedIn's guest jobs endpoint was refused by the permission system, and no workaround was attempted.
- **pidilite.com.** The innovation, about and current-openings pages now return 404. The archived 2024 snapshot and search snippets were used instead.
- **Licensors not identified.** The licensors of the silicone sealant (FY22), leather adhesive (FY24) and PU sealant and adhesive (FY24) technologies are unknown.
- **ICT funding mechanism.** The mechanism and amounts for the Pidilite-funded ICT papers are unknown.
- **Unconfirmed items.** No confirmation of the "Pidilite USA Innovation Center, Raleigh", the Thailand, Brazil and Dubai technical centres, or any NCL, IIT Bombay or IISc link.
- **Patents.** Not analysed in this stream; see the people stream's patent CSV.
- **Saxena's earlier computational work.** Whether his pre-Pidilite work involved computation is not checked here; see `05-people-rnd-leadership.md`.

## Sources

Local (pdftotext of company filings and event documents):

- `research/industry/pidilite/sources/text/ar-2025-26-full.txt`: L867, L1649, L2477-2483, L2925-2940, L3888-3918, L4080, L4088, L4359-4375, L4941-4949, L5018, L10456, L10621, L12437, L16573, L18730
- `research/industry/pidilite/sources/text/ar-2024-25-full.txt`: L2548, L2559, L2562
- `research/industry/pidilite/sources/text/concall-transcript-q2fy27.txt` (29 Oct 2026): L395, L525-578, L714
- `research/industry/pidilite/sources/text/concall-transcript-q2fy25.txt`: L296-318
- `research/industry/pidilite/sources/text/rnd-ar-2019-20.txt` (Annual Report FY2019-20): L1282-1305 (Litokol, Grupo Puma JVs; Tenax 70% acquisition)
- `research/industry/pidilite/sources/text/rnd-ar-2020-21.txt`: L2143-2148 (Huntsman Indian subsidiary acquisition)
- `research/industry/pidilite/sources/text/news-press-release-2023-06-20.txt` (Litokol and Tenax plant at Amod): L54-72
- `research/industry/pidilite/sources/text/news-press-release-hwaseung-2026-09-28.txt`: L86
- `research/industry/pidilite/sources/text/rnd-press-jowat-2018-03-07.txt`
- `research/industry/pidilite/sources/text/news-press-release-100xvc-2022-09-12.txt`
- `research/industry/pidilite/sources/text/news-concall-q2-fy24-transcript.txt`: L830
- `research/industry/pidilite/sources/text/rnd-dsir-recognised-rd-units-2024-07-31.txt`: L1266-1275
- `research/industry/pidilite/sources/text/people-pidilite-leadership-page-2026-12-02.txt`: L90
- `research/industry/pidilite/sources/text/ecosystem-somaiya-polymer-symposium-abstracts-2024.txt` (from `sources/pdf/ecosystem-somaiya-polymer-symposium-abstracts-2024.pdf`, downloaded 2026-12-03 from https://svu-files.somaiya.edu/Book+of+Abstracts+S4P-4+(1).pdf): L60-71, L144, L1256-1281, L1288, L3108

Bibliographic APIs (retrieved 2026-12-03):

- https://api.openalex.org/works?filter=raw_affiliation_strings.search:Pidilite (25 works)
- https://api.openalex.org/institutions?search=Pidilite (0 results)
- https://api.crossref.org/works?query.affiliation=Pidilite
- https://api.crossref.org/works?query.funder-name=Pidilite (7 Pidilite-funded works)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=AFF:%22Pidilite%22
- https://api.semanticscholar.org/graph/v1/author/search (Digar, Gadekar, Saxena)

Web (dates as stated in each source):

- https://industrial-adhesives.pidilite.com/about-us
- https://industrial-adhesives.pidilite.com/research-and-innovation
- https://pigments.pidilite.com/research-and-innovation
- http://web.archive.org/web/20240530010732/https://pidilite.com/about-pidilite/about-innovation/
- https://www.indianchemicalnews.com/digitization/data-is-the-new-catalyst-in-formulation-rd-experts-28522 (12 Dec 2025)
- https://www.indianpharmapost.com/news/lite/ipp-organises-webinar-on-transforming-formulation-rd-data-digitalization-and-beyond-on-november-6-2025-18149 (5 Nov 2025)
- https://www.woodandpanel.com/woodnews/article/pidilite-to-locally-manufacture-for-jowat-in-india/ (10 Mar 2023)
- https://www.printweek.in/news/pidilite-teams-germany-jowat-adhesive-technology-collaboration-28868 (2018)
- https://themachinemaker.com/news/pidilite-industries-jv-inks-uv-technology-licensing-pact-with-italian-partner/ (15 Jun 2024)
- https://www.business-standard.com/article/pti-stories/pidilite-forms-two-joint-ventures-119081301500_1.html (13 Aug 2019; snippet)
- https://business-standard.com/article/companies/pidilite-acquires-consumer-bazaar-business-of-araldite-for-rs-2-100-cr-120102900415_1.html (29 Oct 2020; snippet)
- https://icicidirect.com/research/equity/trending-news/pidilite-enters-into-agreement-with-basic-adhesives (19 Apr 2023)
- https://www.freepressjournal.in/business/pidilite-partners-with-hwaseung-chemical-to-introduce-advanced-footwear-adhesives-in-india (28 Sep 2026)
- https://www.angelone.in/news/share-market/pidilite-collabs-with-colltech-for-distribution-deal (6 Sep 2024)
- https://www.freepressjournal.in/amp/press-release/pidilite-secures-cdsco-licenses-for-the-wizdent-kuraray-chairside-clinical-dental-materials (4 Feb 2025)
- https://iiche.org.in/studentchapterawards
- https://theprint.in/ani-press-releases/pidilite-announces-fevicreate-idea-labs-2025-winners/2642233 (30 May 2025)
- https://www.bizzbuzz.news/investment/vnrvjiet-signs-mou-with-pidilites-dr-fixit-institute-1363086
- https://www.tribuneindia.com/news/himachal/tech-education-dept-pidilite-sign-pact-380858
- https://getmereferred.com/job-listing/head-technical-servies-rd-cipy-pidilite-industries-limited-pune-5-to-10-years-experience-d8650190-c9a3-44fd-a6bf-9524228066bc (posted 12 Feb 2026)
- https://www.iimjobs.com/j/pidilite-senior-data-scientist-senior-manager-sales-and-marketing-analytics-1724869 (snippet)
- https://pidilitecareers.peoplestrong.com/job/joblist (rendered 2 Dec 2026)
- https://yourstory.com/2024/01/whats-driving-pidilites-close-bond-with-startups-pidilite-ventures (snippet; 403)
- https://www.scribd.com/document/788684546/AICTE-Mandatory-Disclosure-updated (snippet; not fetched)

## Verification log

Adversarial fact-check, 2026-12-02. Each claim below was re-checked against the cited local text (grep at the cited line) or by re-opening the URL or API query.

### Confirmed as written

| Claim | Check |
|---|---|
| AR26 collaboration sentence, platforms list, imported PU technology, R&D spend 7.23 / 110.18 / 117.41 (FY26) and 4.42 / 100.48 / 104.90 (FY25), INR crore, standalone | AR26 L3886-3918, verbatim |
| AR25 "R&D scouts continuously..." sentence; silicone sealant (received FY22, absorbed FY23); leather adhesives (received and absorbed FY24) | AR25 L2548-2566 |
| Sustainability R&D share 6.9% / 5.3%; CMR wording; LCA "About 25%"; IP controls (biometric entry, restricted phones, DLP) | AR26 L4938-4949, L5018, L2477-2483 |
| Singapore centre: services expense 12.77 (FY26) / 11.28 (FY25); AOC-1 turnover 19.74, PAT 2.99, date 20.12.2006 | AR26 L10480-10490 (column order), L10621, L18730 |
| Constrobot 23.72%; Dr Vivek Raghavan from 22 Jan 2025; Saxena as Chief R&D Officer | AR26 L16573, L10456, L4080, L12437 |
| Somaiya symposium: Saxena on Scientific Committee; Digar bio and talk; 2021 computational chemistry and 2023 simulation editions; PDF created 11 Oct 2024 | local text L60-71, L138-144, L1256-1292, L3108; `pdfinfo` |
| Q2 FY27 call date 29 Oct 2026; AI hackathon, HR, finance and manufacturing-variance quotes; "partnerships in those sub-segments" | `concall-transcript-q2fy27.txt` L395-396, L520-578, L714 |
| CollTech "envisaged in phases... distributor" | `concall-transcript-q2fy25.txt` L309-310 |
| OpenAlex raw-affiliation query returns 25 works; institution absent | re-queried |
| Crossref funder query returns exactly 7 works | re-queried |
| Europe PMC: 2 papers and 7 patent records, including WO2011058575 | re-queried |
| Khullar panel (6 Nov 2025; article 12 Dec 2025; "in association with Revvity Signals"); quotes | URL re-opened; quotes verbatim |
| Industrial adhesives "over 270 experts" and instrument list; Pigments "Digital Simulation Models" sentence | URLs re-opened, verbatim |
| ICA UV licensing (15 Jun 2024); Kuraray "official licensee" (31 Jan / 4 Feb 2025); IIChE award instituted 2002, sponsored by M B Parekh, 2025 award listed; SCIC sentence on 30 May 2024 archive; Jowat 2023 Vapi quote; Basic Adhesives asset purchase (company intimation 18 Apr 2023) | URLs re-opened or local intimation `news-intimation-technology-acquisition-2023-04-18.txt` |

### Corrected

| Original | Problem | Fix |
|---|---|---|
| "17 product-related papers"; "6 CSR"; "2 unrelated" | Re-count of the same 25 OpenAlex works gives 15 product, 7 CSR agriculture, 3 unrelated; the dossier's own table lists 15 | Changed to 15 / 7 / 3 throughout; CSV row on methods review updated |
| "About 2 to 3 product papers a year" | 15 papers over 8 years is about 1.9 a year | "About 2 a year (derived)" |
| Tenax JV dated 2023, chemistry [UNVERIFIED] | AR FY2019-20 shows 70% of Tenax India Stone Products acquired for about INR 80 crore, completed 28 May 2020; 2023 is the Amod plant launch | Date and chemistry corrected with local sources |
| Bottom line: management says new products "have come through this joint venture route" | Truncated quote changes meaning; actual: "most of the new products that have come through this joint venture route have gained very good market traction" | Full verbatim quote |
| "Annual Report records three imported technologies in the last five years" | Two reports, each covering a three-year window | Reworded |
| Singapore centre called "an outside entity" paid for "R&D services" | It is a wholly owned subsidiary; the filing says "Expense for services received" without naming R&D; overlap with R&D spend not disclosed | Reworded as inference; opportunity signal 8 reworded |
| Vivek Sharma "KMP-level ESOP grantee" | AR26 lists him as Senior Management; the ESOP table heading is "Senior Managerial Personnel (including Key Managerial Personnel)" | Corrected |
| Gadekar "Semantic Scholar lists 35 papers" | Profile merges other people (2013 fish-biology paper, 1990-92 papers) | Marked as upper bound, attribution [UNVERIFIED] |
| Jowat "PUR mentioned" | PUR not in the 2018 release or the 2023 article | Marked [UNVERIFIED]; added local 2018 press release with technical-collaboration quote |
| WO2011058575 pointed to `people-anubhav-saxena-patents.csv` | Inventor is M.B. Parekh; patent is row F14 of `data/patents.csv` | Pointer corrected |
| Chairman ICT alumnus sourced to a "web search snippet" | Verbatim text exists in local saved leadership page | Local citation and quote added |
| "Earlier computational work by the Chief R&D Officer" heading | Body says computation is [UNVERIFIED] | Heading neutralised |
| Cyanoacrylate paper "uses PEI to initiate CA on PP/PE" | Title says "surface activator for low surface energy substrates"; abstract unavailable | Mechanism and PP/PE marked as inference [UNVERIFIED] |
| ICT funder papers: "authors are from ICT Mumbai" | ICT affiliation in metadata for only 3 of 7 | Qualified |
| "never at molecular scale"; "would therefore be a first-time buyer" | Absence of evidence stated as fact | Reworded as derived inference |
| Somaiya "one introduction away" | Inference presented as conclusion | Marked derived |
| Cipy job "posted 12 Feb 2026, 15-20 yrs" | Date format ambiguous; page header says 5-10 yrs | Both noted |
| Licensed-technology "recipe without mechanistic understanding" | Unsourced generalisation | Marked as hypothesis |

### Added support (verification only, no new research scope)

- DSIR recognised R&D unit list shows three Pidilite units (two Andheri, one Mahad), consistent with "three in-house R&D centres in India".
- Litokol JV incorporation date (7 Oct 2019) and Amod plant launch (20 Jun 2023) from local company documents.

### Not re-checked

- Business Standard 2019 and 2020 articles (403; snippet only), YourStory (403), iimjobs listing date, the IIT Kharagpur recommendation letter, and the Scribd AICTE disclosure.
- The companion CSV names in the task brief (`data/collaborations.csv`, `data/publications-affiliated.csv`) do not exist; the dossier's actual companions are `data/ecosystem-publications.csv` and `data/ecosystem-partners-and-signals.csv`, which were checked and corrected.

## 7. Peer benchmark: R&D intensity and computational methods

Addendum: Benchmark peers: R&D intensity and use of computational chemistry or materials informatics at adhesives, sealants and construction-chemicals companies. Added 2026-12-03 as a gap-fill; earlier sections are unchanged. Companion data: `data/peer-benchmark.csv` (67 rows, one fact per row).

Local peer sources were downloaded on 2026-12-03 to `sources/pdf/peer-*.pdf` and converted to `sources/text/peer-*.txt`. Citations below use `peer-<name>.txt#L<line>`. The two US 10-Ks were fetched from SEC EDGAR as HTML; their text was folded to 200-character lines and saved as `sources/text/peer-3m-10k-2025.txt` and `sources/text/peer-hbfuller-10k-fy2025.txt`.

### 7.1 Bottom line

1. **Pidilite spends more on R&D, relative to revenue, than its listed Indian peers, but well under half the share spent by global adhesive and construction-chemical peers.**
   - Pidilite: 0.87% of standalone revenue and 0.79% of consolidated revenue in FY2025-26 (derived; section 03).
   - Indian peers in FY2025-26: Asian Paints 0.41% (derived), Berger Paints 0.25% (company-stated), Astral 0.03% (company-stated).
   - Global peers, latest year: H.B. Fuller 1.8% (derived), Sika 2.5%, Arkema 3.1% (Bostik segment about 2.6%, derived), Henkel 3.1% (Adhesive Technologies about 3.4%, derived), BASF 3.3% (derived) and 3M 4.7%.
   - The ratios are not fully comparable. Indian companies report R&D under the Companies Act technology-absorption disclosure. 3M's line includes "related expenses" such as technical support. H.B. Fuller books R&D inside SG&A.
2. **Global peers do use computation in R&D, but publicly it is mostly data-driven formulation AI, not first-principles reaction chemistry.**
   - Henkel says it uses AI "to calculate the chemical and physical properties of new formulas". It also claims a 38% versus 8% success rate for algorithm-proposed experiments, and has published one molecular-dynamics paper on pressure-sensitive adhesives (2019).
   - Arkema rolled out "MixAI" to all R&D staff "to predict the properties of our adhesives".
   - Sika runs the "Nuage" digital lab, with machine learning.
   - 3M's VP of R&D says computational chemistry "plays a big role" (trade press, Oct 2025).
   - BASF runs an in-house supercomputer for molecular simulation.
   - Saint-Gobain used Microsoft Discovery AI agents to mine patents and propose cement-additive molecules (Oct 2026).
3. **No peer was found publishing quantum-chemistry work on reaction barriers in adhesives, sealants or construction chemicals.**
   - That means DFT or multireference work on cure kinetics, degradation pathways or toxic by-products. The only peer work found with molecular-scale QM or DFT is at BASF (catalysis), 3M (polymer-design tooling, battery interfaces) and Arkema (battery electrolyte anions).
   - This rests on title-level OpenAlex searches and company documents, so it is absence of public evidence only.
4. **No Indian adhesive, paint or construction-chemical company in the sample shows public molecular-scale computation.**
   - Asian Paints names "data modelling" among R&T skills, with no detail.
   - Berger's AI is enterprise analytics.
   - Astral discloses INR 1.66 crore of R&D.
   - Among other Indian chemical companies, only Tata Chemicals (machine learning and computational biology, 2022) and Reliance ("modelling, simulation" listed as R&D focus areas, search snippet) publicly mention computation. No CSIR-NCL, IISc or IIT computational partnership with an Indian specialty-chemical company was found.
5. **Positioning (derived).**
   - On data-driven formulation (ML on experimental data, ELN/LIMS), DeepRealm would be helping Pidilite catch up. That market is already served by Uncountable, Albert Invent, Citrine and Polymerize, and by ELN vendors.
   - On first-principles reaction chemistry (barriers, rate constants, BDEs, degradation and toxic-species pathways), DeepRealm would be offering something not publicly evidenced even at Henkel, Sika, Arkema or H.B. Fuller.
   - That supports "ahead of what peers show publicly", not "proven at peers". The honest answer to "who else does this and did it pay off?" is: data-driven AI, yes, with company-claimed speedups. First-principles QM for adhesive chemistry: no public case found.

### 7.2 R&D intensity, latest reported year

| Company | Period | R&D spend | Revenue base | R&D % of revenue | Source |
|---|---|---|---|---|---|
| Pidilite (subject) | FY2025-26 (to 31 Mar 2026), standalone | INR 117.41 crore | INR 13,487.59 crore | 0.87% (derived) | AR26 L3914, L7614 |
| Pidilite (subject) | FY2025-26, consolidated | INR 114.63 crore | INR 14,600.83 crore | 0.79% (derived) | AR26 L16728, L13746 |
| Asian Paints | FY2025-26, standalone | INR 124.87 crore (capital 3.13, recurring 121.74) | INR 30,769.48 crore | 0.41% (derived; no ratio stated) | `peer-asianpaints-boards-report-fy26.txt#L1774-1780`, L20 |
| Berger Paints India | FY2025-26, standalone | INR 26.45 crore (capital 2.12, recurring 24.33) | INR 10,420.1 crore | 0.25% (company-stated "of Total Turnover"; derived check 0.25%) | `peer-berger-annual-report-fy26.txt#L7194-7202`, L5047 |
| Astral (Resinova, Seal IT) | FY2025-26, standalone | INR 16.59 million (capital 6.34, revenue 10.25) = INR 1.66 crore | INR 59,076 million | 0.03% (company-stated; derived 0.028%) | `peer-astral-annual-report-fy26.txt#L3391-3400`, L8175 |
| H.B. Fuller | FY2025 (to 29 Nov 2025) | USD 62.15 million (in SG&A) | USD 3,473.6 million | 1.79% (derived) | [10-K](https://www.sec.gov/Archives/edgar/data/39368/000143774926001767/ful20251130_10k.htm); `peer-hbfuller-10k-fy2025.txt#L7302`, L6320 |
| Sika (includes MBCC / Master Builders Solutions since May 2023) | FY2025 (calendar) | CHF 280.8 million | CHF 11,201.3 million | 2.5% (company-stated) | `peer-sika-annual-report-2025.txt#L9997-10000` |
| Arkema (group) | FY2025 | EUR 284 million | EUR 9,068 million | 3.1% (company-stated) | `peer-arkema-urd-2025.txt#L236-238`; `peer-arkema-fy2025-results-amf.txt#L60` |
| Arkema Adhesive Solutions (Bostik) | FY2025 | about EUR 71 million (25% of group R&D, derived) | EUR 2,737 million | about 2.6% (derived) | `peer-arkema-urd-2025.txt#L274`, L17451 |
| Henkel (group) | FY2025 | EUR 630 million (adjusted 614) | EUR 20,495 million | 3.1% (company-stated) | `peer-henkel-annual-report-2025.txt#L6281-6286`, L4626 |
| Henkel Adhesive Technologies | FY2025 | about EUR 359 million (57% of group R&D, derived) | EUR 10,667 million | about 3.4% (derived) | `peer-henkel-annual-report-2025.txt#L6332-6336` (pie chart, read on rendered PDF page 115), L5205 |
| BASF (group, continuing operations) | FY2025 | EUR 1,995 million | EUR 59.7 billion | 3.3% (derived) | [BASF Report 2025, Innovation](https://report.basf.com/2025/en/combined-managements-report/fundamentals-of-the-group/strategy/innovation.html); `peer-basf-2025-at-a-glance.txt#L10-12` |
| 3M | FY2025 | USD 1,169 million ("research, development and related expenses") | USD 24,948 million | 4.7% (company-stated) | [10-K](https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/mmm-20251231.htm); `peer-3m-10k-2025.txt#L1361`, L996 |
| Saint-Gobain (Chryso, GCP, FOSROC) | R&D 2024; sales 2025 | about EUR 600 million [UNVERIFIED: press-kit search snippet only; saint-gobain.com returned 403] | EUR 46.5 billion | about 1.3% (derived, mixed years) | `peer-saint-gobain-fy2025-results-amf.txt#L103` |

Notes on the table:

- **Master Builders Solutions** is no longer part of BASF. BASF sold its construction-chemicals division, which became MBCC Group; Sika closed its acquisition of MBCC on 2 May 2023 ([Baker McKenzie, May 2023](https://www.bakermckenzie.com/en/newsroom/2023/05/sika-successfully-completes-acquisition-of-mbcc-group): "MBCC, with headquarter in Mannheim, Germany, is the former construction chemicals division of BASF"). BASF's R&D is therefore not a construction-chemicals benchmark.
- **Chryso** has been part of Saint-Gobain since 29 Sep 2021 (third-party coverage of the company release). Saint-Gobain also bought **FOSROC**, whose markets include India: "FOSROC in India and the Middle East" (`peer-saint-gobain-fy2025-results-amf.txt#L109`). Inference (derived): FOSROC competes with Dr. Fixit in Indian waterproofing and construction chemicals, and now sits inside a group that spends far more on R&D.
- **R&D headcount**, as stated by each company:

  | Company | R&D staff | Source |
  |---|---|---|
  | Henkel | about 2,800 | `peer-henkel-annual-report-2025.txt#L6317` |
  | Sika | 1,841 | `peer-sika-annual-report-2025.txt#L173-178` |
  | Arkema | 1,800+ | L243 |
  | BASF | about 9,000 | BASF Innovation page |
  | Asian Paints | 250+ scientists | `peer-asianpaints-innovation-fy26.txt#L60` |
  | Berger | 97 | L1779 |

- **H.B. Fuller R&D growth.** R&D rose from USD 49.6 million in FY2024 to USD 62.2 million in FY2025, up 25% (derived).

### 7.3 Public evidence of molecular-scale computation or materials informatics

Method: company annual reports were grepped for "computational", "simulation", "molecular", "machine learning" and "artificial intelligence". OpenAlex was then searched by raw affiliation plus title or abstract terms (DFT, molecular dynamics, quantum chemical, molecular modelling, machine learning), from 2018. The direct OpenAlex API was rate-limited from this machine, so queries ran through WebFetch. Results are title-level; full texts were not read. Vendor and trade-press claims are labelled as such.

| Company | What the company itself says | Third-party or vendor evidence | Papers (OpenAlex, title level) | Type of computation |
|---|---|---|---|---|
| Henkel | "We use AI in Adhesive Technologies, for example, in our global research labs to calculate the chemical and physical properties of new formulas", and "AI-supported simulation and modeling approaches to develop virtual adhesives and digital twins" (`peer-henkel-annual-report-2025.txt#L4277-4290`). On its 15 Apr 2024 page, algorithm-proposed formulations reached "an average success rate of 38 percent (vs. 8 percent in manually designed experiments)" ([Henkel](https://www.henkel.com/our-businesses/adhesive-technologies/about-us/better-products-faster-1946628)). Loctite Solve, launched 15 Apr 2026, "generates digital twins of adhesive formulations" as CAE material cards ([press release](https://henkel.com/press-and-media/press-releases-and-kits/2026-04-15-henkel-launches-loctite-solve-to-enable-fast-flexible-and-ai-assisted-simulation-of-adhesive-performance-2148956)). | Vendor: "Albert Invent's AI technology partnership with Henkel" ([ASC, 17 Feb 2025, credited to Albert Invent](https://www.ascouncil.org/news/transforming-randd-processes-and-fast-tracked-product-development-using-ai)). LabVantage R&D platform collaboration, 2024 (search result, not opened). | "Molecular dynamics study of the mechanical properties of polydisperse pressure-sensitive adhesives" (2019, [doi](https://doi.org/10.1016/j.ijadhadh.2019.04.006)), Henkel Düsseldorf and Bridgewater. 11 hits in all, most unrelated. | ML on experimental data; one MD paper; no QM found |
| Arkema / Bostik | "the MixAI and PatentSearch tools are now available to all R&D staff, enabling them respectively to predict the properties of our adhesives" (`peer-arkema-urd-2025.txt#L1047-1050`). "Artificial intelligence is deployed in R&D to accelerate the design of innovative materials" (L3047-3050). The URD also lists AI-designed competitor materials as a risk (L2999-3001). | Bostik "Born2Bond AI Virtual Advisor" (28 Aug 2025) is a product-selection chatbot, not R&D (search snippet). | 8 hits, including "Development of Hückel Type Anions: From Molecular Modeling to Industrial Commercialization" (2020, battery electrolytes) and "An advanced resin reaction modeling using data-driven and digital twin techniques" (2022, Lacq). No Bostik-affiliated computational paper seen. | ML formulation prediction; process and reaction modelling; molecular modelling outside adhesives |
| Sika (incl. MBCC) | "Nuage, the global Sika digital laboratory, accelerates innovation and efficiency by delivering high-quality, reliable research data, real-time analysis" (`peer-sika-annual-report-2025.txt#L540-543`). The web page adds "advanced statistical methods and machine‑learning capabilities" ([Sika, undated](https://sika.com/en/innovation/sika-innovation-flash/sika-builds-on-digital-laboratories.html)). Sika invested in Giatec (AI concrete testing) in June 2025 (L524-529, L1257). | CB Insights lists Sika as an Uncountable customer (search snippet; whether Nuage runs on Uncountable is [UNVERIFIED]). A Sika "R&D Data Scientist" posting appears in search results (location and date not confirmed). | 5 hits: an AI-in-concrete editorial (Sika UK, 2025) and ML durability assessment (Sika Corp, 2025); one is a false match (sika deer). | ML and data platform; no MD or QM found |
| H.B. Fuller | 10-K mentions AI only as a risk factor: "Failure to create and/or acquire new products and generate new ideas, including with the effective use of artificial intelligence, could negatively impact our ability to grow" (`peer-hbfuller-10k-fy2025.txt#L1671-1672`). | FullVision (2019) is packaging-line data analytics, not R&D (search snippet). No vendor case study found. | 16 affiliated works since 2015; none computational. | None found |
| 3M | 10-K: no mention of "computational". | Guy Joly, VP R&D, quoted in [Chemical Processing, 8 Oct 2025](https://chemicalprocessing.com/55321532): "Certainly, computational chemistry plays a big role there … in terms of informing design"; applied to PFAS alternatives. 2022 TechConnect talk "Materials Informatics at 3M: The Intersection of Simulation, Machine Learning, Data Management, and Experimentation" ([title](https://techconnectworld.com/World2022/a.php?i=448)). "Ask 3M" AI assistant for bonding design, announced Dec 2025 (search snippet). | 4 hits on "3M Company" with DFT/MD/QM, including "PolyGraphPy: A unified Python framework for atomistic simulation and machine learning-driven polymer design" (2026, [doi](https://doi.org/10.1016/j.commatsci.2026.114985)). | Atomistic simulation plus ML; executive claim of computational chemistry |
| BASF | R&D page lists "digital tools" among Group Research focus areas ([BASF Report 2025](https://report.basf.com/2025/en/combined-managements-report/fundamentals-of-the-group/strategy/innovation.html)). Supercomputer page: "molecular simulations that explain how existing and potential new detergent ingredients work" ([basf.com](https://www.basf.com/global/en/who-we-are/innovation/our-RnD/Digitalization_in_R-D/supercomputer); search snippet). | Chemical Processing (8 Oct 2025): BASF researchers "are applying AI to various modeling methods like density functional theory" (catalysts). | 274 hits for DFT/MD/QM/ML since 2018, for example "Accurate energy barriers for catalytic reaction pathways: an automatic training protocol for machine learning force fields" (2023, [doi](https://doi.org/10.1038/s41524-023-01124-2)). | Full in-house computational chemistry, including barriers; not in construction chemicals (divested) |
| Saint-Gobain (Chryso) | No company R&D page could be opened (403). | Microsoft feature, 20 Oct 2026: AI agents searched "62,000 patents and 44,000 abstracts" to propose cement-additive ingredients; "Without using this technology, it would have taken our researchers a year to create the knowledge base. Using AI, it took us a couple of hours." ([Microsoft](https://news.microsoft.com/source/emea/features/a-concrete-vision-saint-gobain-and-microsoft-discovery-build-for-the-future)). This is vendor content quoting the company; no molecular simulation is mentioned. | 44 hits, mostly glass, inorganic and ML engineering topics; none on admixtures, sealants or adhesives in the first 15. | Literature-mining AI; atomistic work on glass and inorganics; none found for construction chemicals |
| Asian Paints | "The R&T function comprises employees with expertise spanning polymer science, formulation chemistry, surface physics, instrumentation and data modelling" (`peer-asianpaints-innovation-fy26.txt#L186-187`). MOUs with CSIR-CBRI Roorkee and CSIR-CECRI Karaikudi "to collaborate on developing innovative products and testing methods" (`peer-asianpaints-boards-report-fy26.txt#L1727-1739`). A FY2024-25 report theme "Artificial Intelligence & Machine Learning for Coating Design" was seen only as a search snippet [UNVERIFIED]. | None found | 61 affiliated works since 2015; none of the 50 titles read indicates DFT, MD, QM or ML. | "Data modelling", scope undefined |
| Berger Paints India | AI, ML and LLMs on the "cloud-based data platform ... to enhance data management, automate reporting" (`peer-berger-annual-report-fy26.txt#L553-558`). This is enterprise AI, not R&D. | None found | 2 hits: a 2023 QM/MM-MD paper from **Berger Paints Bangladesh** (a separate company) and a 2026 review with a "Berger Paints India" affiliation on ammonia electrosynthesis materials. | None in formulation R&D |
| Astral | "No imported technology deployed during FY2025-26" (`peer-astral-annual-report-fy26.txt#L3386`); R&D of INR 1.66 crore. | None found | None | None |

**Job postings.** No computational-chemist or molecular-modelling posting was found at Henkel, Sika, H.B. Fuller, Asian Paints, Berger or Astral. The posting found was a Sika "R&D Data Scientist" role (ML, AI-driven modelling), with location and date unconfirmed. In Bengaluru, computational-chemist postings exist at Applied Materials, ExxonMobil, Unilever, Shell and Eli Lilly (search results, 2025-2026). That suggests a local talent market in multinational R&D centres, not at Indian adhesive or paint companies (derived).

### 7.4 Indian specialty-chemical companies and partners

| Company or institution | Public evidence of computational chemistry | Source | Status |
|---|---|---|---|
| Tata Chemicals Innovation Centre, Pune | "the use of machine learning and computational biology", and "external collaboration using simulation" (Jan 2022) | [tata.com](https://tata.com/newsroom/business/tata-chemicals-research-development-centre) | Company says; biology-oriented |
| Reliance Industries | Mumbai R&D centre focus areas include "modelling, simulation, material science" | [ril.com R&D](https://www.ril.com/about/research-development) | Search snippet; page not opened |
| SRF, Aarti Industries, Navin Fluorine, Deepak Nitrite | Nothing found on computational chemistry or molecular modelling | One web search each; annual reports not grepped | Not found |
| Syngene, Jubilant Biosys, Aragen (Indian CROs) | Drug-discovery computational chemistry (CADD, docking, library design); no materials or adhesives offering found | [Syngene](https://www.syngeneintl.com/solutions/discovery-chemistry/computational-chemistry) | Vendor marketing |
| Aganitha AI | "We build computational solutions for faster and more accurate prediction of reaction yields, selectivity, and conversion"; "DFT acceleration" | [aganitha.ai](https://aganitha.ai/services/computational-chemistry) | Vendor marketing; pharma-focused; Indian presence [UNVERIFIED] |
| CSIR-NCL, IISc, IIT computational groups | NCL offers sponsored research and consultancy to industry ([NCL business models](https://www.ncl.res.in/PartnershipWithIndustry/BusinessModels)). No named computational project with an Indian paint, adhesive or specialty-chemical company was found. | Web search | Not found |
| Polymerize (Singapore) | Says it has "marquee customers across three markets, Japan, Singapore and India" in adhesives, paints and coatings; customers not named | [Entrepreneur India](https://www.entrepreneur.com/en-in/news-and-trends/polymerize-raises-42-million-in-series-a-funding-round/428230) (search snippet) | Vendor claim [UNVERIFIED] |

Inference (derived): in India, molecular-scale computation for chemicals is visible mainly in pharma CROs, multinational R&D centres and a few conglomerates. No Indian adhesive, paint or construction-chemical company in this sample shows it publicly. Pidilite is therefore not behind its Indian peers on this front, and none of them sets a reference point.

### 7.5 Opportunity signals for DeepRealm (from the peer benchmark)

1. **Budget headroom is modest but real (derived).** Pidilite's R&D intensity is about one quarter of Henkel Adhesive Technologies' (0.87% vs about 3.4%). Matching even H.B. Fuller's 1.8% would mean roughly INR 125 crore more a year on FY26 standalone revenue (derived: 1.8% × 13,487.59 minus 117.41). Treat this as a talking point about the scale of global peers' spending, not as a forecast.
2. **The "catch-up" frame fits data-driven formulation AI.** Henkel, Arkema, Sika and 3M all describe ML on formulation data. Pidilite's own R&D data pain points (section 5, the Khullar panel) are the prerequisite for that. DeepRealm should not compete with Uncountable, Albert Invent or Citrine here. It can offer computed molecular descriptors as model inputs.
3. **The "ahead of peers" frame fits first-principles reaction chemistry, with a caveat.** No peer publicly shows QM barrier or kinetics work on cure, degradation, formaldehyde or isocyanate side-reactions, or silane condensation. This is where DeepRealm's capability is distinct. The caveat is that peers may do this privately, and a buyer may read "nobody does it" as "unproven".
4. **Proof points the CRO can relate to are company claims, not audited ROI.** Henkel: 38% vs 8% experiment success rate, and 30% faster development of a thermal gap filler. Saint-Gobain: a knowledge base built "in a couple of hours" instead of a year. 3M (trade press): ML collects rheology data 2-4x faster. None is a molecular-QM case. DeepRealm should present its own benchmark on a Pidilite-relevant reaction rather than borrow these.
5. **Competitive pressure in Dr. Fixit's market (derived).** Saint-Gobain (FOSROC, Chryso) and Sika (MBCC) bring global R&D budgets and AI programmes into Indian construction chemicals. Molecular-level work on admixtures and waterproofing chemistry (silane and siloxane penetrants, PU and acrylic membranes) may matter more as these competitors integrate.
6. **Where it probably does not matter:** R&D intensity gaps in consumer and craft lines, and the enterprise-AI programmes at Berger and Asian Paints. Those are sales and supply-chain tools.

### 7.6 Open questions to ask in the meeting (peer-related)

1. Does Pidilite benchmark itself on R&D intensity against Henkel, Sika or H.B. Fuller, or against Indian FMCG and paint peers? Which comparison does the board use?
2. Have Pidilite's JV or licensing partners (Jowat, ICA, Litokol, Grupo Puma, Kuraray) shared any simulation or AI-derived data with Pidilite?
3. Has Pidilite evaluated a formulation-informatics vendor such as Uncountable, Albert Invent, Polymerize or Citrine? If so, what stopped adoption?
4. When competitors such as FOSROC (Saint-Gobain) or Sika launch a waterproofing or admixture chemistry in India, how quickly can Pidilite work out the mechanism behind it?
5. Would the CRO value a first-principles result (for example, a ranking of formaldehyde scavengers by computed barrier) that no peer has published, or is a peer reference case a precondition?

### 7.7 Gaps

- **Saint-Gobain R&D spend.** The 2025 URD, integrated report, yearbook and R&D pages returned 403 or bot-protection HTML. An attempt to retry with browser-like headers was refused by the permission system and was not pursued. The EUR 600 million (2024) figure is a search snippet only [UNVERIFIED].
- **Asian Paints FY2024-25 "AI & ML for Coating Design" theme.** Seen in a search snippet; not opened.
- **OpenAlex.** The direct API hit the keyless daily limit; queries ran through WebFetch. Searches were title or abstract keyword matches on raw affiliation strings. Coverage of company-confidential work is inherently nil, and some affiliations will be missed. Full texts were not read.
- **Vendor customer lists.** The Uncountable–Sika link and Polymerize's Indian customers come from third-party snippets (CB Insights, Entrepreneur). Schrödinger, BIOVIA and Citrine customer pages were not found to name any of the ten peers.
- **Job postings.** LinkedIn and Indeed were not used (blocked in earlier streams). Postings found are a small search sample.
- **Indian specialty chemicals.** The annual reports of SRF, Aarti, Navin Fluorine, Deepak Nitrite and Tata Chemicals were not downloaded or grepped; one web search each.
- **Comparability.** Indian Companies Act R&D disclosure, IFRS R&D expense and 3M's "R&D and related" are defined differently. Segment R&D for Henkel and Arkema is derived from rounded percentage splits.
- **Pidilite's own peer view.** No Pidilite document comparing its R&D intensity to peers was found.

### 7.8 Sources (section 7)

Local, downloaded 2026-12-03 (pdf in `sources/pdf/`, text in `sources/text/`):

- `peer-asianpaints-boards-report-fy26` ([source](https://static.asianpaints.com/content/dam/annual-report-2526/pdf/Boards-report.pdf)): L20, L1727-1739, L1774-1780
- `peer-asianpaints-innovation-fy26` ([source](https://www.asianpaints.com/content/dam/asianpaints/website/secondary-navigation/investors/annual-reports/2025-2026/Innovation-and-Manufacturing-Excellence.pdf)): L42-64, L186-190
- `peer-berger-annual-report-fy26` ([source](https://berger-dev-s3-bucket.s3.ap-south-1.amazonaws.com/s3fs-public/2026-07/Berger%20Paints%20Int.%20Annual%20Report%202025-26%20WEB%20FINAL240726_1.pdf)): L553-558, L1778-1779, L5047, L5066, L7194-7202
- `peer-astral-annual-report-fy26` ([source](https://www.astralltd.com/wp-content/uploads/2026/07/Astral-AR26_31.07.26.pdf)): L3360-3400, L8175
- `peer-astral-brsr-fy26` ([source](https://nsearchives.nseindia.com/corporate/ASTRAL_31072026185455_BRSR.pdf)): L782-786
- `peer-henkel-annual-report-2025` ([source](https://www.henkel.com/resource/blob/2131544/eae43b38b5da9c89268a532af1dfbe4f/data/2025-annual-report.pdf)): L645-656, L4277-4290, L4626, L5205, L6281-6336
- `peer-henkel-ag-financial-statements-2025` ([source](https://www.henkel.com/resource/blob/2129456/17a961f5d4ae0eb7b47caa6f72823ac3/data/financial-statements-henkel-ag-co-kgaa-2025.pdf)): L99. This is the parent company only, not used for ratios.
- `peer-sika-annual-report-2025` ([source](https://www.sika.com/dam/dms/corporate/media/glo-ar-25-annual-report.pdf)): L169-178, L423, L524-543, L1257, L3363, L9997-10000
- `peer-arkema-urd-2025` ([source](https://www.arkema.com/files/live/sites/shared_arkema/files/downloads/investorrelations/en/finance/ARKEMA_URD_2025_UK_MEL.pdf)): L236-275, L1039-1062, L2999-3001, L3046-3050, L17451
- `peer-arkema-fy2025-results-amf` ([source](https://echanges.dila.gouv.fr/OPENDATA/AMF/BWR/2026/02/FCBWR166697_20260226.pdf)): L60, L678
- `peer-basf-2025-at-a-glance` ([source](https://report.basf.com/2025/en/_assets/downloads/2025-at-a-glance-basf-ar25.pdf)): L10-12, L128-133
- `peer-basf-group-ar25` ([source](https://report.basf.com/2025/en/_assets/downloads/basf-group-basf-ar25.pdf)): L88-102 (segment R&D)
- `peer-saint-gobain-fy2025-results-amf` ([source](https://echanges.dila.gouv.fr/OPENDATA/AMF/ECO/2026/02/FCECO081081_20260226.pdf)): L18, L65, L103, L109
- `peer-3m-10k-2025` (from [SEC EDGAR](https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/mmm-20251231.htm), filed 2026-02-03): L996, L1361
- `peer-hbfuller-10k-fy2025` (from [SEC EDGAR](https://www.sec.gov/Archives/edgar/data/39368/000143774926001767/ful20251130_10k.htm), filed 2026-01-22): L1671-1672, L6320, L7302

Web pages and APIs (retrieved 2026-12-03):

- https://report.basf.com/2025/en/combined-managements-report/fundamentals-of-the-group/strategy/innovation.html
- https://www.henkel.com/our-businesses/adhesive-technologies/about-us/better-products-faster-1946628 (15 Apr 2024)
- https://henkel.com/press-and-media/press-releases-and-kits/2026-04-15-henkel-launches-loctite-solve-to-enable-fast-flexible-and-ai-assisted-simulation-of-adhesive-performance-2148956 (15 Apr 2026)
- https://www.ascouncil.org/news/transforming-randd-processes-and-fast-tracked-product-development-using-ai (17 Feb 2025, vendor-authored)
- https://chemicalprocessing.com/55321532 (8 Oct 2025)
- https://sika.com/en/innovation/sika-innovation-flash/sika-builds-on-digital-laboratories.html (undated)
- https://news.microsoft.com/source/emea/features/a-concrete-vision-saint-gobain-and-microsoft-discovery-build-for-the-future (20 Oct 2026)
- https://www.bakermckenzie.com/en/newsroom/2023/05/sika-successfully-completes-acquisition-of-mbcc-group (May 2023)
- https://www.chryso.com/saint-gobain-completes-its-acquisition-of-chryso (29 Sep 2021; search snippet)
- https://tata.com/newsroom/business/tata-chemicals-research-development-centre (Jan 2022)
- https://aganitha.ai/services/computational-chemistry
- https://www.syngeneintl.com/solutions/discovery-chemistry/computational-chemistry (search snippet)
- https://techconnectworld.com/World2022/a.php?i=448 (title only)
- https://www.cbinsights.com/company/uncountable/customers (search snippet)
- OpenAlex via WebFetch:
  - `works?filter=raw_affiliation_strings.search:Henkel,title_and_abstract.search:(DFT|MD|QM|ML terms)`: 11
  - Sika: 5
  - `"H.B. Fuller"`, all works since 2015: 16
  - `(Arkema OR Bostik)`: 8
  - `"Asian Paints"`, all works since 2015: 61
  - `("Asian Paints" OR "Berger Paints" OR "Astral Poly" OR Resinova OR Pidilite)` with terms: 2
  - `"3M Company"`: 4
  - `"Saint-Gobain"`: 44
  - `BASF`: 274
- Blocked or not opened: saint-gobain.com (403); businesswire.com Arkema release (403); OpenAlex direct API (rate limit).
