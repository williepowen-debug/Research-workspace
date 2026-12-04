"""Q29 data pull: FINRA consolidated short interest + State Street shares (navhist) + Yahoo adjusted closes,
for KRE and the 14 SPDR ETFs fixed in QUESTIONS.md Q29. Sequential, one request at a time, plain client strings.
Run from the repo root: .venv/bin/python -I AGENTS/KREW/collection/2026-12-04_short-interest-peers/fetch.py"""
import json, time, pathlib, urllib.request, subprocess, datetime
D = pathlib.Path(__file__).resolve().parent / "source"
T = ["KRE","KBE","XLF","XRT","XBI","XHB","XOP","XME","SPY","XLE","XLK","XLV","XLY","XLP","XLI"]
log = []
def stamp(): return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S %Z") or datetime.datetime.now().isoformat()
for t in T:
    body = json.dumps({"limit": 5000, "compareFilters": [{"compareType": "equal", "fieldName": "symbolCode", "fieldValue": t}]}).encode()
    rq = urllib.request.Request("https://api.finra.org/data/group/otcMarket/name/consolidatedShortInterest", data=body,
                                headers={"Content-Type": "application/json", "Accept": "application/json"})
    try:
        b = urllib.request.urlopen(rq, timeout=60).read(); (D / f"finra_si_{t}.json").write_bytes(b); log.append((t, "finra", stamp(), "OK", len(b)))
    except Exception as e: log.append((t, "finra", stamp(), f"FAIL {e}", 0))
    time.sleep(2)
    url = f"https://www.ssga.com/library-content/products/fund-data/etfs/us/navhist-us-en-{t.lower()}.xlsx"
    out = D / f"navhist_{t}.xlsx"
    code = subprocess.run(["curl", "-sS", "-m", "60", "-o", str(out), "-w", "%{http_code}", url], capture_output=True, text=True).stdout
    log.append((t, "ssga", stamp(), f"HTTP {code}", out.stat().st_size if out.exists() else 0)); time.sleep(2)
import yfinance as yf
px = yf.download(T, start="2017-11-01", auto_adjust=False, progress=False, threads=False)
px["Adj Close"].to_csv(D / "yahoo_adjclose.csv"); px["Close"].to_csv(D / "yahoo_close.csv"); log.append(("ALL", "yahoo", stamp(), "OK", len(px)))
(D / "fetch_log.tsv").write_text("\n".join("\t".join(map(str, r)) for r in log) + "\n")
print("\n".join("\t".join(map(str, r)) for r in log))
