"""Board section "Which view to trust: KRE's readings, ranked by the research behind them" (elements from e276). Figures: long_views_output.txt.
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/charts/2026-12-04_timeframes/board_long_views.py <out.json>"""
import pandas as pd, json, sys
c = pd.read_csv("AGENTS/KREW/collection/prices/KRE.csv", index_col=0, parse_dates=True).Close
mc = c.resample("ME").last(); s10 = mc.rolling(10).mean(); mc, s10 = mc.iloc[-37:], s10.iloc[-37:]
E = {}; k = [276]
def add(el):
    i = f"e{k[0]}"; k[0] += 1; E[i] = el; return i
def txt(x, y, t, size="small", wrap=None, color=None):
    el = {"type": "text", "x": round(x, 1), "y": round(y, 1), "text": t, "size": size}
    if wrap: el["wrap"] = wrap
    if color: el["color"] = color
    return add(el)
Y0 = 4000; X0, W, CY, H, LO, HI = 60, 640, Y0 + 230, 260, 44.0, 80.0
n = len(mc); X = lambda i: X0 + i * W / (n - 1); Y = lambda p: CY + (HI - p) / (HI - LO) * H
add({"type": "text", "x": 0, "y": Y0, "size": "title", "text": "Which view to trust: KRE's readings, ranked by the research behind them"})
add({"type": "text", "x": 0, "y": Y0 + 76, "wrap": 1500, "text": "QUBE's ranking (12/04) puts the slow views first: the 12-month trend has the strongest research, the monthly close against its 10-month average next, daily moving-average rules mixed, chart patterns weakest. On KRE the two slow views split, as on QQQ: **the 12-month trend is still up, barely (+2.9% price, +5.4% with dividends since 12/4/2025); the 10-month average says down (November closed $69.42 under $70.67).** The twist for KRE: on price alone the 12-month trend turns negative if KRE ends the year under $64.81, only 2.9% below Friday's close."})
add({"type": "container", "x": -20, "y": Y0 + 190, "w": 760, "h": 470, "text": "Monthly closes, 12/2023 to 12/2026 (Dec = Friday's close), with the 10-month average"})
for lv in (45, 55, 65, 75): 
    add({"type": "stroke", "x": X0, "y": round(Y(lv), 1), "points": [0, 0, W, 0], "color": "#efefef", "width": 1}); txt(X0 - 40, Y(lv) - 10, f"{lv}")
def line(vals, color, width):
    pts = []
    for i, p in enumerate(vals): pts += [round(X(i) - X0, 1), round(Y(p) - CY, 1)]
    return add({"type": "stroke", "x": X0, "y": CY, "points": pts, "color": color, "width": width})
line(s10.values, "#8a8a8a", 2); line(mc.values, "ink", 3)
for i, (d, p) in enumerate(mc.items()):
    if p < s10[d]: add({"type": "shape", "kind": "ellipse", "x": round(X(i) - 5, 1), "y": round(Y(p) - 5, 1), "w": 10, "h": 10, "color": "#e07b5f", "text": ""})
for i, d in enumerate(mc.index):
    if d.month == 1: txt(X(i) - 10, CY + H + 6, str(d.year))
txt(X0 + W + 6, Y(66.77) - 10, "**66.77**"); txt(X0 + W + 6, Y(70.67) - 18, "10-mo 70.67", color="#8a8a8a")
txt(0, Y0 + 540, "Orange dots: month-ends under the 10-month average. Since March 2025 KRE has crossed it 7 times in 21 months, because price has hugged the line all year: in a sideways market this rule flips often (it whipsaws). In the last three years the two slow readings have never been negative at the same month-end; the last time the 12-month trend was negative (November 2025, −4.5%), the price was above its average.", wrap=720)
add({"type": "container", "x": 780, "y": Y0 + 190, "w": 760, "h": 470, "text": "The four views on KRE now, strongest research first"})
cards = [
 ("**1. 12-month trend: UP, barely**\n+2.9% price ($64.87 on 12/4/2025 to $66.77), +5.4% with dividends. Turns DOWN at a 12/31 close under $64.81 (price only; counting dividends, about $63.71 before the December payout). Research: Moskowitz, Ooi & Pedersen 2012, 58 futures markets; not tested on KRE here."),
 ("**2. Monthly vs 10-month average: DOWN**\nNovember $69.42 under $70.67; December so far $66.77. Research: Faber 2007 (U.S. stocks to 1900; the length may be fitted). On KRE it has flipped 7 times since March 2025."),
 ("**3. Daily averages: DOWN**\n50-day under the 200-day since 11/24; price under both. Research mixed: Brock et al. 1992 found signals worked on the Dow 1897–1986; Sullivan, Timmermann & White 1999 found the best rule did not hold up afterwards (from memory, not re-read)."),
 ("**4. Chart patterns: DOWN, least backed**\nLower highs and lows, broken floor (sections above). KREW's own tests on KRE: broken line as resistance, follow-through, record-volume day all NO EDGE."),
]
y = Y0 + 214
for t in cards:
    add({"type": "shape", "kind": "rounded", "x": 800, "y": y, "w": 720, "h": 100, "color": "white", "size": "small", "textAlign": "left", "text": t}); y += 108
add({"type": "shape", "kind": "rounded", "x": 0, "y": Y0 + 690, "w": 1520, "h": 130, "color": "blue", "size": "small", "textAlign": "left", "text": "**What it means for KRE.** The best-backed view has not turned yet, and the second-best one is noisy on KRE. So the honest read is a range with a downward lean, not a confirmed long downtrend. **The date to watch is the 12/31 close:** under $64.81 (price only) and both slow views point down together, the first time in three years. That is close to the $65 line KRW-01 already prices at 50% (any close through 12/31, a different event from the 12/31 close itself). The daily chart gives the levels ($65, $62.62); the slow views give the backdrop. ⚠️ None of these rules has been tested on KRE here; the papers' results were relayed from QUBE's search, not re-read."})
ops = [{"op": "set", "path": f"elements/{i}", "data": el} for i, el in E.items()]
json.dump({"ops": ops, "ids": list(E)}, open(sys.argv[1], "w"))
print(len(ops), "elements", list(E)[0], "to", list(E)[-1], "bytes", len(json.dumps(ops)))
