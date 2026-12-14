/* MADIVA Resource Centre. Data: window.MDV_RES (static seed, always present) is replaced by the database directory
   (RPC public_resource_directory) when it is available and returns resources. DOM built with textContent only. */
(function(){'use strict';
var root=document.getElementById('rc-root');if(!root)return;
var D=window.MDV_RES||{departments:[],resources:[]},cfg=window.SITE_CONFIG||{};
var CK='mdv_rc_clicks',AU={central:'Central Government',state:'State Government',private:'Private Platform',professional:'Professional Body'};
function clicks(){try{return JSON.parse(localStorage.getItem(CK)||'{}')||{};}catch(e){return{};}}
function bump(u){try{var c=clicks();c[u]=(c[u]||0)+1;localStorage.setItem(CK,JSON.stringify(c));}catch(e){}}
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function slug(n){return String(n).toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'')}
function okUrl(u){return /^https:\/\/[^\s]+$/i.test(u||'');}
var st={q:'',dept:'',auth:'',view:''};
var bar=root.querySelector('.rc-bar'),nav=root.querySelector('.rc-nav'),out=root.querySelector('.rc-out'),cnt=document.getElementById('rc-count');
function card(r){var a=el('a','rc-c');var _s=slug(r.name),_e=(window.MDV_EMBED||{})[_s];if(_e&&_e.s==='blocked'&&okUrl(r.url)){a.href=r.url;a.target='_blank';a.rel='noopener noreferrer';a.setAttribute('data-direct','1');}else a.href='resource-workspace.html?r='+_s;
 var t=el('div','rc-t'),ic=el('span','rc-ic');
 if(r.icon&&okUrl(r.icon)){var im=document.createElement('img');im.src=r.icon;im.alt='';im.loading='lazy';ic.appendChild(im);}else ic.textContent=(r.abbr||r.name.slice(0,2));
 t.appendChild(ic);t.appendChild(el('strong','',r.name));a.appendChild(t);a.appendChild(el('p','',r.desc||''));
 var m=el('div','rc-m');m.appendChild(el('span','rc-tag '+(r.gov?'gov':(r.auth==='private'?'pv':'')),r.gov?'Official Government Portal':(AU[r.auth]||'Resource')));
 if(r.auth==='private')m.appendChild(el('span','rc-tag pv','Private commercial platform'));
 if(r.verified&&r.lastVerified)m.appendChild(el('span','rc-tag ok','Verified '+r.lastVerified));
 a.appendChild(m);a.appendChild(el('span','rc-go',(a.getAttribute('data-direct')?'Open Official Portal ↗':'Open in MADIVA Workspace →')));
 var sr=el('span','sr',r.name+' (opens the official website)');a.appendChild(sr);
 a.addEventListener('click',function(){bump(r.url);});return a;}
function match(r){var q=st.q.toLowerCase();
 if(st.dept&&r.dept!==st.dept)return false;if(st.auth&&r.auth!==st.auth)return false;
 if(st.view==='recent'){var d=new Date(r.added||0);if(!(Date.now()-d.getTime()<45*864e5))return false;}
 if(st.view==='freq'&&!(clicks()[r.url]>0))return false;
 if(!q)return true;var dn=(D.departments.filter(function(d){return d.slug===r.dept;})[0]||{}).name||'';
 return (r.name+' '+(r.desc||'')+' '+dn+' '+(AU[r.auth]||'')+' '+(r.gov?'government official':'')+' '+r.url.replace(/^https:\/\//,'').split('/')[0]).toLowerCase().indexOf(q)>-1;}
function render(){out.textContent='';var n=0,secs=0,c=clicks();
 D.departments.slice().sort(function(a,b){return a.order-b.order;}).forEach(function(d){
  var rs=D.resources.filter(function(r){return r.dept===d.slug&&match(r);});if(st.view==='freq')rs.sort(function(a,b){return (c[b.url]||0)-(c[a.url]||0);});
  if(!rs.length)return;secs++;n+=rs.length;
  var s=el('section','rc-sec');s.id='dept-'+d.slug;s.appendChild(el('h2','',d.menu||d.name));s.appendChild(el('p','sub',d.name+' · '+rs.length+(rs.length===1?' resource':' resources')));
  var g=el('div','rc-g');rs.forEach(function(r){g.appendChild(card(r));});s.appendChild(g);out.appendChild(s);});
 if(!n){out.appendChild(el('div','rc-empty',st.view==='freq'?'No resources opened on this device yet. Frequently opened resources appear here after you use them.':'No resources match your search. Try a different word or clear the filters.'));}
 if(cnt)cnt.textContent=n+' resource'+(n===1?'':'s')+' in '+secs+' categor'+(secs===1?'y':'ies');
 [].forEach.call(nav.querySelectorAll('button'),function(b){var k=b.getAttribute('data-d'),x=D.resources.filter(function(r){return r.dept===k&&match(r);}).length;b.querySelector('i').textContent=x;b.hidden=(!!st.q||!!st.auth||!!st.view)&&x===0;});}
function build(){nav.textContent='';var all=el('button','on');all.setAttribute('data-d','');all.appendChild(el('b','','All'));all.appendChild(el('span','','All resources'));all.appendChild(el('i','',''));nav.appendChild(all);
 D.departments.slice().sort(function(a,b){return a.order-b.order;}).forEach(function(d){var b=el('button');b.setAttribute('data-d',d.slug);b.appendChild(el('b','',d.abbr||d.name.slice(0,2)));b.appendChild(el('span','',d.menu||d.name));b.appendChild(el('i','',''));nav.appendChild(b);});
 nav.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;st.dept=b.getAttribute('data-d');[].forEach.call(nav.querySelectorAll('button'),function(x){x.classList.toggle('on',x===b);});render();if(st.dept){var s=document.getElementById('dept-'+st.dept);if(s)s.scrollIntoView({behavior:'smooth',block:'start'});}});
 var sel=bar.querySelector('#rc-dept');sel.textContent='';var o=el('option','', 'All departments');o.value='';sel.appendChild(o);D.departments.forEach(function(d){var p=el('option','',d.name);p.value=d.slug;sel.appendChild(p);});}
function bind(){bar.querySelector('#rc-q').addEventListener('input',function(e){st.q=e.target.value.trim();render();});
 bar.querySelector('#rc-dept').addEventListener('change',function(e){st.dept=e.target.value;[].forEach.call(nav.querySelectorAll('button'),function(x){x.classList.toggle('on',x.getAttribute('data-d')===st.dept);});render();});
 bar.querySelector('#rc-auth').addEventListener('change',function(e){st.auth=e.target.value;render();});
 bar.querySelector('#rc-view').addEventListener('change',function(e){st.view=e.target.value;render();});}
build();bind();render();
if(location.hash&&/^#dept-/.test(location.hash)){var h=document.getElementById(location.hash.slice(1));if(h)setTimeout(function(){h.scrollIntoView();},300);}
/* optional live directory from the database */
(function live(){var base=window.MADIVA_URL||'https://mysdjdkgpwudrrrwdgag.supabase.co',key='sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5';
 var ctl=window.AbortController?new AbortController():null,tm=setTimeout(function(){if(ctl)ctl.abort();},5000);
 fetch(base+'/rest/v1/rpc/public_resource_directory',{method:'POST',headers:{'apikey':key,'Authorization':'Bearer '+key,'Content-Type':'application/json'},body:'{}',signal:ctl?ctl.signal:undefined}).then(function(r){return r.ok?r.json():null;}).then(function(j){clearTimeout(tm);
  if(j&&j.departments&&j.departments.length&&j.resources&&j.resources.length){D={departments:j.departments,resources:j.resources.filter(function(r){return okUrl(r.url);})};build();bind2();render();}}).catch(function(){clearTimeout(tm);});
 function bind2(){var s=bar.querySelector('#rc-dept');s.onchange=function(e){st.dept=e.target.value;render();};}})();
})();
