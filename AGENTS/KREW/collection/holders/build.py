#!/usr/bin/env python3
"""KREW SET 4B: build the holder tables from saved EDGAR sources only (no network).

Run from the repo root:
  .venv/bin/python -I AGENTS/KREW/collection/holders/build.py

Reads source/efts/*.json (full-text-search hits), source/tables/<period>/* (information
tables, whole or excerpt), source/cover/<period>/* (amendment cover pages). Writes
HOLDERS_2026Q3.tsv, HOLDERS_2026Q2.tsv, TOP20.tsv, OPTIONS.tsv and prints the figures
README quotes. Rule: collection/QUESTIONS.md § 4B (committed 00a192c0d6).

Line handling, decided before the tables were read:
- A KRE line is an <infoTable> whose CUSIP is 78464A698 (case and spaces ignored).
- Each filing's KRE lines are kept line by line in HOLDERS_*.tsv.
- Amendments (13F-HR/A): RESTATEMENT replaces that filer's original lines for the period;
  NEW HOLDINGS adds to them; an amendment whose type cannot be read is kept as a row but not
  counted (in_count = NO, reason given).
- Common shares = sshPrnamtType SH with no putCall. PUT and CALL lines are counted apart;
  their share figure is the underlying share count. PRN lines are kept but not counted.
- Per filer (CIK), lines that count are summed by kind (SH, PUT, CALL).
- Value units: since 2023 13F values are whole dollars. implied_price = value / shares is
  compared with KRE's close on the period date; a ratio under 0.1 is flagged
  VALUE_LOOKS_THOUSANDS. Shares are never altered; the flag is descriptive only.
"""
import csv
import gzip
import pathlib
import re
import xml.etree.ElementTree as ET
from collections import defaultdict

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / 'source'
COLL = HERE.parent
CUSIP = '78464A698'
PERIODS = {'2026-09-30': 'HOLDERS_2026Q3.tsv', '2026-06-30': 'HOLDERS_2026Q2.tsv'}
LATEST, PRIOR = '2026-09-30', '2026-06-30'


def closes():
    out = {}
    with open(COLL / 'prices' / 'KRE.csv') as f:
        for r in csv.DictReader(f):
            if r['Date'] in PERIODS:
                out[r['Date']] = float(r['Close'])
    return out


def shares_outstanding():
    out = {}
    with open(COLL / '2026-12-02_flows-history' / 'shares_daily_with_5s_change.csv') as f:
        for r in csv.DictReader(f):
            out[r['Date']] = float(r['shares'])
    return out


def hits():
    """Unique filings per period_ending from saved search pages (top level of efts/)."""
    import json
    out = {p: {} for p in PERIODS}
    for p in sorted((SRC / 'efts').glob('*.json')):
        if p.name.startswith('probe_'):
            continue
        j = json.loads(p.read_bytes())
        if 'hits' not in j:
            continue
        for h in j['hits']['hits']:
            adsh, fname = h['_id'].split(':', 1)
            s = h['_source']
            if s.get('period_ending') not in out:
                continue
            name = re.sub(r'\s*\(CIK \d+\)\s*$', '', s['display_names'][0]).strip()
            out[s['period_ending']].setdefault(adsh, {
                'adsh': adsh, 'file': fname, 'cik': s['ciks'][0], 'name': name,
                'file_date': s['file_date'], 'form': s['form']})
    return out


def local(tag):
    return tag.rsplit('}', 1)[-1]


def child(el, name):
    for c in el.iter():
        if local(c.tag) == name:
            return (c.text or '').strip()
    return ''


def kre_lines(path):
    raw = path.read_bytes()
    if path.name.endswith('.gz'):
        raw = gzip.decompress(raw)
    txt = raw.decode('utf-8', 'replace')
    out = []
    for m in re.finditer(r'<(?:\w+:)?infoTable\b[^>]*>.*?</(?:\w+:)?infoTable>', txt, re.S):
        block = m.group(0)
        # strip namespace prefixes so each block parses alone
        block = re.sub(r'<(/?)\w+:', r'<\1', block)
        block = re.sub(r'\sxmlns(:\w+)?="[^"]*"', '', block)
        try:
            el = ET.fromstring(block)
        except ET.ParseError:
            if CUSIP in block.upper():
                out.append({'parse_error': True})
            continue
        if re.sub(r'\s', '', child(el, 'cusip')).upper() != CUSIP:
            continue
        out.append({
            'nameOfIssuer': child(el, 'nameOfIssuer'), 'titleOfClass': child(el, 'titleOfClass'),
            'cusip': child(el, 'cusip'), 'value': child(el, 'value'),
            'sshPrnamt': child(el, 'sshPrnamt'), 'sshPrnamtType': child(el, 'sshPrnamtType'),
            'putCall': child(el, 'putCall').upper(), 'investmentDiscretion': child(el, 'investmentDiscretion'),
            'otherManager': child(el, 'otherManager')})
    return out


def amendment_type(period, adsh):
    p = SRC / 'cover' / period / f'{adsh}_primary_doc.xml'
    if not p.exists():
        return ''
    m = re.search(r'<(?:\w+:)?amendmentType>\s*([^<]+?)\s*<', p.read_text('utf-8', 'replace'))
    return m.group(1).upper() if m else ''


def num(s):
    try:
        return float(s.replace(',', ''))
    except (ValueError, AttributeError):
        return None


def build_period(period, filings, close):
    rows = []
    for adsh, h in sorted(filings.items(), key=lambda kv: (kv[1]['cik'], kv[1]['file_date'], kv[0])):
        cands = list((SRC / 'tables' / period).glob(f'{adsh}_{h["file"]}*'))
        if not cands:
            rows.append({**h, 'line': '', 'missing': 'TABLE_NOT_SAVED'})
            continue
        lines = kre_lines(cands[0])
        if not lines:
            rows.append({**h, 'line': '', 'missing': 'NO_KRE_LINE_PARSED', 'src': cands[0].relative_to(HERE)})
        for i, ln in enumerate(lines, 1):
            rows.append({**h, **ln, 'line': i, 'src': cands[0].relative_to(HERE)})
    # amendments
    by_cik = defaultdict(list)
    for r in rows:
        r['amendment_type'] = amendment_type(period, r['adsh']) if r['form'] == '13F-HR/A' else ''
        by_cik[r['cik']].append(r)
    for cik, rs in by_cik.items():
        restated = sorted({r['file_date'] + r['adsh'] for r in rs if r['amendment_type'] == 'RESTATEMENT'})
        last_restate = restated[-1][10:] if restated else None
        for r in rs:
            reason = ''
            if r.get('missing') or r.get('parse_error'):
                reason = r.get('missing') or 'PARSE_ERROR'
            elif r['form'] == '13F-HR/A' and r['amendment_type'] not in ('RESTATEMENT', 'NEW HOLDINGS'):
                reason = f'AMENDMENT_TYPE_UNREAD({r["amendment_type"] or "none"})'
            elif last_restate and r['adsh'] != last_restate and not (
                    r['amendment_type'] == 'NEW HOLDINGS' and r['file_date'] + r['adsh'] > restated[-1]):
                reason = f'SUPERSEDED_BY_RESTATEMENT {last_restate}'
            elif r.get('sshPrnamtType', '').upper() != 'SH':
                reason = f'NOT_SH({r.get("sshPrnamtType")})'
            r['in_count'] = 'NO' if reason else 'YES'
            r['reason'] = reason
            sh, val = num(r.get('sshPrnamt', '')), num(r.get('value', ''))
            r['kind'] = r.get('putCall') or ('SH' if r.get('sshPrnamtType', '').upper() == 'SH' else r.get('sshPrnamtType', ''))
            r['implied_price'] = f'{val / sh:.2f}' if sh and val is not None else ''
            r['value_flag'] = ('VALUE_LOOKS_THOUSANDS' if sh and val is not None and r['kind'] == 'SH'
                               and val / sh / close < 0.1 else '')
    return rows


COLS = ['filer_name', 'cik', 'accession', 'period', 'filing_date', 'form', 'amendment_type', 'line',
        'kind', 'put_call', 'shares', 'share_type', 'value_usd', 'implied_price', 'value_flag',
        'name_of_issuer', 'title_of_class', 'cusip', 'investment_discretion', 'other_manager',
        'in_count', 'reason', 'source_file']


def write_holders(path, rows, period):
    with open(path, 'w', newline='\n', encoding='utf-8') as f:
        f.write(f'# KRE (CUSIP {CUSIP}) lines in 13F information tables, period {period}. SEC EDGAR only; '
                'built by build.py from source/. One row per information-table line. shares = sshPrnamt '
                '(for PUT/CALL lines: underlying shares, not contracts). value_usd as filed. in_count YES = '
                'line counted in TOP20/OPTIONS; reason says why not. Rule: collection/QUESTIONS.md § 4B.\n')
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(COLS)
        for r in rows:
            w.writerow([r['name'], r['cik'], r['adsh'], period, r['file_date'], r['form'], r['amendment_type'],
                        r.get('line', ''), r.get('kind', ''), r.get('putCall', ''), r.get('sshPrnamt', ''),
                        r.get('sshPrnamtType', ''), r.get('value', ''), r.get('implied_price', ''),
                        r.get('value_flag', ''), r.get('nameOfIssuer', ''), r.get('titleOfClass', ''),
                        r.get('cusip', ''), r.get('investmentDiscretion', ''), r.get('otherManager', ''),
                        r['in_count'], r['reason'], r.get('src', '')])


def aggregate(rows):
    agg = defaultdict(lambda: {'SH': 0.0, 'PUT': 0.0, 'CALL': 0.0, 'SH_value': 0.0, 'PUT_value': 0.0,
                               'CALL_value': 0.0, 'name': '', 'adsh': set(), 'flags': set()})
    for r in rows:
        if r['in_count'] != 'YES' or r['kind'] not in ('SH', 'PUT', 'CALL'):
            continue
        a = agg[r['cik']]
        a['name'] = r['name']
        a[r['kind']] += num(r['sshPrnamt']) or 0
        a[r['kind'] + '_value'] += num(r['value']) or 0
        a['adsh'].add(r['adsh'])
        if r.get('value_flag'):
            a['flags'].add(r['value_flag'])
    return agg


def main():
    px, so, hp = closes(), shares_outstanding(), hits()
    built = {}
    for period, fname in PERIODS.items():
        rows = build_period(period, hp[period], px[period])
        write_holders(HERE / fname, rows, period)
        built[period] = rows
    cur, pri = aggregate(built[LATEST]), aggregate(built[PRIOR])

    # CUSIP confirmation figures
    print('== CUSIP check')
    for period, rows in built.items():
        names = defaultdict(int)
        for r in rows:
            if r.get('nameOfIssuer'):
                names[r['nameOfIssuer'].upper()] += 1
        print(period, 'KRE lines', sum(1 for r in rows if r.get('cusip')), 'distinct issuer names', len(names))
        for n, c in sorted(names.items(), key=lambda kv: -kv[1])[:8]:
            print('   ', c, n)
        reg = sum(c for n, c in names.items() if 'REGIONAL' in n or 'REGL' in n or 'RGNL' in n or 'REG BK' in n or 'REG BANK' in n)
        print('    lines whose issuer/title text names regional banking (REGIONAL|REGL|RGNL|REG BK|REG BANK):', reg)

    print('== Filings and filers')
    for period, rows in built.items():
        filings = {r['adsh'] for r in rows}
        orig = {r['adsh'] for r in rows if r['form'] == '13F-HR'}
        amend = {(r['adsh'], r['amendment_type']) for r in rows if r['form'] == '13F-HR/A'}
        reasons = defaultdict(int)
        for r in rows:
            if r['reason']:
                reasons[r['reason'].split(' ')[0]] += 1
        agg = aggregate(rows)
        print(period, 'filings', len(filings), 'originals', len(orig), 'amendments', len(amend),
              sorted(defaultdict(int, {t: sum(1 for a in amend if a[1] == t) for t in {a[1] for a in amend}}).items()))
        print('   lines', len(rows), 'not counted by reason', dict(reasons))
        print('   filers with a counted line', len(agg), '| with common shares', sum(1 for a in agg.values() if a['SH'] > 0),
              '| with PUT', sum(1 for a in agg.values() if a['PUT'] > 0), '| with CALL', sum(1 for a in agg.values() if a['CALL'] > 0),
              '| with PUT or CALL', sum(1 for a in agg.values() if a['PUT'] > 0 or a['CALL'] > 0))
        tot = sum(a['SH'] for a in agg.values())
        print(f'   sum common shares {tot:,.0f}; shares outstanding {so[period]:,.0f}; ratio {tot / so[period]:.4f}')
        print('   value flags', sum(1 for a in agg.values() if a['flags']), [a['name'] for a in agg.values() if a['flags']][:10])

    # TOP20
    top = sorted(((c, a) for c, a in cur.items() if a['SH'] > 0), key=lambda kv: -kv[1]['SH'])[:20]
    t20 = sum(a['SH'] for _, a in top)
    t20p = sum(pri[c]['SH'] for c, _ in top if c in pri)
    with open(HERE / 'TOP20.tsv', 'w', newline='\n', encoding='utf-8') as f:
        f.write(f'# Twenty largest common-share (SH, no put/call) KRE holders, period {LATEST}, by summed counted lines '
                f'per CIK; prior = {PRIOR}. pct_of_outstanding uses State Street shares outstanding on the period date '
                f'({so[LATEST]:,.0f} on {LATEST}; {so[PRIOR]:,.0f} on {PRIOR}). prior_status NO_Q2_LINE = no counted '
                f'common-share KRE line found for that CIK in the {PRIOR} search (treated as 0). Built by build.py.\n')
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['rank', 'filer_name', 'cik', 'accessions', 'shares_2026Q3', 'value_usd_2026Q3', 'pct_of_outstanding_2026Q3',
                    'shares_2026Q2', 'prior_status', 'change_shares', 'change_pct', 'value_flag'])
        for i, (c, a) in enumerate(top, 1):
            p = pri[c]['SH'] if c in pri else 0.0
            st = '' if c in pri and p > 0 else 'NO_Q2_LINE'
            w.writerow([i, a['name'], c, ';'.join(sorted(a['adsh'])), f'{a["SH"]:.0f}', f'{a["SH_value"]:.0f}',
                        f'{100 * a["SH"] / so[LATEST]:.2f}', f'{p:.0f}', st, f'{a["SH"] - p:.0f}',
                        f'{100 * (a["SH"] - p) / p:.1f}' if p else '', ';'.join(sorted(a['flags']))])
        w.writerow(['TOTAL', 'top 20', '', '', f'{t20:.0f}', '', f'{100 * t20 / so[LATEST]:.2f}', f'{t20p:.0f}', '',
                    f'{t20 - t20p:.0f}', f'{100 * (t20 - t20p) / t20p:.1f}' if t20p else '', ''])
    print('== TOP20')
    for i, (c, a) in enumerate(top, 1):
        p = pri[c]['SH'] if c in pri else 0.0
        print(f'{i:2d} {a["name"][:45]:45s} {c} {a["SH"]:>12,.0f} {100 * a["SH"] / so[LATEST]:6.2f}%  Q2 {p:>12,.0f}  chg {a["SH"] - p:>+12,.0f}')
    print(f'top20 sum {t20:,.0f} = {100 * t20 / so[LATEST]:.2f}% of {so[LATEST]:,.0f}; same CIKs Q2 {t20p:,.0f}')
    topp = sorted((a['SH'] for a in pri.values() if a['SH'] > 0), reverse=True)[:20]
    print(f'Q2 own top20 sum {sum(topp):,.0f} = {100 * sum(topp) / so[PRIOR]:.2f}% of {so[PRIOR]:,.0f}')

    print('== Shares outstanding (State Street, read-only file)')
    d = so[LATEST] - so[PRIOR]
    print(f'{PRIOR} {so[PRIOR]:,.0f} -> {LATEST} {so[LATEST]:,.0f}: {d:+,.0f} ({100 * d / so[PRIOR]:+.2f}%)')
    for a, b in (('2026-11-13', '2026-11-20'), ('2026-11-20', '2026-11-24')):
        print(f'{a} {so[a]:,.0f} -> {b} {so[b]:,.0f}: {so[b] - so[a]:+,.0f} ({100 * (so[b] - so[a]) / so[a]:+.2f}%)')
    tp = sum(a['PUT'] for a in cur.values())
    print(f'{LATEST} put underlying {tp:,.0f} = {tp / so[LATEST]:.2f}x shares outstanding')

    # Source facts README quotes: manifest span, an example CUSIP line, the completeness cross-check
    print('== Sources')
    with open(SRC / 'MANIFEST.tsv') as f:
        man = list(csv.DictReader(f, delimiter='\t'))
    times = sorted(r['read_time'] for r in man)
    print('manifest rows', len(man), 'status counts', dict(sorted(defaultdict(int, {
        s: sum(1 for r in man if r['status'] == s) for s in {r['status'] for r in man}}).items())),
          'read', times[0], 'to', times[-1],
          'excerpted tables', sum(1 for r in man if 'EXCERPT' in r['file']))
    ex = next(r for r in built[LATEST] if r.get('nameOfIssuer', '').upper().startswith('STATE STREET SPDR S&P REGIONAL BANKING')
              and r['in_count'] == 'YES')
    print('example CUSIP line:', ex['name'], ex['adsh'], '|', ex['nameOfIssuer'], '|', ex['titleOfClass'], '|', ex['cusip'])
    odd = sorted({(r['nameOfIssuer'], r['titleOfClass']) for rows in built.values() for r in rows
                  if r.get('nameOfIssuer') and not re.search(r'REG|RGNL|SPDR|STATE STREET|ST STR', (r['nameOfIssuer'] + r['titleOfClass']).upper())})
    print('KRE-CUSIP lines whose text names neither regional banking nor SPDR/State Street:', odd)
    print('cross-check (named filers absent from search, own 2026-09-30 table read directly):')
    for p in sorted((SRC / 'crosscheck').glob('*')):
        if p.name.endswith(('.atom', '.json')) or 'company_tickers' in p.name:
            continue
        n = len(kre_lines(p))  # parses infoTable blocks only; an excerpt's header comment is not read
        print('   ', p.name, 'KRE CUSIP lines:', n)

    # OPTIONS
    with open(HERE / 'OPTIONS.tsv', 'w', newline='\n', encoding='utf-8') as f:
        f.write('# Filers reporting PUT or CALL lines on KRE (CUSIP 78464A698), both periods. Shares = UNDERLYING '
                'shares the options cover (13F instruction), not contracts and not premium. value_usd is as filed '
                'and NOT comparable across filers: the instruction asks for the underlying value, but some filers '
                'report a premium-sized figure (check implied_price in HOLDERS_*.tsv). Use the share columns. '
                'Counted lines only (see HOLDERS_*.tsv in_count). Built by build.py.\n')
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['period', 'filer_name', 'cik', 'accessions', 'put_underlying_shares', 'put_value_usd',
                    'call_underlying_shares', 'call_value_usd', 'common_shares_same_filer'])
        print('== OPTIONS')
        for period, agg in ((LATEST, cur), (PRIOR, pri)):
            op = sorted(((c, a) for c, a in agg.items() if a['PUT'] > 0 or a['CALL'] > 0),
                        key=lambda kv: -(kv[1]['PUT'] + kv[1]['CALL']))
            for c, a in op:
                w.writerow([period, a['name'], c, ';'.join(sorted(a['adsh'])), f'{a["PUT"]:.0f}', f'{a["PUT_value"]:.0f}',
                            f'{a["CALL"]:.0f}', f'{a["CALL_value"]:.0f}', f'{a["SH"]:.0f}'])
            tp, tc = sum(a['PUT'] for _, a in op), sum(a['CALL'] for _, a in op)
            print(period, 'filers', len(op), f'put underlying {tp:,.0f} call underlying {tc:,.0f}')
            for c, a in op[:6]:
                print(f'   {a["name"][:45]:45s} PUT {a["PUT"]:>12,.0f}  CALL {a["CALL"]:>12,.0f}')
            bp = max(op, key=lambda kv: kv[1]['PUT'])
            bc = max(op, key=lambda kv: kv[1]['CALL'])
            print(f'   largest PUT {bp[1]["name"]} {bp[1]["PUT"]:,.0f}; largest CALL {bc[1]["name"]} {bc[1]["CALL"]:,.0f}')


if __name__ == '__main__':
    main()
