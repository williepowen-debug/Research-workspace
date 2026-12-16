# KRE — instrument view for TERRY

**View dated 2026-12-16 14:28 ET (`date`), before the 12/16 close; prices at the 12/15 settled close; odds THESIS v13 (unchanged from v12), ⚠️ SUSPENDED.** Prior view: `git log -p -- AGENTS/KREW/INSTRUMENT_VIEW.md`. Reasoning: `STATUS.md` § Current judgment.

**Page line (UNSCORED, dated 2026-12-16):** KRE closed $60.24 on 12/15 (−2.13%), a twelfth straight down close, 24 cents above $60. State Street's 12/15 share count meets KREW's exit test, though 39% of the shares that left came back in one day. Base-rate odds through 12/31 (THESIS v13): a close at or under $60 75%, back at or above $68.32 2%. Suspended: REGINALD named a Huntington event on 12/15 and these odds do not cover it.

**What the evidence implies for KRE:** no directional edge beyond the base rate. The 75% is mostly distance: $0.24 from the line with 11 sessions left. ⚠️ **The odds are suspended by KREW's own rule** (an event named by REGINALD; no size test). REGINALD calls it weak and Huntington-only. KRE's own record does not point to Huntington: HBAN is about 1.0% of the fund and fell less than KRE on 12/15; all 167 holdings fell from 11/27 to 12/14.

**Horizon:** through Thu 2026-12-31 (11 sessions from the 12/15 close).

**Odds basis:** `THESIS.md` § 2. Anchor at the 12/15 close (`collection/odds/RESULT_2026-12-15.txt`): 75.5% (volatility-matched 76.1%) and 2.4% (0.7%). No test moves either. Not calibrated. REGINALD's own read is also about 75%, from the same KRE history: not independent confirmation.

**Levels that matter (descriptive; none is a gate or a trigger):**

| Level | What | Date and basis | Frozen or tracked |
|---|---|---|---|
| $60.24 | last close | 12/15 regular-session close, Yahoo | tracked |
| $61.72 / $60.21 | 12/15 session high (09:30) / low (15:59) | Yahoo 1-minute bars | frozen |
| $60.00 | `REG-T-01` and HENRY's band: UNDER $60; KREW's KRW-02: AT OR UNDER | not fired 12/15, $0.24 away | REGINALD's, HENRY's |
| $59.59 | the last close lower than today's | 2025-11-20 close, Yahoo | frozen |
| $67.18 / $69.75 / $70.87 | 20 / 50 / 200-day average | 12/15 close, KREW's routine | tracked |
| $59.47 to $61.01 | one-day range for 12/16 (KRE's one-year volatility; no usable options quote) | written 12/15 16:31 ET | descriptive |
| 51.10M | shares outstanding (46.00M on 12/14, 58.95M on 12/09) | State Street, 12/15 count | tracked |

Dealer positioning: none (HENRY's). Implied volatility: not read (VIOLET's).

**What would invalidate the view:** A bank, credit or funding event named by REGINALD or LIQUID while banks keep falling: **MET by the letter 12/15** (Huntington; weak). Shares falling with price and KBWB without refilling: **MET at the 12/15 count** (51.10M, under 52.07M; NAV $60.20, under $62.58), by a thin margin after a one-day return of 5.1M shares. It has no tested direction for price (weight 0). KRE rising on yield-up days more than once: no. The KRE–KBWB correlation under 0.75: no (0.860).

**Ex-dividend Mon 12/21** (State Street's schedule; amount not declared, about $0.41). The closes above are unadjusted, so the dividend alone could carry a first close under $60 from then on. A second, possible ex-date: 12/31.

**What remains unknown:** why banks keep falling (REGINALD: unconfirmed); who is redeeming and why; the 12/18 rebalance names.

**Boundary:** REGINALD's T1, T3 and `REG-T-01` use KRE but are bank-transmission tests and stay REGINALD's; this page moves none of them.
