# Delivery receipt: WQ-849 item G, WALTER charter rewrite installed (2026-12-21)

**Authority:** WQ-849 G, approved by Will 2026-12-05 12:39 ET; his go to finish it on 2026-12-21 13:36 ET (prompt clock), verbatim in `RULING.md`. No new approval was created or used.

**Install:** `AGENTS/WALTER/CLAUDE.md` replaced by `CHARTER-v4.md` in this folder (byte-identical at install; `cmp` clean). Base: the charter at 332ab15cc7, sha256 58ebc690b9e3546d…, 28,522 B. Installed: sha256 d384b269221543853e68d4a866e16e727b00dc6c0e7d5acf146db280704319ac, 33,024 B (desk-charter ceiling 50,000 B, root CLAUDE.md § Data Hygiene). The install commit is the commit that carries this file.

## What changed

| # | Change | Kind |
|---|---|---|
| 1 | Shorthand written out as plain sentences across the whole file; section headings, step IDs, boot order, commands, paths, dates, quotes, IDs, versions and `[→ BP §x]` pointers unchanged | wording |
| 2 | Retired steps 5, 7b, 7c, 7e(f) and 10 moved from inline tombstones to one "Retired steps" table; all five numbers stay reserved; "never revive by deleting" kept on 7c and 7e(f) only, as before | organization |
| 3 | Step 10.5 gains one sentence that repeats WQ-684 A's own words: a title-skim batch's titles not carded or folded are declared NO-ACTION in aggregate, as step 7e(h) says | wording (pointer only) |
| 4 | NOT installed: the 12/05 draft's sentence that a title-skim batch is declared as its carded and folded items plus ONE aggregate NO-ACTION item. The reader found it goes beyond the ruling (D1); since 12/14 WALTER has declared one row per title. The form (one aggregate row or one row per title) is an open choice for Will; current practice continues until he chooses | held for Will |

Later rulings carried unchanged in meaning: step 7k (WQ-907 Gmail trial, the 12/20 label, archive and trash permissions, UKMTO read whole and kept, never trashed, the never-send, never-permanently-delete, never-mark-read and never-touch-other-mail limits); boot verdict (WQ-849 C); resumption refresh; step 7j (WQ-809 D); BOARD_CONSUMPTION_SPEC v0.38.

## The startup-exception deviation (kept, behaviour unchanged)

The approved item C wording (12/05) let step 8 (registry refresh) be skipped at boot without making the boot PARTIAL. That half was not built, because its premise (that the charter defers step 8 to closeout) was false (12/05 worksheet, `research/2026-12-05_walter-process-proposal/CUTOVER.md`, conservation-read row 4). In force since 12/10 and unchanged by this rewrite: the only exception to PARTIAL is step 7h when its token needs Will's browser; a boot that skips step 8 is PARTIAL, labelled DEFERRED BY CHOICE. The independent reader checked this explicitly (PASS).

## What the independent reader checked

One Opus reader with no part in the draft (`CONSERVATION-READ-v4.md`):
- **What it read:** the live charter, sentence by sentence and clause by clause, against the draft, then the draft back against the live charter for additions.
- **What it looked at:** how strong each rule is and how much it covers, what each negation and each phrase applies to, capitalised emphasis words, dates, IDs, quotes, paths, commands, versions and pointers.
- **The WQ-684 encoding:** checked against the ruling record.
- **The operator's constraints:** checked one by one: the later rulings and 7k; the boot verdict; the safety-net rows, boot order and boot reads; the reserved numbers.

| Read | Result |
|---|---|
| Full read of v4 | 13 defects. D1: the batch-form sentence exceeded the ruling. D2 and D3 changed meaning: the 9b owner-versus-ACTION wording, and the 7j routing scope. D4 to D13 were minor. All constraints PASSED except change 3 (D1) |
| Follow-up read of the fix diff only | all 13 fixed. One leftover (R1: a circular pointer between 7e(h) and 10.5) was removed by restoring the old 7e(h) text exactly |

## Checks after install

| Check | Result |
|---|---|
| `walter_doctor.py --spec-changed`, charter checks | restated sets match canon (pull-complete CARL, PROME, RED, TERRY; 13 clusters); CANONICAL version claims match (3); boot-protocol xref 20 pointers to 20 sections |
| `version_drift_check.py` | STATE.md §1 matches every spec header |
| `scripts/read_cap_check.py --agent WALTER` | rc 0, charter_bytes 33,024 |
| `boot_basis_check.py` | BOOT BASIS MATCH, 26 declared paths (charter hash re-recorded in registry/boot_basis_hashes.json) |
| `PROME/tools/reads_check.py --agent WALTER` | **rc 1**: grades the charter's READ row (whole, WALTER:runtime) against the 32,550 B boot-read budget, 101%. See limitations |

## Remaining limitations

1. **PROME's reads check does not apply the root's 50,000 B desk-charter ceiling** (root CLAUDE.md § Data Hygiene; `scripts/read_cap_check.py` has `CHARTER_CEILING_BYTES = 50_000` and passes). Until PROME aligns `reads_check.py` or the READS row for this charter, the check reports a finding at every WALTER boot. Asked of PROME in the install packet. Meeting 32,550 B instead would mean compressing the rewritten text, which the root forbids. **RESOLVED after install:** PROME fixed reads_check at ca483309cc (a desk charter graded at the 50,000 B ceiling; DOCKET 1798); `reads_check.py --agent WALTER` rc 0; WALTER re-hashed the changed BASIS file (BOOT BASIS MATCH 26).
2. **The batch-declaration form** (change 4) is Will's open choice.
3. **No boot has yet run on the new text.** The reader compared meaning; execution is proved at the next WALTER boot.
4. **The doctor's 8 MED findings** are REGISTRY rows older than their desks' latest commits (step 8 and 13 refresh, deferred today); they predate the install and are unrelated to it.
5. **One reader, two passes.** Per the bounded-review rule, there was no third full read.
