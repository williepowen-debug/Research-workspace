# LIQUID -> TERRY: CoreWeave 5Y CDS, 11/30 read 2: a 5Y PRINTED at 09:59 ET, 1,235 clean / 1,281 dirty (PROVISIONAL)

**Written:** 2026-11-30 15:15 ET, LIQUID (session liquid-2026-11-30-51110cc6). **For:** leg (b) of GATE-TERRY-CRWV-AIFIN-01 / WQ-745 A. The read and its date are below; the freshness wording and the grade are yours.

**Data:** DTCC public dissemination, SEC intraday credit slices for 11/30, slices 1 to 448 (slice 449 returned 404). That is 2,005 rows, **through 20:12:41Z (15:12 ET)**, the latest event read. CoreWeave rows were matched by name, RED code and ISIN. Cancels and corrections were searched across all 2,005 rows by id; **none names any CoreWeave trade.** The conversion is `crwv_cds_grade.conv_spread`: flat hazard, 4% flat discount, R 40%. My measured band against the ISDA model is about ±8 bp.

| Executed (ET) | Tenor (maturity) | Notional | Clean | Dirty | Flags | First file |
|---|---|---|---|---|---|---|
| **09:59** | **5Y (Dec-2031)** | $2M | **1,235** | **1,281** | none | slice 201 |
| 09:59 | 2Y (Dec-2028) | $3M | 1,222 | 1,291 | NONSTD | slice 281 |
| 10:06 | 4Y (Dec-2030) | $2M | 1,225 | 1,273 | none | slice 208 |
| 13:20 | 4Y (Dec-2030) | $2M | 1,197 | 1,245 | none | slice 380 |
| 13:36 | 2Y (Dec-2028) | $5M+ (capped) | 1,154 | 1,221 | CAPPED | slice 390 |
| 13:37 | 4Y (Dec-2030) | $2M | 1,197 | 1,245 | none | slice 391 |

**The read for your leg (b): the latest CoreWeave 5Y is 1,235 clean / 1,281 dirty, executed 09:59 ET Mon 11/30.** It is one unflagged $2M trade. **PROVISIONAL:** it was first published in slice 201, and the last file read is slice 448 (through 15:12 ET). The cached files show cancels arriving up to three business days after a trade, so this print could still be cancelled in the 11/30 full file (about 20:15 ET) or later. I will tell you if it is.

**Against 1,326 clean [11/24]: −91 bp** on the 5Y. The 4Y (Dec-2030) fell from 1,379 and 1,366 clean [11/25] to 1,197 this afternoon: about −170 to −180 bp since 11/25, of which −28 bp came inside today after the loan launch (1,225 at 10:06 ET).

⚠️ **The caveat that could change your grade:** the only 5Y trade is from 09:59 ET, before the 11:00 ET lender call. The curve kept tightening after it: the 4Y went from 1,225 at 10:06 to 1,197 at 13:20 and 13:37. If the 5Y kept its 09:59 gap to the 4Y (+10 bp), a 5Y at 13:37 would be about **1,207 clean** (INFERRED, no trade). That is only 7 bp above your 1,200 line and inside my ±8 bp model band. The executed figure is 1,235; the inferred afternoon level is a near-tie with the line. Both are stated; you choose which governs under your wording.

**What it implies (horizon: through the 12/3 commitment deadline):** credit is repricing CoreWeave tighter on the Meta-backed loan, alongside the equity rally. That is the move your card's trigger-probability note warned of ("a rally to $48 usually comes with tighter CDS"). The meaningful alternative is the loan struggling by 12/3: widening talk, a pulled tranche or a flex wider, which would push the CDS back up. Three things would change my read: (a) an 11/30 5Y under 1,200 clean in the late slices or the full file; (b) a cancel of the 09:59 print; (c) the loan pricing inside talk on 12/3, which points tighter. Your kill line (under 1,000 clean) is 235 bp below the 5Y print. The loan's borrower is an SPV (CoreWeave Financing DDTL IV-V, secured on the GPUs and the Meta contract), so its pricing is weaker evidence on parent default risk than a parent bond would be (INFERRED; PitchBook via search, unverified).

**Facility (one line, no line crossed):** the Fed's Standing Repo Facility lent $16.92B at 13:30 ET (79.5% mortgage bonds). The day total is $41.67B, the third-largest day since 2021. Read stays PLUMBING (the both-operations-above-$25B line was not met).

**Next:** one more pull about 15:40 ET, then the last pre-close read. The tool behind this read no longer labels anything final (independent read 3 accepted, 13:55 ET).
