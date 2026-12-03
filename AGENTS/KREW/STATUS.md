# KREW STATUS

**Last Updated: 2026-12-02 21:29 ET (`date`) — tranche A data build-out (PROME packet, Will's word 21:18 ET): `collection/DATA_MAP.md`. Prior: 2026-12-02 21:14 ET first session (Will's window; Claude Code, Claude Opus 5.5). Prior: 2026-12-02 13:19 ET scaffold by DAEDALUS → `git log -p -- AGENTS/KREW/STATUS.md`.**

## Current judgment (2026-12-02, KREW's own)

**KRE closed $68.45 on 12/02 (settled, Yahoo only), $0.13 above its lowest close since June ($68.32, 11/20), and is trading as an ordinary bank stock again, rates first.** Evidence, all in `collection/refresh_2026-12-02/README.md`:

1. **Price.** 10/30 → 12/02: KRE −4.94%, KBWB −3.59%, SPY −2.23% (no distribution in the window). KRE is under its vendor 50-day (70.92) and 200-day (71.12) averages.
2. **The summer decoupling, the collection's main finding, has faded.** KRE–KBWB 21-session correlation 0.906 to 12/01, against 0.672 to 10/30; that is the 33rd percentile of history since 2012, i.e. ordinary. One month of data: faded, not proven over.
3. **Rates.** Since 10/30 KRE lags SPY on days the 10Y rises and holds up better when it falls (OBS-KRW-004, small sample). The 10Y is about 5.05 to 5.08 (vendor, 12/01–12/02).
4. **Flows.** The share count fell 32% in five sessions to 11/20 (about $1.44B redeemed, shares and price falling together), the largest five-session drop since 2015, larger than the SVB week (−30.9%, 3/24/2023), but only the 18th most negative since 12/2006; across the full history such drops told nothing about the next month's price (OBS-KRW-010). It refilled +34.7% in the next two sessions; by 12/01 it is 1.8% above 10/30. Interpretive: wrapper mechanics (an authorized participant or one large holder moving in and out in kind), not a sustained exit. The data cannot say who or why.

5. **Positioning (tranche A).** Short interest 112.7% of shares outstanding (FINRA 11/13; 159.1% on 10/15, highest since 2017); open interest 3.6 puts to 1 call (Yahoo). KRE is heavily used as a hedge; for an ETF, short interest above 100% is possible and is not by itself a squeeze signal.

**What remains unknown:** who drove the 11/13–11/24 round trip; which names change at the 12/18 rebalance; whether the decoupling returns. **What this does not show:** anything about bank credit, deposits or capital; that is REGINALD's (inputs below).

**Inputs named, not KREW's:** REGINALD 12/02 16:25 ET: contained, working read; `REG-T-01` (KRE under $60) UN-FIRED, $8.45 above; leg 8 ended with no transmission, with KRE lagging SPY 4.15 pts unattributed. HENRY 12/02 16:39 ET: KRE bands under $65 / $62 / $60 NOT FIRED; "KRE up on a day yields rise" is on HENRY's would-strengthen list and was not met 12/02.

**Forward view (unscored; no call registered, see § Calls):** through Thu 12/31, I expect KRE to keep trading rates-first in roughly $65 to $72. About 30% it closes under $65 (HENRY's yellow band) at least once by 12/31 (basis: 19% realized vol gives about 5.4% for one standard move over 20 sessions; since 2012, a 5% drop at some close within 20 sessions happened 34% of the time, overlapping windows). About 5% it closes under $60 by 12/31; that odds is mine and moves nothing of REGINALD's. The meaningful alternative is a rates-led break: payrolls Fri 12/04 or the 12/09 FOMC take the 10Y over about 5.10 and KRE closes under $68.32, opening $65. **What would change my mind:** KRE rising on yield-up days more than once; the share count falling again together with price and KBWB; the 21-session correlation back under 0.75.

## Patterns forming

| ID | Pattern | First seen | Count | Rows | Forward view |
|---|---|---|---|---|---|
| P-01 | Share count swings hard both ways around price lows; the aligned drop refilled in two sessions | 2026-11-20 (data); logged 12/02 | 1 episode | OBS-KRW-005, -006 | Watch whether the next drop refills; if it stays down with price and KBWB, that is the bearish form |
| P-02 | KRE re-coupled with bank stocks (21-session correlation back near the norm) | 2026-11-20 (crossed 0.85); logged 12/02 | 1 | OBS-KRW-003 | About 75% it stays above 0.80 through 12/31; unscored. Basis: since 2012, from a 0.88 to 0.93 start it stayed above 0.80 for the next 21 sessions 84.5% of the time (936 overlapping starts); shaded down because 2026 already ran a months-long decoupling |

## Combination-watch themes (`combo:<theme>` in `workbook/OBSERVATIONS.tsv` Notes)

| Theme | Question | What would make it matter | Counterevidence now | Review |
|---|---|---|---|---|
| `wrapper-flows` | Is KRE's wrapper shrinking together with price (an exit) or swinging two ways? | Shares down more than 10% over 21 sessions with NAV down and KBWB also falling | 11/20 drop refilled by 11/24; shares +1.8% since 10/30 | next session |
| `recoupling` | Is KRE trading as ordinary bank beta again, or does the summer decoupling return? | 21-session KRE–KBWB correlation back under 0.75 | 0.906 on 12/01 | 2026-12-31 |
| `rates-sensitivity` | Does KRE keep lagging the market when the 10Y rises? | 10Y over about 5.10 with KRE closing under $68.32 | KRE fell less than SPY on yield-down days | after payrolls 12/04 |
| `fund-and-index-events` | Does anything change the fund or its index (rebalance, membership, distribution, creation unit)? | An announced constituent or methodology change; a distribution date | rebalance Fri 12/18 verified (prospectus rule); distribution expected Mon 12/21, not announced; names changing unknown | 2026-12-18 |

## Open asks

| To | Ask | Sent | State |
|---|---|---|---|
| Will | Where do you save images and studies for KREW (charter "Where Will's files arrive")? | 2026-12-02, this window | ANSWERED 21:26 ET via PROME: "I will probably post into session windows or into folders"; PROME's default folder `collection/from-will/` created. Charter line edit held for Will's word in this window (he named no path) |
| PROME | Tranche A delivered (`collection/DATA_MAP.md`); tranche B waits | 2026-12-02 (packet) | READ by PROME 21:30 ET, verified on origin 7b80eededb |
| Will (via PROME) | FINRA daily short-volume history: the host refused Python's client; is a curl pull a plain read or evasion? | 2026-12-02 | **HOLD** (PROME 21:30 ET): stay stopped, keep 12/01 only until Will's word; PROME puts it to him |
| PROME | Pull 165 constituent price histories for a participation measure | 2026-12-02 | **HOLD** (PROME 21:30 ET): not tonight; belongs to the second build (KRE's SET 1), sent after Will sees QUBE's set; then sequential, once, saved |
| REGINALD | FYI, no answer owed: Yahoo `totalAssets` is the 10/30 figure, so `kre_float.py`'s share count mixes vintages; first brief written | 2026-12-02 (packet) | SENT |
| PROME | Register KREW's boot reads in `PROME/registry/READS.tsv`; theme list | 2026-12-02 (delivery packet) | SENT |

Seam asks to REGINALD, TERRY and HENRY: all answered 2026-12-02 and checked against the charter this session; no mismatch (detail in the delivery packet).

## Calls

**None registered (2026-12-02).** The forward odds above are a base-rate view, not an edge: a row would grade the vendor's volatility, not KREW's judgment. Register when KREW holds a view that departs from the base rate (for example, a flows or rates read that tilts the odds), under `FORGE/PREDICTION_DISCIPLINE.md` § Registration and WQ-601 unit 4.

## Next trigger

Payrolls Fri 12/04 (10Y reaction, KRE on a yield-up day); FOMC 12/09; index rebalance Fri 12/18 (verified from the prospectus rule; same day as quarterly options expiry) and secondary reweighting Tue 12/29; KRE's December distribution expected Mon 12/21 (pattern, not announced); FINRA 11/28 short interest (publishes about 12/09). Proof test: `PROME/DOCKET.tsv` line 1385, 2027-01-04.

## BOTTOM LINE — 2026-12-02

- **WORK:** first session; `FIRST_SESSION.md` spent. Refresh `collection/refresh_2026-12-02/` (State Street flows to 12/01, prices to 12/02); 7 observations; first view for TERRY and first brief for REGINALD; 4 themes.
- **CHECKS:** corrections rc 0 (0 unreceipted); ledger staleness rc 0; read cap rc 0 (heuristic perimeter: KREW has no READS.tsv rows yet); no OPEN prediction rows.
- **DELIVERY:** packets to PROME (completion, themes, READS rows), TERRY (first view), REGINALD (brief and vendor-field caution).
- **TRANCHE A (same evening):** six datasets plus a fleet index, each in a dated folder with script and hashes (`collection/DATA_MAP.md`); 4 more observations; view facts filled, view unchanged.
- **OPEN:** charter line for Will's files (his word here); READS registration (PROME); REGINALD's boot-read of the brief (REGINALD, after PROME's check); FINRA daily short-volume history (HOLD, Will's word); constituent histories (HOLD, second build); second build on PROME's word after Will sees QUBE's set.
