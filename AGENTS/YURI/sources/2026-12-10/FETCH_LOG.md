# Fetch log 2026-12-10 (YURI catch-up on Will's word, in-session 09:31 ET)

Raw HTML, PDFs and page renders are kept off-repo in the session scratchpad; extracts are kept in `excerpts.txt`. Times are UTC: 14:31Z = 09:31 ET = 17:31 Moscow, Thursday 10.12. kremlin.ru, publication.pravo.gov.ru and government.ru: plain HTTP, User-Agent Mozilla/5.0, the same client string as every earlier YURI read (not varied). t.me public previews over HTTPS with the same string. No site showed a block page, a challenge or a refusal.

| Time | Request | Result |
|---|---|---|
| 14:31:35Z to 14:31:50Z | kremlin.ru events/president/news pages 1 and 2; events/president/transcripts; acts/news | 200 ×4. New since the 12/05 read (newest then 81472): news 81475, 81476, 81477, 81479, 81481, 81487, 81503, 81504, 81516, 81517; acts 81482, 81485, 81491 |
| about 14:32Z | kremlin.ru events/administration | 200. New: 81488, 81501, 81514 |
| 14:32:00Z to 14:32:25Z | the 16 new items above, one fetch each | 200 ×16. 81516 («Итоги года с Владимиром Путиным», 10.12) is a PARTIAL transcript: it ends «Продолжение следует» (to be continued) at the Interfax question on external management and the call-centre fraud question; 167 speaker turns at fetch. Every turn was keyword-scanned; the turns quoted in `excerpts.txt` were read whole. 81503 (Gerasimov, 09.12) read whole. 81475 (Talent and Success), 81477 (United Russia congress), 81487 (economic meeting), 81504 (Gold Star awards) keyword-scanned, 0 relevant. 81491 body not extracted (title read on the acts list) |
| 14:33:17Z | pravo documents/block/president and /government, index 1, pageSize 100 | 200 ×2. Presidential acts since №917: №924 to №928 (07.12), №932, №933 (08.12), 467-рп (07.12), 469-рп (08.12). Government acts dated 03.12 to 09.12 to №1703 and №3784-р; titles read where the list carries them |
| 14:33:38Z | pravo file/pdf for eo 0001202612070060 (Указ №925), 0001202612070061 (№928), 0001202612070040 (Пост. №1688), 0001202612070042 (№1689), 0001202612080022 (№1695), 0001202612080021 (№1694), 0001202612090030 (№1699), 0001202612050007 (№1679) | 200 ×8. No text layer. Rendered with pdftoppm and read visually: №925 2/2, №928 2/2, №1688 1/3 (title and operative ¶1), №1689 1/1, №1695 1/1, №1694 1/2. №1699 and №1679 not rendered (title only) |
| about 14:35Z | government.ru/news; news 60721 and 60724 | 200 ×3. 60721 (Novak fuel-market meeting, 10.12) and 60724 (OPEC+ 10th anniversary, 10.12) read whole |
| 14:35:54Z | t.me/s/MID_Russia and t.me/s/MariaVladimirovnaZakharova (public web previews) | 200 ×2. MID 97872 to 97897 (09.12 to 10.12); Zakharova 15517 to 15537 (08.12 to 10.12). Read whole: MID 97893; Zakharova 15523, 15526, 15531, 15532, 15533, 15535 |

**Secondary sources, labelled as secondary (WebSearch about 14:36Z, result summaries only, no pages opened):** Euronews 09.12, "Norway tracks Russian convoy in Baltic that turned back after Ukrainian strike"; Army Recognition and OCCRP (dates unclear) on heavy machine guns on the Kaliningrad LNG carrier Marshal Vasilevskiy. No Western coverage of the 10.12 broadcast was indexed at search time.

**Not requested (known blocks, unchanged):** mid.ru, tass.ru, mil.ru. **Not read:** the remainder of the 81516 transcript (not yet published at 14:32Z); Peskov's daily briefings; Zakharova's 09.12 briefing transcript (97882, headline list only).

**Re-fetch after CATO's review (Will's paste 10:44 ET), same client string, no block, challenge or refusal:**

| Time | Request | Result |
|---|---|---|
| 15:45:51Z | kremlin.ru events/president/transcripts/81516 (http) | 200, 319,531 B (sha256 538d2934…f8966). A second part is published, about 24,000 characters of text more than at 14:32Z; it still ends «Продолжение следует». New part keyword-scanned: 0 «Калининград», 0 «мораторий», 0 «перемир», 0 «Трамп», 0 «Искандер», 0 «Орешник»; «энергетик» once (nuclear energy with Iran). Read: Putin on Lukashenko's offer to come to Moscow with Zelensky, «Пусть приезжает» |
| 15:45:52Z | t.me/s/mod_russia?q=Калининград (Defence Ministry public preview, search) | 200, 217,832 B (sha256 2bb1aaf7…f9e7). 20 results, 2024-07-08 to 2026-12-10, newest post 69765 (10.12 09:40Z) relays Putin's Kaliningrad line («Россия усилит военную составляющую для обороны региона») and names no system or unit. Channel reachable and searchable: added to YUR-011's fixed channel set |
