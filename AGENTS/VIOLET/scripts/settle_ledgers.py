#!/usr/bin/env python3
"""Official closes into every daily ledger, from Cboe's daily history files. One command, any missed session.

Replaces the one-off refill scripts written per session until 2026-12-22. For each recent session that Cboe has
posted in full, fills or upgrades to SETTLE:
  VX_DAILY      six spot closes (backfill.py's Cboe pass) and that date's VX settlements (CFE)
  IMPLIED_CORR  COR1M / COR3M / COR30D and VIX
  CHEAP_TAIL    cheap_tail.py --as-of (Cboe only), with the calendar as committed that day
  OVX           ovx.py with that session's Cboe closes; percentiles on the tool's own history
  JPY_VOL       jpy_vol.py cut at that session (vendor FX; the option leg has no history and stays blank)
A session counts only when every file it needs has its own row for that date: Cboe posts file by file
(KB-VIO-390). Rows already official are left alone. A JPY_VOL row is never rewritten. MOVE and VIX_OPTIONS have no official file and are not touched.

  .venv/bin/python3 AGENTS/VIOLET/scripts/settle_ledgers.py              # last 10 sessions
  .venv/bin/python3 AGENTS/VIOLET/scripts/settle_ledgers.py --sessions 30 --dry-run
rc 0 = every posted session is settled; 1 = something failed (named); 2 = Cboe unavailable, nothing written.
"""
from __future__ import annotations
import argparse, contextlib, csv, functools, io, subprocess, sys, tempfile
from datetime import date, datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
WB = HERE.parent / "workbook"
sys.path.insert(0, str(HERE))
import backfill as bf  # noqa: E402
from _daily_log import upsert_row  # noqa: E402

CORR_NOTE = "Cboe History files; constituent_vol_est is DERIVED VIX/sqrt(rho), first-order, DIRECTION-ONLY"


def ledger(name: str) -> dict[str, dict]:
    with open(WB / f"{name}.tsv", newline="") as f:
        return {r["date"]: r for r in csv.DictReader(f, delimiter="\t")}


def posted_sessions(hist: dict, n: int) -> list[str]:
    """Newest n sessions with a VIX close AND every companion (an orphan VIX is a holiday, KB-VIO-247)."""
    return sorted(set.intersection(*(set(s) for s in hist.values())))[-n:]


def owed(day: str, books: dict, vix: float | None = None) -> list[str]:
    started = [b for b in books if books[b] and day >= min(books[b])]   # never extend a ledger backwards
    out = [b for b in ("CHEAP_TAIL", "OVX", "JPY_VOL") if b in started and day not in books[b]]
    out += [b for b in ("VX_DAILY", "IMPLIED_CORR") if b in started and books[b].get(day, {}).get("basis") != "SETTLE"]
    # A VIX other than Cboe's current one: written from vendor prices, or Cboe revised the close (KB-VIO-429).
    out += [b for b in ("OVX", "CHEAP_TAIL", "IMPLIED_CORR") if vix and b in started and b not in out
            and abs(float(books[b][day]["vix"]) - vix) > .005]
    if "VX_DAILY" in started and "VX_DAILY" not in out and books["VX_DAILY"][day].get("m1m2_settle_date") != day:
        out.append("VX_DAILY")
    return out


def calendar_on(day: str) -> Path:
    """CATALYSTS.tsv as committed by the end of that day: fired rows leave the live file, so grading an
    old session on today's calendar would use the wrong nearest event."""
    git = lambda *a: subprocess.run(["git", *a], cwd=WB, capture_output=True, text=True, check=True).stdout  # noqa: E731
    sha = git("rev-list", "-1", f"--before={day}T23:59:59", "HEAD", "--", "CATALYSTS.tsv").strip()
    if not sha:
        raise RuntimeError(f"no committed calendar as of {day}")
    p = Path(tempfile.mkdtemp()) / f"CATALYSTS_{day}.tsv"
    p.write_text(git("show", f"{sha}:./CATALYSTS.tsv"), encoding="utf-8")
    return p


def cache_vendor() -> None:
    """One download per vendor series per run, however many sessions are filled."""
    import yfinance as yf
    real, got = yf.Ticker.history, {}
    def history(self, *a, **k):
        key = (self.ticker, a, tuple(sorted(k.items())))
        if key not in got:
            got[key] = real(self, *a, **k)
        return got[key].copy()
    yf.Ticker.history = history


def settle_vx(days: list[str], hist: dict) -> None:
    hdr, rows = bf.load_existing()
    bf.backfill_spot_cboe(rows, today=date.max.isoformat(), hist=hist, failed=set())
    for day in days:
        try:
            strict, adj, m1, m2 = bf.compute_m1m2(bf.fetch_cboe_settlement(date.fromisoformat(day)), date.fromisoformat(day))
        except Exception as e:  # noqa: BLE001 - spot closes are good without it; say so
            print(f"  ⚠️ {day} VX settlement not read ({type(e).__name__}): futures cells left as they were")
            continue
        if strict is None:
            print(f"  ⚠️ {day} VX settlement empty: futures cells left as they were")
            continue
        rows[day].update(m1m2_strict_pct=strict, m1m2_adj_pct=adj, m1_symbol=m1, m2_symbol=m2, m1m2_settle_date=day)
    bf.write_merged(hdr, rows)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sessions", type=int, default=10)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    bf.fetch_cboe_history = functools.lru_cache(None)(bf.fetch_cboe_history)   # each file once per run
    hist, failed = bf.fetch_all_cboe()
    if failed:
        print(f"  🔴 SETTLE: Cboe unavailable for {sorted(failed)}; nothing written")
        return 2
    days = posted_sessions(hist, a.sessions)
    books = {b: ledger(b) for b in ("VX_DAILY", "IMPLIED_CORR", "CHEAP_TAIL", "OVX", "JPY_VOL")}
    todo = {d: o for d in days if (o := owed(d, books, hist["vix"][d]))}
    if not todo or a.dry_run:
        print(f"  ✓ SETTLE: all {len(days)} sessions to {days[-1]} are official in every ledger" if not todo
              else "  SETTLE owed: " + " · ".join(f"{d}: {', '.join(o)}" for d, o in todo.items()))
        return 0
    bad: list[str] = []
    if vx := [d for d, o in todo.items() if "VX_DAILY" in o]:
        settle_vx(vx, hist)
    corr = {s: bf.fetch_cboe_history(s)[0] for s in ("COR1M", "COR3M", "COR30D", "OVX")} \
        if any({"IMPLIED_CORR", "OVX"} & set(o) for o in todo.values()) else {}
    import cheap_tail, jpy_vol, ovx  # noqa: E401
    cache_vendor()
    for day, o in todo.items():
        now, vix = datetime.now(timezone.utc).isoformat(timespec="seconds"), hist["vix"][day]
        for book in o:
            try:
                if book == "IMPLIED_CORR":
                    c = [round(corr[s][day], 2) for s in ("COR1M", "COR3M", "COR30D")]
                    with open(WB / "IMPLIED_CORR.tsv") as f:
                        cols = f.readline().rstrip("\n").split("\t")
                    upsert_row(WB / "IMPLIED_CORR.tsv", cols, [day, *c, vix, round(vix / (c[0] / 100) ** .5, 1), "",
                               "SETTLE", now, CORR_NOTE], state_col="basis", today=day)
                elif book == "OVX":
                    d = ovx.pull(day, {"ovx": corr["OVX"][day], "vix": vix})
                    assert d["asof"] == day, d["asof"]
                    ovx.append_log(d, ovx.classify(d)[0], "Cboe History closes", day=day)
                elif book == "JPY_VOL":
                    rv = jpy_vol.pull_realized(date.fromisoformat(day))
                    assert rv["asof"] == day, rv["asof"]
                    iv = {"ok": False, "note": "filled later: no historical option chain"}
                    jpy_vol.append_log(rv, iv, jpy_vol.classify(rv, iv)[0])
                elif book == "CHEAP_TAIL":
                    sys.argv = ["cheap_tail.py", "--as-of", day, "--catalysts-file", str(calendar_on(day))]
                    with contextlib.redirect_stdout(io.StringIO()) as said:
                        rc = cheap_tail.main()
                    assert rc == 0, said.getvalue()[-200:]
            except KeyError as e:
                bad.append(f"{day} {book}: Cboe has not posted {e}")
            except Exception as e:  # noqa: BLE001 - one ledger's failure must not hide the others
                bad.append(f"{day} {book}: {type(e).__name__} {str(e)[:160]}")
    for b in books:   # a session filled late lands at the end; readers take the last row as the newest
        p = WB / f"{b}.tsv"
        head, *body = p.read_text(encoding="utf-8").splitlines()
        if (inorder := sorted(body, key=lambda l: l.split("\t")[0])) != body:
            p.write_text("\n".join([head, *inorder]) + "\n", encoding="utf-8")
    books = {b: ledger(b) for b in books}
    left = {d: o for d in days if (o := owed(d, books, hist["vix"][d]))}
    print(f"  ✓ SETTLE: wrote {', '.join(todo)}" if not left else
          "  🔴 SETTLE still owed: " + " · ".join(f"{d}: {', '.join(o)}" for d, o in left.items()))
    for b in bad:
        print(f"     {b}")
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main())
