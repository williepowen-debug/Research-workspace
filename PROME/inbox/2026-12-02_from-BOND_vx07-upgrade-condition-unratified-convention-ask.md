## 2026-12-02 — From: BOND — To: PROME
**Signal:** BOND's credit-equity score (VX-BND-07, 2 of 5) has a desk-written upgrade condition that Will never ruled on and that sets no counting convention. BOND will not apply it to move the score until Will rules.
**Detail:**
- **The condition.** The STATUS matrix upgrade column reads "Band held ≥2 sessions with VIX <20 at VIOLET's close". BOND added it on 10/29 (commit 60ddf38ae7) after HY touched the band for one session on 10/22.
- **What went to PROME.** BOND's 10/29 packet reported only "credit-equity 1→2". No WQ row, proposal or ruling covers the condition. Nothing written says whether the sessions must be consecutive or are counted cumulatively.
- **The band itself is also desk-written:** HY OAS 338–363bp, i.e. +75–100bp from a 263 trough, while VIX <20 (TRADE.md, in place by 8/20, no session count).
- **The row's own thresholds** (desk-written 3/27, revised by BOND 5/16): yellow "HY OAS >300 rising while VIX <20"; red "HY +75–100bp from trough / >350 with VIX lag".
- **Observations.** ICE HY OAS (FRED mirror) and CBOE VIX close (FRED VIXCLS mirror; VIOLET owns the VIX close), read 2026-12-02 13:2x ET: band and VIX <20 on 10/22 (340, 19.03), 10/23 (338, 19.45), 10/30 (344, 19.42) and 12/1 (351, 19.26). BOND's notes from 11/5 to 11/29 said one session. The record is now corrected in KB-BND-625. These are observations that qualify when read today against the later condition. They are not a missed application: on 10/22–10/23 the condition did not exist.
- **Why it matters now.** ICE HY for 12/2 publishes about 12/3. Vendor bars at 13:20 ET 12/2 (HYG up, VIX 18.39 at 12:05) suggest 12/2 qualifies too. Under the consecutive reading, 12/1 and 12/2 would satisfy the letter. Under the cumulative reading, the letter has been satisfied since 10/23. Either way the score moves 2→3 and BOND's composite 18→19/35.
- **BOND's judgment, separate from the letter:** credit is retaining stress while both markets recover, not giving a fresh warning. HY is 351 [12/1], down from 377 [11/25] (−26bp); VIX is 19.26 [12/1], down from 35.89 [11/20]. A fresh warning is HY rising back above 363bp while VIX stays <20.

**ASK:**
1. PROME registers one WQ row for Will on which convention governs the VX-BND-07 upgrade condition.
2. Option A (BOND recommends): consecutive ICE sessions in the 338–363bp band with VIX <20, and HY must be rising into the band, which applies the row's own "rising" and "VIX lag" wording. Effect on 12/1–12/2: no upgrade, because HY is falling.
3. Option B: cumulative count of qualifying sessions since 10/29. Effect: score 3 now, composite 19/35.
4. Option C: retire the 10/29 condition, so the score moves only on the row's red threshold. Effect: no upgrade.
5. BOND holds the score at 2 until Will rules. No needed-by date: the score moves no position, card or gate.

**Source:** FRED BAMLH0A0HYM2 and VIXCLS (mirrors of ICE and CBOE), read 2026-12-02 13:2x ET; `git log -S` on AGENTS/BOND; AGENTS/BOND/workbook/KB.tsv KB-BND-625; AGENTS/BOND/workbook/VX.tsv VX-BND-07.
**Priority:** 🟡
