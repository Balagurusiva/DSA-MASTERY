"""Settings: backup/restore, preferences, custom problems, data import."""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

import streamlit as st

import config
from core import content, custom_problems, revision_engine
from database import database as db
from database.seed_data import seed


def render() -> None:
    st.title("Settings")
    t1, t2, t3, t4 = st.tabs(["💾 Backup & restore", "⚙️ Preferences", "➕ Custom problems", "📥 Import"])
    with t1:
        _backup()
    with t2:
        _prefs()
    with t3:
        _custom()
    with t4:
        _import()


def _backup() -> None:
    st.markdown(f"Your data lives in `{db.get_db_path()}`. Notes and solutions are plain files in `notes/` and "
                f"`practice/`.")
    if st.button("Create a backup now", type="primary"):
        path = db.backup()
        st.success(f"Backup written to {path}")
    backups = sorted(Path(config.BACKUP_DIR).glob("*.db"), reverse=True)
    if backups:
        st.markdown("**Existing backups**")
        for b in backups[:15]:
            c1, c2 = st.columns([4, 1])
            c1.markdown(f"`{b.name}` · {b.stat().st_size / 1024:.0f} KB")
            c2.download_button("Download", b.read_bytes(), file_name=b.name, key=f"dl_{b.name}")
    st.divider()
    st.markdown("**Restore from a backup file**")
    st.caption("A safety backup of your current data is made automatically before restoring.")
    up = st.file_uploader("Backup (.db)", type=["db", "sqlite", "sqlite3"])
    if up is not None:
        Path(config.BACKUP_DIR).mkdir(parents=True, exist_ok=True)
        tmp = Path(config.BACKUP_DIR) / f"uploaded_{datetime.now():%Y%m%d_%H%M%S}.db"
        tmp.write_bytes(up.getvalue())
        ok, msg = db.validate_backup(tmp)
        if not ok:
            st.error(msg)
            tmp.unlink(missing_ok=True)
            return
        st.success("Backup file looks valid.")
        confirm = st.checkbox("Replace ALL current progress with this backup")
        if st.button("Restore", disabled=not confirm):
            safety = db.restore(tmp)
            tmp.unlink(missing_ok=True)
            seed(force=True)
            content.invalidate()
            st.success(f"Restored. Previous data saved to {safety}.")


def _prefs() -> None:
    tags = st.toggle("Show pattern tags in the Problem Bank", value=bool(db.get_setting("show_pattern_tags", False)),
                     help="Off by default — recognising the pattern yourself is the skill being trained.")
    db.set_setting("show_pattern_tags", tags)
    options = ["auto"] + [p["id"] for p in config.PHASES]
    current = db.get_setting("current_phase_override") or "auto"
    pick = st.selectbox("Current phase", options, index=options.index(current) if current in options else 0,
                        format_func=lambda v: "Automatic (from assessment & progress)" if v == "auto"
                        else f"Phase {v}: {next(p['title'] for p in config.PHASES if p['id'] == v)}",
                        help="Automatic is recommended. Override only if you want to jump ahead or go back.")
    new = None if pick == "auto" else int(pick)
    if new != db.get_setting("current_phase_override"):
        db.set_setting("current_phase_override", new)
        st.toast("Saved — rebuild today's plan on the Daily Challenge page to apply it.")


def _custom() -> None:
    st.markdown("Add problems you meet elsewhere (contests, interviews, books). Write the description in your own "
                "words. They're saved to `practice/custom_problems/` and appear in the Problem Bank under *Custom*.")
    with st.form("custom_form", clear_on_submit=False):
        c = st.columns([3, 1, 2])
        title = c[0].text_input("Title")
        difficulty = c[1].selectbox("Difficulty", config.DIFFICULTIES, index=1)
        pattern = c[2].selectbox("Pattern", config.PATTERNS)
        description = st.text_area("Description", height=120)
        io = st.text_input("Input / output")
        constraints = st.text_input("Constraints")
        hints = st.text_area("Hints (one per line, from gentle to specific)", height=80)
        c = st.columns(3)
        approach_name = c[0].text_input("Best approach name", value="Optimal")
        time_c = c[1].text_input("Time complexity", value="O(n)")
        space_c = c[2].text_input("Space complexity", value="O(1)")
        idea = st.text_area("Approach idea", height=70)
        st.markdown("**Optional: automatic tests**")
        c = st.columns(2)
        function = c[0].text_input("Function name", placeholder="max_profit")
        signature = c[1].text_input("Signature", placeholder="def max_profit(prices: list[int]) -> int:")
        tests_raw = st.text_area('Tests as JSON: [[[args...], expected], ...]', placeholder='[[[[7,1,5,3,6,4]], 5]]',
                                 height=70)
        solution = st.text_area("Reference solution (optional, Python)", height=120)
        submitted = st.form_submit_button("Add problem", type="primary")
    if submitted:
        tests = []
        if tests_raw.strip():
            try:
                tests = json.loads(tests_raw)
            except json.JSONDecodeError as exc:
                st.error(f"Tests are not valid JSON: {exc}")
                return
        if not title.strip() or not description.strip():
            st.error("Title and description are required.")
            return
        problem = custom_problems.build(title, difficulty, pattern, description, io, constraints,
                                        hints.splitlines(), approach_name, idea, time_c, space_c,
                                        function=function.strip(), signature=signature.strip(), tests=tests,
                                        solution_code=solution)
        errors = custom_problems.save(problem)
        if errors:
            st.error("\n".join(errors))
        else:
            seed(force=True)
            st.success(f"Added {problem['id']}.")
    existing = custom_problems.list_custom()
    if existing:
        st.markdown("**Your custom problems**")
        for p in existing:
            c1, c2 = st.columns([5, 1])
            c1.markdown(f"`{p['id']}` {p['title']} · {p['difficulty']} · {p['pattern']}")
            if c2.button("Delete", key=f"delc_{p['id']}"):
                custom_problems.delete(p["id"])
                seed(force=True)
                st.rerun()


def _import() -> None:
    st.markdown(f"**Problems from your SolvedQuestions.md** — {len(config.PRIOR_SOLVED_IDS)} of them map onto "
                "problems in this bank. Importing puts them into the revision queue (2 per day starting tomorrow) "
                "so you confirm you can still solve them from memory.")
    imported = db.get_setting("prior_imported", False)
    if imported:
        st.success("Already imported.")
    if st.button("Import into revision queue", disabled=bool(imported)):
        n = revision_engine.import_prior(config.PRIOR_SOLVED_IDS)
        db.set_setting("prior_imported", True)
        st.success(f"Queued {n} problems.")
    with st.expander("Which problems?"):
        for pid in config.PRIOR_SOLVED_IDS:
            p = content.problem(pid)
            if p:
                st.markdown(f"- `{pid}` {p['title']}")
