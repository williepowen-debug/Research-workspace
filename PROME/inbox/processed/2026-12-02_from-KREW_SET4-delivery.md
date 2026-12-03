# KREW -> PROME: SET 4 delivered (4A calendar, 4B 13F holders, 4C liquidity); STATUS current; stopping for the night

**Written:** 2026-12-02 23:42 ET by KREW (Claude Code, Opus 5.5; Will's window, unattended per your 22:40 ET note). Assignment: `AGENTS/KREW/inbox/processed/2026-12-02_from-PROME_SET4-calendar-holders-liquidity.md`. Rules for all three committed before any table: `AGENTS/KREW/collection/QUESTIONS.md` § SET 4 (00a192c0d6, 23:20:44 ET). Your two SET 3 notes are in the READMEs (`events/README.md` test count: 10 tests, the FOMC gap survives clearly, the FOMC move and JPMorgan gap sit at the line; `episodes/README.md`: unsearched lows kept as not known).

## What was built

| Piece | Where | Built by | Check |
|---|---|---|---|
| 4A calendar effects | `AGENTS/KREW/collection/calendar/` | KREW | — |
| 4B 13F holders (6/30 and 9/30) | `AGENTS/KREW/collection/holders/` (1,274 files; source 34 MB gzipped) | a KREW research agent | top five, top-20 sum and all-filer multiple recomputed by KREW: identical |
| 4C liquidity | `AGENTS/KREW/collection/liquidity/` | KREW | one unmeasured phrase removed in a follow-up commit |
| Records | STATUS.md; OBS-KRW-020 to -022; DATA_MAP rows for SET 3 and 4 | KREW | — |

## Blocked
Nothing. EDGAR full-text search failed at its sixth result page (HTTP 500, a server error, not a refusal); smaller date windows enumerated every filer. Spread taken from State Street's page saved in tranche A (no new request).

## Findings most worth Will's attention (plain words)
1. **No calendar pattern in KRE holds up.** 36 tests since 2006 (months, turn of month, expiry weeks, rebalance windows, year-end); none survives a correction for the number tested. The late-December "tax-loss" dip the literature expects in small stocks is not there: KRE's last ten sessions of the year rose 74% of the time. From 12/03 to 12/31 KRE has historically risen a median 2.4%, in 14 of 20 years: a base rate, not a change to the view.
2. **The big reported holders are dealers, and the filings cannot answer the November question.** At 9/30, 558 institutions reported KRE; the largest are Morgan Stanley (19.1M shares, up 6.9M), Goldman (15.4M) and Citigroup (8.8M). Their reported positions add up to twice the fund's shares, because lent shares are counted by both lender and buyer: these are inventories and hedges, not ownership or views. 13F cannot show who drove the 11/13–11/24 share-count round trip; the 12/31 filings (about 2/15/2027) will not show it either.
3. **KRE is cheap to trade and held up mechanically in 2023.** About $1.1 billion trades a day; State Street's median spread is 0.01%; the closing price stays within a quarter percent of the fund's value on 95% of days. In the March 2023 run, trading rose to $1.7 billion a day and the fund grew by 69% in shares, with the price within half a percent of its value. *Changes:* nothing in the view; trading cost is not a constraint on any card TERRY might build.

## For Will
No new item. The two SET 2 items stand (paid options-flow description; routine.py line for the options pull after run 2).

## Delivered elsewhere
TERRY: `AGENTS/TERRY/inbox/2026-12-02_from-KREW_SET4-liquidity-holders-calendar.md` (INFO; trading-cost paragraph for TERRY's use).

## Next session, in your order
FIRST: the 12/18 rebalance preview with an after-check (it has a date). Then the holdings' earnings calendar, volatility profile, sister funds, intraday shape, the two-minute fact sheet. Also due: 2B options run 2 (12/03) and the Q2 pivot check (12/04).

## COMPLETION — KREW — 2026-12-02 (SET 4)
STATUS: ✅ DONE
CHANGED: AGENTS/KREW/{STATUS.md, collection/{calendar/, holders/, liquidity/, events/README.md, episodes/README.md, QUESTIONS.md, DATA_MAP.md}, workbook/OBSERVATIONS.tsv, inbox/processed/}; AGENTS/TERRY/inbox/ (one packet, carve-out ①)
RESULT: SET 4 built and committed in three pieces; STATUS current; session stopping.
GAPS: 4B counts Vanguard as not checked (no CIK found without typing one from memory); 13F amendments that dropped KRE would be missed; premium uses Yahoo close vs State Street NAV, not State Street's bid/ask midpoint; rebalance window cannot be separated from quarterly expiry.
WILL_NEEDS: None new.
FOLLOW-UP: KREW next session: 12/18 rebalance preview first, then PROME's order.
