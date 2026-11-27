# Account-database tools

All scripts are Python 3 stdlib unless noted. Use `python3 -I <script>` for scripts that read
untrusted files. `venv/bin/python` (has openpyxl) is for building spreadsheets.

## Record tools (written up front)
- `validate_record.py <raw.json>...` — schema + evidence-rule check for an account record. Run until OK.
- `list_claims.py <raw.json>` — every checkable claim in a record (ref, summary, url, quote), JSON lines.
- `merge_verdicts.py <raw.json> <verdicts.json> <final.json>` — attach verifier verdicts.

Later sections below are appended by the prep agents (append with `cat >>`, never overwrite).

## researcher_db.py — company signal in the local researcher snapshot
`python3 -I researcher_db.py company "<pattern>" ["<alias>" ...] [--word]` and `python3 -I researcher_db.py stats`.
- Source: `/home/mk/deeprealm/operations/data/exports/researchers_latest.db` (table `researchers`, 269,774 rows, snapshot 2026-06-04), opened `mode=ro`.
- Reports (1) rows whose `affiliation` contains any pattern (case-insensitive substring; `--word` = whole-word), (2) how many of those have comp-chem topics (spec keywords: DFT, density functional, quantum chemistry, molecular dynamics, cheminformatics, QSAR, machine learning potential, computational chemistry, molecular modelling/modeling, retrosynthesis; matched on `topics` JSON + `primary_field`, with a second "broad" count adding ab initio / computational materials / the `drug_discovery_computational` tag), (3) top 5 by h-index with ONLY name, affiliation, topics (COMP marks a keyword hit).
- Privacy: only name, affiliation, country, h_index, primary_field, topics are ever SELECTed. Email/phone/profile/ID columns are never read.
- Test results (rows / spec-keyword comp-chem / broad): basf 93/11/27, syngenta 32/0/9, upl 1/0/0, aarti 0/0/0, divi 330/20/27 (all noise: "Division of ..."; 0 with --word), "dr. reddy" 21/2/6, "tata chemicals" 1/0/0, 3m 17/3/3 (one hit is "INC3M" a CNRS lab).
- Limitations: (a) Academic bias: the snapshot is built from academic-style author profiles, so only ~5k rows have an obvious corporate keyword (Inc/Ltd/GmbH/Pharma/Chemicals...) and ~16k have a short "Name (Country)" non-university affiliation; companies are a small slice of 270k and per-company counts are tiny (single digits to ~100). (b) 35,359 rows (13%) have no affiliation. (c) Zero rows is NOT evidence of no computation: aarti and "divi's" are absent (Aarti/Divi's publish little); affiliation is one OpenAlex institution string per person, so people moved/retired/historic authors (e.g. 1990s BASF/3M authors) are counted. (d) Topic tags are auto-assigned OpenAlex topics plus pipeline tags (e.g. `dft_chemical_physics`) at paper level, so a hit means "wrote on a related topic", not "is a computational chemist". (e) Substring matching on short patterns (upl, divi, 3m, aarti) is noisy; use `--word` or a longer alias (e.g. "UPL Limited", "Divi's Laboratories"). (f) Snapshot is dated 2026-06-04; it does not refresh.

## openalex_company.py — OpenAlex institution and works counts
`python3 -I openalex_company.py institution "<name>"` lists institution ids, country, type (company/education/...), works_count. `python3 -I openalex_company.py works <institution_id> "<query>"` counts works dated within the last 5 years (from_publication_date = today minus 5 years) with that institution on an authorship, matching OpenAlex `search` (supports uppercase OR / AND / quoted phrases), and prints the exact request URL plus 3 sample titles.
- Free official API, stdlib only, serial requests with a 0.25 s minimum gap (<=4/s, under the 5/s cap), retry on 429/503, honest User-Agent. Optional `OPENALEX_MAILTO` env var adds `mailto=` for the polite pool.
- Tests (query "density functional theory OR molecular dynamics OR quantum chemistry OR cheminformatics", run 2026-11-03): BASF (Germany) I4210107087 = 312; Syngenta (United Kingdom) I4210087094 = 89; Dr. Reddy's Laboratories (India) I4210117495 = 23 (several are DFT/docking add-ons to synthesis papers); Tata Chemicals (India) I2800685081 = 1.
- Limitations: OpenAlex splits a company into per-country institution ids (BASF has 11, Syngenta 10), so sum across ids or the count undercounts (works can double-count if co-authored across ids, so do not simply add). Not every company exists (Aarti Industries, Divi's, UPL returned no company institution; "UPL" search returns universities). Search matches title, abstract and full text, so counts are an upper-bound signal; they do not distinguish computation from experiment. Affiliation tagging in OpenAlex lags for recent papers.

## annual_report.py
Extract R&D and revenue disclosures from annual-report PDFs. Python 3 stdlib only; needs the `pdftotext` (and optionally `pdfinfo`) binary. Files go to `../ar/` (next to `tools/`).

```
python3 -I tools/annual_report.py fetch-url <url> [<out.pdf>]   # relative out path lands in ar/
python3 -I tools/annual_report.py links <page.html> [regex]     # list hrefs of a saved IR page
python3 -I tools/annual_report.py rd  <pdf> [--context N]       # default +/-3 lines, page-numbered, '>>' marks matches
python3 -I tools/annual_report.py rev <pdf> [--all]             # 'Revenue from operations' lines tagged standalone/consolidated
```
- `rd` matches: Research and Development, R&D, Expenditure on R&D, Technology Absorption, scientist(s), patent(s). The text is cached as `<pdf>.layout.txt` (pdftotext -layout). Overlapping windows on a page are merged. Expect about 50-90 hits in a 400-page report; the Technology Absorption annexure (Companies Rule 8(3), Board's Report) and the "R&D expenses" note to the financial statements are the ones to read.
- `rev` section tag (standalone/consolidated) is the last "Statement of Profit and Loss" heading seen; it is a heuristic. Lines tagged `unknown` are MD&A/narrative. Take the figure from the line tagged with a statement section and open the page to confirm the units (Rs crore vs lakh vs million).
- Two-column Board's Report pages interleave in `-layout` mode (annexure items from left and right columns mix). For those pages re-read with plain `pdftotext -f N -l N <pdf> -` (reading order) and quote that.
- **Rate limit / honesty:** User-Agent `DeepRealm-Labs-research/1.0`; at least 3 s between requests to the same host (state in `ar/.rate_limit.json`, shared across runs). Never retry with other headers.
- **BLOCKED:** HTTP 401/403/429/451/503, a captcha/bot-check page, or a login redirect prints `BLOCKED status=... reason=...` and exits 2. Record the source as blocked and find another legitimate source (company IR site, other exchange copy). Do not disguise the client.
- **TLS failures:** `www.godeepak.com` has an incomplete certificate chain (CERTIFICATE_VERIFY_FAILED, also in curl). The tool does not disable verification; it prints an ERROR and exits 1. Use the company's own S3/CDN copy of the same file instead.

### Locating an annual-report URL by web search
1. Search `"<Company> annual report 2025-26 pdf"` and `site:<company-domain> annual report`; also `<company> investor relations financial results`. Prefer the company's own domain. NSE (`nsearchives.nseindia.com/annual_reports/...`) and BSE (`bseindia.com/bseplus/AnnualReport/...`) host copies, which may block plain clients; use them only if `fetch-url` works.
2. Common IR page patterns: `/investors`, `/investor-relations`, `/financials/annual-reports`, `/financial-results`, `/shareholder-information`, `/investors/annual-reports`. Annual reports are usually one PDF per year under `/wp-content/uploads/<yyyy>/<mm>/...` (WordPress, often on an S3 bucket linked from the page) or `/Documents/...`.
3. If the IR page is HTML only, `fetch-url` it, then `links <page.html> 'annual|AR-'` to find the PDF link. JS-rendered pages may give no links; then use a search result's direct PDF link or a rendering tool to read the page's hrefs.
4. Check the entity: groups have several listed or filing entities (e.g. Deepak Nitrite "DNL" vs Deepak Phenolics "DPL" both on godeepak.com, with similar file names `DNL-AR-2025-26.pdf` vs `DPL-AR-2025-26.pdf`). Check page 1 and the CIN/company name before trusting numbers. FY labels: "2025-26" = year ended 31 March 2026, usually published June-August 2026.
5. Integrated reports (BRSR + Board's Report + financials) run 300-450 pages; the Board's Report annexure is typically around page 280-290 of 460.

### Failure modes
- Wrong entity or subsidiary report (see above); the subsidiary's annexure may say "R&D expenditure: NIL" and the real spend sits in the parent.
- R&D reported on different bases: Board's Report (capital + recurring), note to accounts (capex, revenue, D&A), standalone vs consolidated (consolidated may add subsidiary R&D). Always record which, and whether capex is included.
- "R&D as % of turnover" in the annexure uses standalone turnover (check by dividing).
- Scanned PDFs have no text layer: `rd` prints 0 matches; OCR is not included. Ligatures drop letters in extracted text ("Pro t", "re neries").
- Many Indian reports state R&D only as a percentage or not at all; a missing line is not evidence of zero spend.

## eu_scoreboard.py

Fuzzy lookup (difflib) of companies in the EU Industrial R&D Investment Scoreboard CSV (`../prep/eu_scoreboard.csv`).

- `python eu_scoreboard.py lookup "<company>"` prints the top 3 matches: score, company, sector, country, R&D EUR m, intensity, net sales, year.
- `python eu_scoreboard.py convert <scoreboard.xlsx> [out.csv]` (use venv python, needs openpyxl) normalises the xlsx to the 7-column CSV. Header mapping is regex-based and untested against the real file; check the stderr mapping printout.
- STATUS: the data file could not be fetched (HTTP 403 to non-browser clients; see `../prep/eu_scoreboard.SOURCE.txt`). Until a human downloads the 2025 world top 2000 xlsx and runs `convert`, `lookup` exits with a "CSV not found" error. No lookups have been verified.

## dsir_lookup.py and unlisted-company revenue

### (a) DSIR recognised in-house R&D units: PARTIAL, 2017 snapshot only
- `python3 -I tools/dsir_lookup.py "<company>" [--top N] [--json]` fuzzy-matches against `prep/dsir_units.csv`
  (1,996 units; columns: sl_no, recognition_number, unit_name_first_line, company_name_and_address, rd_unit_location,
  state_in_rd_location, sector (always empty: not in source), valid_upto, valid_upto_remark, as_of, source_url).
  Parser: `prep/parse_dsir_pdf.py` (bbox columns from `pdftotext -bbox`). Row count matches the directory preface (1,996).
- **Source and vintage:** "Directory of Recognised In-House R&D Units, December 2017", served from DSIR's own S3WaaS site
  `https://s3d860edd1dd83b36f02ce52bde626c653.s3waas.gov.in/document/directory-of-recognized-in-house-rd-units-december-2017/`
  -> PDF `https://cdnbbsr.s3waas.gov.in/s3d860edd1dd83b36f02ce52bde626c653/uploads/2020/04/2020042455-1.pdf`.
  Plain request, honest User-Agent, HTTP 200. Preface quote: "As on 31st December 2017, there are 1996 in-house R&D units having valid recognition."
- **Do not over-read it.** Valid-upto dates are 2018-2022, so a hit shows recognition existed in 2017, not that it is valid today,
  and a miss does NOT mean no recognition (e.g. Aragen/GVK Biosciences, Aarti Industries, Anupam Rasayan are not in it).
  Cite hits as "DSIR directory Dec 2017, recognition no. TU/IV-RD/xxxx, valid upto dd.mm.yyyy", never as current.
- Name column: the PDF gives company name and registered address in one cell, so `unit_name_first_line` can truncate a
  wrapped name (e.g. "Zoetis Pharmaceutical Research Pvt."); matching uses line 1, lines 1+2 and any "formerly" line.
  `state_in_rd_location` is filled only when the R&D location text names a state (about 40% of rows); no city-to-state inference.
- **Blocked (reported, not worked around):** `https://www.dsir.gov.in/` and the current directory
  `https://www.dsir.gov.in/static/uploads/2025/11/52f958662514cd533f9daab221e5572b.pdf` return HTTP 403 "Access Denied" (Akamai);
  `https://dsir.gov.in/` 301s to the same 403. `https://www.data.gov.in/search...` and `/catalogs...` return 403.
  Wayback (`web.archive.org`): `archive.org/wayback/available` returned 429, the CDX endpoint was "Temporarily Offline" (503) and
  then answered 200 but with no dsir.gov.in capture of the directory found within the time spent; no archived copy of the 2025 list was obtained.
  `igstc.org/html/pdfs/DSIR-recognised-Indian-industries.pdf` fails TLS verification (certificate error); not fetched with verification off.
  Scribd copy needs login; skipped. Retry later: Wayback CDX for `dsir.gov.in/static/uploads/*`, and the data.gov.in catalogue.

### (b) Revenue of UNLISTED Indian companies from free rating rationales: WORKS
Method: (1) web-search "<company> rating rationale"; (2) fetch the rationale with `tools/fetch_rating_doc.py <url> <outdir> --quote "..."`
(honest UA; saves raw + clean text; verifies the quote verbatim); (3) record value in the document's own unit/basis/period, the
document date, and the URL; (4) confirm unlisted status separately (rationale text such as "planned IPO", or "Private Limited").
Always cite which basis: Crisil "revenue/operating income" is Crisil-adjusted and usually consolidated; ICRA shows both
"ICRA Adjusted" and "Company reported" (Indofil FY2024: 3,260.0 vs 3,069.6, so state which one); Acuite says "group revenue".
Evidence (all fetched 2026-11-03; full quotes in `prep/unlisted_revenue_evidence.json`, each verified verbatim):
| Company | Value | Basis / period | Rating doc (date) |
|---|---|---|---|
| Aragen Life Sciences Ltd (CRDMO; unlisted: "planned IPO") | Rs 1,845 crore | FY2025, Crisil combined with wholly owned overseas subs | Crisil, 22 Jan 2026, `https://www.crisilratings.com/mnt/winshare/Ratings/RatingList/RatingDocs/AragenLifeSciencesLimited_January%2022_%202026_RR_376329.html` |
| Gharda Chemicals Ltd (agrochemicals, dyes; unlisted: ICRA's 5 Jan 2024 MGM Consulting rationale lists "the initial public offering (IPO) of GCL" as a future liquidity event, `https://www.icra.in/Rating/ShowRationalReportFilePdfViewer/124675`) | Rs. 3,619 crores | FY2025, Crisil consolidated (incl. Gujarat Insecticides) | Crisil, 4 Nov 2025, `https://www.crisilratings.com/mnt/winshare/Ratings/RatingList/RatingDocs/GhardaChemicalsLimited_November%2004_%202025_RR_381130.html` |
| Forace Speciality Chem Pvt Ltd (foundry binders, phenolic resins; private limited) | Rs. 822.22 crore | FY2025, group revenue from operations | Acuite, 8 Apr 2026, `https://connect.acuite.in/fcompany-details/FORACE_SPECIALITY_CHEM_PRIVATE_LIMITED/8th_Apr_26` |
Quotes: Aragen "In fiscal 2025, revenue grew by low double digits to Rs 1,845 crore, led by a healthy double digit growth in its research business";
Gharda "the company reported a healthy revenue recovery of 20% to Rs. 3,619 crores in fiscal 2025, up from Rs. 3,004 crore in fiscal 2024";
Forace "The group’s revenue from operations increased by 8.32% to Rs. 822.22 crore in FY2025, compared with Rs. 759.06 crore in FY2024."
Cross-check extra: Indofil Industries (Crisil 10 Apr 2025) "Revenues grew to Rs 3070 crores in fiscal 2024"; ICRA doc 132462 shows 3,069.6 company reported. Indofil's unlisted status is NOT evidenced in those docs, so do not use it as an unlisted data point without another source.

URL patterns (all return 200 to ordinary requests):
- Crisil: `https://www.crisilratings.com/mnt/winshare/Ratings/RatingList/RatingDocs/<CompanyNameNoSpaces>_<Month>%20<DD>_%20<YYYY>_RR_<id>.html` (older host `crisil.com`, same path). Ids are not guessable, so find them by search. HTML only; spans split words, so convert with `tools/html_to_text.py` (do not strip tags to spaces).
- ICRA: `https://www.icra.in/Rating/ShowRationalReportFilePdfViewer/<id>` and `/Rating/ShowRationalReportFilePdf/<id>` (PDF); company page `https://www.icra.in/Rating/RatingDetails?CompanyId=<n>&CompanyName=<name>`. Key financials table "Operating income" (Rs. crore) sits on page 2-3.
- CARE: old `https://www.careratings.com/upload/CompanyFiles/PR/<Company%20Name>-<mm-dd-yyyy>.pdf`; new `.../PR/<YYYYMMDDhhmm>_<Company_Name_With_Underscores>.pdf`. Table "Brief Financials (Rs. crore)" has "Total operating income".
- Acuite: `https://connect.acuite.in/fcompany-details/<COMPANY_NAME_UPPER_UNDERSCORES>/<D>th_<Mon>_<YY>` (date of the press release); text is HTML.
- India Ratings: `https://www.indiaratings.co.in/pressrelease/<id>` returns a 7 KB JavaScript shell with no text under a plain request; not usable here (not worked around).
Search tips: query "<exact company name> rating rationale" (the search engines surface Crisil first); add the agency name for the others;
`site:careratings.com "<company>" press release`; the latest rationale is usually within 12 months, so check the date (these are annual reviews);
a rationale gives only revenue/operating income, PAT and ratios, not R&D spend. Private Limited companies are unlisted by definition; public "Limited" companies need explicit evidence.
Firecrawl search credits ran out mid-task (daily MCP allowance); WebSearch and curl were used for the rest.
