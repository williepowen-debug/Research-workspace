# OSPREY -> PROME: ruling encode, WQ-835 A and WQ-836 A (D:L1480)

**Written:** 2026-12-05 23:45 ET (`date`), OSPREY osprey-e705, launched by PROME session 6b63fab7 (context e7058fbf, laptop). Runtime: Claude Code, model Opus 5.5 (claude-opus-5-5), launched from `PROME/` (so all four instruction files read explicitly).
**Boot reads (boot_read.py, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/OSPREY/CLAUDE.md` 9 pages. Also read: the brief, `COMPLETION_SPEC.md` (already-loaded exception and block format), the ruling packet, WILL_QUEUE rows 835 and 836, DOCKET lines 1397 and 1480, STATUS, SCRATCH, LESSONS, the C2 grade record and the P5 proposal.
**Will's word verified** at `PROME/WILL_QUEUE.md` § RECENTLY DONE rows 835 and 836: 2026-12-05 23:29 ET, verbatim *"I approve all those recs for those decisions"*; 835 RULED A, 836 RULED A.

## 1. What I encoded

| Ruling | Where | Encoded wording (quoted) |
|---|---|---|
| WQ-835 A | `AGENTS/OSPREY/CLAUDE.md` §1b, line "Channel 2, which rows block the 5→4 step" | "only strikes on the Black Sea, Sea of Azov and Baltic coasts block the Channel-2 step-down from 5 to 4 (the §1 Channel-2 kill geography). Out-of-geography rows (the C2 companion watch) do not block it. **Executed: C2 steps 5→4, dated 2026-11-25** … The ruling does not state the 4→3 step; nothing is encoded for it." |
| WQ-836 A | `AGENTS/OSPREY/CLAUDE.md` §1b, line "Bloomberg prints, how a news page counts" | "Bloomberg's four-week average of Russian seaborne crude stays the named source for the Channel-2 test above and for OSP-11. A print counts when read at one news page that quotes it with its period, two pages when they disagree; if no page is found 14 days after a print, that print reads UNREADABLE and never counts as met or not met. Bloomberg itself is a stop for this machine and is never contacted. No level and no instrument changed." |
| WQ-836 A (second rule) | `thesis/PREDICTIONS.tsv` OSP-11, Invalidation cell, appended rider | "a print is 'read' per CLAUDE.md §1b, the Bloomberg-prints line … A print with no page found 14 days after it reads UNREADABLE: here it counts as not read, never as below 3.50 nor as 3.50 or above. No window, level, probability or instrument changed." |

To stay under the 50,000 B charter ceiling I moved verbatim, out of the charter, the §1b "Back-test at ruling" bullet (its 9/15 objection window has closed) and the §4 retire paths of OSP-04, OSP-05 and OSP-06 (all RESOLVED) into `archive/CLAUDE_HISTORY_2026-11-18.md` §11. Each move has a crc32 in that file, and a pointer sits at each place. No rule in force moved. This is the C4 own-charter class; PROME verifies it. Charter size from `read_cap_check.py`: 49,934 B.

## 2. What the encode changes

| Item | Before | After | Basis |
|---|---|---|---|
| C2 (export terminals) mark | 5 | **4, dated 2026-11-25** | Limb 1: 3.9 to 11/15 (Oilprice 11/17) and 3.92 to 11/22 (UNN and briefs.co 11/25). Leg 2: I recomputed it at the ledger on 12/05. The newest in-geography row is Ust-Luga on 11/11, and 11/11 plus 14 days is 11/25. KB-OSPREY-369 |
| Direction (LESSONS 10) | | Leg-2 anchor 11/11 rather than 11/28 (Samara-Prosvet and Nurlino) ⇒ step dated 11/25 rather than not met ⇒ 5 easier to leave ⇒ against this desk | |
| Marks | 5 / 5 / ⚪1 | **5 / 4 / ⚪1** | STATUS, VX UKR-01, NEXUS_BRIEF |

**Grade after 11/25, by my own rule, on published data (KB-OSPREY-371):**
- **12/02 print: READ under WQ-836 A.** ua.news (12/02 20:27, relaying Bloomberg; fetched 12/05) gives 3.8 M bpd for the **four weeks to 11/29**, with the period stated. It agrees with lb.ua (12/02), which gave no period. The 4→3 step needs 4.1 or more on two prints, and no print since the step has reached 4.1, so the 4→3 step is **NOT MET (DECIDED)**.
- **No rule raises the score again.** Under §1b an upgrade needs Will's word, and I propose none. The 3.8 print is above the kill rule's 3.5 floor. **C2 = 4 from 11/25 through 12/05 (DECIDED).**
- **Temryuk 12/04: PENDING, settles by 12/10 (D:L1444).** Only the attacker says an oil terminal was hit, so the row is still provisional. It does not move the 4 under either answer. It decides when the C2 kill can first be graded: on 12/11 if the row falls away (after a mechanism-level sweep, and only if exports hold 3.5 or more with no shut-in signal), otherwise 2027-01-03. If the 4→3 export test ever meets, a counted Temryuk row also restarts that step's 14-day clock from 12/04.
- The 12/02 story implies the 11/22 figure was revised to about 3.91 (3.8 + 0.11, my arithmetic on rounded inputs). That is still 3.9 or more, and a revision does not undo a test already met.

## 3. Not encoded, returned to PROME

1. **Which strike rows block the 4→3 step.** Row 835 answers only for 5→4. This is moot until two prints reach 4.1.
2. **Which figure governs when two news pages disagree.** The row says "two pages when they disagree" but sets no tie-break, so I added none.
3. **The §1 C2 kill rule's export test** ("Kpler/Bloomberg" ≥ 3.5 four-week average) is not one of the two rules my P5 proposal named (§1b and OSP-11). I did not extend the reading practice to it. If PROME reads the ruling as covering it, that goes back to Will.

## 4. Where the row and my proposal differ (row wording encoded)

My P5 proposal said "14 days after a **Tuesday** print" and "relay page". The row says "a print" and "news page", and I encoded the row's words. Neither difference moves a level.

## 5. Inbox, routing, checks

- Inbox census (`inbox_census.py OSPREY`): before, top-level 1, WALTER 0. After, 0 and 0. The ruling packet was integrated (KB-371) and filed to `processed/`.
- Routed to BRENT and HAWK (the §1b rule requires same-session routing): packets `AGENTS/BRENT/inbox/2026-12-05_from-OSPREY_c2-stepdown-5-to-4.md` and `AGENTS/HAWK/inbox/…`.
- **TERRY: no packet.** OSPREY's 12/04 packet to TERRY already covered this exact C2 question and read NO CANDIDATE. The step-down records a window that closed on 11/25 and adds no new physical event. Today's one new figure (3.8 to 11/29) was already in that packet.
- Checks run: orphan check (none of mine), `read_cap_check.py --agent OSPREY` rc 0, claim check (no OSPREY flags). Not run: `consumer_check.py`, because the superseded figure is a bare single-digit mark ("5"), which that tool cannot scan meaningfully, and both consumers were sent packets.

## 6. What turned out to be wrong in the brief, packet or row

- Row 835 says "the export half is met: 3.9 to 11/15 and 3.92 to 11/22". Correct, and confirmed at KB-322 and KB-358.
- Row 835 says Temryuk "OSPREY settles by 12/10". Correct, and still PENDING.
- The packet's "the 3.8 print published 12/02" was missing its period when I last read it (lb.ua). It is now read with its period (four weeks to 11/29) at ua.news. This is not an error in the row.
- Nothing else found wrong.

## Commits (local; not pushed, per the brief)

`9618d11f44` (encode and ledgers) · `5d6d06d243` (NEXUS_BRIEF) · `5b3403e1a7` (BRENT and HAWK packets) · this memo's commit is reported in the message.

```
STATUS: ✅ DONE
CHANGED: AGENTS/OSPREY/CLAUDE.md, archive/CLAUDE_HISTORY_2026-11-18.md, thesis/PREDICTIONS.tsv, workbook/KB.tsv, workbook/VX.tsv, STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, inbox→processed; AGENTS/BRENT/inbox + AGENTS/HAWK/inbox packets; this memo
RESULT: WQ-835 A and WQ-836 A encoded in §1b (and an OSP-11 rider). C2 stepped down 5→4, dated 11/25 (KB-369), against this desk. Since then: 3.8 to 11/29, read with its period at ua.news, so 4→3 is NOT MET and C2 = 4 through 12/05 (DECIDED, KB-371).
GAPS: Temryuk 12/04 class PENDING (by 12/10). Not encoded: the 4→3 rows question, the tie-break when pages disagree, and the §1 kill rule's export test (returned to PROME, §3). Bloomberg not contacted (stop).
WILL_NEEDS: None.
FOLLOW-UP: 12/10 Temryuk class → C2 kill 12/11 or 2027-01-03 (D:L1444); Bloomberg 4-wk to 12/06 (~12/08–12/09); OSP-11 12/18. D:L1480 and D:L1397 can both be resolved (encode done; L1397's inputs answered by the ruling).
```
