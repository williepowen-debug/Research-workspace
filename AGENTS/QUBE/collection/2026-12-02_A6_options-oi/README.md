# A6 — QQQ options open interest, plain (2026-12-02)

**Built:** 2026-12-02 21:29 ET by QUBE. **Rebuild:** `.venv/bin/python -I AGENTS/QUBE/collection/2026-12-02_A6_options-oi/scripts/build.py` into a NEW dated folder (a chain snapshot cannot be rebuilt for a past date).
**Source:** Yahoo option chain via `yfinance`, all 28 listed expiries 2026-12-03 to 2029-01-19, read the evening of 12/02: open interest is the vendor's latest, most likely 12/01 end-of-day (OCC publishes before the open). One vendor, REPORTED-ONLY.
⛔ **Plain open interest only.** No gamma, flip, wall or dealer-positioning claim (HENRY's), no implied volatility (VIOLET's).
**Read:** total open interest calls 6,685,355, puts 7,749,957 (put/call 1.16). Largest expiry Dec 18 (4.00M contracts), then Jan 15 2027 (1.97M). Largest strikes, first 21 expiries: puts 650 (287,039), 600, 550, 670; calls 700 (265,210), 715, 680, 800.

## Manifest (sha256 at commit)

| File | Bytes | sha256 |
|---|---|---|
| `oi_by_expiry.csv` | 877 | 4914be623743be38c786a3e3cc055da180d8b8036f0db0168afac967d392be35 |
| `oi_by_strike_first21expiries.csv` | 7,551 | 4a01839a9d7c69a706cf4e4f7b5704ca43d496f6b11206ce7e4faa5dacb53385 |
| `scripts/build.py` | 2,663 | b1176918a25f8df94955ab13abb0d3197d538c077e63d521b1aaba28ce7532a0 |
| `sources/qqq_chain_oi_vendor.csv` | 623,367 | fa24db6283cf2f84bbdb83e94127541f671422033d138f3c5d7e65bddc4ea3d4 |
| `summary.txt` | 1,039 | fb79db28d5101c8f8a9d04c89cfe32077daaff5440b6f8b34481bec9f10f1b25 |
