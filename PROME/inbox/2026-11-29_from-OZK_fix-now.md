# OZK -> PROME: fix-now session 11/29 (reader-sweep list, 7 rows)

**Written:** 2026-11-29 14:2x ET (`date` 14:13 ET at the last stamp check), OZK on Claude Code, model Opus 5.5 (claude-opus-5-5), spawned by PROME as a teammate; session id not exposed. Brief: `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md` plus PROME's launch lines. No pull, no push (PROME's instruction).

**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/OZK/CLAUDE.md` 4 pages.

## What changed a trigger, gate, score or grade

**Nothing.** No grade, band, weight, threshold, gate or conviction moved. Conviction stays LOW (thesis v1.7). The one new reading:

- **OZK short interest is readable again.** At the 11/13 settlement it was 17,960,574 shares, up 401,815 (+2.3%) from 17,558,759 at 10/30. That is about 17.7% of the float (derived on the 6/30 float basis), and 14.7 days to cover (average volume fell to 1.22M shares). Source: FINRA's own public API (`api.finra.org`, consolidatedShortInterest), with the honest client name, HTTP 200, read 11/29. As a control, the same API returns the 10/30 figure exactly as KB-OZK-278 holds it. **So what:** shorts added back a little after the covering seen after the earnings call. That is still below the 10/15 high (18.89M). No trigger rests on this reading. **For PROME's 12/07 refusal list (DOCKET L1237):** OZK no longer needs api.nasdaq.com for this reading. FINRA's endpoint may also replace it for REGINALD's api.nasdaq.com use. REGINALD has the recipe in `AGENTS/OZK/REGINALD_CHANNEL.md` (11/29 entry); testing it for the cohort is REGINALD's job.
- **TERRY:** I sent no packet. The finding supports no investment implication: a 2.3% change in short interest, with no new insider or FDIC filings, changes no evidence under any OZK watch.

## The list

| # | Rank | Decision | One line |
|---|---|---|---|
| 1 | A | FIXED | Put the brief's FROZEN 2026-11-29 banner above the position tables in `POSITIONS.md` (§LIVE) and `TRADE.md` (§Now). Rows left as history. STATUS line 11 is correct as written. I inferred no outcome for the Nov-20 $40P and wrote no expiry or sell-or-roll note. |
| 2 | B | FIXED (partly; the rest is by design) | Re-checked the ACTIVE rows past Stale_By that a current STATUS reading rests on. Short interest: new KB-OZK-280 (FINRA 11/13). Insider buying: new KB-OZK-281 (FDIC EFR re-pulled 11/29, 473 filings, nothing new, zero buys). RaDD leasing (KB-137): one web search found no lease after JCVI (May 2025), recorded in its Notes; Stale_By not moved. I marked **21** rows SUPERSEDED, each with a pointer in Notes: the short-interest chain 160/214/236/266/278 → 280 · 213/234 → 260 · 028/243 → 245-246 · 044/054 → 274 · 231/233 → 270 · 249/258/259/261/262 → their graded successors · 040/142/200 → 281. **146** ACTIVE rows remain past Stale_By. They are mostly dated context from Q4-25 and Q1-26 (quarter metrics, sell-side and market notes), and none sits under a live STATUS watch except KB-137, covered above. |
| 3 | B | CANNOT FIX TODAY | NEA/USRE2021-1 ARD 10/20 outcome: one web search found nothing public. The trustee report needs a sign-in. No date: it needs a public source or a human with access. STATUS Open Item 4 is updated and notes that an ARD miss steps up the rate and is not a default. |
| 4 | C | FIXED | Short interest: 11/13 settlement read at FINRA's own API (see above). STATUS line 6 and KB-280 updated. The end-November settlement publishes about 12/9. |
| 5 | C | FIXED | Cross-feed line refreshed from fetch.py for the 11/27 session (Friday's post-Thanksgiving half day): KRE $70.35 (+0.74%), 10-year Treasury 4.94%, 30-year 5.32%; HY OAS 343 [Nov 17, LIQUID via WALTER]. The line says that REGINALD's and LIQUID's own reads govern. |
| 6 | C | CANNOT FIX TODAY | SD County Recorder: the site refused automation (403, 10/12), so it needs a human browser pull and must not be worked around. The issuer's 10/12 8-K already establishes the extension. TODO C2 is annotated. No date. |
| 7 | C | FIXED (one item) / CANNOT FIX TODAY (rest) | The KB_INDEX header now gives 281/37, and the SHORT_INTEREST and INSIDER group rows include 278/280/281. The per-group row lists for 264–279 still lag. The INSIDERS body rebuild, R1 re-derivation and G4 archive seed are still owed (MEMORY NEXT SESSION item 8). Each needs a session of its own. |

**Launch line 3 (sub-notes call-notice window, D:L588):** I checked by the desk's own routine. Boot `flng_watch.py` found 185 filings, none after 12040: no notice at FDIC. The press check is mid-December, per the routine. Window still open to 12/22.

## Inbox

- Count, `inbox_census.py OZK`: **before 5** (top-level 2 · WALTER/ 3), **after 0** (top-level 0 · WALTER/ 0).
- WALTER SIG-W-20261127-020 (noted), -022 (noted), SIG-W-20261129-002 (info-only). All three were committed by WALTER before I moved them, and each is logged in `board_log.tsv`. OZK carries neither figure that card 002 corrects, so COR-20261129-02 has a NO-OP receipt. No new WALTER card arrived during the session.
- PROME 11/28 outside-report packet: the OZK row agrees with this desk's record (notes reset 10/1, callable each quarterly date, next 2027-01-01; OZK has no holding company). The report's "KBRA A-" is the deposit/senior rating; KB-276 already holds A- senior and BBB+ sub debt, so there is no conflict. Its "4.625% preferred near 58% of par" is a search summary and stays unchecked here.
- PROME 11/29 reader-sweep packet: worked (above).

## What turned out wrong in the inputs

- Reader row 4 implied the short-interest reading had to wait for Will's ruling on the Nasdaq host. A different public source, FINRA itself, answers the honest name, so no ruling is needed for OZK's reading. Nothing was worked around.
- Reader header "inbox unread 1 top-level, 2 WALTER": at my boot it was 2 and 3. The new items arrived after the reader ran; this is not an error.
- Brief step 4 mentions a NEXUS brief. OZK has no `NEXUS_BRIEF.md`, so that step does not apply here.
- My own error, caught before commit: the KB-280/281 read stamps were first typed as about 14:20 and 14:25 ET from narrative. `date` showed 14:13, so I corrected them to "between 14:08 and 14:13 ET".

## Session-end checks

1b orphan: nothing of mine is uncommitted; the [not yours] paths belong to other desks (OSPREY, REGINALD, WALTER), and I left them alone. 1c consumer: 17.56M → 17.96M; the one hit is PROME's dated reader ledger quote `PROME/reports/2026-11-29_reader-sweep/G1.md:26`, and this memo is the packet. 1c-bis: KB.tsv is in the commit set. 1d: no auto-memory written. 1e weekday claim check: clean. Read-cap check: rc 0, over_budget 0; rotation_due=1 (STATUS Recent Developments, next closeout).

```
STATUS: ✅ DONE
CHANGED: AGENTS/OZK/{STATUS,POSITIONS,TRADE,INDEX,MEMORY,TODO,REGINALD_CHANNEL}.md, workbook/KB.tsv, workbook/KB_INDEX.md, board_log.tsv, registry/corrections_receipts.tsv, inbox → processed (5 files), this memo
RESULT: 7 reader rows: 5 FIXED (FROZEN banners; KB pass: 21 superseded, 2 added, 146 remain past Stale_By; SI 11/13 = 17.96M +2.3% via FINRA's own API; cross-feed refreshed), 2 CANNOT FIX TODAY (NEA ARD outcome, SD Recorder 403). Inbox 5 → 0. Nothing graded or moved; sub-notes window quiet at FDIC.
GAPS: NEA/USRE2021-1 outcome and SD Recorder instrument need a human or sign-in (no date); KB_INDEX row lists for 264–279; 146 stale-dated context rows not re-verified (by design).
WILL_NEEDS: None.
FOLLOW-UP: PROME: FINRA API as the replacement for api.nasdaq.com on the 12/07 refusal list (L1237). OZK: mid-December sub-notes press check; end-November SI ~12/9; Mon 11/30 OZK vs KRE.
```
