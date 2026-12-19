# tests/test_sessions.py
import pandas as pd

from live import sessions


def utc(text):
    return pd.Timestamp(text, tz="UTC")


def test_a_day_is_finished_only_after_the_close():
    assert sessions.last_finished_session(utc("2027-01-05 20:00")) == pd.Timestamp("2027-01-04")
    assert sessions.last_finished_session(utc("2027-01-05 22:47")) == pd.Timestamp("2027-01-05")


def test_the_day_after_thanksgiving_closes_early():
    assert sessions.last_finished_session(utc("2026-11-27 18:45")) == pd.Timestamp("2026-11-27")


def test_weekends_and_holidays_are_skipped():
    assert sessions.next_session(pd.Timestamp("2027-01-15")) == pd.Timestamp("2027-01-19")  # Martin Luther King Day
    assert sessions.next_session(pd.Timestamp("2027-03-25")) == pd.Timestamp("2027-03-29")  # Good Friday


def test_the_open_moves_with_summer_time():
    assert sessions.open_of(pd.Timestamp("2027-03-12")) == utc("2027-03-12 14:30")
    assert sessions.open_of(pd.Timestamp("2027-03-15")) == utc("2027-03-15 13:30")


def test_sessions_between_and_last_sessions():
    assert len(sessions.sessions_between("2027-02-01", "2027-04-30")) == 63
    assert list(sessions.last_sessions(pd.Timestamp("2027-01-19"), 2)) == [
        pd.Timestamp("2027-01-15"), pd.Timestamp("2027-01-19")]