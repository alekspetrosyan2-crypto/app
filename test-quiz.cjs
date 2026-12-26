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
const scripts=['questions.js','offline-github.js','offline-aws.js','offline-commons.js','offline-codeprep.js','offline-programming.js','offline-linux.js','offline-expanded.js','extra-questions.js','i18n.js','practice.js','localized-questions.js','curriculum.js','programming-expansion.js','practice-expansion.js','control-flow.js','control-flow-practice.js','library-curriculum.js','curriculum-engine.js','script.js'];
vm.runInContext(scripts.map(n=>fs.readFileSync('public/'+n,'utf8')).join('\n'),ctx);
const tick=()=>new Promise(r=>setImmediate(r));
const make=(i)=>({q:i===4?'Question 4':'Question '+String.fromCharCode(64+i)+' '+i,options:['A','B','C','D'],a:'A',explanation:'A'});
async function main(){
 await tick();
 const running=vm.runInContext('count=10;start()',ctx);
 assert.equal(requests[0].data.count,3);
 requests[0].resolve({ok:true,json:async()=>({questions:[make(1),make(2),make(3)],source:'ai'})});
 await tick();
 assert.equal(get('#quiz').hidden,false);
 assert.equal(requests[1].data.count,7);
 assert.equal(get('#counter').textContent,'QUESTION 1 / 10');
 for(let i=0;i<3;i++){
  get('#answers').children.find(b=>b.textContent==='A').onclick();
  if(i<2)get('#next').onclick();
 }
 assert.equal(get('#next').disabled,true);
 requests[1].resolve({ok:true,json:async()=>({questions:Array.from({length:7},(_,i)=>make(i+4)),source:'ai'})});
 await running;
 assert.equal(get('#next').disabled,false);
 get('#next').onclick();
 assert.equal(get('#question').textContent,'Question 4');
 assert.equal(get('#counter').textContent,'QUESTION 4 / 10');
 console.log('Background loading state test passed.');
 for(let i=3;i<10;i++){get('#answers').children.find(b=>b.textContent==='A').onclick();get('#next').onclick();}
 assert.equal(get('#resultTitle').textContent,'10 / 10');
 assert.equal(get('#resultCorrect').textContent,10);
 assert.equal(get('#resultWrong').textContent,0);
 assert.equal(get('#resultPercent').textContent,'100%');
 assert.equal(get('#resultReview').children.length,10);
 assert.equal(get('#streakOverlay').hidden,false);
 assert.match(get('#streakMessage').textContent,/10/);
 await tick();
 await get('#navProfile').onclick();
 assert.equal(get('#profileXP').textContent,'120');
 assert.equal(get('#profileTests').textContent,'1');
 assert.equal(get('#profileAccuracy').textContent,'100%');
 assert.equal(get('#profileHistory').children.length,1);
 assert.equal(get('#profileStreak').textContent,1);
 get('#editProfile').onclick();get('#editElliot').onclick();get('#displayName').value='Alex';get('#bioInput').value='Learning Linux';get('#focusInput').value='Cybersecurity';
 await get('#profileForm').onsubmit({preventDefault(){}});
 assert.equal(get('#profileName').textContent,'Alex');assert.equal(mockProfile.avatar,'preset:elliot');assert.equal(get('#avatarImage').src,'elliot.webp');assert.equal(get('#avatarImage').hidden,false);
 assert.equal(get('#profileFocus').textContent,'◈ Cybersecurity');
 assert.equal(mockProfile.xp,120);
 assert.equal(storage.has('cos-profile-v1:test'),false);
 assert.equal(vm.runInContext("user='other';getProfile().xp",ctx),0);
 vm.runInContext("user='test'",ctx);get('#navLearn').onclick();
 console.log('Profile state passed: XP, accuracy, completed quiz, history, editing, account isolation.');
 // Strict local selection neither fetches cache nor requests an AI provider.
 const before=requests.length;
 await vm.runInContext("document.querySelector('#source').value='local';topic='Python';level='easy';count=500;start()",ctx);
 assert.equal(requests.length,before);
 assert.match(get('#status').textContent,/Offline: .*500/);
 await vm.runInContext("count=10;start()",ctx);
 assert.equal(requests.length,before);
 assert.equal(vm.runInContext('questions.length',ctx),10);
 assert.ok(vm.runInContext("questions[0].curated && !!questions[0].code",ctx));
 assert.equal(get('#questionCode').hidden,false);
 console.log('Strict offline count, real code display, no network passed.');
 // Count buttons reflect the exact selected bank (including >500 and non-round maxima).
 vm.runInContext("lang='hy';topic='Linux';level='easy';count=150;dashboard()",ctx);
 const localEasy=vm.runInContext("offlinePool('Linux','easy',[],'hy').length",ctx);
 assert.equal(get('#counts').children.at(-1).textContent,localEasy);
 assert.ok(get('#counts').children.every(b=>b.textContent<=localEasy));
 assert.equal(vm.runInContext('count',ctx),localEasy);
 assert.match(get('#start').textContent,new RegExp(String(localEasy)));
 get('#levels').children[1].onclick();
 assert.equal(get('#counts').children.at(-1).textContent,vm.runInContext("offlinePool('Linux','medium',[],'hy').length",ctx));
 get('#lang').value='en';get('#lang').onchange();
 assert.equal(get('#counts').children.at(-1).textContent,vm.runInContext("offlinePool('Linux','medium',[],'en').length",ctx));
 vm.runInContext("topic='AWS';level='easy';dashboard()",ctx);
 const awsMax=vm.runInContext("offlinePool('AWS','easy',[],'en').length",ctx);
 assert.equal(get('#counts').children.at(-1).textContent,awsMax);
 get('#counts').children.at(-1).onclick();
 assert.equal(vm.runInContext('count',ctx),awsMax);
 assert.deepEqual(Array.from(vm.runInContext("countChoices(800,'local').slice(-3)",ctx)),[500,750,800]);
 assert.deepEqual(Array.from(vm.runInContext("countChoices(0,'local')",ctx)),[]);
 get('#source').value='ai';get('#source').onchange();
 assert.equal(get('#counts').children.at(-1).textContent,500);
 assert.equal(vm.runInContext('count',ctx),500);
 get('#source').value='local';get('#source').onchange();
 get('#counts').children.at(-1).onclick();
 await vm.runInContext('start()',ctx);
 assert.equal(vm.runInContext('questions.length',ctx),awsMax);
 assert.equal(requests.length,before);
 console.log('Dynamic local counts, language/difficulty changes, exact maximum-question quiz, 800-question option and AI limit passed.');

 await vm.runInContext("topic='AWS';count=500;start()",ctx);
 assert.equal(requests.length,before);
 assert.equal(vm.runInContext('questions.length',ctx),500);
 assert.equal(vm.runInContext('new Set(questions.map(q=>q.q)).size',ctx),500);
 assert.ok(vm.runInContext("questions.every(q=>!q.code)",ctx));
 console.log('AWS Easy: 500 unique topic questions with no network passed.');
 vm.runInContext("topic='Python'",ctx);
 // A failed AI batch fills with verified local questions when sufficient.
 const ai=vm.runInContext("document.querySelector('#source').value='ai'; count=250; start()",ctx);
 requests[before].resolve({ok:true,json:async()=>({questions:[make(1),make(2),make(3)],source:'ai'})});
 await tick();
 requests[before+1].resolve({ok:false,json:async()=>({error:'Quota reached'})});
 await ai;
 for(let i=0;i<3;i++){get('#answers').children.find(b=>b.textContent==='A').onclick();if(i<2)get('#next').onclick();}
 assert.equal(get('#next').disabled,false);
 assert.equal(get('#counter').textContent,'QUESTION 3 / 250');
 assert.equal(vm.runInContext('questions.length',ctx),250);
 assert.equal(vm.runInContext('offlineFallback',ctx),true);
 console.log('Partial AI batch safely completes from local pool.');
 assert.ok(vm.runInContext("keys.every(k=>['medium','hard'].every(l=>offlinePool(k,l).length>=3))",ctx));
 for(const l of ['hy','ru','fr','de','cs','zh','es','pt','en']){
  vm.runInContext("dashboard();document.querySelector('#lang').value="+JSON.stringify(l)+";document.querySelector('#lang').onchange()",ctx);
  assert.equal(get('#countLabel').textContent,vm.runInContext("UI[lang].count",ctx));
  assert.equal(get('#loginTab').textContent,vm.runInContext("UI[lang].login",ctx));
  assert.equal(get('#navProfile').textContent,vm.runInContext("profileText[lang].profile",ctx));
  assert.ok(vm.runInContext("UI_KEYS.every(k=>UI[lang][k]) && PRACTICE_KEYS.every(k=>PRACTICE_UI[lang][k])",ctx));
  assert.ok(vm.runInContext("PROFILE_KEYS.every(k=>profileText[lang][k])",ctx) || ['hy','ru','en'].includes(l));
 }
 assert.ok(vm.runInContext('keys.every(k=>PRACTICE_BANK[k]?.length>0)',ctx));
 assert.ok(vm.runInContext("Object.values(PRACTICE_BANK).flat().every(t=>t.answers.every(a=>practiceMatch(t,a))&&!practiceMatch(t,'nonsense!'))",ctx));
 vm.runInContext("topic='Python';dashboard()",ctx);
 get('#openPractice').onclick();
 assert.equal(get('#practiceScreen').hidden,false);
 get('#codeEditor').value=vm.runInContext('taskNow().answers[0]',ctx);get('#checkCode').onclick();
 assert.equal(get('#practiceFeedback').className,'practice-success');
 get('#practiceBack').onclick();
 vm.runInContext("topic='Linux';dashboard()",ctx);
 get('#openPractice').onclick();get('#terminalInput').value='pwd';get('#terminalForm').onsubmit({preventDefault(){}});
 assert.equal(get('#practiceFeedback').className,'practice-success');
 get('#terminalInput').value='wrong';get('#terminalForm').onsubmit({preventDefault(){}});
 assert.equal(get('#practiceFeedback').className,'practice-error');
 vm.runInContext("welcomeUser()",ctx);
 assert.equal(get('#welcomeScreen').hidden,false);get('#letsGo').onclick();
 console.log('Welcome, all topic practice pools, editor, terminal and quiz review passed.');
 console.log('All 9 language dictionaries and medium/hard minimum verified.');
 const h=vm.runInContext("topic='Git';level='hard';count=75;document.querySelector('#source').value='hybrid';start()",ctx);
 await tick();
 assert.equal(get('#quiz').hidden,false);
 for(let i=0;i<10 && vm.runInContext('generating',ctx);i++){
  const r=requests.at(-1);
  if(!r.done){r.done=true;r.resolve({ok:true,json:async()=>({questions:Array.from({length:r.data.count},(_,j)=>make(9000+i*100+j)),source:'ai'})});}
  await tick();
 }
 await h;assert.equal(vm.runInContext('questions.length',ctx),75);
 console.log('Hybrid fills exact target with unique AI batches.');
 vm.runInContext("show('login');authModeSet('register')",ctx);
 get('#name').value='ubuntu';get('#email').value='ubuntu@example.com';get('#birthDate').value='';
 get('#password').value='ubuntu-password';get('#confirmPassword').value='wrong';
 await get('#loginForm').onsubmit({preventDefault(){}});
 assert.equal(authCalls.length,0);assert.equal(get('#authStatus').className,'auth-error');
 get('#confirmPassword').value='ubuntu-password';get('#regDarlene').onclick();
 failAuth=true;await get('#loginForm').onsubmit({preventDefault(){}});
 assert.match(get('#authStatus').textContent,/server/);
 failAuth=false;await get('#loginForm').onsubmit({preventDefault(){}});
 assert.equal(authCalls.length,2);assert.ok(authCalls.every(a=>a.url==='/api/auth/register' && a.data.avatar_preset==='darlene'));
 assert.equal(get('#welcomeScreen').hidden,false);assert.equal(get('#dashboard').hidden,true);
 assert.equal(get('#welcomeRain').children.length,17);
 await new Promise(r=>setTimeout(r,2600));
 assert.equal(get('#dashboard').hidden,false);assert.equal(get('#welcomeScreen').hidden,true);
 assert.equal(get('#accountCreated').hidden,false);assert.match(get('#accountCreated').textContent,/saved/);
 assert.equal(get('#password').value,'');assert.equal(get('#confirmPassword').value,'');
 assert.match(get('#welcome').textContent,/ubuntu/);
 console.log('Registration validation, animated welcome, automatic entry and saved confirmation passed.');
 for(const lng of ['hy','ru','fr','de','cs','zh','es','pt']){
  const counts=vm.runInContext("keys.flatMap(k=>levels.map(l=>offlinePool(k,l,[],"+JSON.stringify(lng)+").length))",ctx);
  assert.ok(Math.min(...counts)>=1, lng+' minimum '+Math.min(...counts));
  assert.ok(vm.runInContext("keys.every(k=>levels.every(l=>offlinePool(k,l,[],"+JSON.stringify(lng)+").every(q=>q.language==="+JSON.stringify(lng)+"&&q.options.includes(q.a))))",ctx));
  console.log(lng+' localized entries: '+counts.reduce((a,b)=>a+b,0)+', minimum per subject/difficulty: '+Math.min(...counts));
 }
 vm.runInContext("lang='hy';topic='Python';level='hard';count=10;document.querySelector('#source').value='local';dashboard()",ctx);
 await vm.runInContext('start()',ctx);
 assert.match(get('#question').textContent,/[\u0530-\u058f]/);
 assert.equal(vm.runInContext('questions.length',ctx),10);
 assert.ok(vm.runInContext("offlinePool('Python','hard',[],'hy').every(q=>q.curated)&&offlinePool('Python','hard',[],'hy').filter(q=>q.code).length>=45",ctx));
 get('#lang').value='ru';get('#lang').onchange();
 assert.equal(get('#dashboard').hidden,false);
 assert.equal(get('#quiz').hidden,true);
 console.log('Armenian offline Hard quiz, translated code prompts and language-switch restart passed.');
}
main().catch(e=>{console.error(e);process.exitCode=1});
