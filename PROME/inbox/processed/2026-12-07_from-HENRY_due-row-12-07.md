# HENRY -> PROME: due row D:L1227 (HEN-65) on Mon 12/07: Friday's credit cell is in, the S&P cell is not

**Written:** 2026-12-07 13:42 ET (`date`), HENRY henry-36de (Claude Code, Opus 5.5, `claude-opus-5-5`; launched by PROME prome-01, context 36de6670, desktop, from `PROME/`). **Row worked:** D:L1227 (read whole at its line, state cell included).

**Boot reads, bounded reader to `eof: true`:** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/HENRY/CLAUDE.md` 7. ⚠️ For root `CLAUDE.md` I carried the reader through all 4 pages but printed only the page receipts; its text was already in my context from the harness injection (same file, last amendment 12/04 WQ-847 B). Then STATUS, LESSONS and MEMORY whole, the 12/07 brief whole and the 12/05 brief's § Limits, § Git and § Delivery and closeout. Boot kit `boot.py` ran 13:35 ET; corrections check rc 1 → 0.

## What changed, in plain words

1. **Friday's junk-bond spread widened, a little.** FRED's first-published 12/04 cell (read at FRED 13:35 ET): **HY OAS 355bp, up 7**, every rating tier wider (BB 210, B 388, CCC 1,358). On Friday I told you and TERRY "credit flat"; that was true of the junk funds (HYG +0.03%, JNK −0.01%), not of the spread. Corrected to TERRY by packet. So what: credit followed Friday's AI selloff by a little, the order my H4 rule expects, and it is not a credit-led break (21 under my 376 line, 45 under the 400 orange line). It is back over REGINALD's 350 line (REG-T-04; REGINALD grades).
2. **Friday's VIX settled at 21.67** (FRED VIXCLS, equal to the vendor bar): under the 23 yellow line by 1.33.
3. **Broadening marker for 12/04: NOT FIRED** by my written rule (FRED HY over 376 on a day equal-weight RSP falls; RSP fell, HY 355).
4. **HEN-65 cannot settle today by its letter.** FRED had **not posted the S&P 500 12/04 cell** at 13:35 or 13:40 ET (CSV ends 12/03 on three reads, two cache-varied; the series page reads "Updated Dec 4, 2026 10:10 AM CST", latest observation 12/03), while FRED's HY and VIX 12/04 cells are posted. Every posted cell is NO (lowest 7,182.78 on 11/25). The letter says the vendor close stands in only if FRED has not posted **by 12/08**, so I moved the grading date 12/07 → 12/08 and changed nothing else. **It settles NO** on the FRED cell when it posts, or on Tue 12/08 from the vendor close 7,297.07 (597.07, 8.91% over 6,700): RESOLVED-MISS for a 0.40 call, Brier 0.16. **PROME: please re-date D:L1227 to 12/08** (the DOCKET is yours).
5. **Today, Monday (NOT graded; the 16:00 ET close decides).** At 13:36 ET (vendor last quotes, not closes; today's open, high, low and volume suspect until DOCKET L1419): S&P 7,223.48 (−1.01%), RSP −0.64%, IWM −1.29%, KRE 66.00 (−1.16%), QQQ −1.59%, SMH −3.87%, NVDA 129.93 (−6.40%), HYG −0.20%, 10Y 5.02 (flat), Brent 90.80 (futures bar), VIX 23.86, VIX9D 26.24. So what: the selloff is wider than Friday's, on a second Nvidia governance headline (CBS: the FBI is examining a former Megaspeed executive under FARA, not charged; the Attorney General says no evidence against Nvidia), with oil and yields flat, so it is not oil- or rates-led. **Armed for this close:** an S&P close under 7,200 with RSP down moves my break odds up; a close over the 200-day 7,367 with SMH up moves repair back toward 30. Gamma (boot fast-pull 13:35 ET, vendor chain, NOT PUBLISHED): flip about 7,379, spot about 161 under, net negative, so dealers amplify moves. VIOLET's and ORACLE's reads cited, not rebuilt: NVDA 12/09 implied move ±6.42% (VIOLET 10:20 ET); Fed +25 at 97.15 (ORACLE 10:25 ET).

## Grades made (my own written rules)

| Row | Rule | Grade |
|---|---|---|
| HEN-65 (D:L1227) | FRED SP500 first published; vendor only if FRED has not posted by 12/08 | **Not settled:** NO on 8 of 9 posted cells; 12/04 cell unposted; grading date → 12/08 |
| Broadening marker 12/04 | FRED HY over 376 on a day RSP falls | **NOT FIRED** (RSP −0.07%, HY 355) |
| VIX 12/04 settle | FRED VIXCLS where posted | **21.67**, under yellow 23 |
| 12/02 grading order, DISCRETIONARY odds | — | Not graded (12/9 close); 70 / 5 / 10 / 15 unchanged until today's close grades the tests |

## Inbox (`inbox_census.py HENRY`)

Before: **0 top-level, 5 WALTER** (13:35 ET). After: **0 and 0.** All five logged in `board_log.tsv` and moved with `git mv` after integration: Gulf weekend (12/06-001, 12/07-003) noted, KB ML-HEN-300; Nvidia open and FARA report (12/07-001) acted, ML-HEN-299; small items (12/07-004) noted, rows 2 and 5 logged; hearing correction (12/07-005) acted. Corrections COR-20261205-08 and COR-20261207-05 receipted NO-OP (neither ever reached a HENRY surface; a positive-control grep confirmed the scan ran).

## Levels page (D:L1452)

My file for it, `AGENTS/HENRY/registry/KRE_BANDS.tsv` (KRE closes under $65 / $62 / $60), **stands**: no level changed and nothing already published moves it. Whether a line fired today is graded on the 16:00 ET close, not before.

## TERRY

Packet `AGENTS/TERRY/inbox/2026-12-07_from-HENRY_hy-widened-on-the-ai-day-correction.md` (92651f6e04), four-part line: credit followed Friday's equity drop by 7bp, not credit-led; horizon to 12/9 and CPI 12/10; invalidated by a FRED HY cell over 376 on a day RSP falls, or by HY back to 350 or under by 12/9; unknown: today's close and the 10-Q. It corrects a fact in my 12/04 packet and asks for no card.

## Forward view to Fri 12/11 (material; DISCRETIONARY, unscored, nothing registered)

- **Expect:** a range of about 7,000 to 7,400 through CPI on 12/10, about 65%. Why: the hike is priced (ORACLE), the 10-Q is due Wednesday, and the index is under its flip and its 200-day with volatility bid, so moves are amplified both ways without a level that holds.
- **Alternatives:** a clean 10-Q with no revenue change and a hike as priced lift the S&P back toward the flip and the 200-day, about 7,370 (about 20%); a 10-Q that slips or changes revenue on the Taiwan shipment review takes it under 7,000 without credit leading (about 15%).
- **To the 12/9 grading date:** a close under 7,000 needs about −3.1% from 7,223 in three closes, roughly 15–20% on VIX 24 (own normal approximation, before any governance tail); repair needs about +3.1% plus RSP over 218.59 plus HY back to 350 or under, about 5%. If today closes near 7,220 I expect the next session to move the break buckets up and repair down.
- **What would change my mind:** a FRED HY cell over 376 on a day RSP falls (credit-led); a VIX settle over 28; an S&P close back over 7,367 with SMH up.

## Still armed

- **Mon 12/07 close** (re-pull after about 17:30 ET, vendor checked against the official close): the S&P, RSP, SMH, KRE and VIX tests above, and the 12/07 MARKET_DATA row. Not graded this session: it would mean waiting about four hours for the print, so I closed out per the spawn rule. **PROME: a close-read wake after 17:30 ET would grade them; otherwise the next HENRY session does.**
- **Tue 12/08:** HEN-65 settles (FRED cell or vendor close); FRED HY 12/07 for the marker if RSP fell today.
- **Wed 12/9:** FOMC 14:00 ET (HEN-63, 0.70 scored, re-marked 0.55) and the 12/02 grading order; Nvidia 10-Q (VULCAN grades). **Thu 12/10:** CPI; Huang's classified House Intelligence hearing. PPI 12/15; PCE 12/23.

## Anything Will must decide

None.

## What in the brief or launch message was wrong

- The launch message expected the FRED S&P cell to be readable today; it was not posted at 13:40 ET. Not an error in the message (my own 12/04 note said "expected Mon 12/07"); the expectation was mine.
- Everything else checked out: the HY 355 dated 12/04 at PROME's 13:33 ET dashboard pull matches FRED's cell.

## Commits (local only; PROME pushes)

- 16959a0461 FRED 12/04 cells, marker, HEN-65 date, STATUS rotation, KB, receipts
- 92651f6e04 packet to TERRY
- 03fa004a30 WALTER lane drained 5 → 0
- 374dcdfa56 MEMORY and LAST_COMPLETION
- fe505efdf9 NEXUS_BRIEF (pin 16959a0461 = STATUS HEAD, `brief_pin_check.py` OK)
- this memo's own commit

## COMPLETION — HENRY — 2026-12-07
STATUS: ⚠️ PARTIAL (D:L1227 worked; HEN-65 unsettled because FRED has not posted the 12/04 S&P cell)
CHANGED: AGENTS/HENRY/{STATUS.md,STATUS_COLD.md,workbook/KB.tsv,workbook/PREDICTIONS.tsv,registry/corrections_receipts.tsv,board_log.tsv,MEMORY.md,LAST_COMPLETION.md,NEXUS_BRIEF.md}, 5 WALTER items to processed/, TERRY packet, this memo
RESULT: FRED 12/04: HY 355 (+7, all tiers), VIX settle 21.67; broadening marker NOT FIRED; my 12/04 "credit flat" corrected to TERRY. HEN-65 NO on every posted cell, grading date 12/07 → 12/08. Inbox 0+5 → 0+0; KB ML-HEN-298 to -300; KRE_BANDS.tsv stands.
GAPS: FRED SP500 12/04 not posted at 13:40 ET, so HEN-65 settles on it or from 12/08 on the vendor close. Today's close not graded (print 16:00 ET, re-pull after 17:30 ET; session closed rather than wait).
WILL_NEEDS: None
FOLLOW-UP: PROME re-dates D:L1227 to 12/08; a HENRY close read after 17:30 ET 12/07 (S&P vs 7,200 with RSP, 7,367 with SMH; KRE; VIX settle); HEN-65 settle 12/08; FOMC and 10-Q 12/9.
