# Reader sweep, 2026-11-29: unfinished tasks and old data across 41 desks

**Written:** 2026-11-29 12:41 ET, PROME prome-9b (context 3f5af51d, desktop). **Authority:** Will in PROME's chat 2026-11-29 12:32 ET (prompt clock), verbatim: *"okay I would like you to spawn readers to go through agents looking for unfinished tasks or old data that should be addressed"*.
**Method:** eight read-only readers (general-purpose agents on Sonnet), launched 12:34 to 12:35 ET, all returned by 12:40 ET; brief `BRIEF.md`; ledgers `G1.md` to `G8.md` in this folder, copied unchanged from the session scratchpad. Launch and receipt rows: `PROME/state/ORCH_LOG.tsv`, desk READER, touches 1-SWEEP-G1 to G8.
**Limits:** each reader spent about four minutes on five or six desks; STATUS files were read whole, other files by search. No web access: "old" means old against dates written in the files. PROME checked 19 of the 28 A-ranked rows at their source lines (all 19 held) and none of the B or C rows. A missing finding proves nothing. Not covered: PROME's own files, CATO, dormant and off-fleet directories.

## Counts (28 A, 90 B, 122 C)

| Desk | A | B | C | Reader | PROME checked |
|---|---|---|---|---|---|
| REGINALD | 2 | 4 | 3 | G1 | row 2 (SOFR−IORB dated 11/09 under REG-T-08) |
| OZK | 1 | 2 | 4 | G1 | — |
| WAL | 1 | 1 | 3 | G1 | row 1 (POSITIONS.md:15) |
| FLG | 1 | 0 | 3 | G1 | row 1 (the 11/25 rent-freeze ruling, T-12 ungraded) |
| GIBBS | 0 | 2 | 3 | G1 | — |
| BROCK | 1 | 2 | 6 | G2 | row 1 (STATUS.md:51) |
| SHADE | 0 | 4 | 2 | G2 | — |
| OTTO | 0 | 1 | 4 | G2 | — |
| CARL | 0 | 6 | 1 | G2 | — |
| CREED | 0 | 1 | 4 | G2 | — |
| LIQUID | 1 | 2 | 5 | G3 | row 1 (CATALYSTS.tsv:46) |
| BOND | 0 | 4 | 2 | G3 | — |
| VIOLET | 0 | 1 | 5 | G3 | — |
| HENRY | 2 | 1 | 3 | G3 | rows 1 and 2 (SKEW and USD/JPY rows of the threshold table) |
| LABOR | 1 | 0 | 3 | G3 | — |
| BRENT | 2 | 2 | 6 | G4 | row 1 (TRADE.md against FORGE/STATUS.md:102) |
| FALCON | 2 | 4 | 3 | G4 | row 1 (EXIT_PROTOCOL.md:33) |
| OSPREY | 0 | 4 | 4 | G4 | — |
| HAWK | 0 | 5 | 4 | G4 | — |
| YURI | 0 | 0 | 4 | G4 | — |
| SAM | 0 | 4 | 4 | G5 | — |
| ZHAO | 2 | 5 | 2 | G5 | row 1 (STATUS.md:135 against PREDICTIONS.tsv) |
| HANS | 1 | 3 | 2 | G5 | row 1 (STATUS.md:118) |
| MARCO | 0 | 3 | 3 | G5 | — |
| ORACLE | 1 | 2 | 2 | G5 | row 1 (the 11/27 read, STATUS.md:142) |
| CORAL | 0 | 5 | 4 | G6 | — |
| AEOLUS | 3 | 3 | 3 | G6 | rows 1, 2 and 3 (STATUS.md:82, :17, :96) |
| HOMER | 1 | 1 | 2 | G6 | row 1 (HB-04) |
| CRUISE | 0 | 3 | 3 | G6 | — |
| FERT | 0 | 1 | 1 | G6 | — |
| VULCAN | 2 | 2 | 0 | G7 | — |
| WATT | 0 | 2 | 2 | G7 | — |
| MIDAS | 4 | 1 | 2 | G7 | rows M1, M2 and M3 (STATUS.md:23 and :65, TRADE.md:42) |
| ISHM | 0 | 0 | 4 | G7 | — |
| CYPHER | 0 | 1 | 4 | G7 | — |
| TERRY | 0 | 1 | 2 | G8 | — |
| NEXUS | 0 | 2 | 2 | G8 | — |
| RED | 0 | 2 | 2 | G8 | — |
| WALTER | 0 | 1 | 2 | G8 | the France item (LAST_COMPLETION.md:11 against HANS STATUS.md:9) |
| DEWEY | 0 | 0 | 1 | G8 | — |
| DAEDALUS | 0 | 2 | 3 | G8 | — |

## Every A-ranked row, as the readers wrote them

**REGINALD** | 1 | A | S1 | REGINALD/TRADE.md:21-29 | "## 2. Live legs — pointers, not restatements (structure per FORGE 10/22 11:01 ET capture" ; "`KRE $68P Nov-27-2026 ×10`" | Lists as live KRE $66P Nov-20 x3, $67P Nov-27 x4, $70P x2, $68P x10, ZION $62.5P Nov-20 x2 (and OZK Nov-20 x4), all past expiry; no disposition recorded. Header refresh 11/05. FORGE/STATUS.md:60ff carries the same rows at [11/18 intraday]; no Fidelity view since. Record gap only, resolves at next capture; no reminder to Will (USER.md) | TRADE §2, FORGE KRE section, DOCKET L1090/L1200 (L1200 next-broker-capture does not name these lines) | VERIFIED |

**REGINALD** | 2 | A | S1 | REGINALD/STATUS.md:128 | "SOFR−IORB **−2bp** [11/09]; discount window primary credit $9.219B [Wed 11/04] (not refreshed since)" | Input to live trigger REG-T-08 (action REGINALD/LIQUID/Will); daily series about 13 sessions old | THRESHOLDS.tsv REG-T-08; grep of REGINALD root .md for a later SOFR-IORB reading found none. LIQUID's files not checked | VERIFIED (age in REGINALD) |

**OZK** | 1 | A | U2 | OZK/STATUS.md:11 ; OZK/POSITIONS.md:10 | "the line's 11/20 date has passed and no capture read here shows its outcome, so none is inferred" | OZK $40P Nov-20 x4 outcome unrecorded; FORGE/STATUS.md:85 still [11/18 intraday]; POSITIONS dated 10/22. Waits on a broker capture; no reminder to Will | FORGE row, DOCKET L709 (RESOLVED 10/31), L1200 pending next capture | VERIFIED |

**WAL** | 1 | A | S3/S1 | WAL/POSITIONS.md:15 (header :3) | "**$70P** | **Dec-18-2026** | **1** | **Robinhood** | **September 29 broker holding carry, unverified October 19.**" ... "Only this row carries **GATE-TERRY-ROLL70-EXIT**" | File canonical for WAL legs, dated 10/19. FORGE marks this Robinhood leg "GONE, no close seen" (FORGE/_archive/STATUS_ROTATION_2026-11-05.md:23; absence = closure only INFERRED) and WAL/STATUS says the gate was RETIRED 11/05. FORGE/STATUS.md:107 also records an RH WAL $70P Nov-20 x1 GONE since 11/10 that POSITIONS never lists. Fidelity 70P x2 matches FORGE:86 | POSITIONS head, FORGE rows and archive, WAL STATUS exit table | VERIFIED |

**FLG** | 1 | A | U2 (also U1) | FLG/inbox/WALTER/SIG-W-20261125-043.md ; FLG/STATUS.md:32 ; FLG/workbook/TRIGGERS.tsv:19 | "the NYC rent freeze was UPHELD 11/25** ... This is T-12's event and is not yet graded; T-12 still reads 2026-12-31." | Event dated 11/25; WALTER card header dated 11/26, Role ACTION (titles only): FLG to grade, court-docket read is FLG's, possible TERRY tradeability question. Left out of 11/27-28 session (Will assigned leg 6 only) | processed/ lane (absent), STATUS, TRIGGERS, CALENDAR; no PENDING DOCKET row found for FLG/T-12; no copy found in TERRY's folder | VERIFIED |

**BROCK** | 1 | A | S1 | AGENTS/BROCK/STATUS.md:51 | "**10Y 5.10 [Treasury 11/12]**, red rung met as written again (KB-BRK-488)" | Daily level 10+ sessions old, presented as why DURATION is "the channel actually open" (vector red(4), rung >5.00%). Other desks read below the rung later: BOND par 10Y 4.85 [11/25], 4.94 [11/27]; CREED DGS10 4.85 [11/25]. No score change implied: the rung has no sustain count (VX review 12/07 already dated). | BROCK STATUS/catch-ups show nothing newer than a 5.15 [11/13] mention in catchups/2026-11-17.md; BOND/CREED STATUS lines | VERIFIED |

**LIQUID** | 1 | A | U2 | LIQUID/workbook/CATALYSTS.tsv:46 | "2026-10-30 LIQ-04 source coverage reconciliation — monthly BSL CLO AAA evidence still incomplete" ... "Source coverage remains incomplete" | Review date 10/30 for open prediction LIQ-04 (resolves H2 2026, year-end); row carries no done mark and no later record. | git grep LIQ-04; STATUS §3 does not list it; board_log 10/29 row only notes a non-qualifying newsletter print; DOCKET grep for LIQ-04 returned nothing. | VERIFIED |

**HENRY** | 1 | A | S1/S3 | HENRY/STATUS.md:91 | SKEW "153.55 [Cboe History 11/6] ... ORANGE on 11/6 (3.55 over 150" | Active-threshold row 14 sessions old; line 42 of the same file has SKEW 139.16 [vendor 11/24], under all three lines. Cboe blocked since 11/20, but the newer vendor read is not in the row. | STATUS lines 31-42, 74-93. | VERIFIED |

**HENRY** | 2 | A | S1 | HENRY/STATUS.md:90 | USD/JPY "158.72 [vendor 16:21 ET 11/10]" ... "NOT FIRED (+0.47% at 11:09 ET" | Daily-change trigger state rests on an 11/10 reading (more than 5 sessions). Other desks hold later values (VIOLET 159.51 [11/27]). | STATUS; line 109 says MARKET_DATA USD/JPY cells blank (SAM owns). | VERIFIED |

**LABOR** | 1 | A | U2 | LABOR/STATUS.md:16 | "Newest cohort: Oracle Sep round ... effective 11/13 (claims w/e Nov 14 ...) ... Drop to 2 if claims MA stays <225K (framework lag failed on the cohort)" | Cohort week printed 11/19 (MA 197,750) and 11/25 (196,000), both under 225K; vector 1 still scores 3. The letter names no evaluation window, so it may not be due; no record either way. Owner should say which. | 11/19 card §4 reads the state data ("invisible at state level") but does not grade the v1 drop; grep of 11/12, 11/19, 11/25, 12/3 cards, STATUS_DETAIL, KB for the drop condition. | INFERRED |

**BRENT** | 1 | A | S3 | TRADE.md:3 and :69-71 | "Newer broker evidence, read November 5 evening: FORGE/STATUS carries ANVIL's reconcile..." / "USO Nov20 $170C x1 ... held at the November 5 capture" | FORGE has newer 11/18 and 11/27 reconciles: Nov11 172C left the 11/18 view, disposition UNSEEN (FORGE:48); a USO $139C Dec-04 bought 11/27 (FORGE:102) is not in TRADE.md. Nov06/11/20 rows show no later state. Record staleness only (USER.md: no expiry prompts) | grep of TRADE.md for 139C (no hit); TRADE last commit 11/26; FORGE lines 46, 48, 102 | VERIFIED |

**BRENT** | 3 | A | U4 | SCRATCH.md:23; workbook/REGISTRY.tsv:153,161 | "TANKER-LIVENESS; CUSHING-20M instrument stale" | Two live registry rows carried as instrument problems: CUSHING-20M (routes WALTER IMMEDIATE) last_verified 2026-08-13, TANKER-LIVENESS 2026-08-05; "CUSHING-20M instrument stale" in SCRATCH since 11/26; boot 11/29 lists TANKER-LIVENESS finding | Registry cells and SCRATCH; Cushing level itself is read weekly by routines (about 26-27M, not near 20.0). Cause of the stale flag not opened | INFERRED |

**FALCON** | 1 | A | U4 | workbook/EXIT_PROTOCOL.md:33 | "Brent sustained below $80 (BRENT's number; \"sustained\" duration bar still owed)" | A thesis-kill leg with no duration bar; phrase dates from 10/01 (59 days); STATUS.md:122 still lists "sub-$80 duration bar" as a carried build | git log -S; STATUS | VERIFIED |

**FALCON** | 2 | A | U3 | SCRATCH.md:12; STATUS.md:121 | "Not done (ordinary touch): FRESH_LEG_BASELINE.md row 2 wording and the charter pointer" | Residue of Will ruling WQ-753 A (11/25); VX encoded 11/27, these two not. Recent (2 days) | SCRATCH, STATUS; no later FALCON commit | VERIFIED |

**ZHAO** | 1 | A | S3 | AGENTS/ZHAO/STATUS.md:135 | "ZHA-06 / 07 / 10 ... OPEN — none due inside 60d; see `PREDICTIONS.tsv`" | False now: workbook/PREDICTIONS.tsv Resolve_By is 2026-12-31 for ZHA-06, 07, 10 (also 01, 05), 32 days out. | Printed ID/status/Resolve_By from the ledger; grep DOCKET for ZHA-01/05/06/07/10: no row seen | VERIFIED |

**ZHAO** | 2 | A | S1 | AGENTS/ZHAO/workbook/VX.tsv:26 | "VX-ZHAO-6.05 \| Small Banks Consolidated (count) \| 130+" (Last_Updated 2026-07-16) | Evidence under ZHA-06 (>250 small banks in 2026, 72%, resolves 12/31); mark dated 7/16, count "by June 4 2026". | PREDICTIONS.tsv ZHA-06 note cites VX-ZHAO-6.05 | VERIFIED |

**HANS** | 1 | A | S1/U2 | AGENTS/HANS/registry/THRESHOLDS.tsv:6,7,10,14; STATUS.md:118 | "**Still not re-read:** German 10Y on TE/Bundesbank basis (`T-05` carries 3.3202 [11/11]), daily BTP, UK 30Y benchmark (`T-13`), France budget Senate vote" | Four live threshold rows (T-05 FIRED-OPEN, T-06, T-09, T-13) carry 11/11 values, 12 sessions old; item owed since 11/26 as "next wake", not done 11/29. UK 30Y 5.653 vs 6.00 band. | THRESHOLDS as_of; STATUS:56-61 "not re-read"; proxies (ECB AAA, BoE par) are newer but marked never the threshold basis | VERIFIED |

**ORACLE** | 1 | A | U2 | AGENTS/ORACLE/STATUS.md:142 | "\| Fri 11/27 \| Next gate read (routine 10:15 ET) \| all pins \| — \|" | The 11/27 routine pulled (ROUTINE_RUNS 15:15Z OK) but no grade: VX-ORC-04/06/07/12 Updated 11/26. VX-ORC-12 backs LIVE GATE-ORC-12. Raw 11/27 row: Dec +25 94.5 (level alone does not de-alert; ungraded). SCRATCH says the routine never grades. | git log since 11/27 10:00: only the routine and inbound packets; VX; DOCKET PENDING rows naming ORACLE show no grading row | VERIFIED |

**AEOLUS** | 1 | A | U2 | AEOLUS/STATUS.md:82 | "record \"low water ended\" when 11/27 completes; observed Memphis vs the NWPS path; weekly GTR barge print" | Registered grade (WQ-741 A): 9 of 10 days at 11/26; the 10th day completed 18:00 ET 11/27, after the last session. No grade recorded; no desk session since | git log since 11/27; KB tail ends KB-AEO-342 (11/27 morning) | VERIFIED |

**AEOLUS** | 2 | A | S1 | AEOLUS/STATUS.md:17 | "Henry Hub $3.10 [11/17] vs WQ-736 line $4.43 (KB-314)" | Daily price 7 trading sessions old. The WQ-736 trigger counts only from 11/23, so the reading shown predates its whole counting window | grep for later Henry Hub readings in desk .tsv and .py: none found | VERIFIED |

**AEOLUS** | 3 | A | U2 | AEOLUS/STATUS.md:96 | "Alert-vs-measurement pass on the other channels (promised to Will 11/23) \| next session \| OPEN" | Promise to Will dated 11/23; sessions on 11/24, 11/25 and 11/27 have passed | STATUS, SCRATCH (11/25 block repeats it as open) | VERIFIED |

**HOMER** | 1 | A | S1 | HOMER/registry/THRESHOLDS.tsv:11 (HB-04); docket/CATALYSTS.tsv:2 | "ATTOM Q3 (PATTERN ~mid-Oct; late)" / HB-04 reading "81935 ... 2026-06-30 ... Q2 DERIVED" | Banded foreclosure-starts ladder still reads Q2 (derived). Q3 report expected about mid-Oct; "every owner session until out". 11/25: 404, publication unconfirmed; 11/27 session did not retry | STATUS.md:10 and :129, SCRATCH due list (still "ATTOM Sept/Oct/Q3") | VERIFIED (open); whether ATTOM published is unconfirmed |

**VULCAN** | V1 | A | S1 | VULCAN/TRADE.md:9-15 | "State 2026-10-15" / "Mag-7 34.81%, breadth −3.68pp [holdings 10/14, dry-run] — NOT FIRED" | Live surface (last commit 10/20). STATUS.md:52 now reads 32.4779% and +4.95pp (holdings 11/25). S4 row still cites "11/10 default clocks pending". | git log TRADE.md; STATUS triad | VERIFIED |

**VULCAN** | V2 | A | S3 | VULCAN/TRADE.md:18-34 | "The Q3 10-Q (modeled ~11/09, not yet announced) shows the funding gap closed without new high-cost debt." | The CRWV falsifiers run to 1/15 and TRADE cites only the 10/15 concept card. Q3 results (11/10) and the 10-Q (read 11/12, KB-429, archive/STATUS_EXCERPTS_2026-11-17.md:97) are out; I found no falsifier-by-falsifier result. TERRY now has an approved NOT-FIRED card (TERRY/setups/CRWV_feb19-40-30P_..._2026-11-24.md; thesis owner LIQUID, "VULCAN owns CoreWeave") that TRADE, STATUS and SCRATCH do not name. | grep STATUS, SCRATCH, board_log, KB, excerpts for falsifier / card | VERIFIED (TRADE stale); INFERRED (falsifier never graded elsewhere) |

**MIDAS** | M1 | A | U4 | MIDAS/STATUS.md:23, :52, :65; SCRATCH.md forward item 1 | "Flip to 2: certified settle < $4,050 with DFII10 ≥ 2.40 — UNRESOLVED (no certified source); every vendor bar since 11/10 below" | Open since 10/23 (git -S "Certified gold settle"). On vendor data both legs are on the fired side (GCZ26 $3,535.80 and DFII10 2.73, 11/25), but M1 stays 4 and composite 13 for want of a certified record. SCRATCH calls it a source record still needed; I found no PROME row asking for it. | grep DOCKET, WILL_QUEUE, GATES for certified settle / 4050: no hit (only WQ-758, a different clause) | VERIFIED |

**MIDAS** | M2 | A | S3 | MIDAS/STATUS.md:65 and :52 | "though gold now trades back above the line" ; "Vendor bars 10/29 to 11/03 sat on the fired side, 11/04 and 11/05 above the line." | Both describe 11/05. STATUS.md:23 says every bar since 11/10 is below $4,050 (11/25 $3,535.80). The current-state text states the opposite of current for a live flip rule. | read STATUS whole | VERIFIED |

**MIDAS** | M3 | A | S3 | MIDAS/TRADE.md:36, :42 (also THESIS.md "Registered outlook context") | "Three-month accumulation: trust < 1,035.70 tonnes / 1,040.51 tonnes November 5 ... Above the line" | The line was crossed 11/20 (1,034.43 t) and the positive three-month GLD lean withdrawn to NEUTRAL on 11/27 (STATUS.md:3, :73). TRADE (header "LIVE ledger", data refresh 11/05, last commit 11/18) still shows "modestly higher" and not crossed. GLD is a held position. TERRY was sent a withdrawal packet 11/27. | git log TRADE.md; TERRY inbox listing | VERIFIED |

**MIDAS** | M4 | A | S1 | MIDAS/STATUS.md:48-49 (kill table) | M2: "GSR 78.54 [11/05 MIRROR]" "SLV d200 −26.08%" ; I1: "HGZ26 $6.27 [11/05]; LME 318,675 t ... price leg unmeasured" | Standing-rule-vs-state table shows 11/05 readings as current state (16 sessions). Same file has GSR 88.26 (11/25), SLV d200 −38.72%, copper HGH27 QoQ −20.18% RED, LME 337,925 t (11/26). Fired verdicts (NOT-FIRED) may still hold. | STATUS.md:24-25, :77 | VERIFIED |

## What PROME did with it

- One packet to each of the 41 desks: `AGENTS/<DESK>/inbox/2026-11-29_from-PROME_reader-sweep-unfinished-and-old-data.md`, holding that desk's rows verbatim.
- DOCKET row dated 2026-11-30 for the follow-through (the three Monday wakes it names and the later check of each desk's dispositions).
- No desk file was edited, no score, gate, trigger or prediction was changed, and no position record was touched.
