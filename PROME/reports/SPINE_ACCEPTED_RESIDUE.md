# Spine audit: accepted and deferred residue

**What this is:** minor findings from past spine audits that PROME has looked at and decided not to fix, or not yet, each with its reason. Spine readers read this first and do not report these items again unless one has become blocking. PROME re-reads the list at each audit's triage and removes an item when it is fixed or no longer true. First written 2026-12-20 from the 49 minors of audit 23 (`PROME/reports/2026-12-20_spine-audit-23.md`, numbers m1 to m49 there), under Will's assignment of that day (DOCKET line 1778).

**Not on this list:** anything blocking. An item here that starts to mislead an action is reported again and leaves the list.

## Accepted (will not be fixed; harmless as it stands)

| Where | Item | Why accepted |
|---|---|---|
| Headers of `PROME/BOOT.md`, `PROME/CLOSEOUT.md`, `PROME/STATUS.md`, `PROME/AUTONOMY.md`, `PROME/MACHINE_LOCAL.md` (m3, m5, m7, m24, m32) | The hand-written "Updated:" stamp is older than the last edit | The edit record is `git log -- <file>`; a hand stamp lags by its nature and no rule or action reads it. Reported at every audit since 21 |
| `HEARTBEAT.md` header (m16) | The amendment chain lists fewer amendments than the body's dated edits | Same class: the chain is a courtesy; dated edits in the body carry their own stamps |
| `PROME/CLAUDE.md` § Session Process Controls (m1) | "target under 20,000 B" while the charter is larger | The sentence says the target licenses nothing; the binding ceiling is the root read cap for charters, 50,000 B |
| `PROME/CLAUDE.md` (m2) | "(C1)" labels the Measurement bullet and is also a class in "Done without asking" | Different sections; no rule cites the Measurement bullet as C1. A charter edit is Will's, not worth one |
| `PROME/CLOSEOUT.md` step 8 (m6) | "the WQ-583 classes above" are listed in the same sentence, not above | Readable as written; the classes are named in the parenthesis |
| `PROME/ACTIVE_DECISIONS.md` (m12) | Two COMPLETED or CLOSED rows remain although the Rules say such rows leave | Each row states why it stays (a live follow-up, standing guards) |
| `PROME/AUTONOMY.md` change log (m25, m27) | An August row counts four carve-outs (root now has five); some rows lack cells or sit out of date order | A dated change log is history; its rows are not instructions |
| `PROME/SYSTEM.md` Architecture Note 2 (m23) | "File-based messaging is being replaced … let gaps ride" reads oddly beside the boot inbox drain | The note is dated and carries its own later deltas; BOOT step 6 governs the drain and nothing acts on the note |
| `PROME/CLOSEOUT_PROCEDURES.md` (m43) | Cross-references use CLOSEOUT.md's step numbers ("step 8", "step 10") inside a file with no such steps | The file is the detail home for CLOSEOUT.md's numbered steps; the numbers are that manual's stable citations |
| `PROME/CLOSEOUT_PROCEDURES.md` § Delivery verification details (m45) | Two paragraphs are indented four spaces and render as code | Raw text reads correctly; sessions read the raw file |
| `PROME/CLOSEOUT_PROCEDURES.md` vs the closeout runner (m46, the rotation half) | The runner does not restate the rotation recipes | The runner points to the manual's § Byte-flow for them |
| Both runners (m34, m37) | Some quoted commands lack the repo-root `cd` | Run from `PROME/` they fail at once with "file not found", which is loud and harmless; the runner's header states the `cd` rule |
| The boot runner (m35) and the closeout runner (m38) | "the first two reads are BOOT.md and USER.md" could be read as complete; the census is named after the freeze command | Each item points to the manual paragraph that governs; the words are correct |

## Deferred (to be fixed at a named place)

| Where | Item | Where it goes |
|---|---|---|
| `HEARTBEAT.md` (m14, m15, m17, m18) and the near-term calendar line carrying no DOCKET row numbers although `PROME/SYSTEM.md`'s mirror map says each date is row-cited (m20) | Rows 936, 942 and 945 framed as pending; rotation owed; a pointer to a resolved Kernel row | The Monday 2026-12-21 HEARTBEAT amendment, DOCKET line 1760 |
| `PROME/CLOSEOUT_PROCEDURES.md` Blind-reader bullet (m41) | A WITHHELD label of 2026-09-26 sits beside the "Stop and budget" text it withholds | The label is on Will's word and names what governs (`PROME/CLAUDE.md` § Review budget). Removing the withheld text is a rule-file edit to be read under that budget; not done on 2026-12-20 |
| `PROME/CLOSEOUT_PROCEDURES.md` STATUS bullet (m40), the rest | Sentences about "queue rows" still describe a table retired 2026-11-09, under a bold sentence that redirects them to the NOW page | One sentence was corrected 2026-12-20; a full rewrite of the bullet waits for the next rotation of that file |
| `PROME/CLOSEOUT_PROCEDURES.md` closeout-class memories (m44), the WALTER hook | "Run WALTER closeout (spawn-protocol steps 12-15)" names steps that no longer exist under that number | A quoted memory hook; correct it at the memory's next flow pass |
| `PROME/MACHINE_LOCAL.md` venv row (m31) | Quotes an older form of `env_doctor.py`'s fix line | Cosmetic; correct at the file's next edit |

## Fixed on 2026-12-20 (listed once so the next audit can confirm, then removed)

m4 · m13 · m19 · m21 · m22 · m26 · m28 · m29 (DOCKET line 1780) · m30 · m33 · m36 · m39 · m40 (one sentence) · m42 · m44 (the mtime hook) · m46 (the receipt half: the closeout runner now names the `closeout_v1` block; the writer does NOT refuse a row without one, as an independent reader showed) · m47 · m48 · m49 · the push-exception list in `PROME/GIT_COORDINATION.md` (now a pointer to root). m8 to m11 were overtaken the same day by the audit stamp and the NOW-page reconcile.
