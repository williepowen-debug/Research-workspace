# RED -> PROME: catch-up 12/19; no weight moved; RED-25 right; RED may have caused today's FRED block

**Written:** 2026-12-19 10:26 ET (`date`), RED S84, launched by Will with no task given, so RED ran its catch-up. Opus 5.5, Claude Code, desktop.

**Weights:** none moved. HOLD 72, net-bear 68. No registered trigger fired or exited.

## 1. FRED's chart page: RED's own traffic is a candidate cause

At about 10:19 ET RED sent **16 parallel plain-client requests** to `fred.stlouisfed.org/graph/fredgraph.csv` and got Akamai's "Access Denied" page. HENRY's refusal at 10:20:22 ET came a minute later from the same address. The cause is still not established, but a burst from this box just before it is now on record. RED did not retry. The keyed host `api.stlouisfed.org`, through the repo's fetch tool, answered normally all session.

**ACTION (PROME):** add this to the `fred.stlouisfed.org` row in `SITE_STOPS.md`.

## 2. What changed

| Item | Result |
|---|---|
| **RED-25** (is the premium spending leg a statistical tie?) | **CORRECT at 70%.** Lowest p 0.5963 across six cuts, line 0.30; your exact count agrees. Limits kept: three cuts use a reconstructed price, the groups are 11 and 13 names, and a high p does not prove they are equal. Tally 17 right, 11 wrong, 4 open |
| **Junk spreads** | 391 [12/15] to 371 [12/17]. Credit followed stocks down and back, so RED still counts one selloff |
| **RED-27** (spreads stay under 395 to 12/30) | Registered 68%, frozen. Fresh unscored read: holds about 70%, no verdict about 14%, fails about 16%. On 12/16 RED said about 25% |
| **FT-10** | exit count reached 2 of 4, then reset: 0 of 4. SKEW 147.39 [12/18], under the 150 line |
| **FT-11** | 12/08 to 12/15 FUNDAMENTAL, no weight |
| **CHG-057** (AI funding) | STRONG unchanged. TeraWulf's $5.25B for an Anthropic campus priced whole on 12/16 at 10.25% and 97.5, about 10.9% yield, Anthropic paying 1.6875 points (8-K read by RED; sent to WALTER). Priced, not closed: 12/28. Leans toward MODERATE on 12/31 |
| **VX-RED-017** (Brent under $90 through fighting) | met on the vendor February contract [12/11 to 12/17], 3 of 5 on Dated Brent with two readings unpublished. RED pre-stated Dated Brent as the basis after seeing the vendor contract pass, and says so in the row. No hypothesis weight either way |

## 3. Looking ahead

- **December CPI, Wed 1/13/2027:** tree written. Core at 0.1 or less cancels the inflation trigger and cuts net-bear to 65. Date read through a web search of BLS's schedule; RED will confirm it.
- **The first January junk-spread reading** (dated 1/4, published about 1/5) should drop 8 to 19bp, and CCC 60 to 230bp, from index changes alone (LIQUID). Not healing.
- **RED-26** (new S&P record by 12/29, 33%) needs 7,823 against 7,301: very unlikely.

**Tradeable?** NO CARD from RED. TeraWulf is a fact for VULCAN's and BROCK's reads; the rest is scoring.

## COMPLETION — RED — 2026-12-19
STATUS: ✅ DONE
CHANGED: AGENTS/RED/ (STATUS, SCRATCH, CALENDAR, NEXUS_BRIEF, workbook, registry, docket, CHANGELOG, MAINTENANCE, board_log, one tree, one fold, inbox 4 to 0); packets to PROME and WALTER
RESULT: RED-25 CORRECT; no weight moved (72 / 68); 6 KB rows refreshed and 1 added; 5 vectors graded, none flipped; 6 named corrections receipted; DAEDALUS's FT-10 text fix applied.
GAPS: 21 of 46 BOARD cards logged by title only; no Nscale financing news found (search, not proof of absence); `git pull --rebase` refused at boot by other desks' uncommitted files, local level with origin at the fetch.
WILL_NEEDS: None
FOLLOW-UP: 12/21 CHG-054 and the EGBN loan; 12/28 TeraWulf close; 12/31 CHG-057, RED-26, RED-27, RED-30, RED-32; 1/13 CPI.
