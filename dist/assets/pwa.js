/* MADIVA PWA: service worker registration, install button, update notice. No private data is handled here. */
(function(){
'use strict';
var KEY='mdv_pwa_installed',dp=null,btn=null,dlg=null;
function st(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v);}catch(e){return null;}}
function standalone(){try{return window.matchMedia('(display-mode: standalone)').matches||window.matchMedia('(display-mode: window-controls-overlay)').matches||navigator.standalone===true;}catch(e){return false;}}
function installed(){return standalone()||st(KEY)==='1';}
function ua(){var u=navigator.userAgent;return{edge:/Edg\//.test(u),chrome:/Chrome\//.test(u)&&!/Edg\//.test(u),ios:/iPhone|iPad|iPod/.test(u),safari:/Safari\//.test(u)&&!/Chrome|Chromium|Edg/.test(u),ff:/Firefox\//.test(u),mac:/Macintosh/.test(u)};}
function steps(){var b=ua(),h;
 if(b.edge)h='<ol><li>Click the <b>&hellip;</b> (Settings and more) menu at the top right of Edge.</li><li>Choose <b>Apps</b> &rarr; <b>Install this site as an app</b>.</li><li>Click <b>Install</b>. MADIVA opens in its own window and can be pinned to the taskbar or Start menu.</li></ol>';
 else if(b.chrome)h='<ol><li>Click the <b>Install</b> icon at the right end of the address bar, or open the <b>&#8942;</b> menu.</li><li>Choose <b>Cast, save and share</b> &rarr; <b>Install page as app</b> (or <b>Install MADIVA</b>).</li><li>Click <b>Install</b>. MADIVA opens in its own window with a desktop icon.</li></ol>';
 else if(b.ios)h='<ol><li>Open this website in <b>Safari</b>.</li><li>Tap the <b>Share</b> button.</li><li>Choose <b>Add to Home Screen</b>.</li></ol>';
 else if(b.safari)h='<ol><li>In Safari, open the <b>File</b> menu.</li><li>Choose <b>Add to Dock</b>.</li></ol>';
 else h='<p>Your browser does not offer app installation for this website. Please open <b>madiva.in</b> in <b>Google Chrome</b> or <b>Microsoft Edge</b> on Windows 10 / 11 to install it.</p>';
 return h;}
function mkDlg(){if(dlg)return dlg;dlg=document.createElement('div');dlg.className='pwa-dlg';dlg.setAttribute('role','dialog');dlg.setAttribute('aria-modal','true');dlg.setAttribute('aria-labelledby','pwa-t');
 dlg.innerHTML='<div><h2 id="pwa-t">Install MADIVA App</h2><div id="pwa-s"></div><p style="font-size:13px;color:#555">The app opens in its own window. Client records and login details are never stored for offline use.</p><button type="button" id="pwa-x">Close</button></div>';
 document.body.appendChild(dlg);dlg.addEventListener('click',function(e){if(e.target===dlg||e.target.id==='pwa-x')closeDlg();});
 document.addEventListener('keydown',function(e){if(e.key==='Escape')closeDlg();});return dlg;}
var lastFocus=null;
function openDlg(){mkDlg();lastFocus=document.activeElement;dlg.querySelector('#pwa-s').innerHTML=steps();dlg.classList.add('show');dlg.querySelector('#pwa-x').focus();}
function closeDlg(){if(dlg&&dlg.classList.contains('show')){dlg.classList.remove('show');if(lastFocus&&lastFocus.focus)lastFocus.focus();}}
function onClick(){
 if(dp){var p=dp;dp=null;p.prompt();p.userChoice.then(function(c){if(c&&c.outcome==='accepted'){st(KEY,'1');refresh();}}).catch(function(){});}
 else openDlg();}
function mkBtn(){
 if(btn||document.getElementById('pwa-install'))return;
 var host=document.querySelector('.ft2-soc')||document.querySelector('.ft2-brand')||document.querySelector('footer');
 if(!host)return;
 btn=document.createElement('button');btn.type='button';btn.id='pwa-install';btn.className='pwa-btn';
 btn.setAttribute('aria-label','Install MADIVA App on this computer');
 btn.innerHTML='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M12 3v12m0 0-4-4m4 4 4-4M5 21h14"/></svg><span>Install MADIVA App</span>';
 btn.addEventListener('click',onClick);
 host.parentNode.insertBefore(btn,host.nextSibling);refresh();}
function refresh(){if(!btn)return;btn.classList.toggle('show',!installed());}
window.addEventListener('beforeinstallprompt',function(e){e.preventDefault();dp=e;refresh();});
window.addEventListener('appinstalled',function(){st(KEY,'1');dp=null;refresh();});
try{window.matchMedia('(display-mode: standalone)').addEventListener('change',function(e){if(e.matches)st(KEY,'1');refresh();});}catch(e){}
// If the user later uninstalls, installed flag could be stale; clear it when running in a normal browser tab with an install prompt available.
window.addEventListener('beforeinstallprompt',function(){st(KEY,null);refresh();});
// update notice
function bar(reg){
 if(document.getElementById('pwa-upd'))return;var b=document.createElement('div');b.id='pwa-upd';b.className='pwa-bar';b.setAttribute('role','status');
 b.innerHTML='<span>A new version of MADIVA is available.</span><button type="button" id="pwa-r">Refresh now</button><button type="button" class="alt" id="pwa-l">Later</button>';
 document.body.appendChild(b);
 b.querySelector('#pwa-l').onclick=function(){b.remove();};
 b.querySelector('#pwa-r').onclick=function(){var w=reg.waiting;if(w){var done=false;navigator.serviceWorker.addEventListener('controllerchange',function(){if(done)return;done=true;location.reload();});w.postMessage({type:'SKIP_WAITING'});}else location.reload();};}

// Release notes / critical notice from /app-version.json (public file, no private data)
function vcheck(r){try{fetch('/app-version.json?t='+Date.now(),{cache:'no-store'}).then(function(x){return x.json();}).then(function(j){
 var seen=st('mdv_web_ver');if(j&&j.web&&seen&&seen!==j.web.version&&navigator.serviceWorker.controller){r.update().catch(function(){});}
 if(j&&j.web)st('mdv_web_ver',j.web.version);
 if(j&&j.critical&&j.critical.message&&st('mdv_crit')!==j.critical.id){var b=document.createElement('div');b.className='pwa-bar';b.setAttribute('role','alert');b.innerHTML='<span></span><button type="button">OK</button>';b.firstChild.textContent=j.critical.message;b.querySelector('button').onclick=function(){st('mdv_crit',j.critical.id);b.remove();};document.body.appendChild(b);}
 }).catch(function(){});}catch(e){}}
function reg(){
 if(!('serviceWorker' in navigator))return;
 if(location.protocol!=='https:'&&location.hostname!=='localhost'&&location.hostname!=='127.0.0.1')return;
 navigator.serviceWorker.register('/sw.js',{scope:'/'}).then(function(r){
  if(r.waiting&&navigator.serviceWorker.controller)bar(r);
  r.addEventListener('updatefound',function(){var n=r.installing;if(!n)return;n.addEventListener('statechange',function(){if(n.state==='installed'&&navigator.serviceWorker.controller)bar(r);});});
  setInterval(function(){r.update().catch(function(){});},3600000);
  // also check when the app returns to the foreground or comes back online (stale content must not stay active)
  document.addEventListener('visibilitychange',function(){if(document.visibilityState==='visible')r.update().catch(function(){});});
  window.addEventListener('online',function(){r.update().catch(function(){});});
  vcheck(r);
 }).catch(function(){});}
// Public hook so sign-out code may clear caches if ever needed.
window.MDV_PWA={clearCaches:function(){try{if(navigator.serviceWorker&&navigator.serviceWorker.controller)navigator.serviceWorker.controller.postMessage({type:'CLEAR_CACHES'});}catch(e){}}};
function init(){mkBtn();refresh();}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
if(document.readyState==='complete')reg();else window.addEventListener('load',reg);
})();
