# A7 — event box for QQQ's ten largest companies (2026-12-02)

**Built:** 2026-12-02 21:36 ET by QUBE. **Rebuild:** `.venv/bin/python -I AGENTS/QUBE/collection/2026-12-02_A7_event-box/scripts/build.py` (ranks by A2's drift-estimated weights).
**Sources:** LAST REPORT from SEC EDGAR submissions (declared contact): the latest 8-K carrying Item 2.02 and the latest 10-Q/10-K: PRIMARY. NEXT EARNINGS from Yahoo's calendar: **vendor estimate, UNCONFIRMED** (investor-relations pages not checked). Micron 12/17 also appears in VULCAN's catalyst row: two sources agree.

| Company | Weight (est.) | Last results 8-K | Last periodic (period) | Next earnings (vendor, UNCONFIRMED) |
|---|---|---|---|---|
| Apple | 8.68% | 2026-11-02 | 10-K 2026-11-03 (2026-09-26) | 2027-01-28 |
| Nvidia | 6.40% | 2026-11-17 | 10-Q 2026-08-26 (2026-07-26); the next 10-Q is due about 12/04 (VULCAN) | 2027-02-24 |
| Microsoft | 5.98% | 2026-10-28 | 10-Q 2026-10-28 (2026-09-30) | 2027-01-27 |
| Alphabet | 5.76% | 2026-10-28 | 10-Q 2026-10-29 (2026-09-30) | 2027-02-03 |
| Amazon | 4.80% | 2026-10-29 | 10-Q 2026-10-30 (2026-09-30) | 2027-02-04 |
| Micron | 3.86% | 2026-09-30 | 10-K 2026-10-09 (2026-09-03) | **2026-12-17** (VULCAN agrees) |
| Tesla | 3.78% | 2026-10-21 | 10-Q 2026-10-22 (2026-09-30) | 2027-01-27 |
| AMD | 3.54% | 2026-11-03 | 10-Q 2026-11-04 (2026-09-26) | 2027-02-02 |
| Meta | 3.26% | 2026-10-21 | 10-Q 2026-10-22 (2026-09-30) | 2027-01-27 |
| Walmart | 2.90% | 2026-11-19 | 10-Q 2026-11-30 (2026-10-31) | 2027-02-18 |

**Read:** before the January cluster, the only top-10 results inside QUB-01's window are Micron's (12/17), plus Nvidia's 10-Q filing (about 12/04, a filing, not results). Seven of the ten report between 1/27 and 2/04, after QUB-01 resolves (1/15). SpaceX (11th, about 2.76%) is not in the box.

## Manifest (sha256 at commit)

| File | Bytes | sha256 |
|---|---|---|
| `event_box.csv` | 1,328 | fc4ca207b96e6e54f423a9aed18cedb1b6940f11a99bb1ad662a9a5866572aeb |
| `scripts/build.py` | 3,017 | a0fe278c86489767175cd453b49a471843770a9b48ee118d03ab5c51e31b1007 |
| `sources/sec_submissions_AAPL.json` | 3,685 | 59ab7c72850148596f071d2209890da0369e9798e96e4c61fca6f125236952f2 |
| `sources/sec_submissions_AMD.json` | 3,718 | 92ce5b9b915f8fa40218dd9e06a9b814ed55d22c44863cc80a9493f54bce5177 |
| `sources/sec_submissions_AMZN.json` | 3,631 | d4e15725e78406321a3cf01f6b23167cf593924e5ac19a20076638a504102dfa |
| `sources/sec_submissions_GOOGL.json` | 3,704 | 517f31e3fa41862ca06af1290c4e9a142b3b7724cad4b075b9a62969f8f685bf |
| `sources/sec_submissions_META.json` | 3,635 | a1863ca396afdd77608583805f555b57f66a76fa0e0a5e526a6931a4d38403a3 |
| `sources/sec_submissions_MSFT.json` | 3,769 | 1e9b1f7ab797d7bb8c6552349f1f129835cf42e4e36f9f458f2ca7a71b422a69 |
| `sources/sec_submissions_MU.json` | 3,748 | 0fe90dafec96157823b8400393dd587cc9a1d49442a3f1c135b165fb2760cf05 |
| `sources/sec_submissions_NVDA.json` | 3,821 | a8351c8fa88bc4aa0404466c1ca14785eb45fe61458dcf6cebf8da914fe7bc00 |
| `sources/sec_submissions_TSLA.json` | 3,771 | 30b72287805af1937bbfcd07f18cfb36acd799fdea762026e42d47c91fe5c08f |
| `sources/sec_submissions_WMT.json` | 3,680 | 742d8c40e6bca71d93dfd107a47a6cc0f5184d8cb13c2a713fcd99e65123b65a |
| `summary.txt` | 1,230 | 232376f190be95c7a8e71a2d08c984119757d049dc65a6331b544a1dd2179bb3 |
