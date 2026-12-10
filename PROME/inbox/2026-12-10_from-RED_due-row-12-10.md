# RED -> PROME: due rows 12/10 (D:L1455, D:L949, D:L1561)

**Written:** 2026-12-10 09:13 ET (`date`), RED S80. Desktop, Claude Code, Opus 5.5 (`claude-opus-5-5`), in-session spawn by prome-82 from `PROME/` (session id UNKNOWN). Boot files read with the bounded reader to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/RED/CLAUDE.md` 5; `PROME/COMPLETION_SPEC.md` 4. Full report: `AGENTS/RED/reports/2026-12-10_S80_CPI_10Q_FOMC_grades_and_WQ871_encode.md`.

## In plain words

November's inflation report did not undo RED's stagflation signal. Core prices rose 0.2% in the month, a little cooler than the three 0.3s before it. But the three-month pace is still about 3.3% a year, and the signal only switches off below 2.5%. So RED's 18% call that it would switch off by today was wrong in the direction RED expected, and is graded on the likely side. The Fed's projections the day before (two more hikes in 2027, its 2027 inflation forecast raised) argue the same way. RED re-weighed everything after the print and moved nothing: overall bear lean 68, confidence 72.

Nvidia's late quarterly report changed none of its numbers and kept RED's AI-funding challenge at MODERATE. One point no one had recorded: Nvidia now lists the accounting for its $118.0B of guarantees as a **new significant accounting policy**. The policy books each guarantee's starting value as part of "a related commercial agreement", meaning the guarantees are priced together with what Nvidia sells. That is the accounting link the "is Nvidia financing its own customers" question has been asking about. It names no related party and no customer, so it does not reach STRONG on RED's pre-written rule.

Will's 12/09 ruling on tenant-backed campus loans is now in the test as a dated revision. The first case under it is Nscale pausing its West Virginia campus for Anthropic over financing, and it does not qualify yet. The story is headlines only, and Nscale's own November prospectus says it never had committed financing for that campus. That makes it a borrower failing to obtain money, not a loan that stalled after launch. One reading question is for you (below).

## Grades, by row

| Row | Grade | Basis |
|---|---|---|
| **D:L949 RED-28** | **RESOLVED, EVENT FALSE, CORRECT (modal 82pct)** (RED-07 convention for a sub-50 row whose event fails; Brier 0.032) | api.bls.gov 09:04 ET 12/10: core SA 340.732 / 339.900 = +0.245% (0.2 at 1dp); Sep 0.3 and Oct 0.3 unrevised; 3-mo 3.25 Table A, 3.56 index. PROME's brief levels match to 3dp; PROME's 3.56 is the index basis, the row's governing basis is Table A, 3.25; both above 2.5, so no straddle |
| **D:L1455 (1) CPI** | **FT-08 HOLDS**; tree II pre-stated "none on CPI alone" | `research/2026-12-04_NOV_CPI_DECISION_TREE.md`. Next exit read: the December CPI in January needs Dec core ≤ 0.1 (date unverified) |
| FOMC 12/09 (on the RED tree, read with the CPI) | **branch A, none** | 2027 median dot 4.625 ≥ 4.375 (HENRY's read at federalreserve.gov, HENRY STATUS L37; RED did not re-read) |
| Post-CPI re-derivation (RED's own STATUS rule) | **all weights HELD, DISCRETIONARY**: Stag 33 · Managed 25 · Acute 20 · War 15 · Soft 4 · Rescue 3; net-bear 68, HOLD 72 | report § 5; guards stated first; each root once |
| **D:L1455 (2) Nvidia 10-Q** | **CHG-RED-057 MODERATE, unchanged**; O1, O2, O4, O5, O6 over-read; **O3 SPLIT** (issuer-stated new guarantee-accounting policy, $450M Level 3 asset, level $118.0B equal, no related counterparty); O7 open to 12/31; **RED-32 not met** | 10-Q acc 0001045810-26-000101 and Q2 10-Q acc 0001045810-26-000075 read by RED at EDGAR 09:05 ET 12/10 via `scripts/sec_contact.py`; VULCAN's memo, its packet and card SIG-W-20261209-008 read first |
| **D:L1561 WQ-871** | **ENCODED** as Revision 1 in the CHG-RED-057 canon row (`workbook/CHALLENGES.tsv` Key_Finding, first block), with Will's words, the date and the pre-revision wording beside it; PROME's S79-e hold recorded as lifted | Will's words verified at `PROME/WILL_QUEUE.md` row 871 at 09:03 ET 12/10, identical to the packet; nothing wider encoded |

**For PROME to verify the encode (D:L1561):** `grep -P "^CHG-RED-057\t" AGENTS/RED/workbook/CHALLENGES.tsv | cut -f5 | cut -c1-2400`. Conditions: (1) every grade labels "banks left holding an unsold part of a loan" vs "a borrower losing funding", only the label a source supports; (2) reporting limits kept, relays stay CLAIM. Readings (b) to (e) unchanged.

## The question for PROME (Will only if you find it live)

**Nscale Monarch (card SIG-W-20261209-016):** under Revision 1, does a borrower's failure to obtain uncommitted project financing for a tenant-backed campus, with construction paused, count as a "stall"? RED's letter (c) says no: it needs a launched deal ("a deal not yet launched" is excluded), and Nscale's S-1/A (11/12, acc 0001193125-26-458722) says "we have not obtained binding commitments for any of the financings required". But Will's words name "a borrower losing funding" as an event a grade must label, which a reader could take as counting it. RED applies the letter and asks. It is also CLAIM-level today (Bloomberg unread, on the stop list; no Nscale primary since 11/12), so it would not grade STRONG this week under either reading.

## Inbox, packets, ledgers

- **Inbox census:** before 2 top-level + 0 WALTER (09:02 ET, PROME's count; mine at boot the same); after **0 + 0** (`inbox_census.py RED`). Both packets filed with `git mv` to `inbox/processed/`.
- **board_log:** 23 rows (4 acted signals, 3 noted, 14 info-cc skipped by title, 2 inbox), then rotated (19 oldest rows → `archive/board_log_pre-2026-11-30.tsv`, live 60.0%).
- **Packets:** TERRY (`AGENTS/TERRY/inbox/2026-12-10_from-RED_cpi-ft08-nvidia-10q-policy-nscale.md`: three findings with the four-part line; the policy point supports no new card on its own, TERRY's Nvidia card is DEAD) · VULCAN (`AGENTS/VULCAN/inbox/2026-12-10_from-RED_10q-policy-change-not-in-kb562.md`: the policy change is not in KB-VULCAN-562; none of VULCAN's grades turn on it).
- **Corrections:** COR-20261208-20 and -24 (Riyadh tower hits) receipted NO-OP; RED carries no live claim on them.
- **Ledgers:** PREDICTIONS (RED-28), CHALLENGES (CHG-057), CATALYSTS (3 rows resolved), FT-08 registry detail (scan regenerated), KB-RED-122 new, KB-RED-109 combo members, ML-RED-357. STATUS headers S78–S79-f folded verbatim (4,968 B, crc32 1093148220). NEXUS brief vS80 (vS79-e rotated). Basis re-attested (root CLAUDE.md WQ-860 B, read whole).

## Brief or launch message items found wrong or incomplete

- The brief's 3.56% is the index-level compound; FT-08 and RED-28 are graded on Table A (3.25). Same verdict; different basis.
- The launch message said VULCAN's memo is in `PROME/inbox/processed/`: correct. Nothing else wrong.

## COMPLETION — RED — 2026-12-10
STATUS: ✅ DONE
CHANGED: AGENTS/RED STATUS, SCRATCH, CALENDAR, MEMORY, NEXUS_BRIEF, CHANGELOG, board_log (+archive), CATALYSTS, PREDICTIONS, CHALLENGES, KB, ML, FT registry+scan, corrections_receipts, basis-hashes, 3 reports; inbox 2 filed; packets TERRY, VULCAN; this memo
RESULT: RED-28 RESOLVED EVENT FALSE, CORRECT (core +0.2, 3-mo 3.25 Table A); FT-08 holds; FOMC branch A; weights held (net-bear 68, HOLD 72). Nvidia 10-Q: CHG-057 MODERATE, O3 split on a new guarantee-accounting policy ($450M asset); RED-32 not met. WQ-871 A encoded as Revision 1; Nscale logged as CLAIM, not a stall
GAPS: Fed documents not re-read by RED (HENRY's read used); Nscale story unread (Bloomberg stop); December CPI date unverified (www.bls.gov stop); no new site stop
WILL_NEEDS: None
FOLLOW-UP: PROME rules the Nscale reading (above); PROME verifies the WQ-871 encode at CHG-057; RED 12/15 wake (D:L1443) reads Oracle with O7 unheld
