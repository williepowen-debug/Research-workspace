# Do the gauges we track say anything the VIX level does not? (2026-12-22)

**Answer: not reliably, at one month.** Design fixed in `test.py` before the first run. Seven gauges: SKEW, VVIX, MOVE, VIX9D/VIX, VIX3M/VIX, OVX, COR1M. The rule set in advance: credit a gauge only if it holds in both eras (before and since 2018) after removing VIX and recent S&P movement. **None did at p 0.05.**

- **VIX itself is the strong gauge for how much the S&P will move:** rank correlation +0.73 with the next 21 sessions' realized volatility. It says little about direction (+0.20 with the S&P's worst fall).
- **SKEW:** high readings were followed by a 30% VIX jump 26% of the time v 27% on like-VIX days, and by a 5% S&P fall 4% v 17% (p 0.01; since 2018 0% v 19%, p 0.11, n 14). If anything the opposite of a warning.
- **MOVE:** since 2018 a higher reading went with slightly more S&P movement (+0.15, p 0.03); before 2018 nothing (+0.05). High readings: VIX +30% 15% v 26%, n 20.
- **Curve inversion (VIX3M/VIX lowest tenth):** S&P fell 5%+ after 42% v 21% since 2018 (p 0.05, n 19); 29% v 17% over all years (p 0.10). Weak, and it did not show in the both-era test.
- **VVIX, VIX9D/VIX, OVX:** nothing that holds in both eras.
- **COR1M lowest tenth:** VIX +30% within 21 sessions after 56% v 37% (p 0.01, n 41). `cor1m_check.py`, run after seeing that, says fragile: it survives matching on realized volatility and a 20% cut-off, but vanishes with a one-year ranking (36% v 36%), at VIX +50% (20% v 18%) and at 60 sessions (50% v 50%). A lead, not a signal. Not in that zone now: 12.38 [12/21] against a line of 7.72.

**Limits:** about 60 cells, so 3 or so look significant by luck. MOVE is one source. High yield spreads and futures positioning are NOT tested (our licensed histories are too short). One-month horizon only. No evidence of an edge is not proof of none. These gauges still describe what is priced, and describing is what they are kept for. The convergence matrix scores several of them; its total has never been tested as a forecast.
