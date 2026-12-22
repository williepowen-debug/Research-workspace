import csv,re,collections as C
sub={}
for z in('2026_11','2026_10'):
    for r in csv.DictReader(open(f'x{z}/datasets/sub.tsv',encoding='utf8'),delimiter='\t'):
        if r['period']=='20260930' and r['form'].startswith('10-'): sub[r['adsh']]=(r['cik'],r['name'])
W={'Twenty':20,'Thirty':30,'Forty':40,'One':1,'Two':2,'Three':3,'Four':4,'Five':5,'Six':6,'Seven':7,'Eight':8,'Nine':9}
def yr(m):
    x=re.search(r'TwoThousand(?:And)?(Twenty|Thirty|Forty)(One|Two|Three|Four|Five|Six|Seven|Eight|Nine)?',m)
    if x: return 2000+W[x[1]]+W.get(x[2],0)
    y=[int(q) for q in re.findall(r'20[2-6]\d',m) if 2026<=int(q)<=2062]
    return y[0] if y else None
BAD=re.compile(r'CLO|Class|Securiti[sz]|LenderFinance|StaticDebt|DebtMember|Tranche[A-Z]?Loan|Credit(?:Facility|Agreement)|Funding',re.I)
pick=re.compile(r'(?:DebtInstrumentAxis|LongTermDebtTypeAxis|LongtermDebtTypeAxis)\([^)]*\)=([^;(]+)')
A=C.defaultdict(lambda:C.defaultdict(dict)); R=C.defaultdict(list)
for z in('2026_11','2026_10'):
    for l in open(f'nd_{z}.tsv',encoding='utf8',errors='replace'):
        p=l.rstrip('\n').split('\t')
        if len(p)<9 or p[0] not in sub: continue
        ks=[q for q in pick.findall(p[6]) if re.search('Note|Bond|Debenture|Convertible',q)]
        ks.sort(key=lambda q:yr(q) is None); k=[None,ks[0]] if ks else None
        if not k or not 1 or BAD.search(k[1]): continue
        try: v=float(p[8])
        except: continue
        n=sub[p[0]]
        if p[1]=='DebtInstrumentInterestRateStatedPercentage': R[(n,k[1])].append(v)
        if p[3]=='20260930' and p[4]=='0' and p[1] in('DebtInstrumentFaceAmount','DebtInstrumentCarryingAmount','LongTermDebtPrincipal','LongTermDebt','LongTermDebtGross','DebtInstrumentFaceAmountOutstanding'): A[n][k[1]][p[1]]=max(v,A[n][k[1]].get(p[1],0))
Y=C.Counter();L=C.defaultdict(list);CP=C.defaultdict(list);noy=0
for n,D in A.items():
    for m,x in D.items():
        v=x.get('DebtInstrumentCarryingAmount') or x.get('LongTermDebtPrincipal') or x.get('LongTermDebtGross') or x.get('DebtInstrumentFaceAmount') or x.get('LongTermDebt') or 0
        y=yr(m)
        if v<=0: continue
        if v>4e9: print('BIG',n,m,v); continue
        if not y: noy+=v; continue
        Y[y]+=v; L[y].append((v/1e6,n[1][:26],m,R.get((n,m),[None])[-1]))
        c=R.get((n,m)); 
        if c and .01<c[-1]<.15: CP[y].append((c[-1],v))
print('filers',len({n for n in A}),'total %.1f noyear %.1f'%(sum(Y.values())/1e9,noy/1e9))
for y in sorted(Y): 
    c=CP[y]; print(y,round(Y[y]/1e9,2),len(L[y]),'cpn %.2f%% on %.1f'%(100*sum(a*b for a,b in c)/sum(b for _,b in c),sum(b for _,b in c)/1e9) if c else '')
for y in(2026,2027,2028):
    B=C.Counter()
    for v,n,m,c in L[y]: B[n]+=v
    print(y,[(k,round(v)) for k,v in B.most_common(22)])
for y in(2027,): 
    for t in sorted(L[y],reverse=True)[:40]: print(y,round(t[0]),*t[1:])
import pickle; pickle.dump((dict(L),dict(Y)),open('own2.pkl','wb'))
