# Pidilite Industries: Patents and IP Landscape

As of 2026-12-02. Stream: patents and IP. The machine-readable family list is in `data/patents.csv` (29 rows, one per patent family). Raw search captures are in `sources/text/patents-lens-pidilite-2026-12-02.txt`, `sources/text/patents-google-xhr-assignee-pidilite-2026-12-02.json` and `sources/text/patents-google-xhr-inventor-anubhav-saxena-2026-12-02.json`.

Conventions: "AR FY26" means `sources/text/ar-2025-26-full.txt` and "AR FY25" means `sources/text/ar-2024-25-full.txt`, both followed by a line number. INR crore = 10 million INR. Indian FY ends 31 March. "Derived" marks my own calculations or interpretation. "[UNVERIFIED]" marks claims I could not source.

## 1. Summary

- **Visible portfolio.** International databases show 29 patent families naming Pidilite as applicant or owner (Lens.org: "80 Patents (29 Simple families)", retrieved 2026-12-02). Of these, 20 are Pidilite's own filings. The other 9 came to Pidilite with acquired businesses: 8 polychloroprene families from Enichem/Polimeri Europa, plus 1 design from Sargent Art, now held with Pidilite USA.
- **Most of the portfolio is Indian-only and could not be enumerated.** GreyB, a third party, counts "a total of 127 patents globally" in "86 unique patent families", with India at 78 filings ([GreyB](https://insights.greyb.com/pidilite-industries-patents/), modified 2026-07-22). Derived: about 57 families (86 − 29) were invisible to me. Those are probably Indian-only filings. The Indian Patent Office search (InPASS) and WIPO PATENTSCOPE both sit behind CAPTCHAs, so I did not search them.
- **Filing style changed around 2022.** Of the 13 Pidilite families from 1986 to 2020, 12 name only members of the founders' family as inventors. Madhukar B. Parekh (now Executive Chairman) is named on 12 families and is the sole inventor on 11 of them. Ajay B. Parekh is the sole inventor on 1. The exception is the 2013 soy-protein binder (F15), where M. B. Parekh is joined by Mohanlal Digar. The founder-only families include the main chemistry family, the traffic-paint hybrid latex. From December 2022, filings name R&D scientists and the subject matter shifts to polymer chemistry: waterborne PU, polyurea, polyaspartic and alkyd dispersions; acrylic and fluoro-acrylic emulsions; and silane-modified polymer (SMP) adhesives.
- **One-day filing burst.** On 2024-06-11 Pidilite filed five Indian applications with consecutive numbers (IN202421045127 to 131). All five went to PCT on 10–11 June 2025 and were published on 2025-12-18. Four of the five list Anil Meghshyam Bendale and Samadhan Dayaram Deore as inventors.
- **Anubhav Saxena is an inventor on one Pidilite filing.** The AR lists him as Chief R&D Officer (AR FY26 line 4080). He is the lead inventor on WO2025257731A1, a spreadable silane-modified-polymer woodworking adhesive with priority date 2024-06-11. A person of the same name has 45 Google Patents rows assigned to Momentive Performance Materials (silicones), with priority years 2007–2018. Pidilite's own leadership page says he joined Pidilite in 2018 from Momentive, where he was "Global Technology Director - Corporate R&D (CRD)", and that he "owns close to 45 global patents". The identity match is therefore well supported but still rests on name plus biography (section 5.2).
- **The patents state their own chemistry problems.** The background sections name formaldehyde-free wood bonding, the water and heat weakness of PVAc, VOC and residual monomer, the pot-life and mixing problems of 2K systems that 1K systems are meant to remove, silane moisture sensitivity and shelf life, emulsion stability at high fluorine content, and UV and humidity durability. These are the best evidence so far of where the R&D teams spend effort.
- **Core consumer chemistries have no international filings.** I found no international family on cyanoacrylate (Fevikwik), epoxy putty or adhesive (M-Seal, Araldite), PVAc white glue (Fevicol), cementitious tile adhesive, or pigments. They may be protected by Indian-only filings or kept as trade secrets. This is a question for the meeting.

## 2. Method and coverage

| Source | What worked | What was blocked or limited |
|---|---|---|
| Google Patents XHR (`patents.google.com/xhr/query`) | `assignee=Pidilite` returned 32 families, or 82 publications with `dups=language`. `inventor=Anubhav Saxena` returned 58 rows. Detail pages for 15 families were parsed for CPC codes, abstracts, claims and priority claims. | After about 30 requests the service returned HTTP 503 "automated queries" for the rest of the session. Indian coverage is thin (3 IN documents). |
| Lens.org (browser) | The applicant/owner query gave 80 records and 29 simple families, with application numbers, owners, legal status and inventors. The inventor queries also worked. | No export without login. Indian national coverage is thin. A subsidiary-name query (CIPY, Nina Percept, ICA Pidilite etc.) returned 0. |
| WIPO PATENTSCOPE | — | An image CAPTCHA ("select the picture with stars") appeared on the results page. Not bypassed. |
| Indian Patent Office InPASS (`iprsearch.ipindia.gov.in/PublicSearch`) | The search form loaded. | A CAPTCHA is required. Not bypassed. |
| Espacenet | — | Cloudflare challenge (HTTP 403) for both the browser and REST requests. |
| Justia, IPQwery, PatentGuru | trea.com showed 9 US documents with IPC section letters. | Justia and IPQwery returned HTTP 403 and PatentGuru HTTP 468. |
| GreyB Insights | Portfolio totals, counts by year and by jurisdiction. | Charts are images. The numbers do not fully reconcile (see 3.2). |
| Annual reports FY25 and FY26 (local) | IP risk text, technology absorption, intangibles, royalties, asset acquisitions. | No patent counts are disclosed. |

Status values in the CSV are database labels (Lens or Google) as of 2026-12-02. They are not official register extracts.

## 3. Portfolio overview

### 3.1 Filing trend (families found, by earliest priority year)

| Priority year | Pidilite-originated | Acquired | Families (CSV ids) |
|---|---|---|---|
| 1986 | 1 | 0 | F01 |
| 1993 | 0 | 3 | F03, F04, F05 |
| 1994 | 1 | 1 | F02, F06 |
| 1995 | 0 | 1 | F07 |
| 2001 | 0 | 2 | F08, F09 |
| 2002 | 1 | 0 | F11 |
| 2003 | 1 | 1 | F12, F29 |
| 2004 | 0 | 1 | F10 |
| 2009 | 2 | 0 | F13, F14 |
| 2013 | 1 | 0 | F15 |
| 2016 | 2 | 0 | F16, F17 |
| 2017 | 1 | 0 | F18 |
| 2018 | 1 | 0 | F19 |
| 2019 | 1 | 0 | F21 |
| 2020 | 1 | 0 | F20 |
| 2022 | 1 | 0 | F22 |
| 2024 | 5 | 0 | F23–F27 |
| 2025 | 1 | 0 | F28 |
| **Total** | **20** | **9** | 29 |

Derived from `data/patents.csv`. 2025 and 2026 are under-counted because applications publish about 18 months after priority.

### 3.2 Third-party portfolio statistics (GreyB)

GreyB's page was published 2025-03-25 and modified 2026-07-22 ([source](https://insights.greyb.com/pidilite-industries-patents/)). It states:

> "Pidilite Industries has a total of 127 patents globally." … "These patents belong to 86 unique patent families." … "Out of 127 patents, 92 patents are active."

GreyB's applications per filing year: 2015: 2, 2016: 15, 2017: 18, 2018: 6, 2019: 16, 2020: 9, 2021: 6, 2022: 1, 2023: 5, 2024: 5.

GreyB's filings by jurisdiction: India 78, US 7, EPO 5, DE 4, AT 4, CN 3, KR 3, AU 3, BR 2, FR 2, NZ 2, and 1 each for JP, DK, CA, IT, SI, ES, ID and TW.

The yearly grant counts sum to 76, not the 104 stated, and the jurisdictions sum to 121, not 127. So the figures are indicative only. The peak of 15–18 filings a year in 2016, 2017 and 2019 (6 in 2018) is far more than the 1–2 international families I found for those years. Derived: most of that activity was Indian-only. A KR presence (3) also appears in GreyB's figures but in none of the families I found [UNVERIFIED which family].

### 3.3 Company statements about patents

The company does not disclose a patent count in either annual report. The IP risk section of the FY26 report says:

> "R&D has a robust plan to safeguard its IP in all the R&D centers. Both physical and digital access controls are implemented, including biometric entry systems and restricted mobile phone usage in laboratories. … Patent filing frameworks have been established to secure key innovations." (AR FY26 lines 2469–2488)

The same report says an "established Intellectual Property Policy further ensures that new product innovations are developed in compliance with relevant regulatory frameworks" (AR FY26 line 6067). The IP posture reads as confidentiality-first, with heavy controls on lab information. That bears on any engagement that involves sharing data (see section 9).

## 4. Technology clusters

| Cluster | Families | Origin | What it covers |
|---|---|---|---|
| Polychloroprene (CR) monomer and latex | F03–F10, F14 (9) | 8 acquired, 1 organic | Chloroprene and 1-chloro-butadiene synthesis; dehydrochlorination of 3,4-dichloro-1-butene; (co)polychloroprene emulsion processes; carboxylated CR latices for water-based contact adhesives; Pidilite's own 2,3-dichloro-1,3-butadiene process (WO2011058575A1) |
| Waterborne PU, polyurea, polyaspartic and alkyd dispersions | F24, F25, F27 (3), plus F26 as a user | organic | 1K polyurea dispersion; vinyl-terminated polyaspartic-polyurea hybrid with acrylic/VAM; silicone-modified alkyd polyaspartate (autoxidative) |
| Acrylic and fluoro-acrylic latex | F18, F22, F28 (3) | organic | Silica/polyamine hybrid latex for traffic paint; high-solids self-thickening latex for sealants; high-fluorine fluoro-acrylic emulsion made with an oligosaccharide |
| Silane-modified polymer adhesive | F23 (1) | organic | Moisture-curing SMP/STPU woodworking adhesive |
| Tile grout | F26 (1) | organic | 1K alkyd-PUD self-crosslinking grout |
| Bio-based binder | F15 (1) | organic | Soy-protein, formaldehyde-free wood/agri-waste binder |
| Packaging, dispensing, applicators | F01, F02, F19, F20 (4) | organic | Two-component and adhesive dispensers; solvent-cement dauber and multilayer container |
| Stationery and designs | F16, F17, F29 (3) | 2 organic, 1 acquired | Glue-stick/highlighter design, connector, cup lid |
| Equipment | F11, F12, F13, F21 (4) | organic | Paint-tinting machine; chikki hot-mass machine; dosa machine |

Clusters I expected but did not find in any international family: cyanoacrylate, epoxy (two-pack putty or structural adhesive), PVAc and VAE emulsion adhesives, cementitious tile adhesives, bituminous or cementitious waterproofing membranes, pigment dispersions, and hot-melt or PSA. Product-to-chemistry links (for example "the CR latex families support Fevicol contact adhesives") are inference, not company statements [UNVERIFIED].

### 4.1 Key families in detail

**F18. Organic-inorganic hybrid polymer latex for traffic marking paint** (EP3441434B1; US10793722B2; US11236236B2; 18 publications in 10 jurisdictions; priority IN201721028295, 2017-08-09; EP granted 2020-09-09, "Active").

- Claim 1 covers "a hybrid polymer latex comprising … an organic fraction … at least 45% w/w", "a nanoparticulate dispersion of an oxide of a metalloid from Group 14" and "polyfunctional amines including polyethyleneamine, polymerization products of aziridine … at least 2 parts per 100 parts by weight of the polymer", with Tg 15–35 °C ([Google Patents](https://patents.google.com/patent/EP3441434B1/en)).
- The background names fast degradation under humidity, rain and UV, VOC from solvent systems, and the difficulty of applying thermoplastics.
- This is Pidilite's most internationally protected chemistry. Its inventor is listed as M. B. Parekh.

**F23. Spreadable hybrid woodworking adhesive** (WO2025257731A1; priority IN202421045130, 2024-06-11; pending).

- Inventors: Anubhav Saxena, Kishor Raghunath Pawar, Meenu Vijay, Rupesh Sudhakar Bhavsar, Shrikant Pandit Raut.
- Claims cover 10–60 wt% silylated polymer (silane-modified polyether or PU), 5–30% plasticiser, 20–65% filler and an amino- or epoxy-silane adhesion promoter. Optional components include a catalyst ("dibutyltin dilaurate, dibutyltin dioctoate … amine compounds and aminosilanes … guanidyl containing silanes"), a moisture scavenger and an antioxidant.
- The background frames the problem as replacing formaldehyde-urea resins ("release of formalin") and PVAc adhesives that are "susceptible to water and heat exposure" ([Google Patents](https://patents.google.com/patent/WO2025257731A1/en)).

**F24–F27. The June 2024 dispersion cluster** (all pending, priority 2024-06-11).

- WO2025257744A1, 1K modified polyurea dispersion (IN202421045127). Aims to replace 2K/3K systems.
- WO2025257772A1, vinyl-terminated polyaspartic-polyurea hybrid dispersion (IN202421045128). The background stresses low VOC and residual monomer: "dispersions typically contain volatile organic compounds that result from incomplete monomer conversion".
- WO2025257763A1, self-crosslinking grout on a 1K alkyd PUD (IN202421045129). Stated aim: "to enhance cost-effectiveness without compromising performance".
- WO2025257733A1, 1K autoxidative silicone-modified alkyd polyaspartate dispersion (IN202421045131). The background says "The silanes are very sensitive to moisture, hence limiting the shelf life of the product" and "such coating faces the challenge of hardener stability".

**F22. High-solid self-thickening copolymer latex for sealant** (WO2024141823A1 and US20250313663A1; priority IN202221076155, 2022-12-28). Claims a latex with at least 55% solids that is 2–50 P at pH 4.5–6 and rises to 1,500–2,000 P at alkaline pH. The background points to siliconate sealants that "react with carbon dioxide … and form a white or yellow coloured precipitate".

**F28. Fluoro-acrylic aqueous emulsion** (WO2026180999A1; priority IN202521016876, 2025-02-26; published 2026-09-03). The claims cover fluoro-acrylic and acrylic monomers polymerised with an oligosaccharide, Mw 5,000–70,000. Claim 4 names "tri decafluorooctyl, heptadecafluorodecyl, perfluorooctyl, perfluorodecyl". The background describes efforts "to increase the fluoropolymer content … have failed due to the high electronegativity of the fluorine atom, steric hindrance from the long chain, and the high density of the fluoropolymer".

**F15. Soy-protein binder** (IN 3712/MUM/2013; published 2015-07-31). A protein binder made by "cooking proteinaceous material in presence of water, alkaline agent, urea and polyphenolic compound, at temperature range 40 to 150 deg C", plus a crosslinker for wood products ([Google Patents](https://patents.google.com/patent/IN2013MU03712A/en)). Inventors: M. B. Parekh and Mohanlal Digar. This is the first sign of a formaldehyde-free wood binder programme, about a decade before F23.

**F14. 2,3-dichloro-1,3-butadiene** (WO2011058575A1; priority 2599/MUM/2009). The route chlorinates butadiene to tetrachlorobutane, then performs a "double Dehydrochlorinating … using methanol, alkali and inhibitors under atmosphere of 1% oxides of nitrogen … the total period of Dehydrochlorinating being in the range of 15-33 hours" ([Google Patents](https://patents.google.com/patent/WO2011058575A1/en)). Derived: 2,3-DCB is a comonomer used in polychloroprene. This filing fits with the 2008 purchase of the CR plant (section 6.1).

## 5. Inventors: who the bench leaders are

### 5.1 Inventor counts (Pidilite-originated families only, n = 20)

| Inventor | Families | Family ids | Period | Notes |
|---|---|---|---|---|
| Madhukar Balvantray Parekh | 12 | F01, F11, F12, F13, F14, F15, F16, F17, F18, F19, F20, F21 | 1986–2020 | Sole inventor on 11 of the 12; F15 is shared with Mohanlal Digar. Listed in AR FY26 as Executive Chairman (line 596, "M B PAREKH Executive Chairman"). |
| Anil Meghshyam Bendale | 4 | F24, F25, F26, F27 | 2024 | Leads the dispersion cluster |
| Samadhan Dayaram Deore | 4 | F24, F25, F26, F27 | 2024 | Co-inventor on every Bendale filing |
| Santanu (Kumudranjan) Roy | 3 | F22, F25, F28 | 2022–2025 | Listed as "Santanu Kumudranjan ROY" on F22 and "Santanu Roy" on F25 and F28. Same person [UNVERIFIED]. |
| Indrajit Chandrakant Bramhecha | 2 | F25, F28 | 2024–2025 | Lead inventor on the fluoro-acrylic emulsion |
| Anubhav Saxena | 1 | F23 | 2024 | Chief R&D Officer |
| Ajay Balvantray Parekh | 1 | F02 | 1994 | |
| Mohanlal Digar | 1 | F15 | 2013 | |
| Kishor Raghunath Pawar, Meenu Vijay, Rupesh Sudhakar Bhavsar, Shrikant Pandit Raut | 1 each | F23 | 2024 | SMP adhesive team |
| Sandeep Vasant Magdum, Rajesh Balaji Manave | 1 each | F22 | 2022 | Sealant latex team |
| Dinesh Vasudeo Salunke | 1 | F26 | 2024 | Grout |
| Swapan Kumar Ghosh | 1 | F25 | 2024 | |
| Rituparna Kakati | 1 | F28 | 2025 | |

The table counts are derived from `data/patents.csv`.

Inventors on the acquired polychloroprene families were Enichem and Polimeri Europa staff, not Pidilite employees: François Sauterey (3 families), Nathalie Peresleni Rivet (2), Jean-Pierre Tassara (2), Michel Baudouin (2), Françoise Thenoz (2), Alain Guyot (2), Romano Lima (2), and Augusto Fabbri, Isabelle Storet, Piero Maestri and Francesco Masi (1 each).

**Interpretation (derived).** Before 2022, the patents show who owned the inventions, not who did the bench work, so the people who led R&D in that era cannot be identified from patents. From 2022, the named inventors give a usable map of the current bench leadership:

- **Bendale and Deore:** waterborne PU, polyurea and alkyd dispersions, used in coatings, grout and wood finish.
- **Roy and Bramhecha:** emulsion polymers (acrylic, fluoro-acrylic, sealant latex).
- **Saxena with Pawar, Vijay, Bhavsar and Raut:** SMP adhesives.

These are the people most likely to have concrete reaction-chemistry questions.

### 5.2 Anubhav Saxena as an inventor

- **At Pidilite:** he is an inventor on one Pidilite family, WO2025257731A1, filed 2025-06-10 with priority 2024-06-11. The AR lists "Shri Anubhav Saxena, Chief R&D Officer" (AR FY26 line 4080) and "Chief Research & Development Officer" among key managerial personnel (AR FY26 line 12437; AR FY25 line 8168).
- **Earlier record:** a Google Patents inventor search on "Anubhav Saxena" returned 58 rows (`sources/text/patents-google-xhr-inventor-anubhav-saxena-2026-12-02.json`). By assignee:
  - Momentive Performance Materials: 45 rows with a Momentive assignee (37 "Momentive Performance Materials Inc.", 6 Chinese-language, 2 spelling variants), plus 3 rows that list an individual inventor as assignee but carry Momentive-family titles (CA2829340C, US20150011669A1, US20140017188A1). Priority years 2007–2018. Counted from the saved JSON on 2026-12-02 (derived).
  - Japan Science & Technology Agency: 7 rows, 2003–2005, on polysilanes.
  - SABIC Innovative Plastics: 1 row, 2007, polycarbonate-polysiloxane.
  - HCL America: 1 row, a business-process patent. This is almost certainly a different person.
  - Pidilite: 1 row.
- **Themes of the Momentive filings:** silicone ionomers, hydrolysis-resistant carbosiloxane monomers, hydrophilic silicone macromers and hydrogels, polyorganosiloxane demulsifiers, thermal-interface silicones, and dirt-pick-up-resistant silicone coatings. Examples: US8772422B2, US9399123B2, EP3688083B1, US10941251B2.
- **Identity:** the link between the Momentive inventor and the Pidilite officer rests on the shared name and a matching company biography. Pidilite's leadership page (saved copy `sources/text/people-pidilite-leadership-page-2026-12-02.txt` lines 1119–1123, captured 2026-12-02 by the people stream) says: "He joined Pidilite in 2018, bringing with him 20 years of diverse research experience"; "Prior to joining Pidilite, Anubhav served as the Global Technology Director - Corporate R&D (CRD) at Momentive Performance Materials"; "After postdoctoral research in Polymers from Japan, Anubhav joined GE Welch Technology Centre, Bangalore in 2004 … until 2012"; and "Anubhav owns close to 45 global patents". This fits the Momentive rows (2007–2018), the 2003–2005 Japan Science & Technology Agency rows (a Japan postdoc), and the 2007 SABIC Innovative Plastics row (a GE-era filing; GE Plastics became SABIC Innovative Plastics in 2007 [UNVERIFIED in this dossier]). The Pidilite page itself does not list patent numbers, so the identity remains derived. Chemistry World (2015-11-19) captions him as "Anubhav Saxena from the Indian branch of Momentive Performance Materials" ([Chemistry World](https://chemistryworld.com/news/ingenuity-relevance-and-execution/9167.article)). The "Technical Director and Site Leader at India Technology Centre" title for Momentive comes only from third-party profile snippets (TheOrg, MarketScreener) and is [UNVERIFIED]; the MarketScreener page returned no readable content when re-fetched on 2026-12-02.
- **Relevance:** his silane and siloxane background matches the move into SMP adhesives (F23) and silicone-modified alkyds (F27). This is derived interpretation.

### 5.3 Prior affiliations of other current inventors [UNVERIFIED identity]

- **Anil Meghshyam Bendale.** A person of this full name co-invented "micro-porous microspheres of polymers and polymeric pigments" with Vinod Chintamani Malshe (IN192012B, priority 1999; WO2000064953A1). Separately, an "Anil Bendale" is a co-inventor on BASF's Construction Research & Technology GmbH filings for a "rheology improvement" additive for inorganic binders (EP2886580A1, priority 2013-12-20; US2016/0319072A1). Both come from a Lens inventor search on 2026-12-02. The identity across these records is not confirmed.
- **"Roy Santanu".** Lens also returns older Indian patents (1979–1994, Calcutta filings) under this name. They probably belong to a different person and are excluded from the counts above.

## 6. Acquired and licensed IP

### 6.1 Polychloroprene: Enichem and Polimeri Europa patents

Lens and Google Patents list Pidilite Industries as current owner or proprietor of eight families first filed by Enichem Elastomères France and Polimeri Europa, with priorities from 1993 to 2004. Examples:

- US5672792A, chloroprene.
- US5545781A, dehydrochlorination.
- US6756456B2, carboxylated CR latex.
- EP1401900B1 and EP1607420B1, CR latices for adhesives. On these two EP grants (2008 and 2011) Pidilite is named as proprietor.

On the business side, the European Rubber Journal reported on 20 May 2008: "Pidilite has bought the former Distugil polychloroprene factory from Polimeri Europa" and "is in the process of re-building it in India" ([ERJ](https://www.european-rubber-journal.com/article/2083935/india-s-pidilite-industries-to-enter-cr-field-joins-iisrp)). All eight families have now expired, so they no longer give exclusivity. They show that Pidilite at one time owned the process know-how for making CR monomer and latex. Whether Pidilite still makes chloroprene or CR today: [UNVERIFIED].

### 6.2 Other IP and technology inflows

| Inflow | Date | What was acquired | Source |
|---|---|---|---|
| Basic Adhesives LLC (USA; "New Jersey" per third-party report [UNVERIFIED]) | FY2023-24. Company intimation 2023-04-18; deal reported by Bar & Bench 2023-05-25. | Company: assets "inter-alia comprising of technology, design, trademark, copyright, domain name and trade dress etc" (`sources/text/news-intimation-technology-acquisition-2023-04-18.txt`). Bar & Bench (third party): "technology, know-how, design, trademark, copyright, domain name, trade dress, customer book, inventory etc.", with a Master Framework Agreement, Technology Transfer Agreement and Deed of IP Assignment. Price USD 3,000,000; ₹24.91 crore recognised as intangibles (AR). The seller supplied adhesives to luxury leather-goods brands (Bar & Bench). | [Bar & Bench](https://www.barandbench.com/dealstreet/kochhar-advises-basic-adhesives-in-sale-of-its-business-to-pidilite-industries); AR FY25 lines 7816–7821 and 12098–12105 |
| Imported PU sealant and adhesive technology | Received FY2023-24 | "The technology to manufacture polyurethane sealants and adhesives, received by the Company during the year 2023-24, the sealant part was fully absorbed during the Financial Year i.e. 2024-25. The Adhesive part was absorbed during the Financial Year 2025-26." The licensor is not named. | AR FY26 lines 3903–3905 |
| Huntsman Advanced Materials Solutions Pvt Ltd (Araldite consumer and bazaar business, India) | Board approval 2020-10-28 | 100% stake for about ₹2,100 crore in cash, excluding working-capital adjustments. Search-result summaries of the company press release mention a trademark licence for the Middle East, Africa and ASEAN (not fetched directly). No technology licence was found. | [BloombergQuint](https://www.bloombergquint.com/markets/pidilite-to-acquire-araldite-adhesive-maker-for-rs-2100-crore) (domain did not resolve on 2026-12-02); [Business Standard](https://business-standard.com/article/companies/pidilite-acquires-consumer-bazaar-business-of-araldite-for-rs-2-100-cr-120102900415_1.html); [DeshGujarat](https://deshgujarat.com/2020/10/29/pidilite-acquires-consumer-bazaar-business-of-araldite-in-indian-sub-continent/) |
| CIPY Polyurethanes Pvt Ltd | 70%: board approval 2018-01-05, completed 2018-02-09 (₹96.4 crore cash); 100% in April 2021 (₹60.49 crore, excluding contingent payment). Later amalgamated into Pidilite (NCLT scheme, `sources/text/news-intimation-cipy-nclt-2022-04-13.txt`). | A floor-coatings maker "using polyurethanes, epoxies, polyurea and polyaspartic polymers" (quote not re-confirmed: Business Standard returned HTTP 403 on 2026-12-02; the same description appears in a CB Insights search snippet). | [Business Standard 2018](https://business-standard.com/article/news-ani/pidilite-announces-acquisition-of-majority-stake-in-cipy-polyurethanes-118010600395_1.html); [Business Standard 2021](https://www.business-standard.com/article/news-cm/pidilite-ind-hikes-stake-in-cipy-poly-urethanes-121042300499_1.html) |
| Partner companies with European specialists (the AR classifies all four as "Subsidiary") | Current | ICA Pidilite (50%, wood finishes; ICA is Italian [UNVERIFIED parent detail]), Pidilite Litokol (60%), Pidilite Grupo Puma Manufacturing (50%), Tenax Pidilite India (70%). The FY26 AR also notes Fevicol showing factory adhesives "in collaboration with Jowat" at IndiaWood 2026. | AR FY26 lines 4358–4362 and 865–869 |

Derived: CIPY's polyurea and polyaspartic floor-coating chemistry overlaps closely with the 2024 polyaspartic-polyurea dispersion filings (F25, F27). That suggests some of the acquired know-how is now being developed further and patented in-house. This is an inference.

### 6.3 IP-related money flows (standalone, FY26 vs FY25, ₹ crore)

| Item | FY26 | FY25 | Source |
|---|---|---|---|
| Technical know-how fees (intangible asset, net) | 17.77 | 20.50 | AR FY26 line 8792 |
| Royalty and technical know-how income (other income) | 6.95 | 5.55 | AR FY26 line 9924 |
| Royalty paid to Pidilite International Pte Ltd | 0.09 | 0.10 | AR FY26 lines 10612–10614 |
| Services received from Pidilite Innovation Centre Pte Ltd (Singapore subsidiary, AR FY26 line 17917; the AR does not describe its activity, so an R&D role is inferred from the name only [UNVERIFIED]) | 12.77 | 11.28 | AR FY26 line 10621 |
| R&D expenditure (capital + recurring) | 117.41 | 104.90 | AR FY26 lines 3913–3918 |

Royalty and know-how income comes from overseas subsidiaries such as Pidilite Speciality Chemicals Bangladesh (₹2.92 crore) and Pidilite MEA Chemicals (₹1.36 crore) (AR FY26 lines 10529–10540). Derived: Pidilite licenses its own technology or brands within the group; the AR does not say what the royalties cover.

### 6.4 Enforcement

In Pidilite Industries Ltd v. Astral Ltd (Bombay High Court, Commercial IP Suit (L) No. 13638 of 2024; order pronounced 2024-06-13, Firdosh P. Pooniwalla J.), the court granted an ad-interim injunction on registered design no. 310662, the M-Seal PV Seal solvent-cement container, and stayed the order for two weeks at the defendant's request. The order refers to a Pidilite patent application on the same product that was "published only on 3rd April 2020". Its filing date is given as 28 September 2018 in Pidilite counsel's submission (paragraph 16) but as 20 September 2018 in the court's own recital (paragraph 49) ([Indian Kanoon](https://indiankanoon.org/doc/63420132/)). Lens gives the earliest priority of the F19 family as 2018-09-28, so the application very likely belongs to F19 (derived). This one case shows Pidilite litigating packaging and design IP in its solvent-cement line; I found no other enforcement cases, so frequency is not established.

## 7. Chemistry pain points stated in the patents

These are the company's own words from patent background sections. They are problem statements, not confirmed current R&D priorities.

| Pain point | Evidence | Families |
|---|---|---|
| Formaldehyde-free wood bonding | "release of formalin … during the manufacturing process" from formaldehyde-urea resins; soy-protein binder as an alternative | F23, F15 |
| PVAc water and heat sensitivity | "PVAc adhesives are susceptible to water and heat exposure" | F23 |
| Cure kinetics, open time, initial tack | "advancements in catalyst systems and polymer architecture are being explored to fine-tune curing kinetics and adhesion performance" | F23 |
| Organotin catalysts | DBTDL, DBT dioctoate and dioctyltin dilaurate are claimed alongside amine and guanidine options | F23 |
| Moving from 2K/3K to 1K (pot life, mixing errors, hardener stability) | "such coating faces the challenge of hardener stability"; grouts that "require precise mixing ratios" | F24, F26, F27 |
| Silane moisture sensitivity and shelf life | "The silanes are very sensitive to moisture, hence limiting the shelf life of the product" | F27, F23 (moisture scavenger claimed) |
| VOC and residual monomer | "volatile organic compounds that result from incomplete monomer conversion" | F25, F22, F18 |
| Emulsion stability at high functional-monomer loading | fluoro-monomer "insoluble and non-reactive in aqueous media, making emulsion stability difficult" | F28 |
| UV and humidity durability, yellowing | traffic paint degradation under "high humidity, heavy rainfall … ultra-violet rays"; grout colour stability cited | F18, F26 |
| Side reactions with CO2 or the substrate | siliconates form "a white or yellow coloured precipitate" | F22 |
| Long reaction times and inhibitor needs in monomer synthesis | 15–33 h dehydrochlorination with alkali, inhibitors and NOx | F14 |
| Cost reduction without performance loss | grout "developed to enhance cost-effectiveness without compromising performance" | F26 |

## Opportunity signals for DeepRealm

The fit is judged against DeepRealm's capability: first-principles quantum chemistry (DFT, CASSCF/NEVPT2, transition states, barriers, rate constants, BDEs).

**Plausible fit**

1. **Catalysts for silane-terminated polymer cure (F23, F27).** Hydrolysis and condensation of alkoxysilanes is a step-by-step reaction whose barriers depend on the catalyst. Comparing organotin with amine, amidine/guanidine, bismuth or zinc candidates by computed barriers could narrow the experimental screen. The claims already list tin and guanidyl silanes as alternatives. Whether organotin replacement is a live driver at Pidilite: [UNVERIFIED].
2. **Shelf life of silane systems (F27, F23).** Hydrolysis rates of the different alkoxysilane end-groups (methoxy vs ethoxy, α- vs γ-silanes) and of moisture scavengers are classic barrier comparisons. They map directly onto the stated "limiting the shelf life" problem.
3. **Rate tuning in polyaspartic and polyurea chemistry (F24, F25, F27).** The reaction rate of aspartic esters with isocyanates is controlled by steric and electronic effects around the secondary amine. Transition-state calculations can rank candidate aspartates and isocyanates (HDI, H12MDI, TDI) before synthesis.
4. **Autoxidative alkyd cure (F26, F27).** Oxidative crosslinking depends on allylic C–H bond dissociation energies and on drier catalysts that decompose peroxides. BDE and barrier calculations are a natural fit, for example ranking fatty-acid feedstocks (soybean, linseed, tung, dehydrated castor), all named in the F26 claims.
5. **Degradation and yellowing pathways (F18, F26).** UV- or oxidation-driven yellowing and polyamine or aziridine side chemistry in traffic paint can be studied as radical and excited-state pathways. Multireference methods matter here.
6. **Monomer process chemistry (F14, legacy CR).** Selectivity of chlorination and dehydrochlorination, and inhibitor action, are barrier problems. This is relevant only if CR or monomer manufacture is still active [UNVERIFIED].
7. **Formaldehyde-free binders (F15, F23).** Crosslinking reactions of protein with polyphenols, or of alternative crosslinkers, can be screened for reaction energetics. Fit is moderate because real systems are heterogeneous.

**Weak or no fit (stated honestly)**

- **Emulsion and colloid stability** (F22, F25, F28). This is mostly governed by surfactants, particle morphology and process. Quantum chemistry adds little; MD or colloid modelling is the right tool.
- **Fluoro-acrylic repellency** (F28). Surface energy and orientation are mesoscale problems. QC can help only in screening shorter-chain or non-fluorinated alternatives at the monomer level.
- **The 11 device, packaging, design and equipment families.** No molecular chemistry.

**Engagement implications**

- The IP-risk text describes biometric lab entry, restricted phones and data-loss prevention (AR FY26 lines 2478–2484, "biometric entry systems and restricted mobile phone usage in laboratories"). Any service would probably need to work on Pidilite-side infrastructure or on non-confidential surrogate molecules.
- The 2024 filings show a team that frames its problems as reaction chemistry (cure, crosslinking, shelf life, residual monomer). That matches a "listen first" meeting framed around their stated problems.

## Open questions to ask in the meeting

1. About how many of the ~78 Indian filings cover cyanoacrylate, epoxy, PVAc and cementitious systems? Do you protect those chemistries mainly as trade secrets?
2. Since about 2022 the filings name R&D scientists. Did inventorship policy change with the current R&D leadership? Are patent counts a KPI for R&D?
3. Who are the leads for the dispersion (Bendale/Deore), emulsion (Roy/Bramhecha) and SMP adhesive teams, and which problems are open in each?
4. For SMP and silylated adhesives: is replacing tin catalysts a priority? How do you screen cure-rate and shelf-life trade-offs today: experiments only, or with any modelling?
5. For the 1K polyaspartic and polyurea systems: is the bottleneck reactivity control, storage stability, or raw-material cost?
6. Where did the PU sealant and adhesive technology received in FY2023-24 come from? Is it a licence with field restrictions that would limit what an outside service could work on?
7. What does Pidilite Innovation Centre (Singapore) do (₹12.77 crore of services in FY26)? Is computational or analytical work done there or with partners?
8. Is chloroprene, 2,3-DCB or CR manufacture still part of the business after the 2008 Polimeri Europa plant purchase?
9. What are the data-sharing and IP-ownership terms for outside R&D collaborators (academia, contract labs)? Who owns inventions from a paid service?
10. Does the fluoro-acrylic programme (F28) include short-chain or fluorine-free alternatives, given the perfluorooctyl and perfluorodecyl chains named in the claims?

## Gaps

- **Indian national portfolio.** The ~57 families visible only to GreyB (derived) could not be listed because InPASS and PATENTSCOPE require CAPTCHAs. Titles, inventors and IPC codes for most Indian filings are unknown. The best next step is a manual InPASS search by "Applicant Name = Pidilite", or a commercial database such as Derwent, PatSnap or Orbit.
- **Google Patents rate limit.** Detail pages, CPC codes and abstracts were not retrieved for F03–F07, F11, F16, F17, F19, F20, F21 and F29. Their CPC is "not retrieved" in the CSV.
- **Legal status** comes from database labels, not from the IPO, EPO or USPTO registers. PCT "Pending" or "Ceased" labels say little about national-phase status.
- **Subsidiary filings.** No patents were found under CIPY, ICA Pidilite, Pidilite Litokol, Tenax Pidilite, Nina Percept or Pidilite Innovation Centre, or under the earlier name "Pidilite Industries Private Ltd" beyond F01. Coverage is incomplete for the same reasons as above.
- **Licensors are not identified** for the imported PU technology or for any Huntsman technology (as opposed to trademark) licence.
- **Inventor identity** across employers rests on matching names. For Saxena the match is supported by Pidilite's own biography (Momentive, GE, Japan postdoc, "close to 45 global patents"), but no source lists his patent numbers. For Bendale and Roy it is not confirmed.
- **Kept out of the CSV:** the GreyB claim that USD502873S1 is the "most popular patent" (13 citations), and the KR filings GreyB lists, which I could not locate.

### Leads not confirmed

- [UNVERIFIED] Whether the former Distugil/Polimeri Europa CR plant was ever started up in India, and whether it is still operating.
- [UNVERIFIED] Whether Huntsman licensed Araldite formulation technology, not only the trademark, to Pidilite after the 2020 acquisition.
- [UNVERIFIED] Whether the FY2023-24 PU technology inflow and the Basic Adhesives LLC technology transfer are the same transaction. Probably not: the FY25 AR lists two separate technology imports received in 2023-24, "The technology to manufacture adhesives for leather applications" (fully absorbed in FY2023-24) and "The technology to manufacture polyurethane sealants and adhesives" (AR FY25 lines 2562–2568). Basic Adhesives supplied luxury leather-goods brands, so it more plausibly matches the leather-adhesive import (derived). The PU licensor remains unnamed.
- Resolved on verification: the year Anubhav Saxena joined Pidilite. Pidilite's leadership page says "He joined Pidilite in 2018" (`sources/text/people-pidilite-leadership-page-2026-12-02.txt` line 1119). The first filing found with him as inventor has priority 2024-06-11.

## Sources

**Local primary documents**

- `sources/text/ar-2025-26-full.txt` (Pidilite Annual Report FY2025-26). Lines 2469–2488 (IP risk), 3886–3918 (technology absorption, R&D spend), 4080 and 12437 (Saxena, KMP), 4358–4362 (subsidiaries and JVs), 865–869 (Jowat, ICA), 6067 (IP policy), 8792 (technical know-how fees), 9924 (royalty income), 10529–10621 (royalty and services with group companies), 596 (M B Parekh, Executive Chairman).
- `sources/text/ar-2024-25-full.txt` (Annual Report FY2024-25). Lines 7816–7821 and 12098–12105 (Basic Adhesives asset acquisition), 2566 (PU technology), 8168 (Saxena, KMP).
- `sources/text/ar-2024-25-full.txt` lines 2562–2568 (technology imports: leather-application adhesives and PU sealants/adhesives, both received 2023-24).
- `sources/text/news-intimation-technology-acquisition-2023-04-18.txt` (Pidilite SEBI intimation on the Basic Adhesives LLC asset purchase, 2023-04-18).
- `sources/text/people-pidilite-leadership-page-2026-12-02.txt` lines 1117–1124 (saved copy of https://www.pidilite.com/about/leadership-team, captured 2026-12-02; Anubhav Saxena biography).
- `sources/text/patents-lens-pidilite-2026-12-02.txt` (Lens result capture).
- `sources/text/patents-google-xhr-assignee-pidilite-2026-12-02.json` and `sources/text/patents-google-xhr-inventor-anubhav-saxena-2026-12-02.json` (Google Patents query responses).

**Patent databases** (retrieved 2026-12-02)

- Lens.org query: https://www.lens.org/lens/search/patent/list?q=applicant.name:(Pidilite)%20OR%20owner.name:(Pidilite)
- Google Patents XHR: https://patents.google.com/xhr/query?url=assignee%3DPidilite%26num%3D100%26dups%3Dlanguage
- Google Patents detail pages:
  - https://patents.google.com/patent/EP3441434B1/en
  - https://patents.google.com/patent/WO2025257731A1/en
  - https://patents.google.com/patent/WO2025257744A1/en
  - https://patents.google.com/patent/WO2025257772A1/en
  - https://patents.google.com/patent/WO2025257763A1/en
  - https://patents.google.com/patent/WO2025257733A1/en
  - https://patents.google.com/patent/WO2024141823A1/en
  - https://patents.google.com/patent/WO2026180999A1/en
  - https://patents.google.com/patent/WO2011058575A1/en
  - https://patents.google.com/patent/WO2010106546A1/en
  - https://patents.google.com/patent/IN2013MU03712A/en
  - https://patents.google.com/patent/EP1401900B1/en
  - https://patents.google.com/patent/EP1607420B1/en
  - https://patents.google.com/patent/US6756456B2/en
- trea.com organisation page: https://trea.com/organization/pidilite-industries-limited/561bc9ee-bc44-4bf0-aeae-bf8e4757688a
- GreyB Insights, "Pidilite Industries Patents – Insights & Stats" (modified 2026-07-22): https://insights.greyb.com/pidilite-industries-patents/

**Press, legal and profiles**

- European Rubber Journal, 2008-05-20: https://www.european-rubber-journal.com/article/2083935/india-s-pidilite-industries-to-enter-cr-field-joins-iisrp
- Bar & Bench, 2023-05-25 (Basic Adhesives): https://www.barandbench.com/dealstreet/kochhar-advises-basic-adhesives-in-sale-of-its-business-to-pidilite-industries
- BloombergQuint, Oct 2020 (Araldite/Huntsman): https://www.bloombergquint.com/markets/pidilite-to-acquire-araldite-adhesive-maker-for-rs-2100-crore (DNS did not resolve on 2026-12-02)
- Business Standard, 2020-10-29 (Araldite/Huntsman): https://business-standard.com/article/companies/pidilite-acquires-consumer-bazaar-business-of-araldite-for-rs-2-100-cr-120102900415_1.html
- DeshGujarat, 2020-10-29: https://deshgujarat.com/2020/10/29/pidilite-acquires-consumer-bazaar-business-of-araldite-in-indian-sub-continent/
- Business Standard, Jan 2018 (CIPY 70%): https://business-standard.com/article/news-ani/pidilite-announces-acquisition-of-majority-stake-in-cipy-polyurethanes-118010600395_1.html
- Business Standard, Apr 2021 (CIPY 100%): https://www.business-standard.com/article/news-cm/pidilite-ind-hikes-stake-in-cipy-poly-urethanes-121042300499_1.html
- Indian Kanoon, Pidilite v Astral, Bombay HC, 2024-06-13: https://indiankanoon.org/doc/63420132/
- MarketScreener profile, Anubhav Saxena (third-party aggregator; page body empty on re-fetch 2026-12-02): https://ca.marketscreener.com/insider/ANUBHAV-SAXENA-A2SG3P/
- TheOrg profile, Anubhav Saxena (third-party; lists Momentive and NARA Institute of Science and Technology as previous organisations): https://theorg.com/org/pidilite/org-chart/anubhav-saxena
- Chemistry World, 2015-11-19, Anubhav Saxena (Momentive, India): https://chemistryworld.com/news/ingenuity-relevance-and-execution/9167.article
- Pidilite leadership page: https://www.pidilite.com/about/leadership-team (live fetch returned 404 for this stream; text taken from the saved copy listed under local primary documents)

**Blocked or failed sources** (2026-12-02)

- WIPO PATENTSCOPE: CAPTCHA.
- IPO InPASS: CAPTCHA.
- Espacenet: Cloudflare 403.
- Google Patents: 503 rate limit after about 30 requests.
- Justia: 403.
- IPQwery: 403.
- PatentGuru: 468.
- pidilite.com innovation and leadership pages: 404.

## Verification log

Adversarial fact-check, 2026-12-02. Each claim below was re-checked against the cited local text (grep at the cited line), the saved Google Patents pages from this campaign's 2026-12-02 fetch (live Google Patents, WIPO, Free Patents Online and patentimages returned HTTP 503 or 403 during verification), the saved Lens and Google XHR captures, or a live re-fetch of the URL.

### Confirmed without change

| Claim | Check |
|---|---|
| R&D spend ₹117.41 crore FY26 and ₹104.90 crore FY25 (capital 7.23 / 4.42, recurring 110.18 / 100.48), standalone | AR FY26 lines 3913–3918 |
| Saxena listed as "Chief R&D Officer" and "Chief Research & Development Officer" | AR FY26 lines 4080 and 12437; AR FY25 line 8168 |
| M B Parekh, Executive Chairman | AR FY26 line 596 |
| IP-risk quote (biometric entry, restricted phones, "Patent filing frameworks") | AR FY26 lines 2477–2488, verbatim apart from the marked ellipsis |
| PU sealant/adhesive technology received 2023-24, adhesive part absorbed FY2025-26 | AR FY26 line 3903; AR FY25 line 2566 |
| Technical know-how fees 17.77 / 20.50; royalty and know-how income 6.95 / 5.55; royalty paid 0.09 / 0.10; PICPL services 12.77 / 11.28 (₹ crore, standalone) | AR FY26 lines 8792, 9924, 10612–10614, 10621 |
| Basic Adhesives: USD 3,000,000, ₹24.91 crore intangibles | AR FY25 lines 7816–7821; Pidilite intimation 2023-04-18 |
| Lens: 80 records, 29 simple families; all inventor lists for F01–F29 | Lens capture header and rows |
| Five consecutive Indian priorities IN202421045127–131, PCT filed 10–11 June 2025, published 2025-12-18 | Lens rows; priority numbers present in each saved WO page |
| F23 inventors, claim ranges (10–60 / 5–30 / 20–65 wt%), tin and "guanidyl containing silanes" catalysts in the claims, "release of formalin", "susceptible to water and heat exposure", "curing kinetics" quote | Saved WO2025257731A1 page; strings found verbatim |
| F18 claim 1 (≥45% w/w, Group 14 oxide, polyethyleneamine / aziridine ≥2 phr, Tg 15–35 °C); inventor M. B. Parekh; EP grant 2020-09-09; 18 publications in 10 jurisdictions | Saved EP3441434B1 page claim 1; Lens rows; CSV member count (derived) |
| Background quotes for F22, F25, F26, F27 and F28, including F27's "GS 11" hardener point and F28's claim 4 fluoroalkyl list and 5,000–70,000 g/mol | Saved WO pages; strings found verbatim |
| F26 fatty acids (soybean, linseed, dehydrated castor, tung) named in the claims, as opportunity signal 4 states | Saved WO2025257763A1 page, claims section |
| F14 15–33 h double dehydrochlorination, 1% NOx | Saved WO2011058575A1 page. The source reads "methanol,alkali and inhibitors" (no spaces); the quote is otherwise verbatim |
| F15 quote and inventors (M. B. Parekh, Mohanlal Digar) | Saved IN2013MU03712A page; Lens row 37 |
| GreyB: 127 patents, 104 granted, 86 families, 92 active; yearly applications; jurisdictions sum to 121; grants per year sum to 76; USD502873S1 "most popular" with 13 citations; modified 2026-07-22 | Live re-fetch of GreyB page |
| ERJ 2008-05-20 quotes on the Distugil plant | Live re-fetch |
| Bombay HC: suit number, judge, 2024-06-13, design 310662, ad-interim injunction | Live re-fetch of Indian Kanoon |
| CIPY 70% for ₹96.4 crore (completed 2018-02-09) and 100% for ₹60.49 crore (April 2021) | Search results citing Pidilite's exchange filing and Business Standard (direct fetch 403) |
| Momentive patent themes and example numbers (US8772422B2, US9399123B2, EP3688083B1, US10941251B2) | Saved Google XHR inventor JSON titles |

### Corrected

| Original | Problem | Fix |
|---|---|---|
| "Every Pidilite family from 1986 to 2020 names only the founders' family as inventors"; M. B. Parekh "sole inventor on 12 families" | F15 (2013) names Mohanlal Digar; Parekh is sole inventor on 11 of his 12 families (the dossier's own table says so) | Summary rewritten: 12 of 13 families founder-only; Parekh on 12, sole on 11 |
| "about 46" Momentive rows | Saved JSON shows 45 rows with a Momentive assignee, plus 3 Momentive-family rows with an individual as assignee | Exact counts given, marked derived |
| Chemistry World "described him as site leader of Momentive's India Technology Centre in Bangalore" | The article only says "from the Indian branch of Momentive Performance Materials" | Attribution corrected; site-leader title moved to third-party snippets and marked [UNVERIFIED] |
| Leadership page "not fetched directly: HTTP 404", biography from search snippet | A saved copy of the page exists in `sources/text/` with the full biography | Quotes now cited to the saved copy with line numbers |
| [UNVERIFIED] year Saxena joined Pidilite | The leadership page says "He joined Pidilite in 2018" | Lead marked resolved |
| GreyB "peak of 15–18 filings a year in 2016–2019" | 2018 had 6 | Reworded to 2016, 2017 and 2019 |
| Bombay HC order "notes a Pidilite patent application … filed 28 September 2018" | The 28 Sep date is Pidilite counsel's submission (para 16); the court's own recital (para 49) says 20 Sep 2018 | Both dates and attribution given |
| "Pidilite enforces packaging and design IP actively" | Generalised from one case | Softened to one documented case |
| Pidilite Innovation Centre called "Singapore R&D subsidiary" | The AR does not describe its activity | Marked as inferred from the name [UNVERIFIED] |
| "JV and partner companies" for ICA Pidilite, Litokol, Grupo Puma, Tenax | AR FY26 lines 4358–4362 classify all four as "Subsidiary" | Label corrected |
| "Pidilite licenses its own formulations within the group" | The AR says royalty and know-how, not formulations | Marked derived and reworded |
| Basic Adhesives asset list attributed to one quote | The company intimation and Bar & Bench lists differ; "know-how" appears only in Bar & Bench; "New Jersey" not confirmed | Both lists quoted with attribution; location marked [UNVERIFIED] |
| Lead: PU technology and Basic Adhesives may be one transaction | AR FY25 lines 2562–2568 list a separate "adhesives for leather applications" import in 2023-24 | Lead updated with that evidence (derived) |
| BloombergQuint as the only Araldite source | The domain did not resolve on 2026-12-02 | Business Standard URL added |

### Not re-verifiable on 2026-12-02 (left as stated, flagged)

- Google Patents "assignee=Pidilite returned 32 families": the saved JSON confirms 82 results; the family count was not re-derived.
- The CIPY quote "using polyurethanes, epoxies, polyurea and polyaspartic polymers": Business Standard returned 403; only a CB Insights search snippet corroborates it.
- The Huntsman trademark licence for the Middle East, Africa and ASEAN: seen only in search summaries of the press release.
- Chemistry assignments in sections 4 and 7 and in the opportunity signals (for example "2,3-DCB is a comonomer used in polychloroprene", or alkoxysilane hydrolysis and allylic C–H BDEs as the controlling steps) are general chemistry reasoning, not statements in the patents. They are already labelled derived or interpretive.
