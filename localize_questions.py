"""Create compact multilingual question templates for numeric offline practice.
Untranslated third-party questions are never presented as translated questions.
"""
import ast,json,re
from pathlib import Path
root=Path(__file__).resolve().parent
calls=[x for x in ast.walk(ast.parse((root/'generate_practice.py').read_text())) if isinstance(x,ast.Call) and isinstance(x.func,ast.Name) and x.func.id in ('num','add') and len(x.args)>2 and isinstance(x.args[2],ast.JoinedStr)]
# Each row maps existing generator pattern to translated question text.
# {0}, {1}, etc. are the original values; no answer is changed.
rows={}
for line in (root/'localized_templates.tsv').read_text(encoding='utf8').splitlines():
 if not line.strip() or line.startswith('#'):continue
 i,*texts=line.split('\t')
 assert len(texts)==7,(i,len(texts))
 rows[int(i)]=dict(zip(['hy','ru','fr','de','cs','zh','es'],texts))
for line in (root/'localized_templates_pt.tsv').read_text(encoding='utf8').splitlines():
 if not line.strip():continue
 i,pt=line.split('\t',1)
 rows[int(i)]['pt']=pt
patterns=[]
for i,node in enumerate(calls):
 if i not in rows:continue
 regex=''.join(re.escape(v.value) if isinstance(v,ast.Constant) else '(.*?)' for v in node.args[2].values)
 patterns.append((i,re.compile('^'+regex+'$')))
raw=(root/'public/extra-questions.js').read_text().split('const EXTRA_BANK = ',1)[1].strip().rstrip(';')
bank=json.loads(raw)
# Deduplicate shared questions by English text and keep per-topic references.
templates={}; questions={}; topic_refs={}
for topic,levels in bank.items():
 topic_refs[topic]={}
 for level,qs in levels.items():
  refs=[]
  for q in qs:
   if q['source']!='CodeAndOS practice · shared applied exercises':continue
   key=q['q']
   if key not in questions:
    for i,rx in patterns:
     m=rx.fullmatch(key)
     if m:
      values=list(m.groups())
      for lang,template in rows[i].items():
       if template:template.format(*values) # fail on invalid placeholder
      questions[key]=[len(templates),i,values,q['options'],q['a']]
      templates[str(len(templates))]=questions[key][1:];break
   if key in questions:refs.append(questions[key][0])
  topic_refs[topic][level]=refs
out={'text':rows,'items':list(templates.values()),'topics':topic_refs}
(root/'public/localized-questions.js').write_text('const LOCALIZED_DATA = '+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
print('Localized topic/level references:',sum(len(v) for t in topic_refs.values() for v in t.values()),'unique scenarios:',len(templates))
