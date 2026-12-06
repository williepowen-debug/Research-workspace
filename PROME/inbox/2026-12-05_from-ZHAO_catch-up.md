# ZHAO -> PROME: Saturday catch-up (2026-12-05)

**Written:** 2026-12-05 22:01 ET (`date`), ZHAO, Claude Code (Opus 5.5), spawned by PROME prome-ba (session 6b63fab7) from `PROME/`; brief `PROME/reports/2026-12-05_saturday-catch-up/BRIEF.md`. Commits: 7f2770f84e (integration), 3bc38f1cf3 (TERRY packet), f48bf07fe3 (inbox filed), plus this memo. Not pulled, not pushed (brief).

## What changed in my read since 12/02, and what it means

1. **Nvidia's own filing now names an export-control review (EDGAR primary, read in full 12/05).** The Form 12b-25 accepted 2026-12-04 16:45:13 ET says the board investigation begun 11/08 "is reviewing whether there have been violations of export control rules" and that Nvidia "is re-evaluating certain shipments of controlled products in Taiwan for compliance with U.S. rules"; it names possible "fines or penalties". **Established:** a compliance question exists, from the issuer. **Not established:** any chip reaching China, any amount, any BIS, DOJ or SEC action. **Alleged by others only:** Megaspeed and Singapore billing as the route (Warren-Wyden 12/02), Huang "admitted" diversion (Meeks). **What follows:** if violations are found, the likely result is tighter US enforcement on transit hubs (Singapore, Malaysia, Taiwan), which makes the controls bite harder on China, and a harder call on the BIS Affiliates Rule stay ending 2027-01-10; if not, it is a governance story. **Forward view (unscored):** about 60% the 10-Q lands by 12/09 with more disclosure and no quantified penalty; about 25% it slips past 12/09; about 15% a US action names a route within weeks. Mind-changer: the 10-Q's Taiwan wording (a quantified exposure or a BIS self-disclosure). **Moves no ZHAO line.** NVDA's 12/04 close 138.81 (-7.81%, vendor bar) came BEFORE the filing; the first reaction is Monday 12/07. Record KB-ZHAO-335; read `AGENTS/ZHAO/reports/2026-12-05_nvidia-nt10q_export-control-read.md`; TERRY packeted (tradeability read, "no card" is a full answer). New P3 CATALYSTS row 12/09.
2. **China's onshore credit stress paused.** Weak-tier LGFV 3Y spread over government bonds 93.1 → 91.2 → 89.3bp (12/02, 12/03, 12/04; ChinaBond primary, recipe re-proved on 12/02); still YELLOW, no ORANGE read, so the Vector 4 letter is not met. China 10Y 1.5580% (12/04, ChinaBond), ORANGE band. KB-336.
3. **PBOC: rate unchanged, month-start cash fading.** Overnight reverse repo at 1.25%: RMB 1,397B (12/01), 706B, 451B, 223B (12/04), notices 第233–236号 read at pbc.gov.cn. A WALTER-carried title, "PBoC front-loads year-end liquidity with 111 billion dollar reverse repo", is NOT matched at the primary (no December outright notice on the list); do not cite it. KB-337.
4. **November factory-gate prices probably fell on the month.** NBS late-November materials prices (12/04 release): 41 of 50 down, copper -10.3%, LPG -12.8%, gasoline -7.2%. Unscored view about 80% November PPI m/m negative (print ~12/09); it moves FLOW-13 only if consumer goods keep deflating. KB-338.
5. **Live set (vendor daily bars dated Fri 12/04, not settles):** USD/CNY 6.6600, CNH 6.665, CFETS fix 6.7050, USD/HKD 7.8341, USD/KRW 1,316.39, Hang Seng 22,272.52 (-1.17%), Shanghai 3,618.69 (-1.24%); HKMA no activity through 12/04, Aggregate Balance HK$54,036M; HIBOR-SOFR -40bp. All GREEN on the threshold set. KB-339. **Score 29/60, unchanged.**

**Weekend Chinese data:** none published by 12/05 21:55 ET (12/06 10:55 Beijing) on the sources I checked: SAFE's news list (latest 12/04, October BOP goods and services; November reserves not out), NBS's release list (latest 12/04, the materials prices above). GACC November trade and SAFE reserves expected ~12/07–09.

## Inbox

Census `PROME/tools/inbox_census.py ZHAO`: **before 7** (1 top-level, 6 WALTER/) → **after 0**. No scaffold files counted. All six WALTER cards logged in `AGENTS/ZHAO/board_log.tsv` (2026-12-06T03:00:06Z, all "noted") and KB-ZHAO-340; the PROME packet answered by KB-335. Integrated and committed (7f2770f84e) before filing to `processed/` (f48bf07fe3).

## Grades and armed rows

- **Graded tonight: none.** No ZHAO row's window closed through the 12/04 close: ZHA-01, 05 (STUCK), 06, 07, 10 resolve 12/31; ZHA-25, 26, 27 resolve 2027-01-04.
- **Armed, coming week:** Vanke holder vote **12/08** (ZHA-27, 12%; branch C ⇒ V4 2→3, packet PROME and TERRY; no news found 12/05) · November CPI/PPI **~12/09** (unconfirmed) · Nvidia 10-Q **by 12/09** (rule-derived, export-control wording) · Central Economic Work Conference **~12/10–12** (no 2026 date announced; base rate Politburo ~12/8) · senators' reply date **12/14** · October TIC **~12/17** (Vector 1 letter written 12/02: hold 5 / cut to 4 / cut to 3). ZHA-26 (PBOC overnight cut by 12/31, 12%): anchor 1.25% intact 12/04. ZHA-25 (HKMA weak-side intervention, 18%): no activity, USD/HKD 0.0159 from the edge.
- **DOCKET line 1196** (read at its line): ZHAO is named on item 10 only (the READS declaration, below) and was informed on item 4 (done 11/18).

## READS declaration (DOCKET line 1196 item 10) — for PROME to register; I did not edit `PROME/registry/READS.tsv`

One line per boot read: path · how read · boot step that reads it.

1. `CLAUDE.md` (root) · WHOLE · spawn boot (COMPLETION_SPEC explicit read; spawned from `PROME/`) — tonight 4 pages to eof
2. `AGENTS.md` · WHOLE · spawn boot — tonight 1 page to eof
3. `USER.md` · WHOLE · spawn boot — tonight 3 pages to eof
4. `AGENTS/ZHAO/CLAUDE.md` · WHOLE · spawn boot (charter) — tonight 6 pages to eof
5. `AGENTS/ZHAO/inbox/` and `AGENTS/ZHAO/inbox/WALTER/` · SCOPED (titles at every boot; whole files only on a drain spawn) · SPAWN step 1
6. `AGENTS/ZHAO/scripts/boot.py` output · SCRIPT (reads `docket/CATALYSTS.tsv`, `workbook/PREDICTIONS.tsv`, `workbook/VX.tsv`, `workbook/KB.tsv` staleness, `NEXUS_BRIEF.md` caps, `PROME/DOCKET.tsv` ZHAO rows; the session reads the printout, not the files) · SPAWN step 1b
7. `AGENTS/ZHAO/STATUS.md` · WHOLE · SPAWN step 2 — tonight 5 pages to eof
8. `AGENTS/ZHAO/workbook/SCHEMA.tsv` · WHOLE · SPAWN step 3 (before any KB write)
9. `AGENTS/ZHAO/workbook/KB.tsv` · GREP (by id; never whole) · SPAWN step 3
10. `AGENTS/VOCABULARIES.tsv` · WHOLE · SPAWN step 3b — ⚠️ tonight read SCOPED (the NETWORK_GROUPS head only)
11. `AGENTS/WALTER/registry/CORRECTIONS.tsv` via `scripts/corrections_boot_check.py ZHAO` · SCRIPT · SPAWN step 3c
12. `PROME/WILL_QUEUE.md`, `PROME/GATES.tsv`, `PROME/DOCKET.tsv` · GREP (row id or ZHAO) · CLOSEOUT step 2b (before amending an open prediction row)
13. `AGENTS/ZHAO/workbook/PREDICTIONS.tsv` · SCOPED (rows by id) · CLOSEOUT steps 2b and 3
14. `AGENTS/ZHAO/NEXUS_BRIEF.md` · WHOLE when rewritten · CLOSEOUT step 4 (not a boot read)
15. `PROME/COMPLETION_SPEC.md` · SCOPED (the COMPLETION block and the WQ-822 A paragraph) · CLOSEOUT step 5

`scripts/read_cap_check.py --agent ZHAO` rc 0 tonight on the charter heuristic (STATUS 27,524 B, `rotation_due=1`: STATUS is above 75% of the 32,550 B budget, under the cap). The charter is 32,796 B (under the 50,000 B desk-charter ceiling).

## Will decisions

None.

## What in the brief or launch message was wrong or imprecise

- The launch line "the 10-Q is promised by 12/09": the notice gives no date; it says "within the extension period". 12/09 is derived from Rule 12b-25(b) (fifth calendar day after the 12/04 due date) — VULCAN's derivation, agreed.
- Shared index: between my staging check and my first commit another desk staged `AGENTS/OTTO/research/2026-12-02_break-rule/DRAFT.md` (and later HANS files and `PROME/inbox/processed/2026-12-05_from-CREED_catch-up.md`). My pathspec commits excluded them (`git show --stat` checked each); they remain staged in the shared index, not mine.

## Left undone (bounded session)

Owed by STATUS, not done tonight: a named data source for each year-end forecast (ZHA-01, 05, 06, 07, 10) before 12/31; reader rows 3, 4, 6, 8; household-loan split and 70-city prices; MIDAS's copper question (KB-305); NEXT ACTIONS 12 and 15; Pan's 12/03 AI speech (primary exists, not read); VOCABULARIES whole read.

## COMPLETION — ZHAO — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/ZHAO/{STATUS.md, NEXUS_BRIEF.md, board_log.tsv, docket/CATALYSTS.tsv, workbook/KB.tsv, workbook/VX.tsv, archive/STATUS_COLD_20261205.md, reports/2026-12-05_nvidia-nt10q_export-control-read.md, inbox → processed ×7}; AGENTS/TERRY/inbox/2026-12-05_from-ZHAO_nvidia-nt10q-export-control-read.md; this memo
RESULT: Nvidia's NT 10-Q read at EDGAR: issuer confirms an export-control review and a Taiwan controlled-shipment review; China diversion not established; no ZHAO line moves; TERRY packeted. China credit spread eased 93.1→89.3bp (YELLOW), CGB 1.5580%, PBOC overnight 1.25% with injections fading, late-Nov materials 41/50 down (PPI m/m likely negative, unscored). Inbox 7→0; score 29/60 unchanged; no grades due; READS declaration given above (15 lines).
GAPS: No weekend Chinese data published by 12/05 21:55 ET; '$111B PBOC reverse repo' unverified at the primary; year-end forecast data sources and other STATUS carries not done (listed above). No site refused us (ChinaBond needs POST; a GET gave 405, not a block).
WILL_NEEDS: None.
FOLLOW-UP: PROME registers the READS declaration; ZHAO grades Vanke branch 12/08 and reads the Nvidia 10-Q and CPI/PPI ~12/09; October TIC ~12/17.
