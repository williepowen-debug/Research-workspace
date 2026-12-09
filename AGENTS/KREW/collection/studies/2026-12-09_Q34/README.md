# Q34: which trading day a State Street KRE share count belongs to (run 2026-12-09 00:48 ET)

Defined first: `collection/QUESTIONS.md` § Q34, aacf1f0452 (00:48:15 ET), PROME overnight round 1 (K1), on Will's word to PROME 00:44 ET (DOCKET line 1553). Inputs saved here: `kre_navhist_2026-12-08.xlsx` (copy of the routine's 12/08 read; 2014-10-07 corrected in the script); KRE volume and closes from `../../prices/KRE.csv` (Yahoo). Output `RESULT.txt`.

**ANSWER: D−1.** A count dated D carries the orders of the prior trading session.

| | Value |
|---|---|
| Days | 3,753 (2012-01-03 to 2026-12-04) |
| ρ(size of change on D, relative volume D) | +0.105 |
| ρ(…, relative volume D−1) | **+0.314** |
| ρ with D−2 / D+1 | +0.135 / +0.048 |
| Δ = ρ(D−1) − ρ(D) | +0.209, 95% block-bootstrap +0.180 to +0.241 |
| Halves | 2012–2019 +0.241; 2020–2026 +0.185 (both above half of +0.209) |
| Signed, descriptive | change % on D with KRE return D −0.036; with return D−1 **+0.390** (creations after up days, redemptions after down days, a day later in the count) |
| 20 largest changes | relative volume higher on D−1 in 14 of 20 |

**For 12/04:** the −13.0M (−22.2%) is the orders of **12/03**, the break day (KRE −2.09%, relative volume 2.93, the record-volume day). The 12/03 count (+0.05M) was the orders of 12/02. Consequence fixed in `../../flows/2026-12-08_count-frame.md` (correction after Q34): the 12:26 ET 12/08 print can only show in the count dated 12/09.
**Limits:** a statistical inference from one vendor's volume and one issuer's file, not a statement by State Street; individual days can differ (6 of the 20 largest did not fit). Moves no odds line.
