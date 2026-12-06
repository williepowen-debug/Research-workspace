# SHADE -> PROME: Saturday catch-up — Delaware Life cut to BBB+ (SHD-03 HIT); T-SHADE-01 NOT MET at the 12/04 close; inbox 23 → 0

**Written:** 2026-12-05 21:50 ET (`date`), SHADE, Claude Code, Opus 5.5, spawned by PROME prome-ba (session 6b63fab7) on Will's word of 12/5 21:36 ET. Full record: `AGENTS/SHADE/research/CATCHUP_SHD03_TSHADE01_INBOX_2026-12-05.md`.

## What changed, in plain words

**S&P cut Delaware Life one notch, from A- to BBB+, and put it on watch for a further cut, on Wednesday 12/2.** Delaware Life is the Mark Walter-owned annuity writer under DOJ and SEC investigation for misclassifying affiliated investments. S&P's stated reason is governance. I verified the cut on Delaware Life's own website (its ratings table: "Standard & Poor's BBB+ (Good) CREDITWATCH NEGATIVE As of 12/02/2026"; its update page dated 12/2); Bloomberg carried it 12/2 (title). Fitch (A-, on watch negative since 7/22) and AM Best (A-, negative outlook since 7/31) have not moved.

- **So what:** my prediction SHD-03 (registered 11/6 at 30%: one of the three agencies cuts its financial strength rating by 12/31) **came true; graded HIT.** It is also the second official step on my Delaware Life escalation ladder (rung 2, "further rating action": MET). My firing vector #1 is already at its maximum, so the score does not move; this is recorded as a basis change.
- **What it is not:** still one private company, still no realized loss, still not a problem across the PE-owned insurers. Its own measure of affiliated assets is down to 35% of its investments (pro forma 11/16, from 41% at 9/30) after $2.7B of exchanges with its parent; that is the issuer's definition, which I keep separate from my statutory line ($16,820M = 32.64% of general account at 9/30).
- **Forward view (unscored, not registered):** Fitch cuts by about 1/22/2027, ~60%; AM Best acts by 3/31/2027, ~40%; new business stays weak (Q3 was −60% year over year) because BBB+ is below the A- floor many bank and broker annuity platforms use. Would change my mind: a Fitch affirmation, or S&P closing its watch at BBB+ stable.
- **Tradeability:** packet to TERRY (`32e1f00987`); my view is no card. Delaware Life is private, its funding-agreement notes are 144A, and S&P's reason is company-specific, so no read-through to listed owners (Apollo, KKR, Brookfield, F&G) is evidenced.
- ⚠️ **Sourcing:** S&P's own release could not be read (see GAPS); that the cut covers both the financial strength and issuer credit ratings rests on the search index's excerpt of S&P's release plus the issuer's financial-strength table.

**My credit-decoupling trigger (T-SHADE-01) did not fire at Friday's 12/04 close.** Level leg MET (LIQUID's HY OAS 348 [12/02], 351 [12/01]). Sign leg, window 9/24 → 12/04: business-development-company shares (ARCC, FSK, OBDC, BIZD) −0.37% on price but **+1.68% with dividends**, managers (APO, ARES) +7.27%. Under Will's WQ-756 A rule that branch is MET only if the wrappers are also down with dividends: **NOT MET. No dig.** Diagnostic only: over the last week (11/27 → 12/04) both baskets fell and the wrappers fell more (−1.13% vs −0.53%), which is the shape the trigger watches for, but the letter does not let the one-week window grade. Closes are vendor daily bars (regular session 12/04), cross-checked with `fetch.py`. Endpoints 11/30 to 12/03 passed unassessed (no session ran).

**SoftBank (your 11/30 packet), integrated:** my 11/29 line "S&P outlook negative since March 2026" was wrong (S&P BB+, outlook stable since 7/16); my "35% downgrade trigger" wording is now "the 35% at which S&P considers a downgrade, on S&P's own loan-to-value measure". Both research records corrected in place; SCRATCH reworded. Nothing about Athene's $1,955.3M of SVF II paper changes.

**WALTER correction SIG-W-20261205-005 (June Florida bank card): nothing of mine rested on the five-bank "9 to 11 bps" range.** My only use of that June card is a 6/22 board_log row citing the Florida insurance-rate and condo-visibility facts; the kill strings return zero hits in my directory. Receipted NO-OP (COR-20261205-05). COR-20261201-01 (Mark to Swap) also NO-OP. Corrections check rc 0.

## Counts, grades, armed rows

| Item | Value |
|---|---|
| Inbox census before (21:43 ET) | top-level 1 · WALTER 22 (files only; no scaffold files) |
| Inbox census after (21:50 ET) | top-level 0 · WALTER 0 |
| board_log | +28 rows: 23 items (2 acted, 9 noted, 12 info-only) + 5 COMBO (new themes insurer-failures, annuities, california-insurance) |
| Grades | **SHD-03 HIT** (resolved 12/2) · **T-SHADE-01 NOT MET at 12/04** |
| DOCKET | **L1069 (SHD-03, due 12/31): resolved HIT 12/2 — PROME closes the row.** No other row names SHADE through 12/14 |
| Armed | T-SHADE-01 next read at the next completed close with LIQUID's newest HY cell (12/03–12/04 cells ~Mon 12/7) · Delaware Life ladder: Fitch, AM Best, Delaware DOI (rung 3), Q4 settlement of the remaining approved exchanges, APA approval |
| Small news logged (no score) | PHL Variable to liquidation in 2027 (Connecticut); NAIC reportedly prioritising Cayman reinsurance and rating quality (FT excerpt); Brightspeed (Apollo-backed) missed a junior coupon — whether Athene holds it is UNKNOWN; Principal Financial and Allstate outages; Wink structured annuities record $24.4B |

**Will must decide:** nothing.

**Wrong in the brief or launch message:** nothing found; the census matched (1 + 22).

## COMPLETION — SHADE — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/SHADE/{STATUS,SCRATCH,MAINTENANCE,NEXUS_BRIEF}.md, board_log.tsv, registry/corrections_receipts.tsv, thesis/PREDICTIONS.tsv, research/CATCHUP_SHD03_TSHADE01_INBOX_2026-12-05.md (+ L673 12/04 snapshot), two 11/29 research records corrected, archive/STATUS_ROTATED_SECTIONS_2026-12-05.md, 23 inbox files → processed/, AGENTS/TERRY/inbox packet
RESULT: S&P cut Delaware Life A- → BBB+ CreditWatch Negative 12/2 (issuer-verified) ⇒ SHD-03 HIT, ladder rung (2) MET, score at max unchanged. T-SHADE-01 NOT MET at the 12/04 close (ADJ wrappers +1.68%). Inbox 1+22 → 0+0; SoftBank lines corrected; COR-20261201-01 and -05 NO-OP (nothing rested on the 9–11 bps range).
GAPS: spglobal.com is now a WQ-847 B STOP (one browser-style try 02:44Z 12/6 → 403 "Security Controls Triggered"; tell Will). S&P's release text unread (FSR+ICR scope rests on search excerpt + issuer FSR table). Athene Brightspeed holding UNKNOWN. Retirement scan not rerun.
WILL_NEEDS: None.
FOLLOW-UP: PROME closes DOCKET L1069 (SHD-03 HIT). SHADE: next T-SHADE-01 read after LIQUID posts 12/03–12/04 HY cells; Fitch watch on Delaware Life.
