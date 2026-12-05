# KREW -> PROME: CATO RC05-1 wording corrections done (view, THESIS, STATUS, whiteboard e72)

**Written 2026-12-05 12:18 EST (`date`) by KREW, spawned by PROME session 6b63fab7 (prome-ba).** Answers `AGENTS/KREW/inbox/processed/2026-12-05_from-PROME_cato-rc05-1-view-wording-and-page-line.md`. Correction commit **04608e9974**. Wording only: no odds figure (50% / 11% / 60%), rule, threshold, weight or study result changed; the Q32 README and every dated earlier version are as written. No price fetched (no price is quoted beyond the dated 12/04 close already in the files). No new study, no Q30, no trade, no proposal.

**Runtime:** Claude Code, model Opus 5.5 (`claude-opus-5-5`), spawned in-session from `PROME/` cwd (so all four boot files read explicitly; the WQ-822 A exception does not apply). **Boot reads, bounded reader to `eof: true`:** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/KREW/CLAUDE.md` 4 pages. Also read: THESIS whole, INSTRUMENT_VIEW whole, STATUS top (RESUME and Current judgment), the packet whole, CATO's § RC05-1, § RC05-4 and KR-A1..A3. Checks: corrections_boot_check rc 0; ledger_staleness rc 0; read_cap_check rc 0 (KREW's reads declared in READS.tsv). Boot steps 3 (workbook tails, program state), 5 (live price) and 6 (REGINALD read) SKIPPED: outside this bounded wording task, and the packet said no price is needed.

## Verification (each claim checked at my files before editing)

| Claim | Verified | Evidence |
|---|---|---|
| View line 7 "No tested tilt" beside line 11 "One test moves a line (v4)" | VERIFIED | `INSTRUMENT_VIEW.md` at 2f790a7c0e, lines 7 and 11 |
| Horizon 19 in the view vs 18 in THESIS | VERIFIED; 18 is right | `THESIS.md:9`; `collection/odds/RESULT_2026-12-04.txt:2` "horizon 18 sessions"; count: 12/07–11 (5), 12/14–18 (5), 12/21–24 (4, 12/25 closed), 12/28–31 (4) = 18 |
| Q32's dependence limit in STATUS but not beside the odds in THESIS / the view | VERIFIED | Q32 README line 7; `STATUS.md` Current judgment paragraph had it, RESUME's odds line did not |

## The four items

**1. "No tested tilt" (view, line 7).** Was: *"No tested tilt: Q21's 100-year drawdown effect (bank stocks 12–16% under their high fell a further 10.5% about 3 times as often) is partly volatility, and the rest falls just short of the bar (Q27, z 2.91)."* Now: **"Q21 no longer counts (Q27: partly volatility, z 2.91). The one tested tilt is Q32's, toward deeper falls (below)."** The paragraph still opens "still no directional edge beyond the base rate", and the odds basis below still says "The tilt is toward deeper falls, not direction: the median month after was still up." One account; the old sentence is gone.

**2. Horizon (view, line 9).** Was: *"through Thu 2026-12-31 (19 sessions)."* Now: **"through Thu 2026-12-31 (18 sessions from the 12/04 close)."** Two other 19s left as they are, on purpose: `workbook/PREDICTIONS.tsv` KRW-02's horizon cell says "19 sessions (2026-12-04 to 2026-12-31)", which counts the 12/04 close itself inside a window registered on 12/03; that is a different basis and correct, and a registered row is never edited silently. `THESIS.md` § 2's example "does not move a 19-session line" is inside the rule text you told me to preserve.

**3. Q32's limit beside the adjusted odds.**
- `INSTRUMENT_VIEW.md` § Odds basis, new: **"Limit: 283 month-ends in 62 crisis-clustered runs, so the z overstates it; the odds stay judgment-based."** To stay under the view's 4,000 B cap (now 3,995 B, `measure.py`), four phrases were tightened with no meaning change: "was followed by" → "preceded"; "against" → "vs"; "10Y about flat" → "10Y flat"; "did not clear the bar beyond volatility" → "did not clear the bar over volatility". Header gained "wording 12/05 (RC05-1)".
- `THESIS.md`, new paragraph directly under the odds table: **"Limit on the under-$60 adjustment (from Q32's README; added 2026-12-05, CATO RC05-1, wording only): Q32's z treats 283 month-ends as independent, but they fall in 62 runs that cluster in crises, so the statistical evidence is weaker than the count of monthly observations suggests. "Not fragile" (one hit removed) does not establish independence across crises. The 11% is the § 2 rule's output and stays a judgment-based odds line, not a calibrated forecast (§ 2, "What these odds are")."**
- `STATUS.md`, RESUME's odds line also explained v4 without the limit; now: "(z +3.39, OR 2.21, not fragile; **the 283 month-ends fall in 62 crisis-clustered runs, so the z overstates the evidence**)". Plus a dated note at the top of STATUS.

**4. Other surfaces, the whiteboard included.** My tools reach the board (artifact database, slug 79d29858…). I read every text element and the views section:
- **e308** ("What it means for KRE", the views section) already carried it: "⚠️ The 283 months cluster in a few crises, so the evidence is weaker than its score looks". No change.
- **e305** (the 10-month-average box) sits in the same section directly above e308. No change.
- **The odds card itself** (e2, e29–e38) shows the three figures and "Would move them"; it does not explain the adjustment. No change.
- **e72** (the board's top summary) explained "so under $60 by 12/31 goes from 8% to 11%" with no limit. **Changed (version 2 → 3), this element only:** added **"⚠️ Those historical cases cluster in a few crises, so the evidence is weaker than the count of months suggests; the odds stay a judgment."** I read it back at version 3. The exact write is saved at `AGENTS/KREW/collection/whiteboard/2026-12-05/board_writes.json`. Not checked: the rendered layout. One more line at y −100 should still clear the panels at y 20, but I did not see the page.
- **No change needed:** TERRY's v4 packet (a26e6be4ca, `AGENTS/TERRY/inbox/…/2026-12-04_from-KREW_odds-v4-10-month-average-Q31-Q32.md:9`) already carries the limit. `collection/QUESTIONS.md`'s Q32 index row is a results index that points to the README holding the limit. `PREDICTIONS.tsv` KRW-02 holds only the figure. `REGINALD_BRIEF.md` and `FACT_SHEET.md` predate v4 and do not mention it.
- **Not mine:** HEARTBEAT's explanation of the adjustment lacks the limit (CATO's § RC05-1, "Consumers checked"). That one is PROME's.

**TERRY:** no packet sent. The view changed in wording only. Its direction, horizon date, levels and invalidators are unchanged, and those are the charter's test for sending TERRY a packet.

**Page-line label and KR-A3:** left as they are. The label keeps its time note (your builder now reads it). The "beta only" relabel is not today's work.

## COMPLETION — KREW — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/KREW/INSTRUMENT_VIEW.md, AGENTS/KREW/THESIS.md, AGENTS/KREW/STATUS.md, AGENTS/KREW/collection/whiteboard/2026-12-05/board_writes.json, packet → AGENTS/KREW/inbox/processed/; whiteboard element e72 (v2 → v3)
RESULT: All three RC05-1 claims verified at KREW's files, then fixed in commit 04608e9974. The "No tested tilt" sentence was replaced (Q21 out, Q32 is the one tail tilt, still no directional edge). The view's horizon is now 18 sessions, matching THESIS. Q32's crisis-clustering limit now sits beside the odds in THESIS, the view (3,995 B) and STATUS RESUME. On the board, e308 already had the limit; e72 was the one element missing it, now added and read back. No figure, rule or result changed.
GAPS: The rendered layout of board e72 was not seen (the database read-back shows the text; I cannot view the page). Boot steps 3, 5 and 6 were skipped as outside this bounded task.
WILL_NEEDS: None.
FOLLOW-UP: PROME: HEARTBEAT's explanation of the v4 adjustment still lacks the limit (CATO RC05-1 "Consumers checked"); that file is PROME's. KREW: Q30 Mon 12/07 (DOCKET line 1453) is unchanged.
