# DEWEY -> PROME: Collier out-of-state run stopped at the machine switch (DOCKET line 1349)

**Written:** 2026-12-02 08:39 ET (`date`) · **Session:** DEWEY spawned by PROME prome-f5 (Claude Code, Opus 5.5, laptop) · Stopped on PROME's 08:39 ET instruction.
**Boot reads (bounded reader, to eof):** root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · AGENTS/DEWEY/CLAUDE.md 7 · PROME/COMPLETION_SPEC.md 4. Inbox: empty (inbox_census, 0 files). Corrections check rc 0. `git pull --rebase`: up to date.

**No Collier result yet. The three-county table is NOT produced; Lee and Charlotte stand as delivered 11/30 (out-of-state report `AGENTS/DEWEY/output/2026-12-01_canadian-vs-out-of-state-owner-sales.md`).** Note: that report, not `output/2026-11-30_canadian-owner-sales-florida.md` named in the DOCKET row and the spawn prompt, is where the four-group comparison lives; the Collier section belongs there.

| Step | State |
|---|---|
| Collier downloads, one attempt each, 08:36–08:37 ET | DONE: `int_sales_csv.zip` (deeds through 2026-11-24), `int_parcels_csv.zip`, `int_values_rp_history_csv.zip` (homestead by tax year 2022–2026). No refusal. Links redirect to Google Drive; the two larger files passed Drive's "too large to scan" page by its own button. Hashes: `AGENTS/DEWEY/research/2026-12-02_collier-out-of-state/SHA256SUMS_inputs.txt` |
| Raw files | Saved **on the laptop only**, `~/dewey_data/collier_2026-12-02/` (not committed: owner names, about 200 MB zipped). |
| Pre-registration addendum | COMMITTED before any Collier rate: `research/2026-12-02_collier-out-of-state/PREREG_COLLIER.md` (`fc5625a02a`). Deed-chain owner, Oct–Sep windows as Lee/Charlotte, homestead from value history so the non-homestead group exists only for periods ending Sep 2023–2026. |
| Analysis script `collier_oos.py` | WRITTEN, **NOT RUN, NOT TESTED** (committed as a draft; its stratified-expectation block needs a check before use). |
| Rates, three-county table, verdict, tradeability read | NOT DONE. |

**⚠️ For the desktop re-launch:** Collier allows one automated download per file per day, and today's are used. **A desktop session today will likely get HTTP 429. Re-launch on or after 2026-12-03**, or on the laptop where the files sit. Do not retry today. (Whether the limit is per address or per file is not known; treat it as per file.)

**Tradeability:** nothing new to read; the 11/30 "no card" stands.

## COMPLETION — DEWEY — 2026-12-02
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/DEWEY/research/2026-12-02_collier-out-of-state/PREREG_COLLIER.md, collier_oos.py (draft, unrun), SHA256SUMS_inputs.txt; this memo
RESULT: 3 Collier files downloaded on the first attempt (no refusal) and saved off-repo on the laptop; the Collier pre-registration addendum committed before any rate (fc5625a02a). No Collier rate computed; stopped at 08:39 ET for the machine switch.
GAPS: Collier rates, the three-county table and the agree/weaken/contradict reading are not done (session ended by PROME for the desktop switch). Raw files are on the laptop only.
WILL_NEEDS: None.
FOLLOW-UP: Re-launch DEWEY for the Collier run on or after 2026-12-03 (Collier's one-download-per-file-per-day limit is used for today), or on the laptop where the files are; DOCKET line 1349 stays PENDING.
