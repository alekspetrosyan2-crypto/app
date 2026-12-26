import unittest, json, os, tempfile
from pathlib import Path
from unittest.mock import patch, MagicMock
import server

class CurriculumAI(unittest.TestCase):
    def setUp(self):
        self.data={'topic':'Python','level':'easy','lang':'en','count':3}
    def mock(self,rows):
        mock=MagicMock()
        mock.status=200
        mock.read.return_value=json.dumps({'candidates':[{'content':{'parts':[{'text':json.dumps(rows)}]}}]}).encode()
        return mock
    def q(self,concept,code,answer='5'):
        return {'q':'What is the final value?', 'code':code, 'concept':concept,'options':['5','6','7','8'],'a':answer,'explanation':'The selected expression gives this value.'}
    def test_rotating_prompt_and_order(self):
        branch=self.q('conditions','x=3\nif x>1:\n    result=x+2\nelse:\n    result=0')
        loop=self.q('loops','result=0\nfor i in range(5):\n    result+=1')
        fn=self.q('functions','def f(x):\n    return x+2\nresult=f(3)')
        with patch.dict(os.environ,{'GEMINI_API_KEY':'mock'}),patch.object(server,'urlopen') as op:
            op.return_value.__enter__.return_value=self.mock([fn,branch,loop])
            items=server.generate(self.data)
            self.assertEqual([q['concept'] for q in items],['conditions','loops','functions'])
            payload=json.loads(op.call_args.args[0].data)
            self.assertIn('Manually trace',payload['contents'][0]['parts'][0]['text'])
            self.assertIn('if/elif/else',payload['contents'][0]['parts'][0]['text'])
            self.assertIn('result=x+2',items[0]['q'])
        self.assertEqual(server.focus_plan('Python','easy',2,['a','b','c']),['variables-types','data-structures'])
        self.assertNotIn('loops',server.focus_plan('HTML','hard',8,[]))
        self.assertEqual(server.focus_plan('AWS','easy',10,[]),[])
    def test_reject_print_trivia(self):
        with patch.dict(os.environ,{'GEMINI_API_KEY':'mock'}),patch.object(server,'urlopen') as op:
            op.return_value.__enter__.return_value=self.mock([self.q('conditions','print(5)')])
            with self.assertRaisesRegex(ValueError,'no valid questions'):
                server.generate({**self.data,'count':1})
    def test_no_old_cache(self):
        with tempfile.TemporaryDirectory() as td,patch.object(server,'CACHE_DB',Path(td)/'cache.sqlite3'):
            with server.open_cache() as conn:
                conn.execute('CREATE TABLE questions (topic,level,lang,qkey,payload)')
                conn.execute('INSERT INTO questions VALUES (?,?,?,?,?)',('Python','easy','en','old','{}'))
            self.assertEqual(server.read_saved(self.data),[])

if __name__=='__main__':unittest.main()
