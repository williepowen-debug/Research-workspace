#!/usr/bin/env python3
"""Q22 step 1: the fintech/crypto phrase flag, from EDGAR full-text search, written to flags.csv BEFORE any return is read.
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-03_Q22/flags.py"""
import sys, json, time, pathlib, urllib.parse, urllib.request, hashlib, datetime
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
sys.path.insert(0, str(ROOT / "scripts")); from sec_contact import sec_ua
import pandas as pd
PHRASES = ["banking-as-a-service", "banking as a service", "digital asset customers", "digital asset clients", "digital asset deposits",
           "stablecoin issuer", "cryptocurrency customers", "crypto customers", "fintech partners", "embedded finance"]
m = pd.read_csv(ROOT / "AGENTS/DEWEY/output/2026-10-22_bank-legacy-technology_kre-tech-map.tsv", sep="\t", dtype=str)
h = pd.read_csv(ROOT / "AGENTS/KREW/collection/2026-12-02_holdings/holdings_2026-12-01.csv", dtype=str)
hold = sorted(t for t in h.Ticker.dropna() if t.isalpha())
cik = {r.ticker: str(int(r.cik)) for r in m.itertuples() if isinstance(r.cik, str) and r.cik.strip()}
hits = {}; log = []
for ph, form in [(p_, f_) for p_ in PHRASES for f_ in ("10-K", "10-Q")]:
    frm = 0
    while True:
        q = urllib.parse.urlencode({"q": f'"{ph}"', "forms": form, "startdt": "2026-01-01", "enddt": "2026-12-02", "from": frm})
        url = "https://efts.sec.gov/LATEST/search-index?" + q
        raw = None
        for a in range(4):
            try:
                raw = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": sec_ua(), "Accept-Encoding": "identity"}), timeout=60).read(); break
            except Exception as e:
                err = repr(e)[:80]; time.sleep(2 * (a + 1))
        if raw is None:
            log.append((ph + " " + form, frm, -1, -1, "FAILED " + err)); break
        j = json.loads(raw); hh = j.get("hits", {}).get("hits", []); tot = j.get("hits", {}).get("total", {}).get("value", 0)
        for x in hh:
            src = x.get("_source", {})
            if not ("2026-01-01" <= src.get("file_date", "") <= "2026-12-02"): continue
            for c in src.get("ciks", []):
                hits.setdefault(str(int(c)), set()).add(ph)
        log.append((ph + " " + form, frm, len(hh), tot, hashlib.sha256(raw).hexdigest()[:16]))
        frm += len(hh)
        time.sleep(0.25)
        if not hh or frm >= tot or frm >= 1000: break
rows = []
for t in hold:
    c = cik.get(t); ph = sorted(hits.get(c, [])) if c else []
    rows.append(dict(ticker=t, cik=c or "", flag=int(bool(ph)), phrases="; ".join(ph), cik_known=int(bool(c))))
F = pd.DataFrame(rows); F.to_csv(D / "flags.csv", index=False)
pd.DataFrame(log, columns=["phrase", "from", "hits_page", "total", "sha16"]).to_csv(D / "source/fts_log.csv", index=False)
stamp = datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
print(f"read {stamp}; holdings {len(F)}, CIK known {F.cik_known.sum()}, flagged {F.flag.sum()}")
print(F[F.flag == 1][["ticker", "phrases"]].to_string(index=False))
print("FAILED queries:", [q for q, _, n, _, _ in log if n == -1] or "none")
print("query totals:", "; ".join(f"{q} {t}" for q, f0, _, t, _ in log if f0 == 0))
