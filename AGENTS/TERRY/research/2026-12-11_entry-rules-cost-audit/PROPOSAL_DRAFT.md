# DRAFT — for Will's ruling. Nothing here is in force. RISK_RULES.md, the standing rules in STATUS.md and every card stay exactly as they are until Will rules.

**Written:** 2026-12-11, 12:2x ET (`date`), TERRY, PROME spawn prome-5b. Evidence: `AUDIT.md` in this folder. **$0. No rule, card, gate or threshold changed.**

## The question

When a desk's forward view and the price agree and the proof of the cause is absent, may a SMALL starter position go on at a stated maximum loss, to be added to on evidence, in place of waiting for proof?

## Why it is asked (from the audit, one paragraph)

Over 28 cards since 9/01, waiting broke about even in dollars (about $3,870 forgone against about $3,550 to $4,320 avoided, screen marks 12/11 12:13 ET). But the conditions that demand proof of the cause (a credit, CDS or bank-credit reading before entry) cost about $2,440 on four bearish cards and saved about $1,525. The biggest single miss was Will's own 10/02 commission (QQQ Dec-18 730/710P, about +$1,500 now), blocked by a high-yield-spread condition TERRY wrote in. The $500 cap with one-contract spreads costing $300 to $490 makes every entry all-or-nothing, and an all-or-nothing entry waits for proof. One falling-market stretch; the bearish cards share one falsifier.

## Options

### A — No change
Proof legs stay as written. A proofless entry stays Will's per-card choice, as today (he already can, and does by hand: the KRE Mar-19-2027 60P ×1, about $197, on his 12/10 Robinhood card).

### B — Starter, then add on evidence (TERRY recommends)
**What changes, word for word:**

1. **The 2026-06-26 standing rule** (`STATUS.md` § Standing rules, its only home).
   - Before: *"fresh capital deploys **ONLY on a fired trigger** (no mechanical reshape; dry powder). **Max loss `$500` per card.**"*
   - After: *"fresh capital deploys **ONLY on a fired trigger** (no mechanical reshape; dry powder). **Max loss `$500` per card.** A card may split the $500 into a **starter of at most $250 (1R)** and an **add** of the rest. The starter's trigger is a price-and-date trigger: a dated forward view in the card's direction, written by the owning desk or stated by Will at least one session before, AND the card's own price condition met on a completed close. The add's trigger is the card's evidence leg, unchanged. All open starters together risk at most $750 (3R)."*
2. **Durable finding #1** (`RISK_RULES.md`, "Deploy on a fired trigger, never on the calendar"): one sentence appended, *"A starter (at most 1R) is fired when its price condition and a dated directional view are both met; the evidence leg governs only the add."* No number in the file moves.
3. **Every card that carries an evidence leg** shows two tranches: the starter (structure, size, max loss ≤ $250, its price trigger) and the add (the evidence leg as now). Where the card's structure costs more than $250 at ×1, the starter uses the same expiry with a narrower width or the next lower-cost strikes; if no listed structure fits under $250, there is no starter.
4. **Order mechanics on a fired, approved card:** Will places one day limit order at the cap at the order session's open, instead of TERRY first reading a screen quote against the cap. Same price, no chase; it only stops a screen read from deciding the fill.

**What stops it becoming a licence to chase (all on the card, all checkable):**
- The view must be dated at least one session BEFORE the price condition completes. A view written after the move cannot arm a starter.
- **No starter once the underlying has moved more than 10% in the card's direction from its close on the view's date** (the same 10% line as construction rule #18).
- Debit cap, day colour (root rule #6) and every hard guard unchanged. Never pay over the cap.
- One starter per card, never re-armed. **No averaging down:** the add fires only on the evidence leg, never because the price moved against the starter.
- The starter carries the card's invalidation and time stop; on the view's invalidation it is sold the next session.
- Each starter's odds are locked in `CALIBRATION.tsv` at entry and graded, so the rule earns or loses its keep on the record (Will 12/03: "grade how right or wrong we were").
- Approval unchanged: Will approves each card (root rule #5); a starter is not pre-approved capital. X1 stays as it is for the add; whether X1 binds a starter is Will's choice in this ruling (TERRY's lean: X1 binds the add only, because X1 is itself an evidence gate).

### C — Price-and-date entries at full size
Evidence legs leave the entry altogether. Cards enter their full $500 on price and date conditions; evidence decides only whether to hold past a time stop or for Will to go above $500 on a card. Simpler (fewer conditions), and it would have captured the full misses, but it doubles the loss on every card where the view was wrong, and it removes the one leg that carries thesis information (construction rule #15: a price trigger "carries zero thesis information").

## TERRY's recommendation: B

It keeps the evidence legs where they earn their keep (sizing up) and stops them deciding whether there is any position at all. It needs no new number except the $250 starter (already the desk's 1R unit) and the $750 starter cluster.

**The best case against B:** the whole audit is one falling-market stretch of 14 weeks; the bearish cards share one falsifier (N_eff about 2). In a rising or choppy market the proof legs would likely have been right, and B would leak a steady run of $250 losses. B also adds a rule when Will has asked for fewer (it replaces an all-or-nothing entry with a two-step one, but it is still more text). It would not have touched the biggest blocks that were not proof legs: Will's own nine declines, and TERRY's PASS on the 10/11 SPY spread (about +$764 now), which was a judgement, not a proof condition. And Will can already do a starter by his own hand at any size; B mainly changes what TERRY's cards say.

## What B would have done on the three cases (screen marks 12/11 12:13 ET; vendor closes)

| Case | Under B | Starter cost | Value now (mid / exit side) | Actual | Full card |
|---|---|---|---|---|---|
| **KRE from 9/30** (TRY-COND-KREADD) | View: Will's ask of 9/29 (bearish), dated a session before; price: KRE 69.44 close 9/30, 10.9% under the 8/14 high (inside the 10% move line from the view's date: 69.83 → 69.44, −0.6%). Starter: KRE Dec-18 65P ×1 at the 9/30 10:23 ET ask $1.34. Add: the bank-credit leg never fired, so no add | $134.65 | **+$58 / +$47** | $0 (no card fill; Will's own Dec-31 65P ×2 roll that day is his) | +$172 / +$141 (×3) |
| **CoreWeave from 11/25** (IDEA-CRWV-AIFIN-NOV24) | View: LIQUID's selective-not-broad read (11/24); price: leg (a) met at the 12/01 close (CRWV $51.03, green, ≥ $48). Starter: the Feb-19 40/30P ×1, order 12/02; the 12/02 closing screen was mid $2.12, outer $2.35 (under both the $3.25 cap and $250). Add: CDS ≥ 1,200 clean never printed (1,196 · 1,184 · 1,192 on 12/01, 12/02, 12/10), so no add | about $236 at the outer | **+$153 / +$117** | $0 | the same ×1 (the card was already ×1) |
| **QQQ on 12/10** (IDEA-QQQ-BOUNCEPUT-DEC08) | No evidence leg, so no starter split; B's change is item 4: a day limit at $4.85 resting from the 12/10 open. The screen mid touched $4.89 at 09:52 ET (worst $5.09): a fill at $4.85 was possible, **not certain** (INFERRED; no screen read showed $4.85 or under) | $486.30 if filled | **+$143 / +$127** | $0 | same |

**On the other proof-blocked cards (ESTIMATE, not measured):** a $250 starter would have caught roughly half of the +$1,496 (QQQ-DATED) and +$618 (ORCL), about +$1,050, and would have bought two starters that lost: NVDA (price and colour met on 11/18 to 11/20 with the evidence leg failed; about −$250) and TLT-QRA (about −$90). Net about **+$700 to +$900** over the stretch, against about +$2,440 forgone under A. Under C, about +$1,950 net on the same cards, with every loss doubled.

**APPROVAL REQUIRED — Will must approve/reject before execution.** (This is a rule proposal, not a trade; no order follows from any option.)
