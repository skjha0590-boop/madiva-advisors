(function(){
var R=document.documentElement,SZ=[87.5,100,112.5,125],ST='mdv_fs',HC='mdv_hc';
function g(k){try{return localStorage.getItem(k);}catch(e){return null;}}
function s(k,v){try{localStorage.setItem(k,v);}catch(e){}}
var idx=parseInt(g(ST),10);if(!(idx>=0&&idx<4))idx=1;
function applyFs(){R.style.fontSize=SZ[idx]+'%';}
applyFs();
if(g(HC)==='1')R.classList.add('hc');
function init(){
 var fs=document.querySelectorAll('.fs button'),hcb=document.getElementById('hdhc'),lg=document.getElementById('hdlang');
 fs.forEach(function(b){b.addEventListener('click',function(){var d=parseInt(b.getAttribute('data-fs'),10);idx=d===0?1:Math.max(0,Math.min(3,idx+d));s(ST,idx);applyFs();});});
 if(hcb){hcb.setAttribute('aria-pressed',R.classList.contains('hc')?'true':'false');hcb.addEventListener('click',function(){var o=R.classList.toggle('hc');hcb.setAttribute('aria-pressed',o?'true':'false');s(HC,o?'1':'0');});}
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
