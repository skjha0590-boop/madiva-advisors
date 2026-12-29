/* Admin: Knowledge Centre articles. Writes go straight to the knowledge_article table; row-level security allows only administrators, and a database trigger enforces the publishing rules (official source details for official updates, administrator-only publishing). */
(function(){'use strict';
var URL_='https://mysdjdkgpwudrrrwdgag.supabase.co',KEY='sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5';
var CATS=[['gst','GST Updates'],['income-tax','Income Tax Updates'],['tds-tcs','TDS & TCS Updates'],['mca-roc','MCA, ROC & Corporate Compliance']];
var ST={draft:'Draft',pending:'Awaiting approval',published:'Published',unpublished:'Unpublished'};
function E(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function slugify(t){return String(t||'').toLowerCase().replace(/&/g,' and ').replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'').slice(0,100);}
function today(){var d=new Date(),p=function(n){return String(n).padStart(2,'0');};return d.getFullYear()+'-'+p(d.getMonth()+1)+'-'+p(d.getDate());}
window.knowledgeadmin=function(){
 var A=window.MADIVA_ADMIN,out=document.getElementById('out'),TOK=window.TOK,ROWS=[],EDIT=null,H=function(j){var h={apikey:KEY,Authorization:'Bearer '+TOK};if(j)h['Content-Type']='application/json';return h;};
 out.innerHTML='<h1>Knowledge Centre articles</h1><p class="note">Articles appear on the public Knowledge Centre only after an administrator approves them (Approve and publish). <b>Official update</b> items must carry the notification or circular number, its date and a link to an official government source (GST Portal, CBIC, GST Council, Income Tax Department, MCA, TRACES, e-Gazette or India Code); the database refuses to publish them otherwise. <b>MADIVA explainer</b> items are our own explanatory articles. Never enter client names, PAN, GSTIN or any client-specific information, and never state a notification, rate, deadline or amendment that you have not checked on the official source.</p><p id="ka_m" role="status"></p><p><button type="button" id="ka_new">New article</button></p><div id="ka_f"></div><div class="card2"><p><input id="ka_s" type="search" placeholder="Search title" style="padding:6px"> <select id="ka_c"><option value="">All categories</option>'+CATS.map(function(c){return '<option value="'+c[0]+'">'+E(c[1])+'</option>';}).join('')+'</select> <select id="ka_t"><option value="">All statuses</option>'+Object.keys(ST).map(function(k){return '<option value="'+k+'">'+ST[k]+'</option>';}).join('')+'</select></p></div><div id="ka_l">Loading...</div>';
 function m(t,ok){var x=document.getElementById('ka_m');x.style.color=ok?'#17562b':'#7a1c1c';x.textContent=t;}
 function err(r){return (r.body&&(r.body.message||r.body.error||r.body.hint))||'Not permitted.';}
 function load(){A.rest('knowledge_article?select=id,category,kind,title,slug,description,thumbnail_url,publication_date,official_ref,official_date,source_name,source_url,seo_title,seo_description,image_alt,linkedin_caption,linkedin_hashtags,status,published_at,updated_at&order=publication_date.desc,created_at.desc&limit=500',TOK).then(function(r){if(!r.ok){document.getElementById('ka_l').textContent=err(r);return;}ROWS=r.body;list();});}
 function list(){var s=document.getElementById('ka_s').value.toLowerCase(),c=document.getElementById('ka_c').value,t=document.getElementById('ka_t').value,box=document.getElementById('ka_l');
  var r=ROWS.filter(function(a){return (!c||a.category===c)&&(!t||a.status===t)&&(!s||a.title.toLowerCase().indexOf(s)>-1);});
  if(!r.length){box.textContent=ROWS.length?'No articles match.':'No articles yet. Use New article to add the first one.';return;}
  box.innerHTML='<table class="tbl" style="width:100%;border-collapse:collapse"><thead><tr><th>Title</th><th>Category</th><th>Type</th><th>Date</th><th>Status</th><th>Actions</th></tr></thead><tbody>'+r.map(function(a){
   var b=[];b.push('<button type="button" data-a="edit" data-i="'+a.id+'">Edit</button>');
   if(a.status==='draft'||a.status==='unpublished')b.push('<button type="button" data-a="pending" data-i="'+a.id+'">Submit for approval</button>');
   if(a.status==='pending'||a.status==='unpublished'||a.status==='draft')b.push('<button type="button" data-a="publish" data-i="'+a.id+'">Approve and publish</button>');
   if(a.status==='pending')b.push('<button type="button" data-a="draft" data-i="'+a.id+'">Return to draft</button>');
   if(a.status==='published')b.push('<button type="button" data-a="unpublish" data-i="'+a.id+'">Unpublish</button>','<a href="../knowledge/'+E(a.slug)+'.html" target="_blank" rel="noopener">View</a>');
   b.push('<button type="button" data-a="del" data-i="'+a.id+'">Delete</button>');
   return '<tr><td>'+E(a.title)+'<br><small>/knowledge/'+E(a.slug)+'.html</small></td><td>'+E((CATS.filter(function(x){return x[0]===a.category;})[0]||[])[1])+'</td><td>'+(a.kind==='official'?'Official update':'MADIVA explainer')+'</td><td>'+E(a.publication_date)+(a.publication_date>today()&&a.status==='published'?'<br><small>Scheduled</small>':'')+'</td><td>'+ST[a.status]+'</td><td>'+b.join(' ')+'</td></tr>';}).join('')+'</tbody></table>';
  box.querySelectorAll('button[data-a]').forEach(function(bt){bt.onclick=function(){act(bt.getAttribute('data-a'),bt.getAttribute('data-i'));};});}
 function byId(id){return ROWS.filter(function(a){return a.id===id;})[0];}
 function setStatus(id,st,okmsg){fetch(URL_+'/rest/v1/knowledge_article?id=eq.'+encodeURIComponent(id),{method:'PATCH',headers:Object.assign(H(true),{Prefer:'return=representation'}),body:JSON.stringify({status:st})}).then(function(r){return r.json().then(function(j){return {ok:r.ok,body:j};});}).then(function(r){if(r.ok&&r.body.length){m(okmsg,true);load();}else m(err(r),false);});}
 function act(a,id){var x=byId(id);if(!x)return;
  if(a==='edit'){form(x);return;}
  if(a==='pending')return setStatus(id,'pending','Submitted for approval.');
  if(a==='draft')return setStatus(id,'draft','Returned to draft.');
  if(a==='unpublish')return setStatus(id,'unpublished','Unpublished. It no longer appears on the website after the next page load.');
  if(a==='publish'){if(window.confirm('Approve and publish "'+x.title+'"?\n\nConfirm that you have read the full article and, for an official update, checked the notification/circular number, date and link against the official source.'))setStatus(id,'published','Published. The Knowledge Centre shows it immediately; its permanent page is built at the next site build.');return;}
  if(a==='del'){if(window.confirm('Permanently delete "'+x.title+'"? This cannot be undone.'))fetch(URL_+'/rest/v1/knowledge_article?id=eq.'+encodeURIComponent(id),{method:'DELETE',headers:Object.assign(H(),{Prefer:'return=representation'})}).then(function(r){return r.json().then(function(j){return {ok:r.ok,body:j};});}).then(function(r){if(r.ok&&r.body.length){m('Deleted.',true);load();}else m(err(r),false);});}}
 function form(a){EDIT=a||null;var f=document.getElementById('ka_f'),o=a||{category:'gst',kind:'explainer',publication_date:today()};
  f.innerHTML='<div class="card2"><h2>'+(a?'Edit article':'New article')+'</h2><div id="ka_ld" role="status"></div>'+
  '<p><label>Category<br><select id="f_cat">'+CATS.map(function(c){return '<option value="'+c[0]+'"'+(o.category===c[0]?' selected':'')+'>'+E(c[1])+'</option>';}).join('')+'</select></label></p>'+
  '<p><label>Type<br><select id="f_kind"><option value="explainer"'+(o.kind==='explainer'?' selected':'')+'>MADIVA explainer (our own explanatory article)</option><option value="official"'+(o.kind==='official'?' selected':'')+'>Official update (notification / circular summary)</option></select></label></p>'+
  '<p><label>Title<br><input id="f_title" style="width:100%;padding:6px" maxlength="200" value="'+E(o.title||'')+'"></label></p>'+
  '<p><label>Web address (slug)<br><input id="f_slug" style="width:100%;padding:6px" maxlength="120" value="'+E(o.slug||'')+'"><small>Page address will be /knowledge/<span id="f_sp">'+E(o.slug||'')+'</span>.html. Lower-case letters, numbers and hyphens only.</small></label></p>'+
  '<p><label>Publication date<br><input id="f_date" type="date" value="'+E(o.publication_date||'')+'"><br><small>A future date keeps it hidden until that day.</small></label></p>'+
  '<p><label>Short description (20 to 320 characters; used on cards and in search results)<br><textarea id="f_desc" rows="2" style="width:100%;padding:6px" maxlength="320">'+E(o.description||'')+'</textarea></label></p>'+
  '<p><label>Thumbnail image web address (optional, https). If empty, the category image is used.<br><input id="f_thumb" style="width:100%;padding:6px" value="'+E(o.thumbnail_url||'')+'"></label></p>'+
  '<div id="f_off" style="border:1px solid #C6A15B;padding:10px;border-radius:8px"><b>Official source details (required to publish an official update)</b>'+
  '<p><label>Notification / circular number<br><input id="f_ref" style="width:100%;padding:6px" value="'+E(o.official_ref||'')+'"></label></p>'+
  '<p><label>Date of the notification / circular<br><input id="f_odate" type="date" value="'+E(o.official_date||'')+'"></label></p>'+
  '<p><label>Issuing authority / source name (for example CBIC, CBDT, MCA)<br><input id="f_sname" style="width:100%;padding:6px" value="'+E(o.source_name||'')+'"></label></p>'+
  '<p><label>Official source link (https)<br><input id="f_surl" style="width:100%;padding:6px" value="'+E(o.source_url||'')+'"></label></p></div>'+
  '<div id="f_seo" style="border:1px solid #C6A15B;padding:10px;border-radius:8px;margin:10px 0"><b>SEO and sharing (optional)</b>'+
  '<p><label>SEO title (up to 60 characters; if empty the article title is used)<br><input id="f_seot" style="width:100%;padding:6px" maxlength="70" value="'+E(o.seo_title||'')+'"></label></p>'+
  '<p><label>SEO meta description (up to 160 characters)<br><textarea id="f_seod" rows="2" style="width:100%;padding:6px" maxlength="200">'+E(o.seo_description||'')+'</textarea></label></p>'+
  '<p><label>Image description (alt text)<br><input id="f_alt" style="width:100%;padding:6px" maxlength="200" value="'+E(o.image_alt||'')+'"></label></p>'+
  '<p><label>LinkedIn caption (separate from the website text)<br><textarea id="f_lic" rows="4" style="width:100%;padding:6px" maxlength="2500">'+E(o.linkedin_caption||'')+'</textarea></label></p>'+
  '<p><label>LinkedIn hashtags<br><input id="f_lih" style="width:100%;padding:6px" maxlength="300" value="'+E(o.linkedin_hashtags||'')+'"></label></p>'+
  '<p><button type="button" id="f_li">Copy for LinkedIn</button> <small id="f_lim"></small><br><small>Copies the caption, hashtags and the article web address. Post it manually on the MADIVA LinkedIn page after the article is approved and published.</small></p></div>'+
  '<p><label>Full content<br><textarea id="f_body" rows="14" style="width:100%;padding:6px"></textarea></label><br><small>Separate paragraphs with a blank line. Start a line with <code>## </code> for a heading, and start every line of a list with <code>- </code>. Web links and HTML are not rendered in the body; put the official link in the source field above.</small></p>'+
  '<p><button type="button" id="f_save">Save draft</button> <button type="button" id="f_sub">Save and submit for approval</button> <button type="button" id="f_x">Cancel</button></p></div>';
  var tt=document.getElementById('f_title'),sl=document.getElementById('f_slug'),sp=document.getElementById('f_sp'),kd=document.getElementById('f_kind'),off=document.getElementById('f_off'),touched=!!(a&&a.slug);
  function ko(){off.style.display=kd.value==='official'?'':'none';}kd.onchange=ko;ko();
  tt.oninput=function(){if(!touched){sl.value=slugify(tt.value);sp.textContent=sl.value;}};sl.oninput=function(){touched=true;sp.textContent=sl.value;};
  var bd=document.getElementById('f_body');
  if(a){document.getElementById('ka_ld').textContent='Loading content...';A.rest('knowledge_article?select=content&id=eq.'+encodeURIComponent(a.id),TOK).then(function(r){document.getElementById('ka_ld').textContent='';if(r.ok&&r.body[0])bd.value=r.body[0].content||'';});}
  function save(st){var v=function(i){return document.getElementById(i).value.trim();};
   var row={category:v('f_cat'),kind:v('f_kind'),title:v('f_title'),slug:v('f_slug'),publication_date:v('f_date'),description:v('f_desc'),content:bd.value.trim(),thumbnail_url:v('f_thumb')||null,seo_title:v('f_seot')||null,seo_description:v('f_seod')||null,image_alt:v('f_alt')||null,linkedin_caption:v('f_lic')||null,linkedin_hashtags:v('f_lih')||null,official_ref:null,official_date:null,source_name:null,source_url:null,status:st};
   if(row.kind==='official'){row.official_ref=v('f_ref')||null;row.official_date=v('f_odate')||null;row.source_name=v('f_sname')||null;row.source_url=v('f_surl')||null;}
   if(!row.title||!row.slug||!row.publication_date||!row.description||!row.content){m('Title, web address, date, description and full content are all required.',false);return;}
   if(EDIT&&EDIT.status==='published')row.status='published';
   var req=EDIT?fetch(URL_+'/rest/v1/knowledge_article?id=eq.'+encodeURIComponent(EDIT.id),{method:'PATCH',headers:Object.assign(H(true),{Prefer:'return=representation'}),body:JSON.stringify(row)}):fetch(URL_+'/rest/v1/knowledge_article',{method:'POST',headers:Object.assign(H(true),{Prefer:'return=representation'}),body:JSON.stringify(row)});
   req.then(function(r){return r.json().then(function(j){return {ok:r.ok,body:j};});}).then(function(r){if(r.ok){m(st==='pending'?'Saved and submitted for approval.':'Saved.',true);f.innerHTML='';EDIT=null;load();}else m(err(r),false);});}
  document.getElementById('f_li').onclick=function(){var u=location.origin+'/knowledge/'+document.getElementById('f_slug').value.trim()+'.html',t=(document.getElementById('f_lic').value.trim()+'\n\n'+document.getElementById('f_lih').value.trim()+'\n\n'+u).trim(),mm=document.getElementById('f_lim'),pub=EDIT&&EDIT.status==='published';function ok(){mm.textContent=pub?'Copied. Paste it into LinkedIn.':'Copied. Note: the article is not published yet, so the link will not work until it is.';}if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(ok,function(){mm.textContent='Copy failed. Select the text manually.';});}else{mm.textContent='Copy not supported in this browser.';}};
  document.getElementById('f_save').onclick=function(){save(EDIT?EDIT.status:'draft');};
  document.getElementById('f_sub').onclick=function(){save(EDIT&&EDIT.status==='published'?'published':'pending');};
  document.getElementById('f_x').onclick=function(){f.innerHTML='';EDIT=null;};
  f.scrollIntoView({behavior:'smooth'});}
 document.getElementById('ka_new').onclick=function(){form(null);};
 ['ka_s','ka_c','ka_t'].forEach(function(i){document.getElementById(i).oninput=list;document.getElementById(i).onchange=list;});
 load();
};
})();
