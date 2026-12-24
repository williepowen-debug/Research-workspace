#!/usr/bin/env python3
"""filing_watch.py: SEC filings from the AI, lender, bank, power and cruise names we follow.

Why (Will, 2026-12-24): the Research-Intake collector reads 8-Ks from 15 issuers only, so
Broadcom's 10-K of 12/16 (two lease guarantees, $43B and $29B caps) went unseen for 8 days.

  filing_watch.py                       list filings not yet dispositioned
  filing_watch.py --passages ACC        print that report's new risk sentences
  filing_watch.py --done ACC DISPATCH|FOLD|DUP|NOTE REF

Forms: 10-K, 10-Q, 20-F, 40-F and late-filing notices (NT) for every name; 8-K red items only
for names the collector does not cover. A report's sentences are shown only if they carry a
dollar or percent figure AND a risk term AND did not appear, same figures, in the issuer's
previous report. A sentence match is a pointer, not a finding: read the filing before carding.
rc 0 = every issuer read. rc 2 = at least one issuer unread: coverage UNKNOWN, never clear.
"""
import argparse, concurrent.futures as cf, datetime as dt, html, json, re, sys, threading, time, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
STATE = ROOT / "AGENTS/WALTER/registry/filing_watch.json"
NAMES = ROOT / "AGENTS/WALTER/registry/filing_watch_names.tsv"
REPORTS = {"10-K", "10-Q", "20-F", "40-F", "10-K/A", "10-Q/A", "20-F/A"}
LATE = {"NT 10-K", "NT 10-Q", "NT 20-F"}
RED = {"1.01": "agreement", "1.02": "agreement ended", "1.03": "bankruptcy", "2.02": "results",
       "2.03": "new debt", "2.04": "debt accelerated", "2.05": "restructuring", "2.06": "impairment",
       "3.01": "delisting notice", "4.01": "auditor change", "4.02": "past accounts unreliable", "5.01": "control change"}
TERMS = re.compile(r"guarantee(?!s of future)|guaranty|backstop|residual value|event of default|in default|going concern|"
                   r"substantial doubt|material weakness|covenant|impairment|vendor financ|take-or-pay|"
                   r"delayed draw|\bRVGs?\b|maximum potential|contingent (?:liabilit|obligation)|supplier credit|convertible promissory|"
                   r"variable interest entit|non-?accrual|subpoena|repurchase limit|payment-in-kind", re.I)
FIG = re.compile(r"\$\s?\d[\d,.]*(?:\s?(?:million|billion|trillion))?|\d[\d.]*\s?%")
_lock, _next = threading.Lock(), [0.0]


def _get(url):
    from sec_contact import sec_ua
    with _lock:                                   # one shared pace: 6 requests a second, SEC allows 10
        wait = _next[0] - time.monotonic()
        _next[0] = max(time.monotonic(), _next[0]) + 1 / 6
    if wait > 0:
        time.sleep(wait)
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": sec_ua()}), timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def load_names(path=NAMES):
    out = []
    for n, line in enumerate(path.read_text().splitlines()):
        if n == 0 or not line.strip() or line.startswith("#"):
            continue
        t, cik, group, owners, eight_k = line.split("\t")
        out.append(dict(ticker=t, cik=int(cik), group=group, owners=owners, eight_k=eight_k == "yes"))
    return out


def rows(sub):
    r = sub["filings"]["recent"]
    return [dict(form=r["form"][i], date=r["filingDate"][i], acc=r["accessionNumber"][i],
                 doc=r["primaryDocument"][i], items=r["items"][i]) for i in range(len(r["form"]))]


def wanted(name, row):
    if row["form"] in REPORTS or row["form"] in LATE:
        return True
    return row["form"] == "8-K" and name["eight_k"] and any(i in RED for i in row["items"].split(","))


def text_of(raw):
    raw = re.sub(r"(?is)<(script|style|ix:header).*?</\1>", " ", raw)
    raw = re.sub(r"(?i)</(p|div|tr|li|h\d)>|<br[^>]*>", "\n", raw)
    raw = html.unescape(re.sub(r"<[^>]+>", " ", raw)).replace("\xa0", " ")
    raw = re.sub(r"\$\s+(?=\d)", "$", raw)
    return re.sub(r" +([.,;])(?= |$)", r"\1", re.sub(r"[ \t]+", " ", raw), flags=re.M)


def sentences(text):
    out = []
    for block in text.split("\n"):
        for s in re.split(r"(?<=[a-z\d%)”\"]\.)\s+(?=[A-Z“])", block.strip()):
            if 50 <= len(s) <= 1200 and TERMS.search(s) and FIG.search(s):
                out.append(s.strip())
    return out


def new_sentences(now, before):
    """Keep a sentence unless the previous report had one with the same words and the same figures."""
    key = lambda s: re.sub(r"[^a-z0-9$%.]+", " ", s.lower()).strip()
    old, out, seen = {key(s) for s in before}, [], set()
    for s in now:
        k = key(s)
        if k not in old and k not in seen:
            seen.add(k)
            out.append(s)
    return out


def url_of(cik, row):
    return f"https://www.sec.gov/Archives/edgar/data/{cik}/{row['acc'].replace('-', '')}/{row['doc']}"


def load_state():
    return json.loads(STATE.read_text()) if STATE.exists() else {"since": "2026-12-01", "done": {}}


def scan(names, state, get=_get):
    new, errors, blind = [], [], []
    floor = (dt.date.today() - dt.timedelta(days=135)).isoformat()
    def one(n):
        return n, rows(json.loads(get(f"https://data.sec.gov/submissions/CIK{n['cik']:010d}.json")))
    with cf.ThreadPoolExecutor(4) as ex:
        for fut, n in [(ex.submit(one, n), n) for n in names]:
            try:
                n, rs = fut.result()
            except Exception as e:                # unread issuer is reported, never dropped
                errors.append((n["ticker"], type(e).__name__))
                continue
            if not any(r["form"] in REPORTS and r["date"] >= floor for r in rs):
                blind.append(n["ticker"])          # files elsewhere or on other forms: no report is not good news
            for r in rs:
                if r["date"] >= state["since"] and r["acc"] not in state["done"] and wanted(n, r):
                    new.append(dict(r, **{k: n[k] for k in ("ticker", "cik", "group", "owners")}))
    rank = lambda r: (r["form"] not in LATE, r["form"] not in REPORTS, r["date"])
    return sorted(new, key=rank), errors, blind


def passages(names, acc, get=_get):
    for n in names:
        if n["cik"] and acc:
            rs = rows(json.loads(get(f"https://data.sec.gov/submissions/CIK{n['cik']:010d}.json")))
            i = next((i for i, r in enumerate(rs) if r["acc"] == acc), None)
            if i is not None:
                prev = next((r for r in rs[i + 1:] if r["form"] in REPORTS and not r["form"].endswith("/A")), None)
                now = sentences(text_of(get(url_of(n["cik"], rs[i]))))
                old = sentences(text_of(get(url_of(n["cik"], prev)))) if prev else []
                return rs[i], prev, now, new_sentences(now, old)
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--passages", metavar="ACC"); ap.add_argument("--ticker")
    ap.add_argument("--done", nargs=3, metavar=("ACC", "DISPOSITION", "REF"))
    a = ap.parse_args()
    names, state = load_names(), load_state()
    if a.done:
        acc, disp, ref = a.done
        if disp not in ("DISPATCH", "FOLD", "DUP", "NOTE") or not re.fullmatch(r"\d{10}-\d\d-\d{6}", acc) or not ref.strip():
            print("refused: need a real accession number, DISPATCH|FOLD|DUP|NOTE and a reference"); return 1
        state["done"][acc] = [dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), disp, ref.strip()]
        STATE.write_text(json.dumps(state, indent=1, sort_keys=True) + "\n")
        print("closed", acc, disp, "->", ref); return 0
    if a.passages:
        if a.ticker:
            names = [n for n in names if n["ticker"] == a.ticker]
        got = passages(names, a.passages)
        if not got:
            print("accession not found among the followed names"); return 2
        row, prev, now, new = got
        print(f"{row['form']} filed {row['date']}: {len(new)} new risk sentences of {len(now)}; compared with "
              + (f"{prev['form']} of {prev['date']}" if prev else "NOTHING (no earlier report found)"))
        for s in new:
            print(" -", s)
        return 0
    new, errors, blind = scan(names, state)
    print(f"filing watch: {len(names)} issuers, {len(new)} filings open since {state['since']}")
    for r in new:
        tag = "LATE NOTICE" if r["form"] in LATE else r["form"]
        what = "; ".join(f"{i} {RED[i]}" for i in r["items"].split(",") if i in RED)
        print(f"  {r['date']} {r['ticker']:5} {tag:11} {what:34} -> {r['owners']}  {r['acc']}\n      {url_of(r['cik'], r)}")
    for t, e in errors:
        print(f"  UNREAD {t}: {e}")
    if blind:
        print("  NOT COVERED (no annual or quarterly report at the SEC in 135 days; they report elsewhere): " + ", ".join(blind))
    if errors:
        print("COVERAGE UNKNOWN for the names above; do not call the watch clear.")
    return 2 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
