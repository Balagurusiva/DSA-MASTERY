"""Read-side access to seeded content (problems, topics, quiz questions).

Results are cached in-process and invalidated whenever the seeder writes new
content, so pages can call these freely.
"""
from __future__ import annotations

import json

import config
from database import database as db

_cache: dict = {}


def invalidate() -> None:
    _cache.clear()


def problems() -> list[dict]:
    if "problems" not in _cache:
        rows = db.query("SELECT data_json, is_custom FROM problems ORDER BY phase, id")
        out = []
        for r in rows:
            p = json.loads(r["data_json"])
            p["is_custom"] = bool(r["is_custom"])
            out.append(p)
        _cache["problems"] = out
        _cache["by_id"] = {p["id"]: p for p in out}
    return _cache["problems"]


def problem(pid: str) -> dict | None:
    problems()
    return _cache["by_id"].get(pid)


def problem_ids() -> set[str]:
    problems()
    return set(_cache["by_id"])


def problems_for_patterns(patterns) -> list[dict]:
    pats = set(patterns)
    return [p for p in problems() if p["pattern"] in pats]


def topics() -> list[dict]:
    if "topics" not in _cache:
        rows = db.query("SELECT * FROM topics ORDER BY phase, order_idx")
        for r in rows:
            r["patterns"] = json.loads(r.pop("patterns_json") or "[]")
        _cache["topics"] = rows
    return _cache["topics"]


def topic(slug: str) -> dict | None:
    return next((t for t in topics() if t["slug"] == slug), None)


def quiz_questions(phase: int | None = None) -> list[dict]:
    if "quiz" not in _cache:
        rows = db.query("SELECT * FROM quiz_questions ORDER BY phase, id")
        for r in rows:
            r["options"] = json.loads(r.pop("options_json"))
        _cache["quiz"] = rows
    qs = _cache["quiz"]
    return [q for q in qs if phase is None or q["phase"] == phase]


def phase_of_pattern(pattern: str) -> int:
    slug = config.PATTERN_TOPIC.get(pattern)
    for ph in config.PHASES:
        if slug in ph["topics"]:
            return ph["id"]
    return 11


def phase_problems(phase_id: int) -> list[dict]:
    return [p for p in problems() if p["phase"] == phase_id]
