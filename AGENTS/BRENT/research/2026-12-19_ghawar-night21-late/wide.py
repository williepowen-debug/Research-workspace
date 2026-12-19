#!/usr/bin/env python3
"""Did the satellites fly? FIRMS lists detections only, so an empty Ghawar box is ambiguous. Pull a wide box
(30-62E, 12-42N) for 3 days from START and list VIIRS night passes by time, longitude span and detections near Ghawar.
Usage: python3 -I wide.py <RAW_DIR> <START YYYY-MM-DD>"""
import sys, os, csv, io, collections
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H,"..","2026-12-01_ghawar-firms-baseline"))
import fetch_firms as f
k=f.key(); raw,start=sys.argv[1:3]
for p in ("VIIRS_NOAA20_NRT","VIIRS_NOAA21_NRT"):
    s,b=f.get(f"{f.BASE}/api/area/csv/{k}/{p}/30,12,62,42/3/{start}")
    open(os.path.join(raw,f"wide_{p}.csv"),"wb").write(b); print(p,"http",s,"bytes",len(b))
    if s!=200: continue
    g=collections.defaultdict(list)
    for r in csv.DictReader(io.StringIO(b.decode())):
        if r["daynight"]=="N": g[(r["acq_date"],r["acq_time"].zfill(4))].append((float(r["latitude"]),float(r["longitude"]),float(r["frp"])))
    for t in sorted(g):
        v=g[t]; near=[x for x in v if abs(x[0]-25.2)<=3 and abs(x[1]-49.3)<=3]
        if "1900"<=t[1]<="2359": print(t,"n",len(v),"lat %.1f-%.1f lon %.1f-%.1f"%(min(x[0] for x in v),max(x[0] for x in v),min(x[1] for x in v),max(x[1] for x in v)),"| within 3deg of Ghawar:",len(near),"FRP %.1f"%sum(x[2] for x in near))
