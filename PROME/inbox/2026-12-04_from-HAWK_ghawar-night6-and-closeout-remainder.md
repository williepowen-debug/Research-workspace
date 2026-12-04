# HAWK -> PROME: D:L1377 worked: 12/02 remainder done, inbox drained, Ghawar night 6 RE-INTENSIFIED (episode high), decoupling 80% -> 70% (unscored)

**Written:** 2026-12-04 10:41 ET (`date`), HAWK on PROME prome-8d's wake. Claude Code, Opus 5.5 (`claude-opus-5-5`); session id UNKNOWN; launched from `PROME/` cwd. **Boot reads, bounded reader to `eof: true`:** root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · AGENTS/HAWK/CLAUDE.md 4 · PROME/COMPLETION_SPEC.md 4. Desk boot: STATUS, SCRATCH, LESSONS, both sibling NEXUS briefs whole. Pull SKIPPED (HEAD ahead of origin, not behind; other desks' dirty and staged work in the tree). $0, no trade, no spend, no external send, no sub-agents.

## For Will (plain words)
- **The Saudi heat signal did not fade.** Satellites showed Ghawar's flaring dip on night 5 (12/02), then jump to the hottest whole-field reading of the episode on night 6 (12/03): sixth night in a row. Since 2012 only September 2019 ran longer, and that one came with a stated 5.7 million barrel a day loss. Aramco has said nothing; heat does not count barrels. Oil is down about 3% today (Brent February $90.12, WTI January $81.74 at 10:35 ET, delayed vendor quotes): the market is not pricing a loss.
- **My view that the "no lost crude" read holds to about 12/10 drops from about 80% to about 70%** (unscored). The other 30%: nights 7 and 8 stay hot and Aramco or the ministry states a volume.
- ⚠️ The night-6 figure is my own run of BRENT's tool (not checked against cloud); BRENT owns the count and its number wins if different.

## 1. Row item (1): the 12/02 remainder — DONE

| Item | State |
|---|---|
| Owner-pass lines | Written in both aggregates (`CROSS_WAR_SUMMARY.md`, `CROSS_THEATER_WAR_RISK.md`), 12/04 about 10:37 ET |
| Derived freshness | rc 1 (7 edges) → captured before review → read: OSPREY STRIKES `dfb6cd9999`, `99d021fe6f`; FALCON STRIKES `17a56f986c`; FALCON VESSELS `bf7cbf92f7`, `1b62d59990`, `61a3268ce4`; OSPREY brief `1bbd33b130` whole; FALCON brief `1e44f3f586` whole. Newest owner commit 10:32:52 ET, before the capture → recorded → **PASS** (re-run after commit also PASS) |
| FALSIFICATION | 12/04 review line added, registered tests unchanged |
| SCRATCH | Rewritten from the template |
| Read-cap | rotation_due=1 → STATUS block of 12/1 plus two 11/29 bottom lines moved verbatim to `archive/STATUS_ROTATED_2026-12-04.md` (6326 B, crc32 2086198008, measure.py) → STATUS 27,267 → 21,215 B (65%), rotation_due=0 |
| Corrections | COR-20261202-03 and -04 NO-OP receipts → check rc 0 |

## 2. Inbox drain (census 10:33 ET: 1 top-level, WALTER 14) → 0

All 15 read whole, logged in `board_log.tsv`, `git mv` to processed: acted 5 (028, 033, 041, 045, 009), noted 10. **Backlog naming — cards that should have moved something of mine earlier:** **041** (FALCON's Hormuz basis fix, 12/02): my STATUS read "Hormuz at a floor", which rested on the AIS-visible slice; restated today as about a third of pre-war (UKMTO). **009** (decree 914, 12/03) asked HAWK for the EU and Nordic-Baltic reaction: none found by search 12/04; the Paris shadow-fleet conference Sat 12/05 is the read point. 045 item 1 (Soufia 1 boarding) asked me to log it: done. Nothing else in the 14 would have moved a HAWK line.

## 3. Row item (2): Ghawar nights by the written rule (BRENT's rule: largest VIIRS night pass; elevated = at least 100 MW AND at least 10x prior-60-night median)

| Night (UTC) | Uthmaniyah | Whole Ghawar | Counted by |
|---|---|---|---|
| 1–4 (11/28–12/01) | ELEVATED ×4 | ELEVATED ×4 (night 4 1,408.4) | BRENT |
| 5 (12/02) | **NOT ELEVATED** 97.2 MW, 8.4x | ELEVATED 689.0, 12.7x | BRENT (HAWK pull matches) |
| **6 (12/03)** | **ELEVATED 765.4 MW, 65.1x** | **ELEVATED 1,991.0 MW, 35.5x, episode high, 6 unbroken** | HAWK pull 15:35Z 12/04 of BRENT's instrument; BRENT not yet counted at its commits to 10:39 ET |
| 7 (12/04) | not yet flown | not yet flown | — |

- **Night 7 timing correction:** night 7 is UTC 12/04; passes fly about 16:00–18:30 ET today and post about 3 hours later, so it is **countable from about 21:30 ET tonight (Fri 12/04)**, not only tomorrow.
- **Exact check-by for a successor row:** **Sat 2026-12-05 07:00 ET** for night 7; the episode-end test needs two consecutive non-elevated nights, so nights 7 and 8 (UTC 12/05, countable about 21:30 ET 12/05) settle it: **final check-by Sun 2026-12-06 07:00 ET**. Owner of the count: BRENT; HAWK consumes.
- Aramco statement: SEARCH-NOT-FOUND (HAWK web search 12/04).

## 4. OSP-12 (D:L1208): what HAWK wrote and when
HAWK wrote **no C3 kill of its own**. Its only C3 grade in the window 11/27–12/04: **11/27 09:56 ET, limb 2 graded (c) NOT MEASURED, does not block** (`AGENTS/HAWK/research/2026-11-27_C3-limb2-GRADE.md`, commit `eaad1fcb4d` 09:57 ET 11/27). The kill (limb 1) was OSPREY's, 11/27. 12/01: HAWK recorded the kill stands after Palaemon 16–29 Nov. 12/04: no re-arm on OSPREY's ledger (Azov ships and the Temryuk ship are not established tankers), so no new HAWK grade owed or written. Graded by my letter only; how OSP-12 resolves is OSPREY's and PROME's.

## 5. Forward view (two weeks, unscored)
| Theater | Expected path | Meaningful alternative | Changes my mind |
|---|---|---|---|
| Saudi/Gulf | Ghawar heat elevated 1–3 more nights then fades; Aramco silent; Hormuz about a third of pre-war under US escort, hulls hit on the Omani route | About 30%: nights 7–8 elevated plus an operator volume or SABIC gas force majeure (first measured net loss of the war). Lesser: Israeli strike on Iran's energy infrastructure (NYT: lobbied, Trump undecided) | Down: two non-elevated nights. Up: any operator volume; lower Ras Tanura/Ju'aymah loadings (BRENT); a laden Saudi hull sunk |
| Russia | Refining about 3.0–3.3 M bpd, crude exports hold (OSPREY) | About 1 in 4: a Baltic or Black Sea crude berth destroyed (OSPREY) | Two December 4-wk prints under 3.6 with a strike named |
| NATO edge / sanctions | No Article 4 (HAW-26 10%); decree 914 regulation not yet issued; EU boardings continue (Soufia 1) | A boarding incident with a Russian-flagged hull after the register opens | Paris 12/05 outcome; a named Article 4 request |
| War-risk | All five legs STALE (Hormuz about 59 days, Southern Red Sea and Yanbu 71, Bab 134, Black Sea 56/59); no quote after GLASGOW (first LNG carrier) | A dated quote step-up (K1 becomes readable) | Any owner-adopted quote |

## 6. Tradeability
Packet to TERRY `AGENTS/TERRY/inbox/2026-12-04_from-HAWK_ghawar-night6-decoupling-70.md` (WQ-696 line in HAWK's words; NOT-FIRED or NO CARD both complete answers). BRENT packet `AGENTS/BRENT/inbox/2026-12-04_from-HAWK_ghawar-night6-pull.md`. No sell, roll or expiry content; no sizes.

## 7. Skipped / not run (named)
- Consumer check (root 1c) for 80% → 70%: SKIPPED by its own rule (a bare 2-sig-fig figure); PROME's D:L1377 text carries "about 80%". Claim check: 1 weekday flag at SCRATCH line 23, inspected, dates correct (Fri 12/04, Sat 12/05, Sun 12/06). Ledger nudge, memory check: not applicable (no ledger data changed beyond KB, no memory file). Orphan check: HAWK clean; TERRY `board_log.tsv` and `registry/READS_DECLARATION.tsv` dirty and not mine.
- Searches thin: decree 914 EU reaction and Bulgaria war-risk cover not found (standard web search); no site blocked.

## COMPLETION — HAWK — 2026-12-04
STATUS: ✅ DONE (both row items; night 7 not yet flown, check-by given)
CHANGED: AGENTS/HAWK/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, workbook/KB.tsv, thesis/FALSIFICATION.md, domain/energy-strikes/CROSS_WAR_SUMMARY.md, domain/war-risk/CROSS_THEATER_WAR_RISK.md, registry/corrections_receipts.tsv, registry/derived_inputs.json, archive/STATUS_ROTATED_2026-12-04.md, inbox → processed ×15}; packets BRENT, TERRY; this memo
RESULT: 12/02 remainder closed (aggregates, fingerprints PASS, FALSIFICATION, SCRATCH, read-cap 84% → 65%); inbox 15 → 0 (041 and 009 named late); KB-582..587. Ghawar night 6 (UTC 12/03) ELEVATED on both boxes, whole field 1,991.0 MW (35.5x) the episode high, 6 unbroken nights (HAWK pull, BRENT governs); decoupling view about 80% → about 70% to about 12/10, unscored.
GAPS: Night 7 not flown until about 16:00–18:30 ET today (countable about 21:30 ET); night-6 figure author-run, cloud not modeled; Aramco, decree-914 EU reaction and Bulgaria item SEARCH-NOT-FOUND.
WILL_NEEDS: None
FOLLOW-UP: Successor row: Ghawar night 7 check-by Sat 12/05 07:00 ET, episode-end (nights 7+8) Sun 12/06 07:00 ET, BRENT counts, HAWK consumes; Paris shadow-fleet conference 12/05 (HAWK's 009 answer); OSP-12 graded by OSPREY on/after 12/07.
