# WQ-878 fourth read: blind ledger (2026-12-09)

Candidate `PROME/proposals/2026-12-09_wq878-CANDIDATE-CLAUDE.md`, compared with HEAD:`PROME/CLAUDE.md`.

| # | Item | Quote | Test | Finding | Verdict |
|---|---|---|---|---|---|
| A | Only six passages differ | lines 2, 65, 66, 67 | `diff` shows only `2c2` and `65,67c65,67`, and both files are 80 lines. The word-diff hunks fall only in the six named passages. | VERIFIED | OK |
| B1 | Class counts vs "Reads" vs ceiling | "ONE… PLAN… ONE on the RESULT" / "ONE blind read on the RESULT" / "one more ONLY when" / "Three… outer ceiling" | Two-read class: 2 + 1 = 3, the ceiling. One-read class: 1 + 1 = 2. | Agree. VERIFIED | OK |
| B2 | Failed one-read vs Early stop and Procedure exception | "the failed read plus those two are three reads… never resets the count" / "forces a disposition" / "never a fourth" | Once the ceiling is used up, a further ❌ leads to a disposition, and a manual's execution check stays PENDING · UNVERIFIED and goes to Will. | Agree, executable, fails closed. VERIFIED | OK |
| B3 | Canon drafts vs budget vs Trim batch | "its record read is the plan read, and its reads count inside this budget" / "These reads count inside the Review budget" / Trim "no plan read" / "the one exception to that record read" | The three statements agree. A one-read canon amendment gets record + result = 2 reads, which fits "canon files keep their extra read". | INFERRED (the total of 2 is derived) | OK |
| B4 | Failure figure for a canon amendment | "the failed read plus those two are three reads" | One-read canon amendment whose result read fails: record (1) + failed (2) + two-read path. Reusing the record read as the plan read gives 3. A fresh plan read would be a 4th, which the ceiling bars, so the outcome is a disposition. | The figure assumes only one earlier read, but no reading allows a 4th. INFERRED | NOTE |
| B5 | Trim batch's new last sentence vs ceiling | "two-read path (a plan read and a result read); with the failed read that is three reads" | 1 + 2 = 3. "Ordinary path" is gone. | VERIFIED | OK |
| B6 | No-rules page vs "in whatever file" vs two-correction stop and withholding | "Any other edit to a page that carries no rules needs no read" | "Other" leaves out both classes, so an edit that adds a rule takes 2 reads. The two-correction stop and withholding are unchanged from HEAD. | Agree. VERIFIED | OK |
| B8 | "both questions" | "The reader is asked both questions" | The questions are not labelled. From context they are "changes… no rule" and "touches none of those". | INFERRED | NOTE |
| B9 | Class overlaps | relocation, split, trim (one read) vs "relocating one of these… counts", "broad batch" (two reads) | Precedence is not stated. "touches none of those" and the rule that a reader who cannot confirm sends the edit to the two-read path both push toward 2 reads. His summary has the same overlap. A clearer form would be "an edit in both classes takes two reads". | Not looser. INFERRED | NOTE |
| B10 | List of rule-bearing files | "(root canon, a canon file, this charter, PROME's manuals and their runners)" | If the list is exhaustive, a routine edit to ROSTER or AGENTS.md fits neither class. If it is examples, the edit gets 1 read. HEAD gave 0. | Not looser in either reading. INFERRED | NOTE |
| C1 | Rotation of a page with no rules | "One read, in whatever file: a trim, a rotation" | 1 read (HEAD gave 2). He said "one read in any file for a… rotation". | Matches. VERIFIED | OK |
| C2 | Archival split of a ledger | split vs "registry-wide transformation" | Retired rows only: 1 read. Live gate rows or the whole ledger: 2 reads. | Matches. INFERRED | OK |
| C3 | New duty added to a manual | "adds… a rule" | 2 reads (HEAD gave 0). | Matches; approved tightening. VERIFIED | OK |
| C4/C5 | Deleting a prohibition's only statement; moving a gate verbatim to another file | "removes a rule"; "relocating one of these… counts" | Both take 2 reads. | VERIFIED | OK |
| C6 | Typo in root `CLAUDE.md` | one-read class + canon drafts | Record + result = 2, the same as HEAD. | INFERRED | OK |
| C7 | Broad batch of prose across manuals | "broad batch" | 2 reads, the same as HEAD. | VERIFIED | OK |
| C8 | Changing a desk's class in the roster | permission vs routine wording | A class that decides whether a desk may be launched: 2 reads. A descriptive class: 1 read. HEAD gave none. Will's word is still required. | Not looser. INFERRED | OK |
| C9 | Wording of a tool message that a gate parses | "changes… a gate" | 2 reads (HEAD gave none). | Not looser. INFERRED | OK |
| D1 | Scope point 1 | "three reads, the whole ceiling… never resets"; "(a plan read and a result read)" | Both ambiguities are settled. B4 is the only residue, and it fails closed. | VERIFIED | OK |
| D2 | Scope point 2 | "its reads count inside this budget" (stated in two bullets) | Canon reads count inside the budget. | VERIFIED | OK |
| E1 | Tighter than HEAD | "in whatever file" | Rule edits to manuals, tools and ROSTER now take 2 reads. He approved this. C13's single confirming reader matches the one-read class. | INFERRED | NOTE |

The four NOTE rows (B4, B8, B9, B10) each leave doubt, but in every case the conservative reading needs at least as many reads as his words. None of them is lost, contradictory, impossible to carry out, or looser.

FINAL: NO BLOCKING ISSUE
