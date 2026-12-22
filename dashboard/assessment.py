"""Initial diagnostic and phase checkpoint quizzes."""
from __future__ import annotations

import pandas as pd
import streamlit as st

import config
from core import assessment, content


def render() -> None:
    st.title("Assessment")
    phase = st.session_state.get("quiz_phase")
    tab_names = ["🧭 Initial diagnostic", "🏁 Phase checkpoint", "🕘 History"]
    t1, t2, t3 = st.tabs(tab_names)
    with t1:
        _diagnostic()
    with t2:
        _checkpoint(phase)
    with t3:
        _history()


def _questions_form(questions: list[dict], form_key: str) -> dict | None:
    answers = {}
    for i, q in enumerate(questions, start=1):
        st.markdown(f"**{i}. {q['question']}**")
        answers[q["id"]] = st.radio(q["id"], list(range(len(q["options"]))), index=None,
                                    format_func=lambda j, q=q: q["options"][j], key=f"{form_key}_{q['id']}",
                                    label_visibility="collapsed")
    return answers


def _show_feedback(questions: list[dict], result: dict) -> None:
    by_id = {q["id"]: q for q in questions}
    for item in result["items"]:
        q = by_id[item["id"]]
        mark = "✅" if item["correct"] else "❌"
        chosen = q["options"][item["chosen"]] if item["chosen"] is not None else "no answer"
        with st.expander(f"{mark} {q['question']}"):
            st.markdown(f"Your answer: {chosen}  \nCorrect: **{q['options'][q['answer_idx']]}**")
            st.caption(q["explanation"])


def _diagnostic() -> None:
    if st.session_state.get("diag_result"):
        _diag_result()
        return
    if assessment.initial_done() and not st.session_state.get("retake_diag"):
        last = assessment.history("initial")[0]
        d = last["details"]
        st.success(f"Diagnostic taken on {last['taken_at'][:10]}: {last['score']}/{last['total']}. "
                   f"Recommended starting phase: **{d.get('start_phase')}**.")
        if d.get("weak_patterns"):
            st.markdown("Weak areas used by your daily plan: " + ", ".join(d["weak_patterns"]))
        if st.button("Retake the diagnostic"):
            st.session_state["retake_diag"] = True
            st.rerun()
        return

    st.markdown("Answer honestly — guessing hides the gaps the plan should fix. Choose *no answer* by leaving a "
                "question blank if you don't know.")
    questions = assessment.diagnostic_questions()
    with st.form("diag"):
        answers = _questions_form(questions, "diag")
        st.markdown("---\n**Self-rating per phase** (1 = never seen it … 5 = could teach it)")
        ratings = {}
        for ph in config.PHASES:
            ratings[ph["id"]] = st.select_slider(f"Phase {ph['id']}: {ph['title']}", options=[1, 2, 3, 4, 5],
                                                 value=3, format_func=lambda v: f"{v} · {assessment.SELF_RATING_LABELS[v]}",
                                                 key=f"rate_{ph['id']}")
        submitted = st.form_submit_button("Finish diagnostic", type="primary")
    if submitted:
        result = assessment.grade(questions, answers)
        rec = assessment.complete_initial(result, ratings)
        st.session_state.pop("retake_diag", None)
        st.session_state["diag_result"] = (result, rec, questions)
        st.rerun()


def _diag_result() -> None:
    result, rec, questions = st.session_state["diag_result"]
    st.success(f"Score {result['score']}/{result['total']} ({result['pct']}%). Start at **Phase "
               f"{rec['start_phase']}**. Earlier phases stay available for review.")
    df = pd.DataFrame([{"phase": p, "score %": v} for p, v in sorted(result["per_phase"].items())])
    st.dataframe(df, hide_index=True)
    if rec["weak_patterns"]:
        st.markdown("Weak areas the daily plan will emphasise: " + ", ".join(rec["weak_patterns"]))
    _show_feedback(questions, result)
    if st.button("Close results"):
        st.session_state.pop("diag_result", None)
        st.rerun()


def _checkpoint(preselect: int | None) -> None:
    phases = [p for p in config.PHASES if content.quiz_questions(p["id"])]
    ids = [p["id"] for p in phases]
    default = ids.index(preselect) if preselect in ids else 0
    pid = st.selectbox("Phase", ids, index=default,
                       format_func=lambda i: f"Phase {i}: {next(p['title'] for p in phases if p['id'] == i)}")
    questions = assessment.phase_questions(pid)
    st.caption(f"{len(questions)} questions · pass mark {assessment.PASS_PCT}% · counts toward phase completion.")
    with st.form(f"cp_{pid}"):
        answers = _questions_form(questions, f"cp{pid}")
        submitted = st.form_submit_button("Submit quiz", type="primary")
    if submitted:
        result = assessment.grade(questions, answers)
        assessment.save("phase", result, phase=pid)
        st.session_state[f"cp_result_{pid}"] = result
        st.session_state.pop("quiz_phase", None)
    result = st.session_state.get(f"cp_result_{pid}")
    if result:
        (st.success if result["pct"] >= assessment.PASS_PCT else st.warning)(
            f"{result['score']}/{result['total']} ({result['pct']}%) — "
            + ("passed." if result["pct"] >= assessment.PASS_PCT else "re-read the pages for the questions you "
                                                                       "missed and try again later."))
        _show_feedback(questions, result)


def _history() -> None:
    rows = assessment.history()
    if not rows:
        st.caption("No assessments yet.")
        return
    st.dataframe(pd.DataFrame([{"date": r["taken_at"][:16], "kind": r["kind"], "phase": r["phase"],
                                "score": f"{r['score']}/{r['total']}",
                                "pct": round(100 * r["score"] / r["total"], 1) if r["total"] else 0}
                               for r in rows]), hide_index=True)
