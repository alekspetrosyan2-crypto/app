import unittest, threading, tempfile, sqlite3, hashlib, time
from pathlib import Path
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from unittest.mock import patch
from contextlib import closing
import auth,server

class LocalOnly(unittest.TestCase):
    def test_disabled_routes_and_config(self):
        app=ThreadingHTTPServer(('127.0.0.1',0),server.Handler)
        t=threading.Thread(target=app.serve_forever,daemon=True);t.start()
        try:
            for method,path in [('GET','/api/auth/google/start'),('GET','/api/auth/google/callback?code=sample'),('POST','/api/auth/google/start'),('GET','/google_oauth.py')]:
                c=HTTPConnection('127.0.0.1',app.server_port,timeout=5)
                c.request(method,path,headers={'Content-Type':'application/json'})
                r=c.getresponse()
                self.assertEqual(r.status,404)
                self.assertIsNone(r.getheader('Location'));r.read();c.close()
            c=HTTPConnection('127.0.0.1',app.server_port,timeout=5)
            c.request('GET','/');r=c.getresponse();html=r.read().decode();c.close()
            self.assertEqual(r.status,200)
            self.assertNotIn('googleLogin',html)
            self.assertIn('loginForm',html)
            self.assertNotIn('GOOGLE_CLIENT_ID',(server.ROOT/'.env.example').read_text())
        finally:app.shutdown();app.server_close();t.join()
    def test_legacy_google_session_revoked_local_account_preserved(self):
        with tempfile.TemporaryDirectory() as td,patch.object(auth,'DB',Path(td)/'accounts.sqlite3'):
            with closing(auth.db()) as db:
                for k in ('local','oauth'):
                    db.execute('INSERT INTO accounts(key,name,salt,digest,email) VALUES(?,?,?,?,?)',(k,k,b'1234',auth.digest('valid-pass',b'1234'),k+'@example.invalid'))
                    db.execute('INSERT INTO sessions VALUES(?,?,?)',(auth.token_hash(k),k,int(time.time())+3600))
                db.execute('CREATE TABLE google_accounts(subject TEXT PRIMARY KEY, account TEXT NOT NULL)')
                db.execute('INSERT INTO google_accounts VALUES(?,?)',('old-google-user','oauth'))
                db.execute('CREATE TABLE google_oauth_states(state_hash TEXT PRIMARY KEY)')
                db.execute('INSERT INTO google_oauth_states VALUES(?)',('old-state',));db.commit()
            with closing(auth.db()) as db:
                self.assertEqual(db.execute('SELECT count(*) FROM accounts').fetchone()[0],2)
                self.assertEqual(db.execute('SELECT account FROM sessions').fetchall(),[('local',)])
                self.assertEqual(db.execute('SELECT count(*) FROM google_oauth_states').fetchone()[0],0)
            self.assertEqual(auth.process('/api/auth/login',{'username':'local','password':'valid-pass'}, {})[0],200)
            self.assertEqual(auth.process('/api/auth/login',{'username':'oauth','password':'valid-pass'}, {})[0],401)
if __name__=='__main__':unittest.main()
