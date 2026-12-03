"""US bank-stock portfolio, 1926-2026: 30%+ drawdown episodes and NBER recession overlap.

DEWEY, 2026-12-03, Will-directed follow-up to KRE Track B (output/2026-12-03_kre-bank-stocks-as-warning-signal-literature.md).
Descriptive only: it lists the episodes and validates the proxy against KRE. It does NOT compute
conditional forward odds (e.g. "after a 14% fall, how often 30%?"): that is a test, and KREW defines tests
before reading outcomes.

Inputs (all in this folder except KRE):
  ind49d.zip   Ken French Data Library, 49_Industry_Portfolios_daily_CSV.zip (CRSP, file says "202609"), pulled 2026-12-03
               https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/49_Industry_Portfolios_daily_CSV.zip
  USREC.csv    FRED USREC (NBER recession indicator, monthly), via scripts/fred_pull.py USREC --all --csv
  KRE          AGENTS/KREW/collection/prices/KRE.csv (Yahoo, unadjusted close; read only)
Run: .venv/bin/python -I AGENTS/DEWEY/research/2026-12-03_bank-portfolio-long-history/build.py  (from repo root)
"""
import csv, io, math, os, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
THR = 0.30


def load_ff():
    z = zipfile.ZipFile(os.path.join(HERE, 'ind49d.zip'))
    name = [n for n in z.namelist() if n.lower().endswith('.csv')][0]
    lines = z.read(name).decode('latin-1').splitlines()
    out, sec, cols = {}, None, None
    for ln in lines:
        s = ln.strip()
        if 'Average Value Weighted Returns -- Daily' in s:
            sec, cols = 'VW', None; continue
        if 'Average Equal Weighted Returns -- Daily' in s:
            sec, cols = 'EW', None; continue
        if s.startswith('Number of Firms') or s.startswith('Average Firm Size') or (s and 'Returns' in s and '--' in s and sec):
            if 'Value Weighted' not in s and 'Equal Weighted' not in s:
                sec = None
            continue
        if sec and s.startswith(','):
            cols = [c.strip() for c in s.split(',')]; continue
        if sec and cols and s[:8].isdigit():
            parts = [p.strip() for p in s.split(',')]
            v = float(parts[cols.index('Banks')])
            if v > -99:
                out.setdefault(sec, []).append((parts[0], v / 100.0))
    return out


def index_levels(rets):
    lvl, out = 1.0, []
    for d, r in rets:
        lvl *= 1 + r
        out.append((d, lvl))
    return out


def episodes(levels):
    """First close THR under the running peak starts an episode; the first close back at that peak ends it."""
    peak, pk, inep, eps = levels[0][1], levels[0][0], False, []
    for d, x in levels:
        if not inep:
            if x > peak:
                peak, pk = x, d
            elif x <= peak * (1 - THR):
                inep, trig, low = True, d, (x, d)
        else:
            if x < low[0]:
                low = (x, d)
            if x >= peak:
                eps.append(dict(peak=pk, trigger=trig, low=low[1], depth=low[0] / peak - 1, recovered=d))
                inep, peak, pk = False, x, d
    if inep:
        eps.append(dict(peak=pk, trigger=trig, low=low[1], depth=low[0] / peak - 1, recovered='open'))
    return eps


def load_usrec():
    rec = {}
    for r in csv.DictReader(open(os.path.join(HERE, 'USREC.csv'))):
        rec[r['date'][:7]] = int(float(r['value']))
    return rec


def months(ym, k):
    y, m = int(ym[:4]), int(ym[5:7])
    m0 = y * 12 + (m - 1) + k
    return '%04d-%02d' % (m0 // 12, m0 % 12 + 1)


def rec_note(rec, trig):
    ym = trig[:4] + '-' + trig[4:6]
    during = rec.get(ym, 0) == 1
    start_after = next((k for k in range(1, 25) if rec.get(months(ym, k), 0) == 1 and rec.get(months(ym, k - 1), 0) == 0), None)
    start_before = next((k for k in range(0, 25) if rec.get(months(ym, -k), 0) == 1 and rec.get(months(ym, -k - 1), 0) == 0), None)
    if during:
        return 'in recession (began %d mo before trigger)' % start_before if start_before is not None else 'in recession'
    if start_after is not None:
        return 'recession began %d mo after trigger' % start_after
    return 'no recession within 24 mo'


def kre_check(ff):
    kre = list(csv.DictReader(open(os.path.join(ROOT, 'AGENTS/KREW/collection/prices/KRE.csv'))))
    kc = {r['Date'].replace('-', ''): float(r['Close']) for r in kre}
    kd = sorted(kc)
    kr = {kd[i]: kc[kd[i]] / kc[kd[i - 1]] - 1 for i in range(1, len(kd))}
    res = {}
    for sec in ('EW', 'VW'):
        pairs = [(kr[d], r) for d, r in ff[sec] if d in kr]
        n = len(pairs)
        mx = sum(a for a, _ in pairs) / n; my = sum(b for _, b in pairs) / n
        cov = sum((a - mx) * (b - my) for a, b in pairs)
        vx = sum((a - mx) ** 2 for a, _ in pairs); vy = sum((b - my) ** 2 for _, b in pairs)
        res[sec] = (n, cov / math.sqrt(vx * vy), pairs and min(d for d, _ in ff[sec] if d in kr), max(d for d, _ in ff[sec] if d in kr))
    return res


def main():
    ff = load_ff()
    rec = load_usrec()
    lines = []
    for sec in ('EW', 'VW'):
        r = ff[sec]
        lines.append('== Banks %s: %d days, %s to %s' % (sec, len(r), r[0][0], r[-1][0]))
    for sec, (n, rho, a, b) in kre_check(ff).items():
        lines.append('KRE daily-return correlation with Banks %s: %.3f (n=%d, %s to %s; KRE price-only, FF total return)' % (sec, rho, n, a, b))
    for sec in ('EW', 'VW'):
        lv = index_levels(ff[sec])
        eps = episodes(lv)
        lines.append('')
        lines.append('== Banks %s: %d episodes of a %d%%+ fall (peak -> first close %d%% under -> low -> back at peak)' % (sec, len(eps), THR * 100, THR * 100))
        for e in eps:
            lines.append('peak %s | trigger %s | low %s %.1f%% | recovered %s | %s' % (
                e['peak'], e['trigger'], e['low'], 100 * e['depth'], e['recovered'], rec_note(rec, e['trigger'])))
        last_d, last = lv[-1]
        hi = max(x for d, x in lv[-252:])
        lines.append('last day %s: %.1f%% under its 252-session high' % (last_d, 100 * (last / hi - 1)))
    # Every NBER recession since the data start: was there a 30%+ fall triggered from 12 months before its start to 6 months after its end?
    ks = sorted(rec)
    starts = [ks[i] for i in range(1, len(ks)) if rec[ks[i]] == 1 and rec[ks[i - 1]] == 0 and ks[i] >= '1926-07']
    ends = [ks[i - 1] for i in range(1, len(ks)) if rec[ks[i]] == 0 and rec[ks[i - 1]] == 1]
    mo = lambda ym: int(ym[:4]) * 12 + int(ym[5:7])
    trig = {sec: [e['trigger'][:4] + '-' + e['trigger'][4:6] for e in episodes(index_levels(ff[sec]))] for sec in ('EW', 'VW')}
    lines.append('')
    lines.append('== NBER recessions (start | end | 30% fall triggered from 12 mo before start to 6 mo after end)')
    for s in starts:
        e = next(x for x in ends if x >= s)
        cells = []
        for sec in ('EW', 'VW'):
            hit = [t for t in trig[sec] if mo(s) - 12 <= mo(t) <= mo(e) + 6]
            cells.append('%s:%s' % (sec, ','.join(hit) if hit else 'NONE'))
        lines.append('%s | %s | %s' % (s, e, ' | '.join(cells)))
    txt = '\n'.join(lines)
    open(os.path.join(HERE, 'RESULT.txt'), 'w').write(txt + '\n')
    print(txt)


if __name__ == '__main__':
    main()
