"""Year and trailing-twelve-month tables from the monthly csv written by aggregate.py.
usage: python3 -I tables.py <monthly.csv>   (prints markdown tables)
"""
import csv, sys, collections
rows = list(csv.DictReader(open(sys.argv[1])))
C = collections.Counter()
for r in rows: C[(r['month'], r['series'], r['developer'], r['stage'], r['kind'])] += int(r['count_distinct_units'])
months = sorted({r['month'] for r in rows})
MAIN = ['DISNEY', 'MVW_VISTANA_SHERATON', 'MVW_HYATT', 'SAME_TRUSTEE_AFFIL_UNKNOWN', 'HOLIDAY_INN_CLUB']
def val(m, dev, stage, kind, series='TRUSTEE'):
    if dev == 'ALL_OTHERS':  # every non-Disney unit; court series excludes UNMATCHED_TIMESHARE (checked: mostly home-mortgage cases)
        return sum(v for k, v in C.items() if k[0] == m and k[1] == series and k[3] == stage and (kind == '*' or k[4] == kind) and not k[2].startswith('DISNEY') and k[2] != 'UNMATCHED_TIMESHARE')
    if dev == 'ALL_OTHERS_EX_HIC':
        return sum(v for k, v in C.items() if k[0] == m and k[1] == series and k[3] == stage and (kind == '*' or k[4] == kind) and not k[2].startswith('DISNEY') and k[2] != 'HOLIDAY_INN_CLUB')
    return sum(v for k, v in C.items() if k[0] == m and k[1] == series and k[2] == dev and k[3] == stage and (kind == '*' or k[4] == kind))
def span(a, b): return [m for m in all_months if a <= m <= b]
def ym_add(m, n):
    y, mo = int(m[:4]), int(m[5:]); t = y * 12 + mo - 1 + n; return f"{t // 12}-{t % 12 + 1:02d}"
all_months = []
m = '2022-01'
while m <= '2026-12': all_months.append(m); m = ym_add(m, 1)
def tot(dev, stage, kind, a, b, series='TRUSTEE'): return sum(val(m, dev, stage, kind, series) for m in span(a, b))
def pct(x, y): return 'n/a' if y == 0 else f"{(x / y - 1) * 100:+.0f}%"
DEVS = MAIN + ['ALL_OTHERS', 'ALL_OTHERS_EX_HIC']
TYPES = [('SALE_NOTICE', 'MORTGAGE', 'Loan notices of sale'), ('SALE_NOTICE', 'DUES_LIEN', 'Dues notices of sale'),
         ('DEFAULT_NOTICE', 'MORTGAGE', 'Loan default notices'), ('DEFAULT_NOTICE', 'DUES_LIEN', 'Dues default notices'),
         ('SALE_NOTICE', '*', 'All notices of sale (incl. kind not classed)'), ('DEFAULT_NOTICE', '*', 'All default notices (incl. kind not classed)')]
years = [(str(y), f"{y}-01", f"{y}-12") for y in range(2022, 2027)]
first = months[0]
for stage, kind, lab in TYPES:
    print(f"\n#### {lab}, calendar year (2026 = issues to 11 December)\n")
    print('| Developer | ' + ' | '.join(y for y, _, _ in years) + ' | 2025 vs 2024 | Jan-Nov 2026 vs Jan-Nov 2025 |')
    print('|---|' + '---|' * (len(years) + 2))
    for d in DEVS:
        cells = [str(tot(d, stage, kind, a, b)) if a >= first[:4] + '-01' or True else '' for _, a, b in years]
        print(f"| {d} | " + ' | '.join(cells) + f" | {pct(tot(d, stage, kind, '2025-01', '2025-12'), tot(d, stage, kind, '2024-01', '2024-12'))} | {pct(tot(d, stage, kind, '2026-01', '2026-11'), tot(d, stage, kind, '2025-01', '2025-11'))} |")
ends = ['2026-06', '2026-07', '2026-08', '2026-09', '2026-10', '2026-11']
for stage, kind, lab in TYPES[:4]:
    print(f"\n#### {lab}, trailing 12 months to each end month, and change on the same 12 months a year earlier\n")
    print('| Developer | ' + ' | '.join(ends) + ' |')
    print('|---|' + '---|' * len(ends))
    for d in DEVS:
        cells = []
        for e in ends:
            cur = tot(d, stage, kind, ym_add(e, -11), e); prv = tot(d, stage, kind, ym_add(e, -23), ym_add(e, -12))
            cells.append(f"{cur} ({pct(cur, prv)})")
        print(f"| {d} | " + ' | '.join(cells) + ' |')
print("\n#### Disney share of all trustee units in the paper (Disney / (Disney + ALL_OTHERS)), by year\n")
print('| Type | ' + ' | '.join(y for y, _, _ in years) + ' |'); print('|---|' + '---|' * len(years))
for stage, kind, lab in TYPES[:4]:
    cells = []
    for _, a, b in years:
        dsn = tot('DISNEY', stage, kind, a, b); oth = tot('ALL_OTHERS', stage, kind, a, b)
        cells.append('n/a' if dsn + oth == 0 else f"{dsn / (dsn + oth) * 100:.1f}%")
    print(f"| {lab} | " + ' | '.join(cells) + ' |')
print("\n#### Court (judicial) notices naming a timeshare plaintiff, calendar year, loan and dues together\n")
print('| Developer | Stage | ' + ' | '.join(y for y, _, _ in years) + ' |'); print('|---|---|' + '---|' * len(years))
for d in MAIN + ['UNMATCHED_TIMESHARE', 'ALL_OTHERS']:
    for st in ['J_SALE', 'J_ACTION']:
        print(f"| {d} | {st} | " + ' | '.join(str(tot(d, st, 'ALL', a, b, 'COURT')) for _, a, b in years) + ' |')
print("\n#### Two-year blocks (smooths each lender's batch timing): calendar 2024+2025 vs 2022+2023, and 24 months to Nov 2026 vs the 24 months before\n")
print('| Developer | Type | 2022+2023 | 2024+2025 | change | Dec 2022-Nov 2024 | Dec 2024-Nov 2026 | change |'); print('|---|---|---|---|---|---|---|---|')
for d in DEVS:
    for stage, kind, lab in TYPES[:4]:
        a = tot(d, stage, kind, '2022-01', '2023-12'); b = tot(d, stage, kind, '2024-01', '2025-12')
        c_ = tot(d, stage, kind, '2022-12', '2024-11'); e = tot(d, stage, kind, '2024-12', '2026-11')
        print(f"| {d} | {lab} | {a} | {b} | {pct(b, a)} | {c_} | {e} | {pct(e, c_)} |")
print("\n#### Vistana/Sheraton group: trustee dues notices of sale plus court notices of sale (court units are notices, not contracts)\n")
print('| Year | Trustee dues sale units | Court notices of sale | Sum |'); print('|---|---|---|---|')
for y, a, b in years:
    t1 = tot('MVW_VISTANA_SHERATON', 'SALE_NOTICE', 'DUES_LIEN', a, b); t2 = tot('MVW_VISTANA_SHERATON', 'J_SALE', 'ALL', a, b, 'COURT')
    print(f"| {y} | {t1} | {t2} | {t1 + t2} |")
