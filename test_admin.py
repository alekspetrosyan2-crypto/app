"""HTTP-level access control, migration and session-revocation regression tests."""
import json, sqlite3, tempfile, threading, unittest
from pathlib import Path
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from unittest.mock import patch
from contextlib import closing
import auth, server, manage_admin

class AdminTest(unittest.TestCase):
    def test_access(self):
        with tempfile.TemporaryDirectory() as td,patch.object(auth,'DB',Path(td)/'test.sqlite3'):
            # Simulate old schema and an old account before the migration.
            with sqlite3.connect(auth.DB) as c:
                c.execute('CREATE TABLE accounts(key TEXT PRIMARY KEY,name TEXT NOT NULL,salt BLOB NOT NULL,digest BLOB NOT NULL,email TEXT,birth_date TEXT)')
                salt=b'legacy-account-salt'
                c.execute('INSERT INTO accounts VALUES(?,?,?,?,?,?)',('legacy','Legacy',salt,auth.digest('test-password',salt),'old@example.test',None))
            with closing(auth.db()) as c:
                self.assertEqual(c.execute('SELECT role,disabled,created_at FROM accounts').fetchone(),('user',0,None))
            app=ThreadingHTTPServer(('127.0.0.1',0),server.Handler)
            thread=threading.Thread(target=app.serve_forever,daemon=True);thread.start()
            def request(method,path,body=None,cookie=None,origin=None):
                c=HTTPConnection('127.0.0.1',app.server_port,timeout=5)
                headers={'Content-Type':'application/json'}
                if cookie:headers['Cookie']=cookie
                if origin:headers['Origin']=origin
                c.request(method,path,body=json.dumps(body or {}) if method=='POST' else None,headers=headers)
                r=c.getresponse();status=r.status;raw=r.read();token=r.getheader('Set-Cookie');ctype=r.getheader('Content-Type');c.close()
                return status,raw,(token.split(';',1)[0] if token else None),ctype
            def post(path,data=None,cookie=None,origin=None):
                status,raw,session,_=request('POST',path,data,cookie,origin)
                return status,json.loads(raw),session
            def register(name,**extra):
                return post('/api/auth/register',dict(username=name,email=name+'@example.test',password='test-password',**extra))
            try:
                owner=register('Owner')
                ordinary=register('Ordinary',role='admin',disabled=False)
                self.assertEqual(ordinary[1]['role'],'user')
                user=ordinary[2]
                self.assertEqual(post('/api/auth/session',cookie=user)[1]['role'],'user')
                for path in ('/admin','/admin.html','/admin/','/admin.js','/admin.css'):
                    self.assertEqual(request('GET',path)[0],401,path)
                    self.assertEqual(request('GET',path,cookie=user)[0],403,path)
                    self.assertEqual(request('HEAD',path,cookie=user)[0],403,path)
                for path in server.ADMIN_API:
                    self.assertEqual(post(path)[0],401,path)
                    self.assertEqual(post(path,{'key':'owner','disabled':True,'role':'admin'},cookie=user)[0],403,path)
                # Promotion only via database/CLI side, never client fields.
                with patch('sys.argv',['manage_admin.py','grant','Owner']):manage_admin.main()
                self.assertEqual(request('GET','/admin',cookie=owner[2])[0],401)
                status,data,admin=post('/api/auth/login',{'username':'Owner','password':'test-password'})
                self.assertEqual(data['role'],'admin')
                for path in ('/admin','/admin.html','/admin/','/admin.js','/admin.css'):
                    self.assertEqual(request('GET',path,cookie=admin)[0],200,path)
                data=post('/api/admin/users',cookie=admin)[1]
                self.assertEqual(data['total'],3);self.assertEqual(data['stats']['admins'],1)
                self.assertEqual(post('/api/admin/users',{'search':'Ordinary'},admin)[1]['total'],1)
                record=post('/api/admin/detail',{'key':'ordinary'},admin)[1]
                for forbidden in ('password','digest','salt','token_hash','sessions'):
                    self.assertNotIn(forbidden,json.dumps(record))
                    self.assertNotIn(forbidden,json.dumps(data))
                self.assertTrue(record['user']['created_at'])
                self.assertEqual(post('/api/admin/status',{'key':'owner','disabled':True},admin)[0],403)
                self.assertEqual(post('/api/admin/status',{'key':'ordinary','disabled':True},admin,origin='https://foreign.example')[0],403)
                self.assertEqual(post('/api/admin/status',{'key':'ordinary','disabled':True},admin)[0],200)
                self.assertIsNone(post('/api/auth/session',cookie=user)[1]['user'])
                self.assertEqual(post('/api/profile/get',cookie=user)[0],401)
                self.assertEqual(post('/api/auth/login',{'username':'Ordinary','password':'test-password'})[0],401)
                self.assertEqual(post('/api/admin/status',{'key':'ordinary','disabled':False},admin)[0],200)
                self.assertEqual(post('/api/auth/login',{'username':'Ordinary','password':'test-password'})[0],200)
                self.assertEqual(len(post('/api/admin/audit',cookie=admin)[1]['events']),4)
                with closing(auth.db()) as c:
                    c.execute("UPDATE accounts SET role='user' WHERE key='owner'");c.commit()
                self.assertEqual(post('/api/admin/users',cookie=admin)[0],403)
                self.assertEqual(request('GET','/admin',cookie=admin)[0],403)
            finally:app.shutdown();app.server_close();thread.join()
if __name__=='__main__':unittest.main()
