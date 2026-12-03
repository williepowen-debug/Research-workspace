#!/usr/bin/env python3
"""QUBE 4C: pull 13F lines for QQQ (CUSIP 46090E103) from SEC EDGAR.

Rule: AGENTS/QUBE/collection/holders/README.md (committed f3c143ce2f before any data).
Method copied from KREW's AGENTS/KREW/collection/holders/pull.py (read only, never edited).

Run from the repository root:
  .venv/bin/python -I AGENTS/QUBE/collection/holders/pull.py datasets   # SEC 13F data-set page + the Jun-Aug 2026 set
  .venv/bin/python -I AGENTS/QUBE/collection/holders/pull.py search     # full-text search 2026-07-01..2026-12-03
  .venv/bin/python -I AGENTS/QUBE/collection/holders/pull.py retry      # search pages that failed with HTTP 500
  .venv/bin/python -I AGENTS/QUBE/collection/holders/pull.py estimate  # request count before any table is fetched
  .venv/bin/python -I AGENTS/QUBE/collection/holders/pull.py tables     # information tables the data set does not cover
  .venv/bin/python -I AGENTS/QUBE/collection/holders/pull.py amendments # cover pages of those 13F-HR/A filings

Why two routes (README § Rule, method first choice): SEC's structured Form 13F data sets
covered filings to 2026-08-31 when this was run; no published set covered the 2026-09-30
filing window. So period 2026-06-30 is read from the data set (filings 2026-06-01..08-31),
and period 2026-09-30, plus 2026-06-30 filings dated 2026-09-01 or later, by KREW's method:
full-text search for the CUSIP, then each filing's information table.

Raw responses are NOT in the repository: they go to RAW (default below, the session
scratchpad), with RAW/MANIFEST.tsv (file, url, status, read time from `date`, sha256 of the
raw uncompressed bytes, byte count). Information tables are saved gzipped and whole;
`gzip -dc <file> | sha256sum` reproduces the MANIFEST sha256.
User-Agent: the declared SEC contact, read by scripts/sec_contact.py from
FORGE/tools/market-data/.env, never written to any file. Rate: a shared limiter holds every
thread to at most RATE requests a second (SEC's limit is 10). A 403, 429 or challenge page
is a refusal: it is logged in RAW/BLOCKED.tsv and every further request is stopped.
HTTP 500 from full-text search is a server error, not a refusal (KREW saw the same): it is
retried up to three more times after a pause.
"""
import concurrent.futures as cf
import datetime as dt
import gzip
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'scripts'))
import sec_contact  # noqa: E402

if not sec_contact._read():
    sys.exit('STOP: SEC_CONTACT missing (scripts/sec_contact.py); no request sent')
UA = sec_contact.sec_ua('QUBE research {}')

RAW = pathlib.Path(os.environ.get('QUBE_13F_RAW', '/tmp/claude-1000/s/595923372169/scratchpad/qqq_13f_raw'))
MANIFEST = RAW / 'MANIFEST.tsv'
BLOCKED = RAW / 'BLOCKED.tsv'
CUSIP = '46090E103'
RATE = 6.0          # requests per second, all threads together
WORKERS = 4
DATASET_PAGE = 'https://www.sec.gov/data-research/sec-markets-data/form-13f-data-sets'
DATASET_ZIP = ('https://www.sec.gov/files/datastandardsinnovation/data/form-13f-data-sets/'
               '01jun2026-31aug2026_form13f.zip')
DATASET_LAST_FILING_DATE = '2026-08-31'
SEARCH_WINDOW = ('2026-07-01', '2026-12-03')
PERIODS = ('2026-09-30', '2026-06-30')
CAP = 400           # full-text search fails at from=500 (KREW); a slice holds at most 400 + 99 hits

_lock = threading.Lock()
_state = {'n': 0, 'next': 0.0, 'blocked': None}


def now():
    return subprocess.run(['date', '-Iseconds'], capture_output=True, text=True).stdout.strip()


def _log(path, header, row):
    with _lock:
        new = not path.exists()
        with open(path, 'a', encoding='utf-8', newline='\n') as f:
            if new:
                f.write('\t'.join(header) + '\n')
            f.write('\t'.join(str(x) for x in row) + '\n')


MCOLS = ['file', 'url', 'status', 'read_time', 'sha256', 'bytes']
CHALLENGE = re.compile(rb'captcha|Request Rate Threshold Exceeded|Undeclared Automated Tool|unusual traffic', re.I)


def _wait_turn():
    with _lock:
        t = time.monotonic()
        slot = max(t, _state['next'])
        _state['next'] = slot + 1.0 / RATE
        _state['n'] += 1
    time.sleep(max(0.0, slot - time.monotonic()))


def fetch(url, name, gz=False):
    """Fetch url, save under RAW/name (gzipped if gz). Returns (status, raw bytes or None)."""
    if _state['blocked']:
        return 'SKIPPED-BLOCKED', None
    _wait_turn()
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Encoding': 'gzip'})
    t = now()
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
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
        _log(MANIFEST, MCOLS, ['', url, f'TRANSPORT:{type(e).__name__}', t, '', 0])
        return 'TRANSPORT', None
    sha = hashlib.sha256(raw).hexdigest()
    if status in (403, 429) or (status != 200 and CHALLENGE.search(raw[:5000])) or \
            (status == 200 and len(raw) < 20000 and CHALLENGE.search(raw)):
        _state['blocked'] = (status, url)
        bname = 'blocked_' + name.replace('/', '_')
        (RAW / bname).write_bytes(raw)
        _log(BLOCKED, ['time', 'host', 'url', 'status', 'response_file', 'first_200_bytes'],
             [t, urllib.parse.urlparse(url).netloc, url, status, bname,
              raw[:200].decode('utf-8', 'replace').replace('\t', ' ').replace('\n', ' ')])
        _log(MANIFEST, MCOLS, [bname, url, status, t, sha, len(raw)])
        print(f'BLOCKED {status} {url}: every further request stopped', file=sys.stderr)
        return status, None
    out = RAW / (name + ('.gz' if gz else ''))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(gzip.compress(raw, 6, mtime=0) if gz else raw)
    _log(MANIFEST, MCOLS, [str(out.relative_to(RAW)), url, status, t, sha, len(raw)])
    return status, raw


# ---------------------------------------------------------------- data sets
def cmd_datasets():
    st, raw = fetch(DATASET_PAGE, 'dataset/form-13f-data-sets.html')
    if raw is None:
        sys.exit(f'data-set page not read: {st}')
    links = re.findall(r'href="([^"]*form13f\.zip)"', raw.decode('utf-8', 'replace'), re.I)
    print('data-set links on the page (newest first):')
    for x in links[:6]:
        print('  ', x)
    covers = any('sep2026' in x.lower() or 'nov2026' in x.lower() for x in links)
    print('a set covering filings 2026-09-01..2026-11-30 published:', covers)
    if not any(DATASET_ZIP.endswith(x) for x in links):
        sys.exit('expected Jun-Aug 2026 link not on the page; nothing downloaded')
    p = RAW / 'dataset' / DATASET_ZIP.rsplit('/', 1)[1]
    if p.exists():
        print('already held', p)
        return
    st, raw = fetch(DATASET_ZIP, 'dataset/' + p.name)
    print('zip', st, len(raw or b''), 'bytes')
    print('requests', _state['n'])


# ---------------------------------------------------------------- full-text search
def efts_url(a, b, start):
    q = urllib.parse.urlencode({'q': f'"{CUSIP}"', 'forms': '13F-HR', 'dateRange': 'custom',
                                'startdt': a, 'enddt': b, 'from': start})
    return f'https://efts.sec.gov/LATEST/search-index?{q}'


def _page(a, b, start):
    for attempt in range(1, 5):
        st, raw = fetch(efts_url(a, b, start), f'efts/{a}_{b}_from{start}_try{attempt}.json')
        if raw and st == 200:
            return json.loads(raw)
        if st != 500:
            return None
        time.sleep(3 * attempt)
    return None


def _search(a, b):
    j = _page(a, b, 0)
    if j is None:
        print(a, b, 'page 0 FAILED')
        return
    total = j['hits']['total']['value']
    da, db = dt.date.fromisoformat(a), dt.date.fromisoformat(b)
    if total > CAP and da < db:
        mid = da + (db - da) // 2
        _search(a, mid.isoformat())
        _search((mid + dt.timedelta(days=1)).isoformat(), b)
        return
    if total >= 500:
        print(a, b, 'total', total, 'OVER 499 IN ONE DAY: hits past 499 cannot be paged')
    print(a, b, 'total', total)
    for start in range(100, min(total, 500), 100):
        if _page(a, b, start) is None:
            print(a, b, 'page', start, 'FAILED')


def cmd_search():
    _search(*SEARCH_WINDOW)
    print('requests', _state['n'])


def cmd_retry():
    """Re-request any page of a final search slice that has no HTTP 200 copy (after the four
    tries in `search` all returned HTTP 500). A final slice = page 0 saved with HTTP 200 and
    total <= CAP, or a one-day slice."""
    ok = {}
    for p in (RAW / 'efts').glob('*.json'):
        m = re.match(r'(\d{4}-\d\d-\d\d)_(\d{4}-\d\d-\d\d)_from(\d+)_try\d+\.json$', p.name)
        j = json.loads(p.read_bytes())
        if m and 'hits' in j:
            ok[(m.group(1), m.group(2), int(m.group(3)))] = j['hits']['total']['value']
    for (a, b, start), total in sorted(ok.items()):
        if start or not (total <= CAP or a == b):
            continue
        for s in range(100, min(total, 500), 100):
            if (a, b, s) not in ok:
                j = _page(a, b, s)
                print(a, b, 'page', s, 'retried:', 'OK' if j else 'FAILED')
    print('requests', _state['n'])


def hits_by_period():
    """Unique filings (accession) per period_ending from every saved search page.
    A page saved twice (a retry) is read once per accession; files are a set."""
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
            seen = out[s['period_ending']]
            seen.setdefault(adsh, {'adsh': adsh, 'files': set(), 'ciks': s.get('ciks'),
                                   'names': s.get('display_names'), 'file_date': s.get('file_date'),
                                   'form': s.get('form'), 'file_type': s.get('file_type')})
            seen[adsh]['files'].add(fname)
    return out


def needed():
    """Filings whose tables the data set does not hold: every 2026-09-30 hit, and 2026-06-30
    hits filed after the data set's last filing date."""
    hp = hits_by_period()
    out = []
    for period, seen in hp.items():
        for adsh, h in sorted(seen.items()):
            if period == '2026-06-30' and h['file_date'] <= DATASET_LAST_FILING_DATE:
                continue
            out.append((period, adsh, h))
    return out


def cmd_estimate():
    hp = hits_by_period()
    for period, seen in hp.items():
        late = sum(1 for h in seen.values() if h['file_date'] > DATASET_LAST_FILING_DATE)
        amend = sum(1 for h in seen.values() if h['form'] == '13F-HR/A')
        print(period, 'filings found', len(seen), '| filed after', DATASET_LAST_FILING_DATE, late, '| 13F-HR/A', amend)
    nd = needed()
    tables = sum(len(h['files']) for _, _, h in nd)
    covers = sum(1 for _, _, h in nd if h['form'] == '13F-HR/A')
    print('tables to fetch', tables, '| amendment cover pages', covers, '| total', tables + covers)


def _table_job(period, adsh, h, fname):
    cik = str(int(h['ciks'][0]))
    url = f'https://www.sec.gov/Archives/edgar/data/{cik}/{adsh.replace("-", "")}/{fname}'
    st, _ = fetch(url, f'tables/{period}/{adsh}_{fname}', gz=True)
    return st, url


def _run(jobs):
    fails = []
    done = 0
    with cf.ThreadPoolExecutor(WORKERS) as ex:
        futs = [ex.submit(*j) for j in jobs]
        for f in cf.as_completed(futs):
            st, url = f.result()
            done += 1
            if st != 200:
                fails.append((st, url))
            if done % 250 == 0:
                print(now(), 'done', done, 'of', len(jobs), 'fails', len(fails), flush=True)
    for st, url in fails:
        print('FAIL', st, url)
    print('requests this run', _state['n'], '| fails', len(fails), '| blocked', _state['blocked'])


def cmd_tables():
    jobs = []
    for period, adsh, h in needed():
        for fname in sorted(h['files']):
            if (RAW / 'tables' / period / f'{adsh}_{fname}.gz').exists():
                continue
            jobs.append((_table_job, period, adsh, h, fname))
    print(now(), 'tables to fetch', len(jobs), flush=True)
    _run(jobs)


def _cover_job(period, adsh, h):
    cik = str(int(h['ciks'][0]))
    base = f'https://www.sec.gov/Archives/edgar/data/{cik}/{adsh.replace("-", "")}/'
    st, _ = fetch(base + 'primary_doc.xml', f'cover/{period}/{adsh}_primary_doc.xml')
    return st, base + 'primary_doc.xml'


def cmd_amendments():
    jobs = [(_cover_job, period, adsh, h) for period, adsh, h in needed()
            if h['form'] == '13F-HR/A' and not (RAW / 'cover' / period / f'{adsh}_primary_doc.xml').exists()]
    print(now(), 'cover pages to fetch', len(jobs), flush=True)
    _run(jobs)


if __name__ == '__main__':
    RAW.mkdir(parents=True, exist_ok=True)
    {'datasets': cmd_datasets, 'search': cmd_search, 'retry': cmd_retry, 'estimate': cmd_estimate, 'tables': cmd_tables,
     'amendments': cmd_amendments}[sys.argv[1]]()
