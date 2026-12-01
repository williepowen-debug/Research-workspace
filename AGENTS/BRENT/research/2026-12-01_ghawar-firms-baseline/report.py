#!/usr/bin/env python3
"""Tables for the Ghawar FIRMS baseline note (BRENT one-off; not a grader).

Input: passes.tsv from analyze.py. Output: report.txt (all tables) and passes.tsv.gz beside
this script. Every figure in NOTE.md comes from report.txt.

Definitions used below
- NIGHT VIIRS = SNPP, NOAA-20 (J1) and NOAA-21 (J2) night passes. Same instrument design and
  375 m algorithm; MODIS (1 km) is reported separately and never mixed with VIIRS.
- NIGHTLY value for a box = the LARGEST single-pass FRP sum (MW) among that night's VIIRS night
  passes (a "night" = the UTC date of the pass; the night passes here fall 20:00-00:30 UTC).
  Taking the max of passes, never the sum, keeps the number comparable when 1, 2 or 3 VIIRS
  satellites were flying (1 before 2018-04, 2 to 2023-02, 3 after).
- BASELINE for a night = median nightly value over the previous 60 observed nights.
- ELEVATED night = nightly value >= 100 MW AND >= 10 x baseline.
- EPISODE = a run of elevated nights; it ends at the first of two consecutive OBSERVED nights
  that are not elevated (a night with no VIIRS pass in the area neither extends nor ends it).
- RETURN = first observed night after onset with nightly value <= 3 x baseline at onset.

Usage: python3 -I report.py <passes.tsv>
"""
import csv, datetime as dt, gzip, os, shutil, statistics as st, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []


def p(*a):
    OUT.append(" ".join(str(x) for x in a))


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def nightly(rows, box, family="VIIRS", dn="N"):
    d = defaultdict(float)
    seen = set()
    for r in rows:
        if r["family"] != family or r["daynight"] != dn:
            continue
        day = r["pass_utc"][:10]
        seen.add(day)
        d[day] = max(d[day], float(r[f"{box}_frp"]))
    return {k: d[k] for k in sorted(seen)}


def episodes(series):
    days = list(series)
    vals = [series[k] for k in days]
    eps, i = [], 60
    while i < len(days):
        base = st.median(vals[i - 60:i])
        v = vals[i]
        if v >= 100 and v >= 10 * max(base, 0.1):
            start, peak, peakday, last_el, misses, j = days[i], v, days[i], days[i], 0, i + 1
            n_el = 1
            while j < len(days):
                vj = vals[j]
                if vj >= 100 and vj >= 10 * max(base, 0.1):
                    last_el, misses, n_el = days[j], 0, n_el + 1
                    if vj > peak:
                        peak, peakday = vj, days[j]
                else:
                    misses += 1
                    if misses == 2:
                        break
                j += 1
            ret = next((days[k] for k in range(i + 1, len(days)) if vals[k] <= 3 * max(base, 0.1)), None)
            d0 = dt.date.fromisoformat(start)
            span = (dt.date.fromisoformat(last_el) - d0).days + 1
            rdays = (dt.date.fromisoformat(ret) - d0).days if ret else None
            eps.append(dict(start=start, last=last_el, span_days=span, elevated_nights=n_el, peak=peak,
                            peakday=peakday, base=round(base, 1), ret=ret, ret_days=rdays))
            # resume after the episode's last elevated night
            i = days.index(last_el) + 1
        else:
            i += 1
    return eps


def main(path):
    rows = load(path)
    with open(path, "rb") as fi, open(os.path.join(HERE, "passes.tsv.gz"), "wb") as raw_fo, \
            gzip.GzipFile(fileobj=raw_fo, mode="wb", mtime=0) as fo:
        shutil.copyfileobj(fi, fo)

    p("=== 0. Coverage: VIIRS and MODIS night passes per platform, first and last")
    cov = defaultdict(list)
    for r in rows:
        if r["daynight"] == "N":
            cov[r["platform"]].append(r["pass_utc"])
    for k, v in sorted(cov.items()):
        p(f"{k:5s} n={len(v):5d} {min(v)} .. {max(v)}")

    p("\n=== 1. The 11/29 episode: every pass 2026-11-22 .. 2026-12-01 (MW, sum per pass)")
    p("pass_utc          plat  D/N   UTH     GHW     ABQ     KHU")
    for r in rows:
        if r["pass_utc"] >= "2026-11-22":
            p(f"{r['pass_utc']}  {r['platform']:5s} {r['daynight']}  {float(r['UTH_frp']):7.1f} {float(r['GHW_frp']):7.1f} "
              f"{float(r['ABQ_frp']):7.1f} {float(r['KHU_frp']):7.1f}")

    for box in ("UTH", "GHW"):
        s = nightly(rows, box)
        vals = list(s.values())
        p(f"\n=== 2.{box} Nightly VIIRS max-pass FRP, {box}: distribution by year")
        p("year  nights  median   p90     p99     max   (date of max)")
        byy = defaultdict(list)
        for k, v in s.items():
            byy[k[:4]].append((v, k))
        for y in sorted(byy):
            xs = sorted(v for v, _ in byy[y])
            mx = max(byy[y])
            q = lambda f: xs[min(len(xs) - 1, int(f * len(xs)))]
            p(f"{y}  {len(xs):5d}  {st.median(xs):6.1f} {q(.9):7.1f} {q(.99):7.1f} {mx[0]:7.1f}  ({mx[1]})")
        ev = s.get("2026-11-28")
        p(f"event night 2026-11-28 (pass 23:13Z = 02:13 Saudi time 11/29): {ev}")
        for thr in (592.9, 400, 300, 200, 100):
            hits = [(k, v) for k, v in s.items() if v >= thr and k < "2026-11-28"]
            p(f"nights before 11/28/2026 with {box} >= {thr} MW: {len(hits)} of {len([k for k in s if k < '2026-11-28'])}"
              + (f"  dates: {', '.join(f'{k} ({v:.0f})' for k, v in hits[:40])}" if hits else ""))
        top = sorted(((v, k) for k, v in s.items()), reverse=True)[:5]
        p(f"{box} five highest nights since 2012: " + ", ".join(f"{k} ({v:.1f})" for v, k in top))
        eps = episodes(s)
        prior = [e for e in eps if e["start"] < "2026-11-28"]
        p(f"\n=== 3.{box} Episodes (elevated = >=100 MW and >=10x 60-night median)")
        p(f"episodes before 2026-11-28: {len(prior)}; span 1 night: {sum(e['span_days']==1 for e in prior)}; "
          f"span 2: {sum(e['span_days']==2 for e in prior)}; span >=3: {sum(e['span_days']>=3 for e in prior)} "
          f"({', '.join(e['start'] for e in prior if e['span_days']>=3)})")
        p("start       last        span  el.nights  peak    peak_day    baseline  return_day  days_to_return")
        for e in eps:
            p(f"{e['start']}  {e['last']}  {e['span_days']:4d}  {e['elevated_nights']:4d}      {e['peak']:7.1f} {e['peakday']}  "
              f"{e['base']:6.1f}    {e['ret']}  {e['ret_days']}")

    p("\n=== 3b. Day passes (VIIRS), UTH and GHW: days before 2026-11-29 with day-pass sum >= 300 MW")
    for box in ("UTH", "GHW"):
        s = nightly(rows, box, "VIIRS", "D")
        hits = [(k, v) for k, v in s.items() if v >= 300 and k < "2026-11-29"]
        p(f"{box}: {len(hits)} of {len([k for k in s if k < '2026-11-29'])} VIIRS days; median {st.median(list(s.values())):.1f}; "
          f"2026-11-29 {s.get('2026-11-29')}, 2026-11-30 {s.get('2026-11-30')}; " + ", ".join(f"{k} ({v:.0f})" for k, v in hits[:40]))

    p("\n=== 4. MODIS night, UTH and GHW: nights with pass sum >= 500 MW before 11/28/2026 (MODIS is never mixed with VIIRS)")
    for box in ("UTH", "GHW"):
        s = nightly(rows, box, "MODIS")
        hits = [(k, v) for k, v in s.items() if v >= 500 and k < "2026-11-28"]
        p(f"{box}: {len(hits)} of {len([k for k in s if k < '2026-11-28'])} MODIS nights; " + ", ".join(f"{k} ({v:.0f})" for k, v in hits[:40]))
        p(f"{box}: MODIS nightly median all years {st.median(list(s.values())):.1f}; 2026-11-29 night {s.get('2026-11-29')}")

    p("\n=== 5. Calibration, Abqaiq and Khurais 2019-09-14 (attack ~00:30Z 9/14): every pass 2019-09-07 .. 2019-10-06")
    p("pass_utc          plat  D/N   UTH     GHW     ABQ     KHU")
    for r in rows:
        if "2019-09-07" <= r["pass_utc"] < "2019-10-07":
            p(f"{r['pass_utc']}  {r['platform']:5s} {r['daynight']}  {float(r['UTH_frp']):7.1f} {float(r['GHW_frp']):7.1f} "
              f"{float(r['ABQ_frp']):7.1f} {float(r['KHU_frp']):7.1f}")
    for box in ("ABQ", "KHU", "GHW"):
        s = nightly(rows, box)
        pre = [v for k, v in s.items() if "2019-07-15" <= k < "2019-09-14"]
        p(f"{box} VIIRS nightly median 2019-07-15..09-13: {st.median(pre):.1f} MW (n={len(pre)})")

    p("\n=== 5b. 2019 calibration windows: nightly VIIRS max per box, min..max (MW)")
    for box in ("ABQ", "KHU", "GHW", "UTH"):
        s = nightly(rows, box)
        for a, b in (("2019-09-14", "2019-09-18"), ("2019-09-19", "2019-09-22"), ("2019-09-23", "2019-09-26")):
            xs = [(v, k) for k, v in s.items() if a <= k <= b]
            p(f"{box} {a}..{b}: {min(xs)[0]:.1f} .. {max(xs)[0]:.1f} (max on {max(xs)[1]})")

    p("\n=== 6. Other 2026 Ghawar-area episodes named in the fleet record: passes on those dates")
    for d0, d1 in (("2026-09-29", "2026-10-03"), ("2026-10-08", "2026-10-13")):
        for r in rows:
            if d0 <= r["pass_utc"] < d1:
                p(f"{r['pass_utc']}  {r['platform']:5s} {r['daynight']}  UTH {float(r['UTH_frp']):7.1f} GHW {float(r['GHW_frp']):7.1f} "
                  f"ABQ {float(r['ABQ_frp']):7.1f} KHU {float(r['KHU_frp']):7.1f}")
        p("")

    p("\n=== 7. Small flares at Abqaiq and Khurais: runs of >=5 consecutive VIIRS night passes with ABQ = 0 AND KHU = 0")
    p("(a run counts only passes where GHW > 0, so the area was seen; 2023-03-01 onward, when three VIIRS satellites fly)")
    vn = [r for r in rows if r["family"] == "VIIRS" and r["daynight"] == "N" and r["pass_utc"] >= "2023-03-01"
          and float(r["GHW_frp"]) > 0]
    runs, cur = [], []
    for r in vn:
        if float(r["ABQ_frp"]) == 0 and float(r["KHU_frp"]) == 0:
            cur.append(r["pass_utc"])
        else:
            if len(cur) >= 5:
                runs.append(cur)
            cur = []
    if len(cur) >= 5:
        runs.append(cur)
    p(f"VIIRS night passes seen: {len(vn)}; passes with ABQ>0: {sum(1 for r in vn if float(r['ABQ_frp'])>0)}; "
      f"with KHU>0: {sum(1 for r in vn if float(r['KHU_frp'])>0)}")
    p(f"runs >= 5: {len(runs)}  " + "; ".join(f"{c[0]}..{c[-1]} ({len(c)} passes)" for c in runs[-15:]))

    open(os.path.join(HERE, "report.txt"), "w", encoding="utf-8").write("\n".join(OUT) + "\n")
    print("\n".join(OUT))


if __name__ == "__main__":
    main(sys.argv[1])
