import pandas as pd, numpy as np
D='AGENTS/TERRY/research/2026-12-19_guggenheim-funds/'
c=pd.read_csv(D+"closes_2026-12-18.csv",index_col=0,parse_dates=True)
for p,n,pay in(("GOF","XGOFX",.1821),("GUG","XGUGX",.11875)):
    s=c[[p,n]].dropna(); d=(s[p]/s[n]-1)*100
    print(p,"bars",len(s),s.index[0].date(),"| NAV payout rate %.1f%% price payout rate %.1f%%"%(pay*1200/s[n].iloc[-1],pay*1200/s[p].iloc[-1]))
    for a in("2025-12-18","2026-05-29","2026-07-17","2026-08-19","2026-08-20","2026-08-21","2026-08-31","2026-10-30","2026-11-30","2026-12-15","2026-12-18"):
        x=s.loc[:a].iloc[-1]; print("  ",s.loc[:a].index[-1].date(),round(x[p],2),round(x[n],2),round(d.loc[:a].iloc[-1],1))
    for a,k in(("2026-05-29",7),("2025-12-18",12)):
        n0=s[n].loc[:a].iloc[-1]; p0=s[p].loc[:a].iloc[-1]; n1=s[n].iloc[-1]; p1=s[p].iloc[-1]
        print("   since",a,"NAV chg %.2f, payouts about %d x %.4f = %.2f, NAV return incl payouts %.1f%%; price return incl payouts %.1f%%"%(n1-n0,k,pay,k*pay,(n1+k*pay)/n0*100-100,(p1+k*pay)/p0*100-100))
    r=np.log(s[p]).diff().tail(63); print("   63d vol %.0f%%"%(r.std()*252**.5*100))
    print("   discount <= -12: days",int((d<=-12).sum()),"of",len(d),"first",d[d<=-12].index[0].date())
