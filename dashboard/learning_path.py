"""Learning path (Section 13) and topic reader."""
from __future__ import annotations

import pandas as pd
import streamlit as st

import config
from core import content, progress_tracker
from dashboard.common import goto, status_label
from learning_material.curriculum import read_page, split_sections

TOPIC_STATUS = {"not_started": "⚪ Not started", "reading": "📖 Reading", "understood": "✅ Understood"}


def render() -> None:
    st.title("Learning Path")
    st.caption("Phases follow dependencies, not dates. A phase is complete when you understand its topics, have "
               "attempted half its problems, solve ≥60% independently and pass its checkpoint quiz (≥70%).")
    roadmap, reader = st.tabs(["🗺️ Roadmap", "📖 Study a topic"])
    with roadmap:
        _roadmap()
    with reader:
        _reader()


def _roadmap() -> None:
    current = progress_tracker.current_phase()
    tmap = progress_tracker.topic_status_map()
    for prog in progress_tracker.all_phase_progress():
        ph = prog["phase"]
        icon = "✅" if prog["complete"] else ("▶️" if ph["id"] == current else "▫️")
        with st.expander(f"{icon} Phase {ph['id']}: {ph['title']} — {prog['overall_pct']:.0f}%",
                         expanded=ph["id"] == current):
            st.markdown(f"*Why this phase:* {ph['why']}")
            c = prog["checks"]
            quiz = f"{prog['quiz_pct']:.0f}%" if prog["quiz_pct"] is not None else "not taken"
            st.markdown(
                f"{'✅' if c['topics'] else '⬜'} Topics understood: {prog['topics_understood']}/{prog['topics_total']}  \n"
                f"{'✅' if c['attempted'] else '⬜'} Problems attempted: {prog['attempted']}/{prog['problems_total']} "
                f"(need {config.PHASE_COMPLETION['min_attempted_pct']}%)  \n"
                f"{'✅' if c['independent'] else '⬜'} Independent rate: {prog['independent_pct']:.0f}% "
                f"(need {config.PHASE_COMPLETION['min_independent_pct']}%)  \n"
                f"{'✅' if c['quiz'] else '⬜'} Checkpoint quiz: {quiz} (need {config.PHASE_COMPLETION['min_quiz_pct']}%)"
            )
            for slug in ph["topics"]:
                t = content.topic(slug) or {"title": slug, "summary": ""}
                cols = st.columns([4, 2, 1])
                cols[0].markdown(f"**{t['title']}**  \n<span class='small-muted'>{t['summary']}</span>",
                                 unsafe_allow_html=True)
                cols[1].markdown(TOPIC_STATUS[tmap.get(slug, {}).get("status", "not_started")])
                if cols[2].button("Open", key=f"open_{slug}"):
                    st.session_state["lp_topic"] = slug
                    st.session_state["lp_select"] = slug
                    st.toast(f"Opened {t['title']} — switch to the 'Study a topic' tab.")
            if content.quiz_questions(ph["id"]) and st.button(f"Take Phase {ph['id']} checkpoint quiz",
                                                             key=f"quiz_{ph['id']}"):
                st.session_state["quiz_phase"] = ph["id"]
                goto("assessment")


def _reader() -> None:
    topics = content.topics()
    slugs = [t["slug"] for t in topics]
    names = {t["slug"]: f"Phase {t['phase']} · {t['title']}" for t in topics}
    if st.session_state.get("lp_select") not in slugs:
        current = st.session_state.get("lp_topic")
        st.session_state["lp_select"] = current if current in slugs else slugs[0]
    slug = st.selectbox("Topic", slugs, format_func=names.get, key="lp_select")
    st.session_state["lp_topic"] = slug
    t = content.topic(slug)
    tmap = progress_tracker.topic_status_map()
    entry = tmap.get(slug, {})

    c1, c2, c3 = st.columns([2, 2, 1])
    status = c1.radio("Status", list(TOPIC_STATUS), format_func=TOPIC_STATUS.get, horizontal=True,
                      index=list(TOPIC_STATUS).index(entry.get("status", "not_started")), key=f"st_{slug}")
    conf = c2.slider("Confidence", 1, 5, int(entry.get("confidence") or 3), key=f"cf_{slug}")
    if c3.button("Save", key=f"save_{slug}", type="primary"):
        progress_tracker.set_topic_status(slug, status, conf)
        st.toast("Saved")
        st.rerun()

    text = read_page(slug)
    view = st.radio("View", ["Sectioned", "Full page"], horizontal=True, key="lp_view",
                    label_visibility="collapsed")
    if view == "Full page":
        st.markdown(text)
    else:
        for i, (heading, body) in enumerate(split_sections(text)):
            if heading == "Overview":
                st.markdown(body)
                continue
            with st.expander(heading, expanded=i <= 2):
                st.markdown(body)

    st.markdown("#### My notes")
    note = st.text_area("Your own words: the clue, the invariant, the trap. Saved to notes/important_patterns/.",
                        value=progress_tracker.read_pattern_note(slug), height=140, key=f"note_{slug}")
    if st.button("Save notes", key=f"savenote_{slug}"):
        path = progress_tracker.save_pattern_note(slug, t["title"], note)
        st.success(f"Saved to {path}")

    pats = t["patterns"]
    if pats:
        st.markdown("#### Practice problems for this topic")
        smap = progress_tracker.status_map()
        rows = [{"ID": p["id"], "Title": p["title"], "Difficulty": p["difficulty"],
                 "Status": status_label(smap.get(p["id"], {}).get("best"))}
                for p in content.problems_for_patterns(pats)]
        if rows:
            st.dataframe(pd.DataFrame(rows), hide_index=True)
            pick = st.selectbox("Solve one now", [r["ID"] for r in rows], index=None, key=f"lp_solve_{slug}",
                                placeholder="Choose a problem…")
            if pick and st.button("Open in Problem Bank", key=f"lp_go_{slug}"):
                st.session_state["bank_selected"] = pick
                goto("bank")
