"""Build the HENRY Operating Dashboard from STATUS figures (v8, 2026-12-01 after the close, session henry-d2; v7 was 2026-11-30).
Every rail marker, zone and gamma mark is placed by one linear scale per rail."""
import html, sys

OUT = sys.argv[1]

def pct(v, lo, hi):
    return max(0.0, min(100.0, (v - lo) / (hi - lo) * 100))

# name, src, value, display, sub, direction ('up' = higher is risk), lo, hi, (y, o, r), dist_bold, dist_text, ghost
RAILS = [
    ("VIX", "vendor close 12/01 · provisional · ↑ risk", 19.26, "19.26", "−12.3% day · VIX3M 20.78 · contango", "up", 10, 40, (23, 28, 30), "3.74 below", "the &gt;23 vol-control line", (35.89, "35.89 close 11/20")),
    ("S&amp;P 500", "vendor close 12/01 · ↓ risk", 7404.20, "7,404", "+0.81% day · 200-day 7,360", "down", 6600, 8000, (7200, 7100, 7037.04), "204 above", "the &lt;7,200 yellow line; 45 over the 200-day", (7818.93, "7,819 peak 10/6")),
    ("Equal-weight S&amp;P (RSP)", "vendor close 12/01 · ↓ risk", 218.59, "218.59", "+0.41% day · index +0.81%", "down", 205, 225, (205, 205, 205), "up on the day", "repair leg met; $0.89 over 217.70, its 11/30 close", (217.70, "217.70 close 11/30")),
    ("10-yr Treasury", "Treasury par 12/01 · ↑ risk", 5.06, "5.06", "% par · +13bp", "up", 4.0, 5.4, (4.5, 4.8, 5.0), "6bp through red", "red line &gt;5.0%", (5.15, "5.15 par 11/13")),
    ("2-yr Treasury", "Treasury par 12/01 · ↑ risk", 4.84, "4.84", "% · +10bp", "up", 3.8, 5.0, (4.25, 4.40, 4.60), "24bp through red", "red line &gt;4.60%", (4.86, "4.86 par 11/12")),
    ("30-yr Treasury", "Treasury par 12/01 · ↑ risk", 5.41, "5.41", "% par · 20-year 5.46", "up", 4.6, 5.8, (5.0, 5.25, 5.5), "9bp below red", "orange", (5.43, "5.43 par 11/12")),
    ("High-yield spread", "FRED 11/30 · ↑ risk", 360, "360", "bp · −8 · 2026 high 377 on 11/25", "up", 220, 560, (320, 400, 500), "40bp through yellow", "under 376: broadening leg 2 not met", (377, "377 high 11/25")),
    ("CCC spread", "FRED 11/30 · ↑ risk", 1371, "1,371", "bp · −38 · CCC−BB 1,158", "up", 700, 1500, (900, 1000, 1100), "271bp through red", "the distressed tail", (1417, "1,417 11/25")),
    ("SKEW", "Cboe history 11/27 · ↑ risk", 145.90, "145.9", "11/30 and 12/01 not read", "up", 125, 175, (145, 150, 160), "in yellow", "RED-FT-10 grade is the owner's", None),
    ("Regional banks", "KRE vendor close 12/01 · ↓ risk", 68.89, "68.89", "KRE $ · −0.76% day", "down", 55, 80, (65, 62, 60), "$3.89 above", "the &lt;$65 yellow line", None),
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
          <div class="rail-name"><span class="rail-label">USD / JPY speed</span><span class="rail-src">|daily change| · vendor 18:33 ET 12/01, live bar · SAM's call</span></div>
          <div class="rail-val">0.73%<span class="rail-sub">160.72</span></div>
          <div class="track">
            <div class="track-bar"><div class="zone z-max" style="left:{pct(2.0,jlo,jhi):.1f}%;right:0%"></div></div>
            <div class="marker" style="left:{pct(0.73,jlo,jhi):.1f}%"></div>
          </div>
          <div class="rail-dist"><b>1.27% away</b>escalate at ±2% in a day</div>
        </div>""")

# Gamma line, scale 6,900–7,600: last PUBLISHED flip 11/19 and the unpublished 11/25 vendor band; 12/01 close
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
        <div class="gl-mark" style="left:{gp(7404.20):.1f}%"></div>
        <div class="gl-lab gl-top al-r" style="left:{gp(7404.20):.1f}%"><b>7,404</b>close 12/01</div>
        <div class="gl-mark soft" style="left:{gp(7498):.1f}%"></div>
        <div class="gl-lab gl-top" style="left:{gp(7507):.1f}%"><b>7,498 / 7,517</b>last published flip 11/19</div>
      </div>"""

tpl = open(sys.argv[2], encoding="utf-8").read()
page = tpl.replace("{{RAILS}}", "".join(rails_html)).replace("{{GAMMA}}", gamma_html)
open(OUT, "w", encoding="utf-8").write(page)
print("wrote", OUT, len(page))
