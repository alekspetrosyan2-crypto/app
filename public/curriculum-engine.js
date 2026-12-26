// Only topic-specific original questions and explicitly approved source categories.
// Old shared arithmetic and unrelated repository modules remain archived but aren't selected.
const CODE_PROMPTS={
 en:['What does this code print?','What does the query return?','What value does the function return?','What is the final decimal value of EAX?','Assume the snippet is in a valid enclosing program with standard imports.'],
 hy:['Ի՞նչ կտպի այս կոդը։','Ի՞նչ արդյունք է վերադարձնում հարցումը։','Ի՞նչ արժեք է վերադարձնում ֆունկցիան։','Ո՞րն է EAX-ի վերջնական տասնորդական արժեքը։','Ենթադրիր, որ հատվածը ճիշտ ծրագրի մեջ է՝ անհրաժեշտ ներմուծումներով։'],
 pt:['O que este código exibe?','O que a consulta retorna?','Que valor a função retorna?','Qual é o valor decimal final de EAX?','Considere o trecho em um programa válido com as importações padrão.'],
 es:['¿Qué imprime este código?','¿Qué devuelve la consulta?','¿Qué valor devuelve la función?','¿Cuál es el valor decimal final de EAX?','Supón que el fragmento está en un programa válido con las importaciones necesarias.'],
 fr:['Qu’affiche ce code ?','Que renvoie la requête ?','Quelle valeur la fonction renvoie-t-elle ?','Quelle est la valeur décimale finale de EAX ?','Supposez que le fragment se trouve dans un programme valide avec les imports nécessaires.'],
 ru:['Что выведет этот код?','Что возвращает запрос?','Какое значение возвращает функция?','Каково конечное десятичное значение EAX?','Предположите, что фрагмент находится в корректной программе с необходимыми импортами.'],
 de:['Was gibt dieser Code aus?','Was liefert die Abfrage?','Welchen Wert gibt die Funktion zurück?','Was ist der abschließende Dezimalwert von EAX?','Der Ausschnitt steht in einem gültigen Programm mit den nötigen Importen.'],
 cs:['Co tento kód vypíše?','Co vrátí dotaz?','Jakou hodnotu vrátí funkce?','Jaká je konečná desítková hodnota EAX?','Předpokládejte platný okolní program s potřebnými importy.'],
 zh:['这段代码输出什么？','该查询返回什么？','函数返回什么值？','EAX 最终的十进制值是多少？','假设代码片段位于有效程序中，并含必要的导入。']
};
const CURRICULUM_CACHE=new Map();
function authoredBank(topic,level,language){
 const k=topic+'|'+level+'|'+language;
 if(CURRICULUM_CACHE.has(k))return CURRICULUM_CACHE.get(k);
 const result=[];
 for(const row of [...(LIBRARY_CURRICULUM[topic]?.[level]||[]),...(CURRICULUM[topic]?.[level]||[]),...(CONTROL_FLOW[topic]?.[level]||[]),...(PROGRAMMING_EXPANSION[topic]?.[level]||[])]){
  if(row.kind==='fact'){
   const q=row.q[language];if(!q)continue;
   result.push({...row,q,language,explanation:'',curated:true});
  }else{
   const words=CODE_PROMPTS[language]||CODE_PROMPTS.en;
   let code=row.code,extra='';
   if(/^(?:\/\/|\/\*) Inside main/.test(code)||/^\/\/ System\.Linq imported/.test(code)){
    code=code.split('\n').slice(1).join('\n');extra=' '+words[4];
   }
   if((row.librarySkill && ['C','C++','Rust','Java','JavaScript','C#','Go','Zig','Solidity','TypeScript'].includes(topic) || row.skillCore && !row.variant && ['C','C++','Rust','Java','JavaScript'].includes(topic)) && !extra)extra=' '+words[4];
   const prompt=(row.prompts?.[language]||words[({output:0,result:1,return:2,eax:3})[row.kind]||0])+extra;
   result.push({...row,code,prompt,q:prompt+'\n'+code,language,curated:true,explanation:row.skillCore?(row.solution?'____ → '+row.a:row.a):''});
  }
 }
 CURRICULUM_CACHE.set(k,result);return result;
}
const DOMAIN_PATTERNS={
 Python:/\b(python|list|tuple|dict|set|lambda|generator|decorator|comprehension|iterator|slice|exception|def |print\(|range\(|pip|virtualenv|pytest|__init__|self|asyncio|mutable|indentation|str\(|yield)\b|\bdef\s|\bprint\(/i,
 JavaScript:/javascript|\b(js|const|let|var|promise|async|await|closure|prototype|dom|event loop|array|string|object|undefined|null|console\.log|function|arrow)\b/i,
 TypeScript:/typescript|\b(interface|generic|type|union|intersection|narrowing|enum|keyof|unknown|never|readonly|tsconfig)\b/i,
 Docker:/docker|\b(container|dockerfile|image layer|volume|bind mount|container image|multi-stage)\b/i,
 DevOps:/\b(ci\/cd|continuous integration|continuous delivery|continuous deployment|pipeline|devops|slo|sli|sla|observability|monitoring|telemetry|rollback|canary|blue.green|infrastructure as code|immutable infrastructure|deployment|availability|incident|microservice|automation|reliability)\b/i,
 AWS:/\b(aws|amazon|ec2|s3|iam|vpc|lambda|rds|cloudwatch|cloudtrail|cloudfront|route 53|dynamodb|sqs|sns|availability zones?|snowball|elasticache|efs|ebs|elastic load balancing|cloudformation|organizations|well.architected|trusted advisor|guardduty|kinesis|cloud computing|cloud practitioner|cloud provider|shared responsibility|elasticity|cost explorer|reserved instances|auto scaling|aws shield|direct connect|aws config|cloud)\b/i,
 GitHub:/github|pull request|actions|workflow|branch protection|repository|\bgist\b/i,
 Terraform:/terraform|\b(provider|state file|hcl|infrastructure as code|resource block|tfstate|tfvars)\b/i,
 Cybersecurity:/security|\b(authentication|authorization|cryptography|encryption|hash|password|xss|csrf|cors|sql injection|malware|firewall|attack|threat|vulnerability|permissions|privilege|tls|certificate|mfa|siem|audit|phishing|defense|access.control|exploit|sandbox)\b/i
};
function topicSpecific(topic,q,strict=false){
 const text=String(q.q||'');
 // Reject known contaminated modules and off-topic source questions.
 if(topic==='Python'&&(/multi-line block comments are enclosed|trim trailing whitespace from a string/i.test(text)))return false;
 if(topic==='Python'&&/machine learning|supervised learning|neural network|classification problem|train.test split|overfitting|random forest|deep learning/i.test(text))return false;
 if(topic==='Docker'&&/jenkins|kubernetes|terraform/i.test(text)&&!/docker|container/i.test(text))return false;
 if(topic==='DevOps'&&/\b(AWS|EC2|Lambda|S3|Docker|Kubernetes|Terraform|Jenkins|GitHub Actions)\b/i.test(text))return false;
 if(topic==='C'&&/\bC\+\+|std::|\bcout\b|unique_ptr|iostream/i.test(text))return false;
 if(topic==='AWS'&&/what does (this|the following) (python|javascript|java|c\+\+)|\bif\s*\(.+\)\s*\{/i.test(text))return false;
 const rule=DOMAIN_PATTERNS[topic];return !(strict&&rule&&!rule.test(text));
}
const CONCEPT_PATTERNS=[
 ['printing',/\b(print|console\.log|output|display|echo|println)\b/i],
 ['strings',/\b(string|substring|regex|character|text|join|split)\b/i],
 ['collections',/\b(array|list|tuple|dict|dictionary|map|set|vector|slice|collection)\b/i],
 ['control-flow',/\b(loop|while|for loop|condition|if statement|switch|break|continue)\b/i],
 ['functions',/\b(function|method|lambda|closure|decorator|argument|parameter|return|recursion)\b/i],
 ['types',/\b(type|integer|float|boolean|cast|conversion|variable|constant)\b/i],
 ['objects',/\b(class|object|inheritance|polymorphism|interface|struct|constructor)\b/i],
 ['memory',/\b(memory|pointer|allocation|garbage collection|heap|stack|ownership|borrow)\b/i],
 ['exceptions',/\b(exception|error handling|try|catch|panic)\b/i],
 ['concurrency',/\b(concurrency|asynchronous|async|await|thread|mutex|channel|goroutine|promise|process)\b/i],
 ['identity',/\b(iam|identity|authentication|authorization|role|permission|privilege|rbac|policy)\b/i],
 ['storage',/\b(s3|storage|ebs|volume|file|filesystem|disk|backup|object storage|inode)\b/i],
 ['compute',/\b(ec2|lambda|compute|instance|autoscal|serverless|container|pod|replica)\b/i],
 ['networking',/\b(vpc|subnet|route|dns|port|network|http|tcp|udp|ip|load balanc|service|ingress)\b/i],
 ['observability',/\b(log|monitor|cloudwatch|cloudtrail|metrics?|trace|alert|slo|sli)\b/i],
 ['database',/\b(database|query|sql|rds|dynamodb|join|transaction|index|table)\b/i],
 ['deployment',/\b(deploy|ci\/cd|pipeline|release|build|workflow|terraform|infrastructure|state)\b/i],
 ['revision',/\b(commit|branch|merge|rebase|git|staging|repository|pull request)\b/i],
 ['security',/\b(security|cryptograph|hash|encryption|vulnerability|malware|firewall|xss|csrf|tls)\b/i],
 ['layout',/\b(css|html|flex|grid|style|selector|element|tag|form|accessibility)\b/i],
 ['packages',/\b(package|apt|rpm|dnf|pacman|dependency|install)\b/i],
 ['cost',/\b(cost|price|billing|budget|pricing|reserved|savings plan)\b/i]
];
function conceptFor(q){
 if(q.concept)return q.concept;
 // Prefer the subject of the question over generic "what is the output".
 const stem=String(q.q||'').replace(/^(what (does|is) (this|the following) (code|program|output)[^?]*\?)/i,'');
 const candidates=CONCEPT_PATTERNS.filter(([,r])=>r.test(stem));
 return candidates.find(([k])=>k!=='printing')?.[0]||candidates[0]?.[0]||'general-concepts';
}
function sourcePool(topic,level){
 const qs=[];
 const add=(items,strict=false)=>{for(const q of items||[])if(topicSpecific(topic,q,strict)&&!/[\u0530-\u058f]/.test(q.q))qs.push({...q,concept:conceptFor(q),language:'en'});};
 // The repositories below are selected by original topic tags. Commons needs an additional topic filter.
 if(level==='easy')add(GITHUB_BANK[topic],true);
 add(COMMONS_BANK[topic]?.[level],true);
 add(CODEPREP_BANK[topic]?.[level],true);
 add(PROGRAMMING_BANK[topic]?.[level],false);
 add(LINUX_BANK[topic]?.[level],false);
 if(topic==='AWS'){
  // Imported cloud-practitioner questions retain their source, with approximate reading complexity.
  for(const q of AWS_BANK.AWS?.easy||[]){
   const text=q.q;
   const scenario=/\b(company|organization|customer|application|workload|team|business)\b/i.test(text)&&text.length>=130;
   const multi=scenario&&text.length>=260&&/\b(require|must|while|least|minimum|without|multiple)\w*\b/i.test(text);
   const assigned=multi?'hard':scenario?'medium':'easy';
   if(assigned===level)add([q],true);
  }
 }
 return qs;
}
function balancedSample(pool,count){
 const groups=new Map();
 // Original curriculum appears first. Randomize imported questions inside each concept.
 const core=pool.filter(q=>q.skillCore);
 const ranked=core.length?[...shuffle(core.filter(q=>!q.solution)),...shuffle(core.filter(q=>q.solution)),...pool.filter(q=>!q.skillCore&&q.curated&&!q.variant),...shuffle(pool.filter(q=>!q.skillCore&&q.curated&&q.variant)),...shuffle(pool.filter(q=>!q.curated))]:[...pool.filter(q=>q.curated&&!q.variant),...shuffle(pool.filter(q=>q.curated&&q.variant)),...shuffle(pool.filter(q=>!q.curated))];
 for(const q of ranked){const concept=conceptFor(q);if(!groups.has(concept))groups.set(concept,[]);groups.get(concept).push(q);}
 const out=[];
 if(core.length){
  // Start with representative control-flow concepts, then a different kind of question.
  const priority=['conditions','counted-loops','functions','conditional-loops','while-loops','function-conditions','compound-conditions','function-composition','function-algorithms'];
  for(const key of priority){
   const bucket=groups.get(key);
   if(bucket?.some(q=>q.skillCore)&&out.length<count&&out.length<3){out.push(bucket.splice(bucket.findIndex(q=>q.skillCore),1)[0]);if(!bucket.length)groups.delete(key);}
  }
  const completion=[...groups.keys()].find(k=>k.endsWith('-completion'));
  if(completion&&out.length<count){
   const bucket=groups.get(completion);out.push(bucket.shift());if(!bucket.length)groups.delete(completion);
  }
 }
 if(core.length){for(const [key,bucket] of groups){if(out.length>=Math.min(count,7))break;if(bucket[0]?.librarySkill){out.push(bucket.shift());if(!bucket.length)groups.delete(key);}}}
 while(out.length<count&&groups.size){
  for(const [key,bucket] of groups){
   for(let i=0;i<(core.length?1:2)&&bucket.length&&out.length<count;i++)out.push(bucket.shift());
   if(!bucket.length)groups.delete(key);
   if(out.length>=count)break;
  }
 }
 return out;
}

// Selection cap: no more than three instances of a known micro-skill or normalized code template.
// A language-wide category (e.g. "collections") is not itself a micro-skill.
function programmingTopic(topic){return typeof PROGRAMMING_EXPANSION!=='undefined'?Object.prototype.hasOwnProperty.call(PROGRAMMING_EXPANSION,topic):GROUPS.Programming.includes(topic);}
function templateShape(s){
 return String(s||'').toLowerCase()
  .replace(/"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'/g,'STR')
  .replace(/\b(?:0x[0-9a-f]+|0b[01]+|\d+(?:\.\d+)?)\b/g,'NUM')
  .replace(/\s+/g,' ').trim();
}
function diversityKeys(q){
 const subject=q.topic||'';

 const keys=[];
 if(q.family)keys.push('skill:'+String(q.family).toLowerCase().replace(/-completion$/,''));
 else if(q.curated&&q.concept)keys.push('skill:'+String(q.concept).toLowerCase().replace(/-completion$/,''));
 const code=q.code||'';
 // Capture common named APIs across imported and authored banks, even if wording changes.
 const apiText=code||String(q.q||'')+' '+String(q.a||'');
 const known=['strip','rstrip','lstrip','split','join','replace','append','extend','pop','remove','sort','sorted','reverse','reversed','range','enumerate','zip','len','length','substring','substr','reduce','filter','map','flatMap','includes','indexOf','count','findall','Counter','deque','groupby','islice','sqrt','abs','floor','ceil','round','sum','min','max','parse','loads','dumps','read','write','open','strtol','strlen','memmove','qsort','calloc','accumulate','lower_bound','unwrap_or','orElse','contains','coalesce','nullif','chunked','groupBy','distinct','median','mean','random','getOrElse'];
 const apiMatches=[...apiText.matchAll(/\b([A-Za-z_][A-Za-z_0-9]*)\s*\(/g)].map(m=>m[1].toLowerCase()).filter(x=>known.some(k=>k.toLowerCase()===x));
 if(apiMatches.length&&(!q.curated||q.librarySkill))keys.push('api:'+apiMatches[apiMatches.length-1]);

 // For imported snippets with no separate code field, normalize the whole stem.
 const shape=templateShape(code||q.q);
 if(shape)keys.push('shape:'+shape);
 return keys;
}
function diversePool(subject,candidates,existing=[],limit=Infinity){
 const seen=new Set(),freq=new Map(),out=[];
 const enabled=programmingTopic(subject);
 function add(q,force=false){
  const text=String(q.q).toLowerCase().trim().replace(/\s+/g,' ');
  const keys=enabled?diversityKeys(q):[];
  if(!force&&(seen.has(text)||keys.some(k=>(freq.get(k)||0)>=3)))return false;
  seen.add(text);for(const k of keys)freq.set(k,(freq.get(k)||0)+1);
  return true;
 }
 for(const q of existing)add(q,true);
 // prefer actual authored exercises, then a limited number of the older variants
 for(const q of candidates){if(out.length>=limit)break;if(add(q))out.push(q);}
 return out;
}
