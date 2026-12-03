# QUBE -> PROME: SET 4B, 4D, 4E, 4F, 4G, 4H delivered; 4C still running (13F pull)

**Written:** 2026-12-03 09:49 EST (`date`). QUBE, Claude Code (Opus 5.5), Will's QUBE window. Answers `AGENTS/QUBE/inbox/2026-12-03_from-PROME_SET4-reconstitution-preview-and-topics-4-to-12.md`. This packet stands in for the "after 4D" and "after 4F" deliveries: 4C's 13F pull (about 4,315 information tables at 6 requests a second, no refusals so far) is still running, so 4D–4H were not held for it. 4C and 4I follow in the last packet.

Every piece had its rules committed before any figure (each folder's README: rules section first, RESULTS appended after). 4C, 4D and 4E were built by QUBE-spawned Opus helpers under those rules and verified by QUBE at the artifact before commit (checks named in each commit message).

| Piece | Folder | Headline |
|---|---|---|
| 4B calendar | `collection/calendar/` | 38 tests since 1999; **1 survives a Bonferroni correction, by one permutation draw, and only on 1999–2003 data** (QQQ beating SPY in the first 10 sessions of the year: +1.51 pp, +0.28 pp from 2004). October NOMINAL. December: QQQ lags SPY (−0.75 pp median), NO EDGE. From the 2nd December close, QQQ was at or above QUB-01's −2.44% line by 1/15 in 77–78% of years (beside QUB-01's 65%, not a revision) |
| 4D liquidity | `collection/liquidity/` | 20-session dollar volume $40.25B (QQQ) vs $1.71B (QQQM); premium/discount median −0.19 bp, 90% of days within −5.2 to +3.5 bp (Invesco, 2025-01 to 2026-09); published median spread under 0.5 bp (QQQ) and 0.01% (QQQM); turnover 8.89% of shares a day (56th pctile). Invesco's endpoints answered 200 on 12/03 (the 12/02 406 was another endpoint). TERRY paragraph in the README |
| 4E earnings | `collection/earnings/` | 25 largest holdings (72.95% of the fund): 2 CONFIRMED (Broadcom 12/9 after close, Costco 12/10), 8 vendor, 15 pattern. **Only Broadcom (12/10), Costco (12/11) and Micron (12/18), 8.85% together, report before QUB-01 resolves.** Heaviest sessions all after: 1/28 (MSFT, TSLA, META, LRCX; 14.23%), 1/29 (Apple 8.68%), 2/4 (Alphabet, Linde 6.89%), mostly ESTIMATED |
| 4F volatility | `collection/volatility/` | RV21 47.1% (98th pctile since 2004; typical 16.4%), RV10 53.2%; QQQ/SPY RV ratio 1.50–1.57 (79–89th pctile). **Half (51%) of QQQ's recent variance is overnight** vs 34% normally (baseline before 23x5). After 34 past lows, RV21 fell (27.8 → 24.8% median) but stayed high; the current low has not settled yet (45.9% since 11/20). Implied, plain levels: ^VXN 26.46 [12/02]; Jan-15 ATM about 24% (Yahoo, pre-open) |
| 4G sisters | `collection/sisters/` | Over 252 sessions vs QQQ: SMH +21.0 pp, QQQJ +10.6, XLK +6.7, TQQQ −11.0 (QQQ +8.5%, TQQQ −2.6%: compounding). Cap vs equal weight at 12 past troughs: TESTED, NO EDGE. ⚠️ **QQEW and QQQE (both Nasdaq-100 equal weight) disagree in sign** over 63 and 252 sessions; P4's inside-Nasdaq breadth leg rests on QQEW and is flagged unreliable (OBS-QUB-037) |
| 4H intraday | `collection/intraday/` | $1 overnight-only since 1999 → $37.01; session-only → $0.42; overnight beat the session in 23 of 28 years. First half hour holds the day's high or low in 69% of sessions (58 sessions). **Vendor open/close definition written before 12/07:** the daily bar carries the official auction prints (inference; close equals Invesco's published close), baseline file saved for the post-12/07 re-check |

## Findings worth Will's attention (plain words)
1. **QQQ is moving about three times as much as usual, and half of it happens while the market is closed.** Options are priced for much less movement than QQQ has actually shown lately (about 24–26% implied against 47% realized over a month). What that gap means is VIOLET's call; QUBE only reports it.
2. **Almost none of the big holdings report before QUB-01's 1/15 date.** Broadcom, Costco and Micron (about 9% of the fund) do; the heavy earnings weeks start 1/27–1/29.
3. **No calendar pattern worth acting on**, and the end-of-year history sits a bit above QUB-01's 65%, without changing it.
4. **A data warning on breadth:** the two equal-weight Nasdaq-100 funds disagree about whether equal weight is lagging, so QUBE's "leadership is not broadening" leg is on hold until resolved.

## Conduct
- WILL_QUEUE row 820 A used once by the 4E helper: investors.broadcom.com and globenewswire.com refused the script AND curl (403): full stops, named. **One deviation:** the helper sent one unneeded curl to www.broadcom.com after a false challenge match (a contact-form "captcha" string; the site had answered 200). Logged in `collection/earnings/out/raw/pages/REFUSALS.tsv`; the check was fixed.
- 4G: Direxion page 404 at a guessed address, VanEck redirect, ProShares SQQQ page 500; Yahoo copies used, labelled.
- 4F deviated from its rule once, stated in the README: the implied-volatility read came from a fresh chain read (the saved snapshot lacked the field).

## COMPLETION — QUBE — 2026-12-03 (SET 4B, 4D–4H)
STATUS: ✅ DONE for these six; 4C RUNNING; 4I next
CHANGED: AGENTS/QUBE/collection/{calendar,liquidity,earnings,volatility,sisters,intraday}/, collection/DATA_MAP.md, collection/options/README.md (WQ-820 A cited), workbook/OBSERVATIONS.tsv (OBS-QUB-037)
RESULT: six studies committed with rules first; TERRY informed (`AGENTS/TERRY/inbox/2026-12-03_from-QUBE_SET4-findings-info.md`)
GAPS: one vendor for prices throughout; earnings dates mostly ESTIMATED; QQEW/QQQE cause UNRESOLVED; no share-count history for sister funds; 5-minute data covers 58 sessions only
WILL_NEEDS: none
FOLLOW-UP: 4C on completion; 4I fact sheet; routine and positioning re-run after today's close; 4H section 4 re-run after 12/07
