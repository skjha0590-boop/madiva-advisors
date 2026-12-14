/* Admin: Website alerts & announcements. All writes go through admin-only database functions (RLS enforced server-side). */
(function(){'use strict';
var CATS=['Income Tax','GST','ROC / MCA','West Bengal Professional Tax','EPFO','ESIC','TDS / TCS','General'],PR=['Normal','Important','Urgent'];
function E(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function loc(iso){if(!iso)return '';var d=new Date(iso),p=function(n){return String(n).padStart(2,'0');};return d.getFullYear()+'-'+p(d.getMonth()+1)+'-'+p(d.getDate())+'T'+p(d.getHours())+':'+p(d.getMinutes());}
function status(a){var n=Date.now(),pa=new Date(a.publish_at).getTime(),ex=a.expires_at?new Date(a.expires_at).getTime():null;
 if(!a.published)return 'Draft / Unpublished';if(ex&&ex<n)return 'Expired';if(pa>n)return 'Scheduled';return 'Live on website';}
window.alertadmin=function(){
 var A=window.MADIVA_ADMIN,out=document.getElementById('out'),TOK=window.TOK,L=[];
 out.innerHTML='<h1>Website Alerts &amp; Announcements</h1><p class="note">Public alerts shown on the homepage. Never enter client names, PAN, GSTIN, amounts or any client-specific information. Only administrators can create, edit or publish. A visitor dismissing an alert does not affect statutory reminders.</p><div id="al_m" class="note"></div><div id="al_f" class="card2"></div><h2>All alerts</h2><div id="al_l">Loading...</div>';
 function m(t,ok){var x=document.getElementById('al_m');x.style.color=ok?'#17562b':'#7a1c1c';x.textContent=t;}
 function form(a){a=a||{};var f=document.getElementById('al_f');
  f.innerHTML='<h3>'+(a.id?'Edit alert':'New alert')+'</h3>'+
  '<label>Heading<input id="al_t" maxlength="160" value="'+E(a.title)+'"></label>'+
  '<label>Short description (max 400 characters)<textarea id="al_s" maxlength="400" rows="2" style="width:100%;max-width:520px">'+E(a.summary)+'</textarea></label>'+
  '<label>Details (optional, shown under View Details)<textarea id="al_d" maxlength="3000" rows="3" style="width:100%;max-width:520px">'+E(a.details)+'</textarea></label>'+
  '<label>Compliance category<select id="al_c">'+CATS.map(function(c){return '<option'+(a.category===c?' selected':'')+'>'+E(c)+'</option>';}).join('')+'</select></label>'+
  '<label>Priority<select id="al_p">'+PR.map(function(c){return '<option'+((a.priority||'Normal')===c?' selected':'')+'>'+c+'</option>';}).join('')+'</select></label>'+
  '<label>Official source link (https only, optional)<input id="al_u" type="url" value="'+E(a.source_url)+'"></label>'+
  '<label>Publication date and time<input id="al_pa" type="datetime-local" value="'+loc(a.publish_at||new Date().toISOString())+'"></label>'+
  '<label>Expiry date and time (optional)<input id="al_ex" type="datetime-local" value="'+loc(a.expires_at)+'"></label>'+
  '<p class="note">Saving does not publish. After saving, use Publish in the list. Editing a published alert makes it show again to visitors who chose Don\'t Show Again.</p>'+
  '<button type="button" id="al_sv">'+(a.id?'Save changes':'Save as draft')+'</button> '+(a.id?'<button type="button" id="al_cn">Cancel edit</button>':'');
  document.getElementById('al_sv').onclick=function(){
   var v=function(i){return document.getElementById(i).value.trim();},t=v('al_t'),s=v('al_s'),u=v('al_u'),pa=v('al_pa'),ex=v('al_ex');
   if(t.length<3||s.length<3){m('Heading and short description are required.',false);return;}
   if(u&&!/^https:\/\/\S+$/i.test(u)){m('The official source link must start with https://',false);return;}
   if(ex&&pa&&new Date(ex)<=new Date(pa)){m('Expiry must be after the publication date.',false);return;}
   var fo={title:t,summary:s,details:v('al_d'),category:v('al_c'),priority:v('al_p'),source_url:u,publish_at:pa?new Date(pa).toISOString():'',expires_at:ex?new Date(ex).toISOString():''};
   A.rpc('site_alert_save',{p_id:a.id||null,p_f:fo},TOK).then(function(r){if(r.ok){m('Saved. Status: '+(a.id?'unchanged':'draft (not yet public)')+'.',true);form();load();}else m((r.body&&r.body.message)||'Not permitted.',false);});};
  var cn=document.getElementById('al_cn');if(cn)cn.onclick=function(){form();};}
 function load(){A.rpc('site_alert_list',{},TOK).then(function(r){var box=document.getElementById('al_l');
  if(!r.ok){box.textContent=(r.body&&r.body.message)||'Not permitted.';return;}L=r.body||[];
  if(!L.length){box.textContent='No alerts created yet.';return;}
  box.innerHTML='<table><thead><tr><th>Heading</th><th>Category</th><th>Priority</th><th>Publish</th><th>Expiry</th><th>Display status</th><th>Actions</th></tr></thead><tbody>'+L.map(function(a,i){var st=status(a);
   return '<tr><td>'+E(a.title)+'</td><td>'+E(a.category)+'</td><td>'+E(a.priority)+'</td><td>'+E(new Date(a.publish_at).toLocaleString('en-IN'))+'</td><td>'+(a.expires_at?E(new Date(a.expires_at).toLocaleString('en-IN')):'None')+'</td><td><b>'+st+'</b></td><td><button type="button" data-e="'+i+'">Edit</button> <button type="button" data-p="'+i+'">'+(a.published?'Unpublish':'Publish')+'</button></td></tr>';}).join('')+'</tbody></table>';
  box.querySelectorAll('[data-e]').forEach(function(b){b.onclick=function(){form(L[+b.getAttribute('data-e')]);window.scrollTo(0,0);};});
  box.querySelectorAll('[data-p]').forEach(function(b){b.onclick=function(){var a=L[+b.getAttribute('data-p')],on=!a.published;
   if(on&&!confirm('Publish this alert on the public homepage? Confirm it contains no client-specific information.'))return;
   A.rpc('site_alert_publish',{p_id:a.id,p_on:on},TOK).then(function(r){if(r.ok){m(on?'Published (shows when the publication date is reached).':'Unpublished.',true);load();}else m((r.body&&r.body.message)||'Not permitted.',false);});};});});}
 form();load();};
})();
