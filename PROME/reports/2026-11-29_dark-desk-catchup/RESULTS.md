# Dark-desk catch-up, 2026-11-29: results

**Written:** 2026-11-29 01:55 ET (`date`), PROME context `892a1de5` (prome-e3, desktop). **Authority and brief:** `BRIEF.md` in this folder. Fifteen desk sessions (in-process desk agents, Opus), launched 01:13 to 01:29 ET, the last closed out 01:52 ET. Every memo was read by PROME and filed to `PROME/inbox/processed/2026-11-29_from-<DESK>_catch-up.md`; every launch row on `PROME/state/ORCH_LOG.tsv` has its receipt row (`orch_closeout.py --date 2026-11-29`: 0 pending). The memos hold the detail; this table is the index. Figures are the desks', with their dates; PROME recomputed none of them except where the Checked column says so.

| Desk | Dark | Status | What changed | Grades | To TERRY | Checked by PROME |
|---|---|---|---|---|---|---|
| ISHM | 3.6 d | DONE | Capital-goods imports $171.4B in October, +80.0% y/y (Census advance, released 11/27): the equipment boom is largely bought abroad | none | yes, no card | commits, census |
| CRUISE | 3.5 d | DONE | Carnival $28.15 at the 11/27 close, YELLOW; cruise names lagged the market 2 to 3 points over the week; PortMiami FY2026 10.53M (secondary) | none | no | commits, census |
| WATT | 3.6 d | PARTIAL | PJM filed large-load tariff changes 11/16 (ER27-531, ER27-522); PJM price feed still refuses the key (WILL_QUEUE 695) | WATT-09 HIT (on PJM's own notice; tariff text unread) | yes, no card | commits, census, the prediction row |
| ZHAO | 3.6 d | DONE | State Council market support 11/27, Shanghai +3.73% (secondaries); MOFCOM answered the s.301 proposal in words only (primary); HIBOR-SOFR gauge YELLOW to GREEN | none; ZHA-23 prints Sun 11/29 20:30 ET | yes | commits, census |
| FERT | 3.5 d | DONE | Nutrien White Springs, Florida phosphate closes Q2 2027 (6-K 11/04, logged late); CF Faustina capacity stated; potash triage flag | none | yes | commits, census |
| SAM | 3.6 d | DONE | USD/JPY 159.515 [11/27]; BOJ December 76% hike-equivalent; SoftBank own-basis LTV 23.1 to 23.6%, S&P reported above 30% against a 35% trigger (S&P not read) | none; SAM-33 un-fired | yes, no card | commits, census |
| SHADE | 2.5 d | DONE | WQ-756 A encoded; SoftBank credit weaker against paper Athene bought (relays) | T-SHADE-01 NOT MET at 11/25 and 11/27 | no | the charter diff against the ruling record |
| MARCO | 3.5 d | DONE | StatCan revision: Q2 Canadian spend in the US was −5.53% y/y, not +1.2%; Florida overseas arrivals −2.71% y/y against −7.24% nationally; flood: nothing measured yet | none (three prints not out) | yes, no implication | commits, census |
| LABOR | 2.4 d | DONE | No labor release since 11/25; federal funding ends 12/11 and a lapse would halt claims and BLS releases (search summaries only) | none | no | commits, census |
| RED | 2.5 d | PARTIAL | HOLD 72, net-bear 69, no weight moved; LIQUID's composition read confirms the credit widening is broad; CRL-29 window ruling deferred | VX-RED-006 CORRECT; FT-11 FUNDAMENTAL | no | commits, census |
| BOND | 3.5 d | DONE | HY OAS 377 [11/25], new issues still pricing; par yields +8 to 9bp on 11/27; dealers' long-end inventory −$10.5B [as of 11/18]; WQ-750 drafts delivered | none | yes, no card | commits, census |
| CARL | 2.4 d | PARTIAL | Santander subprime auto October: 0 of 3 trusts better than a year earlier (SEC 10-Ds); Black Friday online $13.1B, +11.1% (secondary) | V2 October NOT qualifying; V2 holds 4 | no | commits, census, the three signals in both ledgers |
| BROCK | 2.1 d | DONE | HY 377 while BIZD +4.8% and Apollo +10.6% (11/20 to 11/27); Cable One delisting average and coupon grace converge about 12/15 to 12/23; Optimum event not happened | none; W3 cannot withdraw; BRK-32 PENDING on Cliffwater | yes, no card | commits, census |
| CREED | 3.5 d | DONE | DR-4956 screen: $2.26B securitized CMBS in the declared counties, 1.2% delinquent; river towns about $42.5M, all current; T-03 draft delivered | none | yes | commits, census |
| HANS | 2.5 d | DONE | S&P France outlook to negative 11/27 (secondary; S&P not read); France Q3 GDP −0.2%; EU gas storage 65.97% drawing about 0.6pp a day; euro HY 368 [11/25] | HNS-14 HIT condition met, LOCKED, formal grade 11/30 | yes | commits, census |

## What PROME did besides launch and file

- Registered WILL_QUEUE 760 (RED and the Florida flood thread), 761 (BOND's rewritten score rules) and 762 (CREED's redrafted trigger), each with its card.
- Resolved D:L1251, D:L1297 and D:L1283; registered D:L1311 with the follow-through items.
- Routed the gate's CARL action line by packet (052e6a4349); CARL logged the three signals in this sweep.
- Logged last night's unlogged reader on ORCH_LOG; stopped it and the idle DEWEY helper to free memory.

## Brief defects the desks reported (six, all PROME's)

1. Census counts of "top-level" included standing scaffold files (CRUISE, FERT).
2. SHADE was told to do "its channel" of D:L183; it has none.
3. CARL: WATT's packet was described by its side item.
4. BOND: the 12/9 curve-call line in its docket cannot be met by its 12/03 wake.
5. CREED: the common brief's NEXUS-brief step does not apply to it; its row also carried the WQ-749 draft task, which the launch line did not name.
6. HANS: told that a window through 11/30 stays PENDING; for HNS-14 nothing was missing.

## Controls skipped or bent in this sweep

- Launch rows for CRUISE, CREED and BROCK were appended one to three minutes before their actual launches (memory checks came between); the receipt rows carry the note for BROCK.
- One ORCH_LOG row was hand-corrected before commit (a clock typed from memory, then fixed from `date`); one row's memory figure was a placeholder, corrected from `free` before commit.
- Desks did not pull or push, by the brief; PROME pushed for all.
- No independent read of any desk's grade beyond what the Checked column says.
