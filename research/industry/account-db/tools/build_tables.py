#!/usr/bin/env python3
"""Build the DeepRealm target-account database tables.

Usage:
  python3 -I tools/build_tables.py            # CSVs + qa-report.md, then XLSX via venv python
  venv/bin/python tools/build_tables.py --xlsx  # XLSX only (reads the CSVs in out/)

Inputs  (scratchpad): final/*.json (verified), raw/*.json (fallback only), patents/S*.json,
                      discovery/*.json, tools/README.md
Outputs (scratchpad/out): target-accounts.csv, target-accounts-problems.csv,
                      target-accounts-people.csv, target-accounts-evidence.csv,
                      segment-summary.csv, target-accounts.xlsx, qa-report.md
Evidence rules: a blank cell means "unsourced", never zero. Refuted claims are blanked in value
cells (their verdict column says "refuted") and appear only in the evidence table.
Currencies are never converted.
"""
import collections
import copy
import csv
import glob
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
sys.path.insert(0, HERE)
from list_claims import claims  # noqa: E402
from validate_record import validate  # noqa: E402

AS_OF = "2026-11-03"
SEG_NAMES = {
    "S1": "Dyes, pigments and OLED / organic-electronic materials",
    "S2": "Photoinitiators and UV absorbers / light stabilisers",
    "S3": "Agrochemical actives: stability and environmental degradation",
    "S4": "Battery electrolytes: salts, solvents and additives",
    "S5": "Pharma process chemistry: APIs, intermediates, CRDMO",
}
SEGS = ["S1", "S2", "S3", "S4", "S5"]
GROUP_LABEL = {"A": "A (Indian)", "B": "B (MNC)"}
COMP_ORDER = ["in_house", "outsourced_or_partnered", "signals_only", "none_found", "unknown"]

ACCOUNT_COLS = [
    "company_id", "canonical_name", "legal_entity", "group", "parent", "exchange", "bse_scrip",
    "nse_symbol", "cin", "segments", "segment_names", "product_chemistries", "wedge_properties",
    "revenue_value", "revenue_unit", "revenue_period", "revenue_basis", "revenue_verdict",
    "rd_spend_value", "rd_spend_unit", "rd_spend_period", "rd_spend_basis", "rd_pct_of_revenue",
    "rd_verdict", "rd_sites_india", "india_rd_headcount_stated", "comp_chem_status",
    "comp_chem_signals", "openalex_n_works_5y", "researcher_db_matches",
    "patents_by_segment_2016_2026", "n_technical_problems", "technical_problems",
    "n_named_people", "named_people", "trusted_node_links", "tier", "claims_confirmed",
    "claims_refuted", "claims_corrected", "claims_unverifiable", "gaps", "as_of",
]
PROBLEM_COLS = ["company_id", "segment", "problem", "wedge_property", "problem_type", "source_url",
                "quote", "as_of", "verdict", "verification_note"]
PEOPLE_COLS = ["company_id", "name", "role", "owns", "source_url", "quote", "as_of", "verdict",
               "verification_note"]
EVIDENCE_COLS = ["company_id", "field", "ref", "summary", "source_url", "quote", "as_of", "verdict",
                 "verification_note"]
NUMERIC = {
    "target-accounts.csv": ["revenue_value", "rd_spend_value", "rd_pct_of_revenue",
                            "india_rd_headcount_stated", "openalex_n_works_5y",
                            "researcher_db_matches", "n_technical_problems", "n_named_people",
                            "claims_confirmed", "claims_refuted", "claims_corrected",
                            "claims_unverifiable"],
}

# ----------------------------------------------------------------------------- helpers
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE = re.compile(r"(\+\d[\d\s().-]{8,}\d)|(?<![\d.,])[6-9]\d{9}(?![\d.,])|"
                   r"(?i:\b(?:tel|phone|mobile|call|fax)\b[^a-z0-9]{0,4}\+?\d[\d\s().-]{6,})")
REDACTIONS = collections.Counter()


def redact(s):
    if not isinstance(s, str):
        return s
    n = len(EMAIL.findall(s))
    if n:
        REDACTIONS["email"] += n
        s = EMAIL.sub("[email removed]", s)
    n = len(PHONE.findall(s))
    if n:
        REDACTIONS["phone"] += n
        s = PHONE.sub("[phone removed]", s)
    return s


def fmt_num(x):
    if x is None or x == "":
        return ""
    if isinstance(x, bool):
        return ""
    if isinstance(x, int):
        return str(x)
    if isinstance(x, float):
        if x == int(x) and abs(x) < 1e15:
            return str(int(x))
        return repr(x)
    return str(x)


def verdict_of(obj):
    if not isinstance(obj, dict):
        return None
    return (obj.get("verification") or {}).get("verdict") or "unchecked"


def note_of(obj):
    return ((obj or {}).get("verification") or {}).get("note") or ""


def is_ref(obj):
    return verdict_of(obj) == "refuted"


LEGAL = set("limited ltd pvt private inc corp corporation llc llp plc gmbh ag se co company sa nv bv "
            "the india indian of and group holdings holding international intl global".split())


def norm(s):
    if not s:
        return ""
    s = s.lower().replace("'", "").replace("\u2019", "").replace("&", " and ")
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    toks = [t for t in s.split() if t not in LEGAL]
    return " ".join(toks)


def shorten(s):
    """First clause of a verbose parent/name string."""
    if not s:
        return ""
    s = re.split(r",|;| \(| via | headquartered | - ", s, maxsplit=1)[0]
    return s.strip()


def strip_parens(s):
    return re.sub(r"\([^)]*\)", " ", s or "")


def variants(s):
    out = set()
    for cand in (s, shorten(s), strip_parens(s), shorten(strip_parens(s))):
        k = norm(cand)
        if k:
            out.add(k)
    return out


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def uniq(seq):
    seen, out = set(), []
    for x in seq:
        if x not in seen and x not in ("", None):
            seen.add(x)
            out.append(x)
    return out


def ev_key(ev):
    return ((ev or {}).get("url") or "", re.sub(r"\s+", " ", (ev or {}).get("quote") or "").strip().lower())


def person_key(name):
    n = re.sub(r"\b(mr|mrs|ms|dr|prof|shri|smt)\b\.?", " ", (name or "").lower())
    toks = [t for t in re.sub(r"[^a-z\s]", " ", n).split() if len(t) > 1]
    return "".join(toks)


# ----------------------------------------------------------------------------- load records
def load_json(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def strip_verification(o):
    if isinstance(o, dict):
        o.pop("verification", None)
        for v in o.values():
            strip_verification(v)
    elif isinstance(o, list):
        for v in o:
            strip_verification(v)


def load_records():
    recs, source = {}, {}
    for p in sorted(glob.glob(os.path.join(ROOT, "final", "*.json"))):
        r = load_json(p)
        recs[r.get("company_id") or os.path.basename(p)[:-5]] = r
        source[r["company_id"]] = "final"
    for p in sorted(glob.glob(os.path.join(ROOT, "raw", "*.json"))):
        cid = os.path.basename(p)[:-5]
        if cid in recs:
            continue
        r = load_json(p)
        strip_verification(r)  # not verified: every claim "unchecked"
        r["verification_summary"] = {"counts": {}, "headline_flags": ["record not verified (raw only)"]}
        recs[r.get("company_id", cid)] = r
        source[r.get("company_id", cid)] = "raw"
    return recs, source


# ----------------------------------------------------------------------------- merging duplicates
def rec_score(r):
    c = (r.get("verification_summary") or {}).get("counts") or {}
    return (c.get("confirmed", 0) - 2 * c.get("refuted", 0), len(claims(r)))


def find_dupe_groups(recs):
    """Union-find on CIN, BSE scrip, NSE symbol and normalised canonical name."""
    parent = {c: c for c in recs}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        parent[find(a)] = find(b)

    why = collections.defaultdict(list)
    idx = collections.defaultdict(list)
    for cid, r in recs.items():
        ids = r.get("ids") or {}
        for kind, val in (("cin", ids.get("cin")), ("bse", ids.get("bse_scrip")), ("nse", ids.get("nse_symbol"))):
            if val:
                idx[(kind, str(val).strip().upper())].append(cid)
        k = norm(strip_parens(r.get("canonical_name")))
        if k:
            idx[("name", k)].append(cid)
    for (kind, val), cids in idx.items():
        if len(cids) < 2:
            continue
        if kind == "name":
            cins = {(recs[c].get("ids") or {}).get("cin") for c in cids} - {None}
            if len(cins) > 1:
                why["flag"].append((kind, val, cids))
                continue
        for c in cids[1:]:
            union(cids[0], c)
        why["merge"].append((kind, val, cids))
    groups = collections.defaultdict(list)
    for c in recs:
        groups[find(c)].append(c)
    return [sorted(g) for g in groups.values() if len(g) > 1], why


def merge_records(recs, group):
    ordered = sorted(group, key=lambda c: rec_score(recs[c]), reverse=True)
    pid = ordered[0]
    p = copy.deepcopy(recs[pid])
    notes = []
    for sid in ordered[1:]:
        s = recs[sid]
        for k in ("legal_entity", "parent"):
            if not p.get(k) and s.get(k):
                p[k] = s[k]
        for k, v in (s.get("ids") or {}).items():
            if not (p.get("ids") or {}).get(k) and v:
                p.setdefault("ids", {})[k] = v
        # segments
        by_seg = {x["segment"]: x for x in p["segments"]}
        for x in s.get("segments") or []:
            if x["segment"] in by_seg:
                d = by_seg[x["segment"]]
                d["product_chemistries"] = uniq(d["product_chemistries"] + x["product_chemistries"])
                have = {ev_key(e) for e in d["evidence"]}
                d["evidence"] += [e for e in x["evidence"] if ev_key(e) not in have]
            else:
                p["segments"].append(copy.deepcopy(x))
                by_seg[x["segment"]] = p["segments"][-1]
        # financials
        for k in ("revenue", "rd_spend"):
            a, b = p.get(k), s.get(k)
            if (a is None or is_ref(a)) and b is not None and not is_ref(b):
                p[k] = copy.deepcopy(b)
                notes.append(f"{k} taken from duplicate record {sid}")
            elif a is not None and b is not None and not is_ref(b):
                if (a.get("value"), a.get("unit"), a.get("period")) != (b.get("value"), b.get("unit"), b.get("period")):
                    notes.append(f"{k} differs between duplicates ({pid} kept; {sid} had {b.get('value')} {b.get('unit')} "
                                 f"{b.get('period')} {b.get('basis')})")
        # list-valued claims
        for k, keyf in (("rd_sites_india", lambda x: ev_key(x.get("evidence"))),
                        ("technical_problems", lambda x: ev_key(x.get("evidence"))),
                        ("named_people", lambda x: person_key(x.get("name"))),
                        ("trusted_node_links", lambda x: ev_key(x.get("evidence")))):
            have = {keyf(x) for x in p.get(k) or []}
            for x in s.get(k) or []:
                if keyf(x) not in have:
                    p.setdefault(k, []).append(copy.deepcopy(x))
                    have.add(keyf(x))
        # comp chem
        pc, sc = p["comp_chem"], s["comp_chem"]
        have = {ev_key(e) for e in pc["evidence"]}
        pc["evidence"] += [copy.deepcopy(e) for e in sc["evidence"] if ev_key(e) not in have]
        if COMP_ORDER.index(sc["status"]) < COMP_ORDER.index(pc["status"]):
            pc["status"] = sc["status"]
        for k in ("openalex", "researcher_db"):
            if not pc.get(k) and sc.get(k):
                pc[k] = sc[k]
        p["gaps"] = uniq((p.get("gaps") or []) + (s.get("gaps") or []))
        fl = uniq(((p.get("verification_summary") or {}).get("headline_flags") or []) +
                  ((s.get("verification_summary") or {}).get("headline_flags") or []))
        p.setdefault("verification_summary", {})["headline_flags"] = fl
    p["merged_from"] = ordered
    return pid, p, notes


# ----------------------------------------------------------------------------- derived views
def valid_segments(r):
    out = []
    for s in r.get("segments") or []:
        evs = [e for e in s.get("evidence") or [] if not is_ref(e)]
        if evs:
            out.append((s["segment"], s, evs))
    return out


def eff_comp_status(r):
    cc = r.get("comp_chem") or {}
    st = cc.get("status") or "unknown"
    evs = cc.get("evidence") or []
    nonref = [e for e in evs if not is_ref(e)]
    if st in ("in_house", "outsourced_or_partnered", "signals_only") and not nonref:
        return "unknown", True
    if st == "none_found" and evs and not nonref:
        return "unknown", True
    return st, False


def fact_cells(f, prefix, with_pct=False):
    cells = {}
    if not isinstance(f, dict):
        return cells
    v = verdict_of(f)
    cells["rd_verdict" if prefix == "rd_spend" else f"{prefix}_verdict"] = v
    if v == "refuted":
        return cells
    cells[f"{prefix}_value"] = f.get("value")
    cells[f"{prefix}_unit"] = f.get("unit")
    cells[f"{prefix}_period"] = f.get("period")
    cells[f"{prefix}_basis"] = f.get("basis")
    if with_pct:
        cells["rd_pct_of_revenue"] = f.get("pct_of_revenue")
    return cells


def build_account_row(r, patents_by_company):
    row = {c: "" for c in ACCOUNT_COLS}
    ids = r.get("ids") or {}
    row.update(company_id=r["company_id"], canonical_name=r.get("canonical_name"),
               legal_entity=r.get("legal_entity"), group=GROUP_LABEL.get(r.get("group"), r.get("group")),
               parent=r.get("parent"), exchange=ids.get("exchange"), bse_scrip=ids.get("bse_scrip"),
               nse_symbol=ids.get("nse_symbol"), cin=ids.get("cin"), tier="A", as_of=AS_OF)
    vs = valid_segments(r)
    row["segments"] = "; ".join(s for s, _, _ in vs)
    row["segment_names"] = "; ".join(SEG_NAMES[s] for s, _, _ in vs)
    row["product_chemistries"] = "; ".join(uniq(c for _, s, _ in vs for c in s["product_chemistries"]))
    probs = [t for t in r.get("technical_problems") or [] if not is_ref(t)]
    row["wedge_properties"] = "; ".join(sorted({t["wedge_property"] for t in probs}))
    row.update(fact_cells(r.get("revenue"), "revenue"))
    row.update(fact_cells(r.get("rd_spend"), "rd_spend", with_pct=True))
    # fact cells use rd_spend_* keys already (prefix); map revenue/rd names
    sites = [s for s in r.get("rd_sites_india") or [] if not is_ref(s)]
    cells = []
    for s in sites:
        label = f"{s['site']}, {s['city']}"
        if s.get("state"):
            label += f" ({s['state']})"
        cells.append(label)
    row["rd_sites_india"] = "; ".join(uniq(cells))
    hcs = [s["headcount"] for s in sites if isinstance(s.get("headcount"), int)]
    row["india_rd_headcount_stated"] = sum(hcs) if hcs else ""
    st, downgraded = eff_comp_status(r)
    row["comp_chem_status"] = st
    cc = r.get("comp_chem") or {}
    kinds = collections.Counter(e.get("kind") for e in cc.get("evidence") or [] if not is_ref(e))
    row["comp_chem_signals"] = "; ".join(f"{k}:{n}" for k, n in sorted(kinds.items()))
    oa = cc.get("openalex")
    if isinstance(oa, dict) and isinstance(oa.get("n_works_5y"), (int, float)):
        row["openalex_n_works_5y"] = oa["n_works_5y"]
    rdb = cc.get("researcher_db")
    if isinstance(rdb, dict) and isinstance(rdb.get("n_matches"), (int, float)):
        row["researcher_db_matches"] = rdb["n_matches"]
    pats = patents_by_company.get(r["company_id"])
    if pats:
        row["patents_by_segment_2016_2026"] = "; ".join(
            f"{seg}:{'null' if n is None else n}" for seg, n in sorted(pats.items()))
    row["n_technical_problems"] = len(probs)
    row["technical_problems"] = " | ".join(
        f"{t['problem']} ({t['wedge_property']}) [{t['problem_type']}]" for t in probs)
    people = [n for n in r.get("named_people") or [] if not is_ref(n)]
    row["n_named_people"] = len(people)
    row["named_people"] = "; ".join(f"{n['name']} ({n['role']})" for n in people)
    row["trusted_node_links"] = "; ".join(
        f"{n['node']}: {n['relation']}" for n in r.get("trusted_node_links") or [] if not is_ref(n))
    vc = collections.Counter(verdict_of(o) for o in claim_objs(r))
    row["claims_confirmed"] = vc.get("confirmed", 0)
    row["claims_refuted"] = vc.get("refuted", 0)
    row["claims_corrected"] = vc.get("corrected", 0)
    row["claims_unverifiable"] = vc.get("unverifiable", 0)
    gaps = list(r.get("gaps") or [])
    if r.get("merged_from") and len(r["merged_from"]) > 1:
        gaps.insert(0, "Merged duplicate records: " + ", ".join(r["merged_from"]))
    if downgraded:
        gaps.insert(0, "comp_chem_status set to unknown: supporting evidence was refuted by verification")
    nref_seg = [s["segment"] for s in r.get("segments") or []
                if not [e for e in s.get("evidence") or [] if not is_ref(e)]]
    if nref_seg:
        gaps.insert(0, "Segment(s) " + "/".join(nref_seg) + " dropped: all membership evidence refuted by verification")
    row["gaps"] = " | ".join(gaps)
    return row


def claim_objs(r):
    from merge_verdicts import resolve
    objs = []
    for c in claims(r):
        cont, key = resolve(r, c["ref"])
        objs.append(cont[key])
    return objs


def claim_rows(r):
    """Evidence rows (refuted included) for a record."""
    from merge_verdicts import resolve
    rows = []
    for c in claims(r):
        cont, key = resolve(r, c["ref"])
        o = cont[key]
        ev = o.get("evidence") if isinstance(o, dict) and "evidence" in o and isinstance(o["evidence"], dict) else o
        field = re.split(r"[\[.]", c["ref"])[0]
        rows.append({"company_id": r["company_id"], "field": field, "ref": c["ref"], "summary": c["summary"],
                     "source_url": c["url"], "quote": c["quote"],
                     "as_of": (ev or {}).get("as_of", "") if isinstance(ev, dict) else "",
                     "verdict": verdict_of(o), "verification_note": note_of(o)})
    return rows


# ----------------------------------------------------------------------------- discovery
def parse_codes(*texts):
    t = " ; ".join(x for x in texts if x)
    bse = re.search(r"\b(5\d{5})\b", t)
    nse = re.search(r"\bNSE\s*[:\s]\s*([A-Z][A-Z0-9&-]{1,})\b", t) or re.search(r"\b([A-Z][A-Z0-9&-]{1,})\s*\(NSE\)", t)
    sym = nse.group(1) if nse else ""
    if sym in ("BSE", "AND", "SYMBOL", "NSE"):
        sym = ""
    return (bse.group(1) if bse else ""), sym


def load_discovery():
    items = []
    for p in sorted(glob.glob(os.path.join(ROOT, "discovery", "*.json"))):
        base = os.path.basename(p)[:-5]
        if base == "E":
            continue  # enrichment seed list, not a discovery cell; reported in QA
        d = load_json(p)
        m = re.search(r"S\d", base)
        seg = m.group(0) if m else ""
        for x in d["companies"]:
            x = dict(x)
            x["_cell"] = base
            x["_segment"] = seg
            items.append(x)
    return items


def disc_key(x):
    s = x["name"]
    if x.get("group") == "B" and x.get("parent"):
        s = x["parent"]
    return norm(shorten(strip_parens(s))) or norm(strip_parens(s)) or norm(s)


def alt_names(s):
    """Extra name variants: former/new names given in parentheses or after 'formerly'/'now'."""
    out = set()
    for m in re.finditer(r"(?:formerly|earlier|previously|now)\s+([A-Za-z0-9&.' -]+?)(?:\s+per\b|[,;)(]|$)", s or "", re.I):
        out |= variants(m.group(1))
    return out


def build_tier_b(disc, recs, recs0=None, alias=None):
    recs0 = recs0 or recs
    alias = alias or {}
    name_idx = collections.defaultdict(set)
    id_idx = collections.defaultdict(set)
    for cid0, r in recs0.items():
        cid = alias.get(cid0, cid0)
        for s in (r.get("canonical_name"), r.get("legal_entity"), r.get("parent")):
            for v in variants(s) | alt_names(s):
                name_idx[v].add(cid)
        name_idx[slug(cid0)].add(cid)
        ids = r.get("ids") or {}
        for kind, val in (("cin", ids.get("cin")), ("bse", ids.get("bse_scrip")), ("nse", ids.get("nse_symbol"))):
            if val:
                id_idx[(kind, str(val).strip().upper())].add(cid)
    groups = collections.OrderedDict()
    matched, id_only = [], []
    for x in disc:
        keys = {disc_key(x)} | variants(x["name"]) | (variants(x.get("parent")) if x.get("group") == "B" else set()) \
            | variants(x.get("legal_entity"))
        keys.discard("")
        hit = set()
        k0 = disc_key(x)
        cands = {k0, slug(k0), slug(norm(x["name"]))} | variants(x["name"]) | variants(x.get("legal_entity"))
        if x.get("group") == "B" and x.get("parent"):
            cands.add(slug(norm(x["parent"])))
        for k in cands:
            hit |= name_idx.get(k, set())
        if x.get("group") == "B":
            for k in variants(x.get("parent")):
                hit |= name_idx.get(k, set())
        idhit = set()
        bse, nse = parse_codes(x.get("listing_code"), x.get("exchange"))
        cin = (x.get("cin") or "").strip().upper()
        for kind, val in (("cin", cin), ("bse", bse), ("nse", nse)):
            if val:
                idhit |= id_idx.get((kind, val), set())
        if hit or idhit:
            matched.append((x, hit | idhit))
            if idhit and not hit:
                id_only.append((x["name"], sorted(idhit)))
            continue
        g = groups.setdefault(k0, {"key": k0, "items": []})
        g["items"].append(x)
    rows, evrows = [], []
    for k0, g in groups.items():
        its = g["items"]
        first = its[0]
        row = {c: "" for c in ACCOUNT_COLS}
        segs = sorted({i["_segment"] for i in its if i["_segment"]})

        def pick(field):
            for i in its:
                if i.get(field):
                    return i[field]
            return ""
        bse = nse = ""
        for i in its:
            b, n = parse_codes(i.get("listing_code"), i.get("exchange"))
            bse = bse or b
            nse = nse or n
        cin = pick("cin")
        row.update(company_id=slug(k0) or slug(first["name"]), canonical_name=first["name"],
                   legal_entity=pick("legal_entity"), group=GROUP_LABEL.get(first.get("group"), first.get("group")),
                   parent=pick("parent"), exchange=pick("exchange"), bse_scrip=bse, nse_symbol=nse,
                   cin=cin if cin and cin != "None" else "",
                   segments="; ".join(segs), segment_names="; ".join(SEG_NAMES[s] for s in segs),
                   product_chemistries="; ".join(uniq(c for i in its for c in (i.get("product_chemistries") or []))),
                   tier="B", as_of=AS_OF)
        fp = uniq(i.get("india_footprint") for i in its)
        row["gaps"] = ("Discovery-only (not enriched): no verified revenue, R&D, problems or people. "
                       + ("India footprint per discovery (unverified): " + " / ".join(fp) if fp else ""))
        row["_segments"] = segs
        row["_group_raw"] = first.get("group")
        rows.append(row)
        for i in its:
            evrows.append({"company_id": row["company_id"], "field": "discovery",
                           "ref": f"discovery:{i['_cell']}",
                           "summary": f"discovered in {i['_segment']} cell {i['_cell']}: " +
                                      "; ".join(i.get("product_chemistries") or []),
                           "source_url": i.get("evidence_url"), "quote": i.get("evidence_quote"), "as_of": "",
                           "verdict": "unchecked",
                           "verification_note": "discovery-stage evidence; company not enriched or verified"})
    return rows, evrows, matched, id_only


# ----------------------------------------------------------------------------- patents
def load_patents(recs, alias):
    by_company = collections.defaultdict(dict)
    sample_rows = []
    blocked = []
    for p in sorted(glob.glob(os.path.join(ROOT, "patents", "S*.json"))):
        d = load_json(p)
        seg = d.get("segment") or os.path.basename(p)[:2]
        blocked += [f"{seg}: {b}" for b in d.get("blocked_sources") or []]
        for c in d["companies"]:
            cid = alias.get(c["company_id"], c["company_id"])
            by_company[cid][seg] = c.get("n_publications")
            for sp in c.get("sample_patents") or []:
                sample_rows.append((cid, seg, sp, c.get("query_url") or ""))
    return by_company, sample_rows, blocked


def patent_problem_rows(sample_rows, recs):
    rows = []
    blobs = {cid: json.dumps(r, ensure_ascii=False).lower() for cid, r in recs.items()}
    skipped = []
    for cid, seg, sp, qurl in sample_rows:
        num = (sp.get("number") or "")
        digits = re.sub(r"\D", "", num)
        quote = (sp.get("problem_quote") or "").strip()
        b = blobs.get(cid, "")
        if (digits and digits in re.sub(r"[^0-9a-z ]", "", b)) or (quote and quote.lower()[:60] in b):
            skipped.append((cid, num))
            continue
        rows.append({"company_id": cid, "segment": seg, "problem": quote,
                     "wedge_property": "other", "problem_type": "inferred_from_patent",
                     "source_url": sp.get("url"), "quote": quote,
                     "as_of": f"patent published {sp.get('year')}; page fetched {AS_OF}",
                     "verdict": "unchecked",
                     "verification_note": f"UNCHECKED patent-background problem from {num} "
                                          f"({sp.get('title')}, {sp.get('year')}); wedge_property not classified "
                                          f"(default 'other'); not part of the verified record"})
    return rows, skipped


# ----------------------------------------------------------------------------- R&D sums
def unit_slug(u):
    return re.sub(r"[^a-z0-9]+", "_", (u or "").lower()).strip("_")


def period_family(p):
    p = p or ""
    m = re.search(r"FY\s?(\d{4})\s*-\s*(\d{2})", p)
    if m:
        return f"FY{m.group(1)}-{m.group(2)}"
    m = re.search(r"FY12/(\d{4})", p) or re.search(r"calendar\s+(\d{4})", p, re.I)
    if m:
        return f"CY{m.group(1)}"
    m = re.search(r"FY\s?(\d{4})", p)
    if m:
        return f"FY{m.group(1)}"
    return slug(p) or "unknown"


# ----------------------------------------------------------------------------- IO
def write_csv(name, cols, rows):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        for r in rows:
            out = []
            for c in cols:
                v = r.get(c, "")
                if c in NUMERIC.get(name, []):
                    v = fmt_num(v)
                elif v is None:
                    v = ""
                elif isinstance(v, (int, float)) and not isinstance(v, bool):
                    v = fmt_num(v)
                out.append(redact(str(v)))
            w.writerow(out)
    return path


# ----------------------------------------------------------------------------- main build
def main():
    os.makedirs(OUT, exist_ok=True)
    recs0, source = load_records()
    # validation of the inputs as received
    invalid = {}
    for cid, r in recs0.items():
        errs = validate(r)
        if errs:
            invalid[cid] = errs
    # merge duplicates
    groups, why = find_dupe_groups(recs0)
    recs = dict(recs0)
    alias, merge_notes, merged_groups = {}, [], []
    for g in groups:
        pid, merged, notes = merge_records(recs0, g)
        for c in g:
            recs.pop(c, None)
            alias[c] = pid
        recs[pid] = merged
        merged_groups.append((pid, g, notes))
        merge_notes += [f"{pid}: {n}" for n in notes]
    patents_by_company, sample_rows, patent_blocked = load_patents(recs, alias)

    # tier A rows
    acc_rows = [build_account_row(r, patents_by_company) for r in recs.values()]
    acc_rows.sort(key=lambda x: (x["group"], x["canonical_name"].lower()))
    seg_members = {}  # company_id -> (segments, group_raw, tier)
    for r in recs.values():
        seg_members[r["company_id"]] = ([s for s, _, _ in valid_segments(r)], r.get("group"), "A")

    # tier B rows
    disc = load_discovery()
    b_rows, b_ev, matched, id_only = build_tier_b(disc, recs, recs0, alias)
    e_only = []
    if os.path.exists(os.path.join(ROOT, "discovery", "E.json")):
        known = {disc_key(x) for x in disc} | {norm(strip_parens(r.get("canonical_name"))) for r in recs.values()}
        for x in load_json(os.path.join(ROOT, "discovery", "E.json")):
            if disc_key(x) not in known and norm(x["name"]) not in known:
                e_only.append(x["name"])
    for row in b_rows:
        seg_members[row["company_id"]] = (row.pop("_segments"), row.pop("_group_raw"), "B")
    b_rows.sort(key=lambda x: (x["group"], x["canonical_name"].lower()))
    all_rows = acc_rows + b_rows

    # problems / people / evidence
    prob_rows, people_rows, ev_rows = [], [], []
    for r in recs.values():
        for t in r.get("technical_problems") or []:
            if is_ref(t):
                continue
            ev = t.get("evidence") or {}
            prob_rows.append({"company_id": r["company_id"], "segment": t.get("segment"), "problem": t["problem"],
                              "wedge_property": t["wedge_property"], "problem_type": t["problem_type"],
                              "source_url": ev.get("url"), "quote": ev.get("quote"), "as_of": ev.get("as_of"),
                              "verdict": verdict_of(t), "verification_note": note_of(t)})
        for n in r.get("named_people") or []:
            if is_ref(n):
                continue
            ev = n.get("evidence") or {}
            people_rows.append({"company_id": r["company_id"], "name": n["name"], "role": n["role"],
                                "owns": n.get("owns") or "", "source_url": ev.get("url"), "quote": ev.get("quote"),
                                "as_of": ev.get("as_of"), "verdict": verdict_of(n), "verification_note": note_of(n)})
        ev_rows += claim_rows(r)
    ppat, skipped_pat = patent_problem_rows(sample_rows, recs)
    prob_rows += ppat
    ev_rows += b_ev
    for pr in ppat:
        ev_rows.append({"company_id": pr["company_id"], "field": "patent_sample", "ref": "patent_sample:" + (pr["source_url"] or ""),
                        "summary": "patent Background problem statement (" + pr["segment"] + ")",
                        "source_url": pr["source_url"], "quote": pr["quote"], "as_of": pr["as_of"],
                        "verdict": "unchecked", "verification_note": pr["verification_note"]})
    prob_rows.sort(key=lambda x: x["company_id"])
    people_rows.sort(key=lambda x: x["company_id"])

    # segment summary
    rd_combos = collections.Counter()
    acc_by_id = {r["company_id"]: r for r in acc_rows}
    for r in acc_rows:
        if r["rd_spend_value"] != "" and r["rd_spend_unit"]:
            rd_combos[(unit_slug(r["rd_spend_unit"]), period_family(r["rd_spend_period"]))] += 1
    combos = sorted(rd_combos)
    seg_cols = ["segment", "group", "n_discovered", "n_enriched", "n_with_revenue", "n_with_rd_spend",
                "n_with_problem_evidence", "n_with_named_owner", "n_comp_chem_in_house",
                "n_comp_chem_signals_only", "n_comp_chem_none_found", "n_comp_chem_unknown",
                "n_comp_chem_outsourced_or_partnered"]
    for u, fam in combos:
        seg_cols += [f"n_rd_{u}_{slug(fam).replace('-', '_')}", f"total_rd_{u}_{slug(fam).replace('-', '_')}"]
    seg_rows = []

    def summarize(label, members, glabel):
        row = {c: 0 for c in seg_cols}
        row["segment"], row["group"] = label, glabel
        sums = collections.defaultdict(float)
        for cid, (_, grp, tier) in members:
            row["n_discovered"] += 1
            if tier != "A":
                continue
            a = acc_by_id[cid]
            row["n_enriched"] += 1
            if a["revenue_value"] != "":
                row["n_with_revenue"] += 1
            if a["rd_spend_value"] != "":
                row["n_with_rd_spend"] += 1
                key = (unit_slug(a["rd_spend_unit"]), period_family(a["rd_spend_period"]))
                col = f"{key[0]}_{slug(key[1]).replace('-', '_')}"
                row[f"n_rd_{col}"] += 1
                sums[col] += a["rd_spend_value"]
            if a["n_technical_problems"]:
                row["n_with_problem_evidence"] += 1
            if a["n_named_people"]:
                row["n_with_named_owner"] += 1
            st = a["comp_chem_status"]
            row[f"n_comp_chem_{st}"] += 1
        for col, v in sums.items():
            row[f"total_rd_{col}"] = round(v, 6)
        return row

    for seg in SEGS:
        mem = {g: [(cid, m) for cid, m in seg_members.items() if seg in m[0] and m[1] == g] for g in "AB"}
        seg_rows.append(summarize(seg, mem["A"], "A"))
        seg_rows.append(summarize(seg, mem["B"], "B"))
        seg_rows.append(summarize(seg, mem["A"] + mem["B"], "ALL"))
    all_mem = [(cid, m) for cid, m in seg_members.items()]
    seg_rows.append(summarize("ALL", all_mem, "ALL"))

    # write
    write_csv("target-accounts.csv", ACCOUNT_COLS, all_rows)
    write_csv("target-accounts-problems.csv", PROBLEM_COLS, prob_rows)
    write_csv("target-accounts-people.csv", PEOPLE_COLS, people_rows)
    write_csv("target-accounts-evidence.csv", EVIDENCE_COLS, ev_rows)
    write_csv("segment-summary.csv", seg_cols, seg_rows)
    ctx = dict(recs0=recs0, recs=recs, source=source, invalid=invalid, groups=groups, why=why,
               merged_groups=merged_groups, merge_notes=merge_notes, all_rows=all_rows,
               acc_rows=acc_rows, b_rows=b_rows, matched=matched, id_only=id_only, e_only=e_only,
               prob_rows=prob_rows, ppat=ppat, skipped_pat=skipped_pat, people_rows=people_rows,
               ev_rows=ev_rows, seg_rows=seg_rows, seg_cols=seg_cols, patent_blocked=patent_blocked,
               disc=disc, alias=alias, combos=combos, seg_members=seg_members)
    write_qa(ctx)
    # XLSX through venv python (openpyxl)
    py = os.path.join(ROOT, "venv", "bin", "python")
    rc = subprocess.run([py, os.path.abspath(__file__), "--xlsx"]).returncode
    if rc != 0:
        print("XLSX step failed", rc)
        return rc
    return 0


# ----------------------------------------------------------------------------- QA report
BLOCK_RE = re.compile(r"(blocked|HTTP 40[13]|HTTP 429|HTTP 503|\b403\b|\b429\b|captcha|bot[- ]check|login wall|"
                      r"paywall|Access Denied|requires? (?:a )?(?:login|key|token)|credits? (?:ran out|exhausted)|"
                      r"insufficient credits)", re.I)


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.;])\s+(?=[A-Z(])", text) if s.strip()]


def host_of(s):
    m = re.search(r"https?://([^/\s)]+)", s)
    if m:
        return m.group(1)
    m = re.search(r"\b((?:[a-z0-9-]+\.)+(?:com|in|org|gov|net|io|co\.in|gov\.in|int))\b", s, re.I)
    return m.group(1).lower() if m else None


def write_qa(c):
    rows = c["all_rows"]
    L = []
    w = L.append
    w("# DeepRealm target-account database: QA report")
    w("")
    w(f"As of {AS_OF}. Generated by `tools/build_tables.py`. A blank cell means unsourced, never zero.")
    w("")
    nA = sum(1 for r in rows if r["tier"] == "A")
    nB = sum(1 for r in rows if r["tier"] == "B")
    w("## 1. Counts")
    w(f"- Accounts in target-accounts.csv: **{len(rows)}** (Tier A enriched: **{nA}**; Tier B discovery-only: **{nB}**)")
    w(f"- Verified (final) records read: {sum(1 for v in c['source'].values() if v == 'final')}; "
      f"raw-only (unverified) records: {sum(1 for v in c['source'].values() if v == 'raw')}")
    w(f"- Records before duplicate merge: {len(c['recs0'])}; after: {len(c['recs'])}")
    w(f"- Discovery entries read: {len(c['disc'])} (cells S1..S5 x A/B plus critic-S*); "
      f"matched to an enriched record: {len(c['matched'])}; distinct Tier B companies: {nB}")
    w("")
    w("| Tier | Group A (Indian) | Group B (MNC) | Total |")
    w("|---|---:|---:|---:|")
    for t in "AB":
        a = sum(1 for r in rows if r["tier"] == t and r["group"].startswith("A"))
        b = sum(1 for r in rows if r["tier"] == t and r["group"].startswith("B"))
        w(f"| {t} | {a} | {b} | {a + b} |")
    w("")
    w("Accounts by segment (a company counts once in each segment it has valid, non-refuted membership evidence for; "
      "Tier A use the verified record's segments, Tier B the discovery cell):")
    w("")
    w("| Segment | Tier A | Tier B | A (Indian) | B (MNC) | Total |")
    w("|---|---:|---:|---:|---:|---:|")
    for seg in SEGS:
        ta = sum(1 for r in rows if r["tier"] == "A" and seg in r["segments"].split("; "))
        tb = sum(1 for r in rows if r["tier"] == "B" and seg in r["segments"].split("; "))
        ga = sum(1 for r in rows if r["group"].startswith("A") and seg in r["segments"].split("; "))
        gb = sum(1 for r in rows if r["group"].startswith("B") and seg in r["segments"].split("; "))
        w(f"| {seg} {SEG_NAMES[seg]} | {ta} | {tb} | {ga} | {gb} | {ta + tb} |")
    nos = [r["company_id"] for r in rows if not r["segments"]]
    if nos:
        w("")
        w(f"Accounts with no valid segment after dropping refuted membership evidence: {', '.join(nos)}")
    w("")
    w("## 2. Completeness per column (target-accounts.csv; non-blank cells)")
    w("")
    w("| Column | All accounts | Tier A only |")
    w("|---|---:|---:|")
    A = [r for r in rows if r["tier"] == "A"]
    for col in ACCOUNT_COLS:
        def nb(rs):
            return sum(1 for r in rs if str(r.get(col, "")).strip() != "")
        w(f"| {col} | {nb(rows)} / {len(rows)} | {nb(A)} / {len(A)} |")
    w("")
    w("## 3. Claims by verdict")
    vc = collections.Counter(r["verdict"] for r in c["ev_rows"] if r["field"] not in ("discovery", "patent_sample"))
    dv = sum(1 for r in c["ev_rows"] if r["field"] == "discovery")
    pv = sum(1 for r in c["ev_rows"] if r["field"] == "patent_sample")
    before = sum(len(claims(r)) for r in c["recs0"].values())
    w("Verification-stage claims in the evidence table (all records, refuted included):")
    w("")
    w("| Verdict | Claims |")
    w("|---|---:|")
    for k in ("confirmed", "corrected", "unverifiable", "refuted", "unchecked"):
        w(f"| {k} | {vc.get(k, 0)} |")
    w(f"| (total) | {sum(vc.values())} |")
    w("")
    w(f"Claims before duplicate merge: {before}; after merge: {sum(vc.values())} "
      f"({before - sum(vc.values())} duplicate claims collapsed into their primary record).")
    w("")
    w(f"Plus {dv} discovery-stage evidence rows for Tier B companies and {pv} patent-sample rows "
      "(both verdict `unchecked`, not verified). Segment-membership evidence carries no as_of in the source records, so that column is blank for those rows.")
    refk = collections.Counter(r["field"] for r in c["ev_rows"] if r["verdict"] == "refuted")
    w("")
    w("Refuted claims by field: " + ", ".join(f"{k}={v}" for k, v in sorted(refk.items())) +
      ". They are blanked in target-accounts.csv and excluded from problems/people; only the evidence table keeps them.")
    w("")
    w("Refuted claims at company level (where a value cell was blanked):")
    for r in c["ev_rows"]:
        if r["verdict"] == "refuted" and r["field"] in ("revenue", "rd_spend", "rd_sites_india", "segments"):
            w(f"- {r['company_id']} {r['ref']}: {r['summary'][:140]} -- {r['verification_note'][:200]}")
    w("")
    w("## 4. Records that failed validation or were never verified")
    if c["invalid"]:
        for cid, errs in sorted(c["invalid"].items()):
            w(f"- **{cid}** failed `validate_record.py` ({len(errs)} error(s)): " + "; ".join(errs[:3]))
        w("")
        w("The only validation error is the email address inside a verification note (see section 8). "
          "It is redacted in every output file; the source JSON in `final/` was not edited.")
    else:
        w("- All records pass validate_record.py.")
    raw_only = [k for k, v in c["source"].items() if v == "raw"]
    unchecked = sorted({r["company_id"] for r in c["ev_rows"] if r["verdict"] == "unchecked" and r["field"] != "discovery"})
    w(f"- Never verified (raw-only records used): {', '.join(raw_only) if raw_only else 'none'}")
    w(f"- Records with any `unchecked` claim: {', '.join(unchecked) if unchecked else 'none'}")
    heavy = []
    for r in A:
        tot = r["claims_confirmed"] + r["claims_refuted"] + r["claims_unverifiable"] + r["claims_corrected"]
        if tot and (r["claims_refuted"] + r["claims_unverifiable"]) / tot >= 0.25:
            heavy.append(f"{r['company_id']} ({r['claims_refuted']} refuted, {r['claims_unverifiable']} unverifiable of {tot})")
    w(f"- Records where at least 25% of claims are refuted or unverifiable: {'; '.join(heavy) if heavy else 'none'}")
    w("")
    w("## 5. Probable duplicate entities")
    if c["merged_groups"]:
        w("Merged (same CIN, BSE scrip, NSE symbol or normalised name); primary record kept, lists unioned, "
          "every claim with its own verdict preserved:")
        for pid, g, notes in c["merged_groups"]:
            w(f"- `{pid}` <- {', '.join(g)}" + (f". Notes: {'; '.join(notes)}" if notes else ""))
    else:
        w("- No duplicates among enriched records.")
    flagged = c["why"].get("flag", [])
    if flagged:
        w("Flagged, not merged (same normalised name but conflicting CINs):")
        for kind, val, cids in flagged:
            w(f"- {kind} `{val}`: {', '.join(cids)}")
    w("")
    w("Other near-duplicate checks:")
    ps = collections.defaultdict(list)
    for r in rows:
        ps[norm(strip_parens(r["canonical_name"]))].append(r["company_id"])
    d2 = {k: v for k, v in ps.items() if len(v) > 1}
    w(f"- Same normalised name across final account rows (Tier A + B): {d2 if d2 else 'none'}")
    for kind in ("cin", "bse_scrip", "nse_symbol"):
        cnt = collections.defaultdict(list)
        for r in rows:
            if r[kind]:
                cnt[r[kind].strip().upper()].append(r["company_id"])
        dd = {k: v for k, v in cnt.items() if len(v) > 1}
        w(f"- Same {kind} across final account rows: {dd if dd else 'none'}")
    if c["id_only"]:
        w("- Discovery entries matched to an enriched record by ID only (not name): " +
          "; ".join(f"{n} -> {', '.join(m)}" for n, m in c["id_only"]))
    mp = collections.Counter()
    for x, m in c["matched"]:
        mp[tuple(sorted(m))] += 1
    multi = [(x["name"], sorted(m)) for x, m in c["matched"] if len(m) > 1]
    if multi:
        w("- Discovery entries that matched more than one enriched record (check): " +
          "; ".join(f"{n} -> {m}" for n, m in multi))
    if c["e_only"]:
        w(f"- discovery/E.json (enrichment seed list) contains entries absent from the cells: {c['e_only']}")
    else:
        w("- discovery/E.json (enrichment seed list, not a discovery cell) contains no company that is not already in the S-cells.")
    w("")
    w("## 6. Segments with fewer than 5 enriched accounts")
    short = []
    for seg in SEGS:
        for lab, f in (("ALL", lambda r: True), ("A (Indian)", lambda r: r["group"].startswith("A")),
                       ("B (MNC)", lambda r: r["group"].startswith("B"))):
            n = sum(1 for r in A if seg in r["segments"].split("; ") and f(r))
            if n < 5:
                short.append(f"{seg} {lab}: {n}")
    w("- " + ("; ".join(short) if short else "none"))
    w("")
    w("## 7. Headline flags from verification summaries")
    nflags = 0
    for r in sorted(c["recs"].values(), key=lambda x: x["company_id"]):
        fl = (r.get("verification_summary") or {}).get("headline_flags") or []
        if fl:
            w(f"- **{r['company_id']}**")
            for f in fl:
                w(f"  - {redact(f)}")
                nflags += 1
    w(f"\n({nflags} flags)")
    w("")
    w("## 8. Contact data check (must be zero)")
    hits = []
    for cid, r in c["recs0"].items():
        t = json.dumps(r, ensure_ascii=False)
        e = EMAIL.findall(t)
        p = PHONE.findall(t)
        if e or p:
            hits.append((cid, len(e), len(p)))
    w(f"- Input records containing an email address or phone number: {len(hits)} "
      f"({', '.join(f'{h[0]}: {h[1]} email, {h[2]} phone' for h in hits) if hits else 'none'}).")
    w(f"- Redactions applied while writing outputs: {dict(REDACTIONS) if REDACTIONS else 'none'}.")
    out_hits = 0
    for fn in ("target-accounts.csv", "target-accounts-problems.csv", "target-accounts-people.csv",
               "target-accounts-evidence.csv", "segment-summary.csv"):
        with open(os.path.join(OUT, fn), encoding="utf-8") as f:
            t = f.read()
        out_hits += len(EMAIL.findall(t)) + len(PHONE.findall(t))
    w(f"- Email/phone matches remaining in output CSVs: **{out_hits}**")
    w("- No contact columns exist in any output; people are professional name and role only.")
    w("")
    w("## 9. Blocked sources")
    w("")
    w("Patent search sources (from patents/S*.json `blocked_sources`):")
    seen = set()
    for b in c["patent_blocked"]:
        k = b.split(":", 1)[1].strip()[:70]
        if k in seen:
            continue
        seen.add(k)
        w(f"- {b[:240]}")
    w("")
    w("Hosts named as blocked/gated in record `gaps` (company: sentence, truncated):")
    seen_h = collections.defaultdict(list)
    for cid, r in sorted(c["recs"].items()):
        for g in r.get("gaps") or []:
            for s in sentences(g):
                if BLOCK_RE.search(s):
                    seen_h[host_of(s) or "(unspecified source)"].append((cid, s))
    for h, items in sorted(seen_h.items()):
        cids = sorted({i[0] for i in items})
        w(f"- **{h}**: {len(items)} mention(s) in {len(cids)} record(s) ({', '.join(cids[:6])}{'...' if len(cids) > 6 else ''}). "
          f"Example: {items[0][1][:260]}")
    w("")
    w("Prep notes (tools/README.md lines mentioning blocked or gated sources):")
    with open(os.path.join(HERE, "README.md"), encoding="utf-8") as f:
        for line in f:
            if re.search(r"BLOCKED|Blocked|blocked|403|could not be fetched|credits ran out", line):
                w(f"- {line.strip()[:420]}")
    w("")
    w("## 10. Build notes and judgement calls")
    w(f"- Patent counts are `null` for every company-segment pair: all patent search sources were blocked, so "
      f"`patents_by_segment_2016_2026` reads like `S3:null`. Only {len(c['ppat']) + len(c['skipped_pat'])} sample patents were read by hand.")
    w(f"- Patent-background problem rows added to the problems table (`inferred_from_patent`, verdict `unchecked`, "
      f"wedge_property default `other`): {len(c['ppat'])}. Skipped because the company record already holds the patent: "
      f"{len(c['skipped_pat'])}.")
    zr = [f"{r['company_id']} ({r['rd_spend_unit']} {r['rd_spend_period']}, {r['rd_spend_basis']})" for r in A if str(r["rd_spend_value"]) in ("0", "0.0")]
    w(f"- R&D spend stated as zero by the source (a sourced zero, not a blank): {zr if zr else 'none'}.")
    dg = [r["company_id"] for r in A if "set to unknown" in r["gaps"]]
    w(f"- comp_chem_status downgraded to `unknown` because all supporting evidence was refuted: {dg if dg else 'none'}.")
    w("- Tier B columns other than identity, segment, chemistries and gaps are blank because they were not researched.")
    w("- `india_rd_headcount_stated` is the sum of headcounts stated for non-refuted India R&D sites; blank when none stated.")
    w("- R&D totals in segment-summary.csv sum within one unit and one period family only (no currency conversion); "
      "bases (consolidated / standalone / unspecified) are mixed and MNC figures are global, so treat them as "
      "coverage indicators, not a market size.")
    if c["merge_notes"]:
        for n in c["merge_notes"]:
            w(f"- Merge note: {n}")
    w("")
    with open(os.path.join(OUT, "qa-report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L))


# ----------------------------------------------------------------------------- XLSX (openpyxl)
README_ROWS = [
    ("DeepRealm target-account database", ""),
    ("As of", AS_OF),
    ("Rule", "A blank cell means UNSOURCED, never zero. Every non-blank factual cell traces to a source URL and a verbatim quote in the Evidence sheet (Tier A). Currencies are never converted; value and unit are as recorded in the source."),
    ("", ""),
    ("TIERS", ""),
    ("A", "Enriched account: researched record, each claim checked by an independent verifier."),
    ("B", "Discovery-only account: found as a likely fit for a segment but not yet researched. Identity, segment and chemistries come from the discovery source only; every other column is blank."),
    ("", ""),
    ("VERDICTS", ""),
    ("confirmed", "Verifier re-opened the source and the quote supports the value."),
    ("corrected", "Value was wrong and has been replaced; original kept in the verified record."),
    ("unverifiable", "Verifier could not re-open or check the source. Value kept but treat with caution."),
    ("refuted", "Verifier found the claim unsupported. The value is blanked in Accounts, Problems and People; the claim is kept only in Evidence so nothing is hidden."),
    ("unchecked", "No verdict (verification incomplete, discovery-stage evidence, or patent-sample rows)."),
    ("", ""),
    ("SHEETS", ""),
    ("Accounts", "One row per company. Multi-valued cells use '; '. technical_problems = 'problem (wedge_property) [problem_type]' joined with ' | '. named_people = 'Name (Role)'. Refuted claims never appear in value cells."),
    ("Problems", "One row per non-refuted technical problem. Rows with problem_type inferred_from_patent and verdict unchecked come from patent Background sections read by hand; wedge_property is not classified for them (default 'other')."),
    ("People", "Named individuals from company filings, websites, patents or papers: professional name and role only, no contact data."),
    ("Evidence", "Long form: one row per claim in every record, refuted included, with source URL, verbatim quote, as_of, verdict and verifier note."),
    ("Segments", "One row per segment x group (A, B, ALL) plus an ALL/ALL row of unique companies. n_discovered counts distinct companies attributed to the segment (Tier A by verified segment evidence, Tier B by discovery cell). Comp-chem counts and revenue/R&D/problem/owner counts cover Tier A only. R&D totals are summed only within one unit and one period family (columns total_rd_<unit>_<period>); bases are mixed, MNC figures are global."),
    ("", ""),
    ("KEY COLUMNS", ""),
    ("segments", "S1 Dyes, pigments and OLED / organic-electronic materials; S2 Photoinitiators and UV absorbers / light stabilisers; S3 Agrochemical actives: stability and environmental degradation; S4 Battery electrolytes: salts, solvents and additives; S5 Pharma process chemistry: APIs, intermediates, CRDMO."),
    ("group", "A (Indian) = Indian-owned; B (MNC) = foreign-owned multinational (keyed on the parent)."),
    ("wedge_properties", "Which of barrier, excited_state, stability, other the company's non-refuted technical problems touch."),
    ("revenue_* / rd_spend_*", "Value, unit, period and basis (consolidated / standalone / segment / unspecified) exactly as the source states. rd_pct_of_revenue is as stated or computed by the source. Not comparable across rows unless unit, period and basis match."),
    ("comp_chem_status", "in_house, outsourced_or_partnered, signals_only, none_found, unknown. none_found / unknown are NOT proof of absence. Set to unknown if the supporting evidence was refuted."),
    ("comp_chem_signals", "Evidence kinds with counts (job_posting, paper, annual_report, website, software_mention, other), non-refuted only."),
    ("openalex_n_works_5y / researcher_db_matches", "Counts from OpenAlex (last 5 years) and the local researcher snapshot dated 2026-06-04; academic-biased upper-bound signals, blank when not obtained."),
    ("patents_by_segment_2016_2026", "Patent publication counts per segment, e.g. 'S1:12; S3:null'. null = could not be counted (patent sources blocked automated access); not zero."),
    ("claims_*", "Counts of verification verdicts over the claims in the verified record (refuted claims are counted here and hidden elsewhere)."),
    ("gaps", "What could not be found or sourced and why."),
    ("", ""),
    ("SOURCES", "Company annual reports and websites; stock-exchange and rating-agency documents (Crisil, ICRA, CARE, Acuite); DSIR recognised in-house R&D unit directory (December 2017 snapshot only); EU Industrial R&D Investment Scoreboard (not fetched: blocked); OpenAlex; patents (read by hand only; counts blocked); local researcher snapshot. See qa-report.md section 9 for blocked sources."),
]


def build_xlsx():
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
    ILLEGAL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
    LIMIT = 32000

    def clean(v):
        v = ILLEGAL.sub("", v)
        if len(v) > LIMIT:
            v = v[:LIMIT] + " ... [truncated in XLSX; full text in CSV]"
        return v

    wb = Workbook()
    ws0 = wb.active
    ws0.title = "README"
    for r in README_ROWS:
        ws0.append(list(r))
    ws0.column_dimensions["A"].width = 34
    ws0.column_dimensions["B"].width = 130
    for row in ws0.iter_rows():
        row[0].font = Font(bold=True)
        row[1].alignment = Alignment(wrap_text=True, vertical="top")
        row[0].alignment = Alignment(vertical="top", wrap_text=True)
    ws0["A1"].font = Font(bold=True, size=14)
    sheets = [("Accounts", "target-accounts.csv"), ("Problems", "target-accounts-problems.csv"),
              ("People", "target-accounts-people.csv"), ("Evidence", "target-accounts-evidence.csv"),
              ("Segments", "segment-summary.csv")]
    fill = PatternFill("solid", fgColor="DDE6F0")
    for title, fn in sheets:
        with open(os.path.join(OUT, fn), encoding="utf-8", newline="") as f:
            data = list(csv.reader(f))
        hdr, body = data[0], data[1:]
        num_cols = set(NUMERIC.get(fn, []))
        if fn == "segment-summary.csv":
            num_cols = {h for h in hdr if h.startswith(("n_", "total_rd_"))}
        ws = wb.create_sheet(title)
        ws.append(hdr)
        for row in body:
            out = []
            for h, v in zip(hdr, row):
                if h in num_cols and v != "":
                    try:
                        out.append(int(v) if re.fullmatch(r"-?\d+", v) else float(v))
                        continue
                    except ValueError:
                        pass
                out.append(clean(v) if v != "" else None)
            ws.append(out)
        for c in ws[1]:
            c.font = Font(bold=True)
            c.fill = fill
            c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.freeze_panes = "B2" if title in ("Accounts", "Problems", "People", "Evidence") else "C2"
        ws.auto_filter.ref = ws.dimensions
        for i, h in enumerate(hdr, 1):
            lens = [len(str(r[i - 1])) for r in body[:300] if i - 1 < len(r)] or [0]
            width = max(len(h) + 2, min(max(lens) + 2, 60))
            if h in ("company_id",):
                width = max(width, 24)
            ws.column_dimensions[get_column_letter(i)].width = min(width, 70)
        long_cols = {"product_chemistries", "technical_problems", "named_people", "gaps", "problem", "quote",
                     "summary", "verification_note", "rd_sites_india", "trusted_node_links", "owns"}
        for i, h in enumerate(hdr, 1):
            if h in long_cols:
                for cell in ws[get_column_letter(i)][1:]:
                    cell.alignment = Alignment(wrap_text=False, vertical="top")
    wb.save(os.path.join(OUT, "target-accounts.xlsx"))
    print("xlsx written")


if __name__ == "__main__":
    if "--xlsx" in sys.argv:
        build_xlsx()
    else:
        sys.exit(main())
