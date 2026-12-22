"""Spaced-repetition scheduler (Section 9).

Model
-----
Every problem you finish enters the queue. `stage` indexes the next gap in
config.REVISION_INTERVALS = [1, 3, 7, 14, 30] days.

Outcome of a review                    → effect
-------------------------------------------------------------------------------
independent (confidence ≥ 3)           → stage + 1, due in INTERVALS[new stage];
                                         after the 30-day review → mastered,
                                         re-check every 90 days
independent but low confidence (≤ 2)   → same stage repeated (you got lucky)
hints                                  → same stage, due in half the interval
solution / unable                      → back to stage 0, due tomorrow (lapse)
needs_revision                         → one stage back, due tomorrow

Practice attempts outside the revision page only move the schedule when they
reveal a problem (failure) — solving a problem again early does not let you
skip a spaced review.
"""
from __future__ import annotations

import config
from core import clock
from database import database as db

INTERVALS = config.REVISION_INTERVALS
LAST_STAGE = len(INTERVALS) - 1
SUCCESS = ("independent",)
PARTIAL = ("hints",)
FAIL = ("solution", "unable")


def get(problem_id: str) -> dict | None:
    return db.query_one("SELECT * FROM revisions WHERE problem_id = ?", (problem_id,))


def add_to_queue(problem_id: str, today=None, due=None, stage: int = 0) -> bool:
    """Add a problem if it isn't queued yet. Returns True when added."""
    today = clock.to_date(today or clock.today())
    if get(problem_id):
        return False
    due = clock.to_date(due) if due else clock.add_days(today, INTERVALS[stage])
    db.execute(
        "INSERT INTO revisions(problem_id, stage, due_date, created_at) VALUES (?,?,?,?)",
        (problem_id, stage, due.isoformat(), today.isoformat()),
    )
    return True


def next_schedule(stage: int, status: str, confidence: int | None, mastered: bool) -> tuple[int, int, str]:
    """Pure function: (new_stage, days_until_due, new_status) for an outcome."""
    if status in SUCCESS:
        low_confidence = confidence is not None and confidence <= 2
        if mastered:
            if low_confidence:  # shaky on a mastered problem: back to the 30-day rung
                return LAST_STAGE, INTERVALS[LAST_STAGE], "active"
            return LAST_STAGE, config.MAINTENANCE_INTERVAL, "mastered"
        new_stage = stage if low_confidence else stage + 1
        if new_stage > LAST_STAGE:
            return LAST_STAGE, config.MAINTENANCE_INTERVAL, "mastered"
        return new_stage, INTERVALS[new_stage], "active"
    if status in PARTIAL:
        return stage, max(1, INTERVALS[stage] // 2), "active"
    if status in FAIL:
        return 0, INTERVALS[0], "active"
    if status == "needs_revision":
        return max(0, stage - 1), 1, "active"
    raise ValueError(f"Unknown status: {status}")


def process_outcome(problem_id: str, status: str, confidence: int | None = None, today=None,
                    mode: str = "practice") -> dict | None:
    """Update the schedule after an attempt. Returns the new revision row (or None if unchanged)."""
    today = clock.to_date(today or clock.today())
    row = get(problem_id)
    if row is None:
        # First time this problem is finished: start the ladder at Day 1.
        add_to_queue(problem_id, today)
        _history(problem_id, today, status, confidence, None, 0, clock.add_days(today, INTERVALS[0]), 0)
        return get(problem_id)

    due = clock.to_date(row["due_date"])
    is_due = due <= today
    if mode != "revision" and not is_due and status in SUCCESS + PARTIAL:
        return None  # an early re-solve doesn't count as a spaced review

    mastered = row["status"] == "mastered"
    new_stage, gap, new_status = next_schedule(row["stage"], status, confidence, mastered)
    next_due = clock.add_days(today, gap)
    successes = row["successes"] + (1 if status in SUCCESS else 0)
    lapses = row["lapses"] + (1 if status in FAIL else 0)
    db.execute(
        "UPDATE revisions SET stage=?, due_date=?, last_reviewed=?, total_reviews=total_reviews+1, "
        "successes=?, lapses=?, status=? WHERE problem_id=?",
        (new_stage, next_due.isoformat(), today.isoformat(), successes, lapses, new_status, problem_id),
    )
    overdue = max(0, (today - due).days)
    _history(problem_id, today, status, confidence, row["stage"], new_stage, next_due, overdue)
    return get(problem_id)


def _history(pid, today, outcome, confidence, prev_stage, new_stage, next_due, overdue) -> None:
    db.execute(
        "INSERT INTO revision_history(problem_id, reviewed_on, outcome, confidence, prev_stage, new_stage, "
        "next_due, was_overdue_days) VALUES (?,?,?,?,?,?,?,?)",
        (pid, clock.to_date(today).isoformat(), outcome, confidence, prev_stage, new_stage,
         clock.to_date(next_due).isoformat(), overdue),
    )


# ----------------------------------------------------------------- queries
def due(today=None, limit: int | None = None) -> list[dict]:
    """Problems due today or overdue, most overdue first."""
    today = clock.to_date(today or clock.today())
    sql = ("SELECT r.*, p.title, p.difficulty, p.pattern, p.category FROM revisions r "
           "JOIN problems p ON p.id = r.problem_id WHERE r.due_date <= ? "
           "ORDER BY r.due_date ASC, r.lapses DESC, r.stage ASC")
    rows = db.query(sql + (f" LIMIT {int(limit)}" if limit else ""), (today.isoformat(),))
    for r in rows:
        r["overdue_days"] = (today - clock.to_date(r["due_date"])).days
    return rows


def upcoming(today=None, days: int = 7) -> list[dict]:
    today = clock.to_date(today or clock.today())
    end = clock.add_days(today, days)
    return db.query(
        "SELECT r.*, p.title, p.difficulty, p.pattern FROM revisions r JOIN problems p ON p.id = r.problem_id "
        "WHERE r.due_date > ? AND r.due_date <= ? ORDER BY r.due_date",
        (today.isoformat(), end.isoformat()),
    )


def due_count(today=None) -> int:
    today = clock.to_date(today or clock.today())
    return db.scalar("SELECT COUNT(*) FROM revisions WHERE due_date <= ?", (today.isoformat(),))


def history(problem_id: str | None = None, limit: int = 200) -> list[dict]:
    if problem_id:
        return db.query("SELECT * FROM revision_history WHERE problem_id=? ORDER BY id DESC LIMIT ?",
                        (problem_id, limit))
    return db.query(
        "SELECT h.*, p.title FROM revision_history h LEFT JOIN problems p ON p.id = h.problem_id "
        "ORDER BY h.id DESC LIMIT ?", (limit,))


def stats() -> dict:
    total = db.scalar("SELECT COUNT(*) FROM revisions")
    mastered = db.scalar("SELECT COUNT(*) FROM revisions WHERE status='mastered'")
    reviews = db.query(
        "SELECT outcome, COUNT(*) AS n FROM revision_history WHERE prev_stage IS NOT NULL GROUP BY outcome")
    counts = {r["outcome"]: r["n"] for r in reviews}
    done = sum(counts.values())
    success = counts.get("independent", 0)
    by_stage = db.query("SELECT stage, status, COUNT(*) AS n FROM revisions GROUP BY stage, status ORDER BY stage")
    return {
        "in_queue": total, "mastered": mastered, "reviews_done": done,
        "success_rate": round(100 * success / done, 1) if done else None,
        "outcomes": counts, "by_stage": by_stage,
    }


def import_prior(problem_ids, today=None, per_day: int = 2) -> int:
    """Queue problems solved before using the app, spread `per_day` per day starting tomorrow."""
    today = clock.to_date(today or clock.today())
    added = 0
    valid = {r["id"] for r in db.query("SELECT id FROM problems")}
    for pid in problem_ids:
        if pid not in valid:
            continue
        due_day = clock.add_days(today, 1 + added // max(1, per_day))
        if add_to_queue(pid, today, due=due_day):
            added += 1
    return added


def reschedule(problem_id: str, due_date) -> None:
    db.execute("UPDATE revisions SET due_date=? WHERE problem_id=?",
               (clock.to_date(due_date).isoformat(), problem_id))


def remove(problem_id: str) -> None:
    db.execute("DELETE FROM revisions WHERE problem_id=?", (problem_id,))


def export_markdown(today=None) -> str:
    """Write the queue and recent history to revision/revision_schedule.md."""
    today = clock.to_date(today or clock.today())
    rows = db.query("SELECT r.*, p.title, p.pattern FROM revisions r JOIN problems p ON p.id=r.problem_id "
                    "ORDER BY r.due_date")
    lines = [f"# Revision schedule — exported {today.isoformat()}", "",
             "| Due | Problem | Pattern | Rung | Reviews | Lapses |", "|---|---|---|---|---|---|"]
    for r in rows:
        rung = "mastered" if r["status"] == "mastered" else f"day {INTERVALS[r['stage']]}"
        lines.append(f"| {r['due_date']} | {r['problem_id']} {r['title']} | {r['pattern']} | {rung} | "
                     f"{r['total_reviews']} | {r['lapses']} |")
    lines += ["", "## Recent reviews", ""]
    for h in history(limit=50):
        lines.append(f"- {h['reviewed_on']} {h['problem_id']} → {config.STATUSES.get(h['outcome'], h['outcome'])}"
                     f" (next {h['next_due']})")
    config.REVISION_DIR.mkdir(parents=True, exist_ok=True)
    path = config.REVISION_DIR / "revision_schedule.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return str(path)
