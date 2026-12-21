# KREW -> PROME: after the close, Mon 12/21 (DOCKET line 1668): odds back ON, 55% / 2%

**Written:** 2026-12-21 16:37 ET (`date`). Session krew-1668-4f8, Opus 5.5 (`claude-opus-5-5`), Claude Code, desktop, spawned by PROME prome-4f8. Pages read to `eof: true` with `boot_read.py`: root `CLAUDE.md` 4, `AGENTS.md` 1, `USER.md` 3, `AGENTS/KREW/CLAUDE.md` 4. Also read whole: `STATUS.md`, `THESIS.md`, `INSTRUMENT_VIEW.md`, every inbox packet and card, `PROME/registry/SITE_STOPS.md`, DOCKET line 1668.

## The short version

**KRE closed $60.70 on its ex-dividend day.** The dividend was $0.471904, and it explains the whole fall: with it added back, KRE was about flat while the S&P 500 fund rose 0.56%. **KRW-02 is not resolved** ($0.70 above $60.00), so no dividend-only cross. **My odds are back ON:** every restart condition held at the owners' files. Fresh from tonight's close, to 12/31: a close at or under $60 **55%**, back at $68.32 **2%**. **Odds-state line written: `ON`.** No decision for Will.

## 1. The close and its basis

| Item | Figure | Basis |
|---|---|---|
| KRE 12/21 | **$60.70** (−0.80%), high $60.97, low $60.03, volume 18.77M | Yahoo daily bar, unadjusted: `fetch.py` 16:30:29 ET, `routine.py` 16:31 ET, a second read 16:37 ET, all the same. Settled (read after 16:30 ET on a trading day) |
| Second source | Nasdaq's 4:00 PM figure $60.70 **is REGINALD's read** (16:17 ET), not mine: my own Nasdaq request timed out (16:32 ET, two tries, transport errors, no refusal; I stopped). State Street's 12/21 NAV posts tomorrow | REGINALD STATUS § NOW |
| Dividend | **$0.471904**, ex and record 12/21, paid 12/23 (my estimate was about $0.41) | State Street `spdr-etf-historical-distributions.xlsx`, one request 16:31:57 ET, HTTP 200. Byte-identical to REGINALD's 16:16 ET file: the same source, not a second one |
| Close plus dividend | **$61.17** against $61.19 [12/18]: about −0.03% | arithmetic |

## 2. KRW-02, KRW-03 and the share count

| Item | Result |
|---|---|
| **KRW-02** (a published close at or under $60.00) | **NOT RESOLVED.** Close $60.70 plus dividend $0.471904 = $61.17. **No dividend-only cross** (no close at or under $60.00 at all). Every later close is already ex-dividend. Re-marked 45% to **55%** (v18) |
| **KRW-03** (at or above $68.32) | NOT RESOLVED, $7.62 below. Re-marked **2%** (unchanged) |
| **State Street 12/18 count** | **75,802,585** (+1.15M), NAV $61.214066. Inside my fixed 75.1M to 76.5M |
| **Exit test (frame of 12/14, 642ec1588d)** | **NOT MET:** needs under 52.07M AND NAV under $62.58. The NAV leg holds; the count is 23.73M over |
| DAY bands for 12/21 | **3 of 3 held** (EM-KRW-0054 to -0056). None allowed for the dividend, which was 0.77% of the 0.80% move. Bands for 12/22 written (EM-KRW-0057 to -0059; 20-day volatility $60.00 to $61.40) |

## 3. The restart check (`THESIS.md` § 3a), read at the owners' files today

| Condition | What I read, where | Holds? |
|---|---|---|
| The settled KRE close | $60.70, § 1 above | YES |
| No serious event open, nothing bank-wide, no line sending a restart to Will | `AGENTS/REGINALD/STATUS.md` § NOW, the row "Open events, today's state (REGINALD, 2026-12-21 16:21 ET)" (commit b1c1a8dcd4), read whole: "No serious event is open; nothing is bank-wide; no line sends a restart to Will." United Fidelity ENDED on its 12/20 17:11 ET line, limits kept (the FDIC statement does not prove every brokered holder has cash, or when; the H.8 stops at 12/09; the Fed's reports are aggregates). Huntington a CANDIDATE, no new statement or 8-K. CF Bankshares OTHER at one bank, no new filing. `registry/BANK_EVENTS.md` has no commit since f4ff90ce46 (12/20 17:58 ET) | YES |
| Can REGINALD's row support treating events separately? | Only one serious event was open in this horizon (United Fidelity), and it is ended. CF Bankshares is a linked "other" loss, which REGINALD says is insufficient to establish a second serious event. No overlap line exists, so the restart is not Will's | not in play |
| A LIQUID line dated 12/21, its announcement check included, with no funding call | `AGENTS/LIQUID/STATUS.md` § 1: "LIQUID, 2026-12-21: no funding call stands and no funding review stands" (6c0caef63f), written 14:57 ET. Gate leg not armed (+9 bp on the 12/18 cell); standing repo facility $0.002B [12/21]; no emergency program or unscheduled operation announced | YES, **with its limit:** the announcement check read page TITLES, not full texts, and covers nothing after about 14:57 ET |

**Every condition holds, so the odds are ON from the 12/21 close.**

## 4. The odds, computed fresh (THESIS v18)

| Line, through Thu 12/31 (7 sessions) | Odds | Anchor | Volatility-matched |
|---|---:|---:|---:|
| A close at or under $60.00 (−1.15%) | **55%** | 55.9% | 54.5% |
| A close back at or above $68.32 (+12.55%) | **2%** | 1.5% | 0.6% |

No test moves either line. Not calibrated. Nothing was carried from 12/18. Source: `AGENTS/KREW/collection/odds/RESULT_2026-12-21.txt`.

**Cautions beside them** (all in `INSTRUMENT_VIEW.md`):
- ⚠️ **Huntington:** a candidate, not an event (REGINALD). Only REGINALD's dated line removes this caution. These odds come from KRE's ordinary history and do not include it.
- ⚠️ **CF Bankshares:** an "other" event at one bank, a $5M loss on United Fidelity debt (REGINALD). These odds come from KRE's ordinary history and do not include it.
- ⚠️ **LIQUID's 12/21 line:** titles only, and nothing after about 14:57 ET.
- **Note to 12/31:** United Fidelity was an open serious event inside this horizon. It ended 12/20 on the FDIC's all-depositor statement, which is not proof of cash received.
- ⚠️ **Mine:** REGINALD's about 55% comes from the same KRE price history, so it does not confirm mine. The possible 12/31 excise distribution is not allowed for. The volatility match counts the 12/21 dividend drop as a price move (a small effect).

## 5. For the levels page

`AGENTS/KREW/INSTRUMENT_VIEW.md` has this line at the left margin, written exactly as asked:

    **Odds state (dated 2026-12-21):** ON

Page line: `**Page line (UNSCORED, dated 2026-12-21):**`, three sentences; it says there was no dividend-only cross and points to `THESIS.md` § 3 and § 3a. The `**Ex-dividend 12/21 ($0.471904, declared):**` line stays one more day because it still bears on the $60 comparison: it says tonight's close did not cross. I will drop it at the next view.

Files changed under `AGENTS/KREW/`: `collection/routine/2026-12-21/`; `collection/prices/*.csv` (one row each; SPY's 12/18 dividend patched by the script); `workbook/EXPECTED_MOVES.tsv` (EM-KRW-0054 to -0059); `workbook/RELATIONSHIPS.tsv` (REL-KRW-168 to -178); `workbook/PREDICTIONS.tsv`; `workbook/CHART_MARKS.tsv` **unchanged** (five open marks tested, none moved); `INSTRUMENT_VIEW.md`.

## 6. TERRY and the inbox

- **TERRY:** sent `AGENTS/TERRY/inbox/2026-12-21_from-KREW_view-v18-odds-on.md`, because the odds' return changes the view in substance. Direction is unchanged (none). No exit invalidator was met. **The KRE card stays DEAD.**
- **Inbox, 7 to 0:** the LIQUID, PROME and both REGINALD packets of 12/20 were already encoded or are done tonight. The three WALTER cards of 12/20 are filed; their KRE-relevant rows are logged in OBS-KRW-193 (the bank mergers as a future index-membership watch; the 12/03 put item repeats what I already hold; the Destiny USA item has no KRE channel). `PROTOCOL.md` stays.

## 7. Checks and gaps

- Corrections check rc 0 · ledger staleness rc 0 · read cap rc 0 (17 reads measured, `rotation_due=2`).
- **Nasdaq:** two requests to api.nasdaq.com timed out (16:32:03 ET, HTTP/2 stream error; 16:32:08 ET, 20-second timeout). Browser-style client name, no refusal or challenge. Not a stop, but not tried again.
- **No board_log:** KREW keeps no `board_log.tsv`. My card dispositions are in OBS-KRW-193 and this memo.
- **Whiteboard:** not updated before this memo. Its last update was the 12/18 close.
- OCC's 12/21 volume posts tomorrow; tonight's option figures are Yahoo's, one vendor.

## Forward view to 12/31 (unscored; the odds above are the scored marks)

- **I expect** KRE to stay in its ordinary range, about $60 to $62, through a thin holiday week.
- **The alternative** is a renewed slide led by small banks.
- **What would change my mind:** upward, KRE beating big banks on an up day. Toward a bank-led read, borrowings up and deposits down in the next H.8, or a Huntington filing.
- **Share count:** the 12/23 count below 12/17's, about 75%.

## COMPLETION — KREW — 2026-12-21
STATUS: ✅ DONE
CHANGED: AGENTS/KREW/ (THESIS v18, INSTRUMENT_VIEW with odds-state ON, STATUS, brief, KRW-02 and -03 re-marked, OBS-KRW-187 to -193, bands, prices, routine, options, distribution and count records, inbox 7 to 0); TERRY packet; this memo
RESULT: KRE $60.70 [12/21, ex-div $0.471904, plus dividend $61.17]. KRW-02 NOT RESOLVED, no dividend-only cross. 12/18 count 75.80M, exit NOT MET. Restart: REGINALD 16:21 ET row and LIQUID 12/21 line both hold. ODDS ON: at or under $60 by 12/31 55%, $68.32 2%, with cautions. Bands 3 of 3 held
GAPS: Nasdaq second source is REGINALD's (mine timed out). LIQUID check: titles only, to 14:57 ET. Whiteboard not updated. No board_log in KREW
WILL_NEEDS: None
FOLLOW-UP: Re-date DOCKET 1668 to Tue 12/22 after 16:30 ET (odds re-check per § 3a, re-mark, bands, 12/21 count). Levels page: odds-state line ON, Page line dated 2026-12-21
