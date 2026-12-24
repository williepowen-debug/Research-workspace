import sys, io, json, socket, importlib.util, contextlib, datetime as dt
sys.dont_write_bytecode=True
def _no(*a,**k): raise RuntimeError("NETWORK BLOCKED")
socket.socket.connect=_no; socket.create_connection=_no; socket.getaddrinfo=_no
import pandas as pd
R="/home/willi/Research-workspace/AGENTS/REGINALD/scripts/settled_bars.py"
def load(p,n):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
new=load(R,"new"); old=load("old_settled_bars.py","old")
HOL={dt.date(2026,11,26),dt.date(2026,12,25),dt.date(2027,1,1),dt.date(2027,1,18)}
def sess(start,end):
    out=[];d=start
    while d<end:
        if d.weekday()<5 and d not in HOL: out.append(d)
        d+=dt.timedelta(1)
    return out
def P(d): return round(60+(d.toordinal()%17)*0.13,2)
def run(m,argv,now,ydrop=(),ndrop=(),yset=None,nset=None,ykeep=None,yraise=0,nraise=0,tz="America/New_York",nraw=None):
    yset=yset or {}; nset=nset or {}
    class C(dt.datetime):
        @classmethod
        def now(cls,t=None): return cls(*now,tzinfo=t)
    m.datetime=C; today=dt.date(*now[:3])
    def y(t,start):
        if yraise: raise ValueError("yahoo down")
        d={x:P(x) for x in sess(dt.date.fromisoformat(start),today) if x not in ydrop}; d.update(yset)
        ks=sorted(d); ks=ks[-ykeep:] if ykeep else ks
        return pd.Series([d[k] for k in ks],index=pd.DatetimeIndex([pd.Timestamp(k) for k in ks],tz=tz),dtype=float)
    def op(req,timeout=0):   # exercises the REAL nasdaq_closes parser
        if nraise: raise OSError("nasdaq down")
        u=req.full_url; start=dt.date.fromisoformat(u.split("fromdate=")[1][:10]); lim=int(u.split("limit=")[1])
        d={x:P(x) for x in sess(start,today) if x not in ndrop}; d.update(nset)
        rows=[{"date":k.strftime("%m/%d/%Y"),"close":(v if isinstance(v,str) else f"${v:.2f}")} for k,v in sorted(d.items(),reverse=True)][:lim]
        if nraw is not None: rows=nraw
        return io.StringIO(json.dumps({"data":{"tradesTable":{"rows":rows}}}))
    m.yf_closes=y; m.urllib.request.urlopen=op
    sys.argv=["settled_bars.py"]+argv; b=io.StringIO()
    with contextlib.redirect_stdout(b):
        try: rc=m.main()
        except Exception as e: rc=f"RAISED {type(e).__name__}: {e}"
    return rc,b.getvalue()
d=dt.date; N=(2026,12,24,8,30); nan=float("nan"); K=["KRE"]
J=(2027,1,4,8,30)
cases=[ # name, argv, now, kwargs, want_rc
("C01 clean, same sessions",K,N,{},0),
("C02 reproduction: Yahoo lacks 12/22",K,N,dict(ydrop=[d(2026,12,22)]),2),
("C03 Yahoo lacks LAST settled day 12/23",K,N,dict(ydrop=[d(2026,12,23)]),2),
("C04 Nasdaq lacks last day 12/23",K,N,dict(ndrop=[d(2026,12,23)]),2),
("C05 Nasdaq lacks 12/22",K,N,dict(ndrop=[d(2026,12,22)]),2),
("C06 different days: Yahoo lacks 12/21, Nasdaq lacks 12/22",K,N,dict(ydrop=[d(2026,12,21)],ndrop=[d(2026,12,22)]),2),
("C07 real disagreement 12/22 by 1 cent",K,N,dict(nset={d(2026,12,22):round(P(d(2026,12,22))+.01,2)}),2),
("C08 Yahoo NaN on 12/22",K,N,dict(yset={d(2026,12,22):nan}),2),
("C09 Yahoo zero on 12/22",K,N,dict(yset={d(2026,12,22):0.0}),2),
("C10 Nasdaq close 'N/A' on 12/22",K,N,dict(nset={d(2026,12,22):"N/A"}),2),
("C11 Yahoo raises",K,N,dict(yraise=1),2),
("C12 Nasdaq raises",K,N,dict(nraise=1),2),
("C13 Nasdaq empty",K,N,dict(nraw=[]),2),
("C14 Yahoo empty",K,N,dict(ydrop=sess(d(2026,12,1),d(2026,12,24))),2),
("C15 12/25 row on Yahoo only (run 12/28)",K,(2026,12,28,8,30),dict(yset={d(2026,12,25):61.}),2),
("C16 12/25 row on Nasdaq only (run 12/28)",K,(2026,12,28,8,30),dict(nset={d(2026,12,25):61.}),2),
("C17 12/24 half day missing on Yahoo (run 12/28)",K,(2026,12,28,8,30),dict(ydrop=[d(2026,12,24)]),2),
("C18 clean, UTC-labelled Yahoo index",K,N,dict(tz="UTC"),0),
("C19 Yahoo returns only its last 3 bars, Nasdaq full",K,N,dict(ykeep=3),2),
("C20 Yahoo returns ONE bar, Nasdaq full",K,N,dict(ykeep=1),2),
("C21 default days, run Mon 1/04/2027, Yahoo lacks 12/18 (one of only 9 sessions pulled)",K,J,dict(ydrop=[d(2026,12,18)]),2),
("C22 control: same run date, Nasdaq lacks 12/18",K,J,dict(ndrop=[d(2026,12,18)]),2),
("C23 default days, 1/04/2027, Yahoo NaN on 12/18",K,J,dict(yset={d(2026,12,18):nan}),2),
("C24 --days 30, Yahoo lacks oldest pulled session 11/17",["KRE","--days","30"],N,dict(ydrop=[d(2026,11,17)]),2),
("C25 --days 30 clean",["KRE","--days","30"],N,{},0),
("C26 --days 0, Yahoo lacks 12/22",["KRE","--days","0"],N,dict(ydrop=[d(2026,12,22)]),2),
("C27 --days 1, Yahoo lacks 12/23",["KRE","--days","1"],N,dict(ydrop=[d(2026,12,23)]),2),
("C28 --days 1, Yahoo lacks 12/22 (outside a 1-day span)",["KRE","--days","1"],N,dict(ydrop=[d(2026,12,22)]),0),
("C29 --days 90 clean (Nasdaq limit=60)",["KRE","--days","90"],N,{},0),
("C30 evening 12/23: Nasdaq has 12/23, Yahoo has no 12/23 row",K,(2026,12,23,20,0),dict(nset={d(2026,12,23):61.01}),2),
("C31 two symbols 'KRE WAL'",["KRE","WAL"],N,{},2),
("C32 '--days 10 KRE' order",["--days","10","KRE"],N,{},0),
]
if __name__=="__main__":
    for n,a,now,k,w in cases:
        r,o=run(new,a,now,**k); r0,_=run(old,a,now,**k)
        print(f"{'ok      ' if r==w else 'MISMATCH'} want {w} new {r} old {r0} | {n}")
        if r!=w or "-v" in sys.argv or n[:3] in("C02","C05","C07"): print("      "+o.replace("\n","\n      "))
    # run dates for which default --days 10 pulls <=10 sessions
    t=d(2026,12,1); l=[]
    while t<d(2027,2,1):
        c=len(sess(t-dt.timedelta(17),t))
        if t.weekday()<5 and t not in HOL and c<=10: l.append(f"{t}:{c}")
        t+=dt.timedelta(1)
    print("default run dates pulling <=10 sessions:",l)
    print("smallest --days whose pull is <= days sessions (run 12/24):",next(x for x in range(1,60) if len(sess(d(2026,12,24)-dt.timedelta(x+7),d(2026,12,24)))<=x))
