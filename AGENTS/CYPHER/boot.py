#!/usr/bin/env python3
"""
boot.py — CYPHER boot instrument. Wall clock + ledger staleness + predictions-due
+ catalysts-due + escalation watch + incident re-checks + CISA KEV + SEC 8-K Item 1.05,
one verdict.

Built by DAEDALUS 2026-10-22 (CYPHER build; pattern = GIBBS boot.py 2026-10-14).
cwd-proof + self-locating: AGENTS/CYPHER/boot.py -> parents[2] == repo root. Pure stdlib.

Legs:
  1. ledger staleness — workbook/*.tsv AND TRADE.md (shared script; verdict = rc OR marker).
  2. predictions-due  — workbook/PREDICTIONS.tsv OPEN rows past Resolve_By.
  3. catalysts-due    — docket/CATALYSTS.tsv rows dated TODAY, within WINDOW_DAYS, or past.
  4. escalation watch — workbook/ESCALATION_WATCH.tsv: state tokens valid (Class 2); every
     non-terminal row re-checked within WATCH_STALE_DAYS.
  5. incidents        — workbook/INCIDENTS.tsv: enums valid; every live row (not FALSE /
     SUPERSEDED) carries a parsable Last_Checked; REPORTED / ATTEMPTS-ONLY rows re-checked within
     INCIDENT_RECHECK_DAYS, unless CYPHER has recorded a complete stop note (Watch_Keys token
     RECHECK-STOP@YYYY-MM-DD plus 'RECHECK-STOP reason: ...; reopen: ...' in Notes; Event_State
     unchanged). An incomplete note, or a token on a row of another state, alerts; stopped rows
     are listed on every run.
  6. matrix + map     — workbook/VX.tsv scores are 1-5 or UNKNOWN (UNKNOWN = scoring owed, REVIEW);
     Kind MECHANISM/THERMOMETER; composite = MECHANISM rows only. workbook/FLOW.tsv states valid
     and every row keyed to an existing VX vector.
  7. CISA KEV         — every KEV:<CVE> key on a live row, checked against the KEV catalog.
     A listing is a FIRED CANDIDATE: the machine flags, the OWNER sets State. Once adjudicated, the
     owner adds `KEV-SEEN:<CVE>@<dateAdded>` to the row's Watch_Keys; a listing whose dateAdded
     matches every live row's KEV-SEEN prints one ℹ️ line and no longer raises REVIEW (a new or
     changed dateAdded, or one row without the token, still alerts).
  8. SEC 8-K Item 1.05 — EDGAR full-text search over CONTROL_DAYS; the population is its own
     positive control (0 hits = the query is broken, never "quiet"); filings dated inside
     LOOKBACK_DAYS are listed for the owner to read. A recent hit whose EDGAR items lack 1.05 is a
     term match in an exhibit (e.g. an audit-committee charter), shown ℹ️ without REVIEW; a hit with
     no items metadata still alerts.
  9. SEC 8-K Item 8.01 cyber — the NON-material disclosures leg 8 cannot see (Quest Diagnostics
     10/22/2026 filed its cyber 8-K under 8.01). EDGAR full-text search on cyber terms; a hit is
     kept only if its items are a subset of {8.01, 7.01, 9.01} and include 8.01 (drops earnings,
     deal and ABS-prospectus boilerplate). Same positive control and lookback as leg 8.
     Each recent hit's matched document is fetched and read: it alerts unless BOTH incident tests
     come back empty (an incident verb within BOILER_WINDOW chars of a cyber term, AND incident
     narrative anywhere in the document: "the incident", "accessed and acquired", "notified law
     enforcement" ...). Empty on both = boilerplate, shown ℹ️ without REVIEW. A fetch failure or a
     document where the term cannot be found still alerts. Calibrated 2026-10-29 on all 47 kept hits
     2026-07-01..10-29: 16 of 16 real incidents alert, incl. SR Bancorp, whose cyber terms sit only in
     its forward-looking paragraph (AGENTS/CYPHER/research/2026-10-29_wave-recheck/BOOT_LEG9_CALIBRATION.md).

  10. bank-vendor news — Google News RSS search over the chokepoint suppliers' names AND incident
     terms (cyberattack, breach, outage, ransomware, cybersecurity incident), last 30 days as the positive
     control (0 items = the query is broken, never quiet); items published inside LOOKBACK_DAYS are listed
     for the owner to read. Covers the press-release-only class that EDGAR legs 8/9 cannot see (Jack
     Henry 2026-08-31 had no 8-K). Headlines are LEADS, never confirmation (charter guardrail 3).
     Added 2026-10-29 (Will 13:56 ET).

Combined exit (CHECK_STANDARD §9): 0 quiet · 1 REVIEW · 2 a leg FAILED / cannot certify.
Flags: --offline skips legs 7-8 and says so (rc 1 — a skipped control is reported, never a pass).
Tests: AGENTS/CYPHER/scripts/test_boot.py (throwaway copies; real files md5-checked unchanged).
Drill hooks (never set in a real boot; the header says when they are set):
  CYPHER_BOOT_TODAY=YYYY-MM-DD  evaluate date legs as of that day
  CYPHER_KEV_FILE=<json>        read the KEV catalog from a file instead of cisa.gov
  CYPHER_EDGAR_FILE=<json>      read the EDGAR search response from a file instead of efts.sec.gov
  CYPHER_EDGAR801_FILE=<json>   same, for leg 9 (one response serves both the control and the recent pull)
  CYPHER_EDGAR801_DOCDIR=<dir>  leg 9 reads each hit's document from <dir>/<file name> instead of sec.gov
  CYPHER_NEWS_FILE=<rss>        leg 10 reads the RSS feed from a file instead of news.google.com
"""

import csv
import email.utils
import html
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
STALENESS = ROOT / "scripts" / "ledger_staleness.py"
PREDICTIONS = HERE / "workbook" / "PREDICTIONS.tsv"
CATALYSTS = HERE / "docket" / "CATALYSTS.tsv"
WATCH = HERE / "workbook" / "ESCALATION_WATCH.tsv"
INCIDENTS = HERE / "workbook" / "INCIDENTS.tsv"
VX = HERE / "workbook" / "VX.tsv"
FLOW = HERE / "workbook" / "FLOW.tsv"

WINDOW_DAYS = 2              # same horizon as PROME's summons check
WATCH_STALE_DAYS = 7         # charter § ESCALATION WATCH: every open row re-checked within 7 days
INCIDENT_RECHECK_DAYS = 14
KEV_STALE_DAYS = 10          # KEV normally updates several times a week
LOOKBACK_DAYS = 7
CONTROL_DAYS = 120           # build check: 18 Item 1.05 8-Ks in 2026-07-01..10-22
KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
EDGAR_URL = "https://efts.sec.gov/LATEST/search-index"
CYBER_801_Q = ('"cybersecurity incident" OR ransomware OR "unauthorized third party" OR "threat actor" OR '
               '"security event"')  # 2026-12-15: "security event" added (MetLife 8-K missed, CYB-INC-131)
CYBER_801_ITEMS = {"8.01", "7.01", "9.01"}   # build check 2026-10-23: 468 term hits / 120d -> ~45 kept, Quest 10/22 among them
EDGAR_PAGE, EDGAR_MAX_PAGES = 100, 5
# Leg 9 boilerplate test (calibration 2026-10-29: research/2026-10-29_wave-recheck/BOOT_LEG9_CALIBRATION.md).
CYBER_TERM_RE = re.compile(r"cybersecurity incident|ransomware|unauthorized third part|threat actor|security event", re.I)
INCIDENT_NEAR_RE = re.compile(
    r"\b(discover(ed|y)|detect(ed|ion)|identified|became aware|becoming aware|learned|experienced|sustained|"
    r"gained (unauthorized )?access|exfiltrat\w*|activated (its|the)|incident response|notified law enforcement|"
    r"previously disclosed|has resulted in|was affected|impacted|forensic|recover(y|ies|ed))\b", re.I)
INCIDENT_DOC_RE = re.compile(
    r"\b(the|this|that) ((cybersecurity|cyber|data security|security|ransomware) )?incident\b|"
    r"\b(the|this|that) (cybersecurity|cyber|data security|security|ransomware) (attack|event)\b|"
    r"accessed and (acquired|exfiltrated)|gained (unauthorized )?access|"
    r"activated its (cybersecurity )?incident response|notified law enforcement|became aware of|"
    r"previously disclosed (cybersecurity |cyber )?incident", re.I)
BOILER_WINDOW = 300
SEC_ARCHIVE = "https://www.sec.gov/Archives/edgar/data"
# Leg 10: chokepoint suppliers (CHOKEPOINTS.tsv CORE / DIGITAL-BANKING / CU-VENDOR / MSP-RMM / payment middleware
# rows) x incident terms. Edit this list when the map gains a bank-facing supplier.
NEWS_URL = "https://news.google.com/rss/search"
BANK_VENDORS = ['"Jack Henry"', 'Fiserv', '"FIS Global"', '"Computer Services Inc"', 'Corelation', '"Q2 Holdings"',
                'Alkami', 'Candescent', 'Finastra', 'TruStage', '"Marquis Software"', 'Sharetec', 'Finzly',
                '"N-central"', '"N-able"', 'ConnectWise', 'Kaseya', 'Sefas', 'SitusAMC', 'Abrigo', 'Sageworks', '"core processor"',
                'Velera', '"Juniper Payments"']  # 2026-12-14: CHK-43 (Velera / Juniper Payments, CYB-INC-128) added
# 2026-11-12 (N-able Able2Shell miss, WALTER card SIG-W-20261111-022): the one 21-name OR query saturated at ~28 items
# per 30 days while "N-central" alone had 46 in 7 days, and the terms lacked the words the headlines used. Fix: query
# the names in chunks of NEWS_CHUNK and merge; add "zero-day" / exploited / offline to the query and the title test.
NEWS_TERMS = '(cyberattack OR breach OR outage OR "cybersecurity incident" OR ransomware OR "zero-day" OR exploited OR offline)'
NEWS_CHUNK = 4
NEWS_CONTROL_DAYS = 30
NEWS_TITLE_INCIDENT_RE = re.compile(r"cyber|breach|outage|ransomware|hack|incident|attack|offline|disrupt|extortion|compromis|zero-day|exploit", re.I)
NEWS_TITLE_VENDOR_RE = re.compile("|".join(re.escape(v.strip('"')) for v in BANK_VENDORS), re.I)
import pathlib, sys  # WQ-600: SEC contact lives in the gitignored local .env (scripts/sec_contact.py)
sys.path.append(str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "scripts" / "sec_contact.py").is_file()) / "scripts"))
from sec_contact import sec_ua
USER_AGENT = sec_ua("CYPHER-Research {}")   # SEC requires a contact; fleet form (REGINALD)
TIMEOUT = 25

WATCH_STATES = {"ARMED", "NOT-FIRED", "FIRED", "STOOD-DOWN", "UNOBSERVABLE", "CANNOT-FIRE"}
WATCH_TERMINAL = {"FIRED", "STOOD-DOWN"}            # no re-check clock, no KEV watch
WATCH_NO_CLOCK = WATCH_TERMINAL | {"UNOBSERVABLE", "CANNOT-FIRE"}
CLASSES = {"VULN-WIDESPREAD", "SUPPLY-CHAIN", "RANSOMWARE-EXTORTION", "DATA-THEFT", "OT-PHYSICAL",
           "INFRA-OUTAGE", "CA-TRUST", "STATE-CAMPAIGN", "INFO-INTEGRITY", "UNCLASSIFIED"}
EVENT_STATES = {"CONFIRMED", "ATTEMPTS-ONLY", "DISCLOSED", "REPORTED", "FALSE", "SUPERSEDED"}
EVENT_DEAD = {"FALSE", "SUPERSEDED"}
RECHECK_STATES = {"REPORTED", "ATTEMPTS-ONLY"}
BASES = {"PRIMARY-VERIFIED", "ARTIFACT-VERIFIED", "SECONDARY-SOURCE", "OWNER-ASSERTED", "UNANCHORED"}
VX_KINDS = {"MECHANISM", "THERMOMETER"}
FLOW_STATES = {"CONFIRMED", "NOT-OBSERVED", "MODELED", "UNTESTED"}
CVE_RE = re.compile(r"^CVE-\d{4}-\d{4,}$")

_DRILL = os.environ.get("CYPHER_BOOT_TODAY")
TODAY = date.fromisoformat(_DRILL) if _DRILL else date.today()
OFFLINE = "--offline" in sys.argv[1:]


def run_alert(cmd):
    """Shared ledger_staleness runner (CHECK_STANDARD §8/§9): 0 quiet · 1 REVIEW · 2 failure."""
    try:
        p = subprocess.run([sys.executable, *cmd], cwd=str(ROOT), capture_output=True, text=True)
    except Exception as e:  # noqa: BLE001
        print(f"  boot.py: FAILED to launch {cmd[0]}: {e}", file=sys.stderr)
        return 2
    out, err = (p.stdout or "").strip(), (p.stderr or "").strip()
    if out:
        print(out)
    if err:
        print(err, file=sys.stderr)
    if p.returncode not in (0, 1):
        return 2
    return 1 if (p.returncode == 1 or "⚠️" in out or "🔴" in out) else 0


def _rows(path, skip_comments=True):
    with path.open(encoding="utf-8") as f:
        lines = [ln for ln in f if not (skip_comments and ln.startswith("#"))]
    return list(csv.DictReader(lines, delimiter="\t"))


def _missing(label, path):
    try:
        shown = path.relative_to(HERE)
    except ValueError:          # a drill or a moved file: never let the failure path itself crash
        shown = path
    return 2, [f"  🔴 {label}: {shown} MISSING — the register this leg certifies does not "
               f"exist; enforcement is silently absent, do NOT read this as quiet"]


def _load(label, path):
    """(rows, None) or (None, (rc, lines)) — one failure shape for every ledger leg."""
    if not path.exists():
        return None, _missing(label, path)
    try:
        return _rows(path), None
    except Exception as e:  # noqa: BLE001
        return None, (2, [f"  🔴 {label}: read error {type(e).__name__}: {e}"])


def _date(raw):
    try:
        return datetime.strptime((raw or "").strip()[:10], "%Y-%m-%d").date()
    except ValueError:
        return None


def _token(cell):
    return (cell or "").strip().upper().split(" ")[0]


def predictions_due():
    rows, fail = _load("predictions", PREDICTIONS)
    if fail:
        return fail
    due, unparsed, open_n = [], 0, 0
    for r in rows:
        if _token(r.get("Status")) != "OPEN":
            continue
        open_n += 1
        when = _date(r.get("Resolve_By"))
        if when is None:
            unparsed += 1
            continue
        if when <= TODAY:
            due.append(f"  ⚠️ DUE: {(r.get('ID') or '?').strip()} [{r.get('Resolve_By')}] {(r.get('Prediction') or '').strip()[:70]}")
    if unparsed:
        due.append(f"  ⚠️ {unparsed} OPEN row(s) with an unparsable Resolve_By — cannot tell if due; fix the date")
    if due:
        return 1, due + [f"  ({len(rows)} row(s), {open_n} OPEN scanned on Resolve_By)"]
    return 0, [f"  ✓ none due — {len(rows)} row(s), {open_n} OPEN scanned on Resolve_By"]


def catalysts_due():
    if not CATALYSTS.exists():
        return _missing("catalysts", CATALYSTS)
    try:
        rows = _rows(CATALYSTS, skip_comments=False)   # PROME's summons reader takes line 1 as the header
    except Exception as e:  # noqa: BLE001
        return 2, [f"  🔴 catalysts: read error {type(e).__name__}: {e}"]
    if rows and "date" not in rows[0]:
        return 2, ["  🔴 catalysts: CATALYSTS.tsv line 1 is not the `date…` header — PROME's summons reader would misparse it"]
    horizon = TODAY + timedelta(days=WINDOW_DAYS)
    window, past, unparsed, forward = [], [], 0, 0
    for r in rows:
        when = _date(r.get("date"))
        if when is None:
            unparsed += 1
            continue
        if when >= TODAY:
            forward += 1
        line = f"{r.get('date')} [{(r.get('priority') or '?').strip()}] {(r.get('event') or '').strip()[:60]}"
        if when < TODAY:
            past.append((when, line))
        elif when <= horizon:
            window.append(f"  ⚠️ {'TODAY' if when == TODAY else f'in {(when - TODAY).days}d'}: {line}")
    out = list(window)
    if past:
        past.sort()
        out.append(f"  ⚠️ {len(past)} past-dated row(s) (oldest {past[0][0]}) — owner prunes or re-dates: "
                   + " · ".join(l for _, l in past[:3]) + (" …" if len(past) > 3 else ""))
    if forward == 0:
        out.append("  ⚠️ EMPTY-FORWARD: no row dated today or later — nothing can summon this desk")
    if unparsed:
        out.append(f"  ⚠️ {unparsed} row(s) with no parseable date — not scanned")
    if out:
        return 1, out + [f"  ({len(rows)} row(s) scanned; window {WINDOW_DAYS}d)"]
    return 0, [f"  ✓ none due — {len(rows)} row(s) scanned, {forward} forward, none inside {WINDOW_DAYS}d"]


def escalation_watch():
    rows, fail = _load("escalation watch", WATCH)
    if fail:
        return fail
    if not rows:
        return 1, ["  ⚠️ 0 watch rows — nothing is being watched. If a wave is open this is a defect (PAT-155)"]
    out, waves = [], {}
    for r in rows:
        wid, row = (r.get("Wave_ID") or "?").strip(), (r.get("Row") or "?").strip()
        tok = _token(r.get("State"))
        waves.setdefault(wid, {}).setdefault(tok, 0)
        waves[wid][tok] += 1
        if tok not in WATCH_STATES:
            out.append(f"  ⚠️ {wid} row {row}: State '{(r.get('State') or '').strip()[:30]}' is not a Class 2 token — fix it")
            continue
        if tok in WATCH_NO_CLOCK:
            continue
        when = _date(r.get("State_As_Of"))
        if when is None:
            out.append(f"  ⚠️ {wid} row {row}: unparsable State_As_Of — cannot tell when it was last checked")
        elif (TODAY - when).days > WATCH_STALE_DAYS:
            out.append(f"  ⚠️ RE-CHECK DUE: {wid} row {row} ({tok}, as of {when}, {(TODAY - when).days}d) — "
                       f"{(r.get('Sign') or '').strip()[:60]}")
    summary = []
    for wid, counts in waves.items():
        open_ = any(t not in ("STOOD-DOWN",) for t in counts)
        summary.append(f"  {'◉' if open_ else '○'} {wid}: " + " · ".join(f"{t} {n}" for t, n in sorted(counts.items()))
                       + ("" if open_ else " (closed)"))
        if counts.get("FIRED"):
            summary.append(f"  ℹ️ {wid}: {counts['FIRED']} FIRED row(s) — each needs its consequence-owner packet (row Notes)")
    if out:
        return 1, out + summary
    return 0, [f"  ✓ every open row checked within {WATCH_STALE_DAYS}d — {len(rows)} row(s)"] + summary


def incidents():
    rows, fail = _load("incidents", INCIDENTS)
    if fail:
        return fail
    if not rows:
        return 1, ["  ⚠️ 0 incident rows — an empty ledger certifies nothing (PAT-155)"]
    out, stale, stopped = [], [], []
    for r in rows:
        iid = (r.get("ID") or "?").strip()
        for col, allowed in (("Class", CLASSES), ("Event_State", EVENT_STATES), ("Basis", BASES)):
            if _token(r.get(col)) not in allowed:
                out.append(f"  ⚠️ {iid}: {col} '{(r.get(col) or '').strip()[:30]}' is not in the declared enum")
        state = _token(r.get("Event_State"))
        when = _date(r.get("Last_Checked"))
        stop = _recheck_stop(r)          # None = no token; True = complete note; str = what is missing
        if stop is not None and state not in RECHECK_STATES:
            out.append(f"  ⚠️ {iid}: RECHECK-STOP token on a {state} row — left over; remove it")
            stop = None
        elif isinstance(stop, str):
            out.append(f"  ⚠️ {iid}: incomplete RECHECK-STOP note ({stop}) — row stays on the {INCIDENT_RECHECK_DAYS}-day clock")
            stop = None
        if state not in EVENT_DEAD and when is None:
            out.append(f"  ⚠️ {iid}: blank or unparsable Last_Checked on a {state} row — cannot tell when it was last checked")
        elif stop is True:
            stopped.append(iid)          # CYPHER's recorded decision to stop re-searching; state unchanged
        elif state in RECHECK_STATES and (TODAY - when).days > INCIDENT_RECHECK_DAYS:
            stale.append((when, f"{iid} ({state}, {when})"))
    if stale:
        stale.sort()
        out.append(f"  ⚠️ RE-CHECK DUE: {len(stale)} REPORTED/ATTEMPTS-ONLY row(s) last checked >{INCIDENT_RECHECK_DAYS}d ago: "
                   + " · ".join(s for _, s in stale[:5]) + (" …" if len(stale) > 5 else ""))
    stop_line = (f"  ℹ️ re-check stopped by CYPHER's note: {len(stopped)} row(s)"
                 + (": " + " · ".join(stopped) if stopped else ""))
    if out:
        return 1, out + [stop_line, f"  ({len(rows)} incident row(s) scanned)"]
    return 0, [f"  ✓ enums valid; every live row dated; no REPORTED/ATTEMPTS-ONLY row older than "
               f"{INCIDENT_RECHECK_DAYS}d — {len(rows)} row(s)", stop_line]


STOP_REASON_RE = re.compile(r"RECHECK-STOP reason:\s*(.*?)\s*;\s*reopen:\s*(.*?)\s*(?:\||$)")


def _recheck_stop(r):
    """Stop note on the 14-day re-check (DAEDALUS spec 2026-12-09, built by CYPHER 2026-12-10).
    Token `RECHECK-STOP@YYYY-MM-DD` as one ';'-part of Watch_Keys; Notes must hold
    `RECHECK-STOP reason: <why>; reopen: <named event>` with both parts non-empty.
    Returns None (no token), True (complete) or a string naming what is missing."""
    parts = [p.strip() for p in (r.get("Watch_Keys") or "").split(";")]
    toks = [p for p in parts if p.startswith("RECHECK-STOP")]
    if not toks:
        return None
    tok = toks[0]
    if not tok.startswith("RECHECK-STOP@") or _date(tok.split("@", 1)[1]) is None:
        return "token date missing or unparsable"
    m = STOP_REASON_RE.search(r.get("Notes") or "")
    if not m:
        return "no 'RECHECK-STOP reason: ...; reopen: ...' in Notes"
    if not m.group(1).strip():
        return "reason empty"
    if not m.group(2).strip():
        return "reopen empty"
    return True


def matrix_and_flow():
    vx, fail = _load("matrix", VX)
    if fail:
        return fail
    fl, fail = _load("flow", FLOW)
    if fail:
        return fail
    if not vx:
        return 1, ["  ⚠️ 0 matrix rows — no vector can be scored or stacked (PAT-155)"]
    out, ids, unscored, mech = [], set(), [], []
    for r in vx:
        vid = (r.get("ID") or "?").strip()
        ids.add(vid)
        kind, score = _token(r.get("Kind")), _token(r.get("Score"))
        if kind not in VX_KINDS:
            out.append(f"  ⚠️ {vid}: Kind '{(r.get('Kind') or '').strip()[:20]}' is not MECHANISM/THERMOMETER")
        if score == "UNKNOWN":
            unscored.append(vid)
        elif score not in {"1", "2", "3", "4", "5"}:
            out.append(f"  ⚠️ {vid}: Score '{(r.get('Score') or '').strip()[:20]}' is not 1-5 or UNKNOWN")
        elif kind == "MECHANISM":
            mech.append(int(score))
    n_mech = sum(1 for r in vx if _token(r.get("Kind")) == "MECHANISM")
    if unscored:
        out.append(f"  ⚠️ UNSCORED: {len(unscored)} of {len(vx)} vector(s) ({' '.join(unscored[:9])}{' …' if len(unscored) > 9 else ''}) — "
                   f"scoring is the desk's judgment and is owed; the composite cannot be stated")
    for r in fl:
        fid = (r.get("ID") or "?").strip()
        if _token(r.get("State")) not in FLOW_STATES:
            out.append(f"  ⚠️ {fid}: State '{(r.get('State') or '').strip()[:20]}' is not in the declared FLOW enum")
        if (r.get("Vector") or "").strip() not in ids:
            out.append(f"  ⚠️ {fid}: Vector '{(r.get('Vector') or '').strip()[:20]}' has no VX row — an orphan mechanism")
    comp = (f"Total {sum(mech)}/{5 * n_mech} (raw; report the shared-root-adjusted total beside it)"
            if len(mech) == n_mech and n_mech else "composite UNKNOWN until every MECHANISM row is scored")
    tail = f"  ({len(vx)} vector(s), {n_mech} MECHANISM; {len(fl)} flow row(s); {comp})"
    if out:
        return 1, out + [tail]
    return 0, [f"  ✓ every vector scored and every flow row valid — {comp}", tail]


def _kev_keys():
    """({CVE: [row labels]}, {(label, CVE): dateAdded seen}, malformed-key lines) from live rows."""
    keys, seen, bad = {}, {}, []
    for path, idcol, statecol, dead in ((WATCH, "Row", "State", WATCH_TERMINAL),
                                        (INCIDENTS, "ID", "Event_State", EVENT_DEAD)):
        if not path.exists():
            continue
        for r in _rows(path):
            if _token(r.get(statecol)) in dead:
                continue
            label = (f"{(r.get('Wave_ID') or '').strip()} row {(r.get(idcol) or '?').strip()}"
                     if path == WATCH else (r.get(idcol) or "?").strip())
            raw = (r.get("Watch_Keys") or "").strip()
            for part in filter(None, (p.strip() for p in raw.split(";"))):
                if part.upper().startswith("KEV-SEEN:"):
                    for tok in filter(None, (c.strip().upper() for c in part[9:].split(","))):
                        cve, _, added = tok.partition("@")
                        if CVE_RE.match(cve) and _date(added):
                            seen[(label, cve)] = added[:10]
                        else:
                            bad.append(f"  ⚠️ {label}: malformed KEV-SEEN token '{tok}' — want CVE-YYYY-N@YYYY-MM-DD")
                    continue
                if not part.upper().startswith("KEV:"):
                    continue
                for cve in filter(None, (c.strip().upper() for c in part[4:].split(","))):
                    if CVE_RE.match(cve):
                        keys.setdefault(cve, []).append(label)
                    else:
                        bad.append(f"  ⚠️ {label}: malformed KEV key '{cve}' — not checked")
    return keys, seen, bad


def _fetch_json(url, env_var, params=None):
    """(obj, source_label) — raises on any failure; the caller turns that into rc 2."""
    path = os.environ.get(env_var)
    if path:
        return json.loads(Path(path).read_text(encoding="utf-8")), f"DRILL FILE {path}"
    full = url + ("?" + urllib.parse.urlencode(params) if params else "")
    req = urllib.request.Request(full, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return json.loads(resp.read().decode("utf-8")), "LIVE " + url


def kev():
    try:
        keys, seen, bad = _kev_keys()
    except Exception as e:  # noqa: BLE001
        return 2, [f"  🔴 KEV: could not read Watch_Keys ({type(e).__name__}: {e}) — cannot certify"]
    if not keys:
        return (1 if bad else 0), bad + ["  ✓ 0 KEV keys on live rows — nothing to check (say so, never imply a check ran)"]
    if OFFLINE:
        return 1, bad + [f"  ⚠️ NOT RUN (--offline): {len(keys)} KEV key(s) unchecked — a skipped control is not a pass"]
    try:
        cat, src = _fetch_json(KEV_URL, "CYPHER_KEV_FILE")
        vulns = cat["vulnerabilities"]
        if not isinstance(vulns, list) or not vulns:
            raise ValueError("catalog has 0 vulnerabilities")
    except Exception as e:  # noqa: BLE001
        return 2, bad + [f"  🔴 KEV: fetch/parse FAILED ({type(e).__name__}: {e}) — cannot certify; "
                         f"do NOT read as 'not listed'. Check {KEV_URL} by hand"]
    listed = {(v.get("cveID") or "").strip().upper(): v for v in vulns}
    out, adjudicated = list(bad), []
    for cve, labels in sorted(keys.items()):
        if cve in listed:
            added = (listed[cve].get("dateAdded") or "")[:10]
            open_rows = [lb for lb in labels if seen.get((lb, cve)) != added]
            if open_rows:
                out.append(f"  ⚠️ KEV LISTED: {cve} (dateAdded {added}) — rows: {', '.join(open_rows)}. "
                           f"FIRED CANDIDATE: the owner sets State and sends the P1 packet; the machine never writes. "
                           f"Once adjudicated, add KEV-SEEN:{cve}@{added} to the row's Watch_Keys")
            else:
                adjudicated.append(f"{cve}@{added} ({', '.join(labels)})")
    released = _date(cat.get("dateReleased"))
    if released is None:
        out.append("  ⚠️ KEV catalog dateReleased unparsable — catalog freshness unknown")
    elif (TODAY - released).days > KEV_STALE_DAYS:
        out.append(f"  ⚠️ KEV catalog released {released} ({(TODAY - released).days}d) — the feed itself may be stale")
    if adjudicated:
        print(f"  ℹ️ already adjudicated (KEV-SEEN matches dateAdded): {' · '.join(adjudicated)}")
    tail = f"  ({len(keys)} key(s) vs KEV v{cat.get('catalogVersion')} released {cat.get('dateReleased')}, {len(vulns)} entries; source {src})"
    if out:
        return 1, out + [tail]
    absent = sorted(c for c in keys if c not in listed)
    return 0, [f"  ✓ {len(absent)} watched CVE(s) absent from KEV: {', '.join(absent) or 'none'}; "
               f"{len(adjudicated)} listed and adjudicated", tail]


def edgar_105():
    if OFFLINE:
        return 1, ["  ⚠️ NOT RUN (--offline): 8-K Item 1.05 sweep unchecked — a skipped control is not a pass"]
    start = TODAY - timedelta(days=CONTROL_DAYS)
    params = {"q": '"Item 1.05"', "forms": "8-K", "dateRange": "custom",
              "startdt": start.isoformat(), "enddt": TODAY.isoformat()}
    try:
        d, src = _fetch_json(EDGAR_URL, "CYPHER_EDGAR_FILE", params)
        total = int(d["hits"]["total"]["value"])
        hits = d["hits"]["hits"]
    except Exception as e:  # noqa: BLE001
        return 2, [f"  🔴 8-K Item 1.05: fetch/parse FAILED ({type(e).__name__}: {e}) — cannot certify; "
                   f"do NOT read as 'no filings'"]
    if total == 0:
        return 2, [f"  🔴 8-K Item 1.05: 0 filings in {CONTROL_DAYS}d — the positive-control population is empty, so the "
                   f"QUERY is likely broken (build check found 18 in 2026-07-01..10-22). Do NOT read as quiet"]
    recent_from = TODAY - timedelta(days=LOOKBACK_DAYS)
    recent, seen = [], set()
    for h in hits:
        s = h.get("_source") or {}
        when = _date(s.get("file_date"))
        name = ((s.get("display_names") or ["?"])[0] or "?")[:70]
        key = (s.get("file_date"), name)
        if when and when >= recent_from and key not in seen:
            seen.add(key)
            items = s.get("items")
            if items and "1.05" not in items:
                print(f"  ℹ️ 8-K term match {s.get('file_date')}: {name} — items {', '.join(items)}, NOT filed under "
                      f"Item 1.05 (exhibit text such as an audit charter); no REVIEW")
                continue
            recent.append(f"  ⚠️ 8-K Item 1.05 {s.get('file_date')}: {name} — read it: bank, core/digital vendor, or a wave CVE?")
    out = sorted(recent, reverse=True)
    if total > len(hits):
        out.append(f"  ⚠️ {total} filings but only {len(hits)} returned — the recent list may be incomplete")
    tail = f"  ({total} Item 1.05 8-K(s) in {start}..{TODAY}; listing filings since {recent_from}; source {src})"
    if out:
        return 1, out + [tail]
    return 0, [f"  ✓ no Item 1.05 8-K filed since {recent_from}; control population {total} in {CONTROL_DAYS}d", tail]


def _doc_text(hit):
    """Plain text of the EDGAR document a full-text hit matched. Raises on any failure."""
    adsh, _, fname = (hit.get("_id") or "").partition(":")
    if not adsh or not fname or "/" in fname:
        raise ValueError(f"unusable hit id {hit.get('_id')!r}")
    ddir = os.environ.get("CYPHER_EDGAR801_DOCDIR")
    if ddir:
        raw = (Path(ddir) / fname).read_text(encoding="utf-8", errors="ignore")
    else:
        cik = str(int(((hit.get("_source") or {}).get("ciks") or [""])[0]))
        url = f"{SEC_ARCHIVE}/{cik}/{adsh.replace('-', '')}/{fname}"
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            raw = resp.read().decode("utf-8", errors="ignore")
    raw = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)))


def _boilerplate(hit):
    """(True, why) only when the document has cyber terms and NO incident signal; else (False, why)."""
    try:
        text = _doc_text(hit)
    except Exception as e:  # noqa: BLE001 — unread is never boilerplate
        return False, f"document unread ({type(e).__name__})"
    occ = [m.start() for m in CYBER_TERM_RE.finditer(text)]
    if not occ:
        return False, "cyber term not found in the document text"
    if any(INCIDENT_NEAR_RE.search(text[max(0, o - BOILER_WINDOW):o + BOILER_WINDOW]) for o in occ):
        return False, "incident wording near a cyber term"
    if INCIDENT_DOC_RE.search(text):
        return False, "incident narrative in the document"
    return True, f"{len(occ)} cyber term(s), no incident wording"


def edgar_801():
    if OFFLINE:
        return 1, ["  ⚠️ NOT RUN (--offline): 8-K Item 8.01 cyber sweep unchecked — a skipped control is not a pass"]
    start = TODAY - timedelta(days=CONTROL_DAYS)
    recent_from = TODAY - timedelta(days=LOOKBACK_DAYS)
    base = {"q": CYBER_801_Q, "forms": "8-K", "dateRange": "custom", "enddt": TODAY.isoformat()}
    try:
        d, src = _fetch_json(EDGAR_URL, "CYPHER_EDGAR801_FILE", dict(base, startdt=start.isoformat()))
        total = int(d["hits"]["total"]["value"])
        if os.environ.get("CYPHER_EDGAR801_FILE"):
            rtotal, hits = total, d["hits"]["hits"]
        else:
            r, _ = _fetch_json(EDGAR_URL, "CYPHER_EDGAR801_FILE", dict(base, startdt=recent_from.isoformat()))
            rtotal, hits = int(r["hits"]["total"]["value"]), r["hits"]["hits"]
            page = 1
            while len(hits) < rtotal and page < EDGAR_MAX_PAGES:
                more, _ = _fetch_json(EDGAR_URL, "CYPHER_EDGAR801_FILE",
                                      dict(base, startdt=recent_from.isoformat(), **{"from": page * EDGAR_PAGE}))
                if not more["hits"]["hits"]:
                    break
                hits += more["hits"]["hits"]
                page += 1
    except Exception as e:  # noqa: BLE001
        return 2, [f"  🔴 8-K 8.01 cyber: fetch/parse FAILED ({type(e).__name__}: {e}) — cannot certify; "
                   f"do NOT read as 'no filings'"]
    if total == 0:
        return 2, [f"  🔴 8-K 8.01 cyber: 0 term hits in {CONTROL_DAYS}d — the positive-control population is empty, so "
                   f"the QUERY is likely broken (build check found 468 in 120d to 2026-10-23). Do NOT read as quiet"]
    recent, seen = [], set()
    for h in hits:
        s = h.get("_source") or {}
        items = set(s.get("items") or [])
        when = _date(s.get("file_date"))
        name = ((s.get("display_names") or ["?"])[0] or "?")[:70]
        key = (s.get("file_date"), name)
        if when and when >= recent_from and "8.01" in items and items <= CYBER_801_ITEMS and key not in seen:
            seen.add(key)
            boiler, why = _boilerplate(h)
            if boiler:
                print(f"  ℹ️ 8-K 8.01 cyber-term {s.get('file_date')}: {name} — boilerplate only ({why}); no REVIEW")
                continue
            recent.append(f"  ⚠️ 8-K 8.01 cyber-term {s.get('file_date')}: {name} — {why}: read it. Bank/vendor?")
    out = sorted(recent, reverse=True)
    if rtotal > len(hits):
        out.append(f"  ⚠️ {rtotal} recent term hits but only {len(hits)} read — the recent list may be incomplete")
    tail = (f"  ({total} cyber-term 8-K(s) in {start}..{TODAY}; items filter {{8.01, 7.01, 9.01}}; listing since "
            f"{recent_from}; source {src}. A quiet leg = no NON-material cyber 8-K matched, not 'no incident')")
    if out:
        return 1, out + [tail]
    return 0, [f"  ✓ no 8.01 cyber-term 8-K since {recent_from}; control population {total} in {CONTROL_DAYS}d", tail]


def bank_vendor_news():
    if OFFLINE:
        return 1, ["  ⚠️ NOT RUN (--offline): bank-vendor news sweep unchecked — a skipped control is not a pass"]
    path = os.environ.get("CYPHER_NEWS_FILE")
    try:
        import xml.etree.ElementTree as ET
        if path:
            items = ET.fromstring(Path(path).read_text(encoding="utf-8")).findall(".//item")
            src = f"DRILL FILE {path}"
        else:
            items, titles_seen = [], set()
            chunks = [BANK_VENDORS[i:i + NEWS_CHUNK] for i in range(0, len(BANK_VENDORS), NEWS_CHUNK)]
            for chunk in chunks:   # any chunk failing fails the leg (rc 2): a partial sweep is not certified
                query = f"({' OR '.join(chunk)}) {NEWS_TERMS} when:{NEWS_CONTROL_DAYS}d"
                full = NEWS_URL + "?" + urllib.parse.urlencode({"q": query, "hl": "en-US", "gl": "US", "ceid": "US:en"})
                req = urllib.request.Request(full, headers={"User-Agent": "research-bot/1.0"})   # WQ-735 honest client name (Will 2026-11-23)
                with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                    raw = resp.read().decode("utf-8", errors="ignore")
                for it in ET.fromstring(raw).findall(".//item"):
                    t = (it.findtext("title") or "").strip()
                    if t not in titles_seen:
                        titles_seen.add(t)
                        items.append(it)
            src = f"LIVE news.google.com/rss/search, {len(chunks)} chunked queries"
    except Exception as e:  # noqa: BLE001
        return 2, [f"  🔴 bank-vendor news: fetch/parse FAILED ({type(e).__name__}: {e}) — cannot certify; "
                   f"do NOT read as 'no stories'. Search trade press by hand"]
    if not items:
        return 2, [f"  🔴 bank-vendor news: 0 items in {NEWS_CONTROL_DAYS}d — the positive-control population is empty, so "
                   f"the QUERY is likely broken (build check found 89 on 2026-10-29). Do NOT read as quiet"]
    recent_from = TODAY - timedelta(days=LOOKBACK_DAYS)
    recent, seen, body_only = [], set(), 0
    for it in items:
        title = (it.findtext("title") or "?").strip()
        if not (NEWS_TITLE_VENDOR_RE.search(title) and NEWS_TITLE_INCIDENT_RE.search(title)):
            body_only += 1          # the search matched the article body, not the headline: counted, not listed
            continue
        try:
            when = email.utils.parsedate_to_datetime(it.findtext("pubDate") or "").date()
        except (TypeError, ValueError):
            when = None
        if when is None:
            recent.append((date.min, f"  ⚠️ bank-vendor news (undated): {title[:110]} — read it"))
        elif recent_from <= when <= TODAY and title not in seen:
            seen.add(title)
            recent.append((when, f"  ⚠️ bank-vendor news {when}: {title[:110]} — LEAD: confirm at the vendor or victim, then match CHOKEPOINTS"))
    recent.sort(reverse=True)
    out = [line for _, line in recent]
    tail = (f"  ({len(items)} item(s) in {NEWS_CONTROL_DAYS}d for {len(BANK_VENDORS)} supplier names x incident terms; "
            f"{body_only} matched only in the article body (not listed); headline matches listed since "
            f"{recent_from}; source {src}. Headlines are leads, never confirmation)")
    if out:
        return 1, out + [tail]
    return 0, [f"  ✓ no bank-vendor incident headline since {recent_from}; control population {len(items)} in {NEWS_CONTROL_DAYS}d", tail]


def main():
    print("=" * 74)
    print(f"  ⏰ WALL CLOCK: {datetime.now().strftime('%Y-%m-%d %H:%M %A')} — never hand-write a time; copy this line")
    if _DRILL:
        print(f"  🧪 DRILL CLOCK: date legs evaluate as of {TODAY} (CYPHER_BOOT_TODAY) — NOT a real boot")
    for v in ("CYPHER_KEV_FILE", "CYPHER_EDGAR_FILE", "CYPHER_EDGAR801_FILE", "CYPHER_NEWS_FILE"):
        if os.environ.get(v):
            print(f"  🧪 DRILL FILE: {v}={os.environ[v]} — NOT a real boot")
    print("  CYPHER BOOT — staleness · predictions · catalysts · watch · incidents · matrix/map · KEV · 8-K 1.05 · 8-K 8.01 · bank-vendor news")
    print("=" * 74)
    rcs = []
    print("\n--- 1. ledger staleness (workbook + TRADE.md) ---")
    sw = run_alert([str(STALENESS), "CYPHER", "--quiet"])
    st = run_alert([str(STALENESS), "CYPHER", "--trade", "--quiet"])
    if sw == st == 0:
        print("  ✓ quiet (alert-contract: this check prints only when stale or misconfigured)")
    rcs.append(2 if 2 in (sw, st) else (1 if 1 in (sw, st) else 0))
    for title, fn in (("2. predictions-due (OPEN rows past Resolve_By)", predictions_due),
                      ("3. catalysts-due (docket/CATALYSTS.tsv: today · ≤2d · past)", catalysts_due),
                      ("4. escalation watch (Class 2 tokens · 7-day re-check)", escalation_watch),
                      ("5. incidents (enums · 14-day re-check of unconfirmed rows)", incidents),
                      ("6. convergence matrix + transmission map (scores · tokens · orphans)", matrix_and_flow),
                      ("7. CISA KEV (watched CVEs on live rows)", kev),
                      ("8. SEC 8-K Item 1.05 (material cyber incidents)", edgar_105),
                      ("9. SEC 8-K Item 8.01 cyber terms (NON-material disclosures)", edgar_801),
                      ("10. bank-vendor news (press-release-only incidents EDGAR cannot see)", bank_vendor_news)):
        print(f"\n--- {title} ---")
        rc, lines = fn()
        print("\n".join(lines))
        rcs.append(rc)
    print("\n" + "=" * 74)
    if 2 in rcs:
        print("  CYPHER boot: a leg FAILED — check manually, do NOT assume quiet.")
        return 2
    if 1 in rcs:
        print("  CYPHER boot: REVIEW — work the flagged items before new research.")
        return 1
    print("  CYPHER boot: all quiet.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
