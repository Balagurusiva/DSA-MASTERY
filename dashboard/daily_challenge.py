"""Daily 45-minute session (Section 8)."""
from __future__ import annotations

import streamlit as st

import config
from core import clock, content, daily_scheduler, progress_tracker, revision_engine
from database import database as db
from dashboard.common import goto, render_statement, status_label, timer
from dashboard.workspace import render_workspace
from learning_material.curriculum import read_page, section, split_sections


def _attempted_today(pid: str) -> dict | None:
    today = clock.today().isoformat()
    return db.query_one("SELECT * FROM attempts WHERE problem_id=? AND substr(completed_at,1,10)=? "
                        "AND mode != 'revision' ORDER BY id DESC LIMIT 1", (pid, today))


def render() -> None:
    plan = daily_scheduler.get_or_create_plan()
    done = plan.get("done", {})
    today = clock.today().isoformat()

    st.title("Daily Challenge")
    st.caption(f"{today} · Phase {plan['phase']}: {plan['phase_title']} · "
               f"target difficulty today: **{plan['solve']['target_difficulty']}**")

    start = db.get_setting("session_start")
    c1, c2, c3 = st.columns([2, 1, 1])
    with c1:
        if start and start.get("date") == today:
            timer(start["ts"], config.DAILY_MINUTES, label="Today's 45 minutes")
        elif st.button("▶ Start my 45-minute session", type="primary"):
            db.set_setting("session_start", {"date": today, "ts": clock.now_iso()})
            st.rerun()
    if c2.button("↻ Rebuild plan", help="Re-plan using your latest progress (keeps blocks you've ticked)."):
        daily_scheduler.regenerate()
        st.rerun()
    c3.markdown(" ".join(("✅" if done.get(b["key"]) else "⬜") for b in config.DAILY_BLOCKS)
                + f"  {sum(bool(done.get(b['key'])) for b in config.DAILY_BLOCKS)}/4 blocks")
    for w in plan.get("warnings", []):
        st.warning(w)

    tabs = st.tabs([f"{i + 1} · {b['title']} ({b['minutes']} min)" for i, b in enumerate(config.DAILY_BLOCKS)])
    with tabs[0]:
        _recall(plan, done)
    with tabs[1]:
        _learn(plan, done)
    with tabs[2]:
        _solve(plan, done)
    with tabs[3]:
        _reflect(plan, done)


def _block_header(key: str) -> None:
    b = next(b for b in config.DAILY_BLOCKS if b["key"] == key)
    st.caption(f"🎯 {b['goal']}")


def _done_toggle(key: str, done: dict, label: str = "Mark this block done") -> None:
    val = st.checkbox(label, value=bool(done.get(key)), key=f"done_{key}")
    if val != bool(done.get(key)):
        daily_scheduler.mark_done(key, val)
        st.rerun()


def _recall(plan: dict, done: dict) -> None:
    _block_header("recall")
    rec = plan["recall"]
    if rec.get("topic_slug"):
        st.markdown(f"**Concept recall — {rec['topic_title']}.** Without looking, answer in your head or below: "
                    "*What clues in a problem statement point to this pattern? When should you NOT use it?*")
        st.text_area("Your recall", key="recall_concept", height=80, label_visibility="collapsed",
                     placeholder="Clues… / not when…")
        if st.toggle("Reveal the page's answer", key="recall_reveal"):
            text = read_page(rec["topic_slug"])
            st.markdown("**Clues:**\n\n" + (section(text, "clues") or "—"))
            st.markdown("**When NOT to use:**\n\n" + (section(text, "NOT to use") or "—"))
    else:
        st.caption("No previous concept yet — your first day starts with Learn.")

    st.divider()
    pid = rec.get("revision")
    row = revision_engine.get(pid) if pid else None
    if not pid or row is None:
        st.markdown("**No revision due today.** 🎉")
    elif row.get("last_reviewed") == clock.today().isoformat():
        st.success(f"Revision {pid} done today — next due {row['due_date']}.")
    else:
        p = content.problem(pid)
        st.markdown(f"**Approach recall — {pid}** (problem-only mode: no pattern, no hints). "
                    f"{rec['due_total']} revision(s) due in total.")
        with st.container(border=True):
            render_statement(p, show_pattern=False, show_meta=False)
        st.text_area("Describe the approach in 2–3 lines (data structure, key idea, complexity)",
                     key=f"recall_appr_{pid}", height=90)
        if st.toggle("Compare with the key insight", key=f"recall_show_{pid}"):
            st.info(f"**Key insight.** {p.get('key_insight', '—')}")
            best = p["approaches"][-1]
            st.markdown(f"**Recommended:** {best['name']} — {best['idea']} ({best['time']} time, "
                        f"{best['space']} space)")
            st.markdown("How did your recall go?")
            conf = st.slider("Confidence", 1, 5, 3, key=f"recall_conf_{pid}")
            c = st.columns(3)
            outcome = None
            if c[0].button("Recalled it fully", key=f"r_ok_{pid}"):
                outcome = "independent"
            if c[1].button("Partially / needed the reveal", key=f"r_part_{pid}"):
                outcome = "hints"
            if c[2].button("Couldn't recall", key=f"r_fail_{pid}"):
                outcome = "unable"
            if outcome:
                progress_tracker.record_attempt(pid, outcome, mode="revision", confidence=conf,
                                                workflow={"optimized": st.session_state.get(f"recall_appr_{pid}", "")},
                                                duration_min=5)
                st.rerun()
        if rec["due_total"] > 1 and st.button("Open the Revision page for full re-solves"):
            goto("revision")
    _done_toggle("recall", done)


def _learn(plan: dict, done: dict) -> None:
    _block_header("learn")
    learn = plan["learn"]
    slug = learn["slug"]
    st.markdown(f"### {learn['title']}")
    st.markdown(f"*Why today:* {learn['reason']}")
    status = progress_tracker.topic_status_map().get(slug, {}).get("status", "not_started")
    if status == "understood":
        st.caption("You've marked this as understood before — today is a focused re-read.")
    text = read_page(slug)
    focus = {"mistakes": ("mistakes", "NOT to use"), "weak": ("identify", "clues", "comparison")}.get(
        learn["mode"], ())
    for i, (heading, body) in enumerate(split_sections(text)):
        if heading == "Overview":
            continue
        expanded = i <= 3 if not focus else any(f.lower() in heading.lower() for f in focus)
        with st.expander(heading, expanded=expanded):
            st.markdown(body)
    c1, c2 = st.columns([2, 3])
    conf = c1.slider("How well do you understand it now?", 1, 5, 3, key=f"learn_conf_{slug}")
    if c2.button("✔ I understand this concept", key=f"learn_ok_{slug}", type="primary"):
        if status == "understood":  # a re-study still counts as study today
            progress_tracker.bump_activity(topics_studied=1)
        progress_tracker.set_topic_status(slug, "understood", conf)
        daily_scheduler.mark_done("learn", True)
        st.rerun()
    st.caption("Add your own notes on the Learning Path page — they're saved to notes/important_patterns/.")
    _done_toggle("learn", done)


def _solve(plan: dict, done: dict) -> None:
    _block_header("solve")
    pids = plan["solve"]["problems"]
    if not pids:
        st.success("You've solved every available problem! Use the Revision page or a Mock Interview.")
        _done_toggle("solve", done)
        return
    if plan["solve"].get("note"):
        st.info(plan["solve"]["note"])
    labels = []
    for pid in pids:
        p = content.problem(pid)
        a = _attempted_today(pid)
        labels.append(f"{'✅ ' if a else ''}{pid} · {p['difficulty']}")
    sub = st.tabs(labels)
    all_done = True
    for tab, pid in zip(sub, pids):
        with tab:
            p = content.problem(pid)
            st.caption(f"Why this problem: {plan['solve']['reasons'].get(pid, '')}")
            a = _attempted_today(pid)
            if a and not st.session_state.get(f"daily_{pid}_submitted"):
                st.success(f"Done today: {status_label(a['status'])}.")
                continue
            all_done = False
            render_workspace(p, key="daily", mode="daily")
    if all_done and not done.get("solve"):
        daily_scheduler.mark_done("solve", True)
        st.rerun()
    _done_toggle("solve", done)


def _reflect(plan: dict, done: dict) -> None:
    _block_header("reflect")
    day = progress_tracker.get_day()
    st.markdown("Answer briefly:")
    for q in plan["reflect"]["prompts"]:
        st.markdown(f"- {q}")
    with st.form("reflect_form"):
        text = st.text_area("Reflection (3 lines is enough)", value=day.get("reflection") or "", height=120)
        start = db.get_setting("session_start") or {}
        default_min = day["minutes"] or (config.DAILY_MINUTES if start.get("date") == clock.today().isoformat() else 0)
        minutes = st.number_input("Total minutes studied today", 0, 600, int(round(default_min)))
        if st.form_submit_button("Save reflection", type="primary"):
            if not text.strip():
                st.error("Write at least one line.")
            else:
                path = progress_tracker.save_reflection(text, minutes, plan_summary=daily_scheduler.plan_summary(plan))
                daily_scheduler.mark_done("reflect", True)
                st.success(f"Saved to {path}")
                st.rerun()
    if st.button("📓 Log a mistake"):
        goto("mistakes")
    _done_toggle("reflect", done)
