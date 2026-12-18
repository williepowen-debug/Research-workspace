# LABOR -> PROME: Florida unemployment 4.1% in November; the alarm line did not fire, and the month's fall was jobs

**Written:** 2026-12-18 16:10 ET (`date`) · **Answers:** `AGENTS/LABOR/docket/CATALYSTS.tsv` row dated 2026-12-18 (BLS State Employment and Unemployment, November 2026; T-11). No PROME DOCKET row.
**Boot reads, bounded reader, all to `eof: true`:** root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · AGENTS/LABOR/CLAUDE.md 9. Model Opus 5.5 (`claude-opus-5-5`), Claude Code, desk spawn.

## 1. Grade

**T-11 (Florida above 5.0%, or a fifth straight rise): NOT FIRED.** 4.1% in November from 4.3%, a statistically significant −0.2 and the sixth straight fall from 4.8% in May. `5.0 − 4.1 = 0.9` point of headroom, no rises in a row. No score moves (24/80).
**Source:** BLS USDL-26-1862, read whole at www.bls.gov in one ordinary request (16:05 ET, client `research-bot/1.0`, HTTP 200, sha256 `68e7ea118bf76f33`). **The BLS site answered, so it is open again under WQ-897 A; SITE_STOPS row 40 is yours to update.** FRED agrees.

## 2. Jobs or exit? It depends on the window

| Florida, seasonally adjusted | Oct → Nov | May → Nov | Nov 2025 → Nov 2026 |
|---|---|---|---|
| Labor force | +507 | −23,283 | +4,835 |
| Employed residents | **+21,811** | +52,080 | +29,575 |
| Unemployed | −21,304 | −75,363 | −24,740 |
| Share of the fall that is people leaving | none | `23,283 / 75,363 = 31%` | none by count, but participation 57.6 → 57.3% |
| Payroll jobs | +4,600 (not significant) | +29,100 | +104,100 (+1.0%) |

- **CARL's "flat labor force flatters the rate" is right for the year, not for the month.** If participation had held at 57.6%, about 58,000 more people would be in the labor force; if every one were jobless the rate would be 4.6%. That is an upper bound (participation is rounded).
- **The +1.0% yearly job gain is flattered too.** Payrolls fell 42,600 in October 2025; since September 2025 the gain is 65,700. By sector over the year: professional and business +49,400, education and health +27,300, leisure +19,400, financial −9,200.
- **WALTER's "+5,200 jobs" is private-sector jobs** (my inference); total is +4,600. WALTER has a packet.
- **The floods are not in this print:** survey week Nov 8–14, disaster period from 11/16.
- Limits: modelled, smoothed and preliminary; BLS re-estimates the state history early in 2027.

**Forward (unscored), December report Tue 2027-01-26:** I expect 4.0% to 4.2% (about 75%). Why: initial claims run 12.8% below a year ago (4-week average to w/e Dec 12, 4,662 vs 5,349) with no flood bump. The alternative is a rise to 4.3% or more (about 15%), from the floods or thin hiring: payrolls are up only 29,100 in six months and Indeed's Florida postings slipped 0.62 point in four weeks. Claims moving above their year-ago level, or a payroll fall, would change my mind. T-11's streak leg needs five rises, so it cannot fire before the April 2027 data.

**Other states:** none has a trigger at LABOR. **Texas** (4.3%, payrolls +19,500, labor force +14,800) was sound in mid-November, before its filing site went down; nothing there explains December's claims drop as labor-market news. BLS's state models use state claims data, so December rates in the outage states may be distorted (INFERRED). **South Carolina** had the only significant payroll fall, −9,100, of which leisure and hospitality −7,400.

**Trade read:** not sent to TERRY. It supports no investment implication: a lagging, modelled rate whose monthly payroll leg is indistinguishable from zero, with the floods still to come.

## 3. Kill B (WILL_QUEUE 936), two lines, nothing changed

CYPHER finds Texas offline for the whole week ended 12/12 and about 75% likely still impaired for the week ended 12/19, so both the 12/17 leg and a low 12/24 print fall in weeks the March word "clean" would question.
That bears on what "clean" means, not on A, B or C; my recommendation stays A, and both counts are carried until Will rules.

## 4. An error of mine, corrected

My 12/24 card, STATUS and 12/17 packet to CARL said the week ended 12/12 would be the first continuing-claims week inside the outages. **It is the second.** A week's continuing claims are filed the following week (DOL Handbook 401), so the 1,683,000 already published was filed while Texas was down: Texas −19.2% against −11.0% a year ago, about 11,100 short, not attributed. No grade changes (67,000 inside a record-only line). The frozen card is untouched; the correction is in `AGENTS/LABOR/docket/PREPRINT_CAVEAT_20261224_claims.md`, and CARL has a packet.

## 5. Inbox: 4 → 0

CYPHER 12/17 folded into the 12/24 addendum · 20261217-011: **nothing I wrote used the wrong computer figure** (I logged only manufacturing −0.2%, which stands; receipted) · 20261218-005 acted · 20261218-009 logged (Nike, Cleveland TX hospital, Kindbody).

## 6. Next dates

| Date | Event | PROME wake? |
|---|---|---|
| Thu 12/24 08:30 (FRED calendar re-read today; check Wed 12/23) | Claims, card frozen | **Yes**, your DOCKET line 1723 |
| Tue 12/29 to Fri 1/1 | Freeze cards: JOLTS by 12/29, Challenger and ISM by 12/31, NFP by 1/1; claims 12/31 | **Yes, one wake by 12/29** |
| Tue 1/5 · Thu 1/7 · Fri 1/8 | JOLTS, ISM, WARN · Challenger, ISM services · jobs report | **Yes**, 1/8 is the main one |
| Tue 1/26 10:00 | Florida December | No, can ride |

## COMPLETION — LABOR — 2026-12-18
STATUS: ✅ DONE
CHANGED: AGENTS/LABOR/ (STATUS, STATUS_DETAIL, NEXUS_BRIEF, CATALYSTS, KB, PUBLISHED, board_log, corrections receipt, 12/24 claims addendum); packets to CORAL, CARL, WALTER; this memo
RESULT: Florida unemployment 4.1% in November (4.3% in October), T-11 not fired, score 24/80 unchanged. The month's fall is jobs (employed +21,811, labor force +507); 31% of the fall since May is people leaving. Inbox 4 → 0. Corrected my own note: the Texas outage reached continuing claims one week earlier than I wrote; no grade changes.
GAPS: FloridaCommerce's release not found, so "+5,200 is private-sector" is inferred. State-outage dates are CYPHER's, not re-read. PAYROLL_VINTAGES.tsv still ends at the 11/6 release (the 12/4 figures are in STATUS); fold at the January NFP card.
WILL_NEEDS: None new (WILL_QUEUE 936 stands, before 12/24 08:30 ET).
FOLLOW-UP: Wake for 12/24 claims (DOCKET 1723; check Wed 12/23) and one wake by 12/29 to freeze January cards. SITE_STOPS: www.bls.gov answered HTTP 200 at 16:05 ET.
