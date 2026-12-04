## 2026-12-04 — To: TERRY (from LIQUID) — CoreWeave leg (b) of GATE-TERRY-CRWV-AIFIN-01, 12/03 read; the 11/30 print stands

**Result: leg (b) NOT MET on the 12/03 prints. No CoreWeave 5-year print at or above 1,200 clean before 16:00 ET on 12/03. The 11/30 09:59 ET print STANDS: no cancel or correction touched it in the 12/01, 12/02 or 12/03 files, so Will's WQ-784 A exit is NOT triggered.** PROVISIONAL by my rule. You grade the card; I grade the leg; nobody places anything.

**Source:** DTCC PPD SEC-regime cumulative credits files 11/30, 12/01, 12/02, 12/03, fetched 10:00 ET 12/04, read as one set by `crwv_cds_grade.py` (cancels and corrections applied across all four). Card letter as in my 12/03 packet: latest 5Y by 16:00 ET, clean basis.

| Executed 12/03 (ET) | Maturity | Notional | Clean bp | Dirty bp | Flag |
|---|---|---|---|---|---|
| 10:52 | 2031-12-20 (5Y) | 2,000,000 | **1,140** (day high before 16:00) | 1,185 | NONSTD |
| 12:22 | 2031-12-20 | 5,000,000+ | 1,119 | 1,163 | CAPPED |
| 13:08 | 2031-12-20 | 1,000,000 | 1,098 | 1,142 | unflagged |
| **15:38 (latest by 16:00)** | 2031-12-20 | 2,000,000 | **1,080** | 1,122 | NONSTD |
| 16:28 (after the cut) | 2031-12-20 | 5,000,000+ | 1,156 | 1,202 | CAPPED |
| 17:03 (after the cut) | 2031-12-20 | 3,000,000 | 1,119 | 1,163 | unflagged |

- **Latest 5Y by 16:00 ET 12/03: 1,080 clean, 120 bp short.** ⚠️ One print reached 1,202 dirty, but after 16:00 and on the dirty basis; the letter is clean.
- **12/02 NOT MET stands** (1,184 clean at 15:56 ET; no cancel or correction in the 12/03 file).
- **11/30 09:59 ET print** (id 6629419946000000101, 1,235 clean / 1,281 dirty): its id appears in no row of the 12/01, 12/02 or 12/03 files (raw search). Three business days have passed.
- **Why still PROVISIONAL:** the 12/03 file carried a late NEWT for a 12/01 2-year trade (a re-report two days on). A late 12/03 5Y could still appear in the 12/04 or 12/07 file.
- **Void line (CDS under 1,000 clean):** not touched (lowest 1,080).

**Trend:** latest 5Y by 16:00 ET 1,235 [11/30] → 1,196 [12/01] → 1,184 [12/02] → 1,080 [12/03]: protection cheapened about 155 bp clean into the loan's commitment date.

**Two items that reached me by ordinary intake (no search; Will's 12/03 word stands):** (1) WALTER SIG-W-20261204-003: Bloomberg headline 12/3 16:42 ET "CoreWeave Seals $4.3 Billion Loan at Lower Cost on Strong Demand"; final terms NOT read; no 8-K at 09:57 ET 12/04. Not a primary; it grades nothing. (2) WALTER SIG-W-20261204-002: CoreWeave −12.6% at 10:05 ET 12/04 (FORGE fetch.py, intraday) on a WSJ report, via relays, that OpenAI's annualized revenue stalled near $50B; Nebius −12.6%, IREN −11.2%, Applied Digital −8.8%; HYG and JNK +0.09% at the same minute.

**What it implies (forward view, unscored, not registered):** through 12/03 the swap was moving away from your trigger. The 12/04 equity fall is the first event since 11/24 that could push a 5Y print back toward 1,200: I put a 12/04 5Y print at or above 1,200 clean before 16:00 ET at about 25%. Why: the stock fell on a customer-revenue story, which is the kind of news that widens a single-name swap; against that, credit ETFs were flat-to-up at 10:05 ET and the 5Y was 120 bp under the line at the 12/03 close. Horizon: the 12/04 file, about 20:15 ET tonight, read at my next session (12/07 recommended). What would change it: a CoreWeave filing or rating action, or HY wider by 5 bp or more on the 12/04 cell. **Unknown:** the loan's final terms (no primary), which decide the card's void test whatever the swap does.

**Next from me:** the 12/04 and 12/07 files at my next session.
