"""Builds the whiteboard section "KRE at four zoom levels" (12/04 evening) from collection/prices and source/ intraday files. Figures: analysis_output.txt.
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/charts/2026-12-04_timeframes/board_elements.py <out.json>"""
import pandas as pd, numpy as np, json, sys, pathlib
B = pathlib.Path("AGENTS/KREW/collection"); S = B / "charts/2026-12-04_timeframes/source"
def intr(t, iv):
    m = pd.read_csv(S / f"{t}_{iv}.csv", index_col=0); m.index = pd.to_datetime(m.index, utc=True).tz_convert("America/New_York"); return m
P = {t: pd.read_csv(B / f"prices/{t}.csv", index_col=0, parse_dates=True) for t in ("KRE", "KBWB", "SPY")}
E = {}; k = [137]
def add(el):
    i = f"e{k[0]}"; k[0] += 1; E[i] = el; return i
def txt(x, y, t, size="small", wrap=None, color=None):
    el = {"type": "text", "x": round(x, 1), "y": round(y, 1), "text": t, "size": size}
    if wrap: el["wrap"] = wrap
    if color: el["color"] = color
    return add(el)
class Panel:
    def __init__(s, x0, y0, w, h, lo, hi, n): s.x0, s.y0, s.w, s.h, s.lo, s.hi, s.n = x0, y0, w, h, lo, hi, n
    def X(s, i): return s.x0 + i * s.w / max(s.n - 1, 1)
    def Y(s, p): return s.y0 + (s.hi - p) / (s.hi - s.lo) * s.h
    def line(s, vals, color, width, idx=None):
        idx = range(len(vals)) if idx is None else idx; pts = []
        for i, p in zip(idx, vals): pts += [round(s.X(i) - s.x0, 1), round(s.Y(p) - s.y0, 1)]
        return add({"type": "stroke", "x": round(s.x0, 1), "y": round(s.y0, 1), "points": pts, "color": color, "width": width})
    def hline(s, p, color, width=1, label=None, lx=None):
        add({"type": "stroke", "x": round(s.x0, 1), "y": round(s.Y(p), 1), "points": [0, 0, s.w, 0], "color": color, "width": width})
        if label: txt(s.x0 + s.w + 6 if lx is None else lx, s.Y(p) - 10, label)
    def axis(s, levels, fmt):
        for p in levels: txt(s.x0 - 44, s.Y(p) - 10, fmt(p))
Y0 = 2440
add({"type": "text", "x": 0, "y": Y0, "size": "title", "text": "KRE at four zoom levels: a sharp month inside a long recovery"})
add({"type": "text", "x": 0, "y": Y0 + 76, "wrap": 1500, "text": "Up close it looks bad: KRE fell 5.1% this week and 9.9% in a month, closing Friday at the low of every window up to six months, with the selling concentrated in the first 90 minutes of trading. Zoomed out it looks ordinary: KRE is up 4.8% this year with dividends, 61% over three years, sits 85% above its 2023 crisis low, and the fall has come on calm volatility (21-day 17.8%, the 28th percentile since 2012), a grind rather than a panic. **The long chart has not broken; the short one has.** What would join them: a monthly close under the 10-month average (it closed November under it, $69.42 vs $70.67) followed by the year's low, $62.62."})
cw, ch = 640, 260
# ---- panel 1: the week, 5-minute, % from the 11/27 close
add({"type": "container", "x": -20, "y": Y0 + 190, "w": 760, "h": 470, "text": "This week, 5-minute bars: KRE vs big banks (KBWB) and the S&P 500 (SPY), % from the 11/27 close"})
base = {t: P[t].Close.loc["2026-11-27"] for t in P}
ser = {t: (intr(t, "5m").Close / base[t] - 1) * 100 for t in ("KRE", "KBWB", "SPY")}
p1 = Panel(60, Y0 + 230, cw, ch, -6.0, 1.0, len(ser["KRE"]))
for lv in (0, -2, -4, -6): p1.hline(lv, "#e6e6e6")
p1.axis((0, -2, -4, -6), lambda p: f"{p:+.0f}%")
p1.line(ser["SPY"].values, "#9bbbe0", 2); p1.line(ser["KBWB"].values, "#8a8a8a", 2); p1.line(ser["KRE"].values, "ink", 3)
days = sorted(set(ser["KRE"].index.date))
for j, dday in enumerate(days):
    i0 = int(np.where(ser["KRE"].index.date == dday)[0][0]); txt(p1.X(i0) + 4, p1.y0 + ch + 6, pd.Timestamp(dday).strftime("%a %-m/%-d"))
    if j: add({"type": "stroke", "x": round(p1.X(i0), 1), "y": p1.y0, "points": [0, 0, 0, ch], "color": "#e6e6e6", "width": 1})
for t, col in (("KRE", "ink"), ("KBWB", "#8a8a8a"), ("SPY", "#4a78b0")):
    txt(p1.x0 + cw + 6, p1.Y(ser[t].iloc[-1]) - 10 + {"KRE": 8, "KBWB": -8, "SPY": 0}[t], f"{t} {ser[t].iloc[-1]:+.1f}%", color=col if t != "KRE" else None)
txt(0, Y0 + 540, "Most of the week's fall came during trading hours (sessions −4.1%, overnight −1.1%), and much of it early: Monday opened at the week's high and fell 1.6% in the first hour; Friday opened 1.0% higher, gave it back by 10:30 and slid to the low at 15:00. The exception was Wednesday's record-volume day: a 2.5% gap down before 9:30 (68.45 to 66.74), after which KRE rose 0.4% in the session. Week VWAP (average traded price) $67.52; Friday closed on its own day's VWAP, $66.76.", wrap=720)
# ---- panel 2: the month, 30-minute closes + volume profile
add({"type": "container", "x": 780, "y": Y0 + 190, "w": 760, "h": 470, "text": "The month, 30-minute bars (11/5 to 12/4), with where the volume traded"})
m30 = intr("KRE", "30m").Close
p2 = Panel(840, Y0 + 230, 520, ch, 65.5, 76.0, len(m30))
for lv in (66, 68, 70, 72, 74, 76): p2.hline(lv, "#efefef")
p2.axis((66, 68, 70, 72, 74, 76), lambda p: f"{p:.0f}")
add({"type": "shape", "kind": "rect", "x": p2.x0, "y": round(p2.Y(73.5), 1), "w": 520, "h": round(p2.Y(68.5) - p2.Y(73.5), 1), "color": "#f4efe2", "text": ""})
p2.line(m30.values, "ink", 2)
wk = sorted(set(m30.index.date))
for dday in wk:
    if pd.Timestamp(dday).weekday() == 0:
        i0 = int(np.where(m30.index.date == dday)[0][0]); txt(p2.X(i0), p2.y0 + ch + 6, pd.Timestamp(dday).strftime("%-m/%-d"))
kd = pd.read_csv(B / "prices/KRE.csv", index_col=0, parse_dates=True).iloc[-21:]
acc = {}
for _, b in kd.iterrows():
    lo, hi = np.floor(b.Low / 0.25) * 0.25, np.ceil(b.High / 0.25) * 0.25; bins = np.arange(lo, hi, 0.25)
    for x in bins: acc[round(x, 2)] = acc.get(round(x, 2), 0) + b.Volume / len(bins)
pr = pd.Series(acc).sort_index(); mx = pr.max()
for p, vol in pr.items():
    w = round(vol / mx * 120, 1)
    if w >= 2: add({"type": "shape", "kind": "rect", "x": 1380, "y": round(p2.Y(p + 0.25), 1), "w": w, "h": max(round(p2.Y(p) - p2.Y(p + 0.25), 1) - 1, 2), "color": "#c9b98f" if 68.5 <= p < 73.5 else "#ddd6c4", "text": ""})
txt(1376, p2.y0 - 22, "volume by price")
txt(800, Y0 + 540, "Most of the month's trading happened between $68.50 and $73.50 (shaded: 70% of the volume), busiest at $69.25–69.50. Only 14% of the month's volume, and 5% of the last three months', traded below Friday's $66.77 (estimated by spreading each day's volume across its range): nearly everyone who bought KRE since September is under water. Over the last 20 sessions KRE's moves during trading hours summed −8.9% and its overnight moves +0.6%. Over 21 sessions the first 90 minutes of trading carried −9.3% (SPY −5.3%), the rest of the day −3.2% (SPY −3.0%): KRE's extra weakness is almost all at the open.", wrap=720)
# ---- panel 3: one year, daily
add({"type": "container", "x": -20, "y": Y0 + 700, "w": 760, "h": 470, "text": "One year, daily closes (12/3/2025 to 12/4/2026), 200-day average grey"})
c = P["KRE"].Close; y1 = c.iloc[-253:]; s200 = c.rolling(200).mean().iloc[-253:]
p3 = Panel(60, Y0 + 740, cw, ch, 60.0, 80.0, len(y1))
for lv in (60, 65, 70, 75, 80): p3.hline(lv, "#efefef")
p3.axis((60, 65, 70, 75, 80), lambda p: f"{p:.0f}")
p3.line(s200.values, "#8a8a8a", 2); p3.line(y1.values, "ink", 2)
for mth in ("2026-01", "2026-04", "2026-07", "2026-10"):
    i0 = int(np.where(y1.index.strftime("%Y-%m") == mth)[0][0]); txt(p3.X(i0), p3.y0 + ch + 6, pd.Timestamp(mth).strftime("%b"))
for lab, p in (("high 77.93 (8/14)", 77.93), ("low 62.62 (3/18)", 62.62)): p3.hline(p, "#d0d0d0", 1, lab)
txt(p3.x0 + cw + 6, p3.Y(66.77) - 10, "**66.77**")
txt(0, Y0 + 1050, "The year had one big rally (+24%, 3/18 to 8/14) and has given back 73% of it. Friday sits 27% of the way up the year's range; it was at this level in February and May too. Over one year KRE returned +5.7% with dividends against SPY +7.6% and IWM +11.6%; against big banks it is ahead over three months (−10.8% vs KBWB −14.6%) and behind this week (−5.1% vs −2.9%).", wrap=720)
# ---- panel 4: five years, weekly
add({"type": "container", "x": 780, "y": Y0 + 700, "w": 760, "h": 470, "text": "Five years, weekly closes (since 11/2021), 40-week average grey"})
wkc = c.resample("W-FRI").last(); w40 = wkc.rolling(40).mean(); y5 = wkc.iloc[-262:]; w40 = w40.iloc[-262:]
p4 = Panel(840, Y0 + 740, cw - 60, ch, 30.0, 85.0, len(y5))
for lv in (30, 40, 50, 60, 70, 80): p4.hline(lv, "#efefef")
p4.axis((30, 40, 50, 60, 70, 80), lambda p: f"{p:.0f}")
p4.line(w40.values, "#8a8a8a", 2); p4.line(y5.values, "ink", 2)
for yr in ("2022", "2023", "2024", "2025", "2026"):
    i0 = int(np.where(y5.index.strftime("%Y") == yr)[0][0]); txt(p4.X(i0), p4.y0 + ch + 6, yr)
txt(p4.x0 + p4.w + 6, p4.Y(78.78) - 10, "2022 high 78.78"); txt(p4.x0 + p4.w + 6, p4.Y(36.08) - 10, "2023 low 36.08"); txt(p4.x0 + p4.w + 6, p4.Y(66.77) - 10, "**66.77**")
txt(800, Y0 + 1050, "From far away this is a pullback inside the recovery from the 2023 bank failures: KRE is 85% above the May 2023 low, 15% under the January 2022 high, and 72% of the way up that five-year range. Two things say the recovery is tired: the 2026 double top stopped just under the 2022 high, and against the S&P 500 KRE is at the 7th percentile of five years (regional banks near their weakest relative to the market since 2021).", wrap=720)
# ---- bottom row
add({"type": "container", "x": -20, "y": Y0 + 1210, "w": 1560, "h": 300, "text": "Returns with dividends to the 12/4 close, % (Yahoo)"})
tbl = ("**window: KRE · KBWB · KBE · SPY · IWM**\n1 week: −5.1 · −2.9 · −4.4 · 0.0 · +0.7\n1 month: −9.9 · −9.1 · −9.0 · −5.1 · −2.9\n3 months: −10.8 · −14.6 · −10.5 · −5.2 · −6.6\n"
       "Year to date: +4.8 · +0.1 · +3.4 · +7.6 · +12.8\n1 year: +5.7 · +4.4 · +4.8 · +7.6 · +11.6\n3 years: +60.7 · +106.9 · +65.8 · +66.1 · +59.3")
add({"type": "shape", "kind": "rounded", "x": 4, "y": Y0 + 1234, "w": 480, "h": 230, "color": "white", "size": "small", "textAlign": "left", "text": tbl})
add({"type": "shape", "kind": "rounded", "x": 504, "y": Y0 + 1234, "w": 500, "h": 230, "color": "white", "size": "small", "textAlign": "left", "text": "**What each zoom says**\n**Week:** the worst of the banks; one gap down (12/3) and selling inside four of five sessions. **Month:** in line with big banks, twice the S&P's fall; sold in the first 90 minutes. **Year:** a round trip, middle of the pack. **Five years:** still a recovery, but tired against the market."})
add({"type": "shape", "kind": "rounded", "x": 1024, "y": Y0 + 1234, "w": 496, "h": 230, "color": "blue", "size": "small", "textAlign": "left", "text": "**What would change the long view**\nA monthly close under the 10-month average two months running (November closed under it, $69.42 vs $70.67; September dipped under and October recovered), then a weekly close under $62.62. Until then the short-term break sits inside a long uptrend. None of this moves the odds (50% / 8% / 65% through 12/31); the timing-of-day pattern is seen, not tested."})
ops = [{"op": "set", "path": f"elements/{i}", "data": el} for i, el in E.items()]
json.dump({"ops": ops, "ids": list(E)}, open(sys.argv[1], "w"))
print(len(ops), "elements", list(E)[0], "to", list(E)[-1], "bytes", len(json.dumps(ops)))
