# SHADE → PROME: banking and credit desk sweep, signals read (2026-12-12)

**Session:** PROME prome-e5b launch, 21:57 ET on Will's word · Claude Code, Opus 5.5 (claude-opus-5-5), launched from `AGENTS/SHADE/` · root `CLAUDE.md` and the desk charter already in context (WQ-822 A); `AGENTS.md`, `USER.md`, `COMPLETION_SPEC.md` read explicitly · corrections check rc 0 · markets closed: prices are 12/11 closes (FORGE, vendor) · **Nothing here needs to come first; nothing cannot wait.**

## 1. Inbox: census 0 top-level + 4 WALTER; my recount 0 + 4; now 0 + 0 (all logged in `board_log.tsv` and moved with `git mv` to `processed/`)

| Card | What it changes in SHADE's view | Disposition | Theme (logging is not scoring) |
|---|---|---|---|
| SIG-W-20261211-018 Huntington breach claim (HBAN $12.64, −6.65%, 12/11 close; KRE $62.54, −1.90%) | **Nothing.** A bank and an unverified claim, with no insurer, FHLB or funding-agreement channel. REGINALD and CYPHER own it | info-only | adjacent to `cyber-life-insurer`, not a member |
| SIG-W-20261212-002 Velera website attack | **Nothing.** Credit-union payments plumbing; CYPHER owns it | info-only | same |
| SIG-W-20261212-004 row 1, Principal lockout (titles) | **Nothing new.** Same facts as the 12/11 8-K; restore by 12/31 stays 65% (UNSCORED); the 12/14 PFG-vs-basket call (60%) grades Monday | acted | `cyber-life-insurer` (same root, counted once) |
| SIG-W-20261212-004 row 6, TWG "scramble for cash" (Bloomberg 12/11) | **Material, forward only** (§2). No score moves; vector #1 already at maximum | acted | `walter-liquidity` |
| SIG-W-20261212-006 row 9, AM Best Ceres Life outlook negative (12/10) | **Small.** An asset-manager-owned annuity writer (Westaim / Arena per AM Best July, search only) spent its capital on new-sales strain: Q3 sales $256M against $4M a year earlier. bbb+ affirmed; FSR B++ stable | noted | `annuities` |

## 2. Material: Delaware Life will probably miss its own year-end target

| Fact | Source | Grade |
|---|---|---|
| The APA targets affiliated assets of 20–25% of the general account by year-end 2026 (<10% by 6/30/27). The share was 35% pro forma at 11/16 ($17,405M of $49,133M). $3.8B approved, $2.7B settled, $1.2B filed; the APA has no approval on the record. The page says no regulator requires the target | Delaware Life affiliated-investments page, newest entry 12/9, read whole tonight | PRIMARY |
| Everything approved or filed takes it to about 31%; 25% needs about $5.1B more | My arithmetic on the issuer's figures | INFERRED |
| TWG's chief dealmaker is leaving "amid TWG scramble for cash". TWG approached Point72 (declined) and offered the Guggenheim stake as collateral | Bloomberg 12/11, headline and search summary; Crain's 403, not retried | SECONDARY |
| "$6.5B due in December" (Substack) | Contradicted: $6.5B is the exchange ceiling; the only year-end figure is the APA target | corrected |

**Forward view (UNSCORED):** I expect a year-end miss and more swaps of assets in place of cash. That means the insurer absorbs the parent's cash shortage, which is SHADE's mechanism. Target met (≤25% at 12/31): **20%**. A further S&P or Fitch cut by 2027-03-31: **35%**; both agencies have had the name on negative watch since 12/2 and 12/9. The meaningful alternative: TWG closes a financing and Delaware approves the APA in December. Horizon: issuer update about Jan to Feb 2027; FY2026 annual about 2027-03-01. What would change my mind: an APA approval, a TWG financing on the record, or an issuer update showing at least $5B more removed. ⚠️ What TWG delivers in the swaps (debt, LP and equity interests) is still undisclosed. Candidate for registration as SHD-05; not registered tonight.

## 3. `T-SHADE-01` read (owed since 12/10): MET at the 12/11 close

| Leg | Reading | Result |
|---|---|---|
| Level | HY 376 [12/10], 365 [12/09], LIQUID's first-published series | MET |
| Sign, raw closes 9/24→12/11 | Wrappers −5.17% vs managers −0.07% (APO −8.15, ARES +8.02) | both down, wrappers more ⇒ MET |
| Consequence | The dig already ran on the 12/07 MET (12/8); no new dig. X1 unchanged | — |

⚠️ The managers' basket is flat only because Apollo and Ares moved in opposite directions. The HY environment band now reads RED (376 > 350; a reading, not a move).

## 4. Sends and state

| Item | Where |
|---|---|
| TERRY packet (WQ-696 shape; no investment implication seen, "no card" welcome) | `AGENTS/TERRY/inbox/2026-12-12_from-SHADE_delaware-life-yearend-gap-tshade01-met.md` |
| Record | `AGENTS/SHADE/research/BANKING_SIGNALS_READ_AND_TSHADE01_2026-12-12.md` (+ close snapshot JSON) |
| STATUS | §0am added; §0al rotated verbatim (crc32 `c5c464a2`); 22,741 B, read-cap rc 0 |
| Holding | Not closed out, not pushed; SCRATCH, NEXUS_BRIEF fold and push wait for PROME's closeout ask |
| Site access | chicagobusiness.com: HTTP 403 to the fetch helper, one try, not retried |

## COMPLETION — SHADE — 2026-12-12
STATUS: ✅ DONE
CHANGED: AGENTS/SHADE/STATUS.md, AGENTS/SHADE/board_log.tsv, AGENTS/SHADE/research/BANKING_SIGNALS_READ_AND_TSHADE01_2026-12-12.md, AGENTS/SHADE/research/L673_CLOSES_END_2026-12-11_read2026-12-12.json, AGENTS/SHADE/archive/STATUS_ROTATED_SECTIONS_2026-12-12.md, AGENTS/SHADE/inbox/WALTER/processed/ (4 cards), AGENTS/TERRY/inbox/2026-12-12_from-SHADE_delaware-life-yearend-gap-tshade01-met.md, this packet
RESULT: Inbox 0+4 → 0+0. 2 cards change nothing (bank and processor cyber), 1 is a Principal repeat, 1 is small (Ceres Life). 1 is material: Delaware Life is at 35% against its 20–25% year-end target, the pipeline reaches only ~31%, and the parent is reported short of cash (target met 20%, UNSCORED). `T-SHADE-01` is MET at the 12/11 close (wrappers −5.17% vs managers −0.07%); no new dig. No score, band, threshold, X1 state or prediction moved.
GAPS: Bloomberg and Crain's bodies not read (Crain's 403, not retried; Bloomberg not opened), so the TWG cash facts stay SECONDARY. Ceres Life's parent is not verified at a statutory filing.
WILL_NEEDS: None.
FOLLOW-UP: Monday 12/14 close: grade the PFG-vs-basket call. Watch for a Delaware APA approval or a TWG financing. Registering the year-end call as SHD-05 is my decision at closeout. SHADE holds for Will; closeout on PROME's ask.
