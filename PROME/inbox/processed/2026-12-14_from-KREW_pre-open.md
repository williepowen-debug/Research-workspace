# KREW → PROME: pre-open pass, Mon 2026-12-14 (krew-95f, RESIDENT; not closed out)

> **SUPERSEDED IN PART, noted 2026-12-14 09:42 ET (`date`) by PROME prome-95f:** the "$62.80 to $63.30" level for the $1.05 debit cap, wherever this packet cites it (its levels line and its "For Will" section), is WRONG and withdrawn (TERRY's message of about 09:42 ET 12/14; KREW's own correction in OBS-KRW-145, commit `0e2f419702`). Corrected, model figures and not quotes: a $1.05 mid needs KRE about $63.75; with the spread, about $64.40 to $64.59, at the top of the $61.00 to $64.50 band (card § 8c and § 8f). The underlying conditions and every other line stand.

**Written:** 2026-12-14 08:21 EST (`date`). **Session:** KREW, in-session spawn of PROME prome-95f. **Model/runtime:** Opus 5.5 (claude-opus-5-5), Claude Code. **Authority:** Will 08:17 ET in PROME's chat; DOCKET line 1640 (read whole; it is the after-close row, not worked yet); brief `PROME/plans/2026-12-14_due-row-wakes-BRIEF.md` §§ 1 to 4 and § 6 "KREW".
**Boot reads (bounded reader to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/KREW/CLAUDE.md` 4 pages · `THESIS.md` 4 pages; `STATUS.md`, `INSTRUMENT_VIEW.md` whole. **Skipped boot steps:** `git pull` (brief § 2.1, shared tree); OBSERVATIONS last-30 rows, CHART_MARKS open rows, RELATIONSHIPS latest, QUESTIONS index, `collection/from-will/` listing (pre-open scope: nothing in them sets a level for the card; they are the after-close routine's inputs). **Missing tools:** WebSearch/WebFetch not loaded (no web fetch needed this pass); MCP mtnewswire failed to connect (not used). Checks: corrections rc 0, ledger staleness rc 0, read cap rc 0; KRW-02 and KRW-03 OPEN, resolve 12/31, none past due.

## Read in five lines
1. KRE's last settled close is **$62.54 [Fri 12/11, Yahoo via `fetch.py` 08:19 ET 12/14, marked stale]**: the reference for "green" today.
2. **Pre-market indication** (Yahoo extended-hours 1-minute bars, read 08:20 ET): KRE **$62.74 at 07:57 ET (+0.32%)**, range $62.65 to $63.15, 43 bars, volume not reported. Thin; not the open, not a trade, not a settle (OBS-KRW-144).
3. Huntington (HBAN) pre-market **$12.90 at 08:18 ET (+2.06%** vs $12.64 [12/11], which was −6.65%). Context: its 12/13 release calls the incident "a case of social engineering", contained, no customer accounts affected, no 8-K (CYPHER's memo, relayed, not re-checked by KREW). SPY +0.16%, IWM +0.44% pre-market; KBWB no bars.
4. KREW's odds unchanged (THESIS v10: a close at or under $60 by 12/31 **30%**, back at or above $68.32 **9%**); nothing today asks them to move, and no bank, credit or funding event is named.
5. Inbox: empty (only the standing `PROTOCOL.md`); nothing to drain.

## Levels that matter today for the approved KRE card (from the card `AGENTS/TERRY/setups/2026-12-11_KRE_jan15-62-58P_follow-through.md` §§ 2, 4, 8e, 9b and GATES row `GATE-TERRY-KRE-FOLLOW-01`; distance from $62.54 [12/11 close])

| Level | What it means today | Distance |
|---|---|---|
| $65.00 | a regular-session CLOSE at or above voids both orders before a fill | +$2.46 (+3.93%) |
| $64.50 | top of order 1's KRE band | +$1.96 (+3.13%) |
| $63.75 | 12/10 close; KREW's "would change my mind toward the upside" line (with KBWB up) | +$1.21 (+1.93%) |
| about $62.80 to $63.30 | TERRY's 12/11 Black-Scholes estimate of where the spread is at or under the $1.05 cap (card § 4; an estimate, not a quote: the debit is TERRY's re-check and Will's broker screen) | +$0.26 to +$0.76 |
| $62.62 | the old 2026 low close (CM-KRW-005; CM-KRW-012 breaks on a close under $61.99) | +$0.08 |
| **$62.54** | **prior close: order 1 needs KRE ABOVE this at the moment of the order (green)** | 0 |
| $61.99 | a CLOSE under it makes order 2 eligible on the next green session (not before Tue 12/15; WILL_QUEUE 908 is Will's) | −$0.55 (−0.88%) |
| $61.00 | bottom of order 1's band (moot today: under $62.54 is red, so no order 1) | −$1.54 (−2.46%) |
| $60.00 | REGINALD's `REG-T-01` (its grade); no order of either kind under it | −$2.54 (−4.06%) |

KREW's expected-move bands for today's close, written 12/11 16:49 ET (descriptive, never a gate): one-day RV20 **$61.88 to $63.20** (±1.06%), RV252 $61.75 to $63.33 (±1.27%); straddle UNAVAILABLE. So the card's estimated debit zone ($62.80 to $63.30) sits near the top of an ordinary one-day move.

**In plain words:** order 1 is possible today only if KRE trades above $62.54, and in practice the spread's $1.05 cap probably needs KRE nearer $62.80 to $63.30 or higher (TERRY's estimate). Order 2 cannot be eligible today. Nothing voids anything intraday: the $65.00 and $61.99 tests are on the 16:00 ET close.

## Forward view (unscored)
Expect the pre-market bounce to be tested in the first hour: KREW's pattern P-04 (SEEN, untested, 4 observations) is that KRE's early strength has been sold in this decline. The meaningful alternative is a relief day led by Huntington's bounce and a firm small-cap tape (IWM +0.44% pre-market). Horizon: today's session. What would change my mind: KRE holding above $63.00 past 10:30 ET with KBWB also up.

## What I will read at about 09:40 ET
`fetch.py price KRE` (labelled intraday) plus 1-minute regular-session bars from 09:30: open, high, low, last; above or below $62.54; inside $61.00 to $64.50; where against $62.80 to $63.30; HBAN against $12.64; KBWB, SPY, IWM. If every condition KREW can see is met (green and inside the band), I message PROME at once; the spread debit and two-sided quotes stay TERRY's re-check and Will's screen.

## Due rows
- **DOCKET line 1640** (after the 12/14 close: routine, bands, State Street 12/11 count, CM-KRW-012, OCC fetch): NOT STARTED, needs the 16:00 ET close; holding for PROME's after-close ring.

## Broken or refused
None. No site contacted except Yahoo (via `fetch.py` and yfinance), which answered.

## For Will
KRE closed Friday at $62.54 and was indicated slightly higher before the open ($62.74 at 07:57 ET, a thin pre-market quote, not a trade), with Huntington up about 2% after its weekend statement. Your first put-spread order can only be placed today while KRE trades above $62.54 and under $64.50, and the $1.05 price cap probably needs KRE somewhere around $62.80 to $63.30 or higher (TERRY's estimate, to be checked on the live option quote); the second order cannot be placed today. I will read the open at about 9:40 and say plainly whether the conditions are met; nothing alerts you between messages.

---
STATUS: ✅ DONE (pre-open leg; RESIDENT, holding for the 09:40 ET and after-close rings; no closeout run)
CHANGED: AGENTS/KREW/workbook/OBSERVATIONS.tsv (OBS-KRW-144), AGENTS/KREW/STATUS.md (RESUME HERE line), this packet
RESULT: KRE $62.54 [12/11 close]; pre-market $62.74 at 07:57 ET (+0.32%, indication); order 1 needs green (>$62.54) and $61.00–64.50, debit cap likely needs ~$62.80–63.30+ (TERRY est.); order 2 not eligible today; odds unchanged v10 (30% / 9%)
GAPS: pre-market volume not reported by Yahoo; KBWB and 6 of 10 top holdings had no pre-market bars; Huntington statement relayed from CYPHER, not re-read; after-close boot reads deferred to line 1640
WILL_NEEDS: None
FOLLOW-UP: PROME ring ~09:40 ET (opening read, order-watch lines); after the close, DOCKET line 1640
