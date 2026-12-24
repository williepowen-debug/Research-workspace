"""filing_watch.py: no network. Each test names the failure it guards."""
import importlib.util, json, pathlib
import pytest
P = pathlib.Path(__file__).with_name("filing_watch.py")
spec = importlib.util.spec_from_file_location("filing_watch", P); fw = importlib.util.module_from_spec(spec); spec.loader.exec_module(fw)
N = dict(ticker="AAA", cik=1, group="G", owners="X", eight_k=True)


def sub(*rs):
    k = ("form", "filingDate", "accessionNumber", "primaryDocument", "items")
    return json.dumps({"filings": {"recent": {n: [r[i] for r in rs] for i, n in enumerate(k)}}})


def acc(i): return f"0000000001-26-{i:06d}"


def test_every_wanted_form_is_listed_and_late_notice_first():
    s = sub(("8-K", "2026-12-20", acc(1), "a", "2.04"), ("10-K", "2026-12-16", acc(2), "b", ""), ("NT 10-Q", "2026-12-04", acc(3), "c", ""),
            ("8-K", "2026-12-20", acc(4), "d", "8.01"), ("4", "2026-12-20", acc(5), "e", ""))
    new, err, blind = fw.scan([N], {"since": "2026-12-01", "done": {}}, lambda u: s)
    assert [r["acc"] for r in new] == [acc(3), acc(2), acc(1)] and not err and not blind


def test_8k_left_to_the_collector_when_marked_no():
    s = sub(("8-K", "2026-12-20", acc(1), "a", "2.04"), ("10-K", "2026-12-16", acc(2), "b", ""))
    new, _, _ = fw.scan([dict(N, eight_k=False)], {"since": "2026-12-01", "done": {}}, lambda u: s)
    assert [r["acc"] for r in new] == [acc(2)]


def test_done_filing_does_not_return_but_undone_one_does():
    s = sub(("10-K", "2026-12-16", acc(2), "b", ""), ("10-Q", "2026-12-15", acc(6), "b", ""))
    new, _, _ = fw.scan([N], {"since": "2026-12-01", "done": {acc(2): []}}, lambda u: s)
    assert [r["acc"] for r in new] == [acc(6)]


def test_unread_issuer_is_reported_not_dropped():
    def bad(u): raise OSError("x")
    new, err, _ = fw.scan([N], {"since": "2026-12-01", "done": {}}, bad)
    assert new == [] and err == [("AAA", "OSError")]


def test_issuer_with_no_report_is_named_blind():
    _, _, blind = fw.scan([N], {"since": "2026-12-01", "done": {}}, lambda u: sub(("4", "2026-12-20", acc(5), "e", "")))
    assert blind == ["AAA"]


def test_broadcom_sentence_is_caught():
    t = fw.text_of("<div>We did a deal. The maximum potential liability under the RVGs is capped at $<span> 43 </span>billion .</div>")
    assert any("$43 billion" in s for s in fw.sentences(t))


def test_forward_looking_boilerplate_is_not_a_guarantee():
    assert fw.sentences("Forward-looking statements are not guarantees of future performance and may differ by 10% or more.") == []


def test_changed_figure_is_new_and_unchanged_sentence_is_not():
    a, b = "Our guarantee is capped at $29 billion under the leases today.", "Our guarantee is capped at $43 billion under the leases today."
    assert fw.new_sentences([a, b], [a]) == [b]


def test_names_file_is_well_formed():
    n = fw.load_names(); assert len(n) >= 40 and len({x["cik"] for x in n}) == len(n) and all(x["owners"] for x in n)
