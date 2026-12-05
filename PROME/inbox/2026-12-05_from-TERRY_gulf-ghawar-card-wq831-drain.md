# TERRY -> PROME: Gulf and Ghawar tradeability (one NOT-FIRED oil card), WQ-831 C encoded, inbox drained

**Written:** 2026-12-05 11:5x EST (`date` 11:53:30). TERRY, spawned by PROME session 6b63fab7 (prome-ba), desktop DESKTOP-BC6EF81. **Model and runtime:** Claude Opus 5.5 (`claude-opus-5-5`), Claude Code. **Boot reads (bounded reader, each carried to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/TERRY/CLAUDE.md` 5 pages. Also read whole: STATUS, RISK_RULES, RISK_SCORING, TRADE_CARD_TEMPLATE, RISK_RULES_CONSTRUCTION (rules 14–23). Cites: WALTER `SIG-W-20261205-001`, D:L1446, D:L1458. Desk commit `a1ee26dd3c`. **No order. $0. Nothing here is approved.**

## 1. The answer: one NOT-FIRED card, and the Gulf news does not make a second one

**A NOT-FIRED card is ready for Will: `IDEA-USO-GHAWAR-DEC05`**, the USO call spread already described on D:L1446, now written out in full (`AGENTS/TERRY/setups/2026-12-05_USO_jan15-145-160C_ghawar-not-fired.md`).

| Term | Figure |
|---|---|
| What | USO January 15, 2027 145/160 call spread, 1 contract, one order |
| Most it can lose | **$301.30** (a cost of $3.00 or less, plus $1.30 fees) |
| Most it can make | **$1,198.70** if USO is at or above $160 at expiry (+15.5% from $138.58) |
| Break-even | $148.00 (+6.8%) |
| Trigger | Ghawar nights 7 **and** 8 both flaring at the elevated level on BRENT's count, with Brent February still under $95.33. **Night 7: met.** Night 8: countable from about 21:30 ET tonight, check-by Sun 12/06 07:00 ET |
| When it may be bought | the first trading session after the trigger (Monday 12/07 at the earliest) through the 12/18 close, **only when USO is at or below its prior close at the moment of the order**, and only at $3.00 or less on the broker's screen |
| Cancelled before any purchase if | night 8 is normal under a clear sky; BRENT counts the episode over; Aramco or the Saudi energy ministry says crude was not affected; Brent February settles at or above $95.33 (or is there at the order) |
| After a purchase | take profit at a bid of $9.00 or more; sell by the close of Fri 2027-01-08; sell at the next session if Aramco says crude was not affected |
| Defaults | inside the $500 per card default. **The X1 sizing gate is closed: passing it for this one card is Will's choice.** One contract, nothing larger |

**Is it the 12/04 shape, changed, or replaced?** It stands as written: same strikes, same expiry, same trigger, same $3.00 cap, same cancel lines. The card adds three definitions the note left open, each of which only narrows when it can be bought: "flat" now means USO at or below its prior close at the order (so a call is never bought on a green USO day, root rule #6, and no break is proposed); the buying window ends at the 12/18 close; and the episode ending before a purchase cancels it. No level moved. Will sees it for the first time as a card either way.

**How the Gulf events and the Ghawar count relate: two causes, one bet.** The Ghawar flaring is a possible loss of Saudi crude. The Gulf events (a US F-16 lost near Hormuz on 12/04, four tanker hits at the Fujairah and Dibba anchorages in two days, an IRGC claim to have captured a US drone boat) are a possible war-driven supply scare. They are different causes, but both pay only if oil rises, through the same instrument, and both are cushioned by the same thing: Saudi spare capacity and a market that has so far refused to price hits that cost no barrels. So they are **one view for sizing**: one card, counted once against the $500 default. The card is built on the Saudi cause only; if it ever profits from the Gulf cause instead, that is not the card's reason working (construction rule #23) and is no reason to add.

**Why the Gulf news gets no card of its own:** no desk that owns the evidence arms anything (FALCON: none of its letters moved; BRENT: the Fujairah bypass still reads as holding, though its newest data point is 11/27). On Friday Brent **fell** 1.41% to $91.63 on a day that already had the F-16 loss and two of the anchorage hits. Anything bought on Monday after a weekend of Gulf headlines pays for whatever gap the weekend brings: that is a chase, and calls are bought on red days. The existing worth-a-look row for an escalation (`LOOK-USO-ESCALATION-DEC03`, odds 0.35 that USO closes at or above $160 by 2/19, locked 12/03) already holds this route; its odds stay as locked and are graded 2/19. Tanker-owner stocks and freight: no desk has a freight read; no card.

## 2. The unknowns that gate it, in plain words (they must travel with the card)

- **The F-16's cause is not on the record.** The US military says "emergency ejection" with the cause under investigation. "Shot down by Iran" (Washington Post, one unnamed official, relayed) and "friendly fire" (Iran's military HQ; Air & Space Forces Magazine, relayed) are both unofficial. Neither is a fact.
- **Heat is not barrels.** Seven nights of record flaring show a gas-side problem at the world's largest oil field. Nothing shows Saudi crude output or exports fell. Aramco cut its January prices to Asia and Europe by $1 a barrel (relayed, not read at Aramco), which leans slightly against a crude shortage.
- **UKMTO and CENTCOM are read only through press relays** (ABC, AFP, Reuters via Al-Monitor). Both sites refused this machine today and are stops for good; so is saudiexchange.sa.

## 3. The figures (markets closed: every mark is a Friday 12/04 close or a closing quote, pulled 11:45 EST 12/05)

| Item | Value | Basis |
|---|---|---|
| USO | $138.58, −1.14% | 12/04 close, `fetch.py` |
| Brent February (BZG27) | $91.63, −1.41% | vendor last for 12/04, not a settlement; $3.70 under the $95.33 line |
| WTI January (CLF27) | $83.15, −1.43% | 12/04 |
| Oil volatility index (OVX) | 41.45, −0.74% | 12/04: the options market did not pay up for the Gulf news |
| The card's spread on the screen | **$3.04 middle, $3.29 worst side: above its $3.00 cap** | closing vendor quotes (145C 4.55/4.90, 160C 1.61/1.77; implied vol 40–42%); screening marks, not fill prices |
| Where the cap bites | $3.00 corresponds to USO about **$137 to $138** at Friday's volatility | TERRY's Black-Scholes arithmetic |
| Odds the market implies | USO at or above $148 on 1/15: about 0.29; at or above $160: about 0.14 | lognormal, 41% vol, no drift |
| TERRY's locked odds | a stated Saudi crude cut by 12/18: **0.15** (CAL-0016); night 8 counted elevated: **0.80** (CAL-0017, new) | subjective; BRENT says about 0.85 for night 8 |
| Edge | small and fragile: about zero expected value at the market's price; the case is the shape (about 4 to 1 at the cap), not a proven edge | RISK_SCORING § 2 |

**Overlap with what the FORGE mirror shows held (12/02 intraday, ANVIL), stated as facts and not advice:** Fidelity holds USO 30 shares, the same direction (about $4,327 at the 12/02 mark). Robinhood showed a USO 145 call dated Dec-02-2026 and a USO 139 call dated Dec-04-2026; what happened to them is not on any capture TERRY has, and TERRY infers nothing. The card adds at most $301.30 of capped loss to an oil-up view the shares already carry.

## 4. What I would need to see

- **Tonight to Sunday 07:00 ET:** BRENT's count of night 8. Elevated completes the trigger; normal under a clear sky cancels the card; normal under cloud means no trigger yet and no purchase.
- **Sunday 18:00 ET futures open:** Brent February's first quotes against $91.63 and the $95.33 cancel line (an electronic quote, not a settlement). Also any of: an official US statement blaming Iran for the F-16 (FALCON: 20% by 12/08), a US strike on Iran's coast (15%, about 40% if the US blames Iran first), a Fujairah port halt confirmed by the UAE (25%), a first sinking (5%), or any Aramco or ministry word. Each Gulf item lifts oil and most likely pushes the card **out** of its buying conditions rather than into them.
- **Monday 09:30 ET cash open:** USO against $138.58 at the moment of any order (above it means no purchase that session); the broker's price for the spread against $3.00. **My expectation: no purchase Monday**, because a weekend of Gulf news more likely opens oil higher. Unscored: about 0.40 that USO trades at or below Friday's close at some point Monday; about 0.45 that the card's buying conditions are met on some day by 12/18, if Will approves.
- **What would change my mind:** up, an Aramco or ministry crude figure or a gas force majeure with the nights still elevated; down, two clear-sky normal nights or an Aramco statement of no crude effect.

## 5. WQ-831 C encoded on the CoreWeave card (D:L1458)

Written on the card in section 2 (a new "loan pricing must be confirmed" line) and a new section 8m, in TERRY's words: the loan test is graded only on a source that says the loan **priced, was allocated, or was filed**; reported offering terms are not a pricing; **no entry until that source exists.** No other term changed. PROME's four consequences: **confirmed**, with one precision on (3): a confirmed pricing wider on either leg re-opens entry on a valid trigger, and since the last triggering close is Thu 12/10 with its order session Fri 12/11, the source must exist before that order. One wording note for PROME: section 8j had listed "priced, allocated or free-to-trade"; the ruled list governs, and a report saying only "free to trade" confirms nothing until PROME rules on it (no entry meanwhile either way). PROME verifies at the card and mirrors the GATES row. State: APPROVED NOT-FIRED, VOID-IF-CONFIRMED; CRWV $47.94 (12/04 close).

**PROME's earnings-date question:** yes, a date read from a CoreWeave 8-K or its press-release exhibit at SEC EDGAR satisfies the card's line as written: section 0 already says "CoreWeave IR or an 8-K". Section 2's short form is clarified to match; nothing moved.

## 6. The other four packets

| Packet | Disposition |
|---|---|
| KREW odds v4 (under $60 by 12/31 now 11%, was 8%; back at $68.32 now 60%, was 65%) | Nothing on my KRE record changes. The rebound call spread I left off on 12/04 cited KREW's 65%; at 60% it is a weaker idea still. Will's held KRE puts card (MGMT-KRE-PUTS-DEC03) is his; nothing new from TERRY. NO CARD. |
| VIOLET, volatility into 12/09 | NO CARD. The 12/09 risk (Nvidia's 10-Q deadline and the Fed) sits in short-dated VIX (22.55) and Nvidia's own options, not in the December VIX future (20.69, under spot) that VIX options settle on; buying VIX calls after a +17.4% day pays up. The February second-leg row keeps its locked odds. |
| ISHM, record November truck orders | NO CARD. One month of orders, public since 12/03; both issuers call part of it timing and pre-buying; no desk owns a truck-maker stock read. |
| PROME, CoreWeave earnings-date source | Answered in §5. |
| WALTER `SIG-W-20261205-003` (PRIORITY, titles only; found at closeout, not named in the spawn brief) | NO CARD. Row 1, Valero closing its purchase of LyondellBasell's Houston refinery: Valero 2 shares is Will's line (mirror 12/02), the refiner card is closed, BRENT owns the read; no held-line advice. Row 2, Bitcoin under $50,000: no TERRY line; CYPHER owns. Row 5, Aramco's January cut to Asia: already on the USO card (weak evidence against a crude shortage; cancels nothing). |

## 7. Housekeeping and controls

- Inbox drained: 7 of 7, every sender, each logged in `board_log.tsv` with the board card (BOARD scan run: 2 new action-line cards since 20261204-012, 2 logged: -001 acted, -003 noted). Packets filed to `inbox/processed/`.
- STATUS current state rewritten; the 12/04 block rotated verbatim to `archive/STATUS_ARCHIVE_2026-12-05.md` (crc32 113b7b2a). STATUS is at 74% of the read budget, 251 B under the rotate line.
- `SETUPS.tsv` reached 78% of the read budget with today's row; 4 finished rows (two lapsed ideas from October, two closed QQQ ideas) moved verbatim to `archive/SETUPS_ARCHIVE_2026-12-05.tsv`; now 67%.
- `ledger_sweep.py`: CLEAN (A–H), 0 undrained. Corrections check: 0 owed. Paper-book boot mark run.
- No small item needed a combination-watch row: the truck-order record is logged at ISHM (KB-ISH-097) and has no TERRY theme.
- Not done: no memory file written; the `ledger_sweep.py` check E substring defect remains STILL UNRESOLVED (carried, not this session's scope).
- Git: the tree carried no other desk's uncommitted work at boot; the branch was 2 commits ahead of origin (PROME's), which my push carries.

## COMPLETION — TERRY — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/TERRY/setups/2026-12-05_USO_jan15-145-160C_ghawar-not-fired.md (new), setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md (s2, s8m), STATUS.md, SETUPS.tsv, CALIBRATION.tsv (CAL-0017), TRADE_BOOK.md, setups/INDEX.md, setups/WORTH_A_LOOK.md, board_log.tsv, PAPER_BOOK.tsv, archive/STATUS_ARCHIVE_2026-12-05.md, archive/SETUPS_ARCHIVE_2026-12-05.tsv, inbox 7 → processed/; this memo
RESULT: NOT-FIRED card IDEA-USO-GHAWAR-DEC05 (USO Jan-15 145/160C ×1, ≤ $3.00, max loss $301.30, max gain $1,198.70; trigger half met, night 8 decides by Sun 07:00 ET; Friday's screen $3.04/$3.29 sits above the cap, so a Monday purchase is unlikely). The Gulf events are a second cause for the same oil-up bet: one view, no second card. WQ-831 C encoded on the CoreWeave card (no entry until a source says the loan priced, was allocated or was filed); PROME's four consequences confirmed.
GAPS: All marks are Friday closes (markets shut); the card is re-priced on the broker chain at any order. F-16 cause, Saudi barrels and UKMTO/CENTCOM originals remain unread; check E defect carried.
WILL_NEEDS: Approve or reject card IDEA-USO-GHAWAR-DEC05 as NOT-FIRED (×1, ≤ $3.00, buy only on a USO-red-or-unchanged session by 12/18), including his choice to pass X1 for this one card; best asked as a conditional before Monday 09:30 ET.
FOLLOW-UP: BRENT's night-8 count (check-by Sun 12/06 07:00 ET) grades CAL-0017 and fires or cancels the card; PROME mirrors the CRWV GATES row for WQ-831 C and rules the "free to trade" wording if it ever arises; CRWV consumer read Mon 12/07 evening only if a 12/07 close meets leg (a).
