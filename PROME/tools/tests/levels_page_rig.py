#!/usr/bin/env python3
"""levels_page_rig.py — draw the levels page from local files in headless Chrome and check what was drawn.

Why it exists: the page's data files can be right while the page draws wrongly (2026-12-20: the QQQ chart collapsed
under a 1,043-character label; file hashes had passed every time). This rig is the look BEFORE publication that
ACCEPTANCE_levels_page_render_repair_2026-12-20.md names. It does not replace looking at the published page.

What it does: wraps PROME/state/levels_page/index.html in a stand-in for the dashboard host (a small `dash` object
that serves the CSV files as the host does: cells are text, an empty cell is null), loads it in headless Chrome,
runs every drawing at several widths and chart windows, and reads the drawn page back: chart geometry, label
lengths, tiles, status strip, dates, the calls table. It also watches for a script writing outside a `data-draw`
element (the page's one-writer rule).

What it is not: the real host. Style tokens are stand-ins, fonts are this machine's, and the host's own checks
(its `check`, `runs` and `page` documents) are not run here.

Run from the repository root:
  python3 PROME/tools/tests/levels_page_rig.py --data DIR [--work WINDIR] [--shots]
    --data   a folder holding the seven CSV files (build one with: levels_page.py --out DIR)
    --work   a folder Chrome can open, default /mnt/c/Users/<user>/AppData/Local/Temp/lvtest (WSL: a Windows path)
    --shots  also save screenshots (PNG) of four scenarios into the work folder
    --page   check another copy of the page instead of PROME/state/levels_page/index.html (falsification: the page as
             it stood before the repair, `git show cde6eaeae6:PROME/state/levels_page/index.html`, must FAIL here)
Exit 0 when every check passes, 1 when any fails, 2 when Chrome or d3 could not be had.
"""
import argparse, csv, json, os, pathlib, re, subprocess, sys, urllib.request

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / ".git").exists())
PAGE = ROOT / "PROME/state/levels_page/index.html"
CHROME = ["/mnt/c/Program Files/Google/Chrome/Application/chrome.exe", "/usr/bin/chromium", "/usr/bin/chromium-browser", "/usr/bin/google-chrome"]
D3_URL = "https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js"
SETS = ["summary", "calls", "events", "levels_qqq", "levels_kre", "prices_qqq", "prices_kre"]

TOKENS = """
:root{--color-fg:#1a1a1a;--color-fg-muted:#666;--color-bg:#f4f3ee;--color-panel:#fff;--color-border-line:#ddd;--color-ok:#1a7f37;--color-warn:#b25e00;--color-bad:#b3261e;
--font-anthropic-sans:Arial,Helvetica,sans-serif;--font-anthropic-serif:Georgia,serif;--cds-font-size-caption:12px;--cds-font-size-body:14px;--cds-font-size-heading:18px;--cds-font-size-title:26px;
--cds-font-weight-medium:600;--cds-gap-xs:4px;--cds-gap-sm:8px;--cds-gap-md:12px;--cds-gap-lg:16px;--cds-gap-xl:24px;--cds-pad-sm:8px;--cds-pad-md:12px;--cds-pad-lg:16px;--cds-radius:6px;
--cds-chart-grid:#eee;--cds-chart-axis:#aaa;--cds-chart-reference:#888;--cds-text-secondary:#555;--cds-surface-popover:#fff;--cds-border:#ccc;--cds-shadow-popover:0 2px 8px rgba(0,0,0,.2)}
body{margin:0;background:var(--color-bg);font:14px Arial,Helvetica,sans-serif}#dash-root{padding:16px;box-sizing:border-box}
.dash-skeleton{background:repeating-linear-gradient(45deg,#f00,#f00 4px,#fff 4px,#fff 8px)}
"""

HOST = r"""
const Q = new URLSearchParams(location.search);
const DATA = JSON.parse(document.getElementById('lv-data').textContent);
const RealDate = Date;
if (Q.get('now')) {  // a fixed clock, for the New York date boundary
  const fixed = new RealDate(Q.get('now')).getTime();
  window.Date = class extends RealDate { constructor(...a) { if (a.length) super(...a); else super(fixed); } static now() { return fixed; } };
}
if (Q.get('today')) window.lvToday = Q.get('today');
// scenario edits to the data, never to the page
const sum = (T) => DATA.summary.find((r) => r.ticker === T);
['QQQ', 'KRE'].forEach((T) => { const v = Q.get('odds_' + T.toLowerCase()); if (v) { const r = sum(T); r.odds_state = v; r.odds_dated = v === 'UNAVAILABLE' ? null : '2026-12-20'; r.odds_note = v === 'UNAVAILABLE' ? T + ' desk has not written an odds-state line for this page.' : 'Desk line, dated 2026-12-20: fixture.'; } });
if (Q.get('fixture') === 'long') DATA.calls.forEach((r) => { if (r.id === 'QUB-03') r.confidence = '3% [2026-12-18] ' + '(was 6% [2026-12-17 16:33 ET re-mark]) '.repeat(130); if (r.id === 'QUB-01') r.mark = 'M'.repeat(5000); });
if (Q.get('fixture') === 'nomark') DATA.calls.forEach((r) => { if (r.id === 'QUB-01') { r.mark = null; r.mark_date = null; r.confidence = 'about half (was 45% [2026-12-10])'; } });
if (Q.get('fixture') === 'filled') {  // every level between the close and the nearest filled gap below it is removed, so the fixture does not depend on the day's prices; with no such gap nothing is removed and check E fails
  const below = DATA.levels_qqq.filter((r) => r.position === 'below price'); const k = below.findIndex((r) => r.id !== 'CM-QUB-017' && /^Filled \(/.test(r.status || '')); const drop = new Set(k > 0 ? below.slice(0, k).filter((r) => r.id !== 'CM-QUB-017').map((r) => r.id) : []);
  DATA.levels_qqq = DATA.levels_qqq.filter((r) => !drop.has(r.id)); DATA.levels_qqq.forEach((r) => { if (r.id === 'CM-QUB-017') { r.position = 'inside'; r.dist_pct = '0.0'; r.dist_abs = null; } }); }
if (Q.get('fixture') === 'noevents') DATA.events = [];
if (Q.get('fixture') === 'overdue') DATA.events.push({key: 'L9999-KRE', date: '2026-12-11', ticker: 'KRE', desk: 'KREW', what: 'Fixture grade owed', docket_line: '9999', kind: 'desk grade', effect: null, source: 'fixture'});
if (Q.get('fixture') === 'olddata') { DATA.summary.forEach((r) => { ['odds_state', 'odds_dated', 'odds_note', 'view_dated', 'exdiv_note', 'cal_updated'].forEach((k) => delete r[k]); }); ['levels_qqq', 'levels_kre'].forEach((s) => DATA[s].forEach((r) => { delete r.dist_abs; delete r.state_note; delete r.caveat; })); DATA.calls.forEach((r) => { delete r.mark; delete r.mark_date; delete r.caveat; }); }

const draws = {};
const faults = [];
window.dash = {
  colors: ['#1a1a1a', '#1a7f37', '#b25e00', '#666666', '#b3261e'],
  data(id) { const d = DATA[id]; return d ? {status: 'ok', data: d, message: null, refreshing: false, truncated: false} : {status: 'missing', data: [], message: null}; },
  draw(name, fn) { if (fn) { draws[name] = fn; return; } run(name); },
  onData(fn) { fn(); }, params() { return {}; }, setParams() {}, setLink() {}, calc() {}, loader() {}, refresh() {},
};
function run(name) { const fn = draws[name]; if (!fn) return; document.querySelectorAll('[data-draw="' + name + '"]').forEach((el) => { try { (typeof fn === 'function' ? fn : fn.update)(el); } catch (e) { faults.push('draw ' + name + ' threw: ' + e.message); } }); }
function runAll() { Object.keys(draws).forEach(run); }
"""

CHECK = r"""
// one-writer watch: any text or child written outside a data-draw element is a fault
const root = document.getElementById('dash-root');
// Records are judged right after each pass (flush), while the nodes they name are still on the page: a chart that a later
// pass replaced would otherwise be judged detached, and read as outside its drawing.
// A node the drawing itself removed in the same pass (a text measured and taken out again) is traced to where it was removed from.
const judge = (list) => {
  const from = new Map();
  list.forEach((m) => { if (m.type === 'childList') m.removedNodes.forEach((n) => from.set(n, m.target)); });
  const inDrawing = (n) => {
    for (let i = 0, cur = n; i < 50 && cur; i++) {
      const e = cur.nodeType === 1 ? cur : cur.parentElement;
      if (e && e.closest('[data-draw]')) return true;
      let top = cur; while (top.parentNode) top = top.parentNode;
      if (!from.has(top)) return false;
      cur = from.get(top);
    }
    return false;
  };
  list.forEach((m) => {
  if (m.type === 'attributes') { if (!/^(class|style|hidden|open|disabled|checked|selected|value|tabindex|aria-.*)$/.test(m.attributeName) && !inDrawing(m.target)) faults.push('attribute ' + m.attributeName + ' written outside a drawing'); return; }
  const t = m.target.nodeType === 1 ? m.target : m.target.parentElement;
  if (!inDrawing(m.target)) faults.push('content written outside a drawing, in ' + (t ? (t.id || t.getAttribute('class') || t.tagName) : '?'));
  });
};
const mo = new MutationObserver(judge);
mo.observe(root, {subtree: true, childList: true, characterData: true, attributes: true});
const flush = () => judge(mo.takeRecords());

const txt = (sel) => { const n = document.querySelector(sel); return n ? n.textContent.replace(/\s+/g, ' ').trim() : null; };
function chartFacts(t) {
  const box = document.getElementById('chart-' + t), svg = box.querySelector('svg.lv-svg:not(.lv-relsvg)'), rel = box.querySelector('svg.lv-relsvg');
  if (!svg) return {drawn: false, text: box.textContent};
  const W = +svg.getAttribute('width'), ov = svg.querySelector('rect.lv-ov');
  // the plot's bounds as the page publishes them; a page that publishes none is read from its pointer overlay
  const plot = svg.getAttribute('data-plot') ? svg.getAttribute('data-plot').split(',').map(Number) : (ov ? [+ov.getAttribute('x'), +ov.getAttribute('x') + +ov.getAttribute('width')] : [0, 0]);
  const bb = (n) => { const b = n.getBBox(); return [Math.round(b.x * 10) / 10, Math.round((b.x + b.width) * 10) / 10]; };
  const price = svg.querySelector('path.lv-price'), relp = rel ? rel.querySelector('path.lv-rel') : null;
  const labs = Array.from(svg.querySelectorAll('g:not(.lv-axis) > text.lv-lab'));
  return {drawn: true, W: W, x0: plot[0], x1: plot[1], price: price ? bb(price) : null, rel: relp ? bb(relp) : null, relDrawn: !!relp,
    pricePts: price ? (price.getAttribute('d') || '').split('L').length : 0,
    labels: labs.map((n) => n.textContent), maxLabel: Math.max(0, ...labs.map((n) => n.textContent.length)), maxRight: Math.max(0, ...labs.map((n) => bb(n)[1])),
    relLabRight: rel ? Math.max(0, ...Array.from(rel.querySelectorAll('text.lv-lab')).map((n) => bb(n)[1])) : 0,
    diamonds: svg.querySelectorAll('path.lv-call').length, callLines: svg.querySelectorAll('line.lv-callline').length, held: (box.querySelector('.lv-held') || {}).textContent || ''};
}
const out = {grid: [], faults: faults};
runAll(); flush();
if (Q.get('fixture') === 'badwrite') { document.getElementById('lv-foot').append('x'); flush(); }  // the watcher must catch this
const widths = (Q.get('widths') || '1163,640,360,320').split(',').map(Number);
widths.forEach((w) => {
  root.style.width = w + 'px';
  [126, 252, 505].forEach((rg) => {
    ['qqq', 'kre'].forEach((t) => { const b = document.querySelector('.lv-btn[data-for="' + t + '"][data-range="' + rg + '"]'); if (b) b.click(); });
    flush(); runAll(); flush();
    ['qqq', 'kre'].forEach((t) => out.grid.push(Object.assign({t: t, w: w, range: rg}, chartFacts(t))));
  });
});
const shotW = +(Q.get('shot') || 0);
root.style.width = (shotW || widths[0]) + 'px';
['qqq', 'kre'].forEach((t) => { const b = document.querySelector('.lv-btn[data-for="' + t + '"][data-range="252"]'); if (b) b.click(); });
flush(); runAll(); flush();
// the tooltip path: a pointer move over each chart must not throw and must fill the tip
['qqq', 'kre'].forEach((t) => { const ov = document.querySelector('#chart-' + t + ' rect.lv-ov'); if (ov) { const r = ov.getBoundingClientRect(); ov.dispatchEvent(new PointerEvent('pointermove', {clientX: r.left + r.width * 0.6, clientY: r.top + r.height * 0.5, bubbles: true})); } });
flush();
out.tips = ['qqq', 'kre'].map((t) => { const tip = document.querySelector('#chart-' + t + ' .lv-tip'); return tip && !tip.hidden ? tip.textContent : ''; });
out.page = {};
['qqq', 'kre'].forEach((t) => {
  out.page[t] = {tiles: Array.from(document.querySelectorAll('#now-' + t + ' .lv-tile')).map((n) => n.textContent.replace(/\s+/g, ' ').trim()),
    status: txt('#status-' + t), oddsClass: (document.querySelector('[data-draw="odds-' + t + '"]') || {}).className || '', oddsNote: txt('#oddsnote-' + t), next: txt('#next-' + t),
    levelRows: document.querySelectorAll('#table-' + t + ' tbody tr[data-key]').length, allRows: document.querySelectorAll('#tableall-' + t + ' tbody tr[data-key]').length,
    histRows: document.querySelectorAll('#table-' + t + ' tbody tr.lv-row-hist').length,
    caveats: Array.from(document.querySelectorAll('#table-' + t + ' tbody tr[data-key]')).filter((tr) => tr.querySelector('.lv-cav')).map((tr) => tr.getAttribute('data-key')),
    caveatText: (document.querySelector('#table-' + t + ' .lv-cav') || {}).textContent || '', dist: Array.from(document.querySelectorAll('#table-' + t + ' td.lv-td-dist_pct')).map((n) => n.textContent)};
});
const tx = (n) => (n ? n.textContent : '');
out.calls = Array.from(document.querySelectorAll('#table-calls tbody tr[data-key]')).map((tr) => ({id: tr.getAttribute('data-key'), odds: tx(tr.querySelector('.lv-td-odds')),
  lead: tx(tr.querySelector('.lv-td-odds summary') || tr.querySelector('.lv-td-odds')), full: (tr.querySelector('.lv-td-odds .lv-full') || {}).textContent || '',
  status: tx(tr.querySelector('.lv-td-status')), caveat: (tr.querySelector('.lv-cav') || {}).textContent || ''}));
out.conf = {}; DATA.calls.forEach((r) => { out.conf[r.id] = r.confidence == null ? '' : String(r.confidence); });
out.dates = {note: txt('#datesnote'), ahead: Array.from(document.querySelectorAll('#table-ahead tbody tr')).map((tr) => tr.textContent.replace(/\s+/g, ' ').trim()),
  past: Array.from(document.querySelectorAll('#table-past tbody tr')).map((tr) => tr.textContent.replace(/\s+/g, ' ').trim()), all: document.querySelectorAll('#table-events tbody tr[data-key]').length};
out.skeletons = document.querySelectorAll('.dash-skeleton').length;
out.summary = DATA.summary.map((r) => ({ticker: r.ticker, next_above: r.next_above, next_below: r.next_below, inside: r.inside, built: r.built, exdiv: r.exdiv_note, last_date: r.last_date}));
flush();
setTimeout(() => { flush(); mo.disconnect(); const pre = document.createElement('pre'); pre.id = 'lv-results'; pre.textContent = JSON.stringify(out); document.body.appendChild(pre); }, 0);
"""


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return [{k: (v if v != "" else None) for k, v in r.items()} for r in csv.DictReader(f)]


def build_harness(data_dir, work, page=None):
    html = pathlib.Path(page or PAGE).read_text(encoding="utf-8")
    scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
    body = re.sub(r"<script>.*?</script>", "", html, flags=re.S)
    data = {s: read_csv(pathlib.Path(data_dir) / f"{s}.csv") for s in SETS}
    blob = json.dumps(data).replace("</", "<\\/")
    page = ("<!doctype html><html><head><meta charset='utf-8'><style>" + TOKENS + "</style></head><body><div id='dash-root'>" + body + "</div>"
            "<script type='application/json' id='lv-data'>" + blob + "</script><script src='d3.min.js'></script><script>" + HOST + "</script>"
            + "".join("<script>" + s + "</script>" for s in scripts) + "<script>" + CHECK + "</script></body></html>")
    (work / "harness.html").write_text(page, encoding="utf-8")
    return data


def chrome_path():
    return next((c for c in CHROME if os.path.exists(c)), None)


def as_url(work, name, query):
    p = str(work / name)
    m = re.match(r"/mnt/([a-z])/(.*)", p)
    return ("file:///" + m[1].upper() + ":/" + m[2] if m else "file://" + p) + ("?" + query if query else "")


def win_path(work, name):
    p = str(work / name)
    m = re.match(r"/mnt/([a-z])/(.*)", p)
    return m[1].upper() + ":\\" + m[2].replace("/", "\\") if m else p


def load(chrome, work, query):
    r = subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars", "--window-size=1300,900", "--virtual-time-budget=4000",
                        "--dump-dom", as_url(work, "harness.html", query)], capture_output=True, text=True, timeout=120)
    m = re.search(r'<pre id="lv-results">(.*?)</pre>', r.stdout, re.S)
    if not m:
        return None
    import html as h
    res = json.loads(h.unescape(m[1]))
    for pg in res["page"].values():  # an element the page lacks reads as empty text, so its checks FAIL instead of the rig stopping
        for k in ("status", "oddsNote", "next"):
            pg[k] = pg[k] or ""
        pg["tiles"] = (pg["tiles"] + [""] * 4)[:max(4, len(pg["tiles"]))]
    res["dates"]["note"] = res["dates"]["note"] or ""
    return res


def shot(chrome, work, query, name, width, height=5200):
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars", f"--window-size={width + 40},{height}", "--virtual-time-budget=4000",
                    "--screenshot=" + win_path(work, name), as_url(work, "harness.html", query + f"&widths={width}&shot={width}")], capture_output=True, text=True, timeout=120)


class Tally:
    def __init__(self):
        self.bad = []; self.n = 0

    def ok(self, cond, label, detail=""):
        self.n += 1
        if not cond:
            self.bad.append(f"{label} {('— ' + str(detail)[:300]) if detail != '' else ''}")


def check_grid(T, res, label, expect_diamonds):
    for g in res["grid"]:
        tag = f"{label} {g['t']} w{g['w']} r{g['range']}"
        T.ok(g.get("drawn"), tag + ": chart drawn", g.get("text", ""))
        if not g.get("drawn"):
            continue
        pw = g["x1"] - g["x0"]
        T.ok(g["x1"] > g["x0"] and pw >= 0.5 * g["W"], tag + ": plot at least half the width", (g["x0"], g["x1"], g["W"]))
        T.ok(g["price"] and g["pricePts"] > 50 and g["price"][0] >= g["x0"] - 1 and g["price"][1] <= g["x1"] + 1, tag + ": price line inside the plot", (g["price"], g["x0"], g["x1"]))
        T.ok(g["relDrawn"] and g["rel"][0] >= g["x0"] - 1 and g["rel"][1] <= g["x1"] + 1, tag + ": relative line inside the plot", (g["rel"], g["x0"], g["x1"]))
        T.ok(g["maxLabel"] <= 60, tag + ": no label over 60 characters", g["maxLabel"])
        T.ok(g["maxRight"] <= g["W"] + 0.5 and g["relLabRight"] <= g["W"] + 0.5, tag + ": labels end inside the chart", (g["maxRight"], g["relLabRight"], g["W"]))
        want = expect_diamonds.get(g["t"])
        if want == 0:
            T.ok(g["diamonds"] == 0 and g["callLines"] == 0 and not any(re.match(r"(QUB|KRW)-", s) for s in g["labels"]) and g["held"], tag + ": no call drawn, and the note says so", (g["diamonds"], g["held"]))
        elif want == "some":
            T.ok(g["diamonds"] > 0 and not g["held"], tag + ": calls drawn", g["diamonds"])


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--data", required=True); ap.add_argument("--work"); ap.add_argument("--shots", action="store_true"); ap.add_argument("--page"); a = ap.parse_args()
    chrome = chrome_path()
    work = pathlib.Path(a.work or f"/mnt/c/Users/{os.environ.get('USER', 'user')}/AppData/Local/Temp/lvtest")
    try:
        work.mkdir(parents=True, exist_ok=True)
        if not (work / "d3.min.js").exists():
            urllib.request.urlretrieve(D3_URL, work / "d3.min.js")
    except Exception as e:
        print(f"levels_page_rig: UNKNOWN, could not prepare {work} or fetch d3 ({type(e).__name__}: {e})"); sys.exit(2)
    if not chrome:
        print("levels_page_rig: UNKNOWN, no Chrome found; nothing was drawn or checked"); sys.exit(2)
    data = build_harness(a.data, work, a.page)
    T = Tally()
    get = lambda q: load(chrome, work, q)

    # A. the data as built
    base = get("")
    if base is None:
        print("levels_page_rig: UNKNOWN, Chrome returned no result block; nothing was checked"); sys.exit(2)
    built_state = {r["ticker"]: r.get("odds_state") for r in data["summary"]}
    check_grid(T, base, "A as built", {t.lower(): ("some" if s == "ON" else 0) for t, s in built_state.items()})
    T.ok(not base["faults"], "A: no drawing threw and nothing was written outside a drawing", base["faults"][:3])
    T.ok(base["skeletons"] == 0, "A: no placeholder left on the page", base["skeletons"])
    T.ok(all(base["tips"]), "A: the tooltip fills on both charts", base["tips"])
    for t, Tk in (("qqq", "QQQ"), ("kre", "KRE")):
        pg = base["page"][t]; s = next(r for r in base["summary"] if r["ticker"] == Tk)
        T.ok(pg["tiles"][1].startswith("Recorded zone or gap the close sits inside") and pg["tiles"][2].startswith("Nearest recorded level above") and pg["tiles"][3].startswith("Nearest recorded level below"), f"A {t}: tile titles", pg["tiles"])
        for i, key in ((2, "next_above"), (3, "next_below")):
            lvl = (s[key] or "none").split(" (")[0]; state = (s[key] or "").rsplit("; ", 1)[-1].rstrip(")") if s[key] and s[key] != "none" else ""
            T.ok(lvl in pg["tiles"][i] and (not state or ("State: " + state) in pg["tiles"][i]), f"A {t}: tile {key} shows the summary's level and state", (pg["tiles"][i], s[key]))
        T.ok("Prices through" in pg["status"] and "Status updated" in pg["status"], f"A {t}: prices date and status date both shown", pg["status"])
        T.ok(pg["levelRows"] + 0 <= pg["allRows"] and pg["allRows"] == len(data["levels_" + t]), f"A {t}: every level row is on the page", (pg["levelRows"], pg["allRows"], len(data["levels_" + t])))
        T.ok("+0.0%" not in " ".join(pg["tiles"]) and not any(d in ("+0.0%", "-0.0%") for d in pg["dist"]), f"A {t}: no distance printed as zero", pg["dist"])
    noted = sorted(r["id"] for r in data["levels_kre"] if r.get("caveat"))
    T.ok(sorted(base["page"]["kre"]["caveats"]) == [i for i in noted if any(r["id"] == i and r.get("fold") != "far" for r in data["levels_kre"])], "A kre: the ex-dividend note stands on the rows the data names, and only those", (base["page"]["kre"]["caveats"], noted))
    T.ok(base["page"]["qqq"]["caveats"] == [i for i in sorted(r["id"] for r in data["levels_qqq"] if r.get("caveat"))], "A qqq: no stray note", base["page"]["qqq"]["caveats"])
    for c in base["calls"]:
        conf = base["conf"][c["id"]]; row = next(r for r in data["calls"] if r["id"] == c["id"])
        T.ok((c["full"] == conf) or (not c["full"] and conf in c["odds"]) , f"A call {c['id']}: the whole Confidence cell is on the page", (len(c["full"]), len(conf)))
        T.ok(len(c["lead"]) <= 60 and (not row.get("mark") or c["lead"].startswith(row["mark"])), f"A call {c['id']}: the current mark leads, short", c["lead"])
        if row["status"] == "OPEN" and built_state.get(row["ticker"]) != "ON":
            T.ok("Kept for grading" in c["status"], f"A call {c['id']}: marked as kept for grading", c["status"])
        T.ok(bool(c["caveat"]) == bool(row.get("caveat")), f"A call {c['id']}: note where the data has one", c["caveat"][:40])
    T.ok("Today in New York is" in base["dates"]["note"] and base["summary"][0]["built"] in base["dates"]["note"] and "calendar file last changed" in base["dates"]["note"], "A: dates note shows today, the build date and the calendar files", base["dates"]["note"])

    # B. one fund ON, the other OFF; C. the reverse with unavailable
    b = get("odds_qqq=ON&odds_kre=OFF")
    check_grid(T, b, "B qqq ON kre OFF", {"qqq": "some", "kre": 0})
    T.ok("ODDS OFF" in b["page"]["kre"]["status"] and "lv-odds-off" in b["page"]["kre"]["oddsClass"], "B kre: ODDS OFF stands in the strip", b["page"]["kre"]["status"])
    T.ok("Odds on" in b["page"]["qqq"]["status"] and "OFF" not in b["page"]["qqq"]["status"], "B qqq: on, untouched by the other fund", b["page"]["qqq"]["status"])
    T.ok(all(("Kept for grading; odds off" in c["status"]) == (c["id"].startswith("KRW") and c["status"].startswith("OPEN")) for c in b["calls"]), "B: only KRE's open calls are marked kept for grading", [(c["id"], c["status"]) for c in b["calls"]])
    T.ok(not b["faults"], "B: no fault", b["faults"][:3])
    c = get("odds_qqq=UNAVAILABLE&odds_kre=ON")
    check_grid(T, c, "C qqq UNAVAILABLE kre ON", {"qqq": 0, "kre": "some"})
    st = c["page"]["qqq"]["status"]
    T.ok("unavailable" in st and "Odds on" not in st and "ODDS OFF" not in st and "not available" in st, "C qqq: status unavailable, never on", st)
    old = get("fixture=olddata")
    check_grid(T, old, "C2 files from before the repair", {"qqq": 0, "kre": 0})
    T.ok("unavailable" in old["page"]["qqq"]["status"] and "unavailable" in old["page"]["kre"]["status"] and not old["faults"], "C2: old files read as status unavailable, no fault", (old["page"]["kre"]["status"], old["faults"][:2]))

    # D. label fixtures
    d = get("odds_qqq=ON&odds_kre=ON&fixture=long")
    check_grid(T, d, "D 5,000-character fixture", {"qqq": "some", "kre": "some"})
    q3 = next(x for x in d["calls"] if x["id"] == "QUB-03")
    T.ok(len(q3["full"]) > 5000 and q3["full"] == d["conf"]["QUB-03"], "D: the long history is whole behind the disclosure", len(q3["full"]))
    e = get("odds_qqq=ON&odds_kre=ON&fixture=nomark")
    q1 = next(x for x in e["calls"] if x["id"] == "QUB-01")
    labs = [s for g in e["grid"] if g["t"] == "qqq" and g.get("drawn") and g["w"] == 1163 for s in g["labels"] if s.startswith("QUB-01")]
    T.ok("could not be read" in q1["lead"] and "45%" not in q1["lead"] and labs and all("%" not in s for s in labs), "D2: no mark is taken from the history", (q1["lead"], labs[:1]))

    # E. tiles: a filled gap selected
    f = get("fixture=filled")
    tiles = f["page"]["qqq"]["tiles"]
    T.ok("Filled (" in tiles[1] and "open" not in tiles[1].lower().replace("recorded zone or gap the close sits inside", ""), "E: a filled gap around the close reads as filled", tiles[1])
    T.ok("State: Filled (" in tiles[3] and "open" not in tiles[3].lower(), "E: a filled gap that is nearest below stays selected and reads as filled", tiles[3])
    brk = [t for t in base["page"]["qqq"]["tiles"] + base["page"]["kre"]["tiles"] if "Tested: broke" in t]
    T.ok(True if not any("broke" in (r.get("state_note") or "") for s in ("levels_qqq", "levels_kre") for r in data[s] if r["id"] in " ".join(x["next_above"] + x["next_below"] for x in base["summary"])) else bool(brk), "E: a broken level that is nearest stays selected with its state", brk[:1])

    # F. dates
    built_day = base["summary"][0]["built"][:10]
    far = get("today=2027-06-01")
    for t in ("qqq", "kre"):
        T.ok("No date today or later in this snapshot" in far["page"][t]["next"] and built_day in far["page"][t]["next"] and "None registered" not in far["page"][t]["next"], f"F {t}: an old snapshot says it has no upcoming date", far["page"][t]["next"])
    T.ok(len(far["dates"]["past"]) >= 3, "F: passed market dates are in recent history", len(far["dates"]["past"]))
    ev = sorted({r["date"] for r in data["events"] if r["kind"] == "market date"})
    if len(ev) >= 2:
        mid = ev[len(ev) // 2]
        m = get("today=" + mid)
        want = [r for r in data["events"] if r["date"] == mid]
        T.ok(any("(today)" in row for row in m["dates"]["ahead"]) and all(mid[5:7] for _ in want), "F: a row dated today stays in the table as today", m["dates"]["ahead"][:2])
        before = [r for r in data["events"] if r["kind"] == "market date" and r["date"] < mid]
        T.ok(len(m["dates"]["past"]) == len(before) and all("(today)" not in p for p in m["dates"]["past"]), "F: market dates before today moved to recent history, and only those", (len(m["dates"]["past"]), len(before)))
    o = get("today=2026-12-20&fixture=overdue")
    T.ok("Overdue desk grade" in o["page"]["kre"]["next"] and "pending when this snapshot was built" in o["page"]["kre"]["next"] and o["dates"]["ahead"][0].startswith("Overdue")
         and not any("Fixture grade owed" in p for p in o["dates"]["past"]), "F: a passed desk grade is overdue, not history", (o["page"]["kre"]["next"][:120], o["dates"]["ahead"][:1]))
    ny = get("now=2026-12-21T03:30:00Z")
    T.ok("Sun Dec 20, 2026" in ny["dates"]["note"], "F: 03:30 UTC on 12/21 is still Sunday 12/20 in New York", ny["dates"]["note"][:60])
    ny2 = get("now=2026-12-21T05:30:00Z")
    T.ok("Mon Dec 21, 2026" in ny2["dates"]["note"], "F: 05:30 UTC on 12/21 is Monday 12/21 in New York", ny2["dates"]["note"][:60])
    ne = get("fixture=noevents")
    T.ok("No date today or later in this snapshot" in ne["page"]["qqq"]["next"] and not ne["faults"], "F: an empty dates file says the snapshot has none", ne["page"]["qqq"]["next"])

    bw = get("fixture=badwrite")
    T.ok(any("outside a drawing" in f for f in bw["faults"]), "G: the watcher catches a write outside a drawing (its own falsification)", bw["faults"][:2])

    if a.shots:
        shot(chrome, work, "odds_qqq=ON&odds_kre=OFF", "shot_desktop_qqqON_kreOFF.png", 1163)
        shot(chrome, work, "odds_qqq=ON&odds_kre=OFF", "shot_narrow_qqqON_kreOFF.png", 360, 9000)
        shot(chrome, work, "", "shot_desktop_as_built.png", 1163)
        shot(chrome, work, "odds_qqq=ON&odds_kre=ON&fixture=long", "shot_desktop_long_fixture.png", 1163)
    print(f"levels_page_rig: {T.n - len(T.bad)} of {T.n} checks passed" + (f"; screenshots in {work}" if a.shots else ""))
    for bline in T.bad:
        print("  FAIL " + bline)
    sys.exit(1 if T.bad else 0)


if __name__ == "__main__":
    main()
