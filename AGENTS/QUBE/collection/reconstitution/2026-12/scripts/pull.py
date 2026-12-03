"""4A pull: Nasdaq screener (all Nasdaq-listed stocks) + Nasdaq-100 constituent list, saved raw with the pull time.
Run from the repository root: .venv/bin/python -I AGENTS/QUBE/collection/reconstitution/2026-12/scripts/pull.py
A refusal (HTTP 403/429 or a challenge page) is a stop: the script exits non-zero and nothing is retried.
"""
import json, pathlib, sys, urllib.request, datetime as dt

OUT = pathlib.Path(__file__).resolve().parents[1] / "sources"
H = {"User-Agent": "QUBE research script", "Accept": "application/json"}
stamp = dt.datetime.now().strftime("%Y-%m-%d_%H%M")

def get(url):
    try:
        return urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=60).read()
    except Exception as e:
        sys.exit(f"STOP: {url} refused or failed: {e}")

for name, url in [
    ("screener_nasdaq", "https://api.nasdaq.com/api/screener/stocks?tableonly=true&exchange=nasdaq&limit=10000&download=true"),
    ("ndx_constituents", "https://api.nasdaq.com/api/quote/list-type/nasdaq100"),
]:
    raw = get(url)
    json.loads(raw)  # a challenge page is not JSON: fail loudly
    p = OUT / f"{name}_{stamp}.json"
    p.write_bytes(raw)
    print(f"wrote {p.name} {len(raw):,} B from {url}")
