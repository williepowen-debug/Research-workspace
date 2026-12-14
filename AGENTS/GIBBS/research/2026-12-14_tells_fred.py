#!/usr/bin/env python3
"""GIBBS 12/14 tells: H.8 loans to nondepository financial institutions (large domestically chartered banks and all
commercial banks, weekly SA), ICE BofA US HY OAS, H.4.1 primary credit. FRED via FORGE fetch.py (its key). Run from repo root."""
import sys, urllib.parse
sys.path.insert(0, "FORGE/tools/market-data"); import fetch
ids = {}
for q in ["Loans to Nondepository Financial Institutions, Large Domestically Chartered Commercial Banks",
          "Loans to Nondepository Financial Institutions, All Commercial Banks"]:
    u = "https://api.stlouisfed.org/fred/series/search?" + urllib.parse.urlencode({"search_text": q, "api_key": fetch.FRED_API_KEY, "file_type": "json", "limit": 20})
    for s in fetch._retry_request(u).get("seriess", []):
        if s["frequency_short"] == "W" and "Nondepository" in s["title"] and ("Large" in s["title"] or "All Commercial" in s["title"]):
            ids[s["id"]] = f"{s['title'][:95]} [{s['seasonal_adjustment_short']}, {s['units_short']}]"
ids.update({"BAMLH0A0HYM2": "ICE BofA US High Yield OAS [%]", "WLCFLPCL": "H.4.1 Primary credit, Wed level [$M]"})
for sid, t in ids.items():
    r = sorted((x["date"], x["value"]) for x in fetch.fred_fetch(sid, limit=400) if "date" in x and x.get("value") not in (None, "."))
    pts = r[-6:]
    yago = [v for d, v in r if d <= pts[-1][0].replace("2026", "2025")][-1:] 
    print(f"{sid:16s} {t}\n    last: {pts}  | ~1y earlier: {yago}")
