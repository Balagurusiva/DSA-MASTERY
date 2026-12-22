"""Database operations: schema, CRUD helpers, settings, seeding, backup/restore."""
import sqlite3

import pytest

import config
from core import content
from database import database as db
from database.seed_data import seed


def test_init_creates_all_tables(empty_db):
    tables = {r["name"] for r in db.query("SELECT name FROM sqlite_master WHERE type='table'")}
    for t in ("topics", "problems", "quiz_questions", "topic_progress", "drafts", "attempts", "revisions",
              "revision_history", "mistakes", "daily_activity", "daily_plans", "mock_sessions", "mock_items",
              "assessments", "settings"):
        assert t in tables


def test_init_is_idempotent(empty_db):
    db.init_db()
    db.init_db()
    assert db.scalar("SELECT COUNT(*) FROM problems") == 0


def test_execute_query_scalar(empty_db):
    rid = db.execute("INSERT INTO mistakes(category, what_wrong, created_at) VALUES (?,?,?)",
                     ("Logical error", "x", "2026-01-01"))
    assert rid == 1
    assert db.query_one("SELECT what_wrong FROM mistakes WHERE id=?", (rid,))["what_wrong"] == "x"
    assert db.scalar("SELECT COUNT(*) FROM mistakes") == 1
    assert db.scalar("SELECT MAX(id) FROM attempts", default=-1) == -1
    assert db.query_one("SELECT * FROM mistakes WHERE id=999") is None


def test_failed_transaction_rolls_back(empty_db):
    with pytest.raises(sqlite3.IntegrityError):
        with db.connect() as conn:
            conn.execute("INSERT INTO settings(key, value) VALUES ('a', '1')")
            conn.execute("INSERT INTO settings(key, value) VALUES ('a', '2')")  # duplicate PK
    assert db.get_setting("a") is None


def test_settings_roundtrip_json(empty_db):
    assert db.get_setting("missing", "dflt") == "dflt"
    db.set_setting("obj", {"a": [1, 2]})
    db.set_setting("obj", {"a": [3]})
    assert db.get_setting("obj") == {"a": [3]}
    db.set_setting("flag", False)
    assert db.get_setting("flag", True) is False


def test_check_constraint_on_difficulty(empty_db):
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO problems(id,title,category,difficulty,pattern,phase,data_json) "
                   "VALUES ('X','t','c','Impossible','p',1,'{}')")


def test_seed_counts_and_idempotence(fresh_db):
    n = db.scalar("SELECT COUNT(*) FROM problems")
    assert n >= 250
    assert db.scalar("SELECT COUNT(*) FROM topics") == sum(len(p["topics"]) for p in config.PHASES)
    assert db.scalar("SELECT COUNT(*) FROM quiz_questions") >= 50
    again = seed()
    assert again["changed"] is False
    assert db.scalar("SELECT COUNT(*) FROM problems") == n


def test_seed_never_touches_progress(fresh_db):
    db.execute("INSERT INTO attempts(problem_id, status, completed_at) VALUES ('ARR-001','independent','x')")
    seed(force=True)
    assert db.scalar("SELECT COUNT(*) FROM attempts") == 1


def test_content_cache_reads_problem_json(fresh_db):
    p = content.problem("ARR-001")
    assert p["title"] and p["tests"] and p["approaches"]
    assert content.problem("NOPE-999") is None
    assert len(content.topics()) == db.scalar("SELECT COUNT(*) FROM topics")


def test_backup_validate_and_restore(fresh_db, tmp_path):
    db.set_setting("marker", "before")
    path = db.backup(tmp_path / "bk", label="t")
    assert path.exists()
    assert db.validate_backup(path) == (True, "ok")
    db.set_setting("marker", "after")
    safety = db.restore(path)
    assert db.get_setting("marker") == "before"
    assert safety is not None and safety.exists()


def test_validate_rejects_bad_files(tmp_path, empty_db):
    junk = tmp_path / "junk.db"
    junk.write_bytes(b"not a database at all" * 10)
    ok, _ = db.validate_backup(junk)
    assert not ok
    other = tmp_path / "other.db"
    conn = sqlite3.connect(other)
    conn.execute("CREATE TABLE something(x)")
    conn.close()
    ok, msg = db.validate_backup(other)
    assert not ok and "missing tables" in msg
    with pytest.raises(ValueError):
        db.restore(other)
