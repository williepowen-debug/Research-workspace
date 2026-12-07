# REG-38 basket ex-dividend check, windows ending 12/07 to 12/11 (D:L1457 prep)

Written 2026-12-07 10:06 ET (`date`), before the 12/07 close. **Why it matters only one way:** a missed ex-date makes the price return understate the holder's return. So it can turn a price-basis fire (−2.00% or lower) into a non-fire, but it cannot turn a non-fire into a fire.

| Name | Next or last date found | Inside 12/03 to 12/11? | Basis |
|---|---|---|---|
| ZIONP | ex 12/01 | No | KB ML-REG-364 (12/02), vendor column matched my 12/01 read |
| KEY-PI | ex 11/30 | No | KB ML-REG-364 |
| WAL-PA | record 12/15 | No | WAL 8-K of 10/30/2026, read at issuer 12/02 (ML-REG-364) |
| VLYPO, VLYPP | record 12/15, payable 12/30 (Series A $0.517321; Series C $0.515625) | No | Valley release 10/20/2026 (issuer PDF on q4cdn), search snippet, not opened in full |
| HBANL, HBANM | record 1/01/2027, payable 1/15/2027 (six series) | No | Huntington release 10/22/2026, ir.huntington.com, search snippet; snippet names Series H, J, L only, so 'six series' covers HBANM by inference |
| TFC-PR | record 11/13, paid 12/01 | No | Truist release 10/27/2026, media.truist.com, search snippet |
| OZKAP | record 11/02, paid 11/16; next declaration about 1/02/2027 | No | Bank OZK release 10/01/2026, ir.ozk.com, search snippet |
| CFG-PE | December-cycle declaration NOT FOUND; pattern: record about the 21st of Mar, Jun, Sep (9/21 for the 10/06 payment) | No, INFERRED from pattern | Citizens releases 5/04 and 8/03/2026, investor.citizensbank.com, search snippet |

**Result:** no ex-date inside any REG-38 window ending 12/07 to 12/11; CFG-PE inferred from the pattern, not confirmed. If CFG-PE alone decides a fire, open its December declaration first.
