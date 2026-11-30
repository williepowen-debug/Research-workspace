# Fetch log 2026-11-29 (YURI Sunday-night session, PROME prome-54 letter)

Raw HTML kept off-repo in the session scratchpad; text extracts here. Times UTC (2026-11-30T03:55Z = 22:55 ET Sunday 29.11 = 06:55 Moscow Monday 30.11). All requests plain HTTP with User-Agent Mozilla/5.0 unless stated.

| Time | Request | Result |
|---|---|---|
| 03:55:19Z | kremlin.ru events/president/news pages 1 and 2; acts/news page 1 | 200 x3. Newest news item 81372 (27.11 23:40 Moscow, edited 28.11); no item dated 28.11 or 29.11. `kremlin_listings.txt` |
| 03:55:36Z | Cache variation: kremlin.ru news `?x=<epoch>` | 403 (162 B): the query-string form is refused; not retried |
| 03:55:36Z | https://kremlin.ru/events/president/news | curl 000 (no connection), as on 10/12 |
| 03:55:36Z | http://www.kremlin.ru/events/president/news | 200, same newest item 81372: the Russian listing is not a stale per-URL copy |
| 03:55:36Z | http://en.kremlin.ru/events/president/news | 200, newest 81375 "Greetings to Yevgeny Mironov" (29.11): a greeting, which the Russian site files under events/president/letters |
| 03:55:36Z | kremlin.ru news/81373 to 81376, 81378, 81380 | 404 x6 on the news path |
| 03:56:31Z | kremlin.ru events/president/letters listing; letters/81373, 81374, 81375 | listing 200 (newest 81374); 81374 200; 81373 and 81375 404 on the letters path |
| 03:56:39Z to 03:56:59Z | kremlin.ru events/president/news items dated 19.11 to 27.11: 81302 81303 81305 81308 81313 81316 81318 81323 81329 81337 81341 81342 81347 81350 81358 81359 81369 81370 81371 81372 | 200 x20. Full-text scan of the article body for НАТО, нерасшир, вступлени, Основополагающ, 1997, конфигурац, 2021, гарантии/гарантий безопасности (YUR-008) and Крымск, ответ (YUR-010). NATO-term hits only in 81305; Крымск hits only in 81305 (19.11, out of YUR-010's window). Excerpts `kremlin-81305-excerpts.txt` |
| 03:57:41Z | publication.pravo.gov.ru documents/block/president and /government; government.ru /docs/ and /news/ | 200 x4. Presidential titles still end at Указ №883 (26.11); government acts to №1607 (28.11). `pravo_listings.txt` |
| 03:58:13Z | government.ru/news/60594/ and /60593/ (Novak, OPEC+ 29.11) | 200 x2. Texts `govru-news-60594.txt`, `govru-news-60593.txt` |

**Not requested (known blocks, not retried):** mid.ru, tass.ru, mil.ru. **Not read tonight:** MFA and Zakharova Telegram (read 11/27), Peskov's briefings, the bodies of Указ №872 (Arctic strategy) and government №1602 to №1607.
