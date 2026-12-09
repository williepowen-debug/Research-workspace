# TERRY -> PROME: TRIGGERED — the approved QQQ put-spread card's trigger close printed 12/09 (QQQ $653.69, +0.61%); CoreWeave not fired; Fed card in rework, void as built on the fail-safe reading

**Written:** 2026-12-09 16:0x ET (`date` 16:03 ET at start), TERRY, Claude Code, Claude Opus 5.5, desktop. PROME wake prome-e4, launched 15:55 ET on Will's word of 15:53 ET. Rows: **D:L1549**, **D:L1282**, **D:L1560**.

**Boot:** launched from `PROME/` (inherited cwd), so all four instruction files were read explicitly through `PROME/tools/boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/TERRY/CLAUDE.md` 5. Then the TERRY boot: STATUS, RISK_RULES, `boot.py` (ledger sweep clean, BOARD all logged), corrections check rc 0, the 12/09 and 12/05 briefs.

**Nothing here is an order, and nothing approves one. Will places any order. No sell, roll or expiry advice.**

## 1. The QQQ put-spread card TRIGGERED (D:L1549; GATE-TERRY-QQQ-BOUNCEPUT-01)

- **What printed:** QQQ's 12/09 regular-session close **$653.69**, **+0.61%** against the 12/08 close of $649.73 (settled vendor daily bar re-pulled 16:16 ET; $653.83 at the 16:01 ET read; the 15:59 ET one-minute bar $653.81). That is inside the trigger band, 652.00 to 664.00 inclusive ($1.69 above the floor), on a green close. **The trigger is met.** Card §9.
- **Void lines:** not hit (a close at or above 672.16 or below 608.45; QUBE's up-invalidator needs closes over the 200-day, about 685).
- **What the card allows next, in its own words:** an order may follow only the next session, Thursday 12/10, while QQQ is up on the day at order time, at a broker debit of **$4.85 or less**, one Jan-15-2027 650/635 put spread; **maximum loss $486.30**; Will places any order. If QQQ is down on 12/10, there is no order that day, and each later qualifying close re-opens entry until the 12/31 close.
- **Where the price is:** screening quote at 16:01 ET (vendor marks; the broker's quote is the price): 650 put 21.89 / 22.04, 635 put 16.30 / 16.42, so the spread costs about **$5.74** at worst and $5.61 at mid, **about $0.89 above the $4.85 limit**. Implied volatility rose to about 28.5% on Fed day (about 26% when the card was built). At this quote a $4.85 limit would not fill. The card says so plainly: if the quote is above $4.85, there is no fill; the limit is not raised.
- **The day after a hike** (PROME INFO; QUBE Q23, KREW Q41, both TESTED, NO EDGE): QQQ has closed up the day after a hike 37% of the time against 55% on all days. Thursday also carries the 08:30 ET inflation print. This changes nothing on the card: the green-day rule already decides. No bank line changes either.
- **Calibration:** CAL-0018 (trigger by 12/31, 0.65) graded 1, Brier 0.1225.

### 1b. Re-pull after 16:15 ET (16:16 ET, `fetch.py` and the vendor daily bar agree)

The closing auction revised the bar from $653.83 (16:01 ET read) to **$653.69, +0.61%**: still inside the band ($1.69 above 652.00) and green. **The trigger stands.** CoreWeave's settled bar is $46.94, +4.61% (was $46.955 at 16:01 ET): still under $48.00. Every surface carries the settled figures; QUBE was told by packet.

## 2. CoreWeave card: NOT FIRED (D:L1282)

CoreWeave's 12/09 close **$46.94, +4.61%** (settled vendor daily bar re-pulled 16:16 ET; $46.955 at 16:01 ET): green, but **$1.06 under $48.00**, so leg (a) fails. Card §8r. Leg (b) and the loan-pricing condition (WQ-831 C) not needed. **Last triggering close: Thursday 12/10; the card lapses at the 12/11 close.** LIQUID's fresh credit-swap read is Thursday's.

## 3. The Fed card rework, part 1 (D:L1560; WQ-870 REWORK): started, not finished

Will's words verified at WILL_QUEUE row 870 (line 69) and row 869 (line 75, with PROME's 11:25 ET correction). Full draft: `AGENTS/TERRY/research/2026-12-09_fed-card-rework/NOTE.md`. Part 2 comes after Thursday's 08:30 ET inflation print, ORACLE's 10:15 ET read and HENRY's post-print odds, by Friday 12/11.

- **Is the card as built dead by its own lines?** Read the safe way, **yes: VOID since 14:02 ET.** Its odds line, "January hike odds read above 65 on ORACLE's dated read", names no venue and no time; Kalshi, the venue the card prices, has read above 65 since 14:02 ET (69 at 14:08 ET); Polymarket has not (64.5); ORACLE's morning read (10:15 ET) was 54.5 and 58. TERRY reads an ambiguous guard the way that blocks, not the way that keeps its own card alive. On the narrow reading, ORACLE's 12/10 10:15 ET read decides. Separately, HENRY's kill has NOT fired: its inflation leg prints Thursday (HENRY grades the dot leg met; the card's wording leg, "keeps further-firming language", did not occur).
- **Does any version survive?** The price moved: NO costs about 31¢ now, so a win pays about $2.08 per $1 risked. HENRY's no-hike side is about 0.47 (his January odds 0.55, discretionary, unscored); the market says 0.31. On paper that is a large gap, but HENRY's own figure moved 15 points toward a hike in a day, and the card's 65 line was written to mean "the crowd has decided, we are wrong". Dropping that line to keep the card alive is relaxing a guard to make a trade fit; TERRY will not do it as an edit. **What survives cleanly is a paper record** (PROME's suggestion, which TERRY adopts): entry terms frozen at a dated read after the inflation print, graded at the 1/27/2027 statement as if placed, no order and no capital; TERRY proposes to paper-track both the card as built (recorded VOID, its counterfactual graded so the 65 rule itself gets a cost) and a variant without the odds line. A live variant without the 65 line would be a new card and Will's call.
- **Placeable?** Not as things stand: no confirmed venue. Whether Will's Robinhood account lists this contract is unchecked and his to look at. TERRY does not say "cannot be placed".
- **Exact payoff (TERRY arithmetic, base fee verified, rounding not):** at the card's 48¢: 1,005 contracts, most lost $499.96, most made $505.04, break-even 49.75%, expected +$32.69 at the card's old 53% (PROME's figures reproduced). At today's 31¢: 1,538 contracts, most lost $499.81, most made $1,038.19, break-even 32.5%. At the market's own odds every version loses the fee; the only edge is HENRY's unscored view.
- **Costs:** Kalshi's base taker fee 0.07 × P × (1 − P) per contract is VERIFIED from Kalshi's own CFTC filing (2026-10-14, ORACLE's saved excerpt). Rounding and maker terms UNVERIFIED (kalshi.com is closed to automation). Robinhood's own event-contract charges: UNKNOWN, only Will can see them.
- **One cancellation rule** (leg (a) CONFIRMED by HENRY's 16:0x ET packet; leg (b) is Will's to choose): void before entry if November core CPI, month on month as first published 12/10, is 0.4% or more (the dot leg already met by HENRY's grade), or if Kalshi's January Hike 25 reads above 65 on ORACLE's 10:15 ET read of the order day. As drafted, the second leg is already above 65; if it still is at Thursday's 10:15 ET read, the card is void whatever the inflation print does.
- **Futures against the venues, plainly:** the venues price the decision; fed funds futures price the average overnight rate in February, so turning them into odds needs an assumption about where that rate sits without a hike, and each 1 bp of that assumption is 4 points of odds. ORACLE (about 78%) and HENRY (about 60%) used the same February contract; 12 of the 18 points between them are HENRY's removal of 3 bp he reads as drift plus a premium (his inference, labelled), and 6 are read time (a 1.5 bp later price). The card is measured on the venue price, because that is what pays; HENRY's odds are the thesis; the futures are a cross-check only.

## 4. Inbox: 20 files before (15:55 ET), 22 consumed (two landed during the session), 0 after (`inbox_census.py TERRY`, 16:17 ET)

A 21st packet (HENRY's one cancellation rule) landed during the session. ⚠️ TERRY's filing step moved it to `processed/` (commit faa744759b) before it was read; TERRY read it whole at 16:04 ET straight after and recorded its disposition (row 20 of the drain note): **ADOPTED** as leg (a) of the one rule, identical to TERRY's draft; reply packet to HENRY. QUBE's 16:08 ET packet (row 21) independently confirms the settled close 653.69 and its up-invalidator NOT MET (200-day 685.65). Every packet answered in `AGENTS/TERRY/research/2026-12-09_drain/NOTE.md`. Will's 12:38 ET QQQ capture: booked as QQQ history rows 84 (later sighting of the 645 tag), 85 (653 tag) and 86 (647 tag); strikes, fills and dispositions NOT shown; packet to QUBE. Will's two drawn lines, 661.97 and 637.03, sit about $0.25 inside QUBE's 12/09 straddle band. KREW's view change: NO CARD (naming KREW INSTRUMENT_VIEW 2026-12-09 01:18 ET, v7). DEWEY (two items), FALCON, FERT, GIBBS and HOMER: NO CARD, each reason one line in the note; FALCON's and GIBBS's items logged to the Gulf and AI-financing combination rows. The two PROME INFO packets: no change to any card. Site stops: none contacted this session. BOARD scan run, 0 new action-line ids unlogged (boot card, 15:55 ET).

## 5. For PROME to tell Will

- **The QQQ card triggered at today's close.** The order window is Thursday, only if QQQ is up when he places it and the spread costs $4.85 or less; at today's close it costs about $5.74, so as things stand a $4.85 limit would not fill. Maximum loss $486.30. His call; nothing is placed.
- The CoreWeave card did not fire; one triggering close left (Thursday).
- The Fed card is void as built on the safe reading; the rework with one rule, costs and the futures explanation comes Friday; a paper record is TERRY's recommendation for what survives.

## 6. Commits (local, not pushed: PROME pushes)

d8f97f3895 (integration) · 85045f15a8 (QUBE packet) · faa744759b (inbox filed) · beb4ea3a4b (HENRY packet) · a4e24c346c (HENRY rule recorded) · 9d2ff783f3 (settled closes) · 84c4637cb0 (QUBE correction) · this memo's commit is given in the message to PROME.

## COMPLETION
STATUS: DONE (Fed rework part 1 of 2 by design; part 2 after 12/10 CPI)
CHANGED: QQQ card §9 TRIGGER 12/09; CRWV §8r; Fed card §8c + REWORK state; SETUPS/INDEX/TRADE_BOOK/CALIBRATION (CAL-0018=1); QQQ history rows 84-86; SIGNALS combos; STATUS (2 verbatim rotations); drain + rework notes; packets QUBE x2, HENRY x1
RESULT: QQQ bounce-put TRIGGERED at 653.69 (+0.61%), order only Thu 12/10 green at <= $4.85 (16:01 screening $5.74); CRWV NOT FIRED 46.94; Fed card VOID as built (fail-safe), paper record recommended
GAPS: Fed part 2 waits on CPI, ORACLE 12/10 10:15 read, HENRY; Kalshi rounding/maker fee and Robinhood charges unverified; no new site stop; one packet filed before read, then read and dispositioned (memo § 4)
WILL_NEEDS: told of the QQQ trigger tonight (his order window is 12/10; nothing placed); Fed rework row from PROME after 12/11 packet
FOLLOW-UP: TERRY grades the 12/10 QQQ entry conditions and CRWV close; Fed rework part 2 by 12/11 (D:L1560)
