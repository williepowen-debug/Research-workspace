# Fetch log 2026-12-16 (YURI wake on DOCKET line 1644, PROME prome-20e, Wed 16.12 midday ET)

Raw HTML and PDFs kept off-repo in the session scratchpad; verbatim extracts in `excerpts.txt`. Times are UTC: 16:51Z = 11:51 ET = 19:51 Moscow. One client string throughout (Mozilla/5.0, the desk's ordinary string, not varied). `PROME/registry/SITE_STOPS.md` searched first: no host below is listed as stopped. One request per URL, no retries.

| Time (UTC, 16.12) | Request | Result |
|---|---|---|
| 16:51:29Z to 16:51:35Z | kremlin.ru events/president/news pages 1 and 2; transcripts; acts/news; events/administration | 200 ×5. New since the 13.12 read: news 81528, 81531, 81532, 81533, 81535, 81541, 81551, 81560; acts 81539, 81540, 81545 to 81550, 81552 to 81559, 81561 to 81563; Administration 81536 to 81538, 81542. No item on a ceasefire |
| 16:52:00Z to 16:52:17Z | 81528, 81551, 81561, 81545 read whole; 81560, 81535, 81541, 81533 keyword-scanned; 81547 fetched, not read | 200 ×9. 81528 = Putin's G20 address (14.12). 0 «перемир», 0 «моратор», 0 «Калинингр» in all scanned |
| 16:51:36Z, 16:51:37Z | pravo documents/block/president and /government, index 1, pageSize 100 | 200 ×2. Presidential acts №937 to №962 and 470-рп to 483-рп (as listed); Government acts to №1738 and №3906-р |
| 16:53:34Z to 16:53:50Z; 16:55:39Z | pravo PDFs: Указ №952, №954, №955, №956, №957, 476-рп, 483-рп; Пост. №1728, №1734, №1735, №1738; Указ №492 (13.07.2026) | 200 ×12, scans, read visually: №952 1/1, №954 1/1, №957 1/1, 483-рп 1/1, №492 pages 2 and 3 of 3, №1728 pages 1 to 4 of 10; first page only: №955 (1/4), №956 (1/2), №1734, №1735, №1738. 476-рп fetched, body not read |
| 16:51:39Z, 16:56:12Z, 16:56:40Z | government.ru/news pages 1 and 2; news 60780 (Novak, fuel market, 16.12) | 200 ×3. Items 60742 to 60784, continuous with the 13.12 read: 0 «перемир», 0 «моратор», 0 «Калинингр» in headlines and summaries |
| 16:51:42Z, then about 16:52Z to 16:53Z | t.me/s/MID_Russia, then 17 further pages back by `?before=` | 200 ×18. Posts 97883 (10.12 04:30Z) to 98290 (16.12 16:29Z), 167 messages. **The 10.12 to 13.12 19:02Z gap is closed.** The id numbers missing between messages look like the parts of photo albums (inferred, not checked one by one) |
| 16:51:43Z, 16:54:51Z, 16:56:14Z | t.me/s/MariaVladimirovnaZakharova, three pages | 200 ×3. 15557 (13.12) to 15616 (16.12 09:43Z), continuous with the 13.12 read |
| 16:51:41Z to 16:54:26Z | t.me/s/mod_russia: latest page, the page before 69927, searches «Калининград», «перемирие», «прекращение огня», «коллегии» | 200 ×6. Kaliningrad search: newest still 69765 (10.12), names no system or unit. 69881 (14.12 13:00:56Z) = the holiday ceasefire order |
| 16:54:22Z | mid.ru/en/foreign_policy/news/2175092 (the MFA's transcript of Lavrov's press conference), ONE ordinary request under WQ-897 A; the host last refused this desk on 20.11 | **"Request Rejected" page (301 B). A stop again for this session; not retried** |
| 16:54:39Z to 16:54:41Z | karlof1.substack.com (machine English translation of the MFA transcript); jpost.com article-918351 (Reuters); opb.org (AP); aljazeera.com; irishtimes.com (Guardian) | 200 ×5, read |
| 16:55:40Z to 16:56:02Z | vedomosti.ru, dp.ru, tvrain.tv, themoscowtimes.com on Akzo Nobel | 200 ×4, read for that item |
| about 16:51Z to 16:56Z | WebSearch, result summaries only | Peskov 14.12 (Ukrainska Pravda, Censor.net, NV): a Christmas-truce statement 'as soon as the Russian side is ready'. Tambov governor Pervyshov: fire at an industrial site, Michurinsky district, site not named |
| about 16:55Z | `FORGE/tools/market-data/fetch.py price AKZA.AS` | 65.74, −1.23% on the day, dated 16.12 (Amsterdam line, quoted in euros; the tool prints a dollar sign) |

**YUR-011 coverage logged by this read (channel, days):** (1) kremlin.ru lists to 16.12 16:51Z; (2) pravo presidential and Government titles to 16.12; (3) government.ru news 60742 to 60784; (4) mod_russia search to 16.12 16:51Z; (5) MID 10.12 04:30Z to 16.12 16:29Z without a gap, Zakharova to 16.12 09:43Z. No qualifying text.

**Not requested:** tass.ru, tass.com, mil.ru. **Not read:** Peskov's own briefings; the MFA's Russian transcript of 15.12; Nebenzya's full 14.12 speech; untitled government orders; government amendment acts №1697, №1704, №1719 and №1721 beyond the title.
