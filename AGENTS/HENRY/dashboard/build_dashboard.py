"""Build the HENRY Operating Dashboard from STATUS figures (v7, 2026-11-30 after the close, session henry-2026-11-30-51110cc6; v6 was 2026-11-12).
Every rail marker, zone and gamma mark is placed by one linear scale per rail."""
import html, sys

OUT = sys.argv[1]

def pct(v, lo, hi):
    return max(0.0, min(100.0, (v - lo) / (hi - lo) * 100))

# name, src, value, display, sub, direction ('up' = higher is risk), lo, hi, (y, o, r), dist_bold, dist_text, ghost
RAILS = [
    ("VIX", "vendor close 11/30 · provisional · ↑ risk", 22.08, "22.08", "−7.3% day · VIX3M 22.69 · contango", "up", 10, 40, (23, 28, 30), "0.92 below", "the &gt;23 vol-control line", (35.89, "35.89 close 11/20")),
    ("S&amp;P 500", "vendor close 11/30 · ↓ risk", 7344.73, "7,345", "+0.65% day · 200-day 7,357", "down", 6600, 8000, (7200, 7100, 7037.04), "145 above", "the &lt;7,200 yellow line; 12 under the 200-day", (7818.93, "7,819 peak 10/6")),
    ("Equal-weight S&amp;P (RSP)", "vendor close 11/30 · ↓ risk", 217.51, "217.51", "−0.40% day · index +0.65%", "down", 205, 225, (205, 205, 205), "leg 1 met", "under 218.38, its 11/27 close (D:L1305)", (218.38, "218.38 close 11/27")),
    ("10-yr Treasury", "Treasury par 11/30 · ↑ risk", 4.93, "4.93", "% par · −1bp", "up", 4.0, 5.4, (4.5, 4.8, 5.0), "7bp below red", "orange", (5.15, "5.15 par 11/13")),
    ("2-yr Treasury", "Treasury par 11/30 · ↑ risk", 4.74, "4.74", "% · +5bp", "up", 3.8, 5.0, (4.25, 4.40, 4.60), "14bp through red", "red line &gt;4.60%", (4.86, "4.86 par 11/12")),
    ("30-yr Treasury", "Treasury par 11/30 · ↑ risk", 5.31, "5.31", "% par · 20-year 5.35", "up", 4.6, 5.8, (5.0, 5.25, 5.5), "19bp below red", "orange", (5.43, "5.43 par 11/12")),
    ("High-yield spread", "FRED 11/27 · ↑ risk", 368, "368", "bp · −9 · 2026 high 377 on 11/25", "up", 220, 560, (320, 400, 500), "48bp through yellow", "the 11/30 cell (Tue) over 376 is leg 2", (377, "377 high 11/25")),
    ("CCC spread", "FRED 11/27 · ↑ risk", 1409, "1,409", "bp · −8 · CCC−BB 1,190", "up", 700, 1500, (900, 1000, 1100), "309bp through red", "the distressed tail", (1417, "1,417 11/25")),
    ("SKEW", "Cboe history 11/27 · ↑ risk", 145.90, "145.9", "11/30 not yet posted", "up", 125, 175, (145, 150, 160), "in yellow", "RED-FT-10 grade is the owner's", None),
    ("Regional banks", "KRE vendor close 11/30 · ↓ risk", 69.42, "69.42", "KRE $ · −1.32% day", "down", 55, 80, (65, 62, 60), "$4.42 above", "the &lt;$65 yellow line", None),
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
          <div class="rail-name"><span class="rail-label">USD / JPY speed</span><span class="rail-src">|daily change| · vendor 16:19 ET 11/30 · SAM's call</span></div>
          <div class="rail-val">0.20%<span class="rail-sub">159.60</span></div>
          <div class="track">
            <div class="track-bar"><div class="zone z-max" style="left:{pct(2.0,jlo,jhi):.1f}%;right:0%"></div></div>
            <div class="marker" style="left:{pct(0.20,jlo,jhi):.1f}%"></div>
          </div>
          <div class="rail-dist"><b>1.80% away</b>escalate at ±2% in a day</div>
        </div>""")

# Gamma line, scale 6,900–7,600: last PUBLISHED flip 11/19 and the unpublished 11/25 vendor band; 11/30 close and 200-day
GLO, GHI = 6900, 7600
gp = lambda x: pct(x, GLO, GHI)
gamma_html = f"""
      <div class="gamma-line">
        <div class="gl-bar"><div class="gl-neg" style="left:0;right:{100-gp(7378):.1f}%"></div></div>
        <div class="gl-band" style="left:{gp(7357):.1f}%;width:{gp(7399)-gp(7357):.1f}%"></div>
        <div class="gl-lab gl-bot" style="left:{gp(7378):.1f}%">flip 11/25 (unpublished)<b>~7,357–7,399</b></div>
        <div class="gl-mark" style="left:{gp(7000):.1f}%"></div>
        <div class="gl-lab gl-bot al-l" style="left:{gp(7000):.1f}%">dominant strike<b>7,000</b></div>
        <div class="gl-mark soft" style="left:{gp(7037.04):.1f}%"></div>
        <div class="gl-lab gl-top" style="left:{gp(7037.04):.1f}%"><b>7,037</b>red line</div>
        <div class="gl-mark" style="left:{gp(7344.73):.1f}%"></div>
        <div class="gl-lab gl-top al-r" style="left:{gp(7344.73):.1f}%"><b>7,345</b>close 11/30</div>
        <div class="gl-mark soft" style="left:{gp(7498):.1f}%"></div>
        <div class="gl-lab gl-top" style="left:{gp(7507):.1f}%"><b>7,498 / 7,517</b>last published flip 11/19</div>
      </div>"""

tpl = open(sys.argv[2], encoding="utf-8").read()
page = tpl.replace("{{RAILS}}", "".join(rails_html)).replace("{{GAMMA}}", gamma_html)
open(OUT, "w", encoding="utf-8").write(page)
print("wrote", OUT, len(page))
