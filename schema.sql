-- CodeAndOS SQLite schema. Executed automatically by the Python server.
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS accounts (
    key TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    salt BLOB NOT NULL,
    digest BLOB NOT NULL,
    email TEXT,
    birth_date TEXT,
    role TEXT NOT NULL DEFAULT 'user' CHECK(role IN ('user','admin')),
    disabled INTEGER NOT NULL DEFAULT 0 CHECK(disabled IN (0,1)),
    created_at TEXT,
    last_login TEXT,
    totp_secret TEXT,
    totp_last INTEGER NOT NULL DEFAULT -1
);
CREATE TABLE IF NOT EXISTS sessions (
    token_hash TEXT PRIMARY KEY,
    account TEXT NOT NULL REFERENCES accounts(key) ON DELETE CASCADE,
    expires INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS profiles (
    account TEXT PRIMARY KEY REFERENCES accounts(key) ON DELETE CASCADE,
    display_name TEXT NOT NULL CHECK(length(display_name) BETWEEN 1 AND 40),
    bio TEXT NOT NULL DEFAULT '' CHECK(length(bio)<=180),
    focus TEXT NOT NULL DEFAULT '',
    avatar TEXT NOT NULL DEFAULT '',
    updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS quiz_results (
    account TEXT NOT NULL REFERENCES accounts(key) ON DELETE CASCADE,
    quiz_id TEXT NOT NULL,
    topic TEXT NOT NULL,
    level TEXT NOT NULL CHECK(level IN ('easy','medium','hard')),
    score INTEGER NOT NULL CHECK(score>=0 AND score<=total),
    total INTEGER NOT NULL CHECK(total BETWEEN 1 AND 1000000),
    xp INTEGER NOT NULL CHECK(xp=20+10*score),
    completed_at TEXT NOT NULL,
    PRIMARY KEY(account,quiz_id)
);
CREATE INDEX IF NOT EXISTS quiz_results_account_date ON quiz_results(account,completed_at DESC);

CREATE TABLE IF NOT EXISTS admin_audit (
    id INTEGER PRIMARY KEY,
    actor TEXT NOT NULL,
    target TEXT NOT NULL,
    action TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS ai_usage(day TEXT NOT NULL,account TEXT NOT NULL,requests INTEGER NOT NULL DEFAULT 0,PRIMARY KEY(day,account));
CREATE TABLE IF NOT EXISTS question_reports(id INTEGER PRIMARY KEY,account TEXT NOT NULL,topic TEXT NOT NULL,question_id TEXT NOT NULL,reason TEXT NOT NULL,created_at TEXT NOT NULL, UNIQUE(account,question_id));

-- v26: credit each correctly answered question ID once per account.
CREATE TABLE IF NOT EXISTS question_credits (
    account TEXT NOT NULL REFERENCES accounts(key) ON DELETE CASCADE,
    question_id TEXT NOT NULL,
    PRIMARY KEY(account,question_id)
);
-- Keep the legacy quiz_results XP constraint compatible with older databases.
CREATE TABLE IF NOT EXISTS quiz_xp_awards (
    account TEXT NOT NULL,
    quiz_id TEXT NOT NULL,
    xp INTEGER NOT NULL CHECK(xp>=0),
    PRIMARY KEY(account,quiz_id),
    FOREIGN KEY(account,quiz_id) REFERENCES quiz_results(account,quiz_id) ON DELETE CASCADE
);
CREATE VIEW IF NOT EXISTS effective_quiz_results AS
SELECT q.account,q.quiz_id,q.topic,q.level,q.score,q.total,COALESCE(a.xp,q.xp) AS xp,q.completed_at,q.rowid AS rowid
FROM quiz_results q LEFT JOIN quiz_xp_awards a ON q.account=a.account AND q.quiz_id=a.quiz_id;
