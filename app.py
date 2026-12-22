"""DSA Mastery — personal DSA learning platform.

Run with:   streamlit run app.py
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st  # noqa: E402

st.set_page_config(page_title="DSA Mastery", page_icon="🧠", layout="wide")

from database.seed_data import ensure_ready  # noqa: E402
from dashboard import (analytics, assessment, common, daily_challenge, home, learning_path,  # noqa: E402
                       mistake_journal, mock_interview, problem_bank, python_reference, revision, settings)


@st.cache_resource(show_spinner="Preparing your workspace…")
def _startup() -> dict:
    return ensure_ready()


report = _startup()
for err in report.get("errors", []):
    st.sidebar.warning(err)

PAGES = {
    "home": st.Page(home.render, title="Dashboard", icon="🏠", url_path="home", default=True),
    "daily": st.Page(daily_challenge.render, title="Daily Challenge", icon="📅", url_path="daily"),
    "revision": st.Page(revision.render, title="Revision", icon="🔁", url_path="revision"),
    "learning": st.Page(learning_path.render, title="Learning Path", icon="🗺️", url_path="learning-path"),
    "bank": st.Page(problem_bank.render, title="Problem Bank", icon="🧩", url_path="problems"),
    "mock": st.Page(mock_interview.render, title="Mock Interview", icon="🎤", url_path="mock-interview"),
    "mistakes": st.Page(mistake_journal.render, title="Mistake Journal", icon="📓", url_path="mistakes"),
    "analytics": st.Page(analytics.render, title="Analytics", icon="📊", url_path="analytics"),
    "assessment": st.Page(assessment.render, title="Assessment", icon="🧭", url_path="assessment"),
    "pyref": st.Page(python_reference.render, title="Python Reference", icon="🐍", url_path="python"),
    "settings": st.Page(settings.render, title="Settings", icon="⚙️", url_path="settings"),
}
common.PAGES.update(PAGES)
common.inject_css()

nav = st.navigation({
    "Today": [PAGES["home"], PAGES["daily"], PAGES["revision"]],
    "Learn & practise": [PAGES["learning"], PAGES["bank"], PAGES["mock"], PAGES["pyref"]],
    "Track": [PAGES["mistakes"], PAGES["analytics"], PAGES["assessment"]],
    "System": [PAGES["settings"]],
})
nav.run()
