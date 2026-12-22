"""Read-only statistics for the dashboard and analytics pages.

All functions return plain lists/dicts so they are easy to test and to turn
into DataFrames.
"""
from __future__ import annotations

from collections import defaultdict

import config
from core import clock, content, mistake_journal, progress_tracker, revision_engine, streak_tracker
from database import database as db

PATTERN_COMPLETE_PCT = 70  # a pattern counts as "completed" when ≥70% of its problems are solved


def summary(today=None) -> dict:
    probs = content.problems()
    smap = progress_tracker.status_map()
    total = len(probs)
    attempted = [p for p in probs if p["id"] in smap]
    solved = [p for p in attempted if smap[p["id"]]["best"] in config.SOLVED_STATUSES]
    independent = [p for p in attempted if smap[p["id"]]["best"] == "independent"]
    with_hints = [p for p in attempted if smap[p["id"]]["best"] == "hints"]
    after_solution = [p for p in attempted if smap[p["id"]]["best"] == "solution"]

    by_diff = {}
    for d in config.DIFFICULTIES:
        tot = sum(1 for p in probs if p["difficulty"] == d)
        by_diff[d] = {"total": tot, "solved": sum(1 for p in solved if p["difficulty"] == d),
                      "independent": sum(1 for p in independent if p["difficulty"] == d)}

    n_attempts = db.scalar("SELECT COUNT(*) FROM attempts")
    n_independent = db.scalar("SELECT COUNT(*) FROM attempts WHERE status='independent'")
    rec = db.query_one("SELECT AVG(pattern_score) AS acc, COUNT(pattern_score) AS n FROM attempts "
                       "WHERE pattern_score IS NOT NULL")
    rstats = revision_engine.stats()
    streaks = streak_tracker.summary(today)
    pstats = pattern_stats(smap)
    return {
        "total_problems": total,
        "attempted": len(attempted),
        "solved": len(solved),
        "independent": len(independent),
        "with_hints": len(with_hints),
        "after_solution": len(after_solution),
        "completion_pct": round(100 * len(solved) / total, 1) if total else 0.0,
        "by_difficulty": by_diff,
        "attempts": n_attempts,
        "independent_rate": round(100 * n_independent / n_attempts, 1) if n_attempts else None,
        "recognition_accuracy": round(100 * rec["acc"], 1) if rec and rec["acc"] is not None else None,
        "recognition_samples": rec["n"] if rec else 0,
        "streak": streaks["current"],
        "longest_streak": streaks["longest"],
        "total_days": streaks["total_days"],
        "patterns_completed": sum(1 for s in pstats if s["completed"]),
        "patterns_total": len(pstats),
        "pending_revisions": revision_engine.due_count(today),
        "upcoming_revisions": len(revision_engine.upcoming(today, 7)),
        "revision_success_rate": rstats["success_rate"],
        "mastered": rstats["mastered"],
    }


def pattern_stats(smap: dict | None = None) -> list[dict]:
    """Per-pattern performance including a 0..100 strength score."""
    smap = progress_tracker.status_map() if smap is None else smap
    probs_by_pattern: dict[str, list] = defaultdict(list)
    for p in content.problems():
        probs_by_pattern[p["pattern"]].append(p["id"])

    att = db.query("SELECT a.status, a.pattern_score, p.pattern FROM attempts a "
                   "JOIN problems p ON p.id = a.problem_id")
    agg: dict[str, dict] = defaultdict(lambda: {"attempts": 0, "independent_attempts": 0, "scores": []})
    for a in att:
        g = agg[a["pattern"]]
        g["attempts"] += 1
        g["independent_attempts"] += a["status"] == "independent"
        if a["pattern_score"] is not None:
            g["scores"].append(a["pattern_score"])
    mistakes = {r["pattern"]: r["n"] for r in mistake_journal.counts_by_pattern(unresolved_only=True)}

    out = []
    for pattern in config.PATTERNS:
        ids = probs_by_pattern.get(pattern, [])
        if not ids:
            continue
        g = agg.get(pattern, {"attempts": 0, "independent_attempts": 0, "scores": []})
        solved = sum(1 for i in ids if smap.get(i, {}).get("best") in config.SOLVED_STATUSES)
        indep_problems = sum(1 for i in ids if smap.get(i, {}).get("best") == "independent")
        ind_rate = g["independent_attempts"] / g["attempts"] if g["attempts"] else None
        recog = sum(g["scores"]) / len(g["scores"]) if g["scores"] else None
        m = mistakes.get(pattern, 0)
        strength = None
        if g["attempts"]:
            strength = round(100 * (0.6 * ind_rate + 0.2 * (recog if recog is not None else ind_rate)
                                    + 0.2 * (1 - min(m, 5) / 5)), 1)
        out.append({
            "pattern": pattern, "family": config.PATTERN_FAMILY[pattern], "problems": len(ids),
            "solved": solved, "independent_problems": indep_problems, "attempts": g["attempts"],
            "independent_rate": round(100 * ind_rate, 1) if ind_rate is not None else None,
            "recognition": round(100 * recog, 1) if recog is not None else None,
            "open_mistakes": m, "strength": strength,
            "completed": 100 * solved / len(ids) >= PATTERN_COMPLETE_PCT,
        })
    return out


def weakest_patterns(n: int = 5, min_attempts: int = 1) -> list[dict]:
    rows = [r for r in pattern_stats() if r["attempts"] >= min_attempts and r["strength"] is not None]
    rows.sort(key=lambda r: (r["strength"], -r["attempts"]))
    return [r for r in rows if r["strength"] < 75][:n]


def weekly_performance(weeks: int = 8, today=None) -> list[dict]:
    today = clock.to_date(today or clock.today())
    monday = clock.add_days(today, -today.weekday())
    out = []
    for i in range(weeks - 1, -1, -1):
        start = clock.add_days(monday, -7 * i)
        end = clock.add_days(start, 7)
        a = db.query_one(
            "SELECT COUNT(*) AS attempts, SUM(status IN ('independent','hints','solution')) AS solved, "
            "SUM(status='independent') AS independent FROM attempts WHERE mode != 'revision' "
            "AND completed_at >= ? AND completed_at < ?", (start.isoformat(), end.isoformat()))
        r = db.query_one(
            "SELECT COUNT(*) AS reviews, SUM(outcome='independent') AS ok FROM revision_history "
            "WHERE prev_stage IS NOT NULL AND reviewed_on >= ? AND reviewed_on < ?",
            (start.isoformat(), end.isoformat()))
        mins = db.scalar("SELECT SUM(minutes) FROM daily_activity WHERE date >= ? AND date < ?",
                         (start.isoformat(), end.isoformat()))
        out.append({"week": start.isoformat(), "attempts": a["attempts"] or 0, "solved": a["solved"] or 0,
                    "independent": a["independent"] or 0, "revisions": r["reviews"] or 0,
                    "revision_ok": r["ok"] or 0, "minutes": round(mins or 0)})
    return out


def daily_activity(days: int = 60, today=None) -> list[dict]:
    today = clock.to_date(today or clock.today())
    start = clock.add_days(today, -(days - 1))
    rows = {r["date"]: r for r in db.query("SELECT * FROM daily_activity WHERE date >= ?", (start.isoformat(),))}
    out = []
    for i in range(days):
        d = clock.add_days(start, i).isoformat()
        r = rows.get(d, {})
        out.append({"date": d, "minutes": r.get("minutes", 0) or 0,
                    "attempted": r.get("problems_attempted", 0) or 0, "solved": r.get("problems_solved", 0) or 0,
                    "independent": r.get("independent", 0) or 0, "revisions": r.get("revisions_done", 0) or 0,
                    "topics": r.get("topics_studied", 0) or 0})
    return out


def recognition_trend(window: int = 10) -> list[dict]:
    """Rolling pattern-recognition accuracy over your attempts (chronological)."""
    rows = db.query("SELECT completed_at, pattern_score FROM attempts WHERE pattern_score IS NOT NULL ORDER BY id")
    out, recent = [], []
    for i, r in enumerate(rows, start=1):
        recent.append(r["pattern_score"])
        recent = recent[-window:]
        out.append({"attempt": i, "date": r["completed_at"][:10],
                    "rolling_accuracy": round(100 * sum(recent) / len(recent), 1)})
    return out


def status_breakdown() -> list[dict]:
    rows = db.query("SELECT status, COUNT(*) AS n FROM attempts GROUP BY status")
    counts = {r["status"]: r["n"] for r in rows}
    return [{"status": config.STATUSES[s], "key": s, "n": counts.get(s, 0)} for s in config.STATUSES]


def recent_performance(n: int = 10) -> dict:
    """Independent rate over the last n non-revision attempts (used for adaptive difficulty)."""
    rows = db.query("SELECT a.status, p.difficulty FROM attempts a JOIN problems p ON p.id=a.problem_id "
                    "WHERE a.mode != 'revision' ORDER BY a.id DESC LIMIT ?", (n,))
    if not rows:
        return {"count": 0, "independent_rate": None, "by_difficulty": {}}
    by_diff: dict[str, list] = defaultdict(list)
    for r in rows:
        by_diff[r["difficulty"]].append(r["status"] == "independent")
    return {
        "count": len(rows),
        "independent_rate": sum(r["status"] == "independent" for r in rows) / len(rows),
        "by_difficulty": {d: sum(v) / len(v) for d, v in by_diff.items()},
    }
