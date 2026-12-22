"""Problem bank loader.

Each category folder contains `bank.py` with a module-level `PROBLEMS` list.
Custom problems you add in the app are saved as JSON in
practice/custom_problems/ and loaded here as well.
"""
from __future__ import annotations

import importlib
import json
import re
from pathlib import Path

import config

REQUIRED_FIELDS = (
    "id", "title", "difficulty", "pattern", "data_structure", "prerequisites", "outcome",
    "minutes", "description", "io", "constraints", "hints", "approaches",
)


def load_category(category: str) -> list[dict]:
    module = importlib.import_module(f"problems.{category}.bank")
    out = []
    for p in module.PROBLEMS:
        p = dict(p)
        p["category"] = category
        p["phase"] = config.CATEGORIES[category]["phase"]
        p.setdefault("source", "Classic interview problem")
        out.append(p)
    return out


def load_custom() -> list[dict]:
    out = []
    folder = Path(config.CUSTOM_PROBLEMS_DIR)
    if not folder.exists():
        return out
    for f in sorted(folder.glob("*.json")):
        try:
            p = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        p["is_custom"] = True
        p.setdefault("category", "custom")
        p.setdefault("phase", config.CATEGORIES.get(p["category"], {}).get("phase", 11))
        out.append(p)
    return out


def load_all(include_custom: bool = True) -> list[dict]:
    problems = []
    for category in config.CATEGORIES:
        problems.extend(load_category(category))
    if include_custom:
        problems.extend(load_custom())
    return problems


def param_names(signature: str) -> list[str]:
    """'def f(nums: list[int], k: int) -> int:' -> ['nums', 'k']"""
    m = re.search(r"\((.*)\)", signature or "", re.S)
    if not m:
        return []
    names, depth, current = [], 0, ""
    for ch in m.group(1):
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        if ch == "," and depth == 0:
            names.append(current)
            current = ""
        else:
            current += ch
    names.append(current)
    cleaned = [n.split(":")[0].split("=")[0].strip() for n in names]
    return [n for n in cleaned if n and n != "self"]


def examples_for(problem: dict, limit: int = 2) -> list[dict]:
    """Explicit examples if given, otherwise derived from the first tests."""
    if problem.get("examples"):
        return problem["examples"]
    out = []
    tests = problem.get("tests") or []
    if problem.get("kind") == "design":
        for ops, args, expected in tests[:1]:
            out.append({"input": f"operations = {ops}\narguments  = {args}", "output": repr(expected)})
        return out
    names = param_names(problem.get("signature", ""))
    for args, expected in tests[:limit]:
        if len(names) == len(args):
            text = ", ".join(f"{n} = {a!r}" for n, a in zip(names, args))
        else:
            text = ", ".join(repr(a) for a in args)
        out.append({"input": text, "output": repr(expected)})
    return out


def hint_ladder(problem: dict) -> list[str]:
    """Authored hints, then a final strategy hint (recommended approach idea, no code)."""
    hints = list(problem.get("hints") or [])
    approaches = problem.get("approaches") or []
    if approaches:
        best = approaches[-1]
        hints.append(f"Strategy: {best['name']} — {best['idea']} Target: {best['time']} time, "
                     f"{best['space']} space.")
    return hints


def validate(problems: list[dict]) -> list[str]:
    """Return a list of human-readable problems with the bank (empty = valid)."""
    errors, seen_ids, seen_titles = [], set(), set()
    for p in problems:
        pid = p.get("id", "<missing id>")
        for field in REQUIRED_FIELDS:
            if not p.get(field):
                errors.append(f"{pid}: missing field '{field}'")
        if pid in seen_ids:
            errors.append(f"{pid}: duplicate id")
        seen_ids.add(pid)
        title = p.get("title", "").lower()
        if title in seen_titles:
            errors.append(f"{pid}: duplicate title '{p.get('title')}'")
        seen_titles.add(title)
        if p.get("difficulty") not in config.DIFFICULTIES:
            errors.append(f"{pid}: bad difficulty {p.get('difficulty')}")
        for pat in [p.get("pattern")] + list(p.get("also", [])):
            if pat not in config.PATTERN_FAMILY:
                errors.append(f"{pid}: unknown pattern '{pat}'")
        cat = p.get("category")
        if cat in config.CATEGORIES and not pid.startswith(config.CATEGORIES[cat]["prefix"] + "-"):
            errors.append(f"{pid}: id prefix does not match category {cat}")
        if p.get("tests") and not p.get("function"):
            errors.append(f"{pid}: has tests but no function name")
    return errors
