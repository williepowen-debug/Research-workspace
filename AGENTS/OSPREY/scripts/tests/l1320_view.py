"""L1320 re-pin helper (2026-12-01): the pre-L1320 verdict, read off the new hint ranking.

Since L1320 `diff()` never returns a strike_id: it returns ("NONE"|"UNDATED", hints), hints ranked best first, each
(key, strike_id, shared_tokens, facility) with key[0] True exactly when the pre-L1320 rule would have absorbed.
The OWED-45 tests (AC-W1..W13) pinned that ranking and that strength test; both are KEPT unchanged and now order
HINTS. So those tests are re-pinned, not deleted: where a test said "absorbs into X" it now reads "the FIRST HINT is
STRONG and names X"; where it said "NONE, weak near-match X" it reads "the first hint is WEAK and names X".
`sv()` returns the old 4-tuple shape (verdict, shared, facility, weak_id) computed from the first hint, so each
re-pinned assertion keeps its own text. `verdict` is a VIEW of hint strength, never a ledger_match value: the FEED
row of every such candidate is NONE (asserted end to end in test_strike_feed_L1320.py)."""


def sv(m, cand, ledger):
    label, hints = m.diff(cand, ledger)
    assert label in ("NONE", "UNDATED"), f"L1320 AC-N1 broken: diff returned {label!r}"
    if not hints:
        return (label, [], "", "")
    key, sid, shared, fac = hints[0]
    if key[0]:
        return (sid, shared, fac, "")      # first hint STRONG (the old rule would have absorbed into sid)
    return (label, shared, fac, sid)       # first hint WEAK (the old rule named sid as a weak near-match)
