(function(){
var A=document.getElementById('nw-app');if(!A)return;
var DB=[],ST={},view='latest',MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function pd(s){return s?new Date(s):null}
function fd(s,t){var d=pd(s);if(!d||isNaN(d))return 'Date not shown by source';var z=new Date(d.getTime()+19800000);var o=z.getUTCDate()+' '+MON[z.getUTCMonth()]+' '+z.getUTCFullYear();if(t){o+=', '+('0'+z.getUTCHours()).slice(-2)+':'+('0'+z.getUTCMinutes()).slice(-2)+' IST'}return o}
function dkey(it){var d=pd(it.published||it.first_seen);if(!d||isNaN(d))return '0000-00-00';var z=new Date(d.getTime()+19800000);return z.toISOString().slice(0,10)}
function $(id){return document.getElementById(id)}
function load(){
 var v='?v='+Date.now();
 Promise.all([fetch('assets/news-data.json'+v).then(function(r){return r.json()}),fetch('assets/news-status.json'+v).then(function(r){return r.json()})]).then(function(r){DB=r[0]||[];ST=r[1]||{};draw()}).catch(function(){A.innerHTML='<p class="nw-empty">The news data could not be loaded right now. Please try again later or use the official portals on the Resources page.</p>'});
}
var TABS=[['latest','All'],['Income Tax','Income Tax'],['GST','GST'],['TDS','TDS / TCS'],['MCA','MCA / ROC'],['RBI','RBI'],['SEBI','SEBI'],['COURTS','Courts'],['TRIB','Tribunals'],['LAB','EPF / ESIC'],['PROF','Professional'],['OTHER','Other'],['digest','Daily digest'],['archive','Archive'],['sources','Source status']];
var RX={COURTS:/supreme court|high court/i,TRIB:/\b(itat|cestat|nclt|nclat|gstat|tribunal)\b/i,PROF:/\b(icai|icsi|icmai|institute of chartered|institute of company secretaries|cost accountants)\b/i};
function txt(i){return (i.headline||'')+' '+(i.authority||'')+' '+(i.source_name||'')}
function isSEBI(i){return /sebi|securities and exchange/i.test(i.authority||'')||i.source_id==='sebi'}
function isRBI(i){return !isSEBI(i)&&(/rbi|reserve bank/i.test(i.authority||'')||i.source_id==='gn-rbi'||/^rbi-/.test(i.source_id||''))}
function inTab(i,v){
 if(v==='latest')return true;
 if(v==='Income Tax')return i.category==='Income Tax';
 if(v==='GST')return i.category==='GST';
 if(v==='TDS')return i.category==='TDS / TCS';
 if(v==='MCA')return i.category==='MCA / ROC'||i.category==='LLP';
 if(v==='RBI')return isRBI(i);
 if(v==='SEBI')return isSEBI(i);
 if(v==='COURTS')return RX.COURTS.test(txt(i));
 if(v==='TRIB')return RX.TRIB.test(txt(i));
 if(v==='LAB')return i.category==='Labour';
 if(v==='PROF')return RX.PROF.test(txt(i));
 if(v==='OTHER')return ['Economy / Business','MSME / Udyam','LEI / DGFT','Other regulatory'].indexOf(i.category)>-1&&!isSEBI(i)&&!isRBI(i);
 return true}
function fy(i){var d=pd(i.published||i.first_seen);if(!d||isNaN(d))return '';var z=new Date(d.getTime()+19800000),y=z.getUTCFullYear(),m=z.getUTCMonth();var a=m>=3?y:y-1;return 'FY '+a+'-'+String(a+1).slice(2)}
var CHG=/extend|extension|waive|waiver|deadline|due date|last date|mandatory|penalty|relief|clarif|amend/i;
function prio(i){if(!i.official)return ['Informational',3];if(i.effective_date||CHG.test(i.headline||''))return ['High',1];if(['GST','Income Tax','TDS / TCS','MCA / ROC','LLP','Labour'].indexOf(i.category)>-1)return ['Normal',2];return ['Informational',3]}
var MODS=[['Case Law Intelligence','Supreme Court, High Courts, ITAT, NCLT and GSTAT judgments with professional summaries.','COURTS','Open Courts tab'],['Compliance Deadline Intelligence','Upcoming statutory deadlines, amendments, extensions and overdue compliance alerts.','','Open Compliance Calendar'],['Professional Knowledge Centre','ICAI, ICSI, ICMAI, accounting standards, auditing standards and professional announcements.','PROF','Open Professional tab']];
function mods(){return '<div class="nw-mods">'+MODS.map(function(m,k){return '<div class="nw-mod"><b>'+(k+1)+'. '+esc(m[0])+'</b><p>'+esc(m[1])+'</p>'+(m[2]?'<button type="button" data-go="'+m[2]+'">'+esc(m[3])+'</button>':'<a href="master-compliance-calendar.html">'+esc(m[3])+'</a>')+'</div>'}).join('')+'</div>'}
function draw(){
 var h='<div class="nw-top"><div class="nw-asof">'+(ST.last_success?'<b>Last successful update:</b> '+esc(fd(ST.last_success,true)):'<b>No successful automated update has completed yet.</b>')+(ST.last_attempt&&ST.last_attempt!==ST.last_success?' &middot; Last attempt: '+esc(fd(ST.last_attempt,true)):'')+'</div><div class="nw-asof">'+(ST.sources_total?'Sources read: '+ST.sources_ok+' of '+ST.sources_total:'')+' &middot; Items stored: '+DB.length+'</div></div>';
 if(ST.last_error)h+='<p class="nw-warn">The most recent run reported a problem and the site kept the last working data: '+esc(ST.last_error)+'</p>';
 if(view==='latest')h+=mods();h+='<div class="nw-tabs" role="tablist">'+TABS.map(function(t){return '<button role="tab" class="'+(view===t[0]?'on':'')+'" data-v="'+esc(t[0])+'">'+esc(t[1])+'</button>'}).join('')+'</div>';
 if(view==='sources'||view==='digest'||view==='archive'){h+='<div id="nw-body"></div>'}else{
 h+='<div class="nw-filters"><input id="nw-q" type="search" placeholder="Search headline, authority or notification number" aria-label="Search news"><select id="nw-cat" aria-label="Category"><option value="">All categories</option></select><select id="nw-type" aria-label="Type"><option value="">All types</option></select><select id="nw-au" aria-label="Authority"><option value="">All authorities</option></select><select id="nw-fy" aria-label="Financial year"><option value="">All financial years</option></select><select id="nw-so" aria-label="Sort"><option value="new">Newest first</option><option value="old">Oldest first</option><option value="pr">Priority</option></select><select id="nw-st" aria-label="Verification"><option value="">All verification statuses</option><option>Official source</option><option>Pending Verification</option><option>Reported - not an official notification</option></select><label class="nw-chk"><input type="checkbox" id="nw-off"> Official only</label></div><div id="nw-body"></div>'}
 A.innerHTML=h;
 A.querySelectorAll('[data-go]').forEach(function(b){b.onclick=function(){view=b.getAttribute('data-go');draw();A.scrollIntoView()}});A.querySelectorAll('.nw-tabs button').forEach(function(b){b.onclick=function(){view=b.getAttribute('data-v');draw()}});
 if(view==='sources')return srcs();if(view==='digest')return digest();if(view==='archive')return archive();
 fill();['nw-q','nw-cat','nw-type','nw-au','nw-fy','nw-so','nw-st','nw-off'].forEach(function(i){$(i).oninput=list;$(i).onchange=list});list();
}
function uniq(k){var o={};DB.forEach(function(i){o[i[k]]=1});return Object.keys(o).sort()}
function fill(){$('nw-au').innerHTML+=uniq('authority').map(function(c){return '<option>'+esc(c)+'</option>'}).join('');var f={};DB.forEach(function(i){var x=fy(i);if(x)f[x]=1});$('nw-fy').innerHTML+=Object.keys(f).sort().reverse().map(function(c){return '<option>'+esc(c)+'</option>'}).join('');$('nw-cat').innerHTML+=uniq('category').map(function(c){return '<option>'+esc(c)+'</option>'}).join('');$('nw-type').innerHTML+=uniq('doc_type').map(function(c){return '<option>'+esc(c)+'</option>'}).join('')}
function card(it){
 var cls=it.official?'off':(it.status==='Pending Verification'?'pend':'rep');
 var pr=prio(it);var meta='<span class="nw-tag p'+pr[1]+'">Priority: '+pr[0]+'</span><span class="nw-tag '+cls+'">'+esc(it.status)+'</span><span class="nw-tag">'+esc(it.doc_type)+'</span><span class="nw-tag c">'+esc(it.category)+'</span>';
 var rows='<dt>Published</dt><dd>'+esc(fd(it.published,true))+'</dd><dt>Issuing authority</dt><dd>'+esc(it.authority)+'</dd>'+
 '<dt>Notification / circular no.</dt><dd>'+(it.doc_number?esc(it.doc_number):'Not stated in the source listing')+'</dd>'+
 '<dt>Effective date</dt><dd>'+(it.effective_date?esc(it.effective_date)+' (as read from the listing text; confirm in the source)':'Not stated in the source listing')+'</dd>'+
 '<dt>Applicability</dt><dd>'+esc(it.applicability)+'</dd><dt>Practical implications</dt><dd>'+esc(it.implications)+'</dd><dt>Action required</dt><dd>'+esc(it.action)+'</dd>';
 return '<article class="nw-card"><div class="nw-meta">'+meta+'</div><h3>'+esc(it.headline)+'</h3>'+(it.summary?'<p class="nw-sum">'+esc(it.summary)+'</p>':'')+'<details><summary>Details and guidance</summary><dl>'+rows+'</dl><p class="nw-note">Applicability, implications and action are rule-based guidance generated by category. They are not legal advice. Confirm every point at the source.</p></details><p class="nw-src"><a href="'+esc(it.link)+'" target="_blank" rel="noopener noreferrer">'+(it.official?'Official source':'Source')+': '+esc(it.source_name)+'</a>'+(it.official&&/^https:\/\//.test(it.link||'')?' <a class="nw-btn" href="'+esc(it.link)+'" target="_blank" rel="noopener noreferrer">Read Official Notification</a>':'')+(/\.pdf(\?|$)/i.test(it.link||'')?' <a class="nw-btn" href="'+esc(it.link)+'" target="_blank" rel="noopener noreferrer">Open PDF</a>':'')+'</p></article>'}
function list(){
 var q=$('nw-q').value.toLowerCase(),c=$('nw-cat').value,t=$('nw-type').value,s=$('nw-st').value,o=$('nw-off').checked;
 var r=DB.filter(function(i){
  if(view!=='latest'){if(!inTab(i,view))return false}
  if($('nw-au').value&&i.authority!==$('nw-au').value)return false;if($('nw-fy').value&&fy(i)!==$('nw-fy').value)return false;
  if(c&&i.category!==c)return false;if(t&&i.doc_type!==t)return false;if(s&&i.status!==s)return false;if(o&&!i.official)return false;
  if(q&&(i.headline+' '+i.authority+' '+(i.doc_number||'')+' '+i.summary).toLowerCase().indexOf(q)<0)return false;return true});
 var so=$('nw-so').value;if(so==='old')r=r.slice().reverse();else if(so==='pr')r=r.slice().sort(function(a,b){return prio(a)[1]-prio(b)[1]});
 var n=r.length,sh=r.slice(0,60);
 var nt=['COURTS','TRIB','PROF'].indexOf(view)>-1&&n?'<p class="nw-note">Items here are matched by keyword from news reports and are not official judgments or announcements unless tagged Official source. Read the full order on the court, tribunal or institute website before relying on it.</p>':'';$('nw-body').innerHTML=nt+'<p class="nw-count">'+n+' update'+(n===1?'':'s')+(n>60?' (showing the latest 60; use filters or Archive)':'')+'</p>'+(sh.length?sh.map(card).join(''):'<p class="nw-empty">'+(['COURTS','TRIB','PROF'].indexOf(view)>-1&&!n?'No verified items yet. This section shows only items taken from official court, tribunal or professional-body sources with their links. Nothing is shown until such an item is collected or added after checking the source.':'No updates match. '+(DB.length?'':'The first automated collection has not completed yet.'))+'</p>')}
function digest(){
 var days={};DB.forEach(function(i){var k=dkey(i);(days[k]=days[k]||[]).push(i)});
 var ks=Object.keys(days).sort().reverse().slice(0,14);
 $('nw-body').innerHTML=ks.length?ks.map(function(k){var a=days[k],off=a.filter(function(i){return i.official}),pend=a.filter(function(i){return i.status==='Pending Verification'});
  return '<section class="nw-day"><h3>'+esc(fd(k+'T12:00:00+05:30'))+' <small>'+a.length+' items &middot; '+off.length+' official &middot; '+pend.length+' pending verification</small></h3><ul>'+a.slice(0,12).map(function(i){return '<li><span class="nw-tag '+(i.official?'off':(i.status==='Pending Verification'?'pend':'rep'))+'">'+esc(i.official?'Official':(i.status==='Pending Verification'?'Pending':'Report'))+'</span> <a href="'+esc(i.link)+'" target="_blank" rel="noopener noreferrer">'+esc(i.headline)+'</a> <small>'+esc(i.category)+'</small></li>'}).join('')+'</ul></section>'}).join(''):'<p class="nw-empty">No digest yet. The first automated collection has not completed.</p>'}
function archive(){
 var m={};DB.forEach(function(i){var k=dkey(i).slice(0,7);(m[k]=m[k]||[]).push(i)});
 var ks=Object.keys(m).sort().reverse();
 $('nw-body').innerHTML=ks.length?'<p class="nw-note">Historical archive by month. Select a month to open it.</p>'+ks.map(function(k){var p=k.split('-');return '<details class="nw-mon"><summary>'+MON[+p[1]-1]+' '+p[0]+' ('+m[k].length+')</summary>'+m[k].map(function(i){return '<p class="nw-ar"><small>'+esc(fd(i.published))+'</small> <a href="'+esc(i.link)+'" target="_blank" rel="noopener noreferrer">'+esc(i.headline)+'</a> <small>'+esc(i.category)+' &middot; '+esc(i.status)+'</small></p>'}).join('')+'</details>'}).join(''):'<p class="nw-empty">The archive is empty until the first automated collection completes.</p>'}
function srcs(){
 var s=ST.sources||{},k=Object.keys(s);
 $('nw-body').innerHTML='<p class="nw-note">Each source is read politely. Pages that need login, CAPTCHA or JavaScript are not bypassed; they simply show as not readable.</p><div class="nw-tw"><table class="nw-t"><thead><tr><th>Source</th><th>Type</th><th>Last run</th><th>Last read OK</th><th>Items</th></tr></thead><tbody>'+(k.length?k.map(function(x){var r=s[x];return '<tr><td><a href="'+esc(r.url)+'" target="_blank" rel="noopener noreferrer">'+esc(r.name)+'</a></td><td>'+(r.official?'Official':'News report')+'</td><td>'+(r.ok?'Read':'<span class="nw-bad">Not read: '+esc(r.error||'')+'</span>')+'</td><td>'+esc(r.last_ok?fd(r.last_ok,true):'Never')+'</td><td>'+(r.items||0)+'</td></tr>'}).join(''):'<tr><td colspan="5">No run recorded yet.</td></tr>')+'</tbody></table></div>'}
load();
})();
