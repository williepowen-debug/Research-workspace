# 12/24 copy, no edit, of ../2026-12-23_after-close/grade_settled.py.
# 12/23 copy of ../2026-12-22_after-close/grade_settled.py. One change, made after pulls A and B: a WARNING when the 'day' line spans a
# session Yahoo has no bar for (Yahoo dropped its 12/22 bars; A and B printed two-session moves as one day). No grade logic changed.
# 12/22 copy of ../2026-12-21_after-close/grade_settled.py. Changes: (1) every remaining REG-39 window to 12/31 is in W39 and a
# window whose end date is after today is skipped, so later sessions copy the file and edit nothing; (2) HBANL's issuer dividend for
# 12/31 added (record Fri 1/01/2027, a holiday; ex-date 12/31 INFERRED from Yahoo's 2025-12-31 row for the same record date).
# HBANM does NOT go ex in December (record 2027-02-15, 8-K 2026-12-15 acc 0000049196-26-000096).
# NO_NASDAQ=1 skips the Nasdaq witness so each Nasdaq URL is asked once per session (on the later, graded pull).
# REG-38 re-pull and REG-39 settled grade (copied from ../2026-12-11_after-close/grade_settled.py, 2026-12-14,
# repaired per CATO 12/14 review: RC08-5, RC14-2). Measure on the PREDICTIONS.tsv letter (REG-38, REG-39):
# equal-weight mean of the names' 3-session returns, Yahoo daily bars (yfinance, auto_adjust off), cash
# dividends with an ex-date inside (base, end] added back; a window COUNTS only if >= 8 of 10 names have both
# bars; two decimals, rounded half away from zero; TRUE if a counted window is -2.00% or lower.
# RC08-5: a window with fewer than 8 names (including 0) prints UNCOUNTABLE and no TRUE/FALSE, never divides by zero.
# RC14-2: a missed positive dividend can CREATE a breach; every TRUE prints DISTRIBUTIONS-TO-CONFIRM per name.
# RC14-7 (fixed 2026-12-16): prices and dividends enter as exact decimals and every step is a Fraction, so a true mean of
# exactly -1.995% rounds to -2.00% (TRUE). The old float path gave -1.99% (FALSE).
# KEY-PI left the basket: KeyCorp redeemed Series E on 2026-12-15 (8-K 2026-11-13 acc 0001628280-26-073875; NYSE Form 25
# 2026-12-15). It has no bar from 12/15, so every window ending 12/15 or later has at most 9 names; 8 are needed.
# REG-T-01 (KRE) is read at the end: registry/NOTES.md, REG-T-01 grading route.
# Usage: grade_settled.py            (live pull; refuses before 16:15 ET on a weekday grade day)
#        grade_settled.py --selftest (synthetic frames, no network, no clock)
# Add each new REG-39 window to W39 as base -> end (base = the close 3 sessions before end).
import sys, json, urllib.request, datetime as dt
from decimal import Decimal
from fractions import Fraction
B=["ZIONP","WAL-PA","OZKAP","VLYPO","VLYPP","CFG-PE","HBANL","HBANM","KEY-PI","TFC-PR"]
HB={"HBANL","HBANM"}
W38={"2026-12-04":"2026-12-01","2026-12-07":"2026-12-02","2026-12-08":"2026-12-03","2026-12-09":"2026-12-04","2026-12-10":"2026-12-07","2026-12-11":"2026-12-08"}
W39={"2026-12-14":"2026-12-09","2026-12-15":"2026-12-10","2026-12-16":"2026-12-11","2026-12-17":"2026-12-14","2026-12-18":"2026-12-15","2026-12-21":"2026-12-16","2026-12-22":"2026-12-17","2026-12-23":"2026-12-18","2026-12-24":"2026-12-21","2026-12-28":"2026-12-22","2026-12-29":"2026-12-23","2026-12-30":"2026-12-24","2026-12-31":"2026-12-28"}
KRE_LINE=Decimal("60.00")
# KRE ex-dividend Mon 2026-12-21 (State Street 2026 distribution schedule, read 2026-12-16); a possible extra 12/31.
KRE_EX={"2026-12-21","2026-12-31"}
MIN_N=8
# Issuer-declared dividends Yahoo had not posted (read 2026-12-15 16:00 to 16:05 ET). Record date 12/15; under T+1 the
# ex-date is the record date (Yahoo's own 2025-12-15 and 2026-09-15 rows show the same). Used only if Yahoo has no
# dividend for that name on that date, so a later Yahoo post is never counted twice.
# WAL-PA: 8-K 2026-10-30 acc 0001628280-26-068622. VLYPP (Series A), VLYPO (Series B): Valley release 2026-10-20.
ISSUER_DIV={"WAL-PA":{"2026-12-15":0.5225},"VLYPP":{"2026-12-15":0.517321},"VLYPO":{"2026-12-15":0.500132},
 "HBANL":{"2026-12-31":0.42975}}  # Series J $17.19 per share = $0.42975, 8-K 2026-10-22 acc 0000049196-26-000086
def add_issuer(H):
    for t,d in ISSUER_DIV.items():
        h=H.get(t)
        if h is None: continue
        for day,v in d.items():
            if day in h.index:
                y=float(h.loc[day,"Dividends"])
                if y: print(f"  {t} {day}: Yahoo dividend {y} posted; issuer {v} not added")
                else: h.loc[day,"Dividends"]=v; print(f"  {t} {day}: Yahoo none; issuer dividend {v} added")

def px(v): return Fraction(Decimal(str(round(float(v),4))))     # quoted price as printed, not its binary float
def dv(v): return Fraction(Decimal(str(round(float(v),6))))     # declared dividend, six decimals

def rnd(m):
    """Exact Fraction (or decimal string) -> two decimals, rounded half away from zero."""
    f=Fraction(m); n=abs(f)*100; q=int(n+Fraction(1,2))
    return (Decimal(-q if f<0 else q)/100).quantize(Decimal("0.01"))

def window(H, names, base, end):
    """Returns dict: n, state (UNCOUNTABLE / TRUE / FALSE), mean, rounded, rows, divs."""
    rs=[]; rows=[]; divs={}
    for t in names:
        h=H.get(t)
        if h is None or base not in h.index or end not in h.index:
            rows.append(f"{t:7s} MISSING bar"); continue
        if h.loc[base,"Close"]!=h.loc[base,"Close"] or h.loc[end,"Close"]!=h.loc[end,"Close"]:
            rows.append(f"{t:7s} NaN bar, treated as missing"); continue
        c0=px(h.loc[base,"Close"]); c1=px(h.loc[end,"Close"])
        div=sum((dv(v) for k,v in h["Dividends"].items() if base<k<=end and v),Fraction(0))
        if div: divs[t]=float(div)
        r=((c1+div)/c0-1)*100; rs.append(r)
        rows.append(f"{t:7s} {float(c0):.3f} -> {float(c1):.3f} div {float(div):.4f} {float(r):+.3f}%")
    n=len(rs)
    if n<MIN_N:
        return {"n":n,"state":"UNCOUNTABLE","mean":None,"rounded":None,"rows":rows,"divs":divs}
    m=sum(rs)/n; q=rnd(m)
    return {"n":n,"state":"TRUE" if q<=Decimal("-2.00") else "FALSE","mean":float(m),"rounded":q,"rows":rows,"divs":divs}

def kre_state(yahoo,nasdaq):
    """REG-T-01 on the registered route (Yahoo KRE daily bar, regular-session close, unadjusted, to the cent), strict <.
    Nasdaq's 4:00 PM figure is the witness: no figure, or one on the other side of the line, adds UNCONFIRMED."""
    y=round(Decimal(str(round(yahoo,4))),2); s="FIRED" if y<KRE_LINE else "NOT FIRED"
    if nasdaq is None or (round(Decimal(str(round(nasdaq,4))),2)<KRE_LINE)!=(y<KRE_LINE): s+="-UNCONFIRMED"
    return s

def show(label,res):
    for r in res["rows"]: print(r)
    if res["state"]=="UNCOUNTABLE":
        print(f"{label}: n={res['n']} UNCOUNTABLE (fewer than {MIN_N} names): no TRUE or FALSE; apply the forecast's NO-VERDICT rule")
    else:
        print(f"{label}: n={res['n']} mean {res['mean']:+.4f}% rounded {res['rounded']:+}% {res['state']}")
        if res["state"]=="TRUE":
            print("  DISTRIBUTIONS-TO-CONFIRM before reporting: every name's ex-dates inside the window at the issuer; dividends found:", res["divs"] or "none")

def selftest():
    import pandas as pd
    def fr(c0,c1,div=0.0):
        return pd.DataFrame({"Close":[c0,c1],"Dividends":[0.0,div]},index=["2026-01-02","2026-01-05"])
    ok=True
    names=[f"N{i}" for i in range(10)]
    # 1) seven names present, all down 3%: UNCOUNTABLE, not TRUE
    H={t:fr(100,97) for t in names[:7]}
    r=window(H,names,"2026-01-02","2026-01-05"); ok&= r["state"]=="UNCOUNTABLE"; print("case 7 names:",r["state"],r["n"])
    # 2) eight names present, all down 3%: TRUE
    H={t:fr(100,97) for t in names[:8]}
    r=window(H,names,"2026-01-02","2026-01-05"); ok&= r["state"]=="TRUE"; print("case 8 names:",r["state"],r["n"],r["rounded"])
    # 3) zero names: UNCOUNTABLE, no ZeroDivisionError
    r=window({},names,"2026-01-02","2026-01-05"); ok&= r["state"]=="UNCOUNTABLE"; print("case 0 names:",r["state"],r["n"])
    # 4) CATO RC14-2 counterexample: ten at 100 -> 97.95, one $1 distribution
    H={t:fr(100,97.95,1.0 if t=="N0" else 0.0) for t in names}
    r=window(H,names,"2026-01-02","2026-01-05"); ok&= r["state"]=="FALSE" and r["rounded"]==Decimal("-1.95"); print("case div add-back:",r["state"],r["rounded"])
    H={t:fr(100,97.95) for t in names}
    r=window(H,names,"2026-01-02","2026-01-05"); ok&= r["state"]=="TRUE" and r["rounded"]==Decimal("-2.05"); print("case div omitted:",r["state"],r["rounded"])
    # 5) rounding edge: mean -1.995 rounds half away to -2.00 -> TRUE; -1.994 -> -1.99 FALSE
    ok&= rnd("-1.995")==Decimal("-2.00") and rnd("-1.994")==Decimal("-1.99"); print("rounding edge:",rnd("-1.995"),rnd("-1.994"))
    # 6) CATO RC14-7: nine names 20 -> 19.60 and one 20 -> 19.61 is exactly -1.995% -> -2.00 TRUE; 19.60 and 19.62 either side
    for last,want_s,want_q in ((19.60,"TRUE","-2.00"),(19.61,"TRUE","-2.00"),(19.62,"FALSE","-1.99")):
        H={t:fr(20,last if t=="N0" else 19.60) for t in names}
        r=window(H,names,"2026-01-02","2026-01-05"); good=r["state"]==want_s and r["rounded"]==Decimal(want_q); ok&=good
        print("case RC14-7 last",last,r["state"],r["rounded"],"PASS" if good else "FAIL")
    # 7) KRE line: cent-rounded, strict under
    for y,n,want in ((59.99,59.99,"FIRED"),(59.999996,60.00,"NOT FIRED"),(60.0,60.0,"NOT FIRED"),(59.99,60.01,"FIRED-UNCONFIRMED"),(60.01,59.99,"NOT FIRED-UNCONFIRMED"),(59.95,None,"FIRED-UNCONFIRMED")):
        g=kre_state(y,n); ok&= g==want; print("case KRE",y,n,g,"PASS" if g==want else "FAIL")
    print("SELFTEST", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)

if "--selftest" in sys.argv: selftest()

from zoneinfo import ZoneInfo
now=dt.datetime.now(ZoneInfo("America/New_York"))
if now < now.replace(hour=16, minute=15, second=0, microsecond=0):
    print("REFUSED: before 16:15 ET", now.strftime("%H:%M:%S")); sys.exit(2)
import yfinance as yf
END=(now.date()+dt.timedelta(days=1)).isoformat()
print("pulled", now.strftime("%Y-%m-%d %H:%M:%S"), "ET; bars to", END)
def bars(t):
    h=yf.Ticker(t).history(start="2026-11-25",end=END,auto_adjust=False)
    if h.index.tz is not None: h.index=h.index.tz_localize(None)
    h.index=[x.strftime("%Y-%m-%d") for x in h.index]; return h
H={t:bars(t) for t in B+["PFF","KRE","WAL","SPY","HYG","IWM","KBWB","KBE","XLF"]}
import copy, numpy as np
RAW=copy.deepcopy({t:H[t] for t in B}); print("\n=== issuer dividends"); add_issuer(H)
print("\n=== dividends in the pulled range, per name (ex-date: amount)")
for t in B:
    d=H[t]["Dividends"]; print(f"{t:7s}", {k:float(v) for k,v in d.items() if v} or "none")
for tag,W in (("REG-38",W38),("REG-39",W39)):
    for end,base in W.items():
        if end>now.strftime("%Y-%m-%d"): continue
        print(f"\n=== {tag} window {base} -> {end}")
        show(tag, window(H,B,base,end))
        z=window(RAW,B,base,end)
        if z["mean"] is not None: print(f"  Yahoo dividends only (context, not the grade): {z['mean']:+.4f}% {z['state']}")
        if tag=="REG-39":
            x=window(H,[t for t in B if t not in HB],base,end)
            mean_txt = "" if x["mean"] is None else f"mean {x['mean']:+.4f}% rounded {x['rounded']:+}%"
            print(f"  ex-HBAN basket (context beside the letter, not a grade; 8 names, so one missing bar makes it UNCOUNTABLE): n={x['n']} {x['state']} {mean_txt}")
        for e in ["PFF","HYG","KRE","SPY"]:
            h=H[e]
            if base in h.index and end in h.index:
                print(f"{e:4s} {h.loc[base,'Close']:.2f} -> {h.loc[end,'Close']:.2f} {(h.loc[end,'Close']/h.loc[base,'Close']-1)*100:+.2f}%")
print()
for t in ["KRE","WAL","SPY","IWM","KBWB","KBE","XLF","PFF","HYG"]:
    h=H[t]; gap=int(np.busday_count(h.index[-2],h.index[-1],holidays=["2026-12-25"])); 
    if gap>1: print(f"  WARNING {t}: Yahoo has no bar for {gap-1} session(s) between {h.index[-2]} and {h.index[-1]}; the 'day' change below is NOT one day")
    print(f"{t:5s} last {h.index[-1]} close {h['Close'].iloc[-1]:.3f} prev {h['Close'].iloc[-2]:.3f} day {(h['Close'].iloc[-1]/h['Close'].iloc[-2]-1)*100:+.2f}% vol {int(h['Volume'].iloc[-1])}")
print("\n=== Nasdaq witness (4:00 PM close: secondaryData after hours, primaryData if it says Closed at)")
import re
today=now.strftime("%Y-%m-%d"); wit={}
import os
for t,cls in (("KRE","etf"),("WAL","stocks")):
    if os.environ.get("NO_NASDAQ"): print(t,"Nasdaq not asked on this pull (one request per Nasdaq URL per session; witness on the later pull)"); continue
    try:
        req=urllib.request.Request(f"https://api.nasdaq.com/api/quote/{t}/info?assetclass={cls}",headers={"User-Agent":"Mozilla/5.0","Accept":"application/json"})
        d=json.load(urllib.request.urlopen(req,timeout=25)).get("data") or {}
        print(t, json.dumps({"primary":d.get("primaryData"),"secondary":d.get("secondaryData"),"status":d.get("marketStatus")}))
        for k in ("secondaryData","primaryData"):
            x=d.get(k) or {}
            if "Closed at" in str(x.get("lastTradeTimestamp")) and x.get("lastSalePrice"):
                wit[t]=float(re.sub(r"[$,]","",x["lastSalePrice"])); break
    except Exception as e: print(t, cls, "ERR", e)
print("\n=== REG-T-01 (KRE regular-session close under 60.00, unadjusted)")
h=H["KRE"]
if today not in h.index or h.loc[today,"Close"]!=h.loc[today,"Close"]:
    print("UNGRADED: Yahoo has no",today,"bar for KRE")
else:
    y=float(h.loc[today,"Close"]); st=kre_state(y,wit.get("KRE"))
    print(f"{today} Yahoo {y:.4f} -> {y:.2f}; Nasdaq 4:00 PM {wit.get('KRE')}; {st}. Evening figure: confirm on both daily histories next morning.")
    if today in KRE_EX: print("  EX-DIVIDEND DAY: the letter is unadjusted, so the close decides. Report the dividend and close-plus-dividend beside it.")
