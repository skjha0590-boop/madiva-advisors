(function(){'use strict';var P=document.getElementById('mdv-promo');if(!P)return;var X=P.querySelector('.mp-x'),B=P.querySelector('.mp-box'),KEY='mdv_promo_seen',DAYS=7,last=null;
function ls(v){try{if(v===undefined)return localStorage.getItem(KEY);localStorage.setItem(KEY,v);}catch(e){return null;}}
function ss(v){try{if(v===undefined)return sessionStorage.getItem(KEY);sessionStorage.setItem(KEY,v);}catch(e){return null;}}
function due(){if(/[?&]promo=1/.test(location.search))return true;if(/[?&]nopop=1/.test(location.search)||location.hash)return false;if(ss())return false;var t=parseInt(ls(),10);return !(t&&Date.now()-t<DAYS*864e5);}
function foc(){return [].slice.call(P.querySelectorAll('a[href],button')).filter(function(n){return !n.disabled&&n.offsetParent!==null;});}
function open(){if(!P.hidden)return;last=document.activeElement;P.hidden=false;P.classList.add('open');document.documentElement.classList.add('mp-lock');ls(String(Date.now()));ss('1');setTimeout(function(){X.focus({preventScroll:true});},40);}
function close(){if(P.hidden)return;P.hidden=true;P.classList.remove('open');document.documentElement.classList.remove('mp-lock');try{document.dispatchEvent(new Event('mdv-promo-closed'));}catch(e){}if(last&&last.focus&&document.body.contains(last)){try{last.focus({preventScroll:true});}catch(e){}}}
X.addEventListener('click',close);
P.addEventListener('mousedown',function(e){if(e.target===P)close();});
P.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(a)close();});
document.addEventListener('keydown',function(e){if(P.hidden)return;if(e.key==='Escape'){e.preventDefault();close();return;}
 if(e.key==='Tab'){var f=foc();if(!f.length)return;var a=f[0],z=f[f.length-1];if(e.shiftKey&&(document.activeElement===a||!P.contains(document.activeElement))){e.preventDefault();z.focus();}else if(!e.shiftKey&&(document.activeElement===z||!P.contains(document.activeElement))){e.preventDefault();a.focus();}}});
if(due()){setTimeout(function(){if(!document.querySelector('.pwa-dlg.show'))open();},700);}
})();