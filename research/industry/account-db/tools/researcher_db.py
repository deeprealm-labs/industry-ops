#!/usr/bin/env python3
"""Read-only lookup of company capability signals in the local researchers snapshot.

Usage:
  researcher_db.py company "<pattern>" ["<alias>" ...] [--word] [--db PATH]
  researcher_db.py stats [--db PATH]

Privacy: the DB is opened with mode=ro and ONLY the columns name, affiliation,
country, h_index, primary_field, topics, fetched_at are ever selected. Email,
phone, profile and ID columns are never read, printed, or stored.

Matching: case-insensitive substring on `affiliation` (spec default). Short
patterns ("upl", "divi", "3m", "aarti") produce false positives by design;
--word restricts to whole-word matches, which is a better precision check.
"""
import argparse, json, re, sqlite3, sys

DEFAULT_DB = "/home/mk/deeprealm/operations/data/exports/researchers_latest.db"
SAFE_COLS = "name, affiliation, country, h_index, primary_field, topics"

# Computational-chemistry-type keywords, matched on topics + primary_field after
# lower-casing and turning "_" / "-" into spaces.
COMP_RE = re.compile(
    r"\bdft\b|density functional|quantum chemi|molecular dynamics|cheminformatics|"
    r"chemoinformatics|\bqsar\b|machine learning potential|machine[- ]learned? potential|"
    r"interatomic potential|computational chemistry|molecular model(?:l)?ing|"
    r"retrosynthes[ie]s|ab initio|computer[- ]aided molecular design|"
    r"computational materials|computational drug|drug discovery computational")
# "computational materials"/"computational drug" are broader than the spec list;
# they are reported separately via the strict regex below so both counts are visible.
STRICT_RE = re.compile(
    r"\bdft\b|density functional|quantum chemi|molecular dynamics|cheminformatics|"
    r"chemoinformatics|\bqsar\b|machine learning potential|machine[- ]learned? potential|"
    r"computational chemistry|molecular model(?:l)?ing|retrosynthes[ie]s")


def connect(path):
    return sqlite3.connect(f"file:{path}?mode=ro", uri=True)


def norm(s):
    return re.sub(r"[_\-]+", " ", (s or "").lower())


def topic_text(topics, field):
    try:
        t = json.loads(topics) if topics else []
        if not isinstance(t, list):
            t = [str(t)]
    except Exception:
        t = [topics or ""]
    return t, norm(" | ".join(map(str, t)) + " | " + (field or ""))


def make_matcher(patterns, word):
    pats = [p.lower() for p in patterns]
    if word:
        res = [re.compile(r"(?<![a-z0-9])" + re.escape(p) + r"(?![a-z0-9])") for p in pats]
        return lambda aff: any(r.search(aff) for r in res)
    return lambda aff: any(p in aff for p in pats)


def cmd_company(a):
    con = connect(a.db)
    match = make_matcher(a.patterns, a.word)
    hits = []
    for name, aff, country, h, field, topics in con.execute(
            f"SELECT {SAFE_COLS} FROM researchers WHERE affiliation IS NOT NULL AND affiliation != ''"):
        if match(aff.lower()):
            tl, text = topic_text(topics, field)
            hits.append(dict(name=name, aff=aff, country=country, h=h or 0, topics=tl,
                             field=field, comp=bool(COMP_RE.search(text)),
                             strict=bool(STRICT_RE.search(text))))
    comp = [x for x in hits if x["comp"]]      # broad (adds ab initio, comp. materials, drug-discovery tag)
    strict = [x for x in hits if x["strict"]]  # spec keywords only
    print(f"patterns: {a.patterns}  mode: {'whole-word' if a.word else 'substring'}")
    print(f"(1) rows with matching affiliation: {len(hits)}")
    print(f"(2) with comp-chem-type topics (spec keywords): {len(strict)}  "
          f"[broad incl. ab initio/comp. materials/drug-discovery tag: {len(comp)}]")
    distinct = sorted({x['aff'] for x in hits})
    print(f"    distinct affiliation strings matched: {len(distinct)}")
    top = sorted(hits, key=lambda x: -x["h"])[:5]
    print("(3) top 5 by h-index (name | affiliation | topics):")
    if not top:
        print("    (none)")
    for x in top:
        aff = x['aff'] if len(x['aff']) <= 140 else x['aff'][:140] + "..."
        flag = "COMP" if x['strict'] else "    "
        print(f"    h={x['h']:<3} {flag} {x['name']} | {aff} | {'; '.join(map(str, x['topics']))[:260]}")


def cmd_stats(a):
    con = connect(a.db)
    q = lambda s: con.execute(s).fetchone()[0]
    total = q("SELECT count(*) FROM researchers")
    noaff = q("SELECT count(*) FROM researchers WHERE affiliation IS NULL OR affiliation=''")
    print(f"rows={total} no_affiliation={noaff} snapshot={q('SELECT max(fetched_at) FROM researchers')[:10]}")
    corp = re.compile(r"\b(inc\.?|corp\.?|corporation|ltd\.?|limited|gmbh|llc|plc|company|pharmaceuticals?|"
                      r"pharma|chemicals?|industries|technologies|laboratories)\b", re.I)
    short = re.compile(r"^[^,;]{2,60} \([A-Za-z .]+\)$")  # OpenAlex-style "Institution (Country)"
    n = ns = 0
    for (aff,) in con.execute("SELECT affiliation FROM researchers WHERE affiliation IS NOT NULL AND affiliation != ''"):
        if corp.search(aff):
            n += 1
        if short.match(aff) and not re.search(r"univ|institut|college|school|academy|hospital|cnrs|council", aff, re.I):
            ns += 1
    print(f"affiliations with a corporate keyword (Inc/Corp/Ltd/GmbH/Pharma/Chemicals/Industries/Technologies/Laboratories): {n}")
    print(f"short 'Name (Country)' affiliations with no university/institute word (rough company/other proxy): {ns}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--db", default=DEFAULT_DB)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("company")
    c.add_argument("patterns", nargs="+")
    c.add_argument("--word", action="store_true", help="whole-word match instead of substring")
    c.set_defaults(fn=cmd_company)
    s = sub.add_parser("stats")
    s.set_defaults(fn=cmd_stats)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
