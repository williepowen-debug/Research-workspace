# TERRY -> PROME: pre-open pass, Mon 2026-12-14 (resident; holding for the 09:40 ET ring)

> **SUPERSEDED IN PART, noted 2026-12-14 09:41 ET (`date`) by PROME prome-95f:** the level "KRE around $62.80 to $63.30 or higher" for the $1.05 cap ("Read in five lines" item 2, and "nearer $63" in "For Will") is WITHDRAWN by TERRY (its message of about 09:42 ET 12/14 after PROME's question; card § 4 marked by TERRY; the correction rides its row 908 packet). The card's corrected § 8f governs: on the 12/11 screen vols the mid is about $1.18 at KRE $63.01; a $1.05 mid needs about $63.75 or higher; mid plus $0.10 needs about $64.40 to $64.59; the ask side at Friday's widths is past the $65.00 void. Model figures, not quotes. Everything else in this memo stands.

**Written:** 2026-12-14 08:21 EST (`date`) · TERRY terry-95f, spawned by PROME prome-95f · Claude Code, Claude Opus 5.5 (model id claude-opus-5-5) · DOCKET line 1622, WILL_QUEUE row 908 · **NO ORDER. $0. No approved card term changed. No trigger met.**

**Boot:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1 page, `USER.md` 3 pages, `AGENTS/TERRY/CLAUDE.md` 5 pages, each read with `boot_read.py` to `eof: true`. `boot.py` rc 0 (ledger sweep clean; BOARD ID-diff clean, no 12/13 to 12/14 card names TERRY in its `action:` line). **Skipped, with reason:** `git pull` (brief § 2; PROME fetched 07:56 ET, 0 behind); `RISK_RULES.md` whole read, `RISK_SCORING.md`, `TRADE_CARD_TEMPLATE.md`, `RISK_RULES_CONSTRUCTION.md` (boot steps 3, 4, 7: no card built or sized this pass; read before any card); `paper_book_mark.py` (step 5b: option feed is zeroed before the open, see below; run at the 09:40 ring); corrections check (step 14) not run this pass, carried to closeout. Missing tools: none found; web tools not loaded (no fetch needed).

## 1. Read in five lines

1. Nothing is triggered. KRE's only pre-market indication is **$62.74 at 07:57 ET** (Yahoo 1-minute, zero reported volume) against Friday's close **$62.54 [12/11, regular session]**: an indication, not a trade.
2. Order 1 can become eligible today only after 09:30 ET, and green alone is not enough: the spread has to be offered at **$1.05 or less**, which on the card's own model needs KRE around **$62.80 to $63.30 or higher** (card § 4, Black-Scholes at the 12/11 vols, not a quote).
3. Order 2 **cannot** be eligible today: it needs a KRE close under $61.99 first, and the last close is $62.54.
4. The Gulf escalation and Athene's breach filing: **NO CARD** on both (§ 3).
5. The option feed is zeroed before the open (`chain_fetch.py` 08:20 ET: both legs `DEAD`, bid 0.00 / ask 0.00, freshest trade 12/11 16:12; exit 2 by design). The first usable quote is after 09:30 ET.

## 2. KRE order 1 at the open: what must be true, all at once (card § 2, § 4; `GATE-TERRY-KRE-FOLLOW-01`)

| Condition | Today's state before the open |
|---|---|
| A regular session (09:30 to 16:00 ET), Mon 12/14 to Thu 12/31 | Opens 09:30 ET |
| KRE trading **above $62.54** (Friday's close) | Pre-market $62.74 at 07:57 ET, indication only |
| KRE between **$61.00 and $64.50** | Yes on the indication |
| KRE **not under $60.00** | Yes |
| Spread (buy Jan-15-2027 62 put, sell 58 put) at a **net debit of $1.05 or less** on Will's broker, one complex Day limit order | UNKNOWN until the open; 12/11 after-close screen mid $1.31, worst cross $1.71 |
| A **two-sided quote on both legs** | UNKNOWN until the open (pre-open feed zeroed) |
| **No void:** no KRE close at or above $65.00 since approval; no bank, credit or funding event named by REGINALD or LIQUID | No close ≥ $65.00 (12/11 $62.54). A named event: REGINALD answers in its own pre-open pass; TERRY does not judge Huntington for it |

Order 2 (≤ $1.45, KRE $60.00 to $61.99, first green session after a close under $61.99): **not eligible today, by construction.** If KRE closes today under $61.99, order 2 can be eligible on Tue 12/15 if that session is green; row 908 (order 2) is still unruled and Will said it waits for TERRY's Monday read.

## 3. Tradeability reads on the two morning findings

| Finding | Read | Why |
|---|---|---|
| **Gulf escalation** (FALCON 12/14: Kuwait air-base drone claim, intercept confirmed, hit only claimed; tanker hit off Limah; claimed US strike on Hengam unacknowledged) | **NO CARD** | No barrel lost: no Gulf production, terminal or loading halt stated (FALCON; FAL-08 not engaged). Brent BZ=F **$85.38 (+0.72%) at 08:19 ET**, vendor last, contract UNKNOWN in the feed: the tape is not pricing a supply loss. Energy is **STAND DOWN under WQ-192** unless BRENT grades its BG-02 met; that grade is BRENT's (live this morning). The asymmetric tail FALCON names (a confirmed US casualty or a Gulf oil-asset hit) is already the event the existing USO watch item keys on (`LOOK-USO-GHAWAR-DEC04`, CAL-0016 at 0.15, graded 12/18); no second item. Held USO calls `[POSITION_STATE_UNKNOWN]`. Logged in `combo:gulf-escalation`. |
| **Athene breach 8-K** (07:31 ET; data of "a substantial number of individuals", no funds loss) | **NO CARD** | A cost and litigation event, not a funds or liquidity event (CYPHER). Base rate for breached firms that are not the attack vendor: −0.1% to −0.7% (KB-CYP-003). Apollo (APO) pre-market **$109.91 at 07:37 ET** (−0.85% vs $110.85 [12/11 close]), indication only. Will's one Apollo put on the 12/02 mirror is the $95 strike (FORGE `[12/02 intraday]`, mark $0.10): about 14% below the indication; this news does not change that line's arithmetic. No sell-or-roll plan (USER.md). |

## 4. The rest of the inbox (11 packets, all drained to `processed/`)

| Sender | Read |
|---|---|
| CYPHER (cyber cluster) | NO CARD (above). HBAN pre-market $12.90 at 08:18 ET vs $12.64 [12/11]. Logged in `combo:bear-premise-erosion` as counterevidence (no funds leg) |
| FALCON (Kuwait, Limah) | NO CARD (above) |
| HAWK (Saudi supply skew) | NO CARD: a skew, not a direction; OPEC's report today and Ghawar nights are BRENT's. Logged |
| FERT (Missouri suit vs CF and others) | NO CARD: unsized, slow, damages not stated; no live CF price read |
| HOMER (ICE home prices +0.25% YoY) | NO CARD today: the dated events are ICE December (about 1/11 to 1/14) and Case-Shiller 12/29; a builder idea, if any, is a later pass |
| ORACLE (January hike odds 74 / 77.5, context) | The Fed card (`IDEA-FED-NOJANHIKE-DEC08`, in rework, not approved) stays void by its own cancel line above 65; ORACLE's graded read is 10:15 ET today |
| QUBE (line E 28%, bounce-put read) | QQQ card terms unchanged; line E is unregistered and nothing is built on it. QQQ pre-market $640.25 at 08:19 ET vs $640.57 [12/11]; trigger is a CLOSE $652.00 to $664.00 above the prior close |
| SAM (Tankan, yen long nearly gone) | NO CARD: the yen idea is shelved (`IDEA-FXY-OCT20`); a 12/18 hike is close to priced on SAM's own read |
| VULCAN (CoreWeave loan, Oracle checklist) | Applied to the CoreWeave card's do-not-trade line: still **UNDETERMINED** (spread leg met; the 98.75 issue price is a relay). VULCAN's mechanism withdrawn adds to the PASS. Oracle checklist read for line 1547 (Tue 12/15) |
| YURI (truce text scoped to the front line) | NO CARD (no investable surface; pricing channels are BRENT's) |
| ZHAO (G20, Trump–Xi, January clocks) | NO CARD: the QQQ card keys on no trade-policy term |

## 5. What TERRY reads at about 09:40 ET (card § 8g, row 908)

1. `chain_fetch.py KRE 2027-01-15 --type put --legs 62,58 --no-cache`: bid, ask, half-width, implied vol on both legs, with the time. Half-width ≤ $0.05 a leg leans keep for order 2; ≥ $0.15 leans withdraw; between, no lean from width alone.
2. KRE last and colour against $62.54, $61.00, $64.50, $60.00, and the net debit against $1.05: whether order 1 is eligible at that minute (told to PROME at once if yes, before any memo).
3. Flagstar (FLG) option chain: volume against open interest, puts against calls.
4. The 903 practice entries (paper only) for this card and the CoreWeave card at the first observed ask.
5. REGINALD's answer on "any named event" read at its artifact before anything is called eligible.
Second read about 15:30 ET; the row 908 packet (`..._from-TERRY_kre-session-read-row908.md`) after both reads.

## For Will

Nothing fires before the open. The KRE order you approved (order 1) can only come alive after 09:30 if KRE trades above Friday's $62.54 AND the put spread is offered at $1.05 or less, which likely needs KRE nearer $63; the second order cannot come alive today at all. The Kuwait strike claim and Apollo's insurer breach do not make a trade: no oil was lost, and breaches like Athene's have moved stocks less than 1% on the record.

```
STATUS: PARTIAL — pre-open leg DONE; resident, holding for the 09:40 ET and after-close rings (row 908 read not yet taken)
CHANGED: AGENTS/TERRY/SIGNALS.tsv (2 combo rows); CRWV card note (no term); 11 packets -> inbox/processed/; this memo
RESULT: no trigger met; order 1 conditions stated; order 2 not eligible 12/14; Gulf and Athene NO CARD; 11/11 drained
GAPS: option feed zeroed pre-open (first quote after 09:30); RISK_RULES/SCORING/template reads and corrections check deferred
WILL_NEEDS: none now (row 908 comes after today's quote read)
FOLLOW-UP: 09:40 ET live read (§ 5); ~15:30 ET read; row 908 packet; after close: line 1622 items
```
