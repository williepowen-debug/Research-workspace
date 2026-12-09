"""Run a QUBE study script and save every Yahoo frame it fetches, so the run can be replayed.

Why: CATO's review of 12/08 (PROME packet 2026-12-08 22:22 ET) found studies that fetch
Yahoo live and keep only their printed results; a moving window ('730d') draws a different
sample on a later day. This saves the exact frames beside the study.

usage (from the repository root):
  .venv/bin/python -I AGENTS/QUBE/collection/scripts/study_capture.py <study script> [--out DIR] > <study folder>/output.txt
default DIR: <study folder>/inputs/<YYYY-MM-DD_HHMM>/ (local clock at the run).
Writes frameN_<ticker>_<args>.csv per yf.Ticker.history call, in call order, and MANIFEST.tsv
(call number, ticker, arguments, rows, first and last index, sha256). Replay with study_replay.py.
Only yf.Ticker.history is captured; a script that reads data any other way says so in its folder.
"""
import sys, os, hashlib, runpy, datetime, argparse
import yfinance as yf

ap = argparse.ArgumentParser()
ap.add_argument("script")
ap.add_argument("--out")
a = ap.parse_args()
script = os.path.abspath(a.script)
out = a.out or os.path.join(os.path.dirname(script), "inputs", datetime.datetime.now().strftime("%Y-%m-%d_%H%M"))
os.makedirs(out, exist_ok=True)
orig = yf.Ticker.history
rows = []

def history(self, *args, **kw):
    df = orig(self, *args, **kw)
    n = len(rows) + 1
    tag = "_".join(f"{k}-{kw[k]}" for k in sorted(kw)) or "default"
    name = f"frame{n}_{self.ticker}_{tag}.csv".replace("/", "-").replace("^", "")
    p = os.path.join(out, name)
    df.to_csv(p)
    sha = hashlib.sha256(open(p, "rb").read()).hexdigest()
    first = df.index[0] if len(df) else ""
    last = df.index[-1] if len(df) else ""
    rows.append(f"{n}\t{self.ticker}\t{sorted(kw.items())}\t{len(df)}\t{first}\t{last}\t{name}\t{sha}")
    return df

yf.Ticker.history = history
sys.argv = [script]
try:
    runpy.run_path(script, run_name="__main__")
finally:
    with open(os.path.join(out, "MANIFEST.tsv"), "w") as f:
        f.write(f"# captured {datetime.datetime.now().astimezone().isoformat(timespec='seconds')} running {os.path.basename(script)}\n")
        f.write("call\tticker\targs\trows\tfirst\tlast\tfile\tsha256\n")
        f.write("\n".join(rows) + ("\n" if rows else ""))
    print(f"[study_capture] {len(rows)} frame(s) saved to {out}", file=sys.stderr)
