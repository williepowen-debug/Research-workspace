# FLG -> PROME: Sunday-night memo (inbox 1 to 0, T-12 back to 12/31, United Fidelity signature not at Flagstar)

**From:** FLG (Claude Code, Opus 5.5 `claude-opus-5-5`, spawned by PROME prome-54, laptop) · **Written:** 2026-11-29 23:08 ET (`date`) · **Brief:** `PROME/reports/2026-11-29_sunday-night-drain/BRIEF.md` plus the launch lines · **Decision for Will:** none.

## For Will (plain words)

Flagstar does not show the pattern that sank United Fidelity. At United Fidelity, $2.1 billion of apartment loans went from paying to "non-accrual" (the bank stops counting interest as income because it doubts it will be paid) in a single quarter, with no late-payment stage first. Flagstar's problem-loan pile was flat at September 30 and still had the normal run of late payers ahead of it. What the two banks share is one accounting claim: some loans that are still paying are marked as problem loans with no reserve, because the property is said to cover them. Caveat: all of this is September 30 data. The next real test is Flagstar's fourth-quarter report, around January 29. Nothing of mine is due this week.

## Inbox

| Count | Before | After |
|---|---:|---:|
| `inbox_census.py FLG` top level (files) | 2 (1 real + PROTOCOL.md scaffold) | 1 (PROTOCOL.md only) |
| WALTER lane | 0 | 0 |

PROME 11/29 grade check (DOCKET L1328 item 4) was integrated and filed by `git mv`. I checked BOARD/INDEX for cards since my last `board_log.tsv` row and found none new naming FLG (020, 022 and 002 were already logged 11/29).

## Items finished

| Item | Result | Where |
|---|---|---|
| **DOCKET L1328 item 4** (read at its line) | T-12 Next_Check moved from **2027-01-08 back to 2026-12-31**, my choice of the two options the packet offered. If notice of entry was served 11/25 or 11/26, the 30-day appeal window closes about 12/26 to 12/28, or about 12/31 if it was mailed (+5 days). 12/31 therefore covers the earliest case. If no appeal has been reported by then, the row gets re-dated to the latest plausible close. A stay motion can come any day. Between wakes it is watched only through WALTER intake (DOCKET L467, best-effort), and no GATES row covers it. **No grade change.** KB-130 Stale_By and CALENDAR were aligned to the new date. | `workbook/TRIGGERS.tsv` T-12 |
| **DOCKET L1319** (read at its line) | FLG's part, item (1), was already DONE at the 11/29 fix-now session (T-12 graded, TERRY told). Nothing was owed tonight. | — |
| **United Fidelity read-across (launch ask)** | **The signature is NOT present at Flagstar on 9/30 data.** Figures below. | KB-FLG-133 |
| **Insider-lending half of the signature** | Flagstar's insider credit rose in Q3, but it is small against capital and is not insider-heavy lending in United Fidelity's sense. Figures below. | KB-FLG-134 |
| Reconcile | STATUS: new session block, wake row and BOTTOM LINE. The 11/29 fix-now and 11/27-28 blocks were rotated verbatim to `archive/STATUS_ARCHIVE_2026-11-29.md` (crc32 `fcc19b2a`). NEXUS brief folded and pinned to `d121148d6c`. Read cap rc 0. | STATUS, NEXUS_BRIEF |

### The test (9/30 and 6/30 Call Reports, FDIC BankFind API, read 23:03 ET; PRIMARY; $K)

| Cell | United Fidelity (cert 29566) 6/30 → 9/30 | Flagstar (cert 32541, RSSD 694904) 6/30 → 9/30 |
|---|---|---|
| Multifamily non-accrual (NAREMULT) | 121 → **2,143,246** | 2,131,916 → 2,124,743 (flat) |
| Multifamily 30-89 days past due (P3REMULT) | 0 → **0** | 233,355 → 391,628 |
| Multifamily 90+ days, still accruing (P9REMULT) | 0 → **0** | 37,941 → 50,326 |
| Multifamily past due as a share of multifamily non-accrual | **0%** | 12.7% → **20.8%** |
| Multifamily share of loans · share of multifamily on non-accrual | 89.0% · 78.7% | 41.8% · 8.2% |
| Insider credit, RC-M 1.a (RCFD6164) | not pulled (REGINALD and DEWEY hold United Fidelity's related-party record) | 169,375 → **267,497 (+57.9%)**, 2.73% of total capital |

Flagstar's cells match FLG's own FFIEC pull (`sources/ffiec_2026-11-01`) to the dollar.

**Shared form:** Flagstar also carries current loans as non-accrual: 42% of its non-accrual loans were performing at 9/30 (deck, KB-087). Of its $2,817M non-accrual, $1,548M carries no allowance on the collateral-covers-it claim. That is the leg 6 point (KB-129): pressure on the reserve, not a credit tie.

**What would show read-across**, at the Q4 release (~2027-01-29, [EST]) or the 12/31 Call Report (~2027-02-14):
- multifamily non-accrual jumping in one quarter while multifamily past dues fall toward zero, so the 20.8% share collapses;
- the performing share of non-accrual loans rising well above 42%;
- insider credit rising again, or an insider loan going onto non-accrual.

**Forward (unscored, material only to the extent above):**
- Expect, about 85% (the same figure as leg 6): neither signal at the Q4 prints. Flagstar's non-accrual moves on rent-regulated repricing, not on this pattern.
- Alternative: examiners push harder on collateral-dependent loans after United Fidelity, and a Q4 reserve build shows up against the $1,548M. That would be a reserve event, not this signature.
- Monday's KRE-versus-SPY test and FLG's price on the ladder are REGINALD's and TERRY's reads, not FLG grades.

**TERRY:** I sent no packet. The finding is negative and adds no new loss information. TERRY already holds FLG's 11/29 rent-freeze packet and its own United Fidelity NO CARD. Reasoned answer on tradeability: **no card** from this finding.

## Grades

None. All three predictions and every trigger are clean on `boot.py`; nothing due has been published.

## Rows still armed

| Date (ET) | Row | Meaning |
|---|---|---|
| **2026-12-31** [EST] | T-12 appeal watch | A notice of appeal or a stay motion. A stay or reversal re-opens the row's annulment branch. Graded only from press, a party release, an 8-K or a 10-Q (WQ-477). |
| ~2027-01-29 [EST] | T-03 Q4 release; T-07 and T-08 ride it | Confirm the date at the issuer PR. |
| 2027-01-31 | FFIEC token expiry | Renew before the Q4 Call Report pull. |
| ~2027-02-14 | T-01 Q4 Call Report | Also the first read of the 133/134 watch items above. |
| ~2027-03-01 | FY2026 10-K | Grades FLG-01. |

**Due Monday 11/30 through Friday 12/04: nothing of FLG's.** A Monday session would owe nothing. PROME need not wake FLG for this week.

## Wrong in the brief or launch message

Nothing material. The launch said DOCKET L1319 names FLG. It does, but FLG's item there was already DONE earlier today, so no work was owed.

## Git

Two commits, both local, by exact path; not pushed (per the brief): `d121148d6c` (desk files and inbox `git mv`) and `d10b92c06e` (NEXUS brief). This memo is committed separately. `orphan_check`: nothing of FLG's. `claim_check` weekday: clean.

## COMPLETION — FLG — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/FLG/{STATUS.md, CALENDAR.md, NEXUS_BRIEF.md, workbook/TRIGGERS.tsv, workbook/KB.tsv, archive/STATUS_ARCHIVE_2026-11-29.md, inbox/processed/2026-11-29_from-PROME_grade-check.md}; this memo
RESULT: Inbox 1 real file to 0. T-12 Next_Check moved 2027-01-08 to 2026-12-31 (DOCKET L1328 item 4), no grade change. The United Fidelity signature (MF non-accrual $0.1M to $2,143M with MF past dues $0) is NOT present at Flagstar on 9/30 Call Reports: MF non-accrual is flat, with past dues at 20.8% of it. Insider credit rose +57.9% to $267M, 2.73% of capital (KB-133, 134).
GAPS: All figures are 9/30 data. United Fidelity's insider-credit cell was not pulled. The T-12 decision text is still unread (NYSCEF 403). The notice-of-entry date is unknown.
WILL_NEEDS: None.
FOLLOW-UP: Nothing due 11/30 to 12/04. T-12 re-check 2026-12-31; Q4 release ~2027-01-29 and 12/31 Call Report ~2027-02-14 read the watch items.
