// Build the deployable, topic-scoped bank from the already-filtered original curriculum.
// Node is required only for rebuilding the bank, not for running the site.
const fs=require('fs'),vm=require('vm'),crypto=require('crypto');
const ctx=vm.createContext({});
for(const f of ['questions.js','offline-github.js','offline-aws.js','offline-commons.js','offline-codeprep.js','offline-programming.js','offline-linux.js','offline-expanded.js','localized-questions.js','curriculum.js','programming-expansion.js','control-flow.js','library-curriculum.js','curriculum-engine.js','practice.js','practice-expansion.js','control-flow-practice.js'])vm.runInContext(fs.readFileSync('public/'+f,'utf8'),ctx);
const script=fs.readFileSync('public/script.js','utf8');
vm.runInContext("let lang='en'; const shuffle=a=>a.slice();"+script.slice(script.indexOf('const LOCALIZED_POOLS'),script.indexOf('function selection()')),ctx);
const langs=['en','hy','pt','es','fr','ru','de','cs','zh'],levels=['easy','medium','hard'];
const topics=vm.runInContext('Object.keys(BANK)',ctx), counts={};
fs.mkdirSync('data/banks',{recursive:true});
for(let i=0;i<topics.length;i++){
 const topic=topics[i], practice=vm.runInContext('PRACTICE_BANK['+JSON.stringify(topic)+']',ctx)||[];
 fs.writeFileSync('data/banks/'+i+'-practice.json',JSON.stringify(practice));
 counts[topic]={practice:practice.length,kind:practice[0]?.kind||'code',langs:{}};
 for(const lang of langs){
  const bank={};
  for(const level of levels){
   const raw=vm.runInContext('offlinePool('+JSON.stringify(topic)+','+JSON.stringify(level)+',[],'+JSON.stringify(lang)+')',ctx);
   // A stable, domain-scoped identifier and deterministic option order unrelated to the answer.
   bank[level]=raw.map(q=>{
    const id=crypto.createHash('sha256').update(JSON.stringify([topic,level,lang,q.q])).digest('hex');
    const options=[...q.options].sort((a,b)=>crypto.createHash('sha256').update(id+a).digest('hex').localeCompare(crypto.createHash('sha256').update(id+b).digest('hex')));
    return {...q,id,options};
   });
  }
  counts[topic].langs[lang]=Object.fromEntries(levels.map(l=>[l,bank[l].length]));
  fs.writeFileSync('data/banks/'+i+'-'+lang+'.json',JSON.stringify(bank));
 }
}
fs.writeFileSync('public/bank-index.js','const RUNTIME_CATALOG = '+JSON.stringify(counts)+';\n');
console.log('Generated',topics.length*langs.length,'filtered topic/locale banks and practice packs.');
