#!/usr/bin/env python3
"""MARCO SDL-01 pull — BLS CPS foreign-born civilian labor force, graded on the VX letter.

One BLS API request for three series (one request = one unit of the shared daily limit):
    LNU01073395  FOREIGN-born civilian labor force (NSA, thousands)
    LNU01073413  NATIVE-born civilian labor force  (NSA, thousands)
    LNU01000000  civilian labor force, total        (NSA, thousands)

⚠️ The two nativity IDs invert easily and BLS's catalog returns no titles for them
(MARCO MEMORY, 2026-08-11). The ONLY guard is arithmetic: foreign + native must equal
the total EXACTLY, and the foreign share must sit near 18.5–19.5%. This script refuses
to print a grade if either check fails.

Grade (VX SDL-01, Will-ruled basis): YoY change in the foreign-born labor force for the
target month. Decline of 250K or more ⇒ the decline continues; decline under 250K or an
increase ⇒ NORMAL (MAR-29: "above −250K"). Oct-2025 is missing at BLS (shutdown), so an
October YoY is not computable.

USAGE
    python3 tools/sdl01_pull.py                # newest month in the response
    python3 tools/sdl01_pull.py --month 2026-11
Fallback if the API refuses (shared daily limit): data.bls.gov/timeseries/LNU01073395
via WebFetch (curl gets 403) — reproduce a carried month before trusting it.
"""
import json
import sys
import urllib.request

SERIES = {"LNU01073395": "foreign", "LNU01073413": "native", "LNU01000000": "total"}
LINE = -250  # thousands
UA = "research-client/1.0"


def fetch(start, end):
    body = json.dumps({"seriesid": list(SERIES), "startyear": str(start), "endyear": str(end)}).encode()
    for url in ("https://api.bls.gov/publicAPI/v2/timeseries/data/",
                "https://api.bls.gov/publicAPI/v1/timeseries/data/"):
        req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json", "User-Agent": UA})
        try:
            d = json.load(urllib.request.urlopen(req, timeout=60))
        except Exception as e:  # network or HTTP error: try the next version
            print(f"  {url.split('/')[4]}: {e}", file=sys.stderr)
            continue
        if d.get("status") == "REQUEST_SUCCEEDED":
            return d, url.split("/")[4]
        print(f"  {url.split('/')[4]}: {d.get('status')} {d.get('message')}", file=sys.stderr)
    raise SystemExit("BLS API refused both v2 and v1 — use the data.bls.gov fallback (see docstring).")


def main():
    args = sys.argv[1:]
    month = args[args.index("--month") + 1] if "--month" in args else None
    endy = int(month[:4]) if month else 2026
    d, ver = fetch(endy - 2, endy)
    vals = {}
    for s in d["Results"]["series"]:
        name = SERIES[s["seriesID"]]
        for o in s["data"]:
            if o["period"].startswith("M") and o["period"] != "M13" and o["value"] not in ("-", ""):
                vals.setdefault(f"{o['year']}-{o['period'][1:]}", {})[name] = int(round(float(o["value"])))
    full = sorted(p for p, v in vals.items() if len(v) == 3)
    target = month or full[-1]
    if target not in vals or len(vals[target]) < 3:
        raise SystemExit(f"{target}: not in the response (newest complete month {full[-1]}). Not published yet?")
    v = vals[target]
    share = v["foreign"] / v["total"] * 100
    ok_sum = v["foreign"] + v["native"] == v["total"]
    print(f"API {ver} | {target}: foreign {v['foreign']:,}k  native {v['native']:,}k  total {v['total']:,}k")
    print(f"  identity foreign+native==total: {'PASS' if ok_sum else 'FAIL (' + str(v['foreign'] + v['native'] - v['total']) + 'k off)'}"
          f" | foreign share {share:.2f}% {'PASS' if 18.0 <= share <= 20.0 else 'FAIL'}")
    if not ok_sum or not 18.0 <= share <= 20.0:
        raise SystemExit("REFUSING to grade: identity or share check failed — series IDs may be inverted or a cell revised.")
    y, m = target.split("-")
    pm = f"{y}-{int(m) - 1:02d}" if int(m) > 1 else f"{int(y) - 1}-12"
    if pm in vals and "foreign" in vals[pm]:
        print(f"  m/m vs {pm}: {v['foreign'] - vals[pm]['foreign']:+,}k")
    two = f"{int(y) - 2}-{m}"
    if two in vals and "foreign" in vals[two]:
        print(f"  2-yr vs {two}: {v['foreign'] - vals[two]['foreign']:+,}k (size, not graded)")
    prior = f"{int(y) - 1}-{m}"
    if prior not in vals or "foreign" not in vals[prior]:
        print(f"  YoY: NOT COMPUTABLE — {prior} has no BLS value (Oct-2025 is missing by design).")
        return
    yoy = v["foreign"] - vals[prior]["foreign"]
    grade = "NORMAL (decline <250K or increase)" if yoy > LINE else "DECLINE CONTINUES (≥250K)"
    if target == "2026-11":  # MAR-29 grades November 2026 only
        grade += " — MAR-29 " + ("HIT" if yoy > LINE else "MISS")
    print(f"  YoY vs {prior} ({vals[prior]['foreign']:,}k): {yoy:+,}k ⇒ SDL-01 {grade}")


if __name__ == "__main__":
    main()
