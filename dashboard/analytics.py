"""Analytics page (Section 12)."""
from __future__ import annotations

import pandas as pd
import streamlit as st

from core import analytics, revision_engine
from dashboard import charts


def render() -> None:
    st.title("Analytics")
    s = analytics.summary()
    m = st.columns(6)
    m[0].metric("Completion", f"{s['completion_pct']}%")
    m[1].metric("Independent rate", f"{s['independent_rate']}%" if s["independent_rate"] is not None else "—")
    m[2].metric("Recognition", f"{s['recognition_accuracy']}%" if s["recognition_accuracy"] is not None else "—")
    m[3].metric("Revision success", f"{s['revision_success_rate']}%" if s["revision_success_rate"] is not None
                else "—")
    m[4].metric("Streak / longest", f"{s['streak']} / {s['longest_streak']}")
    m[5].metric("Study days", s["total_days"])

    t1, t2, t3, t4 = st.tabs(["📅 Activity", "🧩 Patterns", "🔁 Revision", "📈 Recognition"])
    with t1:
        act = pd.DataFrame(analytics.daily_activity(91))
        st.markdown("**Daily activity — last 13 weeks** (minutes studied)")
        st.altair_chart(charts.activity_heatmap(act, "minutes"))
        wk = pd.DataFrame(analytics.weekly_performance(12))
        st.markdown("**Weekly performance**")
        st.altair_chart(charts.grouped_lines(wk, "week:T", ["attempts", "independent", "revisions"],
                                             x_title="week of", y_title="count",
                                             names={"attempts": "Attempts", "independent": "Independent",
                                                    "revisions": "Revisions"}))
        st.markdown("**Minutes per week**")
        st.altair_chart(charts.bar(wk, "week:T", "minutes:Q", horizontal=False, sort=None, value_title="minutes",
                                   height=200))
        with st.expander("Table view"):
            st.dataframe(wk, hide_index=True)
        st.markdown("**Attempt outcomes**")
        sb = pd.DataFrame(analytics.status_breakdown())
        st.altair_chart(charts.bar(sb, "status:N", "n:Q", value_title="attempts", sort=None, height=180))
    with t2:
        ps = pd.DataFrame(analytics.pattern_stats())
        st.markdown("**Per-pattern performance.** Strength = 60% independent rate + 20% recognition + "
                    "20% (fewer open mistakes).")
        st.dataframe(ps[["pattern", "problems", "solved", "independent_problems", "attempts", "independent_rate",
                         "recognition", "open_mistakes", "strength", "completed"]], hide_index=True,
                     column_config={"strength": st.column_config.ProgressColumn(
                         "strength", min_value=0, max_value=100, format="%.0f")}, height=520)
        tried = ps[ps["attempts"] > 0]
        if not tried.empty:
            st.markdown("**Solved problems per pattern**")
            st.altair_chart(charts.bar(tried, "pattern:N", "solved:Q", value_title="solved",
                                       height=max(160, 22 * len(tried))))
    with t3:
        r = revision_engine.stats()
        st.markdown(f"Reviews done: **{r['reviews_done']}** · success rate: "
                    f"**{r['success_rate'] if r['success_rate'] is not None else '—'}%** · mastered: "
                    f"**{r['mastered']}**")
        if r["outcomes"]:
            df = pd.DataFrame([{"outcome": k, "n": v} for k, v in r["outcomes"].items()])
            st.altair_chart(charts.bar(df, "outcome:N", "n:Q", value_title="reviews", height=180))
        if r["by_stage"]:
            st.markdown("**Queue by ladder rung** (stage 0 = 1 day … stage 4 = 30 days)")
            st.dataframe(pd.DataFrame(r["by_stage"]), hide_index=True)
    with t4:
        tr = pd.DataFrame(analytics.recognition_trend(10))
        if tr.empty:
            st.caption("Name the pattern when you submit attempts to see your recognition trend.")
        else:
            st.markdown("**Pattern-recognition accuracy (rolling, last 10 guesses)**")
            st.altair_chart(charts.line(tr, "attempt:Q", "rolling_accuracy:Q", x_title="attempt #",
                                        y_title="accuracy %", y_domain=(0, 100)))
