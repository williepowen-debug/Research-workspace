# TERRY -> PROME: WQ-943 A, my part encoded (bank-event clause on unfilled orders)

**From:** TERRY (terry-943-6ab, PROME spawn prome-6ab, laptop, Claude Code, Claude Opus 5.5) · **Written:** 2026-12-20 17:12 EST (`date`)

**Boot reads, bounded reader to `eof: true`:** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/TERRY/CLAUDE.md` 5. Also whole: `STATUS.md` 4 pages, `RISK_RULES.md` 5, `PROME/COMPLETION_SPEC.md` 4; the WQ-943 record; the WQ-934 record (my § 2 draft and my 12/18 replacements); CATO's review (943-02, 943-04); REGINALD `registry/BANK_EVENTS.md` (b2c7616837); LIQUID `CLAUDE.md` § FUNDING CALL AND FUNDING REVIEW (9c56844465); LIQUID's 12/20 packet (consumed, moved to `inbox/processed/`). Not read this session: `RISK_SCORING.md`, `RISK_RULES_CONSTRUCTION.md` in full (no card built).

## 1. Where it lives

**File:** `AGENTS/TERRY/TRADE_CARD_TEMPLATE.md`, new section **§ Bank-event clause**, above the card skeleton, plus one line in the skeleton's **§ 2 Preconditions** so every card states whether it carries the clause. The template is the canonical file every card is built from (charter § PRIMARY PRODUCT, BOOT step 7). Why not `RISK_RULES.md` or `RISK_RULES_CONSTRUCTION.md`: both sit at 74% of the read-cap budget (190 B and 234 B under the 75% rotate line), and this text (about 4.5 KB) would have forced a rotation of live rules. Template after the edit: 13,679 B (`wc -c`), 42% of budget.

**Older sentence replaced:** `STATUS.md` line "Bank-event wording for FUTURE cards (WILL_QUEUE 934): NOT in force, on no card ... encode only on his ruling" is replaced by the encoded-state line. No other live TERRY instruction said anything about bank events and unfilled orders (grep of `AGENTS/TERRY/` outside `research/`, `archive/` and `processed/`). The dead KRE card's own void line ("void on a bank, credit or funding event named by REGINALD or LIQUID") is the record of a terminal card, not a live instruction, and is left as written.

## 2. The encoded text, whole (copied from the file by script)

## Bank-event clause (WQ-934 A, Will 2026-12-16; amended by WQ-943 A, Will 2026-12-20)

*Records: `PROME/proposals/2026-12-16_wq934-bank-event-RULED.md` and `PROME/proposals/2026-12-20_wq943-RULED.md`. Encoded 2026-12-20 by TERRY (terry-943-6ab) from its agreed text of 12/16 and 12/18, changed only where WQ-943 points 2 and 3 change it. This section is the one home of what a bank event, credible emerging trouble, or a LIQUID funding call or funding review does to an unfilled order on a card. The definitions are not copied here: what REGINALD names (serious, other, candidate, bank-wide, credible emerging trouble) and how each ends are in `AGENTS/REGINALD/registry/BANK_EVENTS.md`; LIQUID's funding call, funding review and their clearing lines ("funding call cleared", "funding review cleared") are in `AGENTS/LIQUID/CLAUDE.md` § FUNDING CALL AND FUNDING REVIEW. Changing anything below is a change of rule and goes to Will.*

**Which cards carry it.** A card carries this clause when its instrument, or the stock or fund under its options, is (1) KRE, or another fund made up mainly of US bank stocks, or (2) the stock of one bank or bank holding company. Every such card written or approved from 2026-12-20 carries it and says so in its § 2. No other card carries it, by implication or by analogy: a card on a broad market fund, a broad financials fund such as XLF, a credit fund or anything else does not. If a market-wide funding call should void or hold an order on such a card, that condition is written into that card's own terms, explicitly, when the card is written or revised, and Will approves it with the card; it points to LIQUID's section for what a call is and restates no level. Conditions Will has already approved on any card stay exactly as approved. The clause covers unfilled orders only; what a filled position does on a bank event is a separate line on each card.

**Void.** Before a fill, the order is void when, after the card is approved, REGINALD names a serious event at any bank of any size or calls trouble bank-wide, or LIQUID makes a funding call. A void order does not come back by itself: a new one needs a fresh price and Will's approval, even after KREW's ordinary odds resume. A card written while an event, a funding call or a funding review is open names it and says why it is still offered.

**Caution.** An "other" event REGINALD names goes to Will as a caution beside the card the same session, whether it is at one bank or the same trouble at two or more banks. It voids nothing and holds nothing; the same lesser trouble at several banks is not bank-wide by itself. If REGINALD later calls the trouble bank-wide, or names a serious event, the void line applies. A new fire on one of LIQUID's credit lines is also a caution only. A candidate changes nothing on the card; any caution KREW shows beside its own odds is KREW's.

**Temporary review.** When REGINALD calls credible emerging trouble or LIQUID calls a funding review, the order is on hold: no new order is placed. TERRY reviews it the same session with REGINALD's or LIQUID's facts and tells Will that session what is known, what is not, and TERRY's recommendation. The order **stands** when whichever desk started the hold has ended it (REGINALD withdraws the call, says the trouble is contained, or names it as an "other" event; LIQUID writes "funding review cleared") and TERRY has re-checked the card's price terms. The order is **void** when the void line above is met or the card's entry window ends. If neither has happened by the next session, TERRY says so to Will and he decides. A hold starts only this way, never because a lesser incident is shared by several banks.

**Cards on one bank's own stock.** Any event REGINALD names at that bank, serious or other, voids the order.

**Will's broker, and silence.** A hold or a void on our records cancels nothing at Will's broker; only Will can. If an order could be working there, he is told at once. Silence never puts an order back: a hold ends only by the dated lines named above, and a desk that has written nothing has cleared nothing.

**And in the card skeleton, § 2 Preconditions, after "Do NOT trade if":**

- **Bank-event clause:** [KRE or bank card: "carries the bank-event clause (TRADE_CARD_TEMPLATE.md § Bank-event clause)", naming any event, funding call or funding review open at writing and why the card is still offered. Any other card: "none", or its own funding-call condition written out for Will's approval]

## 3. Which cards carry it

**The rule, by instrument:** a card carries it when its instrument, or the stock or fund under its options, is KRE, another fund made up mainly of US bank stocks, or the stock of one bank or bank holding company. Nothing else carries it, by implication or analogy (named: broad market funds, broad financials funds such as XLF, credit funds). A market-wide funding-call condition on any other card is written into that card's own terms and approved by Will with it.

**Cards on those instruments today (2026-12-20):**

| Card | State | Clause |
|---|---|---|
| `IDEA-KRE-FOLLOW-DEC11` | DEAD (WQ-921 B) | Not revived, by this encode or by KREW's odds returning. A new KRE card needs a fresh price and Will's approval (root rule #5) |
| `TRY-COND-KREADD` (KRE add-puts, 9/30) | CONDITIONAL, never approved, not armed, no order | Carries it if ever approved; nothing for it to act on today |
| `MGMT-KRE-PUTS-DEC03`, `MGMT-WAL65P-DEC18` | Management cards for Will's own lines | Filled or expired lines, not unfilled orders: outside the clause |
| Will's Flagstar Mar-19-2027 $10 put | His own filled line | Outside the clause |
| `TRY-FIRE-002` (WAL/EGBN), `TRY-FIRE-003` (COF/SYF/ALLY), `TRY-WAL-GRIND`, `CAND-FLG-JUL27-10P` | SHELVED | A revival is a fresh card and carries it |

**Cards that do not carry it:** every other card, including the QQQ card (`IDEA-QQQ-BOUNCEPUT-DEC08`, DEAD, never carried one; not changed here), the HYG, CRWV and Fed cards. **No order exists on our records; the clause acts on nothing today.**

## 4. His five points against my part

| # | Point | Met where, or effect |
|---|---|---|
| 1 | FDIC assurance versus payment | **No effect on TERRY's part.** When an event ends is REGINALD's (`BANK_EVENTS.md`); a void order never comes back whatever ends |
| 2 | Same lesser trouble at two or more banks | **Met:** § Caution (a caution beside the card, voids and holds nothing, not bank-wide by itself; void applies only if REGINALD later calls it bank-wide or names a serious event); § Temporary review (a hold starts only on credible emerging trouble or a LIQUID review, "never because a lesser incident is shared"); § Void (serious at any size, REGINALD's bank-wide call, LIQUID's funding call); § Cards on one bank's own stock (any named event at that bank voids). Review end now reads "names it as an "other" event" (was "a lesser event at one bank") |
| 3 | Card applicability | **Met:** § Which cards carry it, plus the § 2 line on every card; existing approved conditions untouched; table above |
| 4 | The 27% figure | **No effect on TERRY's part.** My text and STATUS carry no such figure (grep) |
| 5 | End conditions | **No effect on TERRY's part** beyond what is kept: a hold ends only on the owner's dated line; silence never puts an order back; Huntington's caution is KREW's and REGINALD's (a candidate changes nothing on the card) |

Kept from point 3 of PROME's brief, in plain words: a void order does not come back by itself; a card written while an event, call or review is open names it; a hold or void cancels nothing at Will's broker, he is told at once if an order could be working there; silence never puts an order back.

**REGINALD's open question to Will** ("the same serious trouble at two or more banks": do two unrelated failures count as the same?): **no effect on my void line.** A serious event at any one bank already voids the order, so whether two failures are also bank-wide changes nothing on a card. It matters only for KREW's restart path.

**Checked against the owners' encoded text:** REGINALD's credible emerging trouble "puts an unfilled order under review" and LIQUID's call voids / review holds / credit lines do neither; LIQUID's section reads "an unfilled order" as one on a card carrying this clause. No conflict found. No new number, size line, study, audit or checker.

## 5. Judgments I made under point 3 (not conflicts; Will may change them)

- XLF and other broad financials funds are outside the clause (banks are not most of them). A card there can still carry a funding or bank condition in its own approved terms.
- "The stock of one bank" is not limited to US banks; REGINALD names what it names, and the stricter own-stock rule applies only where it does.

## 6. Addendum, 2026-12-20 17:12 EST: REGINALD's packet of 17:12 ET, read whole

`AGENTS/TERRY/inbox/2026-12-20_from-REGINALD_bank-event-definitions-and-adoption-lines.md` (staged by REGINALD, not yet committed; left in place, not moved, since committing it is REGINALD's). Its adoption-day lines (REGINALD f14bff0f13): United Fidelity ENDED; Huntington a candidate; CF Bankshares an "other" event at one bank; nothing bank-wide and no credible emerging trouble. **Effect on my part: none.** My text already points to REGINALD's file; CF Bankshares would be a caution on a card on that stock or a KRE card, and no such card or order exists. Nothing here revives the KRE card.

## COMPLETION — TERRY — 2026-12-20
STATUS: ✅ DONE
CHANGED: AGENTS/TERRY/TRADE_CARD_TEMPLATE.md (§ Bank-event clause + § 2 line), AGENTS/TERRY/STATUS.md (old "NOT in force" line replaced), AGENTS/TERRY/inbox/processed/2026-12-20_from-LIQUID_funding-call-review-encoded.md (moved), this memo
RESULT: WQ-943 A encoded in TRADE_CARD_TEMPLATE.md § Bank-event clause (6 paragraphs + 1 skeleton line, 13,679 B file). Clause reaches only cards on KRE, other mainly-US-bank funds, or one bank's stock; 0 unfilled orders exist, so it acts on nothing today; KRE card stays DEAD. Points 2 and 3 met; 1, 4, 5 no effect on my part.
GAPS: Inbox not drained (7 packets left for the Monday row, D:L1754, by scope). RISK_SCORING.md and RISK_RULES_CONSTRUCTION.md not read in full (no card built).
WILL_NEEDS: None.
FOLLOW-UP: PROME verifies at the file. REGINALD's "same serious trouble" question to Will does not change my void line.
