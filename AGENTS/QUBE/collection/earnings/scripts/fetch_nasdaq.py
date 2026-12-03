#!/usr/bin/env python3
"""QUBE 4E: the vendor calendar (Nasdaq's public api.nasdaq.com; Nasdaq names Zacks as its vendor).

Rule: AGENTS/QUBE/collection/earnings/README.md (committed fa79f19369 before any data).
Run from the repository root:
  .venv/bin/python -I AGENTS/QUBE/collection/earnings/scripts/fetch_nasdaq.py symbols   # per-symbol earnings-date endpoint
  .venv/bin/python -I AGENTS/QUBE/collection/earnings/scripts/fetch_nasdaq.py calendar  # per-day earnings calendar 2026-12-04..2027-03-31

Client string: "QUBE research script" (plain, unchanged). One request a second.
A 403, 406, 429 or a non-JSON body is a refusal: logged in out/raw/nasdaq/REFUSALS.tsv and every further request stops.
Raw responses are saved whole under out/raw/nasdaq/, with MANIFEST.tsv (file, url, status, read time, sha256, bytes).
"""
import datetime as dt, hashlib, json, pathlib, subprocess, sys, time, urllib.error, urllib.request

HERE = pathlib.Path(__file__).resolve().parents[1]
RAW = HERE / "out" / "raw" / "nasdaq"; RAW.mkdir(parents=True, exist_ok=True)
H = {"User-Agent": "QUBE research script", "Accept": "application/json"}
SYMS = ["AAPL", "NVDA", "MSFT", "GOOGL", "AMZN", "MU", "TSLA", "AMD", "META", "WMT", "SPCX", "AVGO", "COST", "PLTR",
        "CSCO", "INTC", "PANW", "AMAT", "TXN", "LRCX", "NFLX", "AMGN", "LIN", "CRWD", "GILD", "ANT"]


def now():
    return subprocess.run(["date", "+%Y-%m-%d %H:%M:%S %Z"], capture_output=True, text=True).stdout.strip()


def get(url, fname):
    status, body = None, b""
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=30)
        status, body = r.status, r.read()
    except urllib.error.HTTPError as e:
        status, body = e.code, e.read()
    except Exception as e:  # network error: record and stop
        status, body = f"ERR {type(e).__name__}", str(e).encode()
    t = now()
    (RAW / fname).write_bytes(body)
    with open(RAW / "MANIFEST.tsv", "a") as m:
        m.write(f"{fname}\t{url}\t{status}\t{t}\t{hashlib.sha256(body).hexdigest()}\t{len(body)}\n")
    ok = status == 200
    if ok:
        try:
            json.loads(body)
        except ValueError:
            ok = False
    if not ok:
        with open(RAW / "REFUSALS.tsv", "a") as f:
            f.write(f"{t}\t{url}\t{status}\t{body[:200]!r}\n")
        print(f"STOP: {url} -> {status} (logged in REFUSALS.tsv)")
        sys.exit(2)
    print(f"{t}  {status}  {url}")
    time.sleep(1.0)
    return json.loads(body)


mode = sys.argv[1] if len(sys.argv) > 1 else "symbols"
if mode == "symbols":
    for s in SYMS:
        get(f"https://api.nasdaq.com/api/analyst/{s}/earnings-date", f"earnings-date_{s}.json")
elif mode == "calendar":
    d = dt.date(2026, 12, 4)
    while d <= dt.date(2027, 3, 31):
        if d.weekday() < 5:
            get(f"https://api.nasdaq.com/api/calendar/earnings?date={d.isoformat()}", f"calendar_{d.isoformat()}.json")
        d += dt.timedelta(days=1)
