# WQ-763 B M1 grade bundle, 2026-11-29 (MIDAS, read 21:15-21:16 ET Sunday)

Instrument (Will, WQ-763 B, 2026-11-29 15:23 ET): Yahoo GCZ26.CMX daily bar read after the session, cross-checked against a Hammerstone/eOption "settle" figure where one exists, carried as MIRROR. Real-yield leg: US Treasury daily real par yield curve, 10 YR column (PRIMARY).

| File | What | Read |
|---|---|---|
| `vendor_bars_yahoo_reread.tsv` | GCZ26.CMX and GCG27.CMX daily bars 10/20-11/29 via yfinance (the FORGE client's library), MIRROR | 21:15:52 ET 11/29 |
| `treasury_real_2026.csv` | Treasury real par curve 2026, one request, client `research-bot/1.0`, HTTP 200; latest 11/27 = 2.79 | 21:16 ET 11/29 |
| `eoption_november-{10,25,27}-2026.extract.txt` | Hammerstone closing commentary on eOption, one request each, HTTP 200; raw HTML (about 190-200 KB each) hashed in `hashes.txt`, then moved to trash, per the 11/29 probe convention (MIRROR editorial; the broker disclaims it) | 21:16 ET 11/29 |
| `grade.py` → `grade_table.tsv` | Session-by-session test: close < $4,050 AND real 10Y >= 2.40 | 21:17 ET 11/29 |
| `hashes.txt` | sha256 of the raw files | |

Findings:
- Hammerstone "December gold ... to settle at" figures: 11/10 $4,030.20, 11/25 $3,535.80; both equal the vendor bar to the cent. The 11/27 half-day review gives no gold settle figure (vendor alone for that date, which the ruling allows). 10/22, 10/30 and 11/20 matches are in `../2026-11-29_settlement-source-probe/` (10/23 at the 10/26 review).
- GCZ26 closes unchanged from the 13:34 ET probe read for every date through 11/27. Two vendor oddities, neither touches a close: (1) the 11/27 volume now reads 124,601 for GCZ26 and 256,159 for GCG27, exactly the 11/25 figures (the 13:34 read had 23,275 and 228,331), so the vendor copied the volume; (2) a bar dated 11/29 (GCZ26 $3,669.50, volume 178) is the Sunday evening session, which belongs to the 11/30 session, and is EXCLUDED.
- No Treasury print 11/11 (Veterans Day); the 11/10 print (2.78) is carried for that session, flagged in the table.
