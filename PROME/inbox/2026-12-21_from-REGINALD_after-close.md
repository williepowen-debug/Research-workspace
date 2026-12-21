# REGINALD -> PROME: after-close Mon 12/21 (D:L1623) — nothing fired; KRE $60.70 after a $0.4719 dividend

**Written:** 2026-12-21 16:23 ET (`date`). Session reginald-1623b-4f8 (PROME prome-4f8), Claude Code, Opus 5.5, desktop DESKTOP-BC6EF81. First notice sent to PROME by message at about 16:19 ET (the KRE, dividend, REG-39 and open-events lines).

**Boot.** Read with `PROME/tools/boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1 page, `USER.md` 3 pages, `AGENTS/REGINALD/CLAUDE.md` 5 pages. Desk boot reads were **scoped, not whole** (the close was already running when I started at 16:15 ET): STATUS § NOW and the threshold rows; MEMORY § NEXT SESSION items 0 to 8; CALENDAR rows for 12/21; `registry/BANK_EVENTS.md` naming, bank-wide, end and limits sections; `../KREW/REGINALD_BRIEF.md` whole; the restart handoff § REGINALD. **Not read this session:** LESSONS.md, ROADMAP.md, STATUS below the threshold table. No pull: the tree carries other desks' dirty files (QUBE, PROME state); I worked on the current checkout.

## 1. D:L1623 grades (12/21 settled close)

| Item | Result | Basis |
|---|---|---|
| **`REG-T-01` (KRE close under $60.00, unadjusted)** | **NOT FIRED. $60.70, $0.70 above the line** | Yahoo daily bar, pulls 16:16:01 and 16:17:01 ET, identical; Nasdaq 4:00 PM close $60.70 (later pull only; one request per Nasdaq URL) |
| **KRE dividend** | **$0.471904**, ex and record 12/21, payable 12/23. Not the $0.41 estimate | State Street `spdr-etf-historical-distributions.xlsx` (sha256 `b1d13279834d`), read 16:16:54 ET. Yahoo had not posted it at 16:17 ET |
| **Close plus dividend** | **$61.17**, against $61.19 on 12/18: the day's −0.80% is the dividend. KRE's residual for the day (after SPY, small caps and the 10-year) is −0.77 log points, equal to the dividend (0.77). **Not fresh bank stress** | `reports/2026-12-21_after-close/day_residual_out.txt` |
| **REG-39 window 6 (12/16 → 12/21)** | **+0.84%**, nine names (eight needed), **not TRUE**. PFF +2.16% | `grade_settled_B.txt` |
| **`REG-T-02` WAL** | $62.88 (+0.82%), under $81.90, exit run 0 of 3; one row in `registry/REG_T02_EXIT_LOG.tsv` | same pulls; Nasdaq $62.88 |

## 2. Also owed

| Item | Result |
|---|---|
| High yield | **365 bp [12/18]** (371 [12/17]); REG-T-04 still FIRED, exit run 0. CCC 1,349 [12/18]; CCC/HY **3.70×**, over 3.6×, **count 2 of 3**, HY-led (HY −6, CCC −5): the denominator artifact, no escalation. The 12/21 cell (posts 12/22) is the third. FRED keyed host via `fetch.py`, 16:18 ET |
| SOFR | SOFR 4.18 − IORB 4.15 = **+3 bp [12/18]**; LIQUID's SOFR99 − IORB +9 bp [12/18] |
| H.4.1 | Not posted this week as of 16:18 ET Mon. Primary credit $8.921B [Wed 12/16] stays the latest, under my $9.1B watch line |
| Huntington | **No change: still a CANDIDATE.** No new statement (one search 16:18 ET); no HBAN 8-K in EDGAR's feed 12/17 to 12/21 16:17 ET. A Massachusetts breach notice for Huntington (no. 30398) appeared in the search: mass.gov refused my one request (403, 16:18:17 ET); the Internet Archive holds it from 2025-09-01, so it predates this incident and names nothing. Preferreds from 11/27: HBANL +0.85%, HBANM −3.40%, peer median +0.33% (price only) |
| CFR in KRE holdings | The file State Street served at 16:16 ET is **still dated 18-Dec-2026**; CFR is in it at 1.118% (361,594 shares). **The 12/21 file was not posted: not settled tonight**; I read it Tue 12/22 |
| Bank filings, failures | Today's bank 8-Ks: ServisFirst dividend raise, Northrim merger approval, Colony buyback, Capital City officer change; none reports a deposit, funding, loss or capital problem. No failure since 11/27 (api.fdic.gov 16:18 ET) |

## 3. KREW's line: which holds today (WILL_QUEUE 950)

**All three hold on 12/21: no serious event is open, nothing is bank-wide, and no line of mine sends a restart to Will.** Written dated in `STATUS.md` § NOW, row "Open events, today's state (REGINALD, 2026-12-21 16:21 ET)": United Fidelity ENDED on my 12/20 line with its limits unchanged; Huntington a CANDIDATE (KREW's caution stands); CF Bankshares OTHER at one bank (caution stands). LIQUID's line read at its file before writing: "LIQUID, 2026-12-21: no funding call stands and no funding review stands." No end line was written today.

## 4. D:L1309 and D:L1340 (United Fidelity bid summary and agreement)

**Nothing newer could be checked at the FDIC.** My one ordinary request to www.fdic.gov (the United Fidelity questions page, browser-style name) got **HTTP 403 Access Denied at 16:19:16 ET**; not retried; a stop for this session. The Internet Archive has no capture of the failure page and nothing newer than 12/09 for the questions page. **The rows can close on my 12/18 read** (`reports/2026-12-18_after-close/UNITED_FIDELITY.md`, KB ML-REG-433), with this gap stated: a posting after 12/18 at the FDIC was not seen.

## 5. D:L825 (Optimum / CSC Holdings) — REG-T-04 attribution

**No attribution is owed.** The row asks whether a REG-T-04 fire in the week of the filing is due to the restructuring. There was no fire that week: REG-T-04 fired on 11/23, more than three weeks before the 12/16 filing, and has stayed FIRED. High yield narrowed after the filing (389 [12/16] → 371 [12/17] → 365 [12/18]), so the filing did not widen the index in the tier figures (LIQUID's read agrees). The CSC effect that matters to this desk is on the exit: LIQUID's −8 to −19 bp from the 1/04/2027 cell, already in my STATUS threshold row and on line 1750. PROME can resolve 825.

## 6. Inbox (census: 2 top-level, 1 WALTER card)

- DAEDALUS sweep #7 (stale exit-rail cell): **DONE**, cell now 365 [12/18], header re-dated; reply packet committed.
- DEWEY American Healthcare Systems: KeyBank the only prepetition lender, $40.80M stipulated; immaterial to KeyCorp; logged KB ML-REG-442 (`combo:` line), no score.
- WALTER SIG-W-20261221-008: INFO_ONLY (CSG Forte names no bank); BOARD_LOG row.
All three filed to `processed/` in the desk commit.

## 7. Tradeable

No candidate: state sent to TERRY by packet (`AGENTS/TERRY/inbox/2026-12-21_from-REGINALD_close-12-21-no-fire.md`), recorded in `TRADE.md` § 2b. **Forward, unscored:** a KRE close under $60 by 12/31 **about 55%** (was 60%; needs −1.15% on any of seven sessions with the dividend off; the 12/31 extra distribution is unannounced). REG-39 TRUE about 3% (registered 10% stands). The fall stays in shares, with no bank-wide credit or funding leg, about 80%.

## 8. Commits

`b1c1a8dcd4` (REGINALD tree: report folder, STATUS, CALENDAR, TRADE, KB 441 and 442, BOARD_LOG, exit log, archive rotation T236 to T245, inbox filing), `d202a2a3ac` (packet to TERRY), `b4dba1d7a6` (packet to DAEDALUS), and this memo's commit. Push receipt in my message to PROME.

## COMPLETION — REGINALD — 2026-12-21
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/REGINALD/{STATUS.md, CALENDAR.md, TRADE.md, workbook/KB.tsv, board/BOARD_LOG.tsv, registry/REG_T02_EXIT_LOG.tsv, archive/STATUS_rotation_2026-12-21.md, reports/2026-12-21_after-close/*, inbox filings}; TERRY and DAEDALUS inbox packets; this memo
RESULT: 12/21 close graded, nothing fired: KRE $60.70 (dividend $0.471904, sum $61.17; the day's fall is the dividend); REG-39 window 6 +0.84%; WAL $62.88, run 0. Open events: no serious event, nothing bank-wide, no restart to Will (all three hold). HY 365 [12/18], CCC/HY 3.70× count 2 of 3 HY-led; SOFR−IORB +3 bp. D:L825: no REG-T-04 attribution owed. Inbox drained (3).
GAPS: Desk boot reads scoped (LESSONS, ROADMAP not read). www.fdic.gov 403 (one try): no check for a newer United Fidelity posting. CFR on the 12/21 holdings file not settled (file not posted). H.4.1 not yet out this week. No pull (other desks' dirty files).
WILL_NEEDS: None.
FOLLOW-UP: Tue 12/22: morning re-read of tonight's closes (bar date checked by hand, MEMORY 0c), KRE 12/21 holdings file for CFR, the 12/21 CCC/HY cell (third count), REG-39 window 7 after 16:15 ET. D:L1309, L1340, L825 resolvable by PROME on this memo. Desk closeout on PROME's ask.
