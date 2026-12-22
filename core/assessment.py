"""Initial diagnostic and phase checkpoint quizzes."""
from __future__ import annotations

import json

import config
from core import clock, content
from database import database as db

PASS_PCT = config.PHASE_COMPLETION["min_quiz_pct"]
DIAGNOSTIC_PER_PHASE = 2
SELF_RATING_LABELS = {1: "Never seen it", 2: "Heard of it", 3: "Can follow a solution",
                      4: "Can solve standard problems", 5: "Can teach it"}


def diagnostic_questions() -> list[dict]:
    """Two questions per phase, preferring pattern-identification ones."""
    out = []
    for ph in config.PHASES:
        qs = content.quiz_questions(ph["id"])
        qs = sorted(qs, key=lambda q: (q["area"] != "pattern", q["id"]))
        out.extend(qs[:DIAGNOSTIC_PER_PHASE])
    return out


def phase_questions(phase_id: int) -> list[dict]:
    return content.quiz_questions(phase_id)


def grade(questions: list[dict], answers: dict) -> dict:
    """answers: question id -> chosen option index (or None)."""
    per_phase: dict[int, list[int]] = {}
    per_area: dict[str, list[int]] = {}
    items = []
    for q in questions:
        chosen = answers.get(q["id"])
        ok = chosen is not None and int(chosen) == q["answer_idx"]
        per_phase.setdefault(q["phase"], []).append(ok)
        per_area.setdefault(q["area"], []).append(ok)
        items.append({"id": q["id"], "phase": q["phase"], "area": q["area"], "chosen": chosen, "correct": ok})
    score = sum(i["correct"] for i in items)
    return {
        "score": score, "total": len(items),
        "pct": round(100 * score / len(items), 1) if items else 0.0,
        "per_phase": {p: round(100 * sum(v) / len(v), 1) for p, v in per_phase.items()},
        "per_area": {a: round(100 * sum(v) / len(v), 1) for a, v in per_area.items()},
        "items": items,
    }


def recommend_start_phase(per_phase_pct: dict, self_ratings: dict) -> int:
    """First phase where the quiz score < 70% or self-rating ≤ 2.

    Phase 1 (method & complexity) is always worth a quick pass, so it is only
    skipped when both its quiz and self-rating are strong.
    """
    for ph in config.PHASES:
        pid = ph["id"]
        pct = per_phase_pct.get(pid, per_phase_pct.get(str(pid), 0))
        rating = int(self_ratings.get(pid, self_ratings.get(str(pid), 3)) or 3)
        if pct < PASS_PCT or rating <= 2:
            return pid
    return config.PHASES[-1]["id"]


def weak_patterns_from(per_phase_pct: dict, self_ratings: dict) -> list[str]:
    weak_phases = []
    for ph in config.PHASES:
        pid = ph["id"]
        pct = per_phase_pct.get(pid, per_phase_pct.get(str(pid), 100))
        rating = int(self_ratings.get(pid, self_ratings.get(str(pid), 3)) or 3)
        if pct < PASS_PCT or rating <= 2:
            weak_phases.append(ph)
    patterns = []
    for ph in weak_phases[:4]:
        for slug in ph["topics"]:
            for pat, s in config.PATTERN_TOPIC.items():
                if s == slug and pat not in patterns:
                    patterns.append(pat)
    return patterns[:8]


def save(kind: str, result: dict, phase: int | None = None, extra: dict | None = None, today=None) -> int:
    details = {k: v for k, v in result.items() if k in ("per_phase", "per_area", "items", "pct")}
    if extra:
        details.update(extra)
    taken = clock.now_iso() if today is None else f"{clock.to_date(today).isoformat()} 12:00:00"
    return db.execute(
        "INSERT INTO assessments(kind, phase, taken_at, score, total, details_json) VALUES (?,?,?,?,?,?)",
        (kind, phase, taken, result["score"], result["total"], json.dumps(details, default=str)),
    )


def complete_initial(result: dict, self_ratings: dict, today=None) -> dict:
    """Save the diagnostic and apply its recommendations."""
    start = recommend_start_phase(result["per_phase"], self_ratings)
    weak = weak_patterns_from(result["per_phase"], self_ratings)
    save("initial", result, extra={"self_ratings": self_ratings, "start_phase": start, "weak_patterns": weak},
         today=today)
    db.set_setting("start_phase", start)
    db.set_setting("assessment_weak_patterns", weak)
    return {"start_phase": start, "weak_patterns": weak}


def history(kind: str | None = None) -> list[dict]:
    sql = "SELECT * FROM assessments"
    params: tuple = ()
    if kind:
        sql += " WHERE kind=?"
        params = (kind,)
    rows = db.query(sql + " ORDER BY id DESC", params)
    for r in rows:
        r["details"] = json.loads(r.pop("details_json") or "{}")
    return rows


def initial_done() -> bool:
    return bool(db.scalar("SELECT COUNT(*) FROM assessments WHERE kind='initial'"))
