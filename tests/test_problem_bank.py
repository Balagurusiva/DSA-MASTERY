"""Problem bank integrity, reference solutions, code runner and learning pages."""
import re

import pytest

import config
from core.code_runner import compare, run_tests, run_tests_inprocess
from learning_material.curriculum import SECTIONS, page_path, read_page, split_sections
from problems import examples_for, hint_ladder, load_all, param_names, validate

PROBLEMS = load_all(include_custom=False)
SOLUTIONS = [(p["id"], a["name"], a["code"]) for p in PROBLEMS for a in p["approaches"] if a.get("code")]
BY_ID = {p["id"]: p for p in PROBLEMS}


def test_bank_is_valid():
    assert validate(PROBLEMS) == []


def test_bank_size_and_spread():
    assert len(PROBLEMS) >= 250
    for cat in config.CATEGORIES:
        n = sum(1 for p in PROBLEMS if p["category"] == cat)
        assert 10 <= n <= 20, (cat, n)
    for diff in config.DIFFICULTIES:
        assert any(p["difficulty"] == diff for p in PROBLEMS)


def test_every_problem_is_testable_and_explained():
    for p in PROBLEMS:
        assert p.get("tests"), p["id"]
        assert any(a.get("code") for a in p["approaches"]), p["id"]
        assert len(p["hints"]) >= 1 and len(hint_ladder(p)) >= 2, p["id"]
        assert p.get("key_insight") and p.get("edge_cases"), p["id"]


def test_prior_solved_ids_exist():
    assert set(config.PRIOR_SOLVED_IDS) <= set(BY_ID)


def test_every_pattern_has_a_learning_page():
    for pattern, slug in config.PATTERN_TOPIC.items():
        assert slug in SECTIONS and page_path(slug).exists(), pattern


@pytest.mark.parametrize("pid,name,code", SOLUTIONS, ids=[f"{s[0]}:{s[1]}" for s in SOLUTIONS])
def test_reference_solution_passes(pid, name, code):
    report = run_tests_inprocess(code, BY_ID[pid])
    assert report["error"] is None, report["error"]
    assert report["all_passed"], [r for r in report["results"] if not r["passed"]][:2]


def test_runner_reports_wrong_answers_and_errors():
    p = BY_ID["ARR-001"]
    wrong = run_tests_inprocess("def range_sum(nums, queries):\n    return []", p)
    assert not wrong["all_passed"] and wrong["passed"] == 0
    crash = run_tests_inprocess("def range_sum(nums, queries):\n    return 1/0", p)
    assert not crash["all_passed"] and "ZeroDivisionError" in crash["results"][0]["error"]
    syntax = run_tests_inprocess("def range_sum(:", p)
    assert syntax["error"].startswith("SyntaxError")
    missing = run_tests_inprocess("def other(): pass", p)
    assert "range_sum" in missing["error"]


def test_subprocess_runner_and_timeout():
    p = BY_ID["ARR-001"]
    good = next(a["code"] for a in p["approaches"][::-1] if a.get("code"))
    assert run_tests(good, p)["all_passed"]
    slow = run_tests("def range_sum(nums, queries):\n    while True: pass", p, timeout=2)
    assert not slow["all_passed"] and "Time limit" in slow["error"]


def test_compare_modes():
    assert compare([[1, 2], [3]], [[3], [2, 1]], "unordered_nested")
    assert compare([3, 1, 2], [1, 2, 3], "unordered")
    assert not compare([1, 2], [2, 1], "exact")
    assert compare(0.1 + 0.2, 0.3, "float")


def test_examples_and_param_names():
    assert param_names("def f(nums: list[int], k: int = 3) -> int:") == ["nums", "k"]
    assert param_names("def g(self, grid: dict[str, list[int]]):") == ["grid"]
    ex = examples_for(BY_ID["ARR-001"])
    assert ex and ex[0]["input"].startswith("nums = ")


# ---------------------------------------------------------- learning pages
EIGHTEEN = ["What is this approach", "Why was", "What type of problems", "How to identify", "clues",
            "Brute-force", "Optimized", "Alternative", "Comparison", "Time complexity", "Space complexity",
            "Python implementation", "dry run", "Edge cases", "Common mistakes", "NOT to use", "Interview tips",
            "Practice problems"]
FREEFORM = {"foundations", "complexity_analysis"}


@pytest.mark.parametrize("slug", sorted(SECTIONS))
def test_learning_page_format(slug):
    text = read_page(slug)
    assert text.startswith("# ") and "\n> " in text
    if SECTIONS[slug] in FREEFORM:
        assert len(split_sections(text)) >= 4
        return
    headings = [h for h, _ in split_sections(text) if h != "Overview"]
    assert len(headings) == 18, (slug, len(headings))
    for i, (heading, key) in enumerate(zip(headings, EIGHTEEN), start=1):
        assert heading.startswith(f"{i}.") and key.lower() in heading.lower(), (slug, heading)


@pytest.mark.parametrize("slug", sorted(SECTIONS))
def test_learning_page_practice_ids_exist(slug):
    refs = set(re.findall(r"\b[A-Z]{3}-\d{3}\b", read_page(slug)))
    assert refs <= set(BY_ID), refs - set(BY_ID)


def test_python_reference_covers_section_14():
    from learning_material.curriculum import PYTHON_REFERENCE
    text = PYTHON_REFERENCE.read_text(encoding="utf-8")
    for topic in ("Lists", "Strings", "Dictionaries", "Sets", "Tuples", "Stacks", "deque", "Counter",
                  "defaultdict", "heapq", "Sorting with key", "lambda", "enumerate", "zip", "Recursion",
                  "Generators", "built-ins"):
        assert f"## " in text and topic.lower() in text.lower(), topic
