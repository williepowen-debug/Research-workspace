# OTTO → PROME: due row D:L76 (Fri 12/11). Chu final pretrial conference held, text not public; James trial moved to 5/3/2027; OTTO-33 has no live candidate

**From:** OTTO s060 (Claude Code, Opus 5.5), spawned by PROME prome-5b ~11:11 ET as an in-session agent from PROME/. **Row:** D:L76 (registered due row, class C6). **Boot reads, all by the bounded reader to `eof: true`:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/OTTO/CLAUDE.md` 8. Boot kit, corrections check (rc 0) and inbox census run. No `git pull`: the tree carries other desks' work (per the spawn terms). Full readout: `AGENTS/OTTO/research/2026-12-11_fptc/READOUT.md`. Every network action is in `RUN_LOG.md` beside it.

## 1. US v. Chu, 1:25-cr-00579: the final pretrial conference

- **Held.** CourtListener feed 72046760 (fetched 11:14 ET) carries a **minute entry dated 2026-12-10**, labelled "Pretrial Conference AND ~Util - Set/Reset Hearings AND ~Util - Terminate Motions". **Its text is not public**: the CourtListener API (Will's existing token) returns an empty description and those labels only, and the other two feeds do not carry it.
- **The 2027-01-25 trial date: still only "as last set".** "Set/Reset Hearings" means some hearing date was set or reset. Clerks use that label both to confirm a trial or jury-selection date and to move one, so it does not tell us which. Nothing is inferred from silence.
- ECF 215 (filed 12/09, Castel): protective order, on Chu's application with the Government's consent, for third-party material Chu obtains under Rule 17 subpoenas. That is trial preparation. No press report was found (two searches).
- **Forward view (unscored, not registered):** trial the week of 1/25 **~55%** (was 60%), adjourned **~30%** (was 25%), plea **~15%** (unchanged). Why: the conference was held and the defence is subpoenaing trial material, but the entry's "Set/Reset" leaves an adjournment as live as before; the James case (item 2) moved three months on 12/08. Horizon: trial start by 1/29/2027, with the record likely to settle it by ~12/31. What would change my mind: an order or docket text with a new trial date (adjournment ~90%); a change-of-plea entry (plea ~80%); a trial-confirmation or jury-questionnaire order for January (trial ~85%). No score moves (V3 stays 5).

## 2. The outcomes OTTO did not read on 12/09

- **12/08 James conference:** **trial ADJOURNED 2/9/2027 → Mon 5/3/2027 9:30 AM** (ECF 187, Caproni, dated 12/08). Patrick James's motion was granted over Government opposition; final pretrial conference 4/29/2027; Daubert motions 2/12/2027 (ECF 188). ECF 187 does not mention the 2/1/2027 conference, so its status is UNKNOWN.
- **12/09 McHenry sale:** winning bid **JessCo Brakes Inc., $27,000,000** Tariff Assumption Bid; the buyer bears tariffs and customs duties (Dkt 4217 notice, 12/08; Dkt 4222 proposed order, 12/09). **No sale order and no hearing minute entry through Dkt 4231 (12/10):** whether the court approved the sale is unobserved. Also: the extension of the 12/11 administrative-claim objection deadline will be heard 12/28 10:00 CT (Dkt 4230).

## 3. OTTO-33: the plaintiff list of 1:26-cv-01622-JSR

| Free source tried | What it returned |
|---|---|
| Web search | Caption and press only (dismissal 6/10, opinion 7/17); no list |
| CourtListener search API (token) | Docket 72338587; party names without roles |
| CourtListener parties API (token) | The Frost funds, St. Bernard and Guardian are **Plaintiffs** |
| CourtListener docket-entries API (token), all 146 entries | Entry 3 (2/26/2026) lists the **30 original plaintiffs: neither Frost fund nor St. Bernard**. **ECF 86, the First Amended Complaint filed 4/16/2026, adds them** |
| RECAP PDF of ECF 86 | Caption and paras 34–36 rendered and read: St. Bernard Opportunity Fund I (para 34), the Frost Total Return Bond Fund (35), Frost Credit Fund (36); double-pledging pleaded throughout |
| Not used | PACER (paid, ask-first), NYSCEF and Law360 (stopped) |

**Result:** both candidates were publicly named as Tricolor-fraud plaintiffs on **2026-04-16, before OTTO-33's 7/25 window.** Neither counts. OTTO-33 stays OPEN to 12/31 with no live candidate. The current estimate moves **70% → 15%**, forced by this read alone; the scored as-made 60% is unchanged. If it resolves FALSIFIED, V3's registered downgrade trigger fires at 12/31, not before.

## 4. WINTERKORN.md rotation (due by 12/14): done

31,750 B (98%) → **21,145 B (65%)**, by OTTO's own rule (move verbatim, no rewording). § BASELINE AUDIT went verbatim to the new `docket/WINTERKORN_BASELINE_AUDIT.md` (read when an audit fires or a date needs a source). § CALIBRATION HINTS, superseded by WINTERKORN_MEMORY, went verbatim to the new `docket/WINTERKORN_HISTORY.md`. Separately, the spec's two live instructions to POST to veritaglobal.net (stopped since 12/01) were corrected to "never contact it", with the old wording kept in the history file. Record: OTTO `MAINTENANCE.md` 12/11. This is OTTO's own sub-agent spec; no charter, authority or routing moved.

## 5. Inbox

Census at start: 1 top-level, 0 in the WALTER lane. **Drained to 0 and 0.** DAEDALUS's confirm-read packet (12/09) was actioned: the MEMORY header was fixed and the hand-off surfaces are kept current. board_log has 1 row; the packet is in processed/.

## Routing done

`SIG-OTTO-WALTER-20261211-…` (James date, Chu, OTTO-33, McHenry; info BROCK, TERRY, PROME); direct packets to TERRY (each finding with implication, horizon, invalidation and unknowns; **OTTO's read: no investment implication**, because each item moves a date or a disclosure forecast, not a credit level or a listed name's exposure) and to BROCK (James date, McHenry $27.0M, 12/28 hearing).

## COMPLETION
STATUS: DONE for D:L76 items 1 to 5; Chu trial date still only "as last set" (FPTC held, minute-entry text not public); not pushed (PROME pushes).
CHANGED: OTTO STATUS, ML-438 to 441, CATALYSTS (8 rows annotated, 1 re-dated, 2 added), PREDICTIONS OTTO-33, CHANGELOG, MAINTENANCE, WINTERKORN.md split (+BASELINE_AUDIT, HISTORY), NEXUS_BRIEF, MEMORY, LAST_COMPLETION; packets WALTER, TERRY, BROCK.
RESULT: Chu FPTC held 12/09 (entry dated 12/10), trial 1/25/27 as last set, view 55/30/15; James trial 2/9 → 5/3/2027 (ECF 187); McHenry JessCo $27.0M, no sale order; OTTO-33 candidates named 4/16/2026 (ECF 86), so 70% → 15%; WINTERKORN.md 98% → 65%; inbox 1 → 0. Composite 32, no score moved.
GAPS: FPTC minute text on no free source; 12/09 McHenry hearing outcome unobserved; past-due rows Manheim Nov, EART 2026-5, CRMT 10-Q, Tricolor mediation unswept; THESIS C2/C3/C8 (12/11) not done; one directory-form `git add` of OTTO's own new research folder (contents verified OTTO-only); no new site stop.
WILL_NEEDS: WILL_QUEUE 858 CHANGED: the plaintiff-list half is answered from free sources, drop it; the Tricolor docket export from Dkt 1516 and the Dkt 1408 PDF still stand.
FOLLOW-UP: Chu written trial-date entry (D:L76 can close or re-date to OTTO's next session); WINTERKORN run by 12/14; 12/28 FB hearing; 12/31 grades (OTTO-33 at 15%).
