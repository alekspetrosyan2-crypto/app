"""Build the topic-specific bank. Never evaluate imported or user-supplied code."""
import json,sqlite3,subprocess,tempfile,shutil
from pathlib import Path
from curriculum_python import python_questions
root=Path(__file__).resolve().parent
topics=json.loads((root/'topics.json').read_text())
rows=python_questions()
def decode(text):return text.replace(r'\n','\n')
def append(row):
 assert row['topic'] in topics and row['level'] in ('easy','medium','hard')
 assert len(row['options'])==4 and len(set(row['options']))==4 and row['a'] in row['options']
 rows.append(row)
for line in (root/'curriculum_code.tsv').read_text().splitlines():
 if not line or line.startswith('#'):continue
 topic,level,concept,code,*opts=line.split('\t')
 code=decode(code)
 if topic=='Rust':code=code.replace('i32>=','i32> =').replace('&str>=','&str> =')
 opts=list(map(decode,opts))
 kind={'SQL':'result','Solidity':'return','Assembly':'eax'}.get(topic,'output')
 append(dict(topic=topic,level=level,concept=concept,kind=kind,code=code,a=opts[0],options=opts,source='CodeAndOS · original '+topic))
# All Unix questions apply to common POSIX CLI semantics across the listed OS.
unix_topics=topics[30:40]
for line in (root/'curriculum_facts.tsv').read_text().splitlines():
 if not line or line.startswith('#'):continue
 topic,level,concept,en,hy,*opts=line.split('\t')
 for t in unix_topics if topic=='Unix' else [topic]:
  append(dict(topic=t,level=level,concept=concept,kind='fact',q={'en':en,'hy':hy},a=opts[0],options=opts,source='CodeAndOS · original '+('Unix fundamentals' if topic=='Unix' else t)))
# New carefully authored topic scenarios; Linux-specific questions exclude BSD/macOS.
p=root/'curriculum_expanded.tsv'
for line in p.read_text(encoding='utf8').splitlines():
 if not line or line.startswith('#'):continue
 topic,level,concept,en,hy,*opts=[field.replace('§','|') for field in line.replace(r'\|','§').split('|')]
 targets=unix_topics if topic=='Unix' else [t for t in unix_topics if t not in ('macOS','FreeBSD')] if topic=='LinuxFamily' else [topic]
 for t in targets:
  append(dict(topic=t,level=level,concept=concept,kind='fact',q={'en':en,'hy':hy},a=opts[0],options=opts,source='CodeAndOS · applied '+('Unix' if topic=='Unix' else 'Linux' if topic=='LinuxFamily' else t)))
# Additional localized fact question descriptions, keyed by topic, level, and concept.
p=root/'curriculum_fact_translations.tsv'
if p.exists():
 translations={}
 for line in p.read_text().splitlines():
  if not line or line.startswith('#'):continue
  t,l,c,en,*text=line.split('\t')
  assert len(text)==7, (t,l,c,en)
  translations[(t,l,c,en)]=dict(zip(['pt','es','fr','ru','de','cs','zh'],text))
 for row in rows:
  if row['kind']!='fact':continue
  key=(row['topic'],row['level'],row['concept'],row['q']['en'])
  row['q'].update(translations.get(key, translations.get(('Unix',*key[1:]),{})))
# Execute only static snippets that are authored here, not fetched questions.
def command_out(args,**kwargs):
 return subprocess.run(args,timeout=8,check=True,capture_output=True,text=True,**kwargs).stdout.strip()
for row in rows:
 if row.get('verified') or row['kind']=='fact':continue
 code=row['code'];t=row['topic'];actual=None
 try:
  if t=='JavaScript' and shutil.which('node'):actual=command_out(['node','-e',code])
  elif t=='Bash' and shutil.which('bash'):actual=command_out(['bash','-c',code])
  elif t=='Perl' and shutil.which('perl'):actual=command_out(['perl','-e',code])
  elif t=='SQL':
   with sqlite3.connect(':memory:') as db:
    value=db.execute(code).fetchone()[0];actual='NULL' if value is None else str(value)
  elif t in ('C','C++') and shutil.which('gcc' if t=='C' else 'g++'):
   with tempfile.TemporaryDirectory() as d:
    p=Path(d)/('test.c' if t=='C' else 'test.cpp'); binary=str(Path(d)/'test')
    if 'Inside main' in code:
     code=code.split('\n',1)[1]
     headers='#include <stdio.h>\n#include <string.h>\n' if t=='C' else '#include <iostream>\n#include <string>\n#include <vector>\n#include <memory>\n#include <utility>\n'
     code=headers+'int main(){'+code+'\nreturn 0;}'
    p.write_text(code)
    command_out(['gcc' if t=='C' else 'g++','-std=c11' if t=='C' else '-std=c++17',str(p),'-o',binary])
    actual=command_out([binary])
 except (subprocess.CalledProcessError,subprocess.TimeoutExpired) as e:
  raise ValueError(f'{t} question failed verification: {row["code"]!r}') from e
 if actual is not None:
  if actual!=row['a']:raise ValueError(f'{t}: expected {row["a"]!r}, actual {actual!r}, code {row["code"]}')
  row['verified']=True
bank={t:{k:[] for k in ('easy','medium','hard')} for t in topics}
for row in rows:
 bank[row['topic']][row['level']].append(row)
assert all(bank[t][l] for t in topics for l in ('easy','medium','hard'))
(root/'public/curriculum.js').write_text('const CURRICULUM = '+json.dumps(bank,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
print('Original topic-specific rows:',len(rows),'executed and verified:',sum(bool(r.get('verified')) for r in rows))
