"""Tables and pre-registered verdict from collier_oos.py output (PREREG_COLLIER.md; parent PREREG.md bases and rule).
Usage: python3 -I collier_tables.py collier_oos.json > tables.txt ; writes summary to stdout as text, JSON summary to argv[2] if given."""
import json, sys, math
d = json.load(open(sys.argv[1])); P = d['periods']
def c(y, k, g='*'):
    s = P[str(y)]['stock'].get(f'{k}|{g}', 0); x = P[str(y)]['exits'].get(f'{k}|{g}', 0)
    return s, x, (x / s if s else float('nan'))
def cell(y, k, g='*'):
    s, x, r = c(y, k, g); return f'{s:,} / {x:,} / {100*r:.2f}%' if s else 'NOT AVAILABLE'
Y = range(2017, 2027); out = {}
print('# Collier: stock at period start / qualified exits / rate (period y = Oct y-1 .. Sep y)')
for g, lab in (('*', 'all residential'), ('condo', 'condos'), ('sf', 'houses')):
    print(f'\n## {lab}\n| Period | CAN | FOR | USOOS | FLNH | NONHM | ALL | CAN/USOOS |\n|---|---|---|---|---|---|---|---:|')
    for y in Y:
        rc = c(y, 'CAN', g)[2]; ru = c(y, 'USOOS', g)[2]
        print(f'| Oct {y-1}-Sep {y} | ' + ' | '.join(cell(y, k, g) for k in ('CAN', 'FOR', 'USOOS', 'FLNH', 'NONHM', 'ALL')) + f' | {rc/ru:.2f} |')
for suffix, lab in (('', 'all owners'), ('~P', 'companies dropped')):
    print(f'\n## Verdict ({lab})\n| Period | Base | D | L_US | Reading | Excess simple | ± | Excess base-adj | Stratified expected CAN | Stratified excess |\n|---|---|---:|---:|---|---:|---:|---:|---:|---:|')
    for base_lab, base in (('2020-24 main', range(2020, 2025)), ('2023-24 post-boom', (2023, 2024))):
        Rb = sum(c(b, 'CAN' + suffix)[2] / c(b, 'USOOS' + suffix)[2] for b in base) / len(base)
        Ub = sum(c(b, 'USOOS' + suffix)[2] for b in base) / len(base)
        for y in (2025, 2026):
            sC, xC, rC = c(y, 'CAN' + suffix); sU, xU, rU = c(y, 'USOOS' + suffix)
            D = (rC / rU) / Rb; L = rU / Ub
            rd = 'Canadian-specific' if (D >= 1.30 and L <= 1.15) else ('Absentee-wide' if D < 1.15 else 'Mixed')
            simple = xC - sC * rU; adj = xC - sC * rU * Rb; band = 1.96 * math.sqrt(xC)
            e = P[str(y)]['can_expected_at_usoos_stratum_rates'] if not suffix else None
            st = f"{e['full']} | {xC - e['full']:.0f}" if e else 'n/a | n/a'
            print(f'| {y} | {base_lab} | {D:.3f} | {L:.2f} | {rd} | {simple:.0f} | {band:.0f} | {adj:.0f} | {st} |')
            out[f'{lab}|{y}|{base_lab}'] = dict(D=round(D, 3), L_US=round(L, 3), reading=rd, excess_simple=round(simple, 1), band=round(band, 1), excess_adj=round(adj, 1), Rb=round(Rb, 4), stratified=e)
print('\n## Stratified expectation detail (CAN at USOOS rates of ZIP x use x value tercile)')
for y in Y: print(y, P[str(y)]['can_expected_at_usoos_stratum_rates'])
print('\n## USOOS by origin state (all residential), states >= 4% of USOOS stock at period 2024 start')
tot = c(2024, 'USOOS')[0]
sts = sorted([k[3:-2] for k in P['2024']['stock'] if k.startswith('ST:') and k.endswith('|*') and '~P' not in k], key=lambda s: -c(2024, 'ST:' + s)[0])
named = ['NY', 'OH', 'MI', 'IL', 'MN']; pick = named + [s for s in sts if s not in named and c(2024, 'ST:' + s)[0] >= 0.04 * tot]
print('| State | 2023 | 2024 | 2025 | 2026 |\n|---|---|---|---|---|')
for s in pick + ['USOOS_MWNE', 'USOOS_SW', 'CAN']:
    k = s if s.startswith('USOOS') or s == 'CAN' else 'ST:' + s
    print(f'| {s} | ' + ' | '.join(cell(y, k) for y in (2023, 2024, 2025, 2026)) + ' |')
print('\n## Check 1: 11/30 calendar-year reproduction (CAN stock Jan 1 / qualified sales by CAN sellers, per deed)')
for t, v in d['calendar_repro_can'].items(): print(t, v)
print('\n## Check 2: calibration, latest-deed group -> current-owner group (parcels whose current owner shares a name token with the latest buyer)')
cal = d['calib_lastdeed_vs_current_owner']
for k in sorted(cal, key=lambda k: -cal[k]): print(k, cal[k])
print('\nmeta', {k: d[k] for k in ('n_res_parcels', 'n_with_deeds', 'hm_years', 'multi_row_deeds')})
if len(sys.argv) > 2: json.dump(out, open(sys.argv[2], 'w'), indent=1)
