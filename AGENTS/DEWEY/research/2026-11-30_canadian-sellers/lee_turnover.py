"""Lee panel step 2: exits by owner origin between consecutive rolls (owner snapshot ~mid-September each roll year,
measured in lee_panel.timing.json). Interval y = sales dated Oct (y-1) .. Sep (y).
Usage: python3 -I lee_turnover.py PICKLE OUT.json"""
import pickle, sys, json, collections, statistics
rolls, sales = pickle.load(open(sys.argv[1],'rb'))
Y = sorted(rolls); out = {}
def med(v): return {'n':len(v),'median':round(statistics.median(v),4),'p25':round(statistics.quantiles(v,n=4)[0],4),'p75':round(statistics.quantiles(v,n=4)[2],4)} if len(v)>=4 else {'n':len(v)}
for y in Y[1:]:
    a, b = rolls[y-1], rolls[y]
    st = collections.Counter(); ex = collections.Counter(); exq = collections.Counter(); buy = collections.Counter(); ratio = collections.defaultdict(list)
    for s, (tk, o, g, jv, hm) in a.items():
        cls = [o, 'ALL'] + (['NONHM'] if not hm else [])
        for c in cls:
            for gg in (g, '*'): st[(c, gg)] += 1
        if s not in b: continue
        if tk & b[s][0]: continue  # same owner (shared name token)
        win = [v for v in sales.get(s, {}).values() if ((v[0] == y-1 and v[1] >= 10) or (v[0] == y and 1 <= v[1] <= 9))]
        if not win: continue
        q = [v for v in win if v[2] in ('01','02') and v[3] >= 10000]
        for c in cls:
            for gg in (g, '*'):
                ex[(c, gg)] += 1
                if q:
                    exq[(c, gg)] += 1
                    if jv > 0: ratio[(c, gg)].append(max(v[3] for v in q)/jv)
        if q: buy[(o, b[s][1])] += 1
    out[y] = {'window': f'{y-1}-10..{y}-09', 'stock': {f'{c}|{g}':v for (c,g),v in st.items()}, 'exits_any_sale': {f'{c}|{g}':v for (c,g),v in ex.items()},
              'exits_qualified': {f'{c}|{g}':v for (c,g),v in exq.items()}, 'buyer_origin_by_seller_origin_q': {f'{c}>{d}':v for (c,d),v in buy.items()},
              'price_to_prior_roll_jv_q': {f'{c}|{g}':med(v) for (c,g),v in ratio.items()}}
json.dump(out, open(sys.argv[2],'w'), indent=0)
print('interval | CAN stock | CAN q exits | rate | ALL stock | ALL q | rate | ratio | NONHM rate | FOR rate | CAN any-sale exits rate')
for y in Y[1:]:
    o = out[y]; S=o['stock']; E=o['exits_qualified']; A=o['exits_any_sale']
    for g in ['*','condo','sf']:
        cs=S.get(f'CAN|{g}',0); cq=E.get(f'CAN|{g}',0); al=S.get(f'ALL|{g}',0); aq=E.get(f'ALL|{g}',0); nh=S.get(f'NONHM|{g}',0); nq=E.get(f'NONHM|{g}',0); fs=S.get(f'FOR|{g}',0); fq=E.get(f'FOR|{g}',0)
        print(o['window'], g, cs, cq, round(100*cq/cs,2), al, aq, round(100*aq/al,2), round((cq/cs)/(aq/al),2), round(100*nq/nh,2), round(100*fq/fs,2) if fs else '-', round(100*A.get(f'CAN|{g}',0)/cs,2))
