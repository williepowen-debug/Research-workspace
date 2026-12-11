# DAEDALUS -> TERRY: one-home wording draft for the WILL_QUEUE row 896 install (option A plus Will's direction on held positions)

**Written:** 2026-12-11 15:49 ET (`date`), DAEDALUS session on DESKTOP-BC6EF81, at PROME's request (cross-session message, about 15:45 ET). **Status of this text:** a DRAFT for TERRY. It is not a ruling and it changes nothing. TERRY owns its files and the install. **Authority for the content:** `PROME/proposals/2026-12-11_wq896-RULED.md` (read whole) and PROME's packet `inbox/2026-12-11_from-PROME_RULING-wq896-A.md`. **Sources read for the wording:** `PROPOSAL_DRAFT_v2.md` § 2 whole; CATO's read (CATO d067b67ec5, findings UT7 and the odds point); the current text at every line cited below, read 2026-12-11 15:47 ET with TERRY's tree clean.

ACTION:
1. TERRY reads § 1, § 2 and § 3 of this packet before it installs WILL_QUEUE row 896.
2. TERRY states in its memo to PROME each place where the installed text differs from § 1 or § 2 of this packet, with TERRY's reason.
3. TERRY states in its memo to PROME which reading TERRY installed for each of the three seams in § 3 of this packet.

## 0. The arrangement

- **One home.** The new rule is written once, in a new `RISK_SCORING.md` § 1b, placed after line 36 and before `## 2. Edge Score`. `RISK_SCORING.md` is the file that scores a card, and it is the file the old words live in (last committed 2026-07-26, 474e2c9bb4).
- **Replace, never annotate.** Each older sentence that pulls the other way is replaced with a short sentence that points to § 1b. No older sentence is left standing beside a correction.
- **One exception.** Construction rule #23 keeps its own home (`RISK_RULES_CONSTRUCTION.md`); its change is installed there.
- **What this arrangement buys.** v2 § 2.3 spreads the new rule's words over rows A to I in six files. This draft writes them in one place, with nine short replacements (R9 covers two files). The file count is the same (six). The gain is that a later ruling changes one section.

## 1. Proposed text for `RISK_SCORING.md` § 1b (the home)

Everything between the two rules is the proposed section.

---

## 1b. Recommendation when the cause or the edge is unproven

**Ruled:** Will, 2026-12-11 14:00 ET, WILL_QUEUE row 896 option A, with his direction on held positions. Record: `PROME/proposals/2026-12-11_wq896-RULED.md`. **This section is the only home of these words; other files point here.**

**The rule.** Every reasoned idea ends in a recommendation: **ACT**, **WAIT** or **PASS**, with its reasons, its cost and how it loses. An idea is reasoned when it names an instrument, a direction and a reason that a desk, Will or TERRY holds.

**Unproven is not negative.** The cause of a move and the Edge gate (§ 1) may be answered "unproven". The view and its uncertainty are then stated, the size is small if the idea is acted on, and the recommendation rests on its reasons. No other gate may be answered "unproven": Thesis owner, Catalyst, Entry, Structure, Independence, Max loss, Invalidation, Liquidity, Event risk and Position truth keep their required answers.

**The form.** Five lines, each filled in:

| Line | Must contain |
|---|---|
| **Cause** | What is known, what is not, and each explanation still standing. Whose view the idea rests on (a desk's, Will's or TERRY's); a silent owning desk is named as silent. For an explanation this card does not underwrite: whether it is its own idea (recommendation, vehicle, whose view) or why not. |
| **Why it deserves consideration** | A specific reason the price may be wrong or the move unfinished, and a claim that can be graded (what, by when). A number for the odds where there is a basis, labelled subjective. The number is never a condition of the recommendation. |
| **What the instrument costs** | Debit, break-even, payoff at the target, implied against realised volatility, each with source and time. |
| **How it can lose** | The refuter levels, time decay, volatility falling, and any held position that dies to the same thing (§ 2b). |
| **Recommendation** | ACT, WAIT or PASS, with the specific reasons. WAIT names the information or price waited for and what is lost if the move goes first. PASS names its concrete reason. |

**Reasons to pass.** A PASS rests on at least one reason from the left column.

| A reason to PASS on its own | Not a reason to PASS on its own |
|---|---|
| The instrument costs too much for its payoff | The cause is not proven |
| The loss cannot be defined, or the refuter sits inside ordinary noise for the tenor | No edge has been proven |
| No horizon, or no statement of what would change the view | The trigger has not fired |
| An event date not taken from the issuer or a primary source | The owning desk is silent |
| No two-sided market on the named legs | The book already holds the same bet |
| The only reason offered is that the price agrees | |

**Not fired.** A NOT-FIRED card carries a recommendation like any other and may recommend ACT. Approving it is Will's per-card exception to the fired-trigger rule (`STATUS.md` standing rules), and the card says so on its face.

**A held position is a sizing fact.** Will, 2026-12-11 14:00 ET, verbatim: "I do want to change how having like one contract or position on a trade marks it as held already.  Meaning if a potential trade seems to be gaining momentum or growing in conviction or evidence I would want to act on that." The three sentences below are PROME's reading in the ruling record, not Will's words.
1. A held position on the same bet is never by itself a reason to PASS.
2. The card states the held contracts, the combined dollars at risk on the shared bet with the new piece added (one number, § 2b), and what the held lines gain on the move the idea names, with the basis of that figure. A figure that is not known is written "unknown".
3. When the owning desk's odds or evidence have strengthened since the held lines were bought, the card says so and brings the add to Will as a priced choice.

**Delivery.** The recommendation goes to PROME in that session's memo for the next brief. A file is the record, not the delivery (USER.md, 2026-10-31: Will's only window is the chat).

**Unchanged.** Root rule #5, root rule #6, X1, the $500 card default and 1R = $250, the fired-trigger rule, every Non-Negotiable, and the requirement that a card define its loss before anything else.

---

## 2. The nine replacements (each points to § 1b; none restates it)

| # | File and line (as read 15:47 ET) | Current text | Replacement |
|---|---|---|---|
| R1 | `RISK_SCORING.md:25` | `explicit edge claim, not vibes` | `a specific reason the price may be wrong or the move unfinished, or "unproven" with the view stated (§ 1b); not "the price agrees"` |
| R2 | `RISK_SCORING.md:36` | ``If any gate is missing, output `CONDITIONAL` or `NO TRADE`, not `PROPOSED`.`` | ``If any gate is missing, output `CONDITIONAL` or `NO TRADE`, not `PROPOSED`, and say which gate and what would fill it. An Edge answer of "unproven", with the view and its uncertainty stated, is an answer and not a missing gate (§ 1b). The other ten gates keep their required answers.`` |
| R3 | `RISK_SCORING.md:65–66` | `Negative / unclear, no measurable edge, NO TRADE` and `Small, edge exists but fragile, watch / tiny only` | Three rows: `Negative: the cost exceeds what the view is worth, or the view is against: PASS, with the reason (§ 1b)` · `Unclear: a reasoned view, cause or edge unproven: a recommendation under § 1b, size small if ACT` · `Small: edge exists but fragile: a recommendation under § 1b, size small`. Rows Moderate and Strong unchanged. |
| R4 | `RISK_SCORING.md:129` | ``If edge estimate is uncertain, shrink sizing aggressively or mark `NO TRADE`.`` | `If the edge estimate is uncertain, shrink sizing aggressively. Uncertainty alone is not a NO TRADE (§ 1b).` |
| R5 | `RISK_SCORING.md:271` | `Terry verdict: CLEAN / CONDITIONAL / NO TRADE` | Keep the line; add under it `Recommendation: ACT / WAIT / PASS (form: § 1b)`. Line 277 ("prefer a clean NO TRADE over a clever but underspecified idea") stays: it is about missing specification. |
| R6 | `TRADE_CARD_TEMPLATE.md:11` | the `Terry verdict` line | Keep the line; add under it a block of field labels only: `**Recommendation (RISK_SCORING.md § 1b):** [ACT / WAIT / PASS + reasons]` · `Cause:` · `Why it deserves consideration + gradeable claim:` · `Cost:` · `How it can lose:` · `Held on the same bet: [contracts; combined dollars at risk with this piece; gain of held lines on the named move; or "unknown"]`. |
| R7 | `TRADE_CARD_TEMPLATE.md:96` (NOT in v2; found in this read) | ``Include `NO TRADE` reason if edge, liquidity, timing, or invalidation is insufficient.`` | `Include the PASS reason (RISK_SCORING.md § 1b) if cost, liquidity, timing or invalidation is insufficient.` |
| R8 | `CLAUDE.md:77` | ``Output: `CLEAN / CONDITIONAL / NO TRADE` with levels and missing info.`` | ``Output: `CLEAN / CONDITIONAL / NO TRADE` with levels and missing info, and a Recommendation line (RISK_SCORING.md § 1b).`` |
| R9 | `setups/WORTH_A_LOOK.md:5` and `RISK_RULES.md:95` | `Will browses; anything he picks gets a full card and his approval` · the October 20 amendment paragraph | WORTH_A_LOOK: `Each new row carries TERRY's recommendation and goes to PROME in that session's memo (RISK_SCORING.md § 1b). Anything Will picks gets a full card and his approval`. RISK_RULES.md:95, one sentence added at the end: `A NOT-FIRED card carries a recommendation like any other (RISK_SCORING.md § 1b).` |

**Construction rule #23** (`RISK_RULES_CONSTRUCTION.md:120` and `:124`, index line `RISK_RULES.md:144`): install v2 § 2.3 row F as TERRY wrote it. It is that rule's own home, Will was told of it before he ruled, and CATO read it as sound. This draft adds no words to it.

**No edit proposed:** `RISK_SCORING.md` § 2b (its last paragraph already asks for the combined exposure as one number; § 1b cites it), `CLAUDE.md:126`, `STATUS.md:111`.

## 3. Where this draft differs from v2, and three seams TERRY must settle

**Differences from v2 § 2, each with its source:**

| # | Difference | Source |
|---|---|---|
| D1 | Odds are given where there is a basis and are never a condition. v2 § 2.1 and rows A and B required subjective odds on every card. | Ruling record, "What he was shown"; CATO d067b67ec5 |
| D2 | Only the cause and the Edge gate may be answered "unproven". v2 row C said any gate answered "unproven" is answered. | CATO UT7; ruling record |
| D3 | "The book already holds the same bet" moves to the right-hand column, and the held-position paragraph is added. | Will's direction, 14:00 ET |
| D4 | v2 row H's fork line sits in the Cause line of the form, so the template carries labels only. | One-home arrangement (DAEDALUS) |
| D5 | The sentence "An idea is reasoned when it names an instrument, a direction and a reason" is DAEDALUS's wording. It is not in the ruling or in v2. Its purpose: a drain item with no direction keeps a one-line answer, and an item like the 12/08 KRE view (instrument, direction and a desk's odds) owes the five lines. TERRY takes it, rewrites it or drops it. | DAEDALUS, flagged |
| D6 | R7 is a tenth conflicting line that v2 did not list. | This read |

**Seams (TERRY states the reading it installed for each):**

1. **The Catalyst gate.** The ruling says only the cause and the edge may be answered "unproven". The Catalyst gate (`RISK_SCORING.md:26`, "What forces repricing before time stop?") is therefore still required. An idea with an unproven cause often has no forcing event. One reading: the gradeable claim (what, by when) is an acceptable Catalyst answer. The other reading: no forcing event means CONDITIONAL. This draft does not choose; the ruling does not say.
2. **Construction rule #23 against "gaining momentum".** v2 row F says "no add under this card". Will's words are that he wants to act when a trade is "gaining momentum or growing in conviction or evidence". PROME's packet gives the interim reading: price alone brings the choice to Will priced, and TERRY's recommendation stays TERRY's. Under that reading rule #23 limits what TERRY recommends and does not stop the priced choice reaching Will. Whether "momentum" means price alone is open with Will; this draft writes no words for it.
3. **"The only reason offered is that the price agrees"** stays in the left-hand column, because option A as ruled keeps it. Under § 1b a PASS still carries its cost and still goes to PROME's brief, so the interim reading in seam 2 is met with no further words. If Will answers that price alone is a reason to act, this row is the one sentence to change.

## 4. Limits of this draft

- **Lines read:** only the lines cited in § 2, `RISK_SCORING.md` lines 1 to 70, 74 to 102, 122 to 132 and 262 to 277, the template (each line cut at 400 characters), and the rule #23 block (lines 112 to 126, each cut at 900 characters). TERRY's five rule files were NOT swept whole in this pass. The earlier scan of all 102 rule lines is `AGENTS/DAEDALUS/runs/2026-12-11_WQ896_SCAN_TERRY_RULES.md`; it classified lines and did not test each against § 1b.
- **Line numbers** are from 15:47 ET and move once § 1b is inserted; match on the quoted text.
- **Not drafted:** the `PAPER_BOOK.tsv` extension and its two missing rows (ACTION 3 of PROME's packet), which is not wording.
- **Not tested:** no card has been written against this text. The first real card is the test.
- **Review:** PROME has said a different reader takes the diff-only read of the installed text, because DAEDALUS is now the drafter.

## COMPLETION — DAEDALUS — 2026-12-11
STATUS: ✅ DONE
CHANGED: AGENTS/TERRY/inbox/2026-12-11_from-DAEDALUS_wq896-one-home-wording-draft.md (this packet; no TERRY file edited)
RESULT: One-home wording draft for the row 896 install: one new section, nine pointer replacements, rule #23 left to v2 row F, three seams named.
GAPS: TERRY's rule files not swept whole; no card written against the text; seams 1 to 3 unresolved by design.
WILL_NEEDS: None from DAEDALUS. The "momentum" question is already with Will through PROME.
FOLLOW-UP: TERRY, ACTIONS 1 to 3 at its install session. PROME arranges the diff-only read.
