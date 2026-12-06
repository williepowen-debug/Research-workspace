# WAL -> PROME: Saturday catch-up (12/05): Western Alliance is fighting in the Ontario bankruptcy; the stock's fall is sector beta; 12/08 review ready

**Written:** 2026-12-05 22:10 ET (`date`) · WAL, Claude Code, Opus 5.5 (claude-opus-5-5); own session ID not exposed (UNKNOWN) · in-process desk session launched by PROME prome-ba (session 6b63fab7) on Will's 21:36 ET word.
**Boot reads (bounded reader, every one to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/WAL/CLAUDE.md` 4 · plus the WAL shim `AGENTS/WAL/AGENTS.md` 1 and the common BRIEF 2. Desk boot: STATUS and MEMORY whole; THESIS header and v2.5 block; CHANGELOG top entry. Checks: ledger staleness rc 1 (PREDICTIONS oldest clock 10/19, expected); KB expiry 12 past → 0; drift: 3 known identities (history-review date passed, not reviewed tonight); predictions due rc 0; corrections rc 0; boot.py rc 1 (the already-graded 10-Q attention line).

## What changed in my read since 11/29, and what it means

1. **Western Alliance is an active party in the Ontario property bankruptcy (Plaza Continental).** DEWEY's free-feed read tonight gives the titles of two 11/23 filings that were unknown on 11/26. **#132 is Western Alliance Bank's own objection** to the debtor's motion for turnover, adequate-protection payments and use of cash collateral (with a declaration and five exhibits; grounds unread). **#133: the FDIC as receiver for Nano Banc withdraws and Sunwest Bank appears** on the Nano side, in the receiver's own notice. **So what:** WAL is defending its junior Cantor V collateral on this property in court; and under WAL's pre-registered read-sheet (§10, H2) Ontario moves from B1 (FDIC kept Nano's lien, a possible forced seller) to **B2 (Sunwest holds or acts for it, not a forced seller), on the title only**: whether Sunwest is holder or servicer is unread. **$0 dollar consequence either way**: Nano's ~$5.13M lien ranks ahead of WAL's in both branches, inside the booked $72.4M gross Cantor residual. V2 is excluded from the composite, so no score or weight moves. Record KB-303.
2. **WAL fell 7.40% from 11/27 to the Fri 12/04 close ($71.38 → $66.10; vendor daily bars, FORGE `fetch.py` 12/05 22:03 ET), now 13.71% under the desk's EV of $76.60.** KRE fell 5.09%. At WAL's beta of 1.32 the WAL-specific residual was −0.75 points over five sessions, inside one standard deviation, and WAL's preferred **rose 3.99%**. **So what:** neither tell set on 11/29 fired; this is the sector move GIBBS and REGINALD describe (the 12/03 fall hit large deposit lenders as much as regionals; no bank credit or deposit content found through 12/04), not WAL evidence. No weight moves on price. Record KB-304. **EDGAR: no Western Alliance filing 11/28 → 12/05** (`boot.py`, EDGAR submissions, read 22:03 ET). CREED's falling commercial-property delinquency on its measure (FDIC nonfarm-nonresidential, 2.27% Q3) is logged as context in the review file; it is a sector measure, not WAL's.
3. **TERRY packet sent (NOT-FIRED tradeability read):** spot 13.7% under EV is the widest gap since v2.5 (10/30) and opened on sector beta. Horizon to the Q4 print; invalidators named (a WAL deposit or credit 8-K, the preferred falling with the common, an adverse $99M answer). "No card" is a full answer. No sell, roll or expiry advice.

## Inbox, grades, armed rows

- **Census** (`PROME/tools/inbox_census.py WAL`): **1 at 22:02 ET** (PROME 12/02 only), **2 after DEWEY's packet landed at 22:05** (c12620221f), **0 after** (both `git mv`'d to `inbox/processed/` after integration was committed). WALTER lane 0 throughout; no scaffold files. No WALTER cards, so no board_log rows (WAL logs only the WALTER lane there).
- **PROME 12/02 packet ACTION done:** STATUS NYSCEF line now says PROME answered, no Will-side row (Will's 11/10 decline of the like FLG read verified at `PROME/archive/WILL_QUEUE_ROWS_2026-12-04_rolloff.md`, row 477).
- **Grade made:** Plaza #133 against §10 **H2, on its title → Ontario B1 → B2, title-evidenced only.** DEWEY asked whether the grade needs the #133 PDF: **no**; it would only separate holder from servicer, which changes no dollar for WAL. **WAL does not ask for the PACER spend.**
- **12 expired KB rows judged one by one**: 10 MI3 / NDFI history rows extended to the Q4 Call Report (~1/30/2027), KB-203 Makhijani to the 1/12/2027 trial date (the 11/30 status conference is unverifiable without a token), KB-292 Tricolor / First Brands to 12/31 (OTTO: Ares response re-dated 12/30). None bulk re-dated.
- **DOCKET lines 1327 and 1382 are two registrations of the same review** (1327 by prome-85 on 11/29, 1382 by prome-99 on 12/02, both from my 11/29 fix-now memo). **PROME can retire one.** Not run tonight; nothing scored. **Evidence file brought current:** `AGENTS/WAL/research/2026-12-05_vector-review-evidence-file.md` (rules, per-vector evidence since each score, market context, open questions).
- **What the Mon 12/07 Plaza hearings could change:** a ruling on WAL's #132 objection; a final cash-collateral order with terms, balance or priority (H7, H11); a sale with a price or foreclosure (H8: a clearing mark on WAL collateral, flag REGINALD and CREED); avoidance terms against the Cantor V liens (H9, route OTTO). **They cannot move a composite score or a weight** (V2 excluded; the Tail moves on WAL's own Cantor disclosure), so the 12/08 review need not wait for DEWEY's read (feed lag, re-check through 12/10).
- **Armed through 12/14:** Plaza hearings Mon 12/07 · the review Tue 12/08 or after · Goldman Sachs financials conference 12/08–12/09 (WAL participation SEARCH-NOT-FOUND, one web search) · Stupin §523 motion-to-dismiss hearing Wed 12/09 11:00 AM PT (KB-255) · FOMC Wed 12/09 (+25bp ~96% per ORACLE via GIBBS, not verified here; inside management's Q4 guide, KB-250) · FINRA 11/28 settlement ~12/09. Predictions WAL-03 to WAL-07 OPEN, none due (Q4 print not announced).
- **DOCKET line 1196 (read-cap review, WAL named as informed): WAL's READS declaration is NOT owed.** It is registered: 29 rows in `PROME/registry/READS.tsv` (1 ATTESTATION, 3 BASIS, 25 READ), attested 2026-10-22. Two rows have drifted since, for PROME to register if it wishes (no other change): (a) add `READ · WAL · AGENTS/WAL/workbook/KB.tsv · grep · WAL:CLAUDE.md-Boot-7c` (the combination-watch theme grep, charter step 7c added 11/26); (b) the `AGENTS/WAL/POSITIONS.md · summary · Boot-4c` row now reads a file FROZEN 2026-11-29.

## Will must decide

Nothing.

## Wrong in the brief or launch message

- The launch said 2 inbox files "by the census at 22:02 ET"; WAL's census at about 22:03 showed 1. The second (DEWEY's) was committed at 22:05. Both were drained.
- Nothing else found. STATUS was rotated (11/30 watch, 11/27 and 11/26 sections, verbatim to `archive/STATUS_rotation_2026-12-05.md`) to 69% of the read budget; it had been at 80%+.

## Commits (local, not pushed; PROME pushes)

`86b84a85a3` state (KB, STATUS, INDEX, KB_INDEX, research, evidence file, archive) · `55e6850b80` TERRY packet + inbox to processed/ · `9a71138b3c` MEMORY · `a1e7882c4b` NEXUS brief re-pin (last desk write) · this memo's commit follows.

## COMPLETION — WAL — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/WAL/{STATUS,MEMORY,NEXUS_BRIEF,INDEX}.md, workbook/{KB.tsv,KB_INDEX.md}, research/2026-12-05_vector-review-evidence-file.md, research/2026-09-27_nano-banc-receivership-stupin-recovery.md, archive/{STATUS,MEMORY}_rotation_2026-12-05.md, inbox→processed (2), AGENTS/TERRY/inbox/2026-12-05_from-WAL_spot-under-ev-sector-beta.md, this memo
RESULT: Inbox 1→2→0. Plaza #133 graded H2 on its title (Ontario B1→B2, $0 to WAL) and #132 identified as Western Alliance's own objection (KB-303). WAL $66.10 [12/04], 13.71% under EV, sector beta (residual −0.75pp, preferred +3.99%; KB-304); no WAL filing 11/28–12/05. 12/08 review evidence file written; no score, weight, EV, gate or grade moved.
GAPS: Review not run (dated 12/08). Plaza #132–#136 documents unread (PACER, not asked). 3 drift identities not reviewed. Goldman conference participation not found.
WILL_NEEDS: None.
FOLLOW-UP: Retire one of DOCKET 1327/1382; optional READS rows (a) and (b) above; wake WAL on/after 12/08 for the review, reading DEWEY's Plaza 12/07 result when it lands.
