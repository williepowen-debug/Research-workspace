#!/usr/bin/env python3
"""Ghawar FIRMS night-4 count (BRENT, 2026-12-01 evening; one-off, not a grader).

Re-pulls the FIRMS area API (NRT, last few days) with the fleet key, reuses the baseline
folder's analyze.load/passes (same boxes, same pass grouping), merges with that folder's
passes.tsv.gz history for the 60-night median, and applies the baseline rule unchanged:
night value = largest single VIIRS night pass (UTC date of the pass); elevated = >=100 MW
AND >=10x the median of the previous 60 observed nights.

Usage: python3 -I night4.py <RAW_DIR> <START YYYY-MM-DD> <NDAYS<=5>
The key is read from FORGE/tools/market-data/.env and never written to output.
"""
import csv, datetime as dt, gzip, hashlib, io, os, statistics as st, sys, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.join(HERE, "..", "2026-12-01_ghawar-firms-baseline")
sys.path.insert(0, BASE_DIR)
import analyze  # noqa: E402
import fetch_firms  # noqa: E402

PRODUCTS = ["VIIRS_NOAA20_NRT", "VIIRS_NOAA21_NRT", "VIIRS_SNPP_NRT", "MODIS_NRT"]


def main(raw, start, n):
    os.makedirs(raw, exist_ok=True)
    k = fetch_firms.key()
    man = []
    for p in PRODUCTS:
        url = f"{fetch_firms.BASE}/api/area/csv/{k}/{p}/{fetch_firms.AREA}/{n}/{start}"
        status, body = fetch_firms.get(url)
        pulled = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        ok = status == 200 and body[:9] == b"latitude,"
        open(os.path.join(raw, f"api_{p}_{start}.csv"), "wb").write(body)
        man.append([pulled, p, f"{start}+{n}d", url.replace(k, "<MAP_KEY>"), status, len(body),
                    hashlib.sha256(body).hexdigest(), body.count(b"\n") - 1 if ok else -1])
        if not ok:
            print(f"WARN {p} http={status} head={body[:80]!r}")
    with open(os.path.join(HERE, "manifest.tsv"), "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["pulled_utc", "product", "period", "url_redacted", "http", "bytes", "sha256", "rows"])
        w.writerows(man)
    new = analyze.passes(analyze.load(raw))
    hist = list(csv.DictReader(io.TextIOWrapper(gzip.open(os.path.join(BASE_DIR, "passes.tsv.gz")), "utf-8"), delimiter="\t"))
    cut = min(r["pass_utc"] for r in new) if new else "9999"
    rows = [r for r in hist if r["pass_utc"] < cut] + new
    print(f"history passes kept before {cut}: {len(rows) - len(new)}; new passes: {len(new)}")
    print("\n=== Passes from 2026-11-30 12:00Z (UTH / GHW MW; area_px = detections in the whole fetch area)")
    for r in rows:
        if r["pass_utc"] >= "2026-11-30 12:00":
            print(f"{r['pass_utc']}  {r['platform']:5s} {r['family']:5s} {r['daynight']}  area_px {int(r['area_px']):4d}  "
                  f"UTH {float(r['UTH_frp']):7.1f} ({r['UTH_px']} px)  GHW {float(r['GHW_frp']):7.1f} ({r['GHW_px']} px)  "
                  f"ABQ {float(r['ABQ_frp']):5.1f}  KHU {float(r['KHU_frp']):5.1f}")
    for box in ("UTH", "GHW"):
        s = {}
        for r in rows:
            if r["family"] == "VIIRS" and r["daynight"] == "N":
                d = r["pass_utc"][:10]
                s[d] = max(s.get(d, 0.0), float(r[box + "_frp"]))
        keys = sorted(s)
        print(f"\n=== {box} nightly VIIRS max, rule >=100 MW and >=10x prior-60-night median")
        for i, d in enumerate(keys):
            if d < "2026-11-25" or i < 60:
                continue
            base = st.median([s[x] for x in keys[i - 60:i]])
            el = s[d] >= 100 and s[d] >= 10 * base
            print(f"{d}  max {s[d]:7.1f}  base60 {base:6.1f}  ratio {s[d] / base if base else float('inf'):7.1f}  {'ELEVATED' if el else 'not elevated'}")
        # also the baseline as at onset (night 1), the RETURN test (<=3x onset baseline)
        on = keys.index("2026-11-28")
        b0 = st.median([s[x] for x in keys[on - 60:on]])
        print(f"{box} onset baseline (60 nights before 11/28): {b0:.1f} MW; RETURN level (<=3x): {3 * b0:.1f} MW")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]))
