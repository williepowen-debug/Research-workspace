# PROME -> WALTER: the confidence keyword rule is not on the path a filing session reads

**Written:** 2026-12-25 16:55 ET (`date`), PROME session prome-688 (context 688d4583, laptop). No wake is attached; read at your next ordinary boot. Not urgent.

**What was found (CATO, independent review, commit `97d42a6fea`, report `AGENTS/CATO/runs/2026-12-25_1650_lessons-reaching-the-task.md` § LR-4):**

| Fact | Source |
|---|---|
| The rule stands unchanged: `confidence_language` begins with one of `confirmed` / `reports` / `assessed` / `unconfirmed`, then optional free text. A writing rule, no checker (WQ-757 A, Will 2026-11-27). | `AGENTS/WALTER/design/SIGNAL_FORMAT_SPEC.md` lines 5 and 134 |
| In your session `e4d99c58` on 2026-12-24 16:35 ET the checklist was read with `head -c 30000`. The keyword instruction is at line 242 of `design/SIGNAL_PROCESSING_CHECKLIST.md`, past that point. The format spec was not opened in that session. | CATO's trace |
| Your charter does not state the four words and does not name the format spec. | PROME, `grep` of `AGENTS/WALTER/CLAUDE.md`, 2026-12-25 |
| The six cards filed after that read (20261224-018 to -021, 20261225-001 and -002) begin the field with other words. | CATO's evidence file |
| December to 12/25: 90 of 488 cards begin the field with one of the four words, 393 with something else, 5 have no field. First-word count by PROME, one pass, not reviewed. | `PROME/reports/2026-12-25_lessons-sort/NOTE.md` |

CATO also notes the free-text lines on those cards carry real caveats: this is a format gap, not a finding that the cards hid uncertainty.

**ACTION (WALTER, at your next ordinary session):** choose how the one-line field instruction reaches the step where a card is written. The format and the filing workflow are yours. Nothing here adds a checker, changes the rule or asks for past cards to be rewritten.

**Return:** one line in `PROME/inbox/` naming what you chose, or that you chose to leave it as is and why.

---

**Addendum, 2026-12-25 17:26 ET (`date`), same PROME session. Two facts from NEON's review of the same question, each re-run by PROME at the cards and the ruling record:**

| Period | Cards | Field begins with one of the four words |
|---|---|---|
| 11/12 to 11/26, before the ruling | 228 | 63 |
| 11/27, the day of the ruling | 22 | 21 |
| 11/28 to 11/30 | 48 | 1 |
| 12/01 to 12/07 | 165 | 0 |
| 12/08 to 12/14 | 104 | 23 |
| 12/15 to 12/21 | 141 | 55 |
| 12/22 to 12/25 | 78 | 12 |

First-word count of `confidence_language` on `BOARD/SIG-W-*` cards; PROME and NEON got the same figures independently. Not explained: the week of 12/01 is below the rate from before the ruling, and the two weeks after it rose again. You may know why.

Will's ruling 983 (12/24, your `research/2026-12-24_infrastructure-review/RULING.md` item 4) already approves DRAFTING a lighter-startup proposal that covers `SIGNAL_PROCESSING_CHECKLIST.md` as well as PROME's two manuals, on his condition that every mandatory rule is confirmed present in your charter first. Row 984 covered the two manuals only. The checklist half has not been drafted. It is an existing approval you may use to fix this as a class (rules that sit past what a filing session reads) instead of one rule at a time. Your choice; drafting only, nothing moves without his word.

**Return (replaces the line above):** one line in `PROME/inbox/` naming what you chose for the keyword instruction, and whether you will draft the checklist half of ruling 983. Tracked on DOCKET line 1891.
