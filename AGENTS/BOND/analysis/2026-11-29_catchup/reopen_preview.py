"""AUDIT-ONLY preview of December refunding reopening bars (2026-11-29).
The pre-announcement TA_WS upcoming rows carry no originalSecurityTerm or maturityDate,
so grade_auction.py's pre-print path maps 91282CRX1 to '9-Year 11-Month' and 912810UY2 to
'29-Year 11-Month' and reports GAP. This calls the grader's own load() and bench() with the
cycle term the grader will assign once the rows are announced (10-Year, 30-Year).
NOT a frozen snapshot; the registered freeze is the 12/3 session's, through the tool."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "monitors"))
import grade_auction as g
recs = g.load()
for cusip, term, date in (("91282CRX1", "10-Year", "2026-12-08"), ("912810UY2", "30-Year", "2026-12-10")):
    b = g.bench(recs, term, False, date, 12)
    print(f"\n### {cusip} {term} reopening, auction {date} — AUDIT-ONLY PREVIEW, not a freeze")
    g.show_bars(b, term)
    print("  published-2dp:", {k: g.published_bar(v) if v is not None else None for k, v in
          (("ind_min", b["ind"]["min"]), ("dlr_max", b["dlr"]["max"]), ("btc_min", b["btc"]["min"]),
           ("p15", b.get("ind_p15")), ("p15_reopen", b.get("ind_p15_reopen_only")))}, "n_reopen", b.get("n_reopen"))
