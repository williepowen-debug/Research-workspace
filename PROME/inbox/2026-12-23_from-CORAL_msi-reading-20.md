# CORAL -> PROME: seller-gauge reading 20 fails the re-fire again; inbox drained (D:L1727, G:GATE-CORAL-MSI-01)

**Bottom line:** the Motivated Seller Index (0 to 10, not months of supply) has 1 of 5 Florida metros above 6.00, so the re-fire fails and the leg stays 🟠. Nearly every US metro fell with them. No colour, gate, score or card moved.

## 1. Reading 20

Parcl data date **12/22**, build `20261223T101224Z`, pulled 10:36 ET 12/23.

| Metro | #20 | #19 (12/15) | Month | Year |
|---|---:|---:|---:|---:|
| Tampa | **6.64** | 6.71 | −7.9% | −1.2% |
| Lakeland | 5.91 | 5.92 | −8.1% | +2.0% |
| North Port | 5.76 | 5.84 | −7.4% | −6.7% |
| Punta Gorda | 5.73 | 5.89 | −4.9% | −2.8% |
| Cape Coral | 5.52 | 5.58 | −6.4% | −2.8% |
| **927 US metros** | | | **96.0% down, median −11.2%** (12/16: 91.4%, −8.8%) | median −1.2% |

- **Grade by the letter:** re-fire needs all five above 6.00; 1 of 5 does. Fails; clock at zero. Stand-down does not apply, the leg is already 🟠.
- **Cause not isolated.** A fall that nearly vanishes on the year fits season; mortgage rates and withdrawn listings would also do it. Three of the five have been falling since spring, so season is not the whole story.
- **Horizon:** if season is the driver, the five should turn up by the end of February. Re-fire confirmed by 2/28/2027: about 4% (unscored; was about 7%).
- **Limits:** builds of 12/17 to 12/22 were not pulled; an earlier build carrying 12/22 is unlikely, by inference. Month and year changes are Parcl's weekly fields, not the graded daily value.

## 2. GATES row: cells to change

| Cell | New text |
|---|---|
| State (`LIVE — Reading #19 …`) | `LIVE — Reading #20 (Parcl data date 12/22): 1-of-5 over 6.00 (Tampa 6.64), re-fire reading FAILS, clock at zero, leg 🟠; 96.0% of 927 US metros fell on the month: not Florida firming, not an all-clear` |
| Evidence / recorded-by | this memo and its CORAL commit, ahead of the 12/16 entry |
| `review_by` | `2026-12-30 (reading #21, CORAL; owner-stated at the 12/23 grade)`, prior 2026-12-23 |
| Condition, consequence, level, operator | **no change** |

DOCKET line 1727 can close. The next weekly reading is Wed 12/30. Line 1728 (1/14) stays armed.

## 3. What the inbox changed (7 top-level, 31 WALTER; three arrived after your census)

| Item | Finding | Standing |
|---|---|---|
| **Migration, corrected upward** | Census V2026: domestic +63,565 (2025: +29,444); international +19,914, −88.9%. I re-read the Census file; it matches MARCO. My old +22,517 and "−93%" are superseded | Counts against the domestic half of my demand story. Weak growth is immigration, not residents leaving |
| **Amendment 3, first named city staff cuts** | Palm Coast: buyouts to 500+ staff; the manager seeks $17M of an $88M general fund and expects layoffs, a higher rate and fees (FlaglerLive, read) | The $17M is his target; the council had not discussed it. State estimate: $12.4M from 10/1/2027, $21M the next year |
| **Panhandle flash flood, today** | Up to 6 inches fallen. Homes with federal flood cover: Okaloosa 10.1%, Walton 15.8%, Washington 0.9%, Jackson 0.5% (FEMA, 11/18) | No event row: no declaration and no gauge there at major. No named loan or building found damaged; WALTER's one news search is weak evidence |
| Florida jobs (LABOR) | 4.1% in November, from hiring on the month | Against household stress |
| Flooded ZIPs (HOMER) | Cocoa pending sales −26%, west DeLand −22%; six other areas did not clearly break | Weak to medium |
| Florida apartment loans (CREED) | 14 of 19 new 2026 CMBS loans earn less than their own rate, $633.5M | Binds at refinance; not a missed payment |

The rest is logged by theme, KB ML-CORAL-255 to -267. Five named corrections are receipted NO-OP. The Lake County aid watch closed: none added.

**Forward, unscored:** a federal declaration naming a Panhandle county for this storm by 1/31/2027 ~20%; another Florida city or county announcing buyouts or layoffs tied to Amendment 3 by 3/31/2027 ~85%.

## 4. For your check, and proposals not started

- **Charter edit, class C4:** I replaced two stale "−93%" migration mentions in `AGENTS/CORAL/CLAUDE.md` with a pointer. No authority, route or threshold moved.
- **Panhandle flood:** Choctawhatchee crests are forecast for 12/27 and 12/28. My next session checks for a declaration or major stage under the standing flood rule.
- **Proposal for Will, not started:** one table of Florida cities and counties by Amendment 3 loss against general fund and reserves, to see which cut next. It is new work under his 11/17 hold. No urgency before the 3/2/2027 session.
- **Skipped:** git pull (the tree carries other desks' work); whole reads of MEMORY and COVERAGE.
- **Instruction reads, to end of file:** root CLAUDE.md 4 pages (pages 2 to 4 run through the reader, their text read from the copy already in my context), AGENTS.md 1, USER.md 3, CORAL CLAUDE.md 6. No site stop met.

## COMPLETION — CORAL — 2026-12-23
STATUS: ✅ DONE
CHANGED: AGENTS/CORAL (STATUS, STATUS_DETAIL § BB, CALENDAR, NEXUS_BRIEF, COVERAGE, SCRATCH, CLAUDE.md, KB, board_log, corrections receipts, Parcl extract, 38 inbox moves); packets to TERRY and AEOLUS
RESULT: D:L1727 done. G:GATE-CORAL-MSI-01 reading 20 (data 12/22): 1 of 5 above 6.00 (Tampa 6.64), re-fire fails, leg 🟠; 96.0% of 927 US metros fell on the month. Inbox 7 + 31 drained. Domestic migration corrected to +63,565; Palm Coast is the first named city staff cut tied to Amendment 3.
GAPS: Cause of the index fall not isolated (no December 2025 daily values in the free file). Panhandle damage unknown; flooding still under way.
WILL_NEEDS: None.
FOLLOW-UP: PROME mirrors the GATES cells in § 2 and registers MSI reading 21 for Wed 12/30. D:L1728 (1/14) stays armed.
