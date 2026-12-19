"""Night-21 support checks (one-off, not a grader). Usage: python3 -I geometry_hawiyah.py <NIGHT_RAW_DIR> <WIDE_RAW_DIR>
1 scan (pixel width, km; rises with viewing angle) of each VIIRS night pass over the Ghawar box, 12/01 on
2 0.1-degree latitude bands of the Ghawar box, by night pass from 12/14, plus the 12/17-12/19 day passes
3 control: night heat 50-52.5E 24-28N (Gulf, Qatar, Bahrain side), same passes, from the wide pull"""
import csv, glob, sys, collections, statistics as st
P={"N20":"J1","N21":"J2"}; B=(23.50,26.10,48.90,49.55)
g=collections.defaultdict(dict)
for p in glob.glob(sys.argv[1]+"/api_VIIRS*.csv"):
    for r in csv.DictReader(open(p)):
        if r.get("satellite") not in P: continue
        la,lo=float(r["latitude"]),float(r["longitude"])
        if B[0]<=la<=B[1] and B[2]<=lo<=B[3]:
            h=int(r["acq_time"])//100
            g[(r["acq_date"],h,P[r["satellite"]],r["daynight"])][(r["acq_time"],la,lo)]=(la,lo,float(r["frp"]),float(r["scan"]),r["confidence"])
print("1. night passes: px, MW, median scan")
for k in sorted(g):
    v=list(g[k].values())
    if k[3]=="N": print(k[0],f"{k[1]:02d}Z",k[2],len(v),"px %.1f MW scan %.2f max px %.1f MW"%(sum(x[2] for x in v),st.median(x[3] for x in v),max(x[2] for x in v)))
print("2. MW by latitude band (band start: MW/px)")
for k in sorted(g):
    if k[0]>=("2026-12-14" if k[3]=="N" else "2026-12-17"):
        b=collections.defaultdict(lambda:[0,0])
        for x in g[k].values(): q=int(x[0]*10)/10; b[q][0]+=x[2]; b[q][1]+=1
        print(k, " ".join(f"{q}:{b[q][0]:.0f}/{b[q][1]}" for q in sorted(b)))
print("3. control box 24-28N 50-52.5E, night")
c=collections.defaultdict(list)
for p in glob.glob(sys.argv[2]+"/wide_*.csv"):
    for r in csv.DictReader(open(p)):
        la,lo=float(r["latitude"]),float(r["longitude"])
        if r["daynight"]=="N" and 24<=la<=28 and 50<=lo<=52.5: c[(r["acq_date"],int(r["acq_time"])//100,P.get(r["satellite"]))].append(float(r["frp"]))
for k in sorted(c,key=str): print(k,len(c[k]),"px %.1f MW"%sum(c[k]))
