# DSA Mastery — a personal DSA learning platform

A local Streamlit app for 6–12 months of steady, **understanding-first** DSA practice in Python,
45 minutes a day. It teaches patterns deeply, makes you identify the approach yourself, hides
solutions until you ask, schedules spaced revision, tracks your mistakes, and shows where you're weak.

Everything runs on your machine: Python + Streamlit + SQLite. No accounts, no paid APIs, no internet needed.

---

## 1. Install & start

Requires **Python 3.11+**.

```bash
cd DSA-MASTERY
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

The browser opens at http://localhost:8501. On first start the app creates `data/dsa_mastery.db` and
loads all problems, learning pages and quiz questions into it.

> Already have the `.venv` from setup? Just run `.venv\Scripts\streamlit run app.py` (Windows).

---

## 2. Your first session (≈15 minutes)

1. **Dashboard → "Take the diagnostic"** (Assessment page): 22 questions (2 per phase) + a 1–5
   self-rating per phase. It sets your **starting phase** and **weak areas**. Leave a question blank
   rather than guess — the plan is only as good as the signal.
2. **Settings → Import**: puts the 24 problems from your `SolvedQuestions.md` (Two Sum, Valid
   Anagram, Longest Substring Without Repeating Characters, …) into the revision queue, 2 per day,
   so you confirm you can still solve them from memory.
3. Open **Daily Challenge** and press **Start my 45-minute session**.

---

## 3. The daily system (45 minutes)

The Daily Challenge page builds one plan per day and keeps it stable while you work
(**Rebuild plan** re-plans with your latest progress and keeps blocks you've ticked).

| Block | Time | What you do |
|---|---|---|
| 1 · Recall & Revise | 5 min | Recall the *clues* and *when-not-to-use* of the last concept you studied, then recall the approach for **one** due revision (problem shown without pattern or hints) and rate yourself. |
| 2 · Learn | 10 min | Study **one** concept page. The plan picks: a page with repeated mistakes → the page you're reading → the next page in your phase → a weak pattern → your least-confident topic. |
| 3 · Solve | 25 min | 1–2 problems chosen by your current phase, today's concept, weak patterns, patterns you make mistakes in, and recent performance (adaptive difficulty). Two problems are only chosen if they fit in 25 minutes, and they use **different** patterns, so you practise recognising which one fits. |
| 4 · Reflect | 5 min | Answer 3 prompts, log mistakes, record minutes. Saved to `notes/daily_logs/YYYY-MM-DD.md`. |

**Not overloading you:** with ≥ 6 revisions due, the plan drops to one new problem and tells you to
spend the rest on revisions; with > 15 due it suggests a revision-only day. A missed day changes
nothing except that reviews wait. The streak counts yesterday until you've studied today.

**Adaptive difficulty:** from your last 10 attempts, an independent rate below 40% targets Easy,
40–75% targets Medium, and above 75% allows Hard. With fewer than 3 attempts, the target is Medium
for phases 1–3, which you already know, and Easy for new territory.

---

## 4. Solving a problem — the workspace

Used by the Problem Bank and the Daily Challenge. The timer is a 25-minute budget anchored to when
you opened the problem (it survives page reloads; drafts are saved in SQLite).

- **🧠 Think (1–7):** understanding, input/output, constraints analysis, brute force, optimized idea,
  *why this approach*, and pseudocode. Write these before coding.
- **💻 Code (8):** write Python; **Run tests** executes your code in a separate process with an 8-second
  timeout (an infinite loop can't freeze the app). `ListNode`, `TreeNode`, `collections`, `heapq`,
  `bisect`, `math`, `functools`, `itertools` and `typing` are pre-imported.
- **📏 Analyse (9–12):** time, space, edge cases, what you learned.
- **💡 Hints / solution:** hints are progressive and end with a *strategy* hint (the recommended idea,
  no code). For the first 15 minutes you must tick "I'm stuck" before seeing one. The full
  solution needs an explicit confirmation.
- **✅ Submit:** name the **pattern** first (this trains recognition), then pick the status. Help you
  used caps what you can claim: after hints you can't record *independent*, and after viewing the
  solution you can't record *with hints*. Optionally log a mistake in the same form.

After submitting you see whether your pattern guess was right (full credit, half credit for the same
family, or wrong), the key insight, the **approach comparison table** (brute force vs. better vs.
optimal, with complexities), edge cases, and reference code in a closed expander.

Statuses: 🟢 Solved independently · 🟡 Solved with hints · 🟠 Solved after viewing solution ·
🔵 Needs revision · 🔴 Unable to solve.

Every finished attempt also writes `practice/attempts/<ID>_<date>_<n>.md` (your 12-step
reasoning). Solved attempts write `practice/solutions/<ID>.py` (your code plus a header).

---

## 5. Spaced repetition

Every problem you finish enters the queue for **Day 1**. The rungs are gaps of **1 → 3 → 7 → 14 → 30
days**, then a 90-day maintenance check ("mastered").

| Review outcome | Effect |
|---|---|
| Independent (confidence ≥ 3) | next rung |
| Independent but confidence ≤ 2 | same rung again (you may have been lucky) |
| With hints | same rung, half the interval |
| After solution / unable | back to Day 1, counted as a lapse |
| Needs revision | one rung down, due tomorrow |

Rules: re-solving a problem early in practice mode does **not** skip a review, but failing it early
pulls the review forward. Overdue days are recorded. Revision mode (Revision page) hides the pattern
and hints: write the approach from memory, optionally code and test it, *then* reveal the reference
and record the outcome. History is kept in `revision_history`; **Revision → Schedule → Export** writes
`revision/revision_schedule.md`.

---

## 6. Learning path

| Phase | Focus |
|---|---|
| 1 | Problem-solving method, pattern recognition, Big-O, constraints, recursion complexity, amortized analysis |
| 2 | Brute force, hashing & frequency, prefix/suffix sums, Kadane, difference arrays, matrix traversal |
| 3 | Two pointers, sliding window |
| 4 | Sorting algorithms, sorting-based thinking, binary search, binary search on the answer |
| 5 | Stack/queue/deque, monotonic stack, monotonic queue, linked lists, fast & slow pointers |
| 6 | Recursion, divide & conquer, backtracking |
| 7 | Trees & BST, heaps, tries |
| 8 | Graph BFS/DFS, topological sort, union-find, shortest paths, MST |
| 9 | Greedy |
| 10 | 1D/state-machine DP, 2D/string/interval DP, knapsack, tree DP, graph DP |
| 11 | Intervals, bit manipulation |

There are no deadlines. A phase is **complete** when **all four** are true: every topic is marked
*understood*, ≥ 50% of its problems are attempted, ≥ 60% of attempted problems are solved
independently, and its **checkpoint quiz** is ≥ 70%. Your current phase is the first incomplete phase
at or after the start phase from the diagnostic (override it in Settings if you want).

Every pattern page follows the same 18 sections: what it is → why it exists → problems that need it →
how to identify it → clues → brute force → optimized → alternatives → comparison → time → space →
Python implementation → dry run → edge cases → common mistakes → when NOT to use it → interview tips
→ practice problems. Foundations and complexity pages are free-form essays. Your own notes for any
topic are saved to `notes/important_patterns/<topic>.md`.

---

## 7. Other pages

- **Problem Bank** — 259 original problem statements in 20 categories, filterable by category,
  difficulty, status and search. Pattern tags are **hidden by default** (toggle them on if you want).
- **Revision** — due problems, the full schedule, reviews per day, and history.
- **Mock Interview** — four sets: *Beginner revision* (3 Easy, 40 min), *Intermediate* (2 Medium,
  45 min), *Advanced* (Medium + Hard, 60 min) and *Mixed pattern identification* (6 problems,
  20 min, approach only). The clock runs, there are no hints, and the pattern is hidden. Results show
  your pattern guesses against the actual patterns; failures enter the revision queue.
- **Mistake Journal** — 9 categories; each entry records what went wrong, why, what should have been
  done, and how to avoid it next time. Charts by category and pattern. Export to
  `notes/mistakes/mistake_journal.md`. Repeated unresolved mistakes in a pattern make the planner
  re-teach and re-practise it.
- **Analytics** — activity heat map, weekly performance, minutes per week, outcomes, per-pattern
  strength (60% independent rate + 20% recognition + 20% open mistakes), revision performance, and a
  pattern-recognition trend.
- **Assessment** — diagnostic, phase checkpoint quizzes (53 MCQs in total, each with an
  explanation), and history.
- **Python Reference** — lists, strings, dicts, sets, tuples, stacks, queues/deque, Counter,
  defaultdict, heapq, sorting with keys, lambda, enumerate, zip, recursion, generators and built-ins.
  Each covers syntax, operation costs, use cases and common mistakes, with search.
- **Settings** — backup and restore, preferences, custom problems, and the import of previously solved
  problems.

---

## 8. Backup & restore

- **Settings → Create a backup now** writes `data/backups/dsa_mastery_manual_<timestamp>.db`, using
  SQLite's online backup API (safe while the app runs). Each backup has a download button.
- **Restore:** upload a `.db` file. It is validated first (it must contain the core tables). A
  `pre_restore` safety backup of your current data is made automatically, and then it is restored.
- Your notes and solutions are plain files in `notes/`, `practice/` and `revision/`. Copy them along
  with the backup.
- To use another database file: `DSA_DB_PATH=/path/to/file.db streamlit run app.py`.

---

## 9. Adding problems

### From the app
**Settings → Custom problems.** Enter the title, difficulty, pattern, description, I/O, constraints,
hints, the best approach, and optionally a function name, signature, JSON tests and a reference
solution. The problem is saved as `practice/custom_problems/CUS-###.json` and appears in the bank under
*Custom*. Please write descriptions in your own words.

### In the bank files
Each `problems/<category>/bank.py` holds a `PROBLEMS` list. The app re-seeds the database
automatically when files change; restart the app to pick up edits. A problem looks like this:

```python
{
    "id": "ARR-015", "title": "…", "difficulty": "Easy|Medium|Hard",
    "pattern": "Prefix Sum",            # must be one of config.PATTERNS
    "also": ["Hashing"],                # optional: other accepted pattern answers
    "data_structure": "Array", "prerequisites": ["Arrays"], "minutes": 15,
    "outcome": "What you should learn.", "source": "Original / inspired by …",
    "description": "…", "io": "…", "constraints": "…",
    "hints": ["gentle", "more specific"],
    "function": "solve", "signature": "def solve(nums: list[int]) -> int:",
    "tests": [[[[1, 2, 3]], 6], …],      # [[args...], expected]
    "approaches": [                     # last = recommended
        {"name": "Brute force", "idea": "…", "time": "O(n²)", "space": "O(1)", "code": "def solve(nums): …"},
        {"name": "Prefix sums", "idea": "…", "time": "O(n)", "space": "O(n)", "code": "…"},
    ],
    "comparison": "Why the optimal approach wins …",
    "key_insight": "One sentence.", "edge_cases": ["empty", "…"],
}
```

Optional test-spec fields:

| Field | Meaning |
|---|---|
| `arg_types` | per-argument builders: `linked_list`, `linked_lists`, `cycle_list` (`[values, pos]`), `tree` (level order with `None`) |
| `ret_type` | convert the result: `linked_list` or `tree` |
| `inplace` | compare the mutated first argument instead of the return value |
| `compare` | `exact` (default), `unordered`, `unordered_nested`, `float` |
| `check` | source code defining `check(args, result, expected) -> bool` for problems with many valid answers |
| `kind: "design"` | class problems; tests are `[ops, args, expected]`, e.g. `[["MinStack","push","get_min"], [[],[3],[]], [None,None,3]]` |

Run `python -m pytest tests/test_problem_bank.py` afterwards. It validates the bank (unique IDs and
titles, known patterns, ID prefixes) and runs every reference solution against its tests.

---

## 10. Tests

```bash
python -m pytest -q
```

There are 470+ tests:
- database operations, seeding and backup/restore
- revision scheduling (every rule, the full ladder, early-solve rules, overdue tracking, import)
- progress tracking (attempts, honesty caps, drafts, activity, topics, phase completion, streaks,
  analytics, mistakes)
- the daily scheduler, assessment, mock interviews and custom problems
- problem-bank integrity, **every reference solution passing its tests**, the code runner (errors,
  syntax, timeout), the learning-page format, and that referenced problem IDs exist
- every dashboard page rendering (Streamlit AppTest), plus a run-tests-and-submit flow

Tests use temporary databases and folders, so your data is never touched.

---

## 11. Project structure

```
DSA-MASTERY/
├── app.py                    # Streamlit entry point & navigation
├── config.py                 # phases, patterns, intervals, categories, daily blocks — tune here
├── requirements.txt
├── database/
│   ├── schema.sql            # content tables + progress tables
│   ├── database.py           # connections, helpers, settings, backup/restore
│   └── seed_data.py          # idempotent content seeding (hash-based)
├── core/
│   ├── progress_tracker.py   # attempts, drafts, daily activity, topics, phases
│   ├── revision_engine.py    # spaced repetition
│   ├── daily_scheduler.py    # 45-minute plan
│   ├── streak_tracker.py
│   ├── analytics.py
│   ├── mistake_journal.py
│   ├── assessment.py / assessment_bank.py   # diagnostic + checkpoint quizzes
│   ├── mock_interview.py
│   ├── custom_problems.py
│   ├── code_runner.py / dsa_helpers.py      # sandboxed test runner, ListNode/TreeNode
│   ├── content.py / clock.py
├── dashboard/                # one module per page + workspace, common UI, charts
├── learning_material/
│   ├── foundations/ complexity_analysis/ problem_solving_approaches/ data_structures/ algorithms/
│   ├── python_reference.md
│   └── curriculum.py         # page registry
├── problems/<20 categories>/bank.py
├── practice/{solutions, attempts, custom_problems}/
├── revision/                 # exported schedule snapshots
├── notes/{daily_logs, mistakes, important_patterns}/
├── data/                     # dsa_mastery.db + backups/
└── tests/
```

---

## 12. Known limitations

- The code editor is a plain text area (no syntax highlighting; Tab moves focus). For long
  solutions, write them in your editor and paste.
- User code runs in a separate local Python process with a timeout. It is not a security sandbox.
  Only run your own code.
- Tests check correctness on a handful of cases. They don't measure performance, so an O(n²)
  solution can pass. The complexity fields and the approach comparison exist to keep you honest.
- Timers run in the browser. Minutes are recorded from the attempt form and the reflection, not
  tracked automatically.
- Quiz questions are fixed (53). Retaking a checkpoint shows the same questions, so treat retakes as
  review, not proof.
- Single user and single machine. To use several devices, sync the folder and back up the database.
- Edits to `bank.py` or learning pages are picked up on app restart.
