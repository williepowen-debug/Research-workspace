#!/usr/bin/env python3
"""KREW SET 4B: pull 13F-HR KRE lines from SEC EDGAR (rule: collection/QUESTIONS.md § 4B).

Run from the repo root:
  .venv/bin/python -I AGENTS/KREW/collection/holders/pull.py probe
  .venv/bin/python -I AGENTS/KREW/collection/holders/pull.py search
  .venv/bin/python -I AGENTS/KREW/collection/holders/pull.py tables

Every response is saved under source/ and logged in source/MANIFEST.tsv
(file, url, http status, read time from `date`, sha256 of the raw bytes, byte count).
Refusals (403, 429, CAPTCHA/challenge text) are logged in source/BLOCKED.tsv and stop
that endpoint for the rest of the run. Sequential requests, at most about 4 per second.

Large information tables: a response over BIG bytes is not kept whole (some bank and
market-maker tables run tens of megabytes). Its sha256 and byte count are logged from
the full raw bytes, and the file saved is an EXCERPT: every <infoTable> element that
names CUSIP 78464A698 or an issuer containing "REGIONAL BANK", copied verbatim, under a
header naming it an excerpt. This is listed in README under "Deviations from the rule".
"""
import gzip
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, '/home/willi/Research-workspace/scripts')
import sec_contact  # noqa: E402

if not sec_contact._read():
    sys.exit("STOP: SEC_CONTACT missing (scripts/sec_contact.py); no request sent")
UA = sec_contact.sec_ua('KREW research {}')

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / 'source'
MANIFEST = SRC / 'MANIFEST.tsv'
BLOCKED = SRC / 'BLOCKED.tsv'
CUSIP = '78464A698'
BIG = 1_500_000
PAUSE = 0.25
WINDOWS = {  # period -> filing window searched
    '2026-09-30': ('2026-10-01', '2026-11-20'),
    '2026-06-30': ('2026-07-01', '2026-08-19'),
}
# Gap windows searched so 2026-07-01..2026-12-02 is covered without a break; hits from every
# window are grouped by the filing's own period_ending, never by the window they came from.
GAPS = {'gap-a': ('2026-08-20', '2026-09-30'), 'gap-b': ('2026-11-21', '2026-12-02')}
PERIODS = ('2026-09-30', '2026-06-30')
_blocked_hosts = set()
_count = {'n': 0}


def now():
    return subprocess.run(['date', '-Iseconds'], capture_output=True, text=True).stdout.strip()


def _log(path, header, row):
    new = not path.exists()
    with open(path, 'a', encoding='utf-8', newline='\n') as f:
        if new:
            f.write('\t'.join(header) + '\n')
        f.write('\t'.join(str(x) for x in row) + '\n')


CHALLENGE = re.compile(rb'captcha|Request Rate Threshold Exceeded|Your Request Originates from an Undeclared Automated Tool|unusual traffic', re.I)


def fetch(url, name, excerpt_big=False):
    """Fetch url, save under source/name; returns (status, raw bytes) or (status, None)."""
    host = urllib.parse.urlparse(url).netloc
    if host in _blocked_hosts:
        return 'SKIPPED-BLOCKED', None
    time.sleep(PAUSE)
    _count['n'] += 1
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Encoding': 'gzip'})
    t = now()
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            status, raw = r.status, r.read()
            if r.headers.get('Content-Encoding') == 'gzip':
                raw = gzip.decompress(raw)
    except urllib.error.HTTPError as e:
        status, raw = e.code, e.read()
        try:
            raw = gzip.decompress(raw)
        except OSError:
            pass
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        _log(MANIFEST, ['file', 'url', 'status', 'read_time', 'sha256', 'bytes'],
             ['', url, f'TRANSPORT:{type(e).__name__}', t, '', 0])
        return 'TRANSPORT', None
    sha = hashlib.sha256(raw).hexdigest()
    if status in (403, 429) or (status != 200 and CHALLENGE.search(raw[:5000])) or \
            (status == 200 and len(raw) < 20000 and CHALLENGE.search(raw)):
        _blocked_hosts.add(host)
        bname = f'blocked_{name}'
        (SRC / bname).write_bytes(raw)
        _log(BLOCKED, ['time', 'host', 'url', 'status', 'response_file', 'first_200_bytes'],
             [t, host, url, status, bname, raw[:200].decode('utf-8', 'replace').replace('\t', ' ').replace('\n', ' ')])
        _log(MANIFEST, ['file', 'url', 'status', 'read_time', 'sha256', 'bytes'], [bname, url, status, t, sha, len(raw)])
        print(f'BLOCKED {status} {url}', file=sys.stderr)
        return status, None
    out = SRC / name
    out.parent.mkdir(parents=True, exist_ok=True)
    if excerpt_big and len(raw) > BIG:
        txt = raw.decode('utf-8', 'replace')
        blocks = [m.group(0) for m in re.finditer(r'<(?:\w+:)?infoTable>.*?</(?:\w+:)?infoTable>', txt, re.S)
                  if CUSIP in m.group(0).upper() or 'REGIONAL BANK' in m.group(0).upper()]
        out = out.with_name(out.name + '.EXCERPT.xml')
        out.write_text(f'<!-- EXCERPT, not the full response. url={url} full_sha256={sha} full_bytes={len(raw)} '
                       f'read={t}. Every infoTable naming {CUSIP} or REGIONAL BANK, verbatim. -->\n<excerpt>\n'
                       + '\n'.join(blocks) + '\n</excerpt>\n', encoding='utf-8')
        fname = str(out.relative_to(SRC))
    else:
        out.write_bytes(raw)
        fname = name
    _log(MANIFEST, ['file', 'url', 'status', 'read_time', 'sha256', 'bytes'], [fname, url, status, t, sha, len(raw)])
    return status, raw


def efts_url(a, b, start):
    q = urllib.parse.urlencode({'q': f'"{CUSIP}"', 'forms': '13F-HR', 'dateRange': 'custom',
                                'startdt': a, 'enddt': b, 'from': start})
    return f'https://efts.sec.gov/LATEST/search-index?{q}'


def cmd_probe():
    for period, (a, b) in WINDOWS.items():
        st, raw = fetch(efts_url(a, b, 0), f'efts/probe_{period}_from0.json')
        if raw:
            j = json.loads(raw)
            hits = j.get('hits', {})
            print(period, st, 'total', hits.get('total'), 'n', len(hits.get('hits', [])))
            for h in hits.get('hits', [])[:3]:
                print('  ', h.get('_id'), {k: h['_source'].get(k) for k in ('display_names', 'file_date', 'period_ending', 'form', 'file_type')})
        else:
            print(period, st)


def _page(period, a, b, start):
    """One search page; one retry after a pause on a server error (HTTP 500 is not a refusal)."""
    for attempt in (1, 2):
        st, raw = fetch(efts_url(a, b, start), f'efts/{period}_{a}_{b}_from{start}_try{attempt}.json')
        if raw and st == 200:
            return json.loads(raw)
        if st != 500:
            return None
        time.sleep(3)
    return None


def _search(period, a, b, cap=400):
    """Enumerate hits filed a..b; split the date range while a slice holds more than cap hits."""
    import datetime as dt
    j = _page(period, a, b, 0)
    if j is None:
        print(period, a, b, 'page 0 failed')
        return
    total = j['hits']['total']['value']
    da, db = dt.date.fromisoformat(a), dt.date.fromisoformat(b)
    if total > cap and da < db:
        mid = da + (db - da) // 2
        _search(period, a, mid.isoformat(), cap)
        _search(period, (mid + dt.timedelta(days=1)).isoformat(), b, cap)
        return
    print(period, a, b, 'total', total)
    start = 100
    while start < total:
        if _page(period, a, b, start) is None:
            print(period, a, b, 'page', start, 'failed')
        start += 100


def cmd_search():
    for period, (a, b) in WINDOWS.items():
        _search(period, a, b)
    print('requests', _count['n'])


def cmd_gaps():
    for label, (a, b) in GAPS.items():
        _search(label, a, b)
    print('requests', _count['n'])


def hits_by_period():
    """Unique filings (accession) per period_ending, from every saved search page (top level of efts/)."""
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
            seen = out[s['period_ending']]
            seen.setdefault(adsh, {'adsh': adsh, 'files': set(), 'ciks': s.get('ciks'),
                                   'names': s.get('display_names'), 'file_date': s.get('file_date'),
                                   'period_ending': s.get('period_ending'), 'form': s.get('form'),
                                   'file_type': s.get('file_type')})
            seen[adsh]['files'].add(fname)
    return out


def cmd_tables():
    """Fetch the information-table document each hit names (the file that holds the CUSIP)."""
    for period, seen in hits_by_period().items():
        for adsh, h in sorted(seen.items()):
            cik = str(int(h['ciks'][0]))
            for fname in sorted(h['files']):
                name = f'tables/{period}/{adsh}_{fname}'
                if any((SRC / 'tables' / period).glob(f'{adsh}_{fname}*')):
                    continue
                url = f'https://www.sec.gov/Archives/edgar/data/{cik}/{adsh.replace("-", "")}/{fname}'
                st, raw = fetch(url, name, excerpt_big=True)
                if st != 200:
                    print('FAIL', st, url)
    print('requests', _count['n'])


def cmd_amendments():
    """Cover page (primary_doc.xml) of each 13F-HR/A hit: amendmentType RESTATEMENT or NEW HOLDINGS."""
    for period, seen in hits_by_period().items():
        for adsh, h in sorted(seen.items()):
            if h['form'] != '13F-HR/A':
                continue
            name = f'cover/{period}/{adsh}_primary_doc.xml'
            if (SRC / name).exists():
                continue
            cik = str(int(h['ciks'][0]))
            base = f'https://www.sec.gov/Archives/edgar/data/{cik}/{adsh.replace("-", "")}/'
            st, raw = fetch(base + 'primary_doc.xml', name)
            if st != 200:
                st2, idx = fetch(base + 'index.json', f'cover/{period}/{adsh}_index.json')
                print('no primary_doc.xml', adsh, st, st2)
    print('requests', _count['n'])


# Route-2-style completeness check: named filers that full-text search did NOT return for
# 2026-09-30. For each: EDGAR company search -> submissions JSON -> the 13F-HR for period
# 2026-09-30 -> its filing index -> its information table, read for a KRE line directly.
# (query for the company search, substring the EDGAR conformed name must contain)
CROSSCHECK = [
    ('virtu', 'VIRTU'), ('state street corp', 'STATE STREET CORP'), ('hudson river trading', 'HUDSON RIVER'),
    ('imc-chicago', 'IMC'), ('invesco ltd', 'INVESCO LTD'), ('optiver', 'OPTIVER'),
    ('vanguard group', 'VANGUARD GROUP'), ('charles schwab investment management', 'SCHWAB'),
    ('mirae asset', 'MIRAE'),
]
# Second pass (run as `crosscheck2`): the first company search for these three returned an
# empty feed; retried once without the 13F-HR type filter and with broader names.
CROSSCHECK2 = [('state street', 'STATE STREET CORP'), ('vanguard group', 'VANGUARD GROUP'), ('hrt financial', 'HRT FINANCIAL')]


def cmd_crosscheck(entries=None, typ='13F-HR', tag=''):
    for q, must in (entries or CROSSCHECK):
        slug = re.sub(r'\W+', '-', q) + tag
        url = ('https://www.sec.gov/cgi-bin/browse-edgar?' + urllib.parse.urlencode(
            {'action': 'getcompany', 'company': q, 'type': typ, 'dateb': '', 'owner': 'include',
             'count': '40', 'output': 'atom'}))
        st, raw = fetch(url, f'crosscheck/{slug}_company.atom')
        if not raw:
            print(q, 'company search failed', st)
            continue
        txt = raw.decode('utf-8', 'replace')
        ciks = []
        for m in re.finditer(r'<cik>(\d+)</cik>.*?<name>([^<]*)</name>|<name>([^<]*)</name>\s*<cik>(\d+)</cik>', txt, re.S):
            cik, nm = (m.group(1), m.group(2)) if m.group(1) else (m.group(4), m.group(3))
            if must in nm.upper():
                ciks.append((cik, nm))
        if not ciks:  # single-company page: <company-info> carries one cik
            m = re.search(r'<cik>(\d+)</cik>', txt)
            n = re.search(r'<conformed-name>([^<]*)</conformed-name>', txt)
            if m and n and must in n.group(1).upper():
                ciks.append((m.group(1), n.group(1)))
        print(q, '->', ciks[:5])
        _check_ciks(slug, ciks[:3])
    print('requests', _count['n'])


def cmd_crosscheck3():
    """State Street Corp: CIK from SEC's company_tickers.json (ticker STT), then the same check."""
    st, raw = fetch('https://www.sec.gov/files/company_tickers.json', 'crosscheck/company_tickers.json')
    rows = [v for v in json.loads(raw).values() if v['ticker'] == 'STT']
    print('STT ->', rows)
    _check_ciks('stt', [(str(r['cik_str']), r['title']) for r in rows])
    print('requests', _count['n'])


def _check_ciks(slug, ciks):
        for cik, nm in ciks:
            cik10 = cik.zfill(10)
            st, raw = fetch(f'https://data.sec.gov/submissions/CIK{cik10}.json', f'crosscheck/{slug}_CIK{cik10}.json')
            if not raw:
                continue
            r = json.loads(raw)['filings']['recent']
            idx = [i for i, f in enumerate(r['form']) if f == '13F-HR' and r['reportDate'][i] == '2026-09-30']
            if not idx:
                print('   ', nm, cik, 'no 13F-HR for 2026-09-30 in recent filings')
                continue
            adsh = r['accessionNumber'][idx[0]]
            base = f'https://www.sec.gov/Archives/edgar/data/{int(cik)}/{adsh.replace("-", "")}/'
            st, raw = fetch(base + 'index.json', f'crosscheck/{slug}_{adsh}_index.json')
            if not raw:
                continue
            items = [it['name'] for it in json.loads(raw)['directory']['item']
                     if it['name'].lower().endswith('.xml') and it['name'] != 'primary_doc.xml']
            for fn in items:
                st, raw = fetch(base + fn, f'crosscheck/{slug}_{adsh}_{fn}', excerpt_big=True)
                if raw:
                    hit = CUSIP.encode() in raw.upper()
                    print('   ', nm, cik, adsh, fn, len(raw), 'bytes; KRE CUSIP present:', hit)


def cmd_compress():
    """Gzip each saved information table (lossless). MANIFEST sha256 stays that of the raw
    uncompressed bytes; the file column is rewritten to the .gz name and the check is re-run."""
    rows = MANIFEST.read_text(encoding='utf-8').splitlines()
    out = [rows[0]]
    for line in rows[1:]:
        f = line.split('\t')
        p = SRC / f[0] if f[0] else None
        if p and f[0].startswith('tables/') and not f[0].endswith('.gz') and p.exists():
            raw = p.read_bytes()
            if f[4] and hashlib.sha256(raw).hexdigest() != f[4] and not f[0].endswith('.EXCERPT.xml'):
                sys.exit(f'sha mismatch before compress: {f[0]}')
            gz = p.with_name(p.name + '.gz')
            gz.write_bytes(gzip.compress(raw, 9, mtime=0))
            if gzip.decompress(gz.read_bytes()) != raw:
                sys.exit(f'round-trip failed: {f[0]}')
            p.unlink()
            f[0] += '.gz'
        out.append('\t'.join(f))
    MANIFEST.write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('compressed; manifest rows', len(out) - 1)


if __name__ == '__main__':
    SRC.mkdir(exist_ok=True)
    {'probe': cmd_probe, 'search': cmd_search, 'gaps': cmd_gaps, 'tables': cmd_tables, 'compress': cmd_compress,
     'amendments': cmd_amendments, 'crosscheck': cmd_crosscheck,
     'crosscheck2': lambda: cmd_crosscheck(CROSSCHECK2, '', '_pass2'),
     'crosscheck3': cmd_crosscheck3}[sys.argv[1]]()
