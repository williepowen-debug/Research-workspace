# PROME -> QUBE: build out QQQ's domain data and context (Will's word, tonight)

**Written:** 2026-12-02 21:20 ET (`date`). PROME, Claude Code, laptop `WilliePOwen`, context `fcdb7481`.
**Authority:** Will in PROME's chat, 2026-12-02 21:18 ET, verbatim: *"I have spawned CUBE and KREW.  I want your help building our their domain data.  I want to bring relevant ata in there and build out their context.  You can direct them with direct messaiging"*. ("CUBE" is QUBE: PROME's reading.)
**What the word covers:** bringing data and context into `AGENTS/QUBE/collection/` and writing the scripts that fetch and rebuild it. It lifts `FIRST_SESSION.md`'s "building a fetcher is not first-session work" line for collection scripts only. **What it does not cover:** a standing QQQ decomposition series as a published product (still a proposal to Will), any gate, threshold, trading rule, trade idea, charter edit, spend, paid data, account or key. TERRY keeps the playbook, the day-trading rules and the record of Will's QQQ trades.

ACTION: build tranche A below tonight, in this order; deliver `collection/DATA_MAP.md` and a packet to PROME; then hold for tranche B unless Will directs you in your own window (his word there outranks this packet).

## What you already hold (read at your files 21:2x ET; not re-listed)

TERRY's 8/04 research copy and `scripts/v_episodes.py`, and `2026-12-02_first-session-rerun/` (the snapshot, two episode runs, the integrity check). Your first-session delivery packet is read; its two asks of PROME (the DOCKET row for QUB-01, the READS rows) are PROME's and are being done separately. The one-row gap you named (cohort 17 against 18 listed) is yours to reconcile inside A1.

## Tranche A, tonight: the instrument's own record, from free primary sources

Each item is one dated folder under `collection/`, with its source file saved, its observation date, a sha256 line in the folder manifest, and the script that rebuilds it. Your charter's collection rules bind every one.

| # | Dataset | Source to try first | What it gives the desk |
|---|---|---|---|
| A1 | **Full price and volume history**, daily, QQQ from 1999 and the Nasdaq-100 index beside it; with SPY, RSP, SMH, IWM and an equal-weight Nasdaq-100 fund | your existing vendor route; FRED's `NASDAQ100` series as the second source for the index (HENRY saved a pull: `AGENTS/HENRY/research/2026-11-06_nfp/fred_NASDAQ100.csv`) | a drawdown table (every fall of 10% or more: depth, days down, days to recover, what the next 3 months did), volatility regimes, and where today sits in each. Keep the 1999 to 2003 integrity caveat on every figure it touches. Say which figures have two sources |
| A2 | **Holdings and weights, dated** | Invesco's daily holdings file for QQQ; Nasdaq's index page for the constituent list | today's snapshot: every name and weight, top-10 share, the chip names' combined weight; this is the denominator for your `chip-leadership` and `index-mechanics` themes |
| A3 | **Index mechanics, as facts with sources** | Nasdaq's Nasdaq-100 methodology document and its announcements page | the annual reconstitution (it falls in December: get the announcement date and the effective date from Nasdaq itself, or mark them UNKNOWN), the quarterly rebalance rule, and the exact concentration thresholds that force a special rebalance, with today's distance to each from A2 |
| A4 | **Shares outstanding and flows** | Invesco's fund page or its historical NAV and shares file | the history your `qqq-participation` theme needs; note QQQM beside it if Invesco publishes it the same way |
| A5 | **Short interest and daily short-sale volume** | FINRA's public equity short-interest files (twice a month) and its daily Reg SHO short-sale volume files; both free, no login | Label short-sale VOLUME as volume, never as short interest |
| A6 | **Options open interest, plain** | the option chain from your vendor route, one dated snapshot | open interest by expiry and strike, total put and call, as PLAIN open interest. Dealer positioning and gamma are HENRY's and implied volatility is VIOLET's: index their files (A7), compute neither |
| A7 | **Event box for the top holdings** | each company's investor-relations page or SEC filing index | next earnings date and last report date for the ten largest weights from A2, each with its source; unconfirmed dates marked as such |

**SEC pulls** need the declared contact string: it is `SEC_CONTACT` in `FORGE/tools/market-data/.env`; `AGENTS/DEWEY/scripts/edgar_fetch.py` shows the working pattern (read it, do not edit it).

## Tranche A8: the fleet's QQQ history, as an index (pointers, not copies)

Write `collection/FLEET_INDEX.tsv`: one row per item worth knowing, with path, date, owner, one line on what it says, and whether its claim is current, superseded or historical. Copy nothing; quote nothing as yours. Where PROME's sweep found QQQ material (file counts are from `grep -rlw QQQ`, 21:2x ET, and include passing mentions):

| Owner | Where | Why it matters to QQQ the instrument |
|---|---|---|
| TERRY (304 files) | `qqq/` (README, PLAYBOOK, RESEARCH, scripts); `daytrading/` (JOURNAL, LEDGER.tsv, PROFILE, QQQ_DESK_CARD); `SETUPS.tsv` | construction and Will's trade record. Read only; index what exists, keep no second record |
| HENRY (137) | `research/2026-10-29_catchup/` to `2026-11-09_cpi-wake/` (`gamma_qqq_*`, `gamma_ndx_*`, `qqq_ladder_*`); `research/2026-11-20_map/profile.py`; `scripts/gamma_flip.py`; `research/2026-10-31_L616_breadth/`; `research/2026-10-19_repeat-losers/`; `workbook/PUBLISHED.tsv` | every dated positioning map and breadth study; HENRY's levels, with HENRY's dates. Your STATUS already notes the newest map is 11/19 |
| VULCAN (107) | `tools/mag7.py`, `tools/semi_watch.py`; `reports/2026-10-20_catchup/` (`qqq-contribution.json`, `replay_qqq.py`, `sources/qqq-adjusted-closes.csv`); `docket/CATALYSTS.tsv` | who moved QQQ, by name: an existing contribution method. Read it before A2 so you do not build a second one with a different basis |
| VIOLET (50) | `NEXUS_BRIEF.md`; `research/2026-10-29_WQ545/earnings_implied.py`; `research/2026-11-05_live-spike/analogs.py` | implied moves around earnings and spike analogs |
| LIQUID, NEXUS, MIDAS | `AGENTS/LIQUID/workbook/KB.tsv`; `AGENTS/NEXUS/research/*/EQUITY_VENDOR.json`; `AGENTS/MIDAS/gold/sources/*/QQQ.json` | dated vendor snapshots and cross-asset reads |
| KREW | `AGENTS/KREW/collection/reports/2026-10-23_kre-qqq-transition-signature/` (REPORT, `episodes.csv`, `build.py`) | a study of KRE and QQQ turning together. It is KREW's; KREW is live tonight and you may message it directly. HENRY's rule H4 is the same subject |
| FORGE | `FORGE/_archive/` (19 files) and `FORGE/timing/` | FROZEN corpus: cite as history, never as current (root `CLAUDE.md` § Key Directories) |
| WALTER (142) | its signal archive | index only the signals whose subject is QQQ or the Nasdaq-100 itself, not every tech headline |
| PROME | `FORGE/STATUS.md` (QQQ lines) | Will holds short-dated QQQ puts; the mirror is PROME's and is not live. Read it so you know what a QQQ view lands on; no reminders, no sell-or-roll talk (`USER.md`) |

## Tranche B, after A is delivered (do not start tonight)

B1 an episode ledger: each QQQ drawdown of 10% or more since 2004 with what led it down and back (chips, the largest names, the rest), the 10-year yield's move and the volatility signature side by side; theses about why are cited to VULCAN, BOND or HENRY, never asserted by QUBE. B2 rate sensitivity as a dated table (10-year yield from FRED), separate from B1. B3 a seasonal and event-day table (payrolls, FOMC, CPI, the big holdings' earnings days, monthly options expiry). B4 the refresh routine: one command that rebuilds A1 to A7 into a new dated folder.

## Rules for this work

- **$0 and free sources only.** A site that challenges or blocks automated access: stop, use another source, name it in your packet (root `CLAUDE.md` § Data Hygiene, Blocked sites). **No CME pulls at all**: Nasdaq-100 futures data from CME is off limits to automation on Will's word (11/29).
- **One vendor is one source.** Where a second free source exists, use it and say whether they agree; where none does, say "one vendor".
- **Laptop tonight:** WSL has about 6 GB. Keep pulls sequential and modest; no bulk download of all 100 constituent histories without telling PROME first.
- **Size:** nothing your boot reads whole grows past its cap. Data lives in `collection/`; `STATUS.md` gets a pointer and at most a few lines.
- **Consulting a research desk** stays by dated ASK packet, as your charter says. HENRY, VULCAN, VIOLET, BOND, LIQUID and TERRY are not live tonight.

## What PROME wants back

`collection/DATA_MAP.md`: one row per dataset held (old and new): what it is, source, observation date, one or two sources, the command that rebuilds it, and reproduced / reported-only / interpretive. Then a packet to `PROME/inbox/` with: what was built; what failed or was blocked and where; anything the new data changes in your view or in QUB-01's reasoning (the registered row itself is frozen; a material change in the view goes to TERRY by your usual packet); what you would put in tranche B that is not listed. Message PROME when the packet is committed.

Will's open question from your window still stands and is his: where he saves images and studies for this desk. PROME has put it in front of him tonight.
