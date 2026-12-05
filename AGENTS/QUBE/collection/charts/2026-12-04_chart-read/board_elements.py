"""Builds the whiteboard elements (JSON ops) for the 12/04 chart read from collection/prices/QQQ.csv."""
import pandas as pd, json, sys
q = pd.read_csv("AGENTS/QUBE/collection/prices/QQQ.csv", index_col=0, parse_dates=True)
c = q.Close; s50 = c.rolling(50).mean(); s200 = c.rolling(200).mean()
d = c["2026-06-01":]; n = len(d)
X0, W, Y0, H, PHI, PLO = 40, 780, 1050, 480, 770.0, 590.0
xs = lambda i: round(X0 + i * W / (n - 1 + 5), 1)          # 5 empty sessions of room on the right
ys = lambda p: round(Y0 + (PHI - p) / (PHI - PLO) * H, 1)
pos = {dt.date().isoformat(): i for i, dt in enumerate(d.index)}
E = {}; k = [36]
def add(el):
    i = f"e{k[0]}"; k[0] += 1; E[i] = el; return i
def line(series, color, width):
    pts = []
    for i, p in enumerate(series.values): pts += [xs(i) - X0, round(ys(p) - Y0, 1)]
    return add({"type": "stroke", "x": X0, "y": Y0, "points": pts, "color": color, "width": width})
def band(lo, hi, start, color):
    x = xs(pos[start]); return add({"type": "shape", "kind": "rect", "x": x, "y": ys(hi), "w": round(X0 + W - x, 1), "h": max(round(ys(lo) - ys(hi), 1), 6), "color": color, "text": ""})
def txt(x, y, t, size="small", wrap=None, color=None):
    el = {"type": "text", "x": round(x, 1), "y": round(y, 1), "text": t, "size": size}
    if wrap: el["wrap"] = wrap
    if color: el["color"] = color
    return add(el)
# header
add({"type": "text", "x": 0, "y": 800, "size": "title", "text": "Reading the QQQ chart: still a downtrend, with its first crack"})
add({"type": "text", "x": 0, "y": 876, "wrap": 1500, "text": "Every bounce since the 10/06 top has peaked lower ($759.66, $725.61, $690.38, $672.16), but the 11/25 dip held well above the 11/20 low: the first higher low of the selloff. The bounce stalled just past the shallowest common retracement, the week closed near its low, and the 50-day average is about 7 sessions from falling under the 200-day. Two lines decide which way it resolves: **a close over $690.38 ends the lower-high staircase; a close under $633.93 erases the higher low.** All of it is seen on the chart, not tested."})
sec = add({"type": "container", "x": -20, "y": 1000, "w": 1080, "h": 580, "text": "Daily closes, 6/1 to 12/4/2026 (Yahoo, unadjusted)"})
# zones first (behind lines)
z1 = band(704.54, 706.52, "2026-06-26", "#f6d7c3")   # former floor, now ceiling
z2 = band(661.73, 670.01, "2026-07-29", "#f6d7c3")   # CM-QUB-004
z3 = band(600.41, 608.45, "2026-06-01", "#d9ecd9")   # CM-QUB-006 floor
m200 = line(s200["2026-06-01":], "#8a8a8a", 2)
m50 = line(s50["2026-06-01":], "#8a8a8a", 2)
# falling trend line on intraday highs 10/06 762.86 and 11/11 695.57, run to the chart's right edge
a, b = pos["2026-10-06"], pos["2026-11-11"]; sl = (695.57 - 762.86) / (b - a); e = n - 1 + 5
tl = add({"type": "stroke", "x": xs(a), "y": ys(762.86), "points": [0, 0, round(xs(e) - xs(a), 1), round(ys(762.86 + sl * (e - a)) - ys(762.86), 1)], "color": "purple", "width": 3})
price = line(d, "ink", 3)
# point labels
for dt, p, up in (("2026-10-06", 759.66, True), ("2026-10-28", 725.61, True), ("2026-11-11", 690.38, True), ("2026-12-03", 672.16, True), ("2026-11-20", 608.45, False), ("2026-11-25", 633.93, False)):
    x = xs(pos[dt]); txt(x - 22, ys(p) - 26 if up else ys(p) + 6, f"{p:.2f}", "small")
txt(xs(pos["2026-08-24"]) - 60, ys(706.52) + 10, "held 3 times, broke late October", "small")
# right-edge labels
rl = [(698.30, "50-day 698.30"), (706.0, "ceiling 704.5–706.5"), (685.23, "200-day 685.23"), (666.0, "zone 661.7–670.0"), (654.41, "**Fri close 654.41**"), (641.2, "trend line ~641 by 12/11"), (604.4, "floor 600.4–608.5")]
rl.sort(key=lambda t: -t[0]); last = -1e9; X = X0 + W + 12
for p, t in rl:
    y = max(ys(p) - 10, last + 20); last = y; txt(X, y, t, "small", color="purple" if "trend" in t else None)
# axes
for p in (600, 650, 700, 750): txt(-12, ys(p) - 10, f"{p}", "small")
for m in ("2026-06", "2026-07", "2026-08", "2026-09", "2026-10", "2026-11", "2026-12"):
    first = [k_ for k_ in pos if k_.startswith(m)][0]; txt(xs(pos[first]) - 6, Y0 + H + 8, pd.Timestamp(first).strftime("%b"), "small")
txt(0, 1548, "Grey lines: 50-day (upper at the right) and 200-day averages. Tinted bands: price zones that turned it before. Purple: the falling line through the 10/06 and 11/11 intraday highs.", "small", wrap=1060)
# right column: trend and levels
sec2 = add({"type": "container", "x": 1100, "y": 1000, "w": 440, "h": 580, "text": "Trend and levels"})
cards = [
 ("**Lower highs, four in a row**\nBounce peaks $759.66 (10/6), $725.61 (10/28), $690.38 (11/11), $672.16 (12/3). The downtrend stands until a close over $690.38."),
 ("**First higher low**\n11/25 closed $633.93, 4% over the 11/20 low of $608.45. Friday's $654.41 is 3.2% above it. A close under $633.93 erases it."),
 ("**Back on the broken trend line**\nPrice rose over the falling line 12/1–12/3; Friday closed on it (line $654.16). ⚠️ Drawn through the closes instead of the highs, it sits at $647.75: a line depends on its anchors."),
 ("**The old floor is the ceiling**\n$704.5–706.5 held three times Jun–Sep, broke for good 10/30. That four-month range ($55) projected $649; reached 11/5, overshot to $608."),
]
y = 1024
for t in cards:
    add({"type": "shape", "kind": "rounded", "x": 1124, "y": y, "w": 392, "h": 124, "color": "white", "size": "small", "textAlign": "left", "text": t}); y += 136
# bottom row: signals
sec3 = add({"type": "container", "x": -20, "y": 1660, "w": 1560, "h": 210, "text": "Signals others watch (each seen once; QUBE has not tested them)"})
sig = [
 ("**Stalled at the first retracement**\nThe bounce won back 42% of the fall (peak $672.16). Common marks: 38.2% $666, 50% $684, 61.8% $702."),
 ("**Death cross about 7 sessions out**\n50-day 698.30 falling, 200-day 685.23 rising. Flat at $654 they cross in 7 sessions; even at $672, in 8 (about 12/15). Last one: 4/14/2025."),
 ("**Weekly shooting star**\nThe week rose to $675.47 and closed $654.41, in the bottom 10% of its range; upper wick 84% of it. A classic failed-rally candle."),
 ("**Momentum turned back at the midline**\nRSI 45 after touching 50 on 12/3. MACD crossed up 11/30, still under zero. RSI made no real low divergence (26.9 on 11/5, 26.6 on 11/20)."),
 ("**Not a textbook bear flag; gaps left open**\nThe bounce took back 89% of the 11/13–11/20 drop (flags usually take back under half). Open gaps: $698.6–711.6 above; $651.3–653.4 and $634.9–636.7 below."),
]
x = 4
for t in sig:
    add({"type": "shape", "kind": "rounded", "x": x, "y": 1684, "w": 288, "h": 162, "color": "white", "size": "small", "textAlign": "left", "text": t}); x += 308
# summary
sec4 = add({"type": "container", "x": -20, "y": 1950, "w": 1560, "h": 250, "text": "What it adds up to"})
add({"type": "shape", "kind": "rounded", "x": 4, "y": 1974, "w": 480, "h": 150, "color": "white", "size": "small", "textAlign": "left", "text": "**The bear reading**\nLower highs intact, a failed-rally week, a stall at the shallowest retracement and a death cross coming. Next stops: the $634.9–636.7 gap and the $633.93 higher low, then the $600–608 floor."})
add({"type": "shape", "kind": "rounded", "x": 508, "y": 1974, "w": 480, "h": 150, "color": "white", "size": "small", "textAlign": "left", "text": "**The bull reading**\nThe range breakdown already hit its $649 target and overshot. A higher low is in, MACD has turned, and the selloff is chips, not the market (P4). A 50/200 cross lags by design: it arrives after most of a fall."})
add({"type": "shape", "kind": "rounded", "x": 1012, "y": 1974, "w": 504, "h": 150, "color": "blue", "size": "small", "textAlign": "left", "text": "**Lines that decide**\nOver $690.38 on a close: the staircase breaks, the trend has turned. Under $633.93: the higher low is gone and $608 is back in play. Between them, the $640–700 range read stands (QUB-01, 65% for $650+ on 1/15)."})
add({"type": "text", "x": 4, "y": 2140, "wrap": 1500, "size": "small", "text": "⚠️ Chart patterns are where traders look, not tested odds. QUBE's own tests found no edge in V-rebounds (P3) or chips lagging (P2); none of the signals above has been tested here. Data and arithmetic: AGENTS/QUBE/collection/charts/2026-12-04_chart-read/."})
ops = [{"op": "set", "path": f"elements/{i}", "data": el} for i, el in E.items()]
json.dump({"ops": ops, "ids": list(E), "sections": [sec, sec2, sec3, sec4], "bands": [z1, z2, z3]}, open(sys.argv[1], "w"))
print(len(ops), "elements", list(E)[0], "to", list(E)[-1], "bytes", len(json.dumps(ops)))
