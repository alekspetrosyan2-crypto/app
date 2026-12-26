"""Authenticated profile and quiz history storage. No account selection from request bodies."""
import base64
import binascii
import json
import re,hmac
from datetime import datetime, timezone
from pathlib import Path
from contextlib import closing
import auth

TOPICS=set(json.loads((Path(__file__).resolve().parent/'topics.json').read_text(encoding='utf-8')))
FOCUS={'','Programming','Operating Systems','Cybersecurity','DevOps','Security Analyst','Cloud'}

def now():
    return datetime.now().astimezone().isoformat(timespec='seconds')

def make_profile(c,key,name):
    r=c.execute('SELECT display_name,bio,focus,avatar FROM profiles WHERE account=?',(key,)).fetchone()
    p=dict(zip(('name','bio','focus','avatar'),r)) if r else {'name':name,'bio':'','focus':'','avatar':''}
    xp,tests,correct,answered,perfect,best=c.execute(
        '''SELECT COALESCE(SUM(xp),0),COUNT(*),COALESCE(SUM(score),0),COALESCE(SUM(total),0),
        COALESCE(SUM(score=total),0),COALESCE(MAX(score),0) FROM effective_quiz_results WHERE account=?''',(key,)).fetchone()
    p.update(xp=xp,tests=tests,correct=correct,answered=answered,perfect=perfect,best=best)
    p['days']=[r[0] for r in c.execute('SELECT DISTINCT substr(completed_at,1,10) FROM effective_quiz_results WHERE account=?',(key,))]
    p['topics']={r[0]:{'tests':r[1],'correct':r[2],'answered':r[3]} for r in c.execute(
        'SELECT topic,COUNT(*),SUM(score),SUM(total) FROM effective_quiz_results WHERE account=? GROUP BY topic',(key,))}
    p['history']=[dict(zip(('topic','level','score','total','xp','date'),row)) for row in c.execute(
        'SELECT topic,level,score,total,xp,completed_at FROM effective_quiz_results WHERE account=? ORDER BY completed_at DESC,rowid DESC LIMIT 100',(key,))]
    return p

def profile_fields(data):
    name,bio,focus,avatar=(data.get(k,'') for k in ('name','bio','focus','avatar'))
    if not all(isinstance(x,str) for x in (name,bio,focus,avatar)):raise ValueError('invalid_profile')
    name=name.strip();bio=bio.strip()
    if not 1<=len(name)<=40 or len(bio)>180 or focus not in FOCUS:raise ValueError('invalid_profile')
    if avatar and avatar not in ('preset:elliot','preset:darlene'):
        # The UI converts images to small JPEGs. Accept only that inert image type.
        prefix='data:image/jpeg;base64,'
        if not avatar.startswith(prefix) or len(avatar)>350000:raise ValueError('invalid_avatar')
        try:raw=base64.b64decode(avatar[len(prefix):],validate=True)
        except (ValueError,binascii.Error):raise ValueError('invalid_avatar')
        if not raw.startswith(b'\xff\xd8') or not raw.endswith(b'\xff\xd9'):raise ValueError('invalid_avatar')
    return name,bio,focus,avatar

def save_fields(c,key,fields):
    c.execute('''INSERT INTO profiles(account,display_name,bio,focus,avatar,updated_at)
        VALUES(?,?,?,?,?,?) ON CONFLICT(account) DO UPDATE SET display_name=excluded.display_name,
        bio=excluded.bio,focus=excluded.focus,avatar=excluded.avatar,updated_at=excluded.updated_at''',(key,*fields,now()))

def quiz_fields(data):
    topic,level,score,total=(data.get(k) for k in ('topic','level','score','total'))
    if not isinstance(topic,str) or topic not in TOPICS or level not in ('easy','medium','hard') or type(score) is not int or type(total) is not int or not 1<=total<=1000000 or not 0<=score<=total:
        raise ValueError('invalid_quiz')
    return topic,level,score,total,20+10*score

def process(path,data,headers,verified=None):
    with closing(auth.db()) as c:
        # Serialize migration and writes so two requests cannot import the same history.
        c.execute('BEGIN IMMEDIATE')
        info=auth.session_info(headers,c)
        if not info:return 401,{'error':'login_required'}
        name,key=info['user'],info['key']
        if path=='/api/profile/export':
            account=c.execute('SELECT name,email,birth_date,role,created_at,last_login FROM accounts WHERE key=?',(key,)).fetchone()
            fields=('username','email','birth_date','role','created_at','last_login')
            history=[dict(zip(('topic','level','score','total','xp','date'),r)) for r in c.execute('SELECT topic,level,score,total,xp,completed_at FROM effective_quiz_results WHERE account=? ORDER BY completed_at',(key,))]
            return 200,{'account':dict(zip(fields,account)),'profile':make_profile(c,key,name),'quiz_history':history,'question_reports':[dict(zip(('topic','question_id','reason','created_at'),r)) for r in c.execute('SELECT topic,question_id,reason,created_at FROM question_reports WHERE account=?',(key,))]}
        elif path=='/api/profile/delete':
            if info['role']=='admin':return 403,{'error':'admin_delete_forbidden'}
            password=data.get('password')
            if data.get('confirm')!='DELETE' or not isinstance(password,str) or not 8<=len(password)<=128:
                raise ValueError('invalid_credentials')
            salt,digest=c.execute('SELECT salt,digest FROM accounts WHERE key=?',(key,)).fetchone()
            if not hmac.compare_digest(auth.digest(password,salt),digest):return 401,{'error':'wrong_credentials'}
            # Preserve only aggregate daily quota so deletion cannot refund paid requests.
            for day,requests in c.execute('SELECT day,requests FROM ai_usage WHERE account=?',(key,)).fetchall():
                c.execute("INSERT INTO ai_usage VALUES(?, '!deleted-account', ?) ON CONFLICT(day,account) DO UPDATE SET requests=requests+excluded.requests",(day,requests))
            c.execute('DELETE FROM ai_usage WHERE account=?',(key,))
            c.execute('DELETE FROM question_reports WHERE account=?',(key,))
            c.execute("UPDATE admin_audit SET actor='!deleted-account' WHERE actor=?",(key,))
            c.execute("UPDATE admin_audit SET target='!deleted-account' WHERE target=?",(key,))
            c.execute('DELETE FROM accounts WHERE key=?',(key,));c.commit()
            return 200,{'deleted':True},'cos_session=; Path=/; HttpOnly; SameSite=Strict; Max-Age=0'+auth.security.cookie_flags()
        elif path=='/api/profile/save':
            save_fields(c,key,profile_fields(data))
        elif path=='/api/profile/quiz':
            qid=data.get('quiz_id')
            if not isinstance(qid,str) or not re.fullmatch(r'[a-zA-Z0-9-]{16,80}',qid):raise ValueError('invalid_quiz')
            if verified is None:raise ValueError('Valid question answers required.')
            fields,correct_ids=verified
            # Repeated submission of the same quiz ID must be idempotent.
            first=not c.execute('SELECT 1 FROM quiz_results WHERE account=? LIMIT 1',(key,)).fetchone()
            inserted=c.execute('INSERT OR IGNORE INTO quiz_results VALUES(?,?,?,?,?,?,?,?)',(key,qid,*fields,now())).rowcount
            if inserted:
                newly_correct=sum(c.execute('INSERT OR IGNORE INTO question_credits VALUES(?,?)',(key,question_id)).rowcount for question_id in correct_ids)
                earned=10*newly_correct+(20 if first and newly_correct else 0)
                c.execute('INSERT INTO quiz_xp_awards VALUES(?,?,?)',(key,qid,earned))
        elif path=='/api/profile/import':
            # One-time import of up to 100 records from this same authenticated username.
            if not c.execute('SELECT 1 FROM profiles WHERE account=?',(key,)).fetchone() and not c.execute('SELECT 1 FROM effective_quiz_results WHERE account=?',(key,)).fetchone():
                save_fields(c,key,profile_fields(data))
                history=data.get('history',[])
                if not isinstance(history,list):raise ValueError('invalid_profile')
                # Previous browser-provided history is unverified and is not imported into XP.
            else:
                return 409,{'error':'profile_exists'}
        result=make_profile(c,key,name);c.commit()
        return 200,{'profile':result}
