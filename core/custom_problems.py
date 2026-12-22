"""Create, list and delete your own problems (saved as JSON in practice/custom_problems/)."""
from __future__ import annotations

import json
import re

import config
from problems import validate

PREFIX = "CUS"


def _files():
    folder = config.CUSTOM_PROBLEMS_DIR
    folder.mkdir(parents=True, exist_ok=True)
    return sorted(folder.glob("*.json"))


def list_custom() -> list[dict]:
    out = []
    for f in _files():
        try:
            out.append(json.loads(f.read_text(encoding="utf-8")))
        except json.JSONDecodeError:
            continue
    return out


def next_id() -> str:
    nums = [int(m.group(1)) for f in _files() if (m := re.match(rf"{PREFIX}-(\d+)", f.stem))]
    return f"{PREFIX}-{(max(nums) + 1) if nums else 1:03d}"


def build(title: str, difficulty: str, pattern: str, description: str, io: str, constraints: str,
          hints: list[str], approach_name: str, approach_idea: str, time: str, space: str,
          data_structure: str = "Array", function: str = "", signature: str = "", tests: list | None = None,
          solution_code: str = "", source: str = "Custom", minutes: int = 20, outcome: str = "",
          category: str = "custom") -> dict:
    pid = next_id()
    approach = {"name": approach_name or "My approach", "idea": approach_idea or "—", "time": time or "?",
                "space": space or "?"}
    if solution_code.strip():
        approach["code"] = solution_code
    problem = {
        "id": pid, "title": title.strip(), "difficulty": difficulty, "pattern": pattern,
        "data_structure": data_structure or "Array", "prerequisites": [config.PATTERN_TOPIC.get(pattern, "")],
        "minutes": int(minutes), "outcome": outcome or f"Practise {pattern}.", "source": source or "Custom",
        "description": description.strip(), "io": io.strip() or "See description.",
        "constraints": constraints.strip() or "Not specified.", "hints": [h for h in hints if h.strip()] or
        ["Restate the problem and check the constraints."], "approaches": [approach],
        "category": category, "is_custom": True,
    }
    if function and signature:
        problem["function"] = function
        problem["signature"] = signature
        problem["tests"] = tests or []
    return problem


def save(problem: dict) -> list[str]:
    """Validate and write. Returns validation errors (empty = saved)."""
    existing = list_custom()
    errors = validate(existing + [problem])
    errors = [e for e in errors if e.startswith(problem["id"]) or "duplicate title" in e]
    if errors:
        return errors
    path = config.CUSTOM_PROBLEMS_DIR / f"{problem['id']}.json"
    path.write_text(json.dumps(problem, indent=2), encoding="utf-8")
    return []


def delete(pid: str) -> bool:
    path = config.CUSTOM_PROBLEMS_DIR / f"{pid}.json"
    if path.exists():
        path.unlink()
        return True
    return False
