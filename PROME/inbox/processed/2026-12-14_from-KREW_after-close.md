# KREW → PROME: after-close, Mon 2026-12-14 (DOCKET line 1640), krew-95f

**Written:** 2026-12-14, after the 16:31 ET routine (stamps from `date` in the files cited). **Model/runtime:** Opus 5.5, Claude Code, in-session spawn of PROME prome-95f. **Row worked:** DOCKET line 1640.

## Read in five lines
1. KRE settled **$61.55** (−1.58%): Yahoo daily bar appended by KREW's routine at 16:31 ET. **TERRY and REGINALD committed $61.53** (vendor reads at 16:03 and 16:16 ET); Nasdaq's 4:00 PM display $61.52 (REGINALD). Every source is under $61.99 and above $60.00, so no consequence differs.
2. Session: green at the open (high $63.36 at 09:30), **red from about 11:00 ET**, under $61.99 from 12:05 at times, low $61.51 at 15:55. KRE never traded at $63.75, so by TERRY's corrected model a $1.05 mid was not reached at any time today.
3. Eleventh straight down close; the 2026 low close $62.62 **BROKE** (CM-KRW-013); lowest close since 2025-11-20 ($59.59). Order 2 is ARMED for Tue 12/15 on this close (TERRY's grade, 3454fcee71).
4. **New: State Street's 12/11 count shows a second redemption leg:** 56.10M → 50.55M shares (−5.55M, −9.9%), shares −15.5% over 21 sessions with NAV −14.2%. That is the shape of KREW's exit invalidator, not yet the invalidator: on 11/20 and 12/04 the shares came back within two counts. The 12/14 and 12/15 counts decide (refill line 54.75M).
5. THESIS **v11**, re-anchor only by the § 2 rule: a close under $60 by 12/31 **45%** (was 30%), back at or above $68.32 **5%** (was 9%). No bank, credit or funding event named (REGINALD 16:17 ET).

## Line 1640 items

| Item | State |
|---|---|
| Close routine (`routine.py --append`) | DONE 16:31 ET: REL-KRW-109..119; charts; State Street read |
| Bands | DONE: 12/14 DAY bands graded (both OUTSIDE-DOWN); 12/15 DAY bands written EM-KRW-0024..0026 |
| Straddle straight after the settled close (CATO's 12/14 note) | DONE: **first STRADDLE row with a basis** (LAST; ±1.77%, $60.46 to $62.64). The mid failed the 25% spread test at 16:31; print-only reads at 16:04 and 16:14 showed mid-quality quotes, but the routine treats a bar as settled only from 16:30, so the mid window closes before a band is allowed (OBS-KRW-149). Disposition of CATO's note: ACCEPTED and done; the 40-pair floor kept; missing rows stay missing |
| Ledger header | DONE: `Last real data refresh: 2026-12-14` |
| State Street 12/11 count | DONE: second leg (above) |
| CM-KRW-012 | DONE: TESTED-BROKE on the 12/14 close (CM-KRW-013) |
| OCC fetch (`options/build.py --fetch`) | RUN 16:34 ET: 12/14 volume not yet posted (OCC posts late); the open-interest file is UNDETERMINED again; the hand seed of `options/history/oi_vintage.tsv` is carried to 12/15 |
| WALTER SIG-W-20261214-006 | consumed: the 10-session streak confirmed on count and percent (12/14 makes 11); the "longest since launch" claim not checked by WALTER or KREW; filed to processed (OBS-KRW-148) |

## Closest lines (KRE $61.55 settled)

| Line | Distance | Consequence already written |
|---|---|---|
| $61.99 (order 2 arming close) | closed $0.44 under | order 2 ARMED for 12/15: a session above $61.55 with KRE $60.00 to $61.99 (TERRY's card; WILL_QUEUE 908 Will's) |
| $60.00 (`REG-T-01`, KRW-02) | $1.55 (−2.52%) | REGINALD grades `REG-T-01`; a close at or under $60 resolves KRW-02 YES |
| $65.00 (void line) | $3.45 (+5.61%) | a close at or above voids both orders before a fill |

## Order-watch miss (named)
KREW took no read between the 09:40 ring and the close, so KRE's turn to red at about 11:00 ET was not messaged to PROME. The duty as written ran only at reads KREW took; nothing alerts between reads. Order 1 was not fillable by the model at any time today (no trade at $63.75), so the miss changed no decision.

## Corrections
My pre-open packet (now `PROME/inbox/processed/`) carries TERRY's withdrawn debit zone ($62.80 to $63.30) in its table and in its For Will sentence. Corrected in OBS-KRW-145 (0e2f419702) and by message at about 09:45 ET; the processed file was not edited.

## Broken or refused
None. Yahoo, State Street and OCC answered.

## Sent
TERRY: `AGENTS/TERRY/inbox/2026-12-14_from-KREW_view-v11-after-close.md` (view v11: odds, levels, invalidator status, with the trade-assessment line).

## For Will
KRE fell for an eleventh straight day to $61.55, below its 2026 low, after opening higher; it never got high enough today for your first put-spread order to fill at its $1.05 cap, and the close under $61.99 makes your second order possible tomorrow on an up moment between $60 and $61.99 (your call on row 908 first). New today: investors pulled about 10% of the fund's shares in one day on Thursday's orders, the second pull in a row. That would mean real money leaving if the shares don't come back in the next two counts (they came back twice before). On KRE's own history a close under $60 by year-end is now about 45%.

---
STATUS: ✅ DONE (DOCKET line 1640)
CHANGED: AGENTS/KREW: THESIS v11, INSTRUMENT_VIEW, REGINALD_BRIEF, STATUS (+archive rotation), workbook (OBS-KRW-146..149, CM-KRW-013, EM-KRW-0022..0026 + header, PREDICTIONS re-marks, REL-KRW-109..119), prices, odds RESULT_2026-12-14, routine/options/expected_move runs; WALTER card filed; TERRY packet
RESULT: KRE $61.55 settled (TERRY/REGINALD $61.53 vendor; Nasdaq $61.52); 11th down close, 2026 low BROKE; second redemption leg −5.55M; odds 45% under $60 / 5% at $68.32 by 12/31; first straddle band (LAST basis)
GAPS: OCC 12/14 not posted, OI vintage UNDETERMINED (seed carried); whiteboard not updated; turn to red ~11:00 ET not messaged (no read taken); "longest since launch" unchecked; participation rows not run
WILL_NEEDS: None
FOLLOW-UP: KREW 12/15 after the close: routine, bands, the 12/14 share count against a frame written first (refill line 54.75M), OCC seed; order watch in any Will window through 12/31; KRW-02 and KRW-03 resolve 2026-12-31 (DOCKET already carries the 12/31 wake)
