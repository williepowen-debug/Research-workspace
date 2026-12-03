#!/usr/bin/env python3
"""Pull FRED DFII10 and T10YIE (from 2003) into sources/. Rebuild: .venv/bin/python -I <this file>"""
import pathlib, json, urllib.request, urllib.parse, hashlib, datetime
HERE = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in HERE.parents if (p / ".git").exists())
key = next(l.split("=", 1)[1].strip() for l in open(ROOT / "FORGE/tools/market-data/.env") if l.startswith("FRED_API_KEY="))
for sid in ("DFII10", "T10YIE"):
    u = "https://api.stlouisfed.org/fred/series/observations?" + urllib.parse.urlencode({"series_id": sid, "api_key": key, "file_type": "json", "observation_start": "2003-01-01"})
    obs = json.load(urllib.request.urlopen(u, timeout=60))["observations"]
    rows = [f"{o['date']},{o['value']}" for o in obs if o["value"] != "."]
    f = HERE / "sources" / f"fred_{sid}.csv"; f.write_text("date," + sid + "\n" + "\n".join(rows) + "\n")
    print(sid, len(rows), rows[0], rows[-1], hashlib.sha256(f.read_bytes()).hexdigest()[:16], datetime.datetime.now().isoformat(timespec="seconds"))
