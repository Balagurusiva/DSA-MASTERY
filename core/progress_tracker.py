"""Attempts, drafts, daily activity, topic progress and phase completion."""
from __future__ import annotations

import json
import re

import config
from core import clock, content, revision_engine
from database import database as db

STATUS_RANK = {"independent": 5, "hints": 4, "solution": 3, "needs_revision": 2, "unable": 1}
WORKFLOW_FIELDS = [
    ("understanding", "1. Problem understanding (restate in your own words)"),
    ("io", "2. Input / output (types, shapes, what exactly is returned)"),
    ("constraints", "3. Constraints analysis (n size → target complexity)"),
    ("brute_force", "4. Brute-force idea (and its complexity)"),
    ("optimized", "5. Optimized idea (what repeated work does it remove?)"),
    ("why", "6. Why this approach? (what clue pointed to it)"),
    ("pseudocode", "7. Pseudocode"),
    ("code", "8. Python code"),
    ("time", "9. Time complexity"),
    ("space", "10. Space complexity"),
    ("edge_cases", "11. Edge cases"),
    ("learned", "12. What did I learn?"),
]


# ----------------------------------------------------------------- patterns
def pattern_score(guess: str | None, problem: dict) -> float | None:
    """1 = exact (or an accepted alternative), 0.5 = same family, 0 = wrong, None = no guess."""
    if not guess or guess == "Not sure":
        return None if not guess else 0.0
    accepted = [problem["pattern"]] + list(problem.get("also", []))
    if guess in accepted:
        return 1.0
    family = config.PATTERN_FAMILY.get(guess)
    if family and any(config.PATTERN_FAMILY.get(a) == family for a in accepted):
        return 0.5
    return 0.0


def normalize_status(status: str, hints_used: int, solution_viewed: bool) -> str:
    """Keep the record honest: viewing help caps the status you can claim."""
    if status not in config.STATUSES:
        raise ValueError(f"Unknown status {status!r}")
    if solution_viewed and status in ("independent", "hints"):
        return "solution"
    if hints_used and status == "independent":
        return "hints"
    return status


# ------------------------------------------------------------------- drafts
def get_draft(pid: str) -> dict | None:
    row = db.query_one("SELECT * FROM drafts WHERE problem_id=?", (pid,))
    if row:
        row["workflow"] = json.loads(row.pop("workflow_json") or "{}")
    return row


def start_draft(pid: str) -> dict:
    row = get_draft(pid)
    if row is None:
        now = clock.now_iso()
        db.execute("INSERT INTO drafts(problem_id, started_at, updated_at) VALUES (?,?,?)", (pid, now, now))
        row = get_draft(pid)
    return row


def save_draft(pid: str, workflow: dict | None = None, code: str | None = None,
               hints_used: int | None = None, solution_viewed: bool | None = None) -> None:
    current = start_draft(pid)
    wf = dict(current["workflow"])
    if workflow:
        wf.update({k: v for k, v in workflow.items() if v is not None})
    db.execute(
        "UPDATE drafts SET workflow_json=?, code=?, hints_used=?, solution_viewed=?, updated_at=? "
        "WHERE problem_id=?",
        (json.dumps(wf), current["code"] if code is None else code,
         current["hints_used"] if hints_used is None else max(current["hints_used"], hints_used),
         1 if (solution_viewed or current["solution_viewed"]) else 0, clock.now_iso(), pid),
    )


def clear_draft(pid: str) -> None:
    db.execute("DELETE FROM drafts WHERE problem_id=?", (pid,))


def elapsed_minutes(started_at: str | None) -> float:
    if not started_at:
        return 0.0
    from datetime import datetime
    try:
        start = datetime.fromisoformat(started_at)
    except ValueError:
        return 0.0
    return max(0.0, (clock.now() - start).total_seconds() / 60)


# ------------------------------------------------------------ daily activity
def _ensure_day(day: str) -> None:
    db.execute("INSERT OR IGNORE INTO daily_activity(date) VALUES (?)", (day,))


def bump_activity(today=None, **increments) -> None:
    """bump_activity(problems_attempted=1, minutes=12.5, ...)"""
    day = clock.to_date(today or clock.today()).isoformat()
    _ensure_day(day)
    allowed = {"minutes", "problems_attempted", "problems_solved", "independent", "revisions_done",
               "topics_studied"}
    for key, val in increments.items():
        if key not in allowed or not val:
            continue
        db.execute(f"UPDATE daily_activity SET {key} = {key} + ? WHERE date = ?", (val, day))


def set_minutes(minutes: float, today=None) -> None:
    day = clock.to_date(today or clock.today()).isoformat()
    _ensure_day(day)
    db.execute("UPDATE daily_activity SET minutes=? WHERE date=?", (float(minutes), day))


def get_day(today=None) -> dict:
    day = clock.to_date(today or clock.today()).isoformat()
    _ensure_day(day)
    return db.query_one("SELECT * FROM daily_activity WHERE date=?", (day,))


def save_reflection(text: str, minutes: float | None = None, today=None, plan_summary: str = "") -> str:
    """Store today's reflection in SQLite and in notes/daily_logs/YYYY-MM-DD.md."""
    d = clock.to_date(today or clock.today())
    _ensure_day(d.isoformat())
    db.execute("UPDATE daily_activity SET reflection=? WHERE date=?", (text, d.isoformat()))
    if minutes is not None:
        set_minutes(minutes, d)
    day = get_day(d)
    config.DAILY_LOG_DIR.mkdir(parents=True, exist_ok=True)
    path = config.DAILY_LOG_DIR / f"{d.isoformat()}.md"
    path.write_text(
        f"# Daily log — {d.isoformat()}\n\n"
        f"- Minutes: {day['minutes']:.0f}\n- Problems attempted: {day['problems_attempted']}\n"
        f"- Solved: {day['problems_solved']} (independently: {day['independent']})\n"
        f"- Revisions: {day['revisions_done']}\n- Topics studied: {day['topics_studied']}\n\n"
        + (f"## Plan\n{plan_summary}\n\n" if plan_summary else "")
        + f"## Reflection\n{text.strip()}\n",
        encoding="utf-8",
    )
    return str(path)


# ----------------------------------------------------------------- attempts
def record_attempt(pid: str, status: str, mode: str = "practice", workflow: dict | None = None,
                   code: str = "", hints_used: int = 0, solution_viewed: bool = False,
                   pattern_guess: str | None = None, tests_passed: int | None = None,
                   tests_total: int | None = None, confidence: int | None = None, notes: str | None = None,
                   duration_min: float | None = None, started_at: str | None = None, today=None) -> int:
    problem = content.problem(pid)
    if problem is None:
        raise KeyError(f"Unknown problem {pid}")
    status = normalize_status(status, hints_used, solution_viewed)
    score = pattern_score(pattern_guess, problem)
    d = clock.to_date(today or clock.today())
    completed = clock.now_iso() if today is None else f"{d.isoformat()} 12:00:00"
    if duration_min is None:
        duration_min = round(min(elapsed_minutes(started_at), 120), 1) if started_at else None
    attempt_id = db.execute(
        "INSERT INTO attempts(problem_id, mode, status, started_at, completed_at, duration_min, hints_used, "
        "solution_viewed, pattern_guess, pattern_score, tests_passed, tests_total, workflow_json, code, "
        "confidence, notes) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        (pid, mode, status, started_at, completed, duration_min, int(hints_used), 1 if solution_viewed else 0,
         pattern_guess, score, tests_passed, tests_total, json.dumps(workflow or {}), code or "",
         confidence, notes),
    )
    solved = status in config.SOLVED_STATUSES
    bump_activity(
        d, problems_attempted=0 if mode == "revision" else 1,
        problems_solved=1 if solved and mode != "revision" else 0,
        independent=1 if status == "independent" and mode != "revision" else 0,
        revisions_done=1 if mode == "revision" else 0,
        minutes=duration_min or 0,
    )
    revision_engine.process_outcome(pid, status, confidence, d, mode=mode)
    if solved and code and code.strip():
        save_solution_file(problem, code, status, workflow or {}, d)
    save_attempt_log(problem, status, mode, workflow or {}, pattern_guess, score, d, attempt_id)
    clear_draft(pid)
    return attempt_id


def save_solution_file(problem: dict, code: str, status: str, workflow: dict, d) -> str:
    config.SOLUTIONS_DIR.mkdir(parents=True, exist_ok=True)
    path = config.SOLUTIONS_DIR / f"{problem['id']}.py"
    body = (
        f"{problem['id']} — {problem['title']} ({problem['difficulty']})\n"
        f"Pattern: {problem['pattern']}\nStatus: {config.STATUSES[status]} on {clock.to_date(d).isoformat()}\n"
        f"Time: {workflow.get('time') or '?'}   Space: {workflow.get('space') or '?'}\n"
        f"Key idea: {workflow.get('why') or workflow.get('optimized') or ''}\n"
    ).replace('"""', "'''").replace("\\", "/")
    header = f'"""{body}"""\n\n'
    path.write_text(header + code.rstrip() + "\n", encoding="utf-8")
    return str(path)


def save_attempt_log(problem: dict, status: str, mode: str, workflow: dict, guess, score, d, attempt_id) -> str:
    config.ATTEMPTS_DIR.mkdir(parents=True, exist_ok=True)
    path = config.ATTEMPTS_DIR / f"{problem['id']}_{clock.to_date(d).isoformat()}_{attempt_id}.md"
    lines = [f"# {problem['id']} — {problem['title']}", "",
             f"- Date: {clock.to_date(d).isoformat()}  |  Mode: {mode}  |  Status: {config.STATUSES[status]}",
             f"- Pattern guess: {guess or '—'} (actual: {problem['pattern']}, score: {score})", ""]
    for key, label in WORKFLOW_FIELDS:
        if key == "code":
            continue
        val = (workflow.get(key) or "").strip()
        if val:
            lines += [f"## {label}", val, ""]
    path.write_text("\n".join(lines), encoding="utf-8")
    return str(path)


def attempts(pid: str | None = None, limit: int = 500) -> list[dict]:
    if pid:
        return db.query("SELECT * FROM attempts WHERE problem_id=? ORDER BY id DESC LIMIT ?", (pid, limit))
    return db.query("SELECT a.*, p.title, p.pattern, p.difficulty FROM attempts a "
                    "LEFT JOIN problems p ON p.id=a.problem_id ORDER BY a.id DESC LIMIT ?", (limit,))


def status_map() -> dict[str, dict]:
    """problem_id → {best, last, attempts, last_date}."""
    rows = db.query("SELECT problem_id, status, completed_at FROM attempts ORDER BY id")
    out: dict[str, dict] = {}
    for r in rows:
        e = out.setdefault(r["problem_id"], {"best": r["status"], "attempts": 0})
        e["attempts"] += 1
        e["last"] = r["status"]
        e["last_date"] = r["completed_at"][:10]
        if STATUS_RANK[r["status"]] > STATUS_RANK[e["best"]]:
            e["best"] = r["status"]
    return out


def solved_ids() -> set[str]:
    return {pid for pid, e in status_map().items() if e["best"] in config.SOLVED_STATUSES}


# ------------------------------------------------------------------- topics
def topic_status_map() -> dict[str, dict]:
    return {r["slug"]: r for r in db.query("SELECT * FROM topic_progress")}


def set_topic_status(slug: str, status: str, confidence: int | None = None, today=None) -> None:
    if status not in ("not_started", "reading", "understood"):
        raise ValueError(status)
    prev = db.query_one("SELECT status FROM topic_progress WHERE slug=?", (slug,))
    db.execute(
        "INSERT INTO topic_progress(slug, status, confidence, updated_at) VALUES (?,?,?,?) "
        "ON CONFLICT(slug) DO UPDATE SET status=excluded.status, "
        "confidence=COALESCE(excluded.confidence, topic_progress.confidence), updated_at=excluded.updated_at",
        (slug, status, confidence, clock.now_iso()),
    )
    if status != "not_started" and (prev is None or prev["status"] != status):
        bump_activity(today, topics_studied=1)
    db.set_setting("last_topic", slug)


def pattern_note_path(slug: str):
    return config.PATTERN_NOTES_DIR / f"{slug}.md"


def read_pattern_note(slug: str) -> str:
    p = pattern_note_path(slug)
    if not p.exists():
        return ""
    text = p.read_text(encoding="utf-8")
    return re.sub(r"^# .*\n\n?", "", text, count=1)


def save_pattern_note(slug: str, title: str, text: str) -> str:
    config.PATTERN_NOTES_DIR.mkdir(parents=True, exist_ok=True)
    p = pattern_note_path(slug)
    p.write_text(f"# {title} — my notes\n\n{text.strip()}\n", encoding="utf-8")
    return str(p)


# ------------------------------------------------------------------- phases
def best_quiz_pct(phase_id: int) -> float | None:
    row = db.query_one(
        "SELECT MAX(100.0 * score / total) AS pct FROM assessments WHERE kind='phase' AND phase=? AND total>0",
        (phase_id,))
    return row["pct"] if row and row["pct"] is not None else None


def phase_progress(phase_id: int, smap: dict | None = None, tmap: dict | None = None) -> dict:
    phase = next(p for p in config.PHASES if p["id"] == phase_id)
    smap = status_map() if smap is None else smap
    tmap = topic_status_map() if tmap is None else tmap
    topics = phase["topics"]
    understood = sum(1 for s in topics if tmap.get(s, {}).get("status") == "understood")
    probs = content.phase_problems(phase_id)
    ids = [p["id"] for p in probs]
    attempted = [i for i in ids if i in smap]
    solved = [i for i in attempted if smap[i]["best"] in config.SOLVED_STATUSES]
    independent = [i for i in attempted if smap[i]["best"] == "independent"]
    quiz = best_quiz_pct(phase_id)
    c = config.PHASE_COMPLETION
    topics_pct = 100 * understood / len(topics) if topics else 100
    attempted_pct = 100 * len(attempted) / len(ids) if ids else 100
    independent_pct = 100 * len(independent) / len(attempted) if attempted else 0
    checks = {
        "topics": topics_pct >= c["min_topics_understood_pct"],
        "attempted": attempted_pct >= c["min_attempted_pct"],
        "independent": independent_pct >= c["min_independent_pct"],
        "quiz": quiz is not None and quiz >= c["min_quiz_pct"],
    }
    # Overall progress: weighted view used for the progress bar.
    overall = (0.3 * min(topics_pct, 100) + 0.3 * min(attempted_pct / c["min_attempted_pct"] * 100, 100)
               + 0.2 * min(independent_pct / c["min_independent_pct"] * 100, 100)
               + 0.2 * (min((quiz or 0) / c["min_quiz_pct"] * 100, 100)))
    return {
        "phase": phase, "topics_total": len(topics), "topics_understood": understood,
        "problems_total": len(ids), "attempted": len(attempted), "solved": len(solved),
        "independent": len(independent), "quiz_pct": quiz, "topics_pct": topics_pct,
        "attempted_pct": attempted_pct, "independent_pct": independent_pct,
        "checks": checks, "complete": all(checks.values()), "overall_pct": round(overall, 1),
    }


def all_phase_progress() -> list[dict]:
    smap, tmap = status_map(), topic_status_map()
    return [phase_progress(p["id"], smap, tmap) for p in config.PHASES]


def current_phase() -> int:
    """First incomplete phase at or after the starting phase chosen by the assessment."""
    start = int(db.get_setting("start_phase", 1) or 1)
    override = db.get_setting("current_phase_override")
    if override:
        return int(override)
    for prog in all_phase_progress():
        if prog["phase"]["id"] >= start and not prog["complete"]:
            return prog["phase"]["id"]
    return config.PHASES[-1]["id"]
