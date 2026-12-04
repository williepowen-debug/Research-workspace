"""Shared calendar and timing for KREW's funding and credit studies (CATO KR-A1, KR-A2, 2026-12-03).
- Month-turn days come from the business calendar, never from the dates present in a data file.
- A FRED daily value dated d (SOFR99, BAA10Y) is published the next business day; the earliest usable KRE close is that day's.
Business calendar: US federal holidays (close to SIFMA's bond calendar; Good Friday not excluded)."""
import pandas as pd
from pandas.tseries.holiday import USFederalHolidayCalendar
from pandas.tseries.offsets import CustomBusinessDay
BD = CustomBusinessDay(calendar=USFederalHolidayCalendar())
DAYS = pd.date_range("1985-01-01", "2027-12-31", freq=BD)
_m = pd.Series(DAYS.to_period("M"), index=DAYS)
TURN = set(DAYS[(_m.groupby(_m).cumcount(ascending=False) < 2).values | (_m.groupby(_m).cumcount() < 1).values])
def month_turn(index):
    return pd.Series([d in TURN for d in index], index=index)
def published(d):
    return d + BD
def lag1(series):
    """Shift a daily FRED series so each value sits on its publication day."""
    s = series.copy(); s.index = pd.DatetimeIndex([published(d) for d in s.index])
    return s[~s.index.duplicated(keep="last")]  # a value dated on a holiday publishes with the next one: keep the later
assert not month_turn(pd.DatetimeIndex(["2026-12-02"])).iloc[0], "regression: 12/02/2026 is an ordinary day (CATO KR-A1)"
assert month_turn(pd.DatetimeIndex(["2026-11-30", "2026-12-01"])).all()
