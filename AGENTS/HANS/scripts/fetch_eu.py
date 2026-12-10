#!/usr/bin/env python3
"""
HANS European primary-source fetcher — ECB Data Portal (+ optional GIE AGSI+).

WHY THIS EXISTS: on 2026-08-28 this desk reported that the Bund, EGB spreads and
EU storage were "not auto-pullable" and would stay manual. That was WRONG — it
was a claim about yfinance, not about the world. The ECB Data Portal serves the
euro-area yield curve DAILY and per-country 10Y yields MONTHLY, with NO API KEY.
Checking the primary before declaring an instrument unreachable is the lesson.
  [[finding_unfetched_is_not_unavailable]]

SOURCES, all primary:
  ECB Data Portal  data-api.ecb.europa.eu   no key      daily + monthly (incl. the deposit rate)
  GIE AGSI+        agsi.gie.eu/api          FREE key    daily storage, EU aggregate AND Germany
                   -> set AGSI_API_KEY in FORGE/tools/market-data/.env
  FRED             via FORGE fetch.py       fleet key   Fed target range bounds (DFEDTARL/U),
                   called as a subprocess so its key, cache and retries are reused, not copied
                   (added 2026-12-10 on CATO's review: the 12/9 FOMC hike sat unabsorbed in
                   STATUS because the Fed leg of the policy gap was hand-carried)

STILL UNREACHABLE and honestly named (do not let this file imply coverage):
  UK gilt 10Y/30Y — no free DAILY source found. FRED IRLTLT01GBM156N is MONTHLY
  and lagged ~2 months (Jun-2026 = 4.796 vs an Aug TE print of 5.1548), so it is
  a cross-check, NOT a level. HANS-T-06 / T-13 stay manual.
"""
import csv, io, json, os, sys, urllib.request
from pathlib import Path

ECB = "https://data-api.ecb.europa.eu/service/data"
TIMEOUT = 25
# WQ-735 (Will 2026-11-23; PROME packet 2026-11-23): the fleet's honest client name on every
# request this module makes. If a source later refuses it, do NOT switch back: mark the reading
# unavailable and send PROME a packet (rule 2 of that packet).
UA = "research-bot/1.0"
# euro-area AAA spot curve — the standard daily Bund proxy
AAA10Y = "YC/B.U2.EUR.4F.G_N_A.SV_C_YM.SR_10Y"
# long-term rate for convergence purposes, per country (MONTHLY)
CTRY = {c: f"IRS/M.{c}.L.L40.CI.0000.EUR.N.Z" for c in ("DE", "IT", "FR", "ES")}
# ECB deposit facility rate, DAILY level (keyless). The DECISION is still event-driven
# (HANS-T-04 grades on the press release); this is the dated level for the policy gap.
ECB_DFR = "FM/D.U2.EUR.4F.KR.DFR.LEV"
FETCH_PY = Path(__file__).resolve().parents[3] / "FORGE/tools/market-data/fetch.py"


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.read().decode("utf-8", "replace")


def spread_bp(cv, dv):
    """Spread in bp, ROUNDED to 0.1bp before any band comparison (DOCKET L546, DAEDALUS 2026-10-08).
    ECB IRS OBS_VALUE publishes up to 3 decimals (IT 3.559; the DECIMALS attribute says 2 - the data
    says 3), so a difference x100 is exact at 0.1bp. Unrounded, (4.03-2.03)*100 = 200.00000000000006
    passes a strict '> 200' and an exactly-on-edge print fires a false leg."""
    return round((cv - dv) * 100, 1)


def ecb(series, n=1):
    """Return [(period, value)] most-recent-first, or [] on any failure."""
    try:
        raw = _get(f"{ECB}/{series}?lastNObservations={n}&format=csvdata")
        rows = list(csv.DictReader(io.StringIO(raw)))
        out = [(r["TIME_PERIOD"], float(r["OBS_VALUE"])) for r in rows if r.get("OBS_VALUE")]
        return sorted(out, reverse=True)
    except Exception:
        return []


# ---------------------------------------------------------------------------
# BANK OF ENGLAND IADB — DAILY, KEYLESS. Added 2026-09-19.
# 🔴 THIS FILE AND THE CHARTER BOTH SAID "UK 10Y/30Y gilt — no free DAILY source found"
# AND THAT WAS WRONG. It was a claim about the REQUESTS that had been tried, not about the
# world — the SAME error this module's own docstring records from 2026-08-28, when the
# Bund, EGB spreads and EU storage were all declared unreachable and all three turned out
# to be keyless [[finding_unfetched_is_not_unavailable]].
# What actually blocked it: the CSV lives at `_iadb-fromshowcolumns.asp` (note the `_iadb-`
# prefix). The bare `fromshowcolumns.asp` path 302s, and the `/database/` path without the
# prefix returns a 200 carrying the HTML landing page — a 200 with the wrong body, which
# reads as "no data" unless you look at what came back.
BOE = "https://www.bankofengland.co.uk/boeapps/database/_iadb-fromshowcolumns.asp"
# ⛔ TENORS ARE NAMED EXACTLY. IADB publishes 5/10/20-year NOMINAL PAR YIELDS and there is
# NO 30-YEAR series (probed IUDLN30 / IUD30NY / IUDL30Y / IUDVNPY / IUDXNPY / IUDANPY /
# IUDWNPY / IUDZNPY — all absent). HANS-T-13 is a 30Y threshold and therefore STAYS MANUAL.
# The 20Y is carried as a NAMED PROXY and must never be printed where the 30Y belongs:
# substituting a nearby series for the one a threshold names is exactly the VX-HANS-5.01
# defect [[finding_instrument_measures_a_superset_of_the_thesis_subject]].
# ⛔ THE 10Y IS A CROSS-CHECK ON VX-HANS-3.06, NOT ITS VALUE. The row's bands were
# calibrated on the TE BENCHMARK basis; IADB publishes a NOMINAL PAR YIELD. On 2026-09-19
# BoE read 5.2421 (GREEN vs the Yellow 5.25) while TE read 5.29 (YELLOW) — THE TWO BASES
# STRADDLE THAT LINE, so swapping the row's source would have banked a friendlier state off
# a basis change. The ORANGE trip (>5.50) is ~26bp away, far outside the ~5bp basis gap, so
# breach detection here is sound; the WATCH tier is not, and is left to the row.
BOE_SERIES = (("UK 10Y gilt (par)", "IUDMNPY", "cross-check on VX-HANS-3.06 — NOT a T-06 trigger", (5.50, None)),
              ("UK 20Y gilt (par)", "IUDLNPY", "proxy only — NOT T-13", (None, None)),
              ("BoE Bank Rate",     "IUDBEDR", "VX-HANS-4.02", (None, None)))


def boe(series, days=14):
    """Latest (date, value) for a BoE IADB series, or None. Never raises."""
    from datetime import date, timedelta
    t = date.today()
    f = t - timedelta(days=days)
    m = ("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec").split()
    fmt = lambda d: f"{d.day:02d}/{m[d.month-1]}/{d.year}"
    url = (f"{BOE}?csv.x=yes&Datefrom={fmt(f)}&Dateto={fmt(t)}&SeriesCodes={series}"
           f"&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            txt = r.read().decode("utf-8", "replace")
    except Exception:
        return None
    # ⛔ A 200 IS NOT A ROW. The landing page returns 200 with 40 KB of HTML; an unknown
    # series code returns 200 with "Object Moved". Both must read as FAILURE, not as zero.
    if "<" in txt[:200] or "DATE" not in txt.upper():
        return None
    lines = [l for l in txt.strip().split("\n") if l.strip()]
    # 🔴 THE HEADER NAMES THE SERIES AND MUST BE CHECKED AGAINST WHAT WE ASKED FOR.
    # Flagged by CATO 2026-09-19: the parser accepted a IUDLNPY (20y) body in answer to an
    # IUDMNPY (10y) request and returned it as the 10y. That is the VX-HANS-5.01 referent
    # defect arriving over the wire — a real number, correctly parsed, for the wrong thing.
    hdr = [h.strip().upper() for h in lines[0].split(",")]
    if series.upper() not in hdr:
        return None
    col = hdr.index(series.upper())
    import math
    from datetime import datetime
    # 🔴 NEWEST BY DATE, NOT LAST IN FILE. Taking reversed(lines) returned whichever row
    # happened to be last: with rows out of order a STALE observation won (CATO 2026-09-19 —
    # a shuffled body returned 15 Sep over 16 Sep). Row order is the server's business; the
    # date is the fact [[finding_plausible_stale_value_evades_review]].
    best = None
    for line in lines[1:]:
        cells = [c.strip() for c in line.split(",")]
        if len(cells) <= col:
            continue
        v = _finite(cells[col])
        if v is None:
            continue
        d = _obs_date(cells[0])       # rejects unparseable, FUTURE and ancient dates
        if d is None:
            continue
        if best is None or d > best[0]:
            best = (d, cells[0], v)
    if best is None:
        return None
    from datetime import date as _date
    if (_date.today() - best[0]).days > MAX_OBS_AGE_DAYS:
        return None                   # a stale feed is a FAILURE, not a quiet old number
    return best[1], best[2]


def _agsi_key():
    key = os.environ.get("AGSI_API_KEY", "")
    if not key:
        # DUPLICATE PATH-WALK: the SAME .env is resolved with the SAME parents[3] depth in
        # pmi_ism_lead_test.py. They agree today and would diverge on a REFACTOR (one script moving a
        # level), NOT at the moment of failure — graded LOW severity on the 2026-09-19
        # divergence sweep for exactly that reason, and left in place rather than coupled
        # through a shared module for one path. If you move either script, fix BOTH.
        env = Path(__file__).resolve().parents[3] / "FORGE/tools/market-data/.env"
        if env.exists():
            for line in env.read_text().splitlines():
                if line.startswith("AGSI_API_KEY="):
                    key = line.split("=", 1)[1].strip()
    return key


# ---------------------------------------------------------------------------
# SHARED VALUE / DATE VALIDATION. 🔴 WRITTEN 2026-09-19 AFTER A SECOND CATO PASS SHOWED I
# HAD FIXED THE PAYLOAD I TESTED RATHER THAN THE PROPERTY: I rejected NaN in the BoE parser
# and left the AGSI path accepting it, so `full=NaN` flowed straight into the gap and
# printed a colour. A validator belongs in ONE place that every reader calls, or the next
# reader is the one that skips it [[finding_guard_correctness_and_wiring_are_independent]].
MAX_OBS_AGE_DAYS = 10          # older than this is not a "current" observation


def _finite(x, lo=None, hi=None):
    """float(x) if finite and in range, else None. NaN/inf parse fine and must not pass."""
    import math
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    if math.isnan(v) or math.isinf(v):
        return None
    if lo is not None and v < lo:
        return None
    if hi is not None and v > hi:
        return None
    return v


def _obs_date(text, fmts=("%Y-%m-%d", "%d %b %Y")):
    """Parsed date if it is real, NOT in the future, and not absurdly old — else None.

    A future observation is always wrong and is the shape a feed takes when it echoes a
    request parameter back. An ancient one is a frozen feed. Both previously passed.
    """
    from datetime import date, datetime, timedelta
    for f in fmts:
        try:
            d = datetime.strptime(str(text).strip(), f).date()
        except (ValueError, TypeError):
            continue
        if d > date.today():
            return None
        if d < date.today() - timedelta(days=365 * 2):
            return None
        return d
    return None


def agsi_eu():
    """EU aggregate storage fill %. Needs a FREE key; returns None without one."""
    # ⚠️ `country=EU` returns total=0 — there is NO 'EU' country code. The EU
    # aggregate is `type=EU` (equivalently /api/data/eu). Found 2026-08-28 by
    # testing rather than assuming; the wrong form fails SILENTLY with an empty
    # data array and a 200, which reads as "no data today" rather than "wrong query".
    # Behaviour unchanged by the 2026-12-10 refactor: no geography check, no age limit.
    return _agsi_fill("type=EU")


def agsi_de():
    """GERMANY storage fill % — the HNS-15 input (added 2026-12-10 on CATO's review).

    Same reader, same key, same validation as the EU aggregate. NO German 5-yr norm is
    computed, on purpose: the EU norm must never be applied to a German fill, and the
    forecast that consumes this needs only the level. The record must NAME Germany
    (code DE); a record for any other geography is refused, never relabelled. An
    observation older than MAX_OBS_AGE_DAYS is a failure, not a quiet old number.
    """
    return _agsi_fill("country=DE", expect_code="DE", max_age=MAX_OBS_AGE_DAYS)


def _agsi_fill(query, expect_code=None, max_age=None):
    """Shared AGSI+ reader: ((gasDayStart, fill, trend), None) or (None, why)."""
    # ONE key path for the whole module. This block used to be duplicated here and in
    # _agsi_key(), which is two resolution orders that can silently diverge — caught
    # 2026-09-19 when an injection test poisoned the env var and only ONE of the two
    # callers saw it. [[finding_guard_correctness_and_wiring_are_independent]]
    key = _agsi_key()
    if not key:
        return None, "no AGSI_API_KEY — free signup at agsi.gie.eu/account"
    try:
        req = urllib.request.Request(f"https://agsi.gie.eu/api?{query}&size=1",
                                     headers={"x-key": key, "User-Agent": UA})
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            d = json.load(r)
        recs = d.get("data") or []
        if not recs:
            # 🔴 THREE causes produce this identical 200 + empty array, and one of them is
            # a DEAD KEY. Verified by negative control 2026-09-19 (PROME probe, reproduced
            # here): real key -> 1 rec · WRONG key -> 0 rec · NO header -> 0 rec. A rejected
            # key is shape-identical to an unpublished gas day, so silent expiry produces
            # EXACTLY the message that means "come back tomorrow" — and a desk would defer
            # its checkpoint, correctly by the letter, forever.
            return None, f"AGSI returned an EMPTY data array — {_agsi_why_empty(key)}"
        rec = recs[0]
        if expect_code is not None and str(rec.get("code", "")).upper() != expect_code:
            return None, (f"AGSI returned a record for {rec.get('code')!r}/{rec.get('name')!r}, "
                          f"not {expect_code} — refusing to relabel another geography's fill")
        # 🔴 VALIDATE BEFORE TRUSTING. `full=NaN` used to parse and publish as a level, and
        # a 1999 gas day used to pass — either would have produced a coloured gap from
        # invalid data, which is worse than no gap because it looks answered.
        _v = _finite(rec.get("full"), lo=0.0, hi=100.0)
        _d = _obs_date(rec.get("gasDayStart"))
        if rec.get("full") not in (None, "", "-") and _v is None:
            return None, (f"AGSI returned an UNUSABLE fill {rec.get('full')!r} "
                          f"(NaN/inf/out of 0-100) — refusing to publish it as a level")
        if _v is not None and _d is None:
            return None, (f"AGSI gas day {rec.get('gasDayStart')!r} is unparseable, in the "
                          f"FUTURE, or absurdly old — a level with no usable date is blind")
        if rec.get("full") in (None, "", "-"):
            # ⚠️ OPEN QUESTION (PROME 2026-09-19, NOT established): the newest gas day on
            # Saturday 09-19 was 09-17 = D+2, not the D+1 this comment has always claimed.
            # A weekend publication schedule explains it equally well and ONE Saturday
            # observation cannot separate the two. CHECK ON A WEEKDAY. If still D+2 then,
            # this comment is wrong and anything keyed to D+1 freshness is a day optimistic.
            # ➜ WEEKDAY OBSERVATION 2026-12-10 (Thu, 09:24 and ~11:30 ET): newest gas day 12-08
            #   = D+2 on a weekday, for both type=EU and country=DE. One weekday, not a schedule.
            return None, f"AGSI gas day {rec.get('gasDayStart')} has no 'full' value yet (lag D+1, possibly D+2 — unresolved)"
        if max_age is not None:
            from datetime import date as _date
            _n = (_date.today() - _d).days
            if _n > max_age:
                return None, (f"AGSI {expect_code or query} gas day {_d} is {_n}d old (> {max_age}) "
                              f"— a stale level is a FAILURE, not a quiet old number")
        return (rec.get("gasDayStart"), _v, rec.get("trend")), None
    except Exception as e:
        return None, f"AGSI pull failed: {str(e)[:60]}"


# ⚑ EMPTY-KEY DISCRIMINATOR — re-check by 2026-12-19.
# GIE quirk, established by negative control on 2026-09-19 and reproduced independently:
# an x-key header PRESENT but set to the EMPTY STRING returns DATA, while a WRONG key and
# an ABSENT header both return an empty array. That asymmetry is the only signal available
# that separates "my key was rejected" from "this gas day is not published yet".
#
# ⚠️ IT IS VENDOR-QUIRK-DEPENDENT AND THAT IS STATED HERE ON PURPOSE. If GIE tightens the
# empty-key path this probe returns empty always, and we report NO_DATA for a dead key —
# i.e. it reverts to the status quo ante. FAILS IN THE SAFE DIRECTION (no worse than having
# no probe), never toward a false "your key is fine".
#
# 🔴 METHOD NOTE, because it nearly cost the finding: the FIRST attempt to reproduce this
# used `curl -H "x-key: "`, which makes curl DROP THE HEADER ENTIRELY (0 on the wire) — so
# it silently tested the ABSENT case and "disproved" a control that is real. The correct
# curl form is `-H "x-key;"`; urllib with "" sends it faithfully. An empty result is a
# claim about YOUR REQUEST until the client is varied.
# [[finding_negative_reachability_is_a_claim_about_your_request]]
def _agsi_why_empty(key):
    """On an empty 200 from a real key: was the KEY rejected, or is there no data?

    Returns a human cause string. Never raises — this runs on an error path.
    """
    try:
        req = urllib.request.Request("https://agsi.gie.eu/api?type=EU&size=1",
                                     headers={"x-key": "", "User-Agent": UA})
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            probe_recs = (json.load(r).get("data") or [])
    except Exception as e:
        return (f"cause UNDETERMINED (discriminator probe failed: {str(e)[:40]}). "
                "Treat as BLIND, not as 'no data yet'")
    if probe_recs:
        return ("🔴 KEY REJECTED — the empty-key probe DID return data, so the gas day HAS "
                "published and the credential is the problem. Rotate it at agsi.gie.eu/account. "
                "⛔ This is NOT 'come back tomorrow'")
    return ("gas day genuinely unpublished, OR the query form is wrong (type=EU, not country=EU). "
            "Key validity NOT implicated: the empty-key probe also returned nothing. "
            "⚠️ If GIE has tightened the empty-key path this probe can no longer discriminate "
            "(re-check due 2026-12-19) — in that case a dead key also lands here")


def agsi_norm(gas_day, years=5):
    """5-yr seasonal norm for THIS gas day, computed from AGSI's OWN history.

    🔴 THIS EXISTS BECAUSE THE PREVIOUS NORM WAS A HARDCODED 82.0 FROM GEF, FROZEN ON
    2026-08-28 AND APPLIED TO EVERY LATER DATE. Two independent defects in one constant:
      (a) CROSS-SOURCE — an AGSI fill minus a GEF norm is a gap neither source vouches for;
      (b) FROZEN SEASONAL — the true norm RISES through the injection season (85.05% on
          09-17 vs the carried 82.0), so a frozen constant makes the gap read BETTER as
          the season advances. That is a FAIL-OPEN drift: the alarm quietly relaxes with
          time, which is the direction a storage alarm must never fail in.
    Measured 2026-09-19: frozen 82.0 gave -12.9pp; AGSI-native gives -15.99pp. The band
    is -15. The stale constant had the fire on the wrong side of its own threshold.

    Returns (norm_mean, norm_median, n_years, [(year, full)]) or (None, None, 0, reason).
    ⛔ FAIL-CLOSED: on fewer than `years-1` usable years it returns None and the CALLER
    MUST PRINT NO GAP. It must never fall back to a constant — falling back is exactly
    the trade (loud-and-safe -> silent-and-certifying) this function was written to end.
    """
    key = _agsi_key()
    if not key:
        return None, None, 0, "no AGSI_API_KEY"
    try:
        y0, md = int(gas_day[:4]), gas_day[5:10]
    except (ValueError, TypeError, IndexError):
        return None, None, 0, f"unparseable gas day {gas_day!r}"
    got = []
    for y in range(y0 - years, y0):
        try:
            req = urllib.request.Request(
                f"https://agsi.gie.eu/api?type=EU&date={y}-{md}",
                headers={"x-key": key, "User-Agent": UA})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                recs = (json.load(r).get("data") or [])
            if recs:
                # 🔴 THE RESPONSE MUST ANSWER THE QUESTION THAT WAS ASKED.
                # Until 2026-09-19 this took recs[0]["full"] on trust. Feed the SAME row
                # back for all five year-requests and it built a "5-year norm, n=5" out of
                # ONE observation — a fabricated baseline that then decides whether an open
                # fire can close. Validating the value and the date IN ISOLATION was never
                # enough: the missing check was CORRESPONDENCE to the request.
                _hd = str(recs[0].get("gasDayStart") or "")
                if not _hd.startswith(f"{y}-{md}"):
                    continue                  # wrong/missing date => this year is UNANSWERED
                _hv = _finite(recs[0].get("full"), lo=0.0, hi=100.0)
                if _hv is not None:
                    got.append((y, _hv))      # an invalid year is DROPPED, and the quorum
                                              # then refuses the whole norm — never averaged
        except Exception:
            continue          # one missing year is survivable; the quorum test below is not
    # 🔴 WAS `len(got) < years - 1`, i.e. FOUR years silently satisfied a "5-yr norm".
    # Flagged by CATO 2026-09-19 and confirmed: the label said 5 and the quorum said 4, so a
    # missing year changed the BASIS of a published figure with nothing to show for it —
    # and this norm decides whether an open fire can close. A norm is now computed from the
    # FULL window or not at all; a short window returns None and the caller prints no gap.
    # If a 4-year fallback is ever wanted it must be LABELLED 4-year at every surface, which
    # is a different metric, not a lenient version of this one.
    if len(got) < years:
        why = (" — ZERO years returned, which on this API is the DEAD-KEY shape, not flaky history"
               if not got else
               f" — a {years}-year norm is computed from {years} years or not at all; "
               f"a short window would silently change the BASIS of the published gap")
        return None, None, len(got), f"only {len(got)}/{years} historical years reachable{why}"
    vals = sorted(v for _, v in got)
    n = len(vals)
    mean = sum(vals) / n
    median = vals[n // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / 2
    return mean, median, n, got


def _fred_latest(series, periods=5):
    """[(date, value)] newest-first for a FRED series, via the fleet's fetch.py (its key,
    cache and retries — reused, not re-implemented). [] on ANY failure or ANY unusable row:
    one bad row is a reason to show nothing, never a reason to show the next row."""
    import subprocess
    try:
        out = subprocess.run([sys.executable, str(FETCH_PY), "fred", series, "--json",
                              "--periods", str(periods)],
                             capture_output=True, text=True, timeout=90)
        d = json.loads(out.stdout)
        rows = []
        for o in d.get("observations", []):
            if "error" in o:
                return []
            v, dt = _finite(o.get("value"), lo=0.0, hi=25.0), _obs_date(o.get("date"))
            if v is None or dt is None:
                return []
            rows.append((dt, v))
        return sorted(rows, reverse=True)
    except Exception:
        return []


def policy_gap():
    """Fed target-range MIDPOINT minus the ECB deposit rate, both legs DATED.

    ((fed_date, lower, upper, mid, ecb_date, dfr, gap_bp), None) or (None, why).
    Added 2026-12-10 on CATO's review. Refuses — never computes — when the two Fed bounds
    are on different dates, the range is inverted or zero-width, or either leg is older
    than MAX_OBS_AGE_DAYS. FRED dates are EFFECTIVE dates: a decision announced on day D
    usually appears from D+1, and FRED posts with a lag, so this is NOT an announcement
    feed — the caller says so beside the number. Context only: no HANS threshold grades it.
    """
    from datetime import date as _date
    lo, hi = _fred_latest("DFEDTARL"), _fred_latest("DFEDTARU")
    if not lo or not hi:
        return None, "FRED target-range pull failed or returned an unusable row (DFEDTARL/DFEDTARU via fetch.py)"
    (dl, vl), (du, vu) = lo[0], hi[0]
    if dl != du:
        return None, f"target-range bounds observed on DIFFERENT dates ({dl} vs {du}) — no midpoint from mismatched days"
    if not vu > vl:
        return None, f"target range inverted or zero-width ({vl}/{vu}) — refusing a midpoint"
    if (_date.today() - dl).days > MAX_OBS_AGE_DAYS:
        return None, f"FRED target range last observed {dl} — stale; not presented as current policy"
    # SAME-DAY LEGS: the ECB leg is taken on the Fed observation's own date. Found on the first
    # live run 2026-12-10: FRED's newest row was 12-09 and the ECB's 12-10, so a "latest vs
    # latest" gap mixed two days [[finding_two_legs_with_independent_vintage_clocks_mix_dates_invisibly]].
    e = ecb(ECB_DFR, 10)
    if not e:
        return None, "ECB deposit rate pull failed (ECB Data Portal FM DFR)"
    same = [(d_, v_) for d_, v_ in e if _obs_date(d_) == dl]
    if not same:
        return None, f"no ECB deposit observation dated {dl} (the Fed leg's date) — legs not computed across days"
    ed, ev = same[0]
    ev, edd = _finite(ev, lo=-2.0, hi=25.0), _obs_date(ed)
    if ev is None or edd is None:
        return None, f"ECB deposit observation unusable ({ed!r})"
    mid = (vl + vu) / 2
    return (dl, vl, vu, mid, edd, ev, round((mid - ev) * 100, 1)), None


def main():
    """Prints the report AND returns structured status so a caller can act on it.

    Returns {"observations": [...], "failures": [str], "breached": [threshold_id]}
    ⚠️ ADDED 2026-08-28 on review: this function previously ONLY printed. boot.py
    therefore could not see ECB/AGSI failures or breaches, so a run with working
    Yahoo and FAILED European primaries would exit 0 CLEAN while the screen said
    PULL FAILED — exit semantics advertising a wider perimeter than they checked.
    [[finding_instrument_reports_clean_against_the_wrong_reference]]
    """
    obs, failures, breached = [], [], []
    print("\n  EUROPEAN PRIMARY PULL — ECB Data Portal (keyless) + GIE AGSI+")

    aaa = ecb(AAA10Y, 2)
    if aaa:
        d, v = aaa[0]
        prev = f"  (prev {aaa[1][1]:.3f} on {aaa[1][0]})" if len(aaa) > 1 else ""
        em = "🔴" if v > 4.50 else "🟠" if v > 3.75 else "🟡" if v > 3.00 else "🟢"
        print(f"  {em} Euro-area AAA 10Y   {v:6.3f}%  [{d}]{prev}   HANS-T-05 bands 3.00/3.75/4.50")
        print(f"     ⚠️  AAA CURVE, not Germany specifically — a proxy. Referent stated on purpose.")
        obs.append(("HANS-T-05", v, d))
        if v > 3.00:
            breached.append("HANS-T-05")
    else:
        print("  ⚠️  Euro-area AAA 10Y — PULL FAILED (reported, not skipped)")
        failures.append("ECB euro-area AAA 10Y")

    de = ecb(CTRY["DE"])
    print("\n  Per-country 10Y (MONTHLY convergence series) + spreads vs DE:")
    if de:
        dd, dv = de[0]
        print(f"     DE {dv:6.3f}%  [{dd}]")
        for c in ("IT", "FR", "ES"):
            r = ecb(CTRY[c])
            if not r:
                print(f"     {c} — PULL FAILED")
                failures.append(f"ECB {c} 10Y")
                continue
            cd, cv = r[0]
            sp = spread_bp(cv, dv)   # L546: rounded BEFORE the >200 / >100 legs compare
            note = ""
            # COMPOUND rows: T-09/T-10 need BOTH the spread leg AND the level leg.
            # A single leg is NOT a breach — recording that correctly matters, because
            # reporting one leg as a fire is how a compound gate gets simplified away.
            if c == "IT":
                note = "  T-09 spread>200 AND BTP>5.50"
                if sp > 200 and cv > 5.50: breached.append("HANS-T-09")
            if c == "FR":
                note = "  T-10 spread>100 AND OAT>4.50"
                if sp > 100 and cv > 4.50: breached.append("HANS-T-10")
            obs.append((f"{c}-10Y", cv, cd))
            print(f"     {c} {cv:6.3f}%  [{cd}]   spread {sp:6.1f}bp{note}")
        print("     ⚠️  MONTHLY. Lags a daily print by weeks — cross-check, not a live level.")
    else:
        print("     ⚠️  DE base leg PULL FAILED — spreads not computed (never computed off a stale base)")
        failures.append("ECB DE 10Y (base leg — spreads not computed)")

    st, err = agsi_eu()
    print("\n  EU gas storage (GIE AGSI+):")
    if st:
        try:
            tr = f" trend {float(st[2]):+.2f}pp/d"
        except (TypeError, ValueError):
            tr = ""   # AGSI returns trend as a STRING and sometimes empty — coerce, never assume
        print(f"     {st[1]:.2f}% full  [gas day {st[0]}]{tr}   ✅ PRIMARY (GIE AGSI+)")

        mean, median, nyr, meta = agsi_norm(st[0])
        if mean is None:
            # ⛔ FAIL-CLOSED: no norm => NO GAP PRINTED. Never fall back to a constant.
            print(f"     ⛔ 5-YR NORM NOT COMPUTED ({meta}) — NO GAP REPORTED THIS RUN.")
            print(f"        The gap is HANS-T-08's whole metric, so a missing norm is a BLIND row,")
            print(f"        not a quiet one. The fire's state is UNCHANGED — a blind day can never")
            print(f"        close it (registry exit clause, 2026-09-19).")
            failures.append("AGSI 5-yr norm (gap not computed — fail-closed)")
        else:
            gap = st[1] - mean
            em = "🔴" if gap <= -25 else "🟠" if gap <= -15 else "🟢"
            print(f"  {em} GAP TO 5-YR NORM {gap:+.2f}pp  (vs {mean:.2f}% norm)   HANS-T-08 bands -15 orange / -25 red")
            print(f"     ✅ SINGLE-SOURCE: fill AND norm both GIE AGSI+, same gas day {st[0][5:]} "
                  f"across {nyr} prior years {[y for y, _ in meta]}.")
            spread = abs(mean - median)
            if spread > 2.0:
                print(f"     ⚠️ norm mean {mean:.2f} vs median {median:.2f} differ by {spread:.2f}pp "
                      f"— the 5-yr window is SKEWED; gap on the median basis is {st[1]-median:+.2f}pp.")
            obs.append(("HANS-T-08", gap, st[0]))
            if gap <= -15:
                breached.append("HANS-T-08")
    else:
        print(f"     🔑 {err}")
        failures.append(f"AGSI+ EU storage ({err[:40]})")

    sd, derr = agsi_de()
    if sd:
        try:
            dtr = f" trend {float(sd[2]):+.2f}pp/d"
        except (TypeError, ValueError):
            dtr = ""
        print(f"     Germany {sd[1]:.2f}% full  [gas day {sd[0]}]{dtr}   ✅ PRIMARY (AGSI+ country=DE) — HNS-15 input")
        print(f"     ⚠️  NO German norm or gap: the EU norm is never applied to a German fill.")
        obs.append(("AGSI:DE", sd[1], sd[0]))
    else:
        print(f"     ⚠️  Germany storage — {derr}")
        failures.append(f"AGSI+ Germany storage ({derr[:40]})")

    print("\n  UK — Bank of England IADB (DAILY, keyless):")
    for label, code, tag, bands in BOE_SERIES:
        got = boe(code)
        if not got:
            print(f"     ⚠️  {label} [{code}] — PULL FAILED (reported, not skipped)")
            failures.append(f"BoE {label} [{code}]")
            continue
        d, v = got
        # ⛔ CROSS-CHECK ONLY — THIS FEED DOES NOT TRIGGER HANS-T-06.
        # I first wired the breach here, arguing the ORANGE line was ~26bp away, far outside
        # the ~5bp basis gap. CATO's objection 2026-09-19 is correct and I accept it:
        # BEING COMFORTABLY BELOW A THRESHOLD TODAY DOES NOT VALIDATE THE SUBSTITUTION NEAR
        # A FUTURE CROSSING — and a crossing is the only moment the wiring matters. The
        # basis gap is unreconciled (owed #5: 5.2421 [09-16] par vs TE 5.29 [09-18]
        # benchmark differ in date AND basis at once), so a par yield must not fire a
        # threshold calibrated on a benchmark yield. It is reported, and it is watched.
        em = ""
        if bands[0] is not None:
            em = ("  ⚠️ ABOVE the T-06 orange line ON THIS BASIS — NOT a fire; "
                  "reconcile the basis (owed #5) and grade on the row's own source"
                  if v > bands[0] else "  🟢 below the T-06 orange line on this basis")
            if v > bands[0]:
                failures.append(f"UK 10Y par {v:.4f} > T-06 orange on the CROSS-CHECK basis "
                                f"— unreconciled, needs a human read")
        # ⚠️ AGE IS PRINTED BESIDE THE LEVEL, ALWAYS. IADB is a LAGGED primary — on Sat
        # 2026-09-19 the newest gilt observation was Wed 09-16 while the Bank Rate series
        # had 09-17, so the lag differs BY SERIES. A lagged number printed without its age
        # reads as today's level, which is how a trip-wire quietly stops being one
        # [[finding_plausible_stale_value_evades_review]].
        age = ""
        try:
            from datetime import date, datetime
            obs_d = datetime.strptime(d.strip(), "%d %b %Y").date()
            n = (date.today() - obs_d).days
            age = f"  ({n}d old)" + ("  ⚠️ NOT a same-day level" if n >= 3 else "")
        except Exception:
            pass
        print(f"     {label:20s} {v:7.4f}%  [{d}]{age}   {tag}{em}")
        obs.append((f"BOE:{code}", v, d))
    print("     ⚠️  NOMINAL PAR YIELDS — a different basis from a benchmark/spot quote;")
    print("        expect a few bp against TradingEconomics. Name the basis, never average.")

    print("\n  POLICY GAP — Fed target range (FRED via fetch.py) vs ECB deposit rate (ECB Data Portal):")
    pg, perr = policy_gap()
    if pg:
        from datetime import date as _date
        dl, vl, vu, mid, ed, ev, gap = pg
        print(f"     Fed target range {vl:.2f}-{vu:.2f}%  mid {mid:.3f}  [FRED obs {dl}, {(_date.today() - dl).days}d old]")
        print(f"     ECB deposit rate {ev:.2f}%              [ECB obs {ed}, {(_date.today() - ed).days}d old]")
        print(f"     Fed-ECB gap {gap:+.1f}bp AS OF {dl}   VX-HANS-4.03 (context — no HANS threshold grades it)")
        print("     ⚠️  EFFECTIVE dates, not announcements: an FOMC or ECB decision shows here from the day it")
        print("        takes effect, after FRED/ECB post it. HENRY reads the Fed; HANS-T-04 grades the ECB release.")
        obs.append(("FED_ECB_GAP_BP", gap, str(dl)))
    else:
        print(f"     ⚠️  POLICY GAP NOT COMPUTED — {perr}")
        failures.append(f"Policy gap ({perr[:50]})")

    print("\n  🔴 STILL MANUAL — named so this file cannot imply coverage:")
    print("     UK 30Y gilt (HANS-T-13) — IADB publishes 5/10/20y par yields and NO 30y.")
    print("     The 20y above is a PROXY and is NOT the 30y: do not read it into T-13.\n")
    return {"observations": obs, "failures": failures, "breached": breached}


if __name__ == "__main__":
    _r = main()
    sys.exit(1 if _r["failures"] else 0)
