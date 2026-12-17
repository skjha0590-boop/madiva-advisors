/* MADIVA Fixed Asset & Depreciation calculator UI. Runs in the browser; nothing is sent anywhere. Inputs are kept in this browser only. */
(function(){'use strict';
var D=window.MDEP,$=function(i){return document.getElementById(i)},KEY='ma:v1:dep',S={e:{name:'',fy:'2026-27',dt:'',cap40:false},assets:[],audit:[],bo:{}},LAST={},EDIT=null;
function v(i){var e=$(i);return e?e.value:''}function ck(i){var e=$(i);return !!(e&&e.checked)}
function inr(x,d){x=Number(x)||0;return x.toLocaleString('en-IN',{minimumFractionDigits:d==null?2:d,maximumFractionDigits:d==null?2:d})}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function dmy(t){if(t==null)return '-';var s=D.fd(t);return s.slice(8)+'-'+s.slice(5,7)+'-'+s.slice(0,4)}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function load(){try{var o=JSON.parse(localStorage.getItem(KEY)||'null');if(o&&o.assets)S=o}catch(e){}}
function tbl(head,rows,o){o=o||{};return '<div class="gx-tw"><table class="gx-t"><thead><tr>'+head.map(function(h,i){return '<th'+(o.num&&o.num.indexOf(i)>=0?' class="n"':'')+'>'+h+'</th>'}).join('')+'</tr></thead><tbody>'+rows.map(function(r){var t=r.tot;var c=r.c||r;return '<tr'+(t?' class="tot"':'')+'>'+c.map(function(x,i){return '<td'+(o.num&&o.num.indexOf(i)>=0?' class="n"':'')+'>'+x+'</td>'}).join('')+'</tr>'}).join('')+'</tbody></table></div>'}
function note(t,c){return '<div class="gx-n '+(c||'')+'">'+t+'</div>'}
var FIELDS=['id','name','cat','desc','inv','pur','use','orig','gst','itc','cap','res','life','method','open','loc','disp','sale','tax','shift','reason'];
function formAsset(){var a={};FIELDS.forEach(function(f){a[f]=v('a-'+f)});a.addl=ck('a-addl');return a}
function raw(a){return {id:a.id,name:a.name,cat:a.cat,desc:a.desc,inv:a.inv,purchase:a.pur,use:a.use,orig:a.orig,gst:a.gst,itc:a.itc,cap:a.cap,res:a.res,life:a.life,method:a.method,openWDV:a.open,loc:a.loc,disp:a.disp,saleAmt:a.disp?a.sale:'',taxBlock:a.tax,addl:a.addl,shift:a.shift,reason:a.reason}}
function setForm(a){FIELDS.forEach(function(f){var e=$('a-'+f);if(e)e.value=a&&a[f]!=null?a[f]:(f==='itc'?'ELIGIBLE':f==='method'?'SLM':f==='shift'?'1':'')});$('a-addl').checked=!!(a&&a.addl)}
/* ---------- calculation ---------- */
function calc(){
 var fy=S.e.fy,N=[],skipped=[];
 S.assets.forEach(function(a){var o=D.normalize(raw(a));o.src=a;
  if(!o.errors.length&&o.use>D.fyEnd(fy)){skipped.push(o.id+' (put to use after '+fy+')');return}
  if(!o.errors.length&&D.CO_FYS.indexOf(D.fyOf(o.use))<0&&!(o.openWDV!=null))o.errors.push('Put to use before FY 2015-16: Schedule II rules are loaded from 2015-16. Enter the opening WDV at the start of '+fy+'.');
  N.push(o)});
 var B={};N.forEach(function(o){B[o.id]=o.errors.length?null:D.bookYears(o,fy)});
 var ov={};Object.keys(S.bo).forEach(function(k){if(S.bo[k]&&S.bo[k].val!=null&&S.bo[k].reason)ov[k]={val:S.bo[k].val,reason:S.bo[k].reason}});
 var T=D.taxChain(N,fy,{openOverride:ov,cap40:!!S.e.cap40});
 var dt=S.e.dt===''?null:parseFloat(S.e.dt);
 var R=T.error?[]:D.reconcile(N,fy,T,isFinite(dt)?dt:null);
 LAST={fy:fy,N:N,B:B,T:T,R:R,skipped:skipped,dt:isFinite(dt)?dt:null,S:S};
 var tb={cost:0,open:0,add:0,dep:0,disp:0,close:0,accum:0,gain:0};N.forEach(function(o){var c=cur(o);if(o.errors.length||!c)return;tb.cost+=o.cost;tb.open+=c.open;tb.add+=c.add;tb.dep+=c.dep;tb.disp+=c.disposal;tb.close+=c.close;tb.accum+=c.accum;if(c.gain!=null)tb.gain+=c.gain});LAST.totBook=tb;
 var tt={o:0,f:0,hh:0,s:0,n:0,a:0,d:0,c:0,g:0};if(!T.error)T.blocks.forEach(function(b){var c=b.cur;tt.o+=c.open;tt.f+=c.addF;tt.hh+=c.addH;tt.s+=c.sales;tt.n+=c.normal;tt.a+=c.addl;tt.d+=c.dep;tt.c+=c.close;tt.g+=c.stcg});LAST.totTax=tt;return LAST}
function cur(o){var r=LAST.B[o.id];if(!r||!r.length)return null;var c=r[r.length-1];return c.fy===LAST.fy?c:null}
/* ---------- renderers ---------- */
function sheetRows(){var f=LAST.fy,rows=[],tot={cost:0,open:0,add:0,dep:0,disp:0,close:0,accum:0,gain:0};
 LAST.N.forEach(function(o){if(o.errors.length){rows.push({c:[esc(o.id),esc(o.name),'<span class="err">'+o.errors.join(' ')+'</span>','','','','','','','','','','','',''],tot:0});return}
  var c=cur(o);if(!c)return;var K=o.K,ann=o.method==='SLM'?(o.cost-o.res)/o.life:0,rt=D.bookRate(o);
  tot.cost+=o.cost;tot.open+=c.open;tot.add+=c.add;tot.dep+=c.dep;tot.disp+=c.disposal;tot.close+=c.close;tot.accum+=c.accum;if(c.gain!=null)tot.gain+=c.gain;
  rows.push([esc(o.id),esc(o.name),esc(K.n),o.method,inr(o.cost),inr(o.res)+(o.resAssumed?'*':''),o.life+(o.overrides.some(function(x){return x.field.indexOf('life')>=0})?' (override)':''),o.method==='SLM'?inr(ann):(rt*100).toFixed(4)+'%',inr(o.method==='SLM'?ann/12:(c.base*rt/12)),inr(c.open),inr(c.add),inr(c.dep),inr(c.accum),inr(c.close),c.remLife.toFixed(2)+' / '+c.status])});
 rows.push({tot:1,c:['Total','','','',inr(tot.cost),'','','','',inr(tot.open),inr(tot.add),inr(tot.dep),inr(tot.accum),inr(tot.close),'']});LAST.totBook=tot;return rows}
function renderCo(){var rows=sheetRows(),fy=LAST.fy,cr=D.coRule(fy);
 var h=note('<b>Companies Act, 2013 - Schedule II</b> | FY '+fy+' ('+dmy(D.fyStart(fy))+' to '+dmy(D.fyEnd(fy))+') | rule effective '+(cr?cr.effective:'-')+'<br>'+D.CO_SRC+'<br>Pro-rata is on actual days from the date put to use (or to the date of disposal) over the days in the year. Annual depreciation shown is the full-year amount; monthly = annual / 12. * residual assumed at 5% of cost - confirm.')+
 tbl(['ID','Asset','Schedule II class','Method','Capitalised cost','Residual','Useful life (yrs)','Annual dep. / WDV rate','Monthly dep.','Opening carrying','Additions','Depreciation for the year','Accumulated depreciation','Closing carrying value','Remaining life (yrs) / status'],rows,{num:[4,5,7,8,9,10,11,12,13]});
 if(LAST.skipped.length)h+=note('Not yet acquired at the end of FY '+fy+' and excluded: '+esc(LAST.skipped.join(', ')),'');
 var opts=LAST.N.filter(function(o){return !o.errors.length&&cur(o)}).map(function(o){return '<option value="'+esc(o.id)+'">'+esc(o.id+' - '+o.name)+'</option>'}).join('');
 h+='<h3>Year-wise schedule and monthly depreciation for one asset</h3><div class="gx-f"><label for="co-pick">Asset</label><select id="co-pick">'+opts+'</select></div><div id="co-yw"></div>';
 $('co-out').innerHTML=h;var p=$('co-pick');if(p){p.onchange=renderYW;renderYW()}}
function renderYW(){var id=v('co-pick'),o=null;LAST.N.forEach(function(x){if(x.id===id)o=x});if(!o)return;var rs=LAST.B[o.id]||[];
 var h=tbl(['Financial year','Opening','Addition','Depreciation','Disposal (carrying value removed)','Gain / (loss) on disposal','Closing carrying','Accumulated depreciation','Remaining life (yrs)'],rs.map(function(r){return [r.fy,inr(r.open),inr(r.add),inr(r.dep),inr(r.disposal),r.gain==null?'-':inr(r.gain),inr(r.close),inr(r.accum),r.remLife.toFixed(2)]}),{num:[1,2,3,4,5,6,7,8]});
 var m=D.monthly(o,LAST.fy);if(m.length)h+='<h3>Monthly depreciation, FY '+LAST.fy+'</h3>'+tbl(['Month','Days in service','Depreciation'],m.map(function(x){var d=new Date(x.month);return [['Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec','Jan','Feb','Mar'][(d.getUTCMonth()+9)%12]+' '+d.getUTCFullYear(),x.days,inr(x.dep)]}).concat([{tot:1,c:['Total','',inr(m.reduce(function(a,x){return a+x.dep},0))]}]),{num:[1,2]});
 $('co-yw').innerHTML=h}
function renderTax(){var T=LAST.T,h='';
 if(T.error){$('tx-out').innerHTML=note(T.error,'err');return}
 var ru=T.rule;h+=note('<b>'+ru.label+'</b> | '+ru.act+' | effective '+ru.effective+(ru.verified?' | <span class="ok">verified against supplied statute text</span>':' | <span class="err">NOT VERIFIED - official check pending</span>')+'<br>'+ru.src+'<br>'+ru.halfSrc+'<br>'+ru.addlSrc+'<br>Companies Act rates and lives are never used here; blocks and rates come only from the Income-tax rule table. Sale proceeds are first set against the opening WDV and full-rate additions, then against half-rate additions (stated convention). Depreciation is limited to profits under the Act (s.33(11) in 2026-27) - that limit is not modelled.');
 if(T.errors&&T.errors.length)h+=note(T.errors.join('<br>'),'err');
 var rows=[],t={o:0,f:0,hh:0,s:0,n:0,a:0,d:0,c:0,g:0};
 T.blocks.forEach(function(b){var c=b.cur;t.o+=c.open;t.f+=c.addF;t.hh+=c.addH;t.s+=c.sales;t.n+=c.normal;t.a+=c.addl;t.d+=c.dep;t.c+=c.close;t.g+=c.stcg;
  rows.push([esc(b.block.id),esc(b.block.n),c.rate+'%',inr(c.open),inr(c.addF),inr(c.addH),inr(c.sales),inr(c.pool),inr(c.normal)+(c.capped?' (40% cap)':''),inr(c.addl),inr(c.dep),inr(c.close),c.stcg?'<span class="err">'+inr(c.stcg)+' (deemed short-term capital gain)</span>':'-'])});
 rows.push({tot:1,c:['Total','','',inr(t.o),inr(t.f),inr(t.hh),inr(t.s),'',inr(t.n),inr(t.a),inr(t.d),inr(t.c),inr(t.g)]});LAST.totTax=t;
 h+='<h3>Block-wise depreciation, '+ru.label+'</h3>'+tbl(['Block','Description','Rate','Opening WDV','Additions (used 180 days or more)','Additions (used under 180 days: half rate)','Sale consideration','WDV before depreciation','Normal depreciation','Additional depreciation','Total depreciation','Closing WDV','Block result'],rows,{num:[2,3,4,5,6,7,8,9,10,11]});
 T.blocks.forEach(function(b){h+='<h3>Block '+esc(b.block.id)+' - year-wise ('+esc(b.block.n)+')</h3>'+(b.override?note('Brought-forward WDV of Rs '+inr(b.override.val)+' entered by the user for '+LAST.fy+'. Reason: '+esc(b.override.reason),''):'')+tbl(['Year','Rate','Opening','Additions full','Additions half','Sales','Normal dep.','Additional dep.','Closing','Rule status'],b.rows.map(function(r){return [r.fy,r.rate+'%',inr(r.open),inr(r.addF),inr(r.addH),inr(r.sales),inr(r.normal),inr(r.addl),inr(r.close),r.rule.verified?'Verified':'Not verified']}),{num:[1,2,3,4,5,6,7,8]})});
 $('tx-out').innerHTML=h}
function sumYears(){var yrs={};
 LAST.N.forEach(function(o){var r=LAST.B[o.id];(r||[]).forEach(function(x){var y=yrs[x.fy]=yrs[x.fy]||{fy:x.fy,bk:0,tx:0,add:0};y.bk+=x.dep;y.add+=x.add})});
 if(!LAST.T.error)LAST.T.blocks.forEach(function(b){b.rows.forEach(function(x){var y=yrs[x.fy]=yrs[x.fy]||{fy:x.fy,bk:0,tx:0,add:0};y.tx+=x.dep})});
 return Object.keys(yrs).sort().map(function(k){return yrs[k]})}
function catSum(){var g={};LAST.N.forEach(function(o){var c=cur(o);if(!c)return;var k=o.K.g;var x=g[k]=g[k]||{g:k,cost:0,open:0,add:0,dep:0,disp:0,close:0};x.cost+=o.cost;x.open+=c.open;x.add+=c.add;x.dep+=c.dep;x.disp+=c.disposal;x.close+=c.close});return Object.keys(g).sort().map(function(k){return g[k]})}
function monthSum(){var m=[];for(var i=0;i<12;i++)m.push(0);LAST.N.forEach(function(o){if(o.errors.length||!cur(o))return;D.monthly(o,LAST.fy).forEach(function(x,i){m[i]+=x.dep})});return m}
var D_names=['Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec','Jan','Feb','Mar'];
function renderSched(){var b=LAST.totBook,t=LAST.totTax||{o:0,f:0,hh:0,s:0,n:0,a:0,d:0,c:0,g:0},h='';
 h+='<h3>A. Financial-statement depreciation (Companies Act, FY '+LAST.fy+')</h3>'+tbl(['Particulars','Amount (Rs.)'],[['Opening WDV (carrying value)',inr(b.open)],['Additions',inr(b.add)],['Disposals (carrying value removed)',inr(b.disp)],{c:['Depreciable base (opening + additions)',inr(b.open+b.add)],tot:1},['Depreciation',inr(b.dep)],{c:['Closing WDV (carrying value)',inr(b.close)],tot:1}],{num:[1]});
 h+='<h3>B. Income-tax depreciation (all blocks, '+(LAST.T.rule?LAST.T.rule.label:LAST.fy)+')</h3>'+(LAST.T.error?note(LAST.T.error,'err'):tbl(['Particulars','Amount (Rs.)'],[['Opening WDV',inr(t.o)],['Additions',inr(t.f+t.hh)],['Disposals (sale consideration)',inr(t.s)],{c:['Depreciable base (opening + additions - sales)',inr(t.o+t.f+t.hh-t.s)],tot:1},['Depreciation (normal + additional)',inr(t.d)],{c:['Closing WDV',inr(t.c)],tot:1}],{num:[1]}));
 h+='<h3>C. Category-wise book depreciation</h3>'+tbl(['Category','Capitalised cost','Opening WDV','Additions','Disposals','Depreciation','Closing WDV'],catSum().map(function(x){return [esc(x.g),inr(x.cost),inr(x.open),inr(x.add),inr(x.disp),inr(x.dep),inr(x.close)]}),{num:[1,2,3,4,5,6]});
 h+='<h3>D. Year-wise depreciation (book vs tax)</h3>'+tbl(['Financial year','Additions (book)','Book depreciation (Companies Act)','Tax depreciation (Income-tax)'],sumYears().map(function(y){return [y.fy,inr(y.add),inr(y.bk),LAST.T.error?'n/a':inr(y.tx)]}),{num:[1,2,3]});
 var ms=monthSum();h+='<h3>E. Monthly book depreciation, FY '+LAST.fy+'</h3>'+tbl(['Month','Depreciation'],ms.map(function(x,i){return [D_names[i],inr(x)]}).concat([{tot:1,c:['Total',inr(ms.reduce(function(a,x){return a+x},0))]}]),{num:[1]});
 h+='<p class="gx-n">Asset-wise depreciation is in the Companies Act tab; asset-wise year-wise and monthly detail is available there by selecting an asset.</p>';$('sc-out').innerHTML=h}
function renderRec(){var R=LAST.R,h='';if(LAST.T.error){$('rc-out').innerHTML=note(LAST.T.error,'err');return}
 var tb=0,tt=0,tc=0,tw=0,td=0,any=false;
 var rows=R.map(function(r){tb+=r.bookDep;tt+=r.taxDep;tc+=r.bookCarry;tw+=r.taxWDV;if(r.dt!=null){td+=r.dt;any=true}return [esc(r.id),esc(r.name),inr(r.bookDep),inr(r.taxDep),inr(r.diff),inr(r.bookCarry),inr(r.taxWDV),inr(r.tdiff),r.kind,r.dt==null?'rate not entered':inr(r.dt)]});
 rows.push({tot:1,c:['Total','',inr(tb),inr(tt),inr(tb-tt),inr(tc),inr(tw),inr(tc-tw),'',any?inr(td):'-']});
 h+=note('Book depreciation (Companies Act) vs tax depreciation (Income-tax) by block, FY '+LAST.fy+'. Deferred tax = (book carrying value - tax WDV) x the tax rate you enter in Setup (no rate is assumed). A book carrying value above the tax WDV gives a deferred tax liability; below gives a deferred tax asset. Recognition of a DTA needs a separate probability assessment under the applicable accounting standard.')+tbl(['Block','Description','Book depreciation','Tax depreciation','Difference (book - tax)','Book carrying value','Tax WDV','Temporary difference','Nature','Deferred tax (Rs.)'],rows,{num:[2,3,4,5,6,7,9]});
 if(LAST.skipped.length)h+=note('Excluded (not yet acquired): '+esc(LAST.skipped.join(', ')));$('rc-out').innerHTML=h}
function renderAudit(){var a=S.audit.slice().reverse();$('ov-out').innerHTML=a.length?tbl(['Date and time','Reference','Field','Original (statutory / system default)','Overridden to','Reason given'],a.map(function(x){return [esc(x.ts),esc(x.ref),esc(x.field),esc(x.from),esc(x.to),esc(x.reason)]})):note('No overrides recorded. A change to a statutory life, a residual above 5%, a capitalised cost different from cost + non-creditable GST, or a block opening WDV needs a written reason and is logged here with the date and time. The log is append-only in this browser.')}
function renderRules(){var h='<h3>Companies Act, 2013 - Schedule II useful lives (book depreciation only)</h3>'+note(D.CO_SRC+' Effective 01-04-2014; supported financial years: '+D.CO_FYS[0]+' to '+D.CO_FYS[D.CO_FYS.length-1]+'. Extra-shift depreciation is applied only where the class is marked below.')+
 tbl(['Class','Group','Description','Useful life (years)','Extra shift allowed','Suggested tax block (confirm)','Source / effective'],D.CLASSES.map(function(k){return [k.c,k.g,esc(k.n)+(k.note?'<br><small>'+esc(k.note)+'</small>':''),k.life||'user-specified',k.shift?'Yes (no NESD)':'No / not verified',k.tax||'choose manually','Sch. II Part C; 01-04-2014; secondary-source copy']}),{num:[3]});
 h+='<h3>Income-tax block rates (tax depreciation only)</h3>'+D.TAX_FYS.map(function(f){var r=D.TAXRULE(f);return '<p><b>'+r.label+'</b> ('+r.act+', effective '+r.effective+') - '+(r.verified?'<span class="ok">verified</span>':'<span class="err">NOT VERIFIED</span>')+'<br><small>'+esc(r.src)+'</small></p>'}).join('')+
 tbl(['Block','Description','Rate % (all loaded years)','Additional depreciation','Date conditions'],D.BLOCKS.map(function(b){return [b.id,esc(b.n)+(b.note?'<br><small>'+esc(b.note)+'</small>':''),b.rate,b.addl?'Eligible if new plant/machinery (user flag)':'Not offered',b.from?('Acquired '+b.from+' to '+b.to+'; used before '+b.useBefore):'-']}),{num:[2]})+
 note('Items not listed here (for example other special-rate machinery items) are not given a rate by this tool. Use the manual block override with the Appendix reference rather than relying on a guessed rate. Tax rates for 2022-23 to 2025-26 are marked NOT VERIFIED because the Income-tax Act, 1961 / Rules, 1962 text was not in the supplied sources.');$('ru-out').innerHTML=h}
function renderList(){var rows=S.assets.map(function(a,i){var o=D.normalize(raw(a));return [esc(a.id),esc(a.name),esc(o.K?o.K.n:'?'),a.method,inr(o.cost),a.pur,a.use,a.disp||'-',o.errors.length?'<span class="err">'+esc(o.errors.join(' '))+'</span>':'<span class="ok">OK</span>'+(o.warnings.length?'<br><small>'+esc(o.warnings.join(' '))+'</small>':''),'<button type="button" class="gx-b ghost" data-ed="'+i+'">Edit</button> <button type="button" class="gx-b ghost" data-dl="'+i+'">Delete</button>']});
 $('as-list').innerHTML=S.assets.length?tbl(['ID','Asset','Class','Method','Capitalised cost','Purchase','Put to use','Disposal','Check','Action'],rows,{num:[4]}):note('No assets yet. Fill the form and press "Add / update asset", or load the test data.');
 Array.prototype.forEach.call($('as-list').querySelectorAll('button'),function(b){b.onclick=function(){if(b.dataset.ed!=null){var a=S.assets[+b.dataset.ed];EDIT=+b.dataset.ed;setForm(a);live()}else{S.assets.splice(+b.dataset.dl,1);save();all()}}})}
function renderBo(){var ks=Object.keys(S.bo);$('bo-list').innerHTML=ks.length?tbl(['Block','Brought-forward WDV at start of FY','Reason','Action'],ks.map(function(k){return [k,inr(S.bo[k].val),esc(S.bo[k].reason),'<button type="button" class="gx-b ghost" data-rb="'+k+'">Remove</button>']}),{num:[1]}):'';
 Array.prototype.forEach.call($('bo-list').querySelectorAll('button'),function(b){b.onclick=function(){delete S.bo[b.dataset.rb];save();all()}})}
/* live panel for the form (Module 7) */
function live(){var a=formAsset(),o=D.normalize(raw(a)),h='';
 if(o.errors.length&&!(o.K&&a.orig))h=note('Enter the asset details to see the automatic calculation.');
 else{h=(o.errors.length?note(o.errors.join('<br>'),'err'):'')+(o.warnings.length?note(o.warnings.join('<br>')):'')+(o.overrides.length?note('Override detected: '+o.overrides.map(function(x){return x.field+': '+x.from+' to '+x.to}).join('; ')+'. Reason is mandatory and will be written to the audit trail.'):'');
  if(!o.errors.length){var rs=D.bookYears(o,D.fyOf(o.use)>S.e.fy?D.fyOf(o.use):S.e.fy),c=rs&&rs.length?rs[rs.length-1]:null;
   if(c){var ann=o.method==='SLM'?(o.cost-o.res)/o.life:null,rt=D.bookRate(o);h+=tbl(['Item','Value'],[['Applicable method',o.method==='SLM'?'Straight line (Companies Act, Sch. II)':'Written down value (Companies Act, Sch. II)'],['Capitalised cost',inr(o.cost)+' (original '+inr(o.orig)+(o.itc==='INELIGIBLE'?' + ineligible GST '+inr(o.gst):' ; GST credit eligible, not capitalised')+')'],['Useful life / residual',o.life+' years / '+inr(o.res)],['Depreciable amount',inr(o.cost-o.res)],['Rate / annual depreciation',o.method==='SLM'?'Annual '+inr(ann)+' ('+(100/o.life).toFixed(4)+'% p.a.)':'WDV rate '+(rt*100).toFixed(4)+'% p.a.'],['Monthly depreciation (full month)',o.method==='SLM'?inr(ann/12):inr(c.base*rt/12)+' (on opening value of the year)'],['Opening WDV for FY '+c.fy,inr(c.open)],['Depreciation for FY '+c.fy,inr(c.dep)],['Accumulated depreciation',inr(c.accum)],['Closing carrying value',inr(c.close)],['Remaining useful life',c.remLife.toFixed(2)+' years'],['Income-tax block (separate from the above)',o.tb?o.tb.id+' @ '+o.tb.rate+'% (tax rules, not Companies Act)':'-']],{num:[]})}}}
 $('as-live').innerHTML=h}
function renderDash(){var b=LAST.totBook||{},t=LAST.totTax,n=LAST.N.filter(function(o){return !o.errors.length}).length;
 $('ds-out').innerHTML=tbl(['Indicator','Value'],[['Company',esc(S.e.name||'(not entered)')],['Financial year',LAST.fy],['Assets entered / valid',S.assets.length+' / '+n],['Book depreciation (Companies Act)',inr(b.dep||0)],['Tax depreciation (Income-tax)',LAST.T.error?'n/a':inr(t?t.d:0)],['Closing book carrying value',inr(b.close||0)],['Closing tax WDV',LAST.T.error?'n/a':inr(t?t.c:0)]],{num:[]})}
function all(){save();calc();$('e-fy').value=S.e.fy;renderList();renderBo();renderCo();renderTax();renderSched();renderRec();renderAudit();renderRules();renderDash();live();var v1=(LAST.N.some(function(o){return o.errors.length}));$('st-msg').innerHTML=v1?'<span class="err">Some assets have errors - see the asset list.</span>':''}
function logAudit(o,ref){o.overrides.forEach(function(x){var last=null;S.audit.forEach(function(y){if(y.ref===ref&&y.field===x.field)last=y});if(!last||String(last.to)!==String(x.to)||last.reason!==o.reason)S.audit.push({ts:new Date().toISOString().replace('T',' ').slice(0,19)+' UTC',ref:ref,field:x.field,from:String(x.from),to:String(x.to),reason:o.reason})})}
function msg(t,err){var m=$('st-msg');m.innerHTML='<span class="'+(err?'err':'ok')+'">'+esc(t)+'</span>'}
function addAsset(){var a=formAsset(),o=D.normalize(raw(a));if(o.errors.length){msg(o.errors.join(' '),true);return}
 var dup=-1;S.assets.forEach(function(x,i){if(x.id===a.id)dup=i});if(EDIT!=null&&EDIT>=0)S.assets[EDIT]=a;else if(dup>=0)S.assets[dup]=a;else S.assets.push(a);EDIT=null;logAudit(o,a.id);save();setForm(null);all();msg('Asset '+a.id+' saved.')}
function demo(){S={e:{name:'TEST DATA - Sample Company Pvt Ltd',fy:'2026-27',dt:'25.17',cap40:false},assets:[],audit:[],bo:{}};
 function A(o){var b={id:'',name:'',cat:'',desc:'TEST DATA',inv:'INV-T',pur:'',use:'',orig:'',gst:'0',itc:'ELIGIBLE',cap:'',res:'',life:'',method:'SLM',open:'',loc:'Kolkata',disp:'',sale:'',tax:'',shift:'1',reason:'',addl:false};for(var k in o)b[k]=o[k];S.assets.push(b)}
 A({id:'A-001',name:'CNC machine',cat:'PM_GEN',pur:'2024-08-12',use:'2024-08-20',orig:'1500000',gst:'270000',res:'75000',addl:true});
 A({id:'A-002',name:'Laptop (put to use late in year)',cat:'COMP_END',method:'WDV',pur:'2026-10-05',use:'2026-10-05',orig:'85000',gst:'15300',itc:'INELIGIBLE',res:'5000'});
 A({id:'A-003',name:'Office furniture',cat:'FURN',pur:'2025-06-15',use:'2025-06-15',orig:'400000',gst:'72000',res:'20000'});
 A({id:'A-004',name:'Office building',cat:'BLD_OTH',pur:'2024-04-01',use:'2024-04-01',orig:'12000000',res:'600000'});
 A({id:'A-005',name:'Motor car (sold)',cat:'VEH_CAR',method:'WDV',pur:'2025-11-10',use:'2025-11-10',orig:'1200000',gst:'336000',itc:'INELIGIBLE',res:'76800',disp:'2026-12-15',sale:'900000'});
 A({id:'A-006',name:'Desktop (fully depreciated)',cat:'COMP_END',pur:'2022-04-10',use:'2022-04-10',orig:'60000',res:'3000'});
 A({id:'A-007',name:'Accounting software',cat:'INTANG',pur:'2026-05-20',use:'2026-05-20',orig:'300000',gst:'54000',life:'5',res:'0',reason:'Useful life of 5 years assessed by management for the licence term; Schedule II gives no life for intangibles (accounting-standard basis).'});
 A({id:'A-008',name:'Server',cat:'COMP_SRV',pur:'2023-04-05',use:'2023-04-05',orig:'500000',gst:'90000',res:'25000'});
 S.assets.forEach(function(a){var o=D.normalize(raw(a));logAudit(o,a.id)});setForm(null);all();msg('Test data loaded (marked TEST DATA - not a client record).')}
function init(){load();
 var tabs=document.querySelectorAll('#ma-tabs button');tabs.forEach(function(b){b.addEventListener('click',function(){tabs.forEach(function(x){x.classList.remove('on');$(x.dataset.t).hidden=true});b.classList.add('on');$(b.dataset.t).hidden=false})});tabs[0].classList.add('on');
 $('e-name').value=S.e.name||'';$('e-fy').value=S.e.fy;$('e-dt').value=S.e.dt||'';$('e-cap40').checked=!!S.e.cap40;setForm(null);
 ['e-name','e-fy','e-dt','e-cap40'].forEach(function(i){$(i).addEventListener('input',function(){S.e={name:v('e-name'),fy:v('e-fy'),dt:v('e-dt'),cap40:ck('e-cap40')};all()});$(i).addEventListener('change',function(){S.e={name:v('e-name'),fy:v('e-fy'),dt:v('e-dt'),cap40:ck('e-cap40')};all()})});
 FIELDS.concat(['addl']).forEach(function(f){var e=$('a-'+f);if(e){e.addEventListener('input',live);e.addEventListener('change',function(){if(f==='cat'){var k=D.cls(v('a-cat'));if(k){if(!v('a-life'))$('a-life').placeholder=k.life?('Default '+k.life+' years'):'Enter life + basis'}}live()})}});
 $('a-save').onclick=addAsset;$('a-new').onclick=function(){EDIT=null;setForm(null);live()};
 $('bo-add').onclick=function(){var b=v('bo-block'),x=parseFloat(v('bo-val')),r=v('bo-reason').trim();if(!b||!isFinite(x)||x<0){msg('Enter the block and a valid WDV.',true);return}if(!r){msg('A reason is mandatory for the opening WDV override.',true);return}S.bo[b]={val:x,reason:r};S.audit.push({ts:new Date().toISOString().replace('T',' ').slice(0,19)+' UTC',ref:'Block '+b,field:'Brought-forward WDV at start of '+S.e.fy,from:'computed from asset roll-forward',to:inr(x),reason:r});$('bo-val').value='';$('bo-reason').value='';all()};
 $('x-test').onclick=demo;$('x-clear').onclick=function(){try{localStorage.removeItem(KEY)}catch(e){}location.reload()};
 all()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
window.MDEPUI={calc:calc,all:all,S:function(){return S},LAST:function(){return LAST},demo:demo,sumYears:sumYears,catSum:catSum,monthSum:monthSum,inr:inr,dmy:dmy,cur:cur,msg:msg};
})();
