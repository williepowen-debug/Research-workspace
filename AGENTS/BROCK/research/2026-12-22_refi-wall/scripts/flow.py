from wall import book,isjv
import re,collections as C,pickle
SUF=re.compile(r"^(.*?\b(?:LLC|L\.L\.C\.?|Inc\.?|LP|L\.P\.?|LLP|Ltd\.?|Limited|Corp\.?|Corporation|Company|Co\.|GmbH|B\.V\.?|S\.A\.?|A/S|AB|PLC|plc|ULC|S\.à.*?l\.?|Holdings))(?=[\s,|(]|$)")
def bk(i):
    i=re.sub(r'\s+',' ',i.replace('|',',')).strip(); i=re.sub(r'^(Investment|Credit Fund|First Lien Debt|Second Lien Debt)\s*,\s*(Non-Affiliated Issuer\s*,)?\s*(First Lien Debt|Second Lien Debt)?\s*,?\s*','',i)
    m=SUF.search(i); s=(m[1] if m else i.split(',')[0]).lower()
    s=re.sub(r'\(.*?\)','',s); s=re.sub(r'\b(llc|l\.l\.c|inc|lp|l\.p|ltd|limited|corp|corporation|company|co|holdings|the)\b','',s)
    return re.sub(r'[^a-z0-9]','',s)
A,N0,s0=book('25'); Z,N1,s1=book('26'); j0,b0=pickle.load(open('jv25.pkl','rb')); j1,b1=pickle.load(open('jv26.pkl','rb'))
v=lambda x: x['cost'] if x['cost'] else x['fv']
def panel(both,skip=()):
    R={}
    for lab,B,j,lo in(('25',A,j0,'2025-10'),('26',Z,j1,'2026-10')):
        W=C.Counter();F=C.Counter()
        for c in both:
            if c in skip: continue
            for i,x in B[c].items():
                if (c,i) in j or isjv(i) or not x['mat'] or x['mat']<lo: continue
                y=min(int(x['mat'][:4]),2033); W[y]+=v(x); F[y]+=x['fv']
        R[lab]=(W,F)
    return R
def cov(B,j,c,lo):
    d=sum(x['fv'] for i,x in B[c].items() if (c,i) not in j and not isjv(i) and x['mat']>=lo); t=sum(x['fv'] for i,x in B[c].items() if (c,i) not in j and not isjv(i)); return d/t if t else 0
if __name__=='__main__':
    both=[c for c in A if c in Z and cov(A,j0,c,'2025-10')>.35 and cov(Z,j1,c,'2026-10')>.35]
    print('panel',len(both))
    for sk in((),('1803498',)):
        R=panel(both,sk)
        for lab in('25','26'):
            W,F=R[lab];T=sum(W.values()); print(lab,'skip',sk,'total %.1f'%(T/1e9),{y:(round(W[y]/1e9,1),round(100*W[y]/T,1),round(F[y]/W[y],3)) for y in sorted(W)})
    H=[c for c in both if c in s0 and c in s1]
    print('flow filers',len(H))
    G=C.Counter();det=[]
    for hor in(2026,2027):
      G=C.Counter();det=[]
      for c in H:
        a=C.defaultdict(list);z=C.defaultdict(list)
        for i,x in A[c].items():
            if x['fv'] or x['cost']: a[bk(i)].append(x)
        for i,x in Z[c].items():
            if not isjv(i) and (x['fv'] or x['cost']): z[bk(i)].append(x)
        for k,L in a.items():
            near=[x for x in L if '2025-10'<=x['mat']<=f'{hor}-12-99']
            q=sum(v(x) for x in near)
            if q<=0: continue
            G['due']+=q; G['duefv']+=sum(x['fv'] for x in near)
            if k not in z: G['gone']+=q; continue
            zn=[x for x in z[k] if x['mat'] and '2025-10'<=x['mat']<=f'{hor}-12-99']; zl=[x for x in z[k] if x['mat']>f'{hor}-12-99']
            qn=sum(v(x) for x in zn); ql=sum(v(x) for x in zl); ql0=sum(v(x) for x in L if x['mat']>f'{hor}-12-99')
            st=min(q,qn); ext=min(q-st,max(0,ql-ql0)); G['still']+=st; G['later']+=ext; G['paid_partial']+=q-st-ext
            if st: G['stillfv']+=sum(x['fv'] for x in zn)*(st/qn)
            if ext>5e7: det.append((ext,N0[c],k,ql0/1e6,ql/1e6,sorted({x['mat'] for x in near}),sorted({x['mat'] for x in zl}),round(sum(x['fv'] for x in zl)/ql,2)))
            if ext: G['laterfv']+=sum(x['fv'] for x in zl)*ext/ql
      print(hor,{k:round(x/1e9,2) for k,x in G.items()})
      for d in sorted(det,key=lambda t:-t[0])[:22]: print(' ext %.0f'%(d[0]/1e6),d[1:])
