"""Mock interview sessions (Section 15).

The pattern is hidden, there are no hints, and the clock runs. Every solved or
failed problem is also recorded as an attempt (mode 'mock'), so failures land
in your revision queue.
"""
from __future__ import annotations

import json
import random

import config
from core import clock, content, progress_tracker
from database import database as db

SETS = {
    "beginner_revision": {
        "title": "Beginner revision", "count": 3, "minutes": 40,
        "description": "Three Easy problems from phases you've reached — mostly ones you've seen before. "
                       "Goal: clean, fast, bug-free code.",
    },
    "intermediate": {
        "title": "Intermediate", "count": 2, "minutes": 45,
        "description": "Two Medium problems from mixed categories — the standard interview round.",
    },
    "advanced": {
        "title": "Advanced", "count": 2, "minutes": 60,
        "description": "One Medium and one Hard problem. Practise explaining trade-offs under pressure.",
    },
    "pattern_mix": {
        "title": "Mixed pattern identification", "count": 6, "minutes": 20,
        "description": "Six problems from all categories. For each, name the pattern and outline the approach "
                       "in 2–3 lines — no code required. Trains the skill of choosing the right tool.",
    },
}


def _pool(set_type: str, max_phase: int) -> list[dict]:
    probs = [p for p in content.problems() if not p.get("is_custom")]
    reached = [p for p in probs if p["phase"] <= max_phase] or probs
    if set_type == "beginner_revision":
        return [p for p in reached if p["difficulty"] == "Easy"] or reached
    if set_type == "intermediate":
        return [p for p in reached if p["difficulty"] == "Medium"] or reached
    if set_type == "advanced":
        return [p for p in reached if p["difficulty"] in ("Medium", "Hard")] or reached
    return probs  # pattern_mix: everything, to test recognition broadly


def pick_problems(set_type: str, max_phase: int | None = None, seed: int | None = None) -> list[str]:
    if set_type not in SETS:
        raise ValueError(set_type)
    max_phase = max_phase or progress_tracker.current_phase()
    rng = random.Random(seed)
    pool = _pool(set_type, max_phase)
    count = SETS[set_type]["count"]
    if set_type == "beginner_revision":
        solved = progress_tracker.solved_ids()
        seen = [p for p in pool if p["id"] in solved]
        unseen = [p for p in pool if p["id"] not in solved]
        rng.shuffle(seen)
        rng.shuffle(unseen)
        chosen = (seen[:2] + unseen)[:count]
        if len(chosen) < count:
            chosen += seen[2:2 + count - len(chosen)]
    elif set_type == "advanced":
        med = [p for p in pool if p["difficulty"] == "Medium"]
        hard = [p for p in pool if p["difficulty"] == "Hard"]
        rng.shuffle(med)
        rng.shuffle(hard)
        chosen = med[:1] + hard[:1]
        if len(chosen) < count:
            chosen += med[1:1 + count - len(chosen)]
    else:
        # spread across categories so patterns differ
        by_cat: dict[str, list] = {}
        for p in pool:
            by_cat.setdefault(p["category"], []).append(p)
        cats = list(by_cat)
        rng.shuffle(cats)
        chosen = []
        for c in cats:
            chosen.append(rng.choice(by_cat[c]))
            if len(chosen) == count:
                break
    rng.shuffle(chosen)
    return [p["id"] for p in chosen]


def create_session(set_type: str, seed: int | None = None, max_phase: int | None = None) -> int:
    ids = pick_problems(set_type, max_phase, seed)
    return db.execute(
        "INSERT INTO mock_sessions(set_type, started_at, time_limit_min, problem_ids_json) VALUES (?,?,?,?)",
        (set_type, clock.now_iso(), SETS[set_type]["minutes"], json.dumps(ids)),
    )


def get_session(session_id: int) -> dict | None:
    s = db.query_one("SELECT * FROM mock_sessions WHERE id=?", (session_id,))
    if s:
        s["problem_ids"] = json.loads(s.pop("problem_ids_json"))
        s["items"] = db.query("SELECT * FROM mock_items WHERE session_id=? ORDER BY id", (session_id,))
    return s


def active_session() -> dict | None:
    row = db.query_one("SELECT id FROM mock_sessions WHERE ended_at IS NULL ORDER BY id DESC LIMIT 1")
    return get_session(row["id"]) if row else None


def save_item(session_id: int, problem_id: str, pattern_guess: str | None, approach: str, code: str = "",
              tests_passed: int | None = None, tests_total: int | None = None, self_assessment: str = "",
              solved: bool = False, record_attempt: bool = True) -> int:
    problem = content.problem(problem_id)
    score = progress_tracker.pattern_score(pattern_guess, problem) if problem else None
    previous = db.query_one("SELECT id FROM mock_items WHERE session_id=? AND problem_id=?",
                            (session_id, problem_id))
    db.execute("DELETE FROM mock_items WHERE session_id=? AND problem_id=?", (session_id, problem_id))
    item_id = db.execute(
        "INSERT INTO mock_items(session_id, problem_id, pattern_guess, pattern_score, approach, code, tests_passed, "
        "tests_total, self_assessment, solved) VALUES (?,?,?,?,?,?,?,?,?,?)",
        (session_id, problem_id, pattern_guess, score, approach, code, tests_passed, tests_total,
         self_assessment, 1 if solved else 0),
    )
    session = get_session(session_id)
    if record_attempt and previous is None and session and session["set_type"] != "pattern_mix":
        progress_tracker.record_attempt(
            problem_id, "independent" if solved else "unable", mode="mock",
            workflow={"optimized": approach}, code=code, pattern_guess=pattern_guess,
            tests_passed=tests_passed, tests_total=tests_total, notes=f"Mock interview #{session_id}")
    return item_id


def finish_session(session_id: int, self_rating: int | None = None, notes: str = "") -> dict:
    items = db.query("SELECT * FROM mock_items WHERE session_id=?", (session_id,))
    scores = [i["pattern_score"] for i in items if i["pattern_score"] is not None]
    solved = sum(i["solved"] for i in items)
    db.execute(
        "UPDATE mock_sessions SET ended_at=?, pattern_score=?, solved_count=?, self_rating=?, notes=? WHERE id=?",
        (clock.now_iso(), round(sum(scores) / len(scores), 3) if scores else None, solved, self_rating, notes,
         session_id),
    )
    return get_session(session_id)


def abandon(session_id: int) -> None:
    db.execute("DELETE FROM mock_sessions WHERE id=?", (session_id,))


def history(limit: int = 50) -> list[dict]:
    rows = db.query("SELECT * FROM mock_sessions WHERE ended_at IS NOT NULL ORDER BY id DESC LIMIT ?", (limit,))
    for r in rows:
        r["problem_ids"] = json.loads(r.pop("problem_ids_json"))
        r["set_title"] = SETS.get(r["set_type"], {}).get("title", r["set_type"])
    return rows


def pattern_options() -> list[str]:
    return ["Not sure"] + config.PATTERNS
