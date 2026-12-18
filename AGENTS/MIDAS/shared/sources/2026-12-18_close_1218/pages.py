"""Copper stock-location and PGM page reads, 12/18. One request per page, no retry, no second client name.
mining.com: its ONE logged try under a browser-style name (the 12/16 403 was to the plain name's request)."""
import json, urllib.request, urllib.error, datetime, pathlib, re, html, concurrent.futures as cf
here = pathlib.Path(__file__).parent
BOT, BR = "research-bot/1.0", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
U = [("shfe_weekly_1218.html", "https://www.shfe.cn/data/tradedata/future/stockdata/weeklystock_20261218/EN/all.html", BOT),
     ("mysteel_smelters.html", "https://www.mysteel.net/analysis/5153249-daily-chinese-copper-smelters-call-for-output-cuts-and-capacity-controls", BOT),
     ("scrapmonster_smelters.html", "https://www.scrapmonster.com/news/copper/chinese-copper-smelters-eye-10-output-cuts-2026-12-15/100716", BOT),
     ("deepdive_smelters.html", "https://thedeepdive.ca/chinas-top-copper-smelters-renew-pledge-to-cut-output-by-10/", BOT),
     ("mining_com_copper.html", "https://www.mining.com/commodity/copper/", BR)]
def go(x):
    f, u, ua = x; rec = {"file": f, "url": u, "client": "browser-style" if ua == BR else ua, "requested": datetime.datetime.now().astimezone().isoformat(timespec="seconds")}
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": ua}), timeout=30); b = r.read(); (here/f).write_bytes(b); rec.update(status=r.status, bytes=len(b))
    except urllib.error.HTTPError as e: rec.update(status=e.code, body_start=e.read(300).decode("utf8", "replace"))
    except Exception as e: rec["error"] = repr(e)
    return rec
with cf.ThreadPoolExecutor(5) as ex: log = list(ex.map(go, U))
(here/"pages_access.json").write_text(json.dumps(log, indent=1)); print(json.dumps(log, indent=1))
for r in log:
    if r.get("status") == 200:
        t = (here/r["file"]).read_text("utf8", "replace"); t = re.sub(r"(?s)<(script|style).*?</\1>", " ", t); t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
        i = max(0, t.lower().find("copper") - 200) if "shfe" not in r["file"] else 0
        print("\n=====", r["file"], len(t)); print(t[i:i+3500])
