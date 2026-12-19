"""Bond-level read of the BondBloxx CCC fund (XCCC), issuer prices, 12/15 -> 12/17. The 12/02 file holds NO prices, so it gives membership only."""
import json,statistics as st,collections
R='AGENTS/LIQUID/research/'
def load(f):
    d=json.load(open(R+f)); rows=d if isinstance(d,list) else d.get('rows') or d
    return {r[1]:r for r in rows if len(str(r[1]))==9 and isinstance(r[2],(int,float))}
F={'12/15':'2026-12-16_due-row/xccc_rows_2026-12-15.json','12/17':'2026-12-18_due-row/xccc_rows_latest.json'}
S={k:load(v) for k,v in F.items()}
for k,v in S.items(): print(k,len(v),'bonds, weight sum %.3f'%sum(r[4] for r in v.values()), list(v.values())[0])
def w(r): return r[4]
for a,b in (('12/15','12/17'),):
    A,B=S[a],S[b]; c=[x for x in A if x in B]
    ch=[(B[x][2]-A[x][2],(B[x][2]/A[x][2]-1)*100,w(A[x]),A[x][2],A[x][3],A[x][0]) for x in c]
    W=sum(z[2] for z in ch); wr=sum(z[1]*z[2] for z in ch)/W
    rets=sorted(z[1] for z in ch); n=len(rets)
    print(f'\n== {a}->{b}: {n} matched; left {len(A)-n}, joined {len(B)-n}')
    print('weighted %.2f%% | equal %.2f%% | median %.2f%% | p10 %.2f p90 %.2f | up %d down %d'%(wr,sum(rets)/n,st.median(rets),rets[n//10],rets[-n//10],sum(x>0 for x in rets),sum(x<0 for x in rets)))
    print('unchanged |dP|<0.005: %d ; <0.05: %d ; <0.10: %d'%tuple(sum(abs(z[0])<t for z in ch) for t in (.005,.05,.1)))
    s=sorted(ch,key=lambda z:z[4])
    for lab,q in (('smallest third',s[:n//3]),('middle',s[n//3:2*n//3]),('largest third',s[2*n//3:])): print(' ',lab,'median %.2f%%  median |move| %.2f'%(st.median(z[1] for z in q),st.median(abs(z[1]) for z in q)))
    for lab,lo,hi in (('price<70',0,70),('70-90',70,90),('90-100',90,100),('>=100',100,999)):
        q=[z for z in ch if lo<=z[3]<hi]
        if q: print('  %-9s n %3d wt %.1f%% weighted %.2f%% median %.2f%%'%(lab,len(q),sum(z[2] for z in q)/W*100,sum(z[1]*z[2] for z in q)/sum(z[2] for z in q),st.median(z[1] for z in q)))
    con=sorted(ch,key=lambda z:z[1]*z[2])
    print('  worst',[(z[5][:22].strip(),round(z[3],1),round(z[1],1),round(z[1]*z[2]/W,3)) for z in con[:7]])
    print('  best ',[(z[5][:22].strip(),round(z[3],1),round(z[1],1),round(z[1]*z[2]/W,3)) for z in con[-7:]])
    print('  weighted without 5 worst and 5 best %.2f%%'%(sum(z[1]*z[2] for z in con[5:-5])/sum(z[2] for z in con[5:-5])))
    print('  left:',[A[x][0][:24] for x in A if x not in B][:12]); print('  joined:',[B[x][0][:24] for x in B if x not in A][:12])

o=json.load(open(R+'2026-12-03_xccc/xccc_rows_2026-12-02.json')); O={r[1]:r for r in o if len(r[1])==9}; N=S['12/15']
print('\nmembership 12/02 -> 12/15: left',[(O[x][0][:24],O[x][3]) for x in O if x not in N],'joined',[(N[x][0][:24],N[x][4]) for x in N if x not in O])
