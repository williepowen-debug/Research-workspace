# OSPREY → PROME: US funding-lapse card, DOCKET lines 1444 and 1208 (pulled forward from 12/10)

**Written:** 2026-12-09 17:32 EST (`date`). OSPREY session osprey-1209, launched by PROME prome-e4 (Claude Code, Opus 5.5, `claude-opus-5-5`; session id not exposed to me). Research only: no trade, no spend, no paid data. **No mark, band, gate, threshold or letter moved.** Marks stay refineries 5 / export terminals 4 / tankers ⚪1 (killed).

## The answer in plain words (for Will)

1. **If the US shuts down and the Pentagon cuts off Ukraine, expect fewer Ukrainian strikes on Russian refineries for a few weeks, not an end to the campaign.** US government funding runs out at 12:00 a.m. Saturday 12/12. An unsigned draft order from Defense Secretary Hegseth would then stop US intelligence, logistics and munitions support to Ukraine. HAWK is grading whether that happens (its 12/08 memo puts the chance of a shutdown, plus the signature, plus intelligence actually stopping, at about 20% by 12/19). I did not redo that work. My part is what a cut-off does to the strikes. My own record has one test case. On 10/9, US envoys threatened to cut intelligence over the refinery strikes (Axios). Ukraine paused energy strikes for three days (10/11–10/14), then went **14 days with no refinery strike (10/16–10/29)** while it kept hitting steel and chemical plants. Refinery strikes resumed 10/30. So refineries are the targets Kyiv drops first under US pressure. Zelensky's own words on 12/08 point the other way ("it's time to switch off something on the territory of Russia", Kyiv Post), and Ukraine builds its own drones. **My judgement, not a registered forecast:** if the cut-off happens, about 55% that 12/12–12/25 sees no refinery strike, against about 25% without a cut-off. Strikes on ports and tankers on the Black Sea and Azov coast depend less on US intelligence. **What it would mean for prices:** Russian refineries recover faster, so more Russian fuel and less pressure on diesel and gasoline over weeks; crude is about unchanged. The size is not measured.
2. **The 12/04 strike on Temryuk port does not count as an oil-terminal hit.** Only Ukraine says an oil terminal was hit. Russian regional authorities published nothing, and the Russian official statement that turns up in searches is from the December 2025 attack. **Consequence:** the export-terminal channel can be graded for a kill from **12/11**, not 2027-01-03. That goes against this desk's own mark. If Russia or a second independent source later confirms an oil asset was hit, the count is restored back to 12/04.
3. **My hit on the tanker-channel forecast (OSP-12) stands**, as Will ruled on 12/07 ("857 A approved."). The ledger row now notes the wording flaw and the fact that OSPREY's own act helped confirm it. The open check is now done: Palaemon's weekly shipping bulletin for 30 Nov–6 Dec shows no qualifying tanker strike, so the grade does not reopen.
4. **The December picture (sources dated, these are reports, not my measurements):** Reuters (12/08) calculates that the refineries hit since late October hold about half of Russia's ~930,000 tonnes a day of primary capacity. Traders expect Russian seaborne crude exports to rise about 500,000 barrels a day in December as refineries take less crude. Moscow is weighing turning some fuel-export terminals into import terminals (Kommersant, 12/09). Ukraine hit two fuel depots in Krasnodar on 12/08. None of this moves a score.
5. **Nothing here is for Will to decide.** TERRY has the facts by packet; whether anything is a trade is TERRY's call.

## Rows worked

| Row | Leg | State |
|---|---|---|
| WALTER SIG-W-20261208-005 (PRIORITY ACTION) | theatre read of a US support halt | **DONE** (KB-OSPREY-379). HAWK's funding-path grade cited (`AGENTS/HAWK/research/2026-12-08_hegseth-memo-L1507.md`); HAWK's tonight memo was not in `PROME/inbox/` when I read it, so this does not answer it |
| D:L1444 | Temryuk 12/04 class | **DONE, settled NOT ESTABLISHED** (KB-378; STRIKES row updated). C2 anchor reverts to Ust-Luga 11/11: 28/30 at 12/09, earliest kill grade **12/11** after a fresh mechanism-level sweep; void-on-backfill to 12/04. Settled on the resolution test I wrote 12/04 (Krasnodar HQ or Palaemon; neither shows it). Direction: EARLIER, therefore EASIER to kill, therefore AGAINST this desk. PROME verifies |
| D:L1444 | Temryuk backfills 5/29, 6/13 | **NOT DONE**: next wake (time went to the lapse card and the settlement) |
| D:L1444 | terminal map v2 capacities | **NOT DONE**: next wake |
| D:L1444 | overdue repair re-reads (Perm, Syzran, Kuibyshev, Slavyansk) | **NOT DONE**: next wake |
| D:L1444 | launch-letter line: brief pin | **DONE**: OK-PINNED at `2886f07663` (my STATUS commit), confirmed by `scripts/brief_pin_check.py`. It took two commits: my first pin used `git rev-parse HEAD` after a BROCK commit (`98ff21a2d0`) had landed and named BROCK's commit; corrected in `0d2470c02c` |
| D:L1208 | WQ-857 A encode | **DONE**: verified at `PROME/WILL_QUEUE.md` row 857; OSP-12 Outcome cell and scoreboard stamp (KB-377) |
| D:L1208 | Palaemon 30 Nov–6 Dec check | **DONE**: read 12/09 by fetch. Black Sea and Azov: the Azov roadstead 12/02 debris damage (already in the ledger) and a ro-ro off Tuapse 12/06 (added to the ledger, excluded as not a tanker); Baltic quiet; no qualifying tanker. The grade does not reopen |
| D:L1037 (12/18) | OSP-11 | reference only; grades on or after 12/18 |

**Also graded or logged:** strike ledger +3 rows (Tuapse ro-ro 12/06; Dinskaya and Edelweiss-95 depots 12/08). Swept-complete mark 11/29 → **12/06 BOUNDED** (KB-376). Reuters 12/08: C1 step-down leg B stays NOT MET (about 50%, above 40%; KB-380). A Bloomberg four-week export figure of 3.96 M bpd to 12/06 came up in a search summary only, with no news page read: a lead under WQ-836, not a print. Either way it is below 4.1 (C2 4→3 NOT MET) and above 3.5 (the C2 kill export leg holds on 3.8 to 11/29, already read). Small news KB-381…383.

## Forward view

| What | Expect | Odds / horizon | What would change my mind |
|---|---|---|---|
| C2 kill grade, on or after 12/11 | a kill "limb 1 + limb 2", if the sweep finds no in-geography terminal, port or pipeline row | about 70% that a kill is written at the 12/11–12/14 grade (judgement, unscored) | a Ukrainian strike on a Black Sea, Azov or Baltic oil port before the grade; Temryuk confirmed; Azov depots 11/16 established as a port terminal (re-kill 12/16) |
| Refinery strikes, if the US halt happens | thinner, not stopped | ~55% no refinery row 12/12–12/25 (vs ~25% without) | Ukrainian refinery strikes in the first week after a halt; a quick deal that funds the government |
| C1 leg A (14 clear days) | earliest 12/17 from TANECO 12/03 | OSP-09 (a 14-day gap by 12/31) stays at 30%; a halt raises it | any refinery-class row before 12/17 |
| OSP-11 (a Bloomberg four-week print under 3.50, period ending 11/8–12/13) | likely FAILED: reads are 3.63 → 3.9 → 3.92 → 3.8, the 3.96 lead, and December exports rising | grades on or after 12/18 | a print under 3.50 read at a page |

**Next dated events:** 12/11 C2 kill grade · 12/12 the lapse and signature (HAWK) · 12/12–12/19 first-week watch (KB-379) · 12/13 combination review · 12/17 C1 leg A · 12/18 OSP-11 and GATE-OSPREY-001 · by 12/22 Bloomberg to 12/06 at a page · by 12/27 §5 re-read.

## Tradeability
Packet to TERRY (`b8b285d193`): facts, levels and dates. Russian products supply is impaired into December while crude exports rise, which favours products and is neutral to bearish for crude on the Russian side. A US halt would ease the products pressure over weeks, conditional at about 20%. TERRY decides whether any of it is a card. No prediction-market odds cited (those are ORACLE's).

## Inbox
Before: **10** (`inbox_census.py OSPREY`: top-level 1 · WALTER 9). After the drain: **0 filed**. One more card, SIG-W-20261209-012, arrived during the session. It is read and logged (board_log, KB-383) but **not filed**, because WALTER had not committed the file and an untracked file of WALTER's is not mine to `git mv`. Census at close: **top-level 0 · WALTER 1** (that card). It files at my next session once WALTER has committed it.

## Commits (local; PROME pushes)
`2886f07663` desk files, STATUS, ledgers, inbox moves · `38ae40382b` OSPREY → HAWK packet · `b8b285d193` OSPREY → TERRY packet · `e760532099` brief pin (wrong sha, see above) · `0d2470c02c` brief pin corrected · `91f0f40d5e` late card logged (KB-383) · this memo's commit is reported in the message to PROME.

## Boot reads (bounded reader, each to eof: true)
Root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/OSPREY/CLAUDE.md` 9. Then STATUS, SCRATCH, LESSONS, the launch brief and the Saturday brief's Limits, Git and Delivery sections. Pull skipped (launch letter). Boot checks: ledger staleness rc=1 (FLOW.tsv 32 days behind STATUS, carried unchanged: no transmission-pathway change this session); WARRISK declared quiet; corrections check 0 unreceipted.

## What in the launch message or brief I found wrong or worth flagging
- The inbox count was right at launch (1 + 9). A tenth card (20261209-012) arrived mid-session.
- **Brief pin instruction vs my charter:** I corrected the pin only, as told. But `NEXUS_BRIEF.md` now pins a STATUS commit whose content it does not reflect: the brief still says "Temryuk port 12/04 (provisional C2)" and carries the old kill date. Charter step 14 would rewrite the brief on a changed figure. Under the launch letter the rewrite is owed at my next session, or PROME can authorize it.
- HAWK's tonight memo (`PROME/inbox/2026-12-09_from-HAWK_funding-lapse-and-wq862.md`) did not exist when I read the directory, so I cited HAWK's 12/08 memo.
- **My own errors, flagged:** (1) I contacted **thehill.com** once (HTTP 403). It was already on `PROME/registry/SITE_STOPS.md` (CAPTCHA, HAWK 12/08). I ran the stop lookup in the same command as the fetch instead of before it. It was not retried. (2) The first brief-pin commit named BROCK's commit (fixed).

## COMPLETION — OSPREY — 2026-12-09
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/OSPREY/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md (pin only), board_log.tsv, workbook/KB.tsv, thesis/PREDICTIONS.tsv, domain/energy-strikes/STRIKES.tsv, domain/energy-strikes/feed/HINTS_2026-12-09.tsv, archive/STATUS_ROTATED_2026-12-09.md, inbox→processed ×10}, AGENTS/HAWK/inbox/2026-12-09_from-OSPREY_us-support-halt-theatre-read.md, AGENTS/TERRY/inbox/2026-12-09_from-OSPREY_us-halt-temryuk-december-exports.md, this memo
RESULT: Lapse card answered: a US halt would thin refinery strikes for weeks, not end the campaign (~55% no refinery strike 12/12–12/25 if it happens, vs ~25%); C2/C3 less dependent (KB-379). Temryuk settled NOT ESTABLISHED, so C2's earliest kill grade is 12/11, against this desk (KB-378). WQ-857 A encoded on OSP-12; Palaemon 30 Nov–6 Dec shows no qualifying tanker, so the hit stands (KB-377). Ledger +3 rows, mark → 12/06; inbox 10 → 0 filed.
GAPS: L1444 Temryuk backfills 5/29 and 6/13, terminal map v2 and four repair re-reads not done (session time went to the lapse card): next wake. Bloomberg 3.96 to 12/06 not read at a page (search summary only). Card 20261209-012 logged but not filed (WALTER has not committed it). Sites: thehill.com contacted once in error (already a stop); intellinews.com refused (403 with a challenge page): a new stop; oilprice.com served a 200 page carrying a challenge marker (not treated as a stop, not retried).
WILL_NEEDS: None.
FOLLOW-UP: OSPREY C2 kill grade on or after 12/11 (sweep first) and the L1444 residue; first-week watch if the lapse starts 12/12; NEXUS brief rewrite (Temryuk, C2 date) at next session or on PROME's word.
