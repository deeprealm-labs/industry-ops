#!/usr/bin/env python3
"""Merge a verifier's verdicts into an account record.

Usage: python3 -I merge_verdicts.py <raw.json> <verdicts.json> <final.json>

verdicts.json:
  {"company_id": "...",
   "verdicts": [{"ref": "rd_spend", "verdict": "confirmed|refuted|unverifiable|corrected",
                 "note": "what was checked and found",
                 "corrected_value": null | number}],      # corrected_value only for financial refs
   "headline_flags": ["short strings worth a human's attention"]}

Every claim listed by list_claims.py must receive a verdict; missing ones are marked
"unchecked". The claim object gets a `verification` field. For `corrected` financial claims
the original value is kept in `original_value`.
"""
import datetime
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from list_claims import claims  # noqa: E402

VERDICTS = {"confirmed", "refuted", "unverifiable", "corrected"}
TOKEN = re.compile(r"([A-Za-z_]+)|\[(\d+)\]")


def resolve(rec, ref):
    """Return (container, key) for a ref like 'named_people[2]' or 'segments[0].evidence[1]'."""
    parts = ref.split(".")
    cur = rec
    last = None
    for idx, part in enumerate(parts):
        toks = TOKEN.findall(part)
        for name, num in toks:
            container = cur
            key = name if name else int(num)
            if idx == len(parts) - 1 and (name, num) == toks[-1]:
                return container, key
            cur = cur[key]
            last = key
    return cur, last


def main(argv):
    if len(argv) != 4:
        print(__doc__)
        return 2
    raw_p, ver_p, out_p = argv[1:]
    with open(raw_p, encoding="utf-8") as f:
        rec = json.load(f)
    with open(ver_p, encoding="utf-8") as f:
        ver = json.load(f)
    by_ref = {}
    for v in ver.get("verdicts", []):
        if v.get("verdict") not in VERDICTS:
            print(f"bad verdict for {v.get('ref')}: {v.get('verdict')}")
            return 1
        by_ref[v["ref"]] = v
    known = {c["ref"] for c in claims(rec)}
    unknown = [r for r in by_ref if r not in known]
    if unknown:
        print("verdicts for refs that do not exist:", unknown)
        return 1
    counts = {"confirmed": 0, "refuted": 0, "unverifiable": 0, "corrected": 0, "unchecked": 0}
    for ref in sorted(known):
        container, key = resolve(rec, ref)
        obj = container[key]
        v = by_ref.get(ref)
        if v is None:
            verdict, note = "unchecked", "verifier gave no verdict"
        else:
            verdict, note = v["verdict"], v.get("note", "")
            if verdict == "corrected" and v.get("corrected_value") is not None and isinstance(obj, dict) and "value" in obj:
                obj["original_value"] = obj["value"]
                obj["value"] = v["corrected_value"]
        counts[verdict] += 1
        if isinstance(obj, dict):
            obj["verification"] = {"verdict": verdict, "note": note}
    rec["verification_summary"] = {
        "counts": counts,
        "headline_flags": ver.get("headline_flags", []),
        "verified_on": datetime.date.today().isoformat(),
    }
    with open(out_p, "w", encoding="utf-8") as f:
        json.dump(rec, f, ensure_ascii=False, indent=2)
    print(json.dumps(counts))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
