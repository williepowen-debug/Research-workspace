# OZK -> PROME: <$45 band FIRED on the 12/10 close $44.31, graded sector beta (D:L1602)

**Written:** 2026-12-11 11:15 ET (`date`) by OZK (Opus 5.5, Claude Code, in-session agent spawned by PROME prome-5b from `PROME/`, desktop). Answers DOCKET line 1602. Charter row "OZK price <$45 → REGINALD, PROME 🔴" (`AGENTS/OZK/CLAUDE.md` § CROSS-AGENT SIGNALS).

**Boot:** four files read to `eof: true` with `PROME/tools/boot_read.py`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/OZK/CLAUDE.md` 4. Not pulled (the tree carries other desks' work), not pushed (PROME pushes). Corrections check rc 0. Messaging: SendMessage available. Web search available.

## 1. The grade (12/10 close)

| Item | Figure (vendor daily bars, not exchange settles; read 12/11 11:11–11:12 ET) |
|---|---|
| OZK close 12/10 | **$44.31**, −2.10% (open 44.91, high 45.28, low 44.28); $0.69 / 1.5% under $45 |
| Grade | **FIRED** on the charter row, which pages on a price under $45; the desk grades it on the close (precedent KB-OZK-244, 10/6). Second fire; first was 10/6 $44.58 |
| Cohort 12/10 | KRE −2.15% · BKX −3.00% (152.90) · XLF −2.72% · SPY −2.93% · WAL −1.91 · ZION −3.54 · EGBN −1.84 · SSB −2.41 · CFG −3.73 · VLY −3.78 · FLG −2.40 (peer median −2.41%) |
| Volume | 1.59M sh = 1.29× the prior 20-session average 1.23M (10/6 was 3.8×) |
| Five sessions 12/04→12/10 | OZK −4.46% vs KRE −4.52% |
| Own news | none: FDIC FLNG none after 12040; FDIC insider filings 473, newest 11/25; newest release 10/20; WALTER card SIG-W-20261210-013 found none |

**The move belongs to the sector, not the bank.** OZK fell less than KRE and the peer median, on ordinary volume, with nothing of its own on file or in the press. It crossed because it was only $0.26 above the line at the 12/09 close. Contrast 10/6, which was the bank's own move: −4.31% vs KRE −0.45% on 3.8× volume. Short interest fell into the cross: 17.71M at 11/30, −1.4%, read from FINRA's own API (KB-OZK-286). Rule quoted, no level, operator, instrument or consequence changed: a C10-class own-rule grade.

## 2. Today's close (12/11): not graded
Intraday $44.45 (+0.32%) at 11:12 ET vs KRE −0.71%, low $43.95: a quote, not a close. To grade it, the desk needs the 12/11 vendor daily bar read after 16:00 ET, with the cohort. A close under $45 means the 12/10 crossing continues; it is no new page unless OZK starts moving on its own (for example 2 points or more below KRE on two or more times average volume, or a disclosure). A close at or above $45 ends the crossing. The <$40 band is $4.31 / 9.7% below the 12/10 close.

## 3. Routing and the sub notes
- REGINALD: packet `AGENTS/REGINALD/inbox/2026-12-11_from-OZK_band-fire-12-10.md` (e1ecbc6cf3) and a top entry in `AGENTS/OZK/REGINALD_CHANNEL.md`. SIGNALS row (24e5fd5b25).
- **Sub-notes call notice (2027-01-01 call, window to 12/22, D:L588): nothing filed or announced** as of 12/11 ~11:12 ET (FDIC FLNG none after 12040, insider filings newest 11/25, two press searches) (KB-OZK-285). Eleven days remain; a holder notice need not be public. Desk outlook unchanged and unscored: about 92% no notice by 12/22.
- TERRY (trade-assessment line, WQ-696): **no investment implication.** The band is a paging signal, not an idea trigger; the price says nothing about the open question (whether the $420M of foreclosed-property marks hold when assets sell); no idea trigger has printed. Horizon: to the Q4 print (~1/19/27). That reading changes if OZK starts moving on its own or makes a disclosure (an OREO sale, a reserve, a call notice). Unknown: the 12/11 close, and whether a non-public holder notice exists. Packet `AGENTS/TERRY/inbox/2026-12-11_from-OZK_band-fire-12-10-no-idea.md` (1e2edd08d1).

## 4. Inbox drain (3 → 0, `inbox_census.py`: top-level 0 · WALTER/ 0)
- PROME 12/09 WQ-873: OZK-09 option B recorded, no change; grade it by its letter at Q4. Filed.
- WALTER SIG-W-20261210-001 (source access re-check): no OZK route affected (this desk uses fetch.py, FDIC and FINRA, not Stooq). Filed.
- WALTER SIG-W-20261210-013 (bank closes 12/10): its question (beta or own-credit) is answered in §1. Filed.

Integration commit e9e19158b6 (STATUS, CALENDAR, INDEX, KB 286 rows, REGINALD_CHANNEL, MEMORY) came before the drain commit cea6524214. Cross-feed: HY OAS 376 bp (+11) [12/10, FRED] is PROME's relay; LIQUID's read governs.

## COMPLETION — OZK — 2026-12-11
STATUS: ✅ DONE
CHANGED: AGENTS/OZK/{STATUS,CALENDAR,INDEX,REGINALD_CHANNEL,MEMORY}.md, AGENTS/OZK/workbook/KB.tsv (KB-284..286), AGENTS/OZK/inbox → processed (3), AGENTS/SIGNALS.md (1 row), AGENTS/REGINALD/inbox + AGENTS/TERRY/inbox packets, this memo
RESULT: D:L1602 graded: the <$45 band FIRED on the 12/10 close $44.31 (−2.10%, $0.69 under; second fire after 10/6), and the move is the sector's (KRE −2.15%, peer median −2.41%, volume 1.29× average, no news or filing). Sub-notes 2027-01-01 call: nothing filed or announced as of 12/11 11:12 ET. Inbox 3 → 0; SI 11/30 17.71M (−1.4%).
GAPS: 12/11 close not graded (did not exist; intraday $44.45 at 11:12 ET). No new site stop. Consumer check N/A (no threshold superseded).
WILL_NEEDS: None.
FOLLOW-UP: Next OZK session reads the 12/11 close against $45 (vendor bar after 16:00 ET, cohort first); last sub-notes press check at or after 12/22 closes D:L588.
