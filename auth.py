"""Private local accounts and expiring session tokens, Python standard library."""
import hashlib, hmac, re, secrets, sqlite3, time, os
import security
from contextlib import closing
from datetime import date, datetime
from pathlib import Path
from http.cookies import SimpleCookie, CookieError

DB=Path(__file__).resolve().parent/'accounts.sqlite3'
AVATAR_PRESETS={'','elliot','darlene'}
ROUNDS=600_000
TTL=7*24*3600
def db():
    c=sqlite3.connect(DB,timeout=10)
    c.execute('PRAGMA foreign_keys=ON')
    c.execute('PRAGMA journal_mode=WAL')
    c.executescript((Path(__file__).resolve().parent/'schema.sql').read_text(encoding='utf-8'))
    # Upgrade existing V4/V5 databases without deleting accounts.
    cols={r[1] for r in c.execute('PRAGMA table_info(accounts)')}
    for col,definition in {'email':'TEXT','birth_date':'TEXT','role':"TEXT NOT NULL DEFAULT 'user' CHECK(role IN ('user','admin'))",'disabled':'INTEGER NOT NULL DEFAULT 0 CHECK(disabled IN (0,1))','created_at':'TEXT','last_login':'TEXT','totp_secret':'TEXT','totp_last':'INTEGER NOT NULL DEFAULT -1'}.items():
        if col not in cols:
            try:c.execute('ALTER TABLE accounts ADD COLUMN '+col+' '+definition)
            except sqlite3.OperationalError as e:
                if 'duplicate column' not in str(e).lower():raise
    c.execute('CREATE UNIQUE INDEX IF NOT EXISTS accounts_email_unique ON accounts(email) WHERE email IS NOT NULL')
    # v20: disable previously issued OAuth-only sessions on an existing database.
    # Preserve accounts and results; no account can be linked by email or silently deleted.
    if c.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='google_accounts'").fetchone():
        c.execute('DELETE FROM sessions WHERE account IN (SELECT account FROM google_accounts)')
    if c.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='google_oauth_states'").fetchone():
        c.execute('DELETE FROM google_oauth_states')
    c.commit()
    # v12: migrate older quiz result limits in a single transaction, preserving history.
    old_sql=c.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name='quiz_results'").fetchone()[0]
    if re.search(r'total\s+BETWEEN\s+1\s+AND\s+500\b',old_sql,re.I):
        c.execute('BEGIN IMMEDIATE')
        try:
            old_sql=c.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name='quiz_results'").fetchone()[0]
            if re.search(r'total\s+BETWEEN\s+1\s+AND\s+500\b',old_sql,re.I):
                # Ensure v26 objects do not point to the renamed legacy table.
                c.execute('DROP VIEW IF EXISTS effective_quiz_results')
                c.execute('DROP TABLE IF EXISTS quiz_xp_awards')
                c.execute('ALTER TABLE quiz_results RENAME TO quiz_results_v11')
                new_sql=re.sub(r'total\s+BETWEEN\s+1\s+AND\s+500\b','total BETWEEN 1 AND 1000000',old_sql,flags=re.I)
                c.execute(new_sql)
                c.execute('INSERT INTO quiz_results SELECT * FROM quiz_results_v11')
                c.execute('DROP TABLE quiz_results_v11')
                c.execute('CREATE INDEX IF NOT EXISTS quiz_results_account_date ON quiz_results(account,completed_at DESC)')
                c.execute('CREATE TABLE quiz_xp_awards (account TEXT NOT NULL,quiz_id TEXT NOT NULL,xp INTEGER NOT NULL CHECK(xp>=0),PRIMARY KEY(account,quiz_id),FOREIGN KEY(account,quiz_id) REFERENCES quiz_results(account,quiz_id) ON DELETE CASCADE)')
                c.execute('CREATE VIEW effective_quiz_results AS SELECT q.account,q.quiz_id,q.topic,q.level,q.score,q.total,COALESCE(a.xp,q.xp) AS xp,q.completed_at,q.rowid AS rowid FROM quiz_results q LEFT JOIN quiz_xp_awards a ON q.account=a.account AND q.quiz_id=a.quiz_id')
            c.commit()
        except Exception:
            c.rollback();c.close();raise
    return c
def digest(password,salt):
    return hashlib.pbkdf2_hmac('sha256',password.encode(),salt,ROUNDS)
def token_hash(token):return hashlib.sha256(token.encode()).hexdigest()
def get_token(headers):
    try:
        cookies=SimpleCookie(headers.get('Cookie','')); return cookies['cos_session'].value if 'cos_session' in cookies else ''
    except CookieError:return ''
def session_info(headers, c=None):
    token=get_token(headers)
    if not token:return None
    if c is None:
        with closing(db()) as conn:return session_info(headers,conn)
    row=c.execute('SELECT a.key,a.name,a.role FROM sessions s JOIN accounts a ON a.key=s.account WHERE s.token_hash=? AND s.expires>? AND a.disabled=0',(token_hash(token),int(time.time()))).fetchone()
    return dict(zip(('key','user','role'),row)) if row else None
def current(headers):
    info=session_info(headers)
    return info['user'] if info else None
def now():
    return datetime.now().astimezone().isoformat(timespec='seconds')
def process(path,data,headers):
    if path=='/api/auth/session':
        info=session_info(headers)
        return 200,{'user':info['user'] if info else None,'role':info['role'] if info else None},None
    if path=='/api/auth/logout':
        token=get_token(headers)
        if token:
            with closing(db()) as c:c.execute('DELETE FROM sessions WHERE token_hash=?',(token_hash(token),));c.commit()
        return 200,{'user':None},'cos_session=; Path=/; HttpOnly; SameSite=Strict; Max-Age=0'+security.cookie_flags()
    name,password=data.get('username'),data.get('password')
    if not isinstance(name,str) or not isinstance(password,str) or not 8<=len(password)<=128:
        return 400,{'error':'invalid_credentials'},None
    name=name.strip();key=name.casefold()
    with closing(db()) as c:
        if path=='/api/auth/register':
            email=data.get('email','');birth=data.get('birth_date','')
            if 'confirm_password' in data and data['confirm_password']!=password:return 400,{'error':'mismatch'},None
            if not re.fullmatch(r'[\w.-]{3,32}',name):return 400,{'error':'invalid_credentials'},None
            if not isinstance(email,str) or len(email)>254 or not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',email.strip()):return 400,{'error':'invalid_email'},None
            email=email.strip().casefold()
            if not isinstance(birth,str):return 400,{'error':'invalid_birth'},None
            if birth:
                try:
                    d=date.fromisoformat(birth)
                    if d>date.today() or d.year<1900 or d.isoformat()!=birth:raise ValueError()
                except ValueError:return 400,{'error':'invalid_birth'},None
            avatar=data.get('avatar_preset','')
            if not isinstance(avatar,str) or avatar not in AVATAR_PRESETS:return 400,{'error':'invalid_avatar'},None
            salt=secrets.token_bytes(16)
            try:c.execute('INSERT INTO accounts(key,name,salt,digest,email,birth_date,created_at) VALUES(?,?,?,?,?,?,?)',(key,name,salt,digest(password,salt),email,birth or None,now()))
            except sqlite3.IntegrityError:
                return 409,{'error':'account_unavailable'},None
            if avatar:c.execute('INSERT INTO profiles(account,display_name,avatar,updated_at) VALUES(?,?,?,?)',(key,name,'preset:'+avatar,datetime.now().astimezone().isoformat(timespec='seconds')))
        else:
            row=c.execute('SELECT key,name,salt,digest,disabled,role,totp_secret,totp_last FROM accounts WHERE key=? OR email=?',(key,key)).fetchone()
            if not row:
                digest(password,b'\0'*16)
                return 401,{'error':'wrong_credentials'},None
            if not hmac.compare_digest(row[3],digest(password,row[2])) or row[4]:return 401,{'error':'wrong_credentials'},None
            key,name=row[0],row[1]
            c.execute('BEGIN IMMEDIATE')
            current=c.execute('SELECT salt,digest,disabled,role,totp_secret,totp_last FROM accounts WHERE key=?',(key,)).fetchone()
            if not current or current[:2]!=row[2:4] or current[2]:return 401,{'error':'wrong_credentials'},None
            if current[3]=='admin' and (current[4] or security.production()):
                counter=security.totp_counter(current[4],data.get('otp','')) if current[4] else None
                if counter is None or counter<=current[5]:return 401,{'error':'otp_required'},None
                c.execute('UPDATE accounts SET totp_last=? WHERE key=?',(counter,key))
            if c.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='google_accounts'").fetchone() and c.execute('SELECT 1 FROM google_accounts WHERE account=?',(key,)).fetchone():
                return 401,{'error':'wrong_credentials'},None
        if not c.in_transaction:c.execute('BEGIN IMMEDIATE')
        role,disabled=c.execute('SELECT role,disabled FROM accounts WHERE key=?',(key,)).fetchone()
        if disabled:return 401,{'error':'wrong_credentials'},None
        c.execute('UPDATE accounts SET last_login=? WHERE key=?',(now(),key))
        token=secrets.token_urlsafe(32)
        old=get_token(headers)
        if old:c.execute('DELETE FROM sessions WHERE token_hash=?',(token_hash(old),))
        c.execute('DELETE FROM sessions WHERE expires<=?',(int(time.time()),))
        c.execute('INSERT INTO sessions VALUES(?,?,?)',(token_hash(token),key,int(time.time())+TTL));c.commit()
    return 200,{'user':name,'role':role},f'cos_session={token}; Path=/; HttpOnly; SameSite=Strict; Max-Age={TTL}'+security.cookie_flags()
