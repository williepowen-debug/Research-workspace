#!/usr/bin/env python3
"""Lennar: next-session close-to-close move after each report, full vendor history (run with .venv/bin/python).
Report dates are the vendor's (Yahoo); only 2026-12-16 was checked against the issuer (HOMER, 12/16)."""
import yfinance as yf, statistics as st
t=yf.Ticker('LEN'); e=t.get_earnings_dates(limit=100)
c=t.history(period='max',auto_adjust=False)['Close']; c.index=c.index.tz_localize(None).normalize(); r=c.pct_change()*100
rows=[]
for d in sorted(e.index):
    dd=d.tz_localize(None).normalize()
    n=c.index[c.index>dd] if d.hour>=12 else c.index[c.index>=dd]
    if len(n) and dd>=c.index[1]: rows.append((dd.date(),d.hour,n[0].date(),r[n[0]]))
S,K,ask,pstr=69.48,70.0,2.35,4.20
def s(x,l):
    v=[a[3] for a in x]; dn=sum(a<0 for a in v); pay=[max(0,K-S*(1+a/100)) for a in v]; tot=[abs(K-S*(1+a/100)) for a in v]
    print(f"{l}: n={len(v)} down={dn} ({dn/len(v):.0%}) median abs={st.median(map(abs,v)):.2f}% mean={st.mean(v):+.2f}% | 70P payoff avg {st.mean(pay):.2f} vs ask {ask} | 70 straddle payoff avg {st.mean(tot):.2f} vs natural {pstr}")
for a in rows: print(a[0],a[1],a[2],f"{a[3]:+.2f}")
s(rows,'ALL'); s(rows[-40:],'last 40'); s(rows[-24:],'last 24'); s(rows[-12:],'last 12'); s(rows[:-12],'all before the last 12')
