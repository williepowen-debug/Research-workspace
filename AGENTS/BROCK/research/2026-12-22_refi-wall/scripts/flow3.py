from flow import *
import difflib
H=[c for c in A if c in Z and cov(A,j0,c,'2025-10')>.35 and cov(Z,j1,c,'2026-10')>.35 and c in s0 and c in s1]
mon=lambda m:int(m[:4])*12+int(m[5:7])
def fate(c,lo,hi):
    a=C.defaultdict(list);z=C.defaultdict(list);out=[]
    for i,x in A[c].items():
        if x['fv'] or x['cost']: a[bk(i)].append((i,x))
    for i,x in Z[c].items():
        if not isjv(i) and (x['fv'] or x['cost']): z[bk(i)].append((i,x))
    for k,L in a.items():
        near=[x for _,x in L if x['mat'] and lo<=x['mat'][:7]<=hi]; q=sum(v(x) for x in near)
        if q<=0: continue
        f0=sum(x['fv'] for x in near)/q; kk=k
        if k not in z:
            f=difflib.get_close_matches(k,list(z),1,.82); kk=f[0] if f and f[0][:5]==k[:5] else None
        if not kk: out.append((k,L[0][0][:44],q,f0,'gone',q,None)); continue
        zz=[x for _,x in z[kk]]; zn=[x for x in zz if x['mat'] and lo<=x['mat'][:7]<=hi]; zl=[x for x in zz if x['mat'] and x['mat'][:7]>hi]
        qn=sum(v(x) for x in zn);ql=sum(v(x) for x in zl);q0=sum(v(x) for _,x in L if x['mat'] and x['mat'][:7]>hi)
        st=min(q,qn);e=min(q-st,max(0,ql-q0)); r=q-st-e
        if st: out.append((k,L[0][0][:44],q,f0,'still',st,sum(x['fv'] for x in zn)/qn))
        if e:
            d=sum(mon(x['mat'])*v(x) for x in zl)/ql-sum(mon(x['mat'])*v(x) for x in near)/q
            out.append((k,L[0][0][:44],q,f0,'short' if d<=24.5 else 'long',e,sum(x['fv'] for x in zl)/ql))
        if r>0: out.append((k,L[0][0][:44],q,f0,'reduced',r,None))
    return out
if __name__=='__main__':
    AL=[(c,)+o for c in H for o in fate(c,'2025-10','2027-12')]
    T=sum(o[6] for o in AL); print('ALL due by 12/2027 at 9/30/25 %.1fB filers %d'%(T/1e9,len(H)))
    for s in('gone','reduced','long','short','still'):
        S=[o for o in AL if o[5]==s]; t=sum(o[6] for o in S); m0=sum(o[4]*o[6] for o in S)/t; m1=[(o[7],o[6]) for o in S if o[7] is not None]
        print(s,'%.2fB %.1f%% borrowers-lender pairs %d mark a yr ago %.3f'%(t/1e9,100*t/T,len(S),m0),'mark now %.3f'%(sum(a*b for a,b in m1)/sum(b for _,b in m1)) if m1 else '','| start mark<.90: %.2fB'%(sum(o[6] for o in S if o[4]<.9)/1e9),'<.95 %.2fB'%(sum(o[6] for o in S if o[4]<.95)/1e9))
    W=[o for o in AL if o[4]<.95]; TW=sum(o[6] for o in W); G=[o for o in AL if o[4]>=.95]; TG=sum(o[6] for o in G)
    for n,X,t in(('marked<95 a yr ago',W,TW),('>=95',G,TG)): print(n,'%.1fB'%(t/1e9),{s:round(100*sum(o[6] for o in X if o[5]==s)/t,1) for s in('gone','reduced','long','short','still')})
    for c in('1287750','1422183','1655888','1803498','1736035','1287032','1476765','1838126','1812554','1747777'):
        X=[o for o in AL if o[0]==c]; t=sum(o[6] for o in X)
        n27=[x for i,x in Z[c].items() if (c,i) not in j1 and not isjv(i) and x['mat'] and '2026-10'<=x['mat'][:7]<='2027-12' and v(x)>0]; q=sum(v(x) for x in n27)
        n28=sum(v(x) for i,x in Z[c].items() if (c,i) not in j1 and not isjv(i) and x['mat'][:4]=='2028' and v(x)>0)
        if t: print(N1[c][:26],'%.2fB'%(t/1e9),{s:round(100*sum(o[6] for o in X if o[5]==s)/t) for s in('gone','reduced','long','short','still')},'| now due<=2027 %.0fM fv/cost %.3f; 2028 %.0fM'%(q/1e6,sum(x['fv'] for x in n27)/q,n28/1e6))
    print('BXSL/FSK/ARCC near now'); 
    for c in('1422183','1287750','1655888'):
        for i,x in sorted(((i,x) for i,x in Z[c].items() if x['mat'] and '2026-10'<=x['mat'][:7]<='2027-12' and v(x)>3e7),key=lambda t:-v(t[1]))[:9]: print(N1[c][:12],i[:60],x['mat'],round(v(x)/1e6),round(x['fv']/v(x),2))
