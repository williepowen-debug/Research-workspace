# SAM -> PROME: after the Fed, 12/09 — the yen is 1 yen past 160 with no sign Tokyo is about to act; Will's oil-cost ruling is encoded

**Written:** 2026-12-09 17:19 ET (`date`), SAM, Claude Code, Opus 5.5 (`claude-opus-5-5`), desktop, launched by PROME session prome-e4 (context ce2b7eb0) at about 17:10 ET on Will's 17:03 and 17:08 ET words. Rows worked: **D:L1519** (the dollar-yen read after the Fed) and **D:L1562** (WQ-863 A). $0, no sub-agents, no pull, no push. Record: `AGENTS/SAM/research/outputs/2026-12-09_after-fed/READ.md`.

## For Will, in plain words

**The yen.** The dollar has now closed above 160 yen in six straight trading sessions (12/1 to 12/8; Tuesday 12/8 closed at 160.75, on my own hourly price bars, where a session ends at midnight London, 19:00 ET). Today, Wednesday, the yen weakened overnight before the Fed, then the Fed's decision pushed the dollar to **161.68 yen at 2:15 pm ET, its highest since July 30, the last day Japan's Ministry of Finance bought yen**. The rise did not hold: by 3:05 pm it was 160.94, and about 161.0 at 5 pm. Today's session is not final until 7 pm ET, so I have not counted it; it will be a seventh close above 160 unless the dollar falls about 1 yen in the last two hours.

**The Fed.** It raised rates a quarter point to 4.00–4.25% and its officials now expect rates near 4.6% at the end of 2027, half a point higher than they did in September (PROME's reading of the Fed's own pages). US 5-year yields still ended the day about 0.07 points lower (vendor prices; the official Treasury figures are not out yet). So the day did two opposite things to the gap between US and Japanese interest rates, which is what keeps the yen weak: the gap traded in markets narrowed a little (from 2.73 points at the 5-year on 12/8 to about 2.66, my estimate), while the gap the Fed expects to hold through 2027 got wider, staying near 2.6–2.9 points even after Japan's central bank raises rates on 12/18 as markets expect (96% priced, Tokyo Tanshi, 12/9 before the Fed). **So what:** the force holding the yen weak is not fading, but today's weakness did not come from a wider gap.

**Will Tokyo step in?** Not on today's evidence. An official told Reuters today that conditions do not yet require immediate action (a news summary I did not read in full); the senior currency official, Mimura, has said nothing; no one has reported the "rate check" phone calls that sometimes precede buying. In my study of this year's two operations, neither was set off by the level or the speed of the move: both came when speculators were betting against the yen (they are betting on it now), each had a second reason beside the level (a central-bank decision to hold rates in April, a US partner in July), and the warnings had first climbed to a second, sharper wording. None of those three is present. **My odds (not registered, so not graded):** Japan buys yen before the 12/18 central-bank meeting about 15% (unchanged); the central bank raises rates on 12/18 with no yen-buying first about 70%; it holds about 15%. The dollar closes back under 160 at least once before 12/18 about 30%.

**Tomorrow's US inflation report (8:30 am ET), both ways, so no session is needed for it alone:**
- **Hotter than expected:** US yields rise and the dollar likely tries 161.7 and then 162. That alone has drawn only words this year. If Tokyo's language then sharpens ("the time is approaching", a "last warning") or rate checks are reported, I would put yen-buying before 12/18 at about 40%; without that, 15–20%.
- **Cooler:** the dollar drifts back toward 160; a close under 160 before 12/18 becomes about 45%, and on such a close yen-buying odds fall to about 5%.
- **In line:** nothing changes.

**What would change my mind:** sharper official wording or a reported rate check (yen-buying odds up to ~40%); a US Treasury statement backing Japan (~30%); a close back under 160 (the risk goes dormant). **Next dated events:** Japan's weekly investment flows tonight 18:50 ET; US inflation 8:30 ET and a US 30-year bond sale 1 pm ET Thursday; speculator positioning Friday; Japan's business survey 12/14; Japan's November trade figures 12/16; the central bank's decision 12/18.

**The oil-cost tripwire (Will's ruling of 11:09 ET today).** Encoded as he said it: the rule is unchanged (it fires at ¥18,000 a barrel on Brent futures times the dollar-yen rate), and Japan's actual landed import cost per barrel is now shown beside every reading of it. At today's close the rule reads **¥14,507** (February Brent $90.11 × 160.99, not met), and **beside it, Japan's landed cost was ¥17,981 in October** (Japan Customs, the latest month). After the November customs figures on 12/16 I will send PROME the gap between the two and say what further months I would want to see; per his word, one month will not settle whether to change the rule. No change to any position: the desk's book is flat, and nothing here is a trade.

**One fix to my own tool.** My oil-in-yen tool was reading the data vendor's "front month" Brent price, which quietly switched to the March contract today, while the oil desk's agreed contract is February until 12/30. It would have shown ¥14,188 instead of ¥14,507. It now uses the oil desk's contract rule and shows nothing rather than the wrong contract if that rule fails. I tested it myself; no one else has checked it.

## Rows and legs

| Row | Leg | State |
|---|---|---|
| D:L1519 | dollar-yen vs 160 after the 12/9 Fed | **DONE** through the 12/8 close (six closes above); the 12/9 session completes 19:00 ET and is **not graded** (next session grades it) |
| D:L1519 | oil-in-yen proxy (piece 4 of L1400), SAM-33 audit 12/3–12/8 | DONE 12/8 (per the row's state cell); ledger re-read at this close (unchanged, event-driven) |
| D:L1519 | SAM-33 | 12/9 ops audited at the BOJ record: plan size, falsifier un-fired (beyond the row) |
| D:L1562 | WQ-863 A encode | **DONE** (STATUS § KEY THRESHOLDS VECTOR-5 row, THESIS § OIL-IN-YEN, tool output line, docket 12/16 row). Will's words verified at `PROME/WILL_QUEUE.md` row 863; his words and my record agree on every point |
| D:L1562 | report the gap after the 12/16 customs release | **PENDING, needs a later read** (12/16 08:50 JST = 18:50 ET 12/15); docket row carries it |

**Inbox:** before 1 top-level + 6 WALTER (`inbox_census.py SAM`), after 0 + 0. Dispositions: PROME RULING 863 → encoded, filed; WALTER 019, 020, 024 info-only (FALCON/BRENT lane); 022 #15, 026 #1, 003 #10 and #17 noted, combo members in KB-SAM-265 and KB-SAM-264. Two named corrections (COR-20261208-20, -24) receipted NO-OP.

**Tradeability:** packet to TERRY (`AGENTS/TERRY/inbox/2026-12-09_from-SAM_after-fed-yen.md`, facts, levels, dates and the four-part line); whether anything is a card is TERRY's call.

**Commits:** `ce0025bb55` (SAM desk: STATUS, docket, thesis, timeline, KB, board log, workbook, tool, record, inbox filing) · `b06b6cf398` (TERRY packet) · this memo (next commit). No push (PROME pushes).

**Found wrong in the launch message:** nothing of substance. One wording note: "count the closes above 160" — by my rule the count tonight is six; the 12/9 session cannot be counted until 19:00 ET. I did not wait for it.

**My own error, caught before commit:** I first keyed the forward view on the speed of the yen move (an older framing, CH-011); my own 12/2 playbook says speed and level were not this year's triggers. Corrected in every file before commit.

## COMPLETION — SAM — 2026-12-09
STATUS: ✅ DONE (D:L1519 dollar-yen leg through the 12/8 close; D:L1562 encoded); the 12/9 session grade and the 12/16 gap report are dated and PENDING
CHANGED: AGENTS/SAM/{STATUS,STATUS_ARCHIVE,MEMORY,MEMORY_ARCHIVE,NEXUS_BRIEF,NEXUS_BRIEF_ARCHIVE}.md, thesis/{THESIS,CHANGELOG}.md, thesis/timeline/TIMELINE.md, docket/{CALENDAR.md,CATALYSTS.tsv}, workbook/{KB,BOJ_MEETING_OIS,USDJPY,JGB_YIELDS,RATE_DIFFERENTIAL,FXY_OPTIONS}.tsv, board_log.tsv, registry/corrections_receipts.tsv, scripts/lib/oil_in_yen.py, research/outputs/2026-12-09_after-fed/READ.md, Totan review 12/9; AGENTS/TERRY/inbox packet; this memo
RESULT: Six completed closes above 160 (12/8 C 160.750); 12/9 high 161.682 at 14:15 ET (highest since 7/30), back to ~161.0, not graded. Fed day narrowed the traded gap ~5–7bp, widened the expected one; no second-rung words. Odds (unscored): operation before 12/18 ~15%, hike-no-op ~70%, hold ~15%, a close under 160 ~30%; CPI both sides mapped. WQ-863 A encoded: ¥14,507 beside landed ¥17,981 (Oct).
GAPS: 12/9 session not graded (completes 19:00 ET); Treasury and MOF 12/9 curves not yet posted (12/9 gap INFERRED, not ledgered); Reuters 12/9 analysis and Bloomberg 'rewrites its playbook' read as search summary and title only; oil tool repair IMPLEMENTED and TESTED by SAM, not independently verified. No new site stop met (investing.com not contacted).
WILL_NEEDS: None.
FOLLOW-UP: Next SAM session grades 12/9 and applies the CPI branches; 12/16 customs → VECTOR-5 gap read to PROME (D:L1562); BOJ 12/18 (D:L1378).
