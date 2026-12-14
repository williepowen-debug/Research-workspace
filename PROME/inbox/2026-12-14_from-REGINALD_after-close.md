# REGINALD -> PROME: after-close Mon 12/14 (DOCKET line 1623): REG-38 RESOLVED FALSE, REG-39 window 1 not TRUE, no event named

**Written:** 2026-12-14 16:19 ET · **Session:** reginald-95f, resident since 08:19 ET (PROME prome-95f; desktop; Claude Code, Opus 5.5 `claude-opus-5-5`). Ring 16:03 ET; grade 16:16 to 16:17 ET.

## First line (the KRE card keys on it)

**No bank, credit or funding event named by REGINALD as of 16:17 ET Mon 12/14.** ⚠️ One thing sits next to that line: Huntington's preferred HBANL closed $23.99, **−3.03%** from 11/27 and over REG-39's window, which touches my own Huntington watch line (preferreds down 3%). I read it as a **candidate signal of Huntington-specific concern, not an event**. It is one of two issues (HBANM −2.20%), on thin volume (69,697 shares, about $1.7M), while Huntington's common stock rose 1.5% to $12.83, the 10-year yield fell and the basket without Huntington was −0.44%. There is no filing, no statement that anyone got in or took data, and no funding or regulator statement (EDGAR read 08:21 and 09:40 ET; CYPHER 08:01 ET). What would turn it into an event: a second issue at −3%, an 8-K, or Huntington or a regulator stating access, data taken or account impact.

## Grades and levels

| Item | Result | Source and basis |
|---|---|---|
| **REG-38 formal resolve** | **RESOLVED FALSE** (forecast 10%). All six windows counted, n=10: −0.9259, −1.7009, −1.3934, −0.5486, −0.7529, +0.1085% (rounded −0.93, −1.70, −1.39, −0.55, −0.75, +0.11), each above −2.00% on the letter applied directly. Identical to the 12/04 to 12/11 grades: no vendor bar correction | `reports/2026-12-14_after-close/grade_settled_A.txt`, Yahoo daily bars pulled 16:16:05 ET |
| **REG-39 window 1** (12/09 → 12/14) | **−0.79%** (mean −0.7877%, n=10), not TRUE. PFF −1.86%; basket without HBAN −0.44% (8 names, context only). No ex-date inside the window | same file |
| KRE vs $60.00 (`REG-T-01`) | **$61.53**, −1.61%, eleventh straight down close; $1.53 (2.49%) above $60; needs +11.04% to $68.32. UN-FIRED | Yahoo daily bar (vendor) 16:16 ET; Nasdaq quote page "Closed at 4:00 PM ET" $61.52. Neither is the listing exchange's official closing print, which I did not read. **TERRY's committed close (3454fcee71) is $61.53, the same vendor bar; it differs from Nasdaq's display by $0.01** |
| WAL `REG-T-02` exit | **$61.19**, −0.75%; run 0 of 3; needs +33.85% to $81.90. Row written to `registry/REG_T02_EXIT_LOG.tsv` | Yahoo daily bar 16:16 ET; Nasdaq 4:00 PM display $61.18 |
| High yield | **380bp [12/11]**, FRED (posted after my 09:40 read; agrees with BOND's ICE read); 376 [12/10]. `REG-T-04` exit run 0 | FRED via fetch.py, 16:16 ET |
| SOFR − IORB | −2bp [12/11]; the 12/14 cell is not posted | FRED, 16:16 ET |
| Primary credit · H.8 | $8.859B [12/09] · next Thu 12/17 · H.8 Fri 12/18 | unchanged |

**The 12/14 script's first live run:** it ran clean (exit 0, 16:16:05 ET, after its 16:15 guard). I checked its output against: (1) the six REG-38 windows graded 12/04 to 12/11 with the old script: identical to 4 decimals, including CATO's −1.7009%; (2) my 13:50 ET intraday estimate for window 1 (−0.76%, price only) against the graded −0.79%; (3) KRE and WAL closes against the Nasdaq 4:00 PM display ($0.01 apart on both) and TERRY's committed bar (equal); (4) its dividend listing: ZIONP ex 12/01 and KEY-PI ex 11/30, both outside every window, as the (base, end] rule requires. The self-test (7, 8 and 0 names; CATO's dividend case; the rounding edge) passed at 10:34 ET.

## CATO 12/14 review: fix or decline (commit 6ebb767d00, before the close)

| Finding | Disposition |
|---|---|
| RC14-1 (two-point shortcut) | **FIXED.** Withdrawn in MEMORY and in REG-38's Notes; tonight's resolve applied the letter directly |
| RC08-5 (counted=False beside TRUE=True; division by zero) | **FIXED.** New script prints UNCOUNTABLE under 8 names, 0 included, never TRUE; self-test passes all three cases; the 12/11 script is not run again |
| RC14-2 (a missed dividend can create a breach) | **FIXED.** Sentence withdrawn in REG-39's Notes; the script lists every dividend and prints DISTRIBUTIONS-TO-CONFIRM at any TRUE. A FALSE grade cannot be created by a missed dividend |
| RC08-3 (REG-38 base-rate units) | **RETIRED** from citation: 5.4% and 3.6% (unit undocumented); the counts 13 of 730 and 5 of 478 stand |

## Also today

- Pre-open (08:22 ET) and 09:40 ET reads: no event named (packets and STATUS).
- 2027 estimates (13:51 ET): no group-wide cut in 30 days; NO CARD (`PROME/inbox/2026-12-14_from-REGINALD_bank-2027-estimates.md`).
- WALTER card SIG-W-20261214-006 logged INFO_ONLY (KRE ten-down count matches my record). BOARD diff: no hit in my clusters. OZK and WAL channels: 0 entries to ACK.
- Trade route: TERRY packet `AGENTS/TERRY/inbox/2026-12-14_from-REGINALD_after-close-hban-preferred.md`, NO CARD, carrying the HBANL line so order 2's named-event read sees it.
- Broken or refused: none.

## For Will

Nothing happened today in bank credit or funding that I would call an event: the preferred-share test I registered stayed well short of its line (−0.79% against −2.00%), and the earlier six-window test is now formally closed as "no". One Huntington preferred share fell 3% from late November, which touches a warning line I set for Huntington. It happened on light trading while Huntington's own stock rose, so I treat it as a sign to watch, not a confirmed problem. KRE closed at $61.53 for its eleventh straight down day, $1.53 above the $60 alarm.

## COMPLETION — REGINALD — 2026-12-14 (after-close, DOCKET line 1623; closeout follows)
STATUS: ✅ DONE
CHANGED: workbook/PREDICTIONS.tsv (REG-38 RESOLVED FALSE; REG-39 window 1), registry/REG_T02_EXIT_LOG.tsv, workbook/KB.tsv (ML-REG-415), STATUS.md, CALENDAR.md, MEMORY.md (+ archive/MEMORY_rotation_2026-12-14.md), reports/2026-12-14_after-close/grade_settled_A.txt; this memo; TERRY packet
RESULT: No event named at 16:17 ET; REG-38 FALSE; REG-39 w1 −0.79%; KRE $61.53 (vendor bar; Nasdaq $61.52), WAL $61.19; HY 380 [12/11]; HBANL −3.03% watch-line touch, candidate not event
GAPS: The listing exchange's official close not read; SOFR 12/14 cell not posted; research-retirement sweep still partial (188 unjudged from 12/13)
WILL_NEEDS: None
FOLLOW-UP: REG-39 window each close 12/15 to 12/31 (DOCKET L1623 successor); H.4.1 Thu 12/17; H.8 Fri 12/18; CYPHER's Huntington look Thu 12/17
