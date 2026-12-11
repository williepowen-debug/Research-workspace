## Digest reader report: 10 briefs (BRENT, FALCON, OSPREY, YURI, HAWK, ORACLE, ISHM, AEOLUS, WATT, MIDAS)

Read-only. Every brief was read whole to end of file. The baseline is c136b57163 (2026-12-08 10:29:49 −0500). Diff sizes in lines: BRENT 42, FALCON 55, OSPREY 13 (pin line only), YURI 33, HAWK 27, ORACLE 65, ISHM 58, AEOLUS 55, WATT 57, MIDAS 0.

**Overall:**
- **Fed funding lapse.** HAWK puts a lapse from Sat 12/12 at about 20%, cut at 10:25 ET 12/10. ORACLE's brief, folded 10:20 ET, still quotes "HAWK unscored 35" against Kalshi 12 and Polymarket 13.5, so ORACLE's main tension is already stale.
- **Ghawar.** BRENT reports 12 unbroken elevated nights, the longest run in its 2012–2026 archive. Several unscored forward views at HAWK and FALCON that assumed the flaring would die down by about 12/08 to 12/10 are now past their dates and unresolved in the briefs.
- **The 12/10 market fall is absent.** None of the ten briefs mentions the 12/10 equity fall or the VIX. ORACLE carries only "NVDA −3.1% intraday".

### Brief pin check

- **Command:** `python3 scripts/brief_pin_check.py`, run from the repo root. **Exit code 0.**
- **Summary line:** "BRIEF-PIN 0 OK: 31 brief(s) checked against amendment 11 (pin-follows-STATUS-HEAD) — OK-PINNED 18 · OK-SAME-COMMIT 7 · STALE-PIN 3 · UNPINNED 3. A PASS proves the pin, never the brief's content; UNPINNED briefs are not A11-checked; STALE-PIN is advisory (WQ-719 A)."

| Desk | Verdict | Detail |
|---|---|---|
| AEOLUS | OK-SAME-COMMIT | 89a5b209e |
| BOND | OK-SAME-COMMIT | 5d59acffc |
| BRENT | OK-PINNED | e2e605f2f0 |
| BROCK | UNPINNED | brief 98ff21a2d is BEFORE STATUS HEAD c52bef5da |
| CARL | OK-PINNED | b0476bfa0d |
| CORAL | OK-SAME-COMMIT | 14e9f4ed8 |
| CYPHER | STALE-PIN | pin 7bb0a5645e… is 1 commit behind 26573c024 |
| FALCON | OK-PINNED | 78b2533d64 |
| FLG | OK-PINNED | 28bdcf6d20 |
| GIBBS | OK-PINNED | c486dbd9e5 |
| HAWK | STALE-PIN | pin 7ad5160f5d is 2 commits behind 88f9d388e |
| HENRY | OK-PINNED | 5318ca1ce1 |
| HOMER | OK-SAME-COMMIT | 3bb0191cb |
| ISHM | OK-PINNED | 81b81ed983 |
| LABOR | OK-PINNED | 53cd4038c7 |
| LIQUID | OK-PINNED | 4fe041d719… |
| MARCO | OK-SAME-COMMIT | 3cca9afdc |
| MIDAS | OK-SAME-COMMIT | d69643858 |
| ORACLE | OK-PINNED | ae4e70d06e |
| OSPREY | OK-PINNED | 2886f07663 |
| OTTO | OK-PINNED | 8ad4e93b6c… |
| RED | OK-SAME-COMMIT | 3cfdc6ad6 |
| REGINALD | OK-PINNED | f3b5f6c815 |
| SAM | UNPINNED | brief e0994b8e2 is AFTER STATUS HEAD 3c24a0969 |
| SHADE | OK-PINNED | a6cd768ca0 |
| VIOLET | OK-PINNED | 8201acbe9a |
| VULCAN | OK-PINNED | 59dad2dd1a |
| WAL | OK-PINNED | bba1d966e8 |
| WATT | OK-PINNED | d992941bb4 |
| YURI | STALE-PIN | pin 9336776ae8 is 1 commit behind cf8f27752 |
| ZHAO | UNPINNED | brief a8d7027ff is BEFORE STATUS HEAD f9e4ca390 |

I looked at the STATUS commits that are ahead of the pins for two of my desks:
- **YURI:** cf8f27752c (12/10 14:26 ET), "YURI: closeout 2026-12-10 (STATUS session line; auto-memory 22nd wrong-reference instance)". It changed 2 lines of STATUS.
- **HAWK:** 22088a04b1 (12/10 12:31 ET, ZHAO request answered) and 88f9d388e4 (12/10 18:16 ET), "HAWK closeout 12/10: FALCON war-risk FROZEN-CANNOT-FIRE reconciled; WALTER 011/015; lapse about 20%". HAWK's brief does not carry the war-risk reconciliation or WALTER 011/015. This is a possible schema §4.4(a) check for NEXUS; I did not read HAWK's STATUS.

---

### BRENT

**HEADER:** "**As of:** 2026-12-10 09:1x ET | STATUS commit: `e2e605f2f0`". Scope is SCOPED-PARTIAL (night-12 wake, PROME prome-82, D:L1446, D:L1565, D:L1430).

**VIEW:**
- 🟠 v5.13, "WAIT, nothing armed; Brent priced Gulf fear, not a confirmed barrel loss."
- No new probability, threshold or capital authority. BG-02 not met. No investment implication and no TERRY packet from night 12.

**MOVED SINCE 12/08:**
- **Ghawar night 12 (UTC 12/09) ELEVATED in both boxes.**
  - Uthmaniyah 878.2 MW (70.8×), "the episode high, up three nights running".
  - Whole Ghawar 1,824.7 MW (30.8×, NOAA-20 23:05Z), "the twelfth unbroken night, the longest run in the 2012–2026 archive" (September 2019: 9 elevated, 7 unbroken). Fourth-highest whole-field night on record. Peak is still night 6 (1,991.0 on 12/03).
  - Read through modeled high cloud only (86% at 22Z, 53% at 23Z; no low cloud), so the figures are floors.
  - Basis: two FIRMS pulls at 14:04Z 12/10; nights 6–11 reproduced.
  - (Baseline brief: night 10 (UTC 12/07), Ghawar 918.3 MW (16.0×), Uthmaniyah 422.7 (34.1×); night 9 GHW 1,258.7 (22.0×).)
- The episode cannot end before nights 13 AND 14 are both non-elevated. Earliest settle is Sat 12/12 07:00 ET (previously Thu 12/10 07:00 ET).
- No Aramco, ministry or SPA statement: Aramco newsroom and SPA read 14:04Z 12/10, nothing; the ministry timed out. No feedstock force majeure found. "Sidi Kerir loadings reported resuming (Bloomberg 12/08 headline)."
- **Prices** (all vendor, not settles):
  - BZG27 90.35 at 09:05 ET 12/10, intraday.
  - BZH27 88.42 and CLG27 81.84, cited in Scope.
  - Brent−WTI February "about 8.51, narrower".
  - Baseline: BZG27 89.43 at 20:54 EST in the 12/08 session; day-session last 89.86 on 12/07.
- **SPR 267.072M (week 12/04):** "lowest weekly reading on record, NOT an all-time low (lower until end-June 1982 on the monthly series)." Source: EIA v2 API.
- **New key dates:**
  - Federal funding ends 12/11, so EIA and CFTC prints from 12/12 are CONDITIONAL on a lapse (PROME 12/08).
  - WPSR week 12/11 on Wed 12/16 (CONDITIONAL). "An SPR draw of 2.931M or more goes under the June 1982 month-end 264.141M."
  - EIA legacy weekly files retire 2027-01-13 (D:L1430). `eia_weekly.py` uses the v2 API and is unaffected.
- No fire, grade, kill or new prediction this pass.

**CROSS-DOMAIN / CALIBRATION:**
- **Sends:** night 12 to PROME, HAWK, FALCON and TERRY; no TERRY packet.
- **Standing rows:**
  - R-CURVE-VETO base +4.61 for the 11/28 episode, per WQ-795 A and WQ-796 A.
  - CME blocks this machine's IP.
  - TERRY NO CARD (12/01).
- **Tensions:**
  1. EIA January spare 0.01 mb/d against Saudi-stated 10.563 output (IEA 0.45 relayed).
  2. Ghawar read as a "field-wide gas-side upset ... cause and crude effect UNKNOWN".
  3. Gulf volume relays (Kpler 24.6 / 64% / 31%) disputed and not adopted.
- **Waits:**
  - IEA diesel quantities.
  - EIA WPSR 12/04.
  - Kpler/WSJ cargo extract.
  - FALCON on the VI-2026-0028 residual.
  - PortWatch: UNREADABLE-AT-SOURCE.
  - YURI and OSPREY on producer instruments.
  - Issuer facility statements.
  - Baltic TD3C (NOT RECEIVED).
  - OPEC+ and Russia on November diesel loadings.
  - Aramco/ministry/FIRMS.
  - LIQUID on energy-credit amplification.
- **Uncertain:** D-78 VLO share scope, source freshness, delivered diesel, and more.

**FORWARD (~3 weeks):**
- Ghawar night 13 check-by Fri 12/11 07:00 ET; night 14 Sat 12/12 07:00 ET.
- IEA OMR 12/11; COT #18 Fri 12/11 (as-of 12/08).
- WPSR Wed 12/16 (CONDITIONAL).
- OPEC MOMR 12/14 (Will's copy).
- Yanbu daily (BRT-32).
- OPEC+ 6 June 2027.
- No new stated probabilities.

**NEXUS-NAMED (verbatim):** "| NEXUS / PROME / TERRY / FALCON | **December 1 rulings (Will):** R-CURVE-VETO base is now **per event** (WQ-795 A) and compared daily close to daily close (WQ-796 A). For the 11/28 Saudi/Gulf episode the base is **+4.61** (11/25 BZG27−BZJ27, vendor daily close, EST); the 9/10 **+5.76** applies to the September Petroline event only. Supersedes the +5.76 cited for this episode in NEXUS's 11/30 weekly digest (A_gulf_energy line 31)."

**FLAGS:**
- The WAITING-FOR row "EIA / operators | WPSR week 12/04: BRT-34 fifth print; SPR below the series' first-week level? | Wednesday December 9 (modeled)" is still open. The SPR figure for week 12/04 is reported in SENDING, but the BRT-34 fifth-print distillate figure and its grade appear nowhere in the brief. This is a past-dated wait that is only half resolved.
- The CALIBRATION tension (2) still says "now eight unbroken nights" (restated 12/05). SENDING says twelve.
- The VIEW block is mostly 12/01 and October text. It still cites COT #16/#17 and the 12/01 lean, labelled "not live".

### FALCON

**HEADER:** "**As of:** 2026-12-10 15:15 EST (`date`; FALCON Will-directed process review: war-risk CANNOT-FIRE fold) | STATUS commit: `78b2533d64` | Evidence cutoff about 14:08Z 12/10".

**VIEW:**
- 🔴 B 1 / C 14 / D 85 HELD; convergence 43/50; FAL-08..12 unchanged.
- "the Houthi campaign on Riyadh is escalating in kind, not in reach to oil" (12/9).
- Hulls are being hit on the Omani side. Qatar blames Iran for UMM SLAL. The rung waits on a crude production site.

**MOVED SINCE 12/08:**
- **Thesis-kill 0/7 "since 12/10 it CANNOT COMPLETE".** The war-risk legs (Hormuz hull, WC-Saudi hull) are CANNOT-FIRE under WQ-298 item 3, with no quote reachable since October. "D indicator 8 cannot be evaluated (lit at its last quote, not a de-escalation)" (KB-680).
- **12/10, Jask:** "the 12/09 claim that Iran fired at least five missiles from near Jask at US-escorted ships is UNCONFIRMED as stated" (D:L1575, KB-668).
  - One OSINT-logged launch from Jask at 18:26Z 12/09.
  - IRGC claims two tankers exploded at an STS transfer and one hit a mine: CLAIM ONLY.
  - No UKMTO, JMIC, CENTCOM, IMO (newest row 12/07) or wire record of a hit. Brent did not spike.
  - **New odds: launch 80%, five missiles 35%, hull damaged 15%.**
  - JMIC raised the Gulf of Oman threat level to SUBSTANTIAL. Fujairah anchorage down 40+ ships 12/03–12/06 (KB-671).
  - OSINT reports likely US strikes on Jask launchers 12/04, 12/07 and 12/10, none on record. "three on record would CONFIRM FAL-09 on the 11/29-12/12 span."
- **12/09, Riyadh:** Kingdom Tower hit, 13 injured (Saudi Civil Defence), after a Houthi warning. "fourth Riyadh tower hit in 17 days"; Houthis now threaten Aramco's Riyadh HQ. Nothing fired (offices are OUT of the D 85→92 rung and FAL-08).
  - **Unscored to 12/16:** another Riyadh landmark or office hit with Saudi-stated damage about 60%; a stated hit on an Aramco site in Riyadh about 10%; a stated hit on an IN-class production site about 5% (KB-661..666).
- **12/08 weekly review: "nothing fired".**
  - Houthi fire on south-west Saudi energy sites hit a gas plant (12/01, backfilled), the Farasan power plant (12/05–12/06) and an LPG station (12/08). None is crude production.
  - Bab tanker traffic 7-day 68 → 80.
  - **Unscored to 12/15:** Qatar suspends mediation about 10%; Qatari LNG transit pause about 10%; US strike on Iranian land about 15% ("ORACLE priced about 32.5%, 12/08") (KB-654..660).
- **12/08 card 008:** Qatar's Foreign Ministry blames Iran in its own statement for the 12/07 hit on Qatari LNG carrier UMM SLAL (fire, crew safe). Mediation continues. Brent BZ=F 89.74 (−0.17%) at 11:18 ET intraday (BRENT owns). Unscored to 12/15: Qatar suspends mediation about 10%; Nakilat or QatarEnergy Hormuz transit pause about 10% (KB-651, KB-653).
- **Next decision point:** "12/09 remainder DONE (KB-661..666): GATE-FALCON-001 12/08 print-day NOT MET; 12/02 and 12/05 views closed; Riyadh hold closed." The next weekly review and gate grade moves to **12/15** (from 12/09).
- Forward catalysts were rewritten. 12/06, 12/05 and 12/09 were removed; 12/12, 12/15 and 12/16 were added.

**CROSS-DOMAIN / CALIBRATION:**
- **Sends:** packets 12/10 to HAWK, BRENT and TERRY (Jask); 12/09 to TERRY (Riyadh); 12/08 to TERRY, BRENT and HAWK.
- **Mechanism note:** the UMM SLAL hit would transmit through "the political channel, and LNG (TTF, JKM) rather than Brent".
- **Standing correction (12/2):** "Hormuz is not closed". About a third of pre-war traffic crosses on UKMTO's count; PortWatch sees only the AIS-visible slice.
- **Waits (two are on BRENT):**
  - November Hormuz crude figure with basis.
  - Read of Kpler's November Middle East shipments (15 mb/d, about 64% of pre-war, AP relay).
  - Others: coalition/Houthi events, Kharg convoy, Qatar/US/Iran text, Saudi MoE/Aramco damage statement.
- **Calibration:** "FAL-07 CONFIRMED at 65% ... FAL-06 CONFIRMED at 70% ... 4C / 3F / 1P / 0V / 5 OPEN: FAL-13 (25%) CONFIRMED 11/25". Convergence 43/50, "saturated composite".

**FORWARD:**

| Date | Item |
|---|---|
| 12/12 | Last day the 11/29 FAL-09 span can reach 5 ("Three US strike days 12/09-12/12"; "US funding ends 12/11"; "statements dated 12/12+ conditional") |
| 12/15 | Weekly scenario + GATE-FALCON-001 |
| 12/16 | Grade the 12/09 Riyadh views |
| 12/20 | Israeli government window |
| late Dec | QatarEnergy force majeure notice |
| 12/31 | FAL-08..11 (or ..12) resolve |

Probabilities: the 12/10, 12/09 and 12/08 odds above, plus the 12/07 view "to 12/14 unscored: another anchorage hit 75%, a sinking 5%, Fujairah port suspension confirmed 15%".

**NEXUS-NAMED:** NEXUS appears only as a recipient in the To column of four SENDING rows ("TERRY / BRENT / HAWK / NEXUS / RED / PROME", "TERRY / BRENT / HAWK / NEXUS / RED / SAM / PROME", "TERRY / BRENT / HAWK / NEXUS / RED / PROME", "TERRY / BRENT / HANS / HAWK / NEXUS / RED / PROME"). No sentence addresses NEXUS directly.

**FLAGS:**
- **FAL-08..12 or FAL-08..11?** Next decision point says "December 31: FAL-08..12 resolve"; the forward table says "2026-12-31 | FAL-08..11 resolve".
- **Past-dated items not shown as resolved:**
  - WAITING row "weekly review 12/02".
  - WATCH still says "Ghawar nights 5-7".
  - 11/30 forward view to 12/08: "Ghawar back to baseline about 70%". Ghawar was still elevated, so this looks like a miss, but it is not graded in the brief.
  - 11/27 view to about 12/04 (Ras Tanura).
  - 12/07 F-16 line: "15% by 12/08".
  - FALCON says the 12/02 and 12/05 views closed; the others are not stated as closed.
- **Pinned contract mismatch.** The status line and the 12/08 card cite Brent "BZ=F 89.74", the generic front month. Kill #4 is defined on "the pinned front contract" (BZG27).
- **FALCON's US-strike view is cited as two different numbers:** FALCON's own 12/08 view is 15% to 12/15; ORACLE cites "FALCON's unscored 12/07 view (about 20% by 12/15)". See CROSS-BRIEF.

### OSPREY

**HEADER:** "**As of:** 2026-12-07 (Mon) 09:37 EST (from `date`) (osprey-36de, due-row wake D:L1208 on PROME prome-01) | **STATUS commit: `2886f07663`**".

**VIEW:**
- Elevated. Scores **5 / 4 / ⚪1**, with "C2 stepped down 5→4, dated 11/25, on Will's WQ-835 A" (12/05).
- Refinery strikes resumed (TANECO 12/03). Temryuk port 12/04 is a provisional C2 row. "S&P: >60% of refining offline end-November."

**MOVED SINCE 12/08:** only the STATUS pin changed (b84de625a8 → 2886f07663). The body is unchanged since the 12/07 osprey-36de block: OSP-12 RESOLVED CONFIRMED at 60% (KB-372); Ukraine C-in-C claims 57% offline (belligerent); no new Russian oil-asset strike 12/05–12/07.

**CROSS-DOMAIN / CALIBRATION:**
- **Sends:** refinery strikes to BRENT and HAWK; the Primorsk cause question to BRENT; C3 KILLED 11/27 to HAWK and BRENT; Russian refining at a 20-year low to TERRY.
- **Waits:** an independent capacity aggregate after 9/8; the October runs print; Palaemon 2–9 Nov; authenticated pre-strike throughput.
- **Calibration:** "Scoreboard 5 CONFIRMED / 4 FAILED / 5 OPEN (incl. OSP-14)". Open: OSP-09 30%, OSP-10 90%, OSP-11 25%, OSP-13 55%, OSP-14 (December runs below 3.50 at 70%; centre about 3.1, 80% range 2.5–3.8). An unscored "pause by 12/31 ~10%" appears in the 12/04 block.

**FORWARD:**
- "12/07+ Palaemon · 12/10 Temryuk class · 12/11 C2 re-kill only if Temryuk falls away (else 2027-01-03) · 12/13 combination review · 12/17 C1 leg A · 12/18 GATE-001, OSP-11 · by 12/27 §5 re-read".
- Weekly Bloomberg 4-wk seaborne (3.8 to about 11/29).
- OWED-52 band re-derive (Will-gated).

**NEXUS-NAMED:** none.

**FLAGS:**
- **Stale against today.** The brief body is dated 12/07. "Temryuk ... Resolve by 12/10" and "12/10 Temryuk class" fall today and are not resolved in the brief. The 12/11 C2 re-kill turns on that. The YURI (12/10) and HAWK (12/09) sends to OSPREY are not reflected.
- **VIEW still says "Scores 5 / 5 / 3"** (dated 2026-10-29), and it says "the 11/6 block at the top governs". No 11/6 block exists at the top any more; the status line says 5/4/⚪1.
- **Out-of-date sends and waits:**
  - The SENDING row "Abu Dhabi 11/10–11 is the next test".
  - The WAITING row "Palaemon 2–9 Nov ~11/9+".
  - The WAITING row "independent capacity-offline aggregate ... after 9/8" says C1 5→4 is "UNREACHABLE without it", but the status line now cites S&P >60%. The 12/04 block calls this "C1 successor leg B readable, NOT MET".
- **Calibration text conflicts with itself:** "OSP-07 OPEN (10/29, 60%)", followed by "OSP-07 CONFIRMED 11/18".
- A stray "**" ends the status line (cosmetic).

### YURI

**HEADER:** "**As of:** 2026-12-10 ET, revised 10:47 ET after CATO's review (primary fetches 2026-12-10T14:31–14:36Z and 15:45Z ...) | STATUS commit: 9336776ae8". The pin is STALE by one commit.

**VIEW:**
- 🟡 **Score 3/5** (held 11/27, 11/29, 11/30, 12/03, 12/05 and 12/10).
- Working view: "selective response (Baltic signalling, state control of energy assets, room for US deals)". Alternative: "separate answers, no single plan shown".

**MOVED SINCE 12/08:**
- **Putin, «Итоги года» 10.12 (kremlin 81516, partial at fetch):**
  - "orders already given to civil agencies and the MoD; Kaliningrad's military component to be strengthened and 'means will be deployed there' (no system or unit named)".
  - This is the answer to the alleged Macron–Burnham transcript (Paris and London call it fake, secondary) and to Baltic ship and ferry attacks (Russian claims).
  - "a Russian state text saying the reinforcement was completed as that answer would move the Score to 4."
- **NEW YUR-011,** registered 13:14 ET on Will's WQ-888 A: "a specific system or unit publicly named as new Kaliningrad reinforcement, ordered or claimed complete, on five fixed channels by 31.03.2027, **45%** (draft 55% superseded)".
- **YUR-009 re-marked to 8% (was 15%) on 12/10.** It resolves on an energy/sea moratorium agreed by 12/31; 0 truce wording.
- **Back-to-2 clock:** "back to 2 after 14 days with no new on-record threat, **now earliest 24.12**". It was 18.12.
- **Указ №925 (07.12):** temporary state management of critical-infrastructure owners for ineffective anti-drone protection or failure to restore sites.
- **Gerasimov 09.12 (81503):** a Zaporizhzhia city operation is planned, with the suburbs in December. Odesa direction: 82 vessels and 156 port objects hit (state claims).
- Coca-Cola was spared external management at Trump's request (81516).
- Novak 10.12: product imports up; port capacity for them.
- MFA 09.12: Crimea defended "by all available means"; symmetric answer on reserves.
- Lavrov at the G20, Miami, 14 to 15.12.

**CROSS-DOMAIN / CALIBRATION:**
- **New sends, 12/10:**
  - HAWK: Baltic and NATO reaction, including its null.
  - OSPREY: objects, shipping, the Zaporizhzhia map.
  - BRENT: refiner takeover risk, import dependence.
  - TERRY: "YURI lane supports no implication on its own".
- **Waits:**
  - MFA/Kremlin: a named measure against the UK or France by 31.12 (about 25%, unscored).
  - №914 regulation.
  - A measure against Estonia.
  - A measure against Destinus or the Netherlands (30% by 31.12, unscored).
  - №302 acts.
- **Tensions:** "none open".
- **Uncertain:** administration of the 500 kt permission, the №686 code list, unpublished decrees, closed Kremlin meetings, the 2818-р bill.

**FORWARD:**
- WATCH: 12/18 Score clock; 12/31 YUR-009 grade.
- Lavrov at the G20 14–15.12.
- YUR-011 runs to 31.03.2027 (45%).
- YUR-009 8%.

**NEXUS-NAMED:** none.

**FLAGS:**
- **Back-to-2 clock: 24.12 or 18.12?** The status line says "now earliest 24.12". The WAITING row still says "silence to 18.12 drops it to 2". WATCH still has "2026-12-18 | Score back-to-2 clock (from the 04.12 MFA threat)". NEXT DECISION POINT says "the Score clock on 18.12".
- **12/10 items not updated in the lower sections.** The WATCH row for 12/10 «Итоги года» is unresolved there, though the status line reports it. YUR-011 is not in WATCH. The evidence line still marks the 12-05 record as "(current)".

### HAWK

**HEADER:** "**As of:** December 10, 2026, 10:25 EST (from `date`), HAWK session on Will's launch ..." and "**STATUS commit:** `7ad5160f5d` (12/10)". The pin is STALE by two commits; STATUS 88f9d388e at 18:16 ET is the "lapse about 20%" closeout.

**VIEW:**
- ELEVATED. "no measured net crude loss in either war; willingness UNMEASURED."
- Funding lapse about 20%. Ghawar 12 nights, "crude hubs cold". Jask UNCONFIRMED. Kaliningrad: dated null. Russia 5 / 4 / ⚪1. HAW-23..26 NOT MET.

**MOVED SINCE 12/08:**

How HAWK's lapse paths moved (all HAWK, unscored):

| As of | House bill | Package | Short patch | Lapse from Sat 12/12 | Iran limit in law by 12/19 | Lapse + memo signed + intel halted by 12/19 |
|---|---|---|---|---|---|---|
| 12/08 | — | — | — | about 35% | — | about 20% |
| 12/09 | 40% | 15% | 15% | 30% ("half over by Mon 12/14") | about 15% (blockade carved out about 70% if enacted) | about 15% (was 20%) |
| 12/10 09:27 (KB-616) | 57% | 2% | 6% | 35% ("about two-thirds over by Mon 12/14") | about 8% | about 17% |
| 12/10 10:25 (KB-620) | 72 | 2 | 6 | 20 ("about three-quarters over by Mon 12/14") | about 8% (unchanged) | about 9% (was 17%) |

- **12/10 10:25 (KB-620):** the cut followed ORACLE's prices, Kalshi 12 (state at 10:00 AM Sat) and Polymarket 13.5 (begun by 11:59 PM Sat), "both down from 31-34 at midday 12/09 on the same news HAWK read upward". "HAWK names no fact the venues lack." Packet to TERRY.
- **12/10 (KB-616):** Senate roll call 300, 5:48 PM ET 12/09: cloture on the Senate package (H.R. 2913) REJECTED 45-50 (senate.gov). Democrats wanted an Iran offensive-strike funding bar. Thune put up the House's clean stopgap (H.R. 1520 message), filled the tree and filed cloture; it ripens Fri 12/11, with up to 30 post-cloture hours unless consent.
- **12/09 (KB-607..609, -614):** the House passed a clean stopgap to March 19, 2027, 344-74. The text carries no Iran or Ukraine provision. The Hegseth draft is public and unsigned. OSPREY is cited: "a halt thins refinery strikes (55% no refinery-class row 12/12-12/25 vs 25%)". Packets to TERRY and ORACLE.
- **12/10 (KB-621):** reaction slot for Putin's Kaliningrad order. "no Lithuanian, Polish, Baltic, German or NATO official reaction found about 10:30 ET (dated null)". The UK-France "a new low for the Kremlin" statement is undated. The Lithuanian two-route transit limit is UNVERIFIED. No EURMIL band move.
- **12/09 (KB-606, D:L1563, WQ-862 A):** the VEN-01 volume limb was re-cut to "exports falling below 1.0M barrels a day with a stated sanctions or enforcement cause". GREEN held. November's 969 kb/d is kept as a false alarm under the old wording.
- **12/08 (KB-594, -600):** unsigned draft Hegseth memo (WSJ first, 12/07). "Given lapse AND signature: Ukraine leg MATERIAL to the cross-war oil read (weaker Ukrainian refinery strikes, faster Russian refining recovery: bearish for diesel, not crude; decoupling firmer); Europe leg NO BAND EVENT on EURMIL-01." Signed within 48 h of a lapse about 80%.
- **12/08 dormant re-sweeps (KB-597..599):**
  - VEN GREEN (OFAC: no narrowing).
  - TWN YELLOW (Taipower reserve minimum 10.33% on 11/01, latest 21.27% on 12/07).
  - CODIF ORANGE (polysilicon S232 implemented 12/04 without collection evidence; USTR S301 excess-capacity actions PROPOSED 12/03; Iranian toll bill awaiting the Majlis floor).
  - Next backstop 2027-01-22.
- **Dropped from the status line:** "decoupling HOLDS, held at about 70% to about 12/10" (it was in the baseline status). It now survives only in the 12/05 row.

**CROSS-DOMAIN / CALIBRATION:**
- **Consumers:** TERRY, ORACLE, PROME, OSPREY, HENRY, BRENT, HANS, CARL, ZHAO, SAM, VULCAN, YURI.
- **Limitations stated:**
  - "Premium over venues is the unagreed post-cloture time only."
  - "Senate text not public; roll numbers not read; the troop scale is one anonymous official."
  - "Size of the strike brake UNMEASURED."
  - War-risk aggregate: all five legs STALE; premium response "UNMEASURED, not absent".
- **Test of the lapse call:** "ORACLE Fri 12/11 09:05 ET, Saturday outcome".

**FORWARD:**
- Fri 12/11 cloture vote; midnight Fri 12/11 lapse.
- 12/19 Iran-limit and memo legs.
- Kaliningrad reaction re-check Fri 12/11.
- Ghawar unscored to about 12/14: "decay with no stated crude volume 65%, gas-side disclosure 25%, stated crude cut 10%".
- Japan November trade about 12/17.
- FLOW-21 Q4 prints Jan–Feb 2027.
- Next backstop 2027-01-22.

**NEXUS-NAMED:** none.

**FLAGS:**
- **Due 12/10 and ungraded:** "Decoupling held about 70% to 12/10" (12/05 row) and "Decoupling to about 12/10 about 70%" (12/04 row).
- **Adopted 12/01 odds now resolved by events, not graded:** "BRENT still elevated past 12/8 about 15%". Night 12 was elevated, so this resolved YES on the fact.
- **The C3 row is stale against OSPREY:** "C1 leg A earliest 12/12; C2 re-kill 12/11, step-down on a second 3.9 print". OSPREY has C1 leg A at 12/17 and C2 already stepped down 12/05 (dated 11/25). HAWK's own status line uses 5/4/⚪1, so the status line and the table row disagree.
- **Two dates for the USTR S301 excess-capacity action:** the 11/20 row says "proposal 11/25"; the 12/08 row says "PROPOSED 12/03". UNCLEAR whether these are two actions.
- **12/09 → 12/10 lapse arithmetic:** the 12/09 row has "lapse 30%", while the 12/08 row and the 09:27 figure have 35%. The composite went 20 → 15 → 17 → 9. The rise from 15 to 17 in KB-616 is not explained.

### ORACLE

**HEADER:** "**As of:** **2026-12-10T15:15Z gate read** (Thu 10:15 ET routine ...) plus live re-reads 15:04Z to 15:17Z. Folded 2026-12-10 10:20 ET (`date`) (PROME-spawned session prome-82, D:L1566) | **STATUS commit:** ae4e70d06e".

**VIEW:**
- 🔴. November CPI printed 3.7, on the crowd's mode.
- January hike odds about 72 on both venues (futures 78), above TERRY's 65 line on every reading.
- Shutdown odds for Sat 12/12 fell to 12–13.5. The Nvidia 10-Q was filed inside its extension.

**MOVED SINCE 12/08:**
- **January FOMC (KB-ORC-221):**
  - Kalshi `KXFEDDECISION-27JAN`: H25 **72** (0.72/0.74, OI 368.5K) / H0 25 / H26 3.
  - Polymarket: hike 25 **72.5** (0.72/0.73, liq $165.6K) / hold 25.5 / +50 1.25 (10:15 ET).
  - Before the 08:30 ET print: 67 / 66.5.
  - Futures ZQF27+ZQG27: +19.5bp (78%) at 10:05 ET; +18.4bp (73%) at 08:29 ET. These are Yahoo last trades, not settlements; "a size of move, not odds".
  - "A soft core print (+0.245% m/m) moved hike odds UP; claims printed the same minute; not attributed."
  - "TERRY's card line (above 65 ...) is crossed on BOTH venues on every reading. No January gate is encoded."
  - Baseline 12/07: Polymarket 54.5, Kalshi 56, futures +17.1bp.
- **November CPI (KB-ORC-223):** 3.677% y/y NSA → 3.7 (BLS API index levels). Kalshi `KXCPIYOY-26NOV` finalized 3.7; mode 3.7 at 38; book balanced 31 above / 31 below. "combo:print-miss-direction: no miss (n=4, no direction)."
- **Shutdown (KB-ORC-222):** Kalshi `KXGOVTSHUTDOWN-26DEC12` 12 (OI 1.58M; tests 10:00 AM ET Sat 12/12); Polymarket by 12/12 13.5 (liq $63.4K); by 12/31 15.5. Fell 16:00 to 22:00 ET 12/09 after the 45-50 vote. Baseline: Polymarket 19.5 / Kalshi 20 (12/04).
- **Nvidia (KB-ORC-224):** 10-Q accepted 16:41:29 ET 12/09, inside the NT 10-Q window.
- **AI downturn:** 38.8 (Watch; 30.2 → 38.75 on about $1.0K, NVDA −3.1% intraday). Baseline 12/07: 34.3.
- **December FOMC (KB-ORC-220):** decided 12/09, "hike to 4 to 4-1/4, 2027 median dot 4.625". GATE-ORC-12 retired by event.
- **EFFR for 12/10 vs IORB 4.15:** PENDING to 12/11 (KB-ORC-225).
- **Iran strike odds:** "A US strike on Iran's land through 12/31 fell from about 82 to about 49 in 48h (12/09), the second 20 to 30 point round trip in a week; invasion 3.35; oil tail 2.3." Baseline 12/07: about 41 by 12/15, 70 by 12/31, invasion 4.05, oil tail 3.9.
- **Other prices:** no-strike through-12/15 PM 68.0 (12/10), was 59.0 (12/07). BoJ PM 98.7 (12/09), was 98.5.
- **Tensions:** the HEN-63 tension was removed. New tensions: ORACLE ↔ HAWK/RED on the shutdown, and ORACLE ↔ TERRY/LIQUID/HENRY on futures vs venues. The RED recession tension gained "2026 crowd inside RED's 2 to 8% (12/08)".

**CROSS-DOMAIN / CALIBRATION:**
1. HAWK's 35% vs venues 12–13.5; RED packet 12/10.
2. Strike odds "swing on small flow" (BRENT, HAWK, FALCON, RED).
3. Futures 78 vs venues 72–72.5. "HENRY's 12/10 figure 0.42 (discretionary; as recorded in PROME DOCKET line 1560 from HENRY's 12/10 memo, not read at HENRY's file here) sits about 30 points under the venues."
4. REGINALD/CORAL: bank-failure calibration.
5. BOND/TERRY: 10Y resolution basis.
6. RED: recession definitions.

Not measured: effective-rate drift, risk premium, venue friction.

**FORWARD:**

| Date | Item |
|---|---|
| Fri 12/11 about 09:00 ET | EFFR for 12/10 |
| Fri 12/11 – Sat 12/12 | Lapse (Kalshi 12 / Polymarket 13.5) |
| 12/15 | No-strike date (Polymarket 68.0); Kalshi gap-fill re-check |
| 12/17–18 | BoJ (Polymarket 98.7) |
| 12/31 | Bank-failure relist, AI downturn, BTC, NEH, war/invade, pause and no-strike legs |
| 1/27/27 | FOMC (Kalshi 72 / Polymarket 72.5 / futures 78); "→ TERRY (WQ-870 rework)" |

**NEXUS-NAMED:** none.

**FLAGS:**
- **The HAWK figure in tension 1 is stale.** ORACLE says "HAWK unscored 35" and "21 to 23 points", folded 10:20 ET. HAWK cut to about 20% at 10:25 ET because of ORACLE's packet, so the gap is now about 6.5–8 points.
- **UNCLEAR: "the crowd's 21.5".** Tension 2 says "FALCON's unscored 12/07 view (about 20% by 12/15) is now near the crowd's 21.5". The forward table shows Polymarket no-strike through 12/15 at 68.0, which would imply a strike at about 32 by 12/15 if read like the 12/07 ladder. Also, FALCON's own latest view (12/08) is about 15% to 12/15, not 20%.
- The HENRY 0.42 figure is second-hand, from PROME's DOCKET, and is labelled as such.

### ISHM

**HEADER:** "**As of:** 2026-12-08 11:19 ET | STATUS commit: `81b81ed983`".

**VIEW:**
- 🟡. "Factory upturn real but narrow, cooling at the margin and looking supply-constrained."
- ISM November 55.4: orders 56.9, output 54.8. Equipment spending is real, "much of it imported"; durability unproved.

**MOVED SINCE 12/08:**
- **FT-900 October** (BEA 26-53 / CB 26-196, PRIMARY-VERIFIED at the workbook, read 11:13 ET 12/08):
  - Imports of computers plus accessories $80.720B, +11.08% m/m (accessories +22.0%, computers +3.0%).
  - September revised to $72.668B.
  - 25.2% above the Q3 monthly average; +141% y/y.
  - Real capital-goods imports +6.75% m/m. Vietnam and Taiwan led goods imports.
- J1 contraction warning NOT-MET, unchanged. "Q4 imports exceed Q3 unless November-December average below $56.35B."
- "Census and BEA rows after December 11 are CONDITIONAL on federal funding."
- New wait: FT-900 November on January 7, 2027 (CONDITIONAL); the Q3 monthly average is $64.5B.
- The forward rows for December 23 and January 7 are now marked CONDITIONAL.
- "No score, band, rail or prediction changed." Scores 18/35 raw, shared-root 13/25.

**CROSS-DOMAIN / CALIBRATION:**
- **Sends 12/08:** to VULCAN, "Vietnam/Taiwan routing as a check for the Nvidia 10-Q", verdict VULCAN's. To TERRY, "supports no ISHM industrial-cycle investment implication". Memo to PROME.
- **Tension:** "strong equipment spending can coexist with weak domestic equipment output and with LIQUID credit/funding stress".
- **Uncertain:** "whether order strength is end demand or buyers locking in stock and prices; how much of the spending-versus-output gap is imports versus price".
- **RED counter-frame:** the data also fit tariff-inflated prices.

**FORWARD:**

| Date | Item |
|---|---|
| Dec 14 | Cass November |
| Dec 16 | G.17 November |
| Dec 17 (modelled) | ACT/FTR finals |
| Dec 23 | Durables advance + BEA Q3 third estimate (CONDITIONAL) |
| Jan 5, 2027 | ISM December; R1 grade |
| Jan 7, 2027 | FT-900 / M3 (CONDITIONAL) |
| Feb 18, 2027 | Deere |

R1 desk view, unregistered: "real about 12%, borrowed about 2%, neither about 86%".

**NEXUS-NAMED:** none.

**FLAGS:**
- Internal arithmetic checks out: $80.720B / 1.252 ≈ $64.47B, matching the "$64.5B" Q3 average; (3 × 64.47 − 80.72) / 2 ≈ 56.35.
- The status line does not mention FT-900 (cosmetic).
- The brief is dated 12/08, so it is silent on the 12/09 Nvidia 10-Q that its own VULCAN send references, and on 12/10 CPI. The "Evidence" line does not list the 12/08 record (it lists December 4 back).

### AEOLUS

**HEADER:** "**Last writeback: 2026-12-10 17:0x ET (five domain dossier refreshes: ONI/RONI SON, AEO-17 view ~15%, Kilauea S-5 met log-only; KB-391…395; folded with STATUS.)** Prior: 2026-12-10 16:0x ET". There is no STATUS hash in the brief; the pin checker reports OK-SAME-COMMIT 89a5b209e.

**VIEW:**
- Composite **13/30** (was 14/30).
- C6 Colorado 🔴 4: "the cut starts 1/1 signed or not; power is the dated consequence".
- C5 cut to 2. "Nothing here is a trade."

**MOVED SINCE 12/08:**
- **C5 cut from 3 to 2 on 12/10 (judgment, KB-378).** Headline: "MISSISSIPPI FALL DID NOT COME".
  - Memphis rose 8 days to **+11.08 [17Z 12/10]** from −5.79 [21Z 11/27].
  - NWPS forecast (15:41Z 12/10): crest 15.4 on 12/14, then +0.9 by 12/24. The baseline forecast was a crest of 11.8 on 12/13, then −4.4 on 1/02/27.
  - St. Louis barge **506.6% = $20.21/t [wk 12/08]** (519.6 / $20.73 [wk 11/24]; same week 2025: 453.6).
  - Kaub 76.29 [12/09] "turning up"; Duisburg 235.34.
  - Returns to 3 "on an observed Memphis fall toward −5 with barge rates turning up, or a Rhine relapse".
- **Panama, ACP A-44 (12/02):** cuts draft from 50.0 to 49.0 ft effective 12/27. Gatún 86.58 ft [12/09]. "ACP is cutting ahead of the lake." AEO-12 (draft ≤47.0 ft Jan–Apr 2027) registered 55%; unscored view **~65%** (KB-387). Routed to CARL and TERRY 12/10.
- **C6, MWD:** "MWD's board voted 12/08 to contribute 818,000 af over 2027–28, contingent on the Lower Basin agreement's terms". MWD 409,000 + CVWD 31,000 af/yr = CA's 440,000 (MWD release dated 12/09, KB-371). "Red (unexecuted at 1/1/27) ~65% unscored (was ~75%)." Deal unsigned [12/10].
- **ENSO:**
  - ONI SON +2.73 (record SON); RONI SON +2.15 (CPC files 12/03).
  - CPC 12/10 historic (RONI ≥2.5) NDJ "1 in 4" (was ~60% on 11/12).
  - AEO-17 (RONI OND ≥2.50, 40% registered): unscored ~15% (KB-392); "AEO-17 frozen at 40%".
  - Weekly Niño-3.4 +3.5 [02DEC]; November monthly +3.20 ("first dip").
- **Vortex:** strong, 10 hPa 60N +34.98 [12/10 00Z] (KB-386); was +23.22 [11/23].
- **Kilauea:** WATCH/ORANGE since 12/08, S-5 met, log only (KB-391).
- **AEO-14 (AO) graded MISS 12/10 (KB-370).**
- **12/10 items closed:** WASDE NOT FIRED (SA corn −8.65%, Aus wheat −5.98%, unchanged; KB-377). *Nevada v. Burgum* federal answer: "no report found by search, not docket-verified" (KB-379).
- **St. Johns update [22:15Z 12/10, WALTER relay, KB-396]:** Sanford 8.72, Astor 4.08, Cocoa 17.15 (under its 17.2 line).
- AEO-18 MWD vote grade is due 12/11; "its Legistar instrument is stopped since 12/10; question with PROME".

**CROSS-DOMAIN / CALIBRATION:**
- St. Johns: "one figure with CORAL". Hoover capacity routed to WATT.
- Ownership: CORAL holds El Niño's effect on Florida; food-CPI routes to CARL.
- **Roots, separate:** C5-Rhine; C5-Mississippi (shared with C2); the ENSO cluster (C1/C2/C3/C5-Panama/C6); coastal.
- "The Hoover consequence does not depend on the signature; the water split does. Count them as one C6 root, two legs."

**FORWARD:**

| Date | Item |
|---|---|
| 12/11 | AEO-18 grade |
| 12/13 | St. Johns major stage through 12/13; Cocoa back to 17.2 about 12/11 |
| 12/14 | Memphis crest 15.4 |
| ~mid-Dec | December 24-Month Study |
| 12/17 | CPC seasonal |
| by 12/22 | West Coast residual re-read |
| 12/23–25 | King tides (SoCal/Arena Cove record ~60%, SF ~20%, unscored) |
| 12/27 | Panama 49.0 ft effective |
| 1/1/27 | Colorado deal deadline |
| 1/20/27 | AEO-17 NO-VERDICT date |

**NEXUS-NAMED:** the heading "## WHAT NEXUS/PROME SHOULD KNOW" (its content is summarised above).

**FLAGS:**
- **The C5 Rhine line still opens "Kaub now falling, 177.6 [11/28], 152 ... 11/29"** but ends "Kaub 76.29 [12/09] turning up". 76.29 is below the 77 cm low-water-ended line (WQ-741 A). The brief does not say whether that is a relapse watch. UNCLEAR.
- **C3 snapshot "vortex rebuilt"** vs the body "Vortex strong +34.98".
- **C2 line "next grade 12/10 WASDE"** is stale; WASDE is graded in WAITING-FOR.
- The C4/Florida body still carries "Cocoa 18.58 ft [11/23]"-era text. The newest figures are only in WAITING-FOR.

### WATT

**HEADER:** "**As of:** ... EIA-930 demand to 21Z December 9; emergency postings board read 17:17 ET December 9 ...; Nvidia 10-Q read at the SEC and PJM Inside Lines read about 17:18 ET December 9 ... **STATUS commit d992941bb4.**"

**VIEW:**
- P1/P2/P3/P4 = 3/5/4/2, composite 14/20, unchanged December 9.
- The P1 price tape has been UNKNOWN since November 14 11:00 EPT: PJM Data Miner 2 refuses the key (HTTP 401) since November 16, still at 17:17 ET December 9 (WILL_QUEUE 695).

**MOVED SINCE 12/08:**
- **Nvidia 10-Q (December 9) power wording [KB243/244]:** "neocloud 'challenges securing land and power' matches as TIMING".
  - PORTS, Pike County, Ohio: Nvidia's $105.0B guarantee, about 4.25 GW IT, first phase "originally scheduled for fiscal year 2029". It holds a PJM study agreement only, 0 transmission rights, 10,370 MW requested (KB153).
  - Nebius Vineland NJ waits on its own power; CoreWeave 393 MW undelivered.
  - Contrary evidence: AEP Ohio 17,861 MW contracted (February 13), AEP 84 GW by 2031, ERCOT moving to energize about 5 GW (titles).
  - "Not falling demand; no named PJM cancellation. Slower energization keeps PJM capacity tight longer (P2) and delays neocloud revenue."
  - TERRY packet a1ad8ce878 (no card). Underpinned by acc 0001045810-26-000101.
- **2029/30 BRA: "bidding OPENED December 9 on schedule"** (PJM Inside Lines, read December 9; results December 22 after 16:00 ET) [KB244]. This replaces "unscored about 80% (was 85%) bidding opens December 9 on schedule".
- **WATT-13** NOT GRADED again December 9 (KB246); inbox 6 of 6 (KB245); no score moved.
- The emergency postings board had "one local warning, no emergency class" at 17:17 ET December 9.

**CROSS-DOMAIN / CALIBRATION:**
- **Sends:** Nvidia read to VULCAN, HENRY, BROCK, TERRY and PROME. The standing rows include the Hoover sizing to AEOLUS ("about 982 MW lost June–August 2027 ... about 1.1% of holders' combined Western summer peaks, largest bite LADWP ~235 MW") and the Section 301 sizing.
- **Odds:** WATT-14 clear at cap 88%; WATT-15 shortfall above 6,831 MW 45%; WATT-16 55%.
- **Unknowns:** SoftBank load direction, Eaton backlog dollars, the ER26-3515 rehearing ask, the amended RBP docket, the November 1 run cause, the active queue total, hedge shares, NG=F roll/Appalachian basis, private project rights.

**FORWARD:**

| Date | Item |
|---|---|
| Dec 10 | ERCOT Batch Zero reports |
| Dec 10 | OPSB Ohio gas-plant hearing (SoftBank / PORTS-Pike) |
| Dec 14 | ER24-2045 compliance arithmetic |
| Dec 15 | BRA window closes |
| Dec 16 | EL26-67 answers |
| Dec 17 | PUCT |
| Dec 18 | PJM LAS; WATT-16 grade |
| Dec 22 | BRA results |
| Dec 24 | EO 14421 clock |
| Dec 31 | WATT-14/15/17; Wagner order ends |
| Jan 5 / Jan 25, 2027 | S301 comments / hearing |
| Jan 10/11, 2027 | B1 T1 |
| Feb 18, 2027 | Eddystone order ends |

**NEXUS-NAMED:** NEXUS appears only as a recipient in the To column of nine SENDING rows (for example "HENRY / VULCAN / TERRY / PROME / NEXUS", "PROME / NEXUS / WALTER"). No sentence addresses NEXUS directly.

**FLAGS:**
- **Two items dated today are unreported:** ERCOT Batch Zero (December 10) and the OPSB hearing (December 10). The brief was folded 12/09.
- **WATT-16 resolvability risk.** WATT-16 (window November 6–December 15, graded December 18) needs "Verified feed; pull inside 49-day measured retention", but DM2 has refused the key since November 16. The brief does not say whether WATT-16 can be graded if the key stays dead. This looks like a resolver-existence question for NEXUS BOOT 0b-type review (judgement: UNCLEAR).
- The status line says the P1 tape is UNKNOWN since November 14, yet P1 is held at 3 on that basis. The brief discloses this.

### MIDAS

**NO CHANGE since baseline** (diff empty; last brief commit d696438582, 2026-12-05 23:44 ET).

**HEADER:** "**December 5, 22:03 ET (rulings WQ-854 B and WQ-839 A encoded 23:43 ET) — current read for peers (... Friday 12/04 closes, vendor daily bars, MIRROR unless marked, not exchange settles ...)**". There is no STATUS hash in the text; the pin checker reports OK-SAME-COMMIT d69643858.

**VIEW:**
- Scores M1 2 · M2 4 · I1 1 · I2 4 = 11/20. One shared root (silver 10/14 and palladium 10/22), "so the two 4s are not independent".
- Gold: GCG27 $3,783.30, below the $4,050 flip line; real 10Y 2.90% (12/04).
- The 11/20 → 12/11 rail is estimated to pass Fri 12/11 ("about 85 to 90%, not registered") unless GLD falls about 7% or the real 10Y falls 13 bp or more.
- Other figures: silver SLV d200 −30.04%; GSR 82.35. Copper HGH27 $5.66, −16.52% over three months, ORANGE; LME 343,825 t. PPLT −22.86%, PALL −26.45%.
- For BOND/LIQUID/HENRY/RED: "gold rose 3.7% in a week in which real yields rose 11 bp". For TERRY: "no trade signal; the 12/11 rail is the date to watch."

**FORWARD:** the rail on Fri 12/11; COT as-of 12/08 on 12/11.

**NEXUS-NAMED:** none.

**FLAGS:**
- **Past-dated waits still open:** "Fed 12/09; theme reviews 12/07". The Fed decided 12/09 (ORACLE: a hike to 4–4¼). All prices are 12/04 closes. The 12/11 rail falls tomorrow, the same day as the funding deadline; CFTC COT is due 12/11, before any lapse.

---

### CROSS-BRIEF

**1. Figures and events cited by two or more briefs:**

| Topic | Values by desk |
|---|---|
| Ghawar flaring | BRENT: night 12 (UTC 12/09), whole field 1,824.7 MW, 12 unbroken nights, record run, earliest settle Sat 12/12. HAWK status: "Ghawar 12 elevated nights, rising (BRENT)". HAWK 12/05 row: 8 nights, 1,926.3 MW. FALCON WATCH: still "nights 5-7". All trace to BRENT's FIRMS count. |
| Brent price | BRENT: BZG27 90.35 at 09:05 ET 12/10, vendor intraday. FALCON: BZ=F 89.74 at 11:18 ET 12/08 (generic front month). HAWK: Brent Feb 90.12 at 10:35 ET 12/04. MIDAS and ORACLE: none. |
| Funding lapse | HAWK about 20% (12/10 10:25). ORACLE: Kalshi 12 / Polymarket 13.5 (12/10), by 12/31 15.5. Conditional-data notes: BRENT (EIA and CFTC from 12/12), ISHM (Census and BEA after 12/11), FALCON (statements dated 12/12+). |
| US strike on Iranian land | FALCON 12/08: about 15% to 12/15, citing "ORACLE priced about 32.5%, 12/08". ORACLE 12/10: through-12/31 strike fell about 82 → 49; no-strike through 12/15 at 68.0; "FALCON's ... about 20% by 12/15 ... near the crowd's 21.5". |
| Russia scores | OSPREY 5 / 4 / ⚪1 (12/05) = HAWK status 5 / 4 / ⚪1. HAWK's C3 table row still uses pre-12/05 C2 and C1 dates. |
| Kaliningrad 10.12 | YURI: order, "means will be deployed", YUR-011 at 45%. HAWK: dated null reaction about 10:30 ET 12/10. OSPREY: not yet reflected (brief dated 12/07). |
| Nvidia 10-Q | ORACLE: accepted 16:41:29 ET 12/09; AI-downturn market 38.8; NVDA −3.1% intraday. WATT: read at SEC 12/09, power wording = timing. ISHM: FT-900 routing sent to VULCAN "as a check for the Nvidia 10-Q". |
| Hoover 2027 | AEOLUS: about 309 MW May–Sep 2027 vs about 1,300 MW summer 2026 (KB-280/281). WATT: about 982 MW lost June–August 2027, sized from AEOLUS KB-281. One source. |
| Section 301 | ISHM and WATT: comments January 5, hearing from January 25. HAWK: "proposal 11/25" in the 11/20 row and "PROPOSED 12/03" in the 12/08 row. |
| MOFCOM No. 59 | HAWK and WATT: 46号 clause 2 to 2027-01-27. They agree. |
| Hegseth memo / Ukraine intelligence | HAWK: OSPREY "55% no refinery-class row 12/12-12/25 vs 25%". OSPREY's brief does not carry it. |
| Russian product imports | YURI: Novak 10.12, imports up. OSPREY 12/02: fuel imports at the most since 2006 (Vortexa about 106 kb/d). Separate sources. |

**2. Disagreements:**
- **Shutdown gap.** ORACLE says HAWK is at 35, a 21–23 point gap. HAWK is now at 20, about 7 points from the venues.
- **FALCON's strike view.** ORACLE cites about 20% by 12/15. FALCON's latest is about 15% to 12/15, and FALCON cites ORACLE at 32.5% (12/08).
- **ORACLE's own numbers.** "crowd's 21.5" sits against a no-strike 12/15 price of 68.0. UNCLEAR.
- **HAWK vs OSPREY on calendar.** HAWK's C3 row has "C1 leg A earliest 12/12; C2 re-kill 12/11, step-down on a second 3.9 print". OSPREY has C1 leg A at 12/17 and C2 stepped down 12/05 (dated 11/25), with re-kill 12/11 only if Temryuk falls away.
- **Ghawar forward views.** HAWK's decay view (65% to about 12/14), its decoupling view (70% to 12/10), FALCON's "back to baseline about 70%" (to 12/08), and HAWK's adopted "BRENT still elevated past 12/8 about 15%" all point to decay. BRENT reports night 12 as the Uthmaniyah episode high, "up three nights running".

**3. Threads that two briefs hint at but neither names:**
- **Diesel and products.** HAWK says a lapse plus a signed memo is "bearish for diesel, not crude" (fewer Ukrainian strikes). YURI reports Russian product imports up and Указ №925 takeovers of non-restored sites. OSPREY reports more than 60% of refining offline and diesel exports about 4.5 Mt short. BRENT's thesis is that product scarcity outlasts crude recovery. No brief ties the 12/11 lapse to the Russian product balance and BRENT's distillate line.
- **One deadline for many grades.** The 12/11 funding deadline gates data at BRENT (EIA, CFTC), ISHM (Census, BEA) and FALCON (US statements). It is the same day as MIDAS's 12/11 rail and COT. FALCON's FAL-09 span ends 12/12. No brief names the deadline as a common clock for several grades.
- **Saudi gas, not crude.** HAWK reads Ghawar as a gas-processing outage. FALCON logs Houthi hits on a south-west gas plant (12/01) and an LPG station (12/08), and claims on Shedgum, Uthmaniyah and Hawiyah gas plants. BRENT calls it a "gas-side upset". The Saudi gas and NGL consequence has no owner named in any of these briefs.
- **No live war-risk price.** FALCON's war-risk legs have been CANNOT-FIRE since October quotes (12/10), and HAWK's war-risk aggregate has all five legs STALE (12/01). Both say the premium is unmeasured; neither names that the fleet has no live war-risk price instrument at all.

**4. One shared source counted on several surfaces:**
- **Ghawar heat.** It appears at BRENT, HAWK and FALCON, and is one FIRMS count by BRENT.
- **Hoover MW.** It appears at AEOLUS and WATT, and is one Reclamation 24-Month Study (KB-AEO-281).
- **Jask.** FALCON's UNCONFIRMED verdict is relayed by HAWK.
- **Kalshi/Polymarket lapse odds.** They are ORACLE's read, which HAWK adopted, so HAWK's 20% is no longer an independent view; HAWK says "HAWK names no fact the venues lack".
- **US-strike-on-Iran odds.** These are ORACLE's venue reads cited by FALCON, and FALCON's view cited back by ORACLE: a circular citation pair.
- **Section 301 dates.** They appear at ISHM, WATT and HAWK, and trace to one USTR proposal; per ISHM, it is "CARL's".
