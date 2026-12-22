"""Seed content tables from the files in the repository.

Runs automatically when the app starts. It is idempotent: content is hashed and
the database is only rewritten when a learning page, problem bank or quiz
question changed. Progress tables (attempts, revisions, mistakes, ...) are never
touched.

Run manually with:  python -m database.seed_data  [--force]
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core import content  # noqa: E402
from core.assessment_bank import QUESTIONS  # noqa: E402
from database import database as db  # noqa: E402
from learning_material.curriculum import all_topics  # noqa: E402
from problems import load_all, validate  # noqa: E402


def _hash(obj) -> str:
    raw = json.dumps(obj, sort_keys=True, default=str).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def collect() -> tuple[list[dict], list[dict], list[dict]]:
    return all_topics(), load_all(), QUESTIONS


def seed(force: bool = False) -> dict:
    """Upsert all content. Returns a small report."""
    db.init_db()
    topics, problems, questions = collect()
    digest = _hash([topics, problems, questions])
    report = {"changed": False, "topics": len(topics), "problems": len(problems),
              "questions": len(questions), "errors": []}
    if not force and db.get_setting("content_hash") == digest and db.scalar("SELECT COUNT(*) FROM problems"):
        return report

    report["errors"] = validate(problems)
    # Skip broken problems rather than refusing to start the app.
    bad_ids = {e.split(":")[0] for e in report["errors"] if "duplicate" not in e}
    problems = [p for p in problems if p.get("id") not in bad_ids]
    seen: set[str] = set()
    unique = []
    for p in problems:
        if p["id"] not in seen:
            seen.add(p["id"])
            unique.append(p)
    problems = unique

    with db.connect() as conn:
        conn.executemany(
            "INSERT INTO topics(slug, title, section, phase, order_idx, file_path, summary, patterns_json) "
            "VALUES (?,?,?,?,?,?,?,?) ON CONFLICT(slug) DO UPDATE SET title=excluded.title, "
            "section=excluded.section, phase=excluded.phase, order_idx=excluded.order_idx, "
            "file_path=excluded.file_path, summary=excluded.summary, patterns_json=excluded.patterns_json",
            [(t["slug"], t["title"], t["section"], t["phase"], t["order_idx"], t["file_path"],
              t["summary"], json.dumps(t["patterns"])) for t in topics],
        )
        slugs = [t["slug"] for t in topics]
        conn.execute(f"DELETE FROM topics WHERE slug NOT IN ({','.join('?' * len(slugs))})", slugs)

        conn.executemany(
            "INSERT INTO problems(id, title, category, difficulty, pattern, data_structure, phase, est_minutes, "
            "source, is_custom, data_json) VALUES (?,?,?,?,?,?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET "
            "title=excluded.title, category=excluded.category, difficulty=excluded.difficulty, "
            "pattern=excluded.pattern, data_structure=excluded.data_structure, phase=excluded.phase, "
            "est_minutes=excluded.est_minutes, source=excluded.source, is_custom=excluded.is_custom, "
            "data_json=excluded.data_json",
            [(p["id"], p["title"], p["category"], p["difficulty"], p["pattern"], p.get("data_structure"),
              int(p.get("phase", 11)), int(p.get("minutes", 20)), p.get("source"),
              1 if p.get("is_custom") else 0, json.dumps(p, default=str)) for p in problems],
        )
        ids = [p["id"] for p in problems]
        if ids:
            conn.execute(f"DELETE FROM problems WHERE id NOT IN ({','.join('?' * len(ids))})", ids)

        conn.executemany(
            "INSERT INTO quiz_questions(id, phase, area, question, options_json, answer_idx, explanation) "
            "VALUES (?,?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET phase=excluded.phase, area=excluded.area, "
            "question=excluded.question, options_json=excluded.options_json, answer_idx=excluded.answer_idx, "
            "explanation=excluded.explanation",
            [(q["id"], q["phase"], q["area"], q["question"], json.dumps(q["options"]), q["answer_idx"],
              q["explanation"]) for q in questions],
        )
        qids = [q["id"] for q in questions]
        conn.execute(f"DELETE FROM quiz_questions WHERE id NOT IN ({','.join('?' * len(qids))})", qids)

    db.set_setting("content_hash", digest)
    if db.get_setting("installed_on") is None:
        from core.clock import today
        db.set_setting("installed_on", today().isoformat())
    content.invalidate()
    report["changed"] = True
    return report


def ensure_ready() -> dict:
    """Create tables if needed and seed content. Safe to call on every start."""
    return seed()


if __name__ == "__main__":
    r = seed(force="--force" in sys.argv)
    print(f"Seeded: {r['problems']} problems, {r['topics']} topics, {r['questions']} quiz questions "
          f"(changed={r['changed']})")
    for e in r["errors"]:
        print("WARNING:", e)
