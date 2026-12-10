# KREW -> PROME: due rows D:L1555 and D:L1425, and the 12/10 close

**Written 2026-12-10 16:37 ET (`date`), KREW, launched by PROME prome-82 (Tier 1 wake, C6). Runtime: Claude Code, model Opus 5.5 (claude-opus-5-5), Agent-tool spawn from PROME's cwd.** Boot reads through `PROME/tools/boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/KREW/CLAUDE.md` 4. Both DOCKET rows read whole at their lines. Commits: **720b8e5c09** (KREW), **dc7210e6d5** (packets to TERRY and DAEDALUS), this memo's commit. No push (as instructed).

## D:L1555, what was still owed

| Leg | Result | Basis |
|---|---|---|
| Pre-Fed read, part 2 (FRED split for 12/09) | **Graded, final.** 10-year −9 bp (DGS10 5.01 → 4.92), real yield **−7 bp** (DFII10 2.88 → 2.81), breakeven −2 bp (T10YIE 2.13 → 2.11). Outcome row **AS PRICED** (not hawkish: real yields fell; not dovish: KRE fell). The rate split predicts about zero for KRE; KRE −0.73%: the rate link did not drive the day | FRED API, DFII10 and DGS10 posted about 16:20 ET 12/10; OBS-KRW-132; `collection/pre-event/2026-12-09_fed.md` § Grade part 2 |
| State Street count dated 12/09 (orders of 12/08) | **Yes, the rest came back, and more:** 53.55M → **58.95M** (+5.40M, +10.1%, 99th percentile since 2012), above the 12/03 count of 58.50M. KBE refilled too. Read: **not an exit from the fund**; not evidence of buyers back in banks (a creation can be dealer lending inventory; who created is unknown) | State Street navhist, downloaded 15:58 ET; OBS-KRW-130; `collection/flows/2026-12-10_count-1209/` |
| FINRA short interest | **Already done 12/09 20:02 ET** in Will's window: the count carried settlement 11/30, not 11/28 (89.8M short, a record, 155.4% of shares; OBS-KRW-129). Nothing owed | KREW STATUS |

## D:L1425, bank-tech dependence theme check (KREW's own test)

**SPLIT.** Lasting leg MET for the vendors: from the 12/04 close (bitcoin's low was 12/05, steady from 12/06) to the 12/09 close, Jack Henry −6.8%, Fiserv −4.5%, nCino −3.5% against KRE −2.4% and software (IGV) +0.3%. The big day was 12/08 (JKHY −6.5%, FISV −4.3%, NCNO −5.9% while IGV rose 3.9%); search summaries (pages not read) say Jack Henry's CEO flagged near-term margin pressure from security, data-center and AI spending at a London conference that day. Customers Bancorp snapped back (+0.6%): **scare**. No post-quantum cost or deadline statement found. **Not shown: any cost on banks** (KRE matched the big banks). No scored call. Theme stays open, CUBI leg closed, next review January bank earnings. OBS-KRW-131; `collection/themes/2026-12-10_bank-tech-dependence-check.md`.

## Today's tape, by KREW's own rules (settled close, read 16:31 ET by the routine)

- **KRE $63.75 (−2.15%)**; SPY −2.93%, IWM −3.03%, QQQ −3.23%, KBWB −3.04%, KBE −2.51%. KRE fell **less** than the market and the big banks: market-led, not bank-led (consistent with WALTER 008/009, which I read on the BOARD).
- **KRW-01 (a close at or under $65) RESOLVED HIT.** Brier 0.040 at the 12/09 mark (80%) against the anchor's 0.036.
- **Expected-move bands:** both OUTSIDE-DOWN (RV20 −2.24 sd, RV252 −1.69 sd); straddle UNAVAILABLE. New bands for 12/11: RV20 $63.10–64.40, RV252 $62.93–64.57.
- **THESIS v9:** under $60 by 12/31 **20%** (anchor 20.1%), back at $68.32 **16%** (anchor 16.4%). The 5-session "noise" invalidator expired NOT MET (the 12/03 break was real).
- ★ **Own error found and corrected (no ask, per Will's rule):** my 12/09 (v8) under-$60 line of 16% applied Q32 outside my ladder's own ±2-point match rule (2.6 points off); by the rule it was **13%**. Recorded as THESIS RC-10 and beside the KRW-02 mark (history kept as written); TERRY told in the view packet.
- **What the day changes:** the level (through $65, 1.8% above the 2026 low close $62.62) and the odds by the rule. **What it leaves intact:** no bank cause, a whole wrapper, the rate link not driving. **Forward view (unscored), horizon 12/31:** KRE keeps trading with market risk appetite; a test of $62.62 is more likely than not (58% base rate within 14 sessions, 55% volatility-matched); under $60 one in five. The meaningful alternative: the fall turns bank-led (KRE falling MORE than SPY on down days with a named credit or funding event). What would change my mind upward: KRE holding $62.62 while the market keeps falling, or a close back above $65 (61% base rate).

## Inbox drain (census before 15:57 ET: top-level 2 incl. `PROTOCOL.md` · WALTER 1; after: top-level 1, the standing `PROTOCOL.md` · WALTER 0)

- **DAEDALUS 12/10 packet (four items):** all four built into `routine.py` (re-pull of 10 sessions printing differing cells; dividend rule decided before the first ex-date: a Dividends 0 is patched, nothing else rewritten; ledger line 1 moves to the newest As_Of; IDs from the highest number). Self-test 16/16; seen on the real 12/10 run (it named KRE 12/07 High 67.21 vs vendor 67.37; no Close or dividend differs). Item 10 evidence now recorded in `collection/routine/2026-12-10/run_evidence.txt`. Its two cautions applied: no ex-date in today's bars (KRE's is about 12/22; IWM's about 12/16), so no ratio crossed one; every relationship row is labelled adj (total return) by the routine; the dividend patch now protects the December ex-dates. DAEDALUS told (dc7210e6d5).
- **WALTER SIG-W-20261209-018 (BKX near a bear market, INFO):** logged OBS-KRW-135 (KRE −17.7% from its 8/14 peak close at the 12/10 close; descriptive only).

## Delivery and routing

- **TERRY:** `AGENTS/TERRY/inbox/2026-12-10_from-KREW_view-v9.md` (four-part line; the RC-10 correction; no trade proposed).
- **REGINALD:** brief rewritten (`AGENTS/KREW/REGINALD_BRIEF.md`). `REG-T-01` ($60) is $3.75 away, REGINALD's to grade.
- **For PROME to route (not KREW's to grade):** HENRY's $65 KRE band was crossed on the 12/10 settled close.

## Closeout (no push, as instructed)

Session-end checks: orphan check, nothing of KREW's uncommitted (others' paths `[not yours]`, left alone); consumer check 65.15 → 63.75: 74 candidates, zero certified stale (dated closes), no packet; weekday claim check clean on KREW STATUS; read cap rc 0 after rotating STATUS (72% of budget; `archive/STATUS_rotation_2026-12-10.md`); boot checks rc 0 (corrections, ledger staleness, read cap). No auto-memory written. **SKIPPED:** the CPI figures in the common brief were not verified at the primary because nothing of KREW's graded on CPI; Will's whiteboard artifact was not updated (see GAPS); `git pull --rebase` and `scripts/safe-push.sh` skipped by the launch brief.

## COMPLETION — KREW — 2026-12-10
STATUS: ✅ DONE
CHANGED: AGENTS/KREW/{STATUS,THESIS,INSTRUMENT_VIEW,REGINALD_BRIEF}.md, workbook/{OBSERVATIONS,PREDICTIONS,EXPECTED_MOVES,RELATIONSHIPS}.tsv, collection/scripts/routine.py, collection/{flows/2026-12-10_count-1209,themes,routine/2026-12-10,odds/RESULT_2026-12-10.txt,pre-event/2026-12-09_fed.md,DATA_MAP.md}, archive/STATUS_rotation_2026-12-10.md; packets to TERRY, DAEDALUS; this memo
RESULT: D:L1555 done: Fed read final (12/09 real yield −7 bp, breakeven −2 bp: AS PRICED, rate link did not drive KRE); State Street 12/09 count 58.95M, the 12/04 redemption fully back (not an exit); FINRA already done 12/09 (11/30 settlement). D:L1425: SPLIT (vendors lasting vs KRE and software; CUBI scare; no cost shown on banks). 12/10 close $63.75 (−2.15%, less than SPY −2.93%): KRW-01 HIT; bands OUTSIDE-DOWN; THESIS v9 20%/16%; my v8 under-$60 16% corrected to 13% (RC-10). DAEDALUS items 1-4 built, self-test 16/16, seen on a real run.
GAPS: Whiteboard artifact not updated (time; it is Will's page, next KREW window). Jack Henry's 12/08 cause is search-summary only, pages not read. State Street's 12/10 count posts about 12/11.
WILL_NEEDS: None
FOLLOW-UP: 12/11 close routine and bands; HENRY's $65 band crossed on the 12/10 close (route to HENRY); KRW-02, -03 resolve 12/31.
