#!/usr/bin/env python3
"""QUBE 4C: build the QQQ holder tables from saved SEC sources only (no network).

Run from the repository root:
  .venv/bin/python -I AGENTS/QUBE/collection/holders/build.py

Rule: AGENTS/QUBE/collection/holders/README.md (committed f3c143ce2f before any data).
Line handling copied from KREW's build.py (read only), with the differences marked NEW.

Reads RAW (pull.py's raw folder, outside the repository):
  dataset/01jun2026-31aug2026_form13f.zip   SEC Form 13F data set (period 2026-06-30, filed to 2026-08-31)
  efts/*.json                               full-text-search hits (period 2026-09-30; 2026-06-30 filed later)
  tables/<period>/*.gz                      information tables of those hits, whole, gzipped
  cover/<period>/*_primary_doc.xml          cover pages of those 13F-HR/A filings
Reads in the repository (read only): collection/2026-12-02_A4_flows/net_assets_nport.csv
(N-PORT net assets) and collection/prices/QQQ.csv (closes).
Writes HOLDERS_2026Q2.tsv, HOLDERS_2026Q3.tsv, TOP20.tsv, OPTIONS.tsv; prints every README figure.

Decided before any table was read:
- A QQQ line is an information-table line whose CUSIP, spaces removed, is 46090E103.
- Common shares = SH with no put/call. PUT and CALL counted apart, as underlying shares.
  PRN lines kept, not counted.
- Amendments: a RESTATEMENT replaces that filer's earlier lines for the period; a NEW HOLDINGS
  amendment adds to them; an amendment whose type cannot be read is kept, not counted.
- NEW: in the data set every filing of the period is visible, so a restatement that carries no
  QQQ line still supersedes the filer's earlier QQQ lines (the search route cannot see such a
  restatement: README limit). Count printed.
- NEW: a filer with two or more ORIGINAL 13F-HR filings for one period: the latest-filed original
  counts and earlier originals are marked SUPERSEDED_BY_LATER_ORIGINAL (a re-filed report, not
  a second holding). Count and the shares it removes are printed.
- Per filer (CIK), counted lines are summed by kind (SH, PUT, CALL).
- Value: whole dollars since 2023. implied price = value / shares against QQQ's close on the
  period date; under 0.1 of it is flagged VALUE_LOOKS_THOUSANDS. Shares never altered.
- Shares outstanding: SUBSTITUTE, not Invesco's figure (see SHARES_BASIS).
- Filer type (rule output 5): by the filer's NAME ONLY, keyword lists below, checked in order.
"""
import csv
import datetime as dt
import gzip
import io
import json
import os
import pathlib
import re
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict

HERE = pathlib.Path(__file__).resolve().parent
COLL = HERE.parent
RAW = pathlib.Path(os.environ.get('QUBE_13F_RAW', '/tmp/claude-1000/s/595923372169/scratchpad/qqq_13f_raw'))
ZIP = RAW / 'dataset' / '01jun2026-31aug2026_form13f.zip'
DATASET_LAST_FILING_DATE = '2026-08-31'
CUSIP = '46090E103'
PERIODS = {'2026-09-30': 'HOLDERS_2026Q3.tsv', '2026-06-30': 'HOLDERS_2026Q2.tsv'}
LATEST, PRIOR = '2026-09-30', '2026-06-30'
SHARES_BASIS = ('SUBSTITUTE: N-PORT-P net assets on the period date (the fund\'s own filing, '
                'collection/2026-12-02_A4_flows/net_assets_nport.csv) divided by QQQ\'s market close that day '
                '(collection/prices/QQQ.csv, vendor). Not Invesco\'s published share count: market close stands '
                'in for NAV per share.')

# Rule output 5, by name only. Checked in this order; first match wins.
TYPE_RULES = [
    ('OTHER', ['PENSION', 'RETIREMENT', 'INSURANCE', 'ASSURANCE', 'MIVTACHIM', 'ENDOWMENT', 'UNIVERSITY',
               'FOUNDATION', 'SOVEREIGN', 'NORGES', 'CENTRAL BANK']),
    ('DEALER/MARKET MAKER', ['MORGAN STANLEY', 'GOLDMAN SACHS', 'CITIGROUP', 'JPMORGAN', 'JP MORGAN',
                             'BANK OF AMERICA', 'WELLS FARGO', 'UBS GROUP', 'UBS AG', 'BARCLAYS', 'BNP PARIBAS',
                             'SOCIETE GENERALE', 'DEUTSCHE BANK', 'HSBC', 'NOMURA', 'MIZUHO', 'ROYAL BANK OF CANADA',
                             'BANK OF MONTREAL', 'TORONTO DOMINION', 'CANADIAN IMPERIAL', 'BANK OF NOVA SCOTIA',
                             'JANE STREET', 'SUSQUEHANNA', 'CITADEL SECURITIES', 'VIRTU', 'OPTIVER', 'IMC',
                             'HUDSON RIVER', 'HRT FINANCIAL', 'FLOW TRADERS', 'WOLVERINE', 'GROUP ONE', 'PEAK6',
                             'JEFFERIES', 'MACQUARIE', 'STIFEL', 'CREDIT SUISSE', 'SECURITIES', 'MARKETS']),
    ('ASSET MANAGER', ['ADVISOR', 'ADVISER', 'MANAGEMENT', 'ASSET', 'CAPITAL', 'INVESTMENT', 'INVESTORS',
                       'WEALTH', 'FUND', 'PARTNERS', 'BLACKROCK', 'VANGUARD', 'STATE STREET', 'FMR', 'GEODE',
                       'NORTHERN TRUST', 'INVESCO', 'T. ROWE', 'AMERIPRISE', 'SCHWAB', 'NUVEEN', 'TIAA',
                       'LPL FINANCIAL', 'RAYMOND JAMES', 'EDWARD JONES', 'JONES FINANCIAL']),
]


def ftype(name):
    u = name.upper()
    for t, kws in TYPE_RULES:
        for k in kws:
            if re.search(r'(?<![A-Z])' + re.escape(k) + r'(?![A-Z])', u):
                return t, k
    return 'OTHER', '(no keyword)'


def num(s):
    try:
        return float(str(s).replace(',', ''))
    except (ValueError, AttributeError):
        return None


def closes():
    out = {}
    with open(COLL / 'prices' / 'QQQ.csv') as f:
        for r in csv.DictReader(f):
            if r['Date'] in PERIODS:
                out[r['Date']] = float(r['Close'])
    return out


def net_assets():
    out = {}
    with open(COLL / '2026-12-02_A4_flows' / 'net_assets_nport.csv') as f:
        for r in csv.DictReader(f):
            if r['period_end'] in PERIODS:
                out[r['period_end']] = (float(r['net_assets_usd']), r)
    return out


def ddmon(s):
    return dt.datetime.strptime(s, '%d-%b-%Y').date().isoformat()


# ---------------------------------------------------------------- data set (period 2026-06-30)
def dataset_rows():
    """Every 2026-06-30 13F filing in the data set (QQQ line or not), and its QQQ lines."""
    z = zipfile.ZipFile(ZIP)

    def tsv(n):
        return csv.DictReader(io.TextIOWrapper(z.open(n), encoding='utf-8', errors='replace', newline=''),
                              delimiter='\t', quoting=csv.QUOTE_NONE)
    subs = {}
    for r in tsv('SUBMISSION.tsv'):
        if r['PERIODOFREPORT'] == '30-JUN-2026' and r['SUBMISSIONTYPE'] in ('13F-HR', '13F-HR/A'):
            subs[r['ACCESSION_NUMBER']] = r
    cover = {}
    for r in tsv('COVERPAGE.tsv'):
        if r['ACCESSION_NUMBER'] in subs:
            cover[r['ACCESSION_NUMBER']] = r
    lines = defaultdict(list)
    n_info = 0
    for r in tsv('INFOTABLE.tsv'):
        n_info += 1
        if re.sub(r'\s', '', r['CUSIP'] or '').upper() == CUSIP and r['ACCESSION_NUMBER'] in subs:
            lines[r['ACCESSION_NUMBER']].append(r)
    filings = []
    for adsh, s in subs.items():
        c = cover.get(adsh, {})
        filings.append({'adsh': adsh, 'cik': s['CIK'].zfill(10), 'name': (c.get('FILINGMANAGER_NAME') or '').strip(),
                        'file_date': ddmon(s['FILING_DATE']), 'form': s['SUBMISSIONTYPE'],
                        'amendment_type': (c.get('AMENDMENTTYPE') or '').upper() if s['SUBMISSIONTYPE'] == '13F-HR/A' else '',
                        'route': 'DATASET', 'src': f'dataset/{ZIP.name}',
                        'lines': [{'nameOfIssuer': x['NAMEOFISSUER'], 'titleOfClass': x['TITLEOFCLASS'], 'cusip': x['CUSIP'],
                                   'value': x['VALUE'], 'sshPrnamt': x['SSHPRNAMT'], 'sshPrnamtType': x['SSHPRNAMTTYPE'],
                                   'putCall': (x['PUTCALL'] or '').upper(), 'investmentDiscretion': x['INVESTMENTDISCRETION'],
                                   'otherManager': x['OTHERMANAGER']} for x in lines[adsh]]})
    print(f'data set {ZIP.name}: {n_info:,} information-table rows; 2026-06-30 13F-HR and 13F-HR/A filings {len(subs):,}; '
          f'with a QQQ line {sum(1 for f in filings if f["lines"]):,}')
    return filings


# ---------------------------------------------------------------- search route
def hits():
    out = {p: {} for p in PERIODS}
    for p in sorted((RAW / 'efts').glob('*.json')):
        j = json.loads(p.read_bytes())
        if 'hits' not in j:
            continue
        for h in j['hits']['hits']:
            adsh, fname = h['_id'].split(':', 1)
            s = h['_source']
            if s.get('period_ending') not in out:
                continue
            name = re.sub(r'\s*\(CIK \d+\)\s*$', '', s['display_names'][0]).strip()
            name = re.sub(r'\s{2,}\([^()]*\)$', '', name).strip()  # EDGAR's trailing ticker list
            d = out[s['period_ending']].setdefault(adsh, {
                'adsh': adsh, 'files': set(), 'cik': s['ciks'][0].zfill(10), 'name': name,
                'file_date': s['file_date'], 'form': s['form']})
            d['files'].add(fname)
    return out


def local(tag):
    return tag.rsplit('}', 1)[-1]


def child(el, name):
    for c in el.iter():
        if local(c.tag) == name:
            return (c.text or '').strip()
    return ''


def qqq_lines(path):
    """Every <infoTable> block holding the CUSIP. Located from each CUSIP match outward: the
    nearest 'infoTable' text before the match is the block's opening tag, the next after is its
    closing tag. Each block is parsed alone with namespace prefixes stripped."""
    txt = gzip.decompress(path.read_bytes()).decode('utf-8', 'replace')
    out, starts = [], set()
    for m in re.finditer(CUSIP, txt, re.I):
        a = txt.rfind('infoTable', 0, m.start())
        b = txt.find('infoTable', m.end())
        if a < 0 or b < 0:
            out.append({'parse_error': True})
            continue
        a = txt.rfind('<', 0, a)
        b = txt.find('>', b) + 1
        if a in starts:
            continue
        starts.add(a)
        block = re.sub(r'<(/?)\w+:', r'<\1', txt[a:b])
        block = re.sub(r'\sxmlns(:\w+)?="[^"]*"', '', block)
        try:
            el = ET.fromstring(block)
        except ET.ParseError:
            out.append({'parse_error': True})
            continue
        if re.sub(r'\s', '', child(el, 'cusip')).upper() != CUSIP:
            continue
        out.append({'nameOfIssuer': child(el, 'nameOfIssuer'), 'titleOfClass': child(el, 'titleOfClass'),
                    'cusip': child(el, 'cusip'), 'value': child(el, 'value'), 'sshPrnamt': child(el, 'sshPrnamt'),
                    'sshPrnamtType': child(el, 'sshPrnamtType'), 'putCall': child(el, 'putCall').upper(),
                    'investmentDiscretion': child(el, 'investmentDiscretion'), 'otherManager': child(el, 'otherManager')})
    return out


def amendment_type(period, adsh):
    p = RAW / 'cover' / period / f'{adsh}_primary_doc.xml'
    if not p.exists():
        return ''
    m = re.search(r'<(?:\w+:)?amendmentType>\s*([^<]+?)\s*<', p.read_text('utf-8', 'replace'))
    return m.group(1).upper() if m else ''


def search_filings(period, seen, skip_through=None):
    out = []
    for adsh, h in sorted(seen.items()):
        if skip_through and h['file_date'] <= skip_through:
            continue
        f = {**h, 'route': 'SEARCH', 'lines': [],
             'amendment_type': amendment_type(period, adsh) if h['form'] == '13F-HR/A' else ''}
        srcs = []
        for fn in sorted(h['files']):
            p = RAW / 'tables' / period / f'{adsh}_{fn}.gz'
            if not p.exists():
                f['missing'] = 'TABLE_NOT_SAVED'
                continue
            srcs.append(str(p.relative_to(RAW)))
            f['lines'] += qqq_lines(p)
        f['src'] = ';'.join(srcs)
        if srcs and not f['lines'] and not f.get('missing'):
            f['missing'] = 'NO_QQQ_LINE_PARSED'
        out.append(f)
    return out


# ---------------------------------------------------------------- counting
def resolve(filings, close):
    """Mark each line in_count YES/NO with a reason; returns rows and the counts printed."""
    by_cik = defaultdict(list)
    for f in filings:
        by_cik[f['cik']].append(f)
    stats = defaultdict(int)
    rows = []
    for cik, fs in by_cik.items():
        key = lambda f: (f['file_date'], f['adsh'])  # noqa: E731
        restated = sorted((f for f in fs if f['amendment_type'] == 'RESTATEMENT'), key=key)
        last_r = restated[-1] if restated else None
        originals = sorted((f for f in fs if f['form'] == '13F-HR'), key=key)
        last_o = originals[-1] if originals else None
        if len(originals) > 1:
            stats['ciks_with_2plus_originals'] += 1
        if last_r and not last_r['lines'] and any(f['lines'] for f in fs if key(f) < key(last_r)):
            stats['restatement_without_qqq_line_supersedes'] += 1
        for f in fs:
            base = ''
            if f.get('missing') and not f['lines']:
                base = f['missing']
            elif f['form'] == '13F-HR/A' and f['amendment_type'] not in ('RESTATEMENT', 'NEW HOLDINGS'):
                base = f'AMENDMENT_TYPE_UNREAD({f["amendment_type"] or "none"})'
            elif last_r and f is not last_r and not (f['amendment_type'] == 'NEW HOLDINGS' and key(f) > key(last_r)):
                base = f'SUPERSEDED_BY_RESTATEMENT {last_r["adsh"]}'
            elif f['form'] == '13F-HR' and f is not last_o:
                base = f'SUPERSEDED_BY_LATER_ORIGINAL {last_o["adsh"]}'
            if not f['lines']:
                if f['route'] == 'SEARCH':
                    rows.append({**f, 'line': '', 'in_count': 'NO', 'reason': base or 'NO_QQQ_LINE_PARSED', 'kind': ''})
                continue
            for i, ln in enumerate(f['lines'], 1):
                reason = base
                if ln.get('parse_error'):
                    reason = 'PARSE_ERROR'
                elif not reason and (ln.get('sshPrnamtType') or '').upper() != 'SH':
                    reason = f'NOT_SH({ln.get("sshPrnamtType")})'
                kind = ln.get('putCall') or ('SH' if (ln.get('sshPrnamtType') or '').upper() == 'SH' else ln.get('sshPrnamtType', ''))
                sh, val = num(ln.get('sshPrnamt')), num(ln.get('value'))
                r = {**f, **ln, 'line': i, 'kind': kind, 'in_count': 'NO' if reason else 'YES', 'reason': reason,
                     'implied_price': f'{val / sh:.2f}' if sh and val is not None else '',
                     'value_flag': 'VALUE_LOOKS_THOUSANDS' if sh and val is not None and kind == 'SH' and val / sh / close < 0.1 else ''}
                if reason.startswith('SUPERSEDED_BY_LATER_ORIGINAL') and kind == 'SH':
                    stats['sh_removed_by_later_original_rule'] += sh or 0
                rows.append(r)
    return rows, stats


COLS = ['filer_name', 'cik', 'accession', 'period', 'filing_date', 'form', 'amendment_type', 'route', 'line',
        'kind', 'put_call', 'shares', 'share_type', 'value_usd', 'implied_price', 'value_flag', 'name_of_issuer',
        'title_of_class', 'cusip', 'investment_discretion', 'other_manager', 'in_count', 'reason', 'source']


def write_holders(path, rows, period):
    with open(path, 'w', newline='\n', encoding='utf-8') as f:
        f.write(f'# QQQ (Invesco QQQ Trust, Series 1, CUSIP {CUSIP}) lines in 13F information tables, period {period}. '
                'SEC EDGAR only; built by build.py. route DATASET = SEC Form 13F data set 01jun2026-31aug2026; '
                'route SEARCH = EDGAR full-text search hit, information table read directly. One row per line. '
                'shares = sshPrnamt (PUT/CALL: underlying shares, not contracts). value_usd as filed. in_count YES = '
                'counted in TOP20/OPTIONS; reason says why not. source = path under the raw folder (not in the repository). '
                'Rule: README.md (commit f3c143ce2f).\n')
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(COLS)
        for r in sorted(rows, key=lambda r: (r['cik'], r['file_date'], r['adsh'], str(r['line']))):
            w.writerow([r['name'], r['cik'], r['adsh'], period, r['file_date'], r['form'], r['amendment_type'], r['route'],
                        r['line'], r['kind'], r.get('putCall', ''), r.get('sshPrnamt', ''), r.get('sshPrnamtType', ''),
                        r.get('value', ''), r.get('implied_price', ''), r.get('value_flag', ''), r.get('nameOfIssuer', ''),
                        r.get('titleOfClass', ''), r.get('cusip', ''), r.get('investmentDiscretion', ''),
                        r.get('otherManager', ''), r['in_count'], r['reason'], r.get('src', '')])


def aggregate(rows):
    agg = defaultdict(lambda: {'SH': 0.0, 'PUT': 0.0, 'CALL': 0.0, 'SH_value': 0.0, 'PUT_value': 0.0,
                               'CALL_value': 0.0, 'name': '', 'adsh': set(), 'flags': set()})
    for r in rows:
        if r['in_count'] != 'YES' or r['kind'] not in ('SH', 'PUT', 'CALL'):
            continue
        a = agg[r['cik']]
        a['name'] = a['name'] or r['name']
        a[r['kind']] += num(r['sshPrnamt']) or 0
        a[r['kind'] + '_value'] += num(r['value']) or 0
        a['adsh'].add(r['adsh'])
        if r.get('value_flag'):
            a['flags'].add(r['value_flag'])
    return agg


def main():
    px, na = closes(), net_assets()
    so = {p: na[p][0] / px[p] for p in PERIODS}
    print('== Shares outstanding (' + SHARES_BASIS + ')')
    for p in PERIODS:
        print(f'{p}: N-PORT net assets ${na[p][0]:,.2f} (filed {na[p][1]["filed"] if "filed" in na[p][1] else na[p][1]}) '
              f'/ close {px[p]:.2f} = {so[p]:,.0f} shares')

    hp = hits()
    built = {}
    for period, fname in PERIODS.items():
        if period == '2026-06-30':
            filings = dataset_rows() + search_filings(period, hp[period], skip_through=DATASET_LAST_FILING_DATE)
        else:
            filings = search_filings(period, hp[period])
        rows, stats = resolve(filings, px[period])
        write_holders(HERE / fname, rows, period)
        built[period] = (filings, rows, stats)

    print('== Filings and filers (counted only where a QQQ line was found)')
    for period, (filings, rows, stats) in built.items():
        q = [f for f in filings if f['lines'] or f['route'] == 'SEARCH']
        orig = [f for f in q if f['form'] == '13F-HR']
        amend = [f for f in q if f['form'] == '13F-HR/A']
        atypes = defaultdict(int)
        for f in amend:
            atypes[f['amendment_type'] or 'UNREAD'] += 1
        routes = defaultdict(int)
        for f in q:
            routes[f['route']] += 1
        reasons = defaultdict(int)
        for r in rows:
            if r['reason']:
                reasons[r['reason'].split(' ')[0]] += 1
        agg = aggregate(rows)
        print(f'{period}: filings with a QQQ line or search hit {len(q):,} (by route {dict(routes)}); originals {len(orig):,}; '
              f'amendments {len(amend):,} {dict(atypes)}; distinct CIKs {len({f["cik"] for f in q}):,}')
        print(f'   lines {len(rows):,}; not counted by reason {dict(reasons)}; special cases {dict(stats)}')
        print(f'   filers with a counted line {len(agg):,} | with common shares {sum(1 for a in agg.values() if a["SH"] > 0):,} '
              f'| with PUT {sum(1 for a in agg.values() if a["PUT"] > 0)} | with CALL {sum(1 for a in agg.values() if a["CALL"] > 0)} '
              f'| with PUT or CALL {sum(1 for a in agg.values() if a["PUT"] > 0 or a["CALL"] > 0)}')
        tot = sum(a['SH'] for a in agg.values())
        print(f'   sum of reported common shares {tot:,.0f}; shares outstanding (substitute) {so[period]:,.0f}; '
              f'ratio {tot / so[period]:.4f}')
        fl = [a['name'] for a in agg.values() if a['flags']]
        print(f'   VALUE_LOOKS_THOUSANDS filers {len(fl)}')

    cur, pri = aggregate(built[LATEST][1]), aggregate(built[PRIOR][1])

    print('== CUSIP check (issuer text on QQQ-CUSIP lines, both periods)')
    names = defaultdict(int)
    for _, rows, _ in built.values():
        for r in rows:
            if r.get('nameOfIssuer'):
                names[(r['nameOfIssuer'].upper().strip(), (r.get('titleOfClass') or '').upper().strip())] += 1
    tot_l = sum(names.values())
    for (n, t), c in sorted(names.items(), key=lambda kv: -kv[1])[:6]:
        print(f'   {c:,} {n} / {t}')
    odd = sum(c for (n, t), c in names.items() if not re.search(r'QQQ|NASDAQ|NASD|INVESCO|POWERSHARES|NDX|100', n + ' ' + t))
    print(f'   lines {tot_l:,}; lines whose issuer/title text names none of QQQ|NASDAQ|NASD|INVESCO|POWERSHARES|NDX|100: {odd}')
    pat = r'QQQ|NASDAQ|NASD|INVESCO|POWERSHARES|NDX|100'
    for period, (_, rows, _) in built.items():
        o = [r for r in rows if r.get('nameOfIssuer') and not re.search(pat, (r['nameOfIssuer'] + ' ' + (r.get('titleOfClass') or '')).upper())]
        cnt = sum(num(r['sshPrnamt']) or 0 for r in o if r['in_count'] == 'YES' and r['kind'] == 'SH')
        print(f'   {period}: such lines {len(o)}, counted common shares on them {cnt:,.0f} (CUSIP taken as decisive): '
              + '; '.join(f"{r['name']} '{r['nameOfIssuer']}' {r['kind']} {r['sshPrnamt']}" for r in o))

    # Completeness check of the search route against the data set, period 2026-06-30, filings to 2026-08-31
    ds = {f['adsh'] for f in built[PRIOR][0] if f['route'] == 'DATASET' and f['lines']}
    ef = {a for a, h in hp[PRIOR].items() if h['file_date'] <= DATASET_LAST_FILING_DATE}
    print('== Search-route completeness, period 2026-06-30, filings to 2026-08-31')
    print(f'   data set filings with a QQQ line {len(ds):,}; search hits {len(ef):,}; in both {len(ds & ef):,}; '
          f'data set only (search missed) {len(ds - ef):,}; search only {len(ef - ds):,}')
    miss_sh = sum(num(r['sshPrnamt']) or 0 for r in built[PRIOR][1] if r['adsh'] in (ds - ef) and r['in_count'] == 'YES' and r['kind'] == 'SH')
    print(f'   counted common shares in filings the search missed: {miss_sh:,.0f}')
    for a in sorted(ds - ef)[:10]:
        f = next(x for x in built[PRIOR][0] if x['adsh'] == a)
        print('     missed:', a, f['name'], f['file_date'], f['form'])

    # TOP20
    top = sorted(((c, a) for c, a in cur.items() if a['SH'] > 0), key=lambda kv: -kv[1]['SH'])[:20]
    t20 = sum(a['SH'] for _, a in top)
    t20p = sum(pri[c]['SH'] for c, _ in top if c in pri)
    with open(HERE / 'TOP20.tsv', 'w', newline='\n', encoding='utf-8') as f:
        f.write(f'# Twenty largest common-share (SH, no put/call) QQQ holders, period {LATEST}, summed counted lines per CIK; '
                f'prior = {PRIOR}. pct_of_outstanding uses shares outstanding {so[LATEST]:,.0f} on {LATEST} and '
                f'{so[PRIOR]:,.0f} on {PRIOR}, {SHARES_BASIS} prior_status NO_Q2_LINE = no counted common-share line '
                f'for that CIK at {PRIOR} (treated as 0). filer_type is read from the NAME ONLY (build.py TYPE_RULES): '
                'a name-based reading, not a verified business line. Built by build.py.\n')
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['rank', 'filer_name', 'cik', 'accessions', 'shares_2026Q3', 'value_usd_2026Q3', 'pct_of_outstanding_2026Q3',
                    'shares_2026Q2', 'prior_status', 'change_shares', 'change_pct', 'filer_type_by_name', 'type_keyword', 'value_flag'])
        print('== TOP20 (period 2026-09-30)')
        for i, (c, a) in enumerate(top, 1):
            p = pri[c]['SH'] if c in pri else 0.0
            st = '' if p > 0 else 'NO_Q2_LINE'
            t, k = ftype(a['name'])
            w.writerow([i, a['name'], c, ';'.join(sorted(a['adsh'])), f'{a["SH"]:.0f}', f'{a["SH_value"]:.0f}',
                        f'{100 * a["SH"] / so[LATEST]:.2f}', f'{p:.0f}', st, f'{a["SH"] - p:.0f}',
                        f'{100 * (a["SH"] - p) / p:.1f}' if p else '', t, k, ';'.join(sorted(a['flags']))])
            chg = f'{a["SH"] - p:+,.0f}' + (f' ({100 * (a["SH"] - p) / p:+.1f}%)' if p else ' (no 6/30 line)')
            print(f'{i:2d} | {a["name"]} | {c} | {a["SH"]:,.0f} | {100 * a["SH"] / so[LATEST]:.2f}% | {p:,.0f} | {chg} | {t} ({k})')
        w.writerow(['TOTAL', 'top 20', '', '', f'{t20:.0f}', '', f'{100 * t20 / so[LATEST]:.2f}', f'{t20p:.0f}', '',
                    f'{t20 - t20p:.0f}', f'{100 * (t20 - t20p) / t20p:.1f}' if t20p else '', '', '', ''])
    print(f'top 20 total {t20:,.0f} = {100 * t20 / so[LATEST]:.2f}% of {so[LATEST]:,.0f}; same 20 CIKs at {PRIOR}: {t20p:,.0f}; '
          f'change {t20 - t20p:+,.0f} ({100 * (t20 - t20p) / t20p:+.1f}%)')
    tp = sorted(((c, a) for c, a in pri.items() if a['SH'] > 0), key=lambda kv: -kv[1]['SH'])[:20]
    s = sum(a['SH'] for _, a in tp)
    print(f'{PRIOR} own top 20 total {s:,.0f} = {100 * s / so[PRIOR]:.2f}% of {so[PRIOR]:,.0f}')
    print('   ' + '; '.join(f'{a["name"]} {a["SH"]:,.0f}' for _, a in tp[:5]))
    tc = defaultdict(lambda: [0, 0.0])
    for _, a in top:
        t, _k = ftype(a['name'])
        tc[t][0] += 1
        tc[t][1] += a['SH']
    print('top 20 by name-based type:', {t: f'{n} filers, {sh:,.0f} shares' for t, (n, sh) in tc.items()})

    # OPTIONS
    with open(HERE / 'OPTIONS.tsv', 'w', newline='\n', encoding='utf-8') as f:
        f.write(f'# Filers reporting PUT or CALL lines on QQQ (CUSIP {CUSIP}), both periods. Shares = UNDERLYING shares the '
                'options cover, not contracts and not premium; a line does not say whether the filer bought or wrote. '
                'value_usd as filed and NOT comparable across filers. Counted lines only. Built by build.py.\n')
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
            tpu, tca = sum(a['PUT'] for _, a in op), sum(a['CALL'] for _, a in op)
            print(f'{period}: filers with PUT or CALL {len(op)} ({sum(1 for _, a in op if a["PUT"] > 0)} put, '
                  f'{sum(1 for _, a in op if a["CALL"] > 0)} call); put underlying {tpu:,.0f} ({tpu / so[period]:.3f}x shares '
                  f'outstanding); call underlying {tca:,.0f} ({tca / so[period]:.3f}x)')
            for lab, k in (('PUT', 'PUT'), ('CALL', 'CALL')):
                big = sorted(((c, a) for c, a in op if a[k] > 0), key=lambda kv: -kv[1][k])[:5]
                print(f'   largest {lab}: ' + '; '.join(f'{a["name"]} {a[k]:,.0f}' for _, a in big))

    print('== Sources')
    with open(RAW / 'MANIFEST.tsv') as f:
        man = list(csv.DictReader(f, delimiter='\t'))
    times = sorted(r['read_time'] for r in man if r['read_time'])
    sc = defaultdict(int)
    for r in man:
        sc[r['status']] += 1
    print(f'manifest rows {len(man):,}; status counts {dict(sorted(sc.items()))}; read {times[0]} to {times[-1]}')
    print('refusals file present:', (RAW / 'BLOCKED.tsv').exists())


if __name__ == '__main__':
    main()
