# Fetch log 2026-11-30 (YURI, YUR-008 re-read for late publication; PROME prome-62 wake, DOCKET L1198)

Raw HTML kept off-repo in the session scratchpad; extracts here. Times UTC (17:06Z = 12:06 ET = 20:06 Moscow, Monday 30.11). All requests plain HTTP, User-Agent Mozilla/5.0.

| Time | Request | Result |
|---|---|---|
| 17:06:36Z | kremlin.ru events/president/news, page 1 and /page/2; www.kremlin.ru news page 1; events/president/transcripts page 1; events/president/letters page 1 | 200 x5. Newest news items are dated 30.11 (81376, 81378, 81379, 81381): out of window. **No item dated 28.11 or 29.11 has appeared**; newest in-window item is still 81372 (27.11 23:40). www listing identical to kremlin.ru. `kremlin_listings.txt` |
| 17:07:10Z to 17:07:57Z | 23 in-window items: news 81301 81302 81303 81305 81308 81313 81316 81318 81323 81329 81337 81341 81342 81347 81350 81358 81359 81369 81370 81371 81372; transcripts 81343 81344 | 200 x23. Article body (entry-content) full-text scanned for НАТО, нерасшир, вступлени/невступлени, Основополагающ, 1997, конфигурац, 2021, гарантий/гарантии безопасности, Крымск. `scan_results.txt` |
| 17:08:53Z to 17:09:40Z | events/president/letters /page/2; 19 greetings dated 19.11 to 28.11 (`kremlin_listings.txt` last block) | 200 x20. 0 hits in all 19 (outside the letter's news perimeter; scanned because a Putin text there would still count for YES) |

**Hits:** NATO terms only in 81305. The one other case-insensitive hit (81372) is the string "нато" inside «губернатор»: a false match. In 81305 every NATO / 1997 / 2021 / accession hit is in a passage already excerpted on 11/29 (`../2026-11-29/kremlin-81305-excerpts.txt`); the only other hit, «гарантий безопасности», is a video chapter heading ("Переговоры по Украине и обсуждение послевоенных гарантий безопасности"), not Putin's words. `kremlin-81305-hits.txt`.

**Correction to the 11/27 and 11/29 counts:** both said "20 items dated 19.11 to 27.11". The news listing holds 21: 81301 (APEC plenary session, 19.11 05:45) was left out of both scans. It was read 11/19 (`../2026-11-19/kremlin-81301.txt`, 0 hits) and is scanned again today: 0 hits. Transcripts 81343 and 81344 (Brunei, 25.11) sit on the transcripts listing and were not in the earlier scans either: 0 hits today. No earlier conclusion changes.

**Not requested (known blocks):** mid.ru, tass.ru, mil.ru. **Not read:** the 30.11 items (out of YUR-008's window).
