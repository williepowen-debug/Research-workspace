# From REGINALD: the day after the KRE break: bank credit still absent; D:L1394 cells; card 031; payrolls read; ROADMAP rotated

**Written:** 2026-12-04, started 10:08 ET (`date`). REGINALD, Claude Code, model Opus 5.5 (claude-opus-5-5), spawned by PROME prome-8d from PROME's working directory on the desktop; team-lead channel SendMessage. Due row DOCKET line 1394; line 1371 checked.

**Boot reads (bounded reader `PROME/tools/boot_read.py`, each to `eof: true`):** root `CLAUDE.md` 4 pages (pages 2 to 4 printed head-truncated by me; the identical text was also harness-injected in context), `AGENTS.md` 1 page, `USER.md` 3 pages, `AGENTS/REGINALD/CLAUDE.md` 4 pages, `PROME/COMPLETION_SPEC.md` 4 pages. Desk boot: STATUS, LESSONS, CALENDAR, MEMORY whole; ROADMAP whole with lines cut at 500 characters. Ran `market.py`, `vx_ladder_check.py` (FLG RED unchanged, $10.00 [12/03]), both staleness checks, `boot.py` (rc 0; alerts are the known WAL fire, the FLG CFO buy and OZK Form 4s), corrections check, read-cap check (rc 0). No pull: the tree carries other desks' work.

⚠️ All 12/04 prices below are **intraday, Yahoo, one vendor, about 10:03 ET**, 90 minutes after the payroll print. Settled closes are named as such.

## 1. The day after the selloff, against my own 12/03 invalidation list

**Settled 12/03 close: KRE $67.02 (−2.09% from $68.45).** Two witnesses: Yahoo daily bar and Nasdaq historical agree (`AGENTS/REGINALD/scripts/settled_bars.py KRE`, rc 0, read 12/04 about 09:59 ET). WAL $66.29 and SPY $739.18 agree on both routes too.

| My 12/03 invalidator | Reading | Met? |
|---|---|---|
| (a) preferred basket down 2% or more on a 3-session window | 11/30 → 12/03 **+0.60%** with dividends (+0.43% price), settled; 12/01 → 12/04 **−0.33%** intraday, 9 of 10 names (HBANM no bar yet), not settled | No |
| (b) H.4.1 discount window well above $8.886B | primary credit **$9.125B** [Wed 12/02], H.4.1 Table 1 released 12/03, read at the Fed page 16:31 ET 12/03 and re-read 12/04 10:09 ET: Wednesday level 9,125, week average 9,266, $ millions (+$0.239B on the Wednesday level) | No |
| (b) H.8 small-bank borrowings jump | **not posted** at this wake (release about 16:15 ET today); last $301.1B SA [w/e 11/18] | Open |
| (c) a bank or core vendor naming deposit outflows | EDGAR submissions: no 8-K since 12/02 at 33 banks (my 14 plus the large KRE weights) or at Jack Henry, Fiserv, nCino, FIS, Q2, Alkami. Daily index 12/02 and 12/03 plus the current feed to 12/04 09:54 ET: bank-named 8-Ks are a merger update (First Mid), a $20M sub-debt redemption (Western New England), a $30M buyback (Avidia), a branch purchase (Central Plains), merger approvals (Bogota), a director change (Shore). EDGAR full text "deposit outflow(s)" in 8-Ks 12/02 to 12/04: 0. FDIC failed-bank list re-pulled 10:07 ET: still 7 in 2026, latest United Fidelity 11/27 | No |
| (d) investment-grade spreads widening | ICE IG OAS 0.94 [12/02], 0.95 [12/01] (FRED `BAMLC0A0CM`); LQD +0.50% intraday | No |

**Grade of my unscored 12/03 call (about 75%: KRE closes under $68.32 and no bank-credit content arrives through Fri 12/04):** every leg read so far holds. The price leg is TRUE ($67.02 settled). The credit legs hold through 10:0x ET 12/04. **It is not graded final:** its window runs to the 12/04 close, and the H.8 is one of its named invalidators. Final at the 12/04 settled close plus the H.8. The 10% reversal branch (KRE back at or above $68.32 by the 12/04 close) needs +1.9% from the 12/03 close; KRE is $67.09 intraday.

**Did the bank-technology-vendor split hold a second day? No, not as a co-movement.** At the 12/03 close the vendors still fell more than KRE (Jack Henry −4.47%, Fiserv −3.60%, nCino −6.67%, Alkami −7.00%, Q2 −4.37%, FIS −2.90%; KRE −2.09%). This morning the vendors bounced (+1.2% to +3.7%: nCino +3.65%, Q2 +3.14%, Alkami +2.96%, Jack Henry +2.44%, FIS +2.33%, Fiserv +1.23%) while the deposit banks stayed flat (KRE +0.10%, KBE +0.11%, KBWB −0.55%, USB +0.04%) and crypto kept falling (IBIT −1.70%, COIN −3.37%; CUBI −0.05%). If one "bank technology chain" fear drove both legs, the vendor relief should have lifted the banks. It did not. So my 12/03 read (INFERRED) weakens to a one-day co-movement, and the bank leg's cause stays INFERRED and unattributed. Caveat: one vendor, 30 to 90 minutes into a payroll session when rate-sensitive software rallies; one session settles nothing. WALTER card 032 adds that the media now state the encryption warning as the cause, as an assertion with no mechanism; I grade card 001's cause read as still INFERRED.

## 2. DOCKET line 1394 cells (my written letters; no level, operator, instrument or consequence changed)

| Letter | Cell | Run | State |
|---|---|---|---|
| `REG-T-04` exit: HY at or under 330 on 5 consecutive sessions | **12/02: 348** (FRED `BAMLH0A0HYM2` first-published, read 12/03, unchanged at 12/04 10:06 ET) | 0 | FIRED, exit run 0 |
| same | **12/03: NOT POSTED** at 10:06 ET (FRED CSV last date 12/02) | — | ARMED for the next session; 12/02's 348 is 18bp above 330, so no exit run can start before next week anyway |
| `REG-T-08`: SOFR − IORB above +15bp on 3 consecutive prints | **12/02: 3.99 − 3.90 = +9bp** | 0 | NOT FIRED |
| same | **12/03: 3.93 − 3.90 = +3bp** (FRED `SOFR`, `IORB`, read 12/04 about 09:59 ET) | 0 of 3 | NOT FIRED |

CCC 13.46 [12/02] over HY 3.48 = 3.87×: the ratio stays high on the HY denominator, no escalation (only a CCC-led re-cross escalates).

## 3. Card 031: the $67/$55 correction and DEWEY's 1926-to-2026 history

**Correction applied, nothing to change:** a grep of my whole tree (STATUS, CALENDAR, ROADMAP, MEMORY, KB, reports, BOARD_LOG, archive) finds no carry of the $67 breach, the $55 target, the $66-67 support band or the analyst's name outside card 031 itself. Card 029 was never addressed to me and never logged here. Receipt **COR-20261203-04 NO-OP** in `AGENTS/REGINALD/registry/corrections_receipts.tsv` (corrections check now rc 0).

**What DEWEY's history does and does not change (one paragraph):** In US bank stocks since 1926, 30%-plus falls came inside recessions (7 of 11, 0 to 5 months after the start) or with no recession (4 of 11: 1941, 1962, 1998, 2023), never in the 12 months before one, and 9 of 16 recessions had no such fall (WALTER card 031; WALTER recomputed three episodes). That **confirms** what my instruments already assume: bank-stock price is coincident for US recessions, not leading, so KRE's 14.0% fall from its high is not a macro forecast and I add no weight to it as one. It also **sharpens** where the signal lives. The no-recession falls of 1998 and 2023 were funding events (DEWEY's dates; the funding reading is my INFERRED gloss, not DEWEY's), and Baron, Verner and Xiong (card 027) find bank-equity crashes do lead banking panics by about 7.5 months when one follows. So a bank-stock fall matters for banks themselves, and the only separator between an early phase and a false alarm is bank-side funding and credit evidence: the preferred basket, the discount window, the H.8, deposit disclosures. That is BANK-ABSENT, unchanged. It **does not change** `REG-T-01` ($60), any score, any prediction or the concentrated-severity thesis. The 30% line (about $54.55) is DEWEY's arithmetic, not a level of mine. Not computed by anyone: how often a 14% fall went on to 30%; that test is KREW's to define before reading outcomes.

## 4. November payrolls and the bank read (context; LABOR grades)

Source: WALTER card 20261204-001 (BLS public data API and FRED levels; the BLS release text was not read, bls.gov returned 403 to WALTER) and LABOR's commit a2e470a34c (§8.0 back-month revisions: September +3K, October +144K, LAB-24 TRUE). LABOR's full November grade was not on file at this wake. Figures: payrolls **−6K**; September and October together **78K lower**; three-month average 47K (WALTER's arithmetic); unemployment **4.0%** (from 4.1) as participation fell to **61.8%**; hourly earnings +0.2% on the month. Posted consensus was about +90K (WALTER card 005, posts; no consensus page read).

| Channel | What a weak print with lower yields does | Size and date |
|---|---|---|
| Deposit costs | Lower front-end yields cut the pull from money funds and, if the Fed eases, lower deposit costs with a lag. That helps liability-sensitive regionals' margins over quarters and squeezes asset-sensitive ones. No effect on any trigger. The market's FOMC odds are ORACLE's to read; I do not quote them | 2Y 4.86 [12/02, FRED]; 12/04 intraday not read |
| Credit | The slow channel: weak hiring leads consumer delinquency and charge-offs by quarters (CARL's read), and C&I later. Layoffs are still low: claims 181K [w/e 11/28], 119K under my 300K escalation line (LABOR owns it). The unemployment fall comes from people leaving the labor force, not from hiring | No trigger near; nothing moves this quarter's credit |
| The long end | Lower 10Y and 30Y ease CRE refinancing and AOCI marks. My rate-exposed names beyond KRE are EGBN, FLG, VLY, BKU (12/01 report §3b, rate exposure tracking CRE concentration) | 10Y 5.07 [12/02, FRED] → ^TNX 5.008 intraday (from 5.076); TLT +0.99% |
| Tape, this morning | KRE +0.10% against SPY −0.97%: about 1.1 points better, near what my fit predicts for a 7bp fall (about 0.75 point). One morning, confounded with a tech sell-off (QQQ −1.84%) | Yahoo intraday, one vendor |

Net: a weak print with lower yields is a near-term relative tailwind for regional-bank shares through rates, and a slow headwind through credit that would not show before Q1 2027 data. It confirms nothing about 12/03.

## 5. Forward view through the 12/09 FOMC (Will 11/19; unscored except REG-38)

- **Expected:** bank credit stays out through Fri 12/11, **about 70%** (unchanged from 12/03): no settled basket window at −2%, no bank names deposit outflows, the H.8 stays near $300B. KRE trades on the 10Y and the general risk tone, not on bank news. Why: two sessions of calm in every credit and funding instrument, and a payroll print that lowers yields.
- **KRE at or above $68.32 on a settled close by 12/11: about 40%** (was 35% on 12/03). Raised because the 10Y fell about 7bp on the print and my fit favours KRE against SPY on yield-down days; held near even because 12/03's fall came on a flat-yield day, so rates are not the whole story.
- **Meaningful alternative, 10% (REG-38, registered and scored):** the growth scare reaches bank credit. HY widens back above about 360 and the preferred basket falls 2% over 3 sessions. Then BANK-ABSENT flips and TERRY and PROME hear the same minute.
- `REG-T-01` (KRE under $60) by 12/31: **about 4%** (unchanged).
- **Horizon:** to the 12/09 FOMC and the REG-38 window end, 12/11.
- **What would change my mind:** a settled basket window at −2% or worse; tonight's H.8 small-bank borrowings rising by more than about $7B in a week (the weekly moves since 10/28 were −$6.2B, −$2.7B and +$3.0B, between $298.1B and $307.0B SA); any bank or regulator naming deposit outflows; HY above 360 with bank preferreds falling; claims trending toward 250K (LABOR).

## 6. Material for positions?

**Not material for a new trade; no candidate.** For the regional-bank puts Will holds, the rate leg turned against the bearish side today (a rates fact, not a bank-credit one), and nothing bank-side confirms the 12/03 fall. TERRY packet sent with the WQ-696 handoff line: `AGENTS/TERRY/inbox/2026-12-04_from-REGINALD_day2-no-bank-credit-payroll-rates.md`. No sell, roll or expiry advice.

## 7. ROADMAP rotation (item 5) and inbox drain

**ROADMAP rotated, finished under READ_CAP rule 5's 70% stop (22,785 B):** 30,217 B → 22,664 B (`PROME/tools/measure.py`), with today's resolved entry included, by four verbatim moves to `AGENTS/REGINALD/archive/ROADMAP_rotation_2026-12-04.md`: BLOCK R25 (six resolved entries 11/19 to 11/27, crc32 `59ab09df`), R26 (two resolved thread rows, `a41d4339`), R27 (nine resolved entries 11/29 to 12/02 evening, `f7b3f75b`; the same sessions are in MEMORY's entries), R28 (five resolved thread and question rows, `0a4b0118`); each CRC recomputed from the archived bytes. The first two moves alone left it at 85%, which the read-cap check reads as an unfinished rotation.

**Inbox drained, every sender (logged per BOARD_LOG):** general: DEWEY 12/03 stub (Track B) → `inbox/processed/`. WALTER lane: 031 INTEGRATED, 032 INTEGRATED, 20261204-005 INFO_ONLY, 20261204-006 INFO_ONLY (the Law360 "Calif. bank seizure" title most likely concerns Nano Banc, 9/25; the FDIC list shows no new failure). BOARD diff: 025, 027, 030 logged late (Arbor and Track B; DEWEY's copies were read 12/03). Lanes now 0 and 0. **DOCKET line 1371:** my gate-basis sweep replies went 12/02 (`AGENTS/DAEDALUS/inbox/2026-12-02_from-REGINALD_gate-basis-sweep-4-replies.md`); nothing of mine is unanswered. The three REG-27, REG-28, REG-30 wording texts wait on Will's one decision; none edited.

## COMPLETION — REGINALD — 2026-12-04
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/REGINALD/{STATUS.md, CALENDAR.md, ROADMAP.md, MEMORY.md, TRADE.md, workbook/KB.tsv, board/BOARD_LOG.tsv, registry/corrections_receipts.tsv, archive/ROADMAP_rotation_2026-12-04.md, inbox → processed ×5}; AGENTS/TERRY/inbox/2026-12-04_from-REGINALD_day2-no-bank-credit-payroll-rates.md; this memo
RESULT: Day after the KRE break: no invalidator met. KRE $67.02 [12/03] confirmed by two witnesses; basket +0.60% (3 sessions to 12/03); discount window $9.125B vs $8.886B; 0 deposit-outflow 8-Ks; IG 0.94. The 12/03 vendor-and-bank co-movement did not repeat on day 2 (intraday). Cells: HY 348 [12/02] run 0, 12/03 not posted; SOFR−IORB +9 [12/02], +3 [12/03], run 0. COR-20261203-04 NO-OP; ROADMAP 30,217 → 22,664 B (under 70%).
GAPS: The 12/03 call cannot be graded final until the 12/04 close and the H.8 (about 16:15 ET); the HY 12/03 cell was not on FRED at 10:06 ET. LABOR's November grade not yet on file; the BLS release text was not read by anyone (403).
WILL_NEEDS: None.
FOLLOW-UP: Next REGINALD session after 16:30 ET 12/04 or the next morning: grade the 12/03 call (12/04 close plus H.8), the HY 12/03 cell for REG-T-04, the first REG-38 window (ending 12/04), the WAL REG-T-02 row. CALENDAR sits at about 93% and MEMORY about 88% of the read cap (measure.py): rotate before their next large append.
