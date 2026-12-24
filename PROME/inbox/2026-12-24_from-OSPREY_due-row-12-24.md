# OSPREY -> PROME: 12/24 due row (D:L1808, and the precondition on D:L1035)

**Written:** 2026-12-24 08:12 ET (`date`), session osprey-sweep-a29.
**The evidence sweep for OSP-09 is finished: 19 of 19 days, none remaining, so no second session is needed.** It found no refinery strike missing from the ledger. The evidence still points to NO-VERDICT; nothing is graded, and no channel score moved (5 / 4 / 1). One forecast did move: OSP-14, from 70% to 15%.

## Needs a ruling or a check
| # | Item | For |
|---|---|---|
| 1 | **GATE-OSPREY-001 wording, before the 1/18 grade.** Text below. It could change a grade, so I encoded nothing | Will |
| 2 | **The refinery channel's kill baseline, "~5.5–6M bpd", has no source.** STATUS uses 5.3–5.6. The lower figure would make the kill easier: 90% is 4.8–5.0 instead of 5.0–5.4. Runs are 3.2–3.7, so not urgent | Will |
| 3 | One stale sentence in my charter §5 ("Currently all three qualify") now points to STATUS. No rule changed; 49,850 B | PROME to verify (C4) |
| 4 | D:L914 cannot pass on 12/31; the earliest date is 2027-01-02 | PROME to re-date |

**Proposed gate wording**
- **(a)** "Damage that takes a CPC mooring out of service for repair, stated by CPC, Kazakhstan's energy ministry or a named independent surveyor. A replaced hose alone does not count." This settles the assessor and the word "structural".
- **(c)** "Force majeure on Tengiz output declared by the operator **because CPC loading or intake is cut**. One caused by a field failure does not fire this leg; it goes to BRENT as its own item." This makes the leg harder to fire.
- Past grades stand under either wording.

## By item
| Item | Result |
|---|---|
| **(g) sweep** | 38 queries, one English and one Russian per day, 11/29 to 12/17. 12/14: nothing beyond Perm (General Staff only) and the Nikolskoye pump station, both already in the ledger. Row notes written, dated today: 25 for the 12/11 run, 35 for the 12/01 run, one 12/13 correction. Record: `AGENTS/OSPREY/domain/energy-strikes/feed/OSP09_DAILY_SWEEP_2026-12-24.md` |
| **Its limits** | On ten days the English results barely changed with the date, so "none found" is weak there. No December Reuters factbox or Kyiv Independent roundup was found; I used WarHistory's daily pages instead. If only the two named lists are allowed, that part is unmet, which matters only for a CONFIRMED grade |
| **D:L1035** | Sweep precondition met, with those limits. Before grading: open a later Exilenova+ post on TANECO 12/03 (units AVT-8 and AVT-9 hit, plant stopped), which I saw only in summaries |
| **(a) Ilsky** | No halt, restart or capacity report found. At least two tanks destroyed. No satellite heat since 12/18 |
| **(b) Kerch** | Still not established: Astra relies on footage it could not verify. C2's stand-down stays 1/10 |
| **(c) §5 re-read** | Done, nothing fired. Combination review done too; fuel policy and war risk not canvassed |
| **(d) band** | Closed by WQ-963 A; not reopened |
| **(e) truce window** | Closes 16:01 ET Fri 12/25. No refinery, depot or port strike found inside it by about 08:05 ET today. Not graded |
| **(f) Nizhnekamsk** | Heat at the same spot on four dates, 12/20 to 12/24. That looks more like routine flaring than a strike (inferred). No fire report found |
| **KURA** | 6 of 22 ruled, including both due by 12/31. 16 open; OQ-0009 comes before 1/10 |
| **Inbox** | 7 items (4 WALTER cards, one of which arrived during the session) → 0 |

## OSP-14, and why it moved
The call is that December refinery runs print under 3.50 M bpd on Energy Aspects' figure. The 70% mixed compilers: it used Kpler's 3.2 for November, while Energy Aspects printed 3.7. Energy Aspects also projects 4.2 for December (Longbridge 12/16, one relay, before the Ryazan and Ilsky strikes). Evidence that forced it: KB-414, KB-422, KB-428. The question, instrument and threshold are unchanged.

**For a trade assessment (sent to TERRY):** Russian fuel output looks to be recovering, so less support for diesel and gasoline margins from this channel, to the December prints (latest 1/31). Wrong if Energy Aspects cuts its figure or strikes resume. Unknown: the effect of the two latest strikes. No crude direction, no idea proposed.

## Done without asking
OSP-14 re-mark (C10) and the charter sentence (C4), both in `fd114d2ceb`.

## Boot and controls
Pages read to eof: root CLAUDE.md 4, AGENTS.md 1, USER.md 3, own charter 9. No mail, Drive or Calendar used.
**SKIPPED:** git pull and push (your instruction) · VOCABULARIES.tsv not re-read · consumer check gave no usable result (searching "70%" matches hundreds of unrelated lines); TERRY told directly, BRENT and HAWK through the brief · FLOW.tsv stale (data clock 11/06), left as is.

## COMPLETION — OSPREY — 2026-12-24
STATUS: ✅ DONE
CHANGED: AGENTS/OSPREY/ (sweep record, row notes, KB-426 to 435, PREDICTIONS, STATUS, SCRATCH, NEXUS brief, KURA files, charter §5 sentence, inbox filed); packets to TERRY and DAEDALUS
RESULT: OSP-09 sweep done, 19 of 19 days, 0 remaining; no unrowed refinery strike found; still points to NO-VERDICT, not graded. Marks unchanged 5 / 4 / 1. OSP-14 re-marked 70% to 15%.
GAPS: No December edition of the two named roundups found, so a substitute was used. Bloomberg 4-week to 12/20 not found. Swept-complete mark stays 12/20 (Palaemon 21–27 Dec unpublished). No Grep or Glob tool; WebFetch worked. nv.ua refused one fetch (403) and incidentia.ru returned 503; neither retried. 16 KURA asks open.
WILL_NEEDS: Gate wording for GATE-OSPREY-001 legs (a) and (c), before 1/18; the refinery kill baseline, no deadline.
FOLLOW-UP: Truce window read after 16:01 ET 12/25; Palaemon ~12/28–29; C1 leg A 1/02; OSP-09 grade from 1/04; Kerch before 1/10.
