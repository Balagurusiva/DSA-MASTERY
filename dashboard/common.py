"""UI helpers shared by all pages."""
from __future__ import annotations

from datetime import datetime

import streamlit as st

import config
from problems import examples_for

STATUS_ICON = {"independent": "🟢", "hints": "🟡", "solution": "🟠", "needs_revision": "🔵", "unable": "🔴"}
DIFF_ICON = {"Easy": "▫️", "Medium": "◽", "Hard": "◼️"}
PATTERN_CHOICES = ["Not sure"] + config.PATTERNS

# Registry filled by app.py so pages can link to each other.
PAGES: dict = {}


def goto(name: str) -> None:
    page = PAGES.get(name)
    if page is not None:
        st.switch_page(page)


def inject_css() -> None:
    st.markdown(
        """
        <style>
        textarea { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace !important;
                   font-size: 0.9rem !important; }
        div[data-testid="stMetricValue"] { font-size: 1.6rem; }
        .small-muted { color: #666; font-size: 0.85rem; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def status_label(status: str | None) -> str:
    if not status:
        return "⚪ Not attempted"
    return f"{STATUS_ICON.get(status, '')} {config.STATUSES.get(status, status)}"


def render_statement(problem: dict, show_pattern: bool = False, show_meta: bool = True) -> None:
    st.markdown(f"### {problem['id']} · {problem['title']}")
    if show_meta:
        meta = [f"**{problem['difficulty']}**", f"~{problem.get('minutes', 20)} min",
                f"Data structure: {problem.get('data_structure', '—')}"]
        if show_pattern:
            meta.append(f"Pattern: **{problem['pattern']}**")
        st.caption(" · ".join(meta) + f" · Source: {problem.get('source', '—')}")
    st.markdown(problem["description"])
    st.markdown(f"**Input / Output.** {problem['io']}")
    st.markdown(f"**Constraints.** {problem['constraints']}")
    exs = examples_for(problem)
    if exs:
        st.markdown("**Examples**")
        for i, ex in enumerate(exs, start=1):
            st.code(f"Input:  {ex['input']}\nOutput: {ex['output']}", language="text")
    if show_meta and problem.get("outcome"):
        st.caption(f"🎯 Learning outcome: {problem['outcome']}")


def approach_table(problem: dict) -> list[dict]:
    rows = []
    approaches = problem.get("approaches", [])
    for i, a in enumerate(approaches):
        rows.append({"Approach": a["name"] + (" ⭐" if i == len(approaches) - 1 and len(approaches) > 1 else ""),
                     "Idea": a["idea"], "Time": a["time"], "Space": a["space"]})
    return rows


def render_review(problem: dict, show_code_buttons: bool = True, key: str = "rev") -> None:
    """Approach comparison + key insight + (on request) reference code."""
    st.markdown(f"**Pattern:** {problem['pattern']}"
                + (f" (also accepted: {', '.join(problem['also'])})" if problem.get("also") else ""))
    st.info(f"**Key insight.** {problem.get('key_insight', '—')}")
    rows = approach_table(problem)
    if rows:
        st.markdown("**Approach comparison** (⭐ = recommended)")
        st.table(rows)
    if problem.get("comparison"):
        st.markdown(problem["comparison"])
    if problem.get("edge_cases"):
        st.markdown("**Edge cases to test:** " + " · ".join(problem["edge_cases"]))
    if show_code_buttons:
        coded = [a for a in problem.get("approaches", []) if a.get("code")]
        if coded:
            with st.expander("Reference code (open only after you've compared it with your own)"):
                for a in coded:
                    st.markdown(f"**{a['name']}** — {a['time']} time, {a['space']} space")
                    st.code(a["code"], language="python")
    topic = config.PATTERN_TOPIC.get(problem["pattern"])
    if topic:
        st.caption(f"📘 Study page for this pattern: *{topic.replace('_', ' ').title()}* (Learning Path).")


def timer(started_at: str | None, minutes: int, label: str = "Solve timer", height: int = 70) -> None:
    """Live countdown that survives Streamlit reruns (anchored to a stored start time)."""
    try:
        start = datetime.fromisoformat(started_at).timestamp() if started_at else datetime.now().timestamp()
    except ValueError:
        start = datetime.now().timestamp()
    # Only our own static markup and numbers go in here (no user input).
    st.iframe(
        f"""
        <div style="font-family: system-ui, sans-serif; color: #191919; display:flex; gap:16px;
                    align-items:baseline;">
          <span style="font-size: 0.9rem; color:#666666;">{label}</span>
          <span id="t" style="font-family: ui-monospace, monospace; font-size: 1.5rem;"></span>
          <span id="s" style="font-size: 0.9rem; color:#666666;"></span>
        </div>
        <script>
          const start = {start * 1000}, dur = {minutes} * 60 * 1000;
          const pad = n => String(Math.floor(n)).padStart(2, '0');
          function fmt(ms) {{ const s = Math.abs(ms) / 1000; return pad(s / 60) + ':' + pad(s % 60); }}
          function tick() {{
            const elapsed = Date.now() - start, rem = dur - elapsed;
            document.getElementById('t').textContent = rem >= 0 ? fmt(rem) + ' left' : '+' + fmt(rem) + ' over';
            document.getElementById('s').textContent = 'elapsed ' + fmt(elapsed) +
              (rem < 0 ? ' · time is up: wrap up or ask for a hint' : '');
          }}
          tick(); setInterval(tick, 1000);
        </script>
        """,
        height=height,
    )


def countdown_from_now(key: str, minutes: int, label: str) -> None:
    """Timer anchored to the first time this key was rendered in this session."""
    k = f"_timer_{key}"
    if k not in st.session_state:
        st.session_state[k] = datetime.now().replace(microsecond=0).isoformat(sep=" ")
    timer(st.session_state[k], minutes, label)


def reset_timer(key: str) -> None:
    st.session_state.pop(f"_timer_{key}", None)


def mistake_fields(key: str, default_category: str | None = None) -> dict:
    cats = config.MISTAKE_CATEGORIES
    category = st.selectbox("Category", cats, index=cats.index(default_category) if default_category in cats else 0,
                            key=f"{key}_cat")
    what = st.text_area("What went wrong?", key=f"{key}_what", height=70)
    why = st.text_area("Why did it happen?", key=f"{key}_why", height=70)
    should = st.text_area("What should have been done?", key=f"{key}_should", height=70)
    avoid = st.text_area("How to avoid it next time?", key=f"{key}_avoid", height=70)
    return {"category": category, "what_wrong": what, "why": why, "should_have": should, "avoid_next": avoid}


def show_test_report(report: dict) -> None:
    if report.get("error"):
        st.error("Your code raised an error:")
        st.code(report["error"], language="text")
    total, passed = report.get("total", 0), report.get("passed", 0)
    if total:
        if report.get("all_passed"):
            st.success(f"All {total} tests passed.")
        else:
            st.warning(f"{passed} / {total} tests passed.")
        rows = []
        for r in report.get("results", []):
            rows.append({"#": r["case"], "Result": "✅ pass" if r["passed"] else "❌ fail",
                         "Input": r["input"], "Expected": r["expected"],
                         "Got": r.get("error") or r.get("output"), "ms": r.get("ms")})
        if rows:
            st.dataframe(rows, hide_index=True)
    if report.get("stdout"):
        with st.expander("Printed output"):
            st.code(report["stdout"], language="text")
