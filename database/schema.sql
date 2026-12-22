-- DSA Mastery SQLite schema.
-- Content tables (topics, problems, quiz_questions) are re-seeded from files and
-- can be rebuilt safely. All other tables hold YOUR progress and are never
-- touched by the seeder.

PRAGMA foreign_keys = ON;

-- ------------------------------------------------------------------ content
CREATE TABLE IF NOT EXISTS topics (
    slug          TEXT PRIMARY KEY,
    title         TEXT NOT NULL,
    section       TEXT NOT NULL,          -- foundations / problem_solving_approaches / ...
    phase         INTEGER NOT NULL,
    order_idx     INTEGER NOT NULL,
    file_path     TEXT NOT NULL,
    summary       TEXT,
    patterns_json TEXT DEFAULT '[]'
);

CREATE TABLE IF NOT EXISTS problems (
    id             TEXT PRIMARY KEY,      -- e.g. ARR-001
    title          TEXT NOT NULL,
    category       TEXT NOT NULL,
    difficulty     TEXT NOT NULL CHECK (difficulty IN ('Easy','Medium','Hard')),
    pattern        TEXT NOT NULL,
    data_structure TEXT,
    phase          INTEGER NOT NULL,
    est_minutes    INTEGER NOT NULL DEFAULT 20,
    source         TEXT,
    is_custom      INTEGER NOT NULL DEFAULT 0,
    data_json      TEXT NOT NULL          -- full problem definition
);
CREATE INDEX IF NOT EXISTS idx_problems_cat ON problems(category);
CREATE INDEX IF NOT EXISTS idx_problems_pattern ON problems(pattern);

CREATE TABLE IF NOT EXISTS quiz_questions (
    id          TEXT PRIMARY KEY,
    phase       INTEGER NOT NULL,
    area        TEXT NOT NULL,
    question    TEXT NOT NULL,
    options_json TEXT NOT NULL,
    answer_idx  INTEGER NOT NULL,
    explanation TEXT
);

-- ----------------------------------------------------------------- progress
CREATE TABLE IF NOT EXISTS topic_progress (
    slug        TEXT PRIMARY KEY,
    status      TEXT NOT NULL DEFAULT 'not_started',  -- not_started / reading / understood
    confidence  INTEGER,                              -- 1..5 self rating
    updated_at  TEXT
);

CREATE TABLE IF NOT EXISTS drafts (
    problem_id    TEXT PRIMARY KEY,
    workflow_json TEXT NOT NULL DEFAULT '{}',
    code          TEXT NOT NULL DEFAULT '',
    hints_used    INTEGER NOT NULL DEFAULT 0,
    solution_viewed INTEGER NOT NULL DEFAULT 0,
    started_at    TEXT,
    updated_at    TEXT
);

CREATE TABLE IF NOT EXISTS attempts (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    problem_id      TEXT NOT NULL,
    mode            TEXT NOT NULL DEFAULT 'practice',  -- practice / daily / revision / mock
    status          TEXT NOT NULL,                     -- see config.STATUSES
    started_at      TEXT,
    completed_at    TEXT NOT NULL,
    duration_min    REAL,
    hints_used      INTEGER NOT NULL DEFAULT 0,
    solution_viewed INTEGER NOT NULL DEFAULT 0,
    pattern_guess   TEXT,
    pattern_score   REAL,                              -- 1 exact, 0.5 same family, 0 wrong
    tests_passed    INTEGER,
    tests_total     INTEGER,
    workflow_json   TEXT DEFAULT '{}',
    code            TEXT DEFAULT '',
    confidence      INTEGER,
    notes           TEXT
);
CREATE INDEX IF NOT EXISTS idx_attempts_problem ON attempts(problem_id);
CREATE INDEX IF NOT EXISTS idx_attempts_date ON attempts(completed_at);

CREATE TABLE IF NOT EXISTS revisions (
    problem_id     TEXT PRIMARY KEY,
    stage          INTEGER NOT NULL DEFAULT 0,
    due_date       TEXT NOT NULL,           -- ISO date
    last_reviewed  TEXT,
    total_reviews  INTEGER NOT NULL DEFAULT 0,
    successes      INTEGER NOT NULL DEFAULT 0,
    lapses         INTEGER NOT NULL DEFAULT 0,
    status         TEXT NOT NULL DEFAULT 'active',  -- active / mastered
    created_at     TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS revision_history (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    problem_id   TEXT NOT NULL,
    reviewed_on  TEXT NOT NULL,
    outcome      TEXT NOT NULL,
    confidence   INTEGER,
    prev_stage   INTEGER,
    new_stage    INTEGER,
    next_due     TEXT,
    was_overdue_days INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS mistakes (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    problem_id    TEXT,
    pattern       TEXT,
    category      TEXT NOT NULL,
    what_wrong    TEXT NOT NULL,
    why           TEXT,
    should_have   TEXT,
    avoid_next    TEXT,
    created_at    TEXT NOT NULL,
    resolved      INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS daily_activity (
    date             TEXT PRIMARY KEY,
    minutes          REAL NOT NULL DEFAULT 0,
    problems_attempted INTEGER NOT NULL DEFAULT 0,
    problems_solved  INTEGER NOT NULL DEFAULT 0,
    independent      INTEGER NOT NULL DEFAULT 0,
    revisions_done   INTEGER NOT NULL DEFAULT 0,
    topics_studied   INTEGER NOT NULL DEFAULT 0,
    reflection       TEXT
);

CREATE TABLE IF NOT EXISTS daily_plans (
    date        TEXT PRIMARY KEY,
    plan_json   TEXT NOT NULL,
    done_json   TEXT NOT NULL DEFAULT '{}',
    created_at  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS mock_sessions (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    set_type      TEXT NOT NULL,
    started_at    TEXT NOT NULL,
    ended_at      TEXT,
    time_limit_min INTEGER NOT NULL,
    problem_ids_json TEXT NOT NULL,
    pattern_score REAL,
    solved_count  INTEGER,
    self_rating   INTEGER,
    notes         TEXT
);

CREATE TABLE IF NOT EXISTS mock_items (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id    INTEGER NOT NULL REFERENCES mock_sessions(id) ON DELETE CASCADE,
    problem_id    TEXT NOT NULL,
    pattern_guess TEXT,
    pattern_score REAL,
    approach      TEXT,
    code          TEXT,
    tests_passed  INTEGER,
    tests_total   INTEGER,
    self_assessment TEXT,
    solved        INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS assessments (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    kind         TEXT NOT NULL,           -- initial / phase
    phase        INTEGER,
    taken_at     TEXT NOT NULL,
    score        INTEGER NOT NULL,
    total        INTEGER NOT NULL,
    details_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS settings (
    key   TEXT PRIMARY KEY,
    value TEXT
);
