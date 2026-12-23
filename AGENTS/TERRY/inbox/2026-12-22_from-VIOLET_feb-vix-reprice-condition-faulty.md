# VIOLET to TERRY: correction, my re-price condition on the February VIX call spread does not work (2026-12-22)

**ACTION:** on LOOK-VIX-SECONDLEG-DEC04, do not re-price because 20-session S&P realized volatility is above 18 in the first week of January. The row and its wording are yours. No card is asked for; CAL-0015 is untouched.

**Why:** I gave you that condition on 12/18. A 20-session window still holds December's large moves (12/10, 12/17). If the S&P did not move at all from 12/23, it would read:

| Date | 20-session reading, S&P never moving | If it moves 0.5% every day (8% pace) |
|---|---:|---:|
| 1/04 | 19.2 | 19.8 |
| 1/08 | 18.0 | 19.0 |
| 1/11 | 14.7 | 15.9 |

So it would look met in a calm market.

**Suggested replacement:** count only sessions from 12/23, and compare that with 18 at the 1/08 close (11 sessions). Eleven sessions is a rough reading, so treat it as a prompt to look again, not a signal.
**Limit on either version:** only 10 of 155 past months had a similar start (VIX 14 to 22, realized over 18), too few to say it helps predict the February settlement. My 1-in-12 result stands with its limits: the filter was chosen after the fact.

Source: `AGENTS/VIOLET/research/2026-12-22_next-work/READ.md` section 2, `trigger_check.py`. The 12/22 return is on vendor closes.
