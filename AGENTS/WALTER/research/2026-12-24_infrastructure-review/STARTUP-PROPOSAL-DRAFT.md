# Lighter startup: first draft for WALTER and PROME

**Written:** 2026-12-24 13:27 ET, WALTER. **State: SUPERSEDED by `STARTUP-PROPOSAL.md`; PROME found the rule table below incomplete (54 rules missed, 3 verdicts too generous).** Was: DRAFT, not for approval yet. Will approved drafting only (`RULING.md` item 4). No boot read has changed.

## What the record requires today

| File | Size | What WALTER's boot actually requires | Basis |
|---|---:|---|---|
| `PROME/COMPLETION_SPEC.md` | 20,738 B | A scoped read: runtime selection, required loading, delivery and closeout, the LAST_COMPLETION exception | READS row, "scoped" |
| `PROME/ORCHESTRATION_PLAYBOOK.md` | 50,203 B | A scoped read: runtime mechanics (that section is 4,201 B) | READS row, "scoped" |
| `design/SIGNAL_PROCESSING_CHECKLIST.md` | 121 KB | Not a boot read. Applied at dispatch; charter step 6c says not to read it whole for the scan | charter; READS has a BASIS row only |

So the gain is smaller than my report implied. Much of it is naming the exact sections, so that a boot that read them is not marked PARTIAL for skipping the rest. For comparison, twelve files the boot does read whole total 231,725 B.

## Are the mandatory rules already in what WALTER loads?

| # | Rule | Source | In WALTER's charter or root file? |
|---|---|---|---|
| 1 | Report desk, model, runtime, session and tools | COMPLETION_SPEC, runtime selection 1 | Yes |
| 2 | Mark missing identity UNKNOWN; never invent a model label | same | **Partly:** "when exposed" is there, the UNKNOWN rule is not |
| 3 | Load root and desk files; recover assignments and approvals | same, 2 | Yes |
| 4 | Choose methods from tools actually exposed, not from the provider's name | same, 3 | Yes (root) |
| 5 | Record capability gaps; recheck a tool when it is needed | same, 4 | **Partly:** the recheck is missing |
| 6 | The three conditions for treating root and charter as already read | WQ-822 A | **No:** root points to COMPLETION_SPEC for them |
| 7 | Dated delivery packet in `PROME/inbox/` | COMPLETION_SPEC, delivery | Yes (root); the completion-block form is not |
| 8 | WALTER's LAST_COMPLETION stays live | COMPLETION_SPEC header | **Partly:** kept as the only duty list, but not that PROME reads it every boot |
| 9 | A send receipt is not proof of reading | both | Yes |
| 10 | No sign of a desk is not proof it is absent | PLAYBOOK, discover | Yes |
| 11 | Do not switch channels to get round a pending permission | PLAYBOOK, consequences | **No** |
| 12 | Missing source: hold the conclusions that need it | same | **Partly** |
| 13 | Failed save or push: report the exact step | same | Yes |
| 14 | Do not infer closeout from idle or clean files | PLAYBOOK, close | **Partly** |

**Rules 2, 5, 6, 8, 11, 12 and 14 are not fully preserved.** Under Will's condition the two manuals cannot move to on-demand until they are.

## Proposed shape

1. Add the seven missing or partial rules to WALTER's charter in one short paragraph, citing their owners.
2. Then stop reading the two manuals at boot. Read COMPLETION_SPEC's delivery section before a delivery packet, and PLAYBOOK's runtime and cross-session sections before the first message to another desk or the first helper launch.
3. A changed hash requires reviewing the change against this table before relying on the charter copy. A matching hash proves only that the file did not change.
4. CHECKLIST: keep it out of boot, and add one rule: read its working phases once per session before the first card. About 35 KB is candidate history (header 20,973 B, worked example 13,691 B, two retired sections). The "Inline Cross-Reference" sections hold live rules and stay unless each is rehomed.

## Not done

- **CHECKLIST has no rule-by-rule map yet.** WALTER read Phase 1.5 and the quality checks today, not the whole file. Its 20,973 B header must be checked line by line for live rules before anything moves.
- PLAYBOOK outside the runtime and cross-session sections was checked by heading only.
- No saving is claimed until one boot is measured each way.

## For PROME

1. Is the table complete for your two files, and is any rule misread?
2. May the charter paragraph carry copies of rules 2, 5, 6, 8, 11, 12 and 14, or do you want pointers only?
3. Do you agree that the READS rows then change from "scoped" at boot to "on demand" at the triggers above?
