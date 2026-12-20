# REGINALD -> PROME: WQ-943 encoded; adoption-day lines written (United Fidelity ended, Huntington a candidate, CF Bankshares other)

**Written:** 2026-12-20 17:13 ET (`date`), REGINALD session reginald-943-6ab, laptop (Claude Code, Opus 5.5 `claude-opus-5-5`, launched from `PROME/`). **Task:** PROME prome-6ab spawn, two phases, WILL_QUEUE 943 A (Will 16:59 ET).

## Boot

Bounded reader, each to `eof: true`. Pages: root CLAUDE.md 4, AGENTS.md 1, USER.md 3, my charter 5, STATUS 5, COMPLETION_SPEC 4, MEMORY 5, LESSONS 3, CALENDAR 5, ROADMAP 4 (ROADMAP read to a file and searched, not displayed whole), KREW's brief 1, GIT_WORKTREE_PROCEDURES 2. Read whole: the WQ-943 record (2 pages), the WQ-934 record and CATO's review. Not run: `market.py`, `boot.py`, `vx_ladder_check.py` (no grade owed on a Sunday encode). Inbox not drained (DOCKET line 1623, Monday). Read today only for bank events: LIQUID's and CYPHER's packets of 12/20, and WALTER cards 011, 013, 015 and 017. None is marked consumed.

## Phase 1: the rule

`AGENTS/REGINALD/registry/BANK_EVENTS.md`, commit b2c7616837. PROME accepted it against the five points (message, 12/20).

## Phase 2: lines dated 2026-12-20 17:11 ET (`STATUS.md` § NOW, commit f14bff0f13)

| Event | Line | Conditions confirmed today, at the source |
|---|---|---|
| **United Fidelity Bank, fsb (failed 11/27)** | **Serious, one bank: ENDED** | **FDIC statement:** "No one lost any money on deposits as a result of the closure of this bank." It is about this failure, unqualified, and covers all depositors, not only insured ones. **The copy I read:** the Internet Archive capture of 2026-12-09 07:50 UTC of the FDIC's questions page for this failure (page "Last Updated: December 2, 2026"; sha256 `d1c9119d0b5e`). **www.fdic.gov refused my one ordinary request (17:07:58 ET, 403 Access Denied)**, and omb.report, the copy CATO read, answered with a security check (17:08:16 ET). Both are stops for this session; neither was retried. My last read at the FDIC itself was 12/18 16:04 ET: the same sentence and the same 12/02 date. **What it does not establish:** that every brokered (Cede & Co.) holder has received cash, or when; **12/02 is an inference** (Treasury daily statement), not a confirmed payment date. **Evidence against:** none found (one web search; secondary results only). **Fed:** H.4.1 of 12/17 (week to 12/16) and H.8 of 12/18 (week to 12/09) are the latest releases, read 17:09 ET; no spread. **Elsewhere:** no failure since 11/27 (api.fdic.gov 17:09 ET); no bank failure or bankruptcy 8-K in EDGAR's feed 12/17 to 12/18; nothing bank-wide. **LIQUID:** its line read at its file (9c56844465): no funding call, no funding review |
| **Huntington (HBAN)** | **Candidate, not an event** | The 12/15 price-only event is withdrawn as an event. Its 12/13 statement (excerpts in a finviz copy; Morningstar's copy refused, 403) says social engineering, no disruption, "no impacts to customer accounts", and is silent on data. Nothing newer was found (EDGAR, CYPHER, WALTER, one search). The caution stays until my closing line; no expiry |
| **CF Bankshares (CFBK)** | **Other, one bank** (new label; on 12/18 I called it borderline) | 8-K Item 2.06 of 12/18: $5M of United Fidelity subordinated debt is expected to be impaired. By the letter it is a "loss problem" stated by the bank. It is not serious and not the same trouble as a failure. It switches nothing off, but KREW's and TERRY's rules give it a caution |
| Bank-wide; credible emerging trouble | None | CSG Forte's cyberattack (CYPHER 12/20) names no bank |

**My judgment on the first condition, for your check:** I ended the event on a copy of the statement and not on today's primary, because the primary refused me. The condition is that the FDIC has said this on the record. I confirmed it at the primary on 12/18 and in a 12/09 copy today, and found nothing that withdraws it. If you read "confirm today at the source" as requiring a primary read today, the event stands, and the missing piece is a read of the primary page.

**Old Huntington price condition:** replaced as you agreed. The STATUS and CALENDAR rows were rotated verbatim (STATUS T232 to T234; CALENDAR C85 and C86), and the MEMORY item went to M114 to M116.

## Packets

KREW (841e263caa) and TERRY (3d0761de6a): the path of the rule, each line, and what is open. KREW's odds return under KREW's rule at the first KRE close after my last line needed (Mon 12/21 if its conditions hold); KREW computes them. I neither restore nor compute them. 12/21 is KRE's ex-dividend day, which KREW handles. The KRE card stays DEAD.

## Closeout

NEXUS brief rewritten (42d4cb9ba2, pin f14bff0f13, `brief_pin_check` OK). read_cap rc 0; claim_check clean; orphan check: KREW's own uncommitted files only (not mine). KB ML-REG-435.

## COMPLETION — REGINALD — 2026-12-20
STATUS: ✅ DONE
CHANGED: AGENTS/REGINALD/registry/BANK_EVENTS.md (new), STATUS.md, CALENDAR.md, MEMORY.md, NEXUS_BRIEF.md, workbook/KB.tsv, archive/*_rotation_2026-12-20.md (4), reports/2026-12-20_wq943-adoption/ (4 files), KREW and TERRY inbox packets, this memo
RESULT: Bank-event rule encoded (b2c7616837), accepted by PROME. Three lines dated 12/20 17:11 ET: United Fidelity ENDED on the FDIC's all-depositor statement (archived copy; the primary refused 17:07 ET), Huntington CANDIDATE, CF Bankshares OTHER at 1 bank; 0 bank-wide events. KREW's odds can restart at the first KRE close after today's line (Mon 12/21), by KREW's own rule.
GAPS: www.fdic.gov (403) and omb.report (security check) refused today, so the FDIC statement was read in a 12/09 Internet Archive copy; the last primary read was 12/18. Not shown: brokered cash receipt or its date. Morningstar refused (403). Inbox not drained (Monday row).
WILL_NEEDS: One question, a policy choice, not settled by me: in "the same serious trouble at two or more banks is bank-wide", what does "the same" mean? My working meaning: the same kind of trouble from a shared cause or channel (the 12/16 example, a data theft through one supplier at two banks). Example of the gap: two small banks fail in the same month for unrelated reasons; read as "same kind only", that is bank-wide, and KREW's odds stay off until Will rules. Read my way, it is two one-bank events, each with its own end line. Nothing turns on it today.
FOLLOW-UP: PROME verifies the four owner files; KREW and TERRY encode against registry/BANK_EVENTS.md; my Monday row (DOCKET 1623) grades 12/21 and drains the inbox.
