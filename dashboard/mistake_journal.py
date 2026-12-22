"""Mistake journal page (Section 11)."""
from __future__ import annotations

import pandas as pd
import streamlit as st

import config
from core import content, mistake_journal
from dashboard import charts


def render() -> None:
    st.title("Mistake Journal")
    st.caption("Every mistake you log steers your daily plan: patterns with repeated mistakes get re-studied and "
               "practised. Mark an entry resolved once you've solved a similar problem cleanly.")
    add, browse, stats = st.tabs(["➕ Log a mistake", "📓 Journal", "📊 Patterns in my mistakes"])
    with add:
        _form()
    with browse:
        _browse()
    with stats:
        _stats()


def _form() -> None:
    probs = content.problems()
    labels = {p["id"]: f"{p['id']} · {p['title']}" for p in probs}
    with st.form("mistake_form", clear_on_submit=True):
        pid = st.selectbox("Problem (optional)", list(labels), index=None, format_func=labels.get,
                           placeholder="General mistake / not tied to a problem")
        pattern = st.selectbox("Pattern (filled from the problem if left empty)", config.PATTERNS, index=None)
        category = st.selectbox("Category", config.MISTAKE_CATEGORIES)
        what = st.text_area("What went wrong?", height=70)
        why = st.text_area("Why did it happen?", height=70)
        should = st.text_area("What should have been done?", height=70)
        avoid = st.text_area("How to avoid it next time?", height=70)
        if st.form_submit_button("Save", type="primary"):
            if not what.strip():
                st.error("Describe what went wrong.")
            else:
                mistake_journal.add(category, what, problem_id=pid, pattern=pattern, why=why, should_have=should,
                                    avoid_next=avoid)
                st.success("Logged.")


def _browse() -> None:
    c = st.columns(3)
    cat = c[0].selectbox("Category", ["All"] + config.MISTAKE_CATEGORIES, key="mj_cat")
    pat = c[1].selectbox("Pattern", ["All"] + config.PATTERNS, key="mj_pat")
    show_resolved = c[2].toggle("Show resolved", value=False, key="mj_res")
    rows = mistake_journal.list_all(include_resolved=show_resolved, category=None if cat == "All" else cat,
                                    pattern=None if pat == "All" else pat)
    if st.button("Export journal to notes/mistakes/mistake_journal.md"):
        st.success(f"Exported to {mistake_journal.export_markdown()}")
    if not rows:
        st.caption("No entries match.")
        return
    for r in rows:
        title = f"{r['problem_id']} · {r['title']}" if r["problem_id"] else "General"
        with st.expander(f"{'✅ ' if r['resolved'] else ''}{r['category']} — {title} ({r['created_at'][:10]})"):
            st.markdown(f"**Pattern:** {r['pattern'] or '—'}  \n**What went wrong:** {r['what_wrong']}  \n"
                        f"**Why:** {r['why'] or '—'}  \n**Correct approach:** {r['should_have'] or '—'}  \n"
                        f"**Avoid next time:** {r['avoid_next'] or '—'}")
            c1, c2 = st.columns([1, 1])
            if c1.button("Mark unresolved" if r["resolved"] else "Mark resolved", key=f"mj_r_{r['id']}"):
                mistake_journal.set_resolved(r["id"], not r["resolved"])
                st.rerun()
            if c2.button("Delete", key=f"mj_d_{r['id']}"):
                mistake_journal.delete(r["id"])
                st.rerun()


def _stats() -> None:
    by_cat = mistake_journal.counts_by_category()
    if not by_cat:
        st.caption("Charts appear once you've logged mistakes.")
        return
    left, right = st.columns(2)
    with left:
        st.markdown("**By category (all time)**")
        st.altair_chart(charts.bar(pd.DataFrame(by_cat), "category:N", "n:Q", value_title="mistakes"))
    with right:
        st.markdown("**By pattern (unresolved)**")
        by_pat = mistake_journal.counts_by_pattern(True)
        if by_pat:
            st.altair_chart(charts.bar(pd.DataFrame(by_pat), "pattern:N", "n:Q", value_title="open mistakes"))
        else:
            st.caption("No unresolved mistakes tied to a pattern.")
    st.markdown("**Most frequent open mistakes**")
    st.dataframe(pd.DataFrame(mistake_journal.frequent(10)), hide_index=True)
