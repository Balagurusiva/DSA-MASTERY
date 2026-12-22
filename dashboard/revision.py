"""Spaced-repetition revision (Section 9) — problem-only mode."""
from __future__ import annotations

import pandas as pd
import streamlit as st

import config
from core import clock, content, progress_tracker, revision_engine
from core.code_runner import run_tests
from dashboard.common import countdown_from_now, render_review, render_statement, show_test_report, status_label
from dashboard.workspace import starter_code
from database import database as db


def render() -> None:
    st.title("Revision")
    st.caption("Day 1 → 3 → 7 → 14 → 30, then a 90-day check. Solve from memory: no pattern, no hints. "
               "Failures come back tomorrow; successes move up the ladder.")
    stats = revision_engine.stats()
    due = revision_engine.due()
    m = st.columns(5)
    m[0].metric("Due now", len(due))
    m[1].metric("Next 7 days", len(revision_engine.upcoming(days=7)))
    m[2].metric("In queue", stats["in_queue"])
    m[3].metric("Mastered", stats["mastered"])
    m[4].metric("Success rate", f"{stats['success_rate']}%" if stats["success_rate"] is not None else "—")

    tab_due, tab_queue, tab_hist = st.tabs(["🔁 Due now", "📅 Schedule", "🕘 History"])
    with tab_due:
        _due(due)
    with tab_queue:
        _queue()
    with tab_hist:
        hist = revision_engine.history(limit=300)
        if hist:
            df = pd.DataFrame(hist)
            df["outcome"] = df["outcome"].map(lambda s: config.STATUSES.get(s, s))
            st.dataframe(df[["reviewed_on", "problem_id", "title", "outcome", "confidence", "prev_stage",
                             "new_stage", "next_due", "was_overdue_days"]], hide_index=True)
        else:
            st.caption("No reviews yet.")


def _due(due: list[dict]) -> None:
    if not due:
        st.success("Nothing due. Come back tomorrow — or solve something new.")
        return
    if len(due) > 6:
        st.info(f"{len(due)} reviews are due. Do the most overdue 2–3 today; the rest wait without penalty "
                f"beyond being scheduled again sooner if you've forgotten them.")
    labels = {r["problem_id"]: f"{r['problem_id']} · {r['title']} · {r['difficulty']} · stage {r['stage']}"
                               + (f" · {r['overdue_days']}d overdue" if r["overdue_days"] else "")
              for r in due}
    pid = st.selectbox("Choose a problem to revise", list(labels), format_func=labels.get, key="rev_pick")
    p = content.problem(pid)
    k = f"rev_{pid}"
    st.divider()
    render_statement(p, show_pattern=False, show_meta=False)
    countdown_from_now(k, 15, "Revision timer (15 min)")
    st.text_area("1 · Approach from memory (pattern, data structure, key idea, complexity)", key=f"{k}_appr",
                 height=100)
    st.session_state.setdefault(f"{k}_code", starter_code(p))
    with st.expander("2 · Code it (recommended for Medium/Hard or if you failed it last time)"):
        st.text_area("Code", key=f"{k}_code", height=280, label_visibility="collapsed")
        if st.button("▶ Run tests", key=f"{k}_run", disabled=not p.get("tests")):
            st.session_state[f"{k}_report"] = run_tests(st.session_state[f"{k}_code"], p)
        if st.session_state.get(f"{k}_report"):
            show_test_report(st.session_state[f"{k}_report"])

    if st.toggle("3 · Done — compare with the reference", key=f"{k}_reveal"):
        render_review(p, key=k)
        st.markdown("**4 · Record the outcome honestly**")
        with st.form(f"{k}_form"):
            outcome = st.radio("Result", list(config.STATUSES), format_func=status_label, key=f"{k}_out",
                               help="Independent = recalled and solved without the reference.")
            conf = st.slider("Confidence", 1, 5, 3, key=f"{k}_conf")
            if st.form_submit_button("Record review", type="primary"):
                report = st.session_state.get(f"{k}_report") or {}
                code = st.session_state.get(f"{k}_code", "")
                progress_tracker.record_attempt(
                    pid, outcome, mode="revision", workflow={"optimized": st.session_state.get(f"{k}_appr", "")},
                    code=code if code.strip() != starter_code(p).strip() else "", confidence=conf,
                    tests_passed=report.get("passed"), tests_total=report.get("total"), duration_min=None)
                row = revision_engine.get(pid)
                for key in [x for x in st.session_state if str(x).startswith(k)]:
                    del st.session_state[key]
                st.session_state.pop("rev_pick", None)
                st.session_state.pop(f"_timer_{k}", None)
                st.toast(f"Recorded. Next review of {pid}: {row['due_date']}")
                st.rerun()


def _queue() -> None:
    rows = db.query("SELECT r.*, p.title, p.difficulty FROM revisions r JOIN problems p ON p.id=r.problem_id "
                    "ORDER BY r.due_date")
    if not rows:
        st.caption("Your queue is empty. Problems enter it the first time you finish them.")
        return
    today = clock.today()
    df = pd.DataFrame(rows)
    df["in_days"] = df["due_date"].map(lambda d: (clock.to_date(d) - today).days)
    df["ladder"] = df.apply(lambda r: "mastered (90-day check)" if r["status"] == "mastered"
                            else f"day {config.REVISION_INTERVALS[r['stage']]} rung", axis=1)
    st.dataframe(df[["due_date", "in_days", "problem_id", "title", "difficulty", "ladder", "total_reviews",
                     "successes", "lapses"]], hide_index=True)
    if st.button("Export schedule to revision/revision_schedule.md"):
        st.success(f"Exported to {revision_engine.export_markdown()}")
    up = revision_engine.upcoming(days=14)
    if up:
        counts = pd.DataFrame(up).groupby("due_date").size().reset_index(name="reviews")
        st.markdown("**Reviews per day (next 14 days)**")
        from dashboard import charts
        st.altair_chart(charts.bar(counts, "due_date:N", "reviews:Q", horizontal=False, sort=None,
                                   value_title="reviews", height=200))
