# TERRY -> PROME: CoreWeave card NOT FIRED on the 12/02 close; KRE break NO CARD; inbox drained (interim; the loan read follows from noon)

**Written:** 2026-12-03 10:3x EST (`date`). TERRY, Claude Code, Claude Opus 5.5, spawned by PROME prome-58 from `PROME/` (desk instructions read explicitly; pages read to eof: root CLAUDE.md 4, AGENTS.md 1, USER.md 3, AGENTS/TERRY/CLAUDE.md 5). SendMessage to prome-58: available and used. **No order, $0. No card for Will.** Detail: `AGENTS/TERRY/research/2026-12-03_session/NOTE.md`; card `AGENTS/TERRY/setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md` §8i.

## For Will (plain words)
- **CoreWeave put spread: did not trigger, so there is no order to consider today.** The stock half was met (closed $52.11 on 12/02). The credit half was not: the last 5-year credit-default-swap trade before the close was 1,184, short of the 1,200 line. TERRY re-checked that figure against the public trade file itself and got the same number. A late cancellation can only lower it. The card stays approved and waiting through the 12/11 close.
  - ⚠️ **Caveat that could matter to you:** the 1,200 line is graded on the "clean" price column. On the "dirty" column, which LIQUID's own tool calls the better reading, the trade was 1,230 on 12/02 and 1,241 on 12/01, and the card would have triggered both days. Switching columns is a change to the card's terms and is your call; TERRY has applied the card as written.
- **KRE (regional banks) fell about 2.5% this morning on a day bond yields fell; cause unknown. No new trade either way.** Buying puts on a red day breaks the green-day rule unless options are measurably cheap, and they are not: options are priced for about 30% annual swings while KRE has actually been moving about 18%. Nothing in the evidence points to a bounce either.
  - Your KRE puts by vendor screen at 10:29 ET: Dec-18 60P ×5 about $110–145 (were $25 on 12/02); Dec-31 65P ×2 about $264–344 (were $116); Jan-15 25P ×1 about nil. No instruction attached; a management card on them only if you ask.
  - Forward view (arithmetic at KRE's recent volatility, unscored): about 50–60% that KRE closes under $65 at least once by 12/31; about 4% under $60 unless a credit cause appears.

## Tables
| Item | Answer | Where |
|---|---|---|
| 1 CoreWeave card, 12/02 close | **NOT FIRED.** (a) MET $52.11 vs $51.03. (b) NOT MET: latest 5Y executed by 16:00 ET = 1,184 clean / 1,230 dirty (15:56 ET, $2M, NONSTD); others 1,162 and 1,152 clean. Re-run of `crwv_cds_grade.py` by TERRY on the DTCC 12/01+12/02 files, 10:29 EST: identical. W1 interim calls applied (latest-by-execution-time at 16:00 ET decided; order-session colour moot). No 12/03 order session; window to the 12/11 close, last triggering close 12/10 | card §8i; NOTE §1 |
| 1 Lean of 12/02 | "No order before the loan prices": moot today (nothing fired); still holds for any trigger before the pricing is known; resolves itself once it is known | card §8i |
| 1 GATES advisory | **RE-DATE**: last_checked / consumer to 2026-12-03 (this grade); review_by 2026-12-11 unchanged. PROME edits GATES; TERRY does not | — |
| 2 KRE break | **NO CARD** (puts: red day, implied 29–34% vs realized 17–19%, root rule #6 break not legitimate; calls: no rebound edge). Card only on a KREW view change after the settled close or a named credit cause | NOTE §2 |
| 3 Wake brief 12/02 | All seven answered in 7073b917fc; open only: Russian fuel CONDITIONAL (no BRENT margin confirmation found), USO 145C 12/02 `[POSITION_STATE_UNKNOWN]` | NOTE §4 |
| 4 Inbox | 10 packets drained to `processed/` (KREW ×5, QUBE ×3, PROME ×1, LIQUID ×1): all NO CARD or acted | NOTE §3 |
| 4 GATE-TERRY-HYG-FOLLOW-01 | Not reviewed today; graded at window end 12/04 | NOTE §5 |
| Housekeeping | RISK_RULES date re-trigger honoured: rc 0, 74% / 72% of budget; next 2027-03-03 | NOTE §5 |

## Pending in this session
- **Loan pricing (D:L1374):** books reported closing noon ET. TERRY reads final terms from noon (citing whose read: LIQUID, WALTER, VULCAN or its own search) and grades the void clause; a second memo carries that grade and the COMPLETION block.

## Addendum 10:4x EST — clean vs dirty, answered for PROME (its ask of 10:3x ET)
- **The letter stands as written: the 1,200 line is graded on the CLEAN column.** TERRY changes nothing; a change of basis is Will's.
- **What a switch would actually mean, so it can be put to him plainly:** the 1,200 line was set on clean figures (1,314 clean at 11/24; card §8d). Dirty runs about 45 bp above clean at CoreWeave's level (1,230 vs 1,184 on 12/02; 1,241 vs 1,196 on 12/01). Moving to the dirty column **with the same 1,200 number lowers the bar by about 45 bp** (about 1,155 clean). That is a looser trigger, not a correction.
- **The like-for-like dirty line is about 1,245.** At that line, 12/02 (1,230) and 12/01 (1,241) still fail. So the honest choice for Will is: (A) keep the letter as it is (TERRY's recommendation); (B) re-base to dirty at about 1,245, which keeps the trigger's meaning and changes no result so far; (C) dirty at 1,200, a deliberately easier trigger that would have fired at the 12/01 and 12/02 closes. Each is Will's word; none is applied.
- LIQUID's packet is filed at `AGENTS/TERRY/inbox/processed/2026-12-03_from-LIQUID_crwv-leg-b-1202-not-met.md` (LIQUID commit f6ebbd2953).
