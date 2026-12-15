(function(){'use strict';var P=document.getElementById('mdv-promo');if(!P)return;var X=P.querySelector('.mp-x'),last=null,busy=false;
function due(){if(/[?&]promo=1/.test(location.search))return true;if(/[?&]nopop=1/.test(location.search))return false;if(/type=recovery/.test(location.hash))return false;return true;}
function foc(){return [].slice.call(P.querySelectorAll('a[href],button')).filter(function(n){return !n.disabled&&n.offsetParent!==null;});}
function open(){if(!P.hidden)return;last=document.activeElement;P.classList.remove('closing');P.hidden=false;P.classList.add('open');document.documentElement.classList.add('mp-lock');setTimeout(function(){X.focus({preventScroll:true});},60);}
function fin(){P.hidden=true;P.classList.remove('open','closing');busy=false;document.documentElement.classList.remove('mp-lock');try{document.dispatchEvent(new Event('mdv-promo-closed'));}catch(e){}if(last&&last.focus&&document.body.contains(last)){try{last.focus({preventScroll:true});}catch(e){}}}
function close(now){if(P.hidden||busy)return;busy=true;if(now||window.matchMedia('(prefers-reduced-motion: reduce)').matches){fin();return;}P.classList.add('closing');setTimeout(fin,280);}
X.addEventListener('click',function(){close();});
P.addEventListener('mousedown',function(e){if(e.target===P)close();});
P.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(a){close(true);}});
document.addEventListener('keydown',function(e){if(P.hidden)return;if(e.key==='Escape'){e.preventDefault();close();return;}
 if(e.key==='Tab'){var f=foc();if(!f.length)return;var a=f[0],z=f[f.length-1];if(e.shiftKey&&(document.activeElement===a||!P.contains(document.activeElement))){e.preventDefault();z.focus();}else if(!e.shiftKey&&(document.activeElement===z||!P.contains(document.activeElement))){e.preventDefault();a.focus();}}});
if(due()){setTimeout(function(){if(!document.querySelector('.pwa-dlg.show'))open();},500);}
})();