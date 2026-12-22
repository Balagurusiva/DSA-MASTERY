"""Problem bank: browse, filter and solve (Sections 6 & 10)."""
from __future__ import annotations

import pandas as pd
import streamlit as st

import config
from core import content, progress_tracker
from database import database as db
from dashboard.common import status_label
from dashboard.workspace import render_workspace

STATUS_FILTERS = {
    "All": None, "Not attempted": "none", "Solved independently": "independent", "Solved with hints": "hints",
    "Solved after viewing solution": "solution", "Needs revision": "needs_revision", "Unable to solve": "unable",
}


def render() -> None:
    st.title("Problem Bank")
    selected = st.session_state.get("bank_selected")
    if selected and content.problem(selected):
        p = content.problem(selected)
        st.session_state.pop("bank_table", None)  # forget the table selection so "Back" shows the list
        if st.button("← Back to the list"):
            st.session_state.pop("bank_selected", None)
            st.rerun()
        render_workspace(p, key="bank", mode="practice")
        _history(selected)
        return

    probs = content.problems()
    smap = progress_tracker.status_map()
    show_tags = bool(db.get_setting("show_pattern_tags", False))

    with st.container(border=True):
        c = st.columns([2, 2, 2, 2])
        cats = ["All"] + list(config.CATEGORIES) + (["custom"] if any(p.get("is_custom") for p in probs) else [])
        cat = c[0].selectbox("Category", cats,
                             format_func=lambda x: config.CATEGORIES.get(x, {}).get("title", x.title()))
        diff = c[1].selectbox("Difficulty", ["All"] + config.DIFFICULTIES)
        status = c[2].selectbox("Status", list(STATUS_FILTERS))
        search = c[3].text_input("Search title / ID")
        c = st.columns([2, 2, 4])
        show_tags = c[0].toggle("Show pattern tags", value=show_tags,
                                help="Hidden by default: identifying the pattern yourself is the skill you're "
                                     "training.")
        db.set_setting("show_pattern_tags", show_tags)
        pattern = c[1].selectbox("Pattern", ["All"] + config.PATTERNS) if show_tags else "All"

    rows = []
    for p in probs:
        best = smap.get(p["id"], {}).get("best")
        if cat != "All" and p["category"] != cat:
            continue
        if diff != "All" and p["difficulty"] != diff:
            continue
        want = STATUS_FILTERS[status]
        if want == "none" and best is not None:
            continue
        if want not in (None, "none") and best != want:
            continue
        if pattern != "All" and p["pattern"] != pattern:
            continue
        if search and search.lower() not in (p["title"] + " " + p["id"]).lower():
            continue
        row = {"ID": p["id"], "Title": p["title"], "Difficulty": p["difficulty"],
               "Category": config.CATEGORIES.get(p["category"], {}).get("title", p["category"]),
               "Phase": p["phase"], "Min": p.get("minutes", 20), "Status": status_label(best),
               "Attempts": smap.get(p["id"], {}).get("attempts", 0)}
        if show_tags:
            row["Pattern"] = p["pattern"]
        rows.append(row)

    total_solved = sum(1 for p in probs if smap.get(p["id"], {}).get("best") in config.SOLVED_STATUSES)
    st.caption(f"{len(rows)} shown · {total_solved}/{len(probs)} solved overall. Select a row to open it.")
    if not rows:
        st.info("No problems match these filters.")
        return
    event = st.dataframe(pd.DataFrame(rows), hide_index=True, on_select="rerun", selection_mode="single-row",
                         key="bank_table", height=520)
    sel = event.selection.rows if event and hasattr(event, "selection") else []
    if sel:
        st.session_state["bank_selected"] = rows[sel[0]]["ID"]
        st.rerun()


def _history(pid: str) -> None:
    hist = progress_tracker.attempts(pid)
    if not hist:
        return
    with st.expander(f"Your previous attempts ({len(hist)})"):
        for a in hist:
            st.markdown(f"**{a['completed_at'][:16]}** · {status_label(a['status'])} · mode {a['mode']}"
                        + (f" · pattern guess: {a['pattern_guess']}" if a["pattern_guess"] else "")
                        + (f" · {a['duration_min']:.0f} min" if a["duration_min"] else ""))
            if a["code"]:
                st.code(a["code"], language="python")
