# Scimplify: People and Organisation

Stream: people and organisation. Compiled 2026-12-11. All facts carry a source and an as-of date. Local copies of fetched pages are under `sources/text/people-*.txt` and `sources/api/people-keka-active-jobs-2026-12-11.json`, and the fact table is `data/people.csv` (62 rows, one fact per row; 2 rows added during verification).

Evidence labels used below:

- **Company**: Scimplify's website, its job board, or a press release.
- **Founder claim**: a founder speaking in an interview. These are claims, not verified facts.
- **Press**: a journalist's own reporting.
- **MCA aggregator**: Qorpiq, Tofler, Zaubacorp, Tracxn or Inc42 data derived from Ministry of Corporate Affairs filings. The official MCA21 portal was not accessed.
- **Third-party snippet**: a search-result snippet or a WebFetch digest of a page that blocks download (LinkedIn, theorg, village.ai, RocketReach). These are the weakest evidence.
- **(derived)**: my own arithmetic. **[UNVERIFIED]**: not supported by any source I fetched.

The brief's framing checks out: the brand Scimplify is the legal entity **Cocreate Global Technologies Private Limited**, incorporated in Karnataka on 22 Sep 2023 (MCA aggregator: Qorpiq, `sources/text/people-third-party-snippets.txt` [3]; Tofler and Zaubacorp agree, `sources/text/corpfin-tofler-cocreate.txt`, `corpfin-zauba-cocreate.txt`).

## 1. Summary

- **There are four co-founders, and none of the three with a public background is a chemist.** Sachin Santhosh (IIT Madras materials science, then Credit Suisse, OfBusiness and Bizongo), Salil Srivastava (MBA from MANAGE Hyderabad, ITC, then head of Zetwerk's chemicals vertical), Dheeraj Dhingra (IIM Bangalore, Zetwerk Middle East and Southeast Asia) and Hersh Manek. Manek first appears as a co-founder in October 2026 coverage, and I found no public background for him. The three original founders' expertise is B2B commerce and supply-chain operations. Chemistry depth was hired in.
- **Much of the company's DNA comes from Zetwerk's chemicals business.** Srivastava, Dhingra and the agrochemicals CEO Sudheer Kumar all came from Zetwerk's chemicals or pesticides work. Srivastava was a director of Zetchem Supply Chain Services from July 2022 to March 2023, six months before Cocreate was incorporated. Zetchem's other directors are Srinath Ramakkrushnan, whom Series B coverage names as a Zetwerk founder, and Ankit Fatehpuria, whose Zetwerk role is [UNVERIFIED]. Zetwerk founders Amrit Acharya and Srinath Ramakkrushnan are also named as angel investors in Scimplify (Entrepreneur India, 2025-03-13, `deals-entrepreneur-seriesB-2025-03-13.txt:18`).
- **Formal governance is thin.** Only two directors are registered: Santhosh and Srivastava, both whole-time directors. Aggregators show no investor nominee director, even after about $80M of equity. Founders hold 29.8%. Srivastava alone holds 19.4%, the largest individual stake (Inc42 / Mint citing Tracxn, as of 17 Jul 2026).
- **Headcount figures conflict.** They run from about 150 (Mar 2025) to about 340 people including about 70 scientists (Oct 2026). TechCrunch states the 340 figure without attribution, so it is probably company-supplied. Job-ad boilerplate and Inc42 say 426–450+. The gap probably reflects plant or contract staff, but that is not confirmed.
- **The org is built around category business heads.** There are vertical heads (agro, fertilizer, dyes, oleochemicals, flame retardants, water treatment, rare metals and others) on top of shared functions: Integrated Manufacturing (the contract-manufacturing network), Sourcing, R&D, Quality and EXIM. Of 113 open roles on 2026-12-11, 11 are in R&D, and 9 of those are at Attibele, Karnataka. Attibele is the address the company gives for its "Scimplify center for innovation - Bangalore" (`sources/text/services-site-research.txt`). **None of the 113 mention computational chemistry, DFT, quantum chemistry, in-silico methods or cheminformatics** (derived count over the job JSON).
- **The technical buyers for DeepRealm sit in two places.** The first is the R&D organisation: VP of R&D Dr. Ramasubramanian Shanmuganathan (company /research page), a "Chief Scientist" whom third parties name inconsistently, the Agro R&D group lead (an open role) and the R&D Program & Commercialization manager who prices customer-funded CDMO work. The second is the agro business under CEO Sudheer Kumar, which runs a CSIR-IICT research MoU with Dr. Prem Kumar. The founder who "leads R&D" is Sachin Santhosh (Forbes India, 28 Oct 2025).

## 2. Founders

### 2.1 Founder table

| Founder | Current remit (latest source) | Education | Prior roles | Domain | MCA director? |
|---|---|---|---|---|---|
| Sachin Santhosh | Leads US and Japan markets and R&D (Forbes India, 2025-10-28); company spokesperson in most coverage | IIT Madras, engineering, "specializing in material science" (Entrepreneur India, 2026-02-28) | Credit Suisse investment banking; about 8 years at early-stage B2B startups, including OfBusiness (polymers, textiles, packaging) and Bizongo; director of RemAssis Solutions Pvt Ltd from Feb 2022 to Aug 2023 | Finance, then B2B commerce. Materials-science degree, but no chemistry industry role found | Yes, whole-time director, DIN 09487893, since 22 Sep 2023 |
| Salil Srivastava | Oversees customer relationships in India (Forbes India, 2025-10-28); hosts industry webinars | MBA, MANAGE Hyderabad (Forbes India) | Began at ITC Limited (Hans India, 2024-08-09); launched and scaled Zetwerk's chemicals vertical to $20M revenue (Forbes India); "Director and Business Head" Dec 2019 to May 2023 (third-party snippet: ZoomInfo/RocketReach); director of Zetchem Supply Chain Services Pvt Ltd from Jul 2022 to Mar 2023 | Agri-business and chemicals trading/operations | Yes, whole-time director, DIN 08760481, since 22 Sep 2023 |
| Dheeraj Dhingra | Drives international expansion (Forbes India); LinkedIn headline snippet says he leads the Americas business (third-party snippet) | IIM Bangalore (Forbes India) | Zetwerk, "experience across the Middle East and Southeast Asia" (Forbes India); additional director of Unbranded Global Technology Pvt Ltd from Mar 2022 to Dec 2023 | B2B commerce and international sales | No |
| Hersh Manek | Runs "Global Supply, Critical Metals, Quality and our new-metals bets" (company job posting, published 2026-12-03) | Not found | Not found | Not found | No |

Sources: Forbes India, "How three founders built Scimplify to fill India's chemical supply gap", 2025-10-28, https://www.forbesindia.com/article/enterprise/startups/how-three-founders-built-scimplify-to-fill-indias-chemical-supply-gap/2988300/1 (`sources/text/people-forbesindia-2025-10-28-three-founders.txt`, lines 60–75). Entrepreneur India, 2026-02-28, https://india.entrepreneur.com/entrepreneurs/chemistry-of-systematic-scaling (`people-entrepreneur-2026-02-chemistry-of-systematic-scaling.txt:73`). Hans India, 2024-08-09 (`people-hansindia-898227.txt:177`). TechCrunch, 2025-03-12 (`people-techcrunch-2025-03-12-series-b.txt:143`). Qorpiq director pages (`people-third-party-snippets.txt` [4], [5], [8]). Keka job feed (`sources/api/people-keka-active-jobs-2026-12-11.json`, "Chief Of Staff - Global Supply").

Key verbatim quotes:

- Forbes India, 2025-10-28: "Santhosh is an alumnus of Indian Institute of Technology Madras, while Dhingra is a graduate from Indian Institute of Management Bangalore and Srivastava has an MBA from MANAGE Hyderabad."
- Forbes India, 2025-10-28: "Santhosh leads the US and Japan markets along with R&D."
- Keka job posting "Chief Of Staff - Global Supply", 2026-12-03: "Reports to: Hersh Manek, Co-Founder ... the Co-Founder who runs Global Supply, Critical Metals, Quality and our new-metals bets."

### 2.2 How many founders, and when did Manek join?

The founder list has changed over time:

| Source and date | Founders named |
|---|---|
| Inc42 and Hans India, Series A, 2024-08-08/09 | Santhosh, Srivastava |
| TechCrunch, Series B, 2025-03-12 | Santhosh, Srivastava, Dhingra |
| Forbes India, 2025-10-28 | "three co-founders": Santhosh, Srivastava, Dhingra |
| Entrepreneur India, 2026-02-28 | "Co-founders: 3" |
| Economic Times, 2026-03-26 | Santhosh, Srivastava, Dhingra |
| Mint, Inc42, Global Venturing, Open, 2026-10-14 onward | Santhosh, Srivastava, Dhingra, **Manek** |

Interpretation: Manek most likely joined, or was given the co-founder title, between March and October 2026, when the company's critical-metals push began. That is an inference; no source dates his arrival. Inc42's company page still lists only Santhosh and Srivastava as "Founder" (Inc42 people page, fetched 2026-12-11), and Tracxn lists three founders.

### 2.3 Origin story (founder claim)

Forbes India (2025-10-28) traces the idea to a 2022 US trip by Santhosh. A pharma executive needed an intermediate that a Hyderabad factory could make: "There were plenty of underutilised factories in India ... The problem wasn't supply, it was trust and scalability." (`people-forbesindia-2025-10-28-three-founders.txt:49-60`).

Forbes US, via Forbes Argentina's translation (2025-03), says the founders first tried a pure marketplace and abandoned it. In Spanish: "Nos dimos cuenta rápidamente de que, en el sector químico, los clientes buscan profundidad y experiencia técnica ... De lo contrario, simplemente serías un comerciante más." In English: "We quickly realised that in chemicals, customers look for technical depth and expertise ... Otherwise you would just be one more trader." (`people-forbesargentina-2025.txt:105`). This is the clearest founder statement of why they hire scientists rather than run a marketplace.

### 2.4 The Zetwerk lineage (MCA aggregator data)

| Entity | CIN | Link to Scimplify people | Dates | Source |
|---|---|---|---|---|
| Zetchem Supply Chain Services Pvt Ltd | U24100KA2022PTC163875 | Srivastava, director. Current directors (Tofler): Srinath Ramakkrushnan (named as a Zetwerk founder in Series B press, `deals-entrepreneur-seriesB-2025-03-13.txt:18`) and Ankit Fatehpuria (Zetwerk role [UNVERIFIED]; Tofler infers the Zetwerk link only from directorships) | Srivastava from 2022-07-15 to 2023-03-31 | Qorpiq ([5]); Tofler (`competitors-zetchem-tofler.txt`) |
| Unbranded Global Technology Pvt Ltd | U72900KA2022PTC156374 | Srivastava (promoter, in office), Dhingra (additional director), Ankit Fatehpuria (promoter) | Incorporated 2022-01-06; Dhingra from 2022-03-03 to 2023-12-13 | Qorpiq ([7], [8]) |
| Zwittor Manufacturing Pvt Ltd | U20119TS2023PTC174496 | Srivastava, director | From 2023-06-30; struck off | Qorpiq ([5]); Zaubacorp (`corpfin-zauba-zwittor.txt`) |
| Foodsource Agro Pvt Ltd | U51909UP2020PTC129426 | Srivastava, individual promoter | From 2020-06-12 | Qorpiq ([5]) |
| RemAssis Solutions Pvt Ltd | U93090HR2020PTC087225 | Santhosh, director | From 2022-02-02 to 2023-08-16 | Qorpiq ([4]) |
| Scimax Agrosciences Pvt Ltd | U20219KA2025PTC211766 | Directors Srivastava and Sudheer Kumar (DIN 11410339); Santhosh listed as "Non-Individual Subscriber" | Incorporated 2025-12-05 | Qorpiq ([6]) |

What the table shows:

- Scimplify's core operators came out of Zetwerk's chemicals effort, and some links to Zetwerk people persist (Unbranded Global Technology still lists Fatehpuria and Srivastava). Zetwerk founders Amrit Acharya and Srinath Ramakkrushnan are named as personal angel investors in Scimplify (Series B coverage, 2025-03-13, `deals-entrepreneur-seriesB-2025-03-13.txt:18`). No cap-table source lists Zetwerk the company, so whether it has a corporate economic interest is unknown.
- Scimax Agrosciences is a new chemicals-manufacturing company that shares Scimplify's founders and agro CEO. It is probably an agro operating subsidiary or a plant-holding vehicle [UNVERIFIED]. The "Non-Individual Subscriber" label suggests a corporate subscriber, possibly Cocreate, but Qorpiq shows no holding company.
- Tracxn credits Santhosh with founding "Scimplifi and RemAssis" (`people-tracxn-scimplify-profile.txt:189`). "Scimplifi" looks like an alternate spelling of the same company: the village.ai snippet dates a Chief Scientist role at "Scimplifi" from Dec 2023. CB Insights keeps separate "scimplifi" and "scimplify" pages, which were not readable (HTTP 403).

## 3. Board, shareholding and investor people

### 3.1 Board

- **Two directors:** Sachin Santhosh and Srivastava Salil Kumar, both whole-time directors. Qorpiq: "no director has left the board since incorporation" ([3]). Tofler and Zaubacorp agree. Tracxn: "Scimplify's board has 2 active members" (`people-tracxn-scimplify-profile.txt:194`). As of 2026-12-11.
- **No investor nominee directors appear** in aggregator data, even after rounds led by Omnivore, Bertelsmann, Accel and Hitachi Ventures. Investors may hold observer seats or contractual rights that MCA director lists do not show. That cannot be confirmed without the Articles or shareholder agreements.
- **No advisory board** is published. Dr. Javed Iqbal appears on the About and /research pages under "Top Innovators of our R&D Team", with no title (§5.2).

### 3.2 Shareholding (MCA-derived, aggregator)

| Holder | Stake | As of | Source |
|---|---|---|---|
| Founders combined | 29.8% (Tracxn: 29.79%) | 2026-07-17 | Mint, 2026-10-14, citing MCA via Tracxn (`people-mint-2026-10-14-hitachi.txt:166`); Tracxn (`people-tracxn-scimplify-profile.txt:375`) |
| Salil Srivastava | 19.4% | 2026-07-17 | Inc42 cap table ([2]) |
| Sachin Santhosh | about 10.4% (derived: 29.79 − 19.4, assuming he is the only other founder shareholder, as Tracxn's founder rows imply) | 2026-07-17 | derived |
| 3one4 Capital | 15.2% | 2026-07-17 (Mint gives no date; the date is from the Tracxn and Inc42 cap tables) | Mint |
| Accel | 13.7% | 2026-07-17 (same caveat) | Mint |
| ESOP pool | 6.4% | 2026-07-17 | Inc42 ([2]); Tracxn 6.41% |
| Funds combined | 63.6–63.7% | 2026-07-17 | Tracxn / Inc42 |

Neither Dhingra nor Manek appears as a separate founder shareholder in the Tracxn rows I could read. They may hold ESOPs or unlisted shares [UNVERIFIED]. The 17 Jul 2026 filing comes before the October announcement, so it may reflect only the first tranche of the Hitachi-led round (Tracxn lists a round on 2026-07-17; another stream covers the deal mechanics).

### 3.3 Named investor-side people

| Person | Firm and title | Round | Quote and source |
|---|---|---|---|
| Radhika Ananth | Managing Director, India, Hitachi Ventures | Lead, Oct 2026 strategic / "Series C" round | "Specialty chemicals demand has outgrown the models built to serve it." (Mint, 2026-10-14) |
| Rachit Parekh | Accel. "Principal" in Mar 2025 (Forbes US / Argentina; `deals-entrepreneur-seriesB-2025-03-13.txt:16`), "partner" by Oct 2026 (Mint) | Co-lead, Series B (Mar 2025) | "In the 18 months since our initial investment, Scimplify has grown from serving 600+ customers across 16 countries to ... 1,000+ customers across 40+ countries." (Mint) |
| Rohit Sood | Partner, Bertelsmann India Investments | Series A participant; Series B co-lead | Cites "setting up an advanced R&D facility in Hyderabad" (`deals-entrepreneur-seriesB-2025-03-13.txt:17`) |
| Mark Kahn | Managing Partner, Omnivore | Lead, Series A (Aug 2024) | (Hans India, 2024-08-09, `people-hansindia-898227.txt:180`) |

Law firm: Argus Partners (partners Ankit Guha and Vallishree Chandra) acted on the $25M Series C for the company: "Argus Partners advised Scimplify on this fundraise." (Bar & Bench, 2026-10-31, `people-barandbench-argus-series-c.txt:61`).

## 4. Leadership below the founders

### 4.1 Confirmed by company or press

| Person | Role | Background | As of | Source |
|---|---|---|---|---|
| Sudheer Kumar | CEO – Agro Chemicals (previously Business Head, agrochemicals); director of Scimax Agrosciences | B.Sc Agriculture (Dr. PDKV); PGDM agri-business (MANAGE Hyderabad); leadership training at IIM Kozhikode; Sumitomo Chemical India (herbicides); TGI Group (global BD); Zetwerk Pesticides Division | Appointed 2025-11-28 | Krishi Jagran, 2025-11-28 (`people-krishijagran-2025-11-agro-leadership.txt`); Entrepreneur India TechShow bio (`people-entrepreneurindia-techshow-sudheer.txt:101-103`) |
| Harshwardhan Pathak | India Business, Agro unit (Inc42: AVP, Agrochemical) | — | 2025-11-28 | Krishi Jagran |
| Tajender Chawla | Growth & Strategy, Agro unit | — | 2025-11-28 | Krishi Jagran |
| Mohanish Dusariya | Fertilizer Business, Agro unit (Inc42: AVP & Business Head, Fertilizer) | — | 2025-11-28 | Krishi Jagran |
| Sunil Bishnoi | International Business, Agro unit | — | 2025-11-28 | Krishi Jagran |
| Dr. Prem Kumar | R&D leader. Listed on the company's /research page under "Top Innovators of Our R&D Team" as "spearheading key research projects"; co-led the Scimplify team at the CSIR-IICT agrochemicals meet where the MoU was signed. A third-party snippet (village.ai) lists him as Chief Scientist, Hyderabad, since Dec 2023 | Company: "specializes in the synthesis of biologically active natural products, multi-step reactions, and the design of novel chemical entities. With 20+ patents and 8 publications" (company claim) | 2026-04-28 (MoU article); 2026-12-11 (site) | Krishi Jagran (`people-krishijagran-csir-iict-partnership.txt:226`); https://www.scimplify.com/research (`sources/text/opmodel-site-research.txt:63-64`) |
| Dr. Ramasubramanian Shanmuganathan | **VP of R&D** (company /research page: "VP of R&D at Scimplify"); RocketReach snippet agrees on Vice President | Company: "three decades across five industries ... ultra-pure indium, tantalum and titanium organometallics for semiconductors to polymerisation catalysts and steroid APIs" (company claim) | 2026-12-11 | https://www.scimplify.com/research (`sources/text/opmodel-site-research.txt:66-67`); third-party snippet |
| Pallavi Mishra | Head of Human Resources | Not found | Snippet dates the move to Oct 2024 | CXO Drive headline (body not retrievable) |

The Krishi Jagran restructuring note reports, in indirect speech, that "Scimplify stated" the new framework "brings clear accountability, efficient coordination, and faster execution across India operations, fertilizers, growth initiatives, and international business."

### 4.2 From aggregators or snippets only (low confidence)

| Person | Title claimed | Source |
|---|---|---|
| Prasad Narasimhulu Chandala | "CXO (Chief Scientist)" | Inc42 people page, fetched 2026-12-11 |
| Dr. Ravi Ponniah | Chief Scientific Officer, Bangalore | theorg.com snippet (page returns 403) |
| Madan Dosapati | Head of Production, Hyderabad | LinkedIn snippet |
| Piyush Nathani | Cluster Head, CMO, Integrated Manufacturing | Inc42 |
| Ramakrishna Sadaram | AVP, International Business | Inc42 |
| Mohammad Salman | Assistant Vice President | Inc42 |
| Rahul Ratan | Vice President, International Business | RocketReach snippet |
| Aseem Kumar | Head of Business Strategy, Gurugram (from Jul 2024) | RocketReach snippet |
| Ashok Singh | Business Head – Essential Oils | CXO Drive snippet |

Three different people are named as the top scientist by third parties: Prem Kumar (village.ai), Prasad Chandala (Inc42) and Ravi Ponniah (theorg). The company itself publishes no CSO or CTO title. The most senior R&D title it does publish is "VP of R&D", for Dr. Ramasubramanian Shanmuganathan (/research page, fetched 2026-12-11). The third-party titles may refer to different periods, sites (Hyderabad vs Bengaluru) or business units [UNVERIFIED]. This matters for DeepRealm because it is the most likely technical buyer.

### 4.3 Not found

- No named **US, Europe or Japan country head** beyond Dhingra (Americas, snippet) and Santhosh (US and Japan, Forbes India). The US hiring is all individual-contributor BD roles (§6).
- No named **CTO or head of Scinode engineering**. "Engineering Lead" and "Software Engineering Lead" are open roles.
- No named **CFO**. The finance roles open are business finance, factory finance, payroll, and supply-chain-finance and NBFC relationships.
- No named **head of quality or regulatory**. "Head of Compliance & Regulatory" is open, posted 2026-10-30. Per the Keka posting, Quality reports into Manek's remit.

## 5. R&D organisation (the technical buyers)

### 5.1 Size, sites and spend

| Metric | Value | As of | Evidence type | Source |
|---|---|---|---|---|
| Scientists | "more than 50 scientists in two labs" | 2025-03 | Founder or company claim via Forbes US | `people-forbesargentina-2025.txt:103` |
| Scientists | "over 50 scientists" | 2025-10-28 | Press (Forbes India) | `people-forbesindia-2025-10-28-three-founders.txt:60` |
| Scientists | "roughly 70 scientists" out of about 340 staff | 2026-10-14 | Founder claim (TechCrunch) | `people-techcrunch-2026-10-14-hitachi-round.txt:157` |
| R&D sites, 2024 | "research labs in Genome Valley" (Hyderabad) | 2024-08-09 | Company press release | `people-hansindia-898227.txt:181` |
| R&D sites, 2026 | Bengaluru, Hyderabad and Gujarat; a new Bengaluru lab costing about ₹15 crore | 2026-07-09 | Founder claim (BusinessLine) | `people-businessline-2026-07-09-doubling-revenue.txt:280` |
| R&D spend | ₹25–30 crore a year, expected to rise to ₹30–40 crore next year, aimed at advanced materials, rare earths and critical metals | 2026-07-09 | Founder claim | same |
| Open R&D roles | 11, nine of them located in Attibele, Karnataka | 2026-12-11 | Company job board (derived count) | Keka JSON |

The company's /research page gives the address of "Scimplify center for innovation - Bangalore" as Attibele Hobli, Anekal, Karnataka 562106 (`sources/text/services-site-research.txt`). So the Attibele R&D roles are at a company R&D centre. That this centre is the new ~₹15 crore lab BusinessLine mentions remains an inference [UNVERIFIED].

Quote (BusinessLine, 2026-07-09): "It recently invested about ₹15 crore to establish a new R&D laboratory in Bengaluru and currently spends ₹25-30 crore annually on R&D across facilities in Bengaluru, Hyderabad and Gujarat."

### 5.2 Named R&D seniors

The /research page (fetched 2026-12-11, `sources/text/opmodel-site-research.txt:58-67`) shows three people under "Top Innovators of Our R&D Team": Dr. Javed Iqbal, Prem Kumar and Dr. Ramasubramanian Shanmuganathan, each with a short bio. Shanmuganathan is titled "VP of R&D", and Prem Kumar is described as "spearheading key research projects" (see §4.1). The saved About-page text shows only Iqbal's entry. Iqbal's text reads: "With an illustrious professional career spanning over 35+ years, Dr. Iqbal's contributions to innovative drug discovery, organic synthesis, and medicinal chemistry have been integral in transforming Dr. Reddy's into a powerhouse in the pharmaceutical industry." (`people-scimplify-about-us.txt:64-68`). The page does not say whether he is an employee, adviser or consultant.

### 5.3 What R&D does, according to the job descriptions (company, Keka, 2026-12-11)

- **Two funding streams.** The R&D Program & Commercialization role (posted 2026-10-16) manages "customer-funded CDMO engagements and internally funded strategic R&D initiatives". It owns "lead evaluation, technical coordination, costing, and quotation management". This role is effectively the gatekeeper that prices development work for Scimplify's customers.
- **Agro and pharma process chemistry.** Open roles include Group Lead-Agro (M.Sc/Ph.D organic chemistry, 10+ years, "Drive technology transfer and scale-up from lab to pilot plant"), Research Chemist – Agro, R&D Chemist – Agro and Research Chemist – Pharma. The pharma and agro chemist roles describe "process optimization, and scale-up of pharmaceutical intermediates and APIs".
- **Polymers and materials.** Principal Scientist and Research Chemist roles in Speciality Polymer.
- **Metallurgy** (these roles are filed under Procurement & Sourcing and Integrated Manufacturing, not under the R&D department). Senior Manager / General Manager – REE Metallurgy (Ph.D or M.Tech; reviews "impurity profiles"), Junior Metallurgist, and a QC Manager for critical metals (ICP-MS, XRF; "trace impurity analysis").
- **Regulatory is meant to shape route choice.** The Head of Compliance & Regulatory posting asks the hire to "Embed regulatory thinking into R&D, route selection, process development and scale-up from the start."
- **No computational chemistry.** Across all 113 active postings: 0 mention "computational", "DFT", "quantum", "in silico", "molecular modelling" or "cheminformatics"; 0 mention "calorimetry" or "RC1"; "process safety" appears twice; "route scouting" appears in 27, mostly in the boilerplate (derived, `sources/api/people-keka-active-jobs-2026-12-11.json`).
- **The digital and AI work is Scinode** (orchestration and agents). One marketing role asks the hire to "Translate AI capabilities and agentic workflows into tangible business value". The Engineering Lead posting asks for "Exposure to AI/ML or data-heavy platforms".

## 6. Organisation size, growth and hiring footprint

### 6.1 Headcount over time

| As of | Headcount | Evidence type | Source |
|---|---|---|---|
| 2024-08 | about 85 (derived: 236 ÷ 2.78, from Tracxn's "+178%" year on year) | derived from aggregator | `people-tracxn-scimplify-profile.txt:214` |
| 2025-03-12 | 150 | Company figure via TechCrunch | `people-techcrunch-2025-03-12-series-b.txt:145` |
| 2025-08-31 | 236 | Aggregator (Tracxn) | same Tracxn file |
| 2026-02-28 | 260 | Press fact sheet (Entrepreneur India) | `people-entrepreneur-2026-02-chemistry-of-systematic-scaling.txt:105` |
| 2026-05-01 | 248, legal entity only | Aggregator (Tracxn) | `people-tracxn-scimplify-profile.txt:152` |
| 2026-10-14 | about 340, including about 70 scientists | Company figure via TechCrunch (stated without attribution) | `people-techcrunch-2026-10-14-hitachi-round.txt:157` |
| 2026-12-03 | "450+ strong team" | Company job-ad boilerplate | Keka JSON |
| 2026-12-11 | about 426 (+4.67% over 90 days) | Aggregator (Inc42) | `people-third-party-snippets.txt` [1] |

How to read the series:

- Job-ad boilerplate is unreliable. The same feed carries "250+", "300+", "400+" and "450+" in postings with overlapping dates, because old ads are not edited.
- The best-supported trajectory is about 150 (Mar 2025) to about 340 (Oct 2026), roughly 2.3x in 19 months (derived).
- The 426–450 figures may include plant and contract staff. Open postings include a factory HR role ("Assistant Manager -HR (Factory)", filed under the Agro Chemical department, posted 2026-12-02) and a factory-finance role, both at **Halol, Gujarat**. A second factory-finance role, "Associate - Factory Finance", is located in Pune. The factory HR role covers the "Factories Act" and "Contract labour management", which points to a plant Scimplify operates, not just a partner site [UNVERIFIED]. TechCrunch reported in Mar 2025 that the company was "considering acquiring one or two chemical factories" (`people-techcrunch-2025-03-12-series-b.txt:147`).
- Revenue per employee (derived, using founder-claimed figures): about $200M annualised run rate ÷ about 340 people ≈ $0.59M per head (Oct 2026). FY25 (year to 31 Mar 2025) revenue of ₹204.3 crore (Mint, citing Tracxn/MCA; Mint does not say whether this is operating or total revenue) ÷ 150 people (Mar 2025) ≈ ₹1.4 crore per head (₹1 crore = ₹10 million). My interpretation, not checked against a sourced benchmark: both ratios look high for a manufacturer and closer to a trading-heavy business.

### 6.2 Open roles by function (Keka feed, 113 roles, fetched 2026-12-11; derived counts)

| Department (as labelled) | Roles | Notes |
|---|---|---|
| Integrated Manufacturing | 20 | Managing the contract-manufacturing network: "Contract Manufacturing Heads", partner development (India GM and Manager), QC/QA, production chemists who travel to partner factories, product commercialisation in Gujarat, hydrometallurgy, critical metals |
| International Business | 15 | 11 US-located Senior BD Manager roles (Boston, Atlanta, Los Angeles, Chicago, Florida, Frankston TX, New Jersey ×2, Newark ×3); rare-earths sales |
| R&D | 11 | Attibele-heavy; agro, pharma, polymer, R&D programme management |
| New Businesses | 10 | Business Heads for Textile, Essential & Natural Oils, Biofuels, Paper & Pulp, Water Treatment, Oil & Gas; AGM BD for Aerospace & Defence; scrap sourcing; Head of Compliance & Regulatory |
| Procurement & Sourcing | 6 | Global sourcing AGM; REE metallurgy GM |
| Value Chain | 6 | Category heads for phenol and for oleochemicals and lubricants |
| Food & Nutrition, BPC, Feed & Beverages, Flame Retardants, Dyes & Pigments, Oleo, Pharma, Agro, Rare Metal | 19 combined | Vertical business heads and BD |
| Finance, Accounts, Factory Finance | 6 | Includes "Supply Chain Finance & NBFC Relationships" |
| Strategy, Tech, IT, Marketing, Operations, EXIM, Logistics, Supply Chain, Quality, Admin, Other | 20 combined | Scinode engineering lead; trade compliance for rare earths |

Location count (job-location entries; some roles list several cities): Bengaluru/Bangalore 70, Hyderabad 13, Mumbai 10, Attibele 9, Vadodara 7, Delhi 5, other Gujarat 6 (including Halol 2), US 12 entries across 8 location labels (11 of them International Business BD roles, plus one US logistics and customs role in Frankston, TX), and single entries for Pune, Lucknow (2), Gurugram (2) and Visakhapatnam (derived from the JSON). The earliest active posting dates from 2025-08-14 and the latest from 2026-12-11.

Structural read: the organisation is a **matrix of category P&L owners** ("Business Head – X", "Category Head – Y") over **shared execution functions**: Integrated Manufacturing, Sourcing, Quality, R&D and EXIM. This is the OfBusiness/Zetwerk pattern the founders came from. A "Manager – International Business" posting describes the career path: "Your first two years are spent learning our chemistry, our plants, our customers and our markets. If you're good, you're running a category or a region within five."

### 6.3 Offices and teams

- **Aug 2024:** "offices in Bengaluru, Hyderabad, Delhi, and Dubai, and research labs in Genome Valley" (company release via Hans India).
- **Mar 2025:** subsidiaries in Dubai and Indonesia; planning US and Japan (TechCrunch).
- **Feb 2026:** "We set up offices and entities in the US, Japan, Dubai, and Indonesia, with teams on the ground." (Santhosh, Entrepreneur India, line 89).
- **Jul 2026:** offices and teams in the US, Japan, UAE and Indonesia, "besides a sourcing operation in China"; plans for Europe and Latin America (BusinessLine).
- **Oct 2026:** "Most of its workforce is based in India, though it also has local teams in the U.S., Japan, Indonesia, and the UAE." (TechCrunch).
- **Employer ratings:** Glassdoor shows 4.3/5 from 59 reviews and 91% would recommend, but its size field is stale ("1 to 50 Employees") (`people-glassdoor-scimplify-overview.txt`, fetched 2026-12-11). The Careers page says "Great Place To Work® Certified" (`people-scimplify-careers.txt:32`; company claim, certification not independently checked).

## 7. Founders' public statements on strategy

All entries below are founder claims, not verified facts.

| Date | Speaker | Topic | Verbatim | Source |
|---|---|---|---|---|
| 2024-08-09 | Srivastava | Underused Indian capacity | "The backbone of Indian specialty chemical manufacturing are mid-sized factories that have built in-depth, chemistry specific expertise over decades. However, there is significant available capacity to double the national output in the next 5 years" | Hans India (`people-hansindia-898227.txt:179`) |
| 2025-03-18 | Santhosh | Asset-light thesis | "This creates a paradox: excess capacity alongside supply shortages. We've flipped this model, connecting our scientific teams with hundreds of manufacturing plants" | Chemical Weekly (`people-chemicalweekly-1276.txt:29`) |
| 2025-03-18 | Santhosh | China+1 | "US customers previously locked into Chinese supply chains for critical specialty chemicals are now accessing superior alternatives from India" | Chemical Weekly (line 30) |
| 2025-03-12 | Santhosh | Owning factories | Considering "acquiring one or two chemical factories to unlock new kinds of customers and regulated markets" (paraphrase by TechCrunch) | TechCrunch (`people-techcrunch-2025-03-12-series-b.txt:147`) |
| 2025-10-28 | Santhosh | AI | "One investor told me, 'I only want to invest in two kinds of companies—AI-first or AI-proof.' We were the latter" and "We are also using it to predict which materials could substitute others in the future." | Forbes India (line 106) |
| 2025-10-28 | Santhosh | India's position | "India is the only country after China that can provide that kind of scale. So now India has a seat at the table." | Forbes India |
| 2025-10-28 | Santhosh | Speed | A flame retardant cut off by Chinese export restrictions was re-sourced, a "new production technology" developed, and a factory scaled "all within three months. Normally, shifting production like that would take at least two years" | Forbes India |
| 2026-02-28 | Santhosh | Profitability | "At an operational level, we've been running at breakeven for the last six months ... we expect to break even in the next six months" | Entrepreneur India (line 95) |
| 2026-07-09 | Santhosh | Sector shift | "Energy, AI, defence, battery chemicals, semiconductors and critical metals have become the breakout sectors for us ... less than 10 per cent of revenue six months ago but today contribute nearly 40 per cent." | BusinessLine (line 278) |
| 2026-07-09 | Santhosh | Funding and IPO | Prefers strategic partnerships to a venture round; IPO "over the next two to three years" (paraphrase); "profitable over the past four months" excluding R&D | BusinessLine (line 282) |
| 2026-10-14 | Santhosh | Scinode agents | "Each of these agents is basically solving for what [a customer] would want, working backward from the customer's requirement" | TechCrunch (line 137) |
| 2026-10-14 | Santhosh | Profitability and scale | About $200M annualised run rate; "EBITDA-positive for the past two months and expects to turn profitable after tax this month" (TechCrunch paraphrase) | TechCrunch (line 147) |
| 2026-10-14 | Santhosh | Strategic investors | "The investors are strategic investors who are also our customers. These include Hitachi, Teknor Apex, and Henkel." | Mint |

Consistency check: the profitability claims move from "breakeven at an operational level" (Feb 2026), to "profitable over the past four months excluding R&D" (Jul 2026), to "EBITDA-positive for the past two months" (Oct 2026). These are three different metrics, each defined differently. None is audited. The latest statutory figure available to this stream is an FY25 (year to 31 Mar 2025) loss of ₹25.4 crore, as reported by Mint citing MCA data via Tracxn. The filing itself was not seen.

Hosted events (company, `people-scimplify-labs.txt:192-202`):

- **2024-12-24 webinar, "How to Synergize the Pharmaceutical Ecosystem in India".** Host: Santhosh. Speakers: Dr. J.S. Yadav, Dr. Sudhir Kumar Singh, Prof. Malla Reddy, Dr. Srinivas Oruganti, Dr. D.S. Reddy, Dr. Rakeshwar Bandichhor. The page gives no affiliations.
- **2025-08-06 webinar, "Rethinking India's Role in Chemical Supply Chains".** Host: Srivastava. Speakers: Mitesh Gangar (Aarti Industries) and Nirjhar Negi (IMCD Group).

Hosting senior Hyderabad pharma and process-chemistry figures shows where the founders source scientific credibility.

## 8. Patents and publications

Not done. The web-search budget for this session ran out before a Google Patents search for the assignee "Cocreate Global Technologies" or "Scimplify" could be made. Running a patent search through curl would have circumvented that limit, so I did not. No patent or paper by Scimplify staff turned up incidentally in any source fetched. See Gaps.

## What this teaches about the business model

1. **The founding team is an operator team, not a science team.** All three original founders come from Indian B2B commerce platforms (OfBusiness, Bizongo, Zetwerk) plus finance (Credit Suisse) and agri-business (MANAGE). Their stated insight came from operations ("The problem wasn't supply, it was trust and scalability"). The science is hired: about 50 scientists in 2025, about 70 in 2026, plus senior names such as Dr. Javed Iqbal. In this model the scarce founder skill is demand generation and supplier management; chemistry can be bought.
2. **They pivoted from marketplace to accountable supplier because of chemistry.** The founders tried matching buyers and sellers and found customers wanted technical depth: "Otherwise you would just be one more trader." Scientists are the product's credibility layer. They enable tech transfer and qualification, not discovery.
3. **The org chart is a trading company with an R&D layer.** Category P&L owners, US-located hunters, sourcing and EXIM teams, and supply-chain-finance and NBFC relationships dominate hiring. R&D is 11 of 113 open roles. Revenue per head (about $0.6M by the founder's run-rate figure, derived) looks like distribution, not manufacturing.
4. **Asset-light is starting to bend.** A factory HR role and a factory-finance role at Halol, Gujarat (the HR role is filed under the agro business), a new agro manufacturing company (Scimax Agrosciences, Dec 2025), Gujarat product-commercialisation roles, and stated acquisition interest (Mar 2025) all point to selective ownership of capacity. That is typical once regulated customers (pharma, agro registrations) or margin capture require control.
5. **Strategic investors double as customers.** TechCrunch calls Henkel and Teknor Apex "customers". That Hitachi is also a customer rests on Santhosh's word to Mint (founder claim). Teknor Apex is also to be a US manufacturing partner, per a third-party digest of Global Venturing. That cap table shortens qualification cycles with large industrials, and it ties the company's roadmap to them.
6. **Governance is founder-concentrated.** There are two whole-time directors and no nominee directors on record. Srivastava (19.4%) holds roughly twice Santhosh's stake (derived), though Santhosh is the public face. A fourth co-founder joined in 2026 to run critical metals and quality. Execution authority sits with a small group.
7. **Growth is bought with vertical business heads.** New verticals (textile, biofuels, paper and pulp, oil and gas, water treatment, aerospace and defence) are opened by hiring a "Business Head" before revenue exists. That is cheap optionality, and it spreads technical depth thin.

## Relevance to DeepRealm

The honest answer: Scimplify is a **plausible but unproven customer**, a **possible channel with real conflict risk**, **not currently a competitor**, and a **partial model** to copy.

- **Customer.** There are two buyer pockets.
  - *Agro process R&D* matches DeepRealm's first-deal target (`research/synthesis/06-first-deal.md` §0). It is led by CEO Agro Sudheer Kumar, with Dr. Prem Kumar on research partnerships (CSIR-IICT MoU), and is hiring an Agro R&D Group Lead and agro research chemists at Attibele.
  - *The customer-funded CDMO R&D desk* is run through the "R&D Program & Commercialization" role, which prices development work for Scimplify's own customers. A by-product or impurity triage for one step could be quoted into a customer project as a pass-through cost.
  - Against this: zero of 113 postings mention any computational chemistry; the AI story is orchestration (Scinode agents, IoT reactor data), not first-principles; and the speed claims ("two months") rest on partner matching. That fits `06-first-deal.md` §6's warning that Indian chemical companies may not buy computation at all.
  - Best entry point: one named failure in an agro or API tech transfer that cost them a re-run, pitched as margin protection on a customer-funded project. The technical buyer is unclear. Third parties name three different people as Chief Scientist (§4.2), while the company names Dr. Ramasubramanian Shanmuganathan as VP of R&D. Confirm who signs before outreach.
- **Channel.** Scimplify sits between 1,000+ customers (company claim) and 500+ factories, so it is structurally the CDMO channel `06-first-deal.md` §6 describes as the fallback. The risk: Scimplify sells its own speed and "process expertise" as the product, so it would want any computational result to be white-labelled into Scinode rather than resold under the DeepRealm name.
- **Competitor.** Not today. Santhosh says AI is used "to predict which materials could substitute others" (Forbes India), and BusinessLine reports, in its own words, that the company is "deploying AI to accelerate chemical synthesis". My reading is that both point to LLM and agent work and data capture, not transition-state physics. If Scinode adds reaction-outcome prediction, Scimplify could build or buy that capability. Santhosh says $2M of the new round is earmarked for Scinode (founder claim, TechCrunch, 2026-10-14).
- **Model to copy.** Partly. Lessons for DeepRealm: technical founders without commercial operators struggle in Indian chemicals, while operators who hire scientists have scaled. Senior scientific names (Iqbal, Hyderabad pharma webinar speakers) are used as credibility signals. Customer-investors open doors.

## Open questions

1. Who is the actual top scientist: VP of R&D Ramasubramanian Shanmuganathan (company title), or Prem Kumar, Prasad N. Chandala or Ravi Ponniah (third-party titles)? And who signs R&D spend: Santhosh, the R&D head or business-unit CEOs such as Sudheer Kumar?
2. What is Hersh Manek's background, when did he join, and does he hold equity?
3. Is the Halol, Gujarat site owned, leased or a dedicated partner plant? Is Scimax Agrosciences its holding entity?
4. Is Dr. Javed Iqbal an employee, adviser or consultant, and how much time does he give?
5. Do investors hold board observer seats or veto rights not visible in MCA director lists?
6. Does any Scimplify scientist use computational tools today (for example DFT by a PhD hire), even though job ads do not ask for them?
7. How do headcount figures reconcile: about 340 (founder) vs 426–450 (Inc42, job ads)? Plant or contract labour? Subsidiaries?
8. What economic relationship, if any, remains with Zetwerk the company (Unbranded Global Technology, Zetchem), beyond the angel stakes of Zetwerk founders Acharya and Ramakkrushnan?

## Gaps

- **Patents and publications:** not searched (search budget exhausted, §8).
- **LinkedIn, theorg, village.ai, CB Insights, RocketReach:** blocked (403/429). Names and titles from these are snippet-only and low confidence.
- **Official MCA21 records** (director appointment forms DIR-12, shareholding forms MGT-7/PAS-3, Articles) were not accessed. Board and shareholding data come from aggregators. Tracxn's financial and cap-table numeric fields were scrambled and were not used.
- **No source gives Hersh Manek's education or prior roles**, or any background for the Inc42-listed AVPs. Prem Kumar's and Shanmuganathan's backgrounds are known only from the company's own /research page bios.
- **US, Europe and Japan leadership** is not identified beyond the founders. No conference speaker bios were found for Dhingra or Manek.
- **The Forbes India print feature** (31 Oct 2025, Magzter) was paywalled. The web article of 28 Oct 2025 was used instead.
- **Webinar speakers' affiliations** are not given on the company page and were not verified.
- **Job "publishedOn" dates** may reflect re-publication, so the hiring-velocity reading is approximate.

### Leads not confirmed

- [UNVERIFIED] Dr. Javed Iqbal on the About and /research pages may be the organic chemist formerly associated with Dr. Reddy's Institute of Life Sciences. The page credits him only with Dr. Reddy's. Identity not confirmed.
- [UNVERIFIED] The 2024 webinar speakers include well-known Hyderabad academic and industry process chemists (for example, former and current CSIR-IICT leadership and Dr. Reddy's process R&D). The page lists names only.
- [UNVERIFIED] The Attibele R&D centre (company address confirmed on the /research page) is the "new R&D laboratory in Bengaluru" worth about ₹15 crore.
- [UNVERIFIED] Scimax Agrosciences is a Cocreate subsidiary or plant-holding vehicle.
- [UNVERIFIED] Investor observer seats exist.

## Sources

Fetched 2026-12-11 unless stated. Local copies are in `sources/text/` and `sources/api/`.

1. TechCrunch, "Scimplify raises $40M to help manufacturers access specialty chemicals", 2025-03-12. https://techcrunch.com/2025/03/12/scimplify-raises-40m-to-help-manufacturers-access-specialty-chemicals (`people-techcrunch-2025-03-12-series-b.txt`)
2. TechCrunch, Jagmeet Singh, "Scimplify raises $25M to challenge China's grip on critical materials with AI", 2026-10-14. https://techcrunch.com/2026/10/14/scimplify-raises-25m-to-challenge-chinas-grip-on-critical-materials-with-ai/ (`people-techcrunch-2026-10-14-hitachi-round.txt`)
3. Forbes India, "How three founders built Scimplify to fill India's chemical supply gap", 2025-10-28. https://www.forbesindia.com/article/enterprise/startups/how-three-founders-built-scimplify-to-fill-indias-chemical-supply-gap/2988300/1 (`people-forbesindia-2025-10-28-three-founders.txt`)
4. Forbes Argentina (republishing Forbes US, David Prosser), 2025-03. https://www.forbesargentina.com/negocios/esta-empresa-india-quiere-revolucionar-suministro-productos-quimicos-proyecta-facturar-us-100-millones-n69161/amp (`people-forbesargentina-2025.txt`)
5. Entrepreneur India, Prince Kariappa, "Chemistry of Systematic Scaling", 2026-02-28. https://india.entrepreneur.com/entrepreneurs/chemistry-of-systematic-scaling (`people-entrepreneur-2026-02-chemistry-of-systematic-scaling.txt`)
6. The Hans India, Series A release, 2024-08-09. https://thehansindia.com/business/scimplify-is-revolutionizing-speciality-chemicals-research-and-manufacturing-898227 (`people-hansindia-898227.txt`)
7. Chemical Weekly, Series B, 2025-03-18. https://www.chemicalweekly.com/news/sharednews/article/1276 (`people-chemicalweekly-1276.txt`)
8. The Hindu BusinessLine, 2026-07-09. https://www.thehindubusinessline.com/companies/scimplify-bets-on-ai-semiconductors-and-defence-chemicals-as-new-growth-engines-targets-doubling-revenue/article71202699.ece (`people-businessline-2026-07-09-doubling-revenue.txt`)
9. Mint, 2026-10-14. https://www.livemint.com/companies/start-ups/b2b-manufacturing-startup-scimplify-raises-25-mn-led-by-hitachi-ventures-11791971883039.html (`people-mint-2026-10-14-hitachi.txt`)
10. Economic Times, 2026-03-26. https://economictimes.indiatimes.com/tech/funding/manufacturing-startup-scimplify-in-talks-to-raise-30-40-million-from-hitachi-ventures-others/articleshow/129826083.cms (`people-et-2026-03-26-talks-30-40m.txt`)
11. Bar & Bench, 2026-10-31. https://www.barandbench.com/law-firms/dealstreet/argus-partners-acts-on-scimplify-25-million-series-c-fundraise (`people-barandbench-argus-series-c.txt`)
12. Open Magazine, "Customers Buy In. Can Scimplify Make the Chemistry Pay?", Oct–Nov 2026. https://openthemagazine.com/business/customers-buy-in-can-scimplify-make-the-chemistry-pay (`people-openmagazine-can-scimplify-make-chemistry-pay.txt`)
13. Krishi Jagran, agro leadership restructuring, 2025-11-28. https://krishijagran.com/news/scimplify-announces-new-agro-business-leadership-structure-sudheer-kumar-appointed-ceo-agro-chemicals (`people-krishijagran-2025-11-agro-leadership.txt`; the promoted-personnel list was appended verbatim from the page HTML)
14. Krishi Jagran, CSIR-IICT MoU, updated 2026-04-28. https://krishijagran.com/news/scimplify-and-csir-iict-partner-to-accelerate-agrochemical-innovation/ (`people-krishijagran-csir-iict-partnership.txt`)
15. Entrepreneur India TechShow 2026, Sudheer Kumar speaker bio. https://www.entrepreneurindia.com/techshow/2026/sudheer.php (`people-entrepreneurindia-techshow-sudheer.txt`)
16. Scimplify About page. https://www.scimplify.com/about-us (`people-scimplify-about-us.txt`)
17. Scimplify Labs page. https://www.scimplify.com/labs (`people-scimplify-labs.txt`)
18. Scimplify job board (Keka) JSON, 113 active roles. https://scimplify.keka.com/careers/api/embedjobs/default/active/6e7d7968-e438-49d0-ac71-9f0487fd4395 (`sources/api/people-keka-active-jobs-2026-12-11.json`)
19. Tracxn company page. https://tracxn.com/d/companies/scimplify/__gOC715A1spZ-Hgoueans_IULN_9iNgHNxpLyc05jVQI (`people-tracxn-scimplify-profile.txt`)
20. Glassdoor overview. https://www.glassdoor.co.in/Overview/Working-at-Scimplify-EI_IE9620159.11,20.htm (`people-glassdoor-scimplify-overview.txt`)
21. Qorpiq company and director pages; Inc42 people and cap-table pages; Global Venturing; Inc42 news; Sacra; Startup Atlas; LinkedIn, RocketReach, theorg and village.ai snippets. All URLs are listed in `people-third-party-snippets.txt` (third-party digests and snippets).
22. Other streams' files cited: `sources/text/corpfin-tofler-cocreate.txt`, `corpfin-zauba-cocreate.txt`, `corpfin-zauba-zwittor.txt`, `competitors-zetchem-tofler.txt`, `deals-entrepreneur-seriesB-2025-03-13.txt`.
23. DeepRealm internal: `research/synthesis/06-first-deal.md` §0, §6.
24. Scimplify /research page (R&D team bios, R&D centre addresses). https://www.scimplify.com/research (`sources/text/opmodel-site-research.txt`, `sources/text/services-site-research.txt`; saved by other streams, fetched 2026-12-11). Added during verification.
25. Entrepreneur India, Series B coverage with named angels, 2025-03-13. https://india.entrepreneur.com/en-in/news-and-trends/scimplify-secures-usd-40-mn-series-b-funding-to-expand/488444 (`sources/text/deals-entrepreneur-seriesB-2025-03-13.txt:18`, `funding-entrepreneur-2025-series-b.txt:51`). Added during verification.

## Verification log

Adversarial fact-check run on 2026-12-11. I re-opened each cited local file, re-ran the counts over the Keka job JSON, and re-fetched two aggregator pages (Inc42 cap table and Qorpiq Scimax Agrosciences) with WebFetch.

### Confirmed as written

| Claim | Check |
|---|---|
| Forbes India: founders' education (IIT Madras, IIM Bangalore, MANAGE), remits, the $20M Zetwerk chemicals vertical, "over 50 scientists", "more than 500 manufacturing plants", the AI quotes | Verbatim at `people-forbesindia-2025-10-28-three-founders.txt:58-110` |
| Santhosh: IIT Madras materials science, Credit Suisse, about 8 years at B2B startups; fact sheet shows "Number of Co-founders: 3", "Number of Employees: 260"; the breakeven quote | `people-entrepreneur-2026-02-...txt:73,77,95,104-105`, dated 28 Feb 2026 |
| TechCrunch 2025-03-12: team of 150; subsidiaries in Dubai and Indonesia; "considering acquiring one or two chemical factories"; founders' Zetwerk, Bizongo and OfBusiness backgrounds | Lines 143-147 |
| TechCrunch 2026-10-14: about 340 staff and about 70 scientists; about $200M run rate; EBITDA-positive for two months; $2M for Scinode; the agents quote | Lines 135-157. All are company or founder statements |
| Mint 2026-10-14: founders 29.8%, 3one4 15.2%, Accel 13.7%; FY24 revenue ₹18.3 crore, FY25 ₹204.3 crore, FY25 loss ₹25.4 crore; the Ananth, Parekh and "strategic investors who are also our customers" quotes; four founders named | Lines 144-170 |
| Inc42 cap table: Srivastava 19.4%, founders 29.8%, investors 63.7%, ESOP 6.4%, as of 17 Jul 2026 | Re-fetched 2026-12-11; matches |
| Tracxn: founders 29.79%, funds 63.59%, ESOP 6.41% (Jul 17, 2026); 236 staff (Aug 2025), +178% year on year; 248 (May 01, 2026); two board members; three founders; "Scimplifi and RemAssis" | `people-tracxn-scimplify-profile.txt:152,184-214,375,409` |
| Derived: about 85 staff in Aug 2024 (236 ÷ 2.78), Santhosh about 10.4%, $0.59M revenue per head, ₹1.4 crore per head | Arithmetic re-done and correct |
| Qorpiq: two whole-time directors and DINs; the Zetchem, Zwittor, Unbranded, Foodsource and RemAssis directorships; Scimax Agrosciences (5 Dec 2025, directors Srivastava and Sudheer Kumar, Santhosh as "Non-Individual Subscriber", no holding company) | Snippet file [3]-[8]; Scimax re-fetched and matches; Zwittor's strike-off confirmed by Zaubacorp |
| Sudheer Kumar appointed CEO – Agro Chemicals, with four named unit leaders (28 Nov 2025); his background | `people-krishijagran-2025-11-agro-leadership.txt:210-228`; `people-entrepreneurindia-techshow-sudheer.txt:101-103` |
| CSIR-IICT MoU, with the team "spearheaded by Sudheer Kumar and Dr. Prem Kumar" (28 Apr 2026) | `people-krishijagran-csir-iict-partnership.txt:210,226` |
| BusinessLine 2026-07-09: ₹15 crore lab, ₹25-30 crore a year R&D spend, 40% of revenue from new sectors, profitable for four months excluding R&D | Lines 278-282 |
| Hans India 2024-08-09: Omnivore lead; Srivastava's ITC start; offices; Genome Valley labs; Srivastava and Kahn quotes | Lines 161-181 |
| Chemical Weekly 2025-03-18 and Forbes Argentina quotes, including the Spanish "comerciante" quote | Verbatim |
| Keka: 113 jobs; departments (Integrated Manufacturing 20, International Business 15, R&D 11, New Businesses 10, others as tabled); 9 of 11 R&D roles at Attibele; 11 US international-business roles; location counts; 0 hits for computational, DFT, quantum, in silico or cheminformatics; 2 for "process safety", 27 for "route scouting"; boilerplate team sizes 250+, 300+, 400+ and 450+; Hersh Manek posting (2026-12-03); job quotes | Re-computed with a script over the JSON |
| ET 2026-03-26 names three founders; Open (15 Oct 2026) names four | Confirmed |
| Glassdoor: 4.3/5 from 59 reviews, 91% would recommend, "1 to 50 Employees" | Confirmed |

### Corrected

1. **Zetchem's directors described as "both Zetwerk co-founders."** No fetched source says this. Tofler lists the directors and infers the Zetwerk link from directorships. Series B press names Srinath Ramakkrushnan as Zetwerk; nothing supports Ankit Fatehpuria as a Zetwerk co-founder. Fixed in §1 and §2.4; Fatehpuria's role is marked [UNVERIFIED].
2. **"Whether Zetwerk has any economic interest is unknown."** This missed a fact already in the corpus: Zetwerk founders Amrit Acharya and Srinath Ramakkrushnan are named angel investors in Scimplify (`deals-entrepreneur-seriesB-2025-03-13.txt:18`). Added to §1, §2.4, Open question 8 and the CSV.
3. **Argus Partners' side "not stated."** The source says "Argus Partners advised Scimplify on this fundraise" (line 61). Fixed in §3.3 and added to the CSV.
4. **Shanmuganathan's title rested on a RocketReach snippet, and "the company does not publish" an R&D head title.** The company /research page calls him "VP of R&D" and gives bios for him and Prem Kumar. Fixed in §1, §4.1, §4.2, §5.2, Relevance, Open questions, Gaps and the CSV. "Only Iqbal has text" was true only of the saved About-page text.
5. **The About page as the source for Prem Kumar and Shanmuganathan ("image labels").** These names cannot be verified in the saved About-page text, so the citation was moved to the /research page.
6. **"A factory HR role and two factory-finance roles at Halol."** The JSON has one factory HR role and one factory-finance role at Halol. The second factory-finance role is in Pune. The HR role is filed under the Agro Chemical department. Fixed in §6.1 and Lesson 4.
7. **"Great Place to Work" badge on the About page (image alt text).** The verifiable source is the Careers page text (`people-scimplify-careers.txt:32`). Cite fixed and labelled as a company claim.
8. **The 340 headcount labelled a "founder claim."** TechCrunch states it without attribution. Relabelled as a company figure via TechCrunch.
9. **"FY25 operating revenue."** Mint says only "revenue". Wording fixed, the fiscal-year end stated, and the "typical of a trading business" read flagged as unbenchmarked interpretation.
10. **"Latest audited figure."** The filing itself was not seen. Reworded to a statutory figure as reported by Mint.
11. **The "accelerate chemical synthesis" quote attributed to Santhosh.** It is BusinessLine's paraphrase. Fixed, and the Scinode $2M labelled a founder claim.
12. **Hitachi as a customer, stated as fact in Lesson 5.** Only the founder says this; TechCrunch calls only Henkel and Teknor Apex customers. Relabelled.
13. **The Krishi Jagran "accountability" line described as a company quote.** It is indirect speech ("Scimplify stated that..."). Relabelled.
14. **Mint shareholding rows dated 2026-07-17.** Mint gives no date; the date comes from the Tracxn and Inc42 cap tables. Caveat added.
15. **"None is a chemist."** Manek's background is unknown, so the claim was narrowed to the three founders whose backgrounds are public.
16. **Metallurgy roles presented under "What R&D does."** These roles sit in Procurement & Sourcing and Integrated Manufacturing, not in R&D. A note was added.
17. **The Attibele inference.** Strengthened: the company's /research page gives Attibele as the address of its Bangalore R&D centre. Linking it to the ₹15 crore lab is still [UNVERIFIED].

### Not re-checkable here (left as labelled)

- These come from WebFetch digests or search snippets that were not re-fetched, and keep their low-confidence labels: the Inc42 people page (426 staff, Chandala as "Chief Scientist"), the theorg, village.ai, LinkedIn, RocketReach, ZoomInfo and CXO Drive snippets, and the Global Venturing digest (Teknor Apex as US manufacturing partner).
- Some cited line numbers are approximate (±2 lines) but point to the right passage.
- The Cocreate CIN differs between sources: the company site and Qorpiq give U21009KA2023PTC179006, while Tracxn and Tofler give U20119KA2023PTC179006. This dossier does not rely on the CIN.
