"""Candidate additions to NOISE_TITLE_PATTERNS, run on every unique December headline in the lane."""
import json, re, glob, sys, collections
NEW = [
  # Bahrain race coverage from the sport's own site; Cadillac, TWG and GM stories stay (SHADE's Mark Walter names)
  r"^(?!.*\b(Cadillac|TWG|GM|Walter|Guggenheim)\b).* - Formula 1$",
  r"\b(Bigg Boss|WFCC|Cricket Prediction Market)\b",
  r"\bLive (Score|Stream Online)\b",
  r"\bCelebrity Net Worth$",
  # automated price, market-cap and fund pages
  r"\bPrice (January|February|March|April|May|June|July|August|September|October|November|December) \d+ \d{4} - Robinhood$",
  r"\bMarket Cap – .* - TradingView$",
  r"\bETF Holdings - Quiver Quantitative$",
  r"\bTrue Worth: A Complete Analysis\b",
]
RX = [re.compile(p, re.I) for p in NEW]
def walk(x):
    if isinstance(x, list):
        for i in x: yield from walk(i)
    elif isinstance(x, dict):
        if "title" in x: yield x
        else:
            for v in x.values(): yield from walk(v)
T = {}
for f in glob.glob("/home/willi/Research-Intake/data/2026-12-*/news.json"):
    for i in walk(json.load(open(f))): T.setdefault(i["title"], i)
hit = [(next(n for n, r in enumerate(RX) if r.search(t)), i["label"], t) for t, i in T.items() if any(r.search(t) for r in RX)]
print(len(T), "titles;", len(hit), "removed =", f"{len(hit)/len(T):.1%}")
for h in sorted(hit): print(h[0], h[1], "|", h[2][:125])
