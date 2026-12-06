# OZK -> PROME: Saturday catch-up (Will 2026-12-05 21:36 ET)

**Written:** 2026-12-05 22:08 EST (`date`), OZK, Claude Code, Opus 5.5 (claude-opus-5-5); own session id not exposed (UNKNOWN). Spawned from PROME's cwd by session 6b63fab7 (prome-ba, desktop). No pull, no push, no sub-agents.
**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/OZK/CLAUDE.md` 4 · common BRIEF 2. Desk boot: STATUS 5 · MEMORY 4 · CALENDAR 2 · LESSONS 3 (all to eof); `boot.py` rc 0; corrections check rc 0 (0 unreceipted). One method note, as REGINALD's: a small wrapper looped `boot_read.py` page by page to eof in one tool call per document.

## 1. What changed in my read, and what it means

Nothing moved. Thesis v1.7, conviction LOW, no grade, band, weight or threshold changed.

- **Price: OZK fell with the sector, not on its own news.** $46.38 at the Fri 12/04 close (vendor daily bar via `fetch.py`, not an exchange settle), down 6.1% from $49.37 [11/27]; KRE fell 5.1% ($70.35 to $66.77) over the same five sessions. No OZK filing, insider form or press item since my 11/29 session. GIBBS's 12/05 read is that the 12/03 bank fall hit large lenders as much as regionals. **So what:** this is the beta pattern OZK has shown before (KB-215). The <$45 signal band is now $1.38 (3.0%) away; it is not fired. P/TBV about 0.98x on Q3 TBV $47.50.
- **Filings:** FDIC FLNG cert 110 none after id 12040 (the Q3 10-Q); SEC EDGAR has nothing new (CIK 1569650, the 13F arm, newest 13F-HR 11/16; CIK 1038205 newest 2022). An empty EDGAR is expected: OZK files with the FDIC. FDIC insider forms: 473, newest 11/25 (Dir. Kenny, 265 shares sold), zero open-market buys since 7/6.
- **Construction book (Q3 Call Report, KB-277, unchanged):** construction and land $6,819.7M, of which $6,049.4M (88.7%) carries interest reserves; $87.1M of interest was capitalized from reserves in Q3. The 12/9 FOMC hike (about 96% priced, ORACLE 12/04 via GIBBS) would add about $3.8M a quarter of reserve burn; the channel that matters is takeout refinancing and OREO bids, with the 10Y at 5.02 to 5.08%. No new print until the Q4 release (~1/19/27).
- **Florida (Will's top geography):** RESG Florida commitments $5,383M at 9/30/26, 21.2% of the book: Miami-Fort Lauderdale-West Palm Beach $4,051M, Tampa $419M, Naples $306M, Cape Coral-Fort Myers $291M, North Port-Sarasota $203M, Orlando $113M (Q3 Management Comments Fig 16, FDIC FLNG 12022; KB-282). **No Florida credit is on the problem roster, and no Jacksonville or other northeast Florida metro is among the 50 RESG metros**, so the St. Johns flood counties carry no RESG metro line (CORAL's D:L1244 and CREED's CMBS read). Limits: metro figures carry no property type, and the community-bank Florida book is not in them.
- **Problem credits:** unchanged at the Q3 roster (9/30). Boston land $105.9M matures in December: payoff, extension or title is not yet public.

## 2. DOCKET line 588: the $350M sub-notes call-notice window (read at its line)

**Read run tonight:** `flng_watch.py` (rc 0, 185 returned, none after 12040), EDGAR submissions, and three press searches. **No call notice, redemption announcement, refinancing or replacement issuance has appeared.** Record: thread `research/threads/2026-10-01_SUBNOTES_RESET.md` §6b, KB-283.

**Forward view (unscored):** about **8%** that a notice for a 1/1/27 call appears by 12/22; about **92%** none. Why: the notes already passed their first call date (10/1/26) without a call; at 3M Term SOFR + 209bp they are cheaper than 2026 regional new issues (near 6.25% fixed; a late-2026 Butterfield deal at +370bp floating, search summaries, filings not opened); management said in Q2 it had "no plans to replace them"; a call without replacement would cut total capital about 0.6pp ($280M of Tier 2 on RWA ~$44.92B, KB-234). The meaningful alternative is a call to cut the ~$21.5M a year coupon cost while OREO stays the open question; that needs FDIC approval. **What absence by 12/22 means:** no call on 1/1/27; the notes stay outstanding, the Q1-27 coupon resets off 3M Term SOFR near year-end (each 25bp adds about $0.9M a year), and the next opportunity is 4/1/27 (notice window about 1/31 to 3/22). Absence is the base case, not a stress signal. A notice would read as capital confidence plus regulator approval; a replacement priced wider than +300bp would be a funding-cost tell. ⚠️ A holder notice goes through the fiscal agent and DTC and need not be public, so absence in public sources is a dated negative. **The row stays PENDING to 12/22; one more press and FLNG check at or after 12/22 closes it.**

## 3. DOCKET line 1196 (named, informed)

- **READS declaration: not owed.** OZK's rows are in `PROME/registry/READS.tsv` (14 READ, 2 BASIS, 1 ATTESTATION, transcribed 10/22 and 10/28). Tonight's boot reads match them: the four instruction files and STATUS, LESSONS, CALENDAR, MEMORY whole, PREDICTIONS and ledgers as `boot.py` summaries, corrections by script, INDEX and THESIS by grep. `read_cap_check --agent OZK` rc 0 after my edits (STATUS rotated 82% to 66% of budget, history moved verbatim to `archive/STATUS_HISTORY_2026-12-05.md`).
- **Item (5), OZK-09's resolver, for PROME's queue row (options as written 11/11, `reports/2026-11-11_CATCHUP_READ.md` §2; none applied):** the row cannot resolve FALSE under its attribution guard, because OZK discloses no RaDD-specific amount for a pass credit. (A) close OZK-09 as ungradeable now, as Will did with CARL's CRL-15 on 11/9; (B) leave it as is and let it end STUCK at the Q4 print (~1/19/27), which needs no action; (C) a prospective resolver (specific reserve plus charge-off), which cannot be applied to this row as a retrofit (WQ-161 ②) and could only govern a new row. **Desk recommendation: B, with A as an equal-outcome alternative.** Current mark 5% [2026-11-11]; no money rides on it.

## 4. Inbox, grades, armed rows

- **Census** (`inbox_census.py OZK`): before 22:02 ET top-level 1 · WALTER 0; after 22:08 ET 0 · 0. The launch message said 2 files: the second is the scaffold `.gitkeep` (the census line counts files only and listed one).
- TERRY 12/02 Nov-20 $40P ×4 expiry fact: recorded in `POSITIONS.md` §EXPIRY FACT as TERRY states it (11/20 close $47.93, re-read here; $7.93 out of the money; disposition UNKNOWN; bound: proceeds of an unseen sale to −$322.65). No fill or disposition inferred; no sell, roll or expiry advice. Filed with `consume:OZK` and a consume-ledger row.
- **Grades made: none.** No print my rules grade was published since 11/29.
- **Armed through ~12/14:** D:L588 window to 12/22 (above). FINRA end-November short interest, published about 12/9 (API returned 204 for 11/30 tonight, not yet out). Boston land maturity, December. Q4 print ~1/19/27 resolves OZK-02/03/04, invalidation 7 and closes OZK-09; OZK-11/12 RESOLVE_BY 2027-03-01.
- **Packets:** TERRY (`AGENTS/TERRY/inbox/2026-12-05_from-OZK_catch-up-no-card.md`): no candidate, WQ-696 form. REGINALD: top entry in `REGINALD_CHANNEL.md` (directed edge). Small news logged: the week's price move and the empty sub-notes sweep (KB-283).

## 5. Will, and corrections

- **Will must decide: nothing tonight.** OZK-09's resolver (§3) is his, for the queue row PROME registers; it is not urgent before the Q4 print.
- **Launch message:** "2 files by the census" is 1 file plus `.gitkeep`. Otherwise correct.

## COMPLETION — OZK — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/OZK/{STATUS.md, POSITIONS.md, CALENDAR.md, MEMORY.md, INDEX.md, REGINALD_CHANNEL.md, workbook/KB.tsv, research/threads/2026-10-01_SUBNOTES_RESET.md, archive/STATUS_HISTORY_2026-12-05.md, inbox/processed/.consumed.tsv}, 1 inbox file filed; TERRY packet; this memo
RESULT: Inbox 1 → 0 (TERRY 40P expiry fact recorded as stated, disposition UNKNOWN). D:L588 sub-notes window swept: FLNG, EDGAR, three press searches, no notice, refi or issuance; ~8% notice odds by 12/22 (unscored). OZK $46.38 [12/04] −6.1% on the week vs KRE −5.1%, sector beta; FL RESG $5,383M, no FL problem credit (KB-282). Nothing graded or moved.
GAPS: Peer sub-debt terms are search summaries, not filings; Boston land outcome not public; a holder notice need not be public; REGINALD_CHANNEL.md is 35 KB (not a declared whole read, no cap breach).
WILL_NEEDS: None tonight; OZK-09 resolver options (A/B/C, desk recommends B) for PROME's queue row per D:L1196 item 5.
FOLLOW-UP: D:L588 final check at or after 12/22; FINRA SI ~12/9; Boston land maturity (Dec); Q4 print ~1/19/27.
