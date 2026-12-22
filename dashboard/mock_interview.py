"""Mock interview mode (Section 15): random problems, timer, no hints, hidden pattern."""
from __future__ import annotations

import pandas as pd
import streamlit as st

from core import content, mock_interview
from core.code_runner import run_tests
from dashboard.common import PATTERN_CHOICES, render_review, render_statement, show_test_report, timer
from dashboard.workspace import starter_code


def render() -> None:
    st.title("Mock Interview")
    st.caption("Random problems, a running clock, no hints and no pattern tags. Name the pattern, explain the "
               "approach, then code it. Answers are saved once per problem and count as attempts.")
    session = mock_interview.active_session()
    if session:
        _run(session)
    elif st.session_state.get("mock_finished"):
        _results(mock_interview.get_session(st.session_state["mock_finished"]))
    else:
        _start()
    _history()


def _start() -> None:
    cols = st.columns(2)
    for i, (key, spec) in enumerate(mock_interview.SETS.items()):
        with cols[i % 2].container(border=True):
            st.markdown(f"#### {spec['title']}")
            st.markdown(spec["description"])
            st.caption(f"{spec['count']} problems · {spec['minutes']} minutes")
            if st.button("Start", key=f"mock_start_{key}", type="primary"):
                mock_interview.create_session(key)
                st.rerun()


def _run(session: dict) -> None:
    spec = mock_interview.SETS[session["set_type"]]
    st.subheader(f"{spec['title']} — in progress")
    timer(session["started_at"], session["time_limit_min"], label=f"Interview clock ({session['time_limit_min']} min)")
    saved = {i["problem_id"] for i in session["items"]}
    pids = session["problem_ids"]
    tabs = st.tabs([f"{'✅ ' if pid in saved else ''}Problem {n}" for n, pid in enumerate(pids, start=1)])
    code_mode = session["set_type"] != "pattern_mix"
    for tab, pid in zip(tabs, pids):
        with tab:
            p = content.problem(pid)
            k = f"mock{session['id']}_{pid}"
            render_statement(p, show_pattern=False, show_meta=False)
            st.caption(f"Difficulty: {p['difficulty']}")
            guess = st.selectbox("Pattern", PATTERN_CHOICES, index=None, key=f"{k}_g", placeholder="Name the pattern…")
            approach = st.text_area("Approach — explain it as you would to the interviewer (idea, data structure, "
                                    "complexity)", key=f"{k}_a", height=110)
            code, report = "", {}
            if code_mode:
                st.session_state.setdefault(f"{k}_c", starter_code(p))
                st.text_area("Code", key=f"{k}_c", height=280)
                if st.button("▶ Run tests", key=f"{k}_run", disabled=not p.get("tests")):
                    st.session_state[f"{k}_r"] = run_tests(st.session_state[f"{k}_c"], p)
                report = st.session_state.get(f"{k}_r") or {}
                if report:
                    show_test_report(report)
                code = st.session_state.get(f"{k}_c", "")
            assess = st.text_input("Self-assessment (what went well / what you'd improve)", key=f"{k}_s")
            solved_default = bool(report.get("all_passed")) if code_mode else False
            solved = st.checkbox("I solved it" if code_mode else "I'm confident in the approach",
                                 value=solved_default, key=f"{k}_ok")
            if st.button("Update answer" if pid in saved else "Save answer", key=f"{k}_save"):
                mock_interview.save_item(session["id"], pid, guess, approach,
                                         code if code.strip() != starter_code(p).strip() else "",
                                         report.get("passed"), report.get("total"), assess, solved)
                st.toast("Saved")
                st.rerun()
    st.divider()
    with st.form("mock_finish"):
        rating = st.slider("Overall, how did the interview go? (1–5)", 1, 5, 3)
        notes = st.text_area("Notes for next time", height=80)
        c1, c2 = st.columns(2)
        finish = c1.form_submit_button("Finish interview & see results", type="primary")
        abandon = c2.form_submit_button("Abandon (delete this session)")
    if finish:
        mock_interview.finish_session(session["id"], rating, notes)
        st.session_state["mock_finished"] = session["id"]
        st.rerun()
    if abandon:
        mock_interview.abandon(session["id"])
        st.rerun()


def _results(session: dict) -> None:
    st.subheader("Results")
    items = {i["problem_id"]: i for i in session["items"]}
    score = session["pattern_score"]
    st.markdown(f"Solved **{session['solved_count'] or 0} / {len(session['problem_ids'])}** · pattern recognition "
                f"**{round(100 * score) if score is not None else '—'}%** · self-rating {session['self_rating']}")
    for pid in session["problem_ids"]:
        p = content.problem(pid)
        it = items.get(pid)
        if it is None:
            head = "⏭️ not answered"
        else:
            s = it["pattern_score"]
            head = {1.0: "✅", 0.5: "🟡"}.get(s, "❌") + f" your pattern: {it['pattern_guess'] or '—'}"
        with st.expander(f"{pid} · {p['title']} — {head}"):
            if it and it["approach"]:
                st.markdown(f"**Your approach:** {it['approach']}")
            render_review(p, key=f"mockres_{pid}")
    if st.button("Back to mock interviews"):
        st.session_state.pop("mock_finished", None)
        st.rerun()


def _history() -> None:
    hist = mock_interview.history()
    if not hist:
        return
    st.markdown("#### History")
    st.dataframe(pd.DataFrame([{
        "date": h["started_at"][:16], "set": h["set_title"], "problems": len(h["problem_ids"]),
        "solved": h["solved_count"], "recognition %": round(100 * h["pattern_score"]) if h["pattern_score"] is not None
        else None, "self-rating": h["self_rating"], "notes": h["notes"]} for h in hist]), hide_index=True)
