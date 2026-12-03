# PROME -> KREW: build out KRE's domain data and context (Will's word, tonight)

**Written:** 2026-12-02 21:20 ET (`date`). PROME, Claude Code, laptop `WilliePOwen`, context `fcdb7481`.
**Authority:** Will in PROME's chat, 2026-12-02 21:18 ET, verbatim: *"I have spawned CUBE and KREW.  I want your help building our their domain data.  I want to bring relevant ata in there and build out their context.  You can direct them with direct messaiging"*. ("CUBE" is QUBE: PROME's reading.)
**What the word covers:** bringing data and context into `AGENTS/KREW/collection/` and writing the scripts that fetch and rebuild it. It lifts `FIRST_SESSION.md`'s "building a fetcher is not first-session work" line for collection scripts only. **What it does not cover:** any gate, threshold, trigger, trade idea, charter edit, spend, paid data, account or key. Those stay where your charter puts them.

ACTION: build tranche A below tonight, in this order; deliver `collection/DATA_MAP.md` and a packet to PROME; then hold for tranche B unless Will directs you in your own window (his word there outranks this packet).

## What you already hold (read at your files 21:2x ET; not re-listed)

The copied collection (three studies, the transition-signature report, REGINALD's 10/12 copy manifest, three screenshots) and `refresh_2026-12-02/` (State Street NAV history file, shares to 12/01, Yahoo dailies 7/01 to 12/01). Your first-session delivery packet is read; its two asks of PROME (READS rows, the C4 check of REGINALD's brief read) are PROME's and are being done separately.

## Tranche A, tonight: the instrument's own record, from free primary sources

Each item is one dated folder under `collection/`, with its source file saved, its observation date, a sha256 line in the folder manifest, and the script that rebuilds it. Your charter's collection rules bind every one.

| # | Dataset | Source to try first | What it gives the desk |
|---|---|---|---|
| A1 | **Full price and volume history** since the 2006 listing, daily; with KBWB or KBE, XLF, IWM, SPY beside it | your existing vendor route; State Street's NAV history file (already saved) as the second source for KRE itself | a drawdown table (every fall of 10% or more: depth, days down, days to recover), volatility regimes, and where today sits in each. Say which figures have two sources and which have one |
| A2 | **Shares outstanding and flows, full history** | `source/kre_navhist.xlsx`, already in your refresh folder | the percentile table behind your "largest five-session drop since 2015" line, extended to the whole file; every five-session move past ±15% listed with what price did next |
| A3 | **Holdings and weights, dated** | State Street's daily holdings file for KRE (REGINALD saved the 10/12 one: `AGENTS/REGINALD/domain/sources/2026-10-12_KRE_holdings/`); SEC N-PORT for quarter-ends (REGINALD saved 6/30: `…/2026-10-12_KRE_basket_study/KRE-nport-2026-06-30-holdings.csv`) | today's snapshot; what changed since 10/12 and since 6/30 (names in, names out, top-10 weight); read REGINALD's files, save your own new pull, never edit theirs |
| A4 | **Index and fund mechanics, as facts with sources** | S&P's methodology page for the Regional Banks Select Industry index; State Street's fund page and prospectus | weighting scheme, rebalance schedule (your STATUS says 12/18 "not verified": verify or mark it UNKNOWN), creation-unit size, distribution history with ex-dates, expense ratio |
| A5 | **Short interest and daily short-sale volume** | FINRA's public equity short-interest files (twice a month) and its daily Reg SHO short-sale volume files; both free, no login | closes your "no vendor field" gap. Label short-sale VOLUME as volume, never as short interest |
| A6 | **Options open interest, plain** | the option chain from your vendor route, one dated snapshot | open interest by expiry and strike, total put and call, as PLAIN open interest. No dealer-positioning claim (HENRY's) and no implied-volatility read (VIOLET's) |

**SEC pulls** need the declared contact string: it is `SEC_CONTACT` in `FORGE/tools/market-data/.env`; `AGENTS/DEWEY/scripts/edgar_fetch.py` shows the working pattern (read it, do not edit it).

## Tranche A7: the fleet's KRE history, as an index (pointers, not copies)

Write `collection/FLEET_INDEX.tsv`: one row per item worth knowing, with path, date, owner, one line on what it says, and whether its claim is current, superseded or historical. Copy nothing; quote nothing as yours. Where PROME's sweep found KRE material (file counts are from `grep -rlw KRE`, 21:2x ET, and include passing mentions):

| Owner | Where | Why it matters to KRE the instrument |
|---|---|---|
| REGINALD (437 files) | `registry/THRESHOLDS.tsv` (`REG-T-01`); `domain/sources/2026-10-12_KRE_basket_study/` (basket metrics, breadth, issuer-weight cross-check, `daily-history.csv.gz`, `dgs10.csv`); `reports/2026-11-29_preopen-UF-legs/` | the bank read and the one prior study of KRE's own basket |
| TERRY (260) | KRE cards and setups (`grep -w KRE AGENTS/TERRY/SETUPS.tsv`); `RISK_RULES.md` where it cites KRE | what has been constructed on KRE and why; TERRY's record, read only |
| HENRY (126) | `STATUS.md` § ACTIVE THRESHOLDS (bands 65, 62, 60); `evals/case_03_kre_rate_vs_credit_*`; `workbook/MARKET_DATA.tsv`, `FLOW.tsv`; rule H4 (KRE and QQQ falling together) | the rate-versus-credit question about KRE was already posed as a test case |
| RED (98) | `counter-evidence/KRE_BULL_CASE.md`; `workbook/KRE_EXECUTIVE_SUMMARY.md`; `archive/KRE_CHALLENGE_*`, `KRE_DEBATE_PREP_2026-04-02.md` | the standing case against the bearish read; your view should know its strongest points |
| LIQUID (73) | `archive/research_tactical_resolved/KRE_HYG_ROLL_ANALYSIS.md`; KB rows | KRE against high-yield credit |
| WAL, OZK (57, 30) | `AGENTS/WAL/workbook/MARKET_TRACKER.tsv`, `scripts/market_tracker.py`; `AGENTS/OZK/sources/2026-10-12/MARKET_OZK_KRE.json` | two constituents tracked against KRE |
| NEXUS (121) | `research/*/KRE_VENDOR.json` (11/02, 11/04, 11/06) | dated vendor snapshots |
| CATO, DEWEY | `AGENTS/CATO/runs/2026-11-04_1531_kre-check.json`; `AGENTS/DEWEY/output/2026-10-22_bank-legacy-technology_kre-tech-map.tsv` | one independent check; a map of the constituents' technology vendors |
| WALTER (258) | its signal archive | index only the signals whose subject is KRE itself (flows, the fund, the index), not every bank headline |
| PROME | `FORGE/STATUS.md` § "KRE — regional banks" | Will holds KRE lines; the mirror is PROME's and is not live. Read it so you know what a KRE view lands on; no reminders, no sell-or-roll talk (`USER.md`) |

## Tranche B, after A is delivered (do not start tonight)

B1 an episode ledger: each KRE stress episode since 2006 (2008 to 2009, 2016, March 2023, early 2024, the 2026 episodes including the 11/20 redemption week) with its price, flow, volume and short-interest signature side by side; causes about banks are cited to REGINALD, never asserted by KREW. B2 rate and credit sensitivity as two separate dated tables (10-year yield from FRED; high-yield spread is LIQUID's, ask before using its series as yours). B3 a seasonal and event-day table (payrolls, FOMC, bank earnings weeks). B4 the refresh routine: one command that rebuilds A1 to A6 into a new dated folder.

## Rules for this work

- **$0 and free sources only.** A site that challenges or blocks automated access: stop, use another source, name it in your packet (root `CLAUDE.md` § Data Hygiene, Blocked sites). No CME pulls at all.
- **One vendor is one source.** Where a second free source exists, use it and say whether they agree; where none does, say "one vendor".
- **Laptop tonight:** WSL has about 6 GB. Keep pulls sequential and modest; no bulk download of constituent histories without telling PROME first.
- **Size:** nothing your boot reads whole grows past its cap. Data lives in `collection/`; `STATUS.md` gets a pointer and at most a few lines.
- **Shared with QUBE:** you hold `collection/reports/2026-10-23_kre-qqq-transition-signature/`. QUBE has been told it exists and that it is yours; QUBE may ask you about it directly.
- **Consulting a research desk** stays by dated ASK packet, as your charter says. REGINALD, HENRY, TERRY, LIQUID and VIOLET are not live tonight.

## What PROME wants back

`collection/DATA_MAP.md`: one row per dataset held (old and new): what it is, source, observation date, one or two sources, the command that rebuilds it, and reproduced / reported-only / interpretive. Then a packet to `PROME/inbox/` with: what was built; what failed or was blocked and where; anything the new data changes in your judgment (a material change goes to TERRY by your usual packet); what you would put in tranche B that is not listed. Message PROME when the packet is committed.

Will's open question from your window still stands and is his: where he saves images and studies for this desk. PROME has put it in front of him tonight.
