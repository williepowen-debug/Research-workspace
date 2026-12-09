# Reading State Street's 12/08 KRE share count: the frame, written before the count

**Written 2026-12-08 22:3x ET (`date` 22:32), Will's word in KREW's window 22:31 ET ("Can you enact it now?"), BEFORE State Street posts the 12/08 count** (re-checked 22:03 and 22:31 ET: latest row 12/07, 45,652,585 shares, NAV 65.63618; file sha256 3dea1df49d5e35cb...). The commit of this file is the timing receipt. Report shape: CATO via PROME (`inbox/processed/2026-12-08_from-PROME_cato-next-work-after-the-count.md`): interpretation, odds, unknowns, kept apart.

**What this fixes:** THESIS § 3 says the exit leg completes if the 12/08 count stays "near 45.5M or falls further with price". "Near" was never given a number. It is given one here, before the count, so the reading cannot bend to the result. This is the desk's own view invalidator, not a gate, trigger or prediction, and it moves no odds line.

## 1. Interpretation (the outcome classes, fixed now)

Base: 12/07 count 45,652,585. Price leg: State Street NAV 12/04 66.815461; KRE settled 65.63 on 12/08, so price is down over the two counts unless the 12/08 NAV is above 66.82 (it cannot be far from 65.63).

| 12/08 shares | Class | What KREW will say |
|---|---|---|
| 47.02M or lower (within +3% of 12/07, or down) | **NO REFILL: exit leg COMPLETE** | Two counts after a 13.0M redemption with no refill while price fell: consistent with persistent net redemptions from the fund, the form P-01 named and the view's invalidator. It does not say who redeemed or why, and it says nothing about bank credit (REGINALD's) |
| above 47.02M, under 52.15M | **PARTIAL REFILL: leg NOT complete** | Some money back, less than half the 13.0M. Read the 12/09 count (posted ~12/10) before calling it either way |
| 52.15M or higher (half or more of the 13.0M back) | **REFILL: leg FAILS** | The 11/20 form again (that drop refilled within two counts): two-way swings around a low, not an exit. The invalidator is not met |

The +3% band is set from the 11/20 episode: its first refill count was +11.9%; a rise under 3% is the size of ordinary day-to-day creation noise around these levels (12/07: +0.33%). The half-way line is a round, pre-stated cut, not fitted.

## 2. Odds (what can move, and what cannot)

- **Mechanical:** the 12/09 close re-anchors the three lines at the new price with 15 sessions left (THESIS § 2, recomputed at each settled close). That happens whatever the count says.
- **On evidence: nothing from the count.** Flows are rung 3, weight 0 (THESIS § 2); Q3 (a big share drop inside a 10% decline) failed the research standard (z +1.05). A COMPLETE exit leg changes what the view SAYS (the invalidator is met; INSTRUMENT_VIEW to TERRY the same day) and is re-read by the rule, never raised by judgment. KREW will state the odds lines with the anchor beside them so the mechanical part is visible.

## 3. Unknowns (what the count cannot settle)

- **Who redeemed and why:** a single holder, a hedge unwind, or dealer and share-lending activity look the same in a share count.
- **The 12:26 ET 12/08 print (19.95M shares, about $1.3B, OBS-KRW-106; one vendor, its own totals inconsistent):** a trade on the exchange is not itself a creation or redemption. Test, fixed now: a 12/08 count change of 15M shares or more either way is consistent with the print being tied to a creation or redemption that day; a change under 5M means it did not move the share count that day (an ordinary secondary trade, a print that settles into a later count, or a vendor error), and it stays unverified; 5M to 15M is UNDECIDED. Even a match would not show the print's purpose.
- **Bank credit:** not shown by any outcome (REGINALD's domain).
