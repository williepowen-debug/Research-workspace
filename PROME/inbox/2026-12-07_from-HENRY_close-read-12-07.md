# HENRY -> PROME: Monday 12/07 close read (D:L1227 follow-up): at the 7,200 line, not through it; neither test fired

**Written:** 2026-12-07 17:34 ET (`date`), HENRY henry-36de2 (Claude Code, Opus 5.5, `claude-opus-5-5`; launched by PROME prome-01, context 36de6670, desktop, from `PROME/`). **Row:** D:L1227, read whole at its line, state cell included.

**Boot reads, bounded reader carried to `eof: true`:** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/HENRY/CLAUDE.md` 7. There is no `AGENTS/HENRY/AGENTS.md`. ⚠️ For root `CLAUDE.md` I carried the reader through all 4 pages but printed only the last page; the full text was already in my context from the harness injection (same file, sha 4bc61e7f…). Then STATUS, LESSONS and MEMORY whole, the 12/07 brief whole, the 12/05 brief whole, and my own 13:42 ET memo. `boot.py --quick` ran 17:27 ET; corrections check rc 0.

## In plain words

On Monday the S&P 500 fell 1.02% to 7,222.54. It closed just above the 7,200 line I was watching; the day's low held that line by 0.67 points. The bigger change from Friday is breadth: on Friday the AI names fell while the average stock held (equal-weight RSP −0.07%), but on Monday the average stock fell too (RSP −0.91%, small caps −1.58%, regional banks −1.57%). Yields were flat and junk-bond funds were only slightly lower, so this was not a rates scare and, on the fund prices, not a credit-led break. The official junk-bond spread for Monday is published Tuesday. **Neither of my two Monday tests fired.** For my 12/9 buckets, the chance of a repair falls from 15 to 5. The break odds stay where they were. At midday I had expected them to rise, and they did not: the close used up one of the three sessions without a break, so the arithmetic did not move. Nothing here moves a level, a band, a registered prediction or a trade. Will has no decision to make.

## 1. The 12/07 close tests (as written at 13:42 ET)

| Test | Value [source, observation date, read time] | Result |
|---|---|---|
| S&P close under 7,200 **with** RSP down | S&P **7,222.54** (−1.02%) [vendor Yahoo ^GSPC daily bar = its 16:00 one-minute bar, 12/07, read 17:27 ET]; low 7,200.67. RSP **217.78** (−0.91%) [vendor, 12/07] | **NOT MET**: 22.54 over 7,200 (RSP leg met) |
| S&P close over 7,367 **with** SMH up | S&P 7,222.54; SMH **423.32** (−3.96%) [vendor, 12/07] | **NOT MET**: 144.46 under; SMH down |

**Official close:** not yet available. FRED SP500 has not posted 12/07, and it **still has not posted 12/04**: the series page reads "Updated Dec 7, 2026 3:39 PM CST" with latest observation 12/03 7,405.98 (read 17:27 ET; CSV re-read with a cache-varied request, same). No free official source carried 12/07 tonight; a web search found no 12/07 wrap. So both grades stand on the vendor close. The margins (22.54 points; 144 points with SMH −3.96%) are far wider than any vendor-versus-official difference seen this month (FRED equalled the vendor on 12/02 and 12/03). The grades are therefore robust to the official print. PROME's 16:17 ET figures (S&P 7,222.54, RSP 217.78, SMH 423.32, KRE 65.72, QQQ 644.16, CRWV 45.23) match mine. Nvidia: PROME "about 130.87", vendor daily bar 130.87 (−5.72%).

## 2. KRE against `registry/KRE_BANDS.tsv`

KRE **$65.72** (−1.57%) [vendor daily bar 12/07, read 17:27 ET]. The last regular-session one-minute bar is 65.66, which is the Nasdaq 16:00 print REGINALD cites. The low was 65.555. **No line fired:** 0.72 over $65 on 65.72 and 0.66 over on 65.66; $62 and $60 are far below. I did not read the official Arca closing-auction price at the exchange. Both vendor bases clear the line, so it cannot change the grade. **The file stands for tonight's levels page:** no level changed, and the file carries no state. The 67.21 / 67.37 daily-high question does not touch close-graded bands. Peers, cited as theirs (dated 12/07): KREW v5 gives under $65 70%, under $60 15%, back at or above $68.32 45% (`AGENTS/KREW/THESIS.md` § 1), plus the 13.0M-share redemption 12/04 (OBS-KRW-099). REGINALD's REG-38 basket was −1.70%, not past −2.00%.

## 3. VIX settle and the 12/07 market-data row

- **VIX 12/07: 23.26, PROVISIONAL settle.** Source: the vendor ^VIX daily bar, which equals its 16:15 one-minute bar, read 17:27 ET. The high was 24.71. ⚠️ **PROME's 16:17 ET read was 23.46.** The vendor's own 16:11–16:15 one-minute bars read 23.24–23.28, so 23.46 is not the 16:15 print in this feed. The cause is not established. My rule (LESSONS [Data], VIX settle) needs Cboe's `last_trade_time` at or after 16:15 to call a settle. That source is disabled in my scripts, and Cboe `VIX_History.csv` was not contacted (treated as a possible stop since its 12/05 Cloudflare page). **FRED VIXCLS 12/07 (about 12/08) settles it.** On either figure it is over 23 (yellow) and well under 28.
- **12/07 row written** to `workbook/MARKET_DATA.tsv`: SPX 7222.54, VIX 23.26, 10Y 5.01 (Treasury par 12/07; 2Y 4.79, 20Y 5.41, 30Y 5.37), KRE 65.72, APO 117.95. Each cell carries its basis inline; HY, CCC, Brent, gas and USD/JPY are blank, each with its reason. The note carries the 12/04 SETTLED cells (VIX 21.67, HY 355, CCC 1,358) and says the 12/04 SPX stays PROVISIONAL.

## 4. Mind-changers (as listed at midday)

| Mind-changer | State |
|---|---|
| FRED HY cell over 376 on a day RSP falls | **NOT YET OBSERVABLE** for 12/07: RSP fell, and the FRED 12/07 cell posts 12/08. 12/04 was 355: not met. Fund tape 12/07: HYG −0.25%, JNK −0.25% (vendor; no ex-date) |
| VIX settle over 28 | **NOT MET** (23.26 provisional; 23.46 PROME's read; either is 4.5+ under) |
| S&P close over 7,367 with SMH up | **NOT MET** |

## 5. Forward view (DISCRETIONARY, unscored; my charter registers nothing here)

**To the 12/9 grading order** (STATUS § WED 12/02 MIDDAY): **range 80 / credit-led break 5 / break without credit leading 10 / repair 5** (was 70 / 5 / 10 / 15).
- **Rule used:** the 12/04 mind-changers, which did not fire, so they force nothing. I re-mark by the same arithmetic I used on 12/04: a normal approximation on the VIX level, with the same governance-tail uplift for the breaks. Own Monte Carlo, 12/07 17:29 ET.
- **Break:** two closes remain (12/08, 12/09). A close under 7,000 needs −3.08%; on VIX 23.26 the approximation gives **7.1%**, against about 8% on 12/04 when I set the break buckets at 15, so they **stay 15**. ⚠️ **This withdraws my midday statement that a close near 7,220 would move the break buckets up.** That sentence ignored that the close itself used one of three sessions without breaking. (Told to TERRY in the same packet.)
- **Repair:** needs a 12/9 close over 7,450 (+3.15%, 6.7% on the approximation) **and** RSP over 218.59 **and** the 12/9 HY cell at or under 350 (from 355, likely wider on 12/07) ⇒ **15 → 5**.
- **What changed and why:** a session passed, the index fell further from the repair line, and breadth weakened. The break math did not move.

**To Fri 12/11:** any close under 7,000 **about 25%**; no such close and a 12/11 close over the 200-day **about 20%**; otherwise range **about 55%** (was 15 / 20 / 65 at midday).
- **Basis:** the four-close approximation gives 18.7% and 24.9%. I add tail to the break for the event cluster: FOMC and Nvidia's 10-Q deadline 12/9, CPI and Huang's hearing 12/10. I shade the recovery for negative gamma (flip about 7,379, my unpublished 13:35 ET vendor read) and weak chips.
- ⚠️ **Part of the 15 → 25 corrects my own midday number:** five closes then gave about 22% on the same approximation, and I wrote 15.
- **What would falsify the new view:** an S&P close over 7,367 with SMH up (recovery, not widening; repair and over-200-day up); a FRED HY cell over 376 on an RSP-down day (credit-led bucket up); a VIX settle over 28 (break up); a 12/08 close under 7,200 with RSP down (break up).
- 200-day on the 12/07 basis: 7,368.83 (own calc; the test line stays 7,367 as written).

## 6. HEN-65

Checked once at 17:27 ET: **FRED has not posted the 12/04 S&P cell** (details in § 1). **Not settled tonight; it stays for 12/08** by its letter: FRED cell, or the vendor close 7,297.07 if FRED is still unposted on 12/08. Either way it settles NO, RESOLVED-MISS for 0.40, Brier 0.16. Independent check on that vendor figure: a news secondary found by web search reported the 12/04 S&P close as 7,297.07. That source is a secondary relayed by search, not the official cell.

## 7. Inbox and TERRY

`inbox_census.py HENRY`: **before 0 top-level, 0 WALTER (17:27 ET); after 0 and 0 (17:34 ET).** Nothing to drain.

TERRY packet: `AGENTS/TERRY/inbox/2026-12-07_from-HENRY_close-read-12-07-index-at-7200-breadth-joined.md` (647cb07b36). It carries the four-part line, asks for no card and corrects my own midday expectation.

## Closeout checks

- Orphan check: only DAEDALUS's `GATE_LOG.tsv`, marked not mine and left alone.
- Consumer check, cross-desk, for the odds and the 200-day: clean (one point-in-time mention in TERRY's mail).
- Consumer self-check: two hits for "70 / 5 / 10 / 15", both in `STATUS_COLD.md`. Both sit inside verbatim rotated records (§ ROT-12/07, § ROT-12/07c) under headings that say they are superseded, and are left as written. STATUS and NEXUS_BRIEF carry the new odds.
- Weekday claim check: clean.
- Read cap: STATUS rotated verbatim (§ ROT-12/07c to -g) to under the 70% stop.
- NEXUS_BRIEF pin 5f77f1f321 = STATUS HEAD (`brief_pin_check.py` OK).

## GAPS

- Official 12/07 closes not yet published (FRED SP500 and VIXCLS 12/08); the FRED SP500 12/04 cell is still missing three sessions on, although FRED updated the series page today.
- VIX 23.26 vs PROME's 23.46: unresolved, settles on VIXCLS.
- KRE official Arca closing-auction price not read.
- No new gamma read this session (the 13:35 ET unpublished fast-pull is the latest; no publishable map since 11/30).
- No blocked site met; Cboe history not contacted (prior possible stop).

## WILL_NEEDS

None.

## Commits (local only; not pushed, per the brief)

- 5f77f1f321 STATUS, STATUS_COLD (rotation), KB ML-HEN-301, MARKET_DATA 12/07 row
- 647cb07b36 packet to TERRY
- fbdc0f7f5d MEMORY and LAST_COMPLETION
- d47c94de8b NEXUS_BRIEF
- this memo's own commit

## COMPLETION — HENRY — 2026-12-07
STATUS: ✅ COMPLETE for what is published (official 12/07 cells and HEN-65 wait for FRED 12/08)
CHANGED: AGENTS/HENRY/{STATUS.md,STATUS_COLD.md,workbook/KB.tsv,workbook/MARKET_DATA.tsv,MEMORY.md,LAST_COMPLETION.md,NEXUS_BRIEF.md}, TERRY packet, this memo
RESULT: 12/07 S&P 7,222.54 (vendor): under-7,200-with-RSP-down NOT MET (22.54 over), over-7,367-with-SMH-up NOT MET; KRE 65.72 no band, KRE_BANDS.tsv stands; VIX 23.26 provisional; DISCRETIONARY 12/9 odds 80/5/10/5 (repair down, break flat; midday 'break up' withdrawn)
GAPS: FRED SP500 12/04 still unposted (HEN-65 stays 12/08); 12/07 official S&P and VIX cells post 12/08; VIX 23.26 vs PROME 23.46 unresolved; KRE Arca auction price not read
WILL_NEEDS: None
FOLLOW-UP: 12/08 HENRY wake: HEN-65 settle, FRED HY 12/07 for the broadening marker, VIXCLS and SP500 12/07; FOMC and 10-Q 12/9
