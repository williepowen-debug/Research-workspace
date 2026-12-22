import pickle,csv
from htm import parse
u={r['cik']:r['inlineurl'] for r in csv.DictReader(open('x2026_10/datasets/sub.tsv',encoding='utf8'),delimiter='\t')}
for c in('1287750','1280784'):
    r,tf,n=parse(u[c],'2026-09-30'); pickle.dump(r,open(f'h/26_{c}.pkl','wb')); print(c,len(r),tf/1e6,sum(q['fv'] for q in r.values() if q.get('mat'))/1e6)
