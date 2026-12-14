(function(){
var R=document.documentElement,SZ=[87.5,100,112.5,125],ST='mdv_fs',HC='mdv_hc';
function g(k){try{return localStorage.getItem(k);}catch(e){return null;}}
function s(k,v){try{localStorage.setItem(k,v);}catch(e){}}
var idx=parseInt(g(ST),10);if(!(idx>=0&&idx<4))idx=1;
function applyFs(){R.style.fontSize=SZ[idx]+'%';}
applyFs();
if(g(HC)==='1')R.classList.add('hc');
function cookie(n){var m=document.cookie.match(new RegExp('(?:^|; )'+n+'=([^;]*)'));return m?m[1]:'';}
function setTr(v){var host=location.hostname,exp=v?'':';expires=Thu, 01 Jan 1970 00:00:00 GMT';
 [null,host,'.'+host].forEach(function(d){document.cookie='googtrans='+(v||'')+';path=/'+(d?';domain='+d:'')+exp;});}
function loadTr(){if(document.getElementById('gtx'))return;var d=document.createElement('div');d.id='google_translate_element';document.body.appendChild(d);
 window.mdvGT=function(){try{new google.translate.TranslateElement({pageLanguage:'en',includeLanguages:'en,hi',autoDisplay:false},'google_translate_element');}catch(e){}};
 var sc=document.createElement('script');sc.id='gtx';sc.src='https://translate.google.com/translate_a/element.js?cb=mdvGT';sc.async=true;document.head.appendChild(sc);}
function init(){
 var fs=document.querySelectorAll('.fs button'),hcb=document.getElementById('hdhc'),lg=document.getElementById('hdlang');
 fs.forEach(function(b){b.addEventListener('click',function(){var d=parseInt(b.getAttribute('data-fs'),10);idx=d===0?1:Math.max(0,Math.min(3,idx+d));s(ST,idx);applyFs();});});
 if(hcb){hcb.setAttribute('aria-pressed',R.classList.contains('hc')?'true':'false');hcb.addEventListener('click',function(){var o=R.classList.toggle('hc');hcb.setAttribute('aria-pressed',o?'true':'false');s(HC,o?'1':'0');});}
 if(lg){var hi=/\/hi$/.test(decodeURIComponent(cookie('googtrans')));lg.value=hi?'hi':'en';if(hi){R.lang='hi';loadTr();}
  lg.addEventListener('change',function(){if(lg.value==='hi')setTr('/en/hi');else setTr('');location.reload();});}
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
