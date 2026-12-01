"""Tables, excess counts and the pre-registered verdict from oos_panel.py output.
Usage: python3 -I oos_tables.py lee_oos.json charl_oos.json > tables.txt ; also writes summary JSON to argv[3] if given."""
import json, sys, math
L = json.load(open(sys.argv[1])); C = json.load(open(sys.argv[2]))
summ = {}
def cell(o, k, g='*'):
    s = o['stock'].get(f'{k}|{g}', 0); x = o['exits_qualified'].get(f'{k}|{g}', 0)
    return s, x, (100 * x / s if s else float('nan'))
def fmt(s, x, r): return f'{s:,} / {x:,} / {r:.2f}%' if s else '-'
BASES = {'lee': {'main': ['2020', '2021', '2022', '2023', '2024'], 'post-boom': ['2023', '2024']}, 'charl': {'main': ['2024']}}
for name, d in (('lee', L), ('charl', C)):
    P = d['periods']; ys = sorted(P)
    print(f'\n===== {name.upper()} =====  cells: stock / qualified sales / rate')
    for g, lab in (('*', 'all residential'), ('condo', 'condos (004)'), ('sf', 'houses (001)')):
        for suf, lab2 in (('', 'all owners'), ('~P', 'companies removed')):
            if g != '*' and suf: continue
            print(f'\n-- {lab}, {lab2}')
            print('period | ' + ' | '.join(['CAN', 'FOR', 'USOOS', 'FLNH', 'FLHM', 'NONHM', 'ALL']))
            for y in ys:
                print(P[y]['window'] + ' | ' + ' | '.join(fmt(*cell(P[y], k + suf, g)) for k in ['CAN', 'FOR', 'USOOS', 'FLNH', 'FLHM', 'NONHM', 'ALL']))
    # states
    s25 = {k.split('|')[0][3:]: v for k, v in P[ys[-2]]['stock'].items() if k.startswith('ST:') and k.endswith('|*') and '~P' not in k} if name == 'lee' else None
    if name == 'lee':
        tot = sum(s25.values()); extra = sorted([s for s, v in s25.items() if v / tot >= 0.04 and s not in ('NY', 'OH', 'MI', 'IL', 'MN')], key=lambda s: -s25[s])
        summ['lee_states_added_by_4pct_rule'] = {s: round(100 * s25[s] / tot, 1) for s in extra}
        STL = ['NY', 'OH', 'MI', 'IL', 'MN'] + extra
        print('\nstate share of Lee USOOS stock, 2024 roll (top 12):', sorted(((s, round(100 * v / tot, 1)) for s, v in s25.items()), key=lambda t: -t[1])[:12])
    else:
        STL = summ['lee_states']
    summ['lee_states'] = STL
    print('\n-- USOOS by origin state and region, all residential, all owners')
    print('period | ' + ' | '.join(STL + ['USOOS_MWNE', 'USOOS_SW']))
    for y in ys:
        print(P[y]['window'] + ' | ' + ' | '.join(fmt(*cell(P[y], ('ST:' + s) if len(s) == 2 else s)) for s in STL + ['USOOS_MWNE', 'USOOS_SW']))
    print('\n-- homestead-flagged parcels inside USOOS (stock):', {y: P[y]['stock'].get('USOOS_HM|*', 0) for y in ys})
    print('-- PO-box mailing addresses (stock, by group):', {y: P[y]['po_box_stock'] for y in ys[-2:]})
    print('-- DisasterCode counts on 2025 roll (residential):', d['disaster_code_counts_2025_roll'])
    print('\n-- damaged (DisasterCode set on 2025 roll) vs not, all residential')
    print('period | CAN#DMG | CAN#NODMG | USOOS#DMG | USOOS#NODMG | FLNH#DMG | FLNH#NODMG')
    for y in ys:
        print(P[y]['window'] + ' | ' + ' | '.join(fmt(*cell(P[y], k)) for k in ['CAN#DMG', 'CAN#NODMG', 'USOOS#DMG', 'USOOS#NODMG', 'FLNH#DMG', 'FLNH#NODMG']))
    # verdict, excess
    print('\n-- ratio CAN/USOOS, excess counts, stratified expectation')
    rows = {}
    for y in ys:
        cs, cx, cr = cell(P[y], 'CAN'); us, ux, ur = cell(P[y], 'USOOS')
        e = P[y]['can_expected_at_usoos_stratum_rates']['full']
        rows[y] = dict(window=P[y]['window'], can_stock=cs, can_sales=cx, can_rate=round(cr, 2), us_stock=us, us_sales=ux, us_rate=round(ur, 2), R=round(cr / ur, 3), R_exact=cr / ur,
                       excess_simple=round(cx - cs * ux / us, 1), us_rate_exact=ux / us, strat_expected=e, strat_ratio=round(cx / e, 3), strat_excess=round(cx - e, 1), band95=round(1.96 * math.sqrt(cx), 1))
    for bname, B in BASES[name].items():
        Rb = sum(rows[y]['R_exact'] for y in B) / len(B); USb = sum(rows[y]['us_rate_exact'] * 100 for y in B) / len(B); SRb = sum(rows[y]['strat_ratio'] for y in B) / len(B)
        for y in ys:
            if y <= max(B): continue  # verdict only for periods after the base
            r = rows[y]; D = r['R'] / Rb; LUS = r['us_rate_exact'] * 100 / USb
            v = 'Canadian-specific' if (D >= 1.30 and LUS <= 1.15) else ('absentee-wide' if D < 1.15 else 'mixed')
            r[f'base_{bname}'] = dict(R_b=round(Rb, 3), D=round(D, 4), L_US=round(LUS, 3), verdict=v, excess_base_adjusted=round(r['can_sales'] - r['can_stock'] * r['us_rate_exact'] * Rb, 1),
                                      strat_ratio_base=round(SRb, 3), strat_excess_base_adjusted=round(r['can_sales'] - r['strat_expected'] * SRb, 1))
    for y in ys: print(json.dumps(rows[y]))
    summ[name] = rows
if len(sys.argv) > 3: json.dump(summ, open(sys.argv[3], 'w'), indent=1)
