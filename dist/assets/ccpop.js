/* Compliance Centre landscape pop-up: open/close only. Opens once per session, after the Professional Expertise pop-up is closed. */
(function(){'use strict';
var P=document.getElementById('ccp'),T=document.getElementById('ccp-open');if(!P||!T)return;
var X=P.querySelector('.sxp-x'),last=null,KEY='mdv_ccp_seen',E=document.getElementById('sxp');
function ss(v){try{if(v===undefined)return sessionStorage.getItem(KEY);sessionStorage.setItem(KEY,v);}catch(e){return null;}}
function foc(){return [].slice.call(P.querySelectorAll('a[href],button')).filter(function(n){return n.offsetParent!==null;});}
function open(auto){if(P.classList.contains('open'))return;if(E&&E.classList.contains('open'))return;last=document.activeElement;P.hidden=false;P.classList.add('open');document.documentElement.classList.add('sxp-lock');T.setAttribute('aria-expanded','true');ss('1');setTimeout(function(){X.focus({preventScroll:true});},30);}
function close(){if(!P.classList.contains('open'))return;P.classList.remove('open');P.hidden=true;document.documentElement.classList.remove('sxp-lock');T.setAttribute('aria-expanded','false');var f=(last&&document.contains(last)&&last!==document.body)?last:T;try{f.focus({preventScroll:true});}catch(e){}}
T.addEventListener('click',function(){if(E&&E.classList.contains('open')){E.classList.remove('open');E.hidden=true;document.documentElement.classList.remove('sxp-lock');}open(false);});
X.addEventListener('click',close);
P.addEventListener('mousedown',function(e){if(e.target===P)close();});
document.addEventListener('keydown',function(e){if(!P.classList.contains('open'))return;if(e.key==='Escape'){e.preventDefault();close();return;}
 if(e.key==='Tab'){var f=foc();if(!f.length)return;var a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus();}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus();}else if(!P.contains(document.activeElement)){e.preventDefault();a.focus();}}});
P.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(a)close();});
/* auto-open once, when the Expertise pop-up is closed (or was never shown) */
if(!ss()&&!location.hash&&!/[?&]nopop=1/.test(location.search)){
 var fired=false;function go(){if(fired||ss())return;fired=true;setTimeout(function(){if(!ss()&&!(E&&E.classList.contains('open'))&&!document.querySelector('.pwa-dlg.show,.mp.open'))open(true);},400);}
 if(E){var seen=false;new MutationObserver(function(){if(E.classList.contains('open'))seen=true;else if(seen)go();}).observe(E,{attributes:true,attributeFilter:['class']});
  setTimeout(function(){if(!seen&&!E.classList.contains('open'))go();},2200);}else setTimeout(go,1400);}
})();
