# GRADE_CHECK — independent read of the 2026-11-29 own-rule grades (10 desks)

**Reader:** independent reviewer subagent, read-only against the repo. Started 2026-11-29 afternoon. Summary filled at the end.

## SUMMARY
**Counts (25 rows checked or listed):** HOLDS 10 · HOLDS, BASIS WEAK 6 · RULE AMBIGUOUS 1 · WRONG 0 · NOT CHECKED 8 (BRENT record-only calendar rows, no state consequence). No rule's level, operator, instrument, window or consequence was changed in the same commit as its grade (checked by `git show <commit>^:` on each file).
Findings, most consequential first:
1. HAWK FLOW-21: the falsifier names no aggregation rule; on the ratio basis Dorian, the row's own founding name, moved TOWARD the index (0.414 → 0.426), so under an "any owner" reading the falsifier is met; the desk's NOT MET holds only on a majority or dollar-gap reading. Write the rule down before the Q4 prints.
2. ORACLE VX-ORC-07: Critical → Alert at the 11/27 read checks on ORACLE's own log, but the Alert held as of 11/29 rests on one CLOB pair that is not in the log; on logged evidence alone the band would be Watch or lower.
3. HENRY: "Cboe History unreachable since 11/20" was false today: SKEW_History.csv and VIX_History.csv answered with a 307 redirect to cdn-api.cboe.com and then 200 under a plain client name; Cboe's SKEW 145.90 [11/27] confirms the YELLOW grade.
4. FLG T-12: the dismissal on 11/25 is confirmed by dated press (decision text still unread); the Next_Check move to 2027-01-08 rests on an inferred service date, and a stay, the branch that matters, could come earlier. A search also turns up a 2017 CBS "rent freeze upheld" page that is the wrong case.
5. BRENT SPR row: DOE's "more than 40 million barrels" includes earlier solicitations, so this tranche's own volume is unknown; the row's headline overstates it.
6. Minor: LIQUID's high-yield spread crossed 265 on 8/27, three sessions after Test B's window; LABOR closed four cohort statuses, not five (PROME's index inherits the miscount); HANS's DXY was above 102 on every close from at least 11/17.

---

## 1. FLG — T-12

| Field | Content |
|---|---|
| Claim | T-12 "✅ FIRED 2026-11-25 at first instance ... petition DISMISSED, freeze UPHELD; row now watches the APPEAL"; Next_Check 2026-12-31 → 2027-01-08. `AGENTS/FLG/workbook/TRIGGERS.tsv` row T-12, commit fa869478bc (14:19 ET). |
| Rule as written before today (`git show fa869478bc^:AGENTS/FLG/workbook/TRIGGERS.tsv`, row T-12) | Event = "merits ruling, ruling on the prayer-(f) injunction, or appeal". Consequence: "If annulled: re-derive T-08/T-11 and the THESIS fuse; route REGINALD+HOMER+PROME same session. Both sides expected to appeal either way — a first-instance ruling is not final." 11/11 note (WQ-477 dropped): "Grade a ruling only from a reachable source (press, a party release, an 8-K or 10-Q); if a gate or score would change on the docket itself, packet PROME as a new Will ask." |
| What changed in the grading commit | Status prefix + note appended + Next_Check date only. Event, source list, consequence text are byte-identical to the prior row (diff of the T-12 line). No level/operator/consequence change. |
| What I ran / fetched | `git log -p` on TRIGGERS.tsv; WebSearch ×3; curl (research-bot/1.0) of the CBS "judge tosses rent freeze lawsuit" page. Did not try NYSCEF (desk recorded a Cloudflare 403; blocked-sites rule). |
| What I observed | Extended search returns HousingWire "Court upholds NYC rent freeze backed by Mayor Mamdani", Breitbart dated URL 2026/11/25, several aggregators: Lantry dismissed the challenge 11/25/2026; "has a rational basis and must therefore be upheld as valid"; "elections have consequences"; mayor "has no authority to unilaterally ... 'freeze'". ⚠️ Trap found: the CBS page that a standard search surfaces as "Judge Tosses Landlord Group's Lawsuit, Upholds Rent Freeze" is `datePublished 2017-03-28` — the 2015-freeze case, not this one. The desk's three cited outlets are not that page, so the desk did not fall in it. |
| Counterexamples tried | (a) Not-annulled vs annulled: the consequence only fires on annulment; dismissal ⇒ no re-derivation — survives. (b) "First instance not final": row itself says so and the desk keeps the row open on the appeal — survives. (c) Next_Check 2027-01-08 rests on an INFERRED notice-of-entry date; if notice of entry was e-served 11/25–11/26, the 30-day CPLR 5513(a) window closes ~12/26–12/28 (before the OLD 12/31 date), and a stay motion could come any day. A notice of appeal itself does not change the merits, so the late check misses nothing the rule's consequence keys on — except a STAY, which the desk itself says "would re-open the annulment branch". Between wakes the row is intake-only, so a stay before 1/08 depends on WALTER routing. |
| Verdict | **HOLDS, BASIS WEAK** — VERIFIED (dismissal confirmed at press, 11/25 date confirmed by a dated URL; decision text still unread by anyone). Basis risk: quoted wording comes from press; the grade's direction (not annulled) is reported uniformly and is low-risk. Proposed change: none to the grade. Consider keeping Next_Check at 2026-12-31 (or earlier) rather than 2027-01-08, since the move past the old date rests on an inferred service date and the stay branch is the one that matters; at minimum label the 1/08 date INFERRED. |

## 2. AEOLUS — "European low water ended" (+ one extra own-rule grade found in the memo)

| Field | Content |
|---|---|
| Claim | "European low water ended" RECORDED for 2026-11-27: Kaub daily mean ≥77 cm on 10 consecutive complete days 11/18–11/27 (94.6 … 197.6 cm; 96/96 readings each); C5 stays 3. Memo row 1; commit f5d9110366 (13:39 ET), stamp fix f7749c7523. |
| Rule as written before today | WQ-741 A (Will 2026-11-23 19:44 ET), `PROME/proposals/2026-11-23_wq741-742-743-RULED.md` L11: "Kaub daily mean at or above 77 cm on 10 consecutive complete days, graded only while a 40/180 fire is the latest event." Prior STATUS (`git show f5d9110366^:AGENTS/AEOLUS/STATUS.md` L29): 9 of 10 at 11/26; "11/27 partial … completes at 18:00 ET 11/27"; last 40/180 fire 11/04–11/12, not fired since. Rule not changed today. |
| What I ran / fetched | PEGELONLINE REST `stations/KAUB/W/measurements.json` 2026-11-16T00:00+01:00 → 2026-11-29T00:00+01:00 (HTTP 200, 1,249 readings); daily means on CET days. |
| What I observed | 11/17 66.9 (n96) · 11/18 94.6 (min 78) · 11/19 117.0 · 11/20 140.2 · 11/21 180.1 · 11/22 214.9 · 11/23 222.8 · 11/24 223.1 · 11/25 236.4 · 11/26 228.2 · 11/27 197.6 · 11/28 177.6; every day n=96. Matches the desk to 0.1 cm (11/26 228.2 vs desk 228.3, rounding). |
| Counterexamples tried | (a) Day boundary UTC instead of CET: 11/18's lowest single reading is 78 cm, so every reading from 11/18 00:00 CET onward is ≥77 and the run ends on the 10th day under either boundary — survives. (b) Single-reading test instead of mean: also passes (min 78). (c) Precondition "a 40/180 fire is the latest event": last fire 11/04–11/12, none since per the prior STATUS — survives. (d) Data are provisional raw gauge values; a revision of tens of cm would be needed to break any day — survives. |
| Verdict | **HOLDS** — VERIFIED. No change. |
| Extra grade (memo row 2) | WQ-736 Henry Hub line NOT MET: $3.30 [FRED DHHNGSP 11/24] vs $4.50 (1.5 × 60-day median $3.00). |
| Fetched / observed | FRED `fredgraph.csv?id=DHHNGSP` (HTTP 200): latest 2026-11-24 3.30 (no 11/25–11/27 rows); median of the last 60 observations (from 2026-09-01) = 3.00 → line 4.50. |
| Counterexample | Calendar-60-day vs 60-observation median: either way the line is ≥ ~$4.50 against a $3.30 print; the missing 11/25 and 11/27 prints would need +36% in two days — survives. WQ-736 rule text itself not opened (time). |
| Verdict | **HOLDS** — VERIFIED on the arithmetic and source; rule text INFERRED from the memo. |

## 3. ORACLE — GATE-ORC-12 / VX-ORC-12 and VX-ORC-07

(No prediction-market price fetched by me, per the brief; checked against ORACLE's own `workbook/ODDS_LOG.tsv` and VX/KB rows.)

| Field | GATE-ORC-12 Alert HELD (11/27 read 94.5) |
|---|---|
| Claim | VX-ORC-12 Alert HELD as of 11/27; 11/27 15:15Z read +25 94.5 on $1.09M. Memo §1; commit db3a3a4a38. |
| Rule before today (`git show db3a3a4a38^:AGENTS/ORACLE/workbook/VX.tsv`, VX-ORC-12 Alert cell) | "≥50.0% on 2 qualified reads on consecutive business days (liq ≥$5K; one read = the first pull per US business day, ET date …). DE-ALERT: a held Alert clears on 2 qualified consecutive-business-day reads <50.0." Rule cell not changed today. |
| Ran | awk/python over ODDS_LOG.tsv rows ≥ 2026-11-25 for slug `…increase-interest-rates-by-25-bps-after-the-december-2026-meeting…`. |
| Observed | 11/25 15:15Z 0.935 ($573K) · 11/26 15:15Z 0.935 ($1.03M) · 11/26 16:40Z 0.935 · 11/27 15:15Z 0.945 ($1,092,534) — the ONLY 11/27 row, so it is the first pull of the ET date · 11/29 18:33Z 0.945 (weekend context). |
| Counterexamples | (a) 11/27 half session — is it a "US business day"? If not, there is simply no read that day; the held Alert still stands, since only two consecutive sub-50 reads clear it. (b) Mass shifting between +25 and +50 legs (the row's own 11/11 warning): +50 leg 2.15–2.25, hold ~3.85–4.55; no shift. Survives both. |
| Verdict | **HOLDS** — VERIFIED (against ORACLE's own log; market price itself not re-fetched by design). |

| Field | VX-ORC-07 Critical → Alert |
|---|---|
| Claim | VX-ORC-07 🔴 → 🟠: the AI-downturn −21.4 pair aged out at 11/27 15:15Z; at that read the same episode was −17.05 (Alert); as of 11/29 18:33Z the held band is Alert on a CLOB pair, Iran 2-week pause by 11/30, 73.5 (11/27 19:00Z) → 85.5 (11/29 08:00Z) = +12.0. VX.tsv VX-ORC-07 cells 3/4/9; KB-ORC-166. |
| Rule before today | VX-ORC-07 bands: Watch >5pp · Alert >10pp · Critical >20pp on a 48h pair (WQ-439 A: "a CLOB pair or two log rows ≤48h apart"); thin (<$5K liquidity) excluded (ORACLE `CLAUDE.md` L56 "thin (<$5K liq)"). Bands unchanged today. |
| Ran | Python over ODDS_LOG rows ≥ 11/25: every same-slug pair ≤48h apart ending at/after 11/27 15:15Z with |Δ| >10pp, with min liquidity. |
| Observed | Pairs >20pp in window: 10Y Nov upside +23.85/+23.75/+23.55 (min liq $102), 30Y Nov downside −22.45/−20.6 ($631), 10Y Nov downside +21.55 ($149) — all thin (<$5K), correctly excluded. Deep pairs >10: only AI bubble burst −17.05 (11/25 15:15Z → 11/27 15:15Z, exactly 48h, min liq $16,729) — Alert. OPEC exit +12.2 ($943) thin, excluded. Iran pause in the log: 76.5 (11/27 15:15Z) → 87.5 (11/29 18:33Z) = +11.0 but 51h apart, so no log pair qualifies; the Alert as of 11/29 rests solely on the CLOB pair, which is not in the repo's log and which I did not fetch. |
| Counterexamples | (a) Boundary: the −17.05 pair is exactly 48h; "≤48h" admits it — Alert either way at 11/27, since no deep pair >20 remains. (b) As of 11/29 18:33Z the AI pair has also aged out (start 11/25 15:15Z), so without the CLOB pair the state would be WATCH or lower on log evidence alone. (c) Liquidity "$29.3K to $32.8K" is from the bracketing LOG rows (11/27 15:15Z, 11/29 18:33Z), not from the CLOB timestamps. (d) Near-expiry leg (resolves 11/30): the desk itself calls the move "mostly the market's own clock"; the rule has no expiry exemption, so the band stands under the rule as written. |
| Verdict | **HOLDS, BASIS WEAK** — Critical→Alert at the 11/27 read VERIFIED on the log; the 11/29 Alert is INFERRED (rests on one CLOB pair visible only in a desk note). If the CLOB history was mis-read, the 11/29 band is Watch, not Alert. Proposed change: record the two CLOB points with their own liquidity in DISRUPTION_SUPPLY_SPREAD or ODDS_LOG so the band is reproducible. |

## 4. LIQUID — DECOUPLING Test B

| Field | Content |
|---|---|
| Claim | Test B graded 11/29 (97 days late) DECOUPLING-TOWARD-VOL: VIX closed ≤14.77 on 8/12, 8/13, 8/14 (14.55, 14.63, 14.25); HY never ≤265 in 8/11–8/24 (first-published low 267 [8/14], 269 [8/24]). "Act on none." Memo §2; commit a30c707c1e; `AGENTS/LIQUID/workbook/DECOUPLING_TESTS_VIX_HY_2026-08-10.md`. |
| Rule before today (`git show a30c707c1e^:` that file, L28–37) | Window 8/11–8/24. "HY leg: does HY OAS (BAMLH0A0HYM2) print a close ≤265 at any point in the window?" "VIX leg: does VIX (close basis …) print ≤14.77 at any point in the window?" "Decoupling-toward-vol: VIX leg fires, HY leg does not (HY stalls ≥267 or reverses)". Registered "act on none" (Will 8/10). Rule unchanged today. |
| Fetched | FRED `fredgraph.csv?id=BAMLH0A0HYM2` 8/05–8/28 (HTTP 200, current vintage); Cboe `VIX_History.csv` (307 redirect to cdn-api.cboe.com, then 200). |
| Observed | VIX closes: 8/11 15.28 · 8/12 14.55 · 8/13 14.63 · 8/14 14.25 · 8/17 15.19 · 8/18 15.84 · 8/19 14.89 · 8/20 16.01 · 8/21 15.13 · 8/24 15.85 → VIX leg FIRES. HY OAS (current vintage): 8/11 2.72 · 8/12 2.71 · 8/13 2.71 · 8/14 2.67 · 8/17 2.70 · 8/18 2.75 · 8/19 2.73 · 8/20 2.75 · 8/21 2.70 · 8/24 2.69 → min 267, HY leg does NOT fire. Matches the desk. |
| Counterexamples | (a) Vintage: ICE/FRED revise HY OAS; the CURRENT vintage also shows min 267 on 8/14, so first-published vs current gives the same grade. (b) Boundary: 267 sits exactly on the "stalls ≥267" parenthetical; a 266 print would have fallen in a gap the spec does not name, but 267 satisfies ≥267 — survives. (c) Window edge: HY printed 2.63 on 8/27 and 2.60 on 8/28, i.e. the HY leg's line was crossed three sessions AFTER the window; by the frozen window the grade stands, but the "vol-specific, not credit-led" reading is fragile to a 3-day shift. (d) VIX intraday vs close: the rule is close basis; closes qualify by 0.14–0.52 pts — survives. |
| Verdict | **HOLDS** — VERIFIED. Proposed change: none to the grade; add one line beside it that HY crossed 265 on 8/27 (FRED, current vintage), so nobody reads TOWARD-VOL as evidence that credit stayed tight. |

## 5. VULCAN — CoreWeave falsifiers 0 of 5 met

| Field | Content |
|---|---|
| Claim | "0 of 5 met; F4 and F5 resolved NOT MET; F1, F2, F3 open to 2027-01-15". `AGENTS/VULCAN/CRWV/KB.tsv` KB-VULCAN-490; commit 02769e1af4 (13:50 ET). |
| Rule as written (10/15, `AGENTS/VULCAN/CRWV/archive/documents/AGENTS/TERRY/inbox/processed/2026-10-15_from-VULCAN_CRWV-thesis-conditional-yes.md` L7–12) | "Falsifiers (any one ⇒ VULCAN withdraws): 1. CRWV prices new secured or unsecured debt at or inside ~10% all-in. 2. LIQUID's CDS read is back below ~840bp (the 10/07 level) for 5+ sessions. 3. A new IG-counterparty take-or-pay contract extending backlog, in an 8-K. 4. The Q3 10-Q shows the funding gap closed without new high-cost debt. 5. MSFT (10/28) raises capex and names third-party/neocloud capacity as growing." Window "through 2027-01-15". Wording not changed today (desk states it explicitly and KB-490 quotes it). |
| Ran | `git grep` at 02769e1af4^ for the falsifier text; read KB-490. No external fetch: F1/F3 resolve at SEC EDGAR, which the brief says to leave NOT CHECKED unless needed; F5 is a call transcript. |
| Observed (desk's figures, from its KB rows) | F1: no deal priced 10/15–11/27 (EDGAR CRWV: 8-K 11/10 items 2.02/9.01, 10-Q 11/12, Forms 4/144). F2: 5Y ~1,065bp [11/12], 1,314bp [11/24], 4Y 1,366–1,379 [11/25] vs 840. F3: no item 1.01 8-K since 9/22. F4: Q3 capex $9,441M vs OCF $1,975M, financing inflow $7,361M; recourse debt $20.7B → $41.6B. F5: CY2026 capex ~$170B vs ~$175B in July, a trim. |
| Counterexamples | (a) F4 has two readings: "gap closed" = OCF covers capex (NOT MET: $1.98B vs $9.44B) or "gap financed without high-cost debt". Under the second, the new debt includes DDTL 5.5 at SOFR+5.50% (≈9.4% all-in if SOFR ≈ 3.9%, INFERRED) — inside F1's ~10% line, but inside the 10/15 thesis's own "9–15%" high-cost band. Both readings still give NOT MET, so outcome is robust; the word "high-cost" has no number. (b) F1 boundary, direction that matters: the ~12/04 $4.5B Meta-backed loan, talk 7%–7.5%, would MEET F1 by its letter; desk flagged this before the event and did not reword — correct handling. (c) F2 needs 5+ sessions below 840; nearest read is ~225bp away — robust. (d) F5 requires BOTH a raise AND naming third-party capacity growing; a trim fails the first leg regardless of transcript tier. (e) EDGAR swept only to 11/27 18:01Z; nothing filed over a weekend would change F1/F3 to 11/29. |
| Verdict | **HOLDS, BASIS WEAK** — INFERRED (rule text VERIFIED at the 10/15 packet; source figures not re-fetched by me). Basis weak only on F4's undefined "high-cost" and F5's T2 transcript; neither flips the grade. Proposed change: none. Keep the F1 Meta-loan note on the 12/04 row — it is the one live path to a withdrawal. |

## 6. BRENT — 14 calendar rows graded/closed + the OPEC+ ministerial read

All rows are in `AGENTS/BRENT/docket/CATALYSTS.tsv`, commit 9e2f7f7a62 (13:44 ET). Every graded row is record-only or research-only by its own threshold_signal cell ("Research only", "Record only", "Context; grades no line by itself", "Monitoring only — no letter"); none feeds a gate, so a wrong grade here moves no state. Two rows (COT #14, BRT-33) were graded on earlier dates and only got the ✅ marker today — not re-checked.

| Row (date · event) | Grade recorded | Rule cell before today | Checked | Observed | Verdict |
|---|---|---|---|---|---|
| 11/30 OPEC+ ministerial (ONOMM) — "read the Q1 2027 rollover at primary" | "no Q1 rollover stated, decision deferred to 6 June 2027" | what_to_check: "(a) Q1 2027 rollover YES / NO / OTHER, stated in the text" | curl opec.org `pr-detail/628-29-november-2026.html` (HTTP 200) | Item 4: MSC assessment as reference for 2027 baselines, disputes "concluded by the end of March 2027". Item 5: "decision on the required production levels … at the 43rd OPEC and non-OPEC Ministerial Meeting on 6 June 2027, or earlier, if market conditions may permit." Item 7: "Hold the 43rd … on 6 June 2027." No quarter, no number, no "rollover" wording. | **HOLDS** — VERIFIED. Counterexample: "OTHER" vs "NO" — the text neither states nor denies a rollover; the desk's "no Q1 rollover stated" + "current levels stand by default (my inference)" is the correct OTHER-class reading. The wires' "unchanged through Q1 2027" is not in the text. |
| 10/06 SPR exchange (up to 40M bbl) | "DOE awarded more than 40M bbl on 10/29, completing the 172M commitment" | what_to_check: "awarded volume (an offer of 'up to' 40M is not 40M)" | WebSearch → energy.gov node 4861019 (summary) | DOE: "more than 40 million barrels … including volumes offered through previous solicitations"; "complete our commitment to release 172 million barrels"; Big Hill and Bryan Mound. | **HOLDS, BASIS WEAK** — VERIFIED at search summary only (as the desk labelled). Counterexample: "more than 40M INCLUDING earlier solicitations" means THIS solicitation's award may be under 40M — exactly the trap the row's own check cell warns about. The headline "awarded more than 40M" overstates what is known about this tranche; the row's ~0.66 mb/d [EST] rests on 40M. Proposed change: reword to "more than 40M incl. earlier solicitations; this tranche's own volume NOT READ". |
| 10/10 Hurricane Isaias | BRANCH (1) BASE; refinery leg NOT OBSERVED | three-way fork; grading basis "REPORT §10" (MMA figures + operator damage reports) | Read the note only | Grade rests on evidence already in the row (MMA shut-in 1,402,692 → 604,503 b/d 10/10–10/12; Shell/Chevron no damage). Refinery run-states never established. | **HOLDS, BASIS WEAK** — INFERRED (no new read; refinery GAP stated). |
| 10/24 Texas diesel waiver | extended 20 days to 11/13 | "EPA extension/replacement" | Note only | Secondary sources (Daily Caller, BizPac Review); EPA letter not read. | **HOLDS, BASIS WEAK** — INFERRED. Record only. |
| 10/10 diesel tax relief · 10/22 G7 (PARTIAL) · 11/01 Sinokor (no enforcement found, "search, not a verified absence") · 11/03 MPC Q3 · 10/22 AAL/LUV (HEN-46 is HENRY's) · 10/29 TotalEnergies (secondary) · 11/03 Aramco (PARTIAL) · 10/14 IEA OMR (marker only) | as listed in the memo | research/record rows | Notes read, no fetch | Each row labels its basis (search summary / secondary / PARTIAL). Sinokor's absence is honestly labelled SEARCH-NOT-FOUND class. | **NOT CHECKED** at source (time box; record-only rows, no state consequence). Labels look honest. |
| 10/26 USO short interest | CANNOT FIX TODAY (not graded) | — | — | — | n/a (no grade) |

Desk-level verdict: **HOLDS, BASIS WEAK** for the set; one wording fix proposed (SPR tranche volume).

## 7. HAWK — FLOW-21 Q3 falsifier NOT MET

| Field | Content |
|---|---|
| Claim | "Q3 falsifier NOT MET: 4 of 5 away, 1 marginally toward" (BW LPG away; Dorian 0.41→0.43 "slightly TOWARD, inside the noise"; DHT away; INSW away, not segment-matched; STNG away). `AGENTS/HAWK/workbook/KB.tsv` KB-HAWK-561; CATALYSTS row 2026-10-28; commit 9157c6fb1a (13:55 ET). FLOW row state unchanged. |
| Rule as written (`git show 9157c6fb1a^:AGENTS/HAWK/workbook/FLOW.tsv`, FLOW-HAWK-21) | "FALSIFIER FOR THIS ROW ITSELF …: if owners' NEXT reported TCE per available day rises toward the index rather than away from it, the joint is not broken and this row is wrong — … test at the Q3-2026 prints." The row's founding evidence is Dorian: "Dorian LPG realized TCE $75,926/available day for Q/E 2026-06-30 against a Baltic VLGC spot peak of ~$170,000/day." No aggregation rule (any owner vs majority) and no metric (ratio vs dollar gap) is named. Rule unchanged today. |
| Ran | Recomputed with python from the desk's own index means (KB-481/561: BLPG1 Q2 $183,432 → Q3 $227,712; TD3C $422,345 → $662,811). No issuer page fetched (most Q3 figures sit at SEC or behind search summaries; the brief says leave SEC NOT CHECKED). |
| Observed | Ratio TCE/index: BW LPG 0.403 → 0.369 (away) · Dorian 0.414 → 0.426 (TOWARD) · DHT 0.385 → 0.252 (away). Dollar gap index−TCE: BW LPG $109,432 → $143,612 · Dorian $107,506 → $130,722 · DHT $259,745 → $495,711 — all widen (away). Dorian TCE +27.7% vs BLPG1 +24.1%. Desk arithmetic reproduces. |
| Counterexamples | (a) **Aggregation:** "owners' TCE" read as ANY owner + ratio basis ⇒ Dorian, the row's own founding name, moved toward ⇒ falsifier MET (marginally). Read as majority ⇒ NOT MET (4 of 5). (b) **Metric:** dollar-gap basis ⇒ all names away, including Dorian ⇒ NOT MET; ratio basis ⇒ Dorian toward. (c) **Instrument noise:** the index means are HAWK's own Friday-print averages with missing weeks (KB-481 "not official"); a 0.012 ratio move is plausibly inside that error, which the desk says. (d) **Sourcing:** Dorian, DHT final and INSW final are search-summary figures (KB-561 says so). (e) Denominator: 5 names counted, but INSW "not segment-matched" — on a matched-only count it is 3 away of 4. |
| Verdict | **RULE AMBIGUOUS** — arithmetic VERIFIED, source figures INFERRED. Reading 1 (majority, or dollar gap): NOT MET — the desk's grade. Reading 2 (any owner, ratio, with the founding name Dorian): MET, marginally. The outcome is consequential only for the row's own standing ("this row is wrong"), not for any gate or position. Proposed change: before the decisive Q4 prints (Jan–Feb 2027), HAWK writes the aggregation rule and the metric into the falsifier, and records Dorian as the dissenting name rather than folding it into "4 of 5". |

## 8. LABOR — "five cohort statuses closed"

| Field | Content |
|---|---|
| Claim | Memo RESULT: "Five stale WARN cohort statuses were closed as pre-committed and the Pepsi lead was booked." `AGENTS/LABOR/docket/WARN_COHORT.tsv`, commit 46258daf24 (13:39 ET). |
| Rule as written before today | File header (`git show 46258daf24^:` WARN_COHORT.tsv L1–3): track each material WARN filing → effective date → expected claims week → conversion status. Per-row pre-commitment, e.g. Intuit's own note: "910 workers = ~0.5% of one week's ~200K base, FAR BELOW the L-08 detectability floor (~10% / ~20K in a single week) … Mark LAPSED-LOW after the print." Same L-08 language sits in the Oracle CA row ("441/197,000 = 0.2% … national-invisible by design"). Status token LAPSED-LOW has precedent (MSFT/Xbox 9/4, STATUS_DETAIL L1174). No rule text changed. |
| Ran | `git show 46258daf24 -- …/WARN_COHORT.tsv` (diff of status cells); FRED `fredgraph.csv?id=ICSA,ICNSA` (HTTP 200); LABOR's 11/19 grading card L165–175. |
| Observed | Status changes in the diff: **four**, not five — Intuit CA 910 EFFECTIVE→LAPSED-LOW; Oracle CA 441 PENDING→LAPSED-LOW; Oracle WA 359 FILED→LAPSED-LOW; Marc's OH 55 FILED→LAPSED-LOW. Trinity got a dated note, status unchanged (LEAD-UNVERIFIED); Pepsi is a NEW row (LEAD-UNVERIFIED), not a closure. FRED ICSA w/e 2026-11-14 = 202,000 (current vintage; desk: 203,000 revised to 202,000 ✓); ICNSA 197,051. Grading card §4: CA advance NSA 43,159 (−1,615 w/w), WA 6,574 (−925). |
| Counterexamples | (a) Severance runway: the file header itself warns UI filing can land later than the effective date; the Oracle cohort's claims could fall in w/e 11/21 or later. FRED w/e 11/21 ICSA 189,000 (lower), and the cohort is 0.4% of one week, so no national reading could change; state reads for w/e 11/21 not taken. Survives (LAPSED-LOW is the pre-committed token for "invisible", not "no separations"). (b) Marc's: no Ohio state read was taken — closure rests on the L-08 arithmetic alone (55/200,000), which is what the token means. Survives. (c) Count: PROME's index line "five cohort statuses closed" inherits LABOR's miscount. |
| Verdict | **HOLDS** — VERIFIED (claims at FRED; diff at git). Proposed change: correct the count to four closures + one new lead row (Pepsi) in the memo/index; no status change. The memo's separate NEEDS-WILL item (v1 letter lost its window in the 9/29 trim) is out of scope (WQ-764, Will ruled). |

## 9. HENRY — 30-year back to ORANGE; SKEW YELLOW

| Field | 30Y 5.33% [par 11/27] → ORANGE |
|---|---|
| Claim | `AGENTS/HENRY/STATUS.md` 2Y/30Y row; commit 269d90b023: 30Y 5.33% [Treasury par 11/27] ORANGE (was YELLOW 5.24% on 11/25); 10Y 4.94%; 2Y 4.69% RED. |
| Rule before today (`git show 269d90b023^:AGENTS/HENRY/STATUS.md` L87) | 2Y bands ">4.25 / >4.40 / >4.60"; 30Y ">5.0 / >5.25 / >5.50" (yellow/orange/red), basis "Treasury par". Unchanged. |
| Fetched | home.treasury.gov `daily-treasury-rates.csv/2026/all?type=daily_treasury_yield_curve&field_tdr_date_value_month=202611` (HTTP 200). |
| Observed | 11/27/2026: 2Y 4.69 · 10Y 4.94 · 20Y 5.36 · 30Y 5.33. 11/25: 30Y 5.24 · 2Y 4.61. 11/24: 30Y 5.30. Matches the desk exactly. |
| Counterexamples | (a) Half-day session: Treasury published a par curve for 11/27 (the early close is its basis); no holiday-carry, since 11/26 has no row at all (Thanksgiving). (b) Par vs constant-maturity: FRED DGS30 is the same Treasury par-curve series, so no basis split. (c) Boundary: 8bp over 5.25 — not a rounding case. Survives all. |
| Verdict | **HOLDS** — VERIFIED. |

| Field | SKEW 145.90 [vendor 11/27] → YELLOW |
|---|---|
| Claim | STATUS SKEW row L91: "145.90 [vendor close 11/27, half day] … YELLOW on 11/27 (0.90 over 145)"; "⚠️ Named source Cboe History is unreachable from this machine since 11/20 (refused, not worked around)". |
| Rule before today (L91 at 269d90b023^) | bands ">145 / >150 / >160"; named source "Cboe History". Unchanged. |
| Fetched | `https://cdn.cboe.com/api/global/us_indices/daily_prices/SKEW_History.csv` with client `research-bot/1.0`: HTTP **307** → `cdn-api.cboe.com/...`, then **200**. (Same for VIX_History.csv, used in §4.) |
| Observed | Cboe: 11/24 139.16 · 11/25 142.06 · 11/27 145.90. Vendor figures match Cboe exactly. YELLOW (145 < 145.90 ≤ 150). |
| Counterexamples | (a) Vendor vs official: identical today, so no basis split. (b) Boundary: 0.90 over 145 — a 0.9-point vendor error would flip it to GREEN; it did not happen (Cboe agrees). |
| Verdict | **HOLDS** — VERIFIED at Cboe. ⚠️ Side finding: the row's claim that Cboe History is "unreachable from this machine since 11/20" was **not true for these two history files today** (desktop, 11/29 afternoon): the endpoint answers with a 307 redirect to cdn-api.cboe.com, not a refusal. HENRY ran `boot.py --source vendor` and made no Cboe request today, so the claim is carried from 11/20–11/25 (laptop session, per STATUS L112). INFERRED: a client that does not follow redirects would see the 307 as a failure. Cheapest resolver: HENRY makes one plain request to the history CSV at its next session, follows the redirect, and if it gets 200 retires the "Cboe blocked" note (this also restores the VIX-settle proof leg). If HENRY's 11/20 failure was a real 403/challenge on a different endpoint (e.g. `delayed_quotes/options`), the note should name that endpoint. |

## 10. HANS — DXY to ORANGE; German IP to GREEN

| Field | VX-HANS-2.03 DXY YELLOW → ORANGE |
|---|---|
| Claim | `AGENTS/HANS/workbook/VX.tsv` VX-HANS-2.03: 104.01 [Yahoo DX-Y.NYB daily bar 11/27, read 11/29], ORANGE; commit e24ea2cc40 (14:07 ET). |
| Rule before today (`git show e24ea2cc40^:…/VX.tsv`) | Yellow 100 · Orange 102 · Red 105; prior value 101.68 [10/21] YELLOW; source "own fetch.py pull". Bands unchanged. |
| Fetched | Yahoo chart API `DX-Y.NYB?range=10d&interval=1d` (HTTP 200; same vendor series the desk uses — there is no free official ICE print). |
| Observed | Daily closes: 11/17 103.49 · 11/18 103.86 · 11/19 103.90 · 11/20 103.81 · 11/23 104.32 · 11/24 103.81 · 11/25 103.67 · **11/27 104.01** · and, at my read, a **11/29 bar 104.035** (Sunday evening session). |
| Counterexamples | (a) Evening-open trap: a read after Sunday's evening open gets a bar labelled 11/29 (104.035), which belongs to the 11/30 session; the desk read at ~13:45 ET Sunday, before the open, so its 104.01 is the 11/27 bar — survives, and the state is ORANGE on either figure. (b) Crossing date: the row says it is unknown; the vendor series was already above 102 on every close from 11/17, so the row was ORANGE-in-fact for at least two weeks before it was written. (c) Instrument conflict: `boot.py` treats DXY ≤105 as normal — the desk named the mismatch; it does not change this row's grade. |
| Verdict | **HOLDS** — VERIFIED (vendor; no official source exists for this index free). Proposed change: replace "date it crossed 102 is not known" with "above 102 on every vendor close since at least 11/17". |

| Field | VX-HANS-8.05 German IP YoY YELLOW → GREEN |
|---|---|
| Claim | VX-HANS-8.05: +0.4 [September, Destatis PE26_389_421, 11/06, % YoY calendar-adjusted, provisional], GREEN. |
| Rule before today | Bands Yellow −1.0 · Orange −2.0 · Red −3.0; basis "% YoY, calendar-adjusted" (row's own 9/19 note insists on the YoY calendar-adjusted leg, not m/m). Unchanged. |
| Fetched | destatis.de `EN/Press/2026/11/PE26_389_421.html` (HTTP 200). |
| Observed | Press release No. 389 of 6 November 2026: "September 2026 (in real terms, provisional): +0.7% on the previous month (seasonally and calendar adjusted) +0.4% on the same month a year earlier (calendar adjusted)"; August revised +0.7% YoY. Matches. |
| Counterexamples | (a) Basis: the row wants YoY calendar-adjusted, and that is the figure used (not the +0.7% m/m) — survives. (b) Industry ex energy and construction is +0.3% YoY — also GREEN. (c) Provisional: a revision of −1.4pp would be needed to reach YELLOW; August's revision was +0.3pp m/m-class. (d) Next print (October data) due early December could move it back; not a defect today. |
| Verdict | **HOLDS** — VERIFIED. |

---

## Other own-rule holds seen in these memos, not checked (time box)
AEOLUS Mead 1,041.34 / Powell 3,541.35 legs NOT FIRED; AEOLUS C5 held at 3 (a judgment, desk says so); ORACLE VX-ORC-04/06 "none / no band"; HENRY USD/JPY NOT FIRED 11/11–11/27 (vendor); HANS T-05/06/09/13 states held on TE 11/27 (T-13 has two TE figures, 5.654 and 5.69, NOT-FIRED on both). **NOT CHECKED** — none is a state change.
