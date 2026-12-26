"""Import licensed offline banks from downloaded upstream archives; no upstream code executed."""
import re, json, zipfile, pathlib, html, collections, sys
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '../upstream/v14')
out={}; counts=collections.Counter()
def read(z,name):return z.read(name).decode('utf-8-sig')
def archive(n):return zipfile.ZipFile(root/(n+'.zip'))
def clean(s):return html.unescape(re.sub(r'</?(?:strong|b|i|em|code)>','',s)).strip()
def add(topic,level,language,q,options,a,source,concept,explanation=''):
 q=clean(q); options=[clean(x) for x in options]; a=clean(a)
 if not q or len(options)!=4 or len(set(options))!=4 or a not in options:return
 pool=out.setdefault(topic,{}).setdefault(level,{}).setdefault(language,[])
 if any(x['q']==q for x in pool):return
 pool.append(dict(q=q,options=options,a=a,source=source,concept=concept,explanation=clean(explanation),language=language))
 counts[topic,language]+=1
def license_for(z,filename):
 files=[f for f in z.namelist() if re.search(r'/LICENSE(?:\.md|\.txt)?$',f,re.I) and f.count('/')==1]
 if files:pathlib.Path('licenses',filename).write_text(read(z,files[0]))
# JavaScript: use corresponding translated question numbers and answer keys.
z=archive('lydia');license_for(z,'lydia-javascript-MIT.txt')
def parse_lydia(txt):
 result={}
 for m in re.finditer(r'^#{4,6}\s+(\d+)\.\s*(.*)$',txt,re.M):
  start=m.end(); end=re.search(r'^#{4,6}\s+\d+\.\s',txt[start:],re.M); block=txt[start:start+end.start()] if end else txt[start:]
  opt=list(re.finditer(r'^[-*]\s*([A-E])[:.)]\s*(.+)$',block,re.M))
  answer=re.search(r'^#{3,6}\s+[^\n]*?[:：]\s*([A-E])\s*$',block,re.M)
  if len(opt)<4 or not answer:continue
  opts={o[1]:o[2] for o in opt}; a=answer[1]
  if a not in opts:continue
  keys=list(opts)
  if len(keys)>4:keys.remove(next(k for k in reversed(keys) if k!=a))
  q=m[2]+'\n'+block[:opt[0].start()].strip()
  expl=block[answer.end():].split('</p>')[0].split('</details>')[0].strip()
  result[int(m[1])]=(q.strip(),[opts[k] for k in keys],opts[a],a,expl)
 return result
english=parse_lydia(read(z,z.namelist()[next(i for i,x in enumerate(z.namelist()) if x.endswith('/README.md'))]))
skip={3,6,7,26,32,42,49,55,71,82,96,110,128,144} # conservative exclusions: context-dependent/outdated examples
langs={'en':'','de':'de-DE/','es':'es-ES/','fr':'fr-FR/','pt':'pt-BR/','ru':'ru-RU/','zh':'zh-CN/'}
for language,prefix in langs.items():
 data=english if language=='en' else parse_lydia(read(z,next(x for x in z.namelist() if '/'+prefix+'README' in x)))
 for n,(q,opts,a,letter,ex) in data.items():
  if n in skip or n not in english or letter!=english[n][3]:continue
  if language!='en' and q==english[n][0]:continue
  if language=='ru' and not re.search('[А-Яа-я]',q):continue
  if language=='zh' and not re.search('[\u3400-\u9fff]',q):continue
  en=english[n][0].lower()
  concept=next((c for c,p in [('async','promise|async|await|settimeout'),('prototype','prototype|class |constructor'),('functions','function|=>'),('arrays','array|\.map|\.filter|\.reduce'),('objects','object|\{'),('scope','let |const |var ')] if re.search(p,en)),'language-semantics')
  level='hard' if concept in ('async','prototype') or n>=100 else 'easy' if n<=30 and concept not in ('functions','scope') else 'medium'
  add('JavaScript',level,language,q,opts,a,'Lydia Hallie · JavaScript Questions',concept,ex)
# DevOps curated MCQ markdown.
z=archive('devops');license_for(z,'devops-MIT.txt');license_for(archive('techvault'),'tech-vault-Apache.txt')
mapping={'aws':'AWS','cicd':'DevOps','docker':'Docker','git':'Git','kubernetes':'Kubernetes','linux':'Linux','networking':'Networking','terraform':'Terraform'}
for f in z.namelist():
 if '/content/quiz/' not in f or not f.endswith('.md'):continue
 topic=mapping.get(pathlib.Path(f).stem)
 if not topic:continue
 s=read(z,f); level='easy'; current=''; options=[]; correct=[]; explanation=[]
 def flush():
  if current and len(correct)==1 and not re.search(r'\b(memos|this project|our app|our cluster|our repo)\b',current+' '+ ' '.join(options),re.I):
   add(topic,level,'en',current,options,correct[0],'Enamul Rahman · DevOps quiz / tech-vault', 'devops-'+re.sub(r'[^a-z0-9]+','-',current.lower()).split('-')[1], ' '.join(explanation))
 for line in s.splitlines():
  if line.startswith('@ level:'):
   flush();current='';options=[];correct=[];explanation=[]
   level={'beginner':'easy','intermediate':'medium','advanced':'hard'}.get(line.split(':',1)[1].strip().lower(),'medium')
  elif line.startswith('? '):
   flush();current=line[2:];options=[];correct=[];explanation=[]
  elif re.match(r'- \[[ xX]\] ',line):
   options.append(line[6:]); 
   if line[3].lower()=='x':correct.append(line[6:])
  elif line.startswith('> '):explanation.append(line[2:])
 flush()
# Python specific source; only clearly Python-specific sections/questions.
z=archive('kamraan');license_for(z,'kamraan-python-MIT.txt')
for cat,rows in json.loads(read(z,next(x for x in z.namelist() if x.endswith('/questions.json')))).items():
 for r in rows:
  q=r['question']
  if cat!='Python Basics' and not re.search(r'Python|\bself\b|__\w+__|\bLambda\b',q,re.I):continue
  add('Python','easy' if cat=='Python Basics' else 'medium','en',q,r['options'],r['answer'],'Kamraan · Python Quiz Application',cat)
# Security source: parse literals only (no execution).
z=archive('security')
pathlib.Path('licenses/security-quiz-license-declaration.txt').write_text(read(z,next(x for x in z.namelist() if x.endswith('/README.md'))))
s=read(z,next(x for x in z.namelist() if x.endswith('/quiz.js')))
lit=r'"(?:[^"\\]|\\.)*"'
for m in re.finditer(r'id:\s*(\d+),\s*category:\s*('+lit+r'),\s*question:\s*('+lit+r'),\s*options:\s*\[([\s\S]*?)\],\s*correct:\s*(\d+),\s*explanation:\s*('+lit+r')',s):
 try: n=int(m[1]);cat=json.loads(m[2]);q=json.loads(m[3]);opts=[json.loads(x) for x in re.findall(lit,m[4])];a=opts[int(m[5])];ex=json.loads(m[6])
 except (ValueError,IndexError):continue
 if re.search(r'latest|current version|openclaw|clawdbot|best password length|how often should|#1 vulnerability',q,re.I) and '2021' not in q:continue
 level='easy' if re.match(r'What (is|does|stands)',q) else 'medium'
 if re.search(r'architecture|threat model|supply chain|defense in depth|SSRF|race condition|privilege escalation',q,re.I):level='hard'
 add('Cybersecurity',level,'en',q,opts,a,'dongitran · Security Quiz',cat,ex)
# NetworkOps: hand-selected questions adapted to single-answer multiple choice.
z=archive('networkops');license_for(z,'networkops-MIT.txt')
network={}
for f in z.namelist():
 if '/backend/data/questions/' in f and f.endswith('.json'):
  for row in json.loads(read(z,f)):network[row['id']]=row
for line in pathlib.Path('network_choices.tsv').read_text().splitlines():
 ident,topic,level,*opts=line.split('|')
 row=network[ident]
 add(topic,level,'en',row['question'],opts,opts[0],'NetworkOps · adapted MCQ',row['topic_id'],row['explanation'])
pathlib.Path('public/offline-expanded.js').write_text('const EXPANDED_BANK = '+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n')
print(counts, 'TOTAL',sum(counts.values()))
