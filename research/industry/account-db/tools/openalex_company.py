#!/usr/bin/env python3
"""Company lookups against the free official OpenAlex API (api.openalex.org).

Usage:
  openalex_company.py institution "<name>"          list matching institution ids, country, type
  openalex_company.py works <institution_id> "<query>"   count of works from the last 5 years
                                                          by that institution matching the query
Examples:
  openalex_company.py institution "BASF"
  openalex_company.py works I4210086532 "density functional theory OR molecular dynamics"

Rules: stdlib only, serial requests, hard-capped at 5 requests/second, honest
User-Agent. The exact request URL is printed for every call. Set OPENALEX_MAILTO
to your contact email to join the polite pool (optional; never hard-coded here).
"""
import datetime, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

BASE = "https://api.openalex.org"
UA = "deeprealm-industry-ops/0.1 (company capability-signal research tool; python-urllib)"
MIN_INTERVAL = 0.25  # 4 req/s, under the 5/s ceiling
_last = [0.0]


def get(url):
    wait = MIN_INTERVAL - (time.monotonic() - _last[0])
    if wait > 0:
        time.sleep(wait)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    for attempt in range(3):
        _last[0] = time.monotonic()
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and attempt < 2:
                time.sleep(2 * (attempt + 1))
                continue
            sys.exit(f"HTTP {e.code} from OpenAlex for {url}\n{e.read()[:300]!r}")
        except urllib.error.URLError as e:
            sys.exit(f"Network error: {e.reason}")


def mailto():
    m = os.environ.get("OPENALEX_MAILTO")
    return {"mailto": m} if m else {}


def cmd_institution(name):
    params = {"search": name, "per-page": 15,
              "select": "id,display_name,country_code,type,works_count,display_name_alternatives", **mailto()}
    url = f"{BASE}/institutions?{urllib.parse.urlencode(params)}"
    print("request:", url)
    d = get(url)
    print(f"{d['meta']['count']} institutions match; showing {len(d['results'])}")
    print(f"{'id':<13} {'cc':<3} {'type':<11} {'works':>8}  name")
    for r in d["results"]:
        print(f"{r['id'].rsplit('/', 1)[-1]:<13} {(r.get('country_code') or '--'):<3} "
              f"{(r.get('type') or '?'):<11} {r.get('works_count', 0):>8}  {r['display_name']}")


def cmd_works(inst, query):
    inst = inst.rsplit("/", 1)[-1]
    if not re.fullmatch(r"I\d+", inst):
        sys.exit("institution id must look like I123456789 (from the `institution` command)")
    since = (datetime.date.today() - datetime.timedelta(days=5 * 365 + 1)).isoformat()
    flt = f"authorships.institutions.id:{inst},from_publication_date:{since}"
    params = {"filter": flt, "search": query, "per-page": 3, "select": "id,display_name,publication_year", **mailto()}
    url = f"{BASE}/works?{urllib.parse.urlencode(params)}"
    print("request:", url)
    d = get(url)
    print(f"works from {since} to today, institution {inst}, query {query!r}: {d['meta']['count']}")
    for w in d["results"]:
        print(f"  sample ({w.get('publication_year')}): {w['display_name']}")
    print("note: `search` is OpenAlex full-text-ish relevance search over title/abstract/fulltext; "
          "counts include any author at that institution, not only chemists.")


def main():
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "institution":
        cmd_institution(a[1])
    elif len(a) == 3 and a[0] == "works":
        cmd_works(a[1], a[2])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
