# FALCON LESSONS — COLD ARCHIVE, rotated 2026-12-10

**What this is:** the full text of lesson FAL-08 (2026-09-07), moved here **VERBATIM** from `LESSONS.md` on 2026-12-10 14:58 EST to keep the boot-read file under 70% of the read-cap budget after a new line was added to FAL-10. Nothing was deleted, reworded or re-graded. Its claim line stays in `LESSONS.md`. Earlier rotation: `archive/LESSONS_archive_2026-09-11.md` (lessons 1–11).

---

## FAL-08 (2026-09-07) — **AN APPROVED-BUT-UNAPPLIED REPAIR IS A LIABILITY THAT COMES DUE ON THE EXACT EVENT IT WAS WRITTEN FOR**

**What happened.** On 2026-08-10 I caught a defect in my own instrument and routed it rather than applying it: `VX-FALCON-SUNK-01` **scores on hull class alone across four live belligerent axes**, so *"a Houthi USV sinking a dhow"* and *"an IRGC missile hitting an ADNOC VLCC"* score identically — **it needs an attacker-identity axis.** Will **APPROVED the repair on 2026-08-17**. I **deferred it on 8/20 with cause** (base-rate-before-registration canon, and the cause was good). **It was still unapplied on 2026-09-05, when a US strike sank an Iranian tanker — the single event class the missing axis exists to distinguish.**

**The cost, stated precisely.** The gate fired **correctly on its letter** and the fire is **analytically ambiguous**, and I could not resolve the ambiguity because the resolving instrument had been approved and not built. I had to ship an adjudication that says, in effect, *"FIRED, and here is why you should distrust it."* **A desk that had done the repair would have shipped a clean verdict.**

**Why the 8/20 deferral was still right — and what was wrong.** The deferral reasoning holds: shipping an un-base-rated threshold to hit a window reproduces the defect the canon exists to prevent. **The error was not deferring. The error was deferring into a system with no clock on the deferral.** The approval sat in a `board_log` row and a SCRATCH bullet — **neither of which any boot step reads as an obligation with a date.** Compare `WARRISK.tsv`, which fires a 7-day alarm because someone gave it a content clock and an affordance.

**⚠️ AND THIS IS THE SECOND TIME IN THREE WEEKS.** The same session had to tell WALTER that its Sirik question exposed a **real** gap: D-indicator #5 was **retired as written** on 8/10, its replacement casualty-ratchet instrument was **approved 8/17**, and it was **never built** — so a civilian mass-casualty event attributed to a US munition engaged **no registered trigger at all**. **Two approved repairs, one ruling date, twenty-one days, both surfaced by OUTSIDE desks (BRENT and WALTER, plus DAEDALUS on `EXIT_PROTOCOL`'s twice-fired rewrite trigger) rather than by any instrument of mine.**

**The generalisation, and it is the transferable half.** **A retirement leaves a HOLE with no staleness affordance.** A stale *value* announces itself — a reader sees an old date. **A retired tell announces nothing: the row is struck through, the successor does not exist, and no check anywhere asks "what is standing in for this?"** The whole class of "approved, not yet built" lives in exactly that blind spot.

**FORWARD RULE, adopted.** **Every Will-approved build I defer gets a DATED row on a surface a boot step actually reads**, with the trigger it is standing in for named. **A `board_log` disposition and a SCRATCH bullet are a RECORD, not a CLOCK.** ⇒ Corollary earned the same day, from `EXIT_PROTOCOL`: **a dated trigger inside a file that nothing greps is not a trigger** — that file's own rewrite trigger fired **twice** (8/20 and 9/1) and was surfaced by DAEDALUS, not by me. **When you write a dated condition, name the reader that will see it fire, or you have written a wish.**

*(Related: `[[finding_a_check_that_only_advises_is_overridden_the_control_is_downstream]]` · `[[finding_a_ruling_governs_the_next_write_not_the_existing_state]]` · `[[finding_dated_carry_item_has_no_expiry_check]]`. This entry is the FALCON-side instance and the first where the cost was paid on the record.)*
