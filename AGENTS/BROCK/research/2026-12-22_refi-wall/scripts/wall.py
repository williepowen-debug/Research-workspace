import pickle,os,collections as C
import re
JV=re.compile(r'\|\s*(?:Emerald JV LP|.*\bSLF\b.*|.*Senior Loan Fund.*)\s*\d*$|^Credit Fund \|',re.I)
def isjv(i): return bool(JV.search(i))
def book(lab):
    o,t=pickle.load(open(f'soi{lab}.pkl','rb')); B=C.defaultdict(dict); N={}
    for (c,i),d in o.items(): B[c][i]=dict(fv=d['fv'] or 0,cost=d['cost'],mat=d['mat'],pik=d['pik'],pr=d['pr'],sp=d['sp']); N[c]=d['name']
    src={}
    for c in list(B):
        fn=f'h/{lab}_{c}.pkl'
        if os.path.exists(fn):
            r=pickle.load(open(fn,'rb'))
            a=sum(x['fv'] for x in B[c].values() if x['mat']); b=sum(x['fv'] for x in r.values() if x.get('mat'))
            if b>a:
                B[c]={i:dict(fv=x['fv'],cost=x.get('cost'),mat=x.get('mat',''),pik=x.get('pik'),pr=x.get('pr'),sp=x.get('sp'),pf=x.get('pikflag')) for i,x in r.items()}; src[c]='html'
    return B,N,src
if __name__=='__main__':
    for lab in('25','26'):
        B,N,s=book(lab)
        tot=sum(x['fv'] for b in B.values() for x in b.values()); W=C.Counter();Q=C.Counter();WC=C.Counter()
        for b in B.values():
            for x in b.values():
                if x['mat']:
                    k=x['cost'] if x['cost'] is not None else x['fv']
                    y=int(x['mat'][:4]); W[y]+=x['fv']; WC[y]+=k
                    if y in(2026,2027,2028): Q[f"{y}Q{(int(x['mat'][5:7])+2)//3}"]+=k
        D=sum(W.values());DC=sum(WC.values())
        print(lab,'filers',len(B),'html',len(s),'FV all %.1f'%(tot/1e9),'FV dated %.1f cost dated %.1f'%(D/1e9,DC/1e9))
        for y in sorted(W):
            if W[y]>2e8: print(y,'cost %.1f fv %.1f  pct %.1f  fv/cost %.3f'%(WC[y]/1e9,W[y]/1e9,100*WC[y]/DC,W[y]/WC[y]))
        print({k:round(v/1e9,1) for k,v in sorted(Q.items())})
