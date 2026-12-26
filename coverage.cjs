const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const ctx=vm.createContext({});
for(const file of ['questions.js','offline-github.js','offline-aws.js','offline-commons.js','offline-codeprep.js','offline-programming.js','offline-linux.js','offline-expanded.js','localized-questions.js','curriculum.js','programming-expansion.js','control-flow.js','library-curriculum.js','curriculum-engine.js'])vm.runInContext(fs.readFileSync('public/'+file,'utf8'),ctx);
const script=fs.readFileSync('public/script.js','utf8');
vm.runInContext("let lang='en'; const shuffle=a=>a.slice();"+script.slice(script.indexOf('const LOCALIZED_POOLS'),script.indexOf('function selection()')),ctx);
const languages=['en','hy','pt','es','fr','ru','de','cs','zh'];
const result=vm.runInContext(`Object.keys(BANK).flatMap(topic=>['easy','medium','hard'].map(level=>[topic,level,...${JSON.stringify(languages)}.map(language=>{
const pool=offlinePool(topic,level,[],language);
if(!pool.length)throw Error('Empty: '+topic+' '+level+' '+language);
for(const q of pool)if(!q.q||q.options.length!==4||new Set(q.options).size!==4||!q.options.includes(q.a)||q.language!==language)throw Error('Invalid: '+topic+' '+level+' '+language+' '+q.q);
return pool.length;})]))`,ctx);
const rows=vm.runInContext('Object.keys(BANK)',ctx).map(topic=>[topic,...result.filter(r=>r[0]===topic).map(r=>r[2])]);
fs.writeFileSync('coverage.csv','Topic,Easy,Medium,Hard\n'+rows.map(r=>r.join(',')).join('\n')+'\n');
fs.writeFileSync('coverage-locales.csv','Topic,Level,'+languages.join(',')+'\n'+result.map(r=>r.join(',')).join('\n')+'\n');
for(let i=0;i<languages.length;i++){const nums=result.map(r=>r[i+2]);console.log(languages[i], 'total',nums.reduce((a,b)=>a+b,0),'min',Math.min(...nums),'max',Math.max(...nums),'250+',nums.filter(x=>x>=250).length);}
console.log('Python',rows.find(r=>r[0]==='Python'),'AWS',rows.find(r=>r[0]==='AWS'),'topics',rows.length);
assert.equal(vm.runInContext("['easy','medium','hard'].reduce((n,l)=>n+authoredBank('Python',l,'hy').filter(q=>q.code&&!q.variant&&!q.skillCore&&!q.librarySkill).length,0)",ctx),105);
assert.ok(vm.runInContext("['easy','medium','hard'].every(l=>offlinePool('AWS',l).every(q=>!q.code))",ctx));
assert.ok(vm.runInContext("balancedSample(authoredBank('Python','easy','en'),10).every((q,i,a)=>i<2||q.concept!==a[i-1].concept||q.concept!==a[i-2].concept)",ctx));
console.log('All topic/language/level pools valid; Python coverage, AWS category isolation, concept rotation passed.');

assert.ok(vm.runInContext(`Object.keys(PROGRAMMING_EXPANSION).every(t=>['easy','medium','hard'].every(l=>['en','hy','pt','es','fr','ru','de','cs','zh'].every(language=>{
 const pool=offlinePool(t,l,[],language);
 const counts=new Map();
 for(const q of pool)for(const k of diversityKeys(q))counts.set(k,(counts.get(k)||0)+1);
 return [...counts.values()].every(n=>n<=3)&&new Set(pool.map(q=>q.q)).size===pool.length&&pool.some(q=>q.librarySkill);
})))`,ctx));
console.log('Every programming pool across all 9 languages: maximum three per detected skill/template, distinct stems and new API coverage.');
assert.ok(vm.runInContext(`Object.keys(CONTROL_FLOW).filter(t=>!['HTML','CSS','SQL','Assembly'].includes(t)).every(t=>{
 const needed={easy:['conditions','counted-loops','functions'],medium:['conditional-loops','while-loops','function-conditions'],hard:['compound-conditions','function-composition','function-algorithms']};
 return ['easy','medium','hard'].every(l=>['en','hy'].every(lang=>{
  const qs=balancedSample(offlinePool(t,l,[],lang),10);
  return needed[l].every(c=>qs.some(q=>q.concept===c&&q.skillCore))&&qs.every(q=>q.topic===t||!q.topic);
 }))
})`,ctx));
console.log('Core concepts appear in first ten questions for all 26 general-purpose language topics, in English and Armenian.');
