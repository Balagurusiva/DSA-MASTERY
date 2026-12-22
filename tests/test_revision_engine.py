"""Spaced-repetition scheduling."""
import pytest

import config
from core import clock, revision_engine as rev
from database import database as db
from tests.conftest import DAY0

D = lambda n: clock.add_days(DAY0, n)  # noqa: E731


# ------------------------------------------------------------ pure function
@pytest.mark.parametrize("stage,expected_stage,gap", [(0, 1, 3), (1, 2, 7), (2, 3, 14), (3, 4, 30)])
def test_success_moves_up_the_ladder(stage, expected_stage, gap):
    assert rev.next_schedule(stage, "independent", 4, False) == (expected_stage, gap, "active")


def test_success_at_last_stage_masters():
    assert rev.next_schedule(4, "independent", 5, False) == (4, config.MAINTENANCE_INTERVAL, "mastered")


def test_low_confidence_success_repeats_stage():
    assert rev.next_schedule(2, "independent", 2, False) == (2, 7, "active")


def test_hints_keep_stage_with_half_interval():
    assert rev.next_schedule(3, "hints", 3, False) == (3, 7, "active")
    assert rev.next_schedule(0, "hints", 3, False) == (0, 1, "active")


@pytest.mark.parametrize("status", ["solution", "unable"])
def test_failure_resets(status):
    assert rev.next_schedule(3, status, 3, False) == (0, 1, "active")


def test_needs_revision_steps_back():
    assert rev.next_schedule(2, "needs_revision", None, False) == (1, 1, "active")
    assert rev.next_schedule(0, "needs_revision", None, False) == (0, 1, "active")


def test_mastered_problem_stays_mastered_or_drops_to_30_day_rung():
    assert rev.next_schedule(4, "independent", 4, True)[2] == "mastered"
    assert rev.next_schedule(4, "independent", 1, True) == (4, 30, "active")


def test_unknown_status_raises():
    with pytest.raises(ValueError):
        rev.next_schedule(0, "great", None, False)


# --------------------------------------------------------------- with db
def test_first_completion_enters_queue_for_tomorrow(fresh_db):
    row = rev.process_outcome("ARR-001", "independent", 4, today=DAY0)
    assert row["stage"] == 0 and row["due_date"] == D(1).isoformat()
    assert rev.history("ARR-001")[0]["prev_stage"] is None


def test_failed_first_attempt_also_queued(fresh_db):
    row = rev.process_outcome("ARR-002", "unable", None, today=DAY0)
    assert row["due_date"] == D(1).isoformat()


def test_full_ladder_to_mastery(fresh_db):
    rev.process_outcome("ARR-001", "independent", 4, today=DAY0)
    day, expected = 1, [(1, 3), (2, 7), (3, 14), (4, 30)]
    for stage, gap in expected:
        row = rev.process_outcome("ARR-001", "independent", 4, today=D(day), mode="revision")
        assert row["stage"] == stage
        assert row["due_date"] == D(day + gap).isoformat()
        day += gap
    row = rev.process_outcome("ARR-001", "independent", 5, today=D(day), mode="revision")
    assert row["status"] == "mastered"
    assert row["due_date"] == D(day + config.MAINTENANCE_INTERVAL).isoformat()
    assert row["successes"] == 5 and row["total_reviews"] == 5


def test_failure_in_review_resets_and_counts_lapse(fresh_db):
    rev.process_outcome("ARR-001", "independent", 4, today=DAY0)
    rev.process_outcome("ARR-001", "independent", 4, today=D(1), mode="revision")  # stage 1
    row = rev.process_outcome("ARR-001", "unable", 1, today=D(4), mode="revision")
    assert row["stage"] == 0 and row["lapses"] == 1 and row["due_date"] == D(5).isoformat()


def test_early_practice_success_does_not_skip_review(fresh_db):
    rev.process_outcome("ARR-001", "independent", 4, today=DAY0)       # due D1
    rev.process_outcome("ARR-001", "independent", 4, today=D(1), mode="revision")  # stage 1, due D4
    assert rev.process_outcome("ARR-001", "independent", 5, today=D(2), mode="practice") is None
    assert rev.get("ARR-001")["due_date"] == D(4).isoformat()


def test_early_practice_failure_pulls_review_forward(fresh_db):
    rev.process_outcome("ARR-001", "independent", 4, today=DAY0)
    rev.process_outcome("ARR-001", "independent", 4, today=D(1), mode="revision")
    row = rev.process_outcome("ARR-001", "unable", 1, today=D(2), mode="practice")
    assert row["due_date"] == D(3).isoformat() and row["stage"] == 0


def test_overdue_days_recorded(fresh_db):
    rev.process_outcome("ARR-001", "independent", 4, today=DAY0)  # due D1
    rev.process_outcome("ARR-001", "independent", 4, today=D(6), mode="revision")
    assert rev.history("ARR-001")[0]["was_overdue_days"] == 5


def test_due_and_upcoming_queries(fresh_db):
    rev.add_to_queue("ARR-001", DAY0, due=D(-3))
    rev.add_to_queue("ARR-002", DAY0, due=D(0))
    rev.add_to_queue("ARR-003", DAY0, due=D(2))
    rev.add_to_queue("ARR-004", DAY0, due=D(20))
    due = rev.due(DAY0)
    assert [r["problem_id"] for r in due] == ["ARR-001", "ARR-002"]
    assert due[0]["overdue_days"] == 3
    assert [r["problem_id"] for r in rev.upcoming(DAY0, 7)] == ["ARR-003"]
    assert rev.due_count(DAY0) == 2
    assert rev.add_to_queue("ARR-001", DAY0) is False  # no duplicates


def test_import_prior_spreads_two_per_day(fresh_db):
    n = rev.import_prior(config.PRIOR_SOLVED_IDS, today=DAY0, per_day=2)
    assert n == len(config.PRIOR_SOLVED_IDS)
    per_day = db.query("SELECT due_date, COUNT(*) AS n FROM revisions GROUP BY due_date")
    assert max(r["n"] for r in per_day) == 2
    assert min(r["due_date"] for r in per_day) == D(1).isoformat()
    assert rev.import_prior(config.PRIOR_SOLVED_IDS, today=DAY0) == 0  # idempotent


def test_stats_and_export(fresh_db):
    rev.process_outcome("ARR-001", "independent", 4, today=DAY0)
    rev.process_outcome("ARR-001", "independent", 4, today=D(1), mode="revision")
    rev.process_outcome("ARR-002", "independent", 4, today=DAY0)
    rev.process_outcome("ARR-002", "unable", 1, today=D(1), mode="revision")
    s = rev.stats()
    assert s["in_queue"] == 2 and s["reviews_done"] == 2 and s["success_rate"] == 50.0
    path = rev.export_markdown(DAY0)
    assert "ARR-001" in open(path, encoding="utf-8").read()
