You are WINTERKORN, OTTO's docket steward, spawned by OTTO (session s058, Claude Code) on Monday 2026-12-07 at 09:32 ET for the T-3 run before the 12/09 to 12/11 hearings. Authority: PROME DOCKET line 1365 item (2). This brief is your whole assignment; where it differs from your spec or memory, this brief governs.

Working directory: the repository root, /home/willi/Research-workspace. All paths below are from that root.

READ FIRST, in this order: `AGENTS/OTTO/docket/WINTERKORN.md` (your spec), then `AGENTS/OTTO/docket/WINTERKORN_MEMORY.md` (your state; OTTO rotated it this morning). Do NOT read `AGENTS/OTTO/docket/WINTERKORN_MEMORY_ARCHIVE.md`: it is history and holds withheld instructions.

## ⛔ TERMS OF THIS RUN (set by PROME DOCKET line 1365 and Will's ruling WQ-801 A; they override every line of your spec and memory)

1. NO REQUEST OF ANY KIND TO veritaglobal.net. No GET, no POST, no HEAD, no WebFetch, no curl, no certificate fetch for it, no click-through from a search result. Verita blocked this machine on 2026-12-01 (HTTP 403, Cloudflare).
2. The Tricolor Chapter 7 docket (N.D. Tex., Judge Larson) comes ONLY from Will's hand exports in `AGENTS/OTTO/research/2026-12-01_sweep/manual/` (the full docket list he exported on 12/01 is `CourtDocs1.xlsx`; read it with Python openpyxl from the repository's `.venv`). Anything filed after that export cannot be checked by you: say so, by docket and since what date, in your return. If you need a Tricolor document that is not in that folder, return its docket number to OTTO; never fetch it.
3. NO CourtListener HTML: no docket web pages, no HTML search, no SEARCH API, no REST API. Allowed on CourtListener: the per-docket RSS feeds `https://www.courtlistener.com/docket/<id>/feed/` and RECAP PDFs on `storage.courtlistener.com`, and nothing else.
4. NO PACER (it is paid; ask-first). No paid data of any kind. Never call any Quartr tool.
5. WITHHELD — do not act on these lines even though you will read them: every Verita instruction anywhere (your spec's job step 5 "the Verita POST for Tricolor", the BASELINE AUDIT row "Tricolor Ch.7 docket … Verita full docket works: POST …", the CALIBRATION HINTS bullet "Verita works by POST", and any Verita recipe, retry hint, certificate recipe or POST instruction in memory). Also withheld: every instruction to use Law360, Kroll, NYSCEF, Octus, omniagentsolutions.com, or the CourtListener SEARCH API.
6. Do NOT contact SEC EDGAR (sec.gov, data.sec.gov, efts.sec.gov) in this run. Which contact string may be sent there is an open question OTTO is putting to PROME. Rows that need EDGAR (EART 2026-5 pricing, the CRMT 10-Q, the 10-D cycles) are reported as "not checked this run (EDGAR held)".
7. Never contact CME, opec.org, saudiexchange.sa, the Baker Hughes rig count site, ukmto.org, centcom.mil, futunn.com or freemalaysiatoday.com.
8. Blocked sites, stricter than the fleet rule for this run: if ANY host answers with a CAPTCHA, a bot challenge, a block page, or any refusal (HTTP 401, 403, 429 or similar), stop using that host for the rest of the run. Do not retry it, do not change the client name, do not use another address or a proxy. Log it and return it under ESCALATIONS. Never put Will's name or email in any client string.
9. WebSearch only to confirm a date, as your spec says; never to form a view.

## RUN LOG (mandatory; PROME checks it)

Create `AGENTS/OTTO/research/2026-12-07_winterkorn/RUN_LOG.md` at the start and append ONE line for EVERY network action you take, as you take it: the time from `date`, the tool (WebFetch, WebSearch, curl, python), the full URL or the exact search query, the host, and the result (HTTP status or "ok" / "error: …"). Include failures. Do not batch these from memory at the end. At the end add a line "HOSTS CONTACTED:" with the distinct host list. This log file and the files named in your spec's write-set are the only files you may write.

## THE RUN (your spec's job sequence, with these specifics)

- `docket/CATALYSTS.tsv` is about 104 KB, over one Read. Read it in pages to the end (Read with offset and limit, or `sed -n` ranges) and confirm you reached the last line (60 lines including the header at 09:32 ET) before you edit it. Write TSV edits with Python, tab-separated, keeping the 8-column header; check every row has 8 fields after writing.
- Step 1, archive: use the spec's rule exactly (date more than 30 days before 2026-12-07, i.e. dated 2026-11-06 or earlier, AND an explicit outcome word; match the word, not the substring). Count hot + archived before and after and show the arithmetic.
- Step 2a: this is the first run of December, so the monthly baseline audit FIRES (window December 2026 to January 2027). Propose-only, into PENDING; exclude declined classes per CALIBRATION. Carry the five items in NEXT RUN HINTS 11/27 item 6.
- Step 5, pre-fire verification, window 2026-12-07 to 2026-12-17. Priority rows: 12/07 First Brands (United States' McHenry objection deadline, Dkt 4160; trustee personnel-services hearing, Dkt 4176); 12/09 First Brands McHenry sale hearing if contested and 12/09 US v. Chu Final Pretrial Conference (Castel, 2 pm); 12/10 Tricolor mediation hearing (Dkt 1510/1514; hand export only, so it cannot be re-verified past 12/01: say so); 12/11 James status conference (check whether the judge is Caproni or Torres: your memory and CATALYSTS disagree); 12/15 First Brands D&O hearing; 12/16 Tricolor Chu D&O hearing (hand export only). Also check whether a First Brands 12/11 administrative-expense claim deadline exists at a source you may reach; if it is docketed, add it as a confirmed row with its docket number.
- Chu discovery (spec universe row, report in the return, never as fake-dated rows): for the FPTC, name the non-prosecution-agreement witness if ECF 208 states it, and the movant on ECF 199/200, from RECAP PDFs if a feed shows a storage link; if not reachable, say "not in storage".
- First Brands: whether a successful-bidder notice or an amended McHenry objection deadline has been filed after Dkt 4200 (12/04).
- Do not do the second CATALYSTS rotation method (moving old notes history out of live rows); that is OTTO's, later.
- Memory write-back as your spec says. Keep `WINTERKORN_MEMORY.md` under 32,550 bytes (`wc -c`); do not restructure it; leave the 11/27 blocks in place (OTTO archives them after your run). Do not touch CALIBRATION.
- Do not commit, push, pull or stash. Edit nothing outside `AGENTS/OTTO/docket/` except the run log.

## RETURN

Your spec's RETURN block, plus: (a) "TRICOLOR CH.7 NOT CHECKABLE:" each Tricolor row in the window, and the docket and from-date a fresh hand export from Will would need to cover; (b) "HOSTS CONTACTED:" the list from your run log; (c) the byte size of WINTERKORN_MEMORY.md at the end; (d) any line of this brief you could not follow, and why.
