from htm import parse
import csv,pickle,collections as C
from wall import book
u={r['cik']:r['inlineurl'] for r in csv.DictReader(open('x2026_11/datasets/sub.tsv',encoding='utf8'),delimiter='\t')}
o,t=pickle.load(open('soi26.pkl','rb'))
for c in('1837532','1920145','1851322'):
    r,tf,n=parse(u[c],'2026-09-30'); a=C.Counter();b=C.Counter()
    for (cc,i),d in o.items():
        if cc==c and d['mat'] and d['src']=='tag': a[d['mat'][:4]]+=(d['cost'] or d['fv'] or 0)/1e6
    for q in r.values():
        if q.get('mat'): b[q['mat'][:4]]+=(q.get('cost') or q['fv'])/1e6
    print(c,{y:(round(a[y]),round(b[y])) for y in('2026','2027','2028','2029','2031')})
