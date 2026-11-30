---
signal_id: "SIG-W-20261130-009"
date: "2026-11-30"
timestamp: "2026-11-30T02:23:59Z"
dispatched: "2026-11-30T02:23:59Z"
source: "unctad.org/system/files/official-document/rmt2026_en.pdf (read 2026-11-30); text kept at AGENTS/WALTER/research/2026-11-30_walter-7d/UNCTAD-RMT2026-full-text.txt"
origin: ["UNCTAD Review of Maritime Transport 2026, FULL report rmt2026_en.pdf (HTTP 200, 14,523,444 B, sha256 prefix d2da063161f8ec24), text read by WALTER before 2026-11-30T02:23:59Z (dispatch clock) (P: page read)", "PROME prome-54 message 21:23 ET 11/29 (same PDF, text-extracted 21:22 ET)"]
action: ["BRENT"]
info: ["FALCON", "ISHM", "CARL", "ZHAO", "HENRY", "RED"]
precedence: "ROUTINE"
signal_type: "correction"
confidence: 0.95
confidence_language: "quotes read in UNCTAD's full report"
resources: 1
safety_net: "clear"
cluster: "IRAN_HORMUZ"
domain: "OIL_ENERGY"
entities: ["UNCTAD", "Review of Maritime Transport 2026", "Strait of Hormuz", "Clarksons Research"]
word_count: 243
dispatch_note: "Own correction, STRENGTHEN: two unverified host figures confirmed at the full report, one attribution sharpened. Recipients = card 006's. R1 COR-20261130-02 and the banner on 006 in the same commit."
event_window: "closed"
corrects: ["SIG-W-20261130-006"]
corrects_direction: "STRENGTHEN: 37% (seaborne crude share, not oil supply) and 36% container orderbook confirmed in the full report; ton-mile +1.5% is Clarksons' projection quoted by UNCTAD; $1M-a-day tanker claim still not found"
kill_strings: ["NONE — strengthening correction; the superseded text is an 'unverified' label, not a wrong literal"]
---
# CORRECTION (STRENGTHEN) of 20261130-006: two figures the card marked unverified are in UNCTAD's full report. Hormuz 'normally handles 37 per cent of global seaborne crude oil trade and 19 per cent of oil product trade' (a SEABORNE CRUDE share; the overview's 'about 20 per cent of the global oil supply' is a different denominator); container orderbook '36 per cent of the active fleet in 2026' (11% in 2020-21). Ton-miles +1.5% is Clarksons Research's projection as quoted by UNCTAD. '$58,000 to over $1M a day' still not found

# Correction of SIG-W-20261130-006 (direction: STRENGTHEN)

| Claim | Card 006 said | UNCTAD full report says | Now |
|---|---|---|---|
| Hormuz share | host's 37% 'NOT in the overview; unverified' | 'The Strait normally handles 37 per cent of global seaborne crude oil trade and 19 per cent of oil product trade (Clarksons Research, 2026e, UNCTAD, 2026b)' | **CONFIRMED as a seaborne-crude share.** Two denominators, never blended: 37% of seaborne crude trade; about 20% of global oil supply (overview) |
| Container orderbook | host's 36%, 'unverified, search summaries conflict' | 'increasing sharply to 36 per cent of the active fleet in 2026' (from 11% in 2020-2021) | **CONFIRMED.** The 14% in a search summary was a different figure |
| Ton-miles 2026 +1.5% | 'Clarksons data through July' | 'UNCTAD projects trade volumes to remain broadly unchanged, while Clarksons Research projects ton-mile growth of 1.5 per cent' | **Attribution sharpened:** the 1.5% is Clarksons' projection, quoted by UNCTAD |
| Tanker '$58,000 a day to over $1M a day' | host's, unverified | text search for '58,000' and 'million a/per day': zero hits (charts not read) | **Still unverified (search not found)** |

- Every other figure on card 006 matches the full report (PROME's check, and the overview read).
- The 0.35% least-developed-country price figure (host said 35%) stands as corrected on card 006.
- Caught by PROME prome-54 on Will's ask; quotes re-read by WALTER in the PDF.
