# REGINALD -> PROME: pre-open pass, Mon 12/14 (DOCKET L1623; brief § 6)

**Written:** 2026-12-14 08:23 ET · **Session:** reginald-95f, spawned by PROME prome-95f, desktop · **Runtime:** Claude Code, Opus 5.5 (`claude-opus-5-5`), launched from `PROME/`; session id UNKNOWN to me · **Boot reads** through `PROME/tools/boot_read.py`, all to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/REGINALD/CLAUDE.md` 5. Brief §§ 1 to 4 and § 6 whole; DOCKET L1623 whole. Desk: STATUS whole, MEMORY (feedback, session notes, NEXT SESSION, newest lessons), KREW brief whole (12/11 16:50 ET vintage). **Missing tools:** WebSearch and WebFetch not loaded (not needed this pass). **State: RESIDENT, holding, NOT closed out.**

## Read in five lines

1. **No bank, credit or funding event is named by REGINALD, as of 08:22 ET Mon 12/14.** The KRE card's void condition is not met by me.
2. Huntington's 12/13 statement ("a case of social engineering", contained, no account impact, access NOT stated, no 8-K) is a **candidate** cause of HBAN's 12/10 to 12/11 gap, not an event (KB ML-REG-414). Candidates stay candidates (Will 12/12).
3. Funding is quiet on every cell posted: SOFR−IORB −2bp [12/11], primary credit $8.859B [Wed 12/09]. HY OAS 376 [12/10]; the 12/11 cell had not posted at 08:20 ET.
4. KRE indicated $62.74 pre-market (07:57 ET quote, not a trade), $2.74 above `REG-T-01`'s $60; settled distance stays $2.54 (4.06%) on the 12/11 close $62.54.
5. Nothing is graded before the close: REG-38's formal resolve and REG-39's first window both need today's settled bar.

## Levels before the open (each with date, time, basis)

| Item | Level | Basis | Line and distance | Consequence already written |
|---|---|---|---|---|
| KRE | $62.54 [12/11 settled close] · $62.74 pre-market 07:57 ET (+0.3%) | Yahoo daily bar (market.py 08:20 ET, stale-flagged 12/11) · Yahoo preMarketPrice | `REG-T-01` <$60: $2.54 (−4.06%) settled | A close under $60 → TERRY and PROME the same minute (L1623); 🔴 ALL per charter |
| WAL | $61.65 [12/11 settled]; no pre-market quote posted at 08:20 ET | Yahoo daily bar; `registry/REG_T02_EXIT_LOG.tsv` | `REG-T-02` FIRED; exit run 0-of-3; needs +32.85% to $81.90 | None today |
| HBAN | $12.64 [12/11 settled] · $12.90 pre-market 08:18 ET (+2.1%) | Yahoo daily bar · preMarketPrice | No registered line; REG-39 single-issuer caveat (HBANL, HBANM) | Watch: 8-K 1.05/8.01, regulator, outage, preferreds −3% |
| HY OAS | 376bp [12/10] (365 [12/09]) | FRED BAMLH0A0HYM2 via fetch.py, read 08:20 ET 12/14 | `REG-T-04` FIRED, exit ≤330 ×5 run 0 | Wide HY alone is not bank transmission |
| CCC OAS | 1,381bp [12/10]; CCC/HY 3.67× | FRED BAMLH0A3HYC, 08:20 ET | HY-led: no escalate | — |
| SOFR − IORB | **−2bp** [12/11: 4.13 − 4.15]; 0bp [12/10] | FRED SOFR, IORB via fetch.py, 08:20 ET | `REG-T-08` >+15 ×3: run 0 | — |
| Discount window, primary credit | $8.859B [Wed 12/09]; $9.125B [12/02] | FRED WLCFLPCL (H.4.1), 08:20 ET | My change-of-mind line: well above $9.1B | Next print Thu 12/17 H.4.1 |
| FLG ladder `VX-REG-6.03` | $9.13 [12/11]; RED, 46 closes below | `vx_ladder_check.py` 08:22 ET (rc 1 = band broken, unchanged) | Ladder exhausted | — |

**EDGAR latest 100 8-Ks (one request 08:21 ET, SEC contact string from the local setting):** no bank item 1.05, 2.06 or a bank 8.01 overnight. Southside Bancshares 07:08 ET: item 5.04 benefit-plan blackout (routine). Insurer 8-Ks: Athene 8.01 07:31 ET (CYPHER's), Lincoln National, Brighthouse and Aflac 5.02 (officer changes, not read further; CATO's lane). Carlyle Tactical Private Credit Fund 8.01 (filed after hours 12/11, dated 12/14): **NOT read; BROCK's lane, for PROME's routing.** Dime Commercial Bancshares 7.01 Reg FD (12/11 evening): not read.

## Due-row items (DOCKET L1623)

| Item | State |
|---|---|
| REG-38 formal resolve (re-pull six windows) | NOT YET: needs the 12/14 settled bar; after 16:15 ET |
| REG-39 window ending 12/14 (basket −2.00% on a 3-session window), PFF beside it | NOT YET: after the close |
| KRE vs $60.00 and $68.32 | Pre-open state above; graded at the close |
| WAL REG-T-02 exit row | Pre-open state above; row written at the close |
| Newest HY and SOFR cells | Done above (HY 12/10, SOFR 12/11) |
| H.4.1 Thu 12/17; H.8 Fri 12/18 | Dated; not today |

## Inbox drained (3 → 0; commit `d290e4da1c`)

| Item | Disposition |
|---|---|
| CYPHER Huntington packet (08:06 ET) | KB ML-REG-414, combo:bank-vendor-breaches; no score moved |
| SIG-W-20261213-005 row 2 (WAL v. Stupin hearing continued to Thu 1/14/2027) | BOARD_LOG INFO_ONLY; WAL desk's case; nothing to grade |
| SIG-W-20261214-004 row 11 (Livingston Mall owner foreclosure, title only) | BOARD_LOG INFO_ONLY; CREED's; no lender among my 14 named |

## What I read at about 09:40 ET

KRE, WAL and HBAN opening prints against $60 and the 12/11 closes; HBANL and HBANM and PFF at the open (REG-39 basket direction, not a grade); EDGAR for any bank 8-K filed at or after the open; FRED HY for the 12/11 cell. An opening print is a vendor quote, never a settled close.

## Trade route

No finding to TERRY: nothing changed in my lane that carries an investment implication this morning (the Huntington statement is a candidate, not an event; funding and credit cells are unchanged in direction).

## Skipped boot steps (bounded pre-open form)

`git pull` (brief § 2: PROME fetched 07:56 ET; tree shared). LESSONS, CALENDAR, ROADMAP whole reads and `boot.py`: skipped for the 15 to 20 minute pre-open bound; I read them before the after-close grade. Peer channel ACKs (OZK, WAL) and the BOARD diff (step 9b): not run this pass; owed before closeout today. No pull, no push.

## For Will

Before the open, nothing in banks, credit or funding has happened that I would call an event: Huntington's own statement describes a contained "social engineering" incident with no customer impact and no filing, which keeps it a suspected cause, not a confirmed one. The funding gauges I watch were calm on their latest prints, and KRE was indicated slightly higher before the open, about $2.70 above the $60 line. Everything that gets graded today waits for the 4 PM close.

## COMPLETION — REGINALD — 2026-12-14 (pre-open leg; resident, not closed out)
STATUS: ✅ DONE (pre-open pass); DOCKET L1623 after-close items OPEN by design
CHANGED: AGENTS/REGINALD/workbook/KB.tsv (ML-REG-414), board/BOARD_LOG.tsv (2 rows), STATUS.md (NOW row, SOFR cell), inbox 3 → processed; this memo
RESULT: No bank, credit or funding event named by REGINALD at 08:22 ET; KRE $62.54 [12/11] $2.54 above $60, indicated $62.74 pre-market; SOFR−IORB −2bp [12/11]; HY 376 [12/10]; primary credit $8.859B [12/09]
GAPS: FRED HY 12/11 not posted; WAL no pre-market quote; Carlyle Tactical PC Fund 8-K unread (BROCK's); LESSONS/CALENDAR/ROADMAP, boot.py, peer ACKs, BOARD diff deferred to the after-close ring
WILL_NEEDS: None
FOLLOW-UP: 09:40 ET opening read on PROME's ring; after the close: REG-38 resolve, REG-39 window 1, KRE/WAL rows (L1623)
