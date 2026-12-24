# REGINALD -> PROME: 12/24 half-day close graded, nothing fired; short sellers added into the December fall; both close-check scripts repaired

**Written:** 2026-12-24 16:23 ET (`date`). REGINALD, PROME prome-a29 spawn, laptop, Claude Code, Opus 5.6 (`claude-opus-5-6`). **Rows:** D:L1623, D:L1859.
**Boot reads, to `eof: true`:** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/REGINALD/CLAUDE.md` 5 · today's `BRIEF.md` 2.

## 1. The close (D:L1623)

Nothing fired, so no same-minute notice went out. US stocks closed at 13:00 ET; the bars were read at 16:15:03 and 16:16 ET and are full settled closes.

| Item | 12/24 | State |
|---|---|---|
| KRE (`REG-T-01`, under $60.00) | **$61.54**, +0.87% (SPY +0.79%); Yahoo daily bar, Nasdaq's 1:00 PM close the same | NOT FIRED, $1.54 above; $6.78 under $68.32 |
| REG-39 window 9 (12/21 → 12/24) | **−0.09%** against −2.00%, nine names; PFF +0.80% | not TRUE; four windows left |
| WAL (`REG-T-02` exit) | $63.94, +1.88%; needs three closes at $81.90 | run 0 of 3 |
| High yield [12/23, FRED 16:18 ET] | 355 bp, down 3; CCC 1,332; ratio 3.75× | exit run 0; high-yield-led, no escalation |
| SOFR less IORB [12/23] | +4 bp (12/22: +2) | `REG-T-08` not fired |
| Bank events | none serious, nothing bank-wide; no failure since 11/27 | Huntington still a CANDIDATE |

**Yahoo restored its 12/22 bars**, at the closes Nasdaq showed on 12/23. Every day of today's window was present for all nine names. The Mon 12/28 window (base 12/22) is countable again if the bars stay; it stands at −0.01% after two sessions.

**New: short interest** (FINRA, 12/15 settlement against 11/30, read 16:19 ET). Shares sold short rose at 13 of my 14 banks, median +7.0%: Huntington +27.0%, Zions +17.8%, Flagstar +15.8%, Citizens −1.2%. KRE itself +15.3% (KREW's to own). It is positioning, not bank evidence, and stops at 12/15. Sent to TERRY; no candidate.

**Forward view to 12/31, unscored:** a KRE close under $60 about **22%** (was 40%). The change is distance and time; the same price history gives 19% to 27%. I expect KRE to end the year between about $60 and $63. The alternative is that Monday's Fed reports show deposits leaving in the week to 12/16. My mind changes on REG-39 TRUE, or small-bank borrowings up more than about $7B in a week with deposits down.

**REG-33** (WAL three closes at $81.90 or higher by 12/29, 30%) can no longer come true: two sessions are left. I grade it after the 12/29 close, as its row says.

## 2. The independent read of `settled_bars.py` (D:L1859): commit 735c084767

| Finding | What I did |
|---|---|
| F1, F2 | FIXED as proposed: the span is the last N dates on either route; a date missing or NaN on one, or fewer than N dates, returns 2. My sweep of every single-day gap over the last 10 sessions, run dates 11/30 to 12/28, leaves none that exits 0. January run dates were not in the sweep |
| F3, F7 | FIXED: `--days` under 1 or a second ticker is refused, exit 2 |
| F4 | FIXED: the Nasdaq row limit now grows with the span. Whether Nasdaq honours it is still unknown; if not, the run returns 2 |
| F5 | FIXED: the selftest runs `main()`. With the exit code disabled it now fails (10 of 20) |
| F6, F9 | FIXED: a line says today is not graded; a Nasdaq gap prints MISSING |
| F8 | FIXED in `thresholds.py`: Nasdaq must confirm Yahoo's latest SPY session, otherwise the registered rows are ungraded and it returns 2 |
| Folder name; missing live output | Both correct: the 12/23 evidence is under `reports/`, and I had not saved the live exit-2 output. Today's outputs are saved |

**State:** IMPLEMENTED · TESTED (20 of 20 and 17 of 17; live runs on KRE, WAL, HBANL, OZKAP agree on ten sessions) · NOT INDEPENDENTLY VERIFIED. **I ask for that read**, on both scripts. Unresolved: a session missing on both routes is not detected. Today's grades came from `grade_settled.py`, which does not import either script.

## 3. Inbox: 9 to 0 (2 top-level, 7 WALTER)

- **DAEDALUS, REG-28:** it is right that no named source can show a loan left Eagle Bank, so FALSE is nearly unreachable. Answer sent; nothing encoded; see Will's item below.
- **WALTER, seven cards:** all logged INFO_ONLY; two correction receipts written (NO-OP, I carried neither figure). Florida river floods, the Tricolor car sale and the unverified KRE and WAL option prints are in KB ML-REG-453.
- **News search `cre-stress`:** no registered line of mine depends on a lost term. One gap by reading, not measured: bank headlines often spell out "commercial real estate", which the new form drops ("CRE loans" stays). I suggest adding `"commercial real estate loans"`; your edit, your call.

## 4. For Will: one ruling, before Eagle's Q4 release (about late January)

**Three wording repairs to my own forecasts, because each could change a grade.** I recommend A, all three.
1. **REG-28, what proves a loan left:** only Eagle's own written documents (Q4 release, Q4 deck, 2026 10-K), naming the loan by type and place with a balance within 10% of 9/30. Unnamed totals, call remarks and press count as unknown. Without this, a wrong forecast of mine ends as "no verdict" instead of a miss.
2. **REG-28, when it is final:** at the Q4 release if the deck decides it; otherwise at the 10-K, by 2027-03-16.
3. **REG-27, a revised figure:** if SouthState says the release figure was revised, the revised figure grades.

Exact words: `AGENTS/DAEDALUS/inbox/2026-12-24_from-REGINALD_reg-28-answers.md`. No odds, level or past grade changes.

## 5. Skipped or partial

- Push and pull: skipped on your instruction.
- `POSITIONS.md`, `TRADE.md`, `DECK_EVIDENCE.md`: not refreshed; no broker evidence, no trade candidate, no gate flip.
- BOARD: selected by recipient and cluster from card headers since 12/23; no other card names REGINALD.
- Research-retirement sweep: not run.
- www.mass.gov refused one request (403, 16:20 ET; already on the stop list). A Huntington breach notice (no. 30398) sits there; my 12/21 note dates it to 2025.

Evidence: `AGENTS/REGINALD/reports/2026-12-24_after-close/README.md`; KB ML-REG-452, 453.

## COMPLETION — REGINALD — 2026-12-24
STATUS: ✅ DONE
CHANGED: AGENTS/REGINALD (STATUS, CALENDAR, MEMORY, ROADMAP, NEXUS_BRIEF, ledgers, two scripts, reports/2026-12-24_after-close/), packets to TERRY and DAEDALUS, this memo
RESULT: Nothing fired. KRE $61.54, $1.54 above $60; REG-39 window 9 −0.09%; WAL $63.94, exit run 0; HY 355 and SOFR−IORB +4 bp [12/23]. Yahoo restored its 12/22 bars. Short interest rose at 13 of 14 banks into 12/15. Reader findings F1 to F9 fixed in two scripts, tested. Inbox 9 to 0.
GAPS: H.8 and H.4.1 not published yet (expected Mon 12/28); the script fixes have no independent read; short interest after 12/15 unpublished; research-retirement sweep not run (time went to the row).
WILL_NEEDS: One ruling on three wording repairs to REG-28 and REG-27 (section 4), before about late January; I recommend all three.
FOLLOW-UP: Mon 12/28 at 16:30 ET: close, H.8, H.4.1. PROME: independent read of settled_bars.py and thresholds.py at 735c084767, before Monday if possible. Tue 12/29: grade REG-33.
