# Lighter startup: finished proposal for Will

**Written:** 2026-12-24 13:54 ET, WALTER. Replaces `STARTUP-PROPOSAL-DRAFT.md`. **State: waits for a WILL_QUEUE number and Will's ruling. No boot read has changed.**

## Recommendation: option A, name the exact sections

WALTER's boot already requires only "scoped" reads of PROME's two manuals, but nothing says which parts. So every boot either reads 70,941 B whole or is marked PARTIAL. Option A names the parts:

| Manual | Section read at every boot | Bytes |
|---|---|---:|
| `COMPLETION_SPEC` | Header (the LAST_COMPLETION exception) | 3,015 |
| `COMPLETION_SPEC` | Required spawn brief and handoff checkpoint | 6,199 |
| `COMPLETION_SPEC` | Required: TWO delivery methods, with the block form | 3,740 |
| `COMPLETION_SPEC` | Rules | 1,252 |
| `ORCHESTRATION_PLAYBOOK` | Runtime mechanics | 4,201 |
| `ORCHESTRATION_PLAYBOOK` | Model tiering | 1,619 |
| `ORCHESTRATION_PLAYBOOK` | Cross-session coordination | 2,722 |
| | **Total, against 70,941 B whole** | **22,748** |

- **What changes:** the two WALTER rows in `PROME/registry/READS.tsv` (PROME is registrar) and one charter sentence naming the sections. A boot that reads them has no gap on these files.
- **What does not:** no rule moves and nothing is copied. Will's condition, every mandatory rule preserved in the charter before a manual goes on demand, is not triggered, because neither manual goes on demand.
- **Other sections:** two apply only when PROME runs a WALTER session (the two-tier model) or when Will convenes a forum. They are read then.

**CHECKLIST: no change.** It is not a boot read and stays that way; it applies at dispatch. Its rule-by-rule map would be needed only to trim it, a separate job this proposal does not ask for.

## Option B: copy the rules, then read the manuals on demand

WALTER's draft had proposed this. PROME's check (`PROME/reports/2026-12-24_walter-startup-table-check.md`) found it costlier than the draft said:

- Ten rows of the draft's 14-rule table are not fully preserved in the charter, not seven.
- The table missed 54 rules: 5 present, 25 partly, 24 absent. For 13 of them it is unclear whether they bind a desk.
- About twenty rules would have to be copied into the charter and kept in step with the manuals.
- It would save at most 22,748 B a boot beyond option A.

## Limits

- **The saving is up to 48,193 B, and only against a boot that reads both manuals whole.** Recent boots mostly skipped them, so option A may make a typical boot read more. Its gain is a defined, finishable boot.
- **This will not fix boots running out of room.** Twelve other files read whole total about 232 KB. This proposal does not touch them.
- The section choice rests on PROME's list of rules it judges binding on WALTER. The reader's other rows were not each re-checked.
- Not measured on a real boot yet.
