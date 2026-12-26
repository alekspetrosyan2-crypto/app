"""Local administration. Every action checks the live role using the authenticated session."""
from contextlib import closing
import auth

def permission(headers):
    info=auth.session_info(headers)
    if not info:return 401
    return 200 if info['role']=='admin' else 403

def process(path,data,headers):
    with closing(auth.db()) as c:
        # Recheck permissions and mutate state in one transaction.
        c.execute('BEGIN IMMEDIATE' if path in ('/api/admin/status','/api/admin/detail') else 'BEGIN')
        info=auth.session_info(headers,c)
        if not info:return 401,{'error':'Authentication required'}
        if info['role']!='admin':return 403,{'error':'Forbidden'}
        if path=='/api/admin/users':
            search=data.get('search','');page=data.get('page',0)
            if not isinstance(search,str) or len(search)>100 or type(page) is not int or not 0<=page<=100000:raise ValueError('Invalid search')
            needle=search.strip().casefold()
            where="WHERE instr(lower(a.name),?)>0 OR instr(lower(COALESCE(a.email,'')),?)>0" if needle else ''
            args=(needle,needle) if needle else ()
            total=c.execute('SELECT COUNT(*) FROM accounts a '+where,args).fetchone()[0]
            rows=c.execute('''SELECT a.key,a.name,a.email,a.role,a.disabled,a.created_at,a.last_login,
              COALESCE((SELECT SUM(xp) FROM effective_quiz_results q WHERE q.account=a.key),0),
              (SELECT COUNT(*) FROM effective_quiz_results q WHERE q.account=a.key)
              FROM accounts a '''+where+' ORDER BY a.created_at DESC,a.key LIMIT 50 OFFSET ?',(*args,page*50)).fetchall()
            users=[dict(zip(('key','name','email','role','disabled','created_at','last_login','xp','tests'),r)) for r in rows]
            stats=c.execute("SELECT COUNT(*),COALESCE(SUM(disabled),0),COALESCE(SUM(role='admin'),0) FROM accounts").fetchone()
            quizzes=c.execute('SELECT COUNT(*) FROM effective_quiz_results').fetchone()[0]
            return 200,{'users':users,'total':total,'page':page,'stats':dict(zip(('accounts','blocked','admins','quizzes'),(*stats,quizzes))),'admin':info['user']}
        if path=='/api/admin/reports':
            rows=c.execute('SELECT account,topic,question_id,reason,created_at FROM question_reports ORDER BY id DESC LIMIT 100').fetchall()
            return 200,{'reports':[dict(zip(('account','topic','id','reason','date'),r)) for r in rows]}
        if path=='/api/admin/audit':
            rows=c.execute('SELECT actor,target,action,created_at FROM admin_audit ORDER BY id DESC LIMIT 100').fetchall()
            return 200,{'events':[dict(zip(('actor','target','action','created_at'),r)) for r in rows]}
        key=data.get('key')
        if not isinstance(key,str) or len(key)>64:raise ValueError('Invalid user')
        account=c.execute('SELECT key,name,email,birth_date,role,disabled,created_at,last_login FROM accounts WHERE key=?',(key,)).fetchone()
        if not account:return 404,{'error':'User not found'}
        if path=='/api/admin/detail':
            profile=c.execute('SELECT display_name,bio,focus,avatar FROM profiles WHERE account=?',(key,)).fetchone()
            p=dict(zip(('display_name','bio','focus','avatar'),profile)) if profile else {}
            # Do not include uploaded photos, password hashes, salts, or sessions in administration responses.
            if p.get('avatar') not in ('preset:elliot','preset:darlene'):p.pop('avatar',None)
            q=c.execute('SELECT topic,level,score,total,xp,completed_at FROM effective_quiz_results WHERE account=? ORDER BY completed_at DESC LIMIT 100',(key,)).fetchall()
            c.execute('INSERT INTO admin_audit(actor,target,action,created_at) VALUES(?,?,?,?)',(info['key'],key,'view-details',auth.now()));c.commit()
            return 200,{'user':dict(zip(('key','name','email','birth_date','role','disabled','created_at','last_login'),account)), 'profile':p,'results':[dict(zip(('topic','level','score','total','xp','date'),r)) for r in q]}
        if path=='/api/admin/status':
            disabled=data.get('disabled')
            if type(disabled) is not bool:raise ValueError('Invalid status')
            if key==info['key'] or account[4]=='admin':return 403,{'error':'Admin accounts cannot be blocked here'}
            c.execute('UPDATE accounts SET disabled=? WHERE key=?',(int(disabled),key))
            if disabled:c.execute('DELETE FROM sessions WHERE account=?',(key,))
            c.execute('INSERT INTO admin_audit(actor,target,action,created_at) VALUES(?,?,?,?)',(info['key'],key,'block' if disabled else 'unblock',auth.now()))
            c.commit()
            return 200,{'ok':True}
        return 404,{'error':'Not found'}
