"""Connecting the views: one price ladder + synthesis cards for Will's whiteboard (2026-12-04).
Figures come from analysis.py / views.py output and the distance check run after 21:22 ET
(driftless first-touch odds = ln(U/S)/ln(U/L), S=654.41, U=690.38, L=633.93 -> 0.63).
Writes ops JSON to argv[1]."""
import json, sys
T, K, TOP = 5170, 5, 715
Y = lambda p: round(T + (TOP - p) * K, 1)
els, n = {}, [176]
def add(d):
    k = f"e{n[0]}"; n[0] += 1; els[k] = d; return k
cont = [add({"type": "container", "x": -20, "y": 5110, "w": 740, "h": 730, "text": "One price map: where each view's levels land"}),
        add({"type": "container", "x": 740, "y": 5110, "w": 800, "h": 730, "text": "What I take from it (interpretation; nothing here is tested)"})]
bands = []
for lo, hi, col in [(701.9, 709, "#f6d7c3"), (681.01, 690.38, "#f6d7c3"), (666.21, 675.47, "#f6d7c3"),
                    (633.93, 636.7, "#d9ecd9"), (600.4, 608.5, "#d9ecd9")]:
    bands.append(add({"type": "shape", "kind": "rect", "x": 40, "y": Y(hi), "w": 140, "h": round((hi - lo) * K, 1), "color": col, "text": ""}))
strokes = [add({"type": "stroke", "x": 36, "y": T, "points": [0, 0, 0, 600], "color": "ink", "width": 2}),
           add({"type": "stroke", "x": 40, "y": Y(657.53), "points": [0, 0, 140, 0], "color": "purple", "width": 2}),
           add({"type": "stroke", "x": 40, "y": Y(654.41), "points": [0, 0, 140, 0], "color": "blue", "width": 4}),
           add({"type": "stroke", "x": 40, "y": Y(643.64), "points": [0, 0, 140, 0], "color": "#8a8a8a", "width": 2})]
texts = [add({"type": "text", "x": 0, "y": 4940, "text": "Connecting the views", "size": "title"}),
         add({"type": "text", "x": 0, "y": 5010, "wrap": 1500, "text":
              "**Read together, the four views tell one story from different distances: QQQ is boxed between a floor the three price charts all mark ($601–608) and a wall they all mark ($681–690). Inside the box the trend is down and the leaders are not back.** For seven sessions closes have sat in the middle ($633.93–672.16), and the next two weeks are crowded enough to force a move out of it."})]
for p in (600, 625, 650, 675, 700):
    texts.append(add({"type": "text", "x": -4, "y": Y(p) - 8, "text": str(p), "size": "small"}))
for y, t in [(Y(709) - 4, "**$702–709:** hourly target ~709 · old floor, now ceiling, 704.5–706.5 · 61.8% of the fall 701.90"),
             (Y(690.38) - 3, "**$681–690, the wall:** 200-day 685.23 · 40-week 685.38 · 50% of the fall 684.06 · VWAP from the top 681.01 · last lower high 690.38"),
             (Y(675.47) - 3, "**$666–675, the cap:** three failed hourly tries, high 675.47 · dealer flip 667–670 · 38.2% of the fall 666.21"),
             (Y(657.53) - 4, "**Now $654.41** (blue) · neckline 657.53 (purple) just above"),
             (Y(643.64) - 9, "VWAP from the 11/20 low 643.64 (grey): first support"),
             (Y(636.7) - 3, "**$634–637, the shelf:** higher-low close 633.93 · weekly 61.8% 635 · open gap 634.9–636.7"),
             (Y(608.5) - 2, "**$601–608, the floor:** double bottom 606.23 / 607.74 · weekly 78.6% 601.38 · daily floor 600.4")]:
    texts.append(add({"type": "text", "x": 196, "y": y, "text": t, "size": "small", "wrap": 500}))
texts.append(add({"type": "text", "x": 0, "y": 5786, "wrap": 700, "size": "small", "text":
                  "Peach: ceilings. Green: floors. Yahoo bars, one vendor. The dealer flip is QUBE's free-data options read: trust its level and sign, not its size."}))
cards = [
 ("**Separate charts, same walls**\nThe weekly, daily and hourly levels were found separately, yet they pile up at $681–690 above and $601–608 below. Traders call that confluence: more people watch the level. QUBE hasn't tested whether such levels hold better."),
 ("**One close clears five lines**\nThe 200-day ($685.23) and 40-week ($685.38) are nearly the same average. Add VWAP from the top $681.01, the 50% retracement $684.06 and the last lower high $690.38. The falling 50-day joins them by about 12/15. A close over $690.38 clears them all."),
 ("**The small target runs into the big wall**\nThe hourly double bottom projects about $709: through the $681–690 wall and up to the old floor-turned-ceiling at $704.5–706.5. It needs the daily trend to turn first. Meanwhile the working cap is $667–675, where QUBE's dealer flip also sits."),
 ("**The down line is closer**\nFrom $654.41, $633.93 is 3.1% away and $690.38 is 5.5%. With no edge assumed, a random walk touches the nearer line first about 63% of the time. That is arithmetic, not a forecast, but it is why the bear case can play out sooner."),
 ("**Chips explain the shape**\nSMH/QQQ topped 6/22, three and a half months before QQQ (10/6): QQQ climbed on its other big names while chips faded, then fell with them. This week QQQ moved with chips 5 days of 5. Until that ratio turns up, the upper lines likely stay ceilings (P4, seen, untested)."),
 ("**Sold by day, bought by night**\nThis month overnight moves added 4.4% and regular sessions lost 9.0%. This week the rallies came on light volume and Friday's drop on heavy. Both fit sellers using strength in the day session. One month is too short to call it a pattern, and near-24-hour trading starts Sunday night."),
]
for i, t in enumerate(cards):
    cards[i] = add({"type": "shape", "kind": "rounded", "x": 764 + (i % 2) * 388, "y": 5134 + (i // 2) * 192, "w": 364, "h": 180,
                    "color": "white", "size": "small", "textAlign": "left", "text": t})
cards.append(add({"type": "shape", "kind": "rounded", "x": 764, "y": 5710, "w": 752, "h": 112, "color": "blue", "size": "small", "textAlign": "left", "text":
  "**Likely decided in the next two weeks.** Nvidia 10-Q and the Fed Wed 12/9 · CPI Thu 12/10 · Nasdaq-100 list Fri 12/11 · 50/200 cross about Tue 12/15 · quarterly options expiry Fri 12/18. My lean: the $634–637 shelf is tested before the wall. What changes it: chips leading and a close over $675.47."}))
json.dump({"elements": els, "containers": cont, "rest": bands + strokes + texts + cards}, open(sys.argv[1], "w"), ensure_ascii=False)
print(len(els), "elements", min(els), max(els, key=lambda s: int(s[1:])))
