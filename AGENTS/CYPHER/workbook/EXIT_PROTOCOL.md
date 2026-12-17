# CYPHER — EXIT PROTOCOL (dated kill rail)

**Kill rail re-derived: 2026-10-22** (by CYPHER at its first live session, 22:39 ET; supersedes the DAEDALUS build draft of the same date)

Two rails. **R0** asks whether the desk should exist, and is unusual here because a named cheaper alternative exists. **R1** asks, per wave, whether the wave stays mechanical or becomes systemic. At build there is a strong prior and no thesis. This file says so rather than inventing one.

## R0 — the desk's premise (scheduled review)

| Field | Content |
|---|---|
| Premise | A dedicated event owner changes consequence-owner judgments sooner or more correctly than DEWEY's alternative: the 9-row checklist run as a WALTER watch, with a desk only if a row fires (REQ-008 closing section) |
| Review date | **2026-12-17** (eight weeks after build; after the MOVEit +14-day anchor 11/04 and the 20-trading-day anchor 11/18) |
| Instrument (positive) | At the consequence owners' own artifacts — REGINALD · GIBBS · SHADE · VULCAN · LIQUID · HENRY STATUS, KB, board_log, predictions: a judgment, threshold, prediction or tag that **cites a CYPHER incident or watch row** and moved because of it. Healthy reading = ≥1 such cite. A packet merely moved to `processed/` is NOT consumption (Class 11: `CONSUMED` ≠ `ENCODE-CONFIRMED`) |
| Second instrument | Count of watch rows CYPHER moved to `FIRED` or `NOT-FIRED` **before** WALTER's routing carried the same fact. Zero means the desk added no speed over the watch it replaced |
| If both are 0 | DAEDALUS + PROME **recommend** to Will folding back to DEWEY's WALTER-watch form. **Never automatic** — dormancy is a ROSTER change (Will's) and a registration event (REGISTRATION_CHECKLIST § Dormancy) |
| If ≥1 | Continue. Record the cites here |
| Base rate | None for the desk — first cycle. For waves: 0 of 5 past waves were systemic for banks (KB-CYP-001). A quiet first cycle is therefore the EXPECTED outcome and does not by itself fail R0 |

**R0 RESULT, 2026-12-17: CONTINUE** (run on its review date by CYPHER, PROME D:L1396; the rule above is unchanged). Full tables, both desks' counts with file and line: `research/2026-12-17_r0-and-due-rows/RECORD.md` §1.

| Instrument | Result |
|---|---|
| Cites that moved a judgment | **1:** REGINALD ML-REG-399 (`AGENTS/REGINALD/workbook/KB.tsv:466`) cites CYB-INC-127 and corrected an input of ML-REG-397. Shared with WALTER SIG-W-20261211-018. GIBBS KB-GIB-025 and HENRY ML-HEN-232 cite my rows but are grades, not moves. DAEDALUS (12/16) also reaches at least one, by a longer chain (ML-REG-416, TERRY's voided KRE card) that I do not claim |
| Watch rows moved before WALTER | **1 clear:** WAVE-2026-10 row 2, f76f7ef9b5 at 22:55 ET against 72a1d9e9c1 at 23:26 ET, 10/26 |
| Against the premise | Both counts are thin. WALTER was first on Huntington and on the NemesIIS breaches; VX-CYP-02 was held wrongly from 12/11 to 12/17 |
| Next R0 date | None is written in this rule. PROME and Will decide whether there is one |

## R1 — WAVE-2026-10 (PHP2Shell / "Black October"): mechanical or systemic? (per wave)

| Field | Content |
|---|---|
| State 2026-10-22 (CYPHER) | **OPEN QUESTION — prior: mechanical.** Closest precedent is Log4Shell (ubiquitous open-source flaw; attempts in the millions per Cloudflare; no named successful compromise at 2026-10-22). It shares MOVEit's one dangerous feature, exploitation before disclosure (AWS MadPot 10/17 vs disclosure 10/21), and the Dutch NCSC is investigating "first signals of successful misuse" (primary, 10/22 16:01 CEST). Composite 21/40 raw, 15/40 shared-root-adjusted (`VX.tsv`) |
| Instrument | `ESCALATION_WATCH.tsv` rows 1–9 for WAVE-2026-10; each row's own healthy reading |
| Flip toward MOVEit (systemic-for-vendors shape) | **Fires when** escalation row 1 or row 3 moves from NOT-FIRED to FIRED on or before **2026-11-20** (disclosure +30 days): a named organisation's successful PHP2Shell compromise confirmed by the victim, an incident-response report, a national CERT, or a leak-site claim the victim does not deny. Instrument: rows 1 and 3, re-checked at least every 7 days (boot.py leg 4 enforces the clock). Window check: MOVEit satisfied it at +14 days (KB-CYP-004); Log4Shell did not (no named mass compromise at +30). **Consequence:** R1 state becomes SYSTEMIC-WATCH; P1 packets to REGINALD, GIBBS, SHADE, PROME the same session |
| Flip toward Log4Shell (loud and small) | **Fires when**, at **2026-11-20**, rows 1, 3 and 4 are all still NOT-FIRED (the state it fires FROM is their 2026-10-22 NOT-FIRED), each with a dated re-check inside 2026-11-13..2026-11-20 at its named instrument (row 1 national CERT and IR primaries; row 3 victim and vendor statements; row 4 EDGAR Item 1.05 via boot.py leg 8). A search outside that window is NO-VERDICT, not a pass. Window check: Log4Shell (disclosed 2021-12-09) satisfies it at 2022-01-08; MOVEit fails it, so the test discriminates. **Consequence:** R1 state becomes MECHANICAL (Log4Shell-shaped); rows stay open, nothing is closed by it — MOVEit's list grew 13+ months and SolarWinds' victims surfaced at +66 days, so a row 1 FIRE after 11/20 still flips the stance back |
| Kill (wave) | A wave closes when every row is `STOOD-DOWN` with a dated reason. Closing a wave does not touch R0 |
| ⚠️ Conjunction warning | "Rows 1, 3, 4 all NOT-FIRED for N days" is a multi-channel quiet-period conjunction — the highest-risk kill shape (blueprint §4). It must state the state it fires FROM and name one historical window that would have satisfied it (Log4Shell's) before it is used to close a wave |

## R1 context note — 2026-10-23 (not a re-derivation; the flips above are unchanged)

- **Chokepoint map built** (`workbook/CHOKEPOINTS.tsv`): today's threats touch the EDGES of US finance's shared suppliers (perimeter appliances, the MSP layer, file-transfer products), not a core processor or market utility.
- **The MOVEit-shaped node now has a name: Kiteworks** (file transfer), confirmed AFFECTED by PHP2Shell (own advisory 10/22), no exploitation statement. A Kiteworks victim confirmed by the victim, an IR report or a CERT would satisfy the toward-MOVEit flip through row 1 (any named PHP2Shell compromise). Check 2026-11-06.
- **Not a flip input:** CYP-03/04 (registered 10/23) grade the map's deductions, not this wave.

## Rules (blueprint §4 — cite, don't restate)

Every `AND` in a kill states the state it fires FROM. No threshold already breached at write time. A falsification leg names a positively-measured instrument. A retraction is a claim and gets graded like one.

## R1 context note — 2026-10-26 (registered flips unchanged)

CISA KEV v2026.10.26 lists both PHP2Shell root CVEs (dateAdded 10/26): row 2 FIRED, VX-CYP-06 4/5. Composite 22/40 raw and 16/40 after counting the PHP2Shell cluster once. CONFIRMED now describes root-flaw exploitation; no named organisation is supplied by KEV. Row 2 alone does not satisfy the R1 named-victim test in row 1 or 3, so no SYSTEMIC-WATCH flip is recorded. Other owner rows retain their actual check dates; the full re-check remains due 10/29. Evidence: `research/2026-10-26_startup/RECORD.md#kev`.

## R1 context note — 2026-10-29 (L812 re-check; registered flips unchanged)

- **Evidence moved, flip not met.** Palo Alto's own advisory (upd 10/29) states "Active exploitation has been observed targeting the Palo Alto Networks management interface exposed to the internet". Dream (a security firm's own blog, VENDOR CLAIM) reports a PHP2Shell + Fragnesia chain that rooted 24-25 firewalls, with credential extraction at a US government-affiliated network (CYB-INC-047). **No organisation is named**, so row 1 stays NOT-FIRED and the toward-MOVEit flip is not met.
- **This is the MOVEit precondition.** It is a successful compromise whose victims are not yet public. If a named victim surfaces before 11/20, the flip fires through row 1. Re-check 11/04, including whether Dream corrects its post. Two earlier firm claims in this wave were withdrawn or corrected: Unit 42 on 10/25 and Sophos on 10/22.
- **Row 8 boundary case:** a US credit union's precautionary ~24h digital-banking pause (CYB-INC-046) was ruled YELLOW under the VX-CYP-02 band registered on 10/22. It is not an R1 input.
- Composite 22/40 raw, 16/40 adjusted (unchanged). Evidence: `research/2026-10-29_wave-recheck/RECORD.md`.

## R1 context note — 2026-11-05 (L812 second pass; registered flips unchanged)

- **Evidence moved, flip not met.** Palo Alto's Unit 42 brief (updated 10/29 11:00 PT, PRIMARY) says it "independently verified the same attacker's tooling and confirmed the reported results", with about .02% of the installed base impacted and each customer contacted. Dream's compromise is therefore vendor-confirmed, no longer one firm's blog (CYB-INC-047 → CONFIRMED). **No organisation is named**, so rows 1 and 3 stay NOT-FIRED and the toward-MOVEit flip is not met.
- **DEWEY's "back toward Log4Shell on Dream withdrawing" route is closed for now.** Direction: one further step toward MOVEit on evidence. The test stays 11/20 with re-checks inside 11/13..11/20.
- **Letter risk:** row 1's Sign lists "incident-response case" in a parenthetical. The R1 sentence requires a named organisation, and it governs this flip whichever way the row is read. Flagged to PROME; no letter changed.
- **Not R1 inputs:** Arkéa (CYB-INC-059), Finzly (037) and Abrigo (060) are off-wave on all evidence held. The bank-vendor cluster watch met its count limb on Finzly and Abrigo; that is a desk watch, not an escalation row.

## R1 RESULT — 2026-11-20 (the registered test, run on its date; the rule itself is unchanged)

- **Toward-Log4Shell flip FIRED.** Rows 1, 3 and 4 were all NOT-FIRED at 2026-11-20, from their 2026-10-22 NOT-FIRED, each with dated re-checks inside 2026-11-13..2026-11-20 at its named instrument: row 1 on 11/13, 11/19, 11/20 (national CERT and IR primaries, Dutch NCSC alert unchanged since 23 Oct 15:43); row 3 on 11/13, 11/19, 11/20 (victim and vendor statements); row 4 on 11/13, 11/19, 11/20 (boot leg 8 LIVE; 11/20: no Item 1.05 8-K since 11/13, control 13 in 120 days). **Toward-MOVEit flip not met:** neither row 1 nor row 3 fired on or before 11/20.
- **R1 state: MECHANICAL (Log4Shell-shaped).** Per the rule, rows stay open and nothing is closed; a row 1 FIRE after 11/20 flips the stance back the same session.
- **Disagreement recorded (the rule applied as written):** the quiet is a quiet about NAMES. Under it sit three vendor-confirmed but unnamed compromise sets (Palo Alto/Dream ~.02% of installed base, CYB-INC-047; Check Point with a wiper, CYB-INC-070). Read: mechanical for banks, with confirmed unnamed compromises outstanding, never "no damage". The late-naming tail is graded by CYP-07 (45%, 12/31) and CYP-02 (2027-01-31).
- No score, band or gate moved (VX 25/40 raw, 16/40 adjusted). No P1 packets owed (the MOVEit branch carries them). Evidence: `research/2026-11-20_r1-flip-test/RECORD.md`.

## R1 — WAVE-2026-12 (NemesIIS, CVE-2026-142748): opened 2026-12-15

| Field | Content |
|---|---|
| State 2026-12-15 | **SYSTEMIC-WATCH for organisations at large; mechanical for banks so far.** The October wave's toward-MOVEit test (a named victim by disclosure +30 days) is already met here at +7 days (Trend Micro, CYB-INC-134), so it cannot serve as this wave's forward test |
| Question still open | Does it reach a US bank, credit union or core / digital-banking vendor? Prior: no (0 of 5 past waves systemic for banks, KB-CYP-001); MOVEit did reach about 132 banks, through suppliers (KB-CYP-004) |
| Flip toward the bank channel | Row 3 or row 4 of WAVE-2026-12 moves from its 2026-12-15 NOT-FIRED to FIRED on or before **2027-01-07** (disclosure +30 days). Consequence: P1 REGINALD, GIBBS, SHADE, PROME the same session |
| Flip toward mechanical-for-banks | At **2027-01-07** rows 3 and 4 are both still NOT-FIRED from that state, each with a dated re-check inside 2026-12-31..2027-01-07. Outside that window = NO-VERDICT. A later fire flips it back |
| Basis | PROVISIONAL, written by CYPHER 2026-12-15; no gate or prediction is registered on it |

**First re-check 2026-12-17:** rows 3 and 4 NOT-FIRED; no row changed state. This check is outside the 12/31 to 1/07 window, so it does not count toward the mechanical-for-banks flip. Evidence: `research/2026-12-17_r0-and-due-rows/RECORD.md` §4.
