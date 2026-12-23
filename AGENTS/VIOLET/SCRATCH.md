# VIOLET — session handoff

**As of:** December 22, 2026 (Tuesday), after the close. Will's own window (laptop, Claude Code, Opus 5.6).
- **Canonical numbers:** [STATUS](STATUS.md). KB-VIO-449 to 454.

## CHANGES SINCE (12/21 16:31 ET → 12/22 after the close)

- 12/21 official: VIX 17.00, VIX3M/VIX 1.1700, VVIX 87.38, SKEW 150.70, COR1M 12.38.
- 12/22 vendor: S&P -0.42%, SMH -4.74%, VIX 17.27 (+0.27), in line.

## WHAT I DID

- **Coiled spring retested: no measured edge** (88% of fires v 85-91% of comparable periods). Thesis v4.2; the 92-94% as a signal and the 2% size line withdrawn (KB-VIO-452; packets to TERRY, RED, PROME).
- **Cheap-tail alert tested: no measured edge**, and the modelled trade lost on average (KB-VIO-453, thesis v4.2.1). Will ruled A (18:32 ET): information only, never again a decision for him.
- **Seven gauges tested against the VIX level: none passed** (KB-VIO-454; wording narrowed after CATO's review). Convergence total: history too short, forecasting value unassessed; do not rebuild it in hindsight.
- **Files and tools overhaul at Will's request** (MAINTENANCE 2026-12-22): new `settle_ledgers.py`; FRED, CFTC, yen and MOVE sources repaired; F-B stage removed; documents, KB and outbox cleared; both pages refreshed.
- D:L1803's 12/21 leg; tape read (KB-VIO-451).

## NEXT SESSION (Wed 12/23 after the close, D:L1803)

1. Run `boot.py` whole: it is safe again and writes the 12/22 official rows. If its first step says "still owed", Cboe had not posted; rerun `settle_ledgers.py` later. Then certify KB-VIO-451.
2. BEA 12/23 08:30 ET: VIX9D/VIX before, close after. HENRY owns the substance.
3. Post-expiry test through 12/24: moves over 1% count AGAINST expiry-amplified moves. Two of two under 1%.
4. If cheap-tail completes (VIX 16 or less): note it on STATUS only. No packet, no ask (Will, 12/22).
5. Re-score the convergence matrix (last scored on 12/18), concentration included: ask HENRY's surface (last read 11/27).
6. Only after 1 to 5, and on Will's word: plan the index vs single-stock study. First check how far VIXEQ/VIX differs from COR1M (`research/2026-12-22_next-work/READ.md`).

## CARRY-FORWARD

- Read `PROME/registry/SITE_STOPS.md` before any fetch by hand.
- Cboe revises closes after posting (KB-VIO-429). `settle_ledgers.py` picks a revision up when it runs over that session.
- Yahoo's VIX daily bar moves after 16:15 ET. Never grade on it.
- The HY and CCC cells dated 1/04 fall on index arithmetic (HY about 8 to 19bp). Not relief; see STATUS Credit line.
- `workbook/KB.tsv`: append in binary with CRLF. `regime_termination.py` rewrites a research file on every run: restore it from HEAD.
- **My 12/18 re-price condition for TERRY was faulty** (a 20-session window keeps December's moves to 1/08); corrected by packet 12/22: count only sessions from 12/23.
- **The VIX +30% / HY 25bp row STAYS RED (WILL_QUEUE 961 B, 20:14 ET 12/22, replacing his A of 20:13).** A fire is a separate sent file to HENRY and RED. Do not raise orange again unless both have said whether they want the push kept.
- Will has not answered the suggested plainer name "crash cover stays expensive".

## OPEN HYPOTHESES (unscored unless registered)

Registered: **VIO-PRED-14** (a VIX close at 20.00 or more, 12/21 to 1/15, 55%); day 1 no (official), day 2 no (vendor). Unscored to 1/15: 25 or more 18%; 30 or more 7%; 15 or less 35%.
