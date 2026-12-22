"""Smoke tests: every dashboard page renders without exceptions (Streamlit AppTest)."""
import pytest

from core import progress_tracker, mistake_journal
from tests.conftest import ROOT

st_testing = pytest.importorskip("streamlit.testing.v1")

PAGES = ["home", "daily_challenge", "revision", "learning_path", "problem_bank", "mock_interview",
         "mistake_journal", "analytics", "assessment", "python_reference", "settings"]

SCRIPT = """
import sys
sys.path.insert(0, {root!r})
from database import database as db
db.set_db_path({db!r})
from dashboard import common, {page}
{page}.render()
"""


def _app(page, db_path):
    return st_testing.AppTest.from_string(SCRIPT.format(root=str(ROOT), db=str(db_path), page=page),
                                          default_timeout=60)


@pytest.mark.parametrize("page", PAGES)
def test_page_renders_with_data(fresh_db, page):
    progress_tracker.record_attempt("ARR-001", "independent", pattern_guess="Prefix Sum", duration_min=15)
    progress_tracker.record_attempt("ARR-002", "unable", pattern_guess="Hashing", duration_min=25)
    mistake_journal.add("Edge case failure", "Empty input", problem_id="ARR-002")
    at = _app(page, fresh_db)
    at.run()
    assert not at.exception, [e.value for e in at.exception]


def test_workspace_run_and_submit(fresh_db):
    at = _app("problem_bank", fresh_db)
    at.session_state["bank_selected"] = "ARR-001"
    at.run()
    code = ("def range_sum(nums, queries):\n    p = [0]\n    for x in nums:\n        p.append(p[-1] + x)\n"
            "    return [p[r + 1] - p[l] for l, r in queries]\n")
    at.text_area(key="bank_ARR-001_code").set_value(code)
    next(b for b in at.button if b.label == "▶ Run tests").click()
    at.run()
    assert any("tests passed" in s.value for s in at.success)
    at.selectbox(key="bank_ARR-001_guess").set_value("Prefix Sum")
    next(b for b in at.button if b.label == "Submit attempt").click()
    at.run()
    assert not at.exception
    assert progress_tracker.status_map()["ARR-001"]["best"] == "independent"
