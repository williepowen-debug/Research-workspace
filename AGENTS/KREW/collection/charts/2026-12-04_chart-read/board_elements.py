"""Builds the whiteboard elements (JSON ops) for KREW's 12/04 KRE chart read from collection/prices/KRE.csv.
Layout follows QUBE's QQQ read (AGENTS/QUBE/collection/charts/2026-12-04_chart-read/board_elements.py). Figures: analysis_output.txt beside this file.
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/charts/2026-12-04_chart-read/board_elements.py <out.json>"""
import pandas as pd, json, sys
q = pd.read_csv("AGENTS/KREW/collection/prices/KRE.csv", index_col=0, parse_dates=True)
c = q.Close; s50 = c.rolling(50).mean(); s200 = c.rolling(200).mean()
d = c["2026-03-02":]; n = len(d)
X0, W, Y0, H, PHI, PLO = 40, 780, 1150, 470, 79.5, 61.0
xs = lambda i: round(X0 + i * W / (n - 1 + 5), 1)
ys = lambda p: round(Y0 + (PHI - p) / (PHI - PLO) * H, 1)
pos = {dt.date().isoformat(): i for i, dt in enumerate(d.index)}
E = {}; k = [73]
def add(el):
    i = f"e{k[0]}"; k[0] += 1; E[i] = el; return i
def line(series, color, width):
    pts = []
    for i, p in enumerate(series.values): pts += [round(xs(i) - X0, 1), round(ys(p) - Y0, 1)]
    return add({"type": "stroke", "x": X0, "y": Y0, "points": pts, "color": color, "width": width})
def band(lo, hi, start, color):
    x = xs(pos[start]); return add({"type": "shape", "kind": "rect", "x": x, "y": ys(hi), "w": round(X0 + W - x, 1), "h": max(round(ys(lo) - ys(hi), 1), 6), "color": color, "text": ""})
def txt(x, y, t, size="small", wrap=None, color=None):
    el = {"type": "text", "x": round(x, 1), "y": round(y, 1), "text": t, "size": size}
    if wrap: el["wrap"] = wrap
    if color: el["color"] = color
    return add(el)
add({"type": "text", "x": 0, "y": 900, "size": "title", "text": "Reading the KRE chart: a downtrend with no crack yet"})
add({"type": "text", "x": 0, "y": 976, "wrap": 1500, "text": "Since the 8/14 top every bounce has peaked lower ($77.93, $75.27, $74.13, $70.35) and each main dip has gone lower ($72.62, $68.54, $68.32, now $66.77; one shallow dip on 10/30, $72.01, held higher). The floor that held three times broke on 12/03 on record volume, the 50-day average already fell under the 200-day (11/24), and the week closed near its low on the heaviest volume since March. Against that, momentum is at the oversold line, last reached in late September and at the March low. **A close over $70.35 ends the lower-high staircase; a close under $65 is KRW-01 (50%).** QQQ has a first higher low (QUBE, 12/04); KRE does not. Seen on the chart; where KREW has tested a piece of it, the result is in the last row."})
sec = add({"type": "container", "x": -20, "y": 1100, "w": 1080, "h": 580, "text": "Daily closes, 3/2 to 12/4/2026 (Yahoo, unadjusted)"})
z_top = band(77.92, 77.93, "2026-07-16", "#f6d7c3")
z3 = band(70.35, 70.71, "2026-04-20", "#f6d7c3")      # CM-KRW-003
z2 = band(68.32, 68.54, "2026-10-14", "#f2b8a0")      # CM-KRW-002, broke 12/03
gap = band(67.09, 68.41, "2026-12-03", "#e3e3e3")      # open gap 12/03
z5 = band(62.62, 62.62, "2026-03-18", "#d9ecd9")      # CM-KRW-005 2026 low close
h65 = add({"type": "stroke", "x": X0, "y": ys(65.0), "points": [0, 0, W, 0], "color": "#b0b0b0", "width": 1})
m200 = line(s200["2026-03-02":], "#8a8a8a", 2)
m50 = line(s50["2026-03-02":], "#8a8a8a", 2)
a = pos["2026-08-14"]; b = pos["2026-11-04"]; sl = (74.13 - 77.93) / (b - a); e = n - 1 + 5
tl = add({"type": "stroke", "x": xs(a), "y": ys(77.93), "points": [0, 0, round(xs(e) - xs(a), 1), round(ys(77.93 + sl * (e - a)) - ys(77.93), 1)], "color": "purple", "width": 3})
price = line(d, "ink", 3)
for dt, p, up in (("2026-07-16", 77.92, True), ("2026-08-14", 77.93, True), ("2026-09-04", 75.27, True), ("2026-11-04", 74.13, True), ("2026-11-27", 70.35, True),
                  ("2026-03-18", 62.62, False), ("2026-09-01", 72.62, False), ("2026-10-14", 68.54, False), ("2026-11-20", 68.32, False)):
    x = xs(pos[dt]); txt(x - 18, ys(p) - 26 if up else ys(p) + 6, f"{p:.2f}", "small")
rl = [(72.73, "lower-high line ~72.7 (CM-KRW-004)"), (71.06, "200-day 71.06"), (70.71, "50-day 70.71 (under the 200-day since 11/24)"), (70.5, "zone 70.35–70.71"), (68.43, "broken floor 68.32–68.54"),
      (67.75, "open gap 67.09–68.41"), (66.77, "**Fri close 66.77**"), (65.0, "HENRY's $65 band"), (62.62, "2026 low close 62.62")]
rl.sort(key=lambda t: -t[0]); last = -1e9; X = X0 + W + 12
for p, t in rl:
    y = max(ys(p) - 10, last + 20); last = y; txt(X, y, t, "small", color="purple" if "line" in t and "lower-high" in t else None)
for p in (62, 66, 70, 74, 78): txt(-12, ys(p) - 10, f"{p}", "small")
for m in ("2026-03", "2026-04", "2026-05", "2026-06", "2026-07", "2026-08", "2026-09", "2026-10", "2026-11", "2026-12"):
    first = [k_ for k_ in pos if k_.startswith(m)][0]; txt(xs(pos[first]) - 6, Y0 + H + 8, pd.Timestamp(first).strftime("%b"), "small")
txt(0, 1650, "Grey lines: 50-day and 200-day averages. Tinted bands: zones from the marking ledger (orange: the floor that broke 12/03); grey band: the gap left open on 12/03. Purple: the ledger's line through the 8/14 and 11/4 closing highs. Thin grey line: HENRY's $65 band.", "small", wrap=1060)
add({"type": "container", "x": 1100, "y": 1100, "w": 400, "h": 580, "text": "Trend and levels"})
cards = [
 "**Lower highs and lower lows**\nPeaks $77.93, $75.27, $74.13, $70.35; main dips $72.62, $68.54, $68.32, now $66.77 (a shallow 10/30 dip at $72.01 held higher). The staircase stands until a close over $70.35.",
 "**The floor broke, a gap sits under it**\n$68.32–68.54 held on closes 10/14, 11/20, 12/2, broke 12/3 on 47.4M shares. The 12/3 gap ($67.09–68.41) is still open, just under the old floor.",
 "**Death cross already in (11/24)**\nPrice is under all four averages (20/50/100/200-day: 70.41 / 70.71 / 72.88 / 71.06). Last two: 4/2022, then KRE fell 43% more; 4/2025, three sessions after the low.",
 "**73% of the 2026 rally given back**\n$62.62 (3/18) to $77.93 (8/14). The 61.8% mark ($68.47) sat inside the broken floor; next common marks: 78.6% $65.90, then the whole rally at $62.62.",
]
y = 1124
for t in cards:
    add({"type": "shape", "kind": "rounded", "x": 1120, "y": y, "w": 360, "h": 124, "color": "white", "size": "small", "textAlign": "left", "text": t}); y += 136
add({"type": "container", "x": -20, "y": 1760, "w": 1560, "h": 210, "text": "Signals others watch (each seen once; KREW has not tested these five)"})
sig = [
 "**At the oversold line**\nRSI 30.9 (30 is the usual mark). It was last under 31 on 9/22–9/30 and 3/12–3/18, the year's low. A level, not a turn.",
 "**A mild momentum divergence**\n9/23: RSI 27.2 at a $70.38 close. Now 30.9 at $66.77: lower price, less loss of momentum. MACD too: −1.09 vs −1.29 on 10/1. Textbook bullish; untested.",
 "**Weekly: closed near the low, heavy**\nWeek 66.01–70.62, closed in its bottom 16%, on 119.8M shares: the most since the week of 3/13 (130.1M), the week before the 2026 low.",
 "**The double top is old news**\n7/16 and 8/14 at $77.9; its neckline ($75.15) broke 8/19 and its measured target ($72.37) was reached 9/21. The fall since runs past the pattern.",
 "**Bounces are shrinking**\n+3.6% (9/1–9/4), +8.2% (10/14–11/4), +3.0% (11/20–11/27). Average daily range $1.41 (about 2.1%): $65 is about 1¼ days' range away.",
]
x = 4
for t in sig:
    add({"type": "shape", "kind": "rounded", "x": x, "y": 1784, "w": 288, "h": 162, "color": "white", "size": "small", "textAlign": "left", "text": t}); x += 308
add({"type": "container", "x": -20, "y": 2050, "w": 1560, "h": 290, "text": "What it adds up to"})
row = [
 ("white", "**The bear reading**\nBoth sides of the staircase intact, the floor broke on record volume, the death cross is in, and the heaviest week since March closed near its low. Next marks: $65.90, HENRY's $65, then $62.62."),
 ("white", "**The bull reading**\nMomentum is at the oversold line it reached at the March low and in late September, with a mild divergence; short interest is 112.7% of shares (11/13); the open gap above is only $0.32 away; the late-November dip was bought within a week."),
 ("blue", "**Lines that decide**\nOver $68.54 within 5 sessions: the break was noise (`THESIS.md` invalidator). Over $70.35: the staircase breaks. At or under $65: KRW-01 (50%); under $62.62: the year's low."),
 ("#e8f0e0", "**What KREW already tested**\nThe broken line as resistance: NO EDGE (Q15). Follow-through after a new 60-session low: NO EDGE (Q10; reclaimed within 5 sessions 30 of 52). Record-volume down day: NO EDGE (Q23). So this read moves no odds: 50% / 8% / 65% stand."),
]
x = 4
for col, t in row:
    add({"type": "shape", "kind": "rounded", "x": x, "y": 2074, "w": 366, "h": 180, "color": col, "size": "small", "textAlign": "left", "text": t}); x += 384
add({"type": "text", "x": 4, "y": 2270, "wrap": 1500, "size": "small", "text": "⚠️ Chart patterns are where traders look, not tested odds. The ledger markings were drawn 12/02 on past prices; the signals row is untested here. Nothing on this panel is a gate or a trigger. Data and arithmetic: AGENTS/KREW/collection/charts/2026-12-04_chart-read/."})
ops = [{"op": "set", "path": f"elements/{i}", "data": el} for i, el in E.items()]
json.dump({"ops": ops, "ids": list(E)}, open(sys.argv[1], "w"))
print(len(ops), "elements", list(E)[0], "to", list(E)[-1], "bytes", len(json.dumps(ops)))
