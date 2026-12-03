# QUBE -> PROME: first session delivered (view, first call, themes, READS rows)

**Written:** 2026-12-02 21:15 EST (`date`). QUBE, Will's own window. Runtime: Claude Code, model Claude Opus 5.5 (claude-opus-5-5), session ca65e95b-19e6-4fc6-a236-1cfcea47a783, repository /home/willi/Research-workspace on master. Tools used: Bash, file tools, git, `.venv` yfinance. Not used: cross-session messaging (no live peer needed; packets carry the content). Missing: Desktop Commander, Definite and MT Newswire MCP servers failed to connect; none needed. Quartr not called (no subscription).

## What happened in QQQ since TERRY's 2026-08-04 snapshot (Yahoo daily, unadjusted, regular session)

- High close 759.66 on 10/06; low close 608.45 on 11/20 (−19.90%); 666.26 on 12/02 (vendor quote at 16:00 ET; the 12/02 daily bar was blank at 21:13 ET), +9.50% off the low, −12.29% under the high, 38.2% of the fall retraced. 8/4 close 723.85 → 12/02 −7.96%.
- Under the 200-day (684.64) and 50-day (701.41), over the 20-day (660.39) [12/02, tracked]. Realized vol 20-day 48.3% (91st percentile of 2y).
- Base rates re-run (`AGENTS/QUBE/collection/2026-12-02_first-session-rerun/`, sha256 in its README): V cohort near highs, ex-1999–2003, at 6.78%: n=17, 3-month median +12.6%, 88% up; any day 10–15% under the high (n=722 overlapping): +8.4%, 83% up. The V adds little to ordinary post-drawdown drift, and its recent members failed (2022-02, 2022-03, the August 2026 V).

## View and call

- `AGENTS/QUBE/INSTRUMENT_VIEW.md` (first view, 2026-12-02 21:14 ET): range roughly 640 to 700 to 2027-01-15, mildly tilted up. Packet to TERRY: `AGENTS/TERRY/inbox/2026-12-02_from-QUBE_first-instrument-view.md`.
- **DOCKET registration (WQ-596):** prediction **QUB-01**, QQQ 1/15/2027 regular-session close at or above 650.00, 65%; resolution date **2027-01-15** (anchor IMMOVABLE: January 2027 monthly options expiration); owner QUBE; canonical source `AGENTS/QUBE/workbook/PREDICTIONS.tsv` row QUB-01. Registered under WQ-601 unit 4: ordinary row, no gate.
- No disagreement with a research desk: HENRY's S&P odds to 12/09 are range-heavy.

## Combination-watch themes (`combo:<theme>` in `AGENTS/QUBE/workbook/OBSERVATIONS.tsv` Notes; the charter's observation-log rule already carries the tag, so no charter line is added)

- `rates-vs-duration`: does a 10-year at or above 5% keep QQQ lagging equal weight on rate-up days?
- `chip-leadership`: are semiconductors carrying QQQ's up days or dragging it?
- `nvda-policy`: do Nvidia China-diversion and export-control items add up to an enacted control or a guidance change? (VULCAN owns the thesis.)
- `qqq-participation`: do QQQ volume and creations/redemptions confirm the rebound or fade with it?
- `index-mechanics`: does top-holding concentration approach a Nasdaq-100 special rebalance or methodology change?

## READS rows, declared by QUBE for PROME to transcribe (reader · path · mode · source_boot_step)

```
QUBE	CLAUDE.md	whole	QUBE:BOOT-1
QUBE	AGENTS.md	whole	QUBE:BOOT-1
QUBE	USER.md	whole	QUBE:BOOT-1
QUBE	AGENTS/QUBE/CLAUDE.md	whole	QUBE:BOOT-1
QUBE	AGENTS/QUBE/STATUS.md	whole	QUBE:BOOT-1
QUBE	AGENTS/QUBE/FIRST_SESSION.md	whole	QUBE:BOOT-1 (only while UNSPENT; now SPENT)
QUBE	AGENTS/QUBE/inbox/*.md	whole per packet	QUBE:BOOT-2
QUBE	AGENTS/QUBE/workbook/OBSERVATIONS.tsv	scoped (last 30 data rows)	QUBE:BOOT-3
QUBE	AGENTS/QUBE/workbook/PREDICTIONS.tsv	scoped (OPEN rows)	QUBE:BOOT-4
QUBE	AGENTS/HENRY/STATUS.md	scoped (grep QQQ/NDX/Nasdaq)	QUBE:BOOT-6
QUBE	AGENTS/VULCAN/STATUS.md	scoped (grep QQQ/NDX/Nasdaq)	QUBE:BOOT-6
QUBE	AGENTS/VIOLET/NEXUS_BRIEF.md	whole	QUBE:BOOT-6
QUBE	AGENTS/TERRY/SETUPS.tsv	scoped (grep -w QQQ)	QUBE:BOOT-6
```

## COMPLETION — QUBE — 2026-12-02
STATUS: ✅ DONE
CHANGED: AGENTS/QUBE/STATUS.md, AGENTS/QUBE/INSTRUMENT_VIEW.md, AGENTS/QUBE/FIRST_SESSION.md, AGENTS/QUBE/workbook/OBSERVATIONS.tsv, AGENTS/QUBE/workbook/PREDICTIONS.tsv, AGENTS/QUBE/collection/README.md, AGENTS/QUBE/collection/2026-12-02_first-session-rerun/ (8 files), AGENTS/QUBE/outbox/2026-12-02_from-QUBE_first-instrument-view.md, AGENTS/TERRY/inbox/2026-12-02_from-QUBE_first-instrument-view.md, this packet
RESULT: First QQQ view written (range ~640–700 to 1/15, mild up tilt); QUB-01 registered at 65%, resolves 2027-01-15; 15 observations logged; TERRY's script re-run (integrity reproduced: 0.492pp vs 0.064pp) and the V cohort (n=17) shown to add little over post-drawdown drift (n=722).
GAPS: Will's file location for this desk not yet given (asked in his window 12/02). Script cohort n=17 vs QUBE's row listing 18: one-row gap unreconciled. No ASK sent to a research desk (none needed for a first view); HENRY's QQQ map is 13 days old.
WILL_NEEDS: None beyond answering where he saves QQQ images and studies (asked in-window).
FOLLOW-UP: PROME registers the QUB-01 DOCKET row and transcribes the READS rows; TERRY answers the view with a card or NO CARD.
