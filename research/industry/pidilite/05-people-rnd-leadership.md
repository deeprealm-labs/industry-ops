# Pidilite R&D Leadership: Anubhav Saxena and the People Around Him

As of 2026-12-03. Stream: PEOPLE. Covers who leads R&D at Pidilite Industries Ltd (NSE: PIDILITIND), their technical background, what they have published and patented, what they say publicly about R&D, and which business leaders they work with. The aim is to prepare for a "listen first" introductory meeting. This dossier is not a pitch.

Companion data:

- `research/industry/pidilite/data/people.csv`: 34 people, one row each.
- `research/industry/pidilite/data/people-anubhav-saxena-publications.csv`: 62 bibliographic records, each with a same-person confidence and the reason for it.
- `research/industry/pidilite/data/people-anubhav-saxena-patents.csv`: 55 Google Patents records, each with a confidence rating.
- Raw API pulls: `research/industry/pidilite/sources/api/people-*.json` (OpenAlex, ORCID and Google Patents, fetched 2026-12-02/03).
- Pidilite leadership page text: `research/industry/pidilite/sources/text/people-pidilite-leadership-page-2026-12-02.txt`.
- Q3 FY26 earnings call transcript: `research/industry/pidilite/sources/text/people-q3-fy26-earnings-call-transcript.txt`.

Abbreviation: "AR26" means `research/industry/pidilite/sources/text/ar-2025-26-full.txt` (the FY2025-26 Annual Report). "LP" means the Pidilite leadership page, https://www.pidilite.com/about/leadership-team (fetched 2026-12-02).

## Key takeaways

- **Anubhav Saxena is a career silicone and organosilicon polymer chemist.** He moved into R&D management later. Before joining Pidilite he spent 14 years in corporate R&D at GE and Momentive. His ORCID record (self-curated) lists:
  - PhD in Chemistry, IIT Delhi (1998-2002), thesis on polysilanes
  - MTech, IIT Delhi
  - MSc, IIT Roorkee
  - Researcher, Nara Institute of Science and Technology, Japan (2002-04)
  - GE India Technology Centre (2004-12)
  - Momentive: Technology Manager (2012-14), then Global Technology Director, Corporate R&D (2014-)
  - Pidilite Chief R&D Officer and President R&D from 2018-09-12
- **He is a senior management officer, not a board member.** AR26 lists him as "Chief Research & Development Officer" among Senior Management Personnel (AR26 L12437). The BRSR section defines KMP as "the Managing Director, Joint Managing Director, Executive Director-Finance & CFO, and Company Secretary" (AR26 L4332). The broader Ind AS 24 related-party KMP list (AR26 L10431-10465) adds the directors. He is in neither list.
- **His record is confidently attributable and substantial.** About 44 bibliographic records are high-confidence matches, of which 42 are peer-reviewed articles, reviews or book chapters. There are about 45 distinct patent families (derived), almost all from his Momentive years.
- **His own early research was molecular-level physical organic and polymer chemistry.** Examples: weak non-covalent Si···F–C interactions, Si–H end groups, hydrosilylation reactivity, and LSR cure kinetics. This is the language of a DeepRealm conversation.
- **His Pidilite-era output is mostly formulation and composite work.** Examples: epoxy fillers with IIT Kharagpur, a natural-rubber electronics review, and an HPLC method. Google Patents (inventor query, 2026-12-02) shows one Pidilite patent filing naming him as inventor: a spreadable hybrid woodworking adhesive, priority 2024-06-11.
- **His stated R&D philosophy is pragmatic and conversion-focused.** He wants R&D effort converted into business consequence. He wants to be close to users, he cares about speed of pilots and he splits the portfolio into three shares (incremental/cost-saving, near-future products, longer-horizon platforms; IndiSight's description, not his term "three horizons"). On AI he is cautious: he sees immediate value in productivity, search and data analysis, but says AI-led discovery needs internal maturity in data quality, readiness and workflow (IndiSight, 2026-06-10). This frames how a computational-chemistry service should be introduced.
- **The R&D organisation visible in public sources is thin on named people.** One "Group Head – R&D FV" was announced in Nov 2026 (Dr. Sandip Rajput). A handful of publishing scientists appear in the literature, and a Singapore innovation-centre head is named only on a 2016-era page. Academic collaboration is visible with IIT Kharagpur and ICT Mumbai.
- **The business leadership above R&D is commercially oriented.** It is led by MD Sudhanshu Vats (from 2025-04-10; ex-HUL/Viacom18/EPL) and JMD Kavinder Singh, with the promoter family (M B Parekh, A N Parekh) in executive roles. On the Q3 FY26 call, Vats described a "reasonably strong" pioneering funnel but declined to elaborate. Who Saxena formally reports to is not public.

## 1. Anubhav Saxena: profile

### 1.1 Identity and disambiguation

"Anubhav Saxena" is a common name. The OpenAlex raw-name search returns 124 works under that name, and Google Patents returns at least one unrelated inventor. The Pidilite R&D head is pinned down by these anchors:

| Anchor | Evidence | Source |
|---|---|---|
| Pidilite role | AR26 senior management: "8 Shri Anubhav Saxena Chief Research & Development Officer". ESOP list: "12. Shri Anubhav Saxena Chief R&D Officer 2,040" options granted in FY26. | AR26 L12437, L4080 |
| Pidilite role, FY25 | "9 Shri Anubhav Saxena Chief Research & Development Officer"; FY25 ESOP grant "Chief R&D Officer • R&D 950" | `ar-2024-25-full.txt` L8168, L2716 |
| Company bio | "Anubhav Saxena is the President of Pidilite's Research & Development division. He joined Pidilite in 2018, bringing with him 20 years of diverse research experience." | LP; local copy L1119 |
| ORCID | 0000-0002-3113-4197. Employment: "Pidilite Industries – Chief R&D Officer, President, R&D, start 2018-09-12". Education and pre-Pidilite employment entries created 2017-12-26; the Pidilite employment entry was added 2026-01-18; record history last modified 2026-11-03 (from the saved JSON timestamps). | https://orcid.org/0000-0002-3113-4197 ; `sources/api/people-orcid-0000-0002-3113-4197.json` |
| OpenAlex author | A5015378885, "Anubhav Saxena": 60 works on the author record (the works endpoint returned 59), 1,100 citations, h-index 20 (OpenAlex's computed values, which include the contaminating records). Affiliations: IIT Delhi, NAIST, JST, GE India, Momentive. The profile is contaminated with about 15 physics abstracts from another person (see 1.4). | https://api.openalex.org/authors/A5015378885 |

People with the same name who are **not** him (excluded):

- A Sydney/George Institute stroke researcher (2015-2018 *Stroke* papers).
- A Manipal University Jaipur computer-science author (2025-26).
- An HCL America inventor (US20120323639A1, business-process maturity).
- Various antenna and medical authors with "Anubhav" and "Saxena" in separate names.

### 1.2 Education

| Degree | Institution | Dates | Source |
|---|---|---|---|
| Ph.D., Chemistry | IIT Delhi, Department of Chemistry | 1998-12 to 2002-09 | ORCID |
| Thesis | "Synthesis, reactivity and microstructure of polysilanes bearing carbosilyl side chain substituents" (2002) | issued 2002 | https://ir.iitd.ac.in/items/0fd894c1-af8a-42d0-90bf-3ecfc107988a/full |
| PhD supervisor | Not in the repository metadata (shows "XXX"). His PhD-era papers (J. Organomet. Chem. 2001, 2002) are co-authored with Ravi Shankar (first author) and A. S. Brar (last author), both IIT Delhi Chemistry. Supervisor is likely one or both: **[UNVERIFIED]**. | inference from OpenAlex co-authorship |
| M.Tech., Chemistry | IIT Delhi | 1997-07 to 1998-12 | ORCID |
| M.Sc., Chemistry | IIT Roorkee | 1995-07 to 1997-06 | ORCID |

IndiSight's profile (2026-06-10) adds that he grew up in Meerut and studied in Bareilly "in a Hindi-medium government school environment". It also says a project at Ranbaxy shifted him towards research. These are third-party reported details.

### 1.3 Career history

| Period | Employer / role | Source |
|---|---|---|
| 2002-10 to 2004-09 | Researcher, Materials Science, Nara Institute of Science and Technology (NAIST), Japan. Papers also carry CREST-JST affiliation (Michiya Fujiki group, helical polysilanes). | ORCID; OpenAlex works |
| 2004-10 to 2012-07 | Scientist/Manager, Chemistry & Catalysis, GE India Technology Centre, Bangalore. The company bio says "GE Welch Technology Centre, Bangalore in 2004 … until 2012". Papers from 2007-2011 carry "Momentive Performance Materials Programs, GE India Technology Centre". | ORCID; LP L1122 |
| 2012-08 to 2014-09 | Technology Manager, R&D, Momentive Performance Materials (India) | ORCID |
| 2014-10 to 2018 (ORCID gives no end date; 2018 inferred from Pidilite start) | Global Technology Director, Corporate R&D (CRD), Momentive. Company bio: "shaped the CRD vision, strategy and metric strategies … developed an ecosystem to enable efficient ideation, experimentation, and implementation of new concepts". | ORCID; LP L1121 |
| 2018-09-12 to present | Chief R&D Officer / President R&D, Pidilite Industries, Mumbai. A MarketScreener start date of 2018-09-01 was claimed in an earlier draft: **[UNVERIFIED]**. The page returned HTTP 403 on re-check (2026-12-02), and a search snippet of it shows the Pidilite position with blank start and end dates. | ORCID; AR26 L12437 |

No Pidilite press release announcing the 2018 appointment was found. See Gaps.

### 1.4 Publications

Method: OpenAlex author A5015378885 (59 works), plus a raw-name search, plus a Pidilite-affiliation search, cross-checked against ORCID (34 works). Each record gets a confidence rating in `data/people-anubhav-saxena-publications.csv`.

| Bucket | Count | Notes |
|---|---|---|
| High-confidence records | 44 | Matching affiliation (IIT Delhi, NAIST/JST, GE India, Momentive, Pidilite) and/or listed on ORCID |
| of which peer-reviewed articles, reviews and book chapters | 42 | Venues include *Macromolecules* (6), *Chem. Mater.* (2), *Chem. Commun.* (3), *J. Polym. Sci. A* (3), *J. Appl. Polym. Sci.* (5), *ACS Omega* (2), *Polym. Eng. Sci.* (3), *Small* (1) |
| Medium | 2 | ADIPEC 2025 demulsifier paper (affiliation "Ex-Momentive"); *Synthetic Metals* 2003 (DMSRDE Kanpur, polysilane films) |
| Low | 1 | 2000 *J. Chem. Sci.* conference-abstract compilation (100 authors) |
| Excluded | 15 | APS March Meeting abstracts on martensite and domain walls with the Los Alamos theory group (Lookman, Bishop). Different field, no matching affiliation. Almost certainly a different "A. Saxena" merged by OpenAlex. |

The company bio claims "more than 40+ research articles, reviews, highlights, and book chapters" (LP L1123). That is consistent with the derived count of 42.

**Pidilite-era works (affiliation "R&D, Pidilite Industries Limited"):**

| Year | Title (short) | Venue | Position | Collaborators | Source |
|---|---|---|---|---|---|
| 2026 | Glass flakes as lamellar reinforcements for bisphenol-A epoxy composites | Polym. Eng. Sci. | middle | IIT Kharagpur Materials Science Centre (Susanta Banerjee); Pidilite: N. R. Kundu, M. Digar | https://doi.org/10.1002/pen.70965 |
| 2026 | Effect of different inorganic fillers on bisphenol-A epoxy matrix | Polym. Eng. Sci. | middle | same | https://doi.org/10.1002/pen.70411 |
| 2026 | Effect of highly fibrillated HDPE fibers on bisphenol-A epoxy matrix | Polym. Eng. Sci. | middle | same | https://doi.org/10.1002/pen.70735 |
| 2025 | From trees to tech: natural rubber in next-gen flexible electronics (review) | Small | middle | IIT Kharagpur Rubber Technology Centre (T. Mondal, S. Chattopadhyay); A. Guchait (Pidilite) | https://doi.org/10.1002/smll.202506264 |
| 2024 | RP-HPLC-UV method for polyvinylpyrrolidone in adhesives | J. Anal. Chem. | last | Pidilite Analytical Laboratory (A. Gupta, K. S. Nautiyal) | https://doi.org/10.1134/s1061934824701417 |
| 2022 | Influence of nanofillers on adhesion properties of polymeric composites (review; 193 citations in OpenAlex) | ACS Omega | middle | IIT Kharagpur (Guchait, Chattopadhyay, Mondal) | https://doi.org/10.1021/acsomega.1c05448 |
| 2022 | Conjugated polymers in bioelectronics (chapter) | Elsevier | middle | IIT Kharagpur | https://doi.org/10.1016/b978-0-12-823442-6.00003-9 |

Two 2020 papers carry only his Momentive affiliation: silicone hydrogels (*J. Appl. Polym. Sci.*) and the PDMS–PTFE composite (*ACS Omega*). The 2025 ADIPEC paper on an organofunctional-silicone demulsifier booster lists him as "Ex-Momentive" (medium confidence; https://doi.org/10.2118/230175-ms).

**Pre-Pidilite themes, from high-confidence works only:**

- **Organosilicon synthesis and microstructure (2001-2011).** Carbosilane-substituted oligo- and polysilanes. ²⁹Si-NMR tacticity. Si–H end groups from Wurtz coupling. Narrow-dispersity Si–H-capped PDMS by anionic ROP. Microstructure of methylhydrosiloxane copolymers "and its impact on their reactivity" (*Macromolecules* 2011, first author).
- **Weak non-covalent interactions and helical polymers (2003-2008).** Examples: "Weak noncovalent Si···F–C interactions stabilized fluoroalkylated rod-like polysilanes" (2006, first author), and "Nonclassical forces: seemingly insignificant but a powerful tool to control macromolecular structures" (2008, last author). Also chemosensors for nitroaromatic explosives and fluoride ion.
- **Silicone elastomer networks and nanocomposites (2010-2018).** "Liquid silicone rubber vulcanizates: network structure–property relationship and cure kinetics" (2010). LDH, clay, CNT and POSS fillers in silicone rubber. Sol-gel silica networks in LSR. "Evidence of cooperativity among van der Waals interactions in segmented polysiloxane" (*Macromolecules* 2018, last author).
- **Silicone hydrogels and contact-lens macromers (2018-2020).** Hydrophilic siloxane macromers and TRIS-based silicone hydrogels.

### 1.5 Patents as inventor

Source: Google Patents query `inventor:"Anubhav Saxena"` via its JSON endpoint, fetched 2026-12-02. It returned 58 results, 55 of them unique publication numbers (saved at `sources/api/people-google-patents-inventor-anubhav-saxena.json`). Later automated queries to Google Patents were rate-limited (HTTP 503 / "Sorry" page).

| Assignee | Records | Confidence | Notes |
|---|---|---|---|
| Momentive Performance Materials (42 records naming Momentive, incl. 3 Chinese-name HK records; plus 3 Momentive-era US/CA records where Google Patents shows an individual as assignee: CA2829340C, US20150011669A1, US20140017188A1) | 45 | high | Priority 2007-2018 |
| Japan Science & Technology Agency | 7 | high | Priority 2003-2005: polysilane immobilisation, alignment, halogen-ion and nitro-compound sensing elements. Matches the NAIST/JST postdoc. |
| SABIC Innovative Plastics (US7888447B2, polycarbonate–polysiloxane copolymers, priority 2007-03-29) | 1 | medium | GE Plastics heritage, GE-era timing |
| Pidilite Industries Limited (WO2025257731A1) | 1 | high | See below |
| HCL America (US20120323639A1) | 1 | excluded | Different person |

About 45 distinct priority/title groups are high or medium confidence (derived). That matches the company's claim of "close to 45 global patents" (LP L1123). SiliconIndia's "more than 50 patents" likely counts family members (third party).

**Momentive-era patent themes.** These signal deep expertise in silicone structure–property and hydrolytic stability:

- Ionic silicones / silicone ionomers. Examples: US8772422B2, US9399123B2 (silicone adhesive compositions for wound care and drug delivery), EP2800775B1 (curable compositions of ionic silicones).
- Hydrophilic silicone monomers and hydrogels (contact lenses). Examples: US9255199B2, US9890234B2, US10795058B2, WO2013142058A1 (amido-containing organosilicon).
- "Siloxane monomers containing hydrolysis resistance carbosiloxane linkage" (US8772367B2, EP2688892B1, priority 2011-03-21).
- Polyorganosiloxane demulsifiers, including a "Biodegradable polyorganosiloxane demulsifier" (US8030363B2, EP2723817B1).
- Thermal interface and thermally conducting silicone compositions (EP3688083B1, US10968351B2, priority 2017-2018).
- "Dirt pick-up resistant silicone coating composition" (EP3394188B1). Curable silicone composition (US10385210B2).
- Personal-care silicone networks and organosiloxane nano-latex (EP3426717B1, US9744119B2).

**Pidilite filing:** WO2025257731A1, "Spreadable hybrid woodworking adhesive composition". Applicant Pidilite Industries Limited. Priority from Indian application 202421045130 filed 2024-06-11. PCT filed 2025-06-10, published 2025-12-18. Google Patents lists Anubhav Saxena as inventor (the search JSON shows only one inventor name per record, so co-inventors cannot be read from it). A third-party aggregator snippet also names "Pawar, Kishor Raghunath" as co-inventor, and the patents stream's `data/patents.csv` (row F23, citing "Google Patents; Lens") lists Saxena, Kishor Raghunath Pawar, Meenu Vijay and others. Co-inventors are **[UNVERIFIED on primary record]** in this dossier: the Google Patents HTML page returned HTTP 503 on re-check (2026-12-02). Source: https://patents.google.com/patent/WO2025257731A1/en (priority, filing and publication dates confirmed in `sources/api/people-google-patents-inventor-anubhav-saxena.json`).

### 1.6 Recognition and external roles

| Item | What is said | Who says it | Source |
|---|---|---|---|
| FRSC | "Fellow of the Royal Society of Chemistry, UK (FRSC)" | Company | LP L1124 |
| Advisory boards | "Advisory Boards of Chemical & Engineering News (CE&N), ACS Omega and The Academy Trust of The Indian Academy of Sciences Bangalore" | Company | LP L1124 |
| C&EN advisory board | Web search snippets show his name on C&EN advisory board mastheads (2021, 2023). One 2025 masthead reportedly still shows a Momentive affiliation. | Third party, snippet only | search results; not opened. **[UNVERIFIED]** |
| AMMES 2027, IIT Kharagpur | Advisory Committee (Industry): "Chief R&D / Technology Officer, Pidilite Industries Limited" | Conference site | https://ammes2027.iitkgp.ac.in/organisers (fetched 2026-12-02; event dates not shown) |

### 1.7 Public statements on R&D (his own words, as reported)

**IndiSight, "The Conversion Framework: Anubhav Saxena on Turning R&D Effort Into Business Consequence", 2026-06-10** (editorial profile with direct quotes): https://www.indisight.com/articles/the-conversion-framework-anubhav-saxena-on-turning-randd-effort-into-business-consequence

- R&D success is measured by "conversion": "How much of the work becomes usable knowledge." "How much becomes defensible value." "How much strengthens the firm's future position."
- Portfolio in three shares (IndiSight's wording; the article does not use "three horizons"): "incremental or cost-saving projects", "products for the near future", and "longer-horizon platform research taking years to create visible returns".
- On users: "We spend a lot of time with users … That connect is at all levels, social, emotional, practical."
- On a failed adhesive launch: "We were doing linear thinking … A to B to C to D." He says the process now brings perspectives together early, giving faster pilot cycles.
- On culture: "Failures are there for learning, not to penalize … But at the same time, there has to be accountability." He describes a "My Passion Project" scheme in which scientists pursue ideas outside current businesses.
- On AI (paraphrased by IndiSight): immediate value in productivity, data analysis, search and technical acceleration. Advanced AI-led discovery needs stronger internal maturity in data quality, team readiness and workflow design.
- On IP: values strategic IP, grant rates and commercialisation over filing counts.
- On sustainability: "Sustainability is increasingly becoming a design constraint shaping competitiveness across categories." Priorities (paraphrased) are "reducing material use while preserving performance", recycled or reusable systems, renewable feedstocks and lifecycle thinking.
- On products: "Your product has to be idiot-proof. Our product will go to lakhs of customers."

**SiliconIndia, "Building future-ready R&D ecosystems in specialty chemicals"** (interview by Priyanka R; **date not shown on page**): https://www.siliconindia.com/viewpoint/ceo-insights/building-futureready-rd-ecosystems-in-specialty-chemicals-nwid-52048.html

- Suggested portfolio split: "20-30% futuristic, exploratory research", "40-50% new market-driven innovations", "30-40% renovation and cost-optimization initiatives".
- "Tools such as AI, data analytics, and simulation software are enhancing every stage of R&D"
- "predictive modeling and IoT-enabled sensors are now being used to optimize formulations"
- "Cross-disciplinary collaboration is at the heart of scientific innovation in specialty chemicals"
- Supports academia–startup–industry partnerships: "Frequent knowledge exchange, milestone-based research, and industry-aligned growth foster a more resilient" [ecosystem] (verbatim fragment, re-checked 2026-12-02).
- Sustainability: "hybrid green formulations", VOC reduction.
- Cites a fabric-glue redesign for Zardosi artisans said to sell about 10 million units per month (third-party reported figure).

### 1.8 Inferred research interests (from confidently attributed work only)

1. **Silicone and organosilicon chemistry.** Hydrosilylation, Si–H chemistry, siloxane microstructure, hydrolysis-resistant linkages, ionic silicones. This is his deepest expertise, with about 15 years of papers and patents.
2. **Polymer network formation and cure kinetics** in LSR, and structure–property relationships in filled elastomers.
3. **Weak non-covalent interactions** governing polymer conformation (Si···F–C, cooperative van der Waals). This is a molecular-modelling-friendly topic he has published on as first and last author.
4. **Filled composites and adhesion.** Nanofillers and adhesion, and epoxy fillers in his Pidilite-era academic collaborations.
5. **Analytical method development** for adhesive raw materials (PVP by HPLC).

Not evidenced in his record: no computational-chemistry papers were found. His interaction work was experimental (spectroscopy, NMR, CD). Whether he or Pidilite uses DFT or molecular modelling in-house is unknown.

### 1.9 Talks and interviews 2022-2026

Added 2026-12-03 by the gap-fill pass. The narrative and the quotes on each theme are in the Addendum at the end of this file. "Co" means a company or host-institution page. "3P" means trade press or an event listing. Rows marked [UNVERIFIED] were seen only in search-result summaries and could not be opened, or were seen only on LinkedIn, which this pass did not use.

| Date | Event / outlet | Format and topic | His title as listed | Quotes? | Source (as of 2026-12-03) |
|---|---|---|---|---|---|
| 2024-10 (abstract book dated 2024-10-11) | 4th S4P polymer symposium, Somaiya Vidyavihar University | On the Scientific Committee. Not a talk. | "Dr Anubhav Saxena, Pidilite, Mumbai" | No | `sources/text/ecosystem-somaiya-polymer-symposium-abstracts-2024.txt` L144 (Co) |
| 2025-03-01 | National Summit of Institutional Leaders, Doon University, Dehradun | Speaker in the session "Industry-Academia Collaboration" (4:45-6:00 pm). Other speakers were CIPET's DG and a RCAPS (Japan) director. | "president R&D, Pidilite Industries" | No | https://garhwalpost.in/doon-varsity-hosts-national-summit-on-institutional-leaders/ (3P, published 2025-03-03) |
| 2025-06-19 | NextGen Chemicals & Petrochemicals Summit 2025, The Leela, Mumbai (Indian Chemical News) | Panel "Industry-Academia Partnership: Imperative for Future Growth" with ICT Mumbai VC A. B. Pandit, Godrej Agrovet and others | "Chief - R&D Office, Pidilite Industries Ltd." | **Yes** (report published 2025-07-14) | Preview: https://www.indianchemicalnews.com/rd/nextgen-2025-session-on-industry-academia-partnership-imperative-for-future-growth-on-june-19-26486 (2025-06-14). Report: https://www.indianchemicalnews.com/rd/nextgen-summit-2025-academia-industry-synergy-is-the-missing-link-in-chemicals-innovation-26766 (3P) |
| On or before 2025-11-07 (derived from the earliest Wayback capture; see Addendum) | SiliconIndia, "CEO Insights": "Building future-ready R&D ecosystems in specialty chemicals" | Bylined viewpoint/interview covering portfolio split, sustainability, collaboration, digital R&D and design thinking | Chief R&D Officer (page) | **Yes** | https://www.siliconindia.com/viewpoint/ceo-insights/building-futureready-rd-ecosystems-in-specialty-chemicals-nwid-52048.html ; Wayback copy http://web.archive.org/web/20251107115440/https://www.siliconindia.com/viewpoint/ceo-insights/building-futureready-rd-ecosystems-in-specialty-chemicals-nwid-52048.html ; local text `sources/text/people-gapfill-siliconindia-saxena-wayback-20251107.txt` (3P) |
| About late March or early April 2026 (derived; see Addendum) | Mrs. Sarla Doshi Memorial Lecture Series, IIT Bombay | Lecture: "how innovation moves from concept to real-world impact", with design-thinking case studies. A YouTube recording is linked from the page. | "Chief R&D Officer at Pidilite Industries Limited" | Paraphrase only | https://acr.iitbombay.org/lecture-series-11/ (page datePublished 2026-04-28); local text `sources/text/people-gapfill-iitb-acr-lecture-series-2026-04.txt` L155-158 (Co) |
| 2026-06-10 | IndiSight profile, "The Conversion Framework" | Long-form profile with direct quotes (already in 1.7) | Chief R&D Officer | **Yes** | https://www.indisight.com/articles/the-conversion-framework-anubhav-saxena-on-turning-randd-effort-into-business-consequence (3P) |
| 2026-10-14 **[UNVERIFIED]** | Institute colloquium, IISER Kolkata: "Innovation Inflection Point: Unlocking the Next Leap in Indian R&D". It reportedly covered AI-driven research, sustainable innovation and academia-industry collaboration. A Pidilite-IISER Kolkata MoU was reportedly signed the next day. | Colloquium | Chief R&D Officer | Not seen | Search-result summaries of LinkedIn posts only (2026-12-03). Not found on the IISER Kolkata events page or in its newsletters, the latest indexed being Apr-Jul 2026. https://www.iiserkol.ac.in/web/events |
| 2026-10-27/28 | ChemPharma R&D Summit 2026, Courtyard by Marriott Mumbai International Airport (Indian Chemical News and Indian Pharma Post) | Panel "Bridging the Chasm: Enhancing Industry-Academia Co-development Partnerships". Listed focus areas include "Shared Risk-Reward IP Frameworks", "Agile Timeline Realignment" and "Translational Funding Mechanisms". | "Chief - R&D Office, Pidilite Industries" | Not found (preview only; no post-event report located) | https://www.indianchemicalnews.com/rd/lite/bridging-the-chasm-chempharma-rd-summit-2026-to-unveil-blueprint-for-robust-industry-academia-partnerships-32405 (3P, published 2026-10-25) |
| 2025 or 2026 **[UNVERIFIED date]** | TRIPS (Technology, Research, Innovation and Policy Summit) | Listed as a featured speaker. The search summary says the page text refers to "TRIPS 2025". | "Chief R&D Officer, Pidilite Industries Ltd." | No | https://www.trips2026.com/ (TLS error on fetch, 2026-12-03; search snippet only) |
| 2026-02-13/14 **[UNVERIFIED]** | "Conclave on IP, AI and Global Governance", Ahmedabad | Listed among speakers per one search summary. Not corroborated. | n/a | No | search summary only, 2026-12-03 |
| 2027-01-28 to 2027-01-30 (upcoming) | AMMES 2027, IIT Kharagpur Platinum Jubilee conference | Advisory Committee (Industry). Not a talk. | "Chief R&D / Technology Officer" | n/a | https://ammes2027.iitkgp.ac.in/organisers ; dates from https://ammes2027.iitkgp.ac.in/ (Co) |
| 2027-06-17 to 2027-06-19 (upcoming) | Surface & Coating Expo 2027 (6th edition, CII), Chennai Trade Centre: Adhesives & Sealants Summit | Listed speaker. No session title yet. Pidilite's Rajesh Chidambaram is also listed. | "Chief R&D Officer" | n/a | https://www.ciisce.in/SpeakerMem (fetched 2026-12-03; 3P/organiser) |

Context outside the 2022-2026 window:

- 2020-08-10: featured speaker in the ACS On Campus India "Off Campus" career-skills webinar ("an innovation specialist with 20 years of diverse research experience"). https://acsoncampus.acs.org/events/india_offcampus/
- 2015-11-19: Chemistry World profile "Ingenuity, relevance and execution", from his Momentive years. Only the headline and caption were retrievable. https://www.chemistryworld.com/research/ingenuity-relevance-and-execution/9167.article

Not found for 2022-2026, by targeted search on 2026-12-03: CHEMTECH, FICCI or India Chem talks; SPE India; ACS/RSC India events; ICT Mumbai talks; C&EN or ACS Omega editorials authored by him; podcasts.

## 2. R&D organisation and other technical people

### 2.1 What the company says about R&D (context only; spend is covered by other streams)

- Standalone R&D expenditure: ₹117.41 crore in FY26 (capital 7.23, recurring 110.18), against ₹104.90 crore in FY25 (AR26 L3907-3923).
- Technology absorption (AR26 L3888-3896, verbatim):
  - "R&D tracks market, technology and application trends regularly to develop new technology platforms, and upgrades core technologies for products like adhesives, sealants, tile and stone solutions, resins, pigments, dispersions, intermediates, coatings, waterproofing, construction chemicals, etc."
  - "The R&D team proactively seeks collaborations with domain experts and academic institutions to foster the development of advanced technological capabilities."
- Imported technology (AR26 L3902-3905): polyurethane sealant and adhesive technology received in 2023-24. The sealant part was absorbed in FY25 and the adhesive part in FY26.
- BRSR FY26 (`ar-2025-26-brsr.txt` L506-512): 6.9% of R&D investment (5.3% in FY25) went to environmental and social technologies. Listed activities: "Identifying, developing and replacing sustainable raw materials"; "Replacing hazardous solvent-based products with safer alternatives such as 100% solid products, hot melts and water-based products"; recyclable packaging; "products meeting CMR compliance standards". L593: "About 25% of the R&D product team members have received training in undertaking detailed LCA studies".
- Risk section (AR26 L2477-2488): "R&D has a robust plan to safeguard its IP in all the R&D centers … Patent filing frameworks have been established to secure key innovations."
- Subsidiary: Pidilite Innovation Centre Pte Ltd, Singapore, 100% owned (AR26 L4375, L17917).

### 2.2 Named R&D and technical people (public sources)

| Name | Role / evidence | Unit | Confidence | Source |
|---|---|---|---|---|
| Dr. Sandip Rajput | "Group Head – R&D FV" (FV not expanded; possibly Fevicol **[UNVERIFIED]**). MSc/PhD polymer chemistry; 6+ years Pidilite R&D; ex-Apotex, INEOS Styrolution. Reported 2026-11-09. | R&D, Mumbai | medium (single trade-news post) | https://veloxxmedia.com/dr-sandip-rajput-appointed-as-group-head-rd-fv-at-pidilite-industries/ |
| Mohanlal Digar | R&D scientist (title not public). Works: PVAc + wattle tannin wood adhesive (2020); PEI surface activator for cyanoacrylates on low-surface-energy substrates (2021); epoxy fillers (2026). | R&D, Mumbai | medium (role) | OpenAlex Pidilite-affiliation query; https://doi.org/10.1016/j.ijadhadh.2021.102840 |
| Pradeep T. Gadekar | R&D scientist. Works: "Study of scavengers for free formaldehyde reduction in phenolic resins used in polychloroprene based contact adhesives" (2022); PVAc and PU–VAc hybrid emulsions (2023); PVAc–VAE hybrids (2026). | R&D, Mumbai | medium | https://doi.org/10.1016/j.ijadhadh.2022.103122 ; https://doi.org/10.1080/01694243.2026.2742307 |
| Nihar Ranjan Kundu | R&D scientist; epoxy filler papers (2026) | R&D, Mumbai | medium | https://doi.org/10.1002/pen.70411 |
| Aparna Guchait | IIT Kharagpur (2022), then Pidilite R&D (2025 review) | R&D, Mumbai | medium | https://doi.org/10.1002/smll.202506264 |
| Anand Gupta, Kanchan S. Nautiyal | Analytical Laboratory, Kondivita (Andheri E) | Analytical | medium | https://doi.org/10.1134/s1061934824701417 |
| Vidula Ramdugwar, Hubert Fernandes | Co-authors on formaldehyde-scavenger paper (2022) | R&D, Mumbai | medium | same DOI as Gadekar |
| Praneeta Shetty | Co-author on cyanoacrylate paper (2021) | R&D, Mumbai | medium | https://doi.org/10.1016/j.ijadhadh.2021.102840 |
| Sadanand B. Sawant | Pidilite affiliation in 2023; dual ICT Mumbai and Pidilite affiliation in 2026 | R&D / ICT | medium | https://doi.org/10.1007/s13726-023-01208-2 ; https://doi.org/10.1080/01694243.2026.2742307 |
| Dr. Dien Pandiman | "Executive Director of The Pidilite Innovation Centre" (Singapore); "applied research and product innovations of surface coatings and construction chemicals"; "Fellow of the Royal Society of Chemistry (RSC) UK". Page footer © 2016. | PICPL Singapore | low (may be stale) | https://www.pidilite.com.sg/about-us/directors-message/ |
| Shree Nabar | "President – Research & Development (USA)" on an IndiaMART team page that still shows Bharat Puri as MD, so pre-2025. | R&D USA | low (stale, historical) | https://www.indiamart.com/pidiliteindustries/our-team.html |
| Atul Bhatia | "President – Special Project"; "aims to make Pidilite an R&D powerhouse" (same stale page). A MarketScreener listing of him as a former Chief Tech/R&D officer is **[UNVERIFIED]** (MarketScreener returned 403 on re-check). | historical | low | same |
| Anil Meghshyam Bendale | Inventor shown by Google Patents on four Pidilite PCT publications, all with priority 2024-06-11 and published 2025-12-18: WO2025257763A1 "Self cross-linking grouting composition", WO2025257744A1, WO2025257772A1 and WO2025257733A1 (silicone-modified alkyd polyaspartate dispersion). His title is not public. The PCT application number "IB2025055986" from an aggregator snippet is **[UNVERIFIED]**. | R&D (construction chemicals / dispersions) | medium (inventor name in Google Patents search JSON; full inventor lists not seen) | `sources/text/patents-google-xhr-assignee-pidilite-2026-12-02.json` (Google Patents assignee query, fetched 2026-12-02 by the patents stream); https://patents.google.com/patent/WO2025257763A1/en |

Other Pidilite PCT publications with June 2024 priority (assignee "Pidilite Industries Limited", published 2025-12-18, per the Google Patents assignee-query JSON above; earlier draft had these as PitchBook-snippet-only and **[UNVERIFIED]**, now confirmed in Google Patents):

- WO2025257744A1, "A one-component modified polyurea dispersion" (inventor shown: Anil Meghshyam Bendale)
- WO2025257772A1, "Vinyl-terminated polyaspartic-polyurea hybrid dispersion and its application in adhesives and coatings" (inventor shown: Anil Meghshyam Bendale)

Full co-inventor lists are not verified (Google Patents search JSON shows one inventor name per record).

TheOrg shows about 57 people in a "Research and Development team" (crowd-sourced; not an official headcount). https://theorg.com/org/pidilite/org-chart/anubhav-saxena

### 2.3 Academic collaboration network (from co-authorship)

| Institution | People | Topic | Evidence |
|---|---|---|---|
| IIT Kharagpur, Rubber Technology Centre | Titash Mondal, Santanu Chattopadhyay | Nanofillers and adhesion; natural rubber electronics. Mondal was also Saxena's Momentive-era co-author (2020). | DOIs in 1.4 |
| IIT Kharagpur, Materials Science Centre | Susanta Banerjee (and student Rakesh Samantaray) | Bisphenol-A epoxy fillers (3 papers, 2026) | https://doi.org/10.1002/pen.70965 |
| ICT Mumbai, Polymer & Surface Engineering | S. T. Mhaske, R. N. Jagtap, S. U. Mestry | PVAc, VAE and PU hybrid emulsions; cyanoacrylate activation; tannin-modified PVAc | DOIs in 2.2 |

This supports the requester's impression that Pidilite relies on partners for research. Collaborations visible in print are with Indian academic polymer and materials groups, at formulation and composite scale. No computational-chemistry collaborator was found.

### 2.4 R&D leadership roster

Added 2026-12-03 by the gap-fill pass. This is one roster of every named R&D or technical person found in Pidilite filings, papers, patents and press. "Latest dated source" is the most recent dated public evidence that ties the person to Pidilite. It does **not** confirm the person is still there today. Titles are given exactly as the source shows them; "title not public" means no source gives one. Inventor names come from `data/patents.csv` (Google Patents / Lens, pulled by the patents stream on 2026-12-02). Expansions are in brackets. "CC" means Construction Chemicals, from the AR wording "Group CEO - Construction Chemicals (CC)" (`rnd-ar-2018-19.txt` L2541).

**Current or recent (2024-2026 evidence)**

| Name | Title (as stated) | Area | Latest dated source | Confidence | Source |
|---|---|---|---|---|---|
| Dr Anubhav Saxena | Chief Research & Development Officer (Senior Management) | Group R&D | AR FY26, report dated 2026-05-07. Also listed as panelist, 2026-10-25. | high | `ar-2025-26-full.txt` L12437 |
| Dr Anil (Meghshyam) Bendale | "Sr. Vice President - R&D CC" (FY2018-19); "President R&D - CC" (FY2023-24) | Construction-chemicals R&D. His 2024 filings cover waterborne PU, polyurea and polyaspartic dispersions and a self-cross-linking tile grout. | PCT publications 2025-12-18 (F24-F27; filed 2025-06-10/11). AR FY24 ESOP list. He is **not** in the FY25 or FY26 ESOP grantee lists or the senior-management lists; that absence says nothing either way about his current status. | high (FY24 title); medium (that the AR's "Anil Bendale" and the patents' "Anil Meghshyam Bendale" are the same person: name match only) | `rnd-ar-2018-19.txt` L2560 ("Dr. Anil Bendale  Sr. Vice President - R&D CC  10,000"); `rnd-ar-2023-24.txt` L2408 ("Shri Anil Bendale  President R&D - CC  8,000"); `data/patents.csv` F24-F27 |
| Dr Sandip Rajput | "Group Head – R&D FV" | "water-based adhesives and formulation technologies", polymer chemistry, "industrial products". FV is not expanded anywhere; it plausibly means the Fevicol Division (the AR has a "Chief Business Officer - Fevicol Division") **[UNVERIFIED]**. | 2026-11-09 | medium (single trade-news post) | https://veloxxmedia.com/dr-sandip-rajput-appointed-as-group-head-rd-fv-at-pidilite-industries/ ; AR26 L12440 for the division name |
| Dr Alok Khullar | "Senior Technology Leader, Pidilite Industries" | Formulation R&D data and digitalisation (his own business unit is not stated) | Panel 2025-11-06; article 2025-12-12 | medium | https://www.indianchemicalnews.com/digitization/data-is-the-new-catalyst-in-formulation-rd-experts-28522 |
| Dr Mohanlal Digar | "an advisory position at Pidilite R&D, mentoring young talents and exploring new technologies while overseeing the protection of intellectual properties"; earlier "managed a comprehensive technology portfolio … facilitating technology transfers from international partners" | Adhesives (PVAc, cyanoacrylate, epoxy), IP, tech transfer. Over 32 years in polymer R&D; PhD Jadavpur; postdoc NCKU Taiwan; BIS adhesive sub-committee. | Bio c. 2024-10-11. Latest Pidilite-affiliated paper 2026 (Polym. Eng. Sci.). | high (company-affiliated papers plus symposium bio) | `sources/text/ecosystem-somaiya-polymer-symposium-abstracts-2024.txt` L1256-1281; https://doi.org/10.1002/pen.70965 |
| Kanchan Sunil Nautiyal | "Technology Leader - R&D"; "the first Technology Leader - Analytical Laboratory R&D" | Analytical laboratory | Sustainability Report FY26 (file dated 2026-09-30) | high (company document) | `sources/text/rnd-sr-2026-09-30.txt` L3686-3692 |
| Samadhan Dayaram Deore | title not public | Waterborne dispersions; co-inventor on all four Bendale filings | PCT publication 2025-12-18 | medium (inventor record) | `data/patents.csv` F24-F27 |
| Santanu (Kumudranjan) Roy | title not public | Emulsion polymers: sealant latex (F22), polyaspartic-polyurea hybrid (F25), fluoro-acrylic emulsion (F28). The two spellings are probably the same person **[UNVERIFIED]**. | F28 published 2026-02-26 (priority 2025-02-26) | medium | `data/patents.csv` F22, F25, F28 |
| Indrajit Chandrakant Bramhecha | title not public | Emulsion polymers; first-named inventor on the fluoro-acrylic emulsion | F28 published 2026-02-26 | medium | `data/patents.csv` F25, F28 |
| Kishor Raghunath Pawar, Meenu Vijay, Rupesh Sudhakar Bhavsar, Shrikant Pandit Raut | titles not public | Woodworking adhesive (hybrid, spreadable), co-inventors with Saxena | WO2025257731A1 published 2025-12-18 | medium (patents stream; co-inventors not re-verified on the primary page, see 1.5) | `data/patents.csv` F23 |
| Swapan Kumar Ghosh; Dinesh Vasudeo Salunke; Rituparna Kakati; Sandeep Vasant Magdum; Rajesh Balaji Manave | titles not public | Dispersions, grout, emulsions, sealant latex (co-inventors) | 2025-12-18 / 2026-02-26 publications | medium | `data/patents.csv` F22, F25, F26, F28 |
| Dr Pradeep T. Gadekar; Nihar Ranjan Kundu; Aparna Guchait; Anand Gupta; Sadanand B. Sawant | titles not public (see 2.2) | Emulsions and contact adhesives; epoxy composites; rubber/nanofillers; analytical; emulsions (dual ICT affiliation) | Papers 2024-2026 | medium | DOIs in 2.2; `sources/api/people-gapfill-openalex-pidilite-affiliated-2018plus-2026-12-03.json` |
| Rajesh Chidambaram | "Group Head – Technical Services (Industrial Products)" | Technical service for B2B industrial adhesives (applications, not R&D) | Speaker listing fetched 2026-12-03 for a June 2027 event | medium | https://www.ciisce.in/SpeakerMem |
| Mehul Parikh | "Advisor – Construction Chemicals Business" (business side, not R&D) | Says CC R&D teams "work continuously on indigenisation and value engineering" | 2026-06-23 | medium | https://www.epcworld.in/interview-mehul-parikh-advisor-construction-chemicals-business-pidilite-industries/ |
| Head of Pidilite Innovation Centre Pte Ltd, Singapore | **No current name found.** Dr Dien Pandiman, "Executive Director of The Pidilite Innovation Centre", appears only on a page with a © 2016 footer. ACRA-derived directories (UEN 200619063N; incorporated 2006-12-20; "Research and experimental development on chemicals"; 61 Science Park Road, The Galen) show 15 officers on record, with names behind a sign-in. | Singapore R&D subsidiary (paid INR 12.77 crore for services by the standalone company in FY26, per 03) | Registry record checked 2026-11-16 | low (name); high (entity facts) | https://www.pidilite.com.sg/about-us/directors-message/ ; https://recordowl.com/company/pidilite-innovation-centre-pte-ltd ; https://sgpgrid.com/company-details/pidilite-innovation-centre-pte-ltd |

**Former (useful for history and for warm references)**

| Name | Title (as stated) | Period | Source |
|---|---|---|---|
| Manivannan Ramanujachary | "R&D Head for polyurethane technology development focusing on making adhesives, coatings, and sealants" at Pidilite from 2018. Joined SABIC in 2023 as "Director, Chemistry Platforms". | 2018-2023 | `ecosystem-somaiya-polymer-symposium-abstracts-2024.txt` L1205-1225 |
| Atul Bhatia | "President-R & D" (FY2016-17, FY2017-18); "Chief R & D Officer" (FY2018-19, overlapping with Saxena as "President - R & D") | to FY2018-19 | `rnd-ar-2016-17.txt` L1950; `rnd-ar-2018-19.txt` L2548, L2557 |
| Shreerang (Shree) Nabar | "President-R & D (Subsidiary Company)" | FY2016-17 | `rnd-ar-2016-17.txt` L1952 |
| Ramnarayan Mohanty | "President - Technology" | FY2015-16 to FY2018-19 | `rnd-ar-2015-16.txt` L1963; `rnd-ar-2018-19.txt` L2540 |

**Reporting line.** No public source states whom the Chief R&D Officer reports to (see Addendum A.4).

## 3. Business leadership (who R&D works with)

### 3.1 Board and executive directors (AR26 L596-633; LP)

| Name | Role | Since | Background (short) |
|---|---|---|---|
| M B Parekh | Executive Chairman | Pidilite since 1972 | UDCT/ICT gold medallist; MS Chem Engg, Wisconsin; ex-Abbott |
| A N Parekh | Executive Vice Chairman | Pidilite since 1995 | Chem Engg, Wisconsin-Madison. LP: role encompasses "strategic decision-making, fostering innovation, nurturing key partnerships". Director of Pidilite Ventures Pvt Ltd. |
| A B Parekh | Non-Executive Vice Chairman | Board since 1985 | B.S. Chem Engg, MBA (USA) |
| Sudhanshu Vats | Managing Director | 2025-04-10 (AR26 L10434) | IIM-A, NIT Kurukshetra; HUL from 1991; MD&CEO EPL; MD & Group CEO Viacom18 |
| Kavinder Singh | Joint Managing Director | 2025-04-10 (AR26 L10435) | NIT Warangal; ITC, Asian Paints, earlier Pidilite (CSO; CEO Consumer Products), MD&CEO Mahindra Holidays |
| Sandeep Batra | ED-Finance & CFO | CFO from 2022-06 | CA/CS; ex-ICI India, Crompton |
| Swaminathan K | Director – Operations | Pidilite since 2010 | Chem Engg, Anna University; ex-Asian Paints |
| Bharat Puri | Non-Executive Non-Independent Director | MD until 2025-04-09 | Asian Paints, Cadbury, Mondelez |
| Dr. Vivek Raghavan | Independent Director | 2025-01-22 (AR26 L4160) | Co-founder Sarvam AI; ex-UIDAI. Member of the Risk Management Committee (AR26 L12516). |
| Dr. Naushad Forbes | Independent Director | 2026-01-21 (AR26 L10465) | Stanford PhD; Co-Chairman Forbes Marshall; Chairman, Centre for Technology, Innovation and Economic Research |
| Others | Independent Directors Rajeev Gupta, J S Deepak, Meena Ganesh, Sandeep Kataria, Rajeev Vasudeva, Murali Sivaraman | various | see AR26 |

### 3.2 Senior management (AR26 L12430-12459, FY26)

Peers of the Chief R&D Officer:

- Sandeep Batra (ED-Finance & CFO)
- Manisha Shetty (Company Secretary)
- Saswata Dhar (President-Legal, retired 2026-03-31); Ami Parikh appointed President-Legal
- Vishal Malhan (CBO Emerging India)
- Yogesh Anand (CBO International)
- Sanjay Bahadur (Chief Growth Officer, CC Businesses)
- Rahul Kumar Sinha (CBO Consumer Products)
- Anubhav Saxena (Chief R&D Officer)
- Pankaj Bhargava (Chief Procurement Officer)
- Surendra Gupta (CBO Pigments)
- Manish Dubey (CBO Fevicol Division)
- Vivek Sharma (Chief Information & Digital Officer)
- Sandeep Tanwani (CMO)

FY26 appointments:

- Durai Babu Sreenivasan, CBO Industrial Products (ex-Henkel Adhesive Technologies)
- Ashish Prasad, CHRO. The website now shows him as CBO Strategic Initiatives and Suresh Kumar C as CHRO.
- Rajesh Joshi, CBO New Businesses

FY26 resignations: Salil Dalal (CBO Construction Chemicals) and Rahul Leo Gama (CHRO).

Business owners most relevant to molecular-scale R&D questions:

- **Manish Dubey (Fevicol).** PVAc and wood adhesives; the 2024 hybrid woodworking adhesive filing.
- **Durai Babu Sreenivasan (Industrial Products).** B2B adhesives and sealants; ex-Henkel.
- **Sanjay Bahadur (Construction chemicals / Dr. Fixit).** Waterproofing and grouts.
- **Rahul Sinha (Consumer Products).** Fevikwik cyanoacrylates, M-Seal epoxy putty, Araldite.
- **Surendra Gupta (Pigments).**
- **Pankaj Bhargava (Procurement).** Raw-material substitution. The website says his priorities include "building procurement knowledge on materials and categories to discover new sources of value".

### 3.3 Public statements by business leaders on innovation, R&D and AI

- **Sudhanshu Vats, Q3 FY26 earnings call, 2026-02-04** (`sources/text/people-q3-fy26-earnings-call-transcript.txt` L499-518):
  - "even within pioneering, this is a subject I wouldn't like to get in too much detail, but I can tell you our funnel on pioneering is reasonably strong."
  - Examples he gave: FeviSeal sealants, UnoFin, Fevicol Shoefix (repairs "EVA shoes and all that"), Fevicryl Yudu kids range, Fevicol Nail-free Ultra.
  - On core adhesives (L983-985): "a lot more innovation, a bit more premiumization, a lot of projects and pilots are on. Unfortunately, I do not want to elaborate on this at this moment."
- **Vivek Sharma, CIDO** (ET Edge AI Summit 2026 bio): "passionate about emerging technologies" and works with startups and product companies "to pilot and scale innovations in areas like AI, automation, and advanced analytics." https://ai-summit.et-edge.com/?p=14265
- **AR26 people section** (L1648-1651): "IT-focused learning and AI-related capability building were prioritized to strengthen the organization's digital maturity."
- **Awards claimed** (AR26 L1061): "CII recognised Pidilite among India's top 20 innovative companies of 2025".

Reporting line: no public source states whether the Chief R&D Officer reports to the MD, the JMD or the Executive Vice Chairman. See open questions.

## Opportunity signals for DeepRealm

Where molecular-scale chemistry plausibly matters, grounded in the people evidence above:

1. **The decision-maker speaks the language.** Saxena's own papers are about Si–H reactivity, hydrosilylation, siloxane microstructure "and its impact on their reactivity", hydrolysis-resistant carbosiloxane linkages, cure kinetics, and weak Si···F–C and van der Waals interactions. A DFT or multireference demonstration on bond strengths, hydrolysis barriers or non-covalent interaction energies in a siloxane system would be immediately legible to him. This is a credibility opener, not a product.
2. **Hydrolytic stability and degradation pathways.** His patents on "hydrolysis resistance carbosiloxane linkage" and Pidilite's sealant portfolio both involve problems where barriers for hydrolysis, moisture cure and degradation can be computed. Facts: FeviSeal includes one-part moisture-curing silicone sealants (e.g. `sources/text/products-tds-feviseal-gp.txt`: "one-part acetic cure, moisture-curing, silicone sealant"); imported PU sealant and adhesive technology was absorbed in FY25 and FY26 (AR26 L3902-3905). The specific chemistries (alkoxysilane hydrolysis and condensation, isocyanate side reactions) are DeepRealm's inference, not company-stated R&D topics.
3. **Toxic-species formation.** Pidilite R&D has published on formaldehyde scavengers in phenolic resins for polychloroprene contact adhesives (Gadekar et al., 2022). BRSR also lists "products meeting CMR compliance standards" and solvent replacement. Scavenger–formaldehyde reaction barriers and rate constants, and free-monomer or residual-isocyanate chemistry, are direct fits for first-principles kinetics.
4. **Raw-material substitution.** BRSR priority 1 is "Identifying, developing and replacing sustainable raw materials". Saxena's sustainability framing includes "renewable feedstocks" (tannin-modified PVAc is already in their literature). Computed reactivity of bio-based substitutes, such as tannins, lignin phenolics and bio-polyols, against incumbents fits here.
5. **Cure and crosslinking chemistry in active filings.** Hybrid woodworking adhesive (WO2025257731A1), a one-component polyurea dispersion (WO2025257744A1), vinyl-terminated polyaspartic–polyurea hybrids (WO2025257772A1) and a self-crosslinking grout (WO2025257763A1). All are Pidilite-assigned PCT publications in Google Patents (priority 2024-06-11). The relevant chemistry (amine–isocyanate, aspartate ester and Michael-addition kinetics) is inferred from the titles; the claims were not read.
6. **Cyanoacrylate initiation.** The PEI surface-activator paper (2021) concerns cyanoacrylate bonding on low-surface-energy substrates (title: "Polyethyleneimine as a surface activator for low surface energy substrates bonded with cyanoacrylate"). That the mechanism is amine-initiated anionic polymerisation is an inference (the abstract was not checked), and the link to Fevikwik is also inferred. Initiation barriers with different nucleophiles are a contained, well-posed computational question.
7. **The service fits a partner-reliant model.** Visible R&D partnerships are academic and milestone-based (IIT Kharagpur, ICT Mumbai). Saxena endorses "milestone-based research" partnerships (SiliconIndia). A scoped, milestone-based computational study resembles how they already work with outside groups.

Where it does **not** obviously matter (be honest in the meeting):

- Much of the visible Pidilite-era output is filler and composite mechanics (epoxy plus glass flakes, HDPE fibres, inorganic fillers) and analytical methods. These are mesoscale or continuum problems, and quantum chemistry adds little there.
- Saxena's stated AI stance values productivity and data tools now, and is cautious about discovery-scale AI until data maturity improves. Lead with physics-based answers that need little data and explain mechanisms, not with ML or "AI discovery".

## Open questions to ask in the meeting

1. How is R&D organised today? For example by business (Fevicol, CC, Industrial, Consumer, Pigments) or by platform. Who are the group heads, and where does "R&D FV" fit?
2. To whom does the Chief R&D Officer report, and how are R&D projects funded and prioritised: by business units or centrally?
3. Is there any in-house molecular modelling or simulation capability, or any external partner? He cited "simulation software" and "predictive modeling" in SiliconIndia. What do those refer to in practice?
4. Which recurring problems cost the most lab time? For example cure-speed or shelf-life trade-offs, moisture or hydrolytic stability of sealants, residual monomer or formaldehyde or VOC compliance, or raw-material qualification.
5. How do the IIT Kharagpur and ICT Mumbai collaborations work: sponsored projects, milestone contracts, students? What made those partnerships succeed or fail?
6. What role does the Singapore Pidilite Innovation Centre play today, and does it have a modelling or analytical remit?
7. How are CMR-compliance and solvent-replacement programmes run, and what evidence do they need to accept a substitute raw material?
8. How does Pidilite treat IP from external partners: ownership, publication, confidentiality?
9. What would a first "conversion" look like to him, in his framework (knowledge, defensible IP, or cost or time saved)?

## Gaps

- **Google Scholar** profile search returned a CAPTCHA page (blocked). OpenAlex and ORCID were used instead.
- **LinkedIn** was not fetched (blocks automated access; also out of scope for contact details).
- **Google Patents**: the first inventor query succeeded. Later queries for Pidilite-assigned patents and individual patent pages returned HTTP 503 or a "Sorry" page. Justia (403), WIPO Patentscope (403), IPQwery (403) and Onscope (503) were also blocked. So:
  - the full list of Pidilite patent inventors (to find frequent senior scientists) is **not compiled**;
  - co-inventors on WO2025257731A1 are not verified.
- **Pidilite corporate pages** at old URLs (`pidilite.com/about-pidilite/...`) return 404. The current leadership page (`/about/leadership-team`) worked, but the "innovation" content was not retrieved.
- **No press release** for Saxena's 2018 appointment was found. The start date rests on ORCID (2018-09-12, an entry added 2026-01-18) and the company bio ("joined Pidilite in 2018"). The MarketScreener date (2018-09-01) could not be re-verified.
- **PhD supervisor** is not confirmed from a primary record.
- **The FRSC and advisory-board memberships** (C&EN, ACS Omega, IAS Academy Trust) are company-stated only and were not independently verified.
- **No current, dated source** names the head of Pidilite Innovation Centre Singapore or heads of the other R&D centres (Thailand, Brazil, Dubai, USA per a Pidilite page reported in search, not opened).
- **No public R&D headcount** was found in AR26 for R&D specifically (total employees 8,835 at 2026-03-31, AR26 L4168).
- **SiliconIndia interview date** is not shown on the page.
- **The Exchange4media profile of Sudhanshu Vats** returned 403.

### Leads not confirmed

- **[UNVERIFIED]** Pidilite reportedly runs technical centres in Singapore, Thailand, Brazil, Dubai and USA (search-result summary of a pidilite.com page; page not retrieved).
- **[UNVERIFIED]** Contactout-type directory snippets list a "Head R&D CC" (construction chemicals). Names were not verified and were deliberately not pursued (contact-directory sites).
- **[UNVERIFIED]** C&EN advisory-board masthead appearances (2021, 2023, 2025) from search snippets.
- **[UNVERIFIED]** Ravi Shankar and/or A. S. Brar (IIT Delhi) as PhD supervisor(s).
- **[UNVERIFIED]** "FV" in "Group Head – R&D FV" means Fevicol.
- **[UNVERIFIED]** MarketScreener start date 2018-09-01 for Saxena, and MarketScreener listing Atul Bhatia as a former Chief Tech/R&D officer (site returned 403 on 2026-12-02).
- **[UNVERIFIED]** PCT application number IB2025055986 for the self cross-linking grout (the publication itself, WO2025257763A1, is confirmed).

## Sources

Local (primary, company):

- `research/industry/pidilite/sources/text/ar-2025-26-full.txt`: L596-633 (board), L3886-3923 (technology absorption, R&D spend), L4047-4093 (ESOP grants incl. Saxena L4080), L4160 (ID appointment dates), L4332 (KMP definition), L10432-10465 (related parties / KMP dates), L12430-12459 (senior management list), L12496-12518 (Risk Management Committee), L19492-19516 (director profiles). FY2025-26, report dated 2026-05-07.
- `research/industry/pidilite/sources/text/ar-2024-25-full.txt`: L2716, L8168 (FY25 Saxena listings).
- `research/industry/pidilite/sources/text/ar-2025-26-brsr.txt`: L500-512, L585-593 (sustainability R&D, LCA training).
- `research/industry/pidilite/sources/text/people-q3-fy26-earnings-call-transcript.txt`: Q3 FY26 call, 2026-02-04. Downloaded from https://nsearchives.nseindia.com/corporate/Nisha_11022026173121_SEintimationearningscalltranscriptfinalupload.pdf (PDF at `sources/pdf/people-q3-fy26-earnings-call-transcript.pdf`).
- `research/industry/pidilite/sources/text/people-pidilite-leadership-page-2026-12-02.txt`: text of https://www.pidilite.com/about/leadership-team (fetched 2026-12-02).

Web and API (fetched 2026-12-02/03):

- ORCID 0000-0002-3113-4197: https://orcid.org/0000-0002-3113-4197 (via https://pub.orcid.org/v3.0/0000-0002-3113-4197/record)
- OpenAlex author A5015378885: https://api.openalex.org/authors/A5015378885 ; works: https://api.openalex.org/works?filter=author.id:A5015378885
- OpenAlex raw-name search: https://api.openalex.org/works?filter=raw_author_name.search:Anubhav%20Saxena
- OpenAlex Pidilite-affiliated works: https://api.openalex.org/works?filter=raw_affiliation_strings.search:Pidilite
- Google Patents inventor query (JSON endpoint): https://patents.google.com/?inventor=%22Anubhav+Saxena%22
- WO2025257731A1: https://patents.google.com/patent/WO2025257731A1/en
- IIT Delhi thesis record: https://ir.iitd.ac.in/items/0fd894c1-af8a-42d0-90bf-3ecfc107988a/full
- IndiSight (2026-06-10): https://www.indisight.com/articles/the-conversion-framework-anubhav-saxena-on-turning-randd-effort-into-business-consequence
- SiliconIndia (undated): https://www.siliconindia.com/viewpoint/ceo-insights/building-futureready-rd-ecosystems-in-specialty-chemicals-nwid-52048.html
- AMMES 2027 organisers: https://ammes2027.iitkgp.ac.in/organisers
- MarketScreener insider profile (HTTP 403 on 2026-12-02 re-check; claims from it are marked [UNVERIFIED]): https://www.marketscreener.com/insider/ANUBHAV-SAXENA-A2SG3P/
- Google Patents assignee query for Pidilite (patents stream pull, 2026-12-02): `research/industry/pidilite/sources/text/patents-google-xhr-assignee-pidilite-2026-12-02.json`
- FeviSeal GP technical data sheet text: `research/industry/pidilite/sources/text/products-tds-feviseal-gp.txt`
- TheOrg: https://theorg.com/org/pidilite/org-chart/anubhav-saxena
- Veloxx Media (2026-11-09): https://veloxxmedia.com/dr-sandip-rajput-appointed-as-group-head-rd-fv-at-pidilite-industries/
- Pidilite Singapore director's message (c. 2016): https://www.pidilite.com.sg/about-us/directors-message/
- IndiaMART Pidilite team page (stale, pre-2025): https://www.indiamart.com/pidiliteindustries/our-team.html
- ET Edge AI Summit 2026, Vivek Sharma: https://ai-summit.et-edge.com/?p=14265
- Publication DOIs as cited inline in sections 1.4, 2.2 and 2.3.

## Verification log

Adversarial fact-check, 2026-12-02. Each claim below was re-checked against its cited source: the local text at the cited line, the saved API JSON, or the live URL.

### Confirmed as written

- AR26: Saxena as "Chief Research & Development Officer" in the senior management list (L12437); ESOP grant of 2,040 options in FY26 (L4080); BRSR KMP definition (L4332); R&D spend ₹117.41 crore FY26 (capital 7.23, recurring 110.18) vs ₹104.90 crore FY25 (L3907-3923, INR crore); PU technology absorption (L3902-3905); technology-absorption quotes (L3888-3896); MD and JMD from 2025-04-10 (L10434-10435); Raghavan 2025-01-22 (L4160) and Risk Management Committee (L12516); Forbes 2026-01-21 (L10465); 8,835 permanent employees at 2026-03-31 (L4168); CII "top 20 innovative companies of 2025" (L1061); AI capability-building quote (L1648-1651); IP risk quote (L2477-2488); PICPL 100% owned (L4375, L17917); report dated 7 May 2026.
- AR25: L2716 (950 options) and L8168 (senior management listing).
- BRSR FY26: 6.9% / 5.3% of R&D investment; listed sustainability activities (L506-512); LCA training quote (L593).
- ORCID education and employment dates, including the Pidilite start of 2018-09-12.
- OpenAlex: 124 raw-name works; 44 high, 2 medium, 1 low and 15 excluded publication records; 42 high-confidence articles, reviews and chapters; Pidilite-era DOIs, author positions and co-author affiliations.
- Google Patents JSON: 58 results, 55 unique; 7 JST records (priority 2003-2005); US7888447B2 (SABIC, priority 2007-03-29); HCL record excluded; WO2025257731A1 priority 2024-06-11, PCT filing 2025-06-10, publication 2025-12-18; Indian application 202421045130 appears in the record text.
- Leadership page: Saxena bio lines L1119-1124 ("close to 45 global patents", "more than 40+ research articles", FRSC, advisory boards); business-leader backgrounds for Vats, Singh, A B Parekh, Batra, Swaminathan, Sinha, Bhargava, Dubey, Anand, Tanwani, Raghavan and Forbes.
- Q3 FY26 call (2026-02-04): Vats quotes at L499-518 and L983-985 are verbatim, and both are attributed to Vats.
- IndiSight (dated 2026-06-10): the user, linear-thinking, failure, "idiot-proof", "lakhs of customers", Meerut/Bareilly/Ranbaxy and AI-maturity statements.
- SiliconIndia (byline Priyanka R, undated): AI and simulation quotes, predictive modeling, cross-disciplinary collaboration, Zardosi (about 10 million units per month) and "more than 50 patents".
- Veloxx Media (2026-11-09): Sandip Rajput details; "FV" is not expanded.
- AMMES 2027 entry (no event dates shown); ET Edge bio of Vivek Sharma; IIT Delhi thesis record (advisor "XXX"); TheOrg (57 people); IndiaMART stale team page (lists Bharat Puri as MD); Pidilite Singapore page (© 2016).

### Corrected

- ORCID "record last modified 2020-09" was wrong. The Pidilite entry was added 2026-01-18 and the record was last modified 2026-11-03.
- *Macromolecules* count 5 → 6 (2003, two in 2004, 2007, 2011, 2018).
- Momentive patent records 44 → 45. The table had summed to 54, not 55. The difference is three Momentive-era records that Google Patents shows with an individual as assignee.
- OpenAlex works: the author record shows 60 and the works endpoint returned 59; both figures are now explained.
- KMP statement: "only MD, JMD, CFO and CS" holds for the BRSR definition. The Ind AS 24 related-party KMP list is broader. Both are now stated.
- IndiSight: "defensible IP" corrected to the article's "defensible value". The "three horizons" label is now marked as a paraphrase (the article describes three portfolio shares).
- SiliconIndia portfolio split and milestone quote replaced with verbatim text.
- Sawant: the 2026 paper shows dual ICT and Pidilite affiliation, not ICT only.
- Pidilite PCT filings WO2025257744A1, WO2025257772A1 and self cross-linking grout WO2025257763A1 were upgraded from [UNVERIFIED] to confirmed in the Google Patents assignee JSON. The grout's "PCT IB2025055986" number remains [UNVERIFIED]. Anil Meghshyam Bendale was upgraded from low to medium confidence.
- Opportunity signals 2, 5 and 6: chemistry assignments (alkoxysilane hydrolysis, isocyanate side reactions, amine–isocyanate and aspartate kinetics, amine-initiated anionic polymerisation of cyanoacrylate) are now labelled as inferences, not facts. The silicone-sealant premise is now sourced to a FeviSeal TDS.

### Marked [UNVERIFIED] or removed

- MarketScreener start date 2018-09-01 (page returned 403; a search snippet shows blank dates) and the MarketScreener claim about Atul Bhatia.
- WO2025257731A1 co-inventors (Pawar and others): the Google Patents page returned 503. Another stream's `data/patents.csv` cites Lens for them; not re-checked here.

### Not re-checked

- C&EN masthead snippets (already [UNVERIFIED]), the Exchange4media profile and the per-row reasons in `data/people-anubhav-saxena-publications.csv` and `data/people-anubhav-saxena-patents.csv`. Note: in the patents CSV, the "reason" text for CA2829340C, US20150011669A1 and US20140017188A1 says "Assignee Momentive", but Google Patents shows an individual as assignee on those records.

## Addendum: Saxena's recent public voice and the R&D leadership layer below him

Gap-fill pass, as of 2026-12-03. The dated talks table is in **1.9** and the roster is in **2.4**. This addendum covers the citation profile, his public positions by theme, the dating of the SiliconIndia piece, the reporting line, and what this means for the meeting. Nothing earlier in the file was changed.

### A.1 Citation profile cross-check (Google Scholar blocked)

The Google Scholar profile search returned a CAPTCHA on 2026-12-02 (see Gaps). It was not retried. Two open APIs were used instead, both fetched 2026-12-03.

| Source | Raw figures | Problem | Cleaned figure (derived) | Raw file |
|---|---|---|---|---|
| OpenAlex author A5015378885 (ORCID-linked; record updated 2026-11-30) | 60 works, 1,100 citations, h-index 20, i10-index 29 | Includes about 15 physics abstracts from a different "A. Saxena" (martensite, Los Alamos) | 44 high-confidence records from `data/people-anubhav-saxena-publications.csv` give 1,091 citations and **h = 20**. The contaminating records have 0 citations, so they do not move the h-index. | `sources/api/people-gapfill-openalex-author-A5015378885-2026-12-03.json` |
| Semantic Scholar | His work is split across **three** author IDs. 2823689: h 17, 879 citations, 40 papers (NAIST/JST era, merged with 17 biomedical and other records). 2064890235: h 10, 414 citations, 22 papers (GE, Momentive and Pidilite era; 3 unrelated records). 2375018271: h 1, 15 citations, 3 papers (2024-25 Pidilite; 1 unrelated). The name search returned 9 candidate IDs. | Both splitting and merging | After removing 21 unrelated records and combining the three IDs: 44 papers, 827 citations, **h = 17** | `sources/api/people-gapfill-semanticscholar-author-{2823689,2064890235,2375018271}-2026-12-03.json` |

The IDs were identified by resolving known DOIs to authors: ACS Omega 2022 and Macromolecules 2011/2018 to 2064890235; J. Polym. Sci. A 2006 and Chem. Mater. 2005 to 2823689; Small 2025 to 2375018271.

Take-away: he has an h-index of about 17-20 and about 800-1,100 citations, depending on the database. Most of it comes from his 2003-2018 organosilicon work. Figures are as of 2026-12-03.

### A.2 What he says, by theme (verbatim where available)

Sources are dated in 1.9. The SiliconIndia quotes were re-read from the Wayback copy of 2025-11-07 (local text, line numbers given).

**Simulation, AI and predictive modelling** (SiliconIndia, published by 2025-11-07):

- "Tools such as AI, data analytics, and simulation software are enhancing every stage of R&D from ideation to commercialization" (L108).
- "The transition from traditional paper-based records to electronic lab notebooks and AI-driven platforms is improving both productivity and insight generation." (L110)
- "Technologies like predictive modeling and IoT-enabled sensors are now being used to optimize formulations, monitor environmental factors in real time, and streamline workflows." (L111)
- "With better data integration, AI and analytics can deliver faster, smarter, and more sustainable innovation outcomes." (L111-113)
- IndiSight, 2026-06-10. This is the writer's narration, not a direct quote. He "sees immediate value in productivity, data analysis, search, and technical acceleration", but "more advanced AI-led discovery in industrial settings still requires stronger internal maturity"; "The key issue is not merely tool acquisition. It is the learning system around those tools." The article does not mention simulation or modelling.

**External partnerships and academia** (NextGen 2025 panel; Indian Chemical News report of 2025-07-14; excerpts as returned, no longer than one sentence each):

- "Over the past 8 to 10 years, the government has made significant strides in fostering collaboration" (followed by the 'triple helix' framing).
- "the real bottleneck lies in scaling up these innovations."
- "Only a handful of institutions have succeeded in doing so effectively."
- "Internships can also serve as a foundational step, especially since they bypass complex issues like IP rights."
- "Structural changes are necessary to institutionalize these partnerships."
- "However, to realize their full potential, industry must co-own these efforts."
- "Capabilities cannot be built in silos."
- "We must avoid creating more COEs without clearly defining their objectives and governance frameworks."

The reporter also notes, in paraphrase, that he cited the PSA-led "Manthan" platform, IIT research parks, ICT Mumbai's "Professor of Practice" scheme, BITS Pilani industry-aligned courses and the Semiconductor Mission.

**Academia-startup-industry** (SiliconIndia):

- "Beyond product innovation, collaboration among academia, startups, and industry strengthens the broader R&D ecosystem." (L99-100)
- "Frequent knowledge exchange, milestone-based research, and industry-aligned growth foster a more resilient and future-ready specialty chemicals environment." (L101)
- India needs "closing funding gaps, strengthening academia-industry linkages, and fostering a research-driven culture" (L126).

**How he evaluates vendors, partners and projects.** **No public statement about vendors was found.** The nearest signals:

- "milestone-based research" (SiliconIndia).
- "industry must co-own these efforts" and the concern that IP is a friction point ("bypass complex issues like IP rights").
- IndiSight narration: "Filing numbers do not impress him. Strategic IP, strong grant rates, and the ability to commercialize are far more meaningful"; "Products are challenged before they are celebrated."
- The design-thinking emphasis at IIT Bombay (2026): "aligning technical feasibility with market realities" (paraphrase by IIT Bombay).

Inference (derived, not his words): a service offer is more likely to land if it has milestones, a clear IP position, and a measurable business consequence.

**Design thinking and users.** Both the IIT Bombay lecture (2026) and SiliconIndia describe design thinking. SiliconIndia uses the Zardosi fabric-glue redesign as its example: "The application of design thinking methodologies helps uncover the real challenges users face." (L116-118)

### A.3 Dating the SiliconIndia piece

- The page shows no date. The live page was blocked for archive capture by 2026-06-26 (HTTP 403 in the Wayback CDX).
- Wayback CDX (queried 2026-12-03) lists the **earliest capture as 2025-11-07 11:54:40 UTC**, with later captures on 2025-11-27 and 2025-12-10/12. https://web.archive.org/cdx/search/cdx?url=siliconindia.com/viewpoint/ceo-insights/building-futureready-rd-ecosystems-in-specialty-chemicals-nwid-52048.html
- The neighbouring article ID nwid-52047 was also first captured on 2025-11-07 (11:30:30 UTC).
- The 2025-11-07 capture carries "© 2025" and sidebar links to "november-2025-issue" magazine pages.
- **Conclusion (derived): published on or before 2025-11-07, most likely late October or early November 2025.** The exact day is [UNVERIFIED].

### A.4 Reporting line of the Chief R&D Officer

- **No public statement found.** Searched on 2026-12-03: AR FY25 and FY26, BRSR FY26, Sustainability Report FY26, all earnings-call transcripts held locally, the leadership page, IndiSight and web search. TheOrg says he is "not in the org chart". The IndiSight profile names no superior.
- What the filings do show: he is in the AR FY26 "Senior Management Personnel" list (L12430-12459). Under SEBI LODR Regulation 16(1)(d) as amended in 2023, that category covers the core management team, management one level below the MD/CEO/whole-time directors, and all functional heads (secondary summaries: https://taxmann.com/post/blog/sebi-widens-the-definition-of-senior-management-under-lodr-regulations ; https://vinodkothari.com/2023/07/identifying-senior-managers-listing-rules-may-force-companies-to-relook-at-the-tag/ ; primary SEBI text not opened).
- Inference (derived): he is a functional head at most one level below the executive directors (MD Sudhanshu Vats, JMD Kavinder Singh, Executive Vice Chairman A. N. Parekh, Executive Chairman M. B. Parekh). Which of these he reports to is [UNVERIFIED]. The leadership page says A. N. Parekh's role includes "fostering innovation" (see `data/people.csv`), but that does not establish a reporting line.

### A.5 Opportunity signals for DeepRealm

1. **He has said in public that simulation and predictive modelling belong in specialty-chemicals R&D** (SiliconIndia, by Nov 2025). He did not say that Pidilite uses them, but the topic is legitimate to raise. Ask how far "simulation software" reaches inside Pidilite today.
2. **His AI stance is "maturity first"** (IndiSight, 2026). Khullar's panel comments are about scattered legacy data and multivariate formulation data (2025). Physics-based descriptors computed from first principles (barriers, BDEs, hydrolysis and oxidation pathways) do not depend on Pidilite's data maturity. That is a possible fit: it complements, rather than competes with, their data clean-up. This is an inference to test, not a stated need.
3. **The construction-chemicals and dispersions cluster (Bendale, Deore, Roy, Bramhecha)** is where molecular-scale questions are sharpest:
   - isocyanate and amine (polyaspartic) cure kinetics;
   - autoxidative alkyd drying;
   - silicone-modified alkyd hydrolytic stability;
   - fluoro-acrylic emulsions, where substitution away from long-chain perfluoroalkyl chemistry is an obvious regulatory question [inference].

   This is the most plausible technical sponsor pool for a pilot.
4. **Mehul Parikh says CC R&D works on "indigenisation and value engineering".** Raw-material substitution is one of DeepRealm's stated use-cases (screening an alternative monomer or additive for reactivity and stability before lab trials).
5. **Industry-academia co-development is Saxena's most frequent public topic** (2025 Doon; 2025 NextGen; 2026 ChemPharma; reported IISER Kolkata MoU). He frames the bottleneck as scale-up, IP and governance. A startup service with milestone-based scope and clean IP terms speaks to exactly the frictions he names.
6. **Where it may not matter:** the Fevicol FV group's stated focus (water-based adhesives, formulation) and design-thinking work are driven by application and users. Quantum chemistry adds little to ergonomics or rheology-at-scale questions. Be honest about that in the meeting.

### A.6 Open questions to ask in the meeting

1. In the SiliconIndia piece you mention simulation software and predictive modelling. Where are these used at Pidilite today, and are they in-house or with partners?
2. You have said industry "must co-own" academic collaboration and that IP is a friction point. How do you structure IP and milestones with external technical partners, including startups?
3. Which platform heads own the waterborne dispersion and emulsion work (Dr Bendale's team?), and the FV group under Dr Rajput? Who would sponsor a small technical pilot?
4. What does "FV" stand for in the R&D organisation, and how is R&D split by business (CC, FV, industrial, consumer)?
5. What is the role of the Singapore Innovation Centre today, and who leads it?
6. Dr Khullar described data-integration challenges. Would computed molecular descriptors help as inputs, or is that premature until the data foundation is ready?
7. To whom does the R&D function report, and how are R&D priorities agreed with the business CBOs?

### A.7 Gaps

- **Google Scholar**: CAPTCHA on 2026-12-02; not retried. **LinkedIn**: not used, per instructions. The IISER Kolkata colloquium (2026-10-14) and MoU are therefore known only from search-result summaries of LinkedIn posts and stay [UNVERIFIED].
- **No post-event coverage** was found for the ChemPharma R&D Summit 2026 panel, so there are no quotes from it.
- **trips2026.com** failed with a TLS error, so the TRIPS event year is unconfirmed. The insecure-TLS retry was refused by the session's permission policy and not pursued.
- **The IIT Bombay lecture date** is derived, not stated. The page was published 2026-04-28 and says "this month". The host's linked LinkedIn post ID encodes 2026-04-02 05:37 UTC, decoded from the URL on the IIT Bombay page without opening LinkedIn. The YouTube recording was not located or watched.
- **No vendor-evaluation statement** by Saxena exists in the sources found.
- **Current titles** are not public for Deore, Roy, Bramhecha and the other inventors. Bendale's current title after FY2023-24 is not public.
- **Singapore centre head**: officer names are behind paid ACRA profiles. Not purchased.
- **C&EN advisory board**: search snippets (2018-2025 mastheads) still show his affiliation as Momentive's India Technology Center. The C&EN page returned HTTP 406. Still [UNVERIFIED].
- **The Conclave on IP, AI and Global Governance** (Feb 2026, Ahmedabad): not corroborated.

### A.8 Sources (added in this pass; all accessed 2026-12-03 unless stated)

- Semantic Scholar API: https://api.semanticscholar.org/graph/v1/author/search?query=Anubhav+Saxena ; /author/2823689 ; /author/2064890235 ; /author/2375018271 ; /paper/DOI:… (raw JSON under `sources/api/people-gapfill-semanticscholar-*`)
- OpenAlex: https://api.openalex.org/authors/A5015378885 ; https://api.openalex.org/works?filter=raw_affiliation_strings.search:Pidilite,from_publication_date:2018-01-01
- Wayback CDX and capture for SiliconIndia (URLs in A.3); local text `sources/text/people-gapfill-siliconindia-saxena-wayback-20251107.txt`
- IIT Bombay ACR lecture series: https://acr.iitbombay.org/lecture-series-11/ ; local text `sources/text/people-gapfill-iitb-acr-lecture-series-2026-04.txt`
- Indian Chemical News: NextGen 2025 preview (2025-06-14) and report (2025-07-14); ChemPharma R&D Summit 2026 preview (2026-10-25); Khullar e-conference report (2025-12-12). URLs in 1.9 and 2.4.
- Garhwal Post, Doon University summit (2025-03-03): https://garhwalpost.in/doon-varsity-hosts-national-summit-on-institutional-leaders/
- CII Surface & Coating Expo 2027 speakers: https://www.ciisce.in/SpeakerMem
- AMMES 2027: https://ammes2027.iitkgp.ac.in/
- ACS On Campus India: https://acsoncampus.acs.org/events/india_offcampus/
- Chemistry World (2015-11-19): https://www.chemistryworld.com/research/ingenuity-relevance-and-execution/9167.article
- IndiSight (2026-06-10), re-read for AI, vendor and partner statements: URL in 1.7
- Veloxx Media (2026-11-09), re-read: URL in 2.2
- EPC World, Mehul Parikh interview (2026-06-23): https://www.epcworld.in/interview-mehul-parikh-advisor-construction-chemicals-business-pidilite-industries/
- Singapore registry aggregators: https://recordowl.com/company/pidilite-innovation-centre-pte-ltd ; https://sgpgrid.com/company-details/pidilite-innovation-centre-pte-ltd
- Local filings: `rnd-ar-2015-16.txt` L1963; `rnd-ar-2016-17.txt` L1950-1952; `rnd-ar-2018-19.txt` L2540-2560; `rnd-ar-2023-24.txt` L2386-2408; `ar-2025-26-full.txt` L12425-12459; `rnd-sr-2026-09-30.txt` L3686-3692; `ecosystem-somaiya-polymer-symposium-abstracts-2024.txt` L1205-1281
- Companion CSVs: `data/people.csv` (updated), `data/people-anubhav-saxena-talks.csv` (new), `data/people-anubhav-saxena-citation-metrics.csv` (new)
