"""Replay a QUBE study script on frames saved by study_capture.py, with no vendor fetch.

usage (from the repository root):
  .venv/bin/python -I AGENTS/QUBE/collection/scripts/study_replay.py <study script> <inputs dir> [--through YYYY-MM-DD]
Each yf.Ticker.history call gets the saved frame of the same call number. --through drops
rows after that date in every frame (to recover a run made before a later session was added).
Compare the printed result with the study's saved output.txt: identical = reproduced on these inputs.
"""
import sys, os, glob, runpy, argparse
import pandas as pd, yfinance as yf

ap = argparse.ArgumentParser()
ap.add_argument("script"); ap.add_argument("inputs"); ap.add_argument("--through")
a = ap.parse_args()
files = {int(os.path.basename(p)[5:].split("_")[0]): p for p in glob.glob(os.path.join(a.inputs, "frame*.csv"))}
n = [0]

def history(self, *args, **kw):
    n[0] += 1
    df = pd.read_csv(files[n[0]], index_col=0)
    df.index = pd.to_datetime(df.index, utc=True).tz_convert("America/New_York")
    if a.through:
        df = df[df.index.date <= pd.Timestamp(a.through).date()]
    return df

yf.Ticker.history = history
sys.argv = [os.path.abspath(a.script)]
runpy.run_path(sys.argv[0], run_name="__main__")
if n[0] != len(files):
    print(f"[study_replay] WARNING: script made {n[0]} fetch(es), {len(files)} frame(s) saved", file=sys.stderr)
