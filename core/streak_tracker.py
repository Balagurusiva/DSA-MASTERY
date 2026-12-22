"""Streaks and study-day statistics.

A day counts as a study day when you attempted a problem, did a revision,
studied a topic, or logged study minutes.
"""
from __future__ import annotations

from core import clock
from database import database as db

ACTIVE_SQL = ("SELECT date FROM daily_activity WHERE problems_attempted > 0 OR revisions_done > 0 "
              "OR topics_studied > 0 OR minutes > 0 ORDER BY date")


def active_days() -> list:
    return [clock.to_date(r["date"]) for r in db.query(ACTIVE_SQL)]


def current_streak(today=None) -> int:
    """Consecutive study days ending today — or yesterday, so the streak isn't 'lost' before you study."""
    today = clock.to_date(today or clock.today())
    days = set(active_days())
    cursor = today if today in days else clock.add_days(today, -1)
    streak = 0
    while cursor in days:
        streak += 1
        cursor = clock.add_days(cursor, -1)
    return streak


def longest_streak() -> int:
    days = active_days()
    best = run = 0
    prev = None
    for d in days:
        run = run + 1 if prev is not None and (d - prev).days == 1 else 1
        best = max(best, run)
        prev = d
    return best


def total_days() -> int:
    return len(active_days())


def studied_today(today=None) -> bool:
    today = clock.to_date(today or clock.today())
    return today in set(active_days())


def summary(today=None) -> dict:
    return {"current": current_streak(today), "longest": longest_streak(), "total_days": total_days(),
            "studied_today": studied_today(today)}
