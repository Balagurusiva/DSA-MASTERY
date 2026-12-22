"""Daily scheduler, assessment, mock interviews and custom problems."""
import config
from core import (assessment, clock, content, custom_problems, daily_scheduler as ds, mock_interview,
                  progress_tracker as pt, revision_engine)
from database import database as db
from database.seed_data import seed
from tests.conftest import DAY0


def test_plan_is_persisted_and_fits_45_minutes(fresh_db):
    plan = ds.get_or_create_plan(DAY0)
    assert plan["learn"]["slug"] == config.PHASES[0]["topics"][0]
    pids = plan["solve"]["problems"]
    assert 1 <= len(pids) <= 2
    assert sum(content.problem(p).get("minutes", 20) for p in pids) <= config.SOLVE_BLOCK_MINUTES or len(pids) == 1
    # Phase 1 has no problems of its own → practise on Phase 2
    assert all(content.problem(p)["phase"] == 2 for p in pids)
    assert ds.get_or_create_plan(DAY0)["solve"] == plan["solve"]  # stable for the day
    ds.mark_done("learn", True, DAY0)
    assert ds.get_plan(DAY0)["done"]["learn"] is True
    assert ds.regenerate(DAY0)["done"]["learn"] is True  # ticks survive a rebuild


def test_plan_skips_solved_and_queued_problems(fresh_db):
    db.set_setting("start_phase", 3)
    first = ds.build_plan(DAY0)["solve"]["problems"]
    for pid in first:
        pt.record_attempt(pid, "independent", today=DAY0)
    nxt = ds.build_plan(clock.add_days(DAY0, 1))["solve"]["problems"]
    assert not set(first) & set(nxt)
    assert all(content.problem(p)["phase"] <= 3 for p in nxt)


def test_plan_uses_due_revision_and_limits_load(fresh_db):
    for pid in ["ARR-001", "ARR-002", "ARR-003", "ARR-004", "ARR-005", "ARR-006", "ARR-007"]:
        revision_engine.add_to_queue(pid, DAY0, due=DAY0)
    plan = ds.build_plan(DAY0)
    assert plan["recall"]["revision"] in {"ARR-001", "ARR-002", "ARR-003", "ARR-004", "ARR-005", "ARR-006",
                                          "ARR-007"}
    assert plan["recall"]["due_total"] == 7
    assert len(plan["solve"]["problems"]) == 1 and plan["warnings"]


def test_learn_continues_reading_then_uses_mistakes(fresh_db):
    db.set_setting("start_phase", 3)
    pt.set_topic_status("sliding_window", "reading")
    assert ds.build_plan(DAY0)["learn"]["slug"] == "sliding_window"
    pt.set_topic_status("hashing_frequency", "understood", 3)
    for pid in ("HSH-001", "HSH-002", "HSH-003"):
        from core import mistake_journal
        mistake_journal.add("Logical error", "wrong map key", problem_id=pid)
    learn = ds.build_plan(DAY0)["learn"]
    assert learn["mode"] == "mistakes" and learn["slug"] == "hashing_frequency"


def test_target_difficulty_adapts(fresh_db):
    assert ds.target_difficulty(5) == "Easy"
    for pid in ("ARR-001", "ARR-002", "ARR-003", "ARR-004"):
        pt.record_attempt(pid, "independent", today=DAY0)
    assert ds.target_difficulty(5) == "Hard"
    for pid in ("ARR-005", "ARR-006", "ARR-007", "ARR-008", "ARR-009", "ARR-010", "ARR-011"):
        pt.record_attempt(pid, "unable", today=DAY0)
    assert ds.target_difficulty(5) == "Easy"


# -------------------------------------------------------------- assessment
def test_assessment_grading_and_recommendation(fresh_db):
    qs = assessment.diagnostic_questions()
    assert len(qs) == 2 * len(config.PHASES)
    answers = {q["id"]: q["answer_idx"] for q in qs if q["phase"] <= 3}
    result = assessment.grade(qs, answers)
    assert result["per_phase"][1] == 100.0 and result["per_phase"][4] == 0.0
    rec = assessment.complete_initial(result, {p["id"]: 4 for p in config.PHASES}, today=DAY0)
    assert rec["start_phase"] == 4
    assert db.get_setting("start_phase") == 4
    assert "Binary Search" in rec["weak_patterns"]
    assert assessment.initial_done()


def test_low_self_rating_lowers_start_phase():
    assert assessment.recommend_start_phase({1: 100, 2: 100, 3: 100}, {1: 4, 2: 2, 3: 5}) == 2


def test_phase_quiz_counts_for_completion(fresh_db):
    qs = assessment.phase_questions(2)
    result = assessment.grade(qs, {q["id"]: q["answer_idx"] for q in qs})
    assessment.save("phase", result, phase=2)
    assert pt.best_quiz_pct(2) == 100.0


# ------------------------------------------------------------------- mock
def test_mock_sessions(fresh_db):
    for set_type, spec in mock_interview.SETS.items():
        ids = mock_interview.pick_problems(set_type, max_phase=11, seed=7)
        assert len(ids) == spec["count"] and len(set(ids)) == len(ids)
    adv = [content.problem(i)["difficulty"] for i in mock_interview.pick_problems("advanced", 11, seed=1)]
    assert sorted(adv) == ["Hard", "Medium"]
    sid = mock_interview.create_session("intermediate", seed=3, max_phase=11)
    s = mock_interview.get_session(sid)
    pid = s["problem_ids"][0]
    real = content.problem(pid)["pattern"]
    mock_interview.save_item(sid, pid, real, "my approach", solved=True)
    mock_interview.save_item(sid, pid, real, "updated approach", solved=True)  # update, no duplicate attempt
    assert db.scalar("SELECT COUNT(*) FROM attempts WHERE mode='mock'") == 1
    done = mock_interview.finish_session(sid, 4, "ok")
    assert done["pattern_score"] == 1.0 and done["solved_count"] == 1
    assert mock_interview.active_session() is None
    assert mock_interview.history()[0]["id"] == sid


def test_pattern_mix_records_no_attempts(fresh_db):
    sid = mock_interview.create_session("pattern_mix", seed=2, max_phase=11)
    pid = mock_interview.get_session(sid)["problem_ids"][0]
    mock_interview.save_item(sid, pid, "Hashing", "idea", solved=True)
    assert db.scalar("SELECT COUNT(*) FROM attempts") == 0


# ----------------------------------------------------------------- custom
def test_custom_problem_roundtrip(fresh_db, monkeypatch):
    p = custom_problems.build("Count Evens", "Easy", "Brute Force / Simulation", "Count even numbers.", "list → int",
                              "n ≤ 10^5", ["Loop once."], "Scan", "Count x % 2 == 0", "O(n)", "O(1)",
                              function="count_evens", signature="def count_evens(nums: list[int]) -> int:",
                              tests=[[[[1, 2, 4]], 2]], solution_code="def count_evens(nums):\n    "
                                                                     "return sum(x % 2 == 0 for x in nums)")
    assert p["id"] == "CUS-001"
    assert custom_problems.save(p) == []
    assert custom_problems.next_id() == "CUS-002"
    seed(force=True)
    assert content.problem("CUS-001")["is_custom"]
    bad = dict(p, id="CUS-002", pattern="Nonsense")
    assert custom_problems.save(bad)
    assert custom_problems.delete("CUS-001")
    seed(force=True)
    assert content.problem("CUS-001") is None
