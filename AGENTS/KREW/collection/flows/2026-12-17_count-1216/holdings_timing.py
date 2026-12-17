"""Does the fund's holdings file dated D match the share count dated D, or the count dated D+1?  Every State Street KRE holdings file held, pair by pair.
Method: shares held per name between two files, median ratio, against the count ratio on the same dates and one count later. Run from the repo root."""
import pathlib, sys, itertools, pandas as pd
H = pathlib.Path(__file__).resolve().parent; C = H.parents[1]
n = pd.read_excel(H / "source/kre_navhist.xlsx", header=3); n["Date"] = pd.to_datetime(n["Date"], format="%d-%b-%Y", errors="coerce")
s = n.dropna(subset=["Date"]).set_index("Date").sort_index()["Shares Outstanding"]; s = s[s > 0]
F = {}
for f in list(C.rglob("*hold*.xlsx")):
    try:
        h = pd.read_excel(f, header=None, nrows=4); a = pd.to_datetime(str(h.iloc[2, 1]).replace("As of ", ""))
        if str(h.iloc[1, 1]).strip() != "KRE": continue   # other funds (KBE and sisters) are held too
        x = pd.read_excel(f, header=4); x = x[x["Ticker"].astype(str).str.fullmatch(r"[A-Z.]+")]
        F[a] = x.assign(q=pd.to_numeric(x["Shares Held"], errors="coerce")).dropna(subset=["q"]).drop_duplicates("Ticker").set_index("Ticker").q
    except Exception as e: print("skipped", f.relative_to(C), repr(e)[:80])
D = sorted(F); print("files dated:", [str(d.date()) for d in D]); nxt = lambda d: s.index[s.index.get_loc(d) + 1] if s.index.get_loc(d) + 1 < len(s) else None
for a, b in zip(D, D[1:]):
    r = (F[b] / F[a]).dropna(); m = r.median(); same = s[b] / s[a]; A1, B1 = nxt(a), nxt(b)
    print(f"{a.date()} to {b.date()}: held x{m:.4f} (middle half {r.quantile(.25):.4f} to {r.quantile(.75):.4f}) | count same dates x{same:.4f} | count one later " + (f"x{s[B1]/s[A1]:.4f}" if B1 is not None else f"UNKNOWN; held implies a {'next'} count of {m*s[A1]:,.0f}"))
