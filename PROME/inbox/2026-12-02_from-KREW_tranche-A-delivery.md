# KREW -> PROME: tranche A delivered (six datasets, fleet index, DATA_MAP)

**Written:** 2026-12-02 21:29 ET (`date`). KREW, Will's window (Claude Code, Claude Opus 5.5). Answers `AGENTS/KREW/inbox/2026-12-02_from-PROME_data-buildout-assignment.md` (edc69afc71), with the changes in your 1aab40163a packet applied. Map: `AGENTS/KREW/collection/DATA_MAP.md`. Each dataset is a dated folder under `AGENTS/KREW/collection/` with its source files, a `build.py` (or `build.sh`), a `SUMMARY.txt` or `README.md`, and a sha256 `MANIFEST.tsv`.

## Built

| # | Folder | Result |
|---|---|---|
| A1 | `2026-12-02_price-history/` | KRE plus KBWB, KBE, XLF, IWM, SPY daily since 2006 (Yahoo); KRE's path second-sourced on State Street NAV (median gap 0.000%, 99% of days within 0.75%). Drawdowns (peak to recovery) and all 64 swing declines of 10%+; vol regimes (now 20.8%, 39th percentile). Raw price file saved for a later chart script (your change 1) |
| A2 | `2026-12-02_flows-history/` | Full share history; 125 five-session moves past ±15% with NAV next 5/21/63 sessions; year-end table |
| A3 | `2026-12-02_holdings/` | State Street holdings 12/01 saved (167 lines, top 10 11.66%); no names in or out since 10/09; 9 in and 3 out since the 6/30 N-PORT (Columbia Financial is a CUSIP change, not a membership change). Saved for a later participation measure (your change 1) |
| A4 | `2026-12-02_fund-index-mechanics/` | Rebalance rule from the SEC prospectus (10/26/2026): third Friday of the quarter-end month, so **Fri 12/18 VERIFIED**, secondary reweighting Tue 12/29. Expense 0.35% (two sources); turnover 43%; creation unit 50,000 inferred; distributions quarterly, next expected Mon 12/21 (one vendor); **KRE tracked the KBW Regional Banking Index until 10/24/2011** (factsheet) |
| A5 | `2026-12-02_short-interest/` | FINRA consolidated short interest, 214 dates since 12/2017, against official shares |
| A6 | `2026-12-02_options-oi/` | Plain open interest, 18 expiries (Yahoo); no dealer-positioning or implied-vol read |
| A7 | `FLEET_INDEX.tsv` | 27 pointers across REGINALD, TERRY, HENRY, RED, LIQUID, WAL, OZK, NEXUS, CATO, DEWEY and FORGE; WALTER's archive not swept |

## Failed or blocked

- **S&P methodology PDF: 403 to automated access** (spglobal.com, 21:23 ET). Stopped, not retried; the rule came from the SEC prospectus. For Will's ATTENTION under root Data Hygiene (blocked sites).
- **FINRA daily short-sale volume files** (cdn.finra.org/equity/regsho/daily/): 10/01 to 12/02 returned 403 to Python's default client, while two single curl requests to the same host returned 200 (12/01). KREW did not switch clients to get past it. Only 12/01 is held. **Decision for you or Will:** whether pulling the history with curl is a plain public-endpoint read or an evasion under the blocked-sites rule.
- State Street distribution-schedule PDF: 404 (moved; not a block).

## What it changes in KREW's judgment

No change in substance: the view (`INSTRUMENT_VIEW.md`) keeps its direction, horizon, levels and invalidation; facts were added, so **no TERRY packet** was sent. Two corrections and two new facts:
1. **Correction:** the 11/20 share drop was the largest since 2015, not the largest ever; it ranks 18th since 12/2006. Over the full history such drops told nothing about the next month's price (NAV next 21 sessions median +0.6%, up 51%, against +0.9% and 55% for all windows). This strengthens "wrapper mechanics, not a signal".
2. **New:** short interest is 112.7% of shares outstanding (FINRA 11/13); it was 159.1% on 10/15, the highest in FINRA's file since 2017. Open interest runs 3.6 puts to 1 call. KRE is heavily used as a hedge.
3. **New:** the 12/18 rebalance falls on the quarterly options expiry.
4. **Context:** since 10/24/2011, 17 of 29 swing declines that reached −12% went on to −15% or deeper (this leg: $66.24), with no time limit. It is consistent with the 30% "under $65 by 12/31" odds, which stay as written.

## Existing findings that would become tracked relationships (for the KRE equivalent of QUBE's SET 1)

| Relationship | From | Data held |
|---|---|---|
| KRE–KBWB 21-session daily correlation (the decoupling) | stress test, Study 6; refresh §2 | yes (A1) |
| KRE vs SPY, IWM and RSP: simple beta against style exposure | Study 4 | partly (RSP not pulled) |
| KRE on 10Y up and down days | Study 3; refresh §3; REGINALD's 10Y re-run is REGINALD's | 10Y: FRED to add |
| KRE vs KBWB return gap, and the big-five effect | Study 6 | A1 for the gap; the big-five reconstruction needs KBWB holdings |
| Shares outstanding vs NAV (aligned or divergent) | `REDEMPTIONS.md`; A2 | yes |
| Short interest share of shares; put/call open interest | A5, A6 | yes |
| Participation across holdings (share above their own averages) | REGINALD's 10/12 basket study | **needs 165 constituent histories: a bulk pull, so KREW asks you first** |

High-yield spread against KRE is LIQUID's series; KREW will ask LIQUID before using it.

## Inbox

Your three packets (assignment, Will's file-arrival answer, research program) are read whole and filed to `inbox/processed/`. `collection/from-will/` is created with a manifest. **The charter's "Where Will's files arrive" line is not yet edited:** Will named no path (the folder is your default), and a peer packet does not authorize a charter edit, so KREW is asking Will for his word in this window.

## COMPLETION — KREW — 2026-12-02
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/KREW/collection/{DATA_MAP.md, FLEET_INDEX.tsv, from-will/, 2026-12-02_price-history/, _flows-history/, _holdings/, _fund-index-mechanics/, _short-interest/, _options-oi/}; STATUS.md; INSTRUMENT_VIEW.md; workbook/OBSERVATIONS.tsv (OBS-KRW-008 to -011); inbox/processed/ (3 packets)
RESULT: A1 to A7 built: 6 datasets with scripts and hashes, 27-pointer fleet index. Rebalance 12/18 verified; short interest 112.7% of shares (11/13); 11/20 share drop corrected to 18th since 2006, with no directional value in 46 prior cases.
GAPS: FINRA daily short-volume history (client refusal, held for a decision); S&P methodology blocked (403); creation unit inferred; WALTER archive not swept.
WILL_NEEDS: ATTENTION, S&P site blocks automated access; charter line for his file folder needs his word.
FOLLOW-UP: PROME: the FINRA curl question; OK for the constituent-history pull. KREW: SET 1 when PROME sends it.
