"""Python-for-DSA reference (Section 14)."""
from __future__ import annotations

import streamlit as st

from learning_material.curriculum import PYTHON_REFERENCE, split_sections


def render() -> None:
    st.title("Python for DSA")
    text = PYTHON_REFERENCE.read_text(encoding="utf-8")
    sections = [(h, b) for h, b in split_sections(text) if h != "Overview"]
    st.caption("Syntax, operation costs, use cases and the mistakes that cost time in interviews.")
    query = st.text_input("Search (e.g. heapq, popleft, sort key)", key="pyref_q")
    if query:
        hits = [(h, b) for h, b in sections if query.lower() in (h + b).lower()]
        if not hits:
            st.info("No matches.")
        for h, b in hits:
            with st.expander(h, expanded=True):
                st.markdown(b)
        return
    names = [h for h, _ in sections]
    pick = st.pills("Topic", names, default=names[0], key="pyref_pick")
    body = dict(sections).get(pick or names[0], "")
    st.markdown(f"## {pick or names[0]}")
    st.markdown(body)
