import importlib.util, subprocess, types, math, os
from datetime import date, datetime
import pandas as pd
here=os.path.dirname(os.path.abspath(__file__))
def load(f):
    s=importlib.util.spec_from_file_location("cm_"+f[:-3],os.path.join(here,f)); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
cm=load("credit_monitor_at_d5b0d61aa9.py"); old=load("credit_monitor_parent.py")
R=[]
def rec(n,name,res): R.append((n,name,res)); print(f"[{n}] {name}: {res}")
D=date
# 5: arithmetic control
tr,u=cm.total_return_stats([D(2026,11,30),D(2026,12,1)],[100.0,99.5],{D(2026,12,1):0.5})
rec(5,"price falls by exactly the distribution -> 0.00%",(round((tr[1]-1)*100,6),u))
# 1 month boundary, dist known / unknown
dates=[D(2026,11,24),D(2026,11,25),D(2026,11,27),D(2026,11,30),D(2026,12,1),D(2026,12,2),D(2026,12,3)]
cl=[100,100,100,100,99.5,99.5,99.5]
tr,u=cm.total_return_stats(dates,cl,{D(2026,12,1):0.5}); rec(1,"month crossing, dist known",(cm.window_pct(dates,tr,u,5),u))
tr,u=cm.total_return_stats(dates,cl,{}); rec(2,"month crossing, dist UNKNOWN",(cm.window_pct(dates,tr,u,5),cm.window_pct(dates,tr,u,1),cm.window_pct(dates,tr,u,2)))
# 3 weekend/holiday ex-date: dist dated Sat 12/5? use ex-date on a non-trading day 11/28 (Sat) while first trading day 12/1 has none
tr,u=cm.total_return_stats(dates,cl,{D(2026,11,28):0.5}); rec(3,"ex-date on non-trading day: silently dropped; month flagged?",(cm.window_pct(dates,tr,u,5),'sum of tr',tr[-1]))
# 4 mid-month special: added if present; absent undetectable
d2=[D(2026,12,14),D(2026,12,15),D(2026,12,16),D(2026,12,17),D(2026,12,18),D(2026,12,21)]
c2=[100,100,100,100,98,98]
tr,u=cm.total_return_stats(d2,c2,{}); a=cm.window_pct(d2,tr,u,5)
tr,u=cm.total_return_stats(d2,c2,{D(2026,12,18):2.0}); b=cm.window_pct(d2,tr,u,5)
rec(4,"mid-month special missing -> -2.0 reported as real (undetectable); present -> ",(a,b))
# 6 double count same date: dict can't double; different date vendor vs issuer
vend={D(2026,12,1):0.5}; iss={D(2026,12,2):0.5}
divs=dict(vend); divs.update(iss); tr,u=cm.total_return_stats(dates,cl,divs)
rec(6,"vendor 12/01 + issuer 12/02 same payment, two dates -> double count",(cm.window_pct(dates,tr,u,5)))
# 7 two sources disagree same date: issuer overwrites
divs={D(2026,12,1):0.4}; divs.update({D(2026,12,1):0.5}); rec(7,"same date disagree: issuer wins (no sum)",divs)
# 8 future-dated ex-date in issuer: filtered by `d in set(dates)` in build_flows; function itself ignores
tr,u=cm.total_return_stats(dates,cl,{D(2027,1,4):0.5}); rec(8,"future ex-date ignored by TR; month flagged",(u,))
# 9 first row is first trading day of month; index 0 never checked, but excluded from window
d3=[D(2026,12,1),D(2026,12,2),D(2026,12,3),D(2026,12,4),D(2026,12,7),D(2026,12,8)]
tr,u=cm.total_return_stats(d3,[99.5]*6,{}); rec(9,"series starts on 12/01, window of 5 = rows1..5",(cm.window_pct(d3,tr,u,5),u))
tr,u=cm.total_return_stats(d3[:6],[99.5]*6,{}); 
# 10 edges: ex on window's first inside day (lo+1) and on the base day lo, last day
dd=[D(2026,11,25),D(2026,11,27),D(2026,11,30),D(2026,12,1),D(2026,12,2),D(2026,12,3),D(2026,12,4)]
tr,u=cm.total_return_stats(dd,[100]*7,{}); 
rec(10,"5d: ex 12/01 is idx3, lo=1 -> inside",cm.window_pct(dd,tr,u,5)); 
rec(10,"3d window lo=3 (the ex day is BASE) -> not inside",cm.window_pct(dd,tr,u,3))
rec(10,"3d window lo=2 -> inside",cm.window_pct(dd,tr,u,4))
rec(10,"1d on last day=ex",cm.window_pct(dd[:4],*cm.total_return_stats(dd[:4],[100]*4,{})[::1][0:0] or (cm.total_return_stats(dd[:4],[100]*4,{})[0],cm.total_return_stats(dd[:4],[100]*4,{})[1]),1))
# 11 spread one leg n/a: replicate build_flows logic with stub yfinance
class FakeTicker:
    data={}
    def __init__(s,t): s.t=t
    def history(s,period=None,auto_adjust=None):
        return FakeTicker.data[s.t]
import sys
def mk(dates,closes,divs,vol=None):
    idx=pd.DatetimeIndex([pd.Timestamp(d,tz="America/New_York") for d in dates])
    return pd.DataFrame({"Close":closes,"Volume":vol or [1e6]*len(dates),"Dividends":[divs.get(d,0.0) for d in dates]},index=idx)
fy=types.ModuleType("yfinance"); fy.Ticker=FakeTicker; sys.modules["yfinance"]=fy
dts=[D(2026,11,23),D(2026,11,24),D(2026,11,25),D(2026,11,27),D(2026,11,30),D(2026,12,1),D(2026,12,2),D(2026,12,3)]
def run_flows(issuer_map, vend):
    cm.issuer_distributions=lambda t:(issuer_map.get(t,{}), None if issuer_map.get(t) else "stub-empty")
    for t in ("HYG","JNK","LQD"):
        FakeTicker.data[t]=mk(dts,[100,100,100,100,100,99.5,99.5,99.5],vend.get(t,{}))
    return cm.build_flows()
f=run_flows({"HYG":{D(2026,12,1):0.5}},{})   # LQD & JNK unknown
rec(11,"one leg n/a (LQD unknown, HYG known): spread",(f["hyg_lqd_5d_pct"],f["hyg_lqd_note"],f["etfs"]["HYG"]["d5_pct"],f["etfs"]["LQD"]["d5_pct"],f["etfs"]["JNK"]["d5_pct"]))
f=run_flows({"HYG":{D(2026,12,1):0.5},"LQD":{D(2026,12,1):0.5}},{"JNK":{D(2026,12,1):0.5}})
rec(11,"all known",(f["hyg_lqd_5d_pct"],f["etfs"]["JNK"]["dist_source"],f["flags"]))
# 11b volume flag suppressed when d1 n/a but real down day
vols=[1e6]*7+[5e6]
for t in ("HYG","JNK","LQD"): FakeTicker.data[t]=mk(dts,[100,100,100,100,100,99.5,99.5,99.0],{},vols)
cm.issuer_distributions=lambda t:({D(2026,12,1):0.5},None) if t!="JNK" else ({}, "none")
f=run_flows.__wrapped__ if hasattr(run_flows,'__wrapped__') else None
f=cm.build_flows(); rec(11,"volume surge on down day, d1 known (12/03 -0.5%)",(f["flags"],))
# 11c: down day ON the ex-date with unknown dist, volume surge: flag lost
dts2=dts[:6]; 
for t in ("HYG","JNK","LQD"): FakeTicker.data[t]=mk(dts2,[100,100,100,100,100,97.0],{},[1e6]*5+[9e6])
cm.issuer_distributions=lambda t:({}, "none")
f=cm.build_flows(); rec(11,"REAL -3% drop on ex-date day with surge, dist unknown: flags",(f["flags"],f["etfs"]["HYG"]["d1_pct"],f["etfs"]["HYG"]["window_notes"]))
rep=cm.run if False else None
# 12 short rows, zero/neg/NaN close
rec(12,"fewer rows than window",cm.window_pct(*([[D(2026,12,1),D(2026,12,2)]]),*(lambda t:(t[0],t[1]))(cm.total_return_stats([D(2026,12,1),D(2026,12,2)],[1,1],{})),5))
try: cm.total_return_stats(dates[:2],[0.0,1.0],{}); rec(12,"zero prior close","no error")
except Exception as e: rec(12,"zero prior close, exception",repr(e))
tr,u=cm.total_return_stats(dates[:3],[100,-1,100],{}); rec(12,"negative close",tr)
tr,u=cm.total_return_stats([D(2026,12,1),D(2026,12,2)],[100,float('nan')],{}); rec(12,"NaN close in pure fn",(tr,cm.window_pct([D(2026,12,1),D(2026,12,2)],tr,u,1)))
rec(12,"NaN dist amount",cm.total_return_stats([D(2026,11,30),D(2026,12,1)],[100,99.5],{D(2026,12,1):float('nan')}))
# 13 Timestamp vs date
ts=[pd.Timestamp(d) for d in dates]
try:
    tr,u=cm.total_return_stats(ts,cl,{D(2026,12,1):0.5}); rec(13,"Timestamp dates with date-keyed divs: dist lost? unknown flagged?",(round((tr[-1]-1)*100,3),len(u)))
except Exception as e: rec(13,"Timestamp",repr(e))
rec(13,"build_flows dates use ts.date() so type matches",True)
# 14 month with no first-day dist (pays other day)
tr,u=cm.total_return_stats(dates,cl,{D(2026,12,2):0.5}); rec(14,"fund pays 12/02 not 12/01: first day flagged though dist known, 5d",(cm.window_pct(dates,tr,u,5),u))
# 15 hole: unknown month-first-day OUTSIDE window but dist missing, windows after
dd2=dates+[D(2026,12,4),D(2026,12,7),D(2026,12,8)]
tr,u=cm.total_return_stats(dd2,cl+[99.5]*3,{}); rec(15,"5d window after the ex-day passes: price-only no longer needed; base lo=12/02",cm.window_pct(dd2,tr,u,5))
# 16 mid-window gap: missing session row (vendor skipped 12/01 row)
dg=[D(2026,11,25),D(2026,11,27),D(2026,11,30),D(2026,12,2),D(2026,12,3),D(2026,12,4)]
tr,u=cm.total_return_stats(dg,[100,100,100,99.5,99.5,99.5],{D(2026,12,1):0.5}); rec(16,"vendor row for 12/01 missing; dist 12/01; first row 12/02 flagged",(u,cm.window_pct(dg,tr,u,5)))
# year-boundary
dy=[D(2026,12,29),D(2026,12,30),D(2026,12,31),D(2027,1,4)]
tr,u=cm.total_return_stats(dy,[100,100,100,99.5],{}); rec(17,"year boundary month change",u)
# --- parser tests
cmp=load('credit_monitor_at_d5b0d61aa9.py')  # fresh module: real parser, not my stubs
def stub(text,rc=0,raise_=None):
    def f(*a,**k):
        if raise_: raise raise_
        return types.SimpleNamespace(stdout=text.encode(),returncode=rc)
    subprocess.run=f
good='{"label":"Ex-Date","value":[20261201,20251101]},{"label":"Total Distribution","value":[0.5,0.4]}'
stub(good); rec(18,"good page",cmp.issuer_distributions("HYG"))
stub('{"label":"Ex-Date","value":[20261201,20251101]},{"label":"Total Distribution","value":[0.5]}'); rec(18,"unequal lengths",cmp.issuer_distributions("HYG"))
stub('{"label":"Total Distribution","value":[0.5,0.4]},{"label":"Ex-Date","value":[20261201,20251101]}'); rec(18,"reverse order",cmp.issuer_distributions("HYG"))
stub('{"label":"Ex-Date","value":[20260101]},{"label":"Total Distribution","value":[9.9]},'+good); rec(18,"label twice: first taken (re.search)",cmp.issuer_distributions("HYG"))
stub('{"label":"Ex-Date","value":[20261201]},{"label":"Total Distribution","value":[0.5]},{"label":"Ex-Date","value":[20261202,20261103]},{"label":"Total Distribution","value":[0.7,0.1]}'); rec(18,"2nd label set ignored",cmp.issuer_distributions("HYG"))
for bad in ("Dec 1 2026","2026-12-01","","1201"):
    stub('{"label":"Ex-Date","value":["%s"]},{"label":"Total Distribution","value":[0.5]}'%bad)
    try: rec(19,"date format %r"%bad,cmp.issuer_distributions("HYG"))
    except Exception as e: rec(19,"date format %r RAISES"%bad,repr(e))
stub('<html>Access Denied</html>'); rec(20,"block page rc0",cmp.issuer_distributions("HYG"))
stub('<html>captcha</html>',rc=0); rec(20,"HTTP 403 page w/ exit 0 (-s no -f)",cmp.issuer_distributions("HYG"))
stub('',raise_=subprocess.TimeoutExpired("curl",30)); rec(20,"timeout",cmp.issuer_distributions("HYG"))
stub('{"label":"Ex-Date","value":[20261201]},{"label":"Total Distribution","value":["x"]}')
try: rec(21,"non-numeric amount",cmp.issuer_distributions("HYG"))
except Exception as e: rec(21,"non-numeric amount RAISES (docstring says never raises)",repr(e))
stub('{"label":"Ex-Date","value":[20261301]},{"label":"Total Distribution","value":[0.5]}')
try: rec(21,"invalid month 13",cmp.issuer_distributions("HYG"))
except Exception as e: rec(21,"month 13 RAISES",repr(e))
stub('{"label":"Ex-Date","value":[20261201]},{"label":"Total Distribution","value":[NaN]}')
try: rec(21,"NaN amount",cmp.issuer_distributions("HYG"))
except Exception as e: rec(21,"NaN amount raises",repr(e))
stub('{"label":"Ex-Date","value":[20261201]},{"label":"Total Distribution","value":[-0.5]}'); rec(21,"negative amount accepted",cmp.issuer_distributions("HYG"))
rec(21,"JNK has no reader",cmp.issuer_distributions("JNK"))
# raise path through build_flows: does a parser exception kill the whole monitor?
stub('{"label":"Ex-Date","value":[20261301]},{"label":"Total Distribution","value":[0.5]}')
for t in ("HYG","JNK","LQD"): FakeTicker.data[t]=mk(dts,[100]*8,{})
cm.issuer_distributions.__globals__  # real fn restored?
cm2=load("credit_monitor_at_d5b0d61aa9.py"); sys.modules["yfinance"]=fy
try: cm2.build_flows(); rec(22,"build_flows with malformed issuer date","survived")
except Exception as e: rec(22,"build_flows with malformed issuer date RAISES",repr(e))
# parser output with a stale table that lacks 12/01: source label
stub('{"label":"Ex-Date","value":[20251101]},{"label":"Total Distribution","value":[0.4]}')
f=cm2.build_flows(); rec(23,"issuer page parsed but lacks 12/01: label + result",(f["etfs"]["HYG"]["dist_source"],f["etfs"]["HYG"]["d5_pct"],f["etfs"]["HYG"]["window_notes"]))
# threshold constants old vs new
for k in ("HYG_5D_DROP","HYG_LQD_5D_DROP","VOL_SURGE"): rec(24,k,(getattr(old,k),getattr(cm,k)))
