import unittest, tempfile, os, base64
from unittest.mock import patch
from pathlib import Path
from contextlib import closing
import auth, server, security, bank_store

class AuditTest(unittest.TestCase):
    def test_grade(self):
        q=bank_store.get_bank('Python','en')['easy'][0]
        body=dict(topic='Python',level='easy',lang='en',score=999,answers=[dict(id=q['id'],answer=q['a'])])
        self.assertEqual(server.grade_quiz(body),('Python','easy',1,1,30))
        body['answers']*=2
        with self.assertRaises(ValueError):server.grade_quiz(body)
    def test_quota(self):
        with tempfile.TemporaryDirectory() as d, patch.object(auth,'DB',Path(d)/'accounts.sqlite3'), patch.dict(os.environ,{'CODEANDOS_AI_DAILY_USER':'1','CODEANDOS_AI_DAILY_TOTAL':'2'}):
            self.assertTrue(server.charge_ai('a'))
            self.assertFalse(server.charge_ai('a'))
            self.assertTrue(server.charge_ai('b'))
            self.assertFalse(server.charge_ai('c'))
    def test_totp(self):
        key=base64.b32encode(b'12345678901234567890').decode()
        self.assertEqual(security.totp_counter(key,'287082',59),1)
        self.assertIsNone(security.totp_counter(key,'000000',59))
