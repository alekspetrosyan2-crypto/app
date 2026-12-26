const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict');
const ctx=vm.createContext({lang:'en'});
const scripts=[...fs.readFileSync('public/index.html','utf8').matchAll(/<script\b[^>]*\bsrc="([^"]+)"[^>]*>/gi)].map(m=>m[1].split('?')[0]);
assert.ok(scripts.includes('bank-index.js'));
assert.ok(!scripts.includes('practice-expansion.js'));
for(const name of ['practice.js','practice-expansion.js','control-flow-practice.js'])vm.runInContext(fs.readFileSync('public/'+name,'utf8'),ctx);
const rows=vm.runInContext(`Object.entries(PRACTICE_BANK).map(([topic,tasks])=>{
 if(tasks.length<100)throw new Error(topic+' missing tasks');
 for(const t of [...PRACTICE_EXPANSION[topic],...(CORE_PRACTICE[topic]||[])]){
  if(!practiceMatch(t,t.answers[0]))throw new Error(topic+' rejected correct reference');
  if(t.kind==='code'&&practiceMatch(t,t.starter))throw new Error(topic+' accepted incomplete code');
  if(t.kind==='terminal'&&practiceMatch(t,'not-the-command'))throw new Error(topic+' accepted wrong command');
 }
 return [topic,tasks.length,PRACTICE_EXPANSION[topic].length,(CORE_PRACTICE[topic]||[]).length];
})`,ctx);
assert.equal(rows.length,49);
const subjects=JSON.parse(fs.readFileSync('topics.json','utf8'));
for(const [topic,total] of rows){
 const pack=JSON.parse(fs.readFileSync('data/banks/'+subjects.indexOf(topic)+'-practice.json','utf8'));
 assert.equal(pack.length,total,topic);
}
fs.writeFileSync('practice-coverage.csv','Topic,Total,V18Expansion,V19Expansion\n'+rows.map(x=>x.join(',')).join('\n')+'\n');
console.log('Subjects',rows.length,'v19 new',rows.reduce((x,y)=>x+y[3],0),'total',rows.reduce((x,y)=>x+y[1],0),'minimum',Math.min(...rows.map(x=>x[1])));
console.log('AWS:',rows.find(x=>x[0]==='AWS'));
