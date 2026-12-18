# Day-by-day split of the QQQ at-the-money straddle (descriptive line; NOT a band; never graded; never written to
# workbook/EXPECTED_MOVES.tsv). PROME packet 170de28971 item 1 (agreed by QUBE 2026-12-09, inside Will's 12/07 option A).
# Assumptions printed on every run: the days' variances add (no weighting by time of day or by event); the front expiry
# may have only part of a session left when read; one vendor's mids, read at one minute. The straddle is the market's
# price read by QUBE; cheap or rich is VIOLET's.
# Usage (repository root): .venv/bin/python -I AGENTS/QUBE/collection/expected_move/term_split.py --base-close 653.69 [--expiries 5]
import argparse, datetime as dt, math, os, sys
import yfinance as yf

ap = argparse.ArgumentParser()
ap.add_argument("--base-close", type=float, required=True, help="the settled close the moves are quoted against")
ap.add_argument("--expiries", type=int, default=5)
a = ap.parse_args()

now = dt.datetime.now().astimezone()
t = yf.Ticker("QQQ")
S = a.base_close
today = now.date().isoformat()
exps = [e for e in t.options if e > today][: a.expiries] if now.hour >= 16 else list(t.options[: a.expiries])
out = [f"QQQ straddle term split, read {now.isoformat(timespec='seconds')}; base close {S:.2f}",
       "ASSUMES: the days' variances add (no time-of-day or event weighting); one vendor (Yahoo), mids, one minute; "
       "the market's price read by QUBE, cheap or rich is VIOLET's. Descriptive only: not a band, not graded.", ""]
prev_var, prev_e = 0.0, None
for e in exps:
    ch = t.option_chain(e)
    k = min(sorted(set(ch.calls.strike) & set(ch.puts.strike)), key=lambda x: abs(x - S))  # listed on both sides (12/18: an expiry had a 678 call and no 678 put)
    c = ch.calls[ch.calls.strike == k].iloc[0]; p = ch.puts[ch.puts.strike == k].iloc[0]
    if min(c.bid, c.ask, p.bid, p.ask) <= 0:
        out.append(f"{e} strike {k:g}: a zero quote, skipped"); continue
    st = (c.bid + c.ask) / 2 + (p.bid + p.ask) / 2
    var = st * st
    inc = math.sqrt(var - prev_var) if var > prev_var else float("nan")
    out.append(f"{e} strike {k:g}: straddle {st:.2f} (±{st/S*100:.2f}% cumulative) | "
               f"added since {prev_e or 'now'}: ±${inc:.2f} (±{inc/S*100:.2f}%) | call {c.bid}/{c.ask} put {p.bid}/{p.ask}")
    prev_var, prev_e = var, e
print("\n".join(out))
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "term_split")
os.makedirs(d, exist_ok=True)
f = os.path.join(d, f"{today}_{now.strftime('%H%M')}.txt")
open(f, "w").write("\n".join(out) + "\n")
print(f"saved {os.path.relpath(f)}")
