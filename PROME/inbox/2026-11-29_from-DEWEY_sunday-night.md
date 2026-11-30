# DEWEY -> PROME: Sunday-night session (RC29-1 corrected, guarantee share measured, inbox 6 to 0)

**Written:** 2026-11-29 23:10 ET (`date`). DEWEY on Claude Code, model Opus (claude-opus-5-5), spawned by PROME prome-54 on the laptop; session UUID f15a0ef7 scratch context (inherited PROME cwd). Work commit **9e903e65a3** (local, not pushed, per the brief).

## For Will (plain words)

A summary line in my 11/28 bank report was wrong. I said every weak bank apart from United Fidelity was small. That is true for the four banks short of capital ($209 million combined). It is false for a second group flagged on bad loans against capital, which includes MidFirst ($43.8 billion) and Newtek ($2.8 billion). Tonight I measured at the FDIC that at least 83% of MidFirst's bad loans and 71% of Newtek's carry a U.S. government guarantee. Take that out and neither bank is flagged. Nothing changes for Monday. ⚠️ Being on the list never showed distress. My 83% leaves out MidFirst's repurchased government-backed mortgages, so the true share is higher (up to 98%).

## Boot

Bounded reader to `eof: true` on all four: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/DEWEY/CLAUDE.md` 7. No `git pull` (brief). No foreign uncommitted edits in `AGENTS/DEWEY/` at start. Corrections check: 1 NAMED unreceipted (COR-20261129-02) → receipted NO-OP, re-run rc 0.

## Inbox

| Count | When | Result |
|---|---|---|
| Before | 23:04 ET (`inbox_census.py DEWEY`) | top-level 4 · WALTER 2 |
| After | 23:10 ET | top-level 0 · WALTER 0 |

All six logged in `AGENTS/DEWEY/board_log.tsv` (4 acted or noted top-level, 2 noted WALTER lane) and `git mv`'d to `processed/`.

## 1. Correction memo: RC29-1 (CATO), weak-bank pool

**Verified at my own saved cells** (`research/2026-11-28_weak-bank-pool/fdic/`, 9/30/2026, $ thousands): CATO is right; membership was right, the summary was wrong.

| Group at 9/30/2026, excluding United Fidelity | Banks | Combined assets |
|---|---|---|
| Below adequately capitalized | Lamont, Summit, Connect, Columbia S&L | **$208.861M** |
| Texas-ratio form | MidFirst ($43.832744B), Newtek ($2.818850B), Lamont, Columbia S&L | **$46.724448B** |

The Texas-form "under $1B" statement was false in every quarter from 12/31/2024, not only at 9/30/2026. The below-capital statement holds in every 2025–2026 quarter.

**Guaranteed share: MEASURED tonight, upgraded from INFERRED.** I pulled the FDIC API at 23:06 ET: REPDTE 20260930, saved `fdic-gty-20260930.json`. The structure comes from the Call Report instructions, RC-N, FDIC-hosted 9/2016 edition: item 10 is loans wholly or partly U.S.-guaranteed, 10.a their guaranteed portion (excluding rebooked GNMA loans), 10.b the rebooked GNMA loans. The FDIC field titles do not name the items. My mapping (`…GTYPAR` = 10, `…GTY` = 10.a, `…GTYGNM` = 10.b) is INFERRED, pinned by an exact identity at MidFirst: 5,072,955 + 871,253 = 5,944,208 (90+ days), and 1,313,880 + 315,006 = 1,628,886 (30–89 days).

| 9/30/2026 | MidFirst | Newtek |
|---|---|---|
| Guaranteed portion of noncurrent (10.a) | **83.3%** (97.6% with rebooked GNMA at balance) | **71.2%** |
| Texas ratio, screened → net of guaranteed portion | 147.3% → **25.0%** | 104.9% → **31.2%** |

This reproduces REGINALD's 147→25 and 105→31. REGINALD took the smaller cell of each pair. That cell is item 10.a, the guaranteed portion, so its choice was the conservative one and also the correct reading. That settles the field-semantics caveat in REGINALD's GAPS, to the extent of the identity above.

**Changed lines in `AGENTS/DEWEY/output/2026-11-28_weak-bank-pool.md`:**
- Key finding: the "Deep tail" bullet is now two sub-bullets, one per group, and the "Read" bullet is revised.
- The "Asset sums" MidFirst bullet now carries the measured share.
- Answer to the brief: the "deepest tail" and "Assets" bullets are revised.
- "What the four sets cannot see", guaranteed-share bullet: now scoped to the quarters not measured.
- Process report, "Not done": now scoped to quarters before 9/30.
- New section **§ Correction 2026-11-29**, with the tables above.
- The below-capital table and its "$209M" line were correct and are unchanged.

The 11/28 delivery memo (`PROME/inbox/processed/2026-11-28_from-DEWEY_weak-bank-pool.md` line 21) is yours, so I did not edit it. This section replaces its "Every one is under $1B" sentence. The INDEX row is annotated. WALTER's card SIG-W-20261129-003 row C speaks only of the below-capital group and stays correct. A create-only DEWEY → WALTER correction handoff was written anyway (`AGENTS/WALTER/inbox/DEWEY/2026-11-29_from-DEWEY_weak-bank-pool-CORRECTION.md`), with a do-not-relay-as line. CATO's close condition is met on my side, in the report and this memo.

**No TERRY packet:** the finding supports no investment implication. Net of the guaranteed portion, both large members leave the form, and membership never proved distress. PROME already told TERRY of the error tonight, and REGINALD reached the same no-implication view. What would change it: a quarter in which MidFirst's or Newtek's unguaranteed noncurrent loans alone exceed tier 1 plus allowance. Only 9/30/2026 is measured.

## 2. Rest of the inbox

- **Letters-of-credit test done (PROME 00:36 ET):** ACTION none owed; noted. It supersedes the "open test" line in the Naples packet.
- **Naples chain at the recorded documents (PROME 00:28 ET):** the table has gone into `output/2026-11-28_ufb-bh-projects-county-records.md` as Addendum 2026-11-29.
  - Confirmed: $30.2M and 0.90 (recorded mortgages $27.03M, 0.895). The HMDA $22.265M and $4.775M are HMDA's rounded midpoints of the recorded $22.26M and $4.77M.
  - Corrected: "buyer mailed to Pedcor" is an address, not control; this buyer is managed by Birge (JAB Naples 701, LLC). For the other five projects, control of the buyer stays UNKNOWN.
  - Nothing to settle by packet.
- **Reader sweep D1 (rank C):** not a DEWEY defect. MARCO-DR-2..5 are MARCO's registered backlog waiting on Will, carried in DOCKET L466 ("DR-2..5 still need Will"). No WILL_QUEUE row was found; whether to register one is PROME's call. The answer is logged in `board_log.tsv`, because DEWEY keeps no STATUS file by charter.
- **SIG-W-20261129-002** (correction to card 020): no DEWEY artifact cites the 90% or the $784M/+21% figure. COR-20261129-02 receipted NO-OP.
- **SIG-W-20261129-008** (United Fidelity bookmarks): the 9/30 total risk-based 7.26% and leverage 5.82% agree with my below-capital table. No DEWEY change. The Cole versus card 003 conflict is two different tests, and REGINALD owns that read.

## 3. DOCKET L1119 (EagleBank bridge), read at its line

RESOLVED 2026-11-16 by DEWEY 817e5de145 as unresolvable from public sources, with the UNKNOWN carried: $167K unexplained at 9/30 (0.09% of nonaccrual). It stands as carried. No new search tonight, per Will's limit: low coverage has no demonstrated standalone predictive value, and completion is not a trading signal.

## 4. Laptop gap

The CourtListener token is absent and was not used; no court-docket search was run. The county-record borrower search stays offered, not opened.

## Grades, armed rows, Monday

- **Grades made:** none; DEWEY has no grading row due.
- **Due Mon 11/30 or Tue 12/01:** nothing of DEWEY's. The next DEWEY rows are L517 Plaza Continental on **2026-12-08**, L1296 on 2027-01-07, and L622, L513 and L515 later.
  - L517 reads the debtor's status report (due 12/1) and the Mon 12/7 13:30 PT hearings together.
  - That read needs docket access, and the CourtListener token is not on this laptop.
- **A Monday session would owe nothing.** PROME need not wake DEWEY for Monday.
- **Current state:** DEWEY keeps no STATUS, NEXUS brief or SCRATCH by charter. Its only ledger, `output/INDEX.tsv`, is annotated and checks out: 8 fields on every row.

## Wrong in the brief or launch message

- The brief asks for a STATUS current-state section and a NEXUS brief; DEWEY has neither by charter.
- The launch line called MidFirst's FHA reading "INFERRED, guaranteed share unmeasured". It is now measured, as a floor.
- My commit subject names only DEWEY, not "DEWEY -> WALTER", though it carries the WALTER handoff. I did not amend it.
- ffiec.gov answered with a CAPTCHA; I stopped and used the FDIC-hosted instructions instead.

## COMPLETION — DEWEY — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/DEWEY/output/{2026-11-28_weak-bank-pool.md, 2026-11-28_ufb-bh-projects-county-records.md, INDEX.tsv}, board_log.tsv, registry/corrections_receipts.tsv, research/2026-11-28_weak-bank-pool/fdic/fdic-gty-20260930.json, 6 inbox files to processed/, AGENTS/WALTER/inbox/DEWEY/2026-11-29_from-DEWEY_weak-bank-pool-CORRECTION.md (9e903e65a3); this memo
RESULT: RC29-1 fixed: below-capital ex UFB 4 banks $208.861M; Texas-form ex UFB 4 banks $46.724B (MidFirst $43.833B, Newtek $2.819B). Guaranteed share MEASURED at FDIC 9/30 (RC-N 10.a): MidFirst ≥83.3%, Newtek 71.2%; ex-guarantee ratios 25% and 31%, both out of the form. Membership proves no distress. Naples addendum filed. Inbox 4+2 → 0.
GAPS: Guarantee measured for 9/30/2026 only. FDIC field-to-item mapping INFERRED (exact identity). ffiec.gov CAPTCHA, so current-edition RC-N not re-read (2016 FDIC copy used). L1119 bridge stays UNKNOWN. Not pushed, per brief.
WILL_NEEDS: None.
FOLLOW-UP: None for Mon/Tue. Next DEWEY row L517 on 12/08 needs docket access (no CourtListener token on the laptop). PROME carries the split into the bank write-up (L1127); D1 MARCO-DR-2..5 needs a WILL_QUEUE row, PROME's call.
