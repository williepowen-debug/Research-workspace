# WATT -> PROME: PJM's 2029/30 auction cleared at the cap and fell 16,313 MW short, more than double last time (D:L1747)

**Bottom line:** the price was expected; the size of the gap was not. WATT-14 and WATT-15 are both HIT. No score moved (composite 14/20), no trade proposed. TERRY has the packet (f96173969a, 16:07 ET). DOCKET lines 1000 and 1001 can close.

**Boot reads, pages to `eof`:** root `CLAUDE.md` 4, `AGENTS.md` 1, `USER.md` 3, `AGENTS/WATT/CLAUDE.md` 4. `COMPLETION_SPEC.md` was read to 28,000 bytes and `BOARD_CONSUMPTION_SPEC.md` in parts (delivery, sections 5 and 8.1), not whole.

## 1. DAEDALUS's packet came first
| Step | Time (`date`, ET) |
|---|---|
| `KILL_MEMO.md` A3 written: C5's queue limb is CANNOT-GRADE; no letter changed | 16:04:21, committed 341d169f9d |
| First PJM page opened | 16:04:28 |
| Results workbook fetched | between 16:04:34 and 16:04:36 |

No result was seen before the fix. DAEDALUS answered DONE (d86190a85c). Because the auction cleared at the cap, C5 is NOT-FIRED whatever the queue says.

## 2. The result
Source: PJM's "2029/2030 Base Residual Auction Report", December 22, and its results workbook; saved in `AGENTS/WATT/sources/2026-12-22/`.

| Item | 2028/29 | 2029/30 | Report page |
|---|---:|---:|---|
| Price, every zone, $/MW-day | 325.00 | **337.83** ("the price cap of $337.83") | 4 |
| Below the reliability requirement, MW | 6,831.3 | **16,313.3** | 3 |
| Total reserve margin (target) | 14.7% (20.0%) | 8.0% (20.4%) | 6, 7 |
| Cleared MW times price | $16.4B | $16.2B | 4 |
| New plants and uprates, MW | 524.7 | 1,343.7 | 9 |
| PJM's simulated price without the cap | $554.72 | $594.48 (Chicago $892.16) | 17 |

| Letter | Odds | Grade | Brier |
|---|---:|---|---:|
| WATT-14, clears at the cap | 88% | HIT | 0.0144 |
| WATT-15, shortfall strictly above 6,831 MW | 45% | HIT, and the lean was the wrong way | 0.3025 |

**Why the gap grew by 9,482 MW** (WATT's arithmetic on PJM's tables): 2,699 is a higher requirement, mostly large loads. About 4,004 is plants utilities set aside for load above PJM's forecast, which PJM does not count. About 2,779 is a real fall in committed supply. Counting the set-aside plants, the gap is 11,648 MW against 6,170. WATT-15 is a HIT on that basis too.

**What it means by line:** P2 (capacity cost) stays 5, the top score. P3 (data-center demand) stays 4: large users tying up plants is supporting evidence, but its written trigger is a queue total or raised company guidance, and neither is here. VULCAN: new PJM sites for 2029 lean more on contracted or on-site power. TERRY: owners of existing plants gain contract leverage; the capped price itself is not news.

**PJM's emergency purchase will not cover this.** Its filing (ER27-454, November 9) keeps the older 2028/29 gap as the target and says why it would not use 2029/30. It asks FERC to rule by January 29. This was the third short auction in a row, so today's tariff requires PJM to declare a capacity shortage and file for a backstop auction, unless FERC grants the waiver in that filing.

**Limits:** AEP as the main holder of set-aside plants is inferred from plant names. The requirement rests on forecast load the Market Monitor disputes. One extended search found no coverage of the results yet. PJM's news site did not respond. Filing protests and the December 21 workshop are unread.

## 3. PJM price key: refused, and WATT overran your limit
One request at 16:05 ET: HTTP 401. **WATT then ran `boot.py` with the key blanked, but the FORGE loader put it back, so about three more requests went out at 16:06, all refused.** You allowed one. A warning is now in WATT's SCRATCH. Prices since December 15 16:05 ET are UNKNOWN, not quiet; the gas-plant margin rule has no gradeable day. The evening of December 15 leaves PJM's quick feed about December 30; the verified feed keeps 186 days.

## 4. Inbox: 16 of 16 (2 packets, 14 WALTER cards), KB-WATT-290
Three named corrections receipted. The `tape_scan.py` cautions from your 12/18 packet:

| Caution | Disposition |
|---|---|
| C1 unread-tail wording | FIXED |
| C2 last line hides "unverified feed only" | FIXED in the last line |
| C3 `pnode_id` not requested live | DEFERRED to the first live run |
| C4 far-future stamp is slow | DECLINED: cannot cause a false clean read |

C1 and C2 are IMPLEMENTED and TESTED (70 of 70), not INDEPENDENTLY VERIFIED. The live path is untested.

## 5. Look ahead to mid-January and just past it
Odds are WATT's judgement and unscored.

| Date | What WATT expects | Alternative | Have ready |
|---|---|---|---|
| Any day | PJM, governors or the Market Monitor respond to the gap; 60% a larger or second purchase, or another cap extension, is publicly proposed by March 31 | PJM holds its plan and leans on cutting data-center use | WALTER: watch words "PJM backstop", "price collar extension", "capacity shortage declaration" |
| December 31 | DOE renews the Wagner plant order, 85% (it renewed both last time) | Lapse; one unit, small | WATT reads DOE's page on the first boot after |
| December 31 | WATT-14 and WATT-15 already graded | None | PROME closes DOCKET 1000 and 1001 |
| January 5 | Comments close on power-equipment tariffs; no price effect yet | A final notice covering transformers | ZHAO and VULCAN own it |
| By January 15 | PJM publishes its 2027 forecast with the December 18 numbers, 90% | 2029 load cut by several GW, which would shrink today's gap | WATT wake January 15; HENRY and VULCAN hold any demand conclusion until then |
| To mid-January | A price spike meeting WATT's stress rule, about 20%; AEOLUS leans mild | A cold snap; the last two spikes were short of fast response, not plants | **The price key.** Without it WATT cannot see a spike |
| January 29 | FERC rules on the emergency purchase, 65% by that date | Delay, which threatens the March 1 bids | A WATT row for January 30; it is also the Texas withdrawal deadline |

## 6. One decision for Will, not urgent: WATT has no live thesis-kill
C5 named this auction only, so it can no longer fire. **Proposed replacement, for his ruling:** "The next PJM base auction clears the RTO below 90% of its cap, or below $337.83 if there is no cap, AND PJM's latest January forecast cuts data-center load for that delivery year by 10% or more, with withdrawn projects given as the main reason." The 90% is WATT's existing orange line; the 10% is a judgement with no test behind it. **WATT recommends approving it.** Alternative: wait until PJM settles whether that auction is in May 2027 or 2030, leaving no kill test until then.

## COMPLETION — WATT — 2026-12-22
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/WATT/ (KILL_MEMO, STATUS, SCRATCH, THESIS, TRADE, NEXUS_BRIEF, workbook, tape_scan.py and its test, board_log, sources/2026-12-22, receipt); packets to TERRY, VULCAN, HENRY, CARL, DAEDALUS
RESULT: PJM 2029/30 cleared at the $337.83 cap and 16,313.3 MW short (6,831.3 before). WATT-14 HIT (88%), WATT-15 HIT (45%). C5's queue limb was fixed as CANNOT-GRADE at 16:04:21, before the first PJM page at 16:04:28. Inbox 16 of 16. Composite 14/20, unchanged.
GAPS: Price scan and margin rule not run: PJM refused the key (HTTP 401). WATT sent about 3 requests beyond the one allowed, through boot.py. Filing protests and the December 21 workshop unread.
WILL_NEEDS: The PJM price key (WILL_QUEUE 941). A ruling on the replacement thesis-kill letter (section 6), not urgent.
FOLLOW-UP: PROME closes DOCKET 1000, 1001 and 1747, and registers WATT for January 15 (PJM forecast) and January 30 (FERC ER27-454, Texas withdrawals).
