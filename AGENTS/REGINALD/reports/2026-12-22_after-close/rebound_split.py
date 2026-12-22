# GIBBS 12/22 packet follow-up: did KRE miss the rebound after 12/14 because of its factor mix, and is it broad inside KRE?
# (a) three-factor residual (SPY, IWM-SPY, 10-year ^TNX bp; fit 8/04-11/26, as day_residual.py) for KRE, KBWB, KBE and GIBBS's two groups;
# (b) breadth inside KRE from State Street's 12/21-dated holdings file. Dividends added back. Descriptive, no test, no threshold.
import sys,numpy as np,pandas as pd,yfinance as yf,openpyxl,datetime as dt
print('pulled',dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),'ET')
E=sys.argv[1]; F=sys.argv[2]
SR=['USB','PNC','TFC','FITB','COF']; MC=['JPM','BAC','WFC','C','GS','MS']
T=['KRE','KBWB','KBE','SPY','IWM','RSP','^TNX']+SR+MC
def tr(T):
    d=yf.download(T,start='2026-07-25',end=(pd.Timestamp(E)+pd.Timedelta(days=1)).strftime('%Y-%m-%d'),auto_adjust=False,actions=True,progress=False)
    c=d['Close']; v=d['Dividends'].reindex_like(c).fillna(0); return c,v
c,v=tr(T); ok=c['SPY'].notna(); c=c[ok]; v=v[ok]
if not v.loc['2026-12-21','KRE']: v.loc['2026-12-21','KRE']=0.471904; print('KRE dividend added from State Street')
r=np.log((c+v)/c.shift(1))*100
r['SR']=r[SR].median(axis=1); r['MC']=r[MC].median(axis=1)
X=np.column_stack([np.ones(len(r)),r['SPY'],r['IWM']-r['SPY'],c['^TNX'].diff()*100])
est=(r.index>='2026-08-04')&(r.index<='2026-11-26')&~np.isnan(X).any(1)
W=[('2026-11-27','2026-12-15'),('2026-12-15',E),('2026-12-14',E),('2026-11-27',E)]
print('log points; ret = total return, resid = after SPY, small caps, 10-year')
for t in ['KRE','KBE','KBWB','SR','MC']:
    b=np.linalg.lstsq(X[est],r[t].values[est],rcond=None)[0]; e=r[t]-X@b; sd=e[est].std()
    out=[]
    for a,z in W:
        m=(r.index>a)&(r.index<=z); out.append(f"{a[5:]}->{z[5:]} ret {r[t][m].sum():+6.2f} resid {e[m].sum():+6.2f} ({e[m].sum()/(sd*np.sqrt(m.sum())):+.1f} sd)")
    print(f"{t:5s} beta spy {b[1]:.2f} size {b[2]:.2f} 10y {b[3]:+.3f} | "+' | '.join(out))
for t in ['SPY','IWM','RSP']: print(t,' | '.join(f"{a[5:]}->{z[5:]} {r[t][(r.index>a)&(r.index<=z)].sum():+.2f}" for a,z in W))
print('^TNX',c['^TNX'].loc['2026-12-11':].round(3).to_dict())
ws=openpyxl.load_workbook(F,read_only=True).active
H=[(x[1],x[4]) for x in ws.iter_rows(min_row=6,values_only=True) if x and x[1] and isinstance(x[4],(int,float)) and str(x[1]).replace('.','').isalpha()]
N=[h[0].replace('.','-') for h in H]; w=pd.Series({h[0].replace('.','-'):h[1] for h in H})
c2,v2=tr(N)
for a,z in W:
    q=((c2.loc[z]+v2[(v2.index>a)&(v2.index<=z)].sum())/c2.loc[a]-1)*100; q=q.dropna()
    ww=w.reindex(q.index); top=ww.sort_values(ascending=False).index[:40]; bot=ww.sort_values().index[:40]
    print(f"KRE holdings {a}->{z}: n={len(q)} median {q.median():+.2f}% up {int((q>0).sum())} | 40 largest weights median {q[top].median():+.2f}% | 40 smallest {q[bot].median():+.2f}% | worst {q.sort_values().head(6).round(1).to_dict()} | best {q.sort_values().tail(6).round(1).to_dict()}")
