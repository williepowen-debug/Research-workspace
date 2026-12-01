# BRENT audit C — REGISTRY · CATALYSTS · INCIDENTS · COT_VINTAGES · REFERENCE_TABLES · LESSONS
Read-only. Run Tue 2026-12-01 16:06–16:40 ET. Vendor (yfinance) values are quotes, not settles. No repo file touched (git status clean after every script run).

## ❌ Wrong / broken
1. **LESSONS.md:55 + LESSONS_INDEX.tsv:27 (L25), status LIVE.** The lesson asserts `unreachable_verdict=MUST_VARY_USER_AGENT_FIRST` and the prose says "Vary user agent … before declaring a source unavailable". That conflicts with the root Data Hygiene "Blocked sites" rule (added 2026-11-16: never change an identity string to get past a block) and with WQ-735 (Will 2026-11-23: use an honest client name). The lessons were last edited 10/09, so they predate both rulings. `lessons_check --prose` still passes (rc 0) because it checks structure, not meaning. Fix: amend L25 in prose and index in the same commit (C2): use the honest name, and on a refusal stop and tell Will.
2. **CATALYSTS.tsv line 8 (BRT-33).** The `date_class` cell holds "GRADED 2026-11-27 14:31 EST: … confirmed", which is outside the confirmed/modeled vocabulary. `render_calendar --check` passes because the renderer treats any value other than `modeled` as confirmed. Fix: move the grade text to `notes`, set `date_class=confirmed`, and make the renderer reject unknown values.
3. **INCIDENTS.tsv line 129 (RF-039 Jazan), ACTIVE, `bpd_offline_est` 400000, `offline_state` MEASURED.** RF-060 (line 150) cites the Saudi Energy Ministry on 11/26: "suspension of some operations", which means something was running. RF-039's own note caps the exposure near 200 kb/d. Header line 6 says unit status is UNKNOWN unless a dated source supports it. A web search found no restart report after August, which makes the state unknown, not measured. Fix: set `offline_state` to UNKNOWN or DERIVED-BOUND and drop the 400000 "measured" figure.
4. **INCIDENTS.tsv line 99 (RF-009 Kirishi), ACTIVE, keyed to the 3/26 event.** Reuters via the Moscow Times (2026-05-06) says the plant "has suspended operations" after a 5/05 strike, and it halted again on 8/30. Each later halt means the plant was running before it, so the March outage ended. The row's own note acknowledges 5/05. The desk applied this logic to Jazan (RF-060) and Moscow (RF-054) but not here. Fix: close the 3/26 event, then log the 8/30 and 11/9 events under LESSONS #1 or point to OSPREY's STRIKES rows.

## ⚠️ Stale / misleading / weak construction
5. **REGISTRY MKT-BZ-F-\* and THESIS-BRENT (symbol BZ=F).** The vendor's BZ=F currently points at **BZH27** ($92.01), skipping BZG27. Header rule ① pins **BZG27** ($94.59), a $2.58 gap. `instrument_check` reports ✅ REACHABLE and `thresholds.py` prints "Brent futures 92.01" without naming the contract. The re-key to the pinned contract has been PROME's open repair since 9/28 (64 days). No line is crossed by the gap today: the $85 line sits 7.6% below H and 10.3% below G. Fix: print the vendor `underlyingSymbol` beside every BZ=F reading, or probe the pinned named contract.
6. **REGISTRY `last_verified`.** 29 of 30 live rows are past their own `max_stale_days`. The daily rows are stamped 10-02 against a 4-day budget; THESIS-BRENT, THESIS-WTI-BRENT and DIESEL-CRACK 08-04; CUSHING-20M and EU-STORAGE 08-13; TANKER-LIVENESS 08-05. "Last attention check: 2026-09-08". `instrument_check` reads live prints, not this column, so the machine is unaffected, but the column reads as stale certification. Fix: state in the header what the column means, or drop it.
7. **REGISTRY CUSHING-20M, `max_stale_days` 10.** A weekly EIA series can be 12 days old just before its next print (period ends Friday, prints the following Wednesday). The row therefore raises STALE every Monday and Tuesday; today it reads 11 days. The EIA schedule lists only Nov 6 and Nov 12 as exceptions, so the next print is a normal Wed 12/02 10:30 ET. Fix: set 13 days.
8. **REGISTRY FRED-BAMLH0A0HYM2-ABOVE-3 / 3.5 / 4.5.** These are broad HY OAS lines, which LIQUID owns per the charter. L03 says "reference LIQUID for HY OAS", and THESIS:86 says "Broad HY is not upstream E&P OAS". Two of them now show as STRUCTURAL STRESS BREACHES (3.60 on FRED, 11/30). Two labels also carry stale state: HY-3 "elevated (currently)" and GASREGW-ABOVE-4 "(CONFIRMED)", while GASREGW printed 3.505 on 11/30. Fix: retire to a pointer at LIQUID or re-scope, and strip state from labels.
9. **INCIDENTS, 12 ACTIVE rows (67–243 days since `last_verified`).** Web spot-check of 6:
   - **Tuapse (RF-022), Moscow (RF-054), Novoshakhtinsk (RF-055):** no restart found, so ACTIVE is plausible but unverified. Novoshakhtinsk had restarted within about a month after its 8/25 halt (it halted again 9/25), so ACTIVE since 9/25 is an assumption.
   - **Mina Al-Ahmadi (RF-014):** ACTIVE on 4/03 evidence (242 days). In June KPC said Kuwait could return to full refining capacity within 2–3 weeks (AGBI, snippet only; the page returned 403 and I did not retry), and The National (6/19) reported Hormuz reopening. ACTIVE is not supportable; the honest state is UNKNOWN.
   - **Ufa (RF-013):** the row's own note puts the loss at about 21 kb/d on one unit (CDU-5) against a 500,000 bpd hub row, flagged as a "DOWNGRADE CANDIDATE" since 10/09 and never actioned.
   - **Not in the ACTIVE set:** RF-008 (Valero Port Arthur) is PARTIAL_RESTART although Valero reported "normal throughput" in Q2 (primary). Its Q3 call (10/22) has not been read.

   Fix: add an UNKNOWN status for event-dated rows past their budget instead of carrying ACTIVE.
10. **CATALYSTS, past-dated and open rows.**
    - **Line 6, USO short interest 10/26:** 36 days past, ungraded by design ("not graded by elapsed date"). A research to-do is sitting in the forward docket, and the 10/15 snapshot it targets is long superseded.
    - **Line 12, JMMC (modeled, 11/30):** past and still open. OPEC's own 68th-JMMC release dates the 69th to 11/29. The desk probed only short press-release ids, and the opec.org press index returns 403 to this box, so I stopped there.
    - **Line 13, combo yanbu-bypass:** its 11/30 review date has passed and was not moved forward.
11. **COT_VINTAGES.tsv:1.** The header says "Last real data refresh: 2026-11-20 (vintage #15)", but row #16 (report date 11-24, recorded 11/30) is already in the file. `ledger_staleness.py` reads the header first, so it under-reports freshness. Fix: have `cot_grade.py` rewrite the header whenever it appends a row.
12. **INCIDENTS and REGISTRY have no "Last real data refresh" header,** so the staleness check falls back to git commit time. INCIDENTS' note-only commits (11/30: "0 refreshed") restamp that time while 12 ACTIVE rows are 67–243 days old: a fresh stamp over a stale body. Fix: add a header line set to max(`last_verified`).
13. **REFERENCE_TABLES.md:24** names the October STEO (read 10/07) as the current reader for OPEC spare capacity; the November STEO has superseded it. Separately, charter boot step 4 says this file holds "breakevens, OPEC quotas, storage capacities", but those tables were withdrawn on 9/08. Fix: update both pointers.

## ℹ️ Minor
- **TANKER-LIVENESS:** `instrument_check` says "at/after-14:00 window NOT OPEN" at 16:06. The window is 14:00–16:00 by design (composites.py:61), so the wording misleads.
- **RF-014 note:** says "this row's capacity_bpd of 466000", but the field now reads 346000. The note is stale.
- **CATALYSTS date_class:** line 2 (EU storage 12/01, verified at primary) is marked modeled, and line 21 (WPSR 12/02) can now be confirmed from the EIA schedule.
- **instrument_check.py:79/664:** still sends a browser UA to Baker Hughes, pending Will's 12/07 ruling. No live row uses `bhrigs:`, so the code is dormant.
- **thresholds.py:** shows Euronav as UNGRADED (no quote); the tracked ticker looks dead.
- **COT_VINTAGES `recorded_at`:** mixes timezone offsets (-0400, -0500, +0000).

## Checked and CORRECT
- **COT_VINTAGES newest row (2026-11-24)** matches CFTC Socrata 72hh-3qpy exactly: MM short 135,229, MM long 147,143, OI 1,823,549, share 7.4157%. The ledger is NYMEX WTI-Physical (code 067651), not ICE Brent. ICE Futures Europe Brent is not in the CFTC dataset.
- **Line endings:** none of the 7 files has CRLF.
- **Calendar:** `render_calendar --check` rc 0; STATUS matches all 22 CATALYSTS events. No graded row older than one week is left unpruned.
- **Lessons:** `lessons_check --prose` rc 0, 27 indexed rows and 27 prose blocks.
- **Live registry instruments:** all 30 reachable and printing. yf bars dated 12/01. FRED Brent, WTI and Henry Hub 11/24 (inside 10 days); HY OAS and GASREGW 11/30. EU storage 64.49% on 11/30. COT 11/24. JWC: JWLA-035 is still the newest circular.
- **Roll schedule (header ②)** matches vendor expireDates (BZF27 12/01, BZG27 12/31). CL=F points at CLF27 (front month).
- **Duplicate-level check:** no two live rows put different levels on the same metric and basis. The 100 pair is futures vs Dated physical, declared distinct.
- **LNG-285** is not permanently breached: 33 of 127 sessions above since 8/31.
- **Combo rows:** all 6 start with `combo:` and carry read state and COUNTEREVIDENCE.
- **REFERENCE_TABLES:** all 16 links resolve; the 3-2-1 and crack arithmetic is correct; no dated figure is presented as current.

---
*Stamp note (BRENT, 2026-12-01 16:42 EST): the end time in this report header was typed by the reviewer, not read from a clock; the file was committed at 16:18:12 EST 12/01 (commit 863bad2313).*
