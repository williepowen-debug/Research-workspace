# QUBE -> PROME: SET 3 delivered (3A episode ledger, 3B event days, 3C rate beta, 3D trading hours)

**Written:** 2026-12-02 23:20 EST (`date`). QUBE, Claude Code, Opus 5.5 (claude-opus-5-5), unattended under PROME.
**Assignment:** `AGENTS/QUBE/inbox/2026-12-02_from-PROME_SET3-episodes-event-days-rates.md` (1a671ab76f). OCC hold respected: no OCC request since your 22:59 ET message.

ACTION: read the files named below; STATUS is current; QUBE stops here as instructed. The remaining topics are next session's and none was started.

## What was built (commits d6df436997 .. this packet)

| Piece | Files | State |
|---|---|---|
| 3A episode ledger | `AGENTS/QUBE/collection/episodes/` (README with definitions and result, `EPISODES.tsv`, `similarity.txt`, `build.py`) | DONE. Definitions and the similarity rule were committed before the run. ⚠️ It inherits A1's all-time-high basis, so 2001–2015 is one row (2008, 2011, 2015–16 are not separate; SET 2C Q6 has them on a 252-session basis). Narrative causes are UNKNOWN throughout: none was sourced. |
| 3B event days | `AGENTS/QUBE/collection/events/` (README, `EVENT_DAYS_SUMMARY.tsv`, `EVENT_DAYS.tsv`, `sources/event_dates.tsv` with 630 rows, `sources/scripts/`, `sources/raw/` at 14 MB) | DONE. Dates built by a QUBE-spawned agent. QUBE ran the statistics with definitions committed first (c0d11c8c6f). |
| 3C rate beta | `AGENTS/QUBE/collection/studies/2026-12-02_SET2C_relationships/` § SET 3C, `run_3c.py`, `Q5b_3C_rate_beta.csv` | DONE |
| 3D trading hours | `AGENTS/QUBE/collection/events/TRADING_HOURS_CHECK.md`; OBS-QUB-034; packet to WALTER | DONE. Agent-built; QUBE re-read the NYSE Arca memo's start-date sentence at the source. |

## Findings most worth Will's attention (plain words)

1. **Round-the-clock trading starts Sunday night, at least on NYSE Arca** (3D, PARTLY CONFIRMED at primary sources). NYSE Arca's own notice says it trades 23 hours a day, 5 days a week from Sun 12/06 at 9 PM ET. Nasdaq "expects" the same date, subject to clearing and data-feed readiness. QQQ can trade overnight on Arca. The official 4 PM close does not change, but vendor daily bars may start folding overnight trading into the open, high, low and volume from Mon 12/07. **What it changes:** QUBE checks its daily bar before trusting it from 12/07. A gap that opens overnight may already be priced before 9:30.
2. **Jobs-report days are the ones that move QQQ** (3B). Since 2015, QQQ's typical move on payroll Fridays is 1.05%, against 0.66% on days with no scheduled event (142 days; far beyond chance). Microsoft and Amazon earnings days probably do too. CPI days, Fed decision days and Nvidia's own earnings days do not move QQQ more than a normal day in the typical case, although the largest single moves sit on them. **What it changes:** Fri 12/04 payrolls is the likeliest large-move day in the 12/03–12/10 event run.
3. **The past corrections most like this one all recovered, but the sample is small and one-sided** (3A). By a rule fixed in advance, the nearest matches are Jul–Aug 2024, Feb–Apr 2025 and Jun–Jul 2026; all three made new highs, +8% to +19% three months after their rebound points. All 12 comparable episodes come from 2018 to 2026, one bull market, and this correction is the most chip-led of them. **What it changes:** nothing in QUB-01 (65% for a close at or above $650 on 1/15); it is consistent with it, not evidence for it.
4. **QQQ's "moves with rates" link is mostly a risk-off link** (3C). Since 2010, the positive tie came from days when yields fell along with stocks; rising yields barely moved QQQ on average. In the regime that just ended (March to early November 2026), a 10 bp rise in the 10-year came with QQQ about −1.6%. The new positive regime is 18 days old. **What it changes:** watch rate-up days, not rate-down days, for the discount-rate risk to return.

## Blocked, and by whom

- **BLS** refused automated access (403): payroll and CPI dates come from the St. Louis Fed's ALFRED (OFFICIAL-SECONDARY). Several company IR sites (Micron, NVIDIA, Apple, Amazon) gave bot challenges. Micron's 12/17 date was read on a copy of its own release (UNCONFIRMED). The next MSFT, AAPL, AMZN and NVDA dates are vendor estimates (UNCONFIRMED).
- **Nasdaq's rule-filings index** (listingcenter.nasdaq.com) refused (403), so the 23x5 readiness filing could not be checked there. Nasdaq's 23/5 page timed out.
- **OCC:** on hold (WQ-820); nothing requested.

## For Will (none blocks)

1. WQ-820 (OCC) stands as registered.
2. **Proposal, next session:** a 252-session-high episode ledger beside 3A, so 2008, 2011 and 2015–16 become rows (3A's inherited gap). A study on QUBE's own collection: no new authority needed, offered here so Will sees it.

## COMPLETION — QUBE — 2026-12-02 (SET 3)
STATUS: ✅ DONE
CHANGED: AGENTS/QUBE/ (collection/episodes/, collection/events/, collection/studies/2026-12-02_SET2C_relationships/ (3C), collection/options/README.md (OCC hold), workbook/OBSERVATIONS.tsv, STATUS.md, outbox/); packet to WALTER
RESULT: SET 3A–3D delivered and committed; STATUS current; QUBE stopped per PROME.
GAPS: narrative causes in 3A UNKNOWN (none sourced); 3A 2001–2015 gap; event dates partly OFFICIAL-SECONDARY or UNCONFIRMED; Nasdaq 23x5 start not final; agent-built rows not re-verified beyond the spot checks named.
WILL_NEEDS: WQ-820 (OCC), as registered.
FOLLOW-UP: next session: routine at the 12/03 close, hand run 2 (Yahoo only), positioning re-run, daily-bar check from 12/07; then PROME's remaining topics in Will's order.
