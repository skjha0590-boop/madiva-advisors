(function(){
'use strict';
var D=window.MC_DATA;var root=document.getElementById('cc-app');if(!D)return;
var MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
var MONL=['January','February','March','April','May','June','July','August','September','October','November','December'];
var DOW=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
function istToday(){var p=new Intl.DateTimeFormat('en-CA',{timeZone:'Asia/Kolkata',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date()).split('-');return Date.UTC(+p[0],+p[1]-1,+p[2]);}
var T=istToday();var DAY=86400000;
function mk(y,m,d){var dim=new Date(Date.UTC(y,m,0)).getUTCDate();return Date.UTC(y,m-1,Math.min(d,dim));}
function parts(t){var x=new Date(t);return {y:x.getUTCFullYear(),m:x.getUTCMonth()+1,d:x.getUTCDate(),w:x.getUTCDay()};}
function fmt(t){var p=parts(t);return p.d+' '+MON[p.m-1]+' '+p.y;}
function iso(s){var a=s.split('-');return Date.UTC(+a[0],+a[1]-1,+a[2]);}
function fy(a){return 'FY '+a+'-'+String((a+1)%100).padStart(2,'0');}
function fyAy(a){return fy(a)+' (AY '+(a+1)+'-'+String((a+2)%100).padStart(2,'0')+')';}
var W0=T-90*DAY,W1=T+430*DAY;var y0=parts(W0).y-1,y1=parts(W1).y+1;
function inW(t){return t>=W0&&t<=W1;}
function lab(rule,a){return rule.c==='IT'?fyAy(a):fy(a);}
function expand(r){var s=r.s,out=[],y,m;
 function add(t,per,o){if(inW(t))out.push({t:t,per:per,orig:o&&o.orig,ext:o&&o.ext,rep:(o&&o.rep)||s.rep,nx:(o&&o.nx)||'',r:r});}
 if(s.t==='M'){for(y=y0;y<=y1;y++)for(m=1;m<=12;m++){if(s.months&&s.months.indexOf(m)<0)continue;var d=(s.ex&&s.ex[m])||s.d;var pm=m===1?12:m-1,py=m===1?y-1:y;add(mk(y,m,d),MONL[pm-1]+' '+py);}}
 else if(s.t==='Q'){var QL={1:'Oct-Dec',4:'Jan-Mar',7:'Apr-Jun',10:'Jul-Sep'};for(y=y0;y<=y1;y++)s.months.forEach(function(mm){var py=mm===1?y-1:y;add(mk(y,mm,s.d),QL[mm]+' '+py);});}
 else if(s.t==='Y'){for(y=y0;y<=y1;y++){var a=s.lab==='cur'?(s.m>=4?y:y-1):y-1;add(mk(y,s.m,s.d),lab(r,a));}}
 else if(s.t==='Y2'){for(y=y0;y<=y1;y++){add(mk(y,s.a[0],s.a[1]),'Apr-Sep '+(y)+' ('+fy(y)+')');add(mk(y,s.b[0],s.b[1]),'Oct-Mar ('+fy(y-1)+')');}}
 else if(s.t==='M30'){for(y=y0;y<=y1;y++)for(m=1;m<=12;m++){var last=Date.UTC(y,m,0);add(last+30*DAY,MONL[m-1]+' '+y);}}
 else if(s.t==='X'){s.items.forEach(function(it){add(iso(it.date),it.per,it);});}
 return out;}
var ALL=[],EVENTS=[];D.rules.forEach(function(r){if(r.s.t==='E')EVENTS.push(r);else expand(r).forEach(function(o){ALL.push(o);});});
ALL.sort(function(a,b){return a.t-b.t||a.r.n.localeCompare(b.r.n);});
function status(o){var dl=Math.round((o.t-T)/DAY);var s={dl:dl,badges:[]};
 if(o.r.v==='p'||o.rep){s.badges.push(['pend','Verification Pending']);s.key='pend';if(dl<0)s.badges.push(['up','Date passed']);else if(dl===0)s.badges.push(['today','Reported date: today']);return s;}
 if(dl<-30){s.key='past';s.badges.push(['up','Date passed ('+(-dl)+' d ago)']);}
 else if(dl<0){s.key='over';s.badges.push(['over','Date passed '+(-dl)+' d ago. Filing status unknown']);}
 else if(dl===0){s.key='today';s.badges.push(['today','Due Today']);}
 else if(dl===1){s.key='tom';s.badges.push(['tom','Due Tomorrow']);}
 else if(dl<=7){s.key='soon';s.badges.push(['soon','Due Soon ('+dl+' d)']);}
 else{s.key='up';s.badges.push(['up','In '+dl+' days']);}
 if(o.ext)s.badges.push(['ext','Extended']);return s;}
ALL.forEach(function(o){o.st=status(o);});window.MC_ALL=ALL;window.MC_T=T;
var state={view:'cal',lim:25,key:'',cat:'all',tp:'all',tier:'all',q:'',cal:{y:parts(T).y,m:parts(T).m},form:'all',sel:null,fy:(parts(T).m>=4?parts(T).y:parts(T).y-1)};
function el(tag,cls,html){var e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;return e;}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function pass(r){if(state.form!=='all'&&r.f!==state.form)return false;if(state.cat!=='all'&&r.c!==state.cat)return false;if(state.tp!=='all'&&r.tg.indexOf(state.tp)<0)return false;if(state.tier!=='all'&&r.v!==state.tier)return false;
 if(state.q){var q=state.q.toLowerCase();if((r.n+' '+r.f+' '+r.act+' '+r.ap+' '+r.id).toLowerCase().indexOf(q)<0)return false;}return true;}
function fil(){return ALL.filter(function(o){return pass(o.r);});}
var TIERN={o:'Official: read on the official source on '+fmt(iso(D.last)),s:'Standard statutory date: re-verify on the portal before filing',p:'Verification Pending: not confirmed from an official source'};
function tpNames(r){return r.tg.map(function(k){var f=D.taxpayers.filter(function(x){return x[0]===k})[0];return f?f[1]:k;}).join(', ')||'Not classified';}
function catName(c){var f=D.cats.filter(function(x){return x[0]===c})[0];return f?f[1]:c;}
function item(o,noDate){var r=o.r,p=parts(o.t),st=o.st||{badges:[]};var box=el('div','cc-it');
 var b=el('button','cc-row');b.type='button';b.setAttribute('aria-expanded','false');
 b.innerHTML='<span class="cc-dt"><b>'+p.d+'</b><span>'+MON[p.m-1]+' '+String(p.y).slice(2)+'</span></span><span><span class="cc-nm">'+esc(r.n)+'</span><span class="cc-sub">'+esc(r.f)+' &middot; '+esc(catName(r.c))+' &middot; '+esc(o.per)+(o.ext?' &middot; Original: '+esc(o.orig||'see detail')+' &rarr; Extended to: <b>'+fmt(o.t)+'</b>':'')+(o.rep?' &middot; Reported date, unconfirmed':'')+'</span></span><span class="cc-bd">'+st.badges.map(function(x){return '<span class="bdg '+x[0]+'">'+esc(x[1])+'</span>';}).join('')+'<span class="bdg '+(r.v==='o'?'off':r.v==='s'?'stat':'pend')+'">'+(r.v==='o'?'Official':r.v==='s'?'Statutory date':'Unverified')+'</span></span>';
 var dd=el('div','cc-dd');var nx=o.nx||r.nx;var N=nx&&D.notif[nx];
 var orig=o.ext?(o.orig||'Original date')+' (before extension)':(o.rep?(o.orig||'Reported date')+' (not confirmed)':fmt(o.t));
 var rows=[['Compliance',r.n],['Form',r.f],['Act / Rule',r.act],['Applicable to',r.ap],['Taxpayer categories',tpNames(r)],['Tax period',o.per],['Original due date',orig],['Extended due date',o.ext?fmt(o.t):'None seen in the sources checked'],['Final operative due date',fmt(o.t)+(o.rep?' (reported, unconfirmed)':'')],['Days remaining',(Math.round((o.t-T)/DAY)>=0?Math.round((o.t-T)/DAY)+' days':'Date passed '+(-Math.round((o.t-T)/DAY))+' days ago. Filing status unknown')],['Verification',TIERN[r.v]],['Last verified',r.v==='o'?fmt(iso(D.last)):(r.v==='s'?'Schedule from the Act or Rules. Notices on the portals reached were checked on '+fmt(iso(D.last)):'Not verified')],['Official portal','<a href="'+r.pu+'" target="_blank" rel="noopener">'+esc(r.pn)+'</a>'],['Official notification',N?'<a href="'+N[1]+'" target="_blank" rel="noopener">'+esc(N[0])+'</a>':'No notification applies to this entry in the sources checked']];
 if(r.note)rows.push(['Note',r.note]);
 dd.innerHTML='<dl>'+rows.map(function(x){return '<dt>'+esc(x[0])+'</dt><dd>'+(x[0]==='Official portal'||x[0]==='Official notification'?x[1]:esc(x[1]))+'</dd>';}).join('')+'</dl>';
 b.onclick=function(){var open=box.classList.toggle('open');b.setAttribute('aria-expanded',open);};
 box.appendChild(b);box.appendChild(dd);return box;}
function evItem(r){var box=el('div','cc-it');var b=el('button','cc-row');b.type='button';b.innerHTML='<span class="cc-dt nd"><b>&mdash;</b><span>Event</span></span><span><span class="cc-nm">'+esc(r.n)+'</span><span class="cc-sub">'+esc(r.f)+' &middot; '+esc(catName(r.c))+'</span></span><span class="cc-bd"><span class="bdg '+(r.v==='o'?'off':r.v==='s'?'stat':'pend')+'">'+(r.v==='o'?'Official':r.v==='s'?'Statutory rule':'Verification Pending')+'</span></span>';
 var dd=el('div','cc-dd');var N=r.nx&&D.notif[r.nx];var rows=[['Form',r.f],['Act / Rule',r.act],['Applicable to',r.ap],['Taxpayer categories',tpNames(r)],['Due date','Event-based. No fixed calendar date.'],['Verification',TIERN[r.v]]];if(r.note)rows.push(['Note',r.note]);
 dd.innerHTML='<dl>'+rows.map(function(x){return '<dt>'+esc(x[0])+'</dt><dd>'+esc(x[1])+'</dd>';}).join('')+'<dt>Official portal</dt><dd><a href="'+r.pu+'" target="_blank" rel="noopener">'+esc(r.pn)+'</a></dd>'+(N?'<dt>Official notification</dt><dd><a href="'+N[1]+'" target="_blank" rel="noopener">'+esc(N[0])+'</a></dd>':'')+'</dl>';
 b.onclick=function(){box.classList.toggle('open');};box.appendChild(b);box.appendChild(dd);return box;}
var VIEWS=[['all','All'],['0','Today'],['1','Tomorrow'],['7','Next 7 days'],['15','Next 15 days'],['30','Next 30 days'],['over','Overdue'],['ext','Extended dates'],['cal','Monthly calendar'],['qtr','Quarterly'],['fy','Annual (FY / AY)'],['ev','Event-based']];
function range(a,b){return fil().filter(function(o){var dl=Math.round((o.t-T)/DAY);return dl>=a&&dl<=b;});}
function build(){if(!root)return;root.innerHTML='';
 var top=el('div','cc-top','<div class="cc-asof">Today (IST): <b>'+fmt(T)+'</b> &middot; Data last reviewed: <b>'+fmt(iso(D.last))+'</b> &middot; Data source: <b>'+SRC.label+'</b></div>');root.appendChild(top);
 var cnt={t:range(0,0).length,tm:range(1,1).length,w:range(0,7).length,f:range(0,15).length,m:range(0,30).length,o:fil().filter(function(o){return o.st.key==='over'}).length};
 var stats=el('div','cc-stats');[['0','Due today',cnt.t],['1','Due tomorrow',cnt.tm],['7','Next 7 days',cnt.w],['15','Next 15 days',cnt.f],['30','Next 30 days',cnt.m],['over','Date passed, filing status unknown',cnt.o]].forEach(function(x){var b=el('button','cc-st'+(x[0]==='over'?' red':'')+(state.view===x[0]?' on':''),'<b>'+x[2]+'</b><span>'+x[1]+'</span>');b.type='button';b.onclick=function(){state.view=x[0];build();};stats.appendChild(b);});
 var cm=parts(T),nm=cm.m===12?{y:cm.y+1,m:1}:{y:cm.y,m:cm.m+1};
 var inMon=function(o,y,m){var q=parts(o.t);return q.y===y&&q.m===m;};
 var rem=fil().filter(function(o){return inMon(o,cm.y,cm.m)&&o.t>=T}).length,nxm=fil().filter(function(o){return inMon(o,nm.y,nm.m)}).length,exn=fil().filter(function(o){return o.ext}).length,pnd=fil().filter(function(o){return o.r.v==='p'||o.rep}).length;
 [['rem','Remaining this month',rem],['nxt','Upcoming next month',nxm],['ext','Extended deadlines',exn],['pend','Pending verification',pnd],['cnf','Confirmed not filed',0]].forEach(function(x){var b=el('button','cc-st','<b>'+x[2]+'</b><span>'+x[1]+'</span>');b.type='button';
  if(x[0]==='cnf'){b.title='This site does not hold filing records, so it cannot confirm non-filing. A passed date is never treated as proof of non-filing.';b.disabled=true;}
  else b.onclick=function(){if(x[0]==='rem'){state.view='cal';state.cal={y:cm.y,m:cm.m};state.sel=null;}else if(x[0]==='nxt'){state.view='cal';state.cal={y:nm.y,m:nm.m};state.sel=null;}else if(x[0]==='ext'){state.view='ext';}else{state.view='all';state.tier='p';}build();};stats.appendChild(b);});
 root.appendChild(stats);
 var tabs=el('div','cc-tabs');tabs.setAttribute('role','tablist');VIEWS.forEach(function(v){var b=el('button','cc-tab'+(state.view===v[0]?' on':''),v[1]);b.type='button';b.setAttribute('role','tab');b.onclick=function(){state.view=v[0];build();};tabs.appendChild(b);});root.appendChild(tabs);
 var f=el('div','cc-f');var q=el('input');q.type='search';q.placeholder='Search by form or compliance name, e.g. GSTR-3B, AOC-4, TDS';q.value=state.q;q.setAttribute('aria-label','Search compliances');
 q.oninput=function(){state.q=q.value;var p=q.selectionStart;build();var n=root.querySelector('.cc-f input');n.focus();try{n.setSelectionRange(p,p);}catch(e){}};f.appendChild(q);
 var s1=el('select');s1.setAttribute('aria-label','Taxpayer type');s1.innerHTML='<option value="all">All taxpayer types</option>'+D.taxpayers.map(function(x){return '<option value="'+x[0]+'"'+(state.tp===x[0]?' selected':'')+'>'+esc(x[1])+'</option>';}).join('');s1.onchange=function(){state.tp=s1.value;build();};f.appendChild(s1);
 var s2=el('select');s2.setAttribute('aria-label','Verification level');s2.innerHTML=[['all','All verification levels'],['o','Official only'],['s','Standard statutory dates'],['p','Verification Pending']].map(function(x){return '<option value="'+x[0]+'"'+(state.tier===x[0]?' selected':'')+'>'+x[1]+'</option>';}).join('');s2.onchange=function(){state.tier=s2.value;build();};f.appendChild(s2);
 var forms=[];D.rules.forEach(function(r){if(r.f&&forms.indexOf(r.f)<0)forms.push(r.f);});forms.sort();var s3=el('select');s3.setAttribute('aria-label','Form');s3.innerHTML='<option value="all">All forms</option>'+forms.map(function(x){return '<option value="'+esc(x)+'"'+(state.form===x?' selected':'')+'>'+esc(x)+'</option>';}).join('');s3.onchange=function(){state.form=s3.value;build();};f.appendChild(s3);root.appendChild(f);
 var ch=el('div','cc-chips');[['all','All']].concat(D.cats).forEach(function(c){var b=el('button','cc-chip'+(state.cat===c[0]?' on':''),esc(c[1]));b.type='button';b.onclick=function(){state.cat=c[0];build();};ch.appendChild(b);});root.appendChild(ch);
 var v=state.view,list=el('div','cc-list'),note='',arr=[];
 if(v==='all')arr=fil().sort(function(a,b){return a.t-b.t;});else if(v==='0')arr=range(0,0);else if(v==='1')arr=range(1,1);else if(v==='7')arr=range(0,7);else if(v==='15')arr=range(0,15);else if(v==='30')arr=range(0,30);
 if(state.q&&'all 0 1 7 15 30'.split(' ').indexOf(v)>=0){arr=fil().filter(function(o){return o.t>=T});note='Search results across all upcoming dates in the data window (about 14 months).';}
 else if(v==='over'){arr=fil().filter(function(o){return o.st.key==='over'}).reverse();note='Items whose date passed in the last 30 days. The site cannot know whether a return was filed, so these show as date passed with filing status unknown. This is not a confirmed non-filing. Unverified items are shown on the All view with their verification status.';}
 else if(v==='ext'){arr=fil().filter(function(o){return o.ext});note='Due dates extended by an official notification or circular.';}
 if(v==='cal'){root.appendChild(note&&el('p','cc-note',note)||el('span'));calendar();}
 else if(v==='fy'||v==='qtr'){fyView();}
 else if(v==='ev'){root.appendChild(el('p','cc-note','Filings with no fixed calendar date. Time limits run from the event, for example allotment, appointment or change.'));var evs=EVENTS.filter(function(r){return pass(r)});if(!evs.length)list.appendChild(el('div','cc-empty','No event-based compliance matches the filters.'));evs.forEach(function(r){list.appendChild(evItem(r));});root.appendChild(list);}
 else{if(note)root.appendChild(el('p','cc-note',note));if(!arr.length){var win='0 1 7 15 30'.split(' ').indexOf(v)>=0;var nxt=win?fil().filter(function(o){return o.t>=T;}).slice(0,5):[];var evn=win&&!nxt.length?EVENTS.filter(function(r){return pass(r)}):[];
  if(nxt.length){var d0=Math.round((nxt[0].t-T)/DAY);list.appendChild(el('div','cc-empty','Nothing in this category is due in this period. The next due date is in '+d0+' day'+(d0===1?'':'s')+' ('+fmt(nxt[0].t)+'). Upcoming dates for the current filter are listed below.'));nxt.forEach(function(o){list.appendChild(item(o));});}
  else if(evn.length){list.appendChild(el('div','cc-empty','No fixed calendar date is listed for this filter. These are event-based or periodic requirements. Confirm the date on the official portal before relying on it.'));evn.forEach(function(r){list.appendChild(evItem(r));});}
  else list.appendChild(el('div','cc-empty','No compliance matches this view and filter. Try another view or clear the filters.'));}
 var key=[v,state.cat,state.tp,state.tier,state.q].join('|');if(state.key!==key){state.key=key;state.lim=25;}
 var shown=state.lim<0?arr:arr.slice(0,state.lim);var lastm='';shown.forEach(function(o){if(v==='all'){var p=parts(o.t),k=MONL[p.m-1]+' '+p.y;if(k!==lastm){list.appendChild(el('h4',null,k));lastm=k;}}list.appendChild(item(o));});root.appendChild(list);
 if(arr.length){var ft=el('div','cc-note','Showing '+shown.length+' of '+arr.length+' dated records for this view and filter. ');if(shown.length<arr.length){var mb=el('button','btn ghost-d sm','Show 25 more');mb.type='button';mb.onclick=function(){state.lim=(state.lim<0?arr.length:state.lim)+25;build();};var ab=el('button','btn ghost-d sm','Show all '+arr.length);ab.type='button';ab.style.marginLeft='6px';ab.onclick=function(){state.lim=-1;build();};ft.appendChild(mb);ft.appendChild(ab);}root.appendChild(ft);}
 var tot=ALL.length,ev=EVENTS.length;root.appendChild(el('p','cc-note','Reconciliation: the calendar holds '+D.rules.length+' rules. They expand to '+tot+' dated records in the data window (90 days back to about 14 months ahead) and '+ev+' event-based rules with no fixed date ('+(tot?'':'')+'see the Event-based view). With no filters, the All view lists all '+tot+' dated records.'));}
}
function calendar(){var c=state.cal,box=el('div','cc-cal');var h=el('div','cc-calh');var pb=el('button','btn ghost-d sm','&larr; Prev');var nb=el('button','btn ghost-d sm','Next &rarr;');pb.type=nb.type='button';
 pb.onclick=function(){c.m--;if(c.m<1){c.m=12;c.y--;}state.sel=null;build();};nb.onclick=function(){c.m++;if(c.m>12){c.m=1;c.y++;}state.sel=null;build();};
 var tb=el('button','btn ghost-d sm','This month');tb.type='button';tb.onclick=function(){c.y=parts(T).y;c.m=parts(T).m;state.sel=null;build();};
 var ms=el('div','cc-chips');MON.forEach(function(nm2,i){var mb=el('button','cc-chip'+(c.m===i+1?' on':''),nm2);mb.type='button';mb.onclick=function(){c.m=i+1;state.sel=null;build();};ms.appendChild(mb);});box.appendChild(ms);h.appendChild(pb);h.appendChild(el('b',null,MONL[c.m-1]+' '+c.y));var r2=el('span');r2.appendChild(tb);r2.appendChild(document.createTextNode(' '));r2.appendChild(nb);h.appendChild(r2);box.appendChild(h);
 var g=el('div','cc-g');DOW.forEach(function(d){g.appendChild(el('div','cc-gh',d));});
 var first=mk(c.y,c.m,1),sw=parts(first).w,dim=new Date(Date.UTC(c.y,c.m,0)).getUTCDate(),data=fil(),by={};
 data.forEach(function(o){by[o.t]=(by[o.t]||[]);by[o.t].push(o);});
 for(var i=0;i<sw;i++)g.appendChild(el('div','cc-c out',''));
 for(var d=1;d<=dim;d++){(function(d){var t=mk(c.y,c.m,d),n=(by[t]||[]).length;var b=el('button','cc-c'+(t===T?' td':'')+(state.sel===t?' sel':''),'<i>'+d+'</i>'+(n?'<em>'+n+'</em>':''));b.type='button';b.setAttribute('aria-label',d+' '+MONL[c.m-1]+', '+n+' items');b.onclick=function(){state.sel=t;build();};g.appendChild(b);})(d);}
 box.appendChild(g);root.appendChild(box);
 var sel=state.sel;if(sel&&(parts(sel).m!==c.m||parts(sel).y!==c.y))sel=null;
 var li=el('div','cc-list');li.style.marginTop='12px';
 if(sel){li.appendChild(el('h4',null,'Due on '+fmt(sel)));var arr=by[sel]||[];if(!arr.length)li.appendChild(el('div','cc-empty','No listed due date on this day.'));arr.forEach(function(o){li.appendChild(item(o));});}
 else{li.appendChild(el('h4',null,'All compliance dates in '+MONL[c.m-1]+' '+c.y+' ('+data.filter(function(o){var p=parts(o.t);return p.m===c.m&&p.y===c.y;}).length+')'));var m=data.filter(function(o){var p=parts(o.t);return p.m===c.m&&p.y===c.y;});if(!m.length)li.appendChild(el('div','cc-empty','No listed due dates this month.'));m.forEach(function(o){li.appendChild(item(o));});}
 root.appendChild(li);}
function fyView(){var bar=el('div','cc-f');bar.style.gridTemplateColumns='1fr';var s=el('select');s.setAttribute('aria-label','Financial year');var cur=parts(T).m>=4?parts(T).y:parts(T).y-1;for(var a=cur-1;a<=cur+1;a++)s.innerHTML+='<option value="'+a+'"'+(state.fy===a?' selected':'')+'>'+fy(a)+' / AY '+(a+1)+'-'+String((a+2)%100).padStart(2,'0')+' (1 Apr '+a+' to 31 Mar '+(a+1)+')</option>';s.onchange=function(){state.fy=+s.value;build();};bar.appendChild(s);root.appendChild(bar);
 var a0=Date.UTC(state.fy,3,1),a1=Date.UTC(state.fy+1,2,31),arr=fil().filter(function(o){return o.t>=a0&&o.t<=a1;});
 root.appendChild(el('p','cc-note','Due dates falling between 1 April '+state.fy+' and 31 March '+(state.fy+1)+', grouped by month. Data is built for a window of about 14 months from today, so dates beyond it are not listed.'));
 var list=el('div','cc-list'),last='';if(!arr.length)list.appendChild(el('div','cc-empty','No due dates in the data window for this financial year and filter.'));
 arr.forEach(function(o){var p=parts(o.t),k=MONL[p.m-1]+' '+p.y;if(state.view==='qtr'){var qn=p.m>=4&&p.m<=6?'Q1 (April to June)':p.m>=7&&p.m<=9?'Q2 (July to September)':p.m>=10?'Q3 (October to December)':'Q4 (January to March)';k=qn+' '+(p.m>=4?p.y:p.y-1)+'-'+String(((p.m>=4?p.y:p.y-1)+1)%100).padStart(2,'0');}if(k!==last){list.appendChild(el('h4',null,k));last=k;}list.appendChild(item(o));});root.appendChild(list);}
var SRC={label:'Built-in data (static)',mode:'static'};
var DBC={url:'https://mysdjdkgpwudrrrwdgag.supabase.co',key:'sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5'};
/* Optional live data from the database (read-only, public key). Any failure keeps the built-in data above. */
function dbSync(){if(!window.fetch||!DBC.url)return;var ctl=window.AbortController?new AbortController():null;var to=setTimeout(function(){if(ctl)ctl.abort();},6000);
 var H={apikey:DBC.key};function g(p){return fetch(DBC.url+'/rest/v1/'+p,{headers:H,signal:ctl?ctl.signal:undefined}).then(function(r){if(!r.ok)throw new Error('HTTP '+r.status);return r.json();});}
 Promise.all([g('reg_rule?select=*&active=eq.true&limit=1000'),g('reg_occurrence?select=rule_id,due_date,period_label,original_label,is_extended,is_reported,notice_key&order=due_date&limit=5000')]).then(function(x){clearTimeout(to);
  var rules=x[0],occ=x[1];if(!Array.isArray(rules)||!Array.isArray(occ)||rules.length<50||occ.length<100)throw new Error('incomplete');
  var map={};rules.forEach(function(q){map[q.id]={id:q.id,n:q.name,f:q.form||'',act:q.act||'',ap:q.applies||'',tg:q.tg||[],c:q.category,v:q.tier,nx:q.notice_key||'',pn:q.portal_name||'',pu:q.portal_url||'',note:q.note||'',s:q.sched};});
  var all=[],last=0;occ.forEach(function(o){var r=map[o.rule_id];if(!r)return;var t=iso(o.due_date);if(t>last)last=t;all.push({t:t,per:o.period_label,orig:o.original_label||undefined,ext:!!o.is_extended,rep:!!o.is_reported,nx:o.notice_key||'',r:r});});
  if(all.length<occ.length*0.99||last<T+60)throw new Error('stale or inconsistent');
  all.sort(function(a,b){return a.t-b.t||a.r.n.localeCompare(b.r.n);});all.forEach(function(o){o.st=status(o);});
  ALL.length=0;all.forEach(function(o){ALL.push(o);});EVENTS.length=0;rules.forEach(function(q){if(q.sched&&q.sched.t==='E')EVENTS.push(map[q.id]);});
  window.MC_ALL=ALL;SRC.label='Live database';SRC.mode='db';build();
 }).catch(function(e){clearTimeout(to);SRC.mode='static';try{console.info('MADIVA calendar: using built-in data ('+e.message+')');}catch(z){}});}
(function(){var h=location.hash.match(/dept=([A-Z]+)/);if(h&&D.cats.some(function(c){return c[0]===h[1];}))state.cat=h[1];var w=location.hash.match(/view=(\w+)/);if(w&&VIEWS.some(function(x){return x[0]===w[1];}))state.view=w[1];})();
build();if(root)dbSync();
// updates feed
var ub=document.getElementById('cc-updates-list');if(ub&&D.updates){
var DEPTS=[['IT','Income Tax & Direct Tax'],['GST','GST & Indirect Tax'],['TDS','TDS & TCS'],['MCA','ROC & MCA'],['LLP','Company Law & LLP'],['PT','West Bengal Professional Tax'],['EPF','EPFO & Provident Fund'],['ESI','ESIC'],['LAB','Labour Law & Employment Compliance'],['RBI','RBI & FEMA'],['DGFT','DGFT & Import Export'],['OTH','Other Government Regulatory Updates']];
function dept(u){var c=u.c;if(/RBI|Reserve Bank/i.test(u.src||''))return 'RBI';if(/DGFT/i.test(u.src||''))return 'DGFT';return DEPTS.some(function(d){return d[0]===c;})?c:'OTH';}
var dn={};DEPTS.forEach(function(d){dn[d[0]]=d[1];});
var cnt={all:D.updates.length};D.updates.forEach(function(u){var k=dept(u);cnt[k]=(cnt[k]||0)+1;});
var st={d:'all',k:'all',s:'all',q:''};
var chips=el('div','cc-chips');chips.setAttribute('aria-label','Department filters');
var ctr=el('div','cc-f');ctr.style.gridTemplateColumns='2fr 1fr 1fr';
var q=el('input');q.type='search';q.placeholder='Search by notification, department or keyword';q.setAttribute('aria-label','Search updates');
var a=el('select');a.setAttribute('aria-label','Type of update');a.innerHTML='<option value="all">All types</option><option value="ext">Extended due dates</option><option value="change">Statutory and system changes</option><option value="notif">Notices and advisories</option>';
var srcs=[];D.updates.forEach(function(u){if(u.src&&srcs.indexOf(u.src)<0)srcs.push(u.src);});srcs.sort();
var b2=el('select');b2.setAttribute('aria-label','Official source');b2.innerHTML='<option value="all">All official sources</option>'+srcs.map(function(s){return '<option value="'+esc(s)+'">'+esc(s)+'</option>';}).join('');
var out=el('div','cc-upd');
function chipDraw(){chips.innerHTML='';[['all','All updates']].concat(DEPTS).forEach(function(d){var n=cnt[d[0]]||0;var b=el('button','cc-chip'+(st.d===d[0]?' on':''),esc(d[1])+' ('+n+')');b.type='button';b.onclick=function(){st.d=d[0];chipDraw();draw();};chips.appendChild(b);});}
function draw(){out.innerHTML='';var qq=st.q.trim().toLowerCase();var us=D.updates.filter(function(u){if(st.d!=='all'&&dept(u)!==st.d)return false;if(st.k!=='all'&&u.k!==st.k)return false;if(st.s!=='all'&&u.src!==st.s)return false;if(qq&&[u.t,u.s,u.who,u.act,u.ref,u.src,dn[dept(u)]].join(' ').toLowerCase().indexOf(qq)<0)return false;return true;});
 if(!us.length)out.appendChild(el('div','cc-empty',st.d!=='all'&&!qq&&st.k==='all'&&st.s==='all'?'No update is published for this department yet. An update is added only after it is read on the official source.':'No update matches the selected filters.'));
 us.forEach(function(u){var d=u.d?fmt(iso(u.d)):'Date not shown on source';var e=u.eff?fmt(iso(u.eff)):'Not stated';var kind=u.k==='notif'?'Notice or advisory on the official source':u.k==='ext'?'Extension reported on the official source':'Statutory or system change';var x=el('article','cc-u','<p class="cc-meta"><span class="cc-dep">'+esc(dn[dept(u)])+'</span> Published: '+esc(d)+' &middot; Effective: '+esc(e)+' &middot; '+esc(u.ref)+'</p><h4>'+esc(u.t)+'</h4><p>'+esc(u.s)+'</p><p><b>Who is affected:</b> '+esc(u.who)+'</p><p><b>Action:</b> '+esc(u.act)+'</p><p class="cc-ver"><b>Verification:</b> Read on the official source ('+esc(kind)+'). Data last reviewed: '+esc(fmt(iso(D.last)))+'.</p><p><a href="'+u.url+'" target="_blank" rel="noopener noreferrer">Official source: '+esc(u.src)+'</a></p>');out.appendChild(x);});}
q.oninput=function(){st.q=q.value;draw();};a.onchange=function(){st.k=a.value;draw();};b2.onchange=function(){st.s=b2.value;draw();};
ctr.appendChild(q);ctr.appendChild(a);ctr.appendChild(b2);ub.appendChild(chips);ub.appendChild(ctr);ub.appendChild(out);chipDraw();draw();}
// applicability guide
var gb=document.getElementById('cc-guide');if(gb){var t=el('table','cc-guide');t.innerHTML='<thead><tr><th>Taxpayer type</th><th>Compliances listed for this type</th></tr></thead>';var tb=el('tbody');
 D.taxpayers.forEach(function(tp){var rs=D.rules.filter(function(r){return r.tg.indexOf(tp[0])>=0});var tr=el('tr');var td=el('td',null,'<b>'+esc(tp[1])+'</b><br><button type="button" class="btn ghost-d sm" style="margin-top:6px">Filter calendar</button>');td.querySelector('button').onclick=function(){state.tp=tp[0];state.view='30';build();document.getElementById('cc-app').scrollIntoView({behavior:'smooth'});};
  tr.appendChild(td);tr.appendChild(el('td',null,rs.length?'<details><summary>'+rs.length+' compliances</summary>'+rs.map(function(r){return esc(r.f)+' ('+esc(r.n)+')';}).join('; ')+'</details>':'No rules mapped'));tb.appendChild(tr);});
 t.appendChild(tb);gb.appendChild(t);}
})();
