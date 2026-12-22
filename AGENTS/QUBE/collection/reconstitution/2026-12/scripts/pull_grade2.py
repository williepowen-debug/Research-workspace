"""Grade 2 pull (12/22): Nasdaq's constituent list and Invesco's QQQ holdings. ONE request per host, same client name as
pull.py, no retry. A failure is printed and that leg is left out. Run from the repository root with .venv/bin/python -I."""
import json, pathlib, urllib.request, urllib.error, datetime as dt, hashlib
OUT = pathlib.Path(__file__).resolve().parents[1] / "sources"
H = {"User-Agent": "QUBE research script", "Accept": "application/json"}
for name, url in [
    ("ndx_constituents", "https://api.nasdaq.com/api/quote/list-type/nasdaq100"),
    ("invesco_qqq_holdings", "https://dng-api.invesco.com/cache/v1/accounts/en_US/shareclasses/46090E103/holdings/fund?idType=cusip&productType=ETF"),
]:
    t = dt.datetime.now()
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=60); raw = r.read(); json.loads(raw)
        p = OUT / f"{name}_{t:%Y-%m-%d_%H%M}.json"; p.write_bytes(raw)
        print(t.isoformat(timespec="seconds"), r.status, len(raw), hashlib.sha256(raw).hexdigest(), p.name, url)
    except urllib.error.HTTPError as e:
        print(t.isoformat(timespec="seconds"), "HTTP", e.code, e.read()[:300], url)
    except Exception as e:
        print(t.isoformat(timespec="seconds"), "FAILED", repr(e)[:300], url)
