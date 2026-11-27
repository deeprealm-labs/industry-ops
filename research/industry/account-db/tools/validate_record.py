#!/usr/bin/env python3
"""Validate account-record JSON files.

Usage: python3 -I validate_record.py <record.json> [<record.json> ...]
Prints OK or a list of errors per file; exits 1 if any file fails.

Every non-null fact must carry evidence = {url, quote, as_of}. Values that cannot be
sourced must be null (and explained in `gaps`), never estimated.
"""
import json
import re
import sys

SEGMENTS = {"S1", "S2", "S3", "S4", "S5"}
WEDGE = {"barrier", "excited_state", "stability", "other"}
COMP_STATUS = {"in_house", "outsourced_or_partnered", "signals_only", "none_found", "unknown"}
COMP_KIND = {"job_posting", "paper", "annual_report", "website", "software_mention", "other"}
PROB_TYPE = {"stated_by_company", "inferred_from_patent", "inferred_from_regulation", "inferred_from_product"}
BASIS = {"consolidated", "standalone", "segment", "unspecified"}
GROUP = {"A", "B"}

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE = re.compile(r"(\+?\d[\d\s().-]{8,}\d)")
SLUG = re.compile(r"^[a-z0-9][a-z0-9-]{1,60}$")


def err(errors, path, msg):
    errors.append(f"{path}: {msg}")


def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def check_ev(ev, path, errors, need_asof=True):
    if not isinstance(ev, dict):
        err(errors, path, "evidence must be an object {url, quote, as_of}")
        return
    url, quote = ev.get("url"), ev.get("quote")
    if not (isinstance(url, str) and re.match(r"https?://", url)):
        err(errors, path + ".url", "must be an http(s) URL you actually fetched")
    if not (isinstance(quote, str) and 8 <= len(quote.strip()) <= 600):
        err(errors, path + ".quote", "verbatim quote required, 8-600 chars")
    if need_asof and not (isinstance(ev.get("as_of"), str) and ev["as_of"].strip()):
        err(errors, path + ".as_of", "as_of required (period or publication date of the source)")


def check_fact(fact, path, errors):
    if fact is None:
        return
    if not isinstance(fact, dict):
        err(errors, path, "must be null or an object")
        return
    if not is_num(fact.get("value")):
        err(errors, path + ".value", "must be a number")
    for k in ("unit", "period"):
        if not (isinstance(fact.get(k), str) and fact[k].strip()):
            err(errors, f"{path}.{k}", "required string (e.g. unit 'INR crore', period 'FY2025-26')")
    if fact.get("basis") not in BASIS:
        err(errors, path + ".basis", f"must be one of {sorted(BASIS)}")
    pct = fact.get("pct_of_revenue")
    if pct is not None and not is_num(pct):
        err(errors, path + ".pct_of_revenue", "number or null")
    check_ev(fact.get("evidence"), path + ".evidence", errors)


def check_list(rec, key, errors):
    v = rec.get(key)
    if not isinstance(v, list):
        err(errors, key, "must be a list")
        return []
    return v


def validate(rec):
    errors = []
    if not isinstance(rec, dict):
        return ["top level must be an object"]
    cid = rec.get("company_id")
    if not (isinstance(cid, str) and SLUG.match(cid)):
        err(errors, "company_id", "lowercase slug, letters/digits/hyphens")
    if not (isinstance(rec.get("canonical_name"), str) and rec["canonical_name"].strip()):
        err(errors, "canonical_name", "required")
    for k in ("legal_entity", "parent"):
        if rec.get(k) is not None and not isinstance(rec.get(k), str):
            err(errors, k, "string or null")
    if rec.get("group") not in GROUP:
        err(errors, "group", "A (Indian-owned) or B (foreign-owned MNC)")
    if not isinstance(rec.get("ids"), dict):
        err(errors, "ids", "object (exchange, bse_scrip, nse_symbol, cin, lei; nulls allowed)")

    segs = check_list(rec, "segments", errors)
    if not segs:
        err(errors, "segments", "at least one segment with evidence")
    for i, s in enumerate(segs):
        p = f"segments[{i}]"
        if not isinstance(s, dict) or s.get("segment") not in SEGMENTS:
            err(errors, p + ".segment", f"one of {sorted(SEGMENTS)}")
            continue
        if not (isinstance(s.get("product_chemistries"), list) and s["product_chemistries"]):
            err(errors, p + ".product_chemistries", "non-empty list of strings")
        evs = s.get("evidence")
        if not (isinstance(evs, list) and evs):
            err(errors, p + ".evidence", "at least one evidence item")
        else:
            for j, ev in enumerate(evs):
                check_ev(ev, f"{p}.evidence[{j}]", errors, need_asof=False)

    check_fact(rec.get("revenue"), "revenue", errors)
    check_fact(rec.get("rd_spend"), "rd_spend", errors)

    for i, s in enumerate(check_list(rec, "rd_sites_india", errors)):
        p = f"rd_sites_india[{i}]"
        if not (isinstance(s, dict) and isinstance(s.get("site"), str) and isinstance(s.get("city"), str)):
            err(errors, p, "needs site and city strings")
            continue
        hc = s.get("headcount")
        if hc is not None and not (isinstance(hc, int) and not isinstance(hc, bool)):
            err(errors, p + ".headcount", "integer or null")
        check_ev(s.get("evidence"), p + ".evidence", errors)

    cc = rec.get("comp_chem")
    if not isinstance(cc, dict):
        err(errors, "comp_chem", "object required")
    else:
        if cc.get("status") not in COMP_STATUS:
            err(errors, "comp_chem.status", f"one of {sorted(COMP_STATUS)}")
        evs = cc.get("evidence")
        if not isinstance(evs, list):
            err(errors, "comp_chem.evidence", "list (may be empty)")
            evs = []
        for j, ev in enumerate(evs):
            p = f"comp_chem.evidence[{j}]"
            if not isinstance(ev, dict) or ev.get("kind") not in COMP_KIND:
                err(errors, p + ".kind", f"one of {sorted(COMP_KIND)}")
            check_ev(ev, p, errors)
        if cc.get("status") in {"in_house", "outsourced_or_partnered", "signals_only"} and not evs:
            err(errors, "comp_chem.evidence", "status claims a capability but no evidence given")
        oa = cc.get("openalex")
        if oa is not None and not (isinstance(oa, dict) and isinstance(oa.get("query"), str)):
            err(errors, "comp_chem.openalex", "null or {query, n_works_5y, url}")
        rdb = cc.get("researcher_db")
        if rdb is not None and not (isinstance(rdb, dict) and isinstance(rdb.get("pattern"), str)):
            err(errors, "comp_chem.researcher_db", "null or {pattern, n_matches, note}")

    for i, t in enumerate(check_list(rec, "technical_problems", errors)):
        p = f"technical_problems[{i}]"
        if not isinstance(t, dict) or not isinstance(t.get("problem"), str) or not t["problem"].strip():
            err(errors, p + ".problem", "required string")
            continue
        if t.get("wedge_property") not in WEDGE:
            err(errors, p + ".wedge_property", f"one of {sorted(WEDGE)}")
        if t.get("segment") not in SEGMENTS:
            err(errors, p + ".segment", f"one of {sorted(SEGMENTS)}")
        if t.get("problem_type") not in PROB_TYPE:
            err(errors, p + ".problem_type", f"one of {sorted(PROB_TYPE)}")
        check_ev(t.get("evidence"), p + ".evidence", errors)

    for i, n in enumerate(check_list(rec, "named_people", errors)):
        p = f"named_people[{i}]"
        if not isinstance(n, dict):
            err(errors, p, "object required")
            continue
        for k in ("name", "role"):
            if not (isinstance(n.get(k), str) and n[k].strip()):
                err(errors, f"{p}.{k}", "required")
        if n.get("owns") is not None and not isinstance(n.get("owns"), str):
            err(errors, p + ".owns", "string or null")
        for k in ("name", "role", "owns"):
            v = n.get(k)
            if isinstance(v, str) and (EMAIL.search(v) or PHONE.search(v)):
                err(errors, f"{p}.{k}", "no emails or phone numbers; professional name and role only")
        check_ev(n.get("evidence"), p + ".evidence", errors)

    for i, n in enumerate(check_list(rec, "trusted_node_links", errors)):
        p = f"trusted_node_links[{i}]"
        if not (isinstance(n, dict) and isinstance(n.get("node"), str) and isinstance(n.get("relation"), str)):
            err(errors, p, "needs node and relation strings")
            continue
        check_ev(n.get("evidence"), p + ".evidence", errors)

    for key in ("gaps", "sources_tried"):
        v = check_list(rec, key, errors)
        if not all(isinstance(x, str) for x in v):
            err(errors, key, "list of strings")

    blob = json.dumps(rec)
    if EMAIL.search(blob):
        err(errors, "(record)", "contains an email address; remove it")
    return errors


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    bad = 0
    for path in argv[1:]:
        try:
            with open(path, encoding="utf-8") as f:
                rec = json.load(f)
        except Exception as e:  # noqa: BLE001
            print(f"{path}: cannot parse JSON: {e}")
            bad += 1
            continue
        errs = validate(rec)
        if errs:
            bad += 1
            print(f"{path}: {len(errs)} error(s)")
            for e in errs[:60]:
                print("  -", e)
        else:
            print(f"{path}: OK")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
