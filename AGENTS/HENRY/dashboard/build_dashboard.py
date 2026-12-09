"""Build the HENRY Operating Dashboard from STATUS figures (v9, 2026-12-09 after the FOMC close, session henry-8b; v8 was 2026-12-01).
Every rail marker, zone and gamma mark is placed by one linear scale per rail."""
import html, sys

OUT = sys.argv[1]

def pct(v, lo, hi):
    return max(0.0, min(100.0, (v - lo) / (hi - lo) * 100))

# name, src, value, display, sub, direction ('up' = higher is risk), lo, hi, (y, o, r), dist_bold, dist_text, ghost
RAILS = [
    ("VIX", "vendor close 12/09 · provisional · ↑ risk", 20.66, "20.66", "−5.4% day · VIX3M 22.06 · contango", "up", 10, 40, (23, 28, 30), "2.34 below", "the &gt;23 vol-control line", (23.26, "23.26 settle 12/07")),
    ("S&amp;P 500", "vendor close 12/09 · ↓ risk", 7258.07, "7,258", "+0.01% day · 200-day 7,373", "down", 6600, 8000, (7200, 7100, 7037.04), "58 above", "the &lt;7,200 yellow line; 115 under the 200-day", (7818.93, "7,819 peak 10/6")),
    ("Equal-weight S&amp;P (RSP)", "vendor close 12/09 · ↓ risk", 218.26, "218.26", "+0.22% day · index +0.01%", "down", 205, 225, (205, 205, 205), "$0.33 under", "the 218.59 repair line: the 12/02 order grades range", (218.59, "218.59 repair line")),
    ("10-yr Treasury", "Treasury par 12/09 · ↑ risk", 4.92, "4.92", "% par · −9bp on a hike", "up", 4.0, 5.4, (4.5, 4.8, 5.0), "8bp below red", "orange; first close under 5.0 since 12/01", (5.01, "5.01 par 12/08")),
    ("2-yr Treasury", "Treasury par 12/09 · ↑ risk", 4.78, "4.78", "% · −5bp on a hike", "up", 3.8, 5.0, (4.25, 4.40, 4.60), "18bp through red", "red line &gt;4.60%", (4.83, "4.83 par 12/08")),
    ("30-yr Treasury", "Treasury par 12/09 · ↑ risk", 5.31, "5.31", "% par · 20-year 5.35", "up", 4.6, 5.8, (5.0, 5.25, 5.5), "19bp below red", "orange", (5.38, "5.38 par 12/08")),
    ("High-yield spread", "FRED 12/08 · ↑ risk", 360, "360", "bp · −3 · 2026 high 377 on 11/25", "up", 220, 560, (320, 400, 500), "40bp through yellow", "under 376: broadening marker not fired", (377, "377 high 11/25")),
    ("CCC spread", "FRED 12/08 · ↑ risk", 1359, "1,359", "bp · −5 · CCC−BB 1,145", "up", 700, 1500, (900, 1000, 1100), "259bp through red", "the distressed tail", (1417, "1,417 11/25")),
    ("SKEW", "vendor 12/08 · ↑ risk", 145.27, "145.3", "12/09 not read; 155 on 12/03", "up", 125, 175, (145, 150, 160), "0.27 into yellow", "down from orange; VIOLET broadcasts", (155.07, "155.07 12/03")),
    ("Regional banks", "KRE vendor close 12/09 · ↓ risk", 65.15, "65.15", "KRE $ · −0.73% day", "down", 55, 80, (65, 62, 60), "$0.15 above", "the &lt;$65 yellow line: closest close this cycle", (68.89, "68.89 close 12/01")),
]

def zones(direction, lo, hi, y, o, r):
    if direction == "up":
        spans = [("z-warn", y, o), ("z-crit", o, r), ("z-max", r, hi)]
    else:
        spans = [("z-max", lo, r), ("z-crit", r, o), ("z-warn", o, y)]
    out = []
    for cls, a, b in spans:
        L, R = pct(a, lo, hi), pct(b, lo, hi)
        out.append(f'<div class="zone {cls}" style="left:{L:.1f}%;right:{100-R:.1f}%"></div>')
    return "".join(out)

rails_html = []
for name, src, v, disp, sub, d, lo, hi, (y, o, r), db, dt, ghost in RAILS:
    g = ""
    if ghost:
        g = f'<div class="ghost" style="left:{pct(ghost[0], lo, hi):.1f}%" data-tick="{ghost[1]}"></div>'
    rails_html.append(f"""
        <div class="rail">
          <div class="rail-name"><span class="rail-label">{name}</span><span class="rail-src">{src}</span></div>
          <div class="rail-val">{disp}<span class="rail-sub">{sub}</span></div>
          <div class="track">
            <div class="track-bar">{zones(d, lo, hi, y, o, r)}</div>
            {g}
            <div class="marker" style="left:{pct(v, lo, hi):.1f}%"></div>
          </div>
          <div class="rail-dist"><b>{db}</b>{dt}</div>
        </div>""")

# USD/JPY velocity rail: |daily change| vs SAM's 2% escalation line
jlo, jhi = 0.0, 3.0
rails_html.append(f"""
        <div class="rail">
          <div class="rail-name"><span class="rail-label">USD / JPY speed</span><span class="rail-src">|daily change| · vendor 16:20 ET 12/09, last trade · SAM's call</span></div>
          <div class="rail-val">0.48%<span class="rail-sub">161.10</span></div>
          <div class="track">
            <div class="track-bar"><div class="zone z-max" style="left:{pct(2.0,jlo,jhi):.1f}%;right:0%"></div></div>
            <div class="marker" style="left:{pct(0.48,jlo,jhi):.1f}%"></div>
          </div>
          <div class="rail-dist"><b>1.52% away</b>escalate at ±2% in a day</div>
        </div>""")

# Gamma line, scale 6,900–7,600: last PUBLISHED flip 11/19; unpublished 12/09 boot vendor read; 12/09 close
GLO, GHI = 6900, 7600
gp = lambda x: pct(x, GLO, GHI)
gamma_html = f"""
      <div class="gamma-line">
        <div class="gl-bar"><div class="gl-neg" style="left:0;right:{100-gp(7355):.1f}%"></div></div>
        <div class="gl-mark" style="left:{gp(7355):.1f}%"></div>
        <div class="gl-lab gl-bot" style="left:{gp(7355):.1f}%">flip 12/09 (unpublished)<b>~7,355</b></div>
        <div class="gl-mark" style="left:{gp(7000):.1f}%"></div>
        <div class="gl-lab gl-bot al-l" style="left:{gp(7000):.1f}%">largest put strike<b>7,000</b></div>
        <div class="gl-mark soft" style="left:{gp(7037.04):.1f}%"></div>
        <div class="gl-lab gl-top" style="left:{gp(7037.04):.1f}%"><b>7,037</b>red line</div>
        <div class="gl-mark" style="left:{gp(7258.07):.1f}%"></div>
        <div class="gl-lab gl-top" style="left:{gp(7258.07):.1f}%"><b>7,258</b>close 12/09</div>
        <div class="gl-mark soft" style="left:{gp(7498):.1f}%"></div>
        <div class="gl-lab gl-top" style="left:{gp(7507):.1f}%"><b>7,498 / 7,517</b>last published flip 11/19</div>
      </div>"""

tpl = open(sys.argv[2], encoding="utf-8").read()
page = tpl.replace("{{RAILS}}", "".join(rails_html)).replace("{{GAMMA}}", gamma_html)
open(OUT, "w", encoding="utf-8").write(page)
print("wrote", OUT, len(page))
