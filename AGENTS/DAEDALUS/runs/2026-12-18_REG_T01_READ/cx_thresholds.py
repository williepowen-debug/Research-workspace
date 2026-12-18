"""DAEDALUS counterexamples against AGENTS/REGINALD/scripts/thresholds.py (stubbed feed, no network, writes nothing)."""
import sys, io, contextlib, importlib.util, glob
from datetime import datetime
import pandas as pd
R='/home/willi/Research-workspace/AGENTS/REGINALD'
sys.path.insert(0,R+'/scripts'); sys.argv=['x']
import thresholds as T, settled_bars as SB
ET=SB.ET
D=['2026-12-16','2026-12-17','2026-12-18','2026-12-21']
def ser(vals,days): return pd.Series(vals,index=pd.DatetimeIndex(days).tz_localize('America/New_York'),dtype=float)
LIVE=dict(KRE=61.0,WAL=85.0,OZK=50.0,EGBN=33.0,HYG=80.0,SPY=730.0)
LIVE['BZ=F']=100.0
def run(feed,now,live=None):
    lv={**LIVE,**(live or {})}
    T.yf_closes=lambda t,start: feed[t] if not isinstance(feed[t],Exception) else (_ for _ in ()).throw(feed[t])
    T.get_prices=lambda syms:{s:{'price':lv[s],'prev':lv[s],'chg':0.0} for s in syms if s in lv} if live!={} or True else {}
    orig=T.get_settled
    g=lambda n=None: orig(now)
    T.get_settled=g
    b=io.StringIO()
    try:
        with contextlib.redirect_stdout(b): rc=T.main()
    finally: T.get_settled=orig
    reg=[l.strip() for l in b.getvalue().splitlines() if 'REG-T-01' in l or 'no settled' in l or 'NOT GRADED' in l]
    return rc,reg,b.getvalue()
nan=float('nan')
wal=[85,85,85,85]
def feed(kre,spy=(720,725,730,731),days=D): return {'KRE':ser(kre,days),'SPY':ser(spy,days),'WAL':ser(wal[:len(days)],days)}
hi={'KRE':66.0}   # keeps the 65 live watch row quiet, so rc speaks for the registered row alone
def show(n,r): print(f'\n[{n}] rc={r[0]}'); [print('   ',l) for l in r[1]]
t=lambda d,h,m: datetime(2026,12,d,h,m,tzinfo=ET)
show('A1 same-day bar 59.80 at 15:00 Mon 12/21',run(feed([62,61.33,61.19,59.80]),t(21,15,0),hi))
show('A2 same-day bar 59.80 at 16:14',run(feed([62,61.33,61.19,59.80]),t(21,16,14),hi))
show('A3 same-day bar 59.80 at 20:00',run(feed([62,61.33,61.19,59.80]),t(21,20,0),hi))
show('A4 next morning 12/22 07:00, close 59.80',run(feed([62,61.33,61.19,59.80]),t(22,7,0),hi))
show('B1 12/22 07:00 KRE lacks 12/21, SPY has it',run({**feed([1,1,1,1]),'KRE':ser([62,61.33,61.19],D[:3])},t(22,7,0),hi))
show('B2 12/22 07:00 SPY lacks 12/21, KRE has it at 59.80',run({**feed([62,61.33,61.19,59.80]),'SPY':ser([720,725,730],D[:3])},t(22,7,0),hi))
show('B3 COMMON LAG: 12/22 07:00 every ticker lacks 12/21',run(feed([62,61.33,61.19],(720,725,730),D[:3]),t(22,7,0),hi))
x=feed([62,61.33,61.19,nan],(720,725,730,nan)); x['WAL']=ser([85,85,85,nan],D)
show('B4 COMMON NaN: 12/22 07:00 every 12/21 bar is NaN',run(x,t(22,7,0),hi))
show('B5 feed error on SPY',run({**feed([62,61.33,61.19,59.80]),'SPY':ValueError('x')},t(22,7,0),hi))
for v in (60.00,59.99,59.9900016784668,59.995,59.994998931884766,59.9950001,59.999996,59.9949):
    show(f'C settled {v!r}',run(feed([62,61.33,61.19,v]),t(22,7,0),hi))
show('D1 today-like: settled 61.19, live 61.19, WAL fine',run(feed([62,61.33,61.19],(720,725,730),D[:3]),t(21,9,0),{'KRE':61.19}))
show('D2 settled 59.80 fired, live 59.80',run(feed([62,61.33,61.19,59.80]),t(22,7,0),{'KRE':59.80}))
show('D3 settled 66, live 64.90 intraday',run(feed([66,66,66,66]),t(22,11,0),{'KRE':64.90}))
def noq(): 
    T.get_prices=lambda syms:{}
    b=io.StringIO()
    T.yf_closes=lambda t,s: feed([62,61.33,61.19,59.80])[t]
    with contextlib.redirect_stdout(b): rc=T.main()
    return rc,[l.strip() for l in b.getvalue().splitlines() if l.strip()],''
show('E quote route down, settled route fine at 59.80',noq())
