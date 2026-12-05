"""Whiteboard elements for the three extra views (weekly, hourly, leadership) and the summary table. Same files as views.py."""
import pandas as pd, json, sys
P = "AGENTS/QUBE/collection/prices/"; S = "AGENTS/QUBE/collection/charts/2026-12-04_chart-read/sources/"
rd = lambda t: pd.read_csv(P + f"{t}.csv", index_col=0, parse_dates=True)
q = rd("QQQ"); c = q.Close
E = {}; k = [88]; order_back = []
def add(el, back=False):
    i = f"e{k[0]}"; k[0] += 1; E[i] = el
    if back: order_back.append(i)
    return i
def txt(x, y, t, size="small", wrap=None, color=None):
    el = {"type": "text", "x": round(x, 1), "y": round(y, 1), "text": t, "size": size}
    if wrap: el["wrap"] = wrap
    if color: el["color"] = color
    return add(el)
class Chart:
    def __init__(s, x0, y0, w, h, lo, hi, n): s.x0, s.y0, s.w, s.h, s.lo, s.hi, s.n = x0, y0, w, h, lo, hi, n
    def X(s, i): return round(s.x0 + i * s.w / (s.n - 1), 1)
    def Y(s, p): return round(s.y0 + (s.hi - p) / (s.hi - s.lo) * s.h, 1)
    def line(s, vals, color, width, start=0):
        pts = []
        for j, p in enumerate(vals):
            if pd.isna(p): continue
            pts += [round(s.X(start + j) - s.x0, 1), round(s.Y(p) - s.y0, 1)]
        return add({"type": "stroke", "x": s.x0, "y": s.y0, "points": pts, "color": color, "width": width})
    def hline(s, p, i0, color, width): return add({"type": "stroke", "x": s.X(i0), "y": s.Y(p), "points": [0, 0, round(s.x0 + s.w - s.X(i0), 1), 0], "color": color, "width": width})
    def band(s, lo, hi, i0, color): return add({"type": "shape", "kind": "rect", "x": s.X(i0), "y": s.Y(hi), "w": round(s.x0 + s.w - s.X(i0), 1), "h": max(round(s.Y(lo) - s.Y(hi), 1), 6), "color": color, "text": ""})
    def ticks(s, levels, fmt="{:.0f}"):
        for p in levels: txt(s.x0 - 52, s.Y(p) - 10, fmt.format(p))
    def right_labels(s, items):
        items = sorted(items, key=lambda t: -t[0]); last = -1e9
        for p, t, col in items:
            y = max(s.Y(p) - 10, last + 20); last = y; txt(s.x0 + s.w + 12, y, t, color=col)
def cards(x, y, texts, h=124, w=392):
    for t in texts:
        add({"type": "shape", "kind": "rounded", "x": x, "y": y, "w": w, "h": h, "color": "white", "size": "small", "textAlign": "left", "text": t}); y += h + 12
PEACH, GREEN = "#f6d7c3", "#d9ecd9"
# ---------------- header ----------------
txt(0, 2290, "Three more views of the same market", "title")
txt(0, 2366, "Traders read the trend from the longest chart, time entries on the shortest, and check what is leading. **The weekly chart still shows a long uptrend, damaged; the daily shows a downtrend with a crack; the hourly shows a double bottom whose breakout is being tested; and leadership has drained out of chips and the Nasdaq into the average stock since summer.** When the views disagree like this, the usual read is a range until one of them gives way.", wrap=1500)
# ---------------- weekly ----------------
w = q.resample("W-FRI").agg({"Open": "first", "High": "max", "Low": "min", "Close": "last"}).dropna()
s40 = w.Close.rolling(40).mean(); w3 = w["2023-12-01":]; s40 = s40["2023-12-01":]
add({"type": "container", "x": -20, "y": 2500, "w": 1080, "h": 600, "text": "Weekly closes, Dec 2023 to Dec 2026 (the trend)"}, back=True)
ch = Chart(60, 2550, 760, 460, 400, 780, len(w3) + 3)
pos = {d.date().isoformat(): i for i, d in enumerate(w3.index)}
ch.band(601.38, 610.0, 0, GREEN)                # 78.6% retracement and the Nov low region
ch.line(s40.values, "#8a8a8a", 2); ch.line(w3.Close.values, "ink", 3)
for d, p, up in (("2024-04-19", 414.65, False), ("2025-04-04", 422.67, False), ("2026-03-27", 562.58, False), ("2026-11-20", 608.45, False), ("2024-07-05", 496.16, True), ("2025-02-14", 538.15, True), ("2026-10-09", 751.27, True)):
    x = ch.X(pos[d]); txt(x - 22, ch.Y(p) - 26 if up else ch.Y(p) + 6, f"{p:.0f}")
ch.ticks((450, 550, 650, 750))
for d in ("2024-01-05", "2025-01-03", "2026-01-02"): txt(ch.X(pos[d]) - 14, ch.y0 + ch.h + 8, d[:4])
ch.right_labels([(685.38, "40-week avg 685.38, rising", None), (654.41, "**week close 654.41**", None), (605.7, "78.6% level 601.38", None)])
txt(0, 3062, "Grey: 40-week average (about the 200-day). Green band: $601–610, where the 78.6% retracement of the 2026 rally meets the November low.", wrap=1040)
add({"type": "container", "x": 1100, "y": 2500, "w": 440, "h": 600, "text": "Weekly breakdown"}, back=True)
cards(1124, 2524, [
 "**The long uptrend is damaged, not broken**\nEach major low is above the last: $415 (Apr 2024), $423 (Apr 2025), $563 (Mar 2026), $608 (Nov 2026). Highs rose too, to $751 (Oct). A weekly close under $563 would break it.",
 "**A deep pullback**\nThe fall gave back 75% of the March–October rally ($558 to $760). Common marks: 61.8% at $635, 78.6% at $601. Shallow pullbacks stop near 38–50%; this one did not.",
 "**Under a rising 40-week average**\n5 weekly closes under it, but the average is still rising ($681 to $685 in 4 weeks). Price under a rising 40-week is a correction; under a flat or falling one is how tops are usually described.",
 "**Momentum and the long rules**\nWeekly RSI 44 (34 at the November low; 28 at the April 2025 low). November's monthly close fell under its 10-month average; the 12-month trend is still up 5%.",
])
# ---------------- hourly ----------------
h = pd.read_csv(S + "yahoo_QQQ_60m_1mo.csv", index_col=0); h.index = pd.to_datetime(h.index, utc=True).tz_convert("America/New_York")
tp = (q.High + q.Low + q.Close) / 3
def avwap(a): seg = q[a:]; return ((tp[a:] * seg.Volume).cumsum() / seg.Volume.cumsum())
av1, av2 = avwap("2026-10-06"), avwap("2026-11-20")
hd = [t.date() for t in h.index]
a1 = [av1.get(pd.Timestamp(d)) for d in hd]; a2 = [av2.get(pd.Timestamp(d)) if pd.Timestamp(d) >= pd.Timestamp("2026-11-20") else None for d in hd]
add({"type": "container", "x": -20, "y": 3180, "w": 1080, "h": 600, "text": "Hourly closes, 11/5 to 12/4 (the timing)"}, back=True)
hc = Chart(60, 3230, 760, 460, 600, 715, len(h) + 4)
hpos = {}
for i, t in enumerate(h.index): hpos.setdefault(t.date().isoformat(), i)
i23 = hpos["2026-11-23"]; i20 = hpos["2026-11-20"]
hc.band(606.23, 607.74, i20, GREEN); hc.band(670.0, 675.47, hpos["2026-12-01"], PEACH)
hc.line(a1, "#8a8a8a", 2); hc.line([p if p is not None else float("nan") for p in a2], "#8a8a8a", 2)
hc.hline(657.53, i23, "purple", 3)
hc.line(h.Close.values, "ink", 3)
txt(hc.X(i20) - 70, hc.Y(606.23) + 8, "606.23 (11/20)"); txt(hc.X(hpos["2026-11-25"]) - 10, hc.Y(607.74) + 8, "607.74 (11/25)")
hc.ticks((610, 630, 650, 670, 690, 710))
for d in ("2026-11-05", "2026-11-10", "2026-11-17", "2026-11-24", "2026-12-01"): txt(hc.X(hpos[d]) - 14, hc.y0 + hc.h + 8, d[5:].replace("-", "/"))
hc.right_labels([(681.01, "VWAP from the 10/6 top 681.01", None), (672.7, "cap 670–675.47", None), (657.53, "neckline 657.53", "purple"), (654.55, "**Fri 15:30 654.55**", None), (643.64, "VWAP from the 11/20 low 643.64", None), (606.9, "double bottom 606–608", None)])
txt(0, 3742, "Grey: volume-weighted average price since the 10/6 top and since the 11/20 low (daily bars; Yahoo's hourly volume for 12/4 is 6.8 times the day's real total).", wrap=1040)
add({"type": "container", "x": 1100, "y": 3180, "w": 440, "h": 600, "text": "Hourly breakdown"}, back=True)
cards(1124, 3204, [
 "**A double bottom**\nLows $606.23 (11/20) and $607.74 (11/25), $1.51 apart; peak between them $657.53 (11/23). Closing over that neckline on 11/30 completed it; the usual target is the height added on: about $709.",
 "**The breakout is being tested**\nFriday closed $654.41, back under the $657.53 neckline. A breakout that falls back can still hold if buyers return near it; a close well under it would count as failed.",
 "**Three tries at $670–675, no break**\nHourly highs $671.00 (12/1), $669.61 (12/2), $675.47 (12/3). Friday opened lower, peaked $663.90 in the first hour and made its low $652.06 at 14:30.",
 "**Where the average buyer stands**\nSince the 11/20 low, buyers paid $643.64 on average: still ahead. Since the 10/6 top, $681.01: behind. Price sits between the two. Over the month, overnight moves added 4.4% and sessions lost 9.0%.",
])
# ---------------- leadership ----------------
smh, rsp = rd("SMH").Close, rd("RSP").Close
r1 = (smh / c).dropna()["2025-11-03":]; r2 = (c / rsp).dropna()["2025-11-03":]
n1 = r1 / r1.iloc[0] * 100; n2 = r2 / r2.iloc[0] * 100
m1 = (smh / c).rolling(50).mean()["2025-11-03":] / r1.iloc[0] * 100; m2 = (c / rsp).rolling(50).mean()["2025-11-03":] / r2.iloc[0] * 100
add({"type": "container", "x": -20, "y": 3860, "w": 1080, "h": 600, "text": "Leadership ratios, Nov 2025 to Dec 2026 (what leads), 100 = 11/3/2025"}, back=True)
lpos = {d.date().isoformat(): i for i, d in enumerate(r1.index)}
p1 = Chart(60, 3910, 760, 200, float(n1.min()) - 3, float(n1.max()) + 3, len(r1) + 3)
p1.line(m1.values, "#8a8a8a", 2); p1.line(n1.values, "ink", 3)
txt(p1.x0, p1.y0 - 4, "**Chips vs QQQ (SMH / QQQ)**")
p1.right_labels([(float(n1.iloc[-1]), f"now {n1.iloc[-1]:.1f}", None), (float(m1.iloc[-1]), f"50-day {m1.iloc[-1]:.1f}", None), (float(n1.max()), f"high {n1.max():.1f} (6/22)", None)])
p2 = Chart(60, 4180, 760, 200, float(n2.min()) - 3, float(n2.max()) + 3, len(r2) + 3)
p2.line(m2.values, "#8a8a8a", 2); p2.line(n2.values, "ink", 3)
txt(p2.x0, p2.y0 - 4, "**QQQ vs the average S&P stock (QQQ / RSP)**")
p2.right_labels([(float(n2.iloc[-1]), f"now {n2.iloc[-1]:.1f}", None), (float(m2.iloc[-1]), f"50-day {m2.iloc[-1]:.1f}", None), (float(n2.max()), f"high {n2.max():.1f} (10/7)", None)])
for d in ("2025-12-01", "2026-03-02", "2026-06-01", "2026-09-01", "2026-12-01"):
    dd = [k_ for k_ in lpos if k_ >= d][0]; txt(p2.X(lpos[dd]) - 14, p2.y0 + p2.h + 8, pd.Timestamp(dd).strftime("%b"))
txt(0, 4422, "A rising line means the first fund is beating the second. Grey: the ratio's 50-day average.", wrap=1040)
add({"type": "container", "x": 1100, "y": 3860, "w": 440, "h": 600, "text": "Leadership breakdown"}, back=True)
cards(1124, 3884, [
 "**Chips stopped leading in June**\nSMH/QQQ peaked 6/22 and is 25.7% under that peak, under its 50-day for 39 sessions. QQQ kept rising to 10/6 without its leaders: a warning sign in hindsight.",
 "**The Nasdaq is lagging the average stock**\nQQQ/RSP is 17.2% under its 10/7 high and has been under its 50-day for 35 sessions. Money has rotated toward the rest of the market.",
 "**No turn yet**\nNeither ratio is back over its 50-day: SMH/QQQ needs about +11%, QQQ/RSP about +9%. QQQ against the S&P 500 did rise 1.8% in 20 sessions, the first firming.",
 "**Why it matters for QQQ**\nQQQ has been trading as a chip fund (QUBE's pattern P4, seen, not tested). On that reading, a lasting repair needs SMH/QQQ to turn up; until then rallies have less fuel.",
])
# ---------------- summary table ----------------
add({"type": "container", "x": -20, "y": 4540, "w": 1560, "h": 320, "text": "Putting the views together (all seen, none tested)"}, back=True)
add({"type": "table", "x": 4, "y": 4564, "size": "small",
 "cols": {"c1": {"at": 1, "w": 150}, "c2": {"at": 2, "w": 300}, "c3": {"at": 3, "w": 240}, "c4": {"at": 4, "w": 240}, "c5": {"at": 5, "w": 560}},
 "rows": {
  "r1": {"at": 1, "c1": "View", "c2": "Trend now", "c3": "Turns up above", "c4": "Turns down below", "c5": "What it says"},
  "r2": {"at": 2, "c1": "Weekly", "c2": "Up, damaged (75% pullback)", "c3": "$751 weekly close", "c4": "$563 weekly close", "c5": "A correction inside a long uptrend until the March low breaks"},
  "r3": {"at": 3, "c1": "Daily", "c2": "Down: four lower highs", "c3": "$690.38 close", "c4": "$633.93 close", "c5": "Downtrend with a crack; the 50/200 cross is about 7 sessions out"},
  "r4": {"at": 4, "c1": "Hourly", "c2": "Double bottom, under test", "c3": "$675.47 high", "c4": "$643.64 (VWAP from the low)", "c5": "Buyers from the low still ahead; Friday fell back under the neckline"},
  "r5": {"at": 5, "c1": "Leadership", "c2": "Chips and Nasdaq lagging", "c3": "SMH/QQQ over its 50-day", "c4": "new SMH/QQQ low", "c5": "No sign yet of the leaders coming back"}},
 "fills": {"r3": {"c5": "blue"}}})
txt(4, 4800, "⚠️ Levels from Yahoo bars; one vendor. The double bottom, retracements and VWAP are standard technical tools, not tested edges. Files: AGENTS/QUBE/collection/charts/2026-12-04_chart-read/ (views.py, views_board.py).", wrap=1500)
ops = [{"op": "set", "path": f"elements/{i}", "data": el} for i, el in E.items()]
json.dump({"ops": ops, "ids": list(E), "back": order_back}, open(sys.argv[1], "w"))
print(len(ops), "elements", list(E)[0], "-", list(E)[-1], "bytes", len(json.dumps(ops)), "back", order_back)
