"""Single source of 'now' so tests can control dates."""
from __future__ import annotations

from datetime import date, datetime, timedelta


def today() -> date:
    return date.today()


def now() -> datetime:
    return datetime.now().replace(microsecond=0)


def now_iso() -> str:
    return now().isoformat(sep=" ")


def to_date(value) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    return date.fromisoformat(str(value)[:10])


def iso(d: date) -> str:
    return d.isoformat()


def days_between(a, b) -> int:
    """b - a in whole days."""
    return (to_date(b) - to_date(a)).days


def add_days(d, n: int) -> date:
    return to_date(d) + timedelta(days=n)
