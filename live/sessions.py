"""The trading calendar: the only file that knows about time.

Days are pd.Timestamp without a timezone (2027-01-05).
Moments are pd.Timestamp in UTC (2027-01-05 22:47 UTC).
"""

import functools

import exchange_calendars as xc
import pandas as pd

FINISHED_AFTER = pd.Timedelta(minutes=30)  # a session counts as finished 30 minutes after its close


@functools.cache
def _calendar() -> xc.ExchangeCalendar:
    """The New York Stock Exchange calendar, built once and then reused."""
    return xc.get_calendar("XNYS", start="2000-01-01")


def last_finished_session(now: pd.Timestamp) -> pd.Timestamp:
    """The latest day whose close plus 30 minutes is at or before the moment `now`."""
    return _calendar().minute_to_past_session(now - FINISHED_AFTER)


def next_session(day: pd.Timestamp) -> pd.Timestamp:
    """The first trading day after `day`."""
    return _calendar().next_session(day)


def open_of(day: pd.Timestamp) -> pd.Timestamp:
    """The moment, in UTC, when the market opens on `day`."""
    return _calendar().session_open(day)


def sessions_between(first, last) -> pd.DatetimeIndex:
    """Every trading day from `first` to `last`, both included. Accepts text or timestamps."""
    return _calendar().sessions_in_range(first, last)


def last_sessions(last: pd.Timestamp, count: int) -> pd.DatetimeIndex:
    """The `count` trading days that end on `last`, oldest first."""
    return _calendar().sessions_window(last, -count)
