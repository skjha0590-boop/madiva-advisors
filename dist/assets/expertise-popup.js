/* Professional Expertise landscape pop-up: open/close behaviour only. Auto-opens at most once per browser session. */
(function(){'use strict';
var P=document.getElementById('sxp'),T=document.getElementById('sxp-open');if(!P||!T)return;
var X=P.querySelector('.sxp-x'),last=null,KEY='mdv_sxp_seen';
function ss(v){try{if(v===undefined)return sessionStorage.getItem(KEY);sessionStorage.setItem(KEY,v);}catch(e){return null;}}
function foc(){return [].slice.call(P.querySelectorAll('a[href],button,input,[tabindex]:not([tabindex="-1"])')).filter(function(n){return !n.disabled&&n.offsetParent!==null;});}
function open(auto){if(P.classList.contains('open'))return;last=document.activeElement;P.hidden=false;P.classList.add('open');document.documentElement.classList.add('sxp-lock');T.setAttribute('aria-expanded','true');ss('1');
 setTimeout(function(){(auto?X:document.getElementById('sx-q')||X).focus({preventScroll:true});},30);}
function close(){if(!P.classList.contains('open'))return;P.classList.remove('open');P.hidden=true;document.documentElement.classList.remove('sxp-lock');T.setAttribute('aria-expanded','false');ss('1');
 var f=(last&&document.contains(last)&&last!==document.body)?last:T;try{f.focus({preventScroll:true});}catch(e){}}
T.addEventListener('click',function(){open(false);});
X.addEventListener('click',close);
P.addEventListener('mousedown',function(e){if(e.target===P)close();});
document.addEventListener('keydown',function(e){if(!P.classList.contains('open'))return;
 if(e.key==='Escape'){e.preventDefault();close();return;}
 if(e.key==='Tab'){var f=foc();if(!f.length)return;var a=f[0],z=f[f.length-1];
  if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus();}
  else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus();}
  else if(!P.contains(document.activeElement)){e.preventDefault();a.focus();}}});
P.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(a)close();});
if(!ss()&&!location.hash&&!/[?&]nopop=1/.test(location.search)){setTimeout(function(){if(!ss()&&!document.querySelector('.pwa-dlg.show,.mp.open'))open(true);},1400);}
})();
