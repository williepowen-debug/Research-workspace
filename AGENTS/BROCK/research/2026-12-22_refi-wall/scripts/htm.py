import csv,sys,re,os,pickle,html,collections as C
from sec import get
csv.field_size_limit(10**9)
N=int(sys.argv[1]) if len(sys.argv)>1 else 0
CT=re.compile(r'<xbrli:context\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</xbrli:context>',re.S)
INS=re.compile(r'<xbrli:instant>\s*([\d-]+)'); TM=re.compile(r'InvestmentIdentifierAxis"[^>]*>(.*?)</xbrldi:(?:typed|explicit)Member>',re.S)
FX=re.compile(r'<ix:nonFraction\b([^>]*)>(.*?)</ix:nonFraction>',re.S)
DT=re.compile(r'(?<![\d/])(\d{1,2})/(?:(\d{1,2})/)?(20\d\d|\d\d)(?![\d/])'); DT2=re.compile(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+(?:\d{1,2},\s*)?(20\d\d)\b')
DT3=re.compile(r'(?<!\d)(\d{1,2})-(\d{1,2})-(20\d\d)(?!\d)')
MON='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
def strip(x): return html.unescape(re.sub(r'<[^>]+>',' ',x))
def num(at,tx):
    t=re.sub(r'[^\d.]','',strip(tx))
    if not t: return 0.0
    s=re.search(r'scale="(-?\d+)"',at); v=float(t)*10**int(s[1] if s else 0)
    return -v if 'sign="-"' in at else v
def parse(url,per):
    u=url.replace('https://www.sec.gov/ix?doc=','https://www.sec.gov')
    b=get(u).decode('utf8','replace')
    ctx={}
    for i,t in CT.findall(b):
        m=INS.search(t)
        if not m or m[1]!=per: continue
        k=TM.search(t)
        if k: ctx[i]=strip(k[1]).strip()
    out={}
    tf=0
    for tr in re.split(r'<tr\b',b)[1:]:
        if 'InvestmentOwnedAtFairValue' not in tr: continue
        tr=tr.split('</tr>')[0]
        r={}
        for at,tx in FX.findall(tr):
            c=re.search(r'contextRef="([^"]+)"',at)[1]
            if c not in ctx: continue
            nm=re.search(r'name="[^":]*:([^"]+)"',at)[1]
            q=r.setdefault(c,{})
            v=num(at,tx)
            if nm=='InvestmentOwnedAtFairValue': q['fv']=v
            elif nm=='InvestmentOwnedAtCost': q['cost']=v
            elif nm=='InvestmentOwnedBalancePrincipalAmount': q['pr']=v
            elif 'PaidInKind' in nm: q['pik']=v
            elif nm.startswith('InvestmentBasisSpreadVariableRate'): q['sp']=v
        if not r: continue
        t=strip(tr); ds=[]
        for m,d,y in DT.findall(t):
            y=int(y); y+=2000 if y<100 else 0
            if 1<=int(m)<=12 and 2015<y<2070: ds.append((y,int(m)))
        for m,d,y in DT3.findall(t):
            if 1<=int(m)<=12: ds.append((int(y),int(m)))
        for m,y in DT2.findall(t): ds.append((int(y),MON.index(m)+1))
        for c,q in r.items():
            if 'fv' not in q: continue
            if ds: q['mat']='%d-%02d'%max(ds)
            q['pikflag']='PIK' in t
            out[ctx[c]]=q; tf+=q['fv']
    return out,tf,len(b)
if __name__=='__main__':
    for lab,z,per in [('26','2026_11','2026-09-30'),('25','2025q4','2025-09-30')]:
        o,t=pickle.load(open(f'soi{lab}.pkl','rb'))
        S=C.Counter();M=C.Counter();A={}
        for (c,_),d in o.items():
            S[c]+=d['fv'] or 0; A[c]=d['adsh']; 
            if d['mat']: M[c]+=d['fv'] or 0
        url={r['adsh']:(r['inlineurl'],r['name']) for r in csv.DictReader(open(f'x{z}/datasets/sub.tsv',encoding='utf8'),delimiter='\t')}
        todo=[c for c,v in S.most_common(N) if M[c]<0.8*v]
        for c in todo:
            fn=f'h/{lab}_{c}.pkl'
            if os.path.exists(fn): continue
            try:
                r,tf,n=parse(url[A[c]][0],per); pickle.dump(r,open(fn,'wb'))
                mf=sum(q['fv'] for q in r.values() if q.get('mat'))
                print(lab,c,url[A[c]][1][:30],n//10**6,'MB rows',len(r),'fv %.0f of %.0f mat %.0f'%(tf/1e6,S[c]/1e6,mf/1e6),flush=True)
            except Exception as e: print(lab,c,url.get(A[c],('?','?')),'ERR',repr(e)[:100],flush=True)
