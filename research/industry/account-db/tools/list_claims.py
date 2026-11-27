#!/usr/bin/env python3
"""List every checkable claim in an account record, one JSON object per line.

Usage: python3 -I list_claims.py <record.json>
Each line: {"ref", "kind", "summary", "url", "quote"}. `ref` is the handle a verifier uses
in its verdict file and that merge_verdicts.py resolves.
"""
import json
import sys


def claims(rec):
    out = []

    def add(ref, kind, summary, ev):
        if isinstance(ev, dict):
            out.append({"ref": ref, "kind": kind, "summary": summary,
                        "url": ev.get("url"), "quote": ev.get("quote")})

    for key in ("revenue", "rd_spend"):
        f = rec.get(key)
        if isinstance(f, dict):
            s = f"{key}: {f.get('value')} {f.get('unit')} ({f.get('period')}, {f.get('basis')})"
            if f.get("pct_of_revenue") is not None:
                s += f", {f['pct_of_revenue']}% of revenue"
            add(key, "financial", s, f.get("evidence"))
    for i, s in enumerate(rec.get("segments") or []):
        for j, ev in enumerate(s.get("evidence") or []):
            add(f"segments[{i}].evidence[{j}]", "segment_membership",
                f"makes {', '.join(s.get('product_chemistries') or [])} ({s.get('segment')})", ev)
    for i, s in enumerate(rec.get("rd_sites_india") or []):
        add(f"rd_sites_india[{i}]", "site", f"{s.get('site')}, {s.get('city')} (headcount {s.get('headcount')})", s.get("evidence"))
    cc = rec.get("comp_chem") or {}
    for j, ev in enumerate(cc.get("evidence") or []):
        add(f"comp_chem.evidence[{j}]", "comp_chem", f"{cc.get('status')} via {ev.get('kind')}", ev)
    for i, t in enumerate(rec.get("technical_problems") or []):
        add(f"technical_problems[{i}]", "problem", f"{t.get('problem_type')}: {t.get('problem')}", t.get("evidence"))
    for i, n in enumerate(rec.get("named_people") or []):
        add(f"named_people[{i}]", "person", f"{n.get('name')} - {n.get('role')} (owns: {n.get('owns')})", n.get("evidence"))
    for i, n in enumerate(rec.get("trusted_node_links") or []):
        add(f"trusted_node_links[{i}]", "trusted_node", f"{n.get('node')}: {n.get('relation')}", n.get("evidence"))
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    with open(sys.argv[1], encoding="utf-8") as f:
        rec = json.load(f)
    for c in claims(rec):
        print(json.dumps(c, ensure_ascii=False))
