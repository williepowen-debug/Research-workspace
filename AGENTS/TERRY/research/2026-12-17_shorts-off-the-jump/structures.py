"""Structures and horizons for the candidates that have a desk reason. One-off, 2026-12-17. Read-only.
Part A: SAVED 14:03 ET legs (wide_screen_all_spreads.tsv). Part B: FRESH 15:34 ET chains (FRESH_chains_1535ET.tsv). Never mixed in one table.
res_vm / res_all = average result per $1 AT RISK at expiry on matched days / all days (0 = broke even on average). Single option and spreads: at risk = cost. Credit call spread: at risk = width - credit.
n_vm < 250 = thin. d5, d10, u5 = result in dollars at expiry if the name ends 5% lower, 10% lower, 5% higher."""
import sys; sys.path.insert(0,'AGENTS/TERRY/scripts')
import pandas as pd, numpy as np, put_spread_screen as P
D='AGENTS/TERRY/research/2026-12-17_shorts-off-the-jump/'; today=pd.Timestamp('2026-12-17'); H={}; C={}
def h(t,e):
    if t not in C: C[t]=P.closes_for(t,today)
    if (t,e) not in H: H[t,e]=P.history(C[t],P.sessions(today,e),0.)
    return H[t,e]
def line(t,e,name,S,risk,f):
    x=h(t,e); g=lambda m: round(float(np.mean([f(S*(1+q)) for q in m]))/risk,2) if len(m) else np.nan
    return dict(t=t,exp=e[5:],trade=name,risk=round(risk),best=round(max(f(S*k) for k in (.3,.5,.7,.8,.9,1,1.2))),d5=round(f(S*.95)),d10=round(f(S*.9)),flat=round(f(S)),u5=round(f(S*1.05)),res_vm=g(x['vm']),n_vm=len(x['vm']),res_all=g(x['all']))
def ps(t,e,S,L,K,d): return line(t,e,f'{L:g}/{K:g} put spread',S,d*100+1.3,lambda s:(min(max(L-s,0),L-K)-d)*100-1.3)
def sp(t,e,S,L,a): return line(t,e,f'{L:g} put',S,a*100+.65,lambda s:(max(L-s,0)-a)*100-.65)
def cc(t,e,S,K,U,c): return line(t,e,f'{K:g}/{U:g} call spread sold',S,(U-K-c)*100+1.3,lambda s:(c-min(max(s-K,0),U-K))*100-1.3)
pd.set_option('display.width',220,'display.max_rows',300,'display.max_columns',30)
s=pd.read_csv(D+'wide_screen_all_spreads.tsv',sep='\t'); s['exp']=s.exp.astype(str).str[:10]; o=[]
for t in ('QQQ','ORCL','CRWV','NVDA','SMH','KRE'):
    for e,x in s[s.t==t].groupby('exp'):
        S=x.S.iloc[0]; q=x.assign(m=[P.payback(h(t,e)['all'],S,r.L,r.K,r.cost) for r in x.itertuples()])
        for lab,g in (('near',q[q.L>=S*.965]),('lower',q[q.L<S*.965])):
            if len(g): r=g.loc[g.m.idxmax()]; o.append(ps(t,e,S,r.L,r.K,r.La-r.Qb))
        n=x[x.La*100<=500]
        if len(n): r=n.loc[n.L.idxmax()]; o.append(sp(t,e,S,r.L,r.La))
print('PART A, SAVED 14:03 ET'); print(pd.DataFrame(o).to_string(index=False))
f=pd.read_csv(D+'FRESH_chains_1535ET.tsv',sep='\t'); f=f[(f.bid>0)&(f.ask>f.bid)&(f.oi.fillna(0)>=50)]; o=[]
f=f[((f.ask-f.bid)/((f.ask+f.bid)/2)<=.2)|(f.ask-f.bid<=.101)]
for t in ('QQQ','SPY','ORCL','CRWV','NVDA','SMH','AMD','MU','KRE','HYG','DHI'):
    for e,x in f[f.t==t].groupby('exp'):
        S=x.S.iloc[0]; p=x[x.type=='put']; c=x[x.type=='call']; H1=h(t,e)
        B=[(P.payback(H1['all'],S,l.strike,k.strike,(l.ask-k.bid)*100+1.3),l,k) for l in p[(p.strike<=S*1.01)&(p.strike>=S*.92)].itertuples() for k in p[(p.strike<=l.strike-.02*S)&(p.strike>=l.strike-.15*S)].itertuples() if .05<l.ask-k.bid<=4.98]
        if B: b=max(B,key=lambda z:z[0]); o.append(ps(t,e,S,b[1].strike,b[2].strike,b[1].ask-b[2].bid))
        n=p[(p.ask<=4.99)&(p.strike<=S)]
        if len(n): r=n.loc[n.strike.idxmax()]; o.append(sp(t,e,S,r.strike,r.ask))
        W=[(k,u) for k in c[(c.strike>=S)&(c.strike<=S*1.06)].itertuples() for u in c[(c.strike>k.strike)&(c.strike<=k.strike+.12*S)].itertuples() if k.bid>u.ask and (u.strike-k.strike-(k.bid-u.ask))*100<=500]
        if W: k,u=max(W,key=lambda z:(z[0].bid-z[1].ask)/(z[1].strike-z[0].strike)); o.append(cc(t,e,S,k.strike,u.strike,k.bid-u.ask))
print('\nPART B, FRESH 15:34 ET'); print(pd.DataFrame(o).to_string(index=False))
