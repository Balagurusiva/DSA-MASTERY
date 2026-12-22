"""Thin SQLite access layer.

A fresh connection is opened per operation. SQLite is fast enough for a single
user, and short-lived connections avoid Streamlit's thread issues while making
every write durable as soon as the call returns.
"""
from __future__ import annotations

import json
import shutil
import sqlite3
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable

import config

_db_path: Path = Path(config.DB_PATH)

REQUIRED_TABLES = {"problems", "attempts", "revisions", "mistakes", "daily_activity", "topics"}


def set_db_path(path: str | Path) -> None:
    """Point the app at another database file (used by tests)."""
    global _db_path
    _db_path = Path(path)


def get_db_path() -> Path:
    return _db_path


@contextmanager
def connect():
    _db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(_db_path, timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db() -> None:
    schema = Path(config.SCHEMA_PATH).read_text(encoding="utf-8")
    with connect() as conn:
        conn.executescript(schema)


def query(sql: str, params: Iterable[Any] = ()) -> list[dict]:
    with connect() as conn:
        return [dict(r) for r in conn.execute(sql, tuple(params)).fetchall()]


def query_one(sql: str, params: Iterable[Any] = ()) -> dict | None:
    rows = query(sql, params)
    return rows[0] if rows else None


def scalar(sql: str, params: Iterable[Any] = (), default: Any = 0) -> Any:
    with connect() as conn:
        row = conn.execute(sql, tuple(params)).fetchone()
    if row is None or row[0] is None:
        return default
    return row[0]


def execute(sql: str, params: Iterable[Any] = ()) -> int:
    """Run a write statement and return lastrowid."""
    with connect() as conn:
        cur = conn.execute(sql, tuple(params))
        return cur.lastrowid


def executemany(sql: str, rows: Iterable[Iterable[Any]]) -> None:
    with connect() as conn:
        conn.executemany(sql, [tuple(r) for r in rows])


# ----------------------------------------------------------------- settings
def get_setting(key: str, default: Any = None) -> Any:
    row = query_one("SELECT value FROM settings WHERE key = ?", (key,))
    if row is None:
        return default
    try:
        return json.loads(row["value"])
    except (TypeError, json.JSONDecodeError):
        return row["value"]


def set_setting(key: str, value: Any) -> None:
    execute(
        "INSERT INTO settings(key, value) VALUES(?, ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (key, json.dumps(value)),
    )


# ------------------------------------------------------------ backup/restore
def backup(dest_dir: str | Path | None = None, label: str = "manual") -> Path:
    """Copy the live database using SQLite's online backup API."""
    dest_dir = Path(dest_dir or config.BACKUP_DIR)
    dest_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    dest = dest_dir / f"dsa_mastery_{label}_{stamp}.db"
    src = sqlite3.connect(_db_path)
    dst = sqlite3.connect(dest)
    try:
        src.backup(dst)
    finally:
        dst.close()
        src.close()
    return dest


def validate_backup(path: str | Path) -> tuple[bool, str]:
    try:
        conn = sqlite3.connect(f"file:{Path(path).as_posix()}?mode=ro", uri=True)
        tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        conn.close()
    except sqlite3.DatabaseError as exc:
        return False, f"Not a valid SQLite database: {exc}"
    missing = REQUIRED_TABLES - tables
    if missing:
        return False, f"Backup is missing tables: {', '.join(sorted(missing))}"
    return True, "ok"


def restore(path: str | Path) -> Path:
    """Replace the live database with a backup. A safety backup is made first."""
    ok, msg = validate_backup(path)
    if not ok:
        raise ValueError(msg)
    safety = backup(label="pre_restore") if _db_path.exists() else None
    shutil.copyfile(path, _db_path)
    init_db()  # add any tables introduced after the backup was taken
    return safety
