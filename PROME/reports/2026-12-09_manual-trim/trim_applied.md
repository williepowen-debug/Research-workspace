# APPLIED — trim list, 2026-12-09

Source list: `/tmp/claude-1000/s/050940762474/scratchpad/trim_list.md`. Edits are made in the working tree only: nothing was staged or committed, and no state-changing git command was run. Every edit is an exact-string replacement whose OLD was asserted to occur exactly once before replacing (script: `/tmp/claude-1000/s/050940762474/scratchpad/tools/apply_trim.py`). All four files are LF before and after (0 CR bytes). Bytes removed = len(OLD) − len(NEW), in UTF-8 bytes.

## Items

| # | File | Class | Result | Bytes removed |
|---|---|---|---|---|
| 1 | BOOT_MODULES.md | HISTORY | applied | 537 |
| 2 | BOOT_MODULES.md | HISTORY | applied | 90 |
| 3 | BOOT_MODULES.md | RETIRED | applied | 101 |
| 4 | BOOT_MODULES.md | RETIRED | applied | 63 |
| 5 | BOOT_MODULES.md | RETIRED | applied (heading kept; body replaced by the stub as written in the list) | 1503 |
| 6 | BOOT_MODULES.md | RETIRED | applied | 39 |
| 7 | BOOT_MODULES.md | HISTORY | applied | 273 |
| 8 | BOOT_MODULES.md | RETIRED | applied | 90 |
| 9 | BOOT_MODULES.md | HISTORY | applied | 104 |
| 10 | BOOT_MODULES.md | HISTORY | applied | 199 |
| 11 | BOOT_MODULES.md | RETIRED | SKIPPED: coordinator ruling (next to the desk-spawn preflight sentence) | 0 |
| 12 | BOOT_MODULES.md | HISTORY | applied | 199 |
| 13 | BOOT_MODULES.md | RETIRED | applied | 43 |
| 14 | BOOT_MODULES.md | HISTORY | applied (DELETED per ruling; no archive file) | 1213 |
| 15 | BOOT_MODULES.md | HISTORY | applied (DELETED per ruling; no archive file) | 1178 |
| 16 | BOOT_MODULES.md | HISTORY+DUPLICATE | applied | 300 |
| 17 | BOOT_MODULES.md | HISTORY | applied | 222 |
| 18 | CLOSEOUT.md | HISTORY | applied | 160 |
| 19 | CLOSEOUT.md | HISTORY | applied | 233 |
| 20 | CLOSEOUT.md | RETIRED | applied | 320 |
| 21 | CLOSEOUT.md | RETIRED/DUPLICATE | applied | 46 |
| 22 | CLOSEOUT.md | RETIRED/DUPLICATE | SKIPPED: removing it would make the assertion at `test_closeout_simplification_WQ240.py:267` (`"THE HELM is RETIRED (WQ-461)"` in CLOSEOUT.md) fail. That test already fails earlier, at line 266, so line 267 is never reached today; it is skipped to be safe because the assertion would pass if reached. | 0 |
| 23 | CLOSEOUT.md | HISTORY | applied | 113 |
| 24 | CLOSEOUT.md | HISTORY | applied | 40 |
| 25 | CLOSEOUT.md | HISTORY | applied | 39 |
| 26 | CLOSEOUT.md | DUPLICATE | applied | 43 |
| 27 | CLOSEOUT.md | DUPLICATE | applied | 190 |
| 28 | CLOSEOUT.md | DUPLICATE | applied | 37 |
| 29 | CLOSEOUT.md | RETIRED/DUPLICATE | applied | 28 |
| 30 | CLOSEOUT.md | RETIRED | applied | 41 |
| 31 | CLOSEOUT_PROCEDURES.md | HISTORY | applied | 390 |
| 32 | CLOSEOUT_PROCEDURES.md | DUPLICATE | applied | 728 |
| 33 | CLOSEOUT_PROCEDURES.md | RETIRED | applied | 135 |
| 34 | CLOSEOUT_PROCEDURES.md | RETIRED | applied (the bullet's own line break removed with it, so no empty list line is left) | 199 |
| 35 | CLOSEOUT_PROCEDURES.md | DUPLICATE | applied (the bullet's own line break removed with it, so no empty list line is left) | 25 |
| 36 | CLOSEOUT_PROCEDURES.md | HISTORY | applied | 132 |
| 37 | CLOSEOUT_PROCEDURES.md | HISTORY | applied | 98 |
| 38 | CLOSEOUT_PROCEDURES.md | DUPLICATE | applied | 37 |
| 39 | CLOSEOUT_PROCEDURES.md | DUPLICATE | applied | 142 |
| 40 | CLOSEOUT_PROCEDURES.md | RETIRED | applied | 72 |
| B1 | BOOT.md | POINTER (ruling on 15) | applied: BOOT.md line 53, pointer text only, as ruled | 5 |

Totals: 38 list items applied + 1 BOOT.md pointer edit; 2 skipped (11, 22). No OLD failed to match.

## Tests

How they were run: `python3 -m unittest -v PROME.tools.tests.<module>` from the repo root (pytest is not installed). Neither test file wrote to the repo: `git status --short` was unchanged across the baseline run.

| Test file | Before | After |
|---|---|---|
| `PROME/tools/tests/test_closeout_simplification_WQ240.py` | 23 run · 22 pass · 1 fail | 23 run · 22 pass · 1 fail |
| `PROME/tools/tests/test_orch_log_wiring_L733.py` | 3 run · 3 pass | 3 run · 3 pass |

The one failure is the same before and after: `PreservedInvariants.test_publication_respects_deck_pause_and_helm_retirement`, which fails at line 266 on the pre-WQ-693 sentence "Decision Deck Owed and Reference are PAUSED BY WILL (WQ-460)". It was not repaired.

## Diff stat

`git -C /home/willi/Research-workspace diff --stat -- PROME/BOOT_MODULES.md PROME/CLOSEOUT.md PROME/CLOSEOUT_PROCEDURES.md PROME/BOOT.md`

```
 PROME/BOOT.md                |  2 +-
 PROME/BOOT_MODULES.md        | 52 +++++++++-----------------------------------
 PROME/CLOSEOUT.md            | 22 ++++++++-----------
 PROME/CLOSEOUT_PROCEDURES.md | 14 +++++-------
 4 files changed, 25 insertions(+), 65 deletions(-)
```

## Byte sizes (`wc -c`)

| File | Before | After | Removed |
|---|---|---|---|
| `PROME/BOOT_MODULES.md` | 26,003 | 19,849 | 6,154 |
| `PROME/CLOSEOUT.md` | 23,154 | 21,864 | 1,290 |
| `PROME/CLOSEOUT_PROCEDURES.md` | 25,293 | 23,335 | 1,958 |
| `PROME/BOOT.md` | 23,131 | 23,126 | 5 |
| **Total** | **97,581** | **88,174** | **9,407** |

CLOSEOUT.md comes out 193 B larger than the list's estimate because item 22 was skipped. BOOT_MODULES.md is larger than the minimal-stub estimate because item 11 was skipped and item 5 uses the stub as written.

## Pointer checks (all resolve)

- Every BOOT_MODULES heading that BOOT.md, the runners or CLOSEOUT cite resolves to exactly one heading with `boot_read.py --section`: Deck unit taps (Change A) · Repeat boot · Runtime disclosure · Resume after a restart (WQ-526, 2026-10-26) · Gate log-read contract · Gate verdict rules · BOARD diff-scan · Desk decision-surface alerts · Stale-agents source · Conditional modules · Trigger-keyed fleet memories. `--section "Non-Negotiables"` on BOOT_MODULES.md now matches 0 headings, as intended: only BOOT.md's live block remains.
- All 11 CLOSEOUT_PROCEDURES sections that CLOSEOUT.md points to resolve. Closeout-class fleet memories is present.
- `BOOT.md:53` "unit-tap handling in `PROME/BOOT_MODULES.md` is retired with it" → the heading `## Deck unit taps (Change A)` is present. `BOOT.md:53` now reads "verbatim: `git log -p -- PROME/BOOT_MODULES.md`".
- `PROME/.claude/skills/coldread/SKILL.md:16` "class definitions → `PROME/CLOSEOUT_PROCEDURES.md` § Byte-flow" → "Basis/pointer-class:" and "Runner: `/coldread` step 4." are present.
- New pointers resolve: CP "Log reads → `PROME/BOOT_MODULES.md` § Gate log-read contract" → heading present. CP "Stop and budget → `PROME/CLAUDE.md` § Session Process Controls → Review budget" → "**Review budget (L511):**" is present in PROME/CLAUDE.md.
- Every STILL STANDS AT phrase is present once, at its file: the HANDOFF table row, CLAUDE.md "`PROME/HANDOFF.md` is a retired stub", "No operator card, no history paragraphs, no stored book line.", "Corrections never reactivate retired Helm or retired Deck outputs.", the Publication rule "Helm: RETIRED (WQ-461); Deck Owed and Reference: RETIRED (WQ-693)", "resuming dashboard work requires an explicit new instruction", root rule 11 "trash > rm", BOOT.md "Unseen taps remain UNKNOWN; never infer an empty store.", "A return of the hosted page is a rebuild on Will's word", "Fire-time: no boot scan since 2026-10-31 (WQ-578 G3)", "there is no fleet-wide freshness line since WQ-578", "`PROME/FLEET_SCAN.md` is historical, never boot-read.", "This supersedes WQ-446 and WQ-382(a) Deck duties, including at a spine audit.", and "Full procedure → … § Audit contract details."
- Test-pinned strings are still present: "Skip rules", "carve-out", "Cross-session behavioral rules", "Publish the verified artifacts", and "THE HELM is RETIRED (WQ-461)" (kept because item 22 was skipped).
- Not updated (dated records, as listed): `PROME/registry/READS.tsv:111` notes still name "Deck unit taps (dormant…)", "Rotated Non-Negotiables" and "Rotated banners".

## Working-tree note

`git status --short` was empty when this task started. It now also shows ` M AGENTS/CATO/CONTINUITY.md` and ` M AGENTS/CATO/runs/2026-12-09_2019_prome-process-plan-review.md`. These were changed by another session (CATO) while I worked; I did not touch them. The only files I modified are the four above.
