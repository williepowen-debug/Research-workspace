# FLEET DIRECTORY — what every agent is, does, and is missing

> **GENERATED — DO NOT EDIT.** Rendered from `PROME/ROSTER.md` (existence · domain · status) + `AGENTS/DAEDALUS/FLEET_MAP.tsv` (class · maturity · missing/next) by `AGENTS/DAEDALUS/scripts/render_directory.py`. Edit the **sources**, then regenerate — hand-edits are overwritten. Generated 2026-12-10.

> ⚑ **THIS IS THE BOOT-READ HOT INDEX (SPAWN PROTOCOL step 2, re-homed 2026-08-23).** `FLEET_MAP.tsv` is the COLD full register — it holds the complete Gaps/Next_upgrade text and is read PER-AGENT on demand (`grep -P '^AGENT\t' FLEET_MAP.tsv`) or whole at a Production Review. Why: FLEET_MAP hit **121% of the harness single-read token cap** and had been truncating at every boot for ~6 days (PAT-111 recurring on its third file). Rotating the accumulated Gaps narrative to `FLEET_MAP_HISTORY.tsv` cut it 65,725 → 43,006 B, which is **not enough** — squeezing it under the budget would have meant deleting live gap content from the rich rows. So the register went cold and this generated view became the read, the same hot/cold split `PATTERNS_HOT.md` uses. ⛔ Never answer a cap breach by raising the budget: the read cap is not ours to move.

*One source of truth per column (PAT-006): **what it does** + **status** ← ROSTER (PROME); **class** + **maturity level** + **Cf** (confidence: H=read-verified, M=read+mechanical, L=mechanical-only) + **Scored** (last-scored date) + **missing/next** ← FLEET_MAP (DAEDALUS). "Missing / next" is a truncated one-liner — full gap detail in `FLEET_MAP.tsv` + `upgrades/<AGENT>_CARD.md`. Dormant agents are un-graded → blank grade cells; an ACTIVE/TIER-2 agent missing its FLEET_MAP row renders ⚠️ UNGRADED and the generator exits nonzero — a blank there is never by-design. PROME graded 2026-07-28 (Will-ratified, judgment-read only — the scripted floor cannot see a root-level agent).*

**WF:** configured phrase-list entries at render time, not hits or routing health. `0` = explicit empty list; `—` = no list; `n/a` = owner-declared non-query desk; `UNKNOWN` = source unavailable/unsupported. Regenerate after lane edits; the existing directory-age guard watches ROSTER/FLEET_MAP only.
WF source: `/home/willi/Research-Intake/scripts/newsweep_config.py` · SHA256 `762ae948b6f6e56634a73675f87833c599108b179d4e13fbdad2c2b84fbdc91c`.

## 🟢 ACTIVE — persistent domain owners

| Agent | Class | Lvl | Cf | Scored | What it does | Missing / next | WF |
|---|---|---|---|---|---|---|---|
| PROME | Meta | L4 | M | 2026-12-02 | Coordinator / chief of staff | L5 requires spine sweep #6 (due December 21) to find zero own-rule-unex… | — |
| WALTER | Utility | L4 | H | 2026-12-02 | Signal & news routing | L5 requires a DAEDALUS confirm-read of the current charter (boot order… | — |
| NEXUS | Utility | L5 | M | 2026-12-02 | Cross-agent synthesis | Conf H needs a DAEDALUS read of templates/NEXUS_BRIEF_SCHEMA.md lines 1… | — |
| RED | Utility | L5 | M | 2026-12-02 | Adversarial red-team | Conf H needs a DAEDALUS full read of the charter BOOT and write-back se… | — |
| SAM | Market | L4 | H | 2026-12-02 | Japan — BOJ / JGB / carry | L5 requires one registered prediction on the live BOJ or USD/JPY questi… | 12 |
| LIQUID | Market | L4 | H | 2026-12-02 | HY / credit spreads / liquidity | L5 requires a DAEDALUS read of a clean and current closeout: STATUS und… | 7 |
| VIOLET | Market | L4 | M | 2026-12-02 | VIX / vol term structure / vol-of-vol | L5 requires the KB.tsv two-clock header or an owner statement that the… | 7 |
| BRENT | Market | L4 | M | 2026-12-09 | Oil — Brent / WTI | Confirm-read 2026-12-09 of the 12/08 closeout (789d6276ba): A and B FIX… | 15 |
| HENRY | Market | L4 | H | 2026-12-02 | Macro velocity / market trends | L5 needs STATUS rotated under 70 percent at a closeout and kept under 7… | 64 |
| CARL | Market | L5 | M | 2026-12-02 | Consumer & credit-transmission macro | Conf H needs a whole read of the live children (DOC, GIG, STUE) rather… | 4 |
| LABOR | Market | L5 | H | 2026-12-02 | Labor market (claims / JOLTS / NFP) | L5 sustain: grade LAB-20 and LAB-24 off their frozen cards on December… | 12 |
| BROCK | Market | L4 | H | 2026-12-02 | Private credit / BDC / non-traded credit | Owner refreshes trade/TRIGGER_LADDER.md row states at closeout and sett… | 8 |
| HAWK | Market | L4 | H | 2026-12-02 | Geopolitical synthesis (cross-war reconciliation, oil-decoupling thesis, war-risk/shipping) + dormant book (Taiwan/Venezuela/trade/chokepoints/defense/sanctions) — theaters split out 7/12††† ‡ | L5 needs the December 2 closeout tail finished (derived-freshness, SCRA… | 8 |
| TERRY | Utility | L5 | H | 2026-12-02 | Trade construction / risk scoring ‡‡ | L5 sustain needs a packet held at closeout named in STATUS, not only in… | 7 |
| REGINALD | Market | L4 | H | 2026-12-02 | Regional banks | Owner re-reads the November 7 qualifier and records the result in STATU… | 6 |
| MARCO | Market | L4 | M | 2026-12-02 | Florida migration / tourism (FL sub; reconcile w/ CORAL) | Conf H after MARCO re-dates its BOTTOM LINE heading, removes the supers… | 5 |
| ORACLE | Utility | L4 | H | 2026-12-02 | Prediction-market diagnostics ‡‡‡ | L5 requires a daily-grading owner (WQ-599), PROME's read of the band-sc… | — |
| BOND | Market | L4 | H | 2026-12-02 | US bond-market structure / auctions / rates | L5 requires workbook/LEDGER_GLOB declared, two-clock headers on the dec… | 7 |
| CORAL | Market | L4 | M | 2026-12-02 | Florida (whole-state, 10 pillars) | Rotate STATUS and MEMORY below 70 percent of budget (22,785 B) and send… | 16 |
| SHADE | Market | L4 | M | 2026-12-02 | Insurer-lender / PE-insurance-captive | Conf M to H requires, in SHADE's own tree, the inbox drained, STATUS se… | 10 |
| ZHAO | Market | L4 | H | 2026-12-02 | China macro — UST demand / capital flows / Korea | L5 requires the GACC tables read or a declared substitute, the August r… | 11 |
| AEOLUS | Market | L4 | M | 2026-12-09 | Climate → economy (macro; insurance/ag/energy-demand channels) | Confirm-read 2026-12-09 of the 12/05 closeout (34631f69c5): the four na… | 12 |
| WATT | Market | L4 | H | 2026-12-02 | Power/grid — PJM stress → wholesale price → industrial/data-center cost | Owner fixes the KILL_MEMO header and the STATUS maturity line and answe… | 21 |
| VULCAN | Market | L4 | H | 2026-12-02 | AI-capex / semiconductor / memory cycle → systemic risk (concentration, memory, power-demand, Taiwan chokepoint) | Owner rotates STATUS and NEXUS_BRIEF under 70 percent of the read cap | 11 |
| MIDAS | Market | L5 | M | 2026-12-09 | Metals — monetary (gold/silver: debasement, real-rates) + industrial (copper/PGM: growth, China, supply) | Confirm-read 2026-12-09 of the 12/05 closeout (089b1b9ab4, d696438582):… | 11 |
| OSPREY | Market | L3 | H | 2026-12-02 | Russia/Ukraine war theater — energy-strike campaign, crude-vs-products channel, shadow-fleet kinetic strikes, Baltic/Black-Sea ports | L4 needs one desk-clearable edit: a charter no-book line (a consumer is… | 14 |
| FALCON | Market | L4 | H | 2026-12-02 | US/Israel/Iran-Gulf war theater — 3-tier B/C/D scenario ladder (no Scenario A; THESIS/EXIT), Hormuz, Gulf targeting, Bab-al-Mandab/Houthi, Baghdad watch | DAEDALUS re-reads its own carried findings 7, 8 and 10 to 13 at the pro… | 10 |
| HOMER | Market | L5 | H | 2026-12-09 | Housing — asset market + housing credit structure (pipeline, GSE+CMBS multifamily, builders, HPI, mortgage-rate surface) | L5 SUSTAINED at Conf H on the 2026-12-09 confirm-read of closeout 3bb01… | 14 |
| YURI | Market | L3 | M | 2026-12-02 | **Russia — ACTOR-KEYED: what the Russian state DECIDES, across all channels, as one actor** (mobilisation, asset seizure, force posture, export instruments). ⛔ **NOT Russia macro** — the name follows the fleet's human-first-name convention for geography desks and reads narrower than the charter; the charter scope is the authority, not the name. | L4 requires a named consumer that reads YURI's Score or calls (the char… | 3 |
| OZK | Market | L4 | H | 2026-12-02 | Bank OZK specialist (RESG construction / classified-migration watch) | PROME registers the OZK-09 resolver choice (close as ungradeable, or a… | 2 |
| WAL | Market | L4 | M | 2026-12-02 | Western Alliance Bancorp specialist (Office/B1-migration/MI3 idiosyncratic bear; thesis-of-record v2.4 (since 8/20; cell corrected 2026-10-30 on DAEDALUS WAL refresh § 4)) | Conf M to H requires, in WAL's own tree: the EXIT RULES stamp re-derive… | 3 |
| FLG | Market | L4 | M | 2026-12-02 | Flagstar Financial specialist (NYC rent-regulated multifamily → CRE concentration → nonaccrual → reserve adequacy; formerly NYCB) | Conf M to H requires, in FLG's own tree, the 16 past-Stale_By CONFIRMED… | 17 |
| CRUISE | Market | L4 | M | 2026-12-02 | Cruise-sector desk — **live scope re-set under WQ-435 (Will 2026-10-15 12:26 ET; charter § Live scope encoded 2026-10-16, verified 64dc05e37):** ① operator dispersion + NCLH credit/demand (CRU-11, `VX-CRU-05`) · ② cruise as a consumer-demand read for CARL/MARCO · ③ Florida/Gulf ports. Gulf/war-risk = ONE trigger (`VX-CRU-04`, FALCON owns the theater); fuel = a cost line only (BRENT owns the price). Wake carrier = dated PROME DOCKET rows naming CRUISE (RCL Q3 L713 10/27 · NCLH L714). ⚠️ The March fuel-cost / tourism-canary mission and the 7/2 arm-CCL ladder are HISTORY (ladder PROPOSED-NEVER-RATIFIED; do NOT treat its band as a live threshold) — row text refreshed 2026-10-23 08:49 ET (DOCKET L815 ①) | Conf H when a session after the Carnival Q4 print shows the trade row a… | 7 |
| FERT | Market | L4 | M | 2026-12-10 | Fertilizer supply/price/policy → food-CPI transmission → CF positioning (nitrogen + phosphate; China policy = LIVE vector; **potash → FERT at TRIAGE DEPTH, Will-ruled 2026-08-18** — log+flag, no deep-dive; the scope and its benchmark rows landed in one charter edit 2026-08-19 (beb3a36cb9) and the full rule, with its depth-revisit trigger, is `AGENTS/FERT/CLAUDE.md` § POTASH; ⚠️ potash = a FOURTH benchmark family on a desk re-chartered over a basis mislabel. ⛔ Prior cell read "potash EXCLUDED-UNOWNED fleet-wide" — never a Will ruling, an inference off the 8/16 re-charter's positive scoping, propagated as fact) | Conf H needs two things: one FERT closeout that rotates STATUS.md and w… | 12 |

## 🟡 TIER-2 — spawned as needed

| Agent | Class | Lvl | Cf | Scored | What it does | Missing / next | WF |
|---|---|---|---|---|---|---|---|
| GIBBS | Market | L2 | H | 2026-12-02 | Large-bank desk — the 16 US firms in Fed Categories I–III (named list, re-cut quarterly): is regional-bank stress industry-wide, and is large-bank lending to non-bank finance transmitting it | L2 is this desk's design ceiling under the build ruling (ungraded, no t… | — |
| CYPHER | Market | L2 | M | 2026-12-02 | Cyber → markets desk — tracks cyber events that can move money (bank/core-vendor incidents, exploited flaws in widely used products, supply-chain compromises, insurer aggregation, attacks on energy/shipping/grid, state-actor campaigns); owns the event (what happened, confirmed?, class, dates, escalation state); hands bank/insurance/energy consequences to existing owners (REGINALD/GIBBS, SHADE, BRENT/FALCON, WATT, HENRY/VULCAN) | L3 needs one CYP prediction resolved on its named instrument | 53 |
| ISHM | Market | L2 | M | 2026-12-02 | US industrial / manufacturing-cycle desk — is the factory upturn real end-demand or borrowed (tariff front-running, AI/defence capex, inventory rebuild), and when does it roll over; surveys (ISM, S&P Global PMI, five regional Feds), hard data (IP/CU, durables and core capex, factory orders), freight volumes ex-tankers, eight frozen bellwethers (CAT · DE · HON · GE Aerospace · PH · MMM · EMR · UNP); standing jobs J1 core capex vs VULCAN, J2 freight vs LIQUID/RED | L3 needs one approved prediction row (WQ-601 unit 4) that resolves on a… | — |
| KREW | Market | L2 | M | 2026-12-05 | KRE instrument desk — the SPDR S&P Regional Banking ETF as an instrument: keeps KRE's record (Will's images, studies, holdings, creations and redemptions, short interest, options, historical trends), notices patterns across sessions, holds a standing instrument view for TERRY and a short brief for REGINALD, registers graded calls on KRE itself; consults REGINALD (bank thesis and REG-T-01 stay REGINALD's), HENRY, LIQUID, BOND, VIOLET; TERRY remains the only constructor | L3 needs one registered call RESOLVED and graded at its source (earlies… | — |
| QUBE | Market | L2 | M | 2026-12-05 | QQQ instrument desk — the Invesco QQQ Trust (Nasdaq-100 ETF) as an instrument: keeps QQQ's record (Will's images, studies, re-runnable base-rate scripts, historical trends), notices patterns across sessions, holds a standing instrument view for TERRY, registers graded calls on QQQ itself; consults HENRY (market levels and structure stay HENRY's), VULCAN, VIOLET, BOND, LIQUID and names whose read it used; TERRY remains the only constructor and keeps the QQQ playbook, the day-trading rules and the record of Will's QQQ trades | L3 needs one registered call RESOLVED and graded at its source (QUB-01,… | — |
| CREED | Market | L4 | H | 2026-12-02 | National CRE / CMBS | L5 requires a DAEDALUS read of scripts/creed_selfcheck.py and the close… | 36 |
| DEWEY | Utility | L4 | M | 2026-12-02 | Deep on-demand research | Conf H requires a DAEDALUS read of the charter's IDENTITY, OUTPUT FORMA… | n/a |
| HANS | Market | L5 | H | 2026-12-02 | Europe macro (PMI→ISM lead, ECB/Fed divergence, EU UST custody) — US-market lens | L5 SUSTAIN: DAEDALUS reads the December 17 closeout for WQ-806 encoded… | 10 |
| OTTO | Market | L4 | M | 2026-12-09 | Auto-industry fraud & stress | Confirm-read 2026-12-09: the s059 closeout (64e2610116) is clean on the… | 9 |

## ⚪ DORMANT — revive only on explicit need

| Agent | Class | Lvl | Cf | Scored | What it does | Missing / next | WF |
|---|---|---|---|---|---|---|---|
| SENTRY | — | — | — | — | Cross-domain signal pipeline | — | — |
| BARON | — | — | — | — | Trump financial-policy network | — | — |

## 🔵 SPECIAL — meta / cross-fleet (on-demand)

| Agent | Class | Lvl | Cf | Scored | What it does | Missing / next | WF |
|---|---|---|---|---|---|---|---|
| DAEDALUS | Meta | L4 | M | 2026-12-08 | Fleet architect — design / structure / maturity / lifecycle | One independent reader on the four December 2 profile bodies at Product… | n/a |
| RAV | Meta | L2 | M | 2026-12-02 | Deep factual/analytical reviewer + bounded repair (Codex, Will-driven) | L3 on first charter section 5 run report when Will commissions it | — |
| CATO | — | — | — | — | Will's manual Codex/Astra adviser + independent reviewer | UNGRADED BY RULING (WQ-255, 2026-09-26): manual-only — no launch, no routing, no ladder row | — |

---
*34 active · 9 tier-2 · 2 dormant · 3 special. Dropped (retired): HERMES, YEYOU. Regenerated each Production Review — `sweeps/PRODUCTION_REVIEW.md`.*

*⏸ **CLASSIFICATION PENDING (ROSTER, Will's hold):** entries under that heading are NOT graded and carry no FLEET_MAP row by ruling — read the section in `PROME/ROSTER.md` for the names and the restriction. Absence from the tables above is the hold, not an omission.*
