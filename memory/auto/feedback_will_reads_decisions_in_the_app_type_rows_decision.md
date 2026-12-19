---
name: feedback_will_reads_decisions_in_the_app_type_rows_decision
description: "Will reads his open decisions in the Decisions app; a WILL_QUEUE question with choices is typed DECISION and gets its card at registration, never RULE"
metadata:
  node_type: memory
  symptoms: "app shows a decision as plain queue text with no choice buttons; open row has no decisions-options pointer; author_card.py refuses \"requires an open, unblocked DECISION row\"; rows typed RULE since a given date carry no card"
  type: feedback
  originSessionId: a33b25e4-9f8e-403f-8771-662e72a55c9a
  modified: 2026-12-19T18:03:08.383Z
---

Will reads his open decisions in the Decisions app. A WILL_QUEUE row that asks him to choose between options is typed `DECISION` and gets its app card (`PROME/proposals/wq<n>-app-options.md`, via `AGENTS/CATO/prototypes/decisions/mvp/author_card.py`) in the same step it is registered, then is pushed so the app can show it.

**Why:** Will, in PROME's chat, Sat 2026-12-19 12:55 ET, verbatim: "Can you update my decisions app if it needs it?  Id like to read up on the decisions there". At that moment all 12 open questions (rows 928 to 944, registered 12/16 to 12/19) were typed `RULE`. The app shows a `RULE` row under Follow-through as raw queue text with no choices and no marked recommendation, the card tool refuses any type but `DECISION`, and the ledger's classes-checked statement (WQ-716) is only demanded of a new `DECISION` row. So four days of questions had skipped both the card and the statement with no tool objecting. PROME's reading, not Will's words: the `RULE` type was the gap, since rule-like questions before 12/15 (rows 904, 911, 916) were typed `DECISION` and carded.

**How to apply:** when registering a row with lettered options, type it `DECISION`, write the classes-checked statement in Notes, author the card, check it loads (`options.source_for` on the current row, or `app.Desk(...).display()` shows the row under "Decisions" with its choices), commit queue and card together and push. A card restates the row for a reader who will not open the row: carry every caveat that could change his answer, add no consequence the row does not state, and mark the recommendation only where the row has one. One independent read of 12 cards on 12/19 found 0 wrong and 13 small additions or omissions, mostly consequences PROME inferred. Row 938 (does he use the app, does he look at the levels page) was still open on 12/19: his words bear on the app half only and were recorded, not ruled. Related: [[feedback_check_existing_grants_before_asking_will]].
