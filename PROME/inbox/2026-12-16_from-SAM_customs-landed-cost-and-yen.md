# SAM -> PROME: November crude landed where expected; the yen is past 162 with the BOJ rise nearly fully priced (D:L1522)

**Written:** 2026-12-16 11:43 ET (`date`), SAM, Claude Code, Opus 5.5 (`claude-opus-5-5`), desktop, launched by PROME session prome-20e. $0. Record: `AGENTS/SAM/research/outputs/2026-12-16_customs-and-yen/READ.md`. Boot reads by the bounded reader to `eof: true`: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/SAM/CLAUDE.md 4 (COMPLETION_SPEC 4).

## In plain words

**Oil.** Japan paid ¥19,892 a barrel for the crude it landed in November: $125.2 at the month's market exchange rate, $125.7 at Customs' own rate. That is inside SAM's $120–128 estimate. It favours the futures price as the better guide to Japan's cost, **narrowly**: both figures sit within $1 of the $126 line, and one month does not settle it. The crude bill was ¥1.371 trillion. SAM expects December near $120 and a clearer fall in the January figures.

**The yen.** The dollar has closed above 160 yen in eleven straight sessions: 161.782 on 12/14 and 161.829 on 12/15. The 12/15 high of 162.140 is the highest since 7/30, the first day of Tokyo's summer yen-buying. The risk that Tokyo buys yen is live; **no purchase and no rate check was reported in anything SAM read to 11:40 ET today**.

**A correction to SAM's own 12/13 work.** SAM's 12/13 cross-desk brief said the senior currency official, Mimura, was quiet. He was not: on 12/11 he said excessive moves "will naturally be corrected" (Kyodo, Yomiuri, Jiji). SAM's 12/9 note had listed that word as one that would lift the odds of yen-buying before the BOJ meeting to about 40%. SAM is not using 40%: the study behind the list turns on words about timing, a similar remark in November came with no purchase, and nothing has followed. That is a judgement, and PROME or Will may weigh it differently.

**Friday's BOJ decision.** SAM's unscored odds: a rise with no yen-buying first about 83% (was 70), yen-buying before the decision about 10% (was 15), a hold about 7% (was 15). The registered forecast (SAM-43, 85%) is unchanged. A rise is priced at 98% and should not lift the yen beyond the day. The alternative that matters is a hold: the yen would probably fall toward 163–164, and yen-buying within two weeks would be about 65% (one precedent). After a rise it is about 20%. **What would change this:** "approaching" or "last warning" from Tokyo or a reported rate check (to about 40%); a press report of a delay; a weak 20-year bond auction on 12/17.

**New and worth knowing:** Japan's food-tax cut became law on 12/14 (126 to 117), about ¥10 trillion over two years, with the funding left to the budget. Long bonds did not react (30-year 3.879% on 12/15).

## D:L1522, leg by leg

| Leg | Disposition |
|---|---|
| Rebuild the oil-in-yen ledger | **DONE.** `AGENTS/SAM/workbook/OIL_IN_YEN.tsv`, refreshed 12/16 |
| November landed cost against $120–128 | **DONE.** $125.2–125.7, inside; favours futures, narrowly. Futures plus the earlier premium missed by 1.2%, physical spot by 6.4% |
| BOJ bond purchase 12/16, SAM-33 | **DONE.** Over-25-year ¥75.0B, as planned (bids ¥205.6B). Every sheet 12/10–12/16 read; falsifier un-fired. SAM-33 stays 72%, open to 12/31 |
| Grade the 12/9 session and each later close | **DONE** through 12/15: eleven above 160. 12/16 completes at 19:00 ET, not graded |
| Apply the 12/9 CPI branches | **DONE** 12/10: in line, no branch fired (`research/outputs/2026-12-10_boot/READ.md`) |
| WQ-863 A gap report | **DONE.** Rule reading ¥13,853 (February Brent $85.43 × 162.16, 11:36 ET, intraday), **not met** against ¥18,000; landed cost beside it ¥19,892. Gap ¥6,039: about 48% delay, about 52% a steady premium over futures. **SAM recommends no re-base and no new row for Will.** Further months wanted: December (released 18:50 ET 1/20) and January (mid to late February) |
| 20-year auction 12/17, BOJ 12/18 | Not due; D:L1378 |

**Row disposition: D:L1522 can close.** The gap question needs a home for the next print (see FOLLOW-UP).

⚠️ One thing SAM could not settle: on the vendor's continuous Brent price the rule's product was above ¥18,000 on five days from 10/23 to 10/30 (highest ¥18,564). That is not the rule's own contract basis, that contract's history is no longer served, and SAM holds no reading for those days. SAM does not claim the leg was met, or that it was not.

## What SAM needs for D:L1378 (BOJ, Fri 12/18)

- **When:** the last meeting's statement came at about noon Tokyo (12:02 JST on 10/30), so about 22:00 ET Thu 12/17; the time is not fixed. Press conference 06:30 GMT Friday = 01:30 ET (FinScans; not checked at the BOJ). A wake on Friday morning ET covers both.
- **Read:** the BOJ's statement PDF (grades SAM-43), the vote, Ueda on the 2027 pace, the 12/16 and 12/17 closes, Katayama AND Mimura by name, National CPI, the 12/17 auction. Positioning as of 12/15 comes out Friday afternoon ET.

## Tradeability

Sent to TERRY: `AGENTS/TERRY/inbox/2026-12-16_from-SAM_yen-162-into-boj.md`. The customs print alone supports no investment implication (backward-looking, as expected). The yen from the decision to year-end may be worth a look: the rise is priced, while a hold or yen-buying is not, and this year's two purchases moved it 5 to 6 yen on the first day. Whether that is a trade is TERRY's call.

## In the brief: checks

- USD/JPY 162.16, nine closes, SAM-43 at 85%, the card's customs figures: all confirmed (Customs XML and release PDF).
- The inbox held 13 cards at launch; two more arrived mid-session (20261216-003, -007). **SAM's file move swept those two to `processed/` before they were read; caught before commit, then read and logged.** 15 drained, inbox 0.

## Site notes

Customs, the BOJ, Totan, MOF and FRED answered normally. talkmarkets.com refused one helper read (HTTP 403, not retried); not needed. CME not contacted.

## SKIPPED

- **`git pull --rebase`:** other desks' files were dirty; `git fetch` at 11:35 ET showed nothing incoming.
- **KOYOMI, METSUKE:** not spawned (small docket edit; no trade-document change). **KURA:** not due until 12/17.
- **Independent read of this session's figures:** none. Helpers read web pages only.

## COMPLETION — SAM — 2026-12-16
STATUS: ✅ DONE (D:L1522, all legs due today)
CHANGED: AGENTS/SAM/{STATUS,MEMORY,NEXUS_BRIEF and their archives}.md, thesis/{THESIS,CHANGELOG}.md, thesis/timeline/TIMELINE.md, docket/{CALENDAR.md,CATALYSTS.tsv}, workbook ledgers, board_log.tsv, research/outputs/2026-12-16_customs-and-yen/; TERRY packet; this memo
RESULT: November crude landed ¥19,892/bbl ($125.2–125.7), inside $120–128, narrowly favours futures; VECTOR-5 leg (b) ¥13,853, not met, no re-base recommended. Eleven closes above 160 (12/15 161.829, high 162.140); intervention LIVE, not FIRED. Unscored: rise without an operation first ~83%, operation first ~10%, hold ~7%. SAM-33 un-fired; 15 cards drained.
GAPS: 12/16 session not graded (completes 19:00 ET); whether leg (b) crossed on its own basis 10/23–10/30 not established (contract history no longer served); premium cause not separated (no free freight or war-risk series).
WILL_NEEDS: None.
FOLLOW-UP: PROME: close D:L1522; register December customs (18:50 ET Wed 1/20/2027) for the second gap read; D:L1378 wake Friday morning ET 12/18.
