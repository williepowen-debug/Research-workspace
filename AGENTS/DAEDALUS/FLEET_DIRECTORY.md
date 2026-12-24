# FLEET DIRECTORY — what every agent is, does, and is missing

> **GENERATED — DO NOT EDIT.** Rendered from `PROME/ROSTER.md` (existence · domain · status) + `AGENTS/DAEDALUS/FLEET_MAP.tsv` (class · maturity · missing/next) by `AGENTS/DAEDALUS/scripts/render_directory.py`. Edit the **sources**, then regenerate — hand-edits are overwritten. Generated 2026-12-24.

> ⚑ **THIS IS THE BOOT-READ HOT INDEX (SPAWN PROTOCOL step 2, re-homed 2026-08-23).** `FLEET_MAP.tsv` is the COLD full register — it holds the complete Gaps/Next_upgrade text and is read PER-AGENT on demand (`grep -P '^AGENT\t' FLEET_MAP.tsv`) or whole at a Production Review. Why: FLEET_MAP hit **121% of the harness single-read token cap** and had been truncating at every boot for ~6 days (PAT-111 recurring on its third file). Rotating the accumulated Gaps narrative to `FLEET_MAP_HISTORY.tsv` cut it 65,725 → 43,006 B, which is **not enough** — squeezing it under the budget would have meant deleting live gap content from the rich rows. So the register went cold and this generated view became the read, the same hot/cold split `PATTERNS_HOT.md` uses. ⛔ Never answer a cap breach by raising the budget: the read cap is not ours to move.

*One source of truth per column (PAT-006): **what it does** + **status** ← ROSTER (PROME); **class** + **maturity level** + **Cf** (confidence: H=read-verified, M=read+mechanical, L=mechanical-only) + **Scored** (last-scored date) + **missing/next** ← FLEET_MAP (DAEDALUS). "Missing / next" is a truncated one-liner — full gap detail in `FLEET_MAP.tsv` + `upgrades/<AGENT>_CARD.md`. Dormant agents are un-graded → blank grade cells; an ACTIVE/TIER-2 agent missing its FLEET_MAP row renders ⚠️ UNGRADED and the generator exits nonzero — a blank there is never by-design. PROME graded 2026-07-28 (Will-ratified, judgment-read only — the scripted floor cannot see a root-level agent).*

**WF:** configured phrase-list entries at render time, not hits or routing health. `0` = explicit empty list; `—` = no list; `n/a` = owner-declared non-query desk; `UNKNOWN` = source unavailable/unsupported. Regenerate after lane edits; the existing directory-age guard watches ROSTER/FLEET_MAP only.
WF source: `/home/willi/Research-Intake/scripts/newsweep_config.py` · SHA256 `4697e0c8ea00ad9fd74d4abe7d878443df3dd26294f6b503f6f855d0779c8687`.

## 🟢 ACTIVE — persistent domain owners

| Agent | Class | Lvl | Cf | Scored | What it does | Missing / next | WF |
|---|---|---|---|---|---|---|---|
| PROME | Meta | L4 | M | 2026-12-16 | Coordinator / chief of staff | PROME runs its own weekly spine audit 23 and gives the weekly audit a d… | — |
| WALTER | Utility | L5 | M | 2026-12-16 | Signal & news routing | L5 sustain: every Tier 2 closeout completes charter steps 12 to 16 or n… | — |
| NEXUS | Utility | L5 | H | 2026-12-16 | Cross-agent synthesis | L5 sustain: NEXUS applies an owner's correction to every row that carri… | — |
| RED | Utility | L5 | M | 2026-12-16 | Adversarial red-team | RED refreshes the level cells in the weights table, or points them to t… | — |
| SAM | Market | L4 | H | 2026-12-16 | Japan — BOJ / JGB / carry | L5 needs STATUS under 70 percent at a closeout and a DAEDALUS ruling on… | 12 |
| LIQUID | Market | L4 | H | 2026-12-16 | HY / credit spreads / liquidity | L5 needs the drill log turned into a pointer to STATUS, as LIQUID itsel… | 7 |
| VIOLET | Market | L4 | M | 2026-12-16 | VIX / vol term structure / vol-of-vol | L5 needs the two scripts to take the date from the data (observed on a… | 7 |
| BRENT | Market | L4 | M | 2026-12-16 | Oil — Brent / WTI | L5 needs the REGISTRY rows re-verified, retired or given a dated reason… | 15 |
| HENRY | Market | L4 | H | 2026-12-16 | Macro velocity / market trends | L5 needs STATUS under 22,785 B at a closeout and under 24,412 B at the… | 64 |
| CARL | Market | L5 | M | 2026-12-16 | Consumer & credit-transmission macro | CARL brings the TEAM.md rows for DOC and GIG to each child's own date a… | 4 |
| LABOR | Market | L5 | H | 2026-12-16 | Labor market (claims / JOLTS / NFP) | L5 sustain: grade the December 17 claims print off its frozen card with… | 12 |
| BROCK | Market | L4 | H | 2026-12-16 | Private credit / BDC / non-traded credit | L5 needs TRIGGER_LADDER.md brought to the current close or given a FROZ… | 8 |
| HAWK | Market | L4 | H | 2026-12-16 | Geopolitical synthesis (cross-war reconciliation, oil-decoupling thesis, war-risk/shipping) + dormant book (Taiwan/Venezuela/trade/chokepoints/defense/sanctions) — theaters split out 7/12††† ‡ | L5 needs thesis/FALSIFICATION.md split or rotated under the read cap, o… | 8 |
| TERRY | Utility | L5 | H | 2026-12-16 | Trade construction / risk scoring ‡‡ | L5 sustain: TERRY performs or re-dates every review on its own Carried… | 7 |
| REGINALD | Market | L4 | H | 2026-12-16 | Regional banks | First, thresholds.py refuses when the whole feed lacks the latest sessi… | 6 |
| MARCO | Market | L4 | M | 2026-12-16 | Florida migration / tourism (FL sub; reconcile w/ CORAL) | Conf H after MARCO re-dates the BOTTOM LINE heading, spaces the glued t… | 5 |
| ORACLE | Utility | L4 | H | 2026-12-16 | Prediction-market diagnostics ‡‡‡ | ORACLE's own steps: refresh or retire the November 26 dashboard tables,… | — |
| BOND | Market | L4 | H | 2026-12-16 | US bond-market structure / auctions / rates | L5 needs LEDGER_GLOB declared, a Last real data refresh line on the fou… | 7 |
| CORAL | Market | L4 | M | 2026-12-16 | Florida (whole-state, 10 pillars) | Conf H when CORAL re-reads every TRADE.md trigger row against STATUS, c… | 16 |
| SHADE | Market | L4 | M | 2026-12-16 | Insurer-lender / PE-insurance-captive | Conf H when SHADE spaces the glued words at the STATUS lines named in G… | 10 |
| ZHAO | Market | L4 | H | 2026-12-16 | China macro — UST demand / capital flows / Korea | L5 needs a declared substitute for the GACC tables, the August residual… | 11 |
| AEOLUS | Market | L4 | M | 2026-12-16 | Climate → economy (macro; insurance/ag/energy-demand channels) | L5 requires one closeout where the TRADE.md rows and calendar and the S… | 12 |
| WATT | Market | L4 | H | 2026-12-16 | Power/grid — PJM stress → wholesale price → industrial/data-center cost | Owner corrects the KILL_MEMO.md header and STATUS line 6, encodes WQ-92… | 21 |
| VULCAN | Market | L4 | H | 2026-12-16 | AI-capex / semiconductor / memory cycle → systemic risk (concentration, memory, power-demand, Taiwan chokepoint) | Owner re-cuts the TRADE.md channel table to STATUS and rotates STATUS,… | 11 |
| MIDAS | Market | L5 | M | 2026-12-16 | Metals — monetary (gold/silver: debasement, real-rates) + industrial (copper/PGM: growth, China, supply) | MIDAS encodes WQ-918 B and states the cost and measurement in every com… | 11 |
| OSPREY | Market | L4 | H | 2026-12-16 | Russia/Ukraine war theater — energy-strike campaign, crude-vs-products channel, shadow-fleet kinetic strikes, Baltic/Black-Sea ports | Owner rotates STATUS and thesis/PREDICTIONS.tsv under 22,785 B and move… | 14 |
| FALCON | Market | L4 | H | 2026-12-16 | US/Israel/Iran-Gulf war theater — 3-tier B/C/D scenario ladder (no Scenario A; THESIS/EXIT), Hormuz, Gulf targeting, Bab-al-Mandab/Houthi, Baghdad watch | Owner corrects STATUS line 16 and the section 5 review cell | 10 |
| HOMER | Market | L5 | H | 2026-12-16 | Housing — asset market + housing credit structure (pipeline, GSE+CMBS multifamily, builders, HPI, mortgage-rate surface) | Sustain L5: DAEDALUS reads one closeout per review cycle | 14 |
| YURI | Market | L4 | H | 2026-12-16 | **Russia — ACTOR-KEYED: what the Russian state DECIDES, across all channels, as one actor** (mobilisation, asset seizure, force posture, export instruments). ⛔ **NOT Russia macro** — the name follows the fleet's human-first-name convention for geography desks and reads narrower than the charter; the charter scope is the authority, not the name. | Owner rotates NEXUS_BRIEF.md under 22,785 B | 3 |
| OZK | Market | L4 | H | 2026-12-16 | Bank OZK specialist (RESG construction / classified-migration watch) | Clear or re-date the expired knowledge rows and remove the October 22 b… | 2 |
| WAL | Market | L4 | M | 2026-12-16 | Western Alliance Bancorp specialist (Office/B1-migration/MI3 idiosyncratic bear; thesis-of-record v2.4 (since 8/20; cell corrected 2026-10-30 on DAEDALUS WAL refresh § 4)) | Confidence H needs WAL to re-derive the EXIT RULES section with a curre… | 3 |
| FLG | Market | L4 | M | 2026-12-16 | Flagstar Financial specialist (NYC rent-regulated multifamily → CRE concentration → nonaccrual → reserve adequacy; formerly NYCB) | Confidence H needs the sixteen rows cleared or re-dated, TRADE.md line… | 17 |
| CRUISE | Market | L4 | M | 2026-12-16 | Cruise-sector desk — **live scope re-set under WQ-435 (Will 2026-10-15 12:26 ET; charter § Live scope encoded 2026-10-16, verified 64dc05e37):** ① operator dispersion + NCLH credit/demand (CRU-11, `VX-CRU-05`) · ② cruise as a consumer-demand read for CARL/MARCO · ③ Florida/Gulf ports. Gulf/war-risk = ONE trigger (`VX-CRU-04`, FALCON owns the theater); fuel = a cost line only (BRENT owns the price). Wake carrier = dated PROME DOCKET rows naming CRUISE (RCL Q3 L713 10/27 · NCLH L714). ⚠️ The March fuel-cost / tourism-canary mission and the 7/2 arm-CCL ladder are HISTORY (ladder PROPOSED-NEVER-RATIFIED; do NOT treat its band as a live threshold) — row text refreshed 2026-10-23 08:49 ET (DOCKET L815 ①) | Conf H when the December 18 session shows the trade row and signals mov… | 7 |
| FERT | Market | L4 | H | 2026-12-16 | Fertilizer supply/price/policy → food-CPI transmission → CF positioning (nitrogen + phosphate; China policy = LIVE vector; **potash → FERT at TRIAGE DEPTH, Will-ruled 2026-08-18** — log+flag, no deep-dive; the scope and its benchmark rows landed in one charter edit 2026-08-19 (beb3a36cb9) and the full rule, with its depth-revisit trigger, is `AGENTS/FERT/CLAUDE.md` § POTASH; ⚠️ potash = a FOURTH benchmark family on a desk re-chartered over a basis mislabel. ⛔ Prior cell read "potash EXCLUDED-UNOWNED fleet-wide" — never a Will ruling, an inference off the 8/16 re-charter's positive scoping, propagated as fact) | L5 requires one more clean, current closeout (the January 13 re-look is… | 12 |

## 🟡 TIER-2 — spawned as needed

| Agent | Class | Lvl | Cf | Scored | What it does | Missing / next | WF |
|---|---|---|---|---|---|---|---|
| GIBBS | Market | L2 | H | 2026-12-16 | Large-bank desk — the 16 US firms in Fed Categories I–III (named list, re-cut quarterly): is regional-bank stress industry-wide, and is large-bank lending to non-bank finance transmitting it | L2 is this desk's ceiling as built: not a defect and nothing owed | — |
| CYPHER | Market | L2 | M | 2026-12-16 | Cyber → markets desk — tracks cyber events that can move money (bank/core-vendor incidents, exploited flaws in widely used products, supply-chain compromises, insurer aggregation, attacks on energy/shipping/grid, state-actor campaigns); owns the event (what happened, confirmed?, class, dates, escalation state); hands bank/insurance/energy consequences to existing owners (REGINALD/GIBBS, SHADE, BRENT/FALCON, WATT, HENRY/VULCAN) | L3 needs one CYP prediction resolved on its named instrument | 53 |
| ISHM | Market | L2 | M | 2026-12-16 | US industrial / manufacturing-cycle desk — is the factory upturn real end-demand or borrowed (tariff front-running, AI/defence capex, inventory rebuild), and when does it roll over; surveys (ISM, S&P Global PMI, five regional Feds), hard data (IP/CU, durables and core capex, factory orders), freight volumes ex-tankers, eight frozen bellwethers (CAT · DE · HON · GE Aerospace · PH · MMM · EMR · UNP); standing jobs J1 core capex vs VULCAN, J2 freight vs LIQUID/RED | L3 needs one prediction row that resolves on a named print | — |
| KREW | Market | L3 | M | 2026-12-16 | KRE instrument desk — the SPDR S&P Regional Banking ETF as an instrument: keeps KRE's record (Will's images, studies, holdings, creations and redemptions, short interest, options, historical trends), notices patterns across sessions, holds a standing instrument view for TERRY and a short brief for REGINALD, registers graded calls on KRE itself; consults REGINALD (bank thesis and REG-T-01 stay REGINALD's), HENRY, LIQUID, BOND, VIOLET; TERRY remains the only constructor | L4 is adjudicated at the proof test on January 4, 2027 (DOCKET line 138… | — |
| QUBE | Market | L3 | M | 2026-12-16 | QQQ instrument desk — the Invesco QQQ Trust (Nasdaq-100 ETF) as an instrument: keeps QQQ's record (Will's images, studies, re-runnable base-rate scripts, historical trends), notices patterns across sessions, holds a standing instrument view for TERRY, registers graded calls on QQQ itself; consults HENRY (market levels and structure stay HENRY's), VULCAN, VIOLET, BOND, LIQUID and names whose read it used; TERRY remains the only constructor and keeps the QQQ playbook, the day-trading rules and the record of Will's QQQ trades | L4 is adjudicated at the proof test on January 4, 2027 (DOCKET line 138… | — |
| CREED | Market | L4 | H | 2026-12-16 | National CRE / CMBS | CREED corrects the two stale lines and rotates STATUS under 75 percent… | 36 |
| DEWEY | Utility | L4 | H | 2026-12-16 | Deep on-demand research | DEWEY adds the top-level inbox to boot step 4 and the Source Quality se… | n/a |
| HANS | Market | L5 | H | 2026-12-16 | Europe macro (PMI→ISM lead, ECB/Fed divergence, EU UST custody) — US-market lens | L5 sustain: the December 17 session grades HNS-13 and starts the T-16 e… | 10 |
| OTTO | Market | L4 | M | 2026-12-16 | Auto-industry fraud & stress | L5 returns when thesis fixes C2, C3 and C8 are in THESIS.md | 9 |

## ⚪ DORMANT — revive only on explicit need

| Agent | Class | Lvl | Cf | Scored | What it does | Missing / next | WF |
|---|---|---|---|---|---|---|---|
| SENTRY | — | — | — | — | Cross-domain signal pipeline | — | — |
| BARON | — | — | — | — | Trump financial-policy network | — | — |

## 🔵 SPECIAL — meta / cross-fleet (on-demand)

| Agent | Class | Lvl | Cf | Scored | What it does | Missing / next | WF |
|---|---|---|---|---|---|---|---|
| DAEDALUS | Meta | L4 | M | 2026-12-24 | Fleet architect — design / structure / maturity / lifecycle | L5 needs two closeouts in a row that leave no tree write after the push… | n/a |
| RAV | Meta | L2 | M | 2026-12-16 | Deep factual/analytical reviewer + bounded repair (Codex, Will-driven) | L3 on first charter section 5 run report when Will commissions it | — |
| CATO | — | — | — | — | Will's manual Codex/Astra adviser + independent reviewer | UNGRADED BY RULING (WQ-255, 2026-09-26): manual-only — no launch, no routing, no ladder row | — |

---
*34 active · 9 tier-2 · 2 dormant · 3 special. Dropped (retired): HERMES, YEYOU. Regenerated each Production Review — `sweeps/PRODUCTION_REVIEW.md`.*

*⏸ **CLASSIFICATION PENDING (ROSTER, Will's hold):** entries under that heading are NOT graded and carry no FLEET_MAP row by ruling — read the section in `PROME/ROSTER.md` for the names and the restriction. Absence from the tables above is the hold, not an omission.*
