#!/usr/bin/env python3
"""QUBE 4E: build CALENDAR.tsv and the tables by session from the saved raw files (no network).

Rule: AGENTS/QUBE/collection/earnings/README.md (committed fa79f19369 before any data).
Run from the repository root, after fetch_nasdaq.py, fetch_edgar.py and fetch_pages.py:
  .venv/bin/python -I AGENTS/QUBE/collection/earnings/scripts/build.py | tee AGENTS/QUBE/collection/earnings/out/build_output.txt

Inputs (read only):
  ../2026-12-02_A2_holdings/holdings_nport.csv      weights (w_est_now_pct, an ESTIMATE); GOOGL + GOOG = Alphabet
  out/raw/nasdaq/                                   vendor calendar (Nasdaq; it names Zacks as its vendor)
  out/raw/edgar/                                    results 8-Ks (Item 2.02) with EDGAR acceptance times
  out/raw/pages/                                    company pages read for CONFIRMED rows (see CONFIRMED below)
  ../events/sources/raw/nyse_hours_calendars.html   NYSE holidays 2026-2028 (saved by QUBE 3B, read 2026-12-02)
Label order (README § Labels): CONFIRMED, else ESTIMATED (vendor), else ESTIMATED (pattern).
Pattern date = the same fiscal quarter's results date last year + 364 days (52 weeks, so the same weekday).
"Same quarter last year" = the 4th most recent results 8-K (the company reports four times a year), checked to fall
between 2025-11-15 and 2026-03-31. Tesla's early-month delivery 8-Ks (also Item 2.02, accepted before 09:30 in the
first three days of a quarter's first month) are not results and are dropped.
Timing: CONFIRMED rows from the company page; vendor rows from Nasdaq's time field; where a time is not supplied,
or for pattern rows, it is INFERRED from the EDGAR acceptance times of the company's last four results 8-Ks
(all at or after 16:00 ET = after-close; all before 09:30 = before-open; otherwise MIXED and said so).
"""
import csv, datetime as dt, html, json, pathlib, re, zoneinfo

HERE = pathlib.Path(__file__).resolve().parents[1]
COL = HERE.parent
ET = zoneinfo.ZoneInfo("America/New_York")
D = dt.date.fromisoformat
AS_OF = D("2026-12-03")
QUB01 = D("2027-01-15")
SYMS = ["AAPL", "NVDA", "MSFT", "GOOGL", "AMZN", "MU", "TSLA", "AMD", "META", "WMT", "SPCX", "AVGO", "COST", "PLTR",
        "CSCO", "INTC", "PANW", "AMAT", "TXN", "LRCX", "NFLX", "AMGN", "LIN", "CRWD", "GILD"]

# ---- NYSE sessions (holidays from the saved NYSE page) ----
t = (COL / "events/sources/raw/nyse_hours_calendars.html").read_text(encoding="utf-8", errors="replace")
txt = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<(script|style).*?</\1>", " ", t))).split())
seg = txt[txt.index("Holiday 2026 2027 2028"):]; seg = seg[:seg.index("Christmas Day") + 200]
toks = re.findall(r"(?:Monday|Tuesday|Wednesday|Thursday|Friday), (?:January|February|March|April|May|June|July|August|"
                  r"September|October|November|December) \d{1,2}|—\*", seg)
assert len(toks) == 30, len(toks)
HOL = {dt.datetime.strptime(tok.split(", ", 1)[1] + f" {[2026, 2027, 2028][k % 3]}", "%B %d %Y").date()
       for k, tok in enumerate(toks) if not tok.startswith("—")}
def is_session(d): return d.weekday() < 5 and d not in HOL
def next_session(d):
    d += dt.timedelta(1)
    while not is_session(d): d += dt.timedelta(1)
    return d
def session_moved(d, timing):
    if timing.startswith("after-close"): return next_session(d)
    if timing.startswith("before-open"): return d if is_session(d) else next_session(d)
    return None

# ---- weights ----
W, NAME = {}, {}
for r in csv.DictReader(open(COL / "2026-12-02_A2_holdings/holdings_nport.csv")):
    s = "GOOGL" if r["symbol"] in ("GOOG", "GOOGL") else r["symbol"]
    if s in SYMS:
        W[s] = W.get(s, 0.0) + float(r["w_est_now_pct"]); NAME.setdefault(s, r["name"])
top = sorted(W, key=lambda s: -W[s]); assert sorted(top) == sorted(SYMS) and len(top) == 25

# ---- vendor (Nasdaq) ----
RAWN = HERE / "out/raw/nasdaq"
man_n = {l.split("\t")[0]: l.split("\t")[3] for l in open(RAWN / "MANIFEST.tsv").read().splitlines()}
VEND = {}
for s in SYMS + ["ANT"]:
    d = json.loads((RAWN / f"earnings-date_{s}.json").read_bytes())["data"]
    m = re.search(r"report earnings on\s+(\d\d)/(\d\d)/(\d{4})", d["reportText"] or "")
    if m:
        kind = "expected*" if "is expected*" in d["reportText"] else "estimated (Zacks algorithm from past dates)"
        tm = "after-close" if "after market close" in d["reportText"] else "before-open" if "before market open" in d["reportText"] else ""
        VEND[s] = dict(date=D(f"{m[3]}-{m[1]}-{m[2]}"), kind=kind, time=tm, read=man_n[f"earnings-date_{s}.json"])
# per-day calendar cross-check
CAL = {}
for p in sorted(RAWN.glob("calendar_*.json")):
    for r in (json.loads(p.read_bytes())["data"] or {}).get("rows") or []:
        CAL.setdefault(r["symbol"], []).append((p.stem[9:], r["time"]))

# ---- EDGAR results 8-Ks ----
RAWE = HERE / "out/raw/edgar"
def results(sym):
    out = []
    for p in sorted(RAWE.glob(f"submissions_{sym}*.json")):
        d = json.loads(p.read_bytes()); r = d["filings"]["recent"] if "filings" in d else d
        for row in (dict(zip(r, v)) for v in zip(*r.values())):
            if row["form"] == "8-K" and "2.02" in row.get("items", "") and row["filingDate"] >= "2024-10-01":
                acc = dt.datetime.fromisoformat(row["acceptanceDateTime"].replace("Z", "+00:00")).astimezone(ET)
                if sym == "TSLA" and acc.hour < 10 and acc.day <= 3 and acc.month in (1, 4, 7, 10):
                    continue  # delivery report, not results
                out.append((D(row["filingDate"]), acc, row["accessionNumber"]))
    return sorted(set(out))
def infer_timing(R):
    last4 = R[-4:]; n = len(last4)
    if all(a.hour >= 16 for _, a, _ in last4): return f"after-close (inferred: last {n} results 8-Ks accepted 16:00-16:59 ET)"
    if all((a.hour, a.minute) < (9, 30) for _, a, _ in last4): return f"before-open (inferred: last {n} results 8-Ks accepted before 09:30 ET)"
    return f"MIXED (last {n} results 8-Ks: " + ", ".join(f"{f} {a:%H:%M}" for f, a, _ in last4) + ")"

# ---- CONFIRMED readings (company pages, read and saved by fetch_pages.py) ----
CONFIRMED = {
    "COST": dict(date=D("2026-12-10"), timing="after-close (call 14:00 PT = 17:00 ET, from the page)",
                 source="Costco investor site, event page 'Q1 2027 Earnings Call', 'December 10, 2026 02:00 PM PT' "
                        "(https://investor.costco.com/events-and-presentations/events/event-details/2026/Q1-2027-Earnings-Call/default.aspx; "
                        "raw out/raw/pages/COST_q1fy27_event.python.html)", read="2026-12-03 09:43:42 EST"),
    "AVGO": dict(date=D("2026-12-09"), timing=None,
                 source="Broadcom main site release 64841, page title and meta: 'Broadcom Inc. to Announce Fourth Quarter and Fiscal Year "
                        "2026 Financial Results on Wednesday, December 9, 2026' (https://www.broadcom.com/company/news/financial-releases/64841; "
                        "raw out/raw/pages/AVGO_q4fy26_announce_www.python.html); release body not in the HTML (rendered by script), "
                        "so the time of day was not read on the company page", read="2026-12-03 09:44:16 EST"),
}

# Facts found outside the saved files (web search 2026-12-03; snippet-only unless said), kept beside the row
EXTRA = {
    "MU": "Micron announced 2026-11-19 (GlobeNewswire) a call on Thu 2026-12-17 at 14:30 MT (16:30 ET); that text was seen only in "
          "search snippets and republications, NOT on a company page: investors.micron.com served a bot challenge to QUBE on 12/02 "
          "(full stop, not retried) and globenewswire.com refused both the script and curl (403, 12/03 09:43 ET, row 820); so the "
          "rule allows ESTIMATED (vendor) only",
    "AVGO": "search snippets (not read on a page) give the call at 14:00 PT / 17:00 ET and the release date 2026-11-09; "
            "investors.broadcom.com refused the script and curl (403, 12/03 09:43 ET, row 820)",
    "SPCX": "listed since 2026; only two results 8-Ks exist (Q2 2026-08-04, Q3 2026-10-20), so there is no same quarter last year; "
            "the vendor's 01/19 is its algorithm (Q3 date + 13 weeks); other third-party calendars seen only in search snippets "
            "disagree (days.to 2027-02-02, investing.com 2027-02-25); SpaceX gave four days' notice for Q3 (ir.spacex.com, snippet)",
    "MSFT": "the vendor date is Zacks' algorithm from past dates, the same as the pattern date: no information beyond the pattern",
    "TSLA": "the vendor date is Zacks' algorithm from past dates, the same as the pattern date: no information beyond the pattern",
    "META": "the vendor date is Zacks' algorithm from past dates, the same as the pattern date: no information beyond the pattern",
    "TXN": "the vendor date is Zacks' algorithm from past dates, the same as the pattern date: no information beyond the pattern",
    "LRCX": "the vendor date is Zacks' algorithm from past dates, the same as the pattern date: no information beyond the pattern",
    "NFLX": "the vendor date is Zacks' algorithm from past dates, the same as the pattern date: no information beyond the pattern; "
            "last year Netflix announced its Q4 date on 2025-12-15 (search snippet)",
    "CRWD": "Q3 FY27 came 2026-11-23 before the open, nine days earlier than last year's Q3 (2025-12-02) and in a new time slot: "
            "the pattern date for Q4 is the least reliable in the table",
    "WMT": "last year Walmart announced its Q4 date one week ahead (2026-02-12 for 2026-02-19; search snippet)",
}

rows = []
for s in top:
    R = results(s); last = R[-1] if R else None
    assert not last or last[0] <= AS_OF
    notes = []
    anchor = None
    if len(R) >= 4 and s != "SPCX":
        anchor = R[-4]
        assert D("2025-11-15") <= anchor[0] <= D("2026-03-31"), (s, anchor)
    pat = anchor[0] + dt.timedelta(364) if anchor else None
    tinf = infer_timing(R) if len(R) >= 2 else "UNKNOWN"
    if s in CONFIRMED:
        c = CONFIRMED[s]; label, nd, src, read = "CONFIRMED", c["date"], c["source"], c["read"]
        timing = c["timing"] or (f"after-close (not read on the company page: vendor says after market close; {tinf[len('after-close ('):-1]})"
                                 if VEND.get(s, {}).get("time") == "after-close" and tinf.startswith("after-close") else tinf)
        if s in VEND and VEND[s]["date"] != nd: notes.append(f"vendor date {VEND[s]['date']} DISAGREES")
        elif s in VEND: notes.append(f"vendor (Nasdaq) agrees: {VEND[s]['date']}, {VEND[s]['time'] or 'time not supplied'}")
    elif s in VEND:
        v = VEND[s]; label, nd, read = "ESTIMATED (vendor)", v["date"], v["read"]
        src = f"Nasdaq earnings-date endpoint (api.nasdaq.com/api/analyst/{s}/earnings-date; Nasdaq names Zacks as vendor), '{v['kind']}'"
        timing = v["time"] + " (vendor)" if v["time"] else tinf
    else:
        label, nd, read = "ESTIMATED (pattern)", pat, "2026-12-03 (EDGAR lists, see out/raw/edgar/MANIFEST.tsv)"
        src = f"pattern: same quarter last year = results 8-K {anchor[2]} filed {anchor[0]} ({anchor[0]:%a}), +364 days" if anchor else "none"
        timing = tinf
        if timing.startswith("MIXED"):  # use last year's same quarter (the pattern's own anchor) and say so
            a = anchor[1]; side = "after-close" if a.hour >= 16 else "before-open" if (a.hour, a.minute) < (9, 30) else "intraday"
            timing = f"{side} (from last year's same-quarter 8-K at {a:%H:%M} ET; {tinf})"
            alt = "before-open" if side == "after-close" else "after-close"
            notes.append(f"TIMING UNSETTLED: if {alt}, the session moved would be {session_moved(nd, alt)}")
    if pat and label != "ESTIMATED (pattern)":
        notes.append(f"pattern date would be {pat} ({pat:%a})" + (" = same" if pat == nd else ""))
    if label == "ESTIMATED (pattern)" and pat and not is_session(pat):
        notes.append(f"pattern date {pat} is not an NYSE session")
    if s in CAL and label != "CONFIRMED":
        cd = [c for c in CAL[s]]
        notes.append("Nasdaq per-day calendar: " + ", ".join(f"{a} {b.replace('time-', '')}" for a, b in cd))
    elif label == "ESTIMATED (pattern)":
        notes.append("no date for this name on Nasdaq's per-day calendar 2026-12-04..2027-03-31 nor its earnings-date endpoint")
    if last: notes.append(f"latest results 8-K {last[0]} accepted {last[1]:%H:%M} ET")
    if s in EXTRA: notes.append(EXTRA[s])
    sm = session_moved(nd, timing) if nd else None
    rows.append(dict(ticker=s, company=NAME[s], weight_pct=round(W[s], 3), next_date=nd.isoformat() if nd else "",
                     weekday=f"{nd:%a}" if nd else "", timing=timing, session_moved=sm.isoformat() if sm else "",
                     label=label, source=src, source_read_date=read, notes="; ".join(notes)))

# Anthropic: beside the 25, not in totals
rows_ant = dict(ticker="ANT", company="Anthropic, PBC", weight_pct="", next_date="", weekday="", timing="", session_moved="",
                label="NO DATE (none of the three labels can be given)",
                source="no company announcement found (web search 2026-12-03, snippets only); Nasdaq earnings-date endpoint: "
                       "vendor has no date; EDGAR: no results 8-K yet (one 8-K, 2026-11-25, IPO closing)",
                source_read_date="2026-12-03", notes="IPO 2026-11-19; first quarterly report as a listed company not yet given; no "
                "same quarter last year exists, so no pattern date; predicted to enter QQQ 12/21 at about 1.46% "
                "(reconstitution/2026-12/, a proxy-float estimate, not an A2 weight); NOT in the totals")

cols = ["ticker", "company", "weight_pct", "next_date", "weekday", "timing", "session_moved", "label", "source", "source_read_date", "notes"]
with open(HERE / "CALENDAR.tsv", "w", newline="") as f:
    w = csv.DictWriter(f, cols, delimiter="\t", lineterminator="\n"); w.writeheader()
    for r in rows + [rows_ant]: w.writerow(r)

# ---- print ----
print(f"QUBE 4E earnings calendar, built offline from raw files; as-of {AS_OF}; QUB-01 resolves at the {QUB01} close")
print(f"25 names, summed A2 weight {sum(W.values()):.2f}%\n")
print("ticker  weight  next_date      timing                       session_moved  label")
for r in rows:
    print(f"{r['ticker']:6s} {r['weight_pct']:6.2f}%  {r['next_date']} {r['weekday']}  {r['timing'][:28]:28s} {r['session_moved']}     {r['label']}")
print(f"ANT     (n/a)   no date        -                            -              {rows_ant['label']}")
print("\nBy label:")
for lab in ["CONFIRMED", "ESTIMATED (vendor)", "ESTIMATED (pattern)"]:
    sel = [r for r in rows if r["label"] == lab]
    print(f"  {lab:20s} {len(sel):2d} names, {sum(r['weight_pct'] for r in sel):6.2f}%")
bys = {}
for r in rows:
    bys.setdefault(r["session_moved"], []).append(r)
print("\nBy session moved (date, count, summed weight, names with label initial C/V/P):")
for sd in sorted(bys):
    g = bys[sd]
    print(f"  {sd} {D(sd):%a}  {len(g):2d}  {sum(r['weight_pct'] for r in g):6.2f}%  " +
          ", ".join(f"{r['ticker']}({r['label'][0] if r['label'] == 'CONFIRMED' else r['label'][11]})" for r in g))
heavy = sorted(bys, key=lambda sd: -sum(r["weight_pct"] for r in bys[sd]))[:3]
print("\nThree heaviest sessions:")
for i, sd in enumerate(heavy, 1):
    g = bys[sd]
    print(f"  {i}. {sd} {D(sd):%a}: {len(g)} companies, {sum(r['weight_pct'] for r in g):.2f}%  "
          f"{'BEFORE' if D(sd) <= QUB01 else 'AFTER'} the {QUB01} close  ({', '.join(r['ticker'] for r in g)})")
pre = [r for r in rows if D(r["session_moved"]) <= QUB01]
print(f"\nSessions on or before {QUB01}: {len(pre)} companies, {sum(r['weight_pct'] for r in pre):.2f}%  ({', '.join(r['ticker'] for r in pre)})")
print(f"NYSE holidays used in the window: {sorted(h.isoformat() for h in HOL if D('2026-12-01') <= h <= D('2027-03-31'))}")
