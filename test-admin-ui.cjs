const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs');
class E{constructor(tag='div'){this.tag=tag;this.children=[];this.dataset={};this.value='';this.disabled=false;this.hidden=false;this.textContent='';}
 append(...a){this.children.push(...a)}replaceChildren(...a){this.children=a}setAttribute(){}scrollIntoView(){}}
const elems=new Map(),get=id=>{if(!elems.has(id))elems.set(id,new E());return elems.get(id)};
let blocked=false,events=[];const user={key:'student',name:'Student',email:'student@example.test',role:'user',disabled:0,xp:100,tests:2,last_login:'2026-12-25'};
async function fetch(url,options){const action=url.split('/').at(-1),data=JSON.parse(options.body);let res;
 if(action==='users')res={users:[{...user,disabled:+blocked}],page:0,total:1,stats:{accounts:2,admins:1,blocked:+blocked,quizzes:2},admin:'Owner'};
 else if(action==='audit')res={events};
 else if(action==='reports')res={reports:[]};
 else if(action==='detail')res={user:{...user,disabled:+blocked},profile:{avatar:'preset:elliot'},results:[{topic:'Python',level:'medium',score:8,total:10,xp:100,date:'2026-12-25'}]};
 else if(action==='status'){blocked=data.disabled;events.push({actor:'owner',target:'student',action:blocked?'block':'unblock'});res={ok:true}}
 return {ok:true,status:200,json:async()=>res};
}
const ctx=vm.createContext({document:{getElementById:get,createElement:t=>new E(t),documentElement:{},querySelectorAll:()=>[]},localStorage:{getItem:()=> 'en'},Node:E,fetch,confirm:()=>true,console});
vm.runInContext(fs.readFileSync('public/admin.js','utf8'),ctx);
const next=()=>new Promise(r=>setImmediate(r));
(async()=>{await next();assert.equal(get('accountCount').textContent,2);assert.equal(get('users').children.length,1);
 const row=get('users').children[0];row.children.at(-1).children[0].onclick();await next();
 assert.equal(get('detailTitle').textContent,'Student');assert.equal(get('block').hidden,false);
 await get('block').onclick();assert.equal(blocked,true);assert.equal(get('blockedCount').textContent,1);assert.equal(get('block').textContent,'Unblock account');
 await get('block').onclick();assert.equal(blocked,false);assert.equal(get('block').textContent,'Block account');
 get('language').value='hy';get('language').onchange();await next();assert.equal(get('block').textContent,'Արգելափակել հաշիվը');
 console.log('Admin UI simulated: list/detail/block/unblock and localization passed.');
})().catch(e=>{console.error(e);process.exitCode=1});
