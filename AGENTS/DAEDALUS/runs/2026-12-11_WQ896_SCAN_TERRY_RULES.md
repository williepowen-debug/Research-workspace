# TERRY entry-rule origin census (WQ-896 support), read-only

Written 2026-12-11 by DAEDALUS (subagent of the team lead). No repo file was edited. No website was contacted.

## What was read, and how far

| File | Bytes / lines | Coverage |
|---|---|---|
| `AGENTS/TERRY/RISK_RULES.md` | 24,096 B / 157 lines | WHOLE, L1–157, last line (L157 `GOOD_PROCESS_BAD_OUTCOME`) reached |
| `AGENTS/TERRY/RISK_RULES_CONSTRUCTION.md` | 23,582 B / 126 lines | WHOLE, L1–126, last line (L126 rule 23 caveat) reached |
| `AGENTS/TERRY/RISK_SCORING.md` | 10,134 B / 277 lines | WHOLE, L1–277, last line (L277 "prefer a clean NO TRADE") reached |
| `AGENTS/TERRY/STATUS.md` | 23,449 B / 124 lines | L100–124 only, which covers the standing-rules section (L109–113) and the adjacent Guardrails line (L120). L1–99 NOT read (as instructed). |
| `AGENTS/TERRY/CLAUDE.md` | 25,949 B / 207 lines | WHOLE, L1–207 (more than asked); rows taken from hard boundaries L43–51 and dated rule paragraphs |
| Secondary | | `docs/CANON_PROVENANCE.md` grep (only L29–33, about root rule #6); `git log` / `git blame` / `git log -S` (read-only); `USER.md` grep for "X1"; 10 memory files under `memory/auto/` grepped for a stated origin (annex only, NOT used for classification) |

## Conventions used

- **Origin column** quotes only what the rule text itself says (file:line). "NOT STATED" = the text gives no date, instruction or incident for the rule itself. A file's own `Created:` date is not treated as a rule origin.
- **Class NOT STATED** = no origin given. **DESIGN** = an origin or rationale is given but it is a principle, research grade or non-loss observation, with no loss, error or miss cited. **OPERATOR-WORD** = Will directed or ruled it and the text cites no loss/error/miss as the cause. **LOSS-OR-ERROR** / **MISS** as defined in the brief.
- **Effect** is effect on a NEW entry of fresh money. R = RESTRICTS, W = WIDENS, M = MANAGEMENT, N = NEUTRAL.
- **Conj.** YES = must hold in addition to every other rule whenever it applies; a parenthesis names the condition under which it applies.
- Prefixes: RR = RISK_RULES.md, RC = RISK_RULES_CONSTRUCTION.md, RS = RISK_SCORING.md, ST = STATUS.md, CH = CLAUDE.md.

## Main table (102 rows)

| # | ID, file:line | Requires (one line) | Origin as stated in the text | Class | Effect | Conj. |
|---|---|---|---|---|---|---|
| 1 | Prime Directive, RR:10 | A trade is not valid until the loss is defined | NOT STATED | NOT STATED | R | YES |
| 2 | Non-Negotiable #1, RR:14 | TERRY proposes; Will approves; no execution | NOT STATED | NOT STATED | R | YES |
| 3 | Non-Negotiable #2, RR:15 | Every card states max loss budget and invalidation | NOT STATED | NOT STATED | R | YES |
| 4 | Non-Negotiable #3, RR:16 | Live price/level pull before actionable levels | NOT STATED | NOT STATED | R | YES |
| 5 | Non-Negotiable #4, RR:17 | Existing holdings need broker/Will truth | NOT STATED | NOT STATED | R (judgment: binds an entry only where existing holdings matter) | YES (if existing exposure matters) |
| 6 | Non-Negotiable #5, RR:18 | Every plan has a do-not-chase level or condition | NOT STATED | NOT STATED | R | YES |
| 7 | Non-Negotiable #6, RR:19 | Rolls pre-registered or explicitly re-approved | NOT STATED | NOT STATED | M | NO |
| 8 | Non-Negotiable #7, RR:20 | Option trades need a time stop and catalyst map | NOT STATED | NOT STATED | R | YES (options) |
| 9 | Non-Negotiable #8, RR:21 | Expression must fit timing, vol, liquidity, risk/reward | NOT STATED | NOT STATED | R | YES |
| 10 | Checklist: thesis owner, RR:27 | Thesis owner cited (NEXUS/domain/Will) | NOT STATED | NOT STATED | R | YES |
| 11 | Checklist: entry, RR:28 | Trigger + preferred zone + do-not-chase | NOT STATED | NOT STATED | R | YES |
| 12 | Checklist: invalidation, RR:29 | Price/thesis/time invalidation named | NOT STATED | NOT STATED | R | YES |
| 13 | Checklist: risk budget, RR:30 | Max loss in $/%/R; if unknown ask Will | NOT STATED | NOT STATED | R | YES |
| 14 | Checklist: reward, RR:31 | Targets and expected path | NOT STATED | NOT STATED | R | YES |
| 15 | Checklist: time, RR:32 | Expiry/time stop/review cadence | NOT STATED | NOT STATED | R | YES |
| 16 | Checklist: structure, RR:33 | Why this vehicle is the clean expression | NOT STATED | NOT STATED | R | YES |
| 17 | Checklist: counter-case, RR:34 | Best reason not to trade included | NOT STATED | NOT STATED | R | YES |
| 18 | Checklist: approval gate, RR:35 | Explicit Will approve/reject line | NOT STATED | NOT STATED | R | YES |
| 19 | Root-rule-#6 break test, RR:49 (L37–65) | A day-colour break is legitimate only with a direct measurement refuting the proxy (live chain cheaper, in figures) | "Adopted 2026-07-27 off the first live break justified this way (`TRY-VIOLET-VIXCS`, filled)" RR:41; "RATIFIED BY WILL 2026-07-27" RR:65; CANON_PROVENANCE L33 same | DESIGN (judgment: codified from a break the text presents as correct, not from a loss or miss) | W (judgment: it is the only route past root rule #6's day-colour restriction) | NO (an alternative path) |
| 20 | Break test condition 1, RR:60 | No hard guard may be relaxed to make a break fit | "(7/27: the `VIX <20` guard was written on spot while the position settled on the forward ... Flagged, not exploited.)" RR:60 | DESIGN (judgment: a temptation not acted on, no loss) | R | YES (when breaking root #6) |
| 21 | Break test condition 2, RR:61 | Reason written on the card in figures before the fill | "(7/27, the worked example ... spread marked $0.68–0.76 vs Friday's $0.84 ...)" RR:61 | DESIGN (judgment: worked example of a correct break) | R | YES (when breaking root #6) |
| 22 | Open-by-design USO break, RR:69–74 | A re-proposed same-strike calendar roll must re-measure day-colour cost that day; 8/21 figures are no standing pass | "USO Oct-16 135C, 2026-08-21 ... Recorded here 2026-08-23 from BRENT's 8/21 ruling packet. Will deliberately did NOT rule" RR:69–70 | OPERATOR-WORD (judgment: arises from Will's deliberate non-ruling) | M | NO |
| 23 | Option rule 1, RR:80 | Check/caveat bid-ask, IV/skew, OI, theta, event vs expiry, expected move | NOT STATED | NOT STATED | R | YES (options) |
| 24 | Option rule 2, RR:81 | Prefer spreads when outright IV/theta too expensive | NOT STATED | NOT STATED | N (judgment: a structure preference, neither blocks nor permits) | NO |
| 25 | Option rule 3, RR:82 | Match expiry to catalyst + confirmation lag | NOT STATED | NOT STATED | R | YES (options) |
| 26 | Option rule 4, RR:83 | Two expiry frameworks (dateable single-name near; macro/index far) | "From retired root LESSONS #2, WQ-130 2026-08-29" RR:83 | NOT STATED (judgment: only a relocation is cited, no incident) | R | YES (options) |
| 27 | Option rule 5, RR:84 | Earnings/event dates from IR or 8-K, never agent memory | "(OZK was wrong twice)"; "From retired root LESSONS #4, WQ-130 2026-08-29" RR:84 | LOSS-OR-ERROR | R | YES (event-dated cards) |
| 28 | Option rule 6, RR:85 | If the trade needs a roll, the roll rule is in the original plan | NOT STATED | NOT STATED | R | YES (if a roll is needed) |
| 29 | Durable finding #1, RR:93 | Fresh capital deploys only on a fired trigger, never the calendar; dry powder is a position | "EMBEDDED FROM AUTO-MEMORY 2026-08-04" RR:87–89; rule text says "Will deploys fresh capital only on a fired trigger" RR:93; no incident in text | OPERATOR-WORD | R | YES |
| 30 | Finding #1 amendment (IDEAS), RR:95 | TERRY may propose NOT-FIRED ideas with trigger state, size, $ risk; above $500 or "a fill against X1" is Will's per-card choice; does not authorize deployment or relax hard guards/day colour | "October20 11:50ET operator amendment ... Will: 'we can loosen rules for trade ideas' (committed PROME packet ff9531ffc; USER.md ...)" RR:95 | OPERATOR-WORD | W | NO (an exception path; other guards still apply) |
| 31 | Durable finding #2, RR:96 | A cooldown gate blocks main-arm capital, not automatically a small pre-approved defined-risk hedge | NOT STATED in RR (memory link only) | NOT STATED | W (judgment: lets a hedge through a gate that blocks main-arm entries) | NO |
| 32 | Durable finding #3, RR:97 | Two-stage approval: in-principle unblocks re-mark work; final [Approve] is the execute authorization | NOT STATED | NOT STATED | M (judgment: process inside the approval NN1 already requires) | NO |
| 33 | Durable finding #4, RR:101 | State-file cost basis and P/L not authoritative; confirm with Will | "Recorded fills can be wrong and have failed to reconcile" RR:101 (undated) | LOSS-OR-ERROR (judgment: generic, undated error claim) | M | NO |
| 34 | Durable finding #5, RR:102 | Pull the live chain at every decision point; carried marks go phantom | NOT STATED ("Non-Negotiable #3 with a named failure mode") | NOT STATED | R | YES (options) |
| 35 | Durable finding #5b, RR:103 | Vendor chain marks are screening marks; a fill is priced from the broker | "2026-09-11, measured, n=1 live incident ... XLE Sep-30 65C at bid 1.66; Fidelity ... 1.51" RR:103 | LOSS-OR-ERROR (judgment: a measured data error; no trade loss stated) | R | YES (options) |
| 36 | Durable finding #6, RR:105 | Grade execution only against same-timestamp marks | "I published a behavioural conclusion about my own limit-setting, n=2 ... n was actually 0" RR:105 (undated) | LOSS-OR-ERROR | M | NO |
| 37 | Durable finding #6b, RR:107 | Never hand-write a clock time or weekday; read it from `date` | "2026-08-04: hand-written prose stamps ran +66 to +69 minutes fast" RR:107 | LOSS-OR-ERROR | M | NO |
| 38 | Durable finding #6c (fleet N5), RR:109 | A futures daily bar is a quote, not a close (5 clauses) | "fleet rule N5, Will-ratified 2026-08-11, consumed 2026-08-13 ... WALTER SIG-W-20260811-002" RR:109 | OPERATOR-WORD (judgment: Will-ratified; no incident cited in this file) | R (judgment: binds gate levels on futures-gated cards) | YES (futures-gated cards) |
| 39 | Durable finding #7, RR:113 | Match the vehicle to the open transmission channel | NOT STATED in RR | NOT STATED | R (judgment: steers vehicle choice away from single-name puts in a suppressed tape) | YES |
| 40 | Durable finding #8, RR:114 | VRP collapse is not uniform (rates pay full vol tax; single names cheap except into earnings) | NOT STATED | NOT STATED | N (judgment: a pricing input) | NO |
| 41 | Durable finding #9, RR:118 | Every profit zone needs its own P/L-keyed harvest rule | "NO_HARVEST_RULE, Will-ruled fleet-wide 7/31 ... root cause of the desk's only realized loss: −$111.60 on TRY-VIOLET-VIXCS" RR:118 | LOSS-OR-ERROR | M (judgment: content of the exit plan; a card without it is incomplete) | NO |
| 42 | Durable finding #10, RR:119 | State the mark before recommending a cleanup exit; at a bad mark use a window trigger | NOT STATED | NOT STATED | M | NO |
| 43 | Durable finding #11, RR:120 | A collapsed conditional leg means the stop is disarmed; re-spec at once | "Will, 2026-06-18, on SAM's post-BOJ AND-stop collapse" RR:120 | OPERATOR-WORD (judgment: Will's distinction drawn on a control gap, no loss cited) | M | NO |
| 44 | Durable finding #12, RR:121 | A fired kill-switch is held, never retro-applied | NOT STATED | NOT STATED | M | NO |
| 45 | Durable finding #13, RR:125 | Demote a dormant ledger by verification | NOT STATED | NOT STATED | M | NO |
| 46 | Citation form, RR:129 | Cite "construction rule #N", never bare "#N" | "Flagged by PROME 2026-09-12 from a blind cold read of HEARTBEAT.md" RR:129 | LOSS-OR-ERROR (judgment: an unresolvable citation, a record error) | M | NO |
| 47 | Read-before-card, RR:131 | Read RISK_RULES_CONSTRUCTION.md in full before any actionable card | NOT STATED | NOT STATED | M (judgment: process prerequisite) | NO |
| 48 | Construction rule #14, RC:13–28 | Separate structure from moment properties; grade a moment property once, at fire, with its timestamp; do not chase it | "The incident, 2026-08-04. TRY-BRENT-USOARM leg (b) ... graded five times in one morning by three agents" RC:22 | LOSS-OR-ERROR (judgment: grading-process error; the stand-down it could have caused is hypothetical) | M (judgment: governs when a gate is graded) | NO |
| 49 | Construction rule #15, RC:30 | A decay-keyed gate carries zero thesis information; say so on the card before it fires | "(8/4: USO leg (a)'s cushion widened 2.5% → 7.3% on the same morning BRENT cut his own dip confidence 88% → 85%.)" RC:30 | DESIGN (judgment: an observation, no loss or miss) | R | YES (decay-keyed gates) |
| 50 | Construction rule #16, RC:32 | Expiry matches the view's horizon; a structural view in a same-day instrument is wrong | "QQQ view ... $452 [swing card] vs ≈ −$4,341 [11 tickets at 0–1 DTE] ... POSTMORTEMS.md 2026-08-04" RC:34–41 | LOSS-OR-ERROR | R | YES (any tenor choice) |
| 51 | Rule #16 corollary, RC:43 | A control that never fired needs its form changed (resting order or premium-capped structure) | "That cluster's hard stop was specified in four consecutive reviews and executed zero times" RC:43 | LOSS-OR-ERROR | M (judgment: shapes stops on positions) | NO |
| 52 | Construction rule #17 (fleet N4), RC:45 | The size-increasing branch carries the higher evidential burden, shown in the spec's numbers | "fleet rule N4, Will-ratified 2026-08-11 ... BRENT's crude 'FUEL SPENT' fuller-size branch rested on ... 477–483 contracts ... not the 1,512 its label implied" RC:45 | LOSS-OR-ERROR (judgment: an analytic error, no trade loss stated) | R | YES (any sizing claim) |
| 53 | Construction rule #18, RC:47–55 | A print never justifies a >10% OTM strike; match the measured envelope or take tenor past the print; size against post-print mark | "Promoted from options/IV_CRUSH_PARTB_2026-08-13.md, Will-approved 2026-08-13 ... the July book held 12.7–15.5% OTM strikes through prints" RC:47 | LOSS-OR-ERROR (judgment: cites the July book's strikes, no dollar loss in this text) | R | YES (print-catalyst cards) |
| 54 | Construction rule #19, RC:57–67 | Any series-derived extreme states its bar count; a short series' verdicts are suppressed | "Will-approved 2026-08-18. Born from WALTER SIG-W-20260813-002 + this desk's own reproduction" RC:57; ^TNX 18 vs 60 bars RC:59 | LOSS-OR-ERROR (judgment: a data defect, no trade loss) | R (judgment: a short series cannot fire a gate verdict) | YES (quoted extremes) |
| 55 | Construction rule #20, RC:69–79 | Entry half unrecoverable after fill; retroactive write-up is management-only; forward max loss = remaining mark | "Will-approved 2026-08-18. Forced by USO $135C Oct-16 ×2 — $1,421.33 basis, in the book on no rail, no card, no owner agent" RC:69 | LOSS-OR-ERROR (judgment: a position entered with no card, a process error) | M | NO |
| 56 | Construction rule #21 (band binds new deployments), RC:83, 88–89 | The 60–90 DTE band governs new structural deployments; any strike/structure change is a new deployment | "Will-ruled 2026-08-21 ~16:3x ET on the USO Oct-16 135C pair ... Mirrored here 2026-08-23" RC:81 | OPERATOR-WORD | R | YES (structural deployments under a band) |
| 57 | Construction rule #21 (roll scope), RC:83, 93–95 | Rolls (same underlying/strike, later expiry) are exempt from the band; still Will-gated | same as row 56 | OPERATOR-WORD | M | NO |
| 58 | Construction rule #22, RC:97–108 | A continuous `XX=F` ticker is unsafe for any graded number; name the contract or state basis and check the roll | "BRENT → TERRY 2026-08-20; adopted here 2026-08-23. I am a first-party casualty: I quoted a $99.14 diesel crack" RC:97; "Amended 2026-09-24 on PROME's L429 census" RC:97 | LOSS-OR-ERROR | R (judgment: a gate level on `=F` is not valid until the contract is named) | YES (futures levels) |
| 59 | Construction rule #23, RC:114–126 | Name the driver in figures before any add; no name means no add, and reduce | "SAM → TERRY 2026-08-27 ... the FXY thesis is the worked example" RC:114 | DESIGN (judgment: a principle; the worked example cites no loss or miss) | R (judgment: binds adds, not a first entry) | YES (adds only) |
| 60 | Core rule, RS:10–14 | TERRY never executes; every actionable output ends with the approval line | NOT STATED | NOT STATED | R | YES |
| 61 | Gate: thesis owner, RS:24 | Owner with file/source | NOT STATED (file created 2026-06-21, RS:3) | NOT STATED | R | YES |
| 62 | Gate: edge, RS:25 | Explicit edge claim, "not vibes" | NOT STATED | NOT STATED | R | YES |
| 63 | Gate: catalyst, RS:26 | Date/event/threshold that forces repricing before time stop | NOT STATED | NOT STATED | R | YES |
| 64 | Gate: entry, RS:27 | Trigger + no-chase level | NOT STATED | NOT STATED | R | YES |
| 65 | Gate: structure, RS:28 | Structure beats alternatives | NOT STATED | NOT STATED | R | YES |
| 66 | Gate: independence, RS:29 | N_eff stated with shared antecedent | "Adopted 2026-07-26, Will-approved ... SC-03" RS:76; regional-bank put basket "≈ −$5,291 total ... N_eff ≈ 1.2, sized as 3" RS:92 | LOSS-OR-ERROR | R | YES |
| 67 | Gate: max loss, RS:30 | $ / % portfolio / R unit | NOT STATED | NOT STATED | R | YES |
| 68 | Gate: invalidation, RS:31 | Price, thesis, time or event | NOT STATED | NOT STATED | R | YES |
| 69 | Gate: liquidity, RS:32 | Bid/ask, OI/volume, or [CHAIN_NEEDED] | NOT STATED | NOT STATED | R | YES |
| 70 | Gate: event risk, RS:33 | Gap/catalyst risk known and sized | NOT STATED | NOT STATED | R | YES |
| 71 | Gate: position truth, RS:34 | Broker/Will truth or [POSITION_STATE_UNKNOWN] | NOT STATED | NOT STATED | R | YES |
| — | (gate list consequence, RS:36) | "If any gate is missing, output CONDITIONAL or NO TRADE, not PROPOSED" | NOT STATED | — | (makes rows 61–71 conjunctive) | — |
| 72 | Edge score table, RS:63–68 | Negative/unclear edge = NO TRADE; small = watch/tiny only; moderate = possible card | NOT STATED | NOT STATED | R | YES |
| 73 | p_model honesty, RS:70 | Never invent a precise p_model; label subjective | NOT STATED | NOT STATED | M | NO |
| 74 | Effective-N, RS:80–98 | Size to independent views; state N_claimed, shared antecedent, N_eff; combine with book exposure sharing a falsifier | "Adopted 2026-07-26, Will-approved. Source grade: research/SIGNAL_COMBINATION_2026-07-26.md SC-03" RS:76; worked example −$5,291 basket RS:92 | LOSS-OR-ERROR | R (caps size) | YES |
| 75 | Fractional Kelly, RS:120–129 | Never full Kelly; cap 0.25× Kelly; final size = smallest of Kelly, max loss budget, liquidity, event-risk cap; uncertain edge = shrink or NO TRADE | 0.25× cap NOT STATED; rejected variant "graded SC-05 2026-07-26" RS:122 | NOT STATED (judgment: the cap itself has no origin; the SC-05 rejection is DESIGN) | R | YES |
| 76 | Execution block, RS:142–156 | Blocked unless Will approves, max loss, invalidation, entry/no-chase, liquidity, position truth (+3 venue checks for PM/on-chain) | NOT STATED | NOT STATED | R | YES |
| 77 | Calibration, RS:163–186 | Record forecast before outcome; no calibration row without a prior probability | NOT STATED | NOT STATED | M | NO |
| 78 | Postmortem taxonomy, RS:192–221 | Classify every closed/dead trade on 9 dimensions + loss tags | NOT STATED | NOT STATED | M | NO |
| 79 | Prediction-market add-on, RS:231–262 | Require ORACLE packet; tradeable_edge ≤ 0 = no trade; KL bits or entropy alert never executable alone | NOT STATED | NOT STATED | R | YES (prediction markets) |
| 80 | Output standard, RS:268–277 | Verdict/edge/sizing/execution status; prefer a clean NO TRADE over a clever underspecified idea | NOT STATED | NOT STATED | R (judgment: L277 is a stated preference against underspecified ideas) | YES |
| 81 | Standing rule: fired trigger, ST:111 | Fresh capital deploys ONLY on a fired trigger | "(Will 2026-06-26)" ST:111 | OPERATOR-WORD | R | YES |
| 82 | Standing rule: $500 per card, ST:111 | Max loss $500 per card | "(Will 2026-06-26)" ST:111 | OPERATOR-WORD | R | YES |
| 83 | Risk unit, ST:112 | 1R = $250; hard cap 2R = $500 per idea | "(Will-ratified 2026-08-04)" ST:112 | OPERATOR-WORD | R | YES |
| 84 | Position truth, ST:113 | From Will/FORGE only; pull live before fire-card sizing | "(root rule #4)" ST:113, no date | NOT STATED | R (judgment: binds sizing when exposure exists) | YES |
| 85 | Guardrails, ST:120 | No execution; Will approval every trade; no stale prices/marks; no triage without truth; no macro re-underwriting | NOT STATED | NOT STATED | R | YES |
| 86 | Hard boundary 1, CH:45 | No execution; never imply an order was placed | NOT STATED | NOT STATED | R | YES |
| 87 | Hard boundary 2, CH:46 (+CH:57–59) | Every actionable plan ends with the approval line | NOT STATED | NOT STATED | R | YES |
| 88 | Hard boundary 3, CH:47 | No thesis ownership; instrument desks' call (KREW/QUBE) governs their instrument, other read shown beside, never averaged; a dated view-change packet gets a card or a reasoned NO CARD | Base clause NOT STATED; instrument-desk clause "Will 2026-12-02: KREW for KRE, WQ-813 A Amendment 1a; QUBE for QQQ, WQ-816 A" CH:47 | OPERATOR-WORD (instrument-desk clause; base clause NOT STATED) | N (judgment: decides whose view a card follows; obliges a response, not an entry) | NO |
| 89 | Hard boundary 4, CH:48 | No naked stale prices; no chain = structure conditionally | NOT STATED | NOT STATED | R | YES |
| 90 | Hard boundary 5, CH:49 | No vague ideas: entry, invalidation, target, expiry/time stop, sizing, review cadence | NOT STATED | NOT STATED | R | YES |
| 91 | Hard boundary 6, CH:50 | Respect position truth or mark [POSITION_STATE_UNKNOWN] | NOT STATED | NOT STATED | R | YES (if existing exposure matters) |
| 92 | Hard boundary 7, CH:51 | Risk first: start with max loss/invalidation | NOT STATED | NOT STATED | R (judgment: an ordering principle) | YES |
| 93 | Operator override (ideas), CH:95 | New ideas may be proposed NOT-FIRED with numerical state/risk and individual Will approval; hard guards remain | "Operator override October 20, 11:32/11:50 ET (USER.md; PROME a5af2e30e/ff9531ffc)" CH:95 | OPERATOR-WORD | W | NO |
| 94 | Operator override (pause), CH:95 | C5 held-line card commissions and expiry-reminder/sell-push duty PAUSED; book supplied fills, never infer dispositions | same as row 93 | OPERATOR-WORD | M | NO |
| 95 | BOOT 5a BOARD pull, CH:107 | ID-diff BOARD signals naming TERRY; log each read id | "EXEMPT under spec v0.21 (2026-08-26) ... Measured cost of having had no such step (2026-09-11 back-fill): ... ALL FIVE dated ≥8/28 reached this desk by no route at all" CH:107 | LOSS-OR-ERROR (judgment: signals missed in delivery, not a trade miss) | M | NO |
| 96 | BOOT 7, CH:111 | Read template + RISK_RULES_CONSTRUCTION in full before a full proposal | "moved off the boot path on 2026-09-03 (read-cap split)" CH:111 | NOT STATED (judgment: the date is a relocation) | M | NO |
| 97 | BOOT 14 corrections check, CH:120 | Run R1 corrections boot check; receipt any named correction | "FORUM-6 ruling ①, Will-approved 2026-08-17" CH:120 | OPERATOR-WORD | M | NO |
| 98 | Day-trading review dormant, CH:125 | Full day-trading review dormant until Will sends a full activity file | "WQ-798 A, Will 2026-12-01 20:20 ET" CH:125 | OPERATOR-WORD | M | NO |
| 99 | Worth a look, CH:126 | Judge ideas on odds and payoff, never on proof of edge; an interesting shape without proven edge goes to WORTH_A_LOOK with odds locked, not dropped as NO CARD; approval unchanged | "Will 2026-12-03 13:21 ET, verbatim: 'it would be very difficult, almost impossible to prove edge ...'" CH:126 | OPERATOR-WORD | W (judgment: removes "no proven edge" as a reason to drop an idea; it lists, it does not enter) | NO |
| 100 | WRITE-BACK 0c small items, CH:137 | Sub-threshold items go in the matching combo row of SIGNALS.tsv | "WQ-622, Will 2026-11-05" CH:137 | OPERATOR-WORD | M | NO |
| 101 | WRITE-BACK 3b histories, CH:141 | Keep KRE/QQQ position histories current; notify KREW/QUBE | "Will 2026-12-02 21:43 ET" CH:141 | OPERATOR-WORD | M | NO |
| 102 | IDEA_SHELF, CH:173 | A SHELVED idea is revived only by Will's word and re-priced from scratch | "(Will 2026-10-29)" CH:173 | OPERATOR-WORD | R (judgment: binds shelved ideas only) | YES (shelved ideas) |

Not tabulated as rules (read, judged non-rule or housekeeping): RR:1–7 read-cap headers; RR:146–157 postmortem tag list; RS:40–59 edge formulas (definitions); CH:127 dashboard cadence (undated); CH:135, 136, 138–143 write-back housekeeping (undated or push mechanics); CH:153 STATUS size rule; CH:175 PAPER_BOOK "never a license to size up" (undated; would be R if counted).

## (a) Count, origin class × effect

| Class \ Effect | RESTRICTS | WIDENS | MANAGEMENT | NEUTRAL | Total |
|---|---|---|---|---|---|
| NOT STATED | 47 | 1 | 10 | 2 | 60 |
| LOSS-OR-ERROR | 9 | 0 | 9 | 0 | 18 |
| OPERATOR-WORD | 7 | 3 | 8 | 1 | 19 |
| DESIGN | 4 | 1 | 0 | 0 | 5 |
| MISS | 0 | 0 | 0 | 0 | 0 |
| **Total** | **67** | **5** | **27** | **3** | **102** |

No rule in these five files cites a missed opportunity, a late entry, or a block that cost money as its origin.

## (b) Rules that WIDEN, in date order

| Date (as stated) | Row | Rule |
|---|---|---|
| 2026-07-27 | 19 | Root-rule-#6 break test, RR:49 (adopted and ratified that day) |
| 2026-10-20 | 30 | Finding #1 amendment (IDEAS), RR:95 |
| 2026-10-20 | 93 | Operator override (ideas), CH:95 |
| 2026-12-03 | 99 | Worth a look, CH:126 |
| undated in text | 31 | Durable finding #2 cooldown main vs hedge, RR:96 (memory file says 7/24; embedded 2026-08-04) |

## (c) Conjunctive RESTRICTS set for a small first entry on an unproven idea

66 rows (all 67 RESTRICTS rows except #59, rule #23, which binds adds only). Many restate the same requirement across files.

**Always bind (43):** PD RR:10 · NN1 RR:14 · NN2 RR:15 · NN3 RR:16 · NN5 RR:18 · NN8 RR:21 · checklist RR:27, 28, 29, 30, 31, 32, 33, 34, 35 · finding #1 fired trigger RR:93 · finding #7 vehicle RR:113 · RS core RS:10–14 · 11 gates RS:24–34 (with RS:36) · edge table RS:63–68 · effective-N RS:80–98 · Kelly cap RS:120–129 · execution block RS:142–148 · output standard RS:268–277 · ST fired trigger ST:111 · ST $500/card ST:111 · ST 1R/2R cap ST:112 · ST guardrails ST:120 · HB1 CH:45 · HB2 CH:46 · HB4 CH:48 · HB5 CH:49 · HB7 CH:51.

**If an option (7):** NN7 RR:20 · option rules RR:80, 82, 83 · finding #5 RR:102 · finding #5b RR:103 · rule #16 RC:32.

**If a condition is present (16):** existing exposure: NN4 RR:17, ST:113, HB6 CH:50 · event-dated: RR:84 · needs a roll: RR:85 · breaking root rule #6: RR:60, RR:61 · futures-gated: finding #6c RR:109, rule #22 RC:97 · decay-keyed gate: rule #15 RC:30 · sizing claim: rule #17 RC:45 · print catalyst: rule #18 RC:47 · quoted extreme: rule #19 RC:57 · under a tenor band: rule #21 RC:83 · prediction market: RS:231–262 · shelved idea: CH:173.

Duplication clusters within that set (same requirement, several homes): approval (RR:14, 35; RS:10–14, 142–148, 268–277; ST:120; CH:45, 46) · defined loss (RR:10, 15, 30; RS:30, 142–148; CH:49, 51) · invalidation (RR:29; RS:31, 142–148; CH:49) · entry/no-chase (RR:18, 28; RS:27, 142–148) · live data (RR:16, 102, 103; CH:48; ST:120) · position truth (RR:17; RS:34, 142–148; ST:113, 120; CH:50) · fired trigger (RR:93; ST:111) · size cap (ST:111, 112; RS:80–98, 120–129).

Outside these five files but also binding a first entry: root CLAUDE.md rules #5 (approval) and #6 (puts on green days, calls on red days). Not counted.

## (d) Pairs giving opposite instructions for the same situation

1. **Size above $500.** ST:112 *"hard cap `2R = $500` per idea"* (and ST:111 *"Max loss `$500` per card"*) vs RR:95 *"A size above the default$500 or a fill against X1 is an explicit per-card choice for Will, never pre-approved."* One says hard cap, the other says default that Will may exceed. STATUS L111–113 carry no reference to the 10/20 amendment.
2. **Entry before the trigger fires (UNCLEAR).** ST:111 *"fresh capital deploys ONLY on a fired trigger"* and RR:93 vs RR:95 *"a fill against X1 is an explicit per-card choice for Will"* and CH:95 *"New trade ideas may be proposed NOT-FIRED ... with individual Will approval"*. RR:95 also says *"Proposal permission does not itself authorize deployment."* "X1" is not defined in any of the five files (USER.md L54 points to `PROME/STATUS.md` § Restrictions, not read). Whether a NOT-FIRED fill is permitted therefore cannot be determined from these files.
3. **Unproven edge (partial, judgment).** RS:65 *"Negative / unclear | no measurable edge | NO TRADE"*, RS:129 *"If edge estimate is uncertain, shrink sizing aggressively or mark `NO TRADE`"*, RS:277 *"prefer a clean `NO TRADE` over a clever but underspecified idea"*, RS:25 *"explicit edge claim, not vibes"* vs CH:126 *"judge an idea on odds AND payoff, never on proof of edge. An idea with an interesting shape and no proven edge is not dropped as NO CARD"*. Partial because CH:126 sends the idea to a list (WORTH_A_LOOK), not to a PROPOSED card. They conflict on whether "no proven edge" ends the idea. They do not directly conflict on entry.
4. **Held option legs without management (judgment).** RC:76 *"'Recorded, unowned' is NOT an acceptable terminal state for an option leg"* vs CH:95 *"C5 held-line card commissions and expiry-reminder/sell-push duty are PAUSED. Existing held cards are reference"*. Partial: CH:95 pauses a duty and does not say legs go unmanaged.
5. **Housekeeping only, not a trading rule.** RR:5–6 sets the next re-measure at *"2027-03-03"* (after the 12/03 re-measure), but RC:7 and CH:155 still say *"on 2026-12-03"*.

Noted, not a pair within these files: RC:116–120 (rule #23, TRIM when an un-underwritten driver paid) states that it resolves an ambiguity in root rule #7 ("don't trim size"), which is outside these files.

## (e) Commit dates (what was run)

Commands: `git log --format='%h %cs %s' -- AGENTS/TERRY/<file>`; `git show <sha> --unified=0` and `--word-diff=plain` on the top commits; `git blame --date=short -L` on rule-line ranges (RR L8–144, ST L109–120, CH L43–51/95/122–127/135–143); `git blame -w -C -C -M` on ST L111–113; `git log -S 'ONLY on a fired trigger'` and `-S '1R'` on STATUS.

| File | Most recent commit | Most recent commit that changed a rule line |
|---|---|---|
| RISK_RULES.md (22 commits) | `0fb9e27923` 2026-12-03 (header L5–6 re-measure only) | `88df2f1263` 2026-11-08 changed L129 (citation-form note, WQ-652 A wording). Last change to a trading-rule line: `ef517dc6ad` 2026-10-20 (added L94–95, the finding #1 amendment) |
| RISK_RULES_CONSTRUCTION.md (3 commits) | `887d30480f` 2026-12-01 | `887d30480f` 2026-12-01 touched rule #23 L114, but only a link path (`setups/` to `setups/_archive/`). Last substantive change: `04c5c7aadf` 2026-09-24 (rule #22 L97, L104 amended) |
| RISK_SCORING.md (3 commits) | `474e2c9bb4` 2026-07-26 | `474e2c9bb4` 2026-07-26 (added Independence gate L29, §2b L74–103, Kelly rejected-variant L122) |
| STATUS.md (421 commits) | `056e842663` 2026-12-11 | Standing-rule lines L111–113 last touched by `2432a64aa9` 2026-09-14 (blame with -C -M still 2026-09-14; a restructure that promoted them out of the capability inventory, per ST:115). Text first added: fired trigger + $500 in `6fcf2dca3b` 2026-06-26 ("$500/card locked"); "1R" earliest in `55a44caedc` 2026-08-04. Guardrails L120: `6fcf2dca3b` 2026-06-26 |
| CLAUDE.md (42 commits) | `5eb997d252` 2026-12-03 (L122 heading count) | `074cf94327` 2026-12-03 (L126 Worth a look). Hard boundaries: L47 `6a075eef12` 2026-12-02; L43–46, L48–51 `3d115429dbc` 2026-06-20 (unchanged since creation) |

## Annex: origins found only in memory files (secondary; NOT used in the Class column)

| Row | Memory file | Stated origin there | Class it would imply |
|---|---|---|---|
| 29 finding #1 | feedback_deploy_on_trigger_not_calendar | "Will 2026-06-26: with limited funds and after sizable realized losses on deep-OTM short-dated puts ..." | LOSS-OR-ERROR (+ OPERATOR-WORD) |
| 31 finding #2 | finding_cooldown_gate_differential_main_vs_hedge | "7/24 BRENT tail-rider fill discipline call" | not determinable from the grep line |
| 32 finding #3 | finding_fill_in_principle_vs_final_approve_pattern | "7/24 BRENT tail-rider fill pattern that worked" | DESIGN |
| 33 finding #4 | feedback_position_cost_basis_not_authoritative | 2026-05-28 SAM "$57.48 blend" vs Will's $58.32 | LOSS-OR-ERROR |
| 34 finding #5 | finding_option_marks_need_live_chain | rule 4 applied to underlyings but not derivatives (undated in grep) | LOSS-OR-ERROR (judgment) |
| 39 finding #7 | feedback_put_vs_duration_expression | "2026-05-21 ... −84% loss on $3,200 BROCK-domain put book ... TLT puts +$600" | LOSS-OR-ERROR |
| 40 finding #8 | finding_vrp_split_rates_vs_singlename | "Dug 2026-07-17 (Will-directed ...)" research | DESIGN |
| 42 finding #10 | feedback_exit_recommendations_need_mark_context | "Will pushed back on RED's mech[anical close]" | OPERATOR-WORD |
| 44, 45 findings #12, #13 | (respective files) | rationale only; #13 "validated BRENT KB/VX/FLOW 2026-06-14" | DESIGN |

## What was not read or could not be determined

- TERRY STATUS.md L1–99 not read (out of scope). That includes the WQ-896 DRAFT v2 note at ST:5, which was seen only in a grep hit.
- "X1" is undefined in the five files. Its definition is said to be in `PROME/STATUS.md` § Restrictions, which was not read. So pair (d)2 is unresolved.
- The 60–90 DTE tenor band's own source card was not read. RC:83 cites it as existing.
- Classification marked "(judgment)" is a judgment call; the reason is given inline.
- Memory-file origins were grep lines only, not whole reads.
