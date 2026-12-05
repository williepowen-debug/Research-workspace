#!/usr/bin/env python3
"""
Market Data Fetch — Layer 1 (v2.1)
Pull live prices (yfinance) and economic data (FRED).

Changes from v2:
 - Tiered cache TTL (volatility-aware)
 - Delta threshold filtering (only emit on significant change)
 - Audit logging for debugging
 - Security fix: FRED_API_KEY required (no fallback)
 - 2026-08-13 history integrity (SIG-W-20260813-002): null/missing bars are
   named per-ticker (null_bars/missing_sessions/complete), CLI exits 3 on an
   incomplete series; start/end + period_change_pct sign inversion fixed

Usage:
 python3 fetch.py price KRE APO WAL              # specific tickers
 python3 fetch.py price KRE APO --json           # JSON output for agents
 python3 fetch.py price KRE --history 30         # 30-day price history
 python3 fetch.py price KRE --delta 0.5          # only if change > 0.5%
 python3 fetch.py fred ICSA                      # single FRED series
 python3 fetch.py fred ICSA --periods 10         # with history
 python3 fetch.py all                            # everything Tier 1+2
 python3 fetch.py all --json                     # full snapshot as JSON
 python3 fetch.py prices                         # all tracked tickers
 python3 fetch.py econ                           # all tracked FRED series
 python3 fetch.py econ --json                    # econ data as JSON
 python3 fetch.py snapshot                       # compact one-liner per ticker
"""

# Venv self-heal (2026-07-30, TERRY flag): root CLAUDE.md documents bare
# `python3` invocation, but yfinance lives in .venv — and fetch.py imports it
# LAZILY inside price_fetch/price_history, so caller-side import guards never
# fire. Re-exec under the venv interpreter when available; exit 2 with the fix
# printed when it is not. Never a raw traceback a caller could mistake for data.
import os as _os, sys as _sys, pathlib as _pl
_VENV_PY = _pl.Path(__file__).resolve().parents[3] / ".venv" / "bin" / "python3"
if _os.environ.get("MKTDATA_REEXEC") != "1" and _VENV_PY.exists() \
        and _pl.Path(_sys.prefix).resolve() != _VENV_PY.parents[1].resolve():
    # NB: compare sys.prefix to the venv ROOT — .venv/bin/python3 is a SYMLINK
    # to the base interpreter, so resolved-executable comparison always matches
    # and silently skips the re-exec (caught live on first test, 2026-07-30).
    _os.environ["MKTDATA_REEXEC"] = "1"
    _os.execv(str(_VENV_PY), [str(_VENV_PY)] + _sys.argv)
elif not _VENV_PY.exists():
    try:
        import yfinance  # noqa: F401 — probe only
    except ImportError:
        _sys.stderr.write(
            "FATAL: yfinance unavailable and no venv found at %s\n"
            "Fix: python3 -m venv .venv && .venv/bin/pip install yfinance pandas\n" % _VENV_PY)
        _sys.exit(2)

import json
import math
import os
import sys
import time
import re
import urllib.request
import urllib.parse
import urllib.error
from pathlib import Path
from datetime import datetime, date, timedelta
from decimal import Decimal

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

def _load_dotenv():
    """Populate os.environ from a gitignored .env next to this file. Secrets
    (e.g. EIA_API_KEY) live there and are never committed. Existing NON-EMPTY
    env wins; an empty-string env var must not shadow the file (2026-08-13:
    an exported `FRED_API_KEY=` made the tool warn key-missing while the .env
    held a valid key — empty means unset here)."""
    envp = Path(__file__).parent / ".env"
    if envp.exists():
        for line in envp.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                k, v = k.strip(), v.strip()
                if not os.environ.get(k):
                    os.environ[k] = v


_load_dotenv()

FRED_API_KEY = os.environ.get("FRED_API_KEY", "")
if not FRED_API_KEY:
    print("WARN fetch.py: FRED_API_KEY not set (export it or add to FORGE/tools/market-data/.env) — FRED calls will fail",
          file=sys.stderr)

FRED_BASE = "https://api.stlouisfed.org/fred/series/observations"

# EIA v2 API (weekly petroleum stocks, etc.). Key from gitignored .env / env var.
EIA_API_KEY = os.environ.get("EIA_API_KEY", "")
EIA_BASE = "https://api.eia.gov/v2"

# FORGE_CACHE_DIR override (L409, 2026-09-23): lets a test or an A/B run point the cache at
# a fresh directory so neither run is served by the other's cache. Default unchanged.
CACHE_DIR = Path(os.environ.get("FORGE_CACHE_DIR") or (Path(__file__).parent / ".cache"))
CACHE_TTL_VOLATILE = 30      # 30s for VIX, crypto
CACHE_TTL_STANDARD = 120     # 2min for oil, yields
CACHE_TTL_ECON = 300         # 5min for economic data
CACHE_TTL_HISTORICAL = 3600  # 1hr for historical

MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds, doubles each retry

AUDIT_LOG = Path(__file__).parent / "logs" / "market_data.log"

# --- Tier 1: Decision Drivers ---
TIER1_PRICES = {
    "BZ=F": "Brent Crude",
    "CL=F": "WTI Crude",
    "JPY=X": "USD/JPY",
}

TIER1_FRED = {
    "BAMLH0A0HYM2": "HY OAS",
    "BAMLC0A4CBBB": "BBB OAS",
    "ICSA": "Initial Claims",
    "CCSA": "Continuing Claims",
    "GASREGW": "Gas Price (wkly avg)",
    "DGS2": "2Y Treasury Yield",
    "DGS10": "10Y Treasury Yield",
    "T10Y2Y": "2s10s Spread",
    "T10YIE": "10Y Breakeven Inflation",
    "DCOILBRENTEU": "Brent (FRED, daily)",
}

# --- Tier 2: Position Monitoring ---
TIER2_PRICES = {
    "KRE": "Regional Banks ETF",
    "APO": "Apollo Global",
    "ARES": "Ares Management",
    "OZK": "Bank OZK",
    "WAL": "Western Alliance",
    "FXY": "Yen ETF",
    "TLT": "20Y+ Treasury ETF",
    "HYG": "HY Bond ETF",
    "IWM": "Russell 2000 ETF",
    "^VIX": "VIX",
    "^TNX": "10Y Treasury Yield",
    "SOFI": "SoFi Technologies",
}

ALL_PRICES = {**TIER1_PRICES, **TIER2_PRICES}
ALL_FRED = {**TIER1_FRED}

# Volatility tiers for cache TTL
VOLATILE_TICKERS = {"^VIX", "BTC-USD", "ETH-USD"}
STANDARD_TICKERS = {"BZ=F", "CL=F", "JPY=X", "^TNX"}


# ---------------------------------------------------------------------------
# Audit Logging
# ---------------------------------------------------------------------------

def _audit_log(action, details, latency_ms=None):
    """Append audit entry for debugging data freshness issues."""
    try:
        AUDIT_LOG.parent.mkdir(exist_ok=True)
        ts = datetime.now().isoformat()
        latency_str = f" latency={latency_ms:.0f}ms" if latency_ms else ""
        entry = f"{ts} {action}{latency_str} {json.dumps(details)}\n"
        with open(AUDIT_LOG, "a") as f:
            f.write(entry)
    except Exception:
        pass  # Audit logging is non-fatal


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _parse_flags(args):
    """Extract --json, --history N, --periods N, --delta PCT from args."""
    flags = {"json": False, "history": 0, "periods": 5, "delta": 0.0, "first_published": False, "equity": False}
    clean = []
    skip_next = False
    for i, a in enumerate(args):
        if skip_next:
            skip_next = False
            continue
        if a == "--json":
            flags["json"] = True
        elif a == "--first-published":
            flags["first_published"] = True
        elif a == "--equity":
            flags["equity"] = True
        elif a == "--history" and i + 1 < len(args):
            flags["history"] = int(args[i + 1])
            skip_next = True
        elif a == "--periods" and i + 1 < len(args):
            flags["periods"] = int(args[i + 1])
            skip_next = True
        elif a == "--delta" and i + 1 < len(args):
            flags["delta"] = float(args[i + 1])
            skip_next = True
        else:
            clean.append(a)
    return clean, flags


def _retry_request(url, headers=None, timeout=15):
    """Make HTTP request with retry logic."""
    headers = headers or {"Accept": "application/json"}
    last_err = None
    for attempt in range(MAX_RETRIES):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read())
        except Exception as e:
            last_err = e
            if attempt < MAX_RETRIES - 1:
                time.sleep(RETRY_DELAY * (2 ** attempt))
    return {"error": str(last_err)}


# ---------------------------------------------------------------------------
# Cache (Tiered TTL)
# ---------------------------------------------------------------------------

def _cache_ttl(key):
    """Determine cache TTL based on data volatility."""
    # First-published FRED pulls (L409) are economic data. Checked FIRST: "fredv_" does not
    # contain "fred_", and a series id can contain a ticker substring.
    if key.startswith("fredv_"):
        return CACHE_TTL_ECON
    # Check if it's a volatile ticker
    for ticker in VOLATILE_TICKERS:
        if ticker in key:
            return CACHE_TTL_VOLATILE
    # Check if it's a standard ticker
    for ticker in STANDARD_TICKERS:
        if ticker in key:
            return CACHE_TTL_STANDARD
    # Check if it's FRED / EIA economic data
    if "fred_" in key or "eia_" in key:
        return CACHE_TTL_ECON
    # Default for historical data
    if "history" in key:
        return CACHE_TTL_HISTORICAL
    return CACHE_TTL_STANDARD


def _cache_path(key):
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    safe = key.replace("/", "_").replace("^", "_").replace("=", "_")
    return CACHE_DIR / f"{safe}.json"


def _cache_get(key):
    p = _cache_path(key)
    if not p.exists():
        return None
    try:
        data = json.loads(p.read_text())
    except (json.JSONDecodeError, OSError):
        return None
    ttl = _cache_ttl(key)
    if time.time() - data.get("ts", 0) > ttl:
        return None
    return data.get("val")


def _cache_set(key, val):
    # ⛔ NEVER CACHE A FAILURE (2026-09-14). Errors were cached like values, so a
    # transient outage — or a tool DEFECT — was served back for the whole TTL.
    # Found while fixing the bare-dated-contract KeyError: the repaired code was
    # correct and `price HOX26` still printed the old opaque error, because the
    # pre-fix failure was sitting in the cache. A fix that cannot be observed to
    # work is indistinguishable from no fix, and the next reader concludes the
    # repair failed. Values still cache normally.
    # ⛔ THE FIRST VERSION OF THIS GUARD ONLY FIRED WHEN **EVERY** TICKER ERRORED
    # (`all(...)`), which is the single-symbol case -- exactly my own reproduction,
    # `price HOX26`, and nothing else. Every production caller is a BASKET
    # (`dashboard.py`, and the `prices`/`all`/`snapshot` commands pass
    # `list(ALL_PRICES.keys())`), so one bad ticker among thirty still cached its
    # error for the full TTL and the class defect survived in ~all traffic.
    # I fixed the row I had reproduced instead of the class -- and had cited
    # `[[finding_hand_fixing_named_rows_is_not_fixing_the_class]]` in this same
    # file, in this same session, for a different repair.
    # Strip errored tickers PER ENTRY; cache the good ones.
    if isinstance(val, dict):
        clean = {k: v for k, v in val.items()
                 if not (isinstance(v, dict) and "error" in v)}
        if not clean:
            return  # nothing worth caching (covers the all-error and empty cases)
        val = clean
    p = _cache_path(key)
    try:
        p.write_text(json.dumps({"ts": time.time(), "val": val}))
    except OSError:
        pass  # non-fatal


# ---------------------------------------------------------------------------
# Delta Filtering
# ---------------------------------------------------------------------------

def _should_emit(ticker, new_data, delta_threshold):
    """Check if change exceeds delta threshold."""
    if delta_threshold <= 0:
        return True  # No filtering
    
    if "error" in new_data or "price" not in new_data:
        return True  # Always emit errors
    
    # Get previous value from cache
    cache_key = f"delta_check_{ticker}"
    prev_data = _cache_get(cache_key)
    
    if not prev_data or "price" not in prev_data:
        # First fetch or no previous data
        _cache_set(cache_key, new_data)
        return True
    
    prev_price = prev_data["price"]
    new_price = new_data["price"]
    
    if prev_price == 0:
        change_pct = 100 if new_price != 0 else 0
    else:
        change_pct = abs((new_price - prev_price) / prev_price * 100)
    
    if change_pct >= delta_threshold:
        _cache_set(cache_key, new_data)
        return True
    
    return False  # Change too small, skip


# ---------------------------------------------------------------------------
# FRED
# ---------------------------------------------------------------------------

def fred_fetch(series_id, limit=5):
    start_time = time.time()
    cached = _cache_get(f"fred_{series_id}_{limit}")
    if cached:
        _audit_log("FRED_CACHE_HIT", {"series": series_id, "limit": limit})
        return cached

    params = {
        "series_id": series_id,
        "api_key": FRED_API_KEY,
        "file_type": "json",
        "sort_order": "desc",
        "limit": limit,
    }
    url = f"{FRED_BASE}?{urllib.parse.urlencode(params)}"
    data = _retry_request(url)

    latency_ms = (time.time() - start_time) * 1000
    
    if "error" in data:
        _audit_log("FRED_ERROR", {"series": series_id, "error": data["error"]}, latency_ms)
        return [{"error": data["error"]}]

    obs = data.get("observations", [])
    result = [{"date": o["date"], "value": o["value"]} for o in obs if o["value"] != "."]
    _cache_set(f"fred_{series_id}_{limit}", result)
    _audit_log("FRED_FETCH", {"series": series_id, "observations": len(result)}, latency_ms)
    return result


# --- First-published (ALFRED) basis — L409, 2026-09-23 --------------------------------
# `fred_fetch` above returns LATEST-REVISED values (no realtime_* params) and is left
# byte-identical: ~20 fleet callers depend on its shape and cache key. A caller that needs
# the value AS FIRST PUBLISHED opts in here. The basis travels BESIDE the rows.
# Plan + acceptance conditions: PROME/plans/2026-09-22_L409-market-data-vintage-repair-PLAN.md
#   window rule (D2): realtime_start = observation_start - lead, lead = max(14d, 2 periods).
#     ⛔ "a publication never precedes its observation date" is FALSE for administered /
#     forward-stamped series (IORB 9/20-9/21 were first published 9/18). ALFRED output_type=4
#     SILENTLY DROPS any observation whose first release falls before realtime_start.
#   row check (D3): the latest-revised dates over the same observation_start are pulled in the
#     same call; any date missing first-published is listed in `missing` and sets `short`.
#   cache (D4): key carries every request param; errors and short results are NEVER cached.
#   The 2000-vintage cap returns an explicit error naming the window; never a silent retry
#   with a narrower window.
FRED_SERIES_BASE = "https://api.stlouisfed.org/fred/series"
_PERIOD_DAYS = {"D": 1.4, "W": 7, "BW": 14, "M": 31, "Q": 92, "SA": 183, "A": 366}
_VINTAGE_BASES = ("first-published",)


def _fred_get(url_base, params):
    """One FRED request that KEEPS the HTTP error body (FRED explains a 400 there) and does
    not retry a 4xx. Separate from _retry_request, whose name/signature callers import."""
    q = dict(params, api_key=FRED_API_KEY, file_type="json")
    url = f"{url_base}?{urllib.parse.urlencode(q)}"
    last = None
    for attempt in range(MAX_RETRIES):
        try:
            req = urllib.request.Request(url, headers={"Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError as e:
            try:
                body = json.loads(e.read().decode())
                msg = body.get("error_message") or str(body)
            except Exception:
                msg = str(e)
            if 400 <= e.code < 500:
                return {"error": f"HTTP {e.code}: {msg}"}
            last = f"HTTP {e.code}: {msg}"
        except Exception as e:
            last = str(e)
        if attempt < MAX_RETRIES - 1:
            time.sleep(RETRY_DELAY * (2 ** attempt))
    return {"error": last}


def _fred_period_days(series_id):
    """Calendar days per observation from FRED's frequency_short (cached, ECON TTL)."""
    key = f"fred_meta_{series_id}"
    cached = _cache_get(key)
    if cached:
        return cached.get("period_days"), None
    data = _fred_get(FRED_SERIES_BASE, {"series_id": series_id})
    if "error" in data:
        return None, data["error"]
    try:
        freq = data["seriess"][0]["frequency_short"]
    except (KeyError, IndexError, TypeError):
        return None, f"no frequency_short for {series_id}"
    pdays = _PERIOD_DAYS.get(freq)
    if pdays is None:
        return None, f"unsupported frequency {freq!r} for {series_id}"
    _cache_set(key, {"period_days": pdays, "frequency_short": freq})
    return pdays, None


def fred_fetch_vintage(series_id, limit=5, basis="first-published", observation_start=None):
    """Newest `limit` observations of `series_id` on an EXPLICIT basis (L409 A1).

    Returns {"basis", "series", "rows": [{date, value, first_published}] newest-first,
             "request": {every param except api_key}, "short": bool, "missing": [dates]}
    plus "error" on failure (never an empty list posing as data). `short` means FRED's
    first-published set lacks dates the latest-revised set has inside the window; the rows
    are still returned so the caller can see what is there, but it must not treat them as
    complete. `under_limit` means fewer than `limit` rows came back (a sparse series or a
    caller-chosen window too short to hold them). Neither flagged result is ever cached.
    """
    out = {"basis": basis, "series": series_id, "rows": [], "request": {}, "short": False,
           "missing": [], "under_limit": False}
    if basis not in _VINTAGE_BASES:
        out["error"] = f"unsupported basis {basis!r} (supported: {', '.join(_VINTAGE_BASES)})"
        return out
    if not isinstance(limit, int) or limit < 1:
        out["error"] = f"limit must be a positive int, got {limit!r}"
        return out
    pdays, err = _fred_period_days(series_id)
    if err:
        out["error"] = err
        return out
    today = date.today()
    if observation_start is None:
        obs_start = today - timedelta(days=math.ceil(limit * pdays * 2) + 10)
        # ❌1 (L409 result read, 2026-09-23): a SPARSE series (many '.' cells, e.g.
        # RIFSPPNA2P2D90NB) holds fewer than `limit` valid rows in the frequency-derived
        # window, and D3 only looks inside the window, so the shortfall had no tell.
        # Anchor the window on the limit-th newest VALID latest-revised date instead.
        anchor = _fred_get(FRED_BASE, {"series_id": series_id, "sort_order": "desc",
                                       "limit": min(100000, limit * 4 + 20)})
        if "error" in anchor:
            out["error"] = f"window-anchor pull failed: {anchor['error']}"
            return out
        valid = [o["date"] for o in anchor.get("observations", [])
                 if o.get("value") not in (None, ".")]
        if len(valid) >= limit:
            obs_start = min(obs_start, date.fromisoformat(valid[limit - 1]))
    else:
        try:
            obs_start = date.fromisoformat(str(observation_start))
        except ValueError:
            out["error"] = f"observation_start must be YYYY-MM-DD, got {observation_start!r}"
            return out
    lead = max(14, math.ceil(2 * pdays))
    rt_start = obs_start - timedelta(days=lead)
    request = {"series_id": series_id, "output_type": 4,
               "observation_start": obs_start.isoformat(),
               "realtime_start": rt_start.isoformat(), "realtime_end": "9999-12-31",
               "limit": limit}
    out["request"] = request
    key = (f"fredv_{series_id}_{basis}_{request['observation_start']}_"
           f"{request['realtime_start']}_{request['realtime_end']}_{limit}")
    cached = _cache_get(key)
    if cached:
        _audit_log("FREDV_CACHE_HIT", {"series": series_id, "limit": limit})
        return cached

    start_time = time.time()
    api_params = {k: v for k, v in request.items() if k != "limit"}
    fp = _fred_get(FRED_BASE, api_params)
    if "error" in fp:
        out["error"] = (f"first-published pull failed for window realtime "
                        f"{request['realtime_start']}..{request['realtime_end']}, observations from "
                        f"{request['observation_start']}: {fp['error']}")
        _audit_log("FREDV_ERROR", {"series": series_id, "error": fp["error"]})
        return out
    lr = _fred_get(FRED_BASE, {"series_id": series_id, "observation_start": request["observation_start"],
                               "sort_order": "desc", "limit": 100000})
    if "error" in lr:
        out["error"] = f"latest-revised row-check pull failed: {lr['error']}"
        return out
    ostart = request["observation_start"]
    fp_rows = [{"date": o["date"], "value": o["value"], "first_published": o.get("realtime_start")}
               for o in fp.get("observations", [])
               if o.get("value") not in (None, ".") and o.get("date", "") >= ostart]
    fp_rows.sort(key=lambda r: r["date"], reverse=True)
    fp_dates = {r["date"] for r in fp_rows}
    lr_dates = sorted({o["date"] for o in lr.get("observations", [])
                       if o.get("value") not in (None, ".") and o.get("date", "") >= ostart}, reverse=True)
    missing = [d for d in lr_dates if d not in fp_dates]
    out["rows"] = fp_rows[:limit]
    out["missing"] = missing
    out["short"] = bool(missing)
    # Fewer rows than asked for is reported, never silent (❌1). With a caller-chosen
    # observation_start this can be the caller's window; with the derived one it should
    # not happen, and if it does the flag says so.
    out["under_limit"] = len(out["rows"]) < limit
    if not out["rows"]:
        out["error"] = f"zero first-published rows for {series_id} from {ostart}"
    _audit_log("FREDV_FETCH", {"series": series_id, "rows": len(out["rows"]), "missing": len(missing)},
               (time.time() - start_time) * 1000)
    if "error" not in out and not out["short"] and not out["under_limit"] and out["rows"]:
        _cache_set(key, out)
    return out


# ---------------------------------------------------------------------------
# EIA (v2 API — weekly petroleum stocks etc.)
# ---------------------------------------------------------------------------

def eia_fetch(series_id, route="petroleum/stoc/wstk", limit=2):
    """Pull a weekly EIA v2 series (newest-first). Returns [{date, value}, ...]
    mirroring fred_fetch's shape so dashboard handling is identical.
    `route` is the EIA v2 dataset path; `series_id` is its `series` facet value."""
    start_time = time.time()
    # route is part of the identity (sibling eia_fetch_facets already keys on it) — without it a
    # warm cache silently serves any route, including one the API would 400 (BRENT, 2026-08-28).
    cache_key = f"eia_{route.replace('/', '_')}_{series_id}_{limit}"
    cached = _cache_get(cache_key)
    if cached:
        _audit_log("EIA_CACHE_HIT", {"series": series_id, "limit": limit})
        return cached

    if not EIA_API_KEY:
        return [{"error": "EIA_API_KEY not set (add to FORGE/tools/market-data/.env)"}]

    params = {
        "api_key": EIA_API_KEY,
        "frequency": "weekly",
        "data[0]": "value",
        "facets[series][]": series_id,
        "sort[0][column]": "period",
        "sort[0][direction]": "desc",
        "length": limit,
    }
    url = f"{EIA_BASE}/{route}/data/?{urllib.parse.urlencode(params)}"
    data = _retry_request(url)

    latency_ms = (time.time() - start_time) * 1000

    if "error" in data:
        _audit_log("EIA_ERROR", {"series": series_id, "error": data["error"]}, latency_ms)
        return [{"error": data["error"]}]

    rows = data.get("response", {}).get("data", [])
    result = [{"date": r["period"], "value": r["value"]} for r in rows if r.get("value") is not None]
    _cache_set(cache_key, result)
    _audit_log("EIA_FETCH", {"series": series_id, "observations": len(result)}, latency_ms)
    return result


# ---------------------------------------------------------------------------
# EIA electricity (v2 API — EIA-930 hourly demand + monthly retail prices)
# Added 2026-07-10 (DAEDALUS Step-1 power instrument layer). Consumer:
# power_watch.py (moved to AGENTS/WATT/ on the 7/10 WATT spinout — it imports
# these routes from here by self-location; the client stays shared in FORGE).
# Non-breaking: petroleum callers use eia_fetch() above, which is untouched.
# ---------------------------------------------------------------------------

def eia_fetch_facets(route, facets, frequency="hourly", data_col="value",
                     limit=24, keep_fields=()):
    """Generic EIA v2 pull with arbitrary facets. eia_fetch() above is
    petroleum-shaped (weekly frequency + a `series` facet); this serves routes
    keyed on other facets — e.g. EIA-930 respondent/type, retail-sales
    stateid/sectorid. Verified live 2026-07-10 against both routes.

    facets: dict facet_id -> value or list of values.
    keep_fields: extra row fields to carry through (e.g. "sectorid").
    Returns newest-first [{date, value, <keep_fields...>}, ...] mirroring
    fred_fetch/eia_fetch shape, or [{"error": ...}] on failure."""
    start_time = time.time()
    facet_sig = "_".join(f"{k}-{'-'.join(map(str, v if isinstance(v, (list, tuple)) else [v]))}"
                         for k, v in sorted(facets.items()))
    cache_key = f"eia_{route}_{facet_sig}_{data_col}_{frequency}_{limit}"
    cached = _cache_get(cache_key)
    if cached:
        _audit_log("EIA_CACHE_HIT", {"route": route, "facets": facet_sig, "limit": limit})
        return cached

    if not EIA_API_KEY:
        return [{"error": "EIA_API_KEY not set (add to FORGE/tools/market-data/.env)"}]

    params = [
        ("api_key", EIA_API_KEY),
        ("frequency", frequency),
        ("data[0]", data_col),
        ("sort[0][column]", "period"),
        ("sort[0][direction]", "desc"),
        ("length", limit),
    ]
    for k, v in facets.items():
        for vv in (v if isinstance(v, (list, tuple)) else [v]):
            params.append((f"facets[{k}][]", vv))
    url = f"{EIA_BASE}/{route}/data/?{urllib.parse.urlencode(params)}"
    data = _retry_request(url)

    latency_ms = (time.time() - start_time) * 1000

    if "error" in data:
        _audit_log("EIA_ERROR", {"route": route, "facets": facet_sig, "error": data["error"]}, latency_ms)
        return [{"error": data["error"]}]

    rows = data.get("response", {}).get("data", [])
    result = []
    for r in rows:
        if r.get(data_col) is None:
            continue
        row = {"date": r["period"], "value": r[data_col]}
        for f in keep_fields:
            row[f] = r.get(f)
        result.append(row)
    _cache_set(cache_key, result)
    _audit_log("EIA_FETCH", {"route": route, "facets": facet_sig, "observations": len(result)}, latency_ms)
    return result


def eia_pjm_demand(hours=26):
    """EIA-930 hourly demand for the PJM balancing authority (route
    electricity/rto/region-data, respondent=PJM, type=D). Newest-first;
    period stamps are UTC hours ("YYYY-MM-DDTHH"); values are MWh for the
    hour (≈ average MW). Publication lags real time ~2-6 hours — stamp
    reads with the period hour, not "now". Default 26 rows = latest read
    + a full prior-24h peak window + slack."""
    return eia_fetch_facets("electricity/rto/region-data",
                            {"respondent": "PJM", "type": "D"},
                            frequency="hourly", data_col="value", limit=hours)


def eia_retail_power_price(sectors=("IND", "RES"), state="US", months=3):
    """Monthly average retail electricity price, cents/kWh (route
    electricity/retail-sales, forms EIA-826/861M). state="US" = U.S. total,
    served cleanly (verified live 2026-07-10; state codes e.g. "PA" also
    work). ~2-MONTH PUBLICATION LAG — the latest print is a backdrop, not a
    live price; always cite its month label. Rows carry `sectorid`
    ("IND"/"RES") so callers can split sectors."""
    return eia_fetch_facets("electricity/retail-sales",
                            {"stateid": state, "sectorid": list(sectors)},
                            frequency="monthly", data_col="price",
                            limit=months * max(len(sectors), 1),
                            keep_fields=("sectorid",))


# ---------------------------------------------------------------------------
# Prices (yfinance)
# ---------------------------------------------------------------------------

# --- Session-integrity layer (2026-08-13, WALTER SIG-W-20260813-002) ---
# The price source intermittently returns NULL bars for real trading sessions,
# and sometimes omits the row entirely — non-deterministic, not query-form-
# dependent (4 query forms x 2 symbols re-ran clean on the same dates).
# Reproduced live at build time: a 15d ^TNX pull was missing Fri 2026-07-31
# (a session that printed 10Y high 4.747) with no error of any kind. A
# silently short series turns max/streak/"has X ever happened" computations
# into confident false negatives, so history results carry an explicit
# integrity account (null_bars / missing_sessions / complete) instead of a
# clean-looking short list.

US_MARKET_HOLIDAYS = {
    # NYSE full closures (observed dates). EXTEND ANNUALLY: a missing weekday
    # in a year not covered here reads as a MISSING SESSION (loud) — the
    # fail-safe direction is a false alarm, never a silently excused gap.
    # 2025-01-09 = National Day of Mourning (Carter funeral), NYSE closed.
    "2024-01-01", "2024-01-15", "2024-02-19", "2024-03-29", "2024-05-27",
    "2024-06-19", "2024-07-04", "2024-09-02", "2024-11-28", "2024-12-25",
    "2025-01-01", "2025-01-09", "2025-01-20", "2025-02-17", "2025-04-18",
    "2025-05-26", "2025-06-19", "2025-07-04", "2025-09-01", "2025-11-27",
    "2025-12-25",
    "2026-01-01", "2026-01-19", "2026-02-16", "2026-04-03", "2026-05-25",
    "2026-06-19", "2026-07-03", "2026-09-07", "2026-11-26", "2026-12-25",
    "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31",
    "2027-06-18", "2027-07-05", "2027-09-06", "2027-11-25", "2027-12-24",
}


# ---------------------------------------------------------------------------
# Contract identity for futures (WALTER packet 2026-09-14; DOCKET L386).
#
# WHY THIS EXISTS: a continuous futures ticker silently changes which delivery
# month it tracks. On 2026-09-14 `HO=F` and `RB=F` rolled Oct->Nov while `CL=F`
# did not, so every crack built from those tickers compared a November product
# leg against an October crude leg. Three desks published off it the same day
# (HENRY ~93% of a "crack collapse" was the roll; BRENT relayed it; WALTER built
# a dispatch on it). Each caught its own. A written procedure cannot stop this;
# an emitter that states the month can. `[[finding_hand_fixing_named_rows_is_not
# _fixing_the_class]]`
#
# ⛔ TWO METHODS THAT DO NOT WORK. Named here so nobody re-derives them:
#   1. There is NO `expireDate` on this vendor path. Measured 2026-09-14 across
#      every symbol below: `history_metadata` has no expiry field at all. The
#      original ask specified `expireDate` "at minimum" and it cannot be built.
#   2. `shortName` TRUNCATES at 30 chars, and for Brent the month is exactly
#      what gets cut: BZ=F, BZX26.NYM, BZZ26.NYM and BZF27.NYM all return
#      'Brent Crude Oil Last Day Financ'. `longName` adds nothing (the full
#      'Brent Crude Oil Last Day Financial Futures' carries no month either).
#      => For Brent this function returns UNKNOWN, by design. Do not guess.
#
# ⛔ AND THE ONE THAT LOOKS LIKE IT WORKS: matching a continuous price against a
# dated contract's price cannot, on its own, separate "same contract" from "the
# resolver collapsed everything onto one series". It is only informative once a
# NEGATIVE CONTROL shows different months returning different values — which is
# L386's mandatory half. `contract_probe()` below runs that control and refuses
# to answer without it; the free path never price-matches.
#
# ⚠️ THAT SENTENCE WAS FALSE WHEN FIRST WRITTEN (2026-09-14, caught on independent
# review): it described a function that did not exist anywhere in the repo, in the
# exact place a reader checks whether the control is mechanized. The acceptance
# doc recorded the control being run BY HAND, in a markdown table; nothing in the
# shipped tool re-ran it. `[[finding_record_of_an_action_is_not_the_action]]`.
# The function below is the repair -- written, not promised.
# ---------------------------------------------------------------------------

_MONTH_NAMES = ("jan", "feb", "mar", "apr", "may", "jun",
                "jul", "aug", "sep", "oct", "nov", "dec")

# Two name formats observed, both live: "Crude Oil Oct 26" and "Corn Futures,Dec-2026".
# ⛔ `[a-z]*` after the month token was the bug engine: it let "Oct"+"ane" match
# inside "Gasoline Octane 87", so a month word buried in a PRODUCT NAME parsed as
# a delivery month. The plausibility bound below would have filtered that
# particular artifact, but filtering an output is weaker than removing the
# mechanism -- "Gasoline Octane 26" has no competing real month and no filter can
# save it. Match only real month tokens, abbreviated or full, ending on a word
# boundary. All 14 live vendor names still parse (regression-tested).
_NAME_MONTH_RE = re.compile(
    r"\b(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?"
    r"|aug(?:ust)?|sep(?:t|tember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\b"
    r"[\s\-,]+((?:19|20)?\d{2})\b",
    re.IGNORECASE,
)


# [A-Z0-9] not [A-Z]: CME FX roots lead with a DIGIT (6E, 6J, 6B, 6A, 6C), and
# `6EZ26` was still dying on the opaque KeyError this gate exists to catch --
# condition 1's named symptom, for a whole asset class.
_BARE_DATED_RE = re.compile(r"^[A-Z0-9]{1,3}[FGHJKMNQUVXZ]\d{2}$")

# L925 (2026-11-07): these bare symbols resolve to an UNRELATED listed name, rc=0, no warning
# (CL = Colgate-Palmolive, NG = Novagold, BZ = Kanzhun, ES = Eversource, WTI = W&T Offshore).
# The CLI refuses them on both ticker paths and names the working form; --equity serves the
# symbol as typed. The registry is the roots the fleet uses as =F, not every commodity root:
# an unlisted root such as ZS or KC can still resolve to an unrelated name.
FUTURES_ROOTS = {r: f"{r}=F" for r in ("CL", "BZ", "GC", "HO", "RB", "NG", "HG", "PL", "PA", "SI",
                                        "TTF", "JKM", "ZC", "ZW", "ZB", "ZN", "ZF", "ZT", "ZQ",
                                        "CT", "ES", "NQ", "YM", "RTY")}
FUTURES_ROOTS.update({"WTI": "CL=F", "GOLD": "GC=F"})


def _refused_roots(tickers):
    """{typed: working form} for bare futures roots in a CLI ticker list."""
    return {t: FUTURES_ROOTS[t.upper()] for t in tickers if t.upper() in FUTURES_ROOTS}


def _is_bare_dated_contract(sym):
    """True only for an unsuffixed dated futures symbol (CLX26, HOV26, BZF27).

    Gates the `.NYM` retry. Without it ANY KeyError-raising input retried —
    observed live: a malformed CLI arg `--no-cache` became `--NO-CACHE.NYM` and
    generated a second pointless 404. Harmless there, but a retry that fires on
    inputs it was not designed for is how a fallback reaches a case nobody
    reasoned about.
    """
    return bool(_BARE_DATED_RE.match(str(sym).upper()))


_TRUNC_MONTH_RE = re.compile(
    r"\b(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?"
    r"|aug(?:ust)?|sep(?:t|tember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\b",
    re.IGNORECASE,
)


def contract_identity(metadata):
    """Resolve a futures contract's delivery month from vendor metadata.

    Returns (label, basis). `label` is 'Nov 2026' or None; `basis` always says
    how the answer was reached, including why it could not be. Never guesses:
    an unreadable name yields (None, 'name-carries-no-month:<name>') so the
    caller can print UNKNOWN with a reason rather than a blank or a default.
    """
    if not isinstance(metadata, dict) or not metadata:
        return None, "no-metadata"
    # ⛔ DO NOT short-circuit on instrumentType (fixed 2026-09-14 on independent
    # review). The first version returned "not-a-future" whenever the vendor's
    # instrumentType was not exactly "FUTURE", and the renderer then skipped the
    # row entirely -- so `CT=F`, which this vendor labels 'ALTSYMBOL' with a null
    # shortName, printed with NO contract line at all, indistinguishable from an
    # equity. That passed the letter of "non-futures unaffected" while defeating
    # "a futures row never renders silent", which is the condition that matters.
    # Parse the name regardless of label; let the CALLER decide renderability.
    this_year = time.localtime().tm_year
    for field in ("shortName", "longName"):
        name = metadata.get(field)
        if not name:
            continue
        # ⛔ `search()` + first-match-wins SHIPPED A CONFIDENT WRONG MONTH
        # (found on independent review): "Gasoline Octane 87 Dec 26" matched
        # "Oct"+"ane" then "87" and returned ('Oct 2087', 'vendor-shortName') --
        # the real "Dec 26" later in the string never reached. A wrong month
        # carrying a basis that reads as fully sourced is STRICTLY WORSE than
        # UNKNOWN, and it is the very Nov-vs-Oct leg error this repair exists to
        # prevent. No live vendor name triggers it today; the mechanism was
        # unguarded and the trigger merely unobserved, which is not a defence.
        found = _NAME_MONTH_RE.findall(str(name))
        cands = set()
        for mon, yr in found:
            yr4 = int(("20" + yr) if len(yr) == 2 else yr)
            # NORMALISE to the 3-letter form. The regex accepts both "Oct 26" and
            # "October 26", and without this the SAME contract labels differently
            # depending on vendor phrasing -- which defeats the string comparison
            # this field exists to support.
            cands.add((mon.lower()[:3], yr4))
        # A real delivery month is near-dated. 2087 and 1926 are parse artifacts,
        # not contracts. Wide enough for long-dated crude (~9y out).
        plausible = {c for c in cands if this_year - 1 <= c[1] <= this_year + 10}
        if len(cands) > 1 and len(plausible) != 1:
            return None, f"name-ambiguous:{sorted(cands)!r} in {name!r}"
        if not plausible:
            if cands:
                return None, f"implausible-year:{sorted(cands)!r} in {name!r}"
            continue
        if len(plausible) > 1:
            return None, f"name-ambiguous:{sorted(plausible)!r} in {name!r}"
        mon, yr4 = plausible.pop()
        return f"{mon.capitalize()} {yr4}", f"vendor-{field}"
    sn = str(metadata.get("shortName") or "")
    ln = str(metadata.get("longName") or "")
    nm = sn or ln
    itype = metadata.get("instrumentType")
    # ⛔ THE WIDTH IS 31, NOT 30. The first version asserted "30" in a comment, in
    # the acceptance doc, and in the >= test, while the code's OWN output said
    # `name-truncated-at-31`. Measured: BZ=F/ZW=F/ZB=F/ZQ=F all cut at exactly 31.
    # ⛔ AND LENGTH ALONE DOES NOT ESTABLISH TRUNCATION -- calling a long-but-
    # COMPLETE monthless name "truncated" asserts vendor behaviour that did not
    # occur. Where longName prefix-extends shortName the cut is PROVEN (BZ=F:
    # 'Brent Crude Oil Last Day Financ' -> '...Financial Futures'); otherwise it is
    # inferred from width and the basis says so.
    _WIDTH = 31
    if len(nm) >= _WIDTH:
        proven = bool(ln and len(ln) > len(sn) and ln.startswith(sn))
        how = "confirmed-by-longName" if proven else "inferred-from-width"
        # ⛔ BUT FIRST: the year is what the vendor cut, and the defect being
        # repaired is MONTH desync. Withholding a month that is legibly present
        # discards the answer we actually have. Live cases: ZW=F 'Chicago SRW
        # Wheat Futures,Dec-2', ZB=F 'U.S. Treasury Bond Futures,Dec-' -- both
        # state Dec unambiguously. Month-only, and the basis says the year is
        # missing so no reader mistakes it for a full identity.
        tail = _TRUNC_MONTH_RE.findall(nm)
        months = {t.lower()[:3] for t in tail}
        if len(months) == 1:
            return (f"{months.pop().capitalize()} ????",
                    f"vendor-name-cut-{how}-year-missing:{nm!r}")
        return None, f"name-cut-{how}-at-{len(nm)}:{nm!r}"
    if not nm:
        return None, f"vendor-supplied-no-name (instrumentType={itype!r})"
    return None, f"name-carries-no-month:{nm!r} (instrumentType={itype!r})"


def price_fetch(tickers, delta_threshold=0.0):
    """Fetch current prices for a list of tickers with optional delta filtering."""
    import yfinance as yf
    # A bare string iterates per character ("CRWV" -> C, R, W, V = Citigroup..Visa) and the call
    # returns a plausible-looking wrong basket with rc=0 (LIQUID KB-LIQ-117, 2026-08-28). Wrap it.
    if isinstance(tickers, str):
        tickers = [tickers]
    
    cache_key = f"prices_{'_'.join(sorted(tickers))}"
    cached = _cache_get(cache_key) or {}
    # ⛔ COVERAGE CHECK ON THE CACHE HIT. Errors are no longer cached, so a cached
    # basket can be SHORTER than the basket asked for -- and returning it as-is
    # made a failing ticker VANISH: the identical command, 3 seconds apart, went
    # rc=3 with a loud "1 fetch failure(s)" to rc=0, silent, ticker absent.
    # `_exit_on_fetch_errors` counts errors over the keys PRESENT, so a stripped
    # ticker is not a failure -- it is not anything, and a scripted consumer
    # gating on rc got a green light on a basket it never received.
    # ⇒ my own not-cache-failures repair traded LOUD-AND-STALE for
    # SILENT-AND-CERTIFYING, which is the worse direction.
    # `[[finding_loosening_a_check_to_kill_a_false_alarm_inverts_the_failure_direction]]`
    # A legacy cached error also needs retrying; presence alone is not success.
    missing = [t for t in tickers if t not in cached or "error" in cached[t]]
    if cached and not missing:
        _audit_log("PRICE_CACHE_HIT", {"tickers": len(tickers)})
        if delta_threshold > 0:
            filtered = {}
            for t, d in cached.items():
                if _should_emit(t, d, delta_threshold):
                    filtered[t] = d
            return filtered
        return cached
    if cached and missing:
        _audit_log("PRICE_CACHE_PARTIAL",
                   {"cached": len(cached), "refetch": len(missing)})
        # L394/R1: merging old successes and then writing a new basket timestamp
        # renewed quotes we never fetched. Refresh ALL members before renewing
        # that timestamp. Complete baskets still use the ordinary cache hit.
        cached = {}

    start_time = time.time()
    results = dict(cached)
    for t in (missing if cached else tickers):
        try:
            tk = yf.Ticker(t)
            resolved = t
            try:
                info = tk.fast_info
                curr = float(info["lastPrice"])
            except KeyError as ke:
                # A BARE dated contract ("HOX26", "CLX26") raises KeyError
                # 'currentTradingPeriod' here — an opaque failure that read as
                # "no such contract". The data exists under the EXCHANGE-SUFFIXED
                # form. Standing guard ADD#23 (2026-08-31) told the fleet "named
                # contracts only, until fetch.py is fixed", and for 14 days the
                # tool could not do what the guard instructed; a desk following it
                # literally got this error and fell back to the continuous ticker,
                # which is the exact failure the guard exists to prevent.
                # ⛔ The retry is NEVER silent: `resolved_symbol` travels in the
                # result and is printed, so nobody mistakes a NYMEX-suffixed quote
                # for the symbol they asked for.
                if "currentTradingPeriod" not in str(ke) or not _is_bare_dated_contract(t):
                    raise
                resolved = f"{t}.NYM"
                try:
                    tk = yf.Ticker(resolved)
                    info = tk.fast_info
                    curr = float(info["lastPrice"])
                except Exception:
                    # Condition 1's SECOND limb, which the first version never
                    # implemented: if it does not resolve, FAIL WITH A MESSAGE
                    # NAMING THE WORKING FORM. A bare KeyError told the reader
                    # nothing and sent desks back to the continuous ticker.
                    raise RuntimeError(
                        f"dated contract {t!r} not resolvable bare or as {resolved!r} — "
                        f"try an exchange suffix (.NYM/.CME/.CMX/.CBT) or use contract_probe()"
                    )
            # FX (=X) daily bars are DATE-SHIFTED (yahoo sparse-FX index shift),
            # so regularMarketPreviousClose — which is always the second-to-last
            # daily bar — points at a bar whose close is NOT the prior session's
            # close. Chart-metadata previousClose is correct for FX. Everything
            # else (equities, futures, indices) keeps regularMarketPreviousClose,
            # which is verified correct there; do NOT swap this globally.
            # Verified 2026-08-02: JPY=X regMktPrev 160.183 vs true Fri close
            # 157.395 (investing.com / WALTER SIG-004); previousClose 157.40
            # matches. Bad basis rendered -2.40% against a true -0.68% — silent,
            # and adjacent to a Will-gated entry trigger (GATE-SAM-30 override).
            if t.endswith("=X"):
                prev = float(info.get("previousClose") or info.get("regularMarketPreviousClose") or 0)
            else:
                prev = float(info.get("regularMarketPreviousClose") or info.get("previousClose") or 0)
            if prev != prev:  # NaN previous-close is truthy — must render N/A, not +nan%
                prev = 0
            chg = ((curr - prev) / prev * 100) if prev else None
            # volume (SCRATCH owed ⓕ, 2026-09-11): the session's traded volume from fast_info — a LEVEL with no
            # baseline attached; consumers compare it to their own average, never to a threshold stated here.
            try:
                vol = info.get("lastVolume")
                vol = int(vol) if vol is not None and vol == vol else None
            except Exception:
                vol = None
            dp = _price_decimals(t, curr)
            results[t] = {
                "price": round(curr, dp),
                "prev": round(prev, dp) if prev else None,
                "change_pct": round(float(chg), 2) if chg is not None else None,
                "name": ALL_PRICES.get(t, t),
                "volume": vol,
            }
            if resolved != t:
                results[t]["resolved_symbol"] = resolved
            # Data-date verification: some indices (^MOVE, ^SKEW) publish once
            # daily, so fast_info serves the PRIOR close with no staleness
            # signal. Fail-safe direction: an unverifiable date KEEPS the price
            # and labels it "date?"; only a confirmed non-today bar is marked
            # stale. Never null a value on a failed date lookup.
            try:
                hist = tk.history(period="5d")
                results[t]["asof"] = hist.index[-1].strftime("%Y-%m-%d") if not hist.empty else None
                # BASIS STAMP for change_pct (added 2026-08-02). `asof` stamps the
                # PRICE; nothing stamped what the change was measured AGAINST —
                # that unanchored denominator is the property that let the FX
                # date-shift defect above hide in plain sight. The prev close is
                # always the session BEFORE `asof`, verified true for BOTH
                # branches: non-FX regularMarketPreviousClose == the second-to-last
                # bar's close; FX previousClose == that same session's TRUE close
                # (the shifted bar's own Close value is wrong, but its DATE LABEL
                # is right). JSON-only by design — the rendered table is a parser
                # contract for consumers (PAT-069), so this is additive, not shown.
                # Same fail-safe direction as asof: never null a VALUE on a failed
                # date lookup, only the stamp.
                results[t]["prev_asof"] = (
                    hist.index[-2].strftime("%Y-%m-%d") if len(hist) >= 2 else None
                )
                # CONTRACT IDENTITY (2026-09-14). `history_metadata` is populated
                # by the history call above, so this costs no extra request.
                # Futures only; label is None with a stated reason when the vendor
                # will not say (Brent — see contract_identity's header).
                md = getattr(tk, "history_metadata", None)
                # ⛔ PRICE AND IDENTITY COME FROM TWO DIFFERENT ENDPOINTS: `curr`
                # is from fast_info (quote), `md` is from history() (chart). Two
                # HTTP requests, and NOTHING asserted they describe the same
                # instrument -- so a printed month could in principle describe a
                # different contract than the printed price. The vendor supplies
                # the guard for free and it was sitting unused: history_metadata
                # carries its own `symbol`, populated on every root tested.
                md_sym = str((md or {}).get("symbol") or "").upper()
                if md_sym and md_sym != str(resolved).upper():
                    lab, basis = None, f"metadata-symbol-mismatch:asked {resolved!r}, metadata says {md_sym!r}"
                else:
                    lab, basis = contract_identity(md)
                results[t]["contract_month"] = lab
                results[t]["contract_basis"] = basis
                results[t]["instrument_type"] = (md or {}).get("instrumentType")
                # Derive futures-ness ONCE, here, where the vendor's own answer is
                # in hand -- rather than re-guessing from the ticker string at
                # display time, which is how three separate paths converged on the
                # same silent row.
                results[t]["is_future"] = bool(
                    str((md or {}).get("instrumentType") or "").upper().startswith("FUTURE")
                    or _looks_like_future(t)
                )
                # A month LABEL still leaves the consumer to do month->code itself,
                # which is the exact step the original error came from. Emit the
                # dated symbol too so a leg can be pinned without that mapping.
                results[t]["contract_symbol"] = _dated_symbol(t, lab)
                # L462 (2026-09-29): futures only. Equities/indices/FX get no session
                # key and keep their change_pct exactly as before.
                if results[t]["is_future"]:
                    sess = futures_bar_session(md, results[t]["asof"], results[t]["prev_asof"], curr)
                    results[t]["session"] = sess["session"]
                    results[t]["trade_date"] = sess["trade_date"]
                    results[t]["session_basis"] = sess["session_basis"]
                    results[t]["change_basis"] = sess["change_basis"]
                    if "last_trade_age_min" in sess:
                        results[t]["last_trade_age_min"] = sess["last_trade_age_min"]
                        results[t]["age_flag"] = sess["age_flag"]
                    if sess["withhold"]:
                        results[t]["change_pct"] = None
                        results[t]["prev_basis"] = ("regularMarketPreviousClose — NOT the last settle while the "
                                                    "session is not a verified day bar (may be two sessions back)")
            except Exception as he:
                results[t]["asof"] = None
                results[t]["prev_asof"] = None
                # ⛔ THESE THREE LINES ARE THE FIX (2026-09-14, independent review).
                # Without them a live history() failure left the contract keys
                # ABSENT, and the renderer's absent-key branch reports "cached
                # before 2026-09-14 — re-pull with --no-cache". On a FRESH pull
                # that cause is false and the remedy is inert: the reader
                # concludes stale-cache artifact and uses the price anyway. Key
                # absent must mean ONE thing — a pre-fix cache entry — so every
                # live path sets it, including the failing one.
                results[t]["contract_month"] = None
                results[t]["contract_basis"] = f"metadata-unavailable:{type(he).__name__}"
                results[t]["instrument_type"] = None
                results[t]["is_future"] = bool(_looks_like_future(t))
                results[t]["contract_symbol"] = None
                if results[t]["is_future"]:
                    # L462 condition F: the detector's own failure is loud. Price kept.
                    results[t]["session"] = "unverified"
                    results[t]["trade_date"] = None
                    results[t]["session_basis"] = f"unverified: history/metadata unavailable ({type(he).__name__})"
                    results[t]["change_basis"] = "withheld: session unverified (history/metadata unavailable)"
                    results[t]["change_pct"] = None
            # L1359 (2026-12-04): ROLL CHECK, futures only. `prev` above is the
            # CHART series' prior bar; at a roll the quote is already the new
            # delivery month while that bar is still the old month's close
            # (BZ=F 12/04: 87.90 March over 92.94 February printed -5.4% against a
            # true -2.6%; ZC=F the same morning). The quote endpoint's own previous
            # close is the second, independent figure: agreement publishes the
            # change, anything else withholds it. This block can only withhold.
            if results[t].get("is_future"):
                if results[t].get("change_pct") is None:
                    results[t]["roll_check"] = "not-run"      # nothing published, nothing to protect
                else:
                    rc = roll_prev_check(prev, *_quote_prev_close(tk))
                    results[t]["roll_check"] = rc["state"]
                    results[t]["prev_quote"] = rc["prev_quote"]
                    if rc["withhold"]:
                        results[t]["change_pct"] = None
                        results[t]["change_basis"] = rc["basis"]
        except Exception as e:
            results[t] = {"error": str(e), "name": ALL_PRICES.get(t, t)}

    latency_ms = (time.time() - start_time) * 1000
    # Belt-and-braces for the same class: whatever happened above, every REQUESTED
    # ticker leaves this function with a key. Absent-and-silent is the failure
    # mode being closed; an explicit error row is what rc=3 is computed from.
    for t in tickers:
        if t not in results:
            results[t] = {"error": "absent from fetch result (no data returned)",
                          "name": ALL_PRICES.get(t, t)}
    _cache_set(cache_key, results)
    _audit_log("PRICE_FETCH", {"tickers": len(tickers), "errors": sum(1 for d in results.values() if "error" in d)}, latency_ms)
    
    # Apply delta filtering
    if delta_threshold > 0:
        filtered = {}
        for t, d in results.items():
            if _should_emit(t, d, delta_threshold):
                filtered[t] = d
        return filtered
    
    return results


def price_history(tickers, days=30):
    """Fetch daily close history for tickers. Rows are CHRONOLOGICAL (oldest
    first). Each ticker result carries an integrity account:
      null_bars         dates the source returned WITHOUT a Close (excluded
                        from history — the dates are named, not swallowed)
      missing_sessions  span-interior weekdays with NO bar at all that are not
                        in the US holiday table — each one is a real session
                        the source may have dropped; verify before trusting
                        any max/streak/ever-happened claim
      holiday_gaps      span-interior missing weekdays that ARE US market
                        holidays (expected; listed for the record)
      complete          True only if null_bars and missing_sessions are empty
    Limits: gaps at the span EDGES are undetectable from inside the pull;
    weekend bars (crypto) and non-US calendars are not checked."""
    import math
    from datetime import timedelta
    import yfinance as yf
    results = {}
    period = f"{days}d"
    for t in tickers:
        try:
            tk = yf.Ticker(t)
            hist = tk.history(period=period).sort_index()
            if hist.empty:
                results[t] = {"error": "no data", "name": ALL_PRICES.get(t, t)}
                continue
            rows, null_bars = [], []
            for date, row in hist.iterrows():
                close = row.get("Close")
                if close is None or (isinstance(close, float) and math.isnan(close)):
                    null_bars.append(date.strftime("%Y-%m-%d"))
                    continue
                vol = row.get("Volume", 0)
                vol = 0 if vol is None or (isinstance(vol, float) and math.isnan(vol)) else int(vol)
                rows.append({
                    "date": date.strftime("%Y-%m-%d"),
                    "close": round(float(close), 2),
                    "volume": vol,
                })
            if not rows:
                results[t] = {"error": f"no usable bars — all {len(null_bars)} returned bars NULL",
                              "null_bars": null_bars, "name": ALL_PRICES.get(t, t)}
                continue
            # Span-interior gap scan: every weekday between the first and last
            # returned bar must either have a bar or be a known holiday.
            bar_dates = {d.strftime("%Y-%m-%d") for d in hist.index}
            missing_sessions, holiday_gaps = [], []
            d, last = hist.index[0].date(), hist.index[-1].date()
            while d <= last:
                ds = d.isoformat()
                if d.weekday() < 5 and ds not in bar_dates:
                    (holiday_gaps if ds in US_MARKET_HOLIDAYS else missing_sessions).append(ds)
                d += timedelta(days=1)
            results[t] = {
                "name": ALL_PRICES.get(t, t),
                "days": len(rows),
                "history": rows,
                "high": round(float(hist["Close"].max()), 2),
                "low": round(float(hist["Close"].min()), 2),
                # start = OLDEST close, end = NEWEST. Labels were inverted
                # until 2026-08-13 (rows are chronological but start read
                # rows[-1]), which sign-flipped period_change_pct.
                "start": rows[0]["close"],
                "end": rows[-1]["close"],
                "null_bars": null_bars,
                "missing_sessions": missing_sessions,
                "holiday_gaps": holiday_gaps,
                "complete": not null_bars and not missing_sessions,
            }
            if rows[0]["close"]:
                pct = (rows[-1]["close"] - rows[0]["close"]) / rows[0]["close"] * 100
                results[t]["period_change_pct"] = round(pct, 2)
        except Exception as e:
            results[t] = {"error": str(e), "name": ALL_PRICES.get(t, t)}
    return results


# ---------------------------------------------------------------------------
# Display — Text
# ---------------------------------------------------------------------------

_MONTH_CODE = {1:"F",2:"G",3:"H",4:"J",5:"K",6:"M",7:"N",8:"Q",9:"U",10:"V",11:"X",12:"Z"}


_CODE_FOR_MONTH = {"jan":"F","feb":"G","mar":"H","apr":"J","may":"K","jun":"M",
                   "jul":"N","aug":"Q","sep":"U","oct":"V","nov":"X","dec":"Z"}


def _dated_symbol(ticker, month_label):
    """'CL=F' + 'Oct 2026' -> 'CLV26'. None when either input cannot support it."""
    if not month_label or "?" in str(month_label):
        return None
    try:
        mon, yr = str(month_label).split()
        code = _CODE_FOR_MONTH[mon.lower()[:3]]
    except (ValueError, KeyError):
        return None
    root = str(ticker).upper().replace("=F", "").split(".")[0]
    if _BARE_DATED_RE.match(root):
        root = root[:-3]
    if not root:
        return None
    return f"{root}{code}{str(yr)[-2:]}"


def _probe_number(value):
    """Finite vendor number, or None. Zero/negative prices remain valid."""
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        return None
    try:
        number = float(value)
    except (ValueError, OverflowError):
        return None
    return number if math.isfinite(number) else None


def _probe_timestamp(value):
    """A usable quote timestamp is a positive integral epoch-second value."""
    number = _probe_number(value)
    if number is None or number <= 0:
        return None
    # Validate the original representation: float("1000000.00000000001")
    # rounds away its fractional part before an is_integer() check can see it.
    exact = Decimal(str(value))
    return int(exact) if exact == exact.to_integral_value() else None


def _probe_symbol_issue(metadata, requested):
    """Only case and surrounding whitespace are known equivalent here."""
    symbol = metadata.get("symbol")
    if not isinstance(symbol, str) or not symbol.strip():
        return "metadata-symbol-missing"
    if symbol.strip().upper() != requested.upper():
        return f"metadata-symbol-mismatch:asked {requested!r}, metadata says {symbol!r}"
    return None


def contract_probe(root, horizon=5, exchange="NYM"):
    """Which dated contract is a continuous ticker tracking? WITH the control.

    For roots whose vendor name carries the month (CL, HO, RB, ...) you never need
    this -- `contract_identity` answers for free. It exists for the case that has
    no free answer: BRENT, whose shortName truncates identically for every month.

    Method, and the order matters:
      1. Fetch `horizon` dated contracts ahead.
      2. ⛔ NEGATIVE CONTROL FIRST (L386's mandatory half): the candidates must
         return DISTINCT prices. If two or more agree, the resolver may be
         collapsing months onto one series and a price match proves nothing --
         REFUSE, do not answer.
      3. Only then, match the continuous price. Exactly one match => identified.
         Zero or several => refuse, and say which.

    Returns a dict always carrying `verdict`: IDENTIFIED | REFUSED-<reason>.
    Never guesses. Costs `horizon`+1 network calls, which is why the free path
    does not call it.
    """
    import yfinance as yf
    root = str(root).upper().replace("=F", "")
    cont = f"{root}=F"
    # ⛔ ROUND BOTH SIDES IDENTICALLY. The first version rounded the CANDIDATE to
    # 4dp and left the CONTINUOUS raw, then compared them with a strict `< 1e-6`.
    # On observed data the vendor returns clean <=4dp decimals so the rounding is a
    # no-op and the test behaves as intended (measured: delta 0.0 across 7 roots) --
    # but any root quoted to >4dp shifts one side by up to 5e-5, FIFTY TIMES the
    # tolerance, and the TRUE contract would then fail to match and silently
    # downgrade to a refusal. Mechanism unguarded, trigger unobserved: the same
    # posture as the month-regex defect, and fixed the same way.
    _q = lambda x: round(x, 4)
    try:
        cmd = yf.Ticker(cont).history_metadata
        symbol_issue = _probe_symbol_issue(cmd, cont)
        if symbol_issue:
            return {"verdict": f"REFUSED-continuous-{symbol_issue}", "root": root}
        cont_px = cmd.get("regularMarketPrice")
        cont_t = _probe_timestamp(cmd.get("regularMarketTime"))
    except Exception as e:
        return {"verdict": f"REFUSED-continuous-unreadable:{type(e).__name__}", "root": root}
    if cont_px is None:
        return {"verdict": "REFUSED-continuous-has-no-price", "root": root}
    cont_px = _probe_number(cont_px)
    if cont_px is None:
        return {"verdict": "REFUSED-continuous-invalid-price", "root": root}
    if cont_t is None:
        return {"verdict": "REFUSED-continuous-invalid-timestamp", "root": root,
                "retryable": True}
    cont_px = _q(cont_px)

    now = time.localtime()
    cands, times, dropped, attempted = {}, {}, {}, []
    y, m = now.tm_year, now.tm_mon
    for _ in range(max(1, int(horizon))):
        sym = f"{root}{_MONTH_CODE[m]}{str(y)[-2:]}.{exchange}"
        attempted.append(sym)
        try:
            cm = yf.Ticker(sym).history_metadata
            symbol_issue = _probe_symbol_issue(cm, sym)
            raw_px = cm.get("regularMarketPrice")
            px, tt = _probe_number(raw_px), _probe_timestamp(cm.get("regularMarketTime"))
            if symbol_issue:
                dropped[sym] = symbol_issue
                px = None
            elif px is None:
                dropped[sym] = "no-price-returned" if raw_px is None else "invalid-price"
        except Exception as e:
            px, tt = None, None
            dropped[sym] = type(e).__name__
        if px is not None:
            cands[sym] = _q(px)
            times[sym] = tt
        elif sym not in dropped:
            # An expired or non-existent month drops out correctly; a TRANSIENT
            # failure drops out identically and shrinks the control set with no
            # tell. Record which, so a thin control is distinguishable from a
            # genuinely short curve.
            dropped[sym] = "no-price-returned"
        m += 1
        if m > 12:
            m, y = 1, y + 1

    # `attempted` beside `dropped`: the result showed which candidates were
    # OBTAINED, never which were tried and lost, so a transient failure on the
    # TRACKED slot produced a plain no-match refusal with no tell. ⚠️ The loop
    # starts at the current calendar month, so for a root already rolled past it
    # the first slot is always a wasted call on an expired contract -- visible
    # here rather than fixed, because skipping it would encode a roll assumption.
    ages = {k: (abs(v - cont_t) if v is not None else None)
            for k, v in times.items()}
    base = {"root": root, "continuous": cont, "continuous_price": cont_px,
            "continuous_time": cont_t, "candidates": cands,
            "candidate_times": times, "candidate_age_s": ages,
            "attempted": attempted, "dropped": dropped}

    if len(cands) < 2:
        return dict(base, verdict="REFUSED-too-few-candidates-for-a-control")
    if len(set(cands.values())) != len(cands):
        # Two dated months quoting the same price: cannot distinguish a real
        # resolution from a resolver that collapses everything onto one series.
        return dict(base, verdict="REFUSED-negative-control-failed-duplicate-prices")

    # ⛔ THE CONTROL TESTS DISTINCTNESS, NOT FRESHNESS -- and a frozen print from a
    # thin back-month contract is still DISTINCT. Its stated purpose (rule out a
    # resolver artefact) is met; its implied purpose (that the comparison set is a
    # valid basis) is not. Say which, rather than emitting a bare pass.
    # ⚠️⚠️ STALE_S IS UNCALIBRATED AND IT IS LOAD-BEARING FOR EXACTLY THE ONE ROOT
    # WITH NO FALLBACK. The review gave the PROPERTY ("materially older"); the
    # number is mine and rests on nothing. Set too tight, BZ refuses on every
    # quiet afternoon and desks lose the only Brent identity they have; too loose
    # and a frozen leg passes the control again. It also has no natural scale --
    # a back-month's staleness is measured against a continuous that reprices
    # every second, so any fixed second-count encodes a liquidity assumption that
    # differs per root and per session.
    # ⇒ MITIGATION, not a fix: `candidate_age_s` reports the OBSERVED age of every
    # candidate unconditionally, so a consumer can judge without trusting this
    # constant, and the label below is advisory beside a measurement rather than
    # a verdict standing alone. Calibration needs BZ observed in the last hour
    # before a close and overnight -- NOT at midday, which is when it first fired.
    STALE_S = 900  # UNCALIBRATED -- see above; DOCKET row owns the calibration
    stale = [k for k, v in times.items()
             if cont_t and v and abs(int(v) - int(cont_t)) > STALE_S]
    control = "passed-distinct-prices" if not stale else \
              f"passed-distinct-prices-but-stale-candidates:{stale}"
    unknown_times = [k for k, v in times.items() if v is None]
    if unknown_times:
        control += f";unknown-candidate-times:{unknown_times}"

    hits = [k for k, v in cands.items() if abs(v - cont_px) < 1e-6]
    if len(hits) == 1 and times[hits[0]] is None:
        return dict(base, verdict="REFUSED-match-with-invalid-timestamp",
                    would_have_matched=hits[0], control=control, retryable=True,
                    matched_leg_age_s=None)
    # ⛔⛔ STALENESS OF THE **MATCHED** LEG WITHHOLDS; STALENESS OF ANY OTHER LEG IS
    # ADVISORY. The first version conflated them and returned IDENTIFIED with the
    # matched leg arbitrarily stale -- an external reviewer reproduced it with an
    # isolated fixture at 10,000 s and I reproduced that here before changing
    # anything.
    # THE DISTINCTION, which is the whole of it: a match between the continuous's
    # CURRENT price and a candidate's price from hours ago is a COINCIDENCE CLAIM,
    # not an identification -- the two sides were never observed at compatible
    # times. A stale NON-matched back month only weakens the control set; the
    # match itself was still struck on fresh data.
    # ⚠️ This also shrinks what STALE_S decides, in the right direction: the front
    # month tracks the continuous and is normally fresh (BZX26 age 0 live), so a
    # tighter threshold does NOT make Brent refuse on a quiet afternoon -- it bites
    # only when the FRONT month itself goes stale, which is rarer and means more.
    if len(hits) == 1 and hits[0] in stale:
        return dict(base, verdict="REFUSED-match-on-stale-candidate",
                    would_have_matched=hits[0], control=control, retryable=True,
                    matched_leg_age_s=ages.get(hits[0]))
    if len(hits) == 1:
        # ⚠️21: two independent answers to one question, previously never joined.
        # The free name-parse and this price-match reach a contract by COMPLETELY
        # different routes, so when both exist their agreement is the strongest
        # available evidence the design is right -- and it was being discarded.
        # (It is free only for roots whose name carries a month, i.e. not Brent,
        # which is the root this function exists for; that is why it is a
        # cross-check and not the mechanism.)
        name_lab, _ = contract_identity(cmd)
        name_sym = _dated_symbol(cont, name_lab) if name_lab else None
        if name_sym and not hits[0].upper().startswith(name_sym.upper()):
            return dict(base, verdict="REFUSED-disagrees-with-vendor-name",
                        tracking_by_price=hits[0], tracking_by_name=name_sym,
                        control=control)
        return dict(base, verdict="IDENTIFIED", tracking=hits[0], control=control,
                    cross_check=(f"agrees-with-vendor-name:{name_sym}" if name_sym
                                 else "no-vendor-name-to-compare"))
    if hits:
        return dict(base, verdict="REFUSED-multiple-price-match", control=control)
    # ⛔ ZERO HITS IS TWO DIFFERENT FACTS AND THE VENDOR SUPPLIES THE DISCRIMINATOR.
    # The continuous leg and the candidates are fetched in SEPARATE sequential
    # requests, so they can carry different observation times -- and a timing miss
    # is RETRYABLE while a real no-match is STRUCTURAL. `regularMarketTime` is
    # present on both sides of every comparison (measured: dt=0 on CL/BZ/HO) and
    # was never read, so a refusal reported the vendor's verdict when it may have
    # been reporting the clock. Same shape as the price/identity endpoint split,
    # one level down.
    if cont_t and times and any(
        v and abs(int(v) - int(cont_t)) > STALE_S for v in times.values()
    ):
        return dict(base, verdict="REFUSED-prices-observed-at-different-times",
                    control=control, retryable=True)
    return dict(base, verdict="REFUSED-no-price-match", control=control,
                retryable=False)


# ---------------------------------------------------------------------------
# Futures SESSION of the last daily bar (DOCKET L462, 2026-09-29; BRENT 9/23 §2).
#
# WHY: after the CME Globex evening open (~18:00 ET) the vendor's daily series
# for a futures contract shows a bar LABELLED WITH TODAY'S DATE that holds the
# NEXT trade date's evening session; the completed session's settle bar is gone
# until the vendor re-labels later. `asof` then reads today, the dashboard shows
# [today] with no stale mark, and change_pct runs against
# regularMarketPreviousClose, which at that moment is the settle BEFORE the
# overwritten one -- two sessions in one "day-change" (9/23 20:47 ET: $102.38
# "[9/23]" was the 9/24 evening session vs the 9/22 settle; a 🟡→🔴 zone change
# printed on it).
#
# The vendor's own session metadata cannot help: `currentTradingPeriod.regular`
# for .NYM is 00:00→23:59 ET (a calendar day) with zero-width pre/post
# (measured 2026-09-29 12:13 ET). The one free field carrying the TIME of the
# quote is `regularMarketTime` (history_metadata) -- the detector's key.
#
# ⚠️ EXCHANGE-HOURS ASSUMPTION, stated: CME Globex energy/metals trade date T
# runs 18:00 ET (T-1) → 17:00 ET (T) with a 60-minute break. A last trade at or
# after 17:00 ET on the bar's own date belongs to the NEXT trade date. Grains
# (CBOT, 20:00 ET open) and other products are UNVERIFIED for this cutoff; a
# wrong cutoff there mislabels a day bar as evening (loud), never the reverse
# silently -- except a product whose evening opens BEFORE 17:00 ET, which would
# read `day`; none is on the dashboard today.
#
# ⚠️ TWO ENDPOINTS: the price is fast_info (quote), the time is history_metadata
# (chart). L557 joins them by requiring regularMarketPrice to equal the quote;
# a missing or mismatched chart price is unverified and the change is withheld.
#
# Fail-safe direction (same as L409): the PRICE is never nulled; only the
# CHANGE is withheld, because the change IS the defect. Missing or unparseable
# inputs classify as `unverified` with the reason -- never a silent `day`.
# ---------------------------------------------------------------------------
_DAY_SESSION_CLOSE_ET = (17, 0, 0)   # CME Globex energy/metals; see the header above
# L925 open half (2026-11-08): a `day` bar dated today whose last trade is older than
# this is marked "old" -- a frozen feed must not print as a live quote all afternoon.
# Above the 29.1-minute live worst case and the ~10-minute median measured 2026-11-05.
_DAY_AGE_LIMIT_MIN = 45


def _next_session_date(d):
    """Next weekday after `d` not in US_MARKET_HOLIDAYS. ⚠️ The table is NYSE's; a
    CME-only session on an NYSE holiday would be skipped here (stated basis)."""
    n = d + timedelta(days=1)
    while n.weekday() >= 5 or n.isoformat() in US_MARKET_HOLIDAYS:
        n += timedelta(days=1)
    return n


def _prev_session_date(d):
    n = d - timedelta(days=1)
    while n.weekday() >= 5 or n.isoformat() in US_MARKET_HOLIDAYS:
        n -= timedelta(days=1)
    return n


# L1359: the two previous closes must agree to within this share of the chart figure.
# Tight on purpose: a false alarm withholds a true change (loud), a miss prints a
# change across two delivery months (silent). Measured 2026-12-04 on ten tickers: the
# figures are equal off a roll and 2.9% (Brent) and 3.3% (corn) apart on one.
_ROLL_PREV_TOL = 0.0001
_VENDOR_SYMBOL_RE = re.compile(r"[A-Z0-9][A-Z0-9.=\-]{0,19}")


def _quote_prev_close(tk):
    """(previous close, underlying symbol, reason) from the vendor's QUOTE endpoint
    (`Ticker.info`), which is not the chart series `fast_info` reads. Never raises:
    a failure returns (None, None, why)."""
    try:
        q = tk.info
        value = q.get("regularMarketPreviousClose")
        und = q.get("underlyingSymbol")
    except Exception as e:
        return None, None, f"quote endpoint failed ({type(e).__name__})"
    und = und.upper() if isinstance(und, str) and _VENDOR_SYMBOL_RE.fullmatch(und.upper()) else None
    return value, und, None


def roll_prev_check(chart_prev, quote_prev, underlying=None, reason=None, tol=_ROLL_PREV_TOL):
    """Decide whether a future's day-change may be published (L1359).

    chart_prev is the figure the change was computed from; quote_prev is the quote
    endpoint's. Returns state in {agree, disagree, unavailable}, withhold (bool),
    prev_quote (float or None) and basis (the withheld reason, or None). Only
    `agree` publishes. A figure that is missing or not a positive finite number is
    `unavailable`, never agreement."""
    def _num(v):
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            return None
        v = float(v)
        return v if math.isfinite(v) and v > 0 else None

    c, q = _num(chart_prev), _num(quote_prev)
    if c is None or q is None:
        why = reason or ("quote endpoint gave no usable previous close" if c is not None
                         else "chart previous close unusable")
        return {"state": "unavailable", "withhold": True, "prev_quote": q,
                "basis": (f"withheld: roll check could not run ({why}); the previous close is not confirmed "
                          "against the quote endpoint, so a change across two delivery months is not ruled out")}
    apart = abs(q - c) / c
    if abs(q - c) <= tol * c * (1 + 1e-9):      # the boundary itself agrees; the 1e-9 is float slack only
        return {"state": "agree", "withhold": False, "prev_quote": q, "basis": None}
    named = f"; the vendor names the underlying {underlying} (unverified)" if underlying else ""
    return {"state": "disagree", "withhold": True, "prev_quote": q,
            "basis": (f"withheld: previous closes disagree (chart series {c:g}, quote endpoint {q:g}, "
                      f"{apart:.2%} apart). On a continuous ticker that is the mark of a contract roll: the price "
                      f"is one delivery month and the chart's previous close another. On a dated contract it is "
                      f"a thin last trade against a settlement. Quote the dated contract for a day-change{named}")}


def _chart_rounding_join(quote, chart):
    """True only when `chart` is `quote` rounded to the decimals `chart` itself prints.

    Limits (acceptance: PROME/tools/tests/ACCEPTANCE_fetch_price_join_rounding_L1451_2026-12-04.md):
    the chart price must print 3 to 12 decimals (so a price that merely lands on a round number,
    7295 against 7294.75, is never read as a rounding); the gap may not exceed half a unit in its
    last printed decimal, nor 1 part in 100,000 of the price (keeps out a low-priced, fine-tick
    contract: 6E 1.08205 against 1.082). Only the chart side may be the coarse one. A real
    difference smaller than those limits cannot be told from rounding and joins."""
    text = repr(float(chart))
    if "e" in text or "E" in text or "." not in text:
        return False
    decimals = len(text.split(".", 1)[1])
    if decimals < 3 or decimals > 12:
        return False
    gap = abs(quote - chart)
    half_unit = 0.5 * 10.0 ** (-decimals)
    return gap <= half_unit * (1 + 1e-6) and gap <= 1e-5 * abs(chart)


def futures_bar_session(md, asof, prev_asof, quote_price=None, now=None):
    """Classify a futures bar only when its quote and chart observations cohere.

    Returns a dict: session ∈ {day, evening-next-session, non-session-date,
    unverified} · trade_date (ISO or None) · session_basis (the rule and the
    timestamps it was decided from) · withhold (bool: the day-change must not be
    published) · change_basis (what the change is, or why it is withheld).
    Precedence: non-session-date > re-labelled/evening > day. A `day` bar whose
    PRIOR bar is not the expected prior session still withholds the change
    (overnight window: the T-1 settle bar may not be restored yet).
    L925: every decided row also carries last_trade_age_min (fetch clock minus last
    trade, `now` = epoch seconds, default time.time()); a `day` bar dated today
    with an age over _DAY_AGE_LIMIT_MIN carries age_flag True."""
    from datetime import datetime as _dt, timezone as _tz
    from zoneinfo import ZoneInfo
    md = md or {}

    def _unverified(reason):
        return {"session": "unverified", "trade_date": None,
                "session_basis": f"unverified: {reason}",
                "withhold": True, "change_basis": f"withheld: session unverified ({reason})"}

    if not asof:
        return _unverified("bar date (asof) unavailable")
    try:
        asof_d = date.fromisoformat(str(asof))
    except (TypeError, ValueError):
        return _unverified(f"bar date {asof!r} unparseable")
    rmt = md.get("regularMarketTime")
    if isinstance(rmt, bool):
        return _unverified("regularMarketTime is boolean, not an epoch")
    try:
        rmt_i = int(rmt)
    except (TypeError, ValueError, OverflowError):
        return _unverified("regularMarketTime missing or invalid in history_metadata")
    if rmt_i <= 0:
        return _unverified(f"regularMarketTime {rmt_i} is not a positive epoch")
    chart_price = md.get("regularMarketPrice")
    if isinstance(chart_price, bool) or quote_price is None:
        return _unverified("quote/chart price join unavailable (boolean chart price or missing quote price)")
    try:
        quote_price_f = float(quote_price)
        chart_price_f = float(chart_price)
    except (TypeError, ValueError):
        return _unverified("quote/chart price join unavailable (nonnumeric price)")
    if not math.isfinite(quote_price_f) or not math.isfinite(chart_price_f):
        return _unverified("quote/chart price join unavailable (nonfinite price)")
    # 2e-7: the vendor serves fast_info through single precision (94.19999694824219 for 94.2),
    # half-ulp <= 6e-8; far below any tick. 1e-9 refused every named future (DOCKET row 920).
    join_note = ""
    if not math.isclose(quote_price_f, chart_price_f, rel_tol=2e-7, abs_tol=1e-9):
        # DOCKET line 1451: the chart endpoint prints fewer decimals than some contracts trade in
        # (ZN 105.921875 -> 105.922, SR3 95.7125 -> 95.713). Join when the chart price is the quote
        # rounded to the chart price's own printed decimals; see _chart_rounding_join for the limits.
        if not _chart_rounding_join(quote_price_f, chart_price_f):
            return _unverified(
                f"quote/chart price mismatch: fast_info {quote_price_f} vs history_metadata {chart_price_f}"
            )
        join_note = (f"; price join within the chart endpoint's rounding "
                     f"(fast_info {quote_price_f} vs history_metadata {chart_price_f})")
    tzname = md.get("exchangeTimezoneName")
    tzinfo, tz_basis = None, None
    if tzname:
        try:
            from zoneinfo import ZoneInfo
            tzinfo, tz_basis = ZoneInfo(str(tzname)), str(tzname)
        except Exception:
            tzinfo = None
    if tzinfo is None:
        gmt = md.get("gmtoffset")
        try:
            tzinfo, tz_basis = _tz(timedelta(seconds=int(gmt))), f"gmtoffset {int(gmt)}s"
        except (TypeError, ValueError):
            return _unverified(f"timezone unresolvable (exchangeTimezoneName {tzname!r}, gmtoffset {gmt!r})")
    try:
        local = _dt.fromtimestamp(rmt_i, tzinfo).astimezone(ZoneInfo("America/New_York"))
    except (OverflowError, OSError, ValueError) as te:
        # e.g. a millisecond epoch: 'year 58699 is out of range' must NOT escape into
        # price_fetch's history-failure branch, whose stated cause would be false.
        return _unverified(f"regularMarketTime {rmt_i} not a usable epoch ({type(te).__name__})")
    lt_date = local.date()
    now_s = time.time() if now is None else float(now)
    age_min = round((now_s - rmt_i) / 60.0, 1)
    now_et = _dt.fromtimestamp(now_s, ZoneInfo("America/New_York"))
    # Only while the clock is before the day-session close on the bar date: after 17:00
    # the bar is final (Friday, holiday eve) or in the daily halt, and an old last trade
    # is not a frozen feed (counterexample read 2026-11-08, ❌1).
    in_session = now_et.date() == asof_d and (now_et.hour, now_et.minute, now_et.second) < _DAY_SESSION_CLOSE_ET

    def _aged(res):
        res["last_trade_age_min"] = age_min
        res["age_flag"] = bool(res["session"] == "day" and in_session
                               and age_min > _DAY_AGE_LIMIT_MIN)
        return res
    basis = (f"last trade {local.strftime('%Y-%m-%d %H:%M:%S')} [America/New_York; source {tz_basis}] vs bar {asof}; "
             f"quote/chart price joined at {quote_price_f}{join_note}; day-session close "
             f"{_DAY_SESSION_CLOSE_ET[0]:02d}:{_DAY_SESSION_CLOSE_ET[1]:02d} ET assumed (CME Globex energy/metals)")
    withheld_eve = ("withheld: evening bar spans two sessions — regularMarketPreviousClose is the settle "
                    "BEFORE the overwritten session")
    if asof_d.weekday() >= 5 or asof_d.isoformat() in US_MARKET_HOLIDAYS:
        return _aged({"session": "non-session-date", "trade_date": _next_session_date(asof_d).isoformat(),
                "session_basis": f"bar dated a non-session day; {basis}",
                "withhold": True, "change_basis": "withheld: bar is dated a non-session day"})
    if lt_date < asof_d:
        if (local.hour, local.minute, local.second) >= _DAY_SESSION_CLOSE_ET \
                and _next_session_date(lt_date) == asof_d:
            return _aged({"session": "evening-next-session", "trade_date": asof_d.isoformat(),
                    "session_basis": f"last trade is the immediately preceding evening for the bar date; {basis}",
                    "withhold": True, "change_basis": withheld_eve})
        return _unverified(
            f"last trade {local.isoformat()} is stale or mismatched for bar {asof}: "
            "not the immediately preceding evening session"
        )
    if lt_date == asof_d and (local.hour, local.minute, local.second) >= _DAY_SESSION_CLOSE_ET:
        return _aged({"session": "evening-next-session", "trade_date": _next_session_date(asof_d).isoformat(),
                "session_basis": f"last trade at/after the day-session close on the bar date; {basis}",
                "withhold": True, "change_basis": withheld_eve})
    if lt_date > asof_d:
        return _unverified(f"last trade {lt_date} is AFTER the bar date {asof} — quote and chart endpoints disagree")
    # day session — check the PRIOR bar is the expected prior session (overnight overwrite window)
    expected_prev = _prev_session_date(asof_d).isoformat()
    if prev_asof != expected_prev:
        if prev_asof is None:
            relation = "absent"
        else:
            relation = "newer than expected" if str(prev_asof) > expected_prev else "older than expected"
        return _aged({"session": "day", "trade_date": asof_d.isoformat(),
                "session_basis": f"day session; {basis}",
                "withhold": True,
                "change_basis": (f"withheld: prior bar {prev_asof!r} is {relation}; expected {expected_prev} "
                                 "(NYSE holiday table basis)")})
    return _aged({"session": "day", "trade_date": asof_d.isoformat(),
            "session_basis": f"day session; {basis}",
            "withhold": False, "change_basis": f"regularMarketPreviousClose (prior bar {prev_asof})"})


def _session_stamp(d, asof, today, ticker=None):
    """As-of stamp for a price row. Futures rows carry the L462 session mark; the
    plain / ⚠stale / date? forms are unchanged for everything else and for rows
    cached before the session field existed."""
    sess = d.get("session")
    if sess is None and ticker is not None and _row_is_future(d, ticker):
        # condition E: a futures row cached before the session field existed is
        # never rendered as a verified day bar (price cache TTL is 120 s).
        return f"{asof or 'date?'}⚠pre-fix"
    if sess == "evening-next-session":
        stamp = f"{str(asof)[5:]}⚠eve→{str(d.get('trade_date'))[5:]}"
        if str(asof) != today and not (
                str(asof) == str(d.get("trade_date")) and str(asof) > today):
            stamp += " ⚠stale"
        return stamp
    if sess == "non-session-date":
        return f"{str(asof)[5:]}⚠non-session"
    if sess == "unverified":
        return f"{asof or 'date?'}⚠unverif"
    old = f"⚠{math.ceil(d.get('last_trade_age_min') or 0)}m old" if (sess == "day" and d.get("age_flag")) else ""
    if sess == "day" and d.get("change_pct") is None and str(d.get("change_basis", "")).startswith("withheld"):
        mark = "⚠roll?" if d.get("roll_check") in ("disagree", "unavailable") else "⚠gap"
        return f"{asof}{mark}" + (f" {old}" if old else "") + (" ⚠stale" if str(asof) != today else "")
    if old:
        return f"{asof} {old}" + ("" if str(asof) == today else " ⚠stale")
    return "date?" if asof is None else (asof if asof == today else f"{asof} ⚠stale")


def _row_is_future(d, ticker):
    """Futures-ness of a result row: the vendor-derived flag when present, else the
    ticker guess (rows cached before `is_future` existed)."""
    if "is_future" in d:
        return bool(d["is_future"])
    return _looks_like_future(ticker) or str(d.get("instrument_type") or "").upper().startswith("FUTURE")


def _session_note(d, ticker=None):
    """One trailing line under a futures row whose day-change is withheld, whose
    session is unverified, or which predates the session field (E); None otherwise
    (equities and verified day bars add no line)."""
    sess = d.get("session")
    if sess is None:
        if ticker is not None and _row_is_future(d, ticker):
            return "pre-L462 cache entry (no session field) — re-pull with --no-cache; the day-change is unverified"
        return None
    age_line = None
    if sess == "day" and d.get("age_flag"):
        age_line = (f"last trade {d.get('last_trade_age_min')} min old at fetch on a bar dated today "
                    f"(limit {_DAY_AGE_LIMIT_MIN} min): the vendor feed may be frozen — not a live quote")
    if sess != "day" or (d.get("change_pct") is None and str(d.get("change_basis", "")).startswith("withheld")):
        gap = f"{sess}: {d.get('change_basis')} · {d.get('session_basis')}"
        return f"{gap}\n{'':<15}⚠ {age_line}" if age_line else gap
    return age_line


def _looks_like_future(ticker):
    """Cheap syntactic check used ONLY to decide whether a MISSING identity field
    deserves a warning line. Never used to assert a month — that is
    contract_identity's job, from vendor data (acceptance condition 3)."""
    t = str(ticker).upper()
    # .CMX (COMEX: gold/silver/copper), .CBT (CBOT: grains/Treasuries) and .NYB
    # were MISSING, and a bare dated symbol was not recognised either -- so a
    # GCZ26.CMX row with no identity field rendered bare, identical to an equity,
    # and the UNRESOLVED warning that is the whole point of this branch never
    # fired for COMEX or CBOT.
    if _BARE_DATED_RE.match(t):
        return True
    return t.endswith("=F") or any(
        t.endswith(sfx) for sfx in (".NYM", ".CME", ".ICE", ".CMX", ".CBT", ".NYB")
    )


def _price_decimals(t, value):
    """L925: a futures quote under $20 keeps 4 decimals (HO 4.3359 is not 4.34); else 2."""
    return 4 if value is not None and value < 20 and _looks_like_future(t) else 2


def display_prices(results, labels=None):
    # Volume is the LAST column (added 2026-09-11): the rendered table is a parser contract for consumers
    # (PAT-069) — Ticker · Name · Price · Change · As-of keep their positions; a trailing column is additive.
    print(f"\n {'Ticker':<10} {'Name':<22} {'Price':>10} {'Change':>10} {'As-of':>18} {'Volume':>13}")
    print(f" {'-'*87}")

    today = time.strftime("%Y-%m-%d")
    for t, d in results.items():
        if "error" in d:
            print(f" {t:<10} {d.get('name','')[:21]:<22} {'ERROR':>10} {str(d['error'])[:30]}")
            continue
        name = d.get("name", (labels or {}).get(t, ""))[:21]
        p = f"${d['price']:,.{_price_decimals(t, d['price'])}f}" if d["price"] < 1000 else f"{d['price']:,.2f}"
        chg = f"{d['change_pct']:+.2f}%" if d.get("change_pct") is not None else "N/A"
        asof = d.get("asof")
        stamp = _session_stamp(d, asof, today, t)   # L462: futures session mark; others unchanged
        vol = d.get("volume")  # cached dicts from before 2026-09-11 carry no volume key
        vs = f"{vol:,}" if isinstance(vol, int) else "—"
        print(f" {t:<10} {name:<22} {p:>10} {chg:>10} {stamp:>18} {vs:>13}")
        note = _session_note(d, t)
        if note:
            print(f" {'':<10} └─ ⚠ {note}")
        # CONTRACT line (2026-09-14). ⚠️ THE ORIGINAL NOTE HERE REASONED ABOUT THE
        # WRONG AXIS: it said "the columns are a parser contract and none moved",
        # which is true and beside the point — this change adds ROWS, and a
        # line-oriented consumer would see interleaved non-data lines. Verified no
        # consumer parses this stdout (only the README documents it), so the risk
        # is nil today; the claim, not the code, was the defect. Futures only, so
        # equities/indices/FX render exactly as before. A futures row that
        # cannot state its month says UNKNOWN and why: silence would read as
        # "no roll hazard here", which is the failure this exists to stop.
        # ⚠️ "contract_basis" absent = a pre-2026-09-14 CACHE entry, not a
        # vendor silence. Those are different facts and must not render alike.
        # Renderability is decided by the TICKER or the VENDOR'S OWN TYPE — never
        # by whether identity parsing succeeded. Deciding it from `contract_basis`
        # meant a futures row the vendor mislabels (CT=F -> 'ALTSYMBOL', null
        # shortName) rendered SILENT, identical to an equity, which is exactly the
        # "no roll hazard here" reading this line exists to prevent.
        # Prefer the flag derived at FETCH time from the vendor's own answer;
        # fall back to the string guess only for entries cached before it existed.
        is_future = d["is_future"] if "is_future" in d else (
            _looks_like_future(t)
            or str(d.get("instrument_type") or "").upper().startswith("FUTURE")
        )
        if is_future:
            if "contract_basis" in d:
                month = d.get("contract_month")
                shown = month if month else f"UNKNOWN ({d['contract_basis']})"
                if d.get("contract_symbol"):
                    shown = f"{shown} ({d['contract_symbol']})"
                extra = f"  [resolved as {d['resolved_symbol']}]" if d.get("resolved_symbol") else ""
                print(f" {'':<10} └─ contract: {shown}{extra}")
            else:
                # Key ABSENT now means exactly one thing: an entry cached before
                # this field existed. Every live path sets it, success or failure.
                print(f" {'':<10} └─ contract: UNRESOLVED (entry cached before 2026-09-14 — clear .cache to re-pull)")
    if any("error" not in d and _looks_like_future(t) for t, d in results.items()):
        print(" ⚠ vendor futures quotes run about 10 minutes behind (median, measured 2026-11-05, L925)")


def display_fred(series_id, label, obs):
    if obs and "error" in obs[0]:
        print(f" {label}: ERROR — {obs[0]['error']}")
        return

    latest = obs[0] if obs else None
    if not latest:
        print(f" {label}: NO DATA")
        return

    val = latest["value"]
    try:
        num = float(val)
        if num > 10000:
            formatted = f"{num:,.0f}"
        elif num > 100:
            formatted = f"{num:,.1f}"
        else:
            formatted = f"{num}"
    except ValueError:
        formatted = val

    print(f" {label:<25} {formatted:>12} ({latest['date']})")

    if len(obs) > 1:
        for o in obs[1:]:
            v = o["value"]
            try:
                n = float(v)
                if n > 10000:
                    v = f"{n:,.0f}"
                elif n > 100:
                    v = f"{n:,.1f}"
            except ValueError:
                pass
            print(f" {'':25} {v:>12} ({o['date']})")


def display_history(results):
    for t, d in results.items():
        if "error" in d:
            print(f"\n {t} ({d.get('name', '')}): ERROR — {d['error']}")
            if d.get("null_bars"):
                print(f"   null bars: {', '.join(d['null_bars'])}")
            continue
        chg = f"{d.get('period_change_pct', 0):+.2f}%" if d.get("period_change_pct") is not None else "N/A"
        print(f"\n {t} ({d['name']}) — {d['days']}d range: ${d['low']} – ${d['high']} Period: {chg}")
        print(f" {'Date':<14} {'Close':>10} {'Volume':>14}")
        print(f" {'-'*40}")
        # Rows are chronological — show the NEWEST 10 (until 2026-08-13 this
        # sliced [:10], showing the OLDEST 10 while claiming most-recent)
        if d["days"] > 10:
            print(f" ... ({d['days'] - 10} older rows)")
        for row in d["history"][-10:]:
            vol = f"{row['volume']:,}" if row["volume"] else "—"
            print(f" {row['date']:<14} ${row['close']:>9,.2f} {vol:>14}")
        if d.get("null_bars") or d.get("missing_sessions"):
            print(f" ⚠️  INCOMPLETE SERIES — a dropped session is invisible in the rows above;")
            print(f"     do NOT compute max/streak/ever-happened claims off this pull.")
            if d.get("null_bars"):
                print(f"     null bars (returned without a close): {', '.join(d['null_bars'])}")
            if d.get("missing_sessions"):
                print(f"     missing sessions (weekday, no bar, not a holiday): {', '.join(d['missing_sessions'])}")
        elif d.get("holiday_gaps"):
            print(f" (gaps {', '.join(d['holiday_gaps'])} = US market holidays — expected)")


def display_snapshot(price_results, fred_data):
    """One compact line per item — designed for quick agent consumption."""
    print(f"\n === MARKET SNAPSHOT ({time.strftime('%Y-%m-%d %H:%M ET')}) ===\n")
    today = time.strftime("%Y-%m-%d")
    for t, d in price_results.items():
        if "error" in d:
            print(f" {t:<10} {d.get('name',''):<20} ERROR")
            continue
        chg = f"{d['change_pct']:+.2f}%" if d.get("change_pct") is not None else ""
        # As-of stamp added 8/17 (SFG sweep) — same convention as display_prices:
        # today's date plain, an older bar ⚠stale, unverifiable "date?".
        asof = d.get("asof")
        stamp = _session_stamp(d, asof, today, t)   # L462
        print(f" {t:<10} {d.get('name',''):<20} ${d['price']:<10,.2f} {chg:>8} {stamp}")
        note = _session_note(d, t)
        if note:
            print(f" {'':<10} └─ ⚠ {note}")

    print()
    for sid, label in ALL_FRED.items():
        obs = fred_data.get(sid, [])
        if not obs or "error" in obs[0]:
            print(f" {label:<25} ERROR")
            continue
        val = obs[0]["value"]
        try:
            num = float(val)
            if num > 10000:
                val = f"{num:,.0f}"
            elif num > 100:
                val = f"{num:,.1f}"
        except ValueError:
            pass
        print(f" {label:<25} {val:>12} ({obs[0]['date']})")


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------

# Bare index names → Yahoo caret symbols. Without this, `price MOVE` resolves
# to an unrelated equity and returns a plausible WRONG number (~$11) instead of
# the MOVE index (~74) — found live by the 2026-07-30 FORGE audit (H1). The
# other bare index names error loudly (safe); MOVE is the one silent trap.
INDEX_ALIASES = {
    "MOVE": "^MOVE", "VIX": "^VIX", "VIX3M": "^VIX3M", "VIX6M": "^VIX6M",
    "VVIX": "^VVIX", "OVX": "^OVX", "SKEW": "^SKEW", "SPX": "^GSPC",
    "GSPC": "^GSPC", "NDX": "^NDX", "TNX": "^TNX", "N225": "^N225",
    # Retired equity tickers → the live listing. The vendor's PSKY (Paramount
    # Skydance) series is frozen: last bar dated 2026-10-22, $9.78, volume 0 —
    # the ⚠stale tag catches it, a scripted consumer may not. The live Skydance
    # line is SKYD (PROME 2026-10-23; ELLISON theme reader G, 10/22, found it).
    "PSKY": "SKYD",
}


def _exit_on_fetch_errors(context, price_results=None, fred_data=None):
    """rc=3 when any fetch inside a serving run failed (CHECK_STANDARD §8 rule ③).

    Until 8/17 (SFG sweep) every non --history mode printed ERROR rows and
    exited 0, so a scripted consumer could not tell a partial pull from a clean
    one. Same rc=3 convention as the --history incomplete-series guard: the
    output was still SERVED (human detail is in the rows), the code says it is
    not clean. stderr keeps --json stdout parseable.
    """
    errs = []
    for t, d in (price_results or {}).items():
        if "error" in d:
            errs.append(t)
    for sid, obs in (fred_data or {}).items():
        first = obs[0] if obs else None
        if first is None or "error" in first:
            errs.append(sid)
    if errs:
        print(f"fetch.py: exit 3 — {context}: {len(errs)} fetch failure(s) "
              f"({', '.join(errs[:8])}{'…' if len(errs) > 8 else ''})", file=sys.stderr)
        sys.exit(3)


def cmd_price(tickers, flags):
    tickers = [INDEX_ALIASES.get(t.upper(), t) for t in tickers]
    results = price_fetch(tickers, delta_threshold=flags["delta"])

    if flags["history"]:
        hist = price_history(tickers, flags["history"])
        if flags["json"]:
            print(json.dumps(hist, indent=2))
        else:
            display_history(hist)
        # Fail LOUD on an incomplete series (SIG-W-20260813-002): rc=3 so
        # scripted consumers cannot mistake a silently short pull for clean
        # data. Human-readable detail is in the fields/display; stderr note
        # keeps --json stdout parseable.
        bad = [t for t, d in hist.items()
               if "error" not in d and not d.get("complete", True)]
        if bad:
            print(f"fetch.py: exit 3 — incomplete history for {', '.join(bad)} "
                  f"(see null_bars / missing_sessions)", file=sys.stderr)
            sys.exit(3)
        return

    if flags["json"]:
        print(json.dumps(results, indent=2))
    else:
        display_prices(results)
    _exit_on_fetch_errors("price", price_results=results)


def cmd_fred(series_id, flags):
    label = ALL_FRED.get(series_id, series_id)
    if flags.get("first_published"):
        _cmd_fred_first_published(series_id, label, flags)
        return
    obs = fred_fetch(series_id, limit=flags["periods"])

    if flags["json"]:
        print(json.dumps({"series": series_id, "label": label, "observations": obs}, indent=2))
    else:
        print()
        display_fred(series_id, label, obs)
    _exit_on_fetch_errors("fred", fred_data={series_id: obs})


def _cmd_fred_first_published(series_id, label, flags):
    """Opt-in `fetch.py fred <ID> --first-published` (L409). The default path is untouched."""
    res = fred_fetch_vintage(series_id, limit=flags["periods"])
    if flags["json"]:
        print(json.dumps(dict(res, label=label), indent=2))
    else:
        print()
        rows = [{"date": r["date"], "value": r["value"]} for r in res["rows"]]
        if "error" in res:
            rows = [{"error": res["error"]}]
        display_fred(series_id, f"{label} [first-published]", rows)
        if res["rows"]:
            r0 = res["rows"][0]
            print(f"   first published {r0['first_published']} (obs {r0['date']})")
        if res.get("under_limit"):
            print(f"   ⚠ UNDER LIMIT: {len(res['rows'])} of {flags['periods']} requested rows")
        if res["short"]:
            print(f"   ⚠ SHORT: {len(res['missing'])} date(s) latest-revised has but first-published "
                  f"lacks in the window: {', '.join(res['missing'][:6])}{'…' if len(res['missing']) > 6 else ''}")
    if "error" in res:
        print(f"fetch.py: exit 3 — fred --first-published: {res['error']}", file=sys.stderr)
        sys.exit(3)


def cmd_prices(flags):
    results = price_fetch(list(ALL_PRICES.keys()), delta_threshold=flags["delta"])
    if flags["json"]:
        print(json.dumps(results, indent=2))
    else:
        print("\n=== TRACKED PRICES ===")
        display_prices(results)
    _exit_on_fetch_errors("prices", price_results=results)


def cmd_econ(flags):
    all_data = {}
    for sid, label in ALL_FRED.items():
        obs = fred_fetch(sid, limit=flags["periods"])
        all_data[sid] = {"label": label, "observations": obs}

    if flags["json"]:
        print(json.dumps(all_data, indent=2))
    else:
        print("\n=== ECONOMIC DATA (FRED) ===\n")
        for sid, d in all_data.items():
            display_fred(sid, d["label"], d["observations"])
    _exit_on_fetch_errors("econ", fred_data={sid: d["observations"] for sid, d in all_data.items()})


def cmd_all(flags):
    price_results = price_fetch(list(ALL_PRICES.keys()), delta_threshold=flags["delta"])
    fred_data = {}
    for sid in ALL_FRED:
        fred_data[sid] = fred_fetch(sid, limit=1)

    if flags["json"]:
        print(json.dumps({
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "prices": price_results,
            "fred": {sid: {"label": ALL_FRED[sid], "observations": obs} for sid, obs in fred_data.items()},
        }, indent=2))
    else:
        print("\n=== TRACKED PRICES ===")
        display_prices(price_results)
        print("\n=== ECONOMIC DATA (FRED) ===\n")
        for sid, obs in fred_data.items():
            display_fred(sid, ALL_FRED[sid], obs)
        print()
    _exit_on_fetch_errors("all", price_results=price_results, fred_data=fred_data)


def cmd_snapshot(flags):
    price_results = price_fetch(list(ALL_PRICES.keys()), delta_threshold=flags["delta"])
    fred_data = {}
    for sid in ALL_FRED:
        fred_data[sid] = fred_fetch(sid, limit=1)

    if flags["json"]:
        # Flatten everything into a compact structure
        compact = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "prices": {}, "econ": {}}
        for t, d in price_results.items():
            if "error" not in d:
                # asof restored 8/17 (SFG sweep): snapshot was the ONE mode that
                # dropped the price-date stamp — a consumer could not tell a live
                # tick from a Friday close.
                compact["prices"][t] = {"p": d["price"], "chg": d.get("change_pct"), "asof": d.get("asof")}
            else:
                compact["prices"][t] = {"error": d["error"]}
        for sid, obs in fred_data.items():
            if obs and "error" not in obs[0]:
                compact["econ"][sid] = {"val": obs[0]["value"], "date": obs[0]["date"], "label": ALL_FRED[sid]}
            else:
                compact["econ"][sid] = {"error": "no data"}
        print(json.dumps(compact, indent=2))
    else:
        display_snapshot(price_results, fred_data)
    _exit_on_fetch_errors("snapshot", price_results=price_results, fred_data=fred_data)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def _price_or_fred(symbols, flags):
    """Route known FRED series IDs out of the yfinance price path.
    `price DCOILBRENTEU` used to hand a FRED ID to yfinance and print an
    ERROR row, which read as a dead series (BRENT 2026-08-20 — the FRED path
    was alive the whole time, 8/18 95.29). Say what happened and fetch it right."""
    fred_ids = [s for s in symbols if s in ALL_FRED]
    tickers = [s for s in symbols if s not in ALL_FRED]
    refused = {} if flags.get("equity") else _refused_roots(tickers)
    if refused:
        forms = ", ".join(f"{k}: use {v}" for k, v in refused.items())
        print(f"fetch.py: REFUSED, bare futures root may be an unrelated listed name. {forms}. "
              "Add --equity to mean the listed name.", file=sys.stderr)
        sys.exit(2)
    for sid in fred_ids:
        print(f"[{sid} is a FRED series ({ALL_FRED[sid]}) — routing to the FRED path, not yfinance]")
        cmd_fred(sid, flags)
    if tickers:
        cmd_price(tickers, flags)


def main():
    args, flags = _parse_flags(sys.argv[1:])

    if not args or args[0] == "all":
        cmd_all(flags)
        return

    if args[0] == "prices":
        cmd_prices(flags)
        return

    if args[0] == "econ":
        cmd_econ(flags)
        return

    if args[0] == "snapshot":
        cmd_snapshot(flags)
        return

    if args[0] == "price":
        if len(args) < 2:
            print("Usage: fetch.py price TICKER [TICKER ...] [--json] [--history N] [--delta PCT]")
            return
        _price_or_fred(args[1:], flags)
        return

    if args[0] == "fred":
        if len(args) < 2:
            print("Usage: fetch.py fred SERIES_ID [--periods N] [--json] [--first-published]")
            return
        cmd_fred(args[1], flags)
        return

    # Fallback — treat args as tickers (FRED IDs still routed right)
    _price_or_fred(args, flags)


if __name__ == "__main__":
    main()
