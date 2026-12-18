"""Night-20 support checks: nearest night detections to Ghawar on 12/17; how often a night has no VIIRS night pass
in the fetch area. Usage: python3 -I checks.py <WIDE_RAW_DIR>"""
import csv,glob,gzip,io,sys,os,math,datetime as dt
A=(23.4,26.2,47.8,49.95)
for p in sorted(glob.glob(sys.argv[1]+"/wide_*.csv")):
    g={}
    for r in csv.DictReader(open(p)):
        if r["daynight"]=="N" and r["acq_date"]=="2026-12-17":
            la,lo=float(r["latitude"]),float(r["longitude"])
            g.setdefault(r["acq_time"].zfill(4),[]).append((round(111*math.hypot(la-25.2,(lo-49.28)*math.cos(math.radians(25.2)))),la,lo,float(r["frp"]),A[0]<=la<=A[1] and A[2]<=lo<=A[3]))
    for t,v in sorted(g.items()):
        if min(v)[0]<700: print(os.path.basename(p),t,"nearest km/lat/lon/FRP",[x[:4] for x in sorted(v)[:4]],"| inside fetch area:",sum(x[4] for x in v))
H=os.path.dirname(os.path.abspath(__file__))
d={r["pass_utc"][:10] for r in csv.DictReader(io.TextIOWrapper(gzip.open(os.path.join(H,"..","2026-12-01_ghawar-firms-baseline","passes.tsv.gz")),"utf-8"),delimiter="\t") if r["family"]=="VIIRS" and r["daynight"]=="N"}
for a,b in (("2024-01-01","2026-11-27"),("2025-12-01","2026-02-28"),("2024-12-01","2025-02-28")):
    x,e=dt.date.fromisoformat(a),dt.date.fromisoformat(b); n=(e-x).days+1
    miss=[str(x+dt.timedelta(i)) for i in range(n) if str(x+dt.timedelta(i)) not in d]
    print(f"{a}..{b}: {n} nights, {len(miss)} with no VIIRS night detection anywhere in the fetch area; last: {miss[-6:]}")
