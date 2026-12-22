"""Home dashboard (Section 12)."""
from __future__ import annotations

import pandas as pd
import streamlit as st

import config
from core import analytics, assessment, daily_scheduler, mistake_journal, progress_tracker, revision_engine
from dashboard import charts
from dashboard.common import goto


def render() -> None:
    st.title("DSA Mastery")
    st.caption("Understand → recognise → choose → implement → explain. 45 focused minutes a day.")

    if not assessment.initial_done():
        with st.container(border=True):
            st.markdown("#### 👋 Start here: a 10-minute diagnostic")
            st.markdown("It checks what you already know (22 questions + a self-rating per area) and sets your "
                        "starting phase and weak areas, so the daily plan doesn't waste your time on things you "
                        "already know.")
            c1, c2 = st.columns([1, 3])
            if c1.button("Take the diagnostic", type="primary"):
                goto("assessment")
            if not revision_engine.get(config.PRIOR_SOLVED_IDS[0]):
                c2.caption(f"You can also import the {len(config.PRIOR_SOLVED_IDS)} problems from your "
                           f"SolvedQuestions.md into the revision queue (Settings page).")

    s = analytics.summary()
    plan = daily_scheduler.get_or_create_plan()
    done = plan.get("done", {})

    # ---- today
    with st.container(border=True):
        c1, c2 = st.columns([3, 2])
        with c1:
            st.markdown(f"#### Today — Phase {plan['phase']}: {plan['phase_title']}")
            for block in config.DAILY_BLOCKS:
                tick = "✅" if done.get(block["key"]) else "⬜"
                detail = {
                    "recall": (f"revise {plan['recall']['revision']}" if plan["recall"].get("revision")
                               else "concept recall"),
                    "learn": plan["learn"]["title"],
                    "solve": ", ".join(plan["solve"]["problems"]) or "—",
                    "reflect": "3-line summary + mistakes",
                }[block["key"]]
                st.markdown(f"{tick} **{block['minutes']} min · {block['title']}** — {detail}")
            if st.button("Open today's session →", type="primary"):
                goto("daily")
        with c2:
            st.metric("Current streak", f"{s['streak']} day{'s' if s['streak'] != 1 else ''}",
                      help=f"Longest: {s['longest_streak']} · total study days: {s['total_days']}")
            st.metric("Revisions due", s["pending_revisions"], help=f"{s['upcoming_revisions']} more in the next 7 days")
            if s["pending_revisions"]:
                if st.button("Go to revision"):
                    goto("revision")
        for w in plan.get("warnings", []):
            st.warning(w)

    # ---- headline metrics
    m = st.columns(5)
    m[0].metric("Solved", f"{s['solved']} / {s['total_problems']}", help=f"{s['completion_pct']}% complete")
    m[1].metric("Solved independently", s["independent"], help="Problems whose best result is independent")
    m[2].metric("With hints", s["with_hints"])
    m[3].metric("Independent rate", f"{s['independent_rate']}%" if s["independent_rate"] is not None else "—",
                help="Share of all your attempts solved with no help")
    m[4].metric("Pattern recognition", f"{s['recognition_accuracy']}%" if s["recognition_accuracy"] is not None
                else "—", help="How often your pattern guess was right (half credit for the same family)")
    m = st.columns(5)
    m[0].metric("Attempted", s["attempted"])
    m[1].metric("Patterns completed", f"{s['patterns_completed']} / {s['patterns_total']}",
                help=f"A pattern is complete when ≥{analytics.PATTERN_COMPLETE_PCT}% of its problems are solved")
    m[2].metric("Revision success", f"{s['revision_success_rate']}%" if s["revision_success_rate"] is not None
                else "—", help="Reviews recalled and solved independently")
    m[3].metric("Mastered", s["mastered"], help="Passed the full 1-3-7-14-30 day ladder")
    m[4].metric("Study days", s["total_days"])

    left, right = st.columns(2)
    with left:
        st.markdown("##### Solved by difficulty")
        st.altair_chart(charts.stacked_difficulty(list(s["by_difficulty"].items())))
        st.markdown("##### Weakest patterns")
        weak = analytics.weakest_patterns(5)
        if weak:
            st.dataframe(pd.DataFrame(weak)[["pattern", "attempts", "independent_rate", "recognition",
                                             "open_mistakes", "strength"]],
                         hide_index=True, column_config={
                             "independent_rate": st.column_config.NumberColumn("independent %"),
                             "recognition": st.column_config.NumberColumn("recognition %"),
                             "strength": st.column_config.ProgressColumn("strength", min_value=0, max_value=100,
                                                                         format="%.0f")})
        else:
            st.caption("Not enough attempts yet. Weak patterns appear after a few attempts per pattern.")
    with right:
        st.markdown("##### Weekly performance")
        wk = pd.DataFrame(analytics.weekly_performance(8))
        if wk[["attempts", "revisions"]].to_numpy().sum():
            st.altair_chart(charts.grouped_lines(wk, "week:T", ["attempts", "independent", "revisions"],
                                                 x_title="week of", y_title="count",
                                                 names={"attempts": "Attempts", "independent": "Independent",
                                                        "revisions": "Revisions"}))
        else:
            st.caption("Your weekly chart fills in as you practise.")
        st.markdown("##### Frequent mistakes")
        freq = mistake_journal.frequent(5)
        if freq:
            st.dataframe(pd.DataFrame(freq), hide_index=True)
        else:
            st.caption("No open mistakes logged. Log them honestly — they steer your daily plan.")

    st.markdown("##### Upcoming revisions (7 days)")
    up = revision_engine.upcoming(days=7)
    if up:
        st.dataframe(pd.DataFrame(up)[["due_date", "problem_id", "title", "stage", "difficulty"]], hide_index=True)
    else:
        st.caption("Nothing scheduled in the next week.")

    st.markdown("##### Learning path")
    for prog in progress_tracker.all_phase_progress():
        ph = prog["phase"]
        mark = "✅" if prog["complete"] else ("▶" if ph["id"] == plan["phase"] else " ")
        st.progress(min(prog["overall_pct"] / 100, 1.0),
                    text=f"{mark} Phase {ph['id']}: {ph['title']} — {prog['overall_pct']:.0f}%")
