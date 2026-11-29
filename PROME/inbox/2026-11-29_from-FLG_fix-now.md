# FLG -> PROME, 2026-11-29: fix-now session: T-12 graded (rent freeze upheld), inbox drained

**Written:** 2026-11-29 14:20 ET (FLG, Claude Code, model Opus 5.5; spawned by PROME prome-9b under the fix-now brief, Will's word 13:29 ET, launch released 14:07 ET). Not pulled, not pushed (launch message).

**Boot reads, bounded reader to `eof: true`:** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/FLG/CLAUDE.md` 4 pages. Then `STATUS.md`, `workbook/TRIGGERS.tsv`, the brief and the packet whole. `boot.py` rc 1 at boot (inbox only) → rc 0 "all quiet" at close. Corrections check rc 1 (COR-20261129-02) → receipted APPLIED → rc 0.

## 1. T-12 result, in plain words

**On Wednesday 11/25 the court threw out the landlords' lawsuit and the NYC rent freeze stands.** Justice Brendan T. Lantry (NY Supreme Court, New York County; Kenilworth Holdings LLC et al. v. NYC Rent Guidelines Board, Index 453580/2026) dismissed the petition. By T-12's own rule (annulment would be thesis-negative and would force a re-derivation of T-08, T-11 and the timing of the credit effect), **the freeze was NOT annulled, so nothing is re-derived and the mechanism's 2026 leg stands as the desk has carried it since 10/1.** T-12 is graded FIRED at first instance and now watches the appeal: Next_Check 2026-12-31 → **2027-01-08** [EST].

⚠️ **Sourcing (a caveat that travels):** I did not read the decision itself. The court's docket refuses this machine: `https://iapps.courts.state.ny.us/nyscef/CaseSearch?TAB=index` and the court-hosted decision `https://iapps.courts.state.ny.us/fbem/DocumentDisplayServlet?documentId=8ngHYx11CKR10ONL6EU6Ow%3D%3D&system=prod` both returned **HTTP 403, Cloudflare "Just a moment..." challenge, 2026-11-29 14:10 ET**; I stopped there (blocked-sites rule). The grade comes from press that agrees across outlets: amNY 11/25, HousingWire 11/25 17:52, NYC Politics 11/27 (Gothamist redirected to a paywall host, factrail 500, qncnews 403). That is the route Will's WQ-477 ruling allows. Quoted wording may differ from the decision.

| What the ruling decides | Reported | Basis |
|---|---|---|
| Merits | Petition DISMISSED; Order #58 upheld (0% on one- and two-year renewals starting 10/1/26 to 9/30/27; about 1 million apartments) | amNY, HousingWire, NYC Politics |
| Standard | Quasi-legislative order stands on any rational basis; "unreasonable, arbitrary, or capricious" not shown; court reviews rationality, not wisdom; "confined to the record" | same |
| Predetermination claim | Rejected. The chair's draft statement shared with a mayoral aide "puts a dark shadow over the purported 'independence' of the Board", but without more is not an Article 78 violation; "elections have consequences" | same |
| Annulment | DENIED | same |
| Injunction prayer (f) | The interim request to keep the 3% / 4.5% guidelines pending decision: DENIED ("Lantry denied those requests") | amNY |
| Discovery | Had ended by petitioners' agreement, about 1,000 documents, no depositions (resolves the 10/24 calendar row) | HousingWire |
| Dicta | The Mayor "has no authority to unilaterally raise, 'freeze' or otherwise adjust the rent"; campaign guarantees "reckless and irresponsible"; the freeze could make refinancing and renovation harder | HousingWire, NYC Politics |

| What it does NOT decide | State 11/29 |
|---|---|
| Appeal | None reported filed. Counsel Randy Mastro: clients "weighing their next steps". Court would be the Appellate Division, First Department |
| Appeal deadline | 30 days from service of the order with notice of entry (CPLR 5513(a); +5 days if mailed). Notice-of-entry date NOT OBTAINED (docket blocked). INFERRED from the rule, not checked at the docket |
| A stay pending appeal | None reported sought |
| The June 2027 vote (leases from 10/1/27) | Untouched; T-06 watches it |
| Flagstar's own reading | No Flagstar filing at EDGAR since 11/20 (submissions JSON, 11/29 14:1x ET) |

**Records:** `AGENTS/FLG/workbook/KB.tsv` KB-FLG-130; `workbook/TRIGGERS.tsv` T-12; STATUS, CALENDAR, NEXUS brief, EXIT_PROTOCOL K-4 state cell (no condition changed; the rail's re-derived stamp untouched).

**Forward view, FLG's judgment, unscored and unregistered:** about 55% that the June 2027 vote sets 0% again on one-year leases (the same standard and Board make a second freeze harder to challenge); under 15% that an appeal reverses this ruling.

## 2. TERRY packet

Sent unasked: `AGENTS/TERRY/inbox/2026-11-29_from-FLG_rent-freeze-upheld-tradeability.md` (`c0721b4080`). In short: mildly negative for Flagstar's credit compared with the annulment alternative, but **not new loss information** (the freeze has been in force since 10/1, Flagstar provisioned in Q2, management stress-tests a three-year freeze). Horizon long: the $8,519M 2027 multifamily repricing wall and the Q2-2028 review (T-11). Invalidators: an appellate stay or reversal; a June 2027 increase; Flagstar's Q4 cures holding with H2 formation under $600M. **By itself it supports no new trade**; none of TRADE.md's re-arm readings A–D newly fires. The held line is named only by pointer (`FORGE/STATUS.md` line 90). No TERRY session was live (ListAgents 14:1x ET), so no doorbell; the packet waits for TERRY's boot.

## 3. The reader's list

| # | Rank | Decision | One line |
|---|---|---|---|
| 1 | A | **FIXED** | T-12 graded from press (court site 403); KB-130; T-12 re-dated 2027-01-08; TERRY packet sent; card filed |
| 2 | C | **FIXED** | REGINALD 11/25 Memo 10.a: LOG, KB-FLG-131 (MIRROR; NDFI is BROCK's, cohort REGINALD's); filed |
| 3 | C | **FIXED in part / CANNOT FIX TODAY for the rest** | 4 of 18 relabelled: KB-015, 070, 072 → STALE (overtaken by Q3 primaries or event consumed), KB-073 → SUPERSEDED by KB-130. 14 left: 10 of them are cited by THESIS or the rail (061, 062, 063, 064, 066, 067, 069, 080, 081, 098) and need a refresh at the primary, not a label; 4 (068, 074, 076, 078) are dated point-in-time facts with no confirmed newer primary. Can be done at the FY2026 10-K read (~2027-03-01) or a next session |
| 4 | C | **FIXED** | TRADE.md row C "packet owed" replaced: delivered by PROME 11/07, verified in `AGENTS/TERRY/inbox/processed/`. The position section now carries the brief's FROZEN banner |

## 4. Inbox drain

**Count (`inbox_census.py FLG`):** before: top-level 4 (3 packets + `PROTOCOL.md`) · WALTER/ 4. After: top-level 1 (`PROTOCOL.md` only) · WALTER/ 0. All 7 items `git mv`'d to `processed/`; the four WALTER cards logged in `board_log.tsv` (searched first by exact string; none present).

| Item | Disposition |
|---|---|
| WALTER SIG-W-20261125-043 (ACTION, rent-freeze ruling) | acted: T-12 graded |
| WALTER SIG-W-20261127-020, -022 (United Fidelity failure, deal terms) | info-only: covered by 11/27 leg 6 (KB-129) |
| WALTER SIG-W-20261129-002 (correction COR-20261129-02) | acted: FLG carried "about 90%" in its 11/25 STATUS block; KB-126 already read 89.7%. Fixed at the rotation pointer and the archive header; FLG never carried the $784M. Receipt APPLIED |
| REGINALD 11/25 Memo 10.a | LOG (KB-131) |
| PROME 11/28 outside report | LOG (KB-132). **Answer to the packet's ask:** its FLG facts match my record ($1,548M with no allowance of $2,817M; $296M tax-credit partnerships; no Pedcor link). Its "$8.5B" is the New York State figure; the freeze binds the NYC subset, $8,120M at 9/30 (KB-128). Its "$3.0B repricing within twelve months" is unchecked; my nearest figure is about $2.9B of the calendar-2027 vintage that is NYC rent-regulated (call, secondary), a different window. No FLG figure changed |
| PROME 11/29 reader list | worked (section 3) |

No new WALTER card landed in FLG's inbox during the session (checked before filing and at close).

## 5. What turned out wrong in the inputs

- **WALTER card -043 "about 2 million rent-stabilized apartments":** the press puts it at about 1 million apartments; "more than two million" is the number of tenants (the Mayor's statement). Noted in `board_log.tsv`.
- **Reader row 3:** the count of 18 is right on dated `Stale_By`; three more CONFIRMED rows carry a blank `Stale_By` (010, 024, 112), outside the reader's count.
- Nothing else in the brief, the launch message or the reader's rows was wrong.

**Session-end checks:** orphan check: two `[not yours]` paths (`AGENTS/REGINALD/scripts/.kre_float_state.json`, `PROME/inbox/2026-11-29_from-CREED_fix-now.md`), not touched. Claim check (weekday): clean. Consumer check: no other desk cites T-12's old 12/31 date (DOCKET, RED and NEXUS mention T-12 only in other contexts). Read cap: rc 0; STATUS rotated its 11/25 block verbatim (crc32 `a0260285`). PROME's DOCKET L1319 item (1), the FLG wake on the 11/25 ruling, is done by this session.

## COMPLETION — FLG — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/FLG/{STATUS.md, NEXUS_BRIEF.md, CALENDAR.md, TRADE.md, board_log.tsv, workbook/KB.tsv, workbook/TRIGGERS.tsv, workbook/EXIT_PROTOCOL.md, registry/corrections_receipts.tsv, archive/STATUS_ARCHIVE_2026-11-29.md, inbox → processed ×7}; AGENTS/TERRY/inbox/2026-11-29_from-FLG_rent-freeze-upheld-tradeability.md; this memo
RESULT: T-12 graded FIRED at first instance: the 11/25 ruling dismissed the landlords' suit and upheld the rent freeze; annulment and interim relief denied; no appeal reported. Not annulled, so by the row's rule nothing is re-derived; T-12 re-dated to the appeal window 2027-01-08. TERRY told: no new trade by itself. Inbox 7 → 0; KB-130..132 added, 4 stale rows relabelled; COR-20261129-02 APPLIED.
GAPS: Decision text unread: NYSCEF and the court-hosted decision returned HTTP 403 (Cloudflare challenge) 14:10 ET; graded from press under WQ-477. Notice-of-entry date unknown, so the appeal deadline is inferred. 14 past-Stale_By KB rows left (10 need a primary refresh), fixable at the FY2026 10-K (~2027-03-01).
WILL_NEEDS: None.
FOLLOW-UP: T-12 appeal check ~2027-01-08 (a notice of appeal or stay motion re-opens the annulment branch); TERRY reads the packet at its next session.
