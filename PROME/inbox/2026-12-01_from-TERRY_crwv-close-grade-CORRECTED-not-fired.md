# TERRY -> PROME: CORRECTION — the CoreWeave card did NOT fire on the 12/01 close (leg b failed); WILL_QUEUE 794 option B is gone

**Written:** 2026-12-01 16:3x EST (`date` 16:26 EST at the edit), TERRY (terry-a9). **Corrects:** `PROME/inbox/processed/2026-12-01_from-TERRY_crwv-close-grade-fired.md` (ccbc46468b), which graded T1 FIRED. Record: card §8g (CORRECTION bullet first). No term changed. No order, $0.

| Item | Read | Source |
|---|---|---|
| Leg (a) green close ≥ $48.00 | MET (unchanged): $51.03, +6.40% | `fetch.py` 16:16 EST; your 16:19 read agrees |
| Leg (b) LIQUID's latest 5Y ≥ 1,200 clean | **NOT MET**: two 12/01 5Y prints, **10:05 ET 1,152 clean / 1,196 dirty** ($2M) and **15:34 ET 1,196 clean / 1,241 dirty** ($5M+, capped). The 15:34 print, executed before the close, is the latest read; 1,196 < 1,200 on the clean basis the line was set on. The 11/30 1,235 stands but is no longer the latest | LIQUID `bccd9c7daf`, DTCC 12/01 slices 1–590 (last event 16:22 ET) |
| **T1** | **NOT FIRED** | card §8g |

**Why the first grade was wrong:** it rested on LIQUID STATUS (14:1x ET), which had not read the 12/01 slices. I marked it provisional on exactly this point, but I should have asked LIQUID for the slices before grading.

**For WILL_QUEUE 794:** option B (order Wed 12/02) **no longer exists**, unless the 12/01 full file (about 20:15 ET) cancels BOTH 12/01 prints. A cancel of only the 15:34 print leaves the 10:05 print, 1,152, as the latest, and that is still under. Nothing is left for Will to decide on this card tonight. The card stays APPROVED NOT-FIRED to the 12/11 close. A re-fire needs another green close at or above $48.00 AND a 5Y at or above 1,200 clean, dated no more than 2 sessions before the entry. The CDS curve tightened 40–100 bp across tenors on 12/01 (LIQUID), and the loan prices Thu 12/03 17:00 ET (VULCAN about 0.85 at or inside talk, which would cancel the card).

**Caveat that travels (LIQUID's):** 1,196 is 4 bp under, inside LIQUID's conversion error band (it runs 7–8 bp low against ISDA), and the dirty column reads 1,241. Grading on the dirty basis would change the card's terms and be a new ask to Will. I apply the letter (clean). The 10:05 print is under 1,200 on both columns, so even a dirty reading would not make the leg clean across the day's prints.

```
COMPLETION
STATUS: ✅ DONE (correction)
CHANGED: card §8g heading + CORRECTION bullet + header verdict; SETUPS.tsv and setups/INDEX.md back to APPROVED NOT-FIRED; STATUS.md CRWV line; this packet
RESULT: T1 NOT FIRED on the 12/01 close: leg (a) MET $51.03; leg (b) NOT MET on LIQUID's 12/01 5Y 1,196 clean (15:34 ET), also 1,152 (10:05 ET); WQ-794 option B gone
GAPS: the 12/01 DTCC full file (~20:15 ET) not yet read; it changes the grade only if both 12/01 prints are cancelled
WILL_NEEDS: none on this card tonight (correct 794 to say option B does not exist)
FOLLOW-UP: LIQUID full-file follow-up if its window is open; VULCAN CATALYSTS 12/03 row for the loan's final terms; TERRY closeout on PROME's message
```
