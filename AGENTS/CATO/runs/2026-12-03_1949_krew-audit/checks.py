"""Read-only independent audit of saved KREW inputs. Run from repository root.
Does not import owner executables, fetch data, or change their files.
"""
from pathlib import Path
import hashlib
import zipfile
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[4]
K = ROOT / 'AGENTS/KREW'
S = K / 'collection/studies'
inputs = []
def read(rel, **kwargs):
    p = ROOT / rel
    inputs.append(p)
    return pd.read_csv(p, **kwargs)
def kr(rel, **kwargs):
    return read('AGENTS/KREW/' + rel, **kwargs)

c = kr('collection/prices/KRE.csv', index_col=0, parse_dates=True).Close.dropna()
def future_min(s, h):
    return pd.concat([s.shift(-j) for j in range(1, h+1)], axis=1).min(axis=1, skipna=False)/s-1
def future_max(s, h):
    return pd.concat([s.shift(-j) for j in range(1, h+1)], axis=1).max(axis=1, skipna=False)/s-1

print('ODDS: frozen 2026-12-03 close, 19 sessions')
rv = c.pct_change().rolling(21).std()*np.sqrt(252)*100
mn, mx = future_min(c,19), future_max(c,19)
valid = mn.notna() & (c.index >= '2012-01-01')
anchors = {}
for level in [65,60,68.32]:
    threshold = level/c.iloc[-1]-1
    hits = mn <= threshold if threshold < 0 else mx >= threshold
    vm = valid & rv.between(rv.iloc[-1]*.75,rv.iloc[-1]*1.25)
    anchors[level] = hits[valid].mean()
    print(level, 'n',valid.sum(), 'anchor', hits[valid].mean(), 'volmatched',hits[vm].mean())

print('\nQ21: independent ZIP parse and episode construction')
p = ROOT/'AGENTS/DEWEY/research/2026-12-03_bank-portfolio-long-history/ind49d.zip'
inputs.append(p)
with zipfile.ZipFile(p) as z:
    lines = z.read(next(n for n in z.namelist() if n.lower().endswith('.csv'))).decode('latin-1').splitlines()
start = next(i for i,l in enumerate(lines) if 'Average Equal Weighted Returns -- Daily' in l)
rows, col = [], None
for line in lines[start+1:]:
    fields = [x.strip() for x in line.split(',')]
    if 'Banks' in fields:
        col = fields.index('Banks')
    elif len(fields[0]) == 8 and fields[0].isdigit() and col is not None:
        value = float(fields[col])
        if value > -99: rows.append((pd.Timestamp(fields[0]),value/100))
    elif rows and line.strip():
        break
returns = pd.Series(dict(rows)).sort_index()
idx = (1+returns).cumprod()
dd = idx/idx.rolling(252).max()-1
vol = idx.pct_change().rolling(21).std()*np.sqrt(252)*100
f = future_min(idx,19)
valid = dd.notna() & (idx.index >= '1927-07-01') & idx.shift(-63).notna()
selected=[]
last=-10000
for i in np.flatnonzero((valid & dd.between(-.16,-.12)).values):
    if i-last>63: selected.append(i); last=i
E = pd.DataFrame({'hit': f.iloc[selected]<=-.105, 'rv':vol.iloc[selected]})
B = pd.DataFrame({'hit':f[valid]<=-.105,'rv':vol[valid]})
for name, lo, hi in [('TEST','1927','1989'),('HOLDOUT','1990','2026'),('ALL','1927','2026')]:
    e,b=E.loc[lo:hi],B.loc[lo:hi]
    p0=b.hit.mean(); p1=e.hit.mean()
    z=(p1-p0)/np.sqrt(p0*(1-p0)/len(e))
    matched=np.array([b.loc[b.rv.between(v*.75,v*1.25),'hit'].mean() for v in e.rv])
    print(name,'episodes',len(e),'hits',e.hit.sum(),'base n',len(b),'base',p0,'gap',p1-p0,'null-binomial z',z,'exact one-sided p',stats.binomtest(int(e.hit.sum()),len(e),p0,alternative='greater').pvalue)
    print('  POST-HOC diagnostic: per-episode RV-matched expected rate',matched.mean(),'observed',p1,'gap',p1-matched.mean())
    if name=='HOLDOUT':
        ratio=(p1/(1-p1))/(p0/(1-p0))
        odds=anchors[60]/(1-anchors[60])*ratio**.125
        print('  holdout hit dates',list(e.index[e.hit].strftime('%Y-%m-%d')))
        print('  odds ratio',ratio,'multiplier',ratio**.125,'adjusted probability',odds/(1+odds))

print('\nQ22: independently reconstruct latest cross-section from raw saved prices')
raw=kr('collection/studies/2026-12-03_Q22/source/yahoo_daily.csv',header=[0,1],index_col=0,parse_dates=True)
flags=kr('collection/studies/2026-12-03_Q22/flags.csv').set_index('ticker')
r=(raw['Close']+raw['Dividends'].fillna(0))/raw['Close'].shift(1)-1
pos=r.index.get_loc(pd.Timestamp('2026-12-03')); window=r.iloc[pos-250:pos]
beta={}
for t in flags.index:
    pair=window[[t,'KRE']].dropna()
    if len(pair)>=200: beta[t]=pair[t].cov(pair.KRE)/pair.KRE.var()
x=flags.join(pd.Series(beta,name='beta'))
x['return']=r.iloc[pos].reindex(x.index)*100
x['resid']=x['return']-x.beta*r.KRE.iloc[pos]*100
x=x.dropna(subset=['beta','return'])
a,b=x.loc[x.flag==1,'resid'],x.loc[x.flag==0,'resid']
test=stats.ttest_ind(a,b,equal_var=False)
se=np.sqrt(a.var()/len(a)+b.var()/len(b))
ci=stats.t.ppf(.975,test.df)*se
print('flag n',len(a),len(b),'difference pp',a.mean()-b.mean(),'Welch t',test.statistic,'95% CI', (a.mean()-b.mean()-ci,a.mean()-b.mean()+ci))
fit=stats.linregress(x.beta,x['return'])
print('beta slope',fit.slope,'t',fit.slope/fit.stderr,'R-squared',fit.rvalue**2)
print('unknown CIK',int((flags.cik_known==0).sum()))
saved=kr('collection/studies/2026-12-03_Q22/cross_section_2026-12-03.csv',index_col=0)
print('supplier classes',saved.supplier.value_counts().to_dict())
print('max absolute beta discrepancy vs rounded owner CSV', (x.beta-saved.beta).abs().max())

print('\nQ24: reproduce calendar problem and isolate publication-lag sensitivity')
def fred(name):
    return kr(f'collection/studies/2026-12-03_Q24/source/fred_{name}.csv',index_col=0,parse_dates=True,na_values='.').iloc[:,0].dropna()
sofr,iorb,ioer=fred('SOFR99'),fred('IORB'),fred('IOER')
floor=pd.concat([ioer.loc[:'2021-07-28'],iorb.loc['2021-07-29':]]).sort_index()
spread=(sofr-floor.reindex(sofr.index).ffill())*100
spread=spread.dropna()
def owner_calendar(index):
    months=pd.Series(index.to_period('M'), index=index)
    return (months.groupby(months).cumcount()<1)|(months.groupby(months).cumcount(ascending=False)<2)
calendar=owner_calendar(spread.index)
print('latest spread',spread.tail(3).to_dict(),'calendar exclusions',calendar.tail(3).to_dict())
# Prefix stability counterexample: adding later December observations changes Dec 2's classification without changing its data.
extended=spread.index.union(pd.DatetimeIndex(['2026-12-03','2026-12-04']))
print('December 2 excluded before/after appending dates:',calendar.loc['2026-12-02'],owner_calendar(extended).loc['2026-12-02'])
price=c.loc['2018-04-02':]
outcome=future_min(price,19)
for threshold in [30,15]:
    condition=(spread>=threshold)&~calendar
    triggers=spread.index[condition & condition.shift(1,fill_value=False)]
    episodes=[]; last=-10000
    for d in triggers:
        i=price.index.searchsorted(d)
        if i<len(price) and i-last>19: episodes.append((d,i));last=i
    complete=[(d,i) for d,i in episodes if i+19<len(price)]
    orig=sum(outcome.iloc[i]<=-.03 for d,i in complete)
    shifted=[(d,i+1) for d,i in complete if i+20<len(price)]
    lagged=sum(outcome.iloc[i]<=-.03 for d,i in shifted)
    print(threshold,'bp complete',len(complete),'original 3% hits',orig,'next equity-close sensitivity',lagged,'of',len(shifted))
    print('original negative 19-session endpoints',sum(price.iloc[i+19]/price.iloc[i]-1<0 for d,i in complete))
    for d,i in complete:
        if i+20<len(price) and (outcome.iloc[i]<=-.03)!=(outcome.iloc[i+1]<=-.03):
            print('  changed hit',str(d.date()),'original',float(outcome.iloc[i]),'shifted',float(outcome.iloc[i+1]))

print('\nINPUT SHA256')
for p in sorted(set(inputs)):
    print(hashlib.sha256(p.read_bytes()).hexdigest(),p.relative_to(ROOT))
