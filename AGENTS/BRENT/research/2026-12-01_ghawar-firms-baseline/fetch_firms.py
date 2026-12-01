#!/usr/bin/env python3
"""Pull the NASA FIRMS active-fire archive over Ghawar, Abqaiq and Khurais.

BRENT, session brent-ghawar-2026-11-30-70978bf5 (one-off research; not a grader).

Two routes, both free:
  1. Keyless FIRMS yearly country files (Saudi Arabia), standard-processing (SP) archive:
       https://firms.modaps.eosdis.nasa.gov/data/country/<sensor>/<year>/<sensor>_<year>_Saudi_Arabia.csv
     sensors: modis (2012-2025), viirs-snpp (2012-2025), viirs-jpss1 = NOAA-20 (2018-2025).
  2. FIRMS area API with the fleet's existing MAP_KEY (installed 2026-09-11, WQ-223;
     read from FORGE/tools/market-data/.env, never written to any output) for what the
     yearly files lack: all sensors 2026-01-01 onward, and NOAA-21 (2023-03 onward).
     SP products to 2026-08-31, NRT products from 2026-09-01 (per data_availability).

Raw files go to RAW_DIR (outside git). A manifest (URL with key redacted, HTTP status,
bytes, sha256, row count, pull time UTC) is written beside this script.

Usage: python3 -I fetch_firms.py <RAW_DIR>
"""
import csv, datetime as dt, hashlib, io, os, sys, time, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
ENV = os.path.join(REPO, "FORGE", "tools", "market-data", ".env")
AREA = "47.8,23.4,49.95,26.2"  # west,south,east,north: covers all four analysis boxes
BASE = "https://firms.modaps.eosdis.nasa.gov"


def key():
    for line in open(ENV, encoding="utf-8"):
        if line.startswith("FIRMS_MAP_KEY="):
            return line.split("=", 1)[1].strip()
    raise SystemExit("FIRMS_MAP_KEY not found")


def get(url, tries=3):
    last = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read()
        except Exception as e:  # network hiccup: retry
            last = e
            time.sleep(3 * (i + 1))
    return 0, str(last).encode()


def main(raw_dir):
    os.makedirs(raw_dir, exist_ok=True)
    k = key()
    man_path = os.path.join(HERE, "manifest.tsv")
    man = open(man_path, "w", encoding="utf-8", newline="")
    w = csv.writer(man, delimiter="\t", lineterminator="\n")
    w.writerow(["pulled_utc", "route", "product", "period", "url_redacted", "http", "bytes", "sha256", "rows", "file"])

    jobs = []
    for sensor, y0 in (("modis", 2012), ("viirs-snpp", 2012), ("viirs-jpss1", 2018)):
        for y in range(y0, 2026):
            url = f"{BASE}/data/country/{sensor}/{y}/{sensor}_{y}_Saudi_Arabia.csv"
            jobs.append(("country", sensor, str(y), url, f"country_{sensor}_{y}.csv"))

    def chunks(src, d0, d1):
        d = d0
        while d <= d1:
            n = min(5, (d1 - d).days + 1)
            url = f"{BASE}/api/area/csv/{k}/{src}/{AREA}/{n}/{d.isoformat()}"
            jobs.append(("area_api", src, f"{d.isoformat()}+{n}d", url, f"api_{src}_{d.isoformat()}.csv"))
            d += dt.timedelta(days=n)

    D = dt.date
    chunks("VIIRS_SNPP_SP", D(2026, 1, 1), D(2026, 8, 31))
    chunks("VIIRS_SNPP_NRT", D(2026, 9, 1), D(2026, 11, 2))
    chunks("VIIRS_NOAA20_SP", D(2026, 1, 1), D(2026, 8, 31))
    chunks("VIIRS_NOAA20_NRT", D(2026, 9, 1), D(2026, 12, 1))
    chunks("VIIRS_NOAA21_SP", D(2023, 3, 1), D(2026, 8, 31))
    chunks("VIIRS_NOAA21_NRT", D(2026, 9, 1), D(2026, 12, 1))
    chunks("MODIS_SP", D(2026, 1, 1), D(2026, 8, 31))
    chunks("MODIS_NRT", D(2026, 9, 1), D(2026, 12, 1))

    for route, prod, period, url, fname in jobs:
        status, body = get(url)
        pulled = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        text_ok = status == 200 and body[:9] in (b"latitude,", b"country_i")
        path = os.path.join(raw_dir, fname)
        with open(path, "wb") as f:
            f.write(body)
        rows = body.count(b"\n") - 1 if text_ok else -1
        w.writerow([pulled, route, prod, period, url.replace(k, "<MAP_KEY>"), status, len(body),
                    hashlib.sha256(body).hexdigest(), rows, fname])
        man.flush()
        if not text_ok:
            print(f"WARN {prod} {period} http={status} head={body[:80]!r}", file=sys.stderr)
        if route == "area_api":
            time.sleep(0.4)
    man.close()
    print(f"done: {len(jobs)} files -> {raw_dir}; manifest {man_path}")


if __name__ == "__main__":
    main(sys.argv[1])
