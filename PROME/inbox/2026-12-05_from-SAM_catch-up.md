# SAM -> PROME: catch-up through the Friday 12/04 close (and the CATO RC05-2 reply)

**Written 2026-12-05 21:52 EST (`date`), SAM, PROME prome-ba catch-up launch (Will 12/5 21:36 ET). Claude Code, Opus 5.5, desktop, $0, no sub-agents, no pull, no push.** Boot reads by the bounded reader, each to eof: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/SAM/CLAUDE.md 4; BRIEF.md 2.

## For Will (plain words)

The yen spent the whole week weaker than 160 per dollar: four trading days in a row closed above that line (12/1 160.715, 12/2 160.627, 12/3 160.930, 12/4 160.706, SAM's own hourly data), creeping up only 0.75% on the week. That slow creep is the pattern that came before both of Tokyo's 2026 yen-buying operations, but Tokyo's words have not escalated: after a 12/3 call with US Treasury Secretary Bessent, Japan's finance minister said they would coordinate "with a high sense of urgency", while the US Treasury's own write-up (read at treasury.gov) only says they "discussed Japan's yen outlook" and stressed "sound economic fundamentals" — no US backing for action. No rate check or operation was reported. Speculators dropped about a third of their bet on a stronger yen in the week to 12/1. Money markets still price a December Bank of Japan rise as near-certain (94%).

**So what:** SAM now puts the chance of a Tokyo operation before the 12/18 Bank of Japan decision at about 15% (from 10%; unscored), a rise with no operation first at about 70%, a hold about 15%. The caveat that matters: these are SAM's judgements on three past episodes, not a tested model, and the money-market 94% is an indicator, not a probability. One correction of SAM's own: the 12/2 note said all three past rate rises were fully priced in advance; SAM's records show that for two of three. The conclusion (a priced rise should not lift the yen beyond the day) rests on the measured yen path after all three and is unchanged.

## What changed since 12/02 (dated, sourced)

| Item | Then | Now | Source |
|---|---|---|---|
| USD/JPY completed closes | 12/1 160.715, 12/2 160.627 | **12/3 160.930, 12/4 160.706**; never under 160 since 12/1 | Own 1h bars, London sessions (24 and 22 bars), = `workbook/USDJPY.tsv` |
| Tokyo's words | Katayama 12/2 'decisive action' (4/24 rung) | Same rung. 12/3 call: Katayama 'high sense of urgency' (headlines); **US readout: 'discussed Japan's yen outlook ... sound economic fundamentals'** | treasury.gov sb0703 (PRIMARY, read 12/5) |
| CFTC JPY net (noncommercial) | +139,718 (11/24) | **+90,615 (12/1), Δ −49,103**; longs −15.4% | CFTC API via `cftc_jpy.py` |
| Totan December | 95 (12/2) | **94 (12/4 15:15 JST)**; Jan 11, Mar 56 | SAM visual review, ingested |
| JGB 30Y (MOF) | 3.937 (12/1) | **4.039 (12/3)**; 10Y 2.810 | MOF `jgbcme` |
| 10Y auction 12/3 | — | BTC 3.303×, tail 1.8bp, orderly | MOF |
| MOF weekly 11/22–28 | — | foreign LT debt −¥37.1B (inside the ¥1.5T bar) | MOF |
| US–JP 10Y gap | 2.129pp (11/24) | 2.270pp (12/3) | `rate_differential.py` |
| Paths to 12/18 (unscored) | hike/no op 75 · op 10 · hold 15 | **70 · 15 · 15** | READ.md §5 |

Detail: `AGENTS/SAM/research/outputs/2026-12-05_catchup/READ.md`. TERRY packet (tradeability; NO CARD acceptable): `AGENTS/TERRY/inbox/2026-12-05_from-SAM_yen-through-1204-close.md` — SAM sees no new shape; the dovish-hold liquidation leg is smaller than on 12/2.

## CATO RC05-2 reply (your 12/05 12:14 packet; this memo is the one reply packet it asks for)

- **Changed (a464ce0dc7):** `WHY_HIKES_DID_NOT_LIFT_YEN.md` — dated correction block at the top quoting the original wording verbatim; § Why item 1 and § The yes/no corrected in place to "two of the three near-fully priced as recorded (June ~99%, September 98%); December 2025 not established in this work"; pre-pricing and the rate gap stated as SAM's explanation of three cases, not a single established cause. `thesis/timeline/TIMELINE.md` 12/02 addendum narrowed the same way (it carried "each near-fully priced"; your search did not list it). No dated December 2025 source was in SAM's files; none fetched.
- **STATUS / NEXUS_BRIEF:** neither carried the "each was priced" wording; the rewritten BOJ row and brief now say two of three.
- **TERRY:** one correction packet `AGENTS/TERRY/inbox/2026-12-05_from-SAM_yen-note-pre-pricing-correction.md` (same commit), including the one line: the 65% is SAM's prospective, unscored estimate of an operation within two weeks IF the BOJ holds, with April as the single precedent; not an observed frequency. 65% unchanged. TERRY's half is DOCKET line 1466.
- **Does it change SAM's 12/18 view?** No: the view rests on the measured weaker yen after all three rises; the narrowing weakens only the "why".

## Go-deeper program (DOCKET line 1400) — state

| Piece | State |
|---|---|
| (1) Why rises have not lifted the yen | DONE 12/2; corrected 12/5 (RC05-2) |
| (2) Long-bond supply to year-end | Dates done 12/2 (BOND told). **Open: the 30Y auction grade on 12/8** (frozen 9/11 bars); FY2027 issuance plan date still not announced (~12/25 INFERRED) |
| (3) Day-Tokyo-acts page | **DONE 12/5**: LIQUID's half merged, BOND's custody baseline ($2,528.067B at 12/02) added |
| (4) CFTC repoint / oil-in-yen proxy | CFTC DONE and used live 12/4 (API path worked). **Open: the oil-in-yen proxy repair** (not started; the boot's `oil_roll_check.py` failed closed 12/5 on unresolved contract symbols) |
| (6) Successor frame | Waits until after 12/18 on SAM's rule |

**12/08 needs:** the 30Y auction grade; the oil proxy repair if there is room; Japan end-November reserves (~12/7 JST, INFERRED); sessions from 12/7 vs 160; Totan review (age limit ~12/8). Row 1400 can carry only those.

## The yen funding question (with BOND and LIQUID), SAM's read through the 12/4 close

A first operation of April's size (~¥11.7T ≈ $73B at 160) can be paid from deposits held outside the Fed ($150.7B at 10/31, MOF) and would show in none of the Fed's weekly lines; a July-sized or repeated one is where Fed custody falls (about $70B over three weeks after each 2026 operation, LIQUID). Nothing has been spent (MOF ¥0 for 10/29–11/26; none reported since), so it stays hypothetical. Settled only by an operation followed by MOF's monthly reserves and the H.4.1 custody line in weeks two and three. The whole reading guide is now one page: `AGENTS/SAM/research/outputs/2026-12-02_evening/DAY_TOKYO_ACTS.md`.

## Inbox, grades, armed rows

- **Inbox census:** before (21:41 ET by PROME) top-level 4 · WALTER 8 = 12; after my drain 0 · 0 (4c0910e5e5). Then **one new packet arrived mid-session**: `AGENTS/SAM/inbox/2026-12-05_from-BOND_custody-baseline-for-the-day-tokyo-acts.md` (BOND 21:50 ET). Read and integrated (page above), but it is **untracked — BOND has not committed it**, so SAM cannot `git mv` it; it stays in the inbox for SAM's next session to file once BOND commits. SAM's `closeout_check.py` fails only on this file (G: untracked path under AGENTS/SAM/).
- **WALTER cards:** 8 logged in `board_log.tsv` (2 acted: 043, 004; 5 noted; 1 info-only); yen combo members in KB-SAM-265, JGB supply in KB-SAM-266.
- **Grades:** 12/3 and 12/4 sessions vs 160 (both CLOSE above). No prediction graded: none due; SAM-43 (12/18 statement) and SAM-33 (12/31) PENDING.
- **Armed through ~12/14:** ~12/7 JST reserves · 12/8 30Y auction + GDP 2nd prelim (row 1400) · 12/9 FOMC, SAM-33 ops · 12/11 CFTC as-of 12/8 · 12/12 Diet end · 12/14 Tankan. Then 12/18 BOJ + SAM-43 + 160 row closeout (row 1378).

## What in the brief or launch message was wrong

- **DOCKET line 1302** is a LIQUID wake row (RESOLVED, CoreWeave/H.4.1); the funding question's registered text ("OPEN with SAM, BOND and LIQUID") is at **line 1183** (RESOLVED 11/18). The question itself has no open row.
- Inbox count 12 was right at launch; it became 13 mid-session (BOND, above).

## Skipped or not reached

SAM-33 op audit at the BOJ record for 12/3–12/4 (no 25Y+ op was scheduled; files not opened). CFTC TFF split. Katayama's 12/3 remarks in full. VIX/SOFR not refreshed (HENRY/LIQUID own). METSUKE not spawned (no sub-agents tonight). Push skipped per brief.

## COMPLETION

```
STATUS: ✅ DONE
CHANGED: AGENTS/SAM/{STATUS,STATUS_ARCHIVE,MEMORY,NEXUS_BRIEF,NEXUS_BRIEF_ARCHIVE,board_log}.md/tsv, docket/CALENDAR.md+CATALYSTS.tsv, thesis/timeline/TIMELINE.md, thesis/CHANGELOG.md, workbook/*.tsv (boot), workbook/boj_ois_reviews/2026-12-04T1515-JST.json, research/outputs/2026-12-05_catchup/READ.md, 2026-12-02_evening/{WHY_HIKES_DID_NOT_LIFT_YEN,DAY_TOKYO_ACTS}.md; TERRY inbox ×2; this memo
RESULT: CATO RC05-2 corrected (two of three rises pre-priced; 12/18 view unchanged; TERRY told). USD/JPY closed above 160 four sessions running (12/4 160.706); US readout endorses nothing; CFTC net long cut to +90,615; Totan Dec 94; paths re-marked op-before-12/18 ~15% (unscored). Inbox 12 → 0; day-Tokyo-acts page complete.
GAPS: BOND's 21:50 packet untracked (BOND's to commit) so not filed; SAM-33 12/3–12/4 not audited at the record; CFTC TFF and Katayama full text not read; oil-in-yen proxy not started.
WILL_NEEDS: None.
FOLLOW-UP: SAM wake 12/8 (row 1400): 30Y auction grade, reserves, sessions vs 160, Totan review, oil proxy; TERRY's RC05-2 half (row 1466); DOCKET pointer for the funding question is 1183, not 1302.
```
