# P5 — PROPOSAL to Will: the export-data gap (one page; nothing changed)

**OSPREY osprey-1204, 2026-12-04.** A rule's named source changes only on Will's word. This page proposes; it moves no source, level or mark.

**The problem, plainly.** Two of my export-terminal rules name one instrument: Bloomberg's four-week average of Russian seaborne crude (the channel's step-down at ≥ 3.9 M barrels a day on two prints; forecast OSP-11). Bloomberg refuses this machine, and BRENT has no access either (12/02). Every reading since 9/15 has come through free relays (Oilprice, UNN, briefs.co, lb.ua, bne) that round to 0.1 and sometimes omit the period. It cost a week on the 11/22 print: the figure (3.92) was public on 11/25 and I could not read it at a page until 12/04. Russia's 9/28 data decree means no Russian official series will fill the gap.

| Option | What changes | For | Against |
|---|---|---|---|
| **A. Keep Bloomberg; write down how relays count (recommended)** | A Bloomberg print counts when read at one relay page that quotes it with its period; two relays when they disagree. If no relay is found 14 days after a Tuesday print, the desk reports that print UNREADABLE to PROME (it never counts as met or not met) | No new instrument; matches what I already do (KB-322, KB-358); the levels and history stay comparable | Still depends on free relays; rounding stays at 0.1 |
| B. Add a fallback instrument | When Bloomberg is unreadable for 14 days, use Kpler/Vortexa via Reuters or CREA's monthly Russian port loadings | Second, differently built source | Different method and units; levels set on Bloomberg (3.9) do not transfer; a fallback can be picked to suit the desk |
| C. Replace the source | Move every C2 export rule to another named series | Ends the access problem if the new source is readable | Re-derives 3.9 / 4.1 and OSP-11 on new history; largest change |
| D. Do nothing | — | — | The next print may wait a week again |

**Recommendation: A.** It changes no level and no instrument, only writes down the reading practice, and the 14-day UNREADABLE flag mirrors the refinery channel's blackout clause (9/29). It is not a new checker: it is a sentence in the existing §1b, applied when a print is graded.

**Direction (LESSONS 10):** neutral. A does not make any step-down or kill easier or harder; it decides only whether a relay-read print is admissible, which today's grade already assumed.

**What I need from Will:** A, B, C or D. Under B or C, the instrument he names. No action until he rules.
