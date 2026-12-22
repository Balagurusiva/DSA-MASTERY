"""Progress tracking: attempts, drafts, activity, streaks, analytics, mistakes, phases."""
import pytest

import config
from core import (analytics, clock, content, mistake_journal, progress_tracker as pt, revision_engine,
                  streak_tracker)
from database import database as db
from tests.conftest import DAY0

D = lambda n: clock.add_days(DAY0, n)  # noqa: E731


# ---------------------------------------------------------------- patterns
def test_pattern_score_exact_family_wrong(fresh_db):
    p = content.problem("ARR-001")  # Prefix Sum
    assert pt.pattern_score("Prefix Sum", p) == 1.0
    assert pt.pattern_score("Difference Array", p) == 0.5  # same family
    assert pt.pattern_score("Graph BFS", p) == 0.0
    assert pt.pattern_score("Not sure", p) == 0.0
    assert pt.pattern_score(None, p) is None


def test_pattern_score_accepts_alternatives(fresh_db):
    p = content.problem("DPR-004")  # Knapsack DP, also Graph BFS
    assert pt.pattern_score("Graph BFS", p) == 1.0


def test_status_is_capped_by_help_used():
    assert pt.normalize_status("independent", 0, False) == "independent"
    assert pt.normalize_status("independent", 2, False) == "hints"
    assert pt.normalize_status("independent", 0, True) == "solution"
    assert pt.normalize_status("hints", 1, True) == "solution"
    assert pt.normalize_status("unable", 3, True) == "unable"
    with pytest.raises(ValueError):
        pt.normalize_status("amazing", 0, False)


# ------------------------------------------------------------------ drafts
def test_draft_lifecycle(fresh_db):
    d = pt.start_draft("ARR-001")
    assert d["started_at"] and d["workflow"] == {}
    pt.save_draft("ARR-001", workflow={"understanding": "sum ranges"}, code="x = 1")
    pt.save_draft("ARR-001", workflow={"time": "O(n)"}, hints_used=1)
    pt.save_draft("ARR-001", hints_used=0)  # hints never decrease
    d = pt.get_draft("ARR-001")
    assert d["workflow"] == {"understanding": "sum ranges", "time": "O(n)"}
    assert d["code"] == "x = 1" and d["hints_used"] == 1
    pt.clear_draft("ARR-001")
    assert pt.get_draft("ARR-001") is None


# ---------------------------------------------------------------- attempts
def test_record_attempt_updates_everything(fresh_db):
    code = "def range_sum(nums, queries):\n    return []\n"
    aid = pt.record_attempt("ARR-001", "independent", workflow={"time": "O(n)"}, code=code,
                            pattern_guess="Prefix Sum", confidence=4, duration_min=18, today=DAY0)
    a = db.query_one("SELECT * FROM attempts WHERE id=?", (aid,))
    assert a["status"] == "independent" and a["pattern_score"] == 1.0
    day = pt.get_day(DAY0)
    assert (day["problems_attempted"], day["problems_solved"], day["independent"]) == (1, 1, 1)
    assert day["minutes"] == 18
    assert revision_engine.get("ARR-001")["due_date"] == D(1).isoformat()
    sol = config.SOLUTIONS_DIR / "ARR-001.py"
    assert sol.exists() and "def range_sum" in sol.read_text(encoding="utf-8")
    assert list(config.ATTEMPTS_DIR.glob("ARR-001_*.md"))


def test_record_attempt_downgrades_dishonest_status(fresh_db):
    aid = pt.record_attempt("ARR-002", "independent", hints_used=2, today=DAY0)
    assert db.query_one("SELECT status FROM attempts WHERE id=?", (aid,))["status"] == "hints"
    assert pt.get_day(DAY0)["independent"] == 0


def test_unsolved_attempt_writes_no_solution_file(fresh_db):
    pt.record_attempt("ARR-003", "unable", code="def f(): pass", today=DAY0)
    assert not (config.SOLUTIONS_DIR / "ARR-003.py").exists()
    assert pt.get_day(DAY0)["problems_solved"] == 0


def test_revision_mode_counts_revisions_not_new_problems(fresh_db):
    pt.record_attempt("ARR-001", "independent", today=DAY0)
    pt.record_attempt("ARR-001", "independent", mode="revision", confidence=4, today=D(1))
    day = pt.get_day(D(1))
    assert day["revisions_done"] == 1 and day["problems_attempted"] == 0
    assert revision_engine.get("ARR-001")["stage"] == 1


def test_unknown_problem_rejected(fresh_db):
    with pytest.raises(KeyError):
        pt.record_attempt("ZZZ-000", "independent")


def test_status_map_keeps_best_and_last(fresh_db):
    pt.record_attempt("ARR-001", "unable", today=DAY0)
    pt.record_attempt("ARR-001", "independent", today=D(1))
    pt.record_attempt("ARR-001", "hints", hints_used=1, today=D(2))
    e = pt.status_map()["ARR-001"]
    assert e["best"] == "independent" and e["last"] == "hints" and e["attempts"] == 3
    assert pt.solved_ids() == {"ARR-001"}


# ------------------------------------------------------------------ topics
def test_topic_status_and_notes(fresh_db):
    pt.set_topic_status("two_pointers", "reading", today=DAY0)
    pt.set_topic_status("two_pointers", "understood", 4, today=DAY0)
    entry = pt.topic_status_map()["two_pointers"]
    assert entry["status"] == "understood" and entry["confidence"] == 4
    assert pt.get_day(DAY0)["topics_studied"] == 2
    with pytest.raises(ValueError):
        pt.set_topic_status("two_pointers", "mastered")
    pt.save_pattern_note("two_pointers", "Two Pointers", "Sorted → move the smaller side.")
    assert pt.read_pattern_note("two_pointers").startswith("Sorted")


def test_phase_completion_criteria(fresh_db):
    prog = pt.phase_progress(3)
    assert not prog["complete"] and prog["problems_total"] > 0
    for slug in config.PHASES[2]["topics"]:
        pt.set_topic_status(slug, "understood", 4)
    ids = [p["id"] for p in content.phase_problems(3)]
    for pid in ids[: (len(ids) + 1) // 2]:
        pt.record_attempt(pid, "independent", today=DAY0)
    prog = pt.phase_progress(3)
    assert prog["checks"]["topics"] and prog["checks"]["attempted"] and prog["checks"]["independent"]
    assert not prog["checks"]["quiz"] and not prog["complete"]
    db.execute("INSERT INTO assessments(kind, phase, taken_at, score, total, details_json) "
               "VALUES ('phase', 3, 'x', 4, 5, '{}')")
    assert pt.phase_progress(3)["complete"]


def test_current_phase_respects_start_and_override(fresh_db):
    assert pt.current_phase() == 1
    db.set_setting("start_phase", 4)
    assert pt.current_phase() == 4
    db.set_setting("current_phase_override", 7)
    assert pt.current_phase() == 7


def test_reflection_written_to_db_and_file(fresh_db):
    path = pt.save_reflection("Learned the window invariant.", 45, today=DAY0)
    assert pt.get_day(DAY0)["reflection"].startswith("Learned")
    assert pt.get_day(DAY0)["minutes"] == 45
    assert "window invariant" in open(path, encoding="utf-8").read()


# ----------------------------------------------------------------- streaks
def test_streaks(fresh_db):
    for n in (0, 1, 2, 5, 6):
        pt.bump_activity(D(n), problems_attempted=1)
    assert streak_tracker.longest_streak() == 3
    assert streak_tracker.total_days() == 5
    assert streak_tracker.current_streak(D(6)) == 2
    assert streak_tracker.current_streak(D(7)) == 2   # today not studied yet: yesterday still counts
    assert streak_tracker.current_streak(D(8)) == 0
    assert streak_tracker.studied_today(D(5))


# --------------------------------------------------------------- analytics
def test_summary_and_pattern_stats(fresh_db):
    pt.record_attempt("ARR-001", "independent", pattern_guess="Prefix Sum", today=DAY0)
    pt.record_attempt("ARR-002", "hints", hints_used=1, pattern_guess="Graph BFS", today=DAY0)
    pt.record_attempt("ARR-003", "unable", today=DAY0)
    s = analytics.summary(DAY0)
    assert s["attempted"] == 3 and s["solved"] == 2 and s["independent"] == 1 and s["with_hints"] == 1
    assert s["by_difficulty"]["Easy"]["solved"] >= 1
    assert s["independent_rate"] == pytest.approx(33.3, abs=0.1)
    assert s["recognition_accuracy"] == 50.0
    stats = {r["pattern"]: r for r in analytics.pattern_stats()}
    assert stats["Prefix Sum"]["attempts"] == 2
    assert analytics.weakest_patterns(5)[0]["pattern"] in ("Kadane", "Prefix Sum")


def test_weekly_and_daily_series(fresh_db):
    pt.record_attempt("ARR-001", "independent", today=DAY0, duration_min=20)
    wk = analytics.weekly_performance(2, today=D(3))
    assert wk[-1]["attempts"] == 1 and wk[-1]["minutes"] == 20
    days = analytics.daily_activity(7, today=D(3))
    assert len(days) == 7 and sum(d["attempted"] for d in days) == 1


# ---------------------------------------------------------------- mistakes
def test_mistake_journal(fresh_db):
    with pytest.raises(ValueError):
        mistake_journal.add("Not a category", "x")
    with pytest.raises(ValueError):
        mistake_journal.add("Logical error", "  ")
    mid = mistake_journal.add("Edge case failure", "Empty input crashed", problem_id="ARR-001")
    mistake_journal.add("Edge case failure", "Forgot single element", problem_id="ARR-005")
    mistake_journal.add("Logical error", "Off by one", problem_id="SLW-001")
    assert mistake_journal.list_all()[0]["pattern"] == "Sliding Window"
    assert mistake_journal.counts_by_category()[0] == {"category": "Edge case failure", "n": 2}
    assert mistake_journal.mistake_patterns(2) == ["Prefix Sum"]
    mistake_journal.set_resolved(mid)
    assert mistake_journal.mistake_patterns(2) == []
    path = mistake_journal.export_markdown()
    assert "Empty input crashed" in open(path, encoding="utf-8").read()
