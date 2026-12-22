"""Run a Python solution against a problem's test cases.

`run_tests` executes your code in a separate Python process with a timeout,
so an infinite loop cannot freeze the app. `run_tests_inprocess` does the same
work in the current process (used by the test-suite and inside the child).

Problem test specification (see README "Adding problems"):
    function   : function name, or class name when kind == "design"
    tests      : [[args_list, expected], ...]
                 design: [[ops_list, args_list, expected_list], ...]
    arg_types  : optional per-argument builders: linked_list | linked_lists |
                 cycle_list | tree | None
    ret_type   : optional converter for the return value: linked_list | tree
    inplace    : True -> compare the (mutated) first argument instead of the return
    compare    : exact (default) | unordered | unordered_nested | float
    check      : optional source defining check(args, result, expected) -> bool
"""
from __future__ import annotations

import contextlib
import copy
import io
import json
import math
import subprocess
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.dsa_helpers import ARG_BUILDERS, PRELUDE, RETURN_CONVERTERS  # noqa: E402

MARKER = "@@DSA_RESULT@@"
MAX_OUTPUT_CHARS = 2000


# ------------------------------------------------------------------ compare
def normalize(value):
    if isinstance(value, (list, tuple)):
        return [normalize(v) for v in value]
    if isinstance(value, (set, frozenset)):
        return sorted((normalize(v) for v in value), key=_sort_key)
    if isinstance(value, dict):
        return {k: normalize(v) for k, v in value.items()}
    return value


def _sort_key(v):
    return json.dumps(v, sort_keys=True, default=str)


def _float_equal(a, b, tol=1e-5) -> bool:
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_float_equal(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return math.isclose(a, b, rel_tol=tol, abs_tol=tol)
    return a == b


def compare(result, expected, mode: str = "exact") -> bool:
    result, expected = normalize(result), normalize(expected)
    if mode == "float":
        return _float_equal(result, expected)
    if mode == "unordered":
        if not isinstance(result, list) or not isinstance(expected, list):
            return result == expected
        return sorted(result, key=_sort_key) == sorted(expected, key=_sort_key)
    if mode == "unordered_nested":
        if not isinstance(result, list) or not isinstance(expected, list):
            return result == expected

        def canon(outer):
            inner = [sorted(x, key=_sort_key) if isinstance(x, list) else x for x in outer]
            return sorted(inner, key=_sort_key)

        return canon(result) == canon(expected)
    return result == expected


def _short(value, limit: int = 300) -> str:
    text = repr(value)
    return text if len(text) <= limit else text[:limit] + " ..."


# ---------------------------------------------------------------- execution
def _load_namespace(code: str) -> dict:
    ns: dict = {"__name__": "__solution__"}
    exec(PRELUDE, ns)
    exec(compile(code, "<your_solution>", "exec"), ns)
    return ns


def _run_function_tests(ns: dict, problem: dict, check_fn) -> list[dict]:
    fname = problem["function"]
    fn = ns.get(fname)
    if fn is None:
        raise NameError(f"Function '{fname}' was not defined. Keep the given signature.")
    arg_types = problem.get("arg_types") or []
    ret_type = problem.get("ret_type")
    mode = problem.get("compare", "exact")
    results = []
    for idx, (args, expected) in enumerate(problem.get("tests", []), start=1):
        original = copy.deepcopy(args)
        call_args = copy.deepcopy(args)
        built = []
        for i, a in enumerate(call_args):
            t = arg_types[i] if i < len(arg_types) else None
            built.append(ARG_BUILDERS[t](a) if t else a)
        entry = {"case": idx, "input": _short(original), "expected": _short(expected)}
        start = time.perf_counter()
        try:
            out = fn(*built)
            if problem.get("inplace"):
                out = built[0]
            if ret_type:
                out = RETURN_CONVERTERS[ret_type](out)
            ok = check_fn(original, out, expected) if check_fn else compare(out, expected, mode)
            entry.update(passed=bool(ok), output=_short(out))
        except Exception:  # noqa: BLE001 - we report any user error
            entry.update(passed=False, output=None, error=_trim_tb(traceback.format_exc()))
        entry["ms"] = round((time.perf_counter() - start) * 1000, 2)
        results.append(entry)
    return results


def _run_design_tests(ns: dict, problem: dict) -> list[dict]:
    cls_name = problem["function"]
    cls = ns.get(cls_name)
    if cls is None:
        raise NameError(f"Class '{cls_name}' was not defined. Keep the given class name.")
    mode = problem.get("compare", "exact")
    results = []
    for idx, (ops, args, expected) in enumerate(problem.get("tests", []), start=1):
        entry = {"case": idx, "input": _short(list(zip(ops, args))), "expected": _short(expected)}
        start = time.perf_counter()
        outputs = []
        try:
            obj = cls(*copy.deepcopy(args[0]))
            outputs.append(None)
            for op, a in zip(ops[1:], args[1:]):
                outputs.append(getattr(obj, op)(*copy.deepcopy(a)))
            ok = len(outputs) == len(expected) and all(
                compare(o, e, mode) for o, e in zip(outputs, expected)
            )
            entry.update(passed=ok, output=_short(outputs))
        except Exception:  # noqa: BLE001
            entry.update(passed=False, output=_short(outputs), error=_trim_tb(traceback.format_exc()))
        entry["ms"] = round((time.perf_counter() - start) * 1000, 2)
        results.append(entry)
    return results


def _trim_tb(tb: str) -> str:
    lines = [ln for ln in tb.strip().splitlines() if "code_runner.py" not in ln]
    return "\n".join(lines[-6:])


def run_tests_inprocess(code: str, problem: dict) -> dict:
    """Execute code and run all tests. Never raises; errors go in the report."""
    buf = io.StringIO()
    report = {"passed": 0, "total": len(problem.get("tests", [])), "results": [], "error": None, "stdout": ""}
    try:
        with contextlib.redirect_stdout(buf):
            ns = _load_namespace(code)
            check_fn = None
            if problem.get("check"):
                check_ns: dict = {}
                exec(PRELUDE, check_ns)
                exec(problem["check"], check_ns)
                check_fn = check_ns["check"]
            if problem.get("kind") == "design":
                results = _run_design_tests(ns, problem)
            else:
                results = _run_function_tests(ns, problem, check_fn)
        report["results"] = results
        report["passed"] = sum(1 for r in results if r["passed"])
    except SyntaxError as exc:
        report["error"] = f"SyntaxError on line {exc.lineno}: {exc.msg}"
    except Exception:  # noqa: BLE001
        report["error"] = _trim_tb(traceback.format_exc())
    report["stdout"] = buf.getvalue()[:MAX_OUTPUT_CHARS]
    report["all_passed"] = report["error"] is None and report["total"] > 0 and report["passed"] == report["total"]
    return report


def run_tests(code: str, problem: dict, timeout: float = 8.0) -> dict:
    """Run in a child process so infinite loops / crashes cannot hurt the app."""
    spec_keys = ("function", "tests", "arg_types", "ret_type", "inplace", "compare", "check", "kind")
    payload = json.dumps({"code": code, "problem": {k: problem.get(k) for k in spec_keys if k in problem}})
    try:
        proc = subprocess.run(
            [sys.executable, "-m", "core.code_runner"],
            input=payload, capture_output=True, text=True, timeout=timeout, cwd=str(ROOT),
        )
    except subprocess.TimeoutExpired:
        return {"passed": 0, "total": len(problem.get("tests", [])), "results": [], "stdout": "",
                "all_passed": False,
                "error": f"Time limit exceeded ({timeout:.0f}s). Check for an infinite loop or an algorithm "
                         f"that is far too slow."}
    for line in proc.stdout.splitlines():
        if line.startswith(MARKER):
            return json.loads(line[len(MARKER):])
    return {"passed": 0, "total": len(problem.get("tests", [])), "results": [], "stdout": proc.stdout[-1000:],
            "all_passed": False, "error": "Runner crashed:\n" + proc.stderr[-1500:]}


def _child_main() -> None:
    data = json.loads(sys.stdin.read())
    sys.setrecursionlimit(20000)
    report = run_tests_inprocess(data["code"], data["problem"])
    sys.stdout.write("\n" + MARKER + json.dumps(report, default=str) + "\n")


if __name__ == "__main__":
    _child_main()
