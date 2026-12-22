import json,sys;sys.path.insert(0,"/home/willi/Research-workspace/FORGE/tools/market-data");import fetch
R=json.load(open("/home/willi/Research-workspace/AGENTS/BOND/analysis/2026-12-22_refi-thread/ccc_fund_2026-10-31.json"));T=sum(r["par"] for r in R)
for lab,ys in(("2027",("2027",)),("2028",("2028",)),("2027-28",("2027","2028")),("2029",("2029",)),("all",None)):
    q=[r for r in R if ys is None or r["mat"][:4] in ys];p=sum(r["par"] for r in q)
    s=lambda f:100*sum(r["par"] for r in q if f(r["px"]))/p
    print(lab,"n",len(q),f"par share {100*p/T:.1f}% | price>=95 {s(lambda x:x>=95):.0f}% | 80-95 {s(lambda x:80<=x<95):.0f}% | 60-80 {s(lambda x:60<=x<80):.0f}% | <60 {s(lambda x:x<60):.0f}% | counts",[sum(f(r['px']) for r in q) for f in(lambda x:x>=95,lambda x:80<=x<95,lambda x:60<=x<80,lambda x:x<60)],"coupon %.2f"%(sum(r['par']*r['cpn'] for r in q)/p))
for s in("BAMLH0A3HYCEY","BAMLH0A3HYC"):
    r=[(x["date"],x["value"]) for x in fetch.fred_fetch(s,limit=400) if x["value"]not in(".","")]
    for d in("2026-04-30","2026-07-31","2026-10-30","2026-12-21"): print(s,next(t for t in r if t[0]<=d))
