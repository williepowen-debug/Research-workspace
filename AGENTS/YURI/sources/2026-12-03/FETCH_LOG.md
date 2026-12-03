# Fetch log 2026-12-03 (YURI, YUR-010 due-date read; PROME prome-58 wake, DOCKET L1207)

Raw HTML, PDFs and page renders are kept off-repo in the session scratchpad; extracts are kept here. Times are UTC: 15:32Z = 10:32 ET = 18:32 Moscow, Thursday 03.12. All requests were plain HTTP with User-Agent Mozilla/5.0.

| Time | Request | Result |
|---|---|---|
| 15:32:03Z | kremlin.ru events/president/news, pages 1 to 3; events/president/transcripts, page 1; events/president/letters, page 1 | 200 ×5. The newest news item is 81456 (03.12). In-window news items (20.11 to 03.12): 30. Transcripts-only items in the window: 81343, 81344, 81415. |
| 15:32:15Z to 15:33:13Z | 33 items: news 81308 81313 81316 81318 81323 81329 81337 81341 81342 81347 81350 81358 81359 81369 81370 81371 81372 81376 81378 81379 81381 81412 81414 81419 81426 81430 81431 81438 81439 81456; also 81343, 81344 and 81415 | 200 ×30. 81343, 81344 and 81415 returned 404 on the /news/ path, then 200 on /transcripts/ (re-fetched about 15:33:20Z). Each body was full-text scanned; see `scan_results.txt`. |
| about 15:33:40Z | events/president/letters: 20 greetings dated 24.11 to 03.12 (81326 to 81445) | 200 ×20. All 20 scanned. The only "ответ" hits are «ответственн…». 81416 and 81417 award the guards title to an SAM regiment and a motor-rifle division and name no act. |
| 15:35:00Z | publication.pravo.gov.ru documents/block/government and /president (page 1 each); government.ru/news | 200 ×3. The president block runs to Указ №917 (03.12). The government block runs to №1657 (02.12) and 3619-р. |
| 15:35:25Z | pravo file/pdf for eo 0001202612030011 (Указ №914), 0001202612020039 (459-рп), 0001202612030017 and 0001202612030012 (462-рп) | 200 ×4. No text layer. №914 (4 pages) and 459-рп (1 page) were rendered with pdftoppm (now installed at /usr/bin) and read visually: 4/4 and 1/1. 0001202612030017 is Указ №915 (03.12: migration commission membership, adds the Deputy PM and Finance Minister, restates ¶6, voids ¶14), read 1/1; nothing relevant. 462-рп (БМ-Банк) is title only. |

**Secondary sources, labelled as secondary (WebSearch 15:36Z, result titles and summaries only, no pages opened):** Lloyd's List (LL1157629, LL1158602) reported a Mintrans DRAFT decree to simplify Russian flagging and an estimate of up to 1,000 ships; CREA's 09.2026 briefing says reflagging subsided pending that draft. Peskov on an energy truce: nothing dated after 20.11 was found by this search (latest Sept–Oct 2026).

**Not requested (known blocks):** mid.ru, tass.ru, mil.ru. **Not read:** Peskov's daily briefings and any Ushakov remarks published outside kremlin.ru.
