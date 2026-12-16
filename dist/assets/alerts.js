/* MADIVA homepage alerts. Public data only. Dismiss = this visit; Don't show again = remembered per alert version in localStorage.
   A visitor's dismissal never affects statutory reminders or client notifications. */
(function(){'use strict';
if(!/(^|\/)(index\.html)?$/.test(location.pathname))return;
var URL_='https://mysdjdkgpwudrrrwdgag.supabase.co',KEY='sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5';
var MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],DAY=86400000,PRI={Urgent:0,Important:1,Normal:2},MAXSHOW=1,IDX=0;
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function fmtD(d){return d.getDate()+' '+MON[d.getMonth()]+' '+d.getFullYear();}
function jget(k){try{return JSON.parse(localStorage.getItem(k)||'null');}catch(e){return null;}}
function jset(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
function sget(){try{return JSON.parse(sessionStorage.getItem('mdv_al_dis')||'[]');}catch(e){return[];}}
function sset(v){try{sessionStorage.setItem('mdv_al_dis',JSON.stringify(v));}catch(e){}}
var HIDE=jget('mdv_al_hide')||{},DIS=sget(),ALL=[],wrap=null;
function okUrl(u){return typeof u==='string'&&/^https:\/\/[^\s<>"']+$/i.test(u);}
function icon(){var s='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3 2.5 20h19z"/><path d="M12 10v4.5"/><path d="M12 17.5v.01"/></svg>';var d=el('span','al-ic');d.innerHTML=s;return d;}
function visible(a){return !(HIDE[a.id]!=null&&HIDE[a.id]>=a.ver)&&DIS.indexOf(a.id)<0&&!(a.exp&&a.exp<new Date());}
function hiddenCount(){return ALL.filter(function(a){return !visible(a);}).length;}
function render(){
 if(wrap&&wrap.parentNode)wrap.parentNode.removeChild(wrap);wrap=null;
 var vis=ALL.filter(visible).sort(function(a,b){return PRI[a.pri]-PRI[b.pri]||b.date-a.date;}),hid=hiddenCount();
 if(!vis.length&&!hid)return;
 var main=document.getElementById('main');if(!main)return;
 wrap=el('section','al-wrap');wrap.setAttribute('aria-label','Website alerts and announcements');
 var inn=el('div','al-in');
 if(IDX>=vis.length)IDX=0;if(vis.length)inn.appendChild(card(vis[IDX]));
 var f=el('div','al-f'),l=el('span',null,vis.length>MAXSHOW?('Showing '+(IDX+1)+' of '+vis.length+' current alerts. Dismiss one to see the next.'):(vis.length?'Public announcements from official sources.':'No current alerts.'));
 if(vis.length>MAXSHOW){var pv=el('button',null,'‹ Previous'),nx=el('button',null,'Next ›');pv.type=nx.type='button';pv.setAttribute('aria-label','Previous alert');nx.setAttribute('aria-label','Next alert');
  pv.onclick=function(){IDX=(IDX-1+vis.length)%vis.length;render();};nx.onclick=function(){IDX=(IDX+1)%vis.length;render();};l.appendChild(document.createTextNode(' '));l.appendChild(pv);l.appendChild(nx);}
 var r=el('span','al-pm on');
 if(hid){var b1=el('button',null,'Show hidden alerts ('+hid+')');b1.type='button';b1.onclick=function(){HIDE={};jset('mdv_al_hide',HIDE);DIS=[];sset(DIS);render();};r.appendChild(b1);}
 var b2=el('button',null,'Reset notification preferences');b2.type='button';b2.title='Clears hidden alerts and read marks stored in this browser. Statutory reminders are not affected.';
 b2.onclick=function(){HIDE={};DIS=[];try{localStorage.removeItem('mdv_al_hide');localStorage.removeItem('mdv_nt_read');sessionStorage.removeItem('mdv_al_dis');}catch(e){}render();};
 if(hid||Object.keys(HIDE).length)r.appendChild(b2);
 f.appendChild(l);f.appendChild(r);inn.appendChild(f);wrap.appendChild(inn);main.parentNode.insertBefore(wrap,main);}
function card(a){
 var c=el('article','al-c '+(a.pri==='Urgent'?'urg':a.pri==='Important'?'imp':''));c.setAttribute('role',a.pri==='Urgent'?'alert':'region');
 c.appendChild(icon());
 var m=el('div','al-m'),h=el('div','al-h');h.appendChild(el('span','al-b',a.pri));h.appendChild(el('span','al-k',a.cat));h.appendChild(el('span','al-t',a.title));m.appendChild(h);
 var ln1=el('div','al-l'),dtx='Published '+fmtD(a.date)+(a.exp?' · Valid until '+fmtD(a.exp):'');ln1.appendChild(el('span','al-s',a.sum));ln1.appendChild(el('span','al-d',dtx));ln1.title=a.sum+' — '+dtx;m.appendChild(ln1);
 var x=el('div','al-x');if(a.det)x.appendChild(el('p',null,a.det));
 if(okUrl(a.url)){var ln=el('a',null,'Official source →');ln.href=a.url;ln.target='_blank';ln.rel='noopener noreferrer';x.appendChild(ln);}
 else if(a.url){var ln2=el('a',null,'Open related page →');ln2.href=a.url;x.appendChild(ln2);}
 if(!a.det&&!a.url)x.appendChild(el('p',null,'No further details have been published.'));
 m.appendChild(x);c.appendChild(m);
 var act=el('div','al-a'),v=el('button',null,'View Details'),d=el('button','g','Dismiss'),n=el('button','g',"Don't Show Again");
 v.type=d.type=n.type='button';v.setAttribute('aria-expanded','false');
 v.onclick=function(){var o=c.classList.toggle('open');v.setAttribute('aria-expanded',o);v.textContent=o?'Hide Details':'View Details';};
 d.onclick=function(){DIS.push(a.id);sset(DIS);render();};
 n.onclick=function(){HIDE[a.id]=a.ver;jset('mdv_al_hide',HIDE);render();};
 d.title='Hide for this visit only';n.title='Remember on this browser; a future update to this announcement will show again';
 act.appendChild(v);act.appendChild(d);act.appendChild(n);c.appendChild(act);return c;}
function addStatic(){var N=window.MDV_NT,D=window.MC_DATA;
 if(N&&N.DL){var k=0;N.DL.filter(function(o){return o.dl>=0&&o.dl<=7;}).forEach(function(o){k++;var dt=new Date(o.t+5.5*3600000);var due=dt.getUTCDate()+' '+MON[dt.getUTCMonth()]+' '+dt.getUTCFullYear();
  ALL.push({id:'dl|'+o.r.id+'|'+o.t,ver:1,pri:o.dl<=3?'Urgent':'Important',cat:({GST:'GST',IT:'Income Tax',TDS:'TDS / TCS',MCA:'ROC / MCA',LLP:'ROC / MCA',EPF:'EPFO / ESIC',PT:'West Bengal PT'})[o.r.c]||'Compliance',
   title:o.r.n+' ('+o.per+') due '+due,sum:(o.dl===0?'Due today.':'Due in '+o.dl+' day'+(o.dl===1?'':'s')+'.')+' Verified statutory date; confirm any extension on the official portal before filing.',
   det:o.r.note||'',url:o.r.pu||'',date:new Date(),exp:new Date(o.t+DAY)});});}
 if(D&&D.updates){D.updates.slice().sort(function(a,b){return a.d<b.d?1:-1;}).forEach(function(u){var p=u.d.split('-'),d=new Date(+p[0],+p[1]-1,+p[2]);if(Date.now()-d>14*DAY)return;if(ALL.filter(function(z){return z.id.indexOf('up|')===0;}).length>=5)return;
  ALL.push({id:'up|'+(u.ref||u.t)+'|'+u.d,ver:1,pri:'Normal',cat:u.c||'General',title:u.t,sum:u.s||(u.src||'Official source'),det:(u.who?'Applicable to: '+u.who+'. ':'')+(u.act||''),url:u.url||'',date:d,exp:new Date(d.getTime()+30*DAY)});});}}
function addDb(list){var now=Date.now();(list||[]).forEach(function(x){var pa=new Date(x.publish_at),ex=x.expires_at?new Date(x.expires_at):null;if(pa>now||(ex&&ex<now))return;
 ALL.push({id:'db|'+x.id,ver:+x.version||1,pri:PRI[x.priority]!=null?x.priority:'Normal',cat:x.category||'General',title:String(x.title||''),sum:String(x.summary||''),det:x.details||'',url:x.source_url||'',date:pa,exp:ex});});}
function fetchDb(){var ac=window.AbortController?new AbortController():null,t=setTimeout(function(){if(ac)ac.abort();},5000);
 return fetch(URL_+'/rest/v1/rpc/public_site_alerts',{method:'POST',headers:{apikey:KEY,'Content-Type':'application/json'},body:'{}',signal:ac?ac.signal:undefined}).then(function(r){clearTimeout(t);return r.ok?r.json():[];}).catch(function(){clearTimeout(t);return[];});}
function nt(t){return String(t||'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();}
function addFeed(f){var now=Date.now(),seen={};ALL.forEach(function(z){seen[nt(z.title)]=1;});
 ((f&&f.items)||[]).forEach(function(x){if(!x||!x.official||!x.title||!/^https:\/\//.test(x.link||''))return;
  var ex=x.expires?new Date(x.expires+'T23:59:59+05:30'):null;if(ex&&ex<now)return;
  var dd=x.published||x.first_seen,m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(dd||'');if(!m)return;var d=new Date(+m[1],+m[2]-1,+m[3]);
  var id='f|'+(x.id||nt(x.title)),k=nt(x.title);if(seen[k]||ALL.some(function(z){return z.id===id;}))return;seen[k]=1;
  ALL.push({id:id,ver:1,pri:PRI[x.priority]!=null?x.priority:'Normal',cat:x.category||'General',title:String(x.title),sum:String(x.summary||((x.authority||x.source||'Official source')+(x.published?'':' · first seen '+fmtD(d)))),det:x.details||'',url:x.link,date:d,exp:ex||new Date(d.getTime()+30*DAY)});});}
function fetchFeed(){var ac=window.AbortController?new AbortController():null,t=setTimeout(function(){if(ac)ac.abort();},6000);
 return fetch('assets/ticker-feed.json?t='+Math.floor(Date.now()/600000),{cache:'no-cache',signal:ac?ac.signal:undefined}).then(function(r){clearTimeout(t);return r.ok?r.json():null;}).catch(function(){clearTimeout(t);return null;});}
var started=false;function go(){if(started)return;started=true;addStatic();render();Promise.all([fetchFeed(),fetchDb()]).then(function(r){var ch=false;if(r[0]){var n=ALL.length;addFeed(r[0]);ch=ALL.length>n;}if(Array.isArray(r[1])&&r[1].length){addDb(r[1]);ch=true;}if(ch)render();});}
if(window.MDV_NT)go();else{document.addEventListener('mdv-nt',go);setTimeout(go,2500);}
})();
