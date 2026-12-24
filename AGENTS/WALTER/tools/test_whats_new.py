"""whats_new.py: a failed scan must never read as quiet, and nothing new must never be hidden."""
import importlib.util, pathlib
P = pathlib.Path(__file__).with_name("whats_new.py")
s = importlib.util.spec_from_file_location("whats_new", P); w = importlib.util.module_from_spec(s); s.loader.exec_module(w)
LANE = "[health]\n  OK   last_run X\n  MED  feed newsweep status=degraded\n[NEW breaches to ROUTE — {n}]\n{b}\n[GPU_FINANCE_REVIEW — {g} open]\n[suppressed — 8]\n  fred:UMCSENT\n"


def test_failed_scan_is_unknown():
    for n in w.SCANS:
        assert "UNKNOWN" in w.section(n, None, "TimeoutExpired")[0] and "UNKNOWN" in w.section(n, 99, "x")[0]


def test_filing_watch_with_unread_issuer_is_unknown():
    assert "UNKNOWN" in w.section("Company filings", 2, "  UNREAD AAA: OSError")[0]


def test_empty_output_is_unknown():
    assert "UNKNOWN" in w.section("Floods", 0, "")[0] and "UNKNOWN" in w.section("News lane", 0, "garbage")[0]


def test_new_breach_shown_and_suppressed_not():
    t = "\n".join(w.section("News lane", 0, LANE.format(n=1, b="  fred:HY:red 290", g=2)))
    assert "fred:HY:red 290" in t and "GPU_FINANCE_REVIEW 2" in t and "degraded" in t and "UMCSENT" not in t


def test_docket_overdue_due_closed_and_other_desk():
    rows = ["2026-12-20\tlate\tWALTER\tPENDING", "2026-12-26\tsoon\tWALTER\tPENDING", "2026-12-20\tdone\tWALTER\tRESOLVED x",
            "2026-12-20\tother\tBOND\tPENDING", "2026-12-20\tshared\tPROME / WALTER\tPENDING", "2026-12-19\told\tWALTER\tTOMBSTONE x", "2027-02-01\tfar\tWALTER\tPENDING"]
    got = w.docket("\n".join(rows), "2026-12-24")
    assert len(got) == 2 and "OVERDUE" in got[0] and "soon" in got[1]
