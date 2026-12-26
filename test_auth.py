import json, tempfile, threading, unittest, sqlite3
from pathlib import Path
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from unittest.mock import patch
import server, auth, bank_store, security

class AuthTest(unittest.TestCase):
    def test_v11_migration_and_large_quizzes(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(auth,'DB',Path(folder)/'accounts.sqlite3'):
            schema=Path(__file__).with_name('schema.sql').read_text().replace('total BETWEEN 1 AND 1000000','total BETWEEN 1 AND 500')
            with sqlite3.connect(auth.DB) as c:
                c.executescript(schema)
                c.execute("INSERT INTO accounts(key,name,salt,digest) VALUES('alex','Alex',x'00',x'00')")
                c.execute("INSERT INTO quiz_results VALUES('alex','old-quiz','Linux','easy',9,10,110,'2026-01-01')")
            c=auth.db()
            try:
                self.assertEqual(c.execute("SELECT score,total FROM quiz_results WHERE quiz_id='old-quiz'").fetchone(),(9,10))
                c.execute("INSERT INTO quiz_results VALUES('alex','new-quiz','AWS','easy',750,800,7520,'2026-01-02')")
                c.commit()
                self.assertEqual(c.execute('SELECT COUNT(*) FROM quiz_results').fetchone()[0],2)
                self.assertEqual(c.execute('PRAGMA foreign_key_check').fetchall(),[])
                import profile_store
                self.assertEqual(profile_store.quiz_fields({'topic':'AWS','level':'easy','score':750,'total':800})[3],800)
            finally:c.close()
    def test_avatar_registration_and_edit(self):
        import profile_store
        with tempfile.TemporaryDirectory() as folder,patch.object(auth,'DB',Path(folder)/'accounts.sqlite3'):
            base={'password':'test-password-123','email':'test@example.com','username':'TestAvatar'}
            for label,choice in [('Elliot','elliot'),('Darlene','darlene')]:
                data={**base,'username':label,'email':choice+'@example.com','avatar_preset':choice}
                status,body,cookie=auth.process('/api/auth/register',data,{})
                self.assertEqual(status,200)
                headers={'Cookie':cookie.split(';',1)[0]}
                self.assertEqual(profile_store.process('/api/profile/get',{},headers)[1]['profile']['avatar'],'preset:'+choice)
                # Saved avatar survives a subsequent login.
                _,_,fresh=auth.process('/api/auth/login',data,{})
                self.assertEqual(profile_store.process('/api/profile/get',{}, {'Cookie':fresh.split(';',1)[0]})[1]['profile']['avatar'],'preset:'+choice)
                s,p=profile_store.process('/api/profile/save',{'name':label,'avatar':'preset:darlene','focus':'','bio':''},headers)
                self.assertEqual(p['profile']['avatar'],'preset:darlene')
            self.assertEqual(auth.process('/api/auth/register',{**base,'avatar_preset':'https://bad.example/avatar'}, {})[0],400)
            with self.assertRaises(ValueError):profile_store.profile_fields({'name':'Test','avatar':'preset:other'})
    def test_accounts(self):
        app=ThreadingHTTPServer(('127.0.0.1',0),server.Handler)
        t=threading.Thread(target=app.serve_forever,daemon=True);t.start()
        def req(action,data=None,cookie=None):
            c=HTTPConnection('127.0.0.1',app.server_port,timeout=5)
            headers={'Content-Type':'application/json'}
            if cookie:headers['Cookie']=cookie
            c.request('POST',action if action.startswith('/') else '/api/auth/'+action,body=json.dumps(data or {}),headers=headers)
            r=c.getresponse(); out=(r.status,json.loads(r.read()),r.getheader('Set-Cookie'));c.close();return out
        try:
            with tempfile.TemporaryDirectory() as folder,patch.object(auth,'DB',Path(folder)/'accounts.sqlite3'):
                s,b,cookie=req('register',{'username':'Alex','password':'good-password-123','email':'alex@example.com','birth_date':'2005-06-15'})
                self.assertEqual(s,200);self.assertEqual(b['user'],'Alex');self.assertIn('HttpOnly',cookie)
                session=cookie.split(';',1)[0]
                self.assertEqual(req('session',cookie=session)[1]['user'],'Alex')
                self.assertEqual(req('register',{'username':'alex','password':'other-password','email':'duplicate@example.com'})[0],409)
                self.assertEqual(req('register',{'username':'OtherName','password':'other-password','confirm_password':'incorrect','email':'new@example.com'})[1]['error'],'mismatch')
                self.assertEqual(req('register',{'username':'OtherName','password':'other-password','email':'ALEX@example.com'})[1]['error'],'account_unavailable')
                self.assertEqual(req('register',{'username':'OtherName','password':'other-password','email':'new@example.com','birth_date':'2999-01-01'})[1]['error'],'invalid_birth')
                self.assertEqual(req('login',{'username':'Alex','password':'incorrect-password'})[0],401)
                self.assertEqual(req('login',{'username':'ALEX@example.com','password':'good-password-123'})[1]['user'],'Alex')
                self.assertEqual(req('logout',cookie=session)[0],200)
                self.assertIsNone(req('session',cookie=session)[1]['user'])
                self.assertEqual(req('login',{'username':'alex','password':'good-password-123'})[1]['user'],'Alex')
                # Register a second user and ensure every profile operation follows the session, not supplied username.
                _,_,cookie2=req('login',{'username':'Alex','password':'good-password-123'})
                alex=cookie2.split(';',1)[0]
                _,_,cookie3=req('register',{'username':'Other','password':'other-password-123','email':'other@example.com'})
                other=cookie3.split(';',1)[0]
                self.assertEqual(req('/api/profile/get')[0],401)
                s,p,_=req('/api/profile/save',{'name':'Alex Profile','bio':'Learning Linux','focus':'Cybersecurity','avatar':''},alex)
                self.assertEqual(s,200);self.assertEqual(p['profile']['name'],'Alex Profile')
                self.assertEqual(req('/api/profile/get',{'username':'Alex'},other)[1]['profile']['name'],'Other')
                bank=bank_store.get_bank('Python','en')['medium'][:10]
                q={'quiz_id':'test-quiz-1234567890','topic':'Python','level':'medium','lang':'en','score':1000000,'total':1000000,'answers':[{'id':r['id'],'answer':r['a'] if i<8 else next(x for x in r['options'] if x!=r['a'])} for i,r in enumerate(bank)]}
                self.assertEqual(req('/api/profile/quiz',q,alex)[1]['profile']['xp'],100)
                self.assertEqual(req('/api/profile/quiz',q,alex)[1]['profile']['tests'],1)
                self.assertEqual(req('/api/profile/quiz',{**q,'answers':[]},alex)[0],400)
                self.assertEqual(req('/api/profile/get',cookie=other)[1]['profile']['xp'],0)
                self.assertEqual(req('/api/profile/get',cookie=alex)[1]['profile']['history'][0]['score'],8)
                self.assertEqual(req('/api/profile/import',{'name':'Overwrite','history':[]},alex)[0],409)
                s,p,_=req('/api/profile/import',{'name':'Imported','history':[{'topic':'Linux','level':'hard','score':7,'total':10,'date':'2025-01-01T00:00:00+00:00'}]},other)
                self.assertEqual(s,200);self.assertEqual(p['profile']['xp'],0)
                self.assertEqual(req('/api/profile/import',{'name':'Imported','history':[]},other)[0],409)
                # New session sees the same stored profile and history.
                _,_,fresh=req('login',{'username':'Alex','password':'good-password-123'})
                self.assertEqual(req('/api/profile/get',cookie=fresh.split(';',1)[0])[1]['profile']['name'],'Alex Profile')
                with sqlite3.connect(auth.DB) as db:
                    salt,digest,email,birth=db.execute("SELECT salt,digest,email,birth_date FROM accounts WHERE key='alex'").fetchone()
                    self.assertEqual((email,birth),('alex@example.com','2005-06-15'))
                    self.assertEqual(len(salt),16);self.assertEqual(len(digest),32)
                    self.assertNotIn(b'good-password-123',auth.DB.read_bytes())
        finally:app.shutdown();app.server_close();t.join()
if __name__=='__main__':unittest.main()
