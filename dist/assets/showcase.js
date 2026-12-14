(function(){var q=document.getElementById('sx-q'),body=document.getElementById('sx-body');if(!q||!body)return;
var cs=[].slice.call(body.querySelectorAll('.sx-c')),none=document.getElementById('sx-none'),nn=document.getElementById('sx-n');
function set(c,open){var b=c.querySelector('.sx-b'),p=c.querySelector('.sx-p');b.setAttribute('aria-expanded',open?'true':'false');if(open)p.removeAttribute('hidden');else p.setAttribute('hidden','');}
cs.forEach(function(c){c.querySelector('.sx-b').addEventListener('click',function(){var o=this.getAttribute('aria-expanded')==='true';set(c,!o);});});
q.addEventListener('input',function(){var t=q.value.trim().toLowerCase(),shown=0,hits=0;
 cs.forEach(function(c){var lis=[].slice.call(c.querySelectorAll('li')),head=(c.querySelector('.sx-tt').textContent||'').toLowerCase(),m=0;
  lis.forEach(function(li){var ok=!t||li.textContent.toLowerCase().indexOf(t)>-1||head.indexOf(t)>-1;li.hidden=!ok;if(ok&&t)m++;});
  var vis=!t||m>0||head.indexOf(t)>-1;if(vis)c.removeAttribute('hidden');else c.setAttribute('hidden','');
  if(vis){shown++;if(t){hits+=m;set(c,true);}else set(c,false);}});
 none.hidden=shown>0;nn.textContent=t?(hits+' matching service'+(hits===1?'':'s')+' in '+shown+' categor'+(shown===1?'y':'ies')):'';});
})();
