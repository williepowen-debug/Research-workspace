import re,statistics as S,datetime as D,collections as C
files={"2024":"november-4-2024","2025":"november-3-2025","2026":"november-2-2026"}
ships="Magic Wonder Dream Fantasy Wish Treasure Destiny Adventure".split()
tok=re.compile(r"(?P<sec>Special (?:Offers|Rates) for (?:the )?(?:U\.S\. Military Personnel|Florida Residents|Canadian Residents|Southern California Residents)[^.(]{0,3})|(?P<ship>Disney (?:%s)) (?=\d+-Night)|(?P<n>\d+)-Night (?P<it>[A-Z][^$@]{3,80}?) (?:Cruise )?from (?P<port>[A-Z][a-z]+(?: [A-Z][a-z]+)?)|(?P<dt>(?:Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day (?P<mo>[A-Z][a-z]+) (?P<d>\d+), (?P<y>\d{4}))[^(]{0,6}\((?P<cat>\w+) @ (?:CAD )?\$(?P<p>[\d,.]+)\)"%"|".join(ships))
out={}
for yr,f in files.items():
    t=open(f+".txt").read(); t=t[t.find("The special offers listed below"):]
    sec=ship=None;n=port=it=None; rows=[]
    for m in tok.finditer(t):
        if m["sec"]: sec=re.sub(r".*for (?:the )?","",m["sec"]).strip()
        elif m["ship"]: ship=m["ship"][7:]
        elif m["n"]: n=int(m["n"]);port=m["port"];it=m["it"]
        elif m["dt"]:
            rows.append((sec,ship,D.datetime.strptime(f'{m["mo"]} {m["d"]} {m["y"]}',"%B %d %Y").date(),n,port,m["cat"],float(m["p"].replace(",",""))))
    out[yr]=rows
    print("==",yr,"rows",len(rows),C.Counter(r[0] for r in rows),"max date",max(r[2] for r in rows),"ports",C.Counter(r[4] for r in rows).most_common(8))
for yr,rows in out.items():
    b=int(yr)+1; w=[r for r in rows if D.date(b,1,1)<=r[2]<=D.date(b,5,31)]
    u={(r[1],r[2]) for r in w}; fl={(r[1],r[2]) for r in w if r[4] in("Fort Lauderdale","Port Canaveral","Fort","Port")}
    print(yr,"Jan-May unique sailings",len(u),"Florida",len(fl),dict(C.Counter(x[0] for x in fl)), "after May 31:",len({(r[1],r[2]) for r in rows if r[2]>D.date(b,5,31)}))
    for s in ("Florida Residents","U.S. Military Personnel"):
        q=[r for r in w if r[0]==s and r[4] in("Fort Lauderdale","Port Canaveral")]
        print("  ",s,"n",len(q),"median $/pp/night",S.median([r[6] for r in q]) if q else None,{k:(len([r for r in q if r[1]==k]),S.median([r[6] for r in q if r[1]==k])) for k in ships if any(r[1]==k for r in q)})
        print("      inside(10/11) median",{k:(len(z),S.median(z)) for k in ships for z in [[r[6] for r in q if r[1]==k and r[5][:2] in("10","11")]] if z})
print("\n#### RATES Jan-May window, Florida departures")
def sel(yr,s,lo=(1,1),hi=(5,31)):
    b=int(yr)+1
    return [r for r in out[yr] if r[0] and r[0].startswith(s) and r[4] in("Fort Lauderdale","Port Canaveral") and D.date(b,*lo)<=r[2]<=D.date(b,*hi)]
for s in ("Florida","U.S."):
    for yr in out:
        q=sel(yr,s); print(s,yr,"n",len(q),"median",S.median([r[6] for r in q]),"mean",round(S.mean([r[6] for r in q]),1),{k:(len(z),round(S.median(z),0)) for k in ships for z in [[r[6] for r in q if r[1]==k]] if z})
    for k in "Dream Fantasy Wish Treasure".split():
        for band,nm in ((("10","11"),"inside"),(("4","5","6","7","8","9"),"outside/verandah")):
            z={yr:[r[6] for r in sel(yr,s) if r[1]==k and r[5].rstrip("ABCDEFGH") in band] for yr in out}
            print("   ",s,k,nm,{y:(len(v),round(S.median(v))) for y,v in z.items() if v})
same="Dream Fantasy Wish Treasure".split()
for yr in out:
    b=int(yr)+1; fl={(r[1],r[2]) for r in out[yr] if r[4] in("Fort Lauderdale","Port Canaveral") and D.date(b,1,1)<=r[2]<=D.date(b,5,31)}
    print(yr,"same four ships",len([x for x in fl if x[0] in same]),"by month",sorted(C.Counter(x[1].month for x in fl if x[0] in same).items()))
print("#### Nov-Dec near-dated")
for yr in out:
    b=int(yr); w=[r for r in out[yr] if r[2]<=D.date(b,12,31)]
    fl={(r[1],r[2]) for r in w if r[4] in("Fort Lauderdale","Port Canaveral")}
    print(yr,len(fl),C.Counter(x[0] for x in fl),"same4",len([x for x in fl if x[0] in same]))
    for s in("Florida","U.S."): 
        q=[r[6] for r in w if r[0].startswith(s) and r[1] in same and r[4] in("Fort Lauderdale","Port Canaveral")]; print("  ",s,len(q),S.median(q) if q else None)
