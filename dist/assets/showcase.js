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

/* 5-second spotlight rotation: always running, pauses on hover/focus/search or by button; stops for reduced-motion */
var bar=document.createElement('div');bar.className='sx-bar';bar.innerHTML='<span class="sx-prog" aria-hidden="true"><i></i></span><button type="button" class="sx-pp" aria-label="Pause automatic service spotlight">Pause</button>';
q.parentNode.parentNode.insertBefore(bar,body);
var fill=bar.querySelector('i'),pp=bar.querySelector('button'),idx=-1,hold=false,user=false,timer=null,mq=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function spot(n){idx=(n+cs.length)%cs.length;cs.forEach(function(c,k){c.classList.toggle('live',k===idx);set(c,k===idx);});
 var c=cs[idx];if(body.scrollHeight>body.clientHeight&&c.offsetParent){body.scrollTo?body.scrollTo({top:c.offsetTop-body.offsetTop-4,behavior:'smooth'}):0;}
 fill.classList.remove('run');void fill.offsetWidth;if(!hold&&!user)fill.classList.add('run');}
function stop(){hold=true;fill.classList.remove('run');}
function tick(){var P=document.getElementById('sxp');if(P&&!P.classList.contains('open'))return;if(document.hidden||hold||user||q.value.trim())return;spot(idx+1);}
function start(){if(timer||mq)return;spot(idx<0?0:idx);timer=setInterval(tick,5000);}
var box=document.querySelector('.sx');
box.addEventListener('mouseenter',stop);box.addEventListener('focusin',stop);
box.addEventListener('mouseleave',function(){if(document.activeElement&&box.contains(document.activeElement))return;hold=false;if(!user)spot(idx);});
box.addEventListener('focusout',function(){setTimeout(function(){if(!box.contains(document.activeElement)){hold=false;if(!user)spot(idx);}},50);});
pp.addEventListener('click',function(){user=!user;pp.textContent=user?'Play':'Pause';pp.setAttribute('aria-label',user?'Resume automatic service spotlight':'Pause automatic service spotlight');if(user)fill.classList.remove('run');else{hold=false;spot(idx);}});
q.addEventListener('input',function(){if(!q.value.trim())spot(idx<0?0:idx);else fill.classList.remove('run');});
if(mq){bar.style.display='none';}else start();
})();
