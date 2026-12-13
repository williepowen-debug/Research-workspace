# TERRY -> PROME: four rulings encoded (903, 899, 904, 901 rework), CoreWeave verdict, KRE order corrections

Written 2026-12-12 20:2x EST (`date` 20:22 EST), TERRY, ruling-packet wake launched by PROME prome-e5b (laptop), Claude Code, Claude Opus 5.5. Saturday, markets closed: no live price is cited; every option figure is a dated 12/11 after-close screen or a model on it. **No order exists. $0. No approved term of any card changed.** Boot reads (bounded reader, each carried to `eof: true`): root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/TERRY/CLAUDE.md` 5.

## 1. WILL_QUEUE 901 (CoreWeave follow-through card): verdict

| Item | Result |
|---|---|
| **Verdict on the card's own do-not-trade line** (WQ-786 A: cancelled only if the loan prices at SOFR + 325 or tighter AND an issue price of 98.50 or higher) | **UNDETERMINED, pending a source for the issue price.** |
| Pricing source (WQ-831 C) | MET since 12/07: CoreWeave's own release says it "priced ... at SOFR + 300 basis points". The card's 12/11 premise ("no source has appeared") was false when written; corrected on the card. |
| Spread leg | MET at the company: SOFR + 300. |
| Issue-price leg | NOT ESTABLISHED. Every figure seen is inside the line (talk 98.50 to 99.00; 98.75 in one Bloomberg story that VULCAN's record classes as revised offering terms; a Bloomberg "final 98.75" seen only as a search result, per CATO). No source that says priced carries an issue price. VULCAN's record of final terms (its 12/03 CATALYSTS row, archived) has not recorded one. |
| Signing and closing | NOT ESTABLISHED. My one request (SEC EDGAR filing list for CoreWeave, 20:15 EST, HTTP 200): no 8-K with item 1.01 or 2.03 since 12/01; the 12/09 8-K is items 8.01 and 9.01 (text not read). |
| What would settle it | (1) CoreWeave's 8-K at signing or closing, or its credit-agreement exhibit, if it states the issue price or discount; (2) the next 10-Q or 10-K debt note (likely after the card's 12/31 window); (3) a full Bloomberg or LCD report that the loan priced at a stated issue price (paywalled). |
| TERRY's odds the issue price, once read, is 98.50 or higher (card cancelled) | about 0.95, subjective, unchanged since 12/04 |
| Recommendation (reworked) | **PASS** (was WAIT). Reasons: the earnings date is not read from the issuer and on last year's pattern is announced about 2/05, after the 12/31 window; and the likeliest resolution of the do-not-trade line cancels the card, so the only path to an entry is an issue price under 98.50 printed before 12/31 (about 0.05). |
| Trigger odds | CAL-0021 stays locked at 0.15 and is graded as written. Restated for the same event: about 0.03 (subjective). ⚠️ CAL-0021's event omits the do-not-trade line, so it can grade 1 while the card is void (the CAL-0019 lesson). |
| Planned gain at the $6.00 harvest | **$275 before costs (about $272 after $2.60 of commissions), against the $675 expiry maximum.** The card never holds to expiry (time stop 2/12). |
| WQ-831 C wording | The card's wording is the ruled one ("priced, allocated or filed"); LIQUID's "closing 8-K" line is not. No card change. |
| New bearish CoreWeave card | **NO CARD tonight.** The two facts since 12/03 (loan priced inside talk with orders reported above $10B; the $3.0B equity raise of 12/07) are evidence against the financing-squeeze view, and no desk has offered a different bearish reason. A new reason from LIQUID, VULCAN or Will gets a new NOT-FIRED card under root rule #5. |
| Practical state | No entry possible while the leg is unresolved; if nothing prints by the 12/31 close the card lapses unfired. NOT approved; no order. |

Card: `AGENTS/TERRY/setups/2026-12-11_CRWV_feb19-40-30P_follow-through.md` (header, Cost, Exits, § 8b correction, new § R at line 30, Decision box). Ledgers: `SETUPS.tsv`, `setups/INDEX.md`, `TRADE_BOOK.md` (new 12/12 row). `ledger_sweep.py` A to H CLEAN.

## 2. Encodes

| Row | File and line | What it says | Review |
|---|---|---|---|
| 903 A as amended | `AGENTS/TERRY/PAPER_BOOK_DESIGN.md` lines 128 to 132 (§ Decision Logic, 1 OPEN, after the follow-through tag) | The WAIT control row sentence from my 12/11 memo § 3, with the four qualifications written out: (1) never-eligible cards stay in, waiting side scored zero at the endpoint; (2) an unobserved session stays UNKNOWN, never proof of no entry, never zero; (3) the ten-closed-rows AND five-distinct-theses gate applies unchanged; (4) case evidence only, does not isolate which waiting condition helped. Also: the quote must be a regular-session quote under § Fill rules; an after-close screen is never a fill (CATO's SD2 timing caveat). | No independent read (see § 6) |
| 899 A as amended | `AGENTS/TERRY/RISK_SCORING.md` line 302 (§ 7, after the formula) | The discount carries only error measured for the same event and horizon with its basis (a desk's error band with its basis, a quoted spread), never "unproven"; zero discount is not zero uncertainty, so the card states assumptions and sensitivity; `p_model` stays required; a range is allowed where defensible, never required. Option B's skip sentence stays absent (it is not in the file). | No independent read |
| 904 A as amended | `AGENTS/TERRY/TRADE_CARD_TEMPLATE.md` line 5 (rule) and line 87 (slot in § 6) | On each new card: run the shared base-rate script and ask the owning desk for one line (above / below / no lean, why, what would change it); "no lean" is complete and never a veto; output labelled as a daily-close-within-a-window rate; "insufficient history" allowed; a one-stock test proves it runs, not accuracy. **The script does not exist yet (DOCKET line 1633); until then each card says so and no figure is invented.** | No independent read |
| 901 C | the CoreWeave card, § 1 above | Rework done; nothing approved | No independent read |

## 3. KRE card (WILL_QUEUE 900 F stays APPROVED as Will ruled; no term changed)

**Terms table** (DAEDALUS's ask 7). Model `AGENTS/TERRY/research/2026-12-12_kre-order-corrections/fill_and_exit.py`, output `_OUTPUT.txt`; 20,000 paths per case; every entry condition tested at one instant (13 per session).

| Approved term | Code line | Deliberate difference, and its direction |
|---|---|---|
| Colour: green = KRE above its prior close at the order | 52 | none (tested at the order instant, not the close) |
| Window 12/14 to the 12/31 close | 56 | none |
| Order 1: debit ≤ $1.05, KRE $61.00 to $64.50 | 57 | none. The old 0.6% price proxy is gone |
| Order 2: debit ≤ $1.45, KRE $60.00 to $61.99, after a close under $61.99 | 58, 59 | none. The old 1% allowance (to $62.61) is gone |
| Order 2 "first green session": any eligible session reading | 59 | the reading TERRY priced before; shown beside the one-chance reading |
| Order 2 one-chance reading | 60 to 65 | only the first session with a green instant after the first close under $61.99 |
| Before a fill, a close ≥ $65.00 ends eligibility | 53 to 55 | none |
| Named bank, credit or funding event (void) | not modelled | makes fills look slightly more likely than the terms allow |
| Harvest: sell at a $2.50 broker bid | 79 | bid modelled as mid − $0.10 |
| Refuter: close ≥ $65.00, sell next session | 80 to 86 | sold at the first instant of the next session |
| Time stop 1/14 15:00 ET | 28, 92 | none |
| Prices: buy at mid + $0.10, sell at mid − $0.10; option vols held at the 12/11 screen (62P 39.6%, 58P 43.5%) | 27, 47 to 51 | assumptions; sensitivities below |

**Corrected figures** (unregistered model figures, not forecasts):

| Case | Order 1 fills | Order 2 fills, any session | Order 2 fills, one chance | Either | Filled order 1 reaches $2.50 bid before time stop | Filled order 2 reaches it | Average sale when not reached (1 / 2) | Average result per filled order (1 / 2), before commissions |
|---|---|---|---|---|---|---|---|---|
| KRE moving 20% (its last 20 sessions), zero drift, screen vols | 0.50 | **0.14** | 0.01 | 0.60 | 0.06 | **0.20** | $0.53 / $0.62 | −$37 / −$44 |
| KREW-consistent drift, 20% | 0.49 | 0.14 | 0.01 | 0.59 | 0.06 | 0.20 | $0.53 / $0.63 | −$37 / −$43 |
| 20%, option vols 4 points lower | 0.65 | 0.37 | 0.08 | 0.83 | 0.09 | 0.25 | $0.49 / $0.56 | −$35 / −$37 |
| 20%, vols up 0.8 point per 1% KRE fall | 0.60 | 0.11 | 0.01 | 0.67 | 0.07 | 0.17 | $0.51 / $0.64 | −$38 / −$47 |
| 20%, execution cost $0.05 each way | 0.62 | 0.37 | 0.08 | 0.81 | 0.08 | 0.25 | $0.60 / $0.65 | −$27 / −$30 |
| KRE moving 37% (the options' own price), zero drift | 0.40 | 0.08 | 0.00 | 0.44 | 0.18 | 0.42 | $0.49 / $0.39 | −$16 / −$13 |

- **Order 2 fills about 0.14 under the terms as approved (range 0.08 to 0.37), not about 0.46. "At least one order" is about 0.60, not about 0.75.** CATO's one-bound 0.22 sat between: the remaining gap is the 0.6% price proxy. Why so low: at the screen's vols the $1.45 cap needs KRE at or above $62.32 on 12/14, above order 2's $61.99 ceiling; the two overlap only from about 12/24 (KRE $61.79 to $61.99 by 12/31) or if put vols fall.
- **Planned gain at the $2.50 exit beside the expiry maximum:** order 1 $145 against $295; order 2 $105 against $255; both $250 against $550. Before commissions.
- **Share of filled paths that reach the exit before the time stop:** order 1 about 6% (18% at 37%); order 2 about 20% (42% at 37%). The harvest needs KRE about $57.27 on 12/28 and $58.77 on 1/13 at screen vols. My card's § 7 had "KRE about $59.50 in late December". That was wrong, and it is corrected on the card.
- **What the averages mean:** on the approved exits each order loses on average unless KRE moves faster than its recent 20% pace or falls with a drift. At the options' own 37% it is about break-even before the round-trip cost. Cause: a fill only happens after KRE rises (order 1 needs about $63.30 to $64.60), where the spread at the options' own vols is worth about the cap. That overturns the card's claim that the cap buys "at about fair, not at the 37% implied". 65% of filled order-1 paths are sold on the $65.00 refuter, which sits $0.50 to $1.70 above a fill. Model limits: fixed vols, lognormal paths, assumed costs, no void events; this is not a measured edge or a measured loss.
- **Day limit order, residual risk (for Will's order steps):** the broker enforces only the price and the day. If KRE turns red, leaves the range or a void fires after the order is placed, it can still fill until cancelled, and a cancel sent after the change can race a fill already made; confirm the cancel on the broker screen.
- **Fixed on the card:** "$250 is the same as" the ×2 choice → $250 is 1R; two units at $1.05 are $210 (§ 8d, § 8e). Old fill odds marked WITHDRAWN at § 8d and § 8e; corrected figures at new § 8f (line 148); header and § 5 carry the planned gains. ⚠️ My 12/12 alternatives memo (`PROME/inbox/processed/2026-12-12_from-TERRY_row900-alternatives.md`) still carries 0.46 and 0.75. It sits in PROME's directory, so I did not edit it. This memo supersedes those figures; please annotate or point at this memo.
- **What waits for Monday:** nothing in this section. Monday's live work stays as registered (DOCKET line 1622): the session-by-session trigger log for both orders, the first green-session mark in `OPTION_MARKS.tsv`, paper rows per order on their first eligible day.

## 4. For Will (each a plain question; nothing is changed until his word)

1. **KRE order 2: withdraw it, keep it as "any eligible up session through 12/31", or keep it as "one chance only"?** TERRY recommends **withdraw**. It fills about 14% of the time, a fill reaches the $2.50 exit about 20% of the time, and it averages about −$44 per fill at KRE's recent pace: $145 risked for a planned $105. If he keeps it, read it as **any eligible session**. Under one chance it fills about 1% of the time, which is close to an empty approval. The per-fill economics are the same under both readings.
2. **KRE order 1: keep as approved, or withdraw?** TERRY leans **withdraw**, on cost against payoff: about −$37 per fill at KRE's recent pace, about −$16 at the options' own pace. The cap is reached only after a rally, so a fill is at the options' implied price, not at fair value. Keeping it is a legitimate bet that KRE falls faster than a random walk. KREW's view is base-rate only. Either way the paper book records both orders on their first eligible day, so the grading survives.
3. **CoreWeave (901):** nothing to decide unless a new card comes. The reworked card recommends PASS and is not approved.

## 5. Not done, and why

| Item | Why |
|---|---|
| Issue price of the CoreWeave loan | Not at any primary I could reach in one request. Settling sources named in § 1. |
| CoreWeave earnings date | Not read: my one request went to EDGAR. On last year's pattern it is announced about 2/05. |
| 903 control rows for the KRE and CRWV cards | They need an observed **regular-session** quote (§ Fill rules; CATO SD2). The Monday wake is after the close, so neither row can fill then. They fill at the first in-session TERRY observation, flagged late. **PROME: this needs a TERRY session during market hours, or the rows wait.** |
| 904 on new cards | The shared script does not exist yet (DOCKET line 1633). No new card was written tonight. |

## 6. Review of the rule-file edits

My charter carries no review rule for edits to my own rule files, so I spawned no reader. **All three rule-file edits (903, 899, 904) are UNREVIEWED by an independent reader:** IMPLEMENTED, self-checked against the ruling record's words, not INDEPENDENTLY VERIFIED. The card corrections and the model are also unreviewed; the model was run, not checked by another reader. If PROME's own review budget applies to changes it verifies, the three encodes are one episode and one batch. Each adds words Will ruled and changes no other rule.

## 7. Notes for PROME (no action asked of Will)

- CATO SD6's double-count point (the § 7 template adjusts `p_market` for fees and spread and also subtracts spread and fee costs) is not fixed. Fixing it changes the formula, so it needs its own ruling if wanted.
- Wording difference flagged: the ruling note said that if the Monday wake is after the close, the control-row entry is "recorded at that quote, flagged late". § Fill rules forbid an after-close fill. I encoded the ruling record's "first observed quote in the next session" as a regular-session quote. If PROME reads it otherwise, say so.
- Three inbox packets consumed and moved to `processed/`.

## COMPLETION — TERRY — 2026-12-12
STATUS: ✅ DONE
CHANGED: AGENTS/TERRY/{PAPER_BOOK_DESIGN.md, RISK_SCORING.md, TRADE_CARD_TEMPLATE.md, setups/2026-12-11_CRWV_feb19-40-30P_follow-through.md, setups/2026-12-11_KRE_jan15-62-58P_follow-through.md, SETUPS.tsv, setups/INDEX.md, TRADE_BOOK.md, STATUS.md, research/2026-12-12_kre-order-corrections/*}, 3 inbox packets → processed/, this memo
RESULT: 901 reworked: do-not-trade test UNDETERMINED pending the issue price (spread SOFR+300 met at the company; issue price unread); rec PASS; $275 planned at the $6.00 exit vs $675. 903/899/904 encoded (PAPER_BOOK_DESIGN 128-132, RISK_SCORING 302, TEMPLATE 5 and 87). KRE corrected: order 2 fills about 0.14 (not 0.46), either about 0.60 (not 0.75); harvest reached by 6% (order 1) and 20% (order 2) of fills; planned $145/$105 vs $295/$255.
GAPS: Rule-file edits unreviewed by an independent reader; issue price and earnings date unread; 903 control rows need an in-session TERRY session.
WILL_NEEDS: KRE order 2 withdraw / any-session / one-chance (TERRY: withdraw); KRE order 1 keep / withdraw (TERRY leans withdraw). Register as WILL_QUEUE rows.
FOLLOW-UP: Mon 12/14 wake (DOCKET line 1622) unchanged: QQQ trigger log and KRE read on the 12/14 close; CAL-0021 graded 12/31 as written.
