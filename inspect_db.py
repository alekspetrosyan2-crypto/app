"""Print account names and progress using SQL; never prints password hashes or sessions."""
import sqlite3
from pathlib import Path
from contextlib import closing

path=Path(__file__).resolve().parent/'accounts.sqlite3'
if not path.exists():
    print('No database yet. Start server.py first.')
else:
    with closing(sqlite3.connect(str(path))) as db:
        rows=db.execute("""SELECT a.name, COALESCE(p.display_name,a.name),
            COUNT(q.quiz_id), COALESCE(SUM(q.xp),0)
            FROM accounts a LEFT JOIN profiles p ON p.account=a.key
            LEFT JOIN quiz_results q ON q.account=a.key
            GROUP BY a.key,a.name,p.display_name ORDER BY a.name""")
        print('Username | Display name | Tests | XP')
        for name,display,tests,xp in rows:
            print(f'{name} | {display} | {tests} | {xp}')
