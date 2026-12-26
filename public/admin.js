'use strict';
const $=id=>document.getElementById(id);
const words={
en:{heading:'Administration',back:'Back to learning',refresh:'Refresh',accounts:'Registered accounts',admins:'Administrators',blocked:'Blocked accounts',quizzes:'Completed tests',users:'Users',username:'Username',email:'Email',role:'Role',state:'Status',tests:'Tests',last:'Last login',action:'Action',search:'Search',placeholder:'Search username or email',prev:'Previous',next:'Next',close:'Close',results:'Recent results',audit:'Administrative activity',time:'Time',actor:'Administrator',target:'Account',active:'Active',blockedState:'Blocked',view:'Details',birth:'Birth date',created:'Registered',display:'Display name',bio:'Bio',focus:'Focus',avatar:'Avatar',block:'Block account',unblock:'Unblock account',confirm:'Change account status?',empty:'No records',topic:'Topic',level:'Level',score:'Score',date:'Date',loading:'Loading…',fail:'Request failed',user:'User',admin:'Admin'},
hy:{heading:'Կառավարման վահանակ',back:'Վերադառնալ ուսուցմանը',refresh:'Թարմացնել',accounts:'Գրանցված հաշիվներ',admins:'Ադմիններ',blocked:'Արգելափակված հաշիվներ',quizzes:'Ավարտված թեստեր',users:'Օգտատերեր',username:'Օգտանուն',email:'Էլ․ փոստ',role:'Իրավունք',state:'Կարգավիճակ',tests:'Թեստեր',last:'Վերջին մուտք',action:'Գործողություն',search:'Որոնել',placeholder:'Որոնել անունով կամ էլ․ փոստով',prev:'Նախորդ',next:'Հաջորդ',close:'Փակել',results:'Վերջին արդյունքները',audit:'Ադմինի գործողությունները',time:'Ժամանակ',actor:'Ադմին',target:'Հաշիվ',active:'Ակտիվ',blockedState:'Արգելափակված',view:'Մանրամասներ',birth:'Ծննդյան ամսաթիվ',created:'Գրանցման ամսաթիվ',display:'Ցուցադրվող անուն',bio:'Նկարագրություն',focus:'Ուղղություն',avatar:'Ավատար',block:'Արգելափակել հաշիվը',unblock:'Ապաշրջափակել հաշիվը',confirm:'Փոխե՞լ հաշվի կարգավիճակը։',empty:'Տվյալներ չկան',topic:'Թեմա',level:'Մակարդակ',score:'Միավոր',date:'Ամսաթիվ',loading:'Բեռնվում է…',fail:'Հարցումը ձախողվեց',user:'Օգտատեր',admin:'Ադմին'},
ru:{heading:'Панель администратора',back:'К обучению',refresh:'Обновить',accounts:'Аккаунты',admins:'Администраторы',blocked:'Заблокированные',quizzes:'Завершённые тесты',users:'Пользователи',username:'Имя',email:'Почта',role:'Роль',state:'Статус',tests:'Тесты',last:'Последний вход',action:'Действие',search:'Поиск',placeholder:'Поиск по имени или почте',prev:'Назад',next:'Далее',close:'Закрыть',results:'Последние результаты',audit:'Действия администраторов',time:'Время',actor:'Администратор',target:'Аккаунт',active:'Активен',blockedState:'Заблокирован',view:'Подробнее',birth:'Дата рождения',created:'Регистрация',display:'Имя профиля',bio:'О себе',focus:'Направление',avatar:'Аватар',block:'Заблокировать',unblock:'Разблокировать',confirm:'Изменить статус аккаунта?',empty:'Нет записей',topic:'Тема',level:'Уровень',score:'Результат',date:'Дата',loading:'Загрузка…',fail:'Ошибка запроса',user:'Пользователь',admin:'Админ'}
};
let lang=localStorage.getItem('cq-lang')||'en';if(!words[lang])lang='en';
let page=0,total=0,selected=null,serial=0,detailSerial=0,mutating=false;
const t=k=>words[lang][k]||words.en[k]||k;
function node(tag,text,cls){const e=document.createElement(tag);if(text!=null)e.textContent=text;if(cls)e.className=cls;return e}
function value(v){return v==null||v===''?'—':String(v)}
function stamp(v){if(!v)return '—';const d=new Date(v);return isNaN(d)?v:d.toLocaleString(lang==='hy'?'hy-AM':lang)}
async function api(action,body={}){
 const res=await fetch('/api/admin/'+action,{method:'POST',credentials:'same-origin',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
 if(res.status===401||res.status===403){document.querySelector('main').replaceChildren(node('p',res.status===401?'401 — Sign in again':'403 — Forbidden'));throw Error('Access denied')}
 const result=await res.json();if(!res.ok)throw Error(result.error||t('fail'));return result;
}
function labels(){document.documentElement.lang=lang;document.querySelectorAll('[data-t]').forEach(e=>{e.textContent=t(e.dataset.t)});$('search').placeholder=t('placeholder');$('search').setAttribute('aria-label',t('placeholder'));}
function cell(row,content){const e=node('td');if(content instanceof Node)e.append(content);else e.textContent=value(content);row.append(e)}
function empty(tbody,n){const tr=node('tr'),td=node('td',t('empty'));td.colSpan=n;tr.append(td);tbody.append(tr)}
async function refresh(){
 const id=++serial;$('status').textContent=t('loading');
 try{
  const d=await api('users',{search:$('search').value,page});if(id!==serial)return;
  total=d.total;page=d.page;$('adminName').textContent=d.admin;
  for(const [key,el] of [['accounts','accountCount'],['admins','adminsCount'],['blocked','blockedCount'],['quizzes','quizCount']])$(el).textContent=d.stats[key];
  $('users').replaceChildren();if(!d.users.length)empty($('users'),8);
  for(const u of d.users){
   const row=node('tr');cell(row,u.name);cell(row,u.email);cell(row,node('span',t(u.role),'badge '+(u.role==='admin'?'admin':'')));cell(row,node('span',t(u.disabled?'blockedState':'active'),'badge '+(u.disabled?'blocked':'')));
   cell(row,u.xp);cell(row,u.tests);cell(row,stamp(u.last_login));const b=node('button',t('view'));b.type='button';b.onclick=()=>detail(u.key);cell(row,b);$('users').append(row);
  }
  $('pageInfo').textContent=total?(page*50+1)+'–'+Math.min((page+1)*50,total)+' / '+total:'0';$('prev').disabled=page===0;$('next').disabled=(page+1)*50>=total;$('status').textContent='';
 }catch(e){if(id===serial&&$('status'))$('status').textContent=e.message}
}
async function reports(){try{const d=await api('reports');$('reportHeading').textContent=lang==='hy'?'Հարցերի վերաբերյալ հաղորդումներ':lang==='ru'?'Жалобы на вопросы':'Question reports';$('reports').replaceChildren();if(!d.reports.length)empty($('reports'),4);for(const r of d.reports){const row=node('tr');[r.account,r.topic,r.reason,stamp(r.date)].forEach(v=>cell(row,v));$('reports').append(row)}}catch(e){if($('status'))$('status').textContent=e.message}}
async function audit(){try{const d=await api('audit');$('audit').replaceChildren();if(!d.events.length)empty($('audit'),4);for(const e of d.events){const tr=node('tr');[stamp(e.created_at),e.actor,e.target,e.action].forEach(v=>cell(tr,v));$('audit').append(tr)}}catch(e){if($('status'))$('status').textContent=e.message}}
function field(label,v){const e=node('div',null,'detail-cell');e.append(node('span',label));if(v instanceof Node)e.append(v);else e.append(node('strong',value(v)));return e}
async function detail(key){
 const id=++detailSerial;selected=null;$('block').hidden=true;
 try{
  const d=await api('detail',{key});if(id!==detailSerial)return;const u=d.user,p=d.profile;selected=u;
  $('detailTitle').textContent=u.name;$('detailData').replaceChildren();
  const fields=[['username',u.name],['email',u.email],['role',t(u.role)],['state',t(u.disabled?'blockedState':'active')],['birth',u.birth_date],['created',stamp(u.created_at)],['last',stamp(u.last_login)],['display',p.display_name],['bio',p.bio],['focus',p.focus]];
  for(const [k,v] of fields)$('detailData').append(field(t(k),v));
  if(p.avatar==='preset:elliot'||p.avatar==='preset:darlene'){const img=node('img');img.src=p.avatar==='preset:elliot'?'/elliot.webp':'/darlene.webp';img.alt=p.avatar.slice(7);$('detailData').append(field(t('avatar'),img))}
  const table=node('table'),head=node('thead'),row=node('tr');for(const k of ['topic','level','score','XP','date'])row.append(node('th',t(k)));head.append(row);table.append(head);
  const body=node('tbody');if(!d.results.length)empty(body,5);for(const r of d.results){const tr=node('tr');[r.topic,r.level,r.score+' / '+r.total,r.xp,stamp(r.date)].forEach(v=>cell(tr,v));body.append(tr)}table.append(body);$('results').replaceChildren(table);
  $('block').hidden=u.role==='admin';$('block').textContent=t(u.disabled?'unblock':'block');$('details').hidden=false;$('details').scrollIntoView({behavior:'smooth',block:'nearest'});
 }catch(e){if($('status'))$('status').textContent=e.message}
}
$('block').onclick=async()=>{if(!selected||mutating||!confirm(t('confirm')))return;const u=selected;mutating=true;$('block').disabled=true;try{await api('status',{key:u.key,disabled:!u.disabled});await refresh();await audit();await detail(u.key)}catch(e){if($('status'))$('status').textContent=e.message}finally{mutating=false;if($('block'))$('block').disabled=false}};
$('closeDetail').onclick=()=>{++detailSerial;selected=null;$('details').hidden=true};
$('searchForm').onsubmit=e=>{e.preventDefault();page=0;refresh()};
$('prev').onclick=()=>{if(page>0){page--;refresh()}};
$('next').onclick=()=>{if((page+1)*50<total){page++;refresh()}};
$('refresh').onclick=()=>{refresh();audit();reports();if(selected)detail(selected.key)};
$('language').value=lang;$('language').onchange=()=>{lang=$('language').value;labels();refresh();audit();reports();if(selected)detail(selected.key)};
labels();refresh();audit();reports();
