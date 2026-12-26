"""Execute the new pure Python and SQLite examples and compare the selected answer.
Other languages have separate runtime requirements and are not claimed to be tested here."""
import ast, sqlite3, json, re, subprocess, shutil
from pathlib import Path
from collections import Counter
data=json.loads(Path('public/library-curriculum.js').read_text().split('=',1)[1].strip().rstrip(';'))
counts=Counter()
for topic,levels in data.items():
 for level,questions in levels.items():
  for q in questions:
   code,a=q['code'],q['a']
   if topic=='Python':
    root=ast.parse(code)
    final=root.body.pop()
    assert isinstance(final,ast.Expr),q
    env={}
    exec(compile(root,'<example>','exec'),env)
    actual=eval(compile(ast.Expression(final.value),'<final>','eval'),env)
    expected=ast.literal_eval(a)
    assert actual==expected,(q['family'],actual,a)
    counts[topic]+=1
   elif topic=='SQL':
    with sqlite3.connect(':memory:') as c:
     rows=c.execute(code).fetchall()
    actual=', '.join('NULL' if x is None else str(x) for row in rows for x in row)
    assert actual==a,(q['family'],actual,a)
    counts[topic]+=1
   elif topic=='Bash' and shutil.which('bash'):
    actual=subprocess.check_output(['bash','-c',code],text=True).rstrip('\n')
    assert actual==a,(q['family'],actual,a)
    counts[topic]+=1
   elif topic=='JavaScript' and shutil.which('node'):
    # Evaluate expression in an async wrapper, retaining the preceding statements.
    lines=code.splitlines()
    js='(async()=>{'+ '\n'.join(lines[:-1])+'\nreturn ('+lines[-1]+');})().then(x=>console.log(JSON.stringify(x)))'
    actual=subprocess.check_output(['node','-e',js],text=True).strip()
    assert json.loads(actual)==json.loads(a),(q['family'],actual,a)
    counts[topic]+=1
Path('library-verification.json').write_text(json.dumps(dict(counts),indent=2)+'\n')
print(dict(counts),sum(counts.values()),'runtime checks passed')
