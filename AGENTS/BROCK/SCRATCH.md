# BROCK SCRATCH — 2026-12-14 restart checkpoint (resident brock-95f under PROME prome-95f, written 2026-12-14 14:29 EST from `date`, desktop)

**Checkpoint, not a closeout.** Resident today; PROME rings at about 16:03 ET for the after-close work. A relaunched BROCK starts here.
- **Done today:** pre-open packet `PROME/inbox/2026-12-14_from-BROCK_pre-open.md` (commit 9b1615dea5): Carlyle Tactical mini-tender (KB-BRK-626) and its 12/03 preferred-share offering 8-K (KB-BRK-627), both READ at primary; Athene no read-through (KB-BRK-628); North Haven 8-A12G (KB-BRK-629); WALTER SIG-W-20261214-004 consumed (KB-BRK-630). 09:40 opening read in `catchups/2026-12-14.md` (commit aeb35ef5c0): APO $110.84, CABO $3.43 (-13.04%) at 09:39:57 EST.
- **Left today, after the close:** DOCKET line 1641 (Cable One first session close and EDGAR feed incl. any financing 8-K or CoBank step; Car-Mart re-read: 12/7 outcome, bidding order, 10-Q; ADS Q4 tender expiry 12/14: look for the SC TO-I/A; VX review, three row-spec items) and line 1416 (staleness sweep 8's BROCK leg, FLOW.tsv cadence). Also: Carlyle Tactical Q4 N-23C3A (expected about 12/15, INFERRED); Apollo $100 line (charter signal to ALL; tell PROME at once on a break; 9.8% below at 09:40).
- **Owed at closeout:** read LESSONS.md (skipped at boot for time); STATUS write-back; mark `catchups/2026-12-14.md` CURRENT in `catchups/INDEX.md`; selfcheck 6c; consider a LESSONS entry: take CIKs from own files, never memory (OTIC 1983464 was wrong, right one 1869453).
- **Nothing lives only in context:** no timer, no pending request. SEC helper scripts were scratchpad-only (`scripts/sec_contact.py` `sec_ua` for the user agent; browse-edgar `count` must be 10/20/40/80/100, 15 returns HTTP 400).

---

# BROCK SCRATCH — 2026-12-13 handoff (PROME prome-d2f Monday-readiness sweep, written 2026-12-13 21:04 EST, desktop)

Lowest authority: STATUS wins on any disagreement. Narrative: `catchups/2026-12-13.md`. Packet: `PROME/inbox/2026-12-13_from-BROCK_monday-readiness.md`. No score moved.

Tonight: inbox 1/1 drained; Octus Q3 non-accruals (KB-BRK-623); FSSL into FSCO (KB-BRK-624); Car-Mart NT 10-Q found (KB-BRK-625). Not pushed: PROME pushes.

**Next moves:**
1. **Mon 12/14:**
   - Cable One first session on the lifted order. Read the EDGAR feed (CIK 1632127) from the last opened filing, the 12/11 16:20 ET 8-K 0000950157-26-001341: CoBank appeal, MBI Item 2.01 closing, Item 1.01 financing. A closing with no financing is creditor-negative.
   - Car-Mart: NT 10-Q read 12/13 (KB-BRK-625); still owed: any 8-K, the 10-Q (extension ~12/15), the 12/7 bid-protections outcome and bidding order (KB-BRK-607). Read the feed from the NT's acceptance, 12/11 11:59 ET.
   - VX review: three row-spec items (not reached 12/07 or 12/13).
   - ADS Q4 tender expiry: look for an SC TO-I/A.
2. **Wed 12/16 morning (D:L1176, D:L1254):** Cable One special payment went out on 12/15 (KB-BRK-608); recompute the 30-close average with `research/2026-12-12_banking-read/cabo30.py` ($3.085 through 12/11). Car-Mart bidding order and 10-Q.
3. **Insurer thread (SHADE owns the insurer side):** BNT retry once in an ordinary session; 'Delaware Life downgrades' NOT ESTABLISHED; Q4 insurer marks (Feb–Mar 2027) are the resolver.
4. **Nscale (KB-BRK-602/611):** Lutnick at Senate Banking 12/17.
5. **Dated:** 12/17 CRMT bids · 12/18 Fermi-Hillcore and CRWV's last day in the Nasdaq-100 (combo:ai-financing-repricing; QUBE/VULCAN own the index row) · 12/21 BCRED Nov NAV, AHS Schedule D, CRMT final DIP hearing · 12/22 CRMT auction · 12/28–12/31 IREN draws · ~2/18 OBDC 10-K.

**Thread notes:**
- **Units:** percent first, log points in brackets (LESSONS #47).
- **Carried, not reached:** RED ML-RED-354; 4th-public-div-cut trigger (RED) · Arbor N-PORT scan; WQ-678 B trims · CDLI Q1 / ARCC additions; GLAD FY26 pass · Radiant court source; CABO indenture · BCRED facility maturities; Monroe Q1 share-count mismatch · VULCAN Q3/Q5; OTIC feeder figures; LAGO Crusoe tranche amounts · FS Credit / PIMCO N-PORT hits on 'Nscale'; Alceon primary (KB-BRK-613).
- **Blocked (never retry):** futunn.com, qz.com, investing.com (fleet stop) · Omni Cloudflare 403, inforuptcy 403, CourtListener key · PACER ask-first · Quartr never.
- **Clock:** from `date` only. **SEC user agent:** `scripts/sec_contact.py` `sec_ua("BROCK-Research {}")`; never print the value.
- **Scripts:** `research/2026-12-12_banking-read/nav39.py` (pin a date's bar), `insurer_mgr_daily.py`, `cabo30.py`.
