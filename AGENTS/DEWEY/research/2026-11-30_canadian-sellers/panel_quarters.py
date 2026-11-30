"""Quarterly split of qualified exits (roll y-1 owner, changed by roll y) by sale quarter; CAN vs ALL. Usage: python3 -I panel_quarters.py PICKLE"""
import pickle, sys, collections
rolls, sales = pickle.load(open(sys.argv[1],'rb')); Y = sorted(rolls)
for y in Y[1:]:
    a, b = rolls[y-1], rolls[y]; st = collections.Counter(); ex = collections.Counter()
    for s, (tk, o, g, jv, hm) in a.items():
        st[o] += 1; st['ALL'] += 1
        if s not in b or (tk & b[s][0]): continue
        q = [v for v in sales.get(s, {}).values() if v[2] in ('01','02') and v[3] >= 10000 and ((v[0]==y-1 and v[1]>=10) or (v[0]==y and 1<=v[1]<=9))]
        if not q: continue
        v = min(q); qq = f'{v[0]}Q{(v[1]-1)//3+1}'
        ex[(qq,o)] += 1; ex[(qq,'ALL')] += 1
    for qq in sorted({k[0] for k in ex}):
        c = ex[(qq,'CAN')]/st['CAN']; al = ex[(qq,'ALL')]/st['ALL']
        print(qq, ex[(qq,'CAN')], round(100*c,2), round(100*al,2), 'ratio', round(c/al,2))
