# Two carried WALTER proposals for Will, 2026-11-29 evening (walter-5b)

**RULED: both APPROVED by Will in the WALTER session, 2026-11-29 19:55 ET ("approve both"). Implemented the same evening:**
- **P-1:** in `tools/staleness_sweep.py`. Before/after run: 457 to 454 candidates; exactly the 11 Treasury auction cards lost P2 and no other card changed.
- **P-2:** CHECKLIST v0.58 Phase 1.5 field 2, with THRESHOLD_SCAN v0.58 version lockstep, STATE.md §1 row, and boot_basis_hashes re-attested.

Both have been carried as "owed" in LAST_COMPLETION and the staleness sweep records. Each is a small change to a WALTER-owned instrument; neither changes routing, thresholds or another desk's files.

## P-1. Staleness sweep: stop flagging Treasury-auction "reopenings" as Iran war-state candidates

**Problem.** `tools/staleness_sweep.py` pattern P2 matches the word "reopening" to catch Iran/Hormuz cards whose "reopening" framing may have gone stale. It also matches Treasury auction reopenings. Carried since the 9/03 sweep: 13 of 49 new candidates on 11/14 and 2 of 5 on 11/29 were Treasury false positives.

**Change.** Drop a "reopening" match only when the 80 characters around it contain Treasury-auction vocabulary (auction, refunding, TIPS, indirect, tail, bid-to-cover, CUSIP, N-year, 10Y, 30Y). A card with any other "reopening" occurrence stays a candidate.

**Test (run 2026-11-30, against all 2,436 cards, untagged only).** 72 cards match today and 11 would drop. All 11 are Treasury auction or refunding cards (20260521-010, -016; 20260709-008; 20260817-005; 20260818-003; 20260819-015; 20261008-030, -036; 20261010-004; 20261110-006; 20261123-010). No Iran or Hormuz card dropped. A first, broader draft that required a Hormuz or shipping word nearby was rejected: it dropped 44, including Iran cards such as 20261104-079 and 20261105-007. That would have been the loosen-a-check failure.

**Risk.** A future Iran card that also discusses a Treasury auction within 80 characters of "reopening" would be missed. The INDEX preamble blanket-discount rule still covers it.

## P-2. Verify helpers must say whether they read the page (CHECKLIST Phase 1.5, from MEMORY finding 73)

**Problem.** On 11/27, about ten first-pass helper verdicts on Will's bookmarks were wrong in both directions because the helpers read search snippets, not pages. The second-pass helpers were told to read pages, and their verdicts reversed the wrong ones (correction 20261127-010).

**Change.** Add one clause to Phase 1.5 field 2 (EVIDENCE LOCATOR):
- Each locator is marked P (page read, with its URL) or S (search summary only).
- An S-only result cannot be CONFIRMED or FALSE. It is INDETERMINATE (b) or (a) at most.
- An S-only "not found" is no evidence either way.

This follows the existing field 2 rule, "a citation is not an observation", and adds no new field. The 11/29 Iran sweep helpers already ran under this brief.

**Version.** CHECKLIST v0.57 to v0.58 (semantic clarification of a required field, so Will's approval is needed under WALTER Rule 8).
