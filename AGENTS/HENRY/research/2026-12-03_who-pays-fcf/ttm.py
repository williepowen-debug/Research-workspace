import sys, json, urllib.request, datetime
sys.path.insert(0, "/home/willi/Research-workspace/scripts")
from sec_contact import sec_ua
H={"User-Agent": sec_ua("Research HENRY {}"), "Accept":"application/json"}
CIK={"AMZN":"0001018724","MSFT":"0000789019","GOOGL":"0001652044","META":"0001326801","ORCL":"0001341439"}
OCF=["NetCashProvidedByUsedInOperatingActivities"]
CAPEX=["PaymentsToAcquirePropertyPlantAndEquipment","PaymentsToAcquireProductiveAssets"]
CAPEX_BY={"AMZN":["PaymentsToAcquireProductiveAssets"]}  # AMZN files purchases of P&E under this tag; the generic tag stops in 2017
def facts(cik):
    r=urllib.request.Request(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json",headers=H)
    return json.load(urllib.request.urlopen(r,timeout=60))
def d(s): return datetime.date.fromisoformat(s)
def series(f,names):
    for n in names:
        try: u=f["facts"]["us-gaap"][n]["units"]["USD"]
        except KeyError: continue
        rows=[x for x in u if x.get("form") in ("10-K","10-Q") and "start" in x]
        if rows: return n,rows
    return None,[]
def ttm(rows):
    # latest end date; build TTM from durations
    byspan={}
    for x in rows:
        byspan[(x["start"],x["end"])]=x  # later filings overwrite
    ends=sorted({e for _,e in byspan}, key=d)
    last=ends[-1]
    # direct 12-month span ending at last?
    for (s,e),x in byspan.items():
        if e==last and 350<= (d(e)-d(s)).days <=380: return x["val"], s, e, "annual", x["accn"]
    ytd=max([(s,e) for (s,e) in byspan if e==last], key=lambda k:(d(k[1])-d(k[0])).days)
    ylen=(d(ytd[1])-d(ytd[0])).days
    # prior FY: 12-mo span ending at ytd start - 1 day approx
    fy=[(s,e) for (s,e) in byspan if 350<=(d(e)-d(s)).days<=380 and abs((d(ytd[0])-d(e)).days)<=3]
    py=[(s,e) for (s,e) in byspan if abs((d(e)-d(s)).days-ylen)<=7 and 360<=(d(ytd[1])-d(e)).days<=370]
    if not fy or not py: return None, ytd[0], last, "incomplete", ""
    v=byspan[fy[0]]["val"]+byspan[ytd]["val"]-byspan[py[0]]["val"]
    return v, fy[0][0], last, f"FY{fy[0][1]}+YTD{ytd}-PY{py[0]}", byspan[ytd]["accn"]
tot=0
for t,c in CIK.items():
    f=facts(c)
    on,orows=series(f,OCF); cn,crows=series(f,CAPEX_BY.get(t,CAPEX))
    o=ttm(orows); k=ttm(crows)
    fcf=(o[0]-k[0]) if o[0] is not None and k[0] is not None else None
    if fcf is not None: tot+=fcf
    print(t, "end",o[2], "OCF %.1fB"%(o[0]/1e9) if o[0] else o, "| capex(%s) %.1fB"%(cn,k[0]/1e9) if k[0] else k, "| FCF %.1fB"%(fcf/1e9) if fcf is not None else "", "| accn",o[4], "|",o[3])
print("TOTAL FCF TTM %.1fB"%(tot/1e9))
