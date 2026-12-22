"""Builds the realistic 45-minute daily plan (Section 8).

    5 min  Recall   – yesterday's concept clues + recall ONE due revision's approach
   10 min  Learn    – one concept page (new, weak, or mistake-driven)
   25 min  Solve    – 1–2 problems chosen by phase, weak patterns, mistakes and recent performance
    5 min  Reflect  – mistakes + 3-line summary

The plan is generated once per day and stored, so it doesn't change while you
work. You can regenerate it from the Daily Challenge page.
"""
from __future__ import annotations

import json
import random

import config
from core import analytics, clock, content, mistake_journal, progress_tracker, revision_engine
from database import database as db

SOLVE_MINUTES = config.SOLVE_BLOCK_MINUTES
HEAVY_REVISION_LOAD = 6
REFLECT_PROMPTS = [
    "What was the key clue in today's problem, and when would you notice it next time?",
    "What did you try first, and why did it (not) work?",
    "Which mistake will you avoid tomorrow? (log it in the Mistake Journal)",
]
DIFF_ORDER = {"Easy": 0, "Medium": 1, "Hard": 2}


# ------------------------------------------------------------------ storage
def get_plan(today=None) -> dict | None:
    d = clock.to_date(today or clock.today()).isoformat()
    row = db.query_one("SELECT * FROM daily_plans WHERE date=?", (d,))
    if not row:
        return None
    plan = json.loads(row["plan_json"])
    plan["done"] = json.loads(row["done_json"] or "{}")
    return plan


def get_or_create_plan(today=None) -> dict:
    plan = get_plan(today)
    if plan is None:
        plan = build_plan(today)
        _store(plan, {})
        plan["done"] = {}
    return plan


def regenerate(today=None) -> dict:
    old = get_plan(today) or {}
    plan = build_plan(today)
    done = old.get("done", {})
    _store(plan, done)
    plan["done"] = done
    return plan


def _store(plan: dict, done: dict) -> None:
    body = {k: v for k, v in plan.items() if k != "done"}
    db.execute(
        "INSERT INTO daily_plans(date, plan_json, done_json, created_at) VALUES (?,?,?,?) "
        "ON CONFLICT(date) DO UPDATE SET plan_json=excluded.plan_json, done_json=excluded.done_json",
        (plan["date"], json.dumps(body), json.dumps(done), clock.now_iso()),
    )


def mark_done(block: str, done: bool = True, today=None) -> None:
    plan = get_or_create_plan(today)
    flags = dict(plan.get("done", {}))
    flags[block] = bool(done)
    db.execute("UPDATE daily_plans SET done_json=? WHERE date=?", (json.dumps(flags), plan["date"]))


# ----------------------------------------------------------------- planning
def weak_patterns() -> list[str]:
    """Weak patterns from performance, falling back to the diagnostic assessment."""
    weak = [r["pattern"] for r in analytics.weakest_patterns(n=5, min_attempts=2)]
    if len(weak) < 3:
        for p in db.get_setting("assessment_weak_patterns", []) or []:
            if p not in weak:
                weak.append(p)
    return weak


def target_difficulty(phase: int) -> str:
    perf = analytics.recent_performance(10)
    if perf["count"] < 3:
        # Arrays/strings/two-pointers/windows are familiar to an intermediate learner.
        return "Medium" if phase <= 3 else "Easy"
    rate = perf["independent_rate"]
    if rate < 0.4:
        return "Easy"
    if rate < 0.75:
        return "Medium"
    return "Hard"


def _previous_topic(today, use_setting: bool = True) -> str | None:
    """The concept planned on the most recent earlier day (falls back to the last topic you opened)."""
    row = db.query_one("SELECT plan_json FROM daily_plans WHERE date < ? ORDER BY date DESC LIMIT 1",
                       (clock.to_date(today).isoformat(),))
    if row:
        slug = json.loads(row["plan_json"]).get("learn", {}).get("slug")
        if slug:
            return slug
    return db.get_setting("last_topic") if use_setting else None


def choose_topic(phase: int, today, weak: list[str], mistake_pats: list[str]) -> dict:
    tmap = progress_tracker.topic_status_map()
    prev = _previous_topic(today, use_setting=False)
    phase_topics = next(p for p in config.PHASES if p["id"] == phase)["topics"]

    def info(slug, mode, reason):
        t = content.topic(slug) or {"title": slug}
        return {"slug": slug, "title": t["title"], "mode": mode, "reason": reason}

    # 1. Repeated mistakes in a pattern you've already studied → re-study it.
    for pat in mistake_pats:
        slug = config.PATTERN_TOPIC.get(pat)
        if slug and tmap.get(slug, {}).get("status") == "understood" and slug != prev:
            return info(slug, "mistakes",
                        f"You have repeated unresolved mistakes in **{pat}**. Re-read 'Common mistakes' and "
                        f"'When NOT to use', then compare with your journal entries.")
    # 2. Next unfinished topic in the current phase (continue 'reading' first).
    reading = [s for s in phase_topics if tmap.get(s, {}).get("status") == "reading"]
    unread = [s for s in phase_topics if tmap.get(s, {}).get("status") in (None, "not_started")]
    if reading:
        return info(reading[0], "new", "Continue the page you started — finish it and mark it understood.")
    if unread:
        return info(unread[0], "new", f"Next concept in Phase {phase}.")
    # 3. Weak pattern.
    for pat in weak:
        slug = config.PATTERN_TOPIC.get(pat)
        if slug and slug != prev:
            return info(slug, "weak", f"**{pat}** is one of your weakest patterns. Focus on sections 4–5 "
                                      f"(recognition clues) and 9 (comparison).")
    # 4. Least-confident understood topic up to the current phase.
    pool = [s for ph in config.PHASES if ph["id"] <= phase for s in ph["topics"] if s != prev]
    if pool:
        pool.sort(key=lambda s: (tmap.get(s, {}).get("confidence") or 0, tmap.get(s, {}).get("updated_at") or ""))
        return info(pool[0], "review", "Light review of your least-confident topic.")
    return info(phase_topics[0], "review", "Review.")


def choose_problems(phase: int, today, topic_patterns: list[str], weak: list[str], mistake_pats: list[str],
                    max_problems: int = 2) -> tuple[list[str], dict, str]:
    smap = progress_tracker.status_map()
    queued = {r["problem_id"] for r in db.query("SELECT problem_id FROM revisions")}
    target = target_difficulty(phase)
    rng = random.Random(clock.to_date(today).toordinal())

    def candidates(max_phase):
        return [p for p in content.problems()
                if p["id"] not in queued and smap.get(p["id"], {}).get("best") not in config.SOLVED_STATUSES
                and p["phase"] <= max_phase and not p.get("is_custom")]

    # Phases without problems of their own (e.g. Phase 1) practise on the next phase that has some.
    pool = []
    for max_phase in range(phase, config.PHASES[-1]["id"] + 1):
        pool = candidates(max_phase)
        if pool:
            phase = max(phase, min(p["phase"] for p in pool if p["phase"] >= phase)
                        if any(p["phase"] >= phase for p in pool) else phase)
            break
    if not pool:
        return [], {}, target

    def score(p) -> tuple[float, str]:
        s, why = 0.0, []
        if p["pattern"] in topic_patterns:
            s += 3; why.append("matches today's concept")
        if p["pattern"] in weak:
            s += 2; why.append("weak pattern")
        if p["pattern"] in mistake_pats:
            s += 1.5; why.append("pattern with repeated mistakes")
        if p["phase"] == phase:
            s += 2
        else:
            s += 0.5; why.append(f"phase {p['phase']} reinforcement")
        gap = abs(DIFF_ORDER[p["difficulty"]] - DIFF_ORDER[target])
        s += 2 if gap == 0 else (0.5 if gap == 1 else -1)
        if p["id"] in smap:  # attempted before but never solved
            s += 0.5; why.append("unfinished earlier attempt")
        s += rng.random() * 0.4  # variety between equally good choices
        return s, ", ".join(why) or "next problem in your current phase"

    scored = sorted(((score(p), p) for p in pool), key=lambda x: -x[0][0])
    first_score, first = scored[0]
    picks, reasons = [first["id"]], {first["id"]: first_score[1]}
    remaining = SOLVE_MINUTES - int(first.get("minutes", 20))
    if max_problems > 1 and remaining >= 8:
        for (sc, why), p in scored[1:]:
            if int(p.get("minutes", 20)) <= remaining and p["pattern"] != first["pattern"]:
                picks.append(p["id"])
                reasons[p["id"]] = why + " · different pattern (practise recognising which tool fits)"
                break
    return picks, reasons, target


def build_plan(today=None) -> dict:
    today = clock.to_date(today or clock.today())
    phase = progress_tracker.current_phase()
    weak = weak_patterns()
    mistake_pats = mistake_journal.mistake_patterns(min_count=2)
    due = revision_engine.due(today)
    warnings = []

    prev_slug = _previous_topic(today)
    prev_topic = content.topic(prev_slug) if prev_slug else None
    recall = {
        "topic_slug": prev_slug if prev_topic else None,
        "topic_title": prev_topic["title"] if prev_topic else None,
        "revision": due[0]["problem_id"] if due else None,
        "due_total": len(due),
    }

    learn = choose_topic(phase, today, weak, mistake_journal.mistake_patterns(min_count=3))
    learn_topic = content.topic(learn["slug"])
    topic_pats = learn_topic["patterns"] if learn_topic else []

    heavy = len(due) >= HEAVY_REVISION_LOAD
    picks, reasons, target = choose_problems(phase, today, topic_pats, weak, mistake_pats,
                                             max_problems=1 if heavy else 2)
    note = ""
    if heavy:
        note = (f"You have {len(due)} revisions due. Today: solve ONE new problem, then spend the remaining "
                f"solve time on 2 more revisions from the Revision page. Don't try to clear everything at once.")
        warnings.append(note)
    if len(due) > 15:
        warnings.append("Revision backlog is large. Consider a revision-only day (skip new problems) — "
                        "the schedule adapts when you return.")
    return {
        "date": today.isoformat(),
        "phase": phase,
        "phase_title": next(p["title"] for p in config.PHASES if p["id"] == phase),
        "recall": recall,
        "learn": learn,
        "solve": {"problems": picks, "reasons": reasons, "target_difficulty": target, "note": note},
        "reflect": {"prompts": REFLECT_PROMPTS},
        "weak_patterns": weak[:5],
        "warnings": warnings,
    }


def plan_summary(plan: dict) -> str:
    lines = [f"- Phase {plan['phase']}: {plan['phase_title']}"]
    if plan["recall"].get("revision"):
        lines.append(f"- Recall: revision {plan['recall']['revision']}")
    lines.append(f"- Learn: {plan['learn']['title']} ({plan['learn']['mode']})")
    for pid in plan["solve"]["problems"]:
        p = content.problem(pid)
        if p:
            lines.append(f"- Solve: {pid} {p['title']} ({p['difficulty']})")
    return "\n".join(lines)
