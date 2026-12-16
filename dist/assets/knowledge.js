/* MADIVA Knowledge Centre: public reader. Reads only PUBLISHED articles through the public key (row-level security allows nothing else). Text is escaped; no raw HTML is ever rendered. */
(function(){'use strict';
var URL_='https://mysdjdkgpwudrrrwdgag.supabase.co',KEY='sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5';
var CFG=window.KC_CFG||{cats:{},img:{}},CATS=CFG.cats,IMG=CFG.img;
var MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
function E(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function fd(s){var m=/^(\d{4})-(\d{2})-(\d{2})/.exec(s||'');return m?(parseInt(m[3],10)+' '+MON[parseInt(m[2],10)-1]+' '+m[1]):'';}
function api(q){return fetch(URL_+'/rest/v1/knowledge_article?'+q,{headers:{apikey:KEY}}).then(function(r){if(!r.ok)throw new Error('x');return r.json();});}
var SEL='id,category,kind,title,slug,description,thumbnail_url,publication_date,official_ref,official_date,source_name,source_url';
function thumb(a){var u=a.thumbnail_url;return (u&&/^(https:\/\/|assets\/)/.test(u))?u:(IMG[a.category]||'');}
function body(t){var out=[];String(t||'').replace(/\r/g,'').split(/\n{2,}/).forEach(function(b){b=b.trim();if(!b)return;
 if(/^## /.test(b)){out.push('<h2>'+E(b.slice(3))+'</h2>');return;}
 var L=b.split('\n');if(L.every(function(l){return /^- /.test(l);})){out.push('<ul>'+L.map(function(l){return '<li>'+E(l.slice(2))+'</li>';}).join('')+'</ul>');return;}
 out.push('<p>'+L.map(E).join('<br>')+'</p>');});return out.join('');}
function badge(a){return a.kind==='official'?'<span class="kc-b kc-off">Official update</span>':'<span class="kc-b kc-exp">MADIVA explainer</span>';}
function srcbox(a){if(a.kind==='official'){var ok=/^https:\/\//.test(a.source_url||'');return '<aside class="kc-src"><b>Official source</b><p>'+E(a.source_name)+' &middot; '+E(a.official_ref)+(a.official_date?' dated '+fd(a.official_date):'')+(ok?'<br><a href="'+E(a.source_url)+'" target="_blank" rel="noopener noreferrer">Open the official source</a>':'')+'</p><p class="kc-n">This is a summary for information. The text of the notification or circular on the official source prevails.</p></aside>';}
 return '<aside class="kc-src kc-ex"><b>MADIVA explanatory article</b><p>This is MADIVA\'s professional explanation for general information. It is not an official notification, and it is not advice for any particular case. Please verify against the official source before acting.</p></aside>';}
function card(a){var c=(CATS[a.category]||{}).label||'';return '<a class="kc-card" href="knowledge/'+E(a.slug)+'.html"><div class="kc-ph"><img src="'+E(thumb(a))+'" alt="'+E(a.title)+'" width="640" height="400" loading="lazy" decoding="async"></div><div class="kc-cb"><span class="kc-lab">'+E(c)+'</span>'+badge(a)+'<h3>'+E(a.title)+'</h3><p>'+E(a.description)+'</p><p class="kc-dt"><time datetime="'+E(a.publication_date)+'">'+fd(a.publication_date)+'</time></p><span class="kc-more">Read more</span></div></a>';}
window.KC={fd:fd,body:body,E:E,thumb:thumb,badge:badge,srcbox:srcbox,card:card,api:api,SEL:SEL};
function ready(f){if(document.readyState!=='loading')f();else document.addEventListener('DOMContentLoaded',f);}
/* Home: latest published article per category */
ready(function(){var cards=document.querySelectorAll('[data-kc-cat]');if(!cards.length)return;
 api('select='+SEL+'&order=publication_date.desc,published_at.desc&limit=60').then(function(rows){cards.forEach(function(el){var k=el.getAttribute('data-kc-cat'),a=rows.filter(function(r){return r.category===k;})[0],box=el.querySelector('.kc-latest');if(!box||!a)return;
  box.innerHTML='<span class="kc-ll">Latest &middot; <time datetime="'+E(a.publication_date)+'">'+fd(a.publication_date)+'</time></span><a href="knowledge/'+E(a.slug)+'.html">'+E(a.title)+'</a>';});}).catch(function(){});});
/* Listing page */
ready(function(){var app=document.getElementById('kc-app');if(!app)return;var all=[],cat='',q='',grid=document.getElementById('kc-grid'),none=document.getElementById('kc-none'),qi=document.getElementById('kc-q'),chips=app.querySelectorAll('.kc-chip');
 var m=/[?&]cat=([a-z-]+)/.exec(location.search);if(m&&CATS[m[1]])cat=m[1];
 function draw(){var n=q.toLowerCase().trim(),r=all.filter(function(a){return (!cat||a.category===cat)&&(!n||(a.title+' '+a.description+' '+(a.official_ref||'')).toLowerCase().indexOf(n)>-1);});
  grid.innerHTML=r.map(card).join('');none.hidden=r.length>0;none.textContent=all.length?'No articles match your search.':'No articles have been published yet. Please check back soon.';
  chips.forEach(function(c){var on=(c.getAttribute('data-cat')||'')===cat;c.classList.toggle('on',on);c.setAttribute('aria-pressed',on);});}
 chips.forEach(function(c){c.addEventListener('click',function(){cat=c.getAttribute('data-cat')||'';draw();});});
 qi.addEventListener('input',function(){q=qi.value;draw();});
 api('select='+SEL+'&order=publication_date.desc,published_at.desc&limit=300').then(function(r){all=r;draw();}).catch(function(){grid.innerHTML='';none.hidden=false;none.textContent='Articles could not be loaded right now. Please try again shortly.';});
 draw();});
/* 404 fallback: an article published after the last site build is shown live at its own address */
ready(function(){var h=document.getElementById('kc-404');if(!h)return;var m=/\/knowledge\/([a-z0-9-]+)\.html$/.exec(location.pathname);if(!m)return;
 api('select='+SEL+',content&slug=eq.'+encodeURIComponent(m[1])+'&limit=1').then(function(r){var a=r[0];if(!a)return;
  document.title=a.title+' | MADIVA ARTHNITI ADVISORS™';var d=document.querySelector('meta[name=description]');if(d)d.setAttribute('content',a.description);
  var main=document.getElementById('main');main.innerHTML='<section class="sec"><div class="wrap kc-art"><nav class="kc-bc" aria-label="Breadcrumb"><a href="index.html">Home</a> &rsaquo; <a href="knowledge.html">Knowledge Centre</a> &rsaquo; <a href="knowledge.html?cat='+E(a.category)+'">'+E((CATS[a.category]||{}).label||'')+'</a></nav><p class="kc-lab">'+E((CATS[a.category]||{}).label||'')+'</p>'+badge(a)+'<h1>'+E(a.title)+'</h1><p class="kc-dt">Published <time datetime="'+E(a.publication_date)+'">'+fd(a.publication_date)+'</time></p><img class="kc-hero" src="'+E(thumb(a))+'" alt="'+E(a.title)+'" width="960" height="540"><div class="kc-body">'+body(a.content)+'</div>'+srcbox(a)+'<p><a class="btn navy" href="knowledge.html">All knowledge updates</a></p></div></section>';
  document.querySelectorAll('.hero,.phero').forEach(function(x){x.style.display='none';});}).catch(function(){});});
})();
