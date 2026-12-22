# lenders with notes due by end-2028: notes due as % of net assets & price/NAV; plus rank borrowers near-maturity weak marks
from flow import *
import collections as C
R=[]
for c in Z:
    b=[(i,x) for i,x in Z[c].items() if (c,i) not in j1 and not isjv(i) and x['mat'] and '2026-10'<=x['mat'][:7]<='2028-12' and v(x)>0]
    al=[x for i,x in Z[c].items() if (c,i) not in j1 and not isjv(i) and x['mat'] and x['mat'][:7]>='2026-10' and v(x)>0]
    n=sum(v(x) for _,x in b); T=sum(v(x) for x in al)
    if T<4e8: continue
    low=sum(v(x) for _,x in b if x['fv']<.9*v(x))
    R.append((n/T,N1[c],T/1e6,n/1e6,sum(x['fv'] for _,x in b)/n if n else 0,low/T))
print('by share of dated debt due by 12/2028 marked under 90% of cost')
for r in sorted(R,key=lambda r:-r[5])[:18]: print(r[1][:36],'dated %.0f'%r[2],'due<=2028 %.0f%%'%(100*r[0]),'fv/cost %.3f'%r[4],'weak near-due %.1f%% of book'%(100*r[5]))
# borrowers: due by 12/2027, aggregated across filers by key, marked <85, exclude tiny
G=C.defaultdict(lambda:[0,0,set(),set(),''])
for c in Z:
    if c not in s1: continue
    for i,x in Z[c].items():
        if (c,i) in j1 or isjv(i) or not x['mat'] or not '2026-10'<=x['mat'][:7]<='2027-12' or v(x)<=0: continue
        g=G[bk(i)]; g[0]+=v(x); g[1]+=x['fv']; g[2].add(N1[c][:18]); g[3].add(x['mat'][:7]); g[4]=i[:50]
print('borrowers due by 12/2027, cost>60M, FV/cost<.85'); tot=sum(g[0] for g in G.values()); weak=sum(g[0] for g in G.values() if g[1]<.85*g[0]); print('total %.1f weak<85 %.1f'%(tot/1e9,weak/1e9), 'weak<90 %.1f'%(sum(g[0] for g in G.values() if g[1]<.9*g[0])/1e9))
for g in sorted([g for g in G.values() if g[0]>5e7 and g[1]<.85*g[0]],key=lambda g:-g[0])[:22]: print('%.0f'%(g[0]/1e6),'fv/cost %.2f'%(g[1]/g[0]),g[4],sorted(g[3]),sorted(g[2])[:5])
