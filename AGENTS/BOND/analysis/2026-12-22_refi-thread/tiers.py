import sys;sys.path.insert(0,"/home/willi/Research-workspace/FORGE/tools/market-data");import fetch
for s,n in(("BAMLH0A1HYBBEY","BB yld"),("BAMLH0A2HYBEY","B yld"),("BAMLH0A3HYCEY","CCC yld"),("BAMLH0A0HYM2EY","HY yld"),("BAMLC0A0CMEY","IG yld"),("BAMLC0A4CBBBEY","BBB yld"),("DRTSCILM","SLOOS C&I large"),("DRTSCIS","SLOOS small"),("A091RC1Q027SBEA","Fed interest pmts SAAR"),("BOGZ1FL104122005Q","x"),("NCBCMDPMVCE","x2")):
    try:
        r=[(x["date"],x["value"]) for x in fetch.fred_fetch(s,limit=300) if x["value"] not in(".","")]
        v=[float(b) for _,b in r]; print(n,r[0],"prev",r[1],"| max in window",max(r,key=lambda t:float(t[1])),"| on/before 9/25",next((t for t in r if t[0]<="2026-09-25"),None),"yr ago",next((t for t in r if t[0]<="2025-12-22"),None))
    except Exception as e: print(n,"GAP",type(e).__name__)
