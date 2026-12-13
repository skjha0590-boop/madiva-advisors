(function(){'use strict';var host=document.getElementById('cc-monitor');if(!host)return;
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
var D=window.MC_DATA||{rules:[],cats:[]},M=window.MC_MON||null,A=window.MC_ALL||[],T=window.MC_T||0,DAY=86400000;
var c={tot:D.rules.length,t0:0,d7:0,d15:0,d30:0,over:0,pend:0,ext:0};
A.forEach(function(o){var dl=Math.round((o.t-T)/DAY);if(dl===0)c.t0++;if(dl>=0&&dl<=7)c.d7++;if(dl>=0&&dl<=15)c.d15++;if(dl>=0&&dl<=30)c.d30++;if(o.st&&o.st.key==='over')c.over++;if(o.ext)c.ext++;});
D.rules.forEach(function(r){if(r.v==='p')c.pend++;});
var st,cls;if(!M){st='No automatic run has completed yet';cls='warn';}
else if(M.last_run_status==='failed'){st='Last update failed. The calendar shows the last verified data';cls='bad';}
else if(M.sources_failed>0){st='Last check successful, '+M.sources_failed+' source(s) unavailable';cls='warn';}
else if(M.changed_this_run>0){st='Notification under review: '+M.changed_this_run+' source page(s) changed';cls='warn';}
else{st='Last update successful';cls='ok';}
var h='<div class="mon-h"><span class="mon-dot '+cls+'"></span><b>'+esc(st)+'</b></div>';
h+='<div class="mon-grid">'+[['Rules in calendar',c.tot],['Due today',c.t0],['Within 7 days',c.d7],['Within 15 days',c.d15],['Within 30 days',c.d30],['Overdue if not filed',c.over],['Dates officially extended',c.ext],['Verification pending',c.pend]].map(function(x){return '<div class="mon-k"><b>'+x[1]+'</b><span>'+x[0]+'</span></div>';}).join('')+'</div>';
if(M){h+='<p class="cc-note">Daily source check: '+esc(M.schedule)+'. Last run: '+esc(M.last_run)+'. Last successful run: '+esc(M.last_success||'none')+'. Official sources read: '+M.sources_ok+' of '+M.sources_total+'. This check only detects changes and reports them. It never edits a published due date.</p>';
 var cats={};M.sources.forEach(function(s){var k=s.cat;cats[k]=cats[k]||{n:0,ok:0,ch:0};cats[k].n++;if(s.status!=='unavailable')cats[k].ok++;if(s.status==='changed')cats[k].ch++;});
 h+='<details class="mon-d"><summary>Monitoring by category (all categories are checked every day)</summary><table class="cc-guide"><thead><tr><th>Category</th><th>Sources read</th><th>Changed</th></tr></thead><tbody>'+D.cats.map(function(k){var x=cats[k[0]]||{n:0,ok:0,ch:0};return '<tr><td>'+esc(k[1])+'</td><td>'+x.ok+' of '+x.n+'</td><td>'+x.ch+'</td></tr>';}).join('')+'</tbody></table></details>';
 if(M.review_queue&&M.review_queue.length){h+='<details class="mon-d"><summary>Notifications under review ('+M.review_queue.length+')</summary><ul>'+M.review_queue.slice(-10).reverse().map(function(q){return '<li><b>'+esc(q.name)+'</b>, detected '+esc(q.detected)+'. <a href="'+esc(q.url)+'" target="_blank" rel="noopener">Open official source</a></li>';}).join('')+'</ul></details>';}
}else{h+='<p class="cc-note">The scheduled 06:00 IST check has not completed its first run yet. Dates below are shown with their verification level.</p>';}
host.innerHTML=h;})();
