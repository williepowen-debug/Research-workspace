"""POST HOC (not in the frame): does the gap survive (a) in the traded funds and (b) against broader stock yardsticks? Fit 2024-01 to 2026-11-27, same-day and prior-day equity return + Treasury."""
import os,sys; os.environ['MKTDATA_REEXEC']='1'; sys.path.insert(0,'FORGE/tools/market-data')
import fetch,numpy as np,yfinance as yf,warnings; warnings.filterwarnings('ignore')
E=['SPY','RSP','IWM']; F=['XCCC','XB','XBB']; h=yf.download(E+F+['IEI'],start='2023-12-28',end='2026-12-19',auto_adjust=False,actions=True,progress=False)
R=((h['Close']+h['Dividends'].fillna(0))/h['Close'].shift(1)-1).dropna()*100; R.index=[i.strftime('%Y-%m-%d') for i in R.index]
S={}
for k,s in (('CCC','BAMLH0A3HYC'),('B','BAMLH0A2HYB'),('BB','BAMLH0A1HYBB'),('T10','DGS10')):
    o=fetch.fred_fetch(s,780); S[k]={x['date']:float(x['value']) for x in o if x.get('value') not in (None,'.')}
win=(('2026-12-02','2026-12-15'),('2026-12-03','2026-12-17'),('2026-12-15','2026-12-17'))
print('equity total return %:',{f'{a[5:]}->{b[5:]}':{t:round(float(((1+R.loc[(R.index>a)&(R.index<=b),t]/100).prod()-1)*100),2) for t in E} for a,b in win})
def run(lab,days,y,eq,tsy,unit):
    r=np.array([R.loc[d,eq] for d in days]); X=np.column_stack([np.ones(len(r)),r,np.r_[0,r[:-1]],tsy]); tr=np.array([d<='2026-11-27' for d in days]); tr[0]=False
    b,*_=np.linalg.lstsq(X[tr],y[tr],rcond=None); e=y-X@b; out=[]
    for a,z in win:
        m=np.array([a<d<=z for d in days]); n=m.sum(); p=e[tr]; roll=np.convolve(p,np.ones(n),'valid'); g=e[m].sum()
        out.append(f'{a[5:]}->{z[5:]} act {y[m].sum():+.2f} fit {(X@b)[m].sum():+.2f} gap {g:+.2f} (as extreme same side {((roll<=g) if g<0 else (roll>=g)).mean()*100:.0f}%)')
    print(f'{lab:5s} on {eq}: R2 {1-e[tr].var()/y[tr].var():.2f} {unit} | '+' | '.join(out))
print('\n-- spreads, bp (negative gap = widened less than fitted)')
days=sorted(set(R.index)&set.intersection(*[set(v) for v in S.values()])); dd=days[1:]
keep=[i for i in range(1,len(days))]
for k in ('CCC','B','BB'):
    y=np.array([(S[k][days[i]]-S[k][days[i-1]])*100 for i in keep]); t=np.array([(S['T10'][days[i]]-S['T10'][days[i-1]])*100 for i in keep])
    for eq in E: run(k,dd,y,eq,t,'bp')
print('\n-- traded funds, total return % (positive gap = fell less than fitted)')
dr=list(R.index)
for f in F:
    for eq in E: run(f,dr,R[f].values,eq,R['IEI'].values,'%')
