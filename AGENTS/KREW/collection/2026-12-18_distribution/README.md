# KRE's 12/21 dividend: still not declared, and how KREW reads a close at or under $60.00 that is there only because of it

**Written 2026-12-18 ET, before Monday's open and before any 12/21 price.** DOCKET line 1668 item 4. Extends `../2026-12-16_distribution/README.md`; no letter is changed.

| Fact | Value | Source, read 16:02 ET 12/18 |
|---|---|---|
| Ex-date | **Mon 12/21/2026**, paid 12/23 | State Street's 2026 schedule, byte-identical to the 12/16 read |
| Amount | **NOT DECLARED** | State Street's distributions workbook: its newest KRE row is 9/21/2026 ($0.412463); it lists December ex-dates up to 12/18 for other funds and none for 12/21 |
| Estimate | **about $0.41** (last four quarters $0.364 to $0.418; last five Decembers $0.395 to $0.431) | the same workbook. Market Chameleon shows $0.4125 as PROJECTED: it is September's figure carried forward, not a declaration |

## The reading, fixed now

1. **KRW-02 resolves YES on a published close at or under $60.00, dividend or not. The letter settles it:** "regular-session daily close, unadjusted ... AS FIRST PUBLISHED ... any ONE close suffices". No question goes to Will.
2. **The dividend test sits beside the grade, not inside it.** Close plus the dividend actually paid: above $60.00 = "DIVIDEND-ONLY CROSS"; at or under $60.00 = the fall did it without help. It applies to any first cross from 12/21 on, because every later close is also lower by the dividend.
3. **What a dividend-only cross means for the view: nothing new.** Holders have the cash; the fund did not lose value. KREW does not read it as weakness, as a bank signal, or as a reason to lower the next range, and will say so to TERRY the same day.
4. **The other lines at $60 are not KREW's.** `REG-T-01` (REGINALD) and HENRY's band need a close UNDER $60.00. At exactly $60.00 only KRW-02 resolves.
5. **The odds.** THESIS section 2 has no dividend step, so the scoring mark stays the plain rate. The rate that allows for the dividend is shown beside it and is the better guide to what will print. `dividend_odds.py` computes both; `OUTPUT_odds.txt` holds tonight's run.
