import json, threading, unittest, os, tempfile, re
from pathlib import Path
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from unittest.mock import patch, MagicMock
import server, auth
from urllib.error import HTTPError

class LocalTest(unittest.TestCase):
    def test_server(self):
        self.assertEqual(server.validate_selection({"topic":"Python","level":"easy","lang":"pt","count":1})[2],"pt")
        app=ThreadingHTTPServer(('127.0.0.1',0),server.Handler)
        t=threading.Thread(target=app.serve_forever,daemon=True); t.start()
        q={'q':'What is result?','options':['5','7','1','3'],'a':'5','explanation':'The condition is true.','concept':'conditions','code':'x = 3\nif x > 1:\n    result = x + 2\nelse:\n    result = 1'}
        expected={**q,'q':q['q']+'\n'+q['code'],'prompt':q['q']}
        expected['id']=server.bank_store.qid('Python','easy','en',expected['q'])
        cookie=None
        mock=MagicMock()
        mock.status=200
        mock.read.return_value=json.dumps({'candidates':[{'content':{'parts':[{'text':json.dumps([q])}]}}]}).encode()
        def request(method,path,body=None):
            c=HTTPConnection('127.0.0.1',app.server_port,timeout=5)
            c.request(method,path,body=json.dumps(body) if body is not None else None,headers={'Content-Type':'application/json',**({'Cookie':cookie} if cookie else {})})
            r=c.getresponse(); status=r.status; raw=r.read(); c.close(); return status,raw
        try:
            for path in ['/','/style.css','/script.js','/questions.js','/bank-index.js']:
                self.assertEqual(request('GET',path)[0],200)
            status, html=request('GET','/')
            self.assertEqual(status,200)
            # Check the actual HTML's asset references via HTTP, not only local disk reads.
            assets=re.findall(r'<(?:script|link)\b[^>]*?\b(?:src|href)="([^"]+)"',html.decode('utf-8'),re.I)
            self.assertIn('bank-index.js?v=26',assets)
            for asset in assets:
                if asset.startswith(('http://','https://','//')): continue
                status,body=request('GET','/'+asset.lstrip('/'))
                self.assertEqual(status,200,asset)
                self.assertTrue(body,asset)
            for image in ['elliot.webp','darlene.webp']:
                status,body=request('GET','/'+image)
                self.assertEqual(status,200)
                self.assertEqual(body[:4],b'RIFF')
                self.assertEqual(body[8:12],b'WEBP')
            for path in ['/.env','/server.py','/topics.json','/../.env','/%2eenv','/schema.sql','/accounts.sqlite3','/profile_store.py']:
                self.assertEqual(request('GET',path)[0],404)
            with tempfile.TemporaryDirectory() as folder, patch.object(server,'CACHE_DB',Path(folder)/'cache.sqlite3'),patch.object(auth,'DB',Path(folder)/'accounts.sqlite3'), patch.dict(os.environ,{'GEMINI_API_KEY':'mock-key'}), patch.object(server,'urlopen') as opener:
                opener.return_value.__enter__.return_value=mock
                self.assertEqual(request('POST','/api/questions',{'topic':'Python','level':'easy','lang':'en','count':1})[0],401)
                status,_,token=auth.process('/api/auth/register',{'username':'AIAdmin','email':'ai@example.test','password':'test-password'}, {})
                with auth.db() as c:c.execute("UPDATE accounts SET role='admin' WHERE key='aiadmin'")
                cookie=token.split(';',1)[0]

                status,data=request('POST','/api/questions',{'topic':'Python','level':'easy','lang':'en','count':1})
                self.assertEqual(status,200);self.assertEqual(json.loads(data)['questions'],[expected])
                self.assertEqual(opener.call_args.args[0].get_header('X-goog-api-key'),'mock-key')
                status,data=request('POST','/api/questions',{'topic':'Python','level':'easy','lang':'en','count':1})
                self.assertEqual(status,200);self.assertEqual(json.loads(data)['source'],'cache')
                self.assertEqual(opener.call_count,1)
                status,data=request('POST','/api/questions',{'topic':'Python','level':'easy','lang':'en','count':1,'test':True})
                self.assertEqual(status,200);self.assertEqual(json.loads(data)['source'],'ai')
                self.assertEqual(opener.call_count,2)
                self.assertEqual(request('GET','/questions-cache.sqlite3')[0],404)
                status,data=request('POST','/api/cache',{'topic':'Python','level':'easy','lang':'en'})
                self.assertEqual(status,200);self.assertEqual(json.loads(data)['questions'],[expected])
                self.assertEqual(opener.call_count,2)
                self.assertEqual(request('POST','/api/questions',{'topic':'Python','level':'easy','lang':'en','count':251})[0],400)
                context=MagicMock()
                context.__enter__.return_value=mock
                opener.side_effect=[HTTPError('https://example.invalid',503,'Unavailable',{},None),context]
                with patch.dict(os.environ,{'GEMINI_MODEL':'primary','GEMINI_FALLBACK_MODEL':'fallback'}):
                    status,data=request('POST','/api/questions',{'topic':'Python','level':'easy','lang':'en','count':1,'test':True})
                    self.assertEqual(status,200)
                    self.assertEqual(json.loads(data)['model'],'fallback')
                    self.assertIn('/fallback:generateContent',opener.call_args.args[0].full_url)

        finally:
            app.shutdown();app.server_close();t.join()
if __name__=='__main__': unittest.main()
