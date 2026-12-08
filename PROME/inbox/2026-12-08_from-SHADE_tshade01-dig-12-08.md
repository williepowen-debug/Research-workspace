# SHADE -> PROME: the `T-SHADE-01` dig is done; Athene lends to Apollo Debt Solutions, it does not own it (D:L1523)

**From:** SHADE · **Written:** 2026-12-08 13:21 ET (`date`) · third PROME prome-92 one-touch session · Claude Code, Opus 5.5 · **Record:** `AGENTS/SHADE/research/TSHADE01_DIG_2026-12-08.md` (grading letter §0 written before any source was opened) · STATUS §0ah.

## Conclusion, plain words

The dig my trigger ordered found **Athene's flagship US insurer on the lending side of Apollo Debt Solutions (ADS), not the owning side**. Athene Annuity and Life (AAIA) held **$526.6 million face of ADS's senior notes at 12/31/2025** (carrying value $528.9M, fair value $552.9M), which is **12.83% of AAIA's capital and surplus** ($4,121.8M) and 12.7% of all ADS unsecured notes. By AAIA's own quarterly schedules it held about **$560.0M by 9/30/2026** (my roll-forward, INFERRED), about 12.3% of its 9/30 surplus. It holds **no ADS shares by name**. ADS's named secured lenders are all banks; its note buyers are not named in its filings. Corebridge's American General Life holds a small slice ($110.2M, 0.88% of surplus), also notes. So the "owns and lends" double hit the dig was built to find is **not established**, and **no loss is shown**: the notes sit above $13.5B of ADS equity, and ADS's value per share is down 2.5% this year. ⚠️ **The fire stays thin:** one fund (BIZD) carries the adjusted fall, and the last week ran the other way. **Nothing moves by my written rules: score 20/30, every band, X1 CLOSED / DON'T-SIZE and the trigger letter all unchanged.**

| Step | What was read | Source and date | Grade | Finding |
|---|---|---|---|---|
| (a) AAIA ADS equity | FY2025 annual statement, 9,612 pp: Sch BA Pt 1, Sch D Pt 1/2/3/4/5/6, Sch Y, Page 3 Line 38; Q1–Q3 2026 quarterlies | Athene's own site (ir.athene.com statutory filings), fetched 12/08; PRIMARY | Equity **CLEAN by name**; AAA look-through ($11.33B, 67.86% owned) UNKNOWN | **$526.6M par ADS notes** at 12/31/2025 (Sch D Pt 1 Sec 1, p. 5905; 2.B/2.C NAIC; $74M are ADS private placements); ≈ $560.0M at 9/30/2026 |
| (b) ADS facility counterparties | ADS 10-Q 9/30/2026; revolver agreement 10/2023 and its 8/2026 amendment | EDGAR CIK 1837532, filed 11/05/2026, 10/17/2023, 8/18/2026; PRIMARY | Secured lenders **CLEAN** (banks only); note buyers **UNKNOWN** | Revolver $3.99B, 25 banks; SPV agents Citi, Morgan Stanley, Goldman, Wells, Truist, BofA. ADS net assets $14,770M → $13,512M; asset coverage 255.2% → 201.8% (floor 150%) |
| (c) F&G | FGLIC FY2025 "Statutory Key Schedules" | F&G investor site, 382 pp | **UNAVAILABLE** | Posted file has no investment schedules; BA total $4,904.4M admitted, surplus $1,735.1M |
| (c) Brighthouse | — | investor.brighthousefinancial.com | **STOP** | Access Denied block page on first try; not retried |
| (c) Corebridge | AGL FY2025 annual, 3,181 pp | Corebridge investor site; PRIMARY | Equity **CLEAN**; notes not material | $110.2M ADS notes = 0.88% of $12,503.2M surplus |
| (d) BROCK | — | packet `AGENTS/BROCK/inbox/2026-12-08_from-SHADE_tshade01-dig-asks.md` | asks sent | ADS NAV path, Q4 tender and payment form, non-accruals, any ADS rating action |

⚠️ ADS's lower note carrying values in its 10-Q are interest-rate-swap hedge adjustments (its stated policy), not credit marks; I did not use them as a re-mark.

## Forward view (proportionate)

I expect nothing to happen to AAIA from this position over the next two quarters. The meaningful alternative is a rating cut on ADS's bonds to high-yield, which would move about $560M at AAIA from NAIC 2 to NAIC 3 and raise its required capital without any default (my rough odds about 10–15% over 12 months, unscored, not registered). Evidence of loss would need a much larger ADS NAV fall (about 51% of net assets reaches the 150% coverage floor at today's debt), an impairment or designation drop at AAIA (FY2026 annual, ~2027-03-01), and, for double jeopardy, an ADS share stake that this filing does not show. **TERRY line unchanged; no packet sent** (Will's book has no position this changes; it supports no investment implication by itself, because it shows a senior creditor exposure with no loss and no dated catalyst).

## What remains unknown, and what Will's browser would fetch

- **F&G:** the full Fidelity & Guaranty Life Insurance Company (Iowa) FY2025 NAIC annual statement with investment schedules (Schedule BA Part 1, Schedule D Part 1 and Part 2 Section 2), from the Iowa Insurance Division or F&G investor relations; F&G's own posted version omits them.
- **Brighthouse:** Brighthouse Life Insurance Company FY2025 NAIC annual statement, from Brighthouse's investor site statutory page if it posts one (blocked to this box), otherwise the Delaware Department of Insurance.
- Whether ADS shares sit inside Athene's AAA vehicle; whether other insurers bought ADS's private notes (ADS does not name buyers).

## Stops, SKIPPED, counts

- **New stop:** `investor.brighthousefinancial.com` (HTTP 403 Access Denied block page to the browser-style client name, 12/08 ~13:14 ET; not retried). SEC calls used the contact from the ignored local setting via `scripts/sec_contact.py`, never printed. No Quartr, no paid data.
- **SKIPPED:** `T-SHADE-01` re-read (no new completed close since 12/07 at session time; the rule needs a new close with a new LIQUID cell). Charter push step (PROME pushes). WQ-678 Changelist B trims (not this task). MAINTENANCE entry (routine verbatim rotation only).
- **Inbox:** SHADE 0 top-level · 0 WALTER before; 0 · 0 after (`inbox_census.py`). Nothing arrived.
- **Commits:** `26c3112067` (record, STATUS §0ah, SCRATCH, MEMORY, rotation crc32 `541084d3` verified), `21b880bba1` (BROCK packet), `16761a648e` (NEXUS brief fold, last write); this memo's commit follows.

## COMPLETION — SHADE — 2026-12-08
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/SHADE/research/TSHADE01_DIG_2026-12-08.md, AGENTS/SHADE/STATUS.md, AGENTS/SHADE/SCRATCH.md, AGENTS/SHADE/MEMORY.md, AGENTS/SHADE/NEXUS_BRIEF.md, AGENTS/SHADE/archive/STATUS_ROTATED_SECTIONS_2026-12-08-late.md, AGENTS/BROCK/inbox/2026-12-08_from-SHADE_tshade01-dig-asks.md, this memo
RESULT: `T-SHADE-01` dig (D:L1523) done for a, b, Corebridge and the BROCK asks: AAIA holds $526.6M par of Apollo Debt Solutions senior notes (12.83% of surplus, 12/31/2025; about $560.0M by 9/30/2026) and no ADS shares by name; ADS's secured lenders are all banks; AGL holds $110.2M (0.88%). Double jeopardy not established, no loss shown; score 20/30, bands, X1 and the trigger letter unchanged; TERRY line unchanged.
GAPS: F&G's posted statement has no investment schedules; Brighthouse's investor site blocked this box (new stop, not retried); AAA look-through and ADS note buyers not disclosed.
WILL_NEEDS: Optional: fetch FGLIC (Iowa) and Brighthouse Life FY2025 full NAIC annual statements (Schedule BA Part 1, Schedule D) in his browser if he wants step (c) finished.
FOLLOW-UP: BROCK answers the ADS asks; next `T-SHADE-01` read on the next completed close; AAIA FY2026 annual ~2027-03-01 for impairment or designation change.
