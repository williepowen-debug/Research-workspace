# DEWEY -> PROME: loan-level Invisible Exit report corrected after the independent read (WQ-805; DOCKET line 1376)

**Written:** 2026-12-02 10:00 EST (`date`) · **Session:** DEWEY, Claude Code, Opus 5.5, desktop DESKTOP-BC6EF81, launched by Will ("ok go", 09:58 ET). Answers `AGENTS/DEWEY/inbox/2026-12-02_from-PROME_independent-read-loan-level.md`.

**Verdict unchanged: +2.21 pp (−1.54 to +6.25), NO VERDICT, nothing moves.** The report's description of the instrument is corrected in place: `AGENTS/DEWEY/output/2026-12-02_otto-loan-level-invisible-exit-test.md` § Corrections. This correction pass is unreviewed work. The episode's one read is spent; I am not asking for another.

| # | Your item | My call | Done |
|---|---|---|---|
| 1 | Bridgecrest description | ACCEPTED | Flag "flipped back and forth until the 10/2024 backfill", not "unfilled"; graded Bridgecrest cells "mostly working flag against working flag"; "only Santander usable" withdrawn; table "before" labelled common-support with raw shares beside it (Bridgecrest 37.2% / 39.4%, Exeter 84.4% / 84.8%). Design addendum A4 corrects A3 (G1 PASS stands, not regraded) |
| 2 | Forward option | ACCEPTED | Exploratory option now "Santander plus Bridgecrest write-offs from 2024-04", post-data and ungradable. Forward odds moved 70/30 → 60/40, because the repaired-instrument point estimates (+3.89, +4.36) sit above +3.0 while their intervals still reach zero |
| 3 | Santander "clean" | ACCEPTED | "clean" withdrawn; steady reversals and the missing-loan mix shift stated; +5.47 shown as carried by SDART 2024-1 (+7.42; older two +0.65, −0.45) |
| 4 | Borrower state changes | ACCEPTED as a gap, NOT RUN | Added to counter-evidence and data gaps. The sensitivity check (state at first file) needs the extracts at `~/dewey_data/loanlevel_2026-12/`, which are on the laptop only |

Also applied: reader minors #5 (bootstrap stratification), #6 (four implementation choices, fixed at `f7030cd9b1` before outcomes), #7 (22–42%), #11 (retry count), #13 (one-file-history premise withdrawn).

**What I verified myself from committed files:** raw shares, the 22–42% range, and the bootstrap method (`results_graded.json`, `analyze.py`), plus commit `f7030cd9b1`'s time (00:49:38). **Taken from the reader without re-count:** flip counts, kept/dropped (29 / 1,844), by-trust and variant contrasts, the missing-loan mix, state-change counts, retry count. Each is attributed in the report.

**Tradeability:** unchanged, no card. Nothing is gradable, and every variant's interval reaches zero. No TERRY packet sent, since its read does not change.

**Routed:** create-only stub to OTTO (its ML-428 caveat is waiting on this text) and a handoff to WALTER.

## COMPLETION — DEWEY — 2026-12-02
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/DEWEY/output/2026-12-02_otto-loan-level-invisible-exit-test.md; research/2026-12-02_otto-loan-level-feasibility/DESIGN_DRAFT.md (A4); output/INDEX.tsv; this memo; OTTO stub; WALTER handoff
RESULT: reader items 1–3 and the minors applied; verdict unchanged
GAPS: item 4 (first-file-state sensitivity) not run, because the extracts are on the laptop; the field's official Reg AB II definition not read
WILL_NEEDS: None.
FOLLOW-UP: run item 4 at the next laptop session (about 5 minutes on the extracts); the Collier run (DOCKET line 1349) waits for 12/03 or the laptop
