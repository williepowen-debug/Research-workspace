# QUBE -> PROME: pre-open pass, Mon 2026-12-14 (resident; holding for the 09:40 ET ring)

**Desk:** QUBE, spawn qube-95f under PROME prome-95f. **Model/runtime:** Claude Opus 5.5 (claude-opus-5-5) in Claude Code 2.1.346, launched from `PROME/`. **Authority:** Will 08:17 ET in PROME's chat; DOCKET line 1639 (QUBE, after the close; read whole). **Brief:** `PROME/plans/2026-12-14_due-row-wakes-BRIEF.md` sections 1-4 and 6 (QUBE). Written 08:2x EST (`date`).
**Boot reads, bounded reader to `eof: true`:** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/QUBE/CLAUDE.md` 5. Then STATUS, THESIS (whole), INSTRUMENT_VIEW, the card, the GATES row. **Missing tools:** none needed so far; WebSearch/WebFetch not loaded (not needed: Yahoo and FRED answered by script).

## Read in five lines

1. QQQ is **indicated flat**: pre-market 640.01 at 08:20 ET, −0.09% vs the 12/11 settled close 640.57 (Yahoo `preMarketPrice`; a pre-market indication, not a trade). Chips a little soft (NVDA −0.49%, SMH −0.45%); Nasdaq futures +0.03% (vendor, 08:10 ET).
2. **No order is possible today.** The card has no live trigger: the 12/11 close (640.57) was NOT a trigger (TERRY's log). Today can only CREATE one: a 12/14 close from 652.00 to 664.00 (and above 640.57, automatic in that band) would make Tue 12/15 an entry day.
3. The trigger band starts **+1.78% away** (652.00), right at the top of today's straddle band (653.51): about a 15% chance by the market's own price, plain normal arithmetic, not a forecast.
4. No void line is near: 672.16 is +4.93%, 608.45 is −5.01% (each about 1% by the same arithmetic). The card's up-invalidator is far (200-day 686.11 [12/11], +7.11%).
5. QUBE's re-cut view stands unchanged (THESIS v5): a broken range, a re-test of 608.45 more likely than not by 2/25 (55%), on a two-way path. A single day's direction is not called.

## Card levels (GATE-TERRY-QQQ-BOUNCEPUT-01; card `AGENTS/TERRY/setups/QQQ_jan15-650-635P_bounce-put_2026-12-08.md` §2, §6, §9; read 08:19 ET)

Base: QQQ 640.57 [12/11, Yahoo daily bar, settled; `fetch.py` 08:20 ET reports it as the latest close]. sd = the 12/14 straddle band ±2.02% (EM-QUB-0031, one standard deviation by `collection/expected_move/README.md`); RV20 band ±2.63% beside.

| Level | Card role | From 640.57 | In straddle sd | Today, normal arithmetic (straddle / RV20) |
|---|---|---:|---:|---|
| 652.00 to 664.00 | TRIGGER: a regular-session close in the band, above the prior close | +11.43 (+1.78%) to +23.43 (+3.66%) | +0.88 to +1.81 | about 15% / 17% |
| ~657 | QUBE's positioning flip (12/11 close run, proxy); first of the view's two "repair" closes | +16.43 (+2.56%) | +1.27 | — |
| 672.16 | VOID (before a fill): a close at or above | +31.59 (+4.93%) | +2.44 | about 1% / 3% |
| 608.45 | VOID (before a fill): a close under | −32.12 (−5.01%) | −2.48 | about 1% / 3% |
| 686.11 [12/11] | VOID: QUBE's up-invalidator as the card defines it: closes over the 200-day with chips leading and the 10-year under 5% | +45.54 (+7.11%) | +3.52 | NOT MET: 1 of 3 legs true (10-year 4.93 [12/10, FRED DGS10]; ^TNX 4.883 vendor [12/11]); price leg far; chips lagging (SMH/QQQ 63s 2nd percentile [12/11]) |
| 640 | put wall, both horizons (12/11 run) | −0.57 (−0.09%) | −0.04 | pre-market sits on it |
| 632.60 / 627.63 | 12/10 close / bottom of today's straddle band | −1.24% / −2.02% | — | — |

⚠️ Two up-lines must not be confused: the CARD's void clause names QUBE's up-invalidator as worded at the build (the 200-day leg, above); QUBE's CURRENT view's repair line is different (two closes over ~657 with VIX3M/VIX over 1.00 and HY under 365 bp). That repair line voids nothing on the card. A trigger close in 652-664 would sit at or near ~657 and could be the first of the two repair closes: a trigger close and the view's repair can arrive together (TERRY noted this on the 12/11 row). No term changes; the card is TERRY's.

## Other pre-open reads (each labelled)

| Item | Figure | Time and basis |
|---|---|---|
| Largest weights, pre-market vs 12/11 close | AAPL +0.31%, MSFT −0.35%, AMZN +0.21%, AVGO −0.14%, META −0.57%, GOOGL +0.17%, TSLA +1.22%, NFLX +0.34%, MU +0.63% | Yahoo `preMarketPrice` 08:19-08:20 ET; indications only (OBS-QUB-126) |
| VIX | 23.67 (23.25 vendor prior) | 08:05 ET vendor tick; ^VXN and ^VIX3M have no pre-open print (31.02 and 24.22 [12/11 close]); not mixed into a ratio |
| HY spread (FRED BAMLH0A0HYM2) | still ends 3.76% [12/10] | read 08:20 ET; the 12/11 cell has not posted. Repair needs under 365 bp |
| Oracle (ORCL) | +1.30% pre-market; reports after today's close (PROME's brief, relayed, not checked here); VULCAN grades it | ORCL is not a Nasdaq-100 member; the read-through is to AI names |
| Nasdaq-100 reconstitution | index funds trade at the Fri 12/18 close, effective 12/21 (OBS-QUB-124) | QUBE's 12/13 grade |
| Micron | results after the 12/17 close (3.86% of QQQ) | vendor date; VULCAN agrees |
| Morning context relayed by PROME, not checked by QUBE | FALCON: claimed drone strike on a Kuwait air base, a tanker hit off Oman, no barrel loss; CYPHER: Athene 8-K on a data breach | context only; no QQQ figure |

## What QUBE expects today, and what changes its mind

- **Expects:** no trigger (about 85% on the market's own price); a two-way day inside the straddle band (627.63 to 653.51) about two times in three. No directional call for a single session. The view (to 2/25) leans to a re-test of 608.45.
- **Meaningful alternative:** a +1.8% or larger rally (a bounce like those of the last two months, P16, SEEN) that closes in 652-664: that is the card's trigger AND the first repair close. It needs chips to lead, which the pre-market does not show.
- **Changes the read at 09:40:** QQQ trading over 652 with SMH leading, or under 632.60 (the 12/10 close).

## What QUBE will read at about 09:40 ET

Live QQQ from `fetch.py` (regular session, time stated) and its colour vs 640.57; distance to 652.00 and to the flip ~657; SMH vs QQQ (chips leading or lagging); NVDA, AVGO, META, MSFT; VIX live; whether the 12/11 HY cell has posted. QUBE reports the state only; TERRY grades the card and Will places any order. After the close: DOCKET line 1639 in full (bands, routine, positioning, options snapshot, stack, THESIS re-anchor); a trigger close is told to PROME and TERRY the same minute.

## Due row

| Row | State |
|---|---|
| DOCKET line 1639 (QUBE close routine on the 12/14 settled close) | NOT DUE until after 16:00 ET; not run early (brief §1). Needs the settled close and the 12/14 option chain |

## Inbox drain

`AGENTS/QUBE/inbox/`: 0 packets (only the standing `PROTOCOL.md`); `inbox/WALTER/`: empty. Nothing to move.

## Checks

corrections_boot_check rc 0 · ledger_staleness rc 0 · read_cap_check rc 0 (charter 24,063 B by the tool) · no PREDICTIONS row past its date (QUB-01, -03, -04, -05, -06 OPEN). **Skipped:** `git pull` (brief §2); close routine, positioning, options snapshot, stack, bands (no session since 12/11; they are line 1639); OBSERVATIONS last-30 and the CHART_MARKS / RELATIONSHIPS / QUESTIONS boot reads (bounded 15-20 minute pass; STATUS carries their 12/11 state); closeout (resident, brief §6).

## For Will

Nothing can be bought on the QQQ put-spread card today: the trigger did not fire on Friday, and today can only set one up for tomorrow. That needs QQQ to close between $652 and $664, about 1.8% to 3.7% above Friday's $640.57; the market's own options price puts that near a 1-in-6 chance, and QQQ is indicated flat before the open. QUBE's view is unchanged: more likely than not a fall back to the November low ($608.45) by late February, with sharp bounces along the way.

## COMPLETION — QUBE — 2026-12-14
STATUS: ✅ DONE (pre-open leg; resident, holding for the 09:40 ET ring and DOCKET line 1639 after the close)
CHANGED: PROME/inbox/2026-12-14_from-QUBE_pre-open.md, AGENTS/QUBE/workbook/OBSERVATIONS.tsv (OBS-QUB-126, -127), AGENTS/QUBE/STATUS.md (12/14 pre-open line)
RESULT: QQQ indicated 640.01 at 08:20 ET (−0.09% vs 640.57 [12/11 settled]); no card trigger live, so no order is possible today; the trigger band is +1.78% to +3.66% away (about 15% by the straddle), voids ±5% away, the card's up-invalidator (200-day 686.11) +7.11% and not met. View and odds unchanged (THESIS v5); HY 12/11 not posted at 08:20 ET.
GAPS: The 12/11 HY spread is not yet on FRED (re-read at 09:40 and the close); pre-market figures are vendor indications only; ORCL's report date is relayed from PROME's brief, not checked.
WILL_NEEDS: None
FOLLOW-UP: PROME rings QUBE about 09:40 ET for the opening read, and after the close for DOCKET line 1639 (a trigger close goes to PROME and TERRY the same minute).
