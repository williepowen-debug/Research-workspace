from flow import *
def sums(B,j,lo,cs=None):
    W=C.Counter();F=C.Counter();Q=C.Counter();S=C.defaultdict(lambda:[0,0]);n=set()
    for c in (cs or B):
        for i,x in B[c].items():
            if (c,i) in j or isjv(i) or not x['mat'] or x['mat']<lo or v(x)<=0: continue
            n.add(c); y=x['mat'][:4]; W[y]+=v(x);F[y]+=x['fv']
            if y in('2027','2028'): Q[y+'Q%d'%((int(x['mat'][5:7])+2)//3)]+=v(x)
            if x.get('sp') and .02<x['sp']<.15: S[y][0]+=x['sp']*v(x);S[y][1]+=v(x)
    return W,F,Q,S,n
for lab,B,j,lo in(('25',A,j0,'2025-10'),('26',Z,j1,'2026-10')):
    W,F,Q,S,n=sums(B,j,lo); T=sum(W.values()); print(lab,'lenders',len(n),'dated debt cost %.1f fv %.1f'%(T/1e9,sum(F.values())/1e9))
    for y in('2026','2027','2028','2029','2030','2031','2032','2033'): print(y,'%.1f'%(W[y]/1e9),'%.1f%%'%(100*W[y]/T),'fv/cost %.3f'%(F[y]/W[y]),'spread %.0f on %.1f'%(1e4*S[y][0]/S[y][1],S[y][1]/1e9))
    print({k:round(q/1e9,1) for k,q in sorted(Q.items())})
    bs=(b0 if lab=='25' else b1); print('BS FV',sum(x.get('InvestmentOwnedAtFairValue',0) for x in bs.values())/1e9,len(bs))
