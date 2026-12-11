# Scimplify: deals, customers, partnerships and acquisitions

Stream: DEALS. Compiled 2026-12-11. Companion data: `data/deals.csv` (66 rows, one fact per row, with `evidence_strength` of strong, medium or weak).
Local source texts are under `sources/text/` with a `deals-` prefix. Facts quoted from other streams' files (`corpfin-`, `people-`, `opmodel-`) are cited by path.

Conventions:

- "Company claim" means the company, a founder or a company-placed article said it. "Third-party" means the press, a filing aggregator or an investor said it.
- INR crore (cr) = 10 million INR. Where I convert, I use the rate the press itself implied: Inc42 gave USD 25M as "around ₹238 Cr" on 2026-10-14, so **₹95.2/USD (Oct 2026, derived)**.
- "Derived" marks my arithmetic. `[UNVERIFIED]` marks claims I could not source.
- Indian FY runs 1 April to 31 March. FY25 is April 2024 to March 2025.

---

## Summary

- **No acquisitions, plant takeovers or JVs have been made public.** In March 2025 the company said it was "considering acquiring one or two chemical factories" (TechCrunch, 2025-03-12). In March 2026 ET reported that JVs were "on its agenda". Neither had happened by 2026-12-11. Tracxn also lists no acquisitions (`sources/text/corpfin-tracxn.txt`).
- **The most important deal pattern is customers becoming shareholders.** The October 2026 USD 25M round was led by Hitachi Ventures, with Henkel and Teknor Apex joining as new investors. A co-founder told Mint that all three are customers ("The investors are strategic investors who are also our customers"). Teknor Apex will also be a **US manufacturing partner**. This is the only named partner factory found in any source.
- **Named customers** in company-supplied lists, all dated 2026: Dr. Reddy's, Hetero Labs, Coromandel, Godrej Agrovet, Mankind Pharma, BASF, Henkel, Holcim, Coherent, TDK, Hitachi, Marubeni, "Sanyo" and Teknor Apex. **No contract values, volumes or durations have been disclosed for any of them.**
- **Three anonymised cases** were given at the October 2026 round, all company claims:
  - a Japanese semiconductor-materials buyer qualified a sample in about two months;
  - a Japanese electronics company took a battery cathode material from first meeting to qualification in four months, then started three more supply programmes;
  - a US metals manufacturer placed a one-year repeat order for tungsten recovered from scrap.
- **The financing partners are as telling as the equity investors.** MCA charge data (as listed by Tofler) shows 14 registered charges with 13 charge holders (12 lenders plus one security trustee) totalling **₹509.3 cr** (about USD 53.5M, derived). ₹391.3 cr of that was registered between March and September 2026 (derived). Managed manufacturing runs on working capital.
- **International footprint:** a UAE free-zone subsidiary (Scimplify Chemtech FZ-LLC, Ras Al Khaimah), an Indonesia entity, a US entity (Delaware registered address, Houston location), a Tokyo office and a China sourcing operation. Manufacturing is about 90% in India. US and Japan manufacturing networks are planned for 2027.
- **Government and academia:** one MoU (CSIR-IICT, agrochemicals, announced 2026-04-28 in a company-style release) and one showcase to government delegations (IISc, December 2026). No state-government MoU or investment-summit MoU was found.

---

## 1. Deal timeline

| Date | Counterparty | Type | Value | Evidence |
|---|---|---|---|---|
| 2023-12-07 | 3one4 Capital, BEENEXT, angels | Seed | USD 3.67M | strong; [indiaeducationdiary](https://indiaeducationdiary.in/?p=476165) |
| 2024-08-01 | Omnivore (lead), Bertelsmann, 3one4, Beenext | Series A special resolution to issue CCPS (RoC filing as reported by Entrackr on this date; resolution date not stated) | ₹59 cr (17,514 CCPS at ₹33,676) | strong; [Indian Startup News/Entrackr](https://indianstartupnews.com/funding/bengaluru-based-scimplify-raises-usd-7-million-in-funding-6792683) |
| 2024-08-08 | Same | Series A announced | USD 9.5M | strong; [Inc42](https://inc42.com/buzz/speciality-chemical-manufacturer-scimplify-raises-9-5-mn-in-series-a-round-led-by-omnivore-bertelsmann) |
| 2024 | Unnamed US buyers | Flame-retardant substitution after China export curbs | n/d | medium, founder claim; [Forbes India](https://www.forbesindia.com/article/enterprise/startups/how-three-founders-built-scimplify-to-fill-indias-chemical-supply-gap/2988300/1) |
| 2024-10-24 | RBL Bank | First registered charge | ₹32 cr | medium; [Tofler](https://www.tofler.in/cocreate-global-technologies-private-limited/company/U20119KA2023PTC179006) |
| 2025-03-12 | Accel, Bertelsmann (co-leads), UMI, Beenext, Omnivore, 3one4 | Series B | USD 40M; about USD 150M post-money | strong; [TechCrunch](https://techcrunch.com/2025/03/12/scimplify-raises-40m-to-help-manufacturers-access-specialty-chemicals) |
| 2025-03-12 | Unnamed factories | Acquisition intent ("one or two") | n/d | medium; TechCrunch |
| 2025-09 to 2026-09 | 12 banks, NBFCs and a trustee | Debt charges | ₹477.3 cr in total (derived) | medium; Tofler |
| 2026-02-28 | Dr. Reddy's, Hetero, Coromandel, Godrej Agrovet | Named "Major Clients" | n/d | medium; [Entrepreneur India](https://india.entrepreneur.com/entrepreneurs/chemistry-of-systematic-scaling) |
| 2026-03 to 2026-07 | Japanese electronics company | Battery CAM trial, then qualification, then three more programmes | n/d | medium, company claim; [Global Venturing](https://globalventuring.com/corporate/asia/hitachi-ventures-leads-25m-strategic-round-in-chemicals-platform-scimplify/) |
| 2026-03-26 | Japanese investors led by Hitachi Ventures | Talks: USD 30-40M at about USD 300M post | n/d | medium, unnamed sources; [ET](https://economictimes.indiatimes.com/tech/funding/manufacturing-startup-scimplify-in-talks-to-raise-30-40-million-from-hitachi-ventures-others/articleshow/129826083.cms) |
| 2026-04-28 | CSIR-IICT Hyderabad | MoU (agro R&D, joint IP, scale-up); article date, signing date not stated | n/d | medium (company-style release); [Krishi Jagran](https://krishijagran.com/news/scimplify-and-csir-iict-partner-to-accelerate-agrochemical-innovation/) |
| 2026-07-16 | Hitachi Ventures (lead) and existing investors | Series C special resolution to issue CCPS (reported by Entrackr/Dealroom on this date; resolution date not stated) | ₹181 cr; Hitachi ₹76.15 cr for 3.28% | strong; [Dealroom/Entrackr](https://dealroom.co/news/139417-scimplify-raises-19m-series-c-doubles-valuation-to-245m/) |
| 2026-10-14 | Hitachi Ventures, Henkel, Teknor Apex, unnamed Japanese chemical company, plus existing investors | Strategic round ("Series C") | USD 25M; total equity USD 80M; reported USD 250M post | strong; [TechCrunch](https://techcrunch.com/2026/10/14/scimplify-raises-25m-to-challenge-chinas-grip-on-critical-materials-with-ai/) |
| 2026-10-14 | Teknor Apex | US manufacturing partnership | n/d | strong; Global Venturing |
| 2026-10-14 | US metals manufacturer | Tungsten recovery; one-year repeat order | n/d | medium, company claim; Global Venturing |
| 2026-10-31 | Argus Partners | Legal counsel on the Series C | n/a | strong; [Bar & Bench](https://www.barandbench.com/law-firms/dealstreet/argus-partners-acts-on-scimplify-25-million-series-c-fundraise) |
| 2026-11-23 | CPHI & PMEC India | Exhibitor, booth 1A51 | n/a | strong; [LinkedIn](https://in.linkedin.com/company/scimplify) |
| 2026-12-09 | SEMICON Japan | Team attending, Tokyo (no booth stated) | n/a | strong; LinkedIn |

---

## 2. Strategic investors and what they buy

### 2.1 Hitachi Ventures (lead, 2026)

- **Investment.** The filing tranche shows Hitachi Ventures putting in ₹76.15 cr for a 3.28% post-allotment stake (`sources/text/deals-dealroom-news-seriesC-filing-2026-07-16.txt` lines 20-24). That stake implies a post-money of about ₹2,322 cr (derived: 76.15 / 0.0328), which matches the reported "roughly Rs 2,323 crore ($245 million)".
- **Commercial relationship.** TechCrunch names Hitachi as a customer ("customers including Japanese electronics manufacturer TDK, German chemicals group BASF, and Hitachi", `deals-techcrunch-25m-2026-10-14.txt` line 29). Mint quotes the co-founder listing "Hitachi, Teknor Apex, and Henkel" as investor-customers (`people-mint-2026-10-14-hitachi.txt`). **What Hitachi buys is not disclosed.** That Hitachi buys semiconductor or battery materials is my inference from the round's stated focus, and is `[UNVERIFIED]`.
- **People link.** Radhika Ananth, Hitachi Ventures' MD for India, was a VP at Accel until December 2024 (`funding-globalventuring-ananth-hitachi.txt`). Accel co-led the Series B. Global Corporate Venturing also noted, on 2025-09-03, that Hitachi Ventures "does not list any Indian portfolio companies on its website". Scimplify may therefore be one of its first Indian deals; that is an inference.
- **Strategic framing (third party).** Bar & Bench says the round strengthens "strategic ties with Japan and creating opportunities for deeper integration into the Japanese corporate procurement ecosystem" (`people-barandbench-argus-series-c.txt`).

### 2.2 Henkel (new investor, 2026; customer)

- Henkel is named as both investor and customer by TechCrunch, Mint, Inc42 and Entrepreneur India.
- The investing entity is not stated. A search snippet suggested Henkel Ventures, but this is `[UNVERIFIED]`. Global Venturing's round article links a Henkel Ventures profile under "Read more on the other participating investors" (`deals-globalventuring-hitachi-25m-2026-10-14.txt` lines 23-27); this is suggestive, not confirmation.
- The products Henkel buys are not disclosed. On 2026-12-08 Scimplify announced a CASE (coatings, adhesives, sealants, elastomers) team on LinkedIn, which fits an adhesives customer. That link is my inference.

### 2.3 Teknor Apex (new investor, customer, US manufacturing partner)

- Teknor Apex is a US materials company (Global Venturing: "Materials company Teknor Apex"; "polymer compounder" is a common description but not in the saved sources). SiliconANGLE describes it as "a major supplier of server cable materials" (`deals-siliconangle-25m-2026-10-14.txt` line 14).
- It invested through its venture arm TekVentures. This comes from a company LinkedIn post seen only as a search snippet (third-party snippet).
- Global Venturing: "Teknor Apex will also become a manufacturing partner for Scimplify's US expansion" (`deals-globalventuring-hitachi-25m-2026-10-14.txt` line 8).
- It is the **only named partner manufacturer** found in any source. Scimplify's capacity network is otherwise anonymous.

### 2.4 UMI (2025) and the unnamed Japanese chemical company (2026)

- **UMI** (Universal Materials Incubator, per Sacra; its description as a Tokyo-based chemicals and materials VC is `[UNVERIFIED]` in saved sources) joined the March 2025 Series B. It appears to be the first Japanese capital on the cap table (inference from the funding history).
- **The unnamed Japanese chemical company** joined the October 2026 round. Inc42 called it "an undisclosed Japanese chemical company". The co-founder told Mint: "We will also announce a Japanese company as an investor soon." It was still unnamed on 2026-12-11.
- **Possible tranche gap.** The filing tranche was ₹180.87 cr (derived: 12,647 × ₹1,43,012), or about USD 19.0M at ₹95.2/USD. The announced round was USD 25M. The difference of about USD 6M (derived) may be a separate allotment to the strategic investors (Henkel, Teknor Apex, the Japanese company). That is a hypothesis; no filing confirms it.

### 2.5 Financial investors and angels

- **Financial investors:** 3one4 Capital (largest external holder, 15.54% after the July 2026 CCPS tranche per Venture Intelligence; Mint, citing Tracxn, gives 15.2% and Accel 13.7%), Accel (13.84%), Omnivore (12.14%), Bertelsmann (10.26%) and Beenext (`deals-ventureintelligence-seriesC-filing-2026-07-17.txt`).
- **Angels (Series B coverage):** OfBusiness founders Asish Mohapatra and Ruchi Kalra; Zetwerk founders Amrit Acharya and Srinath Ramakkrushnan; Rajnikant Rai (former ITC Agri CEO); Sanjiv Rangrass (`deals-entrepreneur-seriesB-2025-03-13.txt`).
- **Why it matters:** the angel list is the playbook. Scimplify is the OfBusiness/Zetwerk managed-B2B-supply model applied to chemicals.

---

## 3. Customers

### 3.1 Named customers

| Customer | Country | Sector | First seen | Source type | What is disclosed |
|---|---|---|---|---|---|
| Dr. Reddy's Laboratories | India | Pharma | 2026-02-28 | Company fact sheet in Entrepreneur India; repeated by Inc42 and Mint | Name only |
| Hetero Labs | India | Pharma | 2026-02-28 | Entrepreneur India fact sheet only (not in the Inc42 or Mint lists) | Name only |
| Coromandel International | India | Agro | 2026-02-28 | Same | Name only |
| Godrej Agrovet | India | Agro | 2026-02-28 | Entrepreneur India | Name only |
| Mankind Pharma | India | Pharma | 2026-10-14 | Mint | Name only |
| BASF | Germany | Chemicals | 2026-10-14 | TechCrunch, founder | Name only |
| Henkel | Germany | Adhesives/consumer | 2026-10-14 | TechCrunch, Mint | Customer and investor |
| Holcim | Switzerland | Building materials | 2026-10-14 | Inc42, Mint | Name only |
| Coherent | USA | Photonics/semiconductor materials | 2026-10-14 | Inc42, Mint | Name only; that it is Coherent Corp. is my inference |
| Teknor Apex | USA | Polymer compounds | 2026-10-14 | TechCrunch, SiliconANGLE | Customer, investor, US manufacturing partner |
| TDK | Japan | Electronics/batteries | 2026-10-14 | TechCrunch, founder | "a project involving TDK" shortened development time |
| Hitachi | Japan | Industrial/electronics | 2026-10-14 | TechCrunch, Mint | Customer and investor (via its CVC) |
| Marubeni | Japan | Trading house | 2026-10-14 | Inc42, Mint; also called a "commercial partnership" by 3one4 | Name only |
| "Sanyo" | Japan (inferred) | Unknown | 2026-10-14 | Inc42, Mint | Name only; the entity is unclear |

Read the list with care:

- Every name comes from a company-supplied list. No customer has confirmed the relationship publicly.
- The list mixes contract-development customers with buyers of traded or generic chemicals. The sources do not say which is which.

### 3.2 Anonymised customer cases (company claims, October 2026)

All three cases come from `deals-globalventuring-hitachi-25m-2026-10-14.txt` lines 17-19.

| Customer description | What happened | Commercial outcome |
|---|---|---|
| Japanese semiconductor-materials company | Wanted a non-China source of a high-purity chemical for advanced chips; Scimplify's "sample that passed its process test within two months", against about a year expected | Qualified sample; no order disclosed |
| Japanese electronics company (batteries) | Met in March 2026, trial order in April, cathode active material shipped in May, qualified for production volumes in July | "initiated three further supply programmes". This may be the TDK project TechCrunch mentions `[UNVERIFIED]` |
| US-headquartered metals manufacturer (industrial and defence) | Process to recover tungsten from industrial scrap and spent catalysts | "repeat order covering one year" |

Earlier anonymised claims:

- **Flame retardant, 2024.** After China restricted exports of a flame-retardant chemical, Scimplify "sourced the raw material, developed a new production technology, and partnered with an existing factory to scale manufacturing — all within three months" (Forbes India, 2025-10-28, `people-forbesindia-2025-10-28-three-founders.txt` line 100).
- **Origin story, 2022.** A US pharma executive needed an intermediate that a Hyderabad factory could make, but asked whether "they actually make it at the right quality, scale it commercially, and supply it regularly". That question is the business thesis (same file).

### 3.3 Customer counts over time (company claims)

| As of | Customers | Countries | Source |
|---|---|---|---|
| 2023-12 | n/d | Target of 20 | indiaeducationdiary |
| 2024-08 | n/d | ">5" (Hans India); 6 cross-border markets named (Inc42) | Hans India, Inc42 |
| 2025-03 | 600 | 16+ | TechCrunch |
| 2026-02 | n/d | 30+ | Entrepreneur India |
| 2026-03 | n/d | 35+ | ET (unnamed source) |
| 2026-07 | "strong international order pipeline spanning more than 100 global customers" | 35 | BusinessLine |
| 2026-10 | 1,000+ | 40+ | TechCrunch; Accel quote in Inc42 |

The company website and its exhibitor profiles still say "30+ countries".

Two revenue-mix signals:

- Overseas customers were "more than half of its revenue, compared with less than 5%" about 18 months earlier (TechCrunch 2026-10-14, founder claim). Mint gives 50% international, up from 20% a year earlier (company claim).
- The two sources disagree on the earlier baseline.

### 3.4 Agro market-position claims (company-placed, weak)

A Krishi Jagran article dated 2026-04-02 reads like a company placement. It claims Scimplify is:

- "Among the Top 3 players in Potassium Humate";
- "Among the Top 4 in Emamectin Benzoate";
- "Among the Top 10 exporters of Profenofos".

It also states a goal of a ₹1,000+ cr agrochemical business and a place among India's top 30 agrochemical companies by 2026 (`corpfin-krishijagran-1000cr.txt` lines 238-266).

The same article's headline says Scimplify "crosses ₹1000 crore revenue" without stating a period. BusinessLine (2026-07-09) frames the figure as "₹1,000 crore in cumulative revenue since 2023" (`people-businessline-2026-07-09-doubling-revenue.txt` line 277). Do not read the headline as annual revenue.

These claims show a large generic-agro trading and manufacturing base sitting under the advanced-materials story. Agro has its own CEO, Sudheer Kumar, appointed in November 2025 (`people-krishijagran-2025-11-agro-leadership.txt`).

---

## 4. Manufacturing and commercial partners

### 4.1 The network (company claims)

| As of | Network size claim | Source |
|---|---|---|
| 2023-12 | "over 100 manufacturing plants" | indiaeducationdiary |
| 2024-08 | "over 150 manufacturers" | Hans India; the site's manufacturers page still says this |
| 2025-03 | 200+ manufacturers; ATOMS lists "more than 5,000 factories run by over 200 manufacturers across 10 countries" | TechCrunch |
| 2025-10 | "more than 500 manufacturing plants" | Forbes India |
| 2026-07 | "over 500 manufacturing partners, nearly 90 per cent of them in India" | BusinessLine |
| 2026-10 | 500+ facilities; about 90% of manufacturing in India | TechCrunch, Global Venturing |

What the company tells factories (`deals-site-manufacturers.txt`):

- the pitch is to "Utilize your underutilized capacity";
- the onboarding path is submit details, review and approval, "Integration into Atoms", receive projects, manufacture, "Get paid promptly".

**No partner factory other than Teknor Apex has been named.**

### 4.2 Commercial and sourcing partners

- **Sumitomo and Marubeni (Japan).** A 3one4 Capital podcast post (December 2026) mentions "commercial partnerships with conglomerates like Sumitomo and Marubeni in Japan". The Sumitomo entity is not specified and the terms are not disclosed. Evidence is weak (investor marketing).
- **China sourcing operation**, plus "sourcing and manufacturing relationships in Japan, Thailand and Indonesia" (BusinessLine, 2026-07-09, `people-businessline-2026-07-09-doubling-revenue.txt` line 279). The China+1 pitch therefore coexists with China-origin raw materials.
- **Ecosystem marketing with incumbents.** A 2025-08-06 webinar hosted by co-founder Salil Srivastava had speakers from Aarti Industries and IMCD (`deals-site-manufacturers.txt`).

---

## 5. Government, academic and ecosystem relationships

| Date | Counterparty | Nature | Source |
|---|---|---|---|
| 2026-04-28 (article date) | CSIR-IICT, Hyderabad (central-government lab) | MoU signed at the Industry Interaction Meet on Agrochemicals, per a Krishi Jagran article that reads as a company release. Covers collaborative R&D, "joint intellectual property", "co-owned innovation models" and scale-up. No financial terms. Represented by Sudheer Kumar and Dr. Prem Kumar | `deals-krishijagran-csir-iict-mou-2026-04-28.txt` |
| 2026-12 (about a week before fetch) | Alt Carbon showcase at IISc Bengaluru, attended by PSA, MEA, MeitY, NITI Aayog, ANRF, NSCS and delegations from the US, UK, Japan, Germany, UAE and Switzerland | Presented MREO from end-of-life NdFeB magnets and a next-generation photoresist | `deals-linkedin-company-page.txt` |
| 2024-12-24 | Webinar "How to Synergize the Pharmaceutical Ecosystem in India", with senior academic and industry chemists including Dr. J.S. Yadav | Ecosystem marketing | `deals-site-manufacturers.txt` |
| R&D leadership | Dr. Javed Iqbal (formerly of Dr. Reddy's) listed as "Top Innovators of our R&D Team" | Credibility hire | `deals-site-about-us.txt` |

**Not found:**

- any state-government MoU (Vibrant Gujarat, Invest Karnataka, Telangana and similar);
- any PLI, BIRAC or DST grant.

A targeted search returned only other companies' MoUs.

---

## 6. Financing partners: debt and working capital

Charges registered against Cocreate Global Technologies Pvt Ltd, as listed by Tofler (`corpfin-tofler-cocreate.txt` lines 724-860, fetched 2026-12-11). Each date is the date the charge was created or modified.

| Date | Lender | Amount (₹ cr) |
|---|---|---|
| 2024-10-24 | RBL Bank | 32.0 |
| 2025-09-23 | Axis Bank | 20.0 |
| 2025-10-16 | InnoVen Capital (venture debt) | 15.0 |
| 2025-10-16 | Catalyst Trusteeship (security trustee; suggests NCDs or a similar instrument, inferred) | 30.0 |
| 2025-11-19 | HSBC | 21.0 |
| 2026-03-11 | Northern Arc Capital (NBFC) | 25.0 |
| 2026-03-20 | ICICI Bank | 43.8 |
| 2026-05-04 | Equentia Financial Services (NBFC) | 7.5 |
| 2026-06-18 | Unity Small Finance Bank | 50.0 |
| 2026-06-30 | RBL Bank (second charge) | 60.0 |
| 2026-07-01 | IDFC First Bank | 75.0 |
| 2026-08-19 | DBS Bank India | 35.0 |
| 2026-08-24 | Standard Chartered | 50.0 |
| 2026-09-17 | Kotak Mahindra Bank | 45.0 |
| **Total** | | **509.3** (derived; about USD 53.5M at ₹95.2/USD) |

Points to note:

- **Charges are not drawdowns.** A registered charge amount is a secured limit, not outstanding debt. The Tofler page also does not say whether each charge is still open or has been satisfied, so the ₹509.3 cr total is an upper bound on registered security, not current debt.
- **Debt is now comparable to equity.** Registered limits of about USD 53M sit next to USD 80M of equity raised.
- **The pace is accelerating.** ₹391.3 cr was registered between March and September 2026 (derived).
- **Venture Intelligence also lists Alteria Capital** among investors from November 2023 to October 2025. No Alteria charge appears in the Tofler list, so it is `[UNVERIFIED]`.

---

## 7. International expansion

| Market | Entity or office | Evidence | Status, as of 2026-12-11 |
|---|---|---|---|
| UAE | Scimplify Chemtech FZ-LLC (Tofler subsidiary list); office at Compass Building, Al Hamra Industrial Zone-FZ, Ras Al Khaimah (site) | `corpfin-tofler-cocreate.txt`; `corpfin-site-contact.txt` | Active. TechCrunch (March 2025) calls it a "Dubai" subsidiary |
| Indonesia | Subsidiary (name not found); office in Menteng, Jakarta Pusat | TechCrunch 2025-03-12; site | Active |
| USA | "Scimplify USA" and "Scimplify US Labs" LinkedIn pages (Lewes, Delaware) `[UNVERIFIED: not in saved sources]`; site gives a Delaware registered-agent-style address (16192 Coastal Highway); LinkedIn lists 8725 Oak Kolbe Ln, Houston TX | Site; LinkedIn | Active sales entity. Founder claim (TechCrunch 2026-10-14): the US run rate is about USD 60M (about 30% of the business), and about USD 7.5M of the 2026 round is earmarked for US expansion. US manufacturing is planned via Teknor Apex and other partners |
| Japan | Tokyo office (Kanda Building 2F, Nihonbashi-Hamacho, Chuo-ku); Nakayoshi Namiki is General Manager, Japan Business | Site; LinkedIn | Active. The Japan manufacturing network is planned for the "next year" |
| China | Sourcing operation | BusinessLine 2026-07-09 | Active |
| Europe, Latin America | Plans only. In October 2026 TNW's own editorial framing (not a company quote) said "The new production network is going to the US and Japan, not Europe". Mint, the same week, said the capital would "deepen its presence in US and Europe" | BusinessLine; TNW; Mint | Contradictory |

Founder's account (Entrepreneur India, 2026-02-28): "We set up offices and entities in the US, Japan, Dubai, and Indonesia, with teams on the ground."

India offices on the contact page are Bengaluru (HQ, HSR Layout), Hyderabad, Gurugram, Mumbai and Vadodara (`corpfin-site-contact.txt` lines 43-71); LinkedIn also lists a New Delhi location. R&D sites are in Bengaluru and Hyderabad, and BusinessLine also mentions Gujarat.

---

## 8. Acquisitions, plant takeovers and JVs

- **None found.** No acquisition, plant lease or takeover, or JV was reported by 2026-12-11. Tofler lists one subsidiary, the UAE FZ-LLC.
- **Stated intent, 2025-03-12:** "It's now considering acquiring one or two chemical factories to unlock new kinds of customers and regulated markets" (`deals-techcrunch-40m-2025-03-12.txt` line 23).
- **Reported intent, 2026-03-26 (unnamed source, not a company statement):** "forming joint ventures and partnerships with companies outside India and go-to market together with them" (ET, `people-et-2026-03-26-talks-30-40m.txt`).
- **What happened instead.** The US capacity route announced in October 2026 is a *partner* (Teknor Apex), not an acquisition. The company has stayed asset-light so far. Its only owned assets appear to be R&D labs, including a "₹15 crore" new Bengaluru lab (BusinessLine, 2026-07-09).

---

## 9. Trade shows, events and awards

| Date | Event | Role | Source |
|---|---|---|---|
| 2026-12-09 to 11 | SEMICON Japan 2026, Tokyo Big Sight | Team attending (Japan business GM and manager); the post names no booth | LinkedIn |
| 2026-11-23 to 25 | CPHI & PMEC India 2026, Yashobhoomi, New Delhi | Exhibitor, booth 1A51 (pharma, specialty chemicals and biologics heads) | LinkedIn |
| 2026-11 | Bengaluru Tech Summit 2026 | Co-founder Hersh Manek interviewed by ET | LinkedIn |
| 2026 or 2027 | Biostimulants World Congress (Informa) | Listed under Exhibitors. The page now shows Milan, 1-3 Dec 2027; a search snippet tied it to Sacramento, December 2026 (weak) | `deals-biostimulants-world-congress-exhibitor.txt` |
| Unknown | ICSCE (PMFAI crop-science show, New Delhi) | Only a search summary of the LinkedIn page mentions exhibiting (third-party snippet, weak) | Search snippet |
| 2026-10 or 2026-11 (LinkedIn relative dates: company post "2w" says "last month"; Hurun post "1mo") | Avendus Wealth-Hurun India U35 2026 | Co-founder Dheeraj Dhingra named a new entrant | LinkedIn |
| 2025-10-28 | Forbes India feature | Media coverage, not an award | Forbes India |

**Not found:** CPHI Worldwide or Milan, Chemspec Europe, ACHEMA, in-cosmetics, The Battery Show, or any company-level award or accelerator. Before founding, Sachin Santhosh took part in a "Starting Up program" (Entrepreneur India). The programme is not identified.

The company's own events page is rendered by JavaScript, and its event list could not be read.

---

## 10. Contradictions and reconciliation

| Item | Conflict | Best reading |
|---|---|---|
| Founding date | CIN shows 2023 and Tofler gives incorporation on 22 September 2023; Forbes India says September 2023; Forbes US (2025-03-12) says "last September", which Forbes Argentina translated faithfully as "septiembre del año pasado" (September 2024) | September 2023. The error is in the Forbes US original ("last September" written in March 2025), not in the translation |
| Series A size | Announced USD 9.5M; RoC allotment ₹59 cr (about USD 7.0M at about ₹84/USD in August 2024, derived) | A later tranche or a different counting basis; `[UNVERIFIED]` |
| Series B date | Most sources say March 2025; Dealroom says "led by Accel in August 2025" | March 2025 announcement. August may be an allotment date or an error |
| Series C size and valuation | Filing ₹181 cr (about USD 19M) at ₹2,323 cr (USD 245M); press reports USD 25M at USD 250M (TechCrunch, "person familiar"); ET's March 2026 talks were USD 30-40M at USD 300M | USD 25M announced, including strategic investors. The valuation is reported, and the company declined to confirm |
| Profitability | February 2026: "At an operational level, we've been running at breakeven for the last six months"; July 2026: profitable "excluding R&D" for four months; October 2026: "EBITDA-positive for the past two months" | Each is a founder claim with a different definition. Treat as unverified |
| Run rate | About USD 100M (ET, March 2026, unnamed source); about USD 200M (TechCrunch, October 2026, founder) | Founder claims. FY25 operating revenue was about ₹200 cr per Entrackr/Venture Intelligence (Mint, citing Tracxn, gives ₹204.3 cr), about USD 23.4M at ₹85.44/USD (ECB, 2025-03-31; derived). FY26 accounts were not filed as of the July 2026 reports |

---

## What this teaches about the business model

1. **The product is qualification, not chemistry.** Every case Scimplify chooses to publicise is a time-to-qualification story: two months instead of a year, a trial order to production qualification in four months, three months instead of two years for the flame retardant. Buyers pay to de-risk a second source. The factory's capacity is a commodity; trust and the quality system are what is scarce. This is Hitachi Ventures' own framing: "India has the manufacturing capacity, but much of it sits underused, without the science and quality systems global customers require."
2. **Taking full liability turns a broker into a supplier, and a supplier into a working-capital business.** The founders "initially considered a marketplace approach" and moved away from it because "customers are looking for depth and technical expertise" (Forbes US via Wayback, `opmodel-forbes-prosser-2025-03-wayback.txt` line 775); the same article says Scimplify "takes full responsibility for customers' orders". The consequences are visible in the deals:
   - 14 secured charges worth ₹509 cr from 13 charge holders (12 lenders and a security trustee) in about two years;
   - revenue is probably recognised gross because Scimplify is the principal on each order `[UNVERIFIED: no accounting-policy source]`; that would help explain why the founder-claimed USD 200M run rate sits beside a reported USD 250M valuation (about 1.25x run rate, derived).
3. **Land-and-expand inside large accounts drives growth.** One qualified material led to "three further supply programmes". Customer-investors (Henkel, Teknor Apex, Hitachi) lock in the relationship and lend credibility in procurement reviews. The same structure also creates concentration and governance risk, which Rupeia flags as "customer-investor concentration".
4. **The mix is shifting from generics to scarce materials.** In 2024 the book appears to have been weighted to agro inputs and pharma intermediates (inference from 2024 product descriptions; Omnivore, an agri-focused VC, led the Series A). By October 2026 energy, electronics and defence were 45-50% of revenue, up from less than 15% a year earlier (founder claim, TechCrunch). Critical materials such as tungsten, rare earths, semiconductor chemicals and battery CAM carry supply-security premiums and buyers who pay for a non-China route.
5. **Geography follows qualification rules** (interpretation). Japanese and US customers appear to want local or allied production, which would explain why the next capacity deals are a US partner factory and a planned Japan network, not more Indian SMEs.
6. **Asset-light has a stated limit.** The company itself said that regulated markets may require owning one or two factories (March 2025). Nothing has been bought yet. If it happens, the model becomes hybrid.

---

## Relevance to DeepRealm

Overall: a plausible **channel and second-tier customer**; not a competitor today; a partial **model to learn from**. Each point below is based on public evidence only.

- **Channel (most plausible).** Scimplify develops a process in its Bengaluru or Hyderabad labs and then transfers it to one of more than 500 partner facilities (`deals-techcrunch-25m-2026-10-14.txt` lines 18 and 23). Each transfer to unfamiliar equipment is where by-products, impurities and exotherm problems appear. The company's own CASE post says the reaction "gives off heat, and a production reactor loses that heat far less easily than a lab flask." This matches the "CDMO channel" fallback in `synthesis/06-first-deal.md` §6: work billable to *their* customer, outside the end customer's intramural R&D. The agro vertical fits closely:
  - emamectin benzoate and profenofos claims;
  - a dedicated agro CEO;
  - joint-IP agro molecules from the CSIR-IICT MoU;
  - target customers such as Coromandel and Godrej Agrovet, which are also on DeepRealm's agro/API target profile.
- **Customer (possible, small).** The company "currently spends ₹25-30 crore annually on R&D" (BusinessLine, 2026-07-09; company claim) and has about 70 scientists (TechCrunch, 2026-10-14). A ₹3-6 lakh triage job would be roughly 0.1-0.24% of that annual budget (derived: 3 lakh / 30 cr to 6 lakh / 25 cr). The price is not the obstacle. Whether they buy any external computation is unknown: **no evidence was found of Scimplify buying computational chemistry**, and Scinode is described as route-, factory- and quality-matching AI, not quantum chemistry.
- **Competitor: none today.** Scinode does not claim transition states or barriers. A future in-house hire could close that gap.
- **Model to copy: partially.** The useful lesson is the sales motion, not the asset model:
  - publicise *time-to-qualification* cases;
  - name logos;
  - turn early customers into references or investors.

  DeepRealm sells a document, not a supply contract, so the working-capital lessons do not apply.
- **Caution.** Scimplify's speed claim ("two months versus 12-18") is stated only for "some cases", and "timelines vary depending on the project" (TechCrunch). That it depends on choosing chemistries its partner factories already handle is an inference. Rescuing failing routes is not its core business, so the pain may be smaller than it looks from outside.

---

## Open questions

1. Which of the named customers are development programmes, and which are commodity or generic supply? Do any of them exceed 10% of revenue?
2. What do Hitachi, Henkel and Teknor Apex buy, in which volumes, and under what terms? Do the strategic investors have supply or right-of-first-refusal agreements?
3. Who is the unnamed Japanese chemical investor, and which Sumitomo entity is the "commercial partner"?
4. Is the battery CAM customer TDK?
5. Do the Teknor Apex US manufacturing terms include tolling, a JV, or capacity reservation?
6. How much of the ₹509 cr of registered limits is drawn, and are there receivable-financing or export-factoring lines?
7. Has any factory acquisition been evaluated since March 2025, and for which regulated market (USFDA, EU GMP, or EPA/FIFRA for agro)?
8. Does Scimplify's R&D team buy any external computational or route-scouting services, and who signs for them? Candidates are the R&D head (Sarthak Shah, per LinkedIn) and the agro leadership.

---

## Gaps

- **Web search budget exhausted mid-stream.** The shared session limit was reached. These planned searches were not run:
  - Sumitomo/Scimplify;
  - NdFeB and rare-earth partnerships;
  - the Japan entity registry (NTA corporate number);
  - ImportYeti/Panjiva consignee pages;
  - state-MoU portals;
  - the full list of trade-show exhibitors (Chemspec, ACHEMA, in-cosmetics, CPHI Milan).
- **Blocked or paywalled:**
  - Sacra chat pages (login wall);
  - Metal Tech News (HTTP 403);
  - Zee Business (HTTP 402);
  - Tracxn, PitchBook and CB Insights detail pages;
  - LinkedIn individual posts (search snippets only);
  - the Scimplify events page (JavaScript-rendered);
  - the Forbes India article (another stream's copy was used).
- **Not found despite searching:** any state-government or investment-summit MoU; any acquisition; any award at company level; any CPHI Worldwide, Chemspec, ACHEMA or in-cosmetics presence; any US import (bill of lading) consignee record.
- **No contract values or durations** for any customer. The only duration disclosed is the "repeat order covering one year" (tungsten).
- **FY26 statutory accounts** were not filed as of the July 2026 reporting. Customer concentration and the receivables split are unknown.

## Leads not confirmed

- `[UNVERIFIED]` Henkel's investment was made through Henkel Ventures or Henkel Tech Ventures (search snippet, no primary source).
- `[UNVERIFIED]` Hitachi buys semiconductor or battery materials from Scimplify (my inference from the round's focus).
- `[UNVERIFIED]` Scimplify exhibited at ICSCE (PMFAI) in New Delhi (search-tool summary of the LinkedIn page only).
- `[UNVERIFIED]` Alteria Capital lent to Scimplify (Venture Intelligence investor list; no matching charge).
- `[UNVERIFIED]` Radhika Ananth (Hitachi Ventures) and Rohit Sood (Bertelsmann) hold board seats. LinkedIn shows them under "Employees at Scimplify", which suggests board roles but does not prove them.
- `[UNVERIFIED]` A Mint "Also read" headline (date not captured) says "Accel-backed Scimplify in talks to raise up to $100 million, double valuation". The article was not fetched.

---

## Sources

All fetched or verified on 2026-12-11 unless noted. The local copies are untrusted third-party text.

Company-authored:

- https://www.scimplify.com/about-us, `sources/text/deals-site-about-us.txt`
- https://www.scimplify.com/manufacturers, `sources/text/deals-site-manufacturers.txt`
- https://www.scimplify.com/en-us/events (US footer address), `sources/text/deals-site-en-us-events.txt`
- https://www.scimplify.com/contact-us, `sources/text/corpfin-site-contact.txt` (other stream)
- https://in.linkedin.com/company/scimplify (posts from November to December 2026), `sources/text/deals-linkedin-company-page.txt`

Press and third-party:

- Global Venturing, 2026-10-14: https://globalventuring.com/corporate/asia/hitachi-ventures-leads-25m-strategic-round-in-chemicals-platform-scimplify/, `deals-globalventuring-hitachi-25m-2026-10-14.txt`
- TechCrunch, 2026-10-14: https://techcrunch.com/2026/10/14/scimplify-raises-25m-to-challenge-chinas-grip-on-critical-materials-with-ai/, `deals-techcrunch-25m-2026-10-14.txt`
- TechCrunch, 2025-03-12: https://techcrunch.com/2025/03/12/scimplify-raises-40m-to-help-manufacturers-access-specialty-chemicals, `deals-techcrunch-40m-2025-03-12.txt`
- Inc42, 2026-10-14: https://inc42.com/buzz/scimplify-bags-25-mn-to-scale-its-semiconductor-chemicals-business/, `deals-inc42-25m-2026-10-14.txt`
- Inc42, 2024-08-08: https://inc42.com/buzz/speciality-chemical-manufacturer-scimplify-raises-9-5-mn-in-series-a-round-led-by-omnivore-bertelsmann, `deals-inc42-seriesA-2024-08-08.txt`
- Mint, 2026-10-14: https://www.livemint.com/companies/start-ups/b2b-manufacturing-startup-scimplify-raises-25-mn-led-by-hitachi-ventures-11791971883039.html, `people-mint-2026-10-14-hitachi.txt` (other stream)
- SiliconANGLE, 2026-10-14: https://siliconangle.com/2026/10/14/chemical-sourcing-startup-scimplify-closes-25m-investment/, `deals-siliconangle-25m-2026-10-14.txt`
- Entrepreneur India, 2026-10-15: https://india.entrepreneur.com/business-news/scimplify-raises-usd-25-mn-in-strategic-funding-round, `deals-entrepreneur-25m-2026-10-15.txt`
- Entrepreneur India, 2026-02-28: https://india.entrepreneur.com/entrepreneurs/chemistry-of-systematic-scaling, `deals-entrepreneur-chemistry-of-systematic-scaling.txt`
- Entrepreneur India, 2025-03-13: https://india.entrepreneur.com/?p=2770, `deals-entrepreneur-seriesB-2025-03-13.txt`
- Open Magazine, 2026-10-15: https://openthemagazine.com/business/customers-buy-in-can-scimplify-make-the-chemistry-pay, `deals-openmagazine-customers-buy-in-2026-10-15.txt`
- The Next Web, 2026-10: https://thenextweb.com/news/scimplify-25m-critical-materials-china, `deals-thenextweb-25m-2026-10.txt`
- Evertiq, 2026-10-22: https://evertiq.com/news/2026-10-22-indian-advanced-materials-startup-scimplify-raises-25-million, `deals-evertiq-25m-2026-10-22.txt`
- Lucidity Insights, 2026-10: https://lucidityinsights.com/news/scimplify-raises-25m-funding, `deals-lucidity-25m-2026-10.txt`
- Dealroom News (Entrackr), 2026-07-16: https://dealroom.co/news/139417-scimplify-raises-19m-series-c-doubles-valuation-to-245m/, `deals-dealroom-news-seriesC-filing-2026-07-16.txt`
- Venture Intelligence, 2026-07-17: https://news.ventureintelligence.com/private-equity/speciality-chemicals-maker-scimplify-to-raise-rs.181-cr-led-by-hitachi-ventures, `deals-ventureintelligence-seriesC-filing-2026-07-17.txt`
- Indian Startup News (Entrackr), 2024-08-01: https://indianstartupnews.com/funding/bengaluru-based-scimplify-raises-usd-7-million-in-funding-6792683, `deals-indianstartupnews-seriesA-filing-2024-08-01.txt`
- Krishi Jagran, 2026-04-28 (CSIR-IICT MoU): https://krishijagran.com/news/scimplify-and-csir-iict-partner-to-accelerate-agrochemical-innovation/, `deals-krishijagran-csir-iict-mou-2026-04-28.txt`
- Krishi Jagran, 2026-04-02 (₹1,000 cr; agro positions): https://krishijagran.com/news/scimplify-crosses-1000-crore-revenue-strengthens-its-position-as-a-fast-growing-integrated-chemical-player/, `corpfin-krishijagran-1000cr.txt` (other stream)
- Krishi Jagran, 2025-11 (agro CEO): https://krishijagran.com/news/scimplify-announces-new-agro-business-leadership-structure-sudheer-kumar-appointed-ceo-agro-chemicals, `people-krishijagran-2025-11-agro-leadership.txt` (other stream)
- BusinessLine, 2026-07-09: https://www.thehindubusinessline.com/companies/scimplify-bets-on-ai-semiconductors-and-defence-chemicals-as-new-growth-engines-targets-doubling-revenue/article71202699.ece, `people-businessline-2026-07-09-doubling-revenue.txt` (other stream)
- Economic Times, 2026-03-26: https://economictimes.indiatimes.com/tech/funding/manufacturing-startup-scimplify-in-talks-to-raise-30-40-million-from-hitachi-ventures-others/articleshow/129826083.cms, `people-et-2026-03-26-talks-30-40m.txt` (other stream)
- Bar & Bench, 2026-10-31: https://www.barandbench.com/law-firms/dealstreet/argus-partners-acts-on-scimplify-25-million-series-c-fundraise, `people-barandbench-argus-series-c.txt` (other stream)
- Forbes India, 2025-10-28: https://www.forbesindia.com/article/enterprise/startups/how-three-founders-built-scimplify-to-fill-indias-chemical-supply-gap/2988300/1, `people-forbesindia-2025-10-28-three-founders.txt` (other stream)
- Forbes US via Wayback, 2025-03-12: http://web.archive.org/web/20261117015647/https://www.forbes.com/sites/davidprosser/2025/03/12/why-scimplify-thinks-the-world-needs-a-new-chemicals-supplier/, `opmodel-forbes-prosser-2025-03-wayback.txt` (other stream)
- Forbes Argentina, 2025-03-17: https://www.forbesargentina.com/negocios/esta-empresa-india-quiere-revolucionar-suministro-productos-quimicos-proyecta-facturar-us-100-millones-n69161, `deals-forbesargentina-seriesB-2025-03-17.txt`
- Chemical Weekly, 2025-03-18: https://www.chemicalweekly.com/news/sharednews/article/1276, `deals-chemicalweekly-seriesB-2025-03-18.txt`
- Hans India, 2024-08-09: https://assets.thehansindia.com/business/scimplify-is-revolutionizing-speciality-chemicals-research-and-manufacturing-898227, `deals-hansindia-seriesA-2024-08-09.txt`
- India Education Diary, 2023-12-07: https://indiaeducationdiary.in/?p=476165, `deals-indiaeducationdiary-seed-2023-12-07.txt`
- Global Venturing on Radhika Ananth: `funding-globalventuring-ananth-hitachi.txt` (other stream; URL on its first line)
- Informa, Biostimulants World Congress exhibitor page: https://informaconnect.com/biostimulants-world-congress/sponsors/scimplify/, `deals-biostimulants-world-congress-exhibitor.txt`

Aggregators and analysts (treat as secondary):

- Tofler (charges, subsidiary): https://www.tofler.in/cocreate-global-technologies-private-limited/company/U20119KA2023PTC179006, `corpfin-tofler-cocreate.txt` (other stream)
- Sacra, October 2026: https://sacra.com/c/scimplify/, `deals-sacra-company-profile-2026-10.txt`
- Rupeia deep report, 2026-11-07: https://www.rupeia.com/aif/independent-report/rupeia-deep-report-03-scimplify, `deals-rupeia-deep-report-2026-11-07.txt`
- Third-party snippet: the TekVentures wording came from a LinkedIn post surfaced in search results via https://in.linkedin.com/in/mohith-m (not fetched).

---

## Verification log

Adversarial fact-check run on 2026-12-11. Every claim below was re-checked against the saved local copy named in the dossier (`sources/text/`, `sources/api/`). No live URLs were re-fetched, and no new research was added.

### Confirmed (no change needed)

| # | Claim | Checked against | Result |
|---|---|---|---|
| 1 | Seed USD 3.67M, 3one4 and BEENEXT, 2023-12-07 | `deals-indiaeducationdiary-seed-2023-12-07.txt` lines 170-171 | Confirmed. The article spells the name "Scimplifi"; the founders are the same |
| 2 | Series A ₹59 cr = 17,514 CCPS × ₹33,676; investor split | `deals-indianstartupnews-seriesA-filing-2024-08-01.txt` lines 25-27 | Confirmed (17,514 × 33,676 = ₹58.98 cr; the split sums to ₹58.68 cr) |
| 3 | Series A USD 9.5M announced 2024-08-08; about USD 7.0M at about ₹84/USD | Inc42 and Hans India; ECB ₹83.74 on 2024-08-01 (`corpfin-usd-inr-fy25-series.json`) | Confirmed (derived ₹59 cr / 83.74 = USD 7.05M) |
| 4 | Series B USD 40M, about USD 150M post, co-leads, UMI; 600 customers in 16+ countries; considering buying "one or two" factories | `deals-techcrunch-40m-2025-03-12.txt` lines 11-24 | Confirmed verbatim |
| 5 | Series C filing: ₹181 cr; Hitachi ₹76.15 cr for 3.28%; about ₹2,323 cr; 12,647 CCPS at ₹1,43,012 | `deals-dealroom-news-seriesC-filing-2026-07-16.txt` lines 10-24; Venture Intelligence | Confirmed. Arithmetic re-done: 12,647 × 1,43,012 = ₹180.87 cr; tranche split sums to ₹180.86 cr; 76.15 / 0.0328 = ₹2,321.6 cr |
| 6 | USD 25M round led by Hitachi Ventures; Henkel and Teknor Apex new investors and customers; USD 80M total equity; USD 250M post from "a person familiar" | `deals-techcrunch-25m-2026-10-14.txt` lines 13-15 | Confirmed |
| 7 | "The investors are strategic investors who are also our customers. These include Hitachi, Teknor Apex, and Henkel." | `people-mint-2026-10-14-hitachi.txt` line 150 | Verbatim |
| 8 | Teknor Apex to be a US manufacturing partner; three anonymised cases | `deals-globalventuring-hitachi-25m-2026-10-14.txt` lines 8, 17-19 | Confirmed verbatim; all three remain company claims |
| 9 | Customer names in Mint and Inc42 lists (Henkel, Coromandel, Dr Reddy's, Coherent, Holcim, BASF, Sanyo, Marubeni, plus TDK and Mankind in Mint) | Mint line 161; Inc42 line 40 | Confirmed |
| 10 | TechCrunch: TDK, BASF and Hitachi as customers; 1,000+ customers; 40+ countries; USD 200M run rate; US about USD 60M; 45-50% energy, electronics and defence; 340 staff and about 70 scientists | `deals-techcrunch-25m-2026-10-14.txt` lines 25-31 | Confirmed; all founder claims |
| 11 | Charges: 14 charges, ₹509.3 cr total; ₹391.3 cr March-September 2026; ₹477.3 cr September 2025-September 2026 | `corpfin-tofler-cocreate.txt` lines 834-891 | All 14 amounts and dates match. Sums re-computed and correct |
| 12 | USD/INR ₹95.2 (implied by Inc42 "$25 Mn (around ₹238 Cr)") | `corpfin-usd-inr-frankfurter.json`: ECB ₹95.16 on 2026-10-14 | Consistent. ₹509.3 cr is about USD 53.5M (derived) |
| 13 | UAE subsidiary Scimplify Chemtech FZ-LLC; Tracxn lists no acquisitions | Tofler lines 956-965; `corpfin-tracxn.txt` line 425 | Confirmed |
| 14 | ET March 2026: USD 30-40M at about USD 300M post; about USD 100M run rate; 35+ countries; JVs "on its agenda" | `people-et-2026-03-26-talks-30-40m.txt` lines 85-103 | Confirmed, from unnamed sources |
| 15 | BusinessLine: 500+ partners, about 90% in India; China sourcing; ₹15 cr lab; ₹25-30 cr annual R&D; profitable for four months excluding R&D | `people-businessline-2026-07-09-doubling-revenue.txt` lines 277-282 | Confirmed |
| 16 | Flame-retardant case (2024) and the 2022 origin story | `people-forbesindia-2025-10-28-three-founders.txt` lines 49-58 and 100 | Confirmed |
| 17 | Angel list | `deals-entrepreneur-seriesB-2025-03-13.txt` line 18 | Confirmed. The source names Sanjiv Rangrass's affiliation as Capria Ventures |
| 18 | Radhika Ananth left Accel in December 2024 | `funding-globalventuring-ananth-hitachi.txt` line 99 | Confirmed |
| 19 | Krishi Jagran agro rank claims (top 3 potassium humate, top 4 emamectin benzoate, top 10 profenofos exporters) | `corpfin-krishijagran-1000cr.txt` lines 240-246 | Confirmed as article text; still a weak, company-style claim |
| 20 | Agro CEO Sudheer Kumar appointed November 2025 | `people-krishijagran-2025-11-agro-leadership.txt` lines 210-234 (2025-11-28) | Confirmed |
| 21 | LinkedIn: CPHI booth 1A51 on 23-25 November 2026; SEMICON Japan at Tokyo Big Sight on 9-11 December 2026; IISc showcase; Sumitomo and Marubeni in a 3one4 post; CASE post; Houston address | `deals-linkedin-company-page.txt` | Confirmed |
| 22 | Site: "over 150 manufacturers", the onboarding steps, the webinars, "30+ countries", Dr. Javed Iqbal | `deals-site-manufacturers.txt`; `deals-site-about-us.txt` | Confirmed |
| 23 | Rupeia "customer-investor concentration"; TNW "not Europe"; Mint "US and Europe" | Rupeia line 196; TNW line 8; Mint line 129 | Confirmed |

### Corrected

| # | Original | Problem | Change made |
|---|---|---|---|
| C1 | Founding date: "The 2024 date is a translation error" | The Forbes US original (`opmodel-forbes-prosser-2025-03-wayback.txt` line 766, written 2025-03-12) says "last September", which means September 2024. Forbes Argentina translated it faithfully. The error is in Forbes US. Tofler gives incorporation on 22 September 2023 | Reconciliation row rewritten |
| C2 | Hetero Labs row: source "Same" (that is, repeated by Inc42 and Mint) | Hetero appears only in the Entrepreneur India fact sheet, not in the Inc42 or Mint lists | Source cell corrected |
| C3 | "13 lenders" (Summary and lesson 2) | Catalyst Trusteeship is a security trustee, not a lender | Now "13 charge holders (12 lenders plus one security trustee)" |
| C4 | Series A and Series C rows called "allotment" | The filings reported are special resolutions *to issue* CCPS. The 2024-08-01 and 2026-07-16 dates are Entrackr report dates, not resolution dates | Rows relabelled, in both the dossier and `data/deals.csv` (D002, D008) |
| C5 | Profitability quote "running at breakeven for the last six months" | The quote left out the qualifier "At an operational level" | Full quote restored |
| C6 | "The founders dropped the marketplace model because buyers wanted depth and accountability" | The source says they "initially considered a marketplace approach" and that "customers are looking for depth and technical expertise". "Accountability" is not in the source | Replaced with verbatim wording and a line reference |
| C7 | "revenue reported gross, which is why…" stated as fact | No accounting-policy source | Marked `[UNVERIFIED]` and softened to an explanation |
| C8 | "In 2024 the book was mostly agro inputs and pharma intermediates" | Inference stated as fact. The 45-50% figure is a founder claim | Labelled as inference and founder claim; added the "<15% a year earlier" baseline from TechCrunch |
| C9 | ET's March 2026 JV agenda called a "Stated intent" | It came from an unnamed source, not the company | Relabelled "Reported intent (unnamed source)" |
| C10 | US run rate of about USD 60M and USD 7.5M allocation stated as fact in the expansion table | These are founder claims | Labelled as founder claims (TechCrunch) |
| C11 | "Scimplify USA" and "Scimplify US Labs" LinkedIn pages | Not in any saved source | Marked `[UNVERIFIED]` (dossier and D053) |
| C12 | India offices "Bengaluru, Hyderabad, New Delhi, Mumbai and Vadodara" | The contact page lists Gurugram, not New Delhi. New Delhi comes from LinkedIn | Corrected, with line reference |
| C13 | SEMICON Japan "Exhibitor/attendee" or "attending/exhibiting" | The post says "Our team is in Tokyo" and names no booth | Now "Team attending (no booth stated)" |
| C14 | CSIR-IICT MoU rated "strong" and dated 2026-04-28 as the signing date | The article reads as a company release. 2026-04-28 is its publication date | Downgraded to medium (dossier and D049); date labelled as the article date |
| C15 | Krishi Jagran ₹1,000 cr article: only the "goal" was reported | The headline says "crosses ₹1000 crore revenue" with no period. BusinessLine calls the figure cumulative since 2023. A reader could mistake it for annual revenue | Clarifying paragraph added; line range corrected to 238-266 |
| C16 | FY25 revenue "₹200 cr (about USD 24M)" with no rate given | Rate missing. Mint/Tracxn gives ₹204.3 cr | Now about USD 23.4M at ₹85.44/USD (ECB, 2025-03-31, derived); the Mint figure is noted |
| C17 | TechCrunch line citation "line 22" for the process-transfer claim | Line 22 is an image credit | Corrected to lines 18 and 23; "about 500 third-party plants" changed to "more than 500 partner facilities" (source wording) |
| C18 | "₹3-6 lakh … roughly 0.1-0.2%" | Upper bound miscalculated: 6 lakh / 25 cr = 0.24% | Corrected to 0.1-0.24%, with the derivation shown |
| C19 | "Caution" bullet stated as fact that the speed depends on familiar chemistries | Inference. TechCrunch says "In some cases" and "timelines … vary" | Relabelled as inference, with the qualifiers quoted |
| C20 | Hitachi Ventures "does not list any Indian portfolio companies" given without a date | Statement dated 2025-09-03 | Date added |
| C21 | UMI described as a "Tokyo-based chemicals and materials VC" and as "the first Japanese capital" | The description is not in the saved sources; "first" is an inference | Marked `[UNVERIFIED]` and labelled as inference |
| C22 | Teknor Apex "US polymer compounder" | Not in the saved sources. Global Venturing calls it a "materials company" | Wording now follows the source, and the gap is noted |
| C23 | Hurun U35 dated 2026-11 | LinkedIn relative dates point to October or November 2026 | Date range given |
| C24 | 3one4 stake of 15.54% given without context | That is post-July-tranche per Venture Intelligence. Mint/Tracxn gives 15.2% | Both figures given |
| C25 | Henkel Ventures lead | The saved Global Venturing article links a Henkel Ventures profile under "other participating investors" | Noted as suggestive; still `[UNVERIFIED]` |
| C26 | D038 counterparty "Coherent Corp." | The entity identification is an inference | Now "Coherent (entity inferred as Coherent Corp.)" |

### Not refuted but still weak

- All named customers come from company-supplied lists. None has been confirmed by the customer.
- Every run-rate, customer-count, profitability and revenue-mix figure is a founder claim. The only audited-derived numbers are FY24 and FY25 revenue and loss, reported by aggregators from MCA filings.
- The Sumitomo/Marubeni "commercial partnerships" rest on one investor-marketing post.
- TekVentures as Teknor Apex's investing vehicle rests on a search snippet.
- The 2026-07-16 CCPS tranche (about USD 19M) and the announced USD 25M have not been reconciled by any filing.
- This check found no dead URLs, because only local copies were checked. Live URLs were not re-fetched in this pass.

---

## Addendum: What Scimplify actually ships: trade-flow, product-registration and supplier-disclosure evidence of product mix and customers

*Added 2026-12-11 as a gap-fill. This addendum uses non-company sources only. Row-level data is in `data/trade-flows-and-registrations.csv` (TF001-TF078) and `data/deals.csv` (D069-D088). Local sources are under `sources/text/shipments-*`. A catalogue entry, a marketplace listing or a registration is never treated as evidence of a sale. Registrations show capability or intent. Shipment records, purchase orders and court records show transactions. "Third-party snippet" means a free aggregator preview of customs data: it is partial, and partner names may be masked.*

### A. What the evidence is, by type

| Evidence type | Rows | What it shows | Strength |
|---|---|---|---|
| US customs bills of lading (ImportGenius snippets) | TF001-TF021 | Cocreate (and once Scimplify Chemtech FZ-LLC, UAE) ship **antimony trioxide** in container lots to Sandery Polymers (NJ), NeugenLabs (FL) and its own importer Scimplify Labs USA Inc. They also ship bulk **sodium metabisulphite, tetrapotassium pyrophosphate, glycine and choline chloride 70%**. A long tail of sub-500 kg lots covers methyl furfural, zirconium oxide and metal octoates. Scimplify Labs USA also imports ATO from another Indian producer (Chemico) and dimethyl carbonate and calcium peroxide from China | Medium (third-party snippet; no values) |
| India import records (ImportGenius) | TF022-TF026 | Imports of China-origin ATO via Dubai, about 220 t of Egyptian coated calcium carbonate, 20 t of Mitsui EVA copolymer, and 2.5 t of isoxadifen-ethyl from China | Medium |
| Vietnam export declarations naming Cocreate as buyer (52wmb) | TF027-TF034 | Recurring ultrafine calcium carbonate; **yellow phosphorus P4 99.9%**, two lots with amounts 282,240 and 555,840 (currency not stated, probably USD `[UNVERIFIED unit]`); and a bismuth sample from the Nui Phao mine | Medium |
| Export records (NBD snippet), **new** | TF069-TF071 | Triisobutyl phosphate 2 x 0.40 MT to the Philippines; NPK 19:19:19 fertiliser to Uganda; an **omeprazole sample** to Bangladesh. The profile shows 22 records and 11 buyers, with names masked | Medium-weak |
| Supplier exchange disclosures (Umiya Tubes, BSE 539798) | TF035-TF037 | Cocreate purchase orders for **yellow tungsten oxide and ammonium paratungstate**: INR 12.56 crore incl. GST (6 MT, 2026-04-02) and INR 9.64 crore incl. GST (3 MT YTO + 2 MT APT, 2026-04-22). Umiya disclosed on 2026-04-24 that "a major order" was cancelled. The order and the reason were not identified | Medium (press reports of filings; filing body still not retrieved) |
| Supplier financials (context) | D070 | Umiya's revenue from operations was Rs 1,358.71 lakh in Q1 FY27 (Apr-Jun 2026) and Rs 154.02 lakh in Q2 FY27 ("Rs. in Lakhs", `shipments-umiya-tubes-q2fy27-results.txt:146-157`). The size of the Q1 spike matches the Cocreate tungsten orders (inference, derived). After Q1, the supplier's revenue fell by about 89% (derived) | Strong as numbers; the link is an inference |
| US federal litigation, **new** | TF066-TF068, D084-D085 | (1) *Pegasus Maritime v. Cocreate et al.*, S.D.N.Y. 1:25-cv-10050, filed 2025-12-03. This was a carrier **interpleader** naming Sandery Polymers as "First Consignee" and Scimplify Labs USA Inc as "Second Consignee". It was voluntarily dismissed without prejudice on 2026-01-16. (2) *Sandery Polymers Corp. v. Cocreate Global Technologies and Scimplify Chemtech FZ-LLC*, D.N.J. 3:2026cv12637, filed 2026-09-24, "diversity breach of contract" (search-summary level only, `[UNVERIFIED]` in the primary docket). (3) Two days after case (1) was filed, PHMSA published special permit 22112-N for Sandery to move **antimony trioxide** one time "in non-UN Standard packagings that are not marked or labeled" (FR Doc. 2025-22033) | (1) Medium; (2) Weak-medium; (3) Strong as a record, but its link to Cocreate's cargo is an inference |
| CIB&RC domestic registrations | TF038-TF057, D081-D083 | TIM (technical indigenous manufacture) approvals: flonicamid, picoxystrobin, trifloxystrobin, pinoxaden, topramezone, propaquizafop, and boscalid. **Boscalid was first rejected for "NIL A.I. Content reported in the ATR received from CIL"** (`shipments-cibrc-rc-468-minutes.txt:1551-1555`) and approved on follow-up at the 477th RC. Import-only approvals cover seven Chinese technicals. 282 CRs were re-endorsed to a Hanumangarh (Rajasthan) factory address, and 127 CRs were renamed from Agriserve to **Scimax Agrosciences** | Strong as registrations; none are sales |
| CIB&RC export registrations, **new** | TF072-TF076, D087 | At least **14 "manufacture for export" approvals for technical-grade actives**: chlorantraniliprole (93% and 96%), pyroxasulfone, pymetrozine, dinotefuran, tembotrione, paclobutrazol, metribuzin (two grades), deltamethrin, quinalphos, fluxametamide, hexaconazole and permethrin. There are also more than 25 export formulation approvals. Four approvals for export to ETG entities (Burkina Faso, Rwanda, Zimbabwe) name the buyer and quantity: 47,320 L in total (derived) | Strong as registrations; none are sales |
| CIB&RC indoxacarb action, **new** | TF077, D088 | The 477th RC (2026-10-23) ordered S/R-isomer specification and "stereoisomer profiling" for all indoxacarb formulations, "prospectively as well as retrospectively". Annexure 3.3.1 lists **Cocreate for 5 indoxacarb products and Scimax for 2** | Strong |
| Pharma and EU registries | TF062-TF065 | EDQM CEP: no holder Cocreate, Scimplify or Scimax (positive control worked). openFDA NDC: no labeler match. **USFDA DMF list: still not checked.** The Q3 2026 XLS (`fda.gov/media/192069`, "Content current as of: 10/13/2026") redirects to FDA's abuse-detection page. Web and PharmaCompass searches found no DMF held by Scimplify. PharmaCompass lists 28 Scimplify catalogue APIs and intermediates, which is a listing, not a filing. **ECHA REACH: still not checked** (ECHA CHEM API 403) | CEP and NDC negatives are firm. DMF and REACH are `[UNVERIFIED]` |
| Listed-company disclosures beyond Umiya, **new** | TF078 | Web searches of bseindia.com, nseindia.com and Business Standard BSE-announcement pages found **no other listed company** naming Cocreate or Scimplify as buyer or supplier. Four candidate pages were fetched and none mention either name. This is a search-engine-level negative: BSE full-text search was not accessible | Weak negative |

**The "REACH registered\*" badge.** The badge is templated on every product page (see 03 §"Compliance badges"). This check found no third-party evidence to support it, but it did not disprove it either. Under REACH, a non-EU manufacturer registers through an EU-based "only representative" (https://echa.europa.eu/only-representative-communication-supply-chain-who). So even a working ECHA search would show the OR's name, not Scimplify's. The test needs either the OR's identity from Scimplify or a substance-level dossier search.

### B. Implied revenue mix vs the company claim

The evidence cannot produce a revenue split. US bills of lading carry no values. India export data is masked or paywalled. Registrations are not sales. What it does support:

- **Metals, critical minerals and inorganic commodities dominate every transaction record that has a size attached.** Of the US-customs mass that Cocreate or its UAE entity shipped, antimony trioxide is 142,130 kg (53.5%). Bulk commodities (sodium metabisulphite, TKPP, glycine, choline chloride) are 122,480 kg (46.1%). Specialty organics, metal octoates and zirconia together are 991 kg (0.4%). The total is 265,601 kg. *(derived from TF001-TF018. Third-party shipments to Scimplify Labs USA are excluded. Mass is not revenue.)* The only rupee-valued sales-side evidence is the tungsten purchase orders (INR 22.2 crore incl. GST across two orders, one of which was cancelled; derived). The largest valued purchases are Vietnamese yellow phosphorus (838,080 in an unstated currency, two lots).
- **Organic intermediates for agro have a large regulatory footprint but almost no visible trade.** The footprint is 282 + 127 registration certificates, 7 TIM technicals, 7 TI import sources, at least 14 export technicals and the ETG export approvals. The visible trade is one 2.5 t isoxadifen-ethyl import and the ETG export approvals (approved quantities, not shipments). Formulated agro goods sold within India would not appear in customs data at all. Their absence from trade records is therefore **not** evidence that they are small.
- **Pharma APIs and intermediates:** one omeprazole sample record, no CEP, no NDC labeler, and no DMF found (not checked against the FDA list). No non-company evidence shows pharma revenue.
- **Company claim** (founder, TechCrunch 2026-10-14): "Energy, electronics, and defense now account for about 45% to 50% of Scimplify's revenue, up from less than 15% a year ago" (`deals-techcrunch-25m-2026-10-14.txt:27`). **Assessment:** the direction is **consistent** with the evidence, because the visible export trade has shifted to antimony, tungsten and phosphorus. The figure **cannot be verified**. The records show what was shipped, not end use. Antimony trioxide sold to a polymer company and yellow phosphorus could each be classed as "electronics/energy" or as "industrial", depending on how the company defines the segments. The visible records also include a sizeable bulk-commodity stream (calcium carbonate, metabisulphite, phosphates, glycine, choline chloride) that fits none of the three claimed segments. That stream is not mentioned in the claim.

**Best reading (inference):** the export and trading book is mostly metals, minerals and bulk inorganics resold from third-party producers. The UAE and US entities act as contracting parties and importers of record. The multi-step organic chemistry sits in a separate agro registration and formulation business (Cocreate agro and Scimax), which is mostly domestic and therefore hard to see in trade data. The litigation in the antimony line (D084-D085) is the first non-company evidence of an operational failure. It contradicts 05 line 185 ("No Scimplify-specific failure (... court case) was found").

### C. What this means for DeepRealm's by-product/impurity triage

- **The visible high-volume flows do not need transition-state work.** Antimony trioxide, tungsten oxide/APT, yellow phosphorus, calcium carbonate and bulk salts are bought and resold. For these, Scimplify's problem is sourcing, packaging (see the PHMSA permit), contracts and credit, not reaction pathways.
- **The agro technical book is where triage applies, and it is concrete.** Scimplify holds export registrations for multi-step technicals (chlorantraniliprole, pyroxasulfone, tembotrione, fluxametamide, pymetrozine, dinotefuran) and TIM registrations (flonicamid, picoxystrobin, trifloxystrobin, pinoxaden, topramezone, propaquizafop). Each needs a reproducible impurity profile against the registered source specification. Two named quality events stand out. First, the **boscalid TIM rejection for "NIL A.I. content"** at the referee lab. Second, the **retrospective indoxacarb S/R-isomer requirement**, which covers 7 group registrations. The indoxacarb issue is mainly chiral analysis and source traceability, not reaction pathways. Its relevance to QM triage is indirect: the plausible link is epimerisation or isomer drift, which is an inference.
- **Who to approach.** The chemistry is most likely run at partner or loan-licence plants. The factory address is Hanumangarh, and its ownership is not stated. Scimplify is therefore more plausible as a **channel** to the plants making those technicals, or as a buyer of reports for specific agro technicals, than as a direct customer for its metals volume. This matches the first-deal thesis (agro process R&D, one reaction step; `research/synthesis/06-first-deal.md` §0). The approach should be to the agro leadership, not to the materials and AI team.

### D. Gaps (still open)

1. USFDA DMF list holder check: the XLS download is blocked by fda.gov bot protection. It needs a manual browser download.
2. ECHA REACH: the ECHA CHEM API returned 403. The OR identity is unknown.
3. BSE/NSE full-text search beyond Umiya: only a search-engine-level negative. The text of the Umiya cancellation filing was still not retrieved, so which order was cancelled and why remain unknown.
4. The complaints in both US cases (PACER) are not retrieved: the product, amounts claimed, and status of the D.N.J. case.
5. Values for the US bills of lading, and unmasked Indian export data (Volza, Seair, Eximpedia and Zauba are paywalled; searches returned no free Scimplify snippets).
6. Scimax Agrosciences' list of 127 CRs by product, and any Scimax manufacturing licence. Only the name change and two indoxacarb listings are visible.
7. Whether any export-registered technical was actually manufactured or shipped. No shipment record of any agro technical export was found.

### E. Sources (new in this addendum; earlier ones are in the CSV rows cited above)

- PacerMonitor, Pegasus Maritime v. Cocreate et al. (1:25-cv-10050): https://www.pacermonitor.com/public/case/61595550/Pegasus_Maritime,_Inc_v_Cocreate_Global_Technologies_Private_Limited_et_al, `sources/text/shipments-us-litigation-cocreate.txt:5-19` (fetched 2026-12-11)
- Justia, Sandery Polymers Corp. v. Cocreate et al. (3:2026cv12637): https://dockets.justia.com/docket/new-jersey/njdce/3:2026cv12637/609477 (search summary only), `shipments-us-litigation-cocreate.txt:21-25`
- Federal Register FR Doc. 2025-22033 (PHMSA special permits, 2025-12-05): https://public-inspection.federalregister.gov/2025-22033.pdf, `sources/text/shipments-fr-2025-22033-phmsa-special-permits.txt:134-140`
- NBD trader profile: https://en.nbd.ltd/trader/info/I9NBD252307810, `sources/text/shipments-nbd-cocreate-exporter.txt`
- CIB&RC RC minutes 468, 470, 472, 474 and 477 (ppqs.gov.in; URLs in TF072-TF077), `sources/text/shipments-cibrc-rc-4*-minutes.txt` at the line numbers given in the CSV
- FDA DMF list page (checked 2026-12-11): https://www.fda.gov/drugs/drug-master-files-dmfs/list-drug-master-files-dmfs
- ECHA only-representative guidance: https://echa.europa.eu/only-representative-communication-supply-chain-who
- Umiya Tubes Q2 FY27 results: `sources/text/shipments-umiya-tubes-q2fy27-results.txt:146-157`
- TechCrunch 2026-10-14 (company claim): `sources/text/deals-techcrunch-25m-2026-10-14.txt:27`
