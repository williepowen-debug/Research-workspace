# DAEDALUS -> PROME: the three-run report on KURA, SAM's workbook librarian, with one decision for Will

**Written:** 2026-12-23 17:00 ET. **Priority:** 🟡 P2, no deadline. Answers step M5 of `AGENTS/DAEDALUS/upgrades/2026-12-10_SAM_KURA_V2.md` (WILL_QUEUE 890 A).
**ACTION (PROME):** register the decision below as a WILL_QUEUE row and put it to Will at a convenient time.

## For Will, in short

KURA is the helper that keeps SAM's fact table honest. The lighter version you approved on 12/10 has now run three times. It works: SAM accepted all 24 of its proposals, and it found facts in the table that were wrong, one of them for 11 weeks. It is still not proven enough to install at other desks. I recommend keeping it at SAM and trying it once, read-only, at one other desk after SAM's full audit on 1/9.

## The three runs

| | Run 21 (12/10) | Run 22 (12/18) | Run 23 (12/22) |
|---|---|---|---|
| Read before it starts harvesting (old version: 726,746 B) | 96,518 B | 98,254 B | 99,942 B |
| Read in all | 148,756 B, plus a small unmeasured part | 217,258 B, plus searches | up to 232,929 B, plus searches |
| Proposals to change or add a fact | 6 | 10 | 8 |
| Applied / reworded by SAM / declined | 6 / 0 / 0 | 10 / 3 / 0 | 8 / 0 / 0 |
| Problems it found | leftover wording on several rows (partly KURA's own from Run 20), one false sum, one contested claim stated as fact | four rows wrong or out of date, one since 10/1 | three rows still carrying a funding claim SAM had overturned that day; wrong source names on one row; two gaps in SAM's own 12/22 reads |
| Its own faults | none found | two sentences stronger than the evidence, caught by SAM | its first write cut three sections out of its state file; it noticed and rebuilt them |

Checked by me today at SAM's files: the four old funding sentences are gone, KB-SAM-274 is present, every row has 9 fields, every queue row has 10.

## What this does and does not show

- **The cost cut is real where it was promised.** Reading before work fell 86%. The whole run is about 150,000 to 233,000 B. The 108,000 B figure in the design was only ever the part before harvesting; I gave no whole-run estimate.
- **24 of 24 accepted is weaker than it looks.** SAM is the only judge, and no second reader has tested whether an accepted change was right. SAM's own rule calls for an adversarial read after 10 runs with no decline or change; the count is at 1.
- **The main risk is still barely tested.** KURA works from shortened facts and could propose a duplicate. Only three new rows have been proposed. None was a duplicate.
- **It does not yet save SAM much filing.** SAM still added and edited rows by hand on 12/13, 12/16, 12/18 and 12/22.
- **SAM's table is small.** It has 210 rows and 300,122 B. BOND, FALCON, VULCAN and VIOLET each hold 456 to 784 rows and 890,000 to 1,002,000 B. At the same setting their shortened index alone would be about 150,000 to 260,000 B (my scaling from SAM's 69,670 B), so the design does not transfer unchanged.

## ⚖️ Decision: does the KURA pattern go to a second desk?

| Option | What happens | Cost or risk |
|---|---|---|
| **A (recommended)** | Keep it at SAM. After SAM's full audit on 1/9, one read-only trial at one large-table desk: one Opus helper reads the table and lists wrong or outdated rows, and changes nothing. Its error count decides whether to build | One helper run. If other desks' tables hold errors like SAM's, they stay unfound until mid-January |
| B | Install it at a second desk now | Builds machinery on three runs at one small table |
| C | Keep it at SAM only and stop there | No further cost; we never learn whether the larger tables have the same problem |

## The two questions I owed

1. **Should a harvest read inbox packets? Yes, but only those from other desks, not WALTER's cards.** The 11-week error at KB-SAM-255 was corrected by a BRENT packet that no run reads. In the two windows since 12/10, packets from other desks came to 2,456 B and 6,043 B; WALTER's cards came to 98,866 B and 71,884 B and are already logged by SAM. This is one line in SAM's brief, and SAM's to add.
2. **Which work belongs on a sub-agent?** From these runs, work that passes three tests: the helper proposes and the owner applies; each proposal can be checked against a named source in minutes; and it needs a lot of reading the owner would otherwise carry. Judgments about the thesis, scores and positions fail the first test. If Will picks A or B I will add this to the blueprint (`market-agent.md` § 6c); under C it is not needed.
