# Income Tax Calculator panel for the homepage "Explore MADIVA" card.
# Rates below are taken from the Income Tax Department's published slab page for AY 2026-27 / TY 2026-27
# and the Budget 2026 Memorandum (no change in rates). See ASSUMPTIONS in the panel for items that
# rest on the Finance Act 2025 text (standard deduction, 87A marginal relief) rather than the portal page.

JS_ENGINE = r"""
var TC_DATA={
 'a2025':{act:'Income-tax Act, 2025',years:[['2026-27','Tax Year 2026-27']],sec:{newreg:'section 202',rebate:'section 156'}},
 'a1961':{act:'Income-tax Act, 1961',years:[['2026-27','Assessment Year 2026-27 (FY 2025-26)']],sec:{newreg:'section 115BAC',rebate:'section 87A'}}
};
/* Verified: incometax.gov.in "Tax Slabs for AY 2026-27" page and Budget 2026 Memorandum (rates unchanged for Tax Year 2026-27). */
var TC_RATES={
 newSlabs:[[400000,0],[800000,.05],[1200000,.10],[1600000,.15],[2000000,.20],[2400000,.25],[Infinity,.30]],
 oldSlabs:{
  u60:[[250000,0],[500000,.05],[1000000,.20],[Infinity,.30]],
  s60:[[300000,0],[500000,.05],[1000000,.20],[Infinity,.30]],
  s80:[[500000,0],[1000000,.20],[Infinity,.30]]},
 rebateNew:{limit:1200000,max:60000},
 rebateOld:{limit:500000,max:12500},
 surcharge:[[5000000,.10],[10000000,.15],[20000000,.25],[50000000,null]], /* >5Cr: 25% new, 37% old */
 cess:.04,
 std:{newr:75000,oldr:50000},
 caps:{c80c:150000,ccd1b:50000,tta:10000,ttb:50000,hpLoss:200000}
};
function tcR10(x){return Math.round(x/10)*10}
function tcSlabTax(inc,slabs){var t=0,prev=0;for(var i=0;i<slabs.length;i++){var ub=slabs[i][0],r=slabs[i][1];if(inc>prev)t+=(Math.min(inc,ub)-prev)*r;prev=ub;if(inc<=ub)break}return t}
function tcSurRate(inc,regime){var b=TC_RATES.surcharge,T=0,r=0,prevR=0,k=-1;
 for(var i=0;i<b.length;i++){var th=b[i][0];var rate=b[i][1];if(rate===null)rate=(regime==='new')?.25:.37;if(inc>th){k=i;T=th;prevR=r;r=rate}}
 return {r:r,T:T,prevR:prevR,k:k}}
function tcSlabsFor(ctx,regime){if(regime==='new')return TC_RATES.newSlabs;
 var seniorOk=(ctx.cat==='Individual'&&ctx.res!=='NR');
 if(seniorOk&&ctx.age==='s80')return TC_RATES.oldSlabs.s80;if(seniorOk&&ctx.age==='s60')return TC_RATES.oldSlabs.s60;return TC_RATES.oldSlabs.u60}
/* ctx:{cat:'Individual'|'HUF',res:'RES'|'RNOR'|'NR',age:'u60'|'s60'|'s80'}  income: total income after deductions */
function tcTax(income,regime,ctx){
 var inc=tcR10(Math.max(0,income)),slabs=tcSlabsFor(ctx,regime),base=tcSlabTax(inc,slabs),elig=(ctx.cat==='Individual'&&ctx.res!=='NR'),rebate=0,rebateNote='';
 if(regime==='new'&&elig){var L=TC_RATES.rebateNew.limit;if(inc<=L)rebate=Math.min(base,TC_RATES.rebateNew.max);else if(base>inc-L){rebate=base-(inc-L);rebateNote='marginal relief on rebate'}}
 if(regime==='old'&&elig&&inc<=TC_RATES.rebateOld.limit)rebate=Math.min(base,TC_RATES.rebateOld.max);
 var after=base-rebate,sr=tcSurRate(inc,regime),sur=after*sr.r,surMR=0;
 if(sr.r>0){var taxT=tcSlabTax(sr.T,slabs),lim=taxT*(1+sr.prevR)+(inc-sr.T);if(after+sur>lim){surMR=(after+sur)-lim;sur=lim-after}}
 var cess=(after+sur)*TC_RATES.cess,total=tcR10(after+sur+cess);
 return {income:inc,base:base,rebate:rebate,rebateNote:rebateNote,after:after,surRate:sr.r,surcharge:sur,surMR:surMR,cess:cess,total:total}}
/* Advance: gather heads -> taxable income per regime */
function tcAdvance(f,ctx){
 var sal=f.salary||0,hp=f.hp||0,bus=f.bus||0,oth=f.oth||0,out={};
 /* NEW REGIME */
 var stdN=sal>0?Math.min(sal,TC_RATES.std.newr):0,salN=Math.max(0,sal-stdN);
 var hpN=Math.max(0,hp); /* let-out loss not set off, self-occupied interest not allowed */
 var gtiN=salN+hpN+bus+oth,dedN=Math.min(f.ccd2||0,Math.max(0,gtiN));
 out.new={gross:sal+hp+bus+oth,exempt:0,std:stdN,via:dedN,income:Math.max(0,gtiN-dedN)};
 /* OLD REGIME */
 var stdO=sal>0?Math.min(sal,TC_RATES.std.oldr):0,ex=Math.min(f.exempt||0,sal),pt=Math.min(f.ptax||0,Math.max(0,sal-ex-stdO));
 var salO=Math.max(0,sal-ex-stdO-pt);
 var hpO=hp-Math.min(f.hpint||0,TC_RATES.caps.hpLoss); if(hpO<-TC_RATES.caps.hpLoss)hpO=-TC_RATES.caps.hpLoss;
 var gtiO=Math.max(0,salO+hpO+bus+oth);
 var c80c=Math.min(f.c80c||0,TC_RATES.caps.c80c),c1b=Math.min(f.ccd1b||0,TC_RATES.caps.ccd1b),ttCap=(ctx.age!=='u60'&&ctx.cat==='Individual'&&ctx.res!=='NR')?TC_RATES.caps.ttb:TC_RATES.caps.tta;
 var tt=Math.min(f.tt||0,ttCap,oth),viaO=c80c+c1b+(f.ccd2||0)+(f.c80d||0)+(f.c80e||0)+(f.c80g||0)+tt+(f.othvia||0);
 viaO=Math.min(viaO,gtiO);
 out.old={gross:sal+hp+bus+oth,exempt:ex+pt,std:stdO,via:viaO,income:Math.max(0,gtiO-viaO),hpAdj:hpO-hp};
 return out}
"""

CSS = """
.tc-bar{margin:22px auto 0;max-width:640px;text-align:center}
.tc-open{display:inline-flex;align-items:center;justify-content:center;gap:10px;width:100%;box-sizing:border-box;padding:15px 22px;border-radius:12px;border:1px solid #E3CB92;background:linear-gradient(135deg,#E3CB92,#B8892B);color:#0A1830;font:700 16px/1.2 Inter,system-ui,sans-serif;letter-spacing:.04em;cursor:pointer;transition:transform .2s,box-shadow .2s}
.tc-open:hover,.tc-open:focus-visible{transform:translateY(-2px);box-shadow:0 8px 22px rgba(0,0,0,.35);outline:0}
.tc-open svg{width:22px;height:22px}.tc-open .tc-chev{transition:transform .25s}.tc-open[aria-expanded=true] .tc-chev{transform:rotate(180deg)}
.tc-panel{margin-top:20px;background:#FFFDF8;border:1px solid #DDB760;border-radius:14px;color:#0A1830;padding:22px;text-align:left}
.tc-panel[hidden]{display:none}
.tc-panel h3{font-family:Georgia,serif;margin:0 0 4px;font-size:clamp(20px,3vw,26px);color:#0A1830}
.tc-sub{margin:0 0 16px;color:#5c667a;font-size:14px}
.tc-tabs{display:flex;gap:6px;border-bottom:2px solid #E3CB92;margin-bottom:18px}
.tc-tab{flex:0 0 auto;padding:11px 20px;border:0;border-radius:10px 10px 0 0;background:transparent;font:600 15px Inter,system-ui,sans-serif;color:#0A1830;cursor:pointer}
.tc-tab[aria-selected=true]{background:linear-gradient(135deg,#0E1F3D,#0A1830);color:#E3CB92}
.tc-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px 18px}
.tc-f{display:flex;flex-direction:column;gap:5px;min-width:0}
.tc-f>label,.tc-f>span.l{font-size:13px;font-weight:600;color:#0E1F3D}
.tc-f .req{color:#b3261e}
.tc-in,.tc-sel{box-sizing:border-box;width:100%;padding:11px 12px;border:1px solid #B8892B;border-radius:8px;background:#fff;font:15px Inter,system-ui,sans-serif;color:#0A1830}
.tc-in:focus,.tc-sel:focus{outline:2px solid #DDB760;outline-offset:1px}
.tc-in[readonly]{background:#F6F2E8;color:#0A1830}
.tc-rs{display:flex;align-items:stretch}.tc-rs i{font-style:normal;padding:11px 12px;background:#F6F2E8;border:1px solid #B8892B;border-right:0;border-radius:8px 0 0 8px;font-weight:700}.tc-rs .tc-in{border-radius:0 8px 8px 0}
.tc-seg{display:flex;flex-wrap:wrap;border:1px solid #B8892B;border-radius:8px;overflow:hidden}
.tc-seg button{flex:1 1 130px;padding:10px 8px;border:0;border-right:1px solid #E3CB92;background:#fff;font:600 13px Inter,system-ui,sans-serif;color:#0E1F3D;cursor:pointer;line-height:1.3}
.tc-seg button:last-child{border-right:0}.tc-seg button[aria-pressed=true]{background:linear-gradient(135deg,#0E1F3D,#0A1830);color:#E3CB92}.tc-seg button:disabled{opacity:.45;cursor:not-allowed}
.tc-radio{display:flex;gap:18px;flex-wrap:wrap;font-size:14px}.tc-radio label{display:flex;align-items:center;gap:6px;font-weight:600}
.tc-h{grid-column:1/-1;margin:10px 0 0;padding-top:12px;border-top:1px dashed #DDB760;font:700 12px Inter,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#8a6a1e}
.tc-hint{font-size:12px;color:#5c667a;margin:0}
.tc-act{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px}
.tc-btn{padding:11px 22px;border-radius:999px;border:1.5px solid #0E1F3D;background:#fff;color:#0E1F3D;font:700 14px Inter,sans-serif;cursor:pointer}
.tc-btn.p{background:linear-gradient(135deg,#E3CB92,#B8892B);border-color:#B8892B}
.tc-btn:hover{box-shadow:0 4px 12px rgba(10,24,48,.2)}
.tc-res{margin-top:22px;background:linear-gradient(160deg,#0E1F3D,#0A1830);border:1px solid #B8892B;border-radius:14px;padding:20px;color:#FFFDF8}
.tc-res h4{margin:0 0 12px;font:700 13px Inter,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#E3CB92}
.tc-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
.tc-card{background:rgba(255,253,248,.06);border:1px solid rgba(221,183,96,.5);border-radius:12px;padding:14px}
.tc-card small{display:block;color:#E3CB92;font-size:12px}.tc-card b{display:block;font-size:clamp(20px,3vw,26px);margin-top:4px;color:#FFFDF8}
.tc-card.best{border-color:#E3CB92;box-shadow:0 0 0 2px rgba(227,203,146,.35)}
.tc-save{margin:14px 0 0;padding:12px 14px;border-radius:10px;background:rgba(227,203,146,.14);border:1px solid #E3CB92;font-weight:600}
.tc-tbl{width:100%;border-collapse:collapse;margin-top:14px;font-size:14px}
.tc-tbl th,.tc-tbl td{padding:9px 8px;border-bottom:1px solid rgba(221,183,96,.3);text-align:right}
.tc-tbl th:first-child,.tc-tbl td:first-child{text-align:left}.tc-tbl th{color:#E3CB92;font-size:12px;letter-spacing:.08em;text-transform:uppercase}
.tc-tbl tr.tot td{font-weight:700;color:#E3CB92;border-top:2px solid #E3CB92}
.tc-note{margin-top:16px;font-size:12.5px;line-height:1.6;color:#44506a}
.tc-note ul{margin:6px 0 0;padding-left:18px}
.tc-err{color:#b3261e;font-size:13px;margin:8px 0 0;min-height:1px}
.tc-wrap{overflow-x:auto}
@media(max-width:600px){.tc-panel{padding:16px 12px}.tc-tab{flex:1;padding:10px 6px;font-size:14px}.tc-tbl{font-size:12.5px}.tc-res{padding:14px 10px}}
@media print{body *{visibility:hidden!important}#tc-summary,#tc-summary *{visibility:visible!important}#tc-summary{position:absolute;left:0;top:0;width:100%;background:#fff!important;color:#000!important}#tc-summary *{color:#000!important;background:transparent!important;border-color:#999!important}}
"""

JS_UI = r"""
(function(){
var $=function(i){return document.getElementById(i)};
var S={mode:'basic',act:'a2025',year:'2026-27',cat:'Individual',res:'RES',age:'u60'};
function num(id){var e=$(id);if(!e)return 0;var v=parseFloat(String(e.value).replace(/,/g,''));return isNaN(v)||v<0?0:v}
function num0(id){var e=$(id);if(!e)return 0;var v=parseFloat(String(e.value).replace(/,/g,''));return isNaN(v)?0:v}
function inr(x){return '₹ '+Math.round(x).toLocaleString('en-IN')}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var btn=$('tc-open'),panel=$('tc-panel');if(!btn||!panel)return;
function toggle(open){panel.hidden=!open;btn.setAttribute('aria-expanded',open?'true':'false');if(open)calc()}
btn.addEventListener('click',function(){toggle(panel.hidden)});
if(location.hash==='#tax-calculator'){toggle(true);setTimeout(function(){btn.scrollIntoView({behavior:'smooth',block:'center'})},300)}
function fillYears(){var s=$('tc-year');s.innerHTML='';TC_DATA[S.act].years.forEach(function(y){var o=document.createElement('option');o.value=y[0];o.textContent=y[1];s.appendChild(o)});S.year=s.value}
function syncAge(){var ok=(S.cat==='Individual'&&S.res!=='NR');var bs=document.querySelectorAll('#tc-age button');for(var i=0;i<bs.length;i++){bs[i].disabled=!ok&&bs[i].dataset.v!=='u60';bs[i].setAttribute('aria-pressed',bs[i].dataset.v===S.age?'true':'false')}
 if(!ok&&S.age!=='u60'){S.age='u60';syncAge();return}
 $('tc-agehint').textContent=ok?'':'Higher old-regime exemption limits for senior citizens apply only to resident individuals.'}
function setMode(m){S.mode=m;var t=document.querySelectorAll('.tc-tab');for(var i=0;i<t.length;i++)t[i].setAttribute('aria-selected',t[i].dataset.m===m?'true':'false');$('tc-basic').hidden=(m!=='basic');$('tc-adv').hidden=(m!=='adv');calc()}
document.querySelectorAll('.tc-tab').forEach(function(b){b.addEventListener('click',function(){setMode(b.dataset.m)})});
document.querySelectorAll('input[name=tc-act]').forEach(function(r){r.addEventListener('change',function(){S.act=r.value;fillYears();calc()})});
$('tc-year').addEventListener('change',function(){S.year=this.value;calc()});
$('tc-cat').addEventListener('change',function(){S.cat=this.value;syncAge();calc()});
$('tc-res').addEventListener('change',function(){S.res=this.value;syncAge();calc()});
document.querySelectorAll('#tc-age button').forEach(function(b){b.addEventListener('click',function(){if(b.disabled)return;S.age=b.dataset.v;syncAge();calc()})});
document.querySelectorAll('#tc-panel input.tc-in[type=text],#tc-panel input.tc-in[inputmode]').forEach(function(e){e.addEventListener('input',calc)});
function ctx(){return {cat:S.cat,res:S.res,age:S.age}}
function calc(){
 var c=ctx(),inc,err='';
 if(S.mode==='basic'){
  var tn=num('tb-new'),ex=num('tb-ex'),via=num('tb-via');
  var told=Math.max(0,tn-ex-via);$('tb-old').value=Math.round(told).toLocaleString('en-IN');
  inc={new:{gross:tn,exempt:0,std:0,via:0,income:tn},old:{gross:tn,exempt:ex,std:0,via:via,income:told}};
  if(ex+via>tn&&tn>0)err='Exemptions and deductions exceed the taxable income entered; old-regime taxable income is taken as nil.';
 }else{
  var f={salary:num('ta-sal'),hp:num0('ta-hp'),bus:num0('ta-bus'),oth:num('ta-oth'),exempt:num('ta-ex'),ptax:num('ta-pt'),hpint:num('ta-hpi'),c80c:num('ta-80c'),ccd1b:num('ta-1b'),ccd2:num('ta-2'),c80d:num('ta-80d'),c80e:num('ta-80e'),c80g:num('ta-80g'),tt:num('ta-tt'),othvia:num('ta-ov')};
  inc=tcAdvance(f,c);
 }
 var rn=tcTax(inc.new.income,'new',c),ro=tcTax(inc.old.income,'old',c);
 var paid=(S.mode==='adv')?num('ta-tds')+num('ta-adv'):0;
 $('tc-err').textContent=err;
 render(inc,rn,ro,paid,c)}
var LAST=null;
function render(inc,rn,ro,paid,c){
 var better=rn.total<=ro.total?'new':'old',save=Math.abs(rn.total-ro.total),D=TC_DATA[S.act];
 var yl=TC_DATA[S.act].years[0][1];
 var anyInput=(inc.new.gross>0||inc.old.gross>0);
 var msg=!anyInput?'Enter income details to see the comparison.':(save===0?'Tax is the same under both regimes.':'You save '+inr(save)+' if you opt for the '+(better==='new'?'New':'Old')+' Tax Regime.');
 var h='<h4>Tax summary</h4><div class="tc-cards">'+
 '<div class="tc-card'+(anyInput&&better==='new'&&save>0?' best':'')+'"><small>Total tax payable &mdash; New Regime ('+D.sec.newreg+')</small><b>'+inr(rn.total)+'</b></div>'+
 '<div class="tc-card'+(anyInput&&better==='old'&&save>0?' best':'')+'"><small>Total tax payable &mdash; Old Regime</small><b>'+inr(ro.total)+'</b></div>'+
 '<div class="tc-card"><small>Taxable income (New / Old)</small><b style="font-size:17px">'+inr(rn.income)+' / '+inr(ro.income)+'</b></div></div>'+
 '<p class="tc-save">'+esc(msg)+'</p>';
 var rows=[['Gross total income',inc.new.gross,inc.old.gross],['Less: allowances / exemptions',inc.new.exempt,inc.old.exempt],['Less: standard deduction (salary)',inc.new.std,inc.old.std],['Less: Chapter VI-A deductions',inc.new.via,inc.old.via],['Taxable income (rounded to ₹10)',rn.income,ro.income],['Tax on taxable income (slab rates)',rn.base,ro.base],['Less: rebate ('+D.sec.rebate+')',rn.rebate,ro.rebate],['Tax after rebate',rn.after,ro.after],['Add: surcharge (after marginal relief)',rn.surcharge,ro.surcharge],['Add: health &amp; education cess @ 4%',rn.cess,ro.cess]];
 if(S.mode==='basic')rows.splice(2,2);
 h+='<div class="tc-wrap"><table class="tc-tbl" aria-label="Regime comparison"><thead><tr><th>Particulars</th><th>New regime</th><th>Old regime</th></tr></thead><tbody>';
 rows.forEach(function(r){h+='<tr><td>'+r[0]+'</td><td>'+inr(r[1])+'</td><td>'+inr(r[2])+'</td></tr>'});
 h+='<tr class="tot"><td>Total tax payable (rounded to ₹10)</td><td>'+inr(rn.total)+'</td><td>'+inr(ro.total)+'</td></tr>';
 if(S.mode==='adv'){h+='<tr><td>Less: TDS/TCS and advance tax paid</td><td>'+inr(paid)+'</td><td>'+inr(paid)+'</td></tr>';
  var nn=rn.total-paid,no=ro.total-paid;
  h+='<tr class="tot"><td>Balance payable / (refund)</td><td>'+(nn>=0?inr(nn):'('+inr(-nn)+')')+'</td><td>'+(no>=0?inr(no):'('+inr(-no)+')')+'</td></tr>'}
 h+='</tbody></table></div>';
 var nm=($('tc-name').value||'').trim(),pn=($('tc-pan').value||'').trim().toUpperCase();
 var meta='<p style="margin:12px 0 0;font-size:13px;color:#E3CB92">'+esc(D.act)+' &middot; '+esc(yl)+' &middot; '+esc(S.cat)+' &middot; '+({RES:'Resident',RNOR:'Resident but not ordinarily resident',NR:'Non-resident'}[S.res])+' &middot; Age: '+({u60:'below 60',s60:'60&ndash;79',s80:'80 and above'}[S.age])+(nm?' &middot; '+esc(nm):'')+(pn?' &middot; PAN '+esc(pn):'')+'</p>';
 $('tc-sum').innerHTML=meta+h;
 LAST={rn:rn,ro:ro}}
$('tc-reset').addEventListener('click',function(){
 document.querySelectorAll('#tc-panel input.tc-in').forEach(function(e){e.value=''});
 S.act='a2025';document.querySelector('input[name=tc-act][value=a2025]').checked=true;fillYears();S.cat='Individual';$('tc-cat').value='Individual';S.res='RES';$('tc-res').value='RES';S.age='u60';syncAge();calc()});
$('tc-clear').addEventListener('click',function(){document.querySelectorAll('#tc-panel input.tc-in').forEach(function(e){e.value=''});calc()});
$('tc-print').addEventListener('click',function(){window.print()});
fillYears();syncAge();calc();
})();
"""


def _f(label, i, hint='', req=False, ro=False, mode='text'):
    return ('<div class="tc-f"><label for="%s">%s%s</label><div class="tc-rs"><i>&#8377;</i><input class="tc-in" id="%s" type="text" inputmode="%s" autocomplete="off"%s></div>%s</div>'
            % (i, label, ' <span class="req">*</span>' if req else '', i, 'numeric' if mode == 'text' else 'decimal', ' readonly tabindex="-1"' if ro else '',
               ('<p class="tc-hint">%s</p>' % hint) if hint else ''))


def build():
    common = (
        '<div class="tc-grid">'
        '<div class="tc-f"><label for="tc-pan">PAN (optional)</label><input class="tc-in" id="tc-pan" type="text" maxlength="10" autocomplete="off" placeholder="Not stored or sent anywhere"></div>'
        '<div class="tc-f"><label for="tc-name">Name of the taxpayer (optional)</label><input class="tc-in" id="tc-name" type="text" autocomplete="off"></div>'
        '<div class="tc-f"><span class="l">Applicable Act</span><div class="tc-radio" role="radiogroup" aria-label="Applicable Act"><label><input type="radio" name="tc-act" value="a2025" checked> Income Tax Act 2025</label><label><input type="radio" name="tc-act" value="a1961"> Income Tax Act 1961</label></div></div>'
        '<div class="tc-f"><label for="tc-year">Tax Year / Assessment Year <span class="req">*</span></label><select class="tc-sel" id="tc-year"></select></div>'
        '<div class="tc-f"><label for="tc-cat">Taxpayer category <span class="req">*</span></label><select class="tc-sel" id="tc-cat"><option value="Individual">Individual</option><option value="HUF">Hindu Undivided Family (HUF)</option></select></div>'
        '<div class="tc-f"><label for="tc-res">Residential status <span class="req">*</span></label><select class="tc-sel" id="tc-res"><option value="RES">RES (Resident)</option><option value="RNOR">RNOR (Resident but not ordinarily resident)</option><option value="NR">NR (Non-resident)</option></select></div>'
        '<div class="tc-f" style="grid-column:1/-1"><span class="l">Your age <span class="req">*</span></span><div class="tc-seg" id="tc-age" role="group" aria-label="Age category">'
        '<button type="button" data-v="u60" aria-pressed="true">Below 60 years<br>(Regular citizen)</button><button type="button" data-v="s60" aria-pressed="false">Between 60 &ndash; 79 years<br>(Senior citizen)</button><button type="button" data-v="s80" aria-pressed="false">80 and above<br>(Super senior citizen)</button></div><p class="tc-hint" id="tc-agehint"></p></div>'
        '</div>')
    basic = ('<div id="tc-basic"><div class="tc-grid" style="margin-top:14px">'
             + _f('Total taxable income as per New Tax Regime', 'tb-new', 'Income after all deductions allowed under the new regime.', True)
             + _f('Allowances / exemptions allowed only under Old Tax Regime', 'tb-ex', 'e.g. HRA, LTA, standard deduction (old), professional tax.')
             + _f('Chapter VI-A deductions allowed only under Old Tax Regime', 'tb-via', 'e.g. 80C, 80D, 80CCD(1B), 80E, 80G.')
             + _f('Total taxable income as per Old Tax Regime', 'tb-old', 'Calculated: new-regime taxable income less the two amounts above.', False, True)
             + '</div></div>')
    adv = ('<div id="tc-adv" hidden><div class="tc-grid" style="margin-top:14px">'
           '<p class="tc-h">Income (annual)</p>'
           + _f('Gross salary / pension', 'ta-sal', 'Standard deduction of &#8377;75,000 (new) / &#8377;50,000 (old) is applied automatically.')
           + _f('Income / (loss) from house property', 'ta-hp', 'Net annual value less 30% and interest, if let out. Enter a loss with a minus sign.')
           + _f('Income from business or profession', 'ta-bus')
           + _f('Income from other sources', 'ta-oth', 'Interest, dividend, etc.')
           + '<p class="tc-h">Old regime only</p>'
           + _f('Allowances / exemptions (HRA, LTA etc.)', 'ta-ex', 'Amount actually exempt; limited to salary.')
           + _f('Professional tax paid', 'ta-pt')
           + _f('Interest on loan, self-occupied property (24(b))', 'ta-hpi', 'Set-off against income limited to &#8377;2,00,000.')
           + _f('80C / 80CCC / 80CCD(1)', 'ta-80c', 'Limited to &#8377;1,50,000.')
           + _f('80CCD(1B) &ndash; additional NPS', 'ta-1b', 'Limited to &#8377;50,000.')
           + _f('80D &ndash; medical insurance', 'ta-80d', 'Enter the eligible amount.')
           + _f('80E &ndash; education loan interest', 'ta-80e')
           + _f('80G &ndash; donations', 'ta-80g', 'Enter the deductible amount.')
           + _f('80TTA / 80TTB &ndash; savings interest', 'ta-tt', '&#8377;10,000 (80TTA); &#8377;50,000 for resident senior citizens (80TTB).')
           + _f('Other Chapter VI-A deductions', 'ta-ov', 'Enter the deductible amount.')
           + '<p class="tc-h">Both regimes</p>'
           + _f('80CCD(2) &ndash; employer NPS contribution', 'ta-2', 'Enter the amount allowed within the statutory limit.')
           + _f('TDS / TCS credit', 'ta-tds')
           + _f('Advance tax / self-assessment tax paid', 'ta-adv')
           + '</div></div>')
    notes = ('<div class="tc-note"><b>Calculation assumptions</b><ul>'
             '<li>Rates are for <b>Tax Year 2026-27 (Income-tax Act, 2025, section 202)</b> and <b>Assessment Year 2026-27 (Income-tax Act, 1961, section 115BAC)</b>. These are the periods for which the Income Tax Department publishes slabs; other years are not offered until verified.</li>'
             '<li>New regime slabs: nil to &#8377;4 lakh, then 5%, 10%, 15%, 20%, 25% and 30% above &#8377;24 lakh, for all ages. Old regime nil limits: &#8377;2.5 lakh (below 60), &#8377;3 lakh (60&ndash;79), &#8377;5 lakh (80+); then 5%, 20%, 30%.</li>'
             '<li>Rebate (section 87A / 156) is allowed to resident individuals only: &#8377;60,000 up to &#8377;12 lakh (new regime, with marginal relief just above) and &#8377;12,500 up to &#8377;5 lakh (old regime). Not allowed to HUF or non-residents.</li>'
             '<li>Surcharge: 10% above &#8377;50 lakh, 15% above &#8377;1 crore, 25% above &#8377;2 crore; above &#8377;5 crore 25% (new) or 37% (old), with marginal relief. Cess: 4% of tax plus surcharge. Income rounded to the nearest &#8377;10 and tax to the nearest &#8377;10.</li>'
             '<li>Slabs (section 202(1)), the rebate with marginal relief (section 156) and the standard deduction of &#8377;75,000 (section 202(1) regime) / &#8377;50,000 (otherwise) were checked against the text of the Income-tax Act, 2025 as supplied in the MADIVA reference library. Surcharge and cess rates rest on the Income Tax Department slab page for AY 2026-27 and the Budget 2026 Memorandum.</li><li><b>Not computed:</b> capital gains and other special-rate income, set-off and carry forward of losses, AMT, interest and fee under sections 234A/B/C and 234F, and tax of firms, companies and other categories.</li>'
             '<li>For the 1961 Act the equivalent sections (115BAC, 87A) are shown; deduction limits are as enacted for the period.</li>'
             '<li>Nothing entered here leaves your device: there is no login and no data is stored or transmitted.</li></ul>'
             '<p style="margin:10px 0 0"><b>Disclaimer:</b> This calculator gives an indicative estimate to help you compare tax regimes. It does not purport to give the correct income and tax computation in all circumstances and is not professional advice. For return filing, the exact computation must be made as per the relevant Act and Rules. Please consult MADIVA ARTHNITI ADVISORS LLP before acting on it.</p></div>')
    html = ('<div class="tc-bar"><button type="button" class="tc-open" id="tc-open" aria-expanded="false" aria-controls="tc-panel">'
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="2" width="14" height="20" rx="2"/><path d="M8 6h8M8 11h2M14 11h2M8 15h2M14 15h2M8 19h8"/></svg>'
            'Income Tax Calculator <svg class="tc-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button></div>'
            '<div class="tc-panel" id="tc-panel" hidden><h3>Income &amp; Tax Calculator</h3><p class="tc-sub">Compare the New and Old Tax Regimes. No login required.</p>'
            '<div class="tc-tabs" role="tablist"><button type="button" class="tc-tab" role="tab" data-m="basic" aria-selected="true">Basic Calculator</button><button type="button" class="tc-tab" role="tab" data-m="adv" aria-selected="false">Advance Calculator</button></div>'
            + common + basic + adv +
            '<p class="tc-err" id="tc-err" role="status"></p>'
            '<div class="tc-act"><button type="button" class="tc-btn p" id="tc-reset">Reset all</button><button type="button" class="tc-btn" id="tc-clear">Clear amounts</button><button type="button" class="tc-btn" id="tc-print">Print summary</button></div>'
            '<div class="tc-res" id="tc-summary" aria-live="polite"><div id="tc-sum"></div></div>'
            + notes + '</div>')
    return html + '<style>' + CSS + '</style><script>' + JS_ENGINE + JS_UI + '</script>'
