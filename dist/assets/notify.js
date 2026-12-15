(function(){'use strict';
var MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],MONL=['January','February','March','April','May','June','July','August','September','October','November','December'],DAY=86400000;
function el(t,c,tx){var e=document.createElement(t);if(c)e.className=c;if(tx!=null)e.textContent=tx;return e;}
function istToday(){var p=new Intl.DateTimeFormat('en-CA',{timeZone:'Asia/Kolkata',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date()).split('-');return Date.UTC(+p[0],+p[1]-1,+p[2]);}
function parts(t){var x=new Date(t);return{y:x.getUTCFullYear(),m:x.getUTCMonth()+1,d:x.getUTCDate()};}
function fmt(t){var p=parts(t);return p.d+' '+MON[p.m-1]+' '+p.y;}
function mk(y,m,d){return Date.UTC(y,m-1,Math.min(d,new Date(Date.UTC(y,m,0)).getUTCDate()));}
function iso(s){var a=s.split('-');return Date.UTC(+a[0],+a[1]-1,+a[2]);}
function fy(a){return 'FY '+a+'-'+String((a+1)%100).padStart(2,'0');}
var T=istToday();
/* ---- Statutory deadline engine: uses ONLY the verified rules (v==='s') of the site's compliance data ---- */
function deadlines(D){var out=[],W0=T-40*DAY,W1=T+60*DAY,y0=parts(W0).y-1,y1=parts(W1).y+1;
 D.rules.forEach(function(r){if(r.v!=='s')return;var s=r.s;
  function add(t,per,o){if(t>=W0&&t<=W1)out.push({t:t,per:per,r:r,ext:o&&o.ext});}
  var y,m;
  if(s.t==='M'){for(y=y0;y<=y1;y++)for(m=1;m<=12;m++){if(s.months&&s.months.indexOf(m)<0)continue;var d=(s.ex&&s.ex[m])||s.d,pm=m===1?12:m-1,py=m===1?y-1:y;add(mk(y,m,d),MONL[pm-1]+' '+py);}}
  else if(s.t==='Q'){var QL={1:'Oct-Dec',4:'Jan-Mar',7:'Apr-Jun',10:'Jul-Sep'};for(y=y0;y<=y1;y++)s.months.forEach(function(mm){add(mk(y,mm,s.d),QL[mm]+' '+(mm===1?y-1:y));});}
  else if(s.t==='Y'){for(y=y0;y<=y1;y++){var a=s.lab==='cur'?(s.m>=4?y:y-1):y-1;add(mk(y,s.m,s.d),fy(a));}}
  else if(s.t==='Y2'){for(y=y0;y<=y1;y++){add(mk(y,s.a[0],s.a[1]),fy(y));add(mk(y,s.b[0],s.b[1]),fy(y-1));}}
  else if(s.t==='M30'){for(y=y0;y<=y1;y++)for(m=1;m<=12;m++)add(Date.UTC(y,m,0)+30*DAY,MONL[m-1]+' '+y);}
  else if(s.t==='X'){s.items.forEach(function(it){add(iso(it.date),it.per,it);});}
 });
 out.forEach(function(o){o.dl=Math.round((o.t-T)/DAY);});
 out.sort(function(a,b){return a.t-b.t||a.r.n.localeCompare(b.r.n);});return out;}
var CAT={GST:'GST',IT:'Income Tax',TDS:'TDS / TCS',MCA:'MCA / ROC',LLP:'LLP',EPF:'EPFO / ESIC',PT:'West Bengal PT',OTH:'Other'};
function boot(D){
 var DL=D?deadlines(D):[];
 var upcoming=DL.filter(function(o){return o.dl>=0&&o.dl<=14;}).slice(0,10);
 var overdue=DL.filter(function(o){return o.dl<0&&o.dl>=-30;}).slice(-5).reverse();
 var ups=(D&&D.updates?D.updates.slice().sort(function(a,b){return a.d<b.d?1:-1;}).slice(0,5):[]);
 var nextOne=DL.filter(function(o){return o.dl>=0;})[0];
 window.MDV_NT={DL:DL,T:T};try{document.dispatchEvent(new Event('mdv-nt'));}catch(e){}
 ticker(nextOne);bell(upcoming,overdue,ups);if(/(^|\/)(index\.html)?$/.test(location.pathname))slider();}
/* ---- Ticker: one message at a time, every 10 s ---- */
function ticker(nx){var hd=document.querySelector('header.hd');if(!hd||document.querySelector('.nt-bar'))return;
 var BASE=[['Important Income Tax Return Filing Deadlines: Check Applicable Due Dates.','income-tax.html'],['GST Return Filing: Review Upcoming GSTR-1 and GSTR-3B Deadlines.','gst-consultancy.html'],['ROC & MCA Annual Compliance: Check Upcoming Statutory Filing Obligations.','corporate-governance-compliance.html'],['West Bengal Professional Tax: Review Applicable Payment and Return Deadlines.','west-bengal-taxation.html'],['EPFO Monthly ECR: Complete Applicable PF Contribution Compliance.','payroll-professional-tax.html#social-security'],['ESIC Monthly Contributions: Review Applicable Payment Deadlines.','payroll-professional-tax.html#social-security'],['Important Government Notifications: Explore the Latest Regulatory Updates.','news.html']].map(function(m){return{t:m[0],h:m[1],p:'n'};});
 var CURATED=[];(window.MC_DATA&&MC_DATA.updates||[]).slice().sort(function(a,b){return a.d<b.d?1:-1;}).slice(0,2).forEach(function(u){CURATED.push({t:u.t,h:u.url||'news.html',p:'i',meta:(u.src||'Official source')+' · '+fmt(iso(u.d))});});
 var DLM=null;if(nx){var urg=nx.dl<=3;DLM={t:'Next verified due date: '+nx.r.n+' ('+nx.per+') on '+fmt(nx.t)+(nx.dl===0?', due today.':', in '+nx.dl+' day'+(nx.dl===1?'':'s')+'.'),h:'services.html#compliance-centre',p:urg?'u':'i',meta:'Statutory deadline · '+(CAT[nx.r.c]||nx.r.c)};}
 var FEED=[],WARN=null,M=[];
 function build(){var seen={},out=[];function add(m){var k=m.t.toLowerCase().replace(/\W+/g,'');if(seen[k])return;seen[k]=1;out.push(m);}
  var live=FEED.slice().sort(function(a,b){var o={u:0,i:1,n:2};return o[a.p]-o[b.p];});
  if(DLM&&DLM.p==='u')add(DLM);live.filter(function(m){return m.p==='u';}).forEach(add);
  if(WARN)add(WARN);
  if(DLM&&DLM.p!=='u')add(DLM);live.filter(function(m){return m.p!=='u';}).forEach(add);
  CURATED.forEach(add);BASE.forEach(add);return out;}
 var bar=el('div','nt-bar');bar.setAttribute('role','region');bar.setAttribute('aria-label','Compliance announcements');var inn=el('div','nt-in');
 var pv=el('button','nt-ar','‹'),nx2=el('button','nt-ar','›'),ps=el('button','nt-ar nt-ps','❚❚'),ic=el('span','nt-ic');pv.type=nx2.type=ps.type='button';
 pv.setAttribute('aria-label','Previous announcement');nx2.setAttribute('aria-label','Next announcement');ps.setAttribute('aria-label','Pause announcements');
 ic.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9a6 6 0 1 1 12 0c0 5 2 6 2 7H4c0-1 2-2 2-7z"/><path d="M10 19a2 2 0 0 0 4 0"/></svg>';
 var win=el('div','nt-win'),tr=el('div','nt-track');
 var PL={u:'Urgent',i:'Important',w:'Status'};
 function paint(){M=build();tr.textContent='';M.forEach(function(m){var it=el('div','nt-it');if(m.p!=='n'){var c=el('span','nt-pr '+m.p,PL[m.p]||'');it.appendChild(c);}
  var a=el('a',null,m.t);a.href=m.h;if(/^https?:/.test(m.h)){a.target='_blank';a.rel='noopener noreferrer';}it.appendChild(a);if(m.meta)it.appendChild(el('span','nt-meta',m.meta));tr.appendChild(it);});}
 paint();
 win.appendChild(tr);inn.appendChild(pv);inn.appendChild(ic);inn.appendChild(win);inn.appendChild(ps);inn.appendChild(nx2);bar.appendChild(inn);hd.parentNode.insertBefore(bar,hd.nextSibling);
 var i=0,hov=false,manual=false;function go(n){i=(n+M.length)%M.length;tr.style.transform='translateX(-'+(i*100)+'%)';bar.classList.toggle('urg',!!M[i]&&M[i].p==='u');}
 go(0);
 pv.addEventListener('click',function(){go(i-1);});nx2.addEventListener('click',function(){go(i+1);});
 ps.addEventListener('click',function(){manual=!manual;ps.textContent=manual?'▶':'❚❚';ps.setAttribute('aria-label',manual?'Resume announcements':'Pause announcements');});
 bar.addEventListener('mouseenter',function(){hov=true;});bar.addEventListener('mouseleave',function(){hov=false;});bar.addEventListener('focusin',function(){hov=true;});bar.addEventListener('focusout',function(){hov=false;});
 setInterval(function(){if(!hov&&!manual&&!document.hidden)go(i+1);},10000);
 /* ---- Automated official feed (data/ticker-feed.json, written by the scheduled collector). Nothing is shown unless it was read from an official source. ---- */
 function jget(u){var ac=window.AbortController?new AbortController():null,t=setTimeout(function(){if(ac)ac.abort();},6000);return fetch(u,{cache:'no-cache',signal:ac?ac.signal:undefined}).then(function(r){clearTimeout(t);if(!r.ok)throw 0;return r.json();});}
 var q='?t='+Math.floor(Date.now()/600000);
 Promise.all([jget('assets/ticker-feed.json'+q).catch(function(){return null;}),jget('assets/ticker-status.json'+q).catch(function(){return null;})]).then(function(r){
  var f=r[0],st=r[1],now=Date.now(),sd=function(s){var d=new Date(s);return isNaN(d)?null:d;};
  var ls=st&&st.last_success?sd(st.last_success):null,age=ls?(now-ls)/3600000:null;
  FEED=((f&&f.items)||[]).filter(function(x){return x&&x.official&&x.title&&/^https?:\/\//.test(x.link||'')&&(!x.expires||sd(x.expires+'T23:59:59+05:30')>=now);}).slice(0,12).map(function(x){
   var dd=x.published||x.first_seen,m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(dd||'');
   return{t:x.title,h:x.link,p:x.priority==='Urgent'?'u':x.priority==='Important'?'i':'n',meta:x.category+' · '+(m?fmt(Date.UTC(+m[1],+m[2]-1,+m[3]))+(x.published?'':' (first seen)'):'')+' · '+(x.authority||x.source)};});
  if(!st){}else if(!ls)WARN={t:'Live regulatory feed is being connected. Only MADIVA’s verified statutory due dates are shown; no unverified news is displayed.',h:'news.html',p:'w'};
  else if(age>36)WARN={t:'Live update could not be refreshed. Last successful update: '+fmt(Date.UTC(ls.getUTCFullYear(),ls.getUTCMonth(),ls.getUTCDate()))+'.',h:'news.html',p:'w'};
  paint();go(0);});}
/* ---- Bell ---- */
function store(){try{return JSON.parse(localStorage.getItem('mdv_nt_read')||'[]');}catch(e){return[];}}
function save(a){try{localStorage.setItem('mdv_nt_read',JSON.stringify(a.slice(-300)));}catch(e){}}
function bell(up,ov,ups){var hin=document.querySelector('.hd-in');if(!hin||document.querySelector('.bl-wrap'))return;
 var items=[];
 ov.forEach(function(o){items.push({id:'o|'+o.r.id+'|'+o.t,g:'Overdue / date passed',tag:['o','Date passed'],t:o.r.n+' ('+o.per+')',s:'Due '+fmt(o.t)+'. Date passed '+(-o.dl)+' day'+(o.dl===-1?'':'s')+' ago. Filing status unknown: confirm in your records.',dept:CAT[o.r.c]||o.r.c,url:o.r.pu,ext:1});});
 up.forEach(function(o){var rem=(o.dl===7||o.dl===3||o.dl===1)?o.dl+'-day reminder':(o.dl===0?'Due today':'In '+o.dl+' days');items.push({id:'d|'+o.r.id+'|'+o.t+'|'+(o.dl===7||o.dl===3||o.dl===1?o.dl:'x'),g:'Upcoming statutory deadlines',tag:['r',rem],t:o.r.n+' ('+o.per+')',s:'Due '+fmt(o.t)+' (IST)'+(o.ext?'. Extended date.':'')+'. Source: '+(o.r.pn||'official portal')+'.',dept:CAT[o.r.c]||o.r.c,url:o.r.pu,ext:1});});
 ups.forEach(function(u){items.push({id:'u|'+u.ref+'|'+u.d,g:'Recent regulatory updates',tag:['d',fmt(iso(u.d))],t:u.t,s:(u.src||'Official source')+'. '+(u.ref||''),dept:u.src||'Government',url:u.url,ext:/^https?:/.test(u.url||'')});});
 var wrap=el('div','bl-wrap'),btn=el('button','bl-btn');btn.type='button';btn.setAttribute('aria-label','Notifications');btn.setAttribute('aria-expanded','false');
 btn.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9a6 6 0 1 1 12 0c0 5 2 6 2 7H4c0-1 2-2 2-7z"/><path d="M10 19a2 2 0 0 0 4 0"/></svg>';
 var cnt=el('span','bl-n','0');btn.appendChild(cnt);var pan=el('div','bl-p');pan.setAttribute('role','dialog');pan.setAttribute('aria-label','Notifications');
 wrap.appendChild(btn);wrap.appendChild(pan);var qa=hin.querySelector('.qa'),burger=hin.querySelector('.burger');if(qa)qa.insertBefore(wrap,qa.querySelector('.qa-login')||null);else hin.insertBefore(wrap,burger||null);
 function render(){var rd=store(),un=0;pan.innerHTML='';var h=el('div','bl-h');h.appendChild(el('b',null,'Notifications'));var mk2=el('button',null,'Mark all as read');mk2.type='button';mk2.addEventListener('click',function(){save(rd.concat(items.map(function(x){return x.id;})));render();});h.appendChild(mk2);pan.appendChild(h);
  var g='';if(!items.length)pan.appendChild(el('div','bl-e','No deadlines in the next 14 days and no recent updates to show.'));
  items.forEach(function(x){var isun=rd.indexOf(x.id)<0;if(isun)un++;if(x.g!==g){g=x.g;pan.appendChild(el('div','bl-s',g));}
   var a=el('a','bl-i'+(isun?' un':''));a.href=x.url||'services.html#compliance-centre';if(x.ext){a.target='_blank';a.rel='noopener noreferrer';}
   var b=el('b');b.appendChild(el('span','bl-t '+x.tag[0],x.tag[1]));b.appendChild(document.createTextNode(x.t));a.appendChild(b);a.appendChild(el('small',null,x.dept+' · '+x.s));
   a.addEventListener('click',function(){var r2=store();if(r2.indexOf(x.id)<0){r2.push(x.id);save(r2);}});pan.appendChild(a);});
  var f=el('div','bl-f');f.innerHTML='Dates come from the verified entries of our <a href="services.html#compliance-centre">compliance calendar</a>. Check the official portal before filing. Public information only; no client data.';pan.appendChild(f);
  cnt.textContent=un>99?'99+':String(un);cnt.style.display=un?'flex':'none';btn.setAttribute('aria-label','Notifications, '+un+' unread');}
 render();btn.addEventListener('click',function(e){e.stopPropagation();var o=pan.classList.toggle('open');btn.setAttribute('aria-expanded',o?'true':'false');});
 document.addEventListener('click',function(e){if(!wrap.contains(e.target)){pan.classList.remove('open');btn.setAttribute('aria-expanded','false');}});
 document.addEventListener('keydown',function(e){if(e.key==='Escape'){pan.classList.remove('open');btn.setAttribute('aria-expanded','false');}});}
/* ---- Homepage slider: 5 s, fade, arrows, dots, pause on hover ---- */
function slider(){var hero=document.querySelector('section.hero');if(!hero||hero.classList.contains('hs-on'))return;
 var U='https://images.unsplash.com/photo-';var Q='?auto=format&fit=crop&w=1920&q=80';
 var S=[['Income Tax Updates','Income Tax: check applicable return, advance tax and TDS due dates.','income-tax.html','1431540015161-0bf868a2d407'],['GST Notifications','GST: review GSTR-1 and GSTR-3B deadlines and official notifications.','gst-consultancy.html','1450101499163-c8848c66ca85'],['ROC & MCA Compliance','ROC and MCA: annual filings and company and LLP compliance.','corporate-governance-compliance.html','1454165804606-c3d57bc86b40'],['West Bengal Professional Tax','West Bengal Professional Tax: payment and return obligations.','west-bengal-taxation.html','1481437156560-3205f6a55735'],['EPFO & ESIC Updates','EPFO and ESIC: monthly contribution and ECR compliance resources.','payroll-professional-tax.html#social-security','1486406146926-c627a92ad1ab'],['Government Notifications','Important government notifications and circulars, read on official portals.','news.html','1497366811353-6870744d04b2'],['Statutory Due Dates','Important statutory due dates in our verified compliance calendar.','services.html#compliance-centre','1497366754035-f200968a6e72']];
 hero.classList.add('hs-on');var L=[];S.forEach(function(s,k){var d=el('div','hs-l'+(k===0?' on':''));d.setAttribute('aria-hidden','true');hero.insertBefore(d,hero.firstChild);L.push(d);});
 var bar=el('div','hs-bar'),inn=el('div','hs-in'),prev=el('button','hs-ar','‹'),next=el('button','hs-ar','›'),tag=el('span','hs-tag'),tx=el('a','hs-tx'),dots=el('div','hs-dots');
 prev.type=next.type='button';prev.setAttribute('aria-label','Previous announcement');next.setAttribute('aria-label','Next announcement');
 var B=[];S.forEach(function(s,k){var b=el('button');b.type='button';b.setAttribute('aria-label','Announcement '+(k+1)+': '+s[0]);b.addEventListener('click',function(){go(k);});dots.appendChild(b);B.push(b);});
 inn.appendChild(prev);inn.appendChild(tag);inn.appendChild(tx);inn.appendChild(dots);inn.appendChild(next);bar.appendChild(inn);hero.appendChild(bar);
 var i=0,paused=false;function load(k){}
 function go(n){L[i].classList.remove('on');B[i].removeAttribute('aria-current');i=(n+S.length)%S.length;load(i);load((i+1)%S.length);L[i].classList.add('on');B[i].setAttribute('aria-current','true');tag.textContent=S[i][0];tx.textContent=S[i][1];tx.href=S[i][2];}
 go(0);prev.addEventListener('click',function(){go(i-1);});next.addEventListener('click',function(){go(i+1);});
 hero.addEventListener('mouseenter',function(){paused=true;});hero.addEventListener('mouseleave',function(){paused=false;});hero.addEventListener('focusin',function(){paused=true;});hero.addEventListener('focusout',function(){paused=false;});
 setInterval(function(){if(!paused&&!document.hidden)go(i+1);},5000);}
function start(){if(window.MC_DATA){boot(window.MC_DATA);return;}var s=document.createElement('script');s.src='assets/compliance-data.js?v=20261213d';s.onload=function(){boot(window.MC_DATA);};s.onerror=function(){boot(null);};document.head.appendChild(s);}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
