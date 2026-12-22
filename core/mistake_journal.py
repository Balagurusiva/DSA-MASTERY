"""Mistake journal (Section 11)."""
from __future__ import annotations

import config
from core import clock, content
from database import database as db


def add(category: str, what_wrong: str, problem_id: str | None = None, pattern: str | None = None,
        why: str = "", should_have: str = "", avoid_next: str = "", today=None) -> int:
    if category not in config.MISTAKE_CATEGORIES:
        raise ValueError(f"Unknown mistake category {category!r}")
    if not what_wrong or not what_wrong.strip():
        raise ValueError("Describe what went wrong.")
    if problem_id and not pattern:
        p = content.problem(problem_id)
        pattern = p["pattern"] if p else None
    created = clock.now_iso() if today is None else f"{clock.to_date(today).isoformat()} 12:00:00"
    return db.execute(
        "INSERT INTO mistakes(problem_id, pattern, category, what_wrong, why, should_have, avoid_next, created_at) "
        "VALUES (?,?,?,?,?,?,?,?)",
        (problem_id or None, pattern, category, what_wrong.strip(), why.strip(), should_have.strip(),
         avoid_next.strip(), created),
    )


def list_all(include_resolved: bool = True, category: str | None = None, pattern: str | None = None) -> list[dict]:
    sql = "SELECT m.*, p.title FROM mistakes m LEFT JOIN problems p ON p.id = m.problem_id WHERE 1=1"
    params: list = []
    if not include_resolved:
        sql += " AND m.resolved = 0"
    if category:
        sql += " AND m.category = ?"
        params.append(category)
    if pattern:
        sql += " AND m.pattern = ?"
        params.append(pattern)
    return db.query(sql + " ORDER BY m.id DESC", params)


def set_resolved(mistake_id: int, resolved: bool = True) -> None:
    db.execute("UPDATE mistakes SET resolved=? WHERE id=?", (1 if resolved else 0, mistake_id))


def delete(mistake_id: int) -> None:
    db.execute("DELETE FROM mistakes WHERE id=?", (mistake_id,))


def counts_by_category(unresolved_only: bool = False) -> list[dict]:
    where = "WHERE resolved = 0" if unresolved_only else ""
    return db.query(f"SELECT category, COUNT(*) AS n FROM mistakes {where} GROUP BY category ORDER BY n DESC")


def counts_by_pattern(unresolved_only: bool = True) -> list[dict]:
    where = "AND resolved = 0" if unresolved_only else ""
    return db.query(
        f"SELECT pattern, COUNT(*) AS n FROM mistakes WHERE pattern IS NOT NULL {where} "
        "GROUP BY pattern ORDER BY n DESC")


def frequent(limit: int = 5) -> list[dict]:
    """Most frequent unresolved (category, pattern) pairs — shown on the dashboard."""
    return db.query(
        "SELECT category, COALESCE(pattern, '—') AS pattern, COUNT(*) AS n FROM mistakes WHERE resolved = 0 "
        "GROUP BY category, pattern ORDER BY n DESC, MAX(id) DESC LIMIT ?", (limit,))


def mistake_patterns(min_count: int = 2) -> list[str]:
    """Patterns with repeated unresolved mistakes (used by the daily scheduler)."""
    return [r["pattern"] for r in counts_by_pattern(True) if r["n"] >= min_count]


def export_markdown() -> str:
    """Write the full journal to notes/mistakes/mistake_journal.md and return the path."""
    rows = list_all()
    config.MISTAKE_NOTES_DIR.mkdir(parents=True, exist_ok=True)
    path = config.MISTAKE_NOTES_DIR / "mistake_journal.md"
    lines = ["# Mistake journal", "", f"Exported {clock.now_iso()} — {len(rows)} entries.", ""]
    by_cat: dict[str, list] = {}
    for r in rows:
        by_cat.setdefault(r["category"], []).append(r)
    for cat in config.MISTAKE_CATEGORIES:
        items = by_cat.get(cat)
        if not items:
            continue
        lines += [f"## {cat} ({len(items)})", ""]
        for r in items:
            title = f"{r['problem_id']} {r['title'] or ''}".strip() if r["problem_id"] else "General"
            flag = " ✅ resolved" if r["resolved"] else ""
            lines += [f"### {title} — {r['created_at'][:10]}{flag}",
                      f"- **Pattern:** {r['pattern'] or '—'}",
                      f"- **What went wrong:** {r['what_wrong']}",
                      f"- **Why:** {r['why'] or '—'}",
                      f"- **Correct approach:** {r['should_have'] or '—'}",
                      f"- **How to avoid next time:** {r['avoid_next'] or '—'}", ""]
    path.write_text("\n".join(lines), encoding="utf-8")
    return str(path)
