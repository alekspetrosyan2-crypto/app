// Development-only state test; not needed to run the website.
const vm=require('node:vm'),fs=require('node:fs'),assert=require('node:assert/strict');
class Element {
 constructor(){this.children=[];this.hidden=false;this.disabled=false;this.style={};this.dataset={};this.value='';this.textContent='';this.classList={add(){}};}
 append(...a){this.children.push(...a)}
 replaceChildren(){this.children=[]}
 setAttribute(){}
 remove(){}
 removeAttribute(){}
 scrollIntoView(){}
}
const elements=new Map(),get=s=>{if(!elements.has(s))elements.set(s,new Element());return elements.get(s)};
get('#source').value='ai';
const storage=new Map([['cq-lang','en']]);
const requests=[];
const authCalls=[];let failAuth=false;
const mockProfile={name:'test',bio:'',focus:'',avatar:'',xp:0,tests:0,correct:0,answered:0,perfect:0,best:0,days:[],history:[],topics:{}};
function mockFetch(url,opts){
 const data=JSON.parse(opts.body);
 if(url==='/api/bank'){requests.push(data);const n=JSON.parse(fs.readFileSync('topics.json','utf8')).indexOf(data.topic);return Promise.resolve({ok:true,json:async()=>({bank:JSON.parse(fs.readFileSync('data/banks/'+n+'-'+data.lang+'.json','utf8')),practice:JSON.parse(fs.readFileSync('data/banks/'+n+'-practice.json','utf8'))})});}
 if(url==='/api/auth/register'){authCalls.push({url,data});if(failAuth)return Promise.reject(Error('offline'));return Promise.resolve({ok:true,json:async()=>({user:data.username})});}
 if(url==='/api/auth/login')authCalls.push({url,data});
 if(url==='/api/auth/session')return Promise.resolve({ok:true,json:async()=>({user:'test'})});
 if(url.startsWith('/api/profile/')){
  if(url.endsWith('/quiz')){
   const date=new Date(),xp=20+10*data.score;
   mockProfile.xp+=xp;mockProfile.tests++;mockProfile.correct+=data.score;mockProfile.answered+=data.total;mockProfile.perfect+=Number(data.score===data.total);mockProfile.best=Math.max(mockProfile.best,data.score);
   mockProfile.days=[date.toISOString().slice(0,10)];mockProfile.history.unshift({...data,xp,date:date.toISOString()});
   mockProfile.topics[data.topic]={tests:1,correct:data.score,answered:data.total};
  }
  if(url.endsWith('/save'))Object.assign(mockProfile,data);
  return Promise.resolve({ok:true,json:async()=>({profile:JSON.parse(JSON.stringify(mockProfile))})});
 }
 return new Promise(resolve=>requests.push({resolve,data}));
}
const ctx=vm.createContext({console,crypto:require('node:crypto').webcrypto,window:{confirm:()=>true,alert:()=>{}},document:{querySelector:get,querySelectorAll:()=>[],createElement:()=>new Element(),body:new Element(),documentElement:{}},localStorage:{getItem:k=>storage.get(k)||null,setItem(k,v){storage.set(k,String(v));},removeItem(k){storage.delete(k);}},setInterval,clearInterval,setTimeout,clearTimeout,AbortSignal,fetch:mockFetch});
const scripts=[...fs.readFileSync('public/index.html','utf8').matchAll(/<script[^>]+src="([^"?]+)\?v=26"/g)].map(m=>m[1]);
assert.equal(scripts.length,6);
assert(scripts.includes('bank-index.js'));
vm.runInContext(scripts.map(n=>fs.readFileSync('public/'+n,'utf8')).join('\n'),ctx);

(async()=>{
 await new Promise(r=>setImmediate(r));
 get('#source').value='local';
 await vm.runInContext("topic='Python';level='easy';lang='en';count=10;start()",ctx);
 assert.equal(vm.runInContext('questions.length',ctx),10);
 assert(vm.runInContext('questions.every(q=>/^[a-f0-9]{64}$/.test(q.id))',ctx));
 assert.equal(get('#quiz').hidden,false);
 assert(requests.some(r=>r.topic==='Python'&&r.lang==='en'));
 console.log('Actual v26 HTML assets + lazy bank + local quiz passed.');
})().catch(e=>{console.error(e);process.exitCode=1});
