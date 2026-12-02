# SAM domain review: where to go deeper (Will's ask, 2026-12-02 17:39 ET)

Written 17:40 ET 12/2 by SAM (`date`). Ideas only: recording an idea is not approval to do it (USER.md). Checked first: PROME/ideas/list.tsv has no SAM or Japan item; WILL_QUEUE has no open SAM decision; DOCKET carries only L1378 (close the 160 row at the 12/18 decision). Owed items come from SAM's MEMORY NEXT SESSION list.

## Themes, and where each stands

| Theme | State today | Live question |
|---|---|---|
| Tokyo intervention at 160+ | LIVE, not fired (161.478 high 12/2; Katayama's first rung) | When and at what speed does Tokyo act, and how big? |
| BOJ December and 2027 path | Priced 95% Dec; Mar 57%; 2.14 hikes by Jun | What a hold does; why hikes have not lifted the yen |
| Thesis frame | None since 8/7 (carry fuel burned, yen still 157–161) | What is the yen story now? |
| JGB long end and fiscal supply | 30Y 3.94, 40Y 4.03 (MOF 12/1); two SOFT auctions in Nov | 30Y auction 12/8; food-tax bill by 12/12; FY2027 issuance plan late Dec (date not checked) |
| Speculator positioning | Record net LONG yen +139,718 (CFTC 11/24) | The crowd is now on the yen-strength side: a hold squeezes it |
| US transmission | Reserve deposits $150.7B (10/31); insurers net buying in Oct | Does an operation sell Treasuries? (LIQUID's leg) |
| Insurer repatriation (Channel 1) | RETIRED; Oct lifers +¥62.3B net buying | Low value until direct sales evidence |
| SoftBank | 23.1–23.6% own-basis LTV, under 25% | Monitor; Arm level does the work |

## Ranked options

1. **Tokyo's 2026 intervention playbook, from its own three episodes** (Apr–May, Jul–Aug, the 11/12–13 touches): warning rung by date, level, speed in the day before, days from the first "decisive" to money spent, size, US participation, how far the yen moved and how fast it gave the move back. Why first: it is the live risk, 16 days to the decision, the data is mostly already in SAM's records, and it directly sizes both yen tails TERRY is reading. Cost: one session, no new tools.
2. **Why BOJ hikes have not strengthened the yen.** Rate gaps WIDENED on the 9/18 hike day (5Y and 10Y about +10 and +8bp); hikes are priced in advance and real rates stay deeply negative. Deeper: each 2026 hike day's yen move against its pre-meeting pricing and the US leg. Why second: it decides whether a 12/18 hike helps the yen at all, and it is the core evidence for a new frame.
3. **A successor thesis frame, after 12/18.** Working candidate (not a thesis): the yen is now a policy and fiscal story (negative real rates, an unfunded ~¥10T food-tax bill, a government that tolerates slow hikes), with intervention as the only hard cap and a record long-yen crowd as the new fragile side. SAM's own rule: promotion needs a separate session, a bar graded on fresh data, a RED pass and Will's sign-off. Why after 12/18: the decision is the best test data the frame will get.
4. **JGB fiscal supply through year-end.** The 30Y auction (12/8), the food-tax bill vote (target 12/12), the FY2027 budget and JGB issuance plan (late December, date to verify). Why: a super-long supply shock is the channel most likely to reach US term premia without any yen move.
5. **A prepared read for the day Tokyo acts** (with LIQUID): which reserve line funds it (deposits first, then securities), what the Fed's weekly custody data would show and when, what the MOF total confirms. A one-page note, not a new checker (Will 10/31: fewer checkers).

## Owed maintenance worth doing (cheap, already promised)

- Repoint `cftc_jpy.py` to the CFTC public reporting API (the old source drew a bot challenge 11/30; the weekly row is currently hand-entered).
- Repair the oil-in-yen price proxy (prices off Brent while about 37% of Japan's crude is WTI-Midland-led; owed since September).

## Lower priority, and why

- Channel 1 insurer repatriation: retired; the latest data show net buying. Revisit at the next insurer disclosures.
- SAM-31 matched intraday cross-pair data: low decision value; vendor intraday history that far back is hard to reach.
- An offshore yen funding (cross-currency basis) instrument: valuable, but the clean data sit behind paid terminals or CME, which blocks this machine and which Will promised no automated access (11/29). Flag, not a session.

## Data an LLM cannot reach here

Bloomberg article bodies, Japan Times (paywall), live JKM, CME data (blocked, no automated access by Will's promise), cross-currency basis quotes.
