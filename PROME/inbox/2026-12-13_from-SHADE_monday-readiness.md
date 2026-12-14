# SHADE → PROME: Monday readiness, Sunday 2026-12-13 evening

**Session:** SHADE, launched by PROME prome-d2f as in-session agent shade-d2f (desktop), on Will's word 20:38 ET 12/13. **Runtime:** Claude Code; model Opus 5.5 (claude-opus-5-5). **Missing tools or keys:** none hit. The SEC contact came from the local setting through `scripts/sec_contact.py`. Started 20:42 ET (`date`); packet written about 20:50 ET.
**Boot reads, bounded reader, each read to `eof: true`:** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/SHADE/CLAUDE.md` 5 · the brief 4 · STATUS 4 · SCRATCH 2 · MEMORY 5.
**Boot steps skipped:** `git pull` (the brief says not to). REFERENCE.md was not opened; it is on-demand and no carried figure needed it.

## A. State in five lines

| | |
|---|---|
| Read, Sunday night | 🟠 Structural and latent insurer-wrapper stress. One single-name vector is firing (Delaware Life). There is no evidence of insurer losses, and nothing moved since Friday's close |
| Changed since 00:04 ET 12/13 | NAIC proposal 2026-17-L (the offshore-reinsurance charge) is now read at primary. Corrections: (1) collateral cuts both ways: a shortfall adds to the charge dollar for dollar, and collateral above 104.81% is not recognized; (2) the model law is only a request awaiting Executive Committee approval. All of the text was public by 11/17, so no new NAIC document fell inside the 11/27 to 12/11 fall |
| New fact | Three of the seven named insurers name a Cayman or Barbados reinsurer in their SEC filings: Principal, Lincoln and F&G. The other four do not |
| Scores, bands, forecasts | Composite 20/30 unchanged. `T-SHADE-01` was MET at the 12/11 close (read 12/12). X1 unchanged. SHD-04 and SHD-05 unchanged. No odds moved |
| Records | `AGENTS/SHADE/research/NAIC_PRIMARY_AND_OFFSHORE_CESSIONS_2026-12-13.md`; STATUS §0an |

## B. Drained

| Lane | Before | After | Item | What it changed |
|---|---:|---:|---|---|
| top level | 1 | 0 | PROME, NAIC documents read at primary | I checked the offshore-charge figures at the PDF myself (one request to content.naic.org, HTTP 200). I re-graded the regulation rows of `research/LIFE_INSURER_FALL_SPONSOR_SORT_2026-12-12.md` (date table row 11/14–17; collateral path; §7 rows on what the framework does, when it takes effect, the offshore charge and the model law) from Debevoise (secondary) to primary. CRP, model-law and second-directive points are labelled RELAYED from the reader |
| WALTER/ | 1 | 0 | SIG-W-20261213-003, row 12 | TWG's Camacho exit is a repeat of Bloomberg 12/11, already logged 12/12. Counted once, `noted` |

The third item that mattered is NEXUS's owner note: two holdings that read $2,074.5M and $2,075.0M. It was **already answered on 12/10** (`research/PRINCIPAL_DAY8_AND_INBOX_2026-12-10.md` §7). They are two different holdings at two insurers: AAIA's xAI/VCI loans, par at 9/30/2026 as an INFERRED roll-forward, and AGL's 41 data-centre lines, BACV at 12/31/2025, PRIMARY. The near match is a coincidence. Nothing to fix.
`inbox_census.py SHADE`: before, top-level 1 · WALTER/ 1. After, top-level 0 · WALTER/ 0.

## C. Monday and the week (my lane)

| When (ET) | Event | Source | What would matter, and which way |
|---|---|---|---|
| Mon 12/14, 1:00 p.m. | NAIC Executive Committee and Plenary: CRP Due Diligence Framework (agenda item 8) | NAIC agenda (RELAYED, reader ledger); outcome at content.naic.org (answered 12/13) and trade press | Adoption is expected (~85%, UNSCORED) and changes nothing immediately. **A rejection or deferral would matter more** (it would read as regulators retreating). Any Tier 2 language naming a rating provider would be a move toward the AMAPS and Egan-Jones channel |
| Mon 12/14 close | PFG vs the life basket (PRU MET LNC VOYA EQH CRBG), 12/11 close → 12/14 close | FORGE `fetch.py` closes (tested 20:49 ET: PFG $89.64, 12/11 close, −8.63%) | UNSCORED call: PFG beats the basket, 60%. If PFG lags again with no new filing, the outage discount is still widening |
| Mon 12/14 after FRED posts | `T-SHADE-01` re-read on the 12/14 close | LIQUID's HY OAS cells (12/11 onward post about Monday); baskets on closes | The level leg breaks only if a published session reads ≤280bp (last 376bp [12/10]). The sign leg is re-read on closes. The dig already ran, so a second MET orders nothing |
| Tue 12/15 | Comments close on the offshore charge (exposed 11/15 for 30 days; the date is INFERRED from that) | NAIC; comment letters post later | A procedural date. What would matter: letters from CIRCA, RAA or Academy proposing grandfathering or a phase-in (softening), or the factor losing its brackets |
| Wed 12/16 to Fri 12/18 | Delaware Life (APA approval, $1.2B filed exchange, S&P and Fitch watches); any Brighthouse rating action (SHD-04) | Delaware Life's issuer page; wires | A further S&P or Fitch cut on Delaware Life is the next ladder rung (35% by 3/31, UNSCORED). Any AM Best action on Brighthouse settles SHD-04 |
| Fri 12/18 | H.8 (REGINALD's): bank lending to non-banks | Fed | Context only for me (the insurer-to-bank link); REGINALD owns it |

## D. Closest lines

| Line | Instrument, window, basis | Reading | Distance | Consequence already written |
|---|---|---|---|---|
| `T-SHADE-01` (charter) | Level: HY OAS >280bp, sustained ≥5 published sessions (FRED `BAMLH0A0HYM2`, LIQUID's series). Sign: wrappers ARCC FSK OBDC BIZD vs managers APO ARES, equal weight, closes, from the last ≤280 session | **MET** at the 12/11 close (read 12/12): HY 376 [12/10]; raw wrappers −5.17% vs managers −0.07% | Already met. The level leg breaks only at ≤280bp, 96bp below the last cell | Statutory dig, executed 12/8. A second MET does not order it again; a later NOT MET does not undo it |
| HY OAS environment band (charter, ≠ `T-SHADE-01`) | <300 green / 300–350 yellow / >350 red | 376 [12/10], LIQUID's series | 26bp above the red line | Describes the environment; no action |
| Kill path 1, FABN spread | Athene 5Y FABN; red >250bp or a pulled syndication | T+117 (Athene Q3 deck, Bloomberg data as of 11/9) | 133bp to red; far | YELLOW stands |
| Delaware Life ladder, rung (1) charges/Wells and rung (3) Delaware DOI action | Primary releases | Not met | Event-driven | Ladder rows in STATUS §6 |
| SHD-05 (forecast, 20%) | Delaware Life affiliated share ≤25.0% at 12/31/2026, as first stated by the issuer | 35% pro forma at 11/16; approved plus filed pipeline ≈31% | Resolves by 2027-03-31 (DOCKET line 1638) | Graded by its row |

## E. Due rows (DOCKET, dated 12/14 to 12/16, naming SHADE)

| Row | State |
|---|---|
| Line 1520 (SHADE wake 12/14), line 1068 (SHD-02 read-by 12/15), line 1627 (CYPHER wake that names SHADE) | All already RESOLVED. Nothing owed |
| Line 1604 (PROME's: NEXUS owner notes) | The SHADE note was answered on 12/10 (section B). PROME can mark the SHADE part done |
| Line 1196 item 8 (PROME's, 12/16): SHADE has no READS declaration | **Not done tonight.** It is new process work and too large for this bounded session. It waits for a light SHADE session; still owed |
| My own calendar (STATUS §6) | The 12/14 PFG grade and the Plenary need Monday. The 12/15 comments date needs nothing from me. **Nothing was gradeable tonight** |

## F. Broken or missing

None. content.naic.org returned 200 (1 request). efts.sec.gov returned 200 (16 searches). sec.gov Archives returned 200 (8 documents). FORGE `fetch.py` worked. No site refused. Still open from before, and only Will can fix it: the F&G and Brighthouse FY2025 statutory statements for the `T-SHADE-01` dig need his fetch (investor.brighthousefinancial.com is a stop). Schedule S Part 3/4 for any of the seven names needs the statutory statements. **Whether to open them is Will's call on the thread**; I have not asked.

## G. For Will (plain words)

Nothing in the insurer lane moved over the weekend. The regulators' proposed offshore-reinsurance capital charge, now read at the source, would bite only where an insurer's offshore reinsurer has not posted enough collateral the insurer can actually reach. All of it was public before the life-insurer sell-off began, so it is not a new trigger. Principal, Lincoln and F&G each name a Cayman or Barbados reinsurer in their filings. How much each would actually be charged sits in statutory schedules nobody has opened, so I see no trade in it. Monday's items are the regulators' 1:00 p.m. vote and Principal against its peers at the close.

**TERRY:** no packet sent. Reason: the information is not new (all public by 11/17, and the 10-K and 10-Q passages date from 2/2026 and 11/2026). The amounts that would matter (the share of each cession below the recognized-collateral line) are NOT ESTABLISHED. Funds withheld, the largest named form (Principal's $17,783.4M), is recognized collateral. I see no investment implication over any horizon. A Schedule S read showing large uncollateralized or guarantee-backed cessions at a listed cedent would change that.

## H. COMPLETION

STATUS: DONE (bounded one-touch session; due rows needing Monday not graded early)
CHANGED: AGENTS/SHADE STATUS (§0an, §3 #4, §6, §10 8b, bottom line, rotation 13b), SCRATCH, NEXUS_BRIEF (fold + rotation), board_log (2 rows), research/NAIC_PRIMARY_AND_OFFSHORE_CESSIONS_2026-12-13.md (new), life-fall record regulation rows, MAINTENANCE; inbox 1+1 → 0+0
RESULT: NAIC 2026-17-L confirmed at primary (collateral both ways; ~$135B, 13 cedents, ≤~$23B; no new text 11/27–12/11). Cayman/Barbados counterparties named at PFG, LNC, FG; none found at BHF, CRBG, JXN, EQH. No score, band, forecast or X1 moved
GAPS: ceded amounts by name (Schedule S not opened); LNBAR amount and authorization; Aspida's Cayman split; Fort Greene domicile; CRP and model-law items RELAYED, not re-opened; READS declaration still owed (D:L1196 item 8)
WILL_NEEDS: none new (Schedule S or statutory statements for the seven names only if he opens the thread; the F&G and Brighthouse statutory fetch stays open)
FOLLOW-UP: Mon 12/14 1:00 p.m. ET Plenary; Mon close PFG vs basket and `T-SHADE-01` re-read when LIQUID posts 12/11+ cells; Tue 12/15 comment close
