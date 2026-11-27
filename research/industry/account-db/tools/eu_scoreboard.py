#!/usr/bin/env python3
"""EU Industrial R&D Investment Scoreboard lookup.

Usage:
  eu_scoreboard.py lookup "<company name>"      fuzzy match, print top 3 rows
  eu_scoreboard.py convert <in.xlsx> [out.csv]  normalise a Scoreboard xlsx to CSV
                                                (run with the venv python; needs openpyxl)
CSV default: ../prep/eu_scoreboard.csv relative to this file.
"""
import csv, difflib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "..", "prep", "eu_scoreboard.csv")
COLS = ["company", "country", "icb_sector", "rd_eur_m", "rd_intensity", "net_sales_eur_m", "year"]
# header regexes used by convert (first match wins per output column)
PATTERNS = {
    "company": r"^company( name)?$|^name$",
    "country": r"^country|^location",
    "icb_sector": r"icb.*(sector|industry)|^sector|^industry",
    "rd_eur_m": r"r&d.*(investment|\d{4}).*(m|million)|^r&d investment|^r&d \(",
    "rd_intensity": r"r&d intensity|intensity",
    "net_sales_eur_m": r"net sales",
    "year": r"^(reporting )?year$|fiscal",
}

def norm(s):
    s = re.sub(r"[^a-z0-9& ]", " ", s.lower())
    s = re.sub(r"\b(ag|se|sa|nv|plc|inc|corp|corporation|co|ltd|limited|group|holding|holdings|kgaa|company|the)\b", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def load():
    if not os.path.exists(CSV):
        sys.exit(f"ERROR: {os.path.abspath(CSV)} not found. Download the Scoreboard xlsx and run: convert")
    with open(CSV, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def lookup(q, n=3):
    rows = load()
    nq = norm(q)
    scored = []
    for r in rows:
        nn = norm(r.get("company", ""))
        if not nn:
            continue
        s = difflib.SequenceMatcher(None, nq, nn).ratio()
        toks = nn.split()
        if nq and (nq == nn or nq in toks or (len(nq) > 3 and nn.startswith(nq))):
            s = max(s, 0.9 + 0.1 * s)  # whole-word / prefix hit
        scored.append((s, r))
    scored.sort(key=lambda x: -x[0])
    for s, r in scored[:n]:
        print(f"{s:.2f} | {r.get('company')} | {r.get('icb_sector')} | {r.get('country')} | "
              f"R&D EUR m {r.get('rd_eur_m')} | intensity {r.get('rd_intensity')} | "
              f"sales EUR m {r.get('net_sales_eur_m')} | year {r.get('year')}")
    return scored[:n]

def convert(src, dst=CSV):
    import openpyxl
    wb = openpyxl.load_workbook(src, read_only=True, data_only=True)
    out = []
    for ws in wb.worksheets:
        rows = list(ws.iter_rows(values_only=True))
        hi = next((i for i, r in enumerate(rows[:40])
                   if r and sum(isinstance(c, str) and bool(re.search(r"company|r&d", c, re.I)) for c in r) >= 2), None)
        if hi is None:
            continue
        hdr = [str(c or "").strip() for c in rows[hi]]
        idx = {}
        for k, pat in PATTERNS.items():
            for j, h in enumerate(hdr):
                if re.search(pat, h, re.I) and j not in idx.values():
                    idx[k] = j
                    break
        print(f"sheet {ws.title!r} header row {hi+1}: mapped {idx}; headers={hdr}", file=sys.stderr)
        for r in rows[hi + 1:]:
            if r and any(c is not None for c in r):
                out.append({k: ("" if j >= len(r) or r[j] is None else r[j]) for k, j in idx.items()})
    os.makedirs(os.path.dirname(os.path.abspath(dst)), exist_ok=True)
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        for r in out:
            w.writerow({c: r.get(c, "") for c in COLS})
    print(f"wrote {len(out)} rows to {dst}", file=sys.stderr)

if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "lookup":
        lookup(" ".join(a[1:]))
    elif len(a) >= 2 and a[0] == "convert":
        convert(a[1], a[2] if len(a) > 2 else CSV)
    else:
        sys.exit(__doc__)
