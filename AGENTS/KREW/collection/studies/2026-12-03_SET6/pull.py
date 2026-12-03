#!/usr/bin/env python3
"""SET 6 data pull, once, sequential. Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-03_SET6/pull.py"""
import pathlib, hashlib, time, datetime, subprocess
import pandas as pd, yfinance as yf
D = pathlib.Path(__file__).resolve().parent; S = D / "source"; S.mkdir(exist_ok=True)
ROOT = next(p for p in D.parents if (p / ".git").exists()); C = ROOT / "AGENTS/KREW/collection"
man = []
def now(): return datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
def save(name, text, src, note):
    (S / name).write_text(text); man.append((name, hashlib.sha256(text.encode()).hexdigest(), now(), src, note))
for sid in ("DGS10", "DFII10", "T10YIE"):
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}"
    t = subprocess.run(["curl", "-sS", "-m", "90", url], capture_output=True, text=True, check=True).stdout
    lines = t.strip().splitlines(); save(f"fred_{sid}.csv", t, url, f"{lines[1].split(',')[0]} to {lines[-1].split(',')[0]}, {len(lines)-1} rows"); time.sleep(1)
def yget(tk):
    h = yf.Ticker(tk).history(period="max", auto_adjust=False, actions=True)
    if h.empty: return h
    h.index = h.index.tz_localize(None); return h.loc[:"2026-12-02"]
g = yget("^GSPC"); save("yahoo_GSPC_daily.csv", g.to_csv(), "Yahoo via yfinance ^GSPC, auto_adjust=False", f"{g.index[0].date()} to {g.index[-1].date()}, {len(g)} rows")
hold = pd.read_csv(C / "2026-12-02_holdings/holdings_2026-12-01.csv")
tks = [t for t in hold.Ticker.dropna().astype(str) if t.isalpha() and t.isupper()]
starts = []
for tk in tks:
    try:
        h = yget(tk.replace(".", "-"))
    except Exception as e:
        starts.append((tk, "ERROR", repr(e)[:80])); continue
    if h.empty: starts.append((tk, "EMPTY", "")); continue
    st = h.index[0].date(); starts.append((tk, str(st), len(h)))
    if st <= datetime.date(1990, 1, 2):
        save(f"yahoo_{tk}_daily.csv", h.to_csv(), f"Yahoo via yfinance {tk}, auto_adjust=False, actions=True, cut 2026-12-02", f"{st} to {h.index[-1].date()}, {len(h)} rows; BASKET member")
    time.sleep(0.3)
pd.DataFrame(starts, columns=["ticker", "first_date", "rows_or_note"]).to_csv(S / "history_starts.csv", index=False)
pd.DataFrame(man, columns=["file", "sha256", "read", "source", "note"]).to_csv(S / "MANIFEST.tsv", sep="\t", index=False)
print(len(tks), "holdings checked;", sum(1 for s in starts if s[1] not in ("ERROR", "EMPTY") and s[1] <= "1990-01-02"), "basket members")
