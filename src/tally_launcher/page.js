(function(){
var S='http://127.0.0.1:47831/status',$=function(i){return document.getElementById(i)};
function set(id,t,ok){var e=$(id);e.textContent=t;e.className=ok===true?'ok':ok===false?'bad':'na'}
function show(s){
 if(!s){set('st-c','Connector not detected on this computer',false);set('st-i','Unknown',null);set('st-r','Unknown',null);set('st-l','Not verifiable by website',null);set('st-d','Unknown',null);return}
 set('st-c','Connector active',true);
 set('st-i',s.installed?'TallyPrime installed':'TallyPrime not found',s.installed);
 set('st-r',s.running?'Application running':'Not running',s.running);
 set('st-l','Not verifiable by website (your existing TallyPrime licence is used as it is)',null);
 set('st-d',s.defaultCompany==='configured'?'Default company configured; TallyPrime opens it on start':s.defaultCompany==='not configured'?'No default company configured in TallyPrime':'Decided by TallyPrime on start',null)}
function get(){return fetch(S,{mode:'cors',cache:'no-store'}).then(function(r){return r.ok?r.json():null}).catch(function(){return null})}
function poll(n,cb){get().then(function(s){if(s&&(s.running||!s.installed)||n<=0){cb(s)}else setTimeout(function(){poll(n-1,cb)},1000)})}
$('open').addEventListener('click',function(){
 if(!confirm('Allow madiva.in to start TallyPrime on THIS computer?\n\nOnly the application is started. No accounting data or licence details are read or sent.'))return;
 var m=$('msg');m.textContent='Starting TallyPrime...';
 location.href='madiva-tally://open';
 setTimeout(function(){poll(20,function(s){show(s);m.textContent=!s?'The MADIVA TallyPrime Launcher is not installed or was blocked. Install it from the box below, then try again.':!s.installed?'TallyPrime was not found on this computer. Install your licensed TallyPrime first.':s.running?'TallyPrime is running.':'TallyPrime did not start. Please open it from the Start menu.'})},1500)});
$('check').addEventListener('click',function(){location.href='madiva-tally://status';setTimeout(function(){get().then(show)},1500)});
get().then(show)
})();


;(function(){try{var b=document.getElementById('tl-open')||Array.prototype.find.call(document.querySelectorAll('button'),function(x){return /OPEN TALLY/i.test(x.textContent)});if(!b||b.querySelector('.mdv-ico'))return;var s=document.createElement('span');s.className='mdv-ico';s.setAttribute('aria-hidden','true');s.style.cssText='display:inline-flex;vertical-align:middle;margin-right:10px';s.innerHTML='<svg width="26" height="26" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg"><rect x="3" y="3" width="26" height="26" rx="6" fill="#fff" fill-opacity=".16" stroke="currentColor" stroke-width="2"/><path d="M9 10h14M9 15h14M9 20h8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M21 20l4 4M25 20l-4 4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>';b.insertBefore(s,b.firstChild)}catch(e){}})();

;(function(){try{if(document.getElementById('mdv-365'))return;var st=document.createElement('style');st.textContent='@keyframes mdvcol{0%{background:#c0392b}25%{background:#e67e22}50%{background:#1e8449}75%{background:#2471a3}100%{background:#c0392b}}@keyframes mdvblink{0%,100%{opacity:1}50%{opacity:.35}}#mdv-365{display:inline-block;margin:0 0 0 12px;padding:6px 14px;border-radius:999px;color:#fff;font-weight:700;font-size:14px;letter-spacing:.5px;vertical-align:middle;animation:mdvcol 4s linear infinite,mdvblink 1.2s ease-in-out infinite}@media (prefers-reduced-motion:reduce){#mdv-365{animation:mdvcol 8s linear infinite}}';document.head.appendChild(st);var b=document.getElementById('tl-open')||Array.prototype.find.call(document.querySelectorAll('button'),function(x){return /OPEN TALLY/i.test(x.textContent)});if(!b)return;var p=document.createElement('span');p.id='mdv-365';p.textContent='365 \u00b7 24/7';b.parentNode.insertBefore(p,b.nextSibling)}catch(e){}})();
