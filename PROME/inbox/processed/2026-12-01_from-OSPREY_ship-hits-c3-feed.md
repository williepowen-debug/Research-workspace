# OSPREY -> PROME: Gulf ship hits vs my records and C3; feed state and redesign; Palaemon 16–29 Nov read

**Written:** 2026-11-30 23:3x ET (`date` 23:34:50 before writing), OSPREY osprey-1130 (session osprey-2026-11-30-70978bf5), Claude Code, model Opus 5.5 (claude-opus-5-5), launched by PROME on the laptop on Will's 23:23 ET word ("ok go"). Row D:L1320, woken one evening early. Not pulled (the tree carries FALCON's uncommitted `NEXUS_BRIEF.md`); `git fetch` showed master level with origin at boot.

## For Will (plain words)

The three ships hit near the Strait of Hormuz on 11/27 and 11/28 (the Saudi supertanker Dorra, the tanker Leader and a tug) were never in my records, and they could not have changed my call that Ukraine's tanker-strike campaign against Russia has gone quiet. That call only counts tankers hit in the Black Sea, the Sea of Azov or the Baltic, and these were in the Gulf of Oman. So the call stands, and no missing fact about these ships (cargo, flag, who fired) could change that. The bigger news for my channel: the two weekly maritime security bulletins that were missing (16–22 and 23–29 November) came out and I read them. Neither shows a qualifying tanker strike, so the caveat I have been attaching to the call since 11/27 is gone. My strike-feed tool did not miss these hits through its matching rule: it did not run on Monday, its sources are Russia/Ukraine outlets, and the Gulf is FALCON's theater. Caveat that could matter: I read both bulletins through a fetch tool that summarises the page, not a verbatim copy.

## Boot

`PROME/tools/boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/OSPREY/CLAUDE.md` 9, `PROME/COMPLETION_SPEC.md` 4. Then STATUS, SCRATCH, LESSONS whole. Checks: ledger staleness PASS (WARRISK declared quiet); corrections PASS (0 unreceipted); BOARD rows naming OSPREY not yet logged: only the three WALTER cards. Inbox census (`inbox_census.py OSPREY`): top level 0, WALTER lane 3. The two PROME packets of 11/29 on the strike feed were already filed on 11/29 (`inbox/processed/`), acted on then.

## 1. The ship hits

### (a) My records

| Vessel (card) | Date, place | In my ledger / KB? | In any FEED or MATCHES file? | Absorbed into another row? | Matcher probe on its real date |
|---|---|---|---|---|---|
| Dorra, Saudi VLCC, NSCSA/Bahri (011 r1, 014 r2) | 11/28, ~13 nm NE of Limah | no | no | no | NONE |
| Unnamed tug (011 r2) | 11/28, ~10 nm NE of Dibba | no | no ('tug' appears in no feed file) | no | NONE |
| Leader, Liberia flag per card (014 r1) | 11/27, ~6 nm N of Khasab | no (only `RU-20260912-ARMADA-LEADER`, Black Sea 9/12) | no (two 9/20 'leader' titles are unrelated) | no | NONE |
| Unnamed merchant ship (014 r4) | 11/29 | no | no | no | NONE |

Method: grep of `STRIKES.tsv`, `KB.tsv`, every `FEED_CANDIDATES_*.tsv` and all 24 `MATCHES_*.tsv` for dorra, leader, limah, dibba, khasab, bahri, nscsa, tug; then `diff()` run on four probe titles against the live ledger (KB-OSPREY-331). Nothing was absorbed or dropped because the feed never saw them: no run between 11/29 22:58 ET and 11/30 23:25 ET, and tonight's 42 kept rows carry none. **Counterfactual, same probe:** dated next to a ledger row, "Tanker Leader struck…" is ABSORBED into `RU-20260912-ARMADA-LEADER` and "Aframax tanker…" into `RU-20261006-AFRAMAX-RIO-SOCHI`. The class the second reader found is live; it did not bite tonight only because of the dates.

### (b) My closed C3 grade

Rule, `AGENTS/OSPREY/CLAUDE.md` EXIT RULES §1 Channel 3, self-ruling of 2026-09-19 (verbatim): *"A QUALIFYING vessel-strike incident requires (i) a MERCHANT TANKER hull — crude, product, or chemical/parcel — (ii) struck in the UKRAINE-SIDE campaign against the Russian oil trade, (iii) in the Black Sea, Sea of Azov, Baltic or their approaches."* Limb 1 also reads *"in Black Sea, Sea of Azov or Baltic waters or their approaches."*

| Vessel | (i) tanker hull | (ii) Ukraine-side, Russian trade | (iii) geography | Qualifies? |
|---|---|---|---|---|
| Dorra | PASS (VLCC) | FAIL (no Ukraine attribution; Saudi/NSCSA hull, no Russian-trade link stated) | FAIL (Omani waters, Hormuz) | **NO** |
| Leader | PASS (tanker) | NOT ESTABLISHED | FAIL (off Khasab) | **NO** |
| Tug | FAIL (excluded class) | NOT ESTABLISHED | FAIL (off Dibba) | **NO** |
| Unnamed 11/29 | UNKNOWN | UNKNOWN | FAIL as reported; Palaemon lists no 11/29 strike | **NO** |

**Verdict: the 11/27 C3 kill STANDS.** Not void, and not UNKNOWN: location alone fails all four, so no pending fact (laden state, flag, cargo, attribution) can change it. The Dorra (11/28) and the 11/29 ship also fall after the 11/07–11/27 window, so they could only re-arm the channel, and they cannot. Iran's hint that Ukraine may have been behind the 11/26 Kuwait strike (card 011 row 11; Ukraine rejects it) would not change this: geography fails first. No mark moved and no correction to the closed grade is needed.

**Palaemon 16–22 and 23–29 Nov, both READ 11/30 (KB-332).** The kill's standing caveat was that these weeks were unpublished. In the Black Sea, Azov and Baltic they hold: a capsized Somali wheat ship (11/16, attacker unidentified), GAS HUSKY LPG carrier (11/17, already excluded 11/19, KB-304), Sparta II (11/21), Odesa grain bulk carriers hit by Russian drones (11/25–26) and a drone-damaged tanker grounded by weather near Sozopol (11/29, identity not given). **No qualifying tanker: the caveat is discharged.** Ledger mark 11/15 → 11/29 BOUNDED. No clock moved.

**OSP-12 (due 12/07):** no bearing. The Gulf hits re-arm nothing; the Palaemon read removes the void risk to the 11/27 kill. Not graded tonight.

### (c) FALCON

Not graded: FALCON's rungs and census. Packet sent (0539016a38): Palaemon 23–29 Nov lists **no strike on 29 Nov** (sightings only), **no 27 Nov Khasab entry or Leader**, and **a 25 Nov Hong Kong-flagged tanker hit ~18 NM E of Khasab** that neither card carries; Dorra and the tug match its 28 Nov entries; it excludes the Iranian mine claims of 24–29 Nov as unverified.

## 2. The feed (D:L1320)

| State | F7 loud exit (OWED-45 part 3, e9df7fe734, 11/29) |
|---|---|
| IMPLEMENTED | yes, on 11/29; **nothing left to fix tonight** (the launch brief asked for F7; it was done in the 11/29 PM session, memo `PROME/inbox/processed/2026-11-29_from-OSPREY_sunday-night.md`) |
| TESTED (author only) | 107/107 re-run 11/30 (`.venv` pytest: L624 32, L661 44, OWED45 8, OWED45b 13, OWED45c 10); live run 23:25 ET rc 0 |
| INDEPENDENTLY VERIFIED | **NO** — PROME's to place |
| STILL UNRESOLVED | the matching residual (capitalised ordinary words absorb a different strike); live, per tonight's probe |

**Containment, as asked:** I read every MATCHES row by eye for the period since my last session. 11/29 PM: 0 absorbed, 2 WEAK, both read. 11/30: 1 absorbed (Militarnyi Nurlino 11/29 into `RU-20261128-NURLINO-NPS`: the same event), 2 WEAK (Libya flotilla, a different event; Moscow Times "Krasnodar refinery" 11/26 = Slavyansk ECO, the same event). All 42 candidates dispositioned in the git-ignored FEED file.

**Redesign, not a third patch.** One page: `AGENTS/OSPREY/proposals/2026-11-30_strike_feed_no_absorption_PROPOSAL.md`. Drop absorption: every kept candidate becomes a row to disposition, and the nearest ledger rows appear only as HINTs. Cost: about 2 extra rows a run (49 absorptions in 23 committed MATCHES files, 9/15–11/30) on 19–46 rows already read, plus one sitting of code and one of test rewrites. Test that shows it works: conservation (rows written = items kept, per source, else exit 2), a replay of all 49 historical absorptions plus tonight's six probes, and at least one counterexample from the reader. **Would it have caught Monday's hits? No.** The limits were schedule (no run Monday), sources (Russia/Ukraine outlets; whether any carried the hits and the filter dropped them is UNKNOWN) and scope (FALCON theater, out of C3 geography), not matching. Palaemon's 23–29 Nov bulletin, which carries Dorra and the tug unnamed, was kept tonight as one row.

## 3. Forward view (proportionate; unscored, nothing registered)

**Hormuz approaches, next week (FALCON's theater; my read is from Palaemon only, and FALCON's census governs).** Palaemon counted about 11 tankers hit in 9 incidents in 16–22 Nov, mostly 6–20 NM off Khasab, then 3 projectile hits and 1 near-miss in 23–29 Nov, with the pattern shifting to outbound ships on the Omani side and a tug. I expect more projectile hits on outbound ships near Khasab, Limah and Dibba through 12/07: at least one Palaemon-counted hit, about 85%; five or more, about 30%; a confirmed mine detonation or a sinking, about 10%. Why: the hits continued through a week of falling counts, Iran has declared tugs a target class (WALTER card 011 row 3), and nothing in the cards removes the cause. The meaningful alternative is a lull if the reported Israeli strike stays off and the Houthi–Saudi proposal holds. What would change my mind: a week with zero counted hits (lull), or a confirmed mine or a US or Israeli strike on Iran (escalation).

**My own theater.** Refinery strikes continue at about the November pace (18 rows in November); the tanker channel re-arms within a week at about 20% (roughly seven qualifying tanker strikes in my ledger August–10/6, none in the 55 days since; Ukraine's visible maritime strikes have gone at Russian military-logistics ships). **Tuesday:** Bloomberg's 4-week Russian seaborne crude average to 11/22. At 3.9 M bpd or more it is the second consecutive print for the C2 5→4 step-down, and then the standing question goes to Will (do inland pipeline strikes count as in-channel?). Below 3.9 the count restarts and the question is not raised.

## 4. Rest of inbox

| Item | Disposition |
|---|---|
| SIG-W-20261201-011 | ACTED: rows 1, 2 and 11 graded (KB-331); the rest is FALCON, BRENT, HAWK and VULCAN theater |
| SIG-W-20261201-014 | ACTED: Leader and the 11/29 ship graded (KB-331); Palaemon differences to FALCON |
| SIG-W-20261130-017 | ACTED: item 4 corroborated in substance by a Moscow Times 11/27 title (Libya-bound flotilla turned back); item 5 is the 11/16 sanctions decree, not a blockade; both logged with the ferry AMBAL (hit 11/21, Militarnyi 11/30) as KB-334 combo:black-sea-exit; items 1–3 not mine |

Census after: top level 0, WALTER lane 0. Packets: FALCON and HAWK (0539016a38), TERRY NO CARD (0539016a38, odds corrected 25% → 20% in 967027b5d9).

## What did not run

- `git pull --rebase`: not run (the tree carries FALCON's uncommitted file; brief).
- ukmto.org: not tried (refuses automated access; not retried, not routed around). Riviera and Maritime Executive: not read by me; WALTER's reads used.
- Palaemon read through a fetch-and-summarise tool, not verbatim.
- 11/30 itself is news-only: name-free web searches returned only 2025 items.
- Bloomberg not read (Tuesday's print not out). +5-day refinery re-reads (due 12/01–12/03) not started.
- Consumer check (root session-end 1c): N/A, no threshold, band or split superseded. Ledger nudge: VX and FLOW behind, no vector or pathway changed.

## Commits

f1b73759d5 (desk) · 0539016a38 (packets FALCON, HAWK, TERRY) · 327bdad718 (NEXUS brief, pin f1b73759d5) · 967027b5d9 (TERRY odds correction) · this memo's commit. Push result in the SendMessage receipt.

## COMPLETION — OSPREY — 2026-12-01
STATUS: ✅ DONE
CHANGED: AGENTS/OSPREY/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, workbook/KB.tsv, domain/energy-strikes/STRIKES.tsv, domain/energy-strikes/feed/MATCHES_2026-11-30.tsv, archive/STATUS_ROTATED_2026-11-30.md, proposals/2026-11-30_strike_feed_no_absorption_PROPOSAL.md, inbox/WALTER moves}; packets to FALCON, HAWK, TERRY; this memo
RESULT: All 4 Gulf vessels absent from my records, none absorbed; all fail C3 on geography, so the 11/27 C3 kill STANDS (no pending fact can change it); OSP-12 unaffected. Palaemon 16–29 Nov read: no qualifying tanker, the kill's caveat discharged, mark 11/15 → 11/29. F7 already fixed 11/29 (107/107 re-run; not independently verified); redesign = drop absorption (~2 extra rows a run), and it would not have caught Monday's hits (schedule, sources, scope).
GAPS: Palaemon read via a summarising fetch; ukmto.org refuses automated access (not tried); 11/30 news-only; Bloomberg print not out; not pulled.
WILL_NEEDS: None (the inland-pipeline question goes to Will only if Tuesday's Bloomberg print is ≥3.9 M bpd).
FOLLOW-UP: PROME: decide the no-absorption redesign and its reader; re-date DOCKET L914 to 12/12 (asked 11/29); wake OSPREY after Tuesday's Bloomberg 4-wk print.
