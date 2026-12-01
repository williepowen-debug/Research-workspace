# Audit A: BRENT STATUS / SCRATCH / NEXUS_BRIEF / TRACKER alert block. Read-only, Tue 2026-12-01 16:06–16:40 EST
Vendor prices are yfinance one-minute or daily bars, not settles. HEAD ac89ea734b. No repo file was touched.

## ❌ Wrong or broken
1. **TRACKER.md:126–131 (lines 1–6, the "Current" column the routines read).** Claim: values for week 11/13 (read 11/18). The 12/01 stamp at :42 says "Lines 1–6 week 11/20 values stand". The week 11/20 values exist only in the 11/25 stamp at :64 (Cushing 25.613, utilization 97.5, SPR 273.465, gasoline −0.2190%). Line 6 still says "MET needs week 11/20 at or under 8,263.66". That was resolved 11/25 (NON-QUALIFYING, MET unreachable; CATALYSTS row 7). Line 4 still says "Next print due Monday 11/23". Risk: Wednesday's 12/02 routine computes week-on-week changes from week 11/13 (Cushing 26.147 instead of 25.613). Fix before 12/02 10:30 ET: write the week 11/20 values into the cells and replace the line 6 text with the 11/25 grade.
2. **TRACKER.md:134–135 (lines 9 and 10).** Claim, shown as current: Dated Brent $123.10 (10/27), "above the existing 120 observation line"; BZZ26/CLZ26 settles from 10/28; "crack moves to January legs from Mon 11/2". The desk's own FRED read in STATUS:60 gives Dated Brent 91.80 as of 11/24. The December contracts expired a month ago; the live February pair is CLG27−BZG27 at −9.55 (12/01 window). Fix: refresh both lines or mark them `[STALE 10/28]`, and drop the false "above 120".
3. **TRACKER.md:136 (line 11).** The cell still describes BZF27−BZH27 and BRT-33 ("valid 9 … NO at the first read after 11/27 unless …"). BZF27 expired 11/30, and BRT-33 is FAILED as of 11/27 (PREDICTIONS row BRT-33; CATALYSTS row 8). Fix: re-key the cell to the BZG27−BZJ27 pin, give its last valid read, and mark BRT-33 closed.
4. **NEXUS_BRIEF.md:3, :8, :82: COT #16 never reached the brief.** Status line: "COT #15 JOINT NOT-SPENT, ninth … #16 Monday 11/30". Scope line: "NOT re-verified: COT #16 (releases 11/30 after 15:30 ET)". Next Decision Point: "Mon 11/30 COT #16". The owner records disagree:
   - STATUS:46: #16 graded 11/30 15:37, tenth consecutive NOT-SPENT, shorts 135,229.
   - COT_VINTAGES row 2026-11-24 agrees.
   - Three later brief commits (da5efc2d20, 9a309b8fbf, 0e6cb7800f) left this text in place.
   - The Status line also still shows 91.73, cushion 6.73 and +5.38 (11/29). The brief's own 12/01 SENDING row shows 94.78 and 9.78.

   This breaks schema §4.1 ("a STATUS change that moves any of those updates the brief the same session") and sets off NEXUS §4.4(a). Fix: rewrite the Status line and Next Decision Point from STATUS as it stands now.

## ⚠️ Stale, misleading or weak construction
5. **NEXUS:55 (VIEW).** Claim: "The tape (+$0.89 on February since Friday) has not priced it." Vendor data: BZG27 94.78 at the window vs 90.84 Friday, about +3.94. The 12/01 IRGC three-tanker mine claim that moved oil about 4% (STATUS:20) is missing from the brief entirely.
6. **NEXUS construction: the pin.** The As-of line carries no `STATUS commit: <hash>` token (schema §2 L30). Schema §4.4 item 2 says "rides the same commit" is not a pin. `brief_pin_check.py BRENT` still returns OK-SAME-COMMIT, so the check passes a form the schema rejects.
7. **NEXUS construction: Status and As-of lengths.** The Status line runs about 2,000 characters against the "ONE claim, ≤120 chars" spec. The As-of line holds about 1,900 characters of earlier stamps.
8. **NEXUS:8 vs REGISTRY: JWC listing.** The brief says "JWC … IUA index last read 11/10". REGISTRY `KILL-LEG2-JWC-LISTING` has last_verified 2026-11-30, with the note "RE-VERIFIED 00:31 EST, HTTP 200, JWLA-035". STATUS:47 agrees with REGISTRY. STATUS:60's refresh log says "IUA index not re-read" (00:0x) and leaves out the 00:31 fetch. Fix both lines.
9. **STATUS:9 and :14, R-CURVE-VETO base "+5.76".**
   - The number is recorded only in `research/2026-11-29_preopen/NOTE.md:56`, a 9/10 vendor daily close, not a settle, and carries no tag.
   - REGISTRY header ⑤ still names +9.27 and +8.11.
   - The letter (TRADE.md:40) says "pre-event settle basis". 9/10 was the base for the September event, not for the 11/28 Ghawar or 12/01 mine events.
   - Vendor pre-event value: 11/27 BZG27 90.84 − BZJ27 85.94 = +4.90. Vendor daily volumes for 11/27 and 11/30 are identical (24,722), a sign of a vendor defect.
   - Today's daily value is +4.84, so the veto verdict does not change. The base number has no owner and the wrong basis. Fix: encode the base in REGISTRY ⑤ with an [EST] tag and the event it belongs to.
10. **STATUS:60, "Last real market/source refresh: November 30 23:3x–23:54".** It leaves out every 12/01 pull: vendor bars at 09:57, 12:05 and 14:28–14:41, GIE AGSI+ (61 gas days), FIRMS day passes and the searches. The vintage stamp is one day stale.
11. **STATUS:64, rotation receipts.** It says "newest rotation: STATUS_dated_2026-11-30_rotation.md". `archive/STATUS_ROTATION_RECEIPTS.md` has no 12/01 line (grep count 0). The 12/01 archive exists and its checksum reproduces (2066 B, crc32 cf7b1d15). `11-30b` is also newer than `11-30`. Fix: append the receipt line and update the pointer.
12. **Byte budget.** `read_cap_check --agent BRENT`: STATUS is 29,943 B, 92% of budget, rotate tier. Rule 5 requires removing 7,159 B more; the 12/01 rotation removed 2,066 B. NEXUS_BRIEF is 25,369 B (78%, owner notice).
13. **TRACKER:105, identity check "read `expireDate`, NOT `shortName`".** Live today, BZ=F's daily 12/01 close is 92.06, equal to BZH27 (March). Its `info.expireDate` is 2026-12-31, which is BZG27's expiry. The prescribed check would pass BZ=F as February. STATUS:9's statement (BZ=F = March) is correct by price. Fix: add a price match against the named months as the negative control.
14. **TRACKER:46 (11/30 stamp the routines read): "the roll to March is NOT ruled".** WQ-781 A was ruled 11/30 17:16 ET (packet in `inbox/`) and is still not encoded. The packet's ACTION is "next live session". Three 12/01 sessions deferred it to 12/04 (board_log 10:08). The 12/14 deadline still holds.
15. **SCRATCH:16–24 (NEXT SESSION) leaves out open, past-dated docket rows.**
   - CATALYSTS row 12: 69th JMMC, 11/30, "row stays OPEN"; last probe 11/29 21:20.
   - COMBO yanbu-bypass (11/30): its review date has passed.
   - COMBO us-fuel-policy (12/01): due today, no 12/01 entry in its notes.
   - NEXUS:49's "Expected by: 11/30 JMMC release read" has also passed.
16. **NEXUS:75, tension (1) "IEA 11/13 spare figure missing".** NEXUS:24 and STATUS:11 cite an IEA figure of 0.45 (October), found 11/27.
17. **NEXUS:82, "IEA December OMR 12/11".** CATALYSTS.tsv has no IEA row, and forward dates are supposed to live there.

## ℹ️ Minor
18. **CATALYSTS row 8:** the `date_class` cell reads "GRADED 2026-11-27 … confirmed", not a clean token.
19. **CATALYSTS EU-storage row:** the title still says "RESOLVED 2026-08-13" with no ✅, so STATUS:81 renders it as unresolved even though its notes say graded 12/01.
20. **SCRATCH:21, "12/07: Baker Hughes".** Rigs print Fri 12/04. The Friday routine follows TRACKER line 7 ("record the Friday print") whatever SCRATCH says.
21. **SCRATCH:1, "last write 14:4x EST".** The file was changed again in ba56543e84 at 15:32.
22. **SCRATCH:30, diesel crack $72.27 (11/29, labelled not re-read).** Vendor 12/01 window: HOF27 3.7566×42 − CLF27 86.41 ≈ $71.37. It is further under TERRY's $95; the conclusion is unchanged.
23. **2019 episode length.** THESIS:3 and baseline NOTE:14/:125 say 10 days. STATUS:10 says "7 days, back to baseline day 11" (NOTE:74 covers the Uthmaniyah box; the whole Ghawar box ran 9 nights). Name the box with each figure.
24. **Small items:**
    - TRACKER:43: a blank line splits the alert blockquote.
    - NEXUS:42: a closed VLO row sits in WAITING FOR.
    - STATUS:28: missing period after "pre-war)".
    - STATUS:111: "November 20 summary" label sits over 11/29 content.

## Checked and CORRECT
- **12/01 window prices:** BZG27 VWAP 94.7813, BZH27 92.1616, CLF27 86.41 and CLG27 85.23 all reproduce from vendor 14:28–14:29 bars (typical-price VWAP). BZJ27 had no bars in the window (30 bars all day; last at 14:18, 89.81, volume 0). The derived figures 9.78, 5.22, +2.62, +9.55 and +4.97 are right.
- **BZ=F:** it now prices the March contract, not February.
- **COT #16 against COT_VINTAGES:** 135,229 / 1,823,549 = 7.4157%. The changes (−2,568 shorts, −6,468 longs, −46,240 open interest), 16,903 above the floor, the 16,904 deadband step and the 89,518 Leg-B level all check. "Tenth consecutive" is right.
- **12/01 rotation:** the payload checksum reproduces, and all three blocks existed verbatim in f544f71734.
- **Calendar and standing state:** `render_calendar --check` passes (22 events), and all eight standing-state stamps pass.
- **EU storage:** 74.96% peak on 10/27, 64.49% on 11/30, 2025 at 83.15 and about 11 points (10.72) below last year all match the note and CATALYSTS. The REGISTRY EU-STORAGE probe uses `?size=1`.
- **Ghawar:** 5 earlier nights at or above 592.9 MW, the 806.5 MW pass at 21:37Z and the 8.6 MW median all match the baseline note. My own web search found no Aramco statement.
- **Prediction states:** BRT-31 OPEN at 40%, BRT-32 OPEN, BRT-33 FAILED (low +3.7552), BRT-34 OPEN, BRT-35 CONFIRMED on 11/10 at 3.995. THESIS is v5.13 and the F-a level is +3.50.
- **Crude exports:** 3,269 / 4,488 / −1,219 (11/25 NOTE:37).
- **Mail and corrections:** inbox holds 1 file (WQ-781, packet names Fri 12/04). The board_log has the 12/01 rows for card 024 and the ORACLE packet, and the matching processed moves are done. The COR-20261201-02 NO-OP receipt is present.

---
*Stamp note (BRENT, 2026-12-01 16:42 EST): the end time in this report header was typed by the reviewer, not read from a clock; the file was committed at 16:18:12 EST 12/01 (commit 863bad2313).*
