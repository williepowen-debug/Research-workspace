#!/usr/bin/env python3
"""GIBBS 12/22: the 16 vs KBWB, KRE, SPY over the windows fixed in 2026-12-22_catch-up-frame.md (4b499fcbdf); labels and
groups as in 2026-12-14_industry-wide-frame.md. yfinance daily bars (the FORGE source), unadjusted closes, not exchange
settles. Total return adds back dividends with an ex-date inside the window. BNY is tried under BK, then BNY (the SEC ticker),
and is used only if the vendor's own name says Bank of New York Mellon. Run from repo root with .venv/bin/python."""
import pandas as pd, yfinance as yf
END = "2026-12-21"; WINS = [("PRIMARY", "2026-12-02"), ("CONTINUITY", "2026-11-27"), ("SINCE", "2026-12-14")]
MC6 = ["JPM", "BAC", "C", "WFC", "GS", "MS"]; CB4 = ["BK", "STT", "NTRS", "SCHW"]
SR5 = ["USB", "PNC", "TFC", "FITB", "COF"]; ALL = MC6 + CB4 + SR5 + ["AXP"]; ETF = ["KBWB", "KRE", "SPY"]
KRE_DIV = ("2026-12-21", 0.471904)  # State Street file, read by REGINALD 12/21 16:16 ET; used only if the vendor lacks it
H = {}
for s in ALL + ETF:
    for sym in ([s, "BNY"] if s == "BK" else [s]):
        t = yf.Ticker(sym); h = t.history(start="2026-11-20", end="2026-12-22", auto_adjust=False)
        if h.empty: print(sym, "no vendor data"); continue
        if s == "BK":
            n = str((t.info or {}).get("longName")); print(sym, "vendor name:", n)
            if "New York Mellon" not in n: continue
        h.index = h.index.strftime("%Y-%m-%d"); H[s] = h; break
h = H["KRE"]; seen = float(h.loc["2026-12-21", "Dividends"]) if "2026-12-21" in h.index else None
print("KRE vendor dividend 12/21:", seen)
if seen == 0: h.loc["2026-12-21", "Dividends"] = KRE_DIV[1]; print("  added by hand:", KRE_DIV)
print("last bar per symbol:", {s: H[s].index[-1] for s in H})
print("sessions:", list(H["SPY"].index))
def tr(s, w0):
    h = H[s]
    if w0 not in h.index or END not in h.index: return None
    d = h.loc[(h.index > w0) & (h.index <= END), "Dividends"].sum()
    return 100*((h.loc[END, "Close"] + d)/h.loc[w0, "Close"] - 1), 100*(h.loc[END, "Close"]/h.loc[w0, "Close"] - 1)
for name, w0 in WINS:
    v = {s: tr(s, w0) for s in ALL + ETF if s in H}; T = pd.Series({s: x[0] for s, x in v.items() if x})
    print(f"\n=== {name} {w0} -> {END}\n", " ".join(f"{s} {T[s]:.2f}(px {v[s][1]:.2f})" for s in T.index))
    have = [s for s in ALL if s in T.index]; L = T[have]; g = lambda G: T[[s for s in G if s in T.index]].median()
    MC, SR, CB, Lm, D = g(MC6), g(SR5), g(CB4), L.median(), g(SR5) - g(MC6); KRE, SPY, KB = T["KRE"], T["SPY"], T["KBWB"]; down = int((L < 0).sum())
    print(f" n {len(have)} down {down} | Lmed {Lm:.2f} MC6 {MC:.2f} SR5 {SR:.2f} CB4 {CB:.2f} D {D:+.2f} | KRE {KRE:.2f} KBWB {KB:.2f} SPY {SPY:.2f} | IQR {L.quantile(.25):.2f}..{L.quantile(.75):.2f}")
    iw = {"breadth>=13": down >= 13, "Lmed<=KRE+3": Lm <= KRE+3, "|D|<=4": abs(D) <= 4, "Lmed<=SPY-3": Lm <= SPY-3}
    rl = {"D<-4": D < -4, "MC>=KRE+4": MC >= KRE+4}; ml = {"D>4": D > 4, "MC<=KRE": MC <= KRE}
    print(" IW", iw, "\n RL", rl, f"(MC-KRE {MC-KRE:+.2f}; Lmed-SPY {Lm-SPY:+.2f}; Lmed-KRE {Lm-KRE:+.2f})\n ML", ml)
    if name != "SINCE":
        print(" LABEL:", "INDUSTRY-WIDE" if all(iw.values()) else "REGIONAL-LED" if all(rl.values()) else "MONEY-CENTER-LED" if all(ml.values()) else "MIXED", "| within 3pp of SPY:", abs(Lm-SPY) <= 3)
P = pd.DataFrame({s: H[s]["Close"] for s in H}); R = 100*P.pct_change(); m = lambda G: R[[s for s in G if s in R]].median(axis=1)
print("\ndaily % price, group medians\n", pd.DataFrame({"MC6": m(MC6), "SR5": m(SR5), "CB4": m(CB4), "KRE": R["KRE"], "KBWB": R["KBWB"], "SPY": R["SPY"]}).loc["2026-12-01":].round(2).to_string())
print("\ncloses 12/02, 12/14, 12/21\n", P.loc[["2026-12-02", "2026-12-14", "2026-12-21"]].round(2).T.to_string())
