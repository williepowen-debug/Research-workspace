#!/usr/bin/env python3
"""Baseline the 11/29 Ghawar flaring against the FIRMS archive (BRENT one-off; not a grader).

Reads the raw files fetched by fetch_firms.py (RAW_DIR, outside git), keeps detections in four
boxes, groups detections into satellite passes, and writes small tables beside this script.

Boxes (lat_min, lat_max, lon_min, lon_max). UTH is the box used in the 11/29 note; the others are
drawn here from published coordinates and the field outline [INFERRED, no facility register]:
  UTH  Uthmaniyah box (11/29 note)          24.95-25.45N 49.05-49.50E
  GHW  Ghawar field, Haradh to Fazran        23.50-26.10N 48.90-49.55E  (contains UTH)
  ABQ  Abqaiq processing plant area           25.80-26.05N 49.55-49.85E
  KHU  Khurais field / processing area        24.90-25.40N 47.95-48.45E

A "pass" = detections from one platform less than 20 minutes apart anywhere in the fetch area
(47.8-49.95E, 23.4-26.2N). A pass with detections in the area but none in a box scores 0 for
that box. A pass with no detections anywhere in the area is invisible (cloud, no overpass, or
nothing burning): unknown, not zero.

Usage: python3 -I analyze.py <RAW_DIR>
"""
import csv, datetime as dt, glob, os, statistics as st, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
BOXES = {
    "UTH": (24.95, 25.45, 49.05, 49.50),
    "GHW": (23.50, 26.10, 48.90, 49.55),
    "ABQ": (25.80, 26.05, 49.55, 49.85),
    "KHU": (24.90, 25.40, 47.95, 48.45),
}
AREA = (23.4, 26.2, 47.8, 49.95)
PLAT = {"N": "SNPP", "N20": "J1", "N21": "J2", "1": "J1", "Terra": "TERRA", "Aqua": "AQUA",
        "T": "TERRA", "A": "AQUA"}
UNKNOWN_SAT = {}
FAMILY = {"SNPP": "VIIRS", "J1": "VIIRS", "J2": "VIIRS", "TERRA": "MODIS", "AQUA": "MODIS"}


def inbox(lat, lon, b):
    return b[0] <= lat <= b[1] and b[2] <= lon <= b[3]


def load(raw):
    dets, seen = [], set()
    for path in sorted(glob.glob(os.path.join(raw, "*.csv"))):
        with open(path, newline="", encoding="utf-8", errors="replace") as f:
            head = f.read(9)
            if head != "latitude,":
                continue
            f.seek(0)
            for r in csv.DictReader(f):
                try:
                    lat, lon, frp = float(r["latitude"]), float(r["longitude"]), float(r["frp"] or 0)
                except (ValueError, KeyError):
                    continue
                if not inbox(lat, lon, AREA):
                    continue
                plat = PLAT.get(r["satellite"].strip())
                if plat is None:
                    UNKNOWN_SAT[r["satellite"]] = UNKNOWN_SAT.get(r["satellite"], 0) + 1
                    continue
                t = r["acq_time"].strip().zfill(4)
                when = dt.datetime.strptime(r["acq_date"] + t, "%Y-%m-%d%H%M")
                key = (plat, when, round(lat, 4), round(lon, 4))
                if key in seen:  # guard against overlapping chunks
                    continue
                seen.add(key)
                dets.append((plat, when, lat, lon, frp, r.get("daynight", "").strip(),
                             os.path.basename(path)))
    return dets


def passes(dets):
    by = defaultdict(list)
    for d in dets:
        by[d[0]].append(d)
    out = []
    for plat, ds in by.items():
        ds.sort(key=lambda d: d[1])
        cur = [ds[0]]
        for d in ds[1:]:
            if (d[1] - cur[-1][1]) > dt.timedelta(minutes=20):
                out.append((plat, cur))
                cur = [d]
            else:
                cur.append(d)
        out.append((plat, cur))
    rows = []
    for plat, ds in out:
        t0 = ds[0][1]
        dn = max(set(x[5] for x in ds), key=[x[5] for x in ds].count)
        row = {"platform": plat, "family": FAMILY[plat], "pass_utc": t0.strftime("%Y-%m-%d %H:%M"),
               "daynight": dn, "area_px": len(ds), "src": ds[0][6]}
        for b, box in BOXES.items():
            sel = [x for x in ds if inbox(x[2], x[3], box)]
            row[b + "_frp"] = round(sum(x[4] for x in sel), 1)
            row[b + "_px"] = len(sel)
        rows.append(row)
    rows.sort(key=lambda r: (r["pass_utc"], r["platform"]))
    return rows


def write(name, rows, cols):
    p = name if os.path.isabs(name) else os.path.join(HERE, name)
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    return p


def main(raw):
    dets = load(raw)
    rows = passes(dets)
    cols = ["pass_utc", "platform", "family", "daynight", "area_px"] + \
           [f"{b}_{k}" for b in BOXES for k in ("frp", "px")] + ["src"]
    # passes.tsv is regenerable from the manifest's files; it is written next to the raw data
    # (outside git) and gzipped into this folder by report.py.
    write(os.path.join(raw, "..", "passes.tsv"), rows, cols)
    print(f"detections in area: {len(dets)}; passes: {len(rows)}; unknown satellite codes skipped: {UNKNOWN_SAT}")
    first = defaultdict(lambda: "9999"); last = defaultdict(str); n = defaultdict(int)
    for r in rows:
        k = (r["platform"], r["daynight"])
        first[k] = min(first[k], r["pass_utc"]); last[k] = max(last[k], r["pass_utc"]); n[k] += 1
    for k in sorted(n):
        print(f"  {k[0]:5s} {k[1]}  passes {n[k]:5d}  {first[k]} .. {last[k]}")


if __name__ == "__main__":
    main(sys.argv[1])
