"""Original small, specific examples. No generated literal-only repetitions."""
import json
from pathlib import Path
from collections import defaultdict
prompts={
'en':'What is the result of the final expression or the value indicated in the comment?',
'hy':'Ի՞նչ արդյունք է տալիս վերջին արտահայտությունը կամ մեկնաբանությունում նշված արժեքը։',
'pt':'Qual é o resultado da última expressão ou o valor indicado no comentário?',
'es':'¿Cuál es el resultado de la última expresión o el valor indicado en el comentario?',
'fr':'Quel est le résultat de la dernière expression ou la valeur indiquée dans le commentaire ?',
'ru':'Каков результат последнего выражения или значение, указанное в комментарии?',
'de':'Was ist das Ergebnis des letzten Ausdrucks oder der im Kommentar angegebene Wert?',
'cs':'Jaký je výsledek posledního výrazu nebo hodnota uvedená v komentáři?',
'zh':'最后一个表达式的结果或注释指定的值是什么？'}
bank=defaultdict(lambda:defaultdict(list))
for line in Path('library_questions.tsv').read_text().splitlines():
 if not line or line.startswith('#'):continue
 fields=line.split('|')
 assert len(fields)==8, (len(fields),line)
 topic,level,family,code,*options=fields
 code=code.replace('\\n','\n').replace(':PIPE:','|').strip()
 options=[x.strip() for x in options]
 assert len(set(options))==4,line
 bank[topic][level].append(dict(topic=topic,level=level,concept='api-'+family,family=family,kind='result',code=code,options=options,a=options[0],prompts=prompts,source='CodeAndOS · original standard API practice',librarySkill=True))
Path('public/library-curriculum.js').write_text('const LIBRARY_CURRICULUM = '+json.dumps(bank,ensure_ascii=False,separators=(',',':'))+';\n')
print(sum(len(qs) for levels in bank.values() for qs in levels.values()),'new examples across',len(bank),'topics')
