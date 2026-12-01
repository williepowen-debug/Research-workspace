# OTTO MEMORY

**Updated:** 2026-12-01, s051. Boot navigation and continuity; live metrics belong to STATUS/workbooks. Mistake patterns live in boot-read `LESSONS.md`. Prior memory preserved byte-for-byte in `archive/MEMORY_2026-10-19_pre-s031.md`; old entries are history, not pending work.

## Desk boundaries
- OTTO owns auto-fraud mechanisms, collateral evidence and identification of exposed counterparties. REGINALD owns bank sizing; BROCK owns CRMT financing grades and BDC marks; TERRY constructs trades and Will decides.
- Root/desk charter owns routing and evidence conventions. Use WALTER for new signals; a peer's own ask may receive a direct answer, with a parallel WALTER drop for any firing/new dated fact. Never edit a peer's canonical record.
- Runtime varies by session: s039 ran on Codex, s040 to s044 on Claude Code (Opus 5.5). Identify it at boot; explicitly read startup files and do not assume another runtime's memory auto-loads. Technical permissions do not change research, trade, spending or external-send approvals.

## Reading traps and canonical homes
- `LESSONS.md` is the single desk mistake-pattern reference. Do not recreate its rules here. Calibration and source limitations: `thesis/PREDICTIONS_ARCHIVE.md`; original probabilities come from git first appearance.
- Current scope distinctions: `workbook/PANEL_10D_SCHEMA.md` (collection/distribution/filing clocks, BLAST computed age); `research/2026-10-19_L708/VERDICT.md` (corporate/ABS/equity eligibility); `research/2026-10-19_quickwins/READOUT.md` (September extension caveat and Wilmington custody perimeter).
- Both systemic transmission legs remain disconfirmed. Strong fraud/recovery evidence cannot keep a failed funding/bank-contagion thesis alive. Source figures and dates live in STATUS/THESIS.
- Legal scope: confirmed charges are not adjudicated guilt. Keep narrow Tricolor trustee resignation separate from the broader Wilmington-exit allegation; current owner forecast is in PREDICTIONS, not an old memory bullet.

## Tooling — observed coverage, not permanent guarantees
- SEC: `data.sec.gov/submissions` and archive exhibits work with the configured compliant User-Agent. Avoid the previously blocked browse-edgar HTML route. Saved source documents/hash manifests live with each research result.
- Tricolor Ch.7 Verita: **12/01 Cloudflare block of this box** (HTTP 403 'Sorry, you have been blocked', TLS verify 0, POST 11/26-12/01): blocked per root rule, never work around it (Will asked 12/01; declined). Legitimate fallbacks: Will saves pages from his own browser into a manual/ folder; PACER (ask-first); the court's public calendars at txnb.uscourts.gov/judges-info/hearing-dates/judge-larson-hearing-dates (PDFs need pdfminer; WebFetch returns binary). Earlier: October25 verified augmented TLS thenHTTP403. Historical working recipe is POST `/document/list/6384` with PageSize2000 and the Go Daddy G2 intermediate added to a CA bundle. WebFetch's certificate failure is not absence of the docket. Never disable TLS verification.
- Kroll and CourtListener docket/REST pages were blocked in the9/30 session. CourtListener SEARCH works unauthenticated through DEWEY's read-only `recap_pull.py search`; use the case number and verify document identity. Tricolor trial is a future docket event in the calendar, not the old October2026 date.
- Equifax edition URLs use full month names. A guessed URL404 does not establish a missing edition. OTTO-10 remains NEEDS_VERIFY until the covering September edition, with its12/15 check.
- CourtListener SEARCH API now 401s anonymously (first seen 10/28; worked through 10/25), so DEWEY's `recap_pull.py search` needs a token: restored 11/11 with PROME's desktop token (DEWEY packet, no token in repo). Working route: per-docket RSS `https://www.courtlistener.com/docket/<id>/feed/` (newest 30 entries only, so older filings can be missed) + public RECAP storage PDFs. Verita POST worked again 10/28 (space retries). Details: WINTERKORN_MEMORY 10/28, ML-OTTO-344.
- `panel_10d.py` has no argparse: `--help` runs a full refresh. Use `--dry-run`.
- M&T official IR direct requests returned403 on10/19, while the web tool read its official deck/quarterly index and SEC supplied the filed release. Official webcast403; third-party transcript is labelled secondary. Do not claim a primary audio read.
- Fitch paid/full index access was declined10/14; no new account or paid-data authority. March aggregate values retired from hot STATUS; deal-level panel is a different instrument, not a replacement Fitch index.
- Cox Manheim pages: `coxautoinc.com/insights/manheim-used-vehicle-value-index-<month>-2026-trends/` and `...-mid-<month>-2026-trends/` all fetched with a browser User-Agent on 11/06, January to October. The old `site.manheim.com` and `/market-insights/` URLs serve stale copies with HTTP 200, so a 200 there is no evidence about the current month.
- The read-cap scanner flags any charter line with the word "read" next to a ledger name; step 3a is worded around it. `corrections_boot_check.py --scope` refuses a semicolon.
- `ledger_staleness.py --nudge` shows 🔴 on SHELF_ACTIVITY because it is both FROZEN and carries an old Cadence line. Nothing is owed; the banner governs.

- Tricolor auction instrument: Holman files a sworn monthly application by the 10th (¶13: vehicles sold, net sale proceeds); trustee's quarterly Form 1 has asset 52. Verita list dates are unpadded (11/6/2026), the POST takes `DocketNumber` alone, a `/tricolor/document/<id>` link sits in each `court-docket` card. `curl -L` the Go Daddy G2 cert (the plain http URL now redirects, leaving an empty file). Running pdfminer over a Holman PDF whole stalls on the vehicle exhibit, so cap `maxpages=9` or Read the page range.
- James memo endorsements can sit in an encoded font: `(cid:N)` decodes as chr(N+29). `pypdfium2` is not in `.venv`; the Read tool renders PDF pages. `shelf_halt_monitor.py` can exceed 60 s under EFTS limits; give it 180 s.

- NY Fed HHDC workbook map (Q3-2026 file): p.3 balances by type; p.8 auto originations by riskscore (<620 bucket is NOT OTTO-10's Equifax share); p.12 share of balance 90+ by type; p.14 flow into 90+ by type, rounded; p.26 auto flow into 90+ by age with an 'all' column, four-quarter sum, full precision. CARL saves the file under `AGENTS/CARL/research/<date>_HHDC_prep/raw/`; a card's cited path can be wrong, so `find` before calling a source missing.
- Verita: `DocketNumber` blank plus a date range lists every entry newest first; the docket number and `/tricolor/document/<id>` link sit in the HTML card above each `Document Name:` block. The G2 cert fetch must be plain `http://` with `-L`; `https://certificates.godaddy.com` fails its own name check.

- EDGAR company filings: read `data.sec.gov/submissions/CIK##########.json` (acceptance times, items, amendments), not the browse-edgar atom feed, which lagged 11/19. Car-Mart claims agent (omniagentsolutions.com/ACM) 403s this box (11/27): blocked, never work around it.

## LAST SESSION — s051, 2026-12-01 (Claude Code, Opus 5.5), boot + WALTER card 033
- Exeter October 10-Ds filed 12/01 15:49–16:00 ET (a day after the modeled date). OTTO-36 FALSIFIED (mean 21.00 vs 25.00; Brier 0.4225). Recovery row 🟠 → 🔴; no matrix score moved. OTTO-34 kept on its pinned ~12/30 filing, other reading recorded. ML-403/404.
- SEC 504s on archive exhibits are transient: the panel run's one HTTPError cleared on the next pull. `exhibit_text()` returns a (text, url) tuple.
- Evening sweep on Will's go: EART 2026-5 on file (ABS-15G 11/25; FTS caught it once indexed); FB first Ch.7 operating reports filed 11/30 (image scans: render with Read, pdfminer gets 13 words); VRM Facility Two lapsed 9/30; Verita blocked; OTTO-31 instrument named (DAEDALUS reply DONE). `research/2026-12-01_sweep/READOUT.md`; ML-405 to 412.
- Pull blocked at boot by other desks' dirty files; nothing pushed.

## SESSION BEFORE — s050, 2026-11-29 (Claude Code, Opus 5.5), PROME fix-now wave
- Reader-sweep list (6 rows) worked; memo `PROME/inbox/2026-11-29_from-OTTO_fix-now.md`. Nothing moved. V2's downgrade cell now carries THESIS v1.6's rung; Tier 2 screen PARKED (own gate, not a commission); L5 landed 10/20 (FLEET_MAP), WAL files stay in place (peers reference the path). STATUS rotated to §28, 70%.
- Lesson already in LESSONS ("rules carry conditions, state carries outcomes"): a mirror cell that says "owed" needs a check at the owner file each closeout; this one ran 24 days stale.

## NEXT SESSION — keep last
1. **Owed now:** FB McHenry successful-bidder notice (deadline 12/01 11:59 PM CT) decides the 12/04 vs 12/09 branch; US objection deadline 12/07 noon CT (Dkt 4160). EART 2026-5 pricing ~12/08 (compare coupons/spreads to 2026-4; combo:funding-cost review 12/10). Tricolor: Verita blocked, so the 11/30 sales-deadline outcome and the Holman November application (by 12/10) need another source or Will's word. Then BROAD's turn rule on the ~12/15 SDART/BLAST print; OTTO-34 on the ~12/30 EART filing; year-end grades 12/31 (OTTO-07/-11/-12/-31/-33) with the instruments named in each row.
2. **CRMT 12/2 suspension and 12/3 rollover documents:** BROCK grades; OTTO re-colours V9 only after. A servicer termination notice, a missed 12/3 with no extension, or conversion to Chapter 7 changes the case; a sale order with servicing continued changes it the other way.
3. **12/07 Manheim November** (use `MID_TO_FINAL.tsv` before any mid-month forecast). 12/09 FB sale (contested branch) + Chu FPTC; 12/10 Tricolor mediation hearing; 12/15 FB D&O; 12/16 Tricolor Chu D&O; 12/30 Ares. OTTO-33 grades 12/31 on its Prediction text (Manheim as a mediation party reads not met). SDT redesign question open (state before ~2027-02, no credit). OTTO-10 ~12/15, OTTO-11 STUCK keep their follow-ups. WQ-678 B deferred trims at a non-bounded session.
