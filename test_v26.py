"""Local, isolated HTTP tests for the latest audit findings."""
import base64, hashlib, hmac, json, os, struct, tempfile, threading, time, unittest
from contextlib import closing
from pathlib import Path
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from unittest.mock import patch
import auth, bank_store, security, server

class Regression(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        for p in (patch.object(auth,'DB',Path(self.temp.name)/'account.sqlite3'),patch.object(server,'CACHE_DB',Path(self.temp.name)/'cache.sqlite3'),patch.object(security,'_windows',{}),patch.dict(os.environ,{'CODEANDOS_ENV':'local','CODEANDOS_TRUST_LOOPBACK_PROXY':'0'})):
            p.start();self.addCleanup(p.stop)
        self.app=ThreadingHTTPServer(('127.0.0.1',0),server.Handler)
        self.thread=threading.Thread(target=self.app.serve_forever,daemon=True);self.thread.start()
        self.addCleanup(self.stop)
    def stop(self):
        self.app.shutdown();self.app.server_close();self.thread.join()
    def req(self,path,data=None,cookie=None,ip=None,prod=False,origin=True):
        h={'Content-Type':'application/json'}
        if prod:
            h['Host']='learn.example.test'
            if origin:h['Origin']='https://learn.example.test'
        if ip:h['X-Forwarded-For']=ip
        if cookie:h['Cookie']=cookie
        with closing(HTTPConnection('127.0.0.1',self.app.server_port,timeout=10)) as c:
            c.request('POST',path,json.dumps(data or {}),h)
            r=c.getresponse()
            return r.status,json.loads(r.read()),dict(r.getheaders())
    def register(self,**kwargs):
        status,_,h=self.req('/api/auth/register',{'username':'Learner','email':'learner@example.test','password':'good-password'},**kwargs)
        self.assertEqual(status,200)
        return h['Set-Cookie'].split(';')[0],h
    def test_xp_replay_and_overlap(self):
        cookie,_=self.register()
        q=bank_store.get_bank('Python','en')['easy'][:3]
        def submit(indices,quiz_id):
            data={'topic':'Python','level':'easy','lang':'en','quiz_id':quiz_id,'score':999,'answers':[{'id':q[i]['id'],'answer':q[i]['a']} for i in indices]}
            s,b,_=self.req('/api/profile/quiz',data,cookie)
            self.assertEqual(s,200)
            return b['profile']
        self.assertEqual(submit([0,1],'quiz-first-00000001')['xp'],40)
        p=submit([1,0],'quiz-replayed-00002')
        self.assertEqual(p['xp'],40);self.assertEqual(p['tests'],2)
        self.assertEqual(submit([1,2],'quiz-overlap-000003')['xp'],50)
        self.assertEqual(submit([1,2],'quiz-overlap-000003')['tests'],3)
        with closing(auth.db()) as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM question_credits').fetchone()[0],3)
            self.assertEqual(db.execute('SELECT SUM(xp) FROM effective_quiz_results').fetchone()[0],50)
    def test_proxy_lockout_and_secure_cookie(self):
        with patch.dict(os.environ,{'CODEANDOS_ENV':'production','CODEANDOS_TRUST_LOOPBACK_PROXY':'1','CODEANDOS_ALLOWED_HOSTS':'learn.example.test'}):
            cookie,h=self.register(ip='198.51.100.11',prod=True)
            self.assertIn('Secure',h['Set-Cookie']);self.assertIn('HttpOnly',h['Set-Cookie'])
            self.assertIn('max-age=',h['Strict-Transport-Security'])
            self.assertEqual(self.req('/api/auth/session',cookie=cookie,ip='198.51.100.11',prod=True,origin=False)[0],403)
            bad={'username':'Learner','password':'bad-password'}
            for _ in range(8):self.assertEqual(self.req('/api/auth/login',bad,ip='198.51.100.20',prod=True)[0],401)
            self.assertEqual(self.req('/api/auth/login',bad,ip='198.51.100.20',prod=True)[0],429)
            self.assertEqual(self.req('/api/auth/login',{**bad,'password':'good-password'},ip='198.51.100.21',prod=True)[0],200)
            self.assertEqual(self.req('/api/auth/session',ip='198.51.100.11, 192.0.2.1',prod=True)[0],400)
            self.assertEqual(security.client_ip('192.0.2.3',{'X-Forwarded-For':'198.51.100.99'}),'192.0.2.3')
        self.assertEqual(security.client_ip('127.0.0.1',{'X-Forwarded-For':'198.51.100.99'}),'127.0.0.1')
    def test_production_admin_totp(self):
        with patch.dict(os.environ,{'CODEANDOS_ENV':'production','CODEANDOS_TRUST_LOOPBACK_PROXY':'1','CODEANDOS_ALLOWED_HOSTS':'learn.example.test'}):
            _,_=self.register(ip='198.51.100.11',prod=True)
            key=b'12345678901234567890';secret=base64.b32encode(key).decode()
            with closing(auth.db()) as c:
                c.execute("UPDATE accounts SET role='admin',totp_secret=? WHERE key='learner'",(secret,));c.commit()
            data={'username':'Learner','password':'good-password'}
            self.assertEqual(self.req('/api/auth/login',data,ip='198.51.100.11',prod=True)[1]['error'],'otp_required')
            raw=hmac.new(key,struct.pack('>Q',int(time.time())//30),hashlib.sha1).digest()
            offset=raw[-1]&15
            data['otp']=f'{(int.from_bytes(raw[offset:offset+4],"big")&0x7fffffff)%1000000:06d}'
            self.assertEqual(self.req('/api/auth/login',data,ip='198.51.100.11',prod=True)[0],200)
            self.assertEqual(self.req('/api/auth/login',data,ip='198.51.100.11',prod=True)[1]['error'],'otp_required')
    def test_privacy_export_delete(self):
        cookie,_=self.register()
        self.assertEqual(self.req('/api/profile/export')[0],401)
        s,b,_=self.req('/api/profile/export',cookie=cookie)
        self.assertEqual(s,200);self.assertEqual(b['account']['username'],'Learner')
        self.assertNotIn('digest',b['account']);self.assertNotIn('totp_secret',b['account'])
        self.assertEqual(self.req('/api/profile/delete',{'password':'wrong-password','confirm':'DELETE'},cookie)[0],401)
        self.assertEqual(self.req('/api/profile/delete',{'password':'good-password','confirm':'DELETE'},cookie)[0],200)
        self.assertEqual(self.req('/api/profile/export',cookie=cookie)[0],401)
        with closing(auth.db()) as c:self.assertEqual(c.execute('SELECT COUNT(*) FROM accounts').fetchone()[0],0)
    def test_ai_lock_released_before_response(self):
        cookie,_=self.register()
        body={'topic':'Python','level':'easy','lang':'en','count':1}
        original=server.Handler.reply
        def checked(handler,status,result,cookie=None):
            if handler.path=='/api/questions':
                self.assertFalse(server.AI_LOCK.locked(),'AI lock must be released before HTTP response')
            return original(handler,status,result,cookie)
        with patch.object(server.Handler,'reply',checked),patch.object(server,'cached_or_generate',return_value={'questions':[],'source':'mock'}):
            self.assertEqual(self.req('/api/questions',body,cookie)[0],200)
            self.assertEqual(self.req('/api/questions',body,cookie)[0],200)
        with patch.object(server.Handler,'reply',checked),patch.object(server,'cached_or_generate',side_effect=ValueError('mock failure')):
            self.assertEqual(self.req('/api/questions',body,cookie)[0],400)
            self.assertFalse(server.AI_LOCK.locked())
