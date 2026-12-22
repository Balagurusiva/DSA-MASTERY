"""Shared fixtures.

Every test gets its own SQLite file and its own output folders, so the
real database and your notes/practice files are never touched.
"""
import shutil
import sys
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import config  # noqa: E402
from core import content  # noqa: E402
from database import database as db  # noqa: E402

DAY0 = date(2026, 1, 5)  # a Monday; tests pass explicit dates


@pytest.fixture(scope="session")
def seeded_template(tmp_path_factory):
    """Seed once per session; each test copies the file (seeding takes ~0.4s)."""
    path = tmp_path_factory.mktemp("template") / "template.db"
    db.set_db_path(path)
    from database.seed_data import seed
    seed(force=True)
    return path


@pytest.fixture
def fresh_db(tmp_path, seeded_template, monkeypatch):
    path = tmp_path / "test.db"
    shutil.copyfile(seeded_template, path)
    db.set_db_path(path)
    content.invalidate()
    for name in ("SOLUTIONS_DIR", "ATTEMPTS_DIR", "CUSTOM_PROBLEMS_DIR", "DAILY_LOG_DIR", "MISTAKE_NOTES_DIR",
                 "PATTERN_NOTES_DIR", "BACKUP_DIR", "REVISION_DIR"):
        monkeypatch.setattr(config, name, tmp_path / name.lower())
    yield path
    content.invalidate()


@pytest.fixture
def empty_db(tmp_path):
    path = tmp_path / "empty.db"
    db.set_db_path(path)
    db.init_db()
    content.invalidate()
    yield path
    content.invalidate()
