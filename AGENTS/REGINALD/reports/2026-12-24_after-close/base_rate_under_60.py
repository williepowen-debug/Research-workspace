# How often did KRE's LOW CLOSE over the next N sessions fall at least X% below the start close? Unadjusted Yahoo closes.
import sys,yfinance as yf,numpy as np,datetime as dt
C=float(sys.argv[1]); N=int(sys.argv[2]); X=(59.995/C-1)
c=yf.Ticker('KRE').history(start='2010-01-01',auto_adjust=False)['Close'].dropna(); c.index=[x.strftime('%Y-%m-%d') for x in c.index]
print('pulled',dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),'ET last bar',c.index[-1],round(c.iloc[-1],4)); a=c.values; r=np.log(a[1:]/a[:-1])
lo=np.array([a[i+1:i+1+N].min()/a[i]-1 for i in range(len(a)-N)]); v20=np.array([r[max(0,i-20):i].std() if i>=20 else np.nan for i in range(len(a)-N)])
now=r[-20:].std(); print(f"needs {X*100:.2f}% within {N} sessions; 20-day vol now {now*100:.2f}%/day")
for nm,m in (('all since 2010',np.ones(len(lo),bool)),('since 2023',np.array(c.index[:len(lo)])>='2023-01-01'),('20-day vol within 25% of now',np.abs(v20/now-1)<.25)):
    print(f"{nm}: {(lo[m]<=X).mean()*100:.0f}% (n={m.sum()}, overlapping)")
rng=np.random.default_rng(1)
for s in (now,r[-60:].std()): print(f"random walk, daily sd {s*100:.2f}%: {(np.exp(np.cumsum(rng.normal(0,s,(200000,N)),1)).min(1)-1<=X).mean()*100:.0f}%")
