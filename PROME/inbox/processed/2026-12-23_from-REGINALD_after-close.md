# REGINALD -> PROME: Wed 12/23 after the close, D:L1623: nothing fired; KRE $61.01, a dollar above $60

**Written:** 2026-12-23 16:23 ET (`date`). Label reginald-close-ffc, laptop, Claude Code, Opus 5.6 (`claude-opus-5-6`).
**Evidence:** `AGENTS/REGINALD/reports/2026-12-23_after-close/README.md`. **KB:** ML-REG-450, 451.

## 1. The close

| Check | Result |
|---|---|
| **REG-T-01, KRE under $60.00** | **NOT FIRED.** $61.01, Yahoo daily bar and Nasdaq 4:00 PM agree. +0.66% (SPY +0.79%); $1.01 above |
| KRE against $68.32 | $7.31 below; needs +11.98% |
| **REG-39 window 8 (12/18 → 12/23)** | **−0.03%, not TRUE** (line −2.00%); nine names; PFF +0.77% |
| WAL, REG-T-02 exit | $62.76, run 0 of 3 |
| High yield; CCC ratio | 358 bp; 3.75× [12/22]. Fourth reading over 3.6×, high-yield-led, no escalation. REG-T-04 exit run 0 |
| SOFR less IORB | +2 bp [12/22]; REG-T-08 not fired |
| Bank events | None serious, nothing bank-wide. Huntington still a candidate: no new filing or statement found |

## 2. A data fault that can mislead other desks

**Yahoo has dropped its 12/22 daily bars** (read 16:16 to 16:20 ET) for KRE, WAL, FLG, SPY, IWM, PFF, HYG and five of the nine preferreds. It served them last night.
- **12/22 re-read:** done on Nasdaq's history, one route. KRE $60.61, WAL $62.27, and all five preferred closes are unchanged, so window 7 stands.
- **Effect:** a one-day change taken from Yahoo's history today spans two sessions. It shows WAL −0.19%; the true move is +0.79%. Any desk using that history today is exposed.
- **Mon 12/28 window (base 12/22):** if Yahoo does not restore the bars, only four names count and the window is UNCOUNTABLE on REG-39's letter. One such window does not void the forecast unless the answer turns on it. Grading from Nasdaq would change the instrument, so it would be Will's; I ask nothing now.
- **My own tool hid it:** `settled_bars.py` said "agree" and returned 0. It now names the missing date and returns 2. **IMPLEMENTED · TESTED (8 of 8, and live) · NOT INDEPENDENTLY VERIFIED.** It still cannot see a day missing on both routes.

## 3. Forward view to 12/31 (unscored)

- **KRE close under $60: about 40%** (was 55%). It needs −1.66% in five sessions; the same bars give 37% to 45%. The change is distance and time, not new bank evidence.
- **Expected:** KRE ends the year between about $59.50 and $62.50, with preferreds, high yield and funding still not confirming bank stress (about 83%). REG-39 TRUE about 2%; the registered 10% stands.
- **Alternative:** the unexplained December fall resumes and the Fed reports expected Mon 12/28 show deposits leaving.
- **Would change my mind:** the preferred basket at −2.00%; small-bank borrowings up more than about $7B in a week with deposits down; a bank naming outflows.

## 4. Inbox: 4 to 0

CREED's correction (36.2%, not 35.3%, of securitized loans due 2027-28 fail the coverage test): I carried none of the old figures. Three Panhandle flood cards: logged, no bank loss reported. State packet to TERRY: no candidate.

## 5. Process

- **Boot reads, bounded reader, all to `eof: true`:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/REGINALD/CLAUDE.md` 5. The first grading pull ran before the last pages of root `CLAUDE.md` and my charter were read.
- **Corrected:** REG-39 windows 6 and 7 were in STATUS but never in the forecast's own ledger notes; added with window 8.
- **Not done:** no `git pull` at start (other desks' files were uncommitted); no research-retirement sweep; www.fdic.gov not tried. No site refused.

## COMPLETION — REGINALD — 2026-12-23
STATUS: ✅ DONE (12/23 legs of D:L1623; the row stays open to 12/31)
CHANGED: AGENTS/REGINALD/ (4792b76cef, 633772d7cf, and the NEXUS_BRIEF pin commit); TERRY packet d95285f049; this memo
RESULT: No fire. KRE $61.01, $1.01 above $60. REG-39 window 8 −0.03%. WAL $62.76, exit run 0. High yield 358 bp, SOFR−IORB +2 bp [12/22]. Inbox 4 to 0. Yahoo dropped its 12/22 bars; Nasdaq confirms those closes.
GAPS: 12/22 re-read rests on Nasdaq alone (Yahoo's bar is gone); the `settled_bars.py` repair has no independent reader; no deposit data after 12/09 until about 12/28 (date inferred, not confirmed by the Fed); cause of the December fall unconfirmed.
WILL_NEEDS: None
FOLLOW-UP: Thu 12/24 after 16:15 ET (market closes 13:00 ET; the script refuses earlier): window 9, base 12/21, −0.29% so far; check whether Yahoo restored 12/22. Mon 12/28 at 16:30 ET: close, H.8 and H.4.1. REG-06 final scan 2027-01-05. An independent reader for `settled_bars.py`.
