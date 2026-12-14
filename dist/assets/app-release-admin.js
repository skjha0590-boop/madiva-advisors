/* Admin: platform-wise app release status. Writes go through admin_app_platform_set (server-side admin check, verification gate, audit log). */
(function(){'use strict';
var NAMES={pwa:'Web app (PWA: Android, iPhone, Windows, Mac)',android:'Android (Google Play)',ios:'iPhone & iPad (App Store)',windows:'Windows desktop installer',mac:'Mac desktop'};
var ST=[['not_started','Not started'],['in_development','In development'],['in_testing','In testing'],['submitted','Submitted'],['pending_approval','Pending approval'],['available','Available (direct download / install)'],['published','Published (live on official store)']];
function E(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
window.apprel=function(){
 var A=window.MADIVA_ADMIN,out=document.getElementById('out'),TOK=window.TOK;
 out.innerHTML='<h1>App Releases &amp; Platform Status</h1><p class="note"><b>Available</b> and <b>Published</b> are accepted only after verification: tick the verification box and record what you checked (for example: installed on a Windows 11 PC and signed in; or Play Store listing opened and installs). Published needs the official Google Play / App Store link. Do not mark a platform live until Google or Apple has actually approved it and you have opened the live listing.</p><p id="ar_m" role="status"></p><div id="ar_l">Loading…</div>';
 function m(t,ok){var x=document.getElementById('ar_m');x.style.color=ok?'#17562b':'#7a1c1c';x.textContent=t;}
 function load(){A.rpc('admin_app_platform_list',{},TOK).then(function(r){var l=document.getElementById('ar_l');if(!r.ok){l.textContent=(r.body&&r.body.message)||'Not permitted.';return;}
  l.innerHTML='';r.body.forEach(function(p){var d=document.createElement('form');d.style.cssText='border:1px solid #B8892B;border-radius:10px;padding:14px;margin:12px 0;background:#fff';
   d.innerHTML='<h3 style="margin:0 0 8px">'+E(NAMES[p.platform]||p.platform)+'</h3>'+
   '<label>Status<select name="status">'+ST.map(function(s){return '<option value="'+s[0]+'"'+(s[0]===p.status?' selected':'')+'>'+s[1]+'</option>'}).join('')+'</select></label> '+
   '<label>Version<input name="version" maxlength="30" value="'+E(p.version_name)+'"></label> '+
   '<label>Direct download URL (https)<input name="download" value="'+E(p.download_url)+'"></label> '+
   '<label>Official store URL (Play / App Store)<input name="store" value="'+E(p.store_url)+'"></label> '+
   '<label><input type="checkbox" name="verified"'+(p.verified?' checked':'')+'> I have verified this release personally</label> '+
   '<label>What was verified (min 10 characters)<input name="note" value="'+E(p.verification_note)+'"></label> '+
   '<label>Internal notes<input name="notes" value="'+E(p.notes)+'"></label>'+
   '<p>Last updated: '+E(p.updated_at||'')+(p.verified_at?' · verified '+E(p.verified_at):'')+'</p><button type="submit">Save</button>';
   d.onsubmit=function(e){e.preventDefault();var f=e.target;A.rpc('admin_app_platform_set',{p_platform:p.platform,p_status:f.status.value,p_version:f.version.value||null,p_download:f.download.value||null,p_store:f.store.value||null,p_verified:f.verified.checked,p_note:f.note.value||null,p_notes:f.notes.value||null},TOK).then(function(x){if(x.ok){m('Saved: '+(NAMES[p.platform]||p.platform),1);load();}else m((x.body&&(x.body.message||x.body.error))||'Rejected.');});};
   l.appendChild(d);});});}
 load();};
})();
