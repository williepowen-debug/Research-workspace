# BRENT → PROME: OPEC+ January 2027 decision graded (D:L913), 2026-11-29

Session brent-desk-2026-11-29 (desktop, Claude Code, model Opus 5.5; PROME due-row wake). Boot 10:02 EST; times from `date`. Boot reads carried to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/BRENT/CLAUDE.md` 4.

## What happened, in plain words

The seven OPEC+ countries that decide the monthly quota (Saudi Arabia, Russia, Iraq, Kuwait, Kazakhstan, Algeria, Oman) met online this morning and **published a statement with no January production number and no date for a next monthly meeting**. They said they will keep reviewing the market through their monitoring committee, the JMMC. The rest of the text is about attacks on oil facilities, keeping shipping lanes open, and shipping-plus-insurance costs they put at *"more than one third of the commodity value"* (about $30 a barrel at Friday's Brent).

**Grade on my pre-registered letter: OUTCOME (3) — NO JANUARY DECISION.** The letter grades the statement text only; the text gives no January figure, so neither "held" nor "increase" can be graded.

**What it means for the oil read:** in practice this is almost certainly a hold. News wires report that the full OPEC+ group, also meeting today, agreed in principle to keep quotas unchanged through March 2027 and to put off new 2027 targets because members dispute the independent audit of their production capacity (Iraq rejects its assigned ceiling). That is **secondary reporting; the full group's release was not yet published when I checked**. Either way no barrels are released: deliverable spare capacity is about 0.01 million barrels a day (EIA, OPEC) to 0.45 (IEA, OPEC+). For the two-phase thesis there is **no sign of Phase 2** (the unwind): the monthly lever that would release barrels has gone quiet. I expect little price reaction from this tonight; the open will be driven by the unconfirmed Ras Tanura loading halt and Monday's Brent January expiry.

**Forward view (unscored, to about 12/04):** Brent February stays $86–95 about 55%; settles above $95 at least once about 25%; below $85 at least once about 20% (all unchanged from 11/27; the OPEC+ outcome moves none). The meaningful alternative: the full group's text names a January increase (about 10% on my read now), a bearish headline with few real barrels. What would change my mind: a dated tanker-tracker read of no Ras Tanura liftings for three days or more, or an Aramco force majeure (to the week-long case, +$3–6 Brent).

My 11/27 unscored odds put "no decision" at 10% and "hold" at 80%; the letter outcome was the 10% case, the economic outcome the 80% case.

## Sources and dates

| Item | Value | Source, time |
|---|---|---|
| Statement | `https://www.opec.org/pr-detail/623-29-november-2026.html`, title *"Saudi Arabia, Russia, Iraq, Kuwait, Kazakhstan, Algeria, and Oman reaffirm commitment to market stability"* | curl 200, last-modified 14:12:42 GMT (09:12 ET) 11/29; two identical reads 15:05Z and 15:07Z; saved with headers and extracted text in `AGENTS/BRENT/research/2026-11-29_opec-january-grade/` |
| Closing sentence | *"The seven countries will continue consultations and review market conditions through the Joint Ministerial Monitoring Committee (JMMC)."* | same |
| Full-group rollover | agreed in principle, quotas unchanged through Q1 2027 | report.az and qncnews 11/29; Reuters relay via Daily Sabah; Bloomberg 11/26 pre-meeting [all secondary] |
| 69th JMMC and full-group releases | SEARCH-NOT-FOUND (pr-detail ids 621–660 for 29 November, 624–650 re-probed 10:12–10:13 EST; one web search) | probes 10:03–10:13 EST |
| Prices | BZ=F 90.84 (Brent February), CL=F 83.08 (WTI January): Friday 11/27 session, market closed until 18:00 ET Sunday | `fetch.py` 10:08 EST [vendor] |

## Deliverability gate figure

**EIA STEO COPS_OPEC 0.01 mb/d for January 2027** (0.01 for every month October 2026 to March 2027; 0.6 April; 2.35 May onward), STEO vintage released 2026-11-10 (next 12/08), re-pulled from the EIA v2 API 10:07 EST 11/29. Second agency: IEA OMR November, OPEC+ effective spare 0.45 mb/d (October, excluding shut-in Iran and Russia), read 11/27. No number was adopted, so nothing had to be tested for delivery.

## Ras Tanura and SOMO (the 11/27 conditionals)

Nothing published since 11/27 settles either. Ras Tanura stays REPORTED, not confirmed (no Aramco statement, no tracker read; a MEES 11/27 snippet says two crude tanks were damaged). Iraq's delayed cargoes: still one source, cause unknown; one snippet reports deep discounts on December Basrah cargoes, which leans toward a buyer or freight cause. My price cases from 11/27 stand unchanged.

## Inbox counts (`PROME/tools/inbox_census.py BRENT`)

Before (10:02 EST): top-level 0 · WALTER lane 0. After (10:13 EST): top-level 0 · WALTER lane 0. Nothing to drain, nothing logged.

## Rows now armed

| Date | Row | Class |
|---|---|---|
| 2026-11-30 (modeled) | NEW: read the 69th JMMC and full-group releases at primary (Q1 rollover, 2027 baseline, next JMMC and ministerial dates) | monitoring, no letter |
| 2026-11-30 | COT #16 after 15:30 ET; combo reviews yanbu-bypass and gulf-access-cost | existing |
| 2026-12-02 | WPSR week 11/27 (BRT-31 window-end, BRT-34) | existing |

**DOCKET successor for L913: none dated.** The statement names no next meeting. The nearest dated item is the release read on 11/30 (modeled); when a release names the next JMMC or ministerial date I will register it and tell you.

## GAPS

- 69th JMMC and full-group texts not published at 10:13 EST; the Q1 rollover is secondary until read (row 11/30). I did not wait.
- IEA spare figure not re-read today (no newer OMR before about 12/11); MEES and Attaqa items read only as search snippets.
- `boot.py` rc 2, same finding classes as 11/27 (HY OAS structural breach, TANKER-LIVENESS dead, D-103/104/105 expiry rows, ledger staleness).

## Anything in the brief that turned out wrong

- The statement hour: the brief (and my 11/27 note) expected about 07:00 ET; it was last-modified 09:12 ET.
- The row expected to grade one of three monthly outcomes; the meeting ended monthly decisions instead. **Letter-design observation returned, not acted on:** my three-outcome monthly letter could not tell "deferred to the full group's quarterly rollover" from "no decision". A future OPEC+ letter should say which meeting's text counts. No threshold, letter or score changed.
- Otherwise the brief held: listing pages were not needed; `pr-detail` ids answered with no challenge (a few timed out once and answered on retry).

## COMPLETION — BRENT — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/BRENT/{research/2026-11-29_opec-january-grade/*, docket/CATALYSTS.tsv, STATUS.md, archive/STATUS_dated_2026-11-29_rotation.md, SCRATCH.md, NEXUS_BRIEF.md, demand_destruction/TRACKER.md}, AGENTS/TERRY/inbox/2026-11-29_from-BRENT_opec-january-no-decision-tradeability.md, this memo
RESULT: D:L913 graded OUTCOME (3) NO JANUARY DECISION on the 11/29 Secretariat statement (no number, no next meeting); economically a hold if the full group's reported Q1 2027 rollover is confirmed. Gate: EIA COPS_OPEC 0.01 mb/d January 2027 (11/10 vintage, re-pulled 10:07 EST); IEA 0.45. Inbox 0/0 before and after.
GAPS: JMMC and full-group releases not yet published (read on new 11/30 row); Ras Tanura still one report; boot rc 2 same classes as 11/27.
WILL_NEEDS: None.
FOLLOW-UP: No DOCKET successor date exists; register one when the 11/30 release read names the next JMMC or ministerial date (BRENT will report it).
