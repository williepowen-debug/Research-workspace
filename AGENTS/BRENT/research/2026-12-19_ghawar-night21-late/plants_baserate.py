"""Night-21 support checks 2 (one-off). Usage: python3 -I plants_baserate.py <NIGHT_RAW_DIR> [more raw dirs]
A heat within 1.5 km of two gas plants (centroids as FALCON holds them from OpenStreetMap, KB-FALCON-266 and -267), by pass
B history: after an elevated night, the first observed night at 3x or less; was either of the next two observed nights elevated?"""
import csv, glob, gzip, io, math, os, statistics as st, sys
H=os.path.dirname(os.path.abspath(__file__))
PL={"HAWIYAH":(24.8067,49.3573),"SHEDGUM":(25.6499,49.3906)}
p={}
for d in sys.argv[1:]:
    for f in glob.glob(d+"/api_VIIRS*.csv"):
        for r in csv.DictReader(open(f)):
            la,lo=float(r["latitude"]),float(r["longitude"])
            k=(r["acq_date"],r["acq_time"].zfill(4)[:2],r["satellite"],r["daynight"])
            p.setdefault(k,{n:{} for n in PL})
            for n,(a,o) in PL.items():
                if 111.2*math.hypot(la-a,(lo-o)*math.cos(math.radians(a)))<=1.5: p[k][n][(r["acq_time"],la,lo)]=float(r["frp"])
print("A. MW / detections within 1.5 km")
for k in sorted(p): print(*k," ".join(f"{n} {sum(v.values()):.1f}/{len(v)}" for n,v in p[k].items()))
rows=[r for r in csv.DictReader(io.TextIOWrapper(gzip.open(os.path.join(H,"..","2026-12-01_ghawar-firms-baseline","passes.tsv.gz")),"utf-8"),delimiter="\t") if r["family"]=="VIIRS" and r["daynight"]=="N"]
for box in ("UTH","GHW"):
    s={}
    for r in rows: d=r["pass_utc"][:10]; s[d]=max(s.get(d,0.),float(r[box+"_frp"]))
    ks=sorted(x for x in s if x<"2026-11-28"); q={}
    for i,d in enumerate(ks[60:],60):
        b=st.median(s[x] for x in ks[i-60:i]); q[d]=(s[d]/b if b else 99,s[d])
    ks=ks[60:]; el=lambda d:q[d][0]>=10 and q[d][1]>=100
    n=n1=n2=0; hits=[]
    for i in range(1,len(ks)-2):
        if el(ks[i-1]) and q[ks[i]][0]<=3:
            n+=1; a,b=el(ks[i+1]),el(ks[i+2]); n1+=a; n2+=a or b
            if a or b: hits.append(ks[i])
    print(f"B. {box}: elevated night followed by a night at 3x or less: {n}; next night elevated again {n1}; either of next two {n2}; {hits}")
