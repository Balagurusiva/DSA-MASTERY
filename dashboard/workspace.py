"""The problem-solving workspace shared by the Problem Bank and Daily Challenge.

Flow (Section 10): understand → plan (fields 1–7) → code (8) → analyse (9–12)
→ submit with an honest status and a pattern guess → THEN the approach
comparison is revealed. Hints and the solution appear only on explicit request
and are recorded.
"""
from __future__ import annotations

import streamlit as st

import config
from core import mistake_journal, progress_tracker
from core.code_runner import run_tests
from problems import hint_ladder
from dashboard.common import (PATTERN_CHOICES, render_review, render_statement, show_test_report, status_label,
                              timer)

THINK_FIELDS = ["understanding", "io", "constraints", "brute_force", "optimized", "why", "pseudocode"]
ANALYSE_FIELDS = ["time", "space", "edge_cases", "learned"]
LABELS = dict(progress_tracker.WORKFLOW_FIELDS)
PLACEHOLDERS = {
    "understanding": "In one or two sentences, what is really being asked?",
    "io": "What comes in, what exactly must be returned (value? indices? modified in place?)",
    "constraints": "n ≤ ? → which complexities are allowed? Any negatives, duplicates, sorted input?",
    "brute_force": "The simplest correct idea and its complexity.",
    "optimized": "What repeated work does the brute force do, and how do you avoid it?",
    "why": "Which clue in the statement points to this pattern?",
    "pseudocode": "Step by step, before writing Python.",
    "time": "e.g. O(n) — one pass, each element pushed/popped once",
    "space": "e.g. O(k) for the window counter",
    "edge_cases": "Empty input, single element, duplicates, negatives, all equal…",
    "learned": "One sentence you want to remember next time.",
}


def starter_code(problem: dict) -> str:
    sig = problem.get("signature", "")
    out = []
    if problem.get("arg_types") or problem.get("ret_type") or "ListNode" in sig or "TreeNode" in sig:
        out.append("# ListNode(val, next) and TreeNode(val, left, right) are predefined.")
    lines = sig.splitlines()
    for i, line in enumerate(lines):
        out.append(line)
        s = line.strip()
        if s.startswith("def ") and s.endswith(":"):
            indent = len(line) - len(line.lstrip()) + 4
            out.append(" " * indent + "pass")
            if line.startswith(" ") and i < len(lines) - 1:
                out.append("")
    return "\n".join(out).rstrip() + "\n"


def _reset(k: str) -> None:
    for key in [key for key in st.session_state if str(key).startswith(k)]:
        del st.session_state[key]


def _collect_workflow(k: str) -> dict:
    return {f: st.session_state.get(f"{k}_wf_{f}", "") for f in THINK_FIELDS + ANALYSE_FIELDS}


def _save(k: str, pid: str) -> None:
    progress_tracker.save_draft(pid, workflow=_collect_workflow(k), code=st.session_state.get(f"{k}_code", ""))


def render_workspace(problem: dict, key: str = "ws", mode: str = "practice") -> dict | None:
    """Render the full workspace. Returns the submission summary once submitted."""
    pid = problem["id"]
    k = f"{key}_{pid}"
    if st.session_state.get(f"{k}_submitted"):
        return _post_submit(problem, k)

    draft = progress_tracker.start_draft(pid)
    for f in THINK_FIELDS + ANALYSE_FIELDS:
        st.session_state.setdefault(f"{k}_wf_{f}", draft["workflow"].get(f, ""))
    st.session_state.setdefault(f"{k}_code", draft["code"] or starter_code(problem))

    render_statement(problem, show_pattern=False)
    timer(draft["started_at"], config.SOLVE_BLOCK_MINUTES,
          label=f"Solve timer ({config.SOLVE_BLOCK_MINUTES} min budget)")
    if draft["hints_used"] or draft["solution_viewed"]:
        st.caption(f"Help used so far: {draft['hints_used']} hint(s)"
                   + (" · solution viewed" if draft["solution_viewed"] else ""))

    t_think, t_code, t_analyse, t_help, t_submit = st.tabs(
        ["🧠 Think (1–7)", "💻 Code (8)", "📏 Analyse (9–12)", "💡 Hints / solution", "✅ Submit"])

    with t_think:
        st.caption("Write before you code. Interviewers grade this reasoning as much as the code.")
        for f in THINK_FIELDS:
            st.text_area(LABELS[f], key=f"{k}_wf_{f}", placeholder=PLACEHOLDERS[f],
                         height=120 if f == "pseudocode" else 68)
        if st.button("💾 Save draft", key=f"{k}_save1"):
            _save(k, pid)
            st.toast("Draft saved")

    with t_code:
        st.caption("Write your solution below (Python). Tip: the Tab key moves focus in the browser — use "
                   "spaces, or write in your editor and paste.")
        st.text_area("Python code", key=f"{k}_code", height=360, label_visibility="collapsed")
        c1, c2, _ = st.columns([1, 1, 3])
        if c1.button("▶ Run tests", key=f"{k}_run", type="primary", disabled=not problem.get("tests")):
            _save(k, pid)
            with st.spinner("Running your code…"):
                st.session_state[f"{k}_report"] = run_tests(st.session_state[f"{k}_code"], problem)
        if c2.button("↺ Reset to starter", key=f"{k}_reset_code"):
            st.session_state[f"{k}_code"] = starter_code(problem)
            st.rerun()
        if not problem.get("tests"):
            st.info("This problem has no automatic tests — check your solution by tracing the examples by hand.")
        if st.session_state.get(f"{k}_report"):
            show_test_report(st.session_state[f"{k}_report"])

    with t_analyse:
        for f in ANALYSE_FIELDS:
            st.text_area(LABELS[f], key=f"{k}_wf_{f}", placeholder=PLACEHOLDERS[f], height=68)
        if st.button("💾 Save draft", key=f"{k}_save2"):
            _save(k, pid)
            st.toast("Draft saved")

    with t_help:
        _help(problem, k, draft)

    with t_submit:
        return _submit_form(problem, k, draft, mode)


def _help(problem: dict, k: str, draft: dict) -> None:
    pid = problem["id"]
    hints = hint_ladder(problem)
    used = min(draft["hints_used"], len(hints))
    elapsed = progress_tracker.elapsed_minutes(draft["started_at"])
    st.markdown("**Hints** — progressive: each one gives away a little more. Using a hint is recorded "
                "honestly as *Solved with hints*.")
    for i in range(used):
        st.info(f"**Hint {i + 1}.** {hints[i]}")
    if used < len(hints):
        locked = elapsed < config.HINT_LOCK_MINUTES and not st.session_state.get(f"{k}_unlock")
        if elapsed < config.HINT_LOCK_MINUTES:
            st.caption(f"You've been on this problem for {elapsed:.0f} min. Struggling for "
                       f"{config.HINT_LOCK_MINUTES} minutes first builds the skill hints can't give you.")
            st.checkbox("I've genuinely tried and I'm stuck — allow hints now", key=f"{k}_unlock")
        if st.button(f"Reveal hint {used + 1} of {len(hints)}", key=f"{k}_hint", disabled=locked):
            _save(k, pid)
            progress_tracker.save_draft(pid, hints_used=used + 1)
            st.rerun()
    else:
        st.caption("All hints revealed.")

    st.divider()
    st.markdown("**Full solution**")
    if draft["solution_viewed"]:
        render_review(problem, key=f"{k}_sol")
    else:
        st.caption("Viewing the solution marks this attempt as *Solved after viewing solution*. "
                   "It goes into your revision queue for tomorrow either way.")
        ok = st.checkbox("I understand — show me the solution", key=f"{k}_solconfirm")
        if st.button("Show solution", key=f"{k}_showsol", disabled=not ok):
            _save(k, pid)
            progress_tracker.save_draft(pid, solution_viewed=True)
            st.rerun()


def _submit_form(problem: dict, k: str, draft: dict, mode: str) -> dict | None:
    pid = problem["id"]
    if draft["solution_viewed"]:
        options = ["solution", "unable", "needs_revision"]
    elif draft["hints_used"]:
        options = ["hints", "needs_revision", "unable"]
    else:
        options = ["independent", "needs_revision", "unable"]
    report = st.session_state.get(f"{k}_report") or {}
    elapsed = progress_tracker.elapsed_minutes(draft["started_at"])

    with st.form(f"{k}_form"):
        st.markdown("**Before you see anything: which pattern did you use?** This trains recognition — "
                    "the skill interviews actually test.")
        guess = st.selectbox("Pattern", PATTERN_CHOICES, index=None, placeholder="Choose the pattern…",
                             key=f"{k}_guess")
        status = st.radio("How did it go?", options, format_func=lambda s: status_label(s), key=f"{k}_status",
                          help="'Needs revision' = you solved it but feel shaky. 'Unable' = you couldn't finish.")
        c1, c2 = st.columns(2)
        confidence = c1.slider("Confidence (1 = lucky guess, 5 = could explain it to anyone)", 1, 5, 3,
                               key=f"{k}_conf")
        duration = c2.number_input("Minutes spent", min_value=1, max_value=240,
                                   value=int(max(1, min(round(elapsed), 120))), key=f"{k}_dur")
        notes = st.text_input("Notes (optional)", key=f"{k}_notes")
        with st.expander("📓 Log a mistake from this attempt (recommended if anything went wrong)"):
            log = st.checkbox("Add to mistake journal", key=f"{k}_logm")
            cats = config.MISTAKE_CATEGORIES
            m_cat = st.selectbox("Category", cats, key=f"{k}_mcat")
            m_what = st.text_area("What went wrong?", key=f"{k}_mwhat", height=60)
            m_why = st.text_area("Why did it happen?", key=f"{k}_mwhy", height=60)
            m_should = st.text_area("What should have been done?", key=f"{k}_mshould", height=60)
            m_avoid = st.text_area("How to avoid it next time?", key=f"{k}_mavoid", height=60)
        submitted = st.form_submit_button("Submit attempt", type="primary")

    if report and status == "independent" and not report.get("all_passed"):
        st.caption("Your last test run didn't pass every test — be honest about the status.")
    if not submitted:
        return None
    if status is None:
        st.error("Choose how it went.")
        return None
    code = st.session_state.get(f"{k}_code", "")
    workflow = _collect_workflow(k)
    progress_tracker.record_attempt(
        pid, status, mode=mode, workflow=workflow, code=code if code.strip() != starter_code(problem).strip() else "",
        hints_used=draft["hints_used"], solution_viewed=bool(draft["solution_viewed"]), pattern_guess=guess,
        tests_passed=report.get("passed"), tests_total=report.get("total"), confidence=confidence, notes=notes,
        duration_min=float(duration), started_at=draft["started_at"],
    )
    if log and m_what.strip():
        mistake_journal.add(m_cat, m_what, problem_id=pid, why=m_why, should_have=m_should, avoid_next=m_avoid)
    score = progress_tracker.pattern_score(guess, problem)
    final_status = progress_tracker.normalize_status(status, draft["hints_used"], bool(draft["solution_viewed"]))
    summary = {"status": final_status, "guess": guess, "score": score}
    _reset(k)
    st.session_state[f"{k}_submitted"] = summary
    st.rerun()
    return summary


def _post_submit(problem: dict, k: str) -> dict:
    s = st.session_state[f"{k}_submitted"]
    st.markdown(f"### {problem['id']} · {problem['title']} — submitted")
    st.markdown(f"Recorded as **{status_label(s['status'])}**. It's in your revision queue.")
    if s["score"] is None:
        st.markdown(f"You didn't name a pattern. The pattern is **{problem['pattern']}**.")
    elif s["score"] == 1:
        st.success(f"Pattern recognised: **{problem['pattern']}** ✔")
    elif s["score"] == 0.5:
        st.warning(f"Close: you said *{s['guess']}*, the pattern is **{problem['pattern']}** (same family).")
    else:
        st.error(f"You said *{s['guess']}*; the pattern is **{problem['pattern']}**. Re-read the clue section "
                 f"of that pattern's page — what in the statement should have pointed there?")
    render_review(problem, key=f"{k}_post")
    if st.button("Done — close this problem", key=f"{k}_close"):
        del st.session_state[f"{k}_submitted"]
        st.session_state.pop("bank_selected", None)
        st.rerun()
    return s
