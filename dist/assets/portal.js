/* MADIVA client portal and official-links pages. Public key only. Every permission is decided by the database (RLS and server functions). */
(function(){'use strict';
var A=window.MADIVA_ADMIN,pg=document.getElementById('pg');if(!A||!pg)return;var P=pg.getAttribute('data-page');
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function $(i){return document.getElementById(i);}
function say(id,t,c){var m=$(id);if(!m)return;m.className='pmsg '+(c||'');m.textContent=t;m.style.display=t?'block':'none';}
var LAB={submitted:'Submitted',under_review:'Under Review',approved:'Approved',rejected:'Rejected',action_required:'Action Required',completed:'Completed',open:'Open',closed:'Closed'};
function badge(s){return '<span class="pb pb-'+esc(s)+'">'+esc(LAB[s]||s)+'</span>';}
function fmt(d){if(!d)return '';try{return new Date(d).toLocaleDateString('en-IN',{day:'2-digit',month:'short',year:'numeric'});}catch(e){return d;}}
function tbl(cols,rows){if(!rows.length)return '<p class="muted">Nothing here yet.</p>';return '<div class="ptw"><table><tr>'+cols.map(function(c){return '<th>'+esc(c[0])+'</th>';}).join('')+'</tr>'+rows.map(function(r){return '<tr>'+cols.map(function(c){var v=c[1](r);return '<td>'+v+'</td>';}).join('')+'</tr>';}).join('')+'</table></div>';}
function errText(r){var b=r.body||{};return (b.message||b.error_description||b.msg||b.error||'Request failed').toString();}

/* ---------- signup ---------- */
if(P==='signup'){var f=$('sf'),busy=false,lastEmail='',cool=0,tm=null;
 function normMobile(v){return v.replace(/[\s-]/g,'').replace(/^(\+91|91|0)(?=[6-9][0-9]{9}$)/,'');}
 function fe(id,t){var e=$(id);if(e){e.textContent=t||'';e.style.display=t?'block':'none';}}
 function authReason(r){var b=r.body||{},c=(b.error_code||b.code||'').toString(),m=(b.msg||b.message||b.error_description||'').toString();
  if(r.status===429||c==='over_email_send_rate_limit'||c==='over_request_rate_limit'){
   var w=parseInt(r.retry,10);var wait=w>0?' Please try again in about '+(w>=120?Math.ceil(w/60)+' minutes':w+' seconds')+'.':' Please wait a while (often up to an hour) before trying again; do not keep re-submitting.';
   if(c==='over_email_send_rate_limit')return 'We have reached the limit for sending verification emails right now, so your account could not be created yet.'+wait+' If this keeps happening, please contact us.';
   return 'Too many requests were received from your connection.'+wait;}
  if(c==='weak_password')return 'That password is not accepted. Use a longer, less common password.';
  if(c==='email_address_invalid'||c==='validation_failed')return 'Please enter a valid email address.';
  if(c==='signup_disabled')return 'New registrations are temporarily closed. Please contact us.';
  if(r.status>=500)return 'The registration service is temporarily unavailable. Please try again later.';
  return 'Registration could not be completed'+(m?': '+m:'.');}
 function setCool(sec){cool=sec;var rb=$('rs');if(!rb)return;clearInterval(tm);function t(){if(cool>0){rb.disabled=true;rb.textContent='Resend verification email ('+cool+'s)';cool--;}else{rb.disabled=false;rb.textContent='Resend verification email';clearInterval(tm);}}t();tm=setInterval(t,1000);}
 function done(e,exists){lastEmail=e;f.style.display='none';$('sd').style.display='block';
  $('sdm').textContent=exists?'An account may already exist for '+e+'. If it does, no new email is sent. Sign in below, or use "Forgot password" on the login page. If you registered earlier but did not verify, use the resend button.':'Account created. We have sent a verification link to '+e+'. Open it to verify your email, then sign in. Please check your spam folder too.';
  setCool(60);}
 [['sp','tp1'],['sp2','tp2']].forEach(function(x){var b=$(x[1]);if(b)b.addEventListener('click',function(){var i=$(x[0]),h=i.type==='password';i.type=h?'text':'password';b.textContent=h?'Hide':'Show';b.setAttribute('aria-pressed',h?'true':'false');});});
 f.addEventListener('submit',function(ev){ev.preventDefault();if(busy)return;
  var n=$('sn').value.trim(),e=$('se').value.trim().toLowerCase(),m=normMobile($('sm').value.trim()),p=$('sp').value,p2=$('sp2').value,ok=true;
  ['en','ee','em','ep','ep2','ec'].forEach(function(i){fe(i,'');});say('sg','','');
  if(n.length<2){fe('en','Enter your full name.');ok=false;}
  if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(e)){fe('ee','Enter a valid email address.');ok=false;}
  if(m&&!/^[6-9][0-9]{9}$/.test(m)){fe('em','Enter a valid 10-digit Indian mobile number starting with 6, 7, 8 or 9, or leave it blank.');ok=false;}
  if(p.length<10){fe('ep','Password must be at least 10 characters.');ok=false;}
  if(p2!==p){fe('ep2','Password and Confirm Password do not match.');ok=false;}
  if(!$('sc').checked){fe('ec','Please read and accept the privacy notice to continue.');ok=false;}
  if(!ok){var first=f.querySelector('.ferr[style*="block"]');if(first&&first.previousElementSibling)try{first.previousElementSibling.focus();}catch(x){}return;}
  busy=true;var b=$('sb');b.disabled=true;say('sg','Creating your account...','ok');
  A.signUpTo(e,p,n,'/client-login.html',m).then(function(r){busy=false;b.disabled=false;$('sp').value='';$('sp2').value='';
   if(r.ok){var u=r.body&&(r.body.user||r.body);var ids=u&&u.identities;var exists=Array.isArray(ids)&&ids.length===0;say('sg','','');done(e,exists);}
   else{say('sg',authReason(r),'err');if(r.status===429)b.disabled=true,setTimeout(function(){b.disabled=false;},30000);}}).catch(function(){busy=false;b.disabled=false;say('sg','Network error. Check your connection and try again.','err');});});
 var rb=$('rs');if(rb)rb.addEventListener('click',function(){if(cool>0||!lastEmail)return;rb.disabled=true;say('sr','Sending...','ok');
  A.resend(lastEmail,'/client-login.html').then(function(r){if(r.ok){say('sr','If an unverified account exists for this email, a new verification link has been sent.','ok');setCool(60);}else{say('sr',authReason(r),'err');var w=parseInt(r.retry,10);setCool(w>0?w:60);}}).catch(function(){say('sr','Network error. Try again later.','err');rb.disabled=false;});});}

/* ---------- login ---------- */
if(P==='login'){A.token().then(function(t){if(t)location.replace('client-dashboard.html');});
 if(location.hash.indexOf('access_token')>-1||location.hash.indexOf('type=signup')>-1)say('lg','Email verified. Please sign in.','ok');
 $('lf').addEventListener('submit',function(ev){ev.preventDefault();var b=$('lb');b.disabled=true;say('lg','Signing in...','ok');
  A.signIn($('le').value.trim(),$('lp').value).then(function(r){b.disabled=false;$('lp').value='';
   if(r.ok){location.replace('client-dashboard.html');}else{say('lg',r.status===400?'Email or password is incorrect, or your email is not verified yet.':'Sign-in is not available right now.','err');}}).catch(function(){b.disabled=false;say('lg','Network error. Try again.','err');});});
 $('lr').addEventListener('click',function(ev){ev.preventDefault();var e=$('le').value.trim();if(!e){say('lg','Enter your email above first.','err');return;}A.recover(e,'/client-login.html').then(function(){say('lg','If that email is registered, a password reset link has been sent.','ok');});});}

/* ---------- dashboard ---------- */
if(P==='dash'){var TOK=null,ME=null,CID=null,CUR='overview',ACC=null;
 var SV=[['GST','GST registration and returns'],['ITR','Income Tax Return'],['TDS_TCS','TDS/TCS returns'],['MCA_ROC','MCA/ROC compliance'],['LLP','LLP compliance'],['ACCOUNTING','Accounting and bookkeeping'],['AUDIT_SUPPORT','Statutory and tax audit support'],['EPF','EPF'],['ESIC','ESIC'],['PROFESSIONAL_TAX','Professional Tax'],['PAN_TAN','PAN/TAN services'],['OTHER','Other registrations and professional services']];
 var ENT=['Individual','HUF','Proprietorship','Partnership Firm','LLP','Private Limited Company','Public Limited Company','One Person Company','Trust','Society','AOP/BOI','Other'];
 var NAV=[['OVERVIEW',[['overview','Dashboard']]],['MY BUSINESS',[['profile','My profile'],['regs','Registrations'],['docs','Documents']]],['COMPLIANCE',[['cal','Compliance calendar'],['services','Service requests']]],['SUPPORT AND COMMUNICATION',[['support','Support tickets'],['notes','Notifications'],['privacy','Privacy and data requests']]]];
 var out=$('dout'),nav=$('dnav');
 function menu(){nav.innerHTML=NAV.map(function(g){return '<h5>'+g[0]+'</h5>'+g[1].map(function(n){return '<a href="#" data-k="'+n[0]+'" class="'+(n[0]===CUR?'on':'')+'">'+n[1]+'</a>';}).join('');}).join('');}
 nav.addEventListener('click',function(ev){var a=ev.target.closest?ev.target.closest('a[data-k]'):null;if(!a)return;ev.preventDefault();CUR=a.getAttribute('data-k');menu();show();nav.classList.remove('open');A.log('module_view',CUR,TOK);});
 if($('mb'))$('mb').addEventListener('click',function(){nav.classList.toggle('open');});
 function R(path){return A.rest(path,TOK).then(function(r){return r.ok&&Array.isArray(r.body)?r.body:[];});}
 function show(){out.innerHTML='<p class="muted">Loading...</p>';({overview:vOverview,profile:vProfile,regs:vRegs,services:vServices,cal:vCal,docs:vDocs,support:vSupport,notes:vNotes,privacy:vPrivacy})[CUR]();}
 function vOverview(){Promise.all([R('client_profile_request?select=kind,status,review_note,created_at&order=created_at.desc&limit=1'),R('service_request?select=id,status'),R('notifications?select=id,read&read=eq.false')]).then(function(a){var pr=a[0][0];
  out.innerHTML='<h1>Dashboard</h1><p>Welcome, '+esc(ACC.full_name)+'.</p><div class="ptiles"><div class="pt"><b>'+(CID?'Approved':(pr?esc(LAB[pr.status]||pr.status):'Not started'))+'</b><span>Profile status</span></div><div class="pt"><b>'+a[1].length+'</b><span>Service requests</span></div><div class="pt"><b>'+a[2].length+'</b><span>Unread notifications</span></div><div class="pt"><b>'+'Verified</b><span>Email status</span></div></div>'+
  (CID?'':'<p>'+(pr?'Your profile request is <b>'+esc(LAB[pr.status])+'</b>.'+(pr.review_note?' Note from MADIVA: '+esc(pr.review_note):''):'Complete <b>My profile</b> to submit your details for review.')+'</p>')+'<p class="muted">You see only your own information. Authorised MADIVA personnel can access your records for professional and administrative purposes.</p>';});}
 function fld(id,l,v,ph,ro){return '<label for="'+id+'">'+l+'</label><input id="'+id+'" value="'+esc(v||'')+'" '+(ph?'placeholder="'+esc(ph)+'"':'')+'>';}
 function vProfile(){Promise.all([CID?R('clients?select=*&id=eq.'+CID):Promise.resolve([]),CID?R('client_extra?select=*&client_id=eq.'+CID):Promise.resolve([]),CID?R('client_registrations?select=reg_type,reg_number&client_id=eq.'+CID):Promise.resolve([]),R('client_profile_request?select=*&order=created_at.desc&limit=5')]).then(function(a){var c=a[0][0]||{},x=a[1][0]||{},rg={};a[2].forEach(function(q){rg[q.reg_type]=q.reg_number;});var last=a[3][0]||null,open=last&&['submitted','under_review'].indexOf(last.status)>-1;
  var d=last&&!CID?last.data:{};var v=function(k,cv){return (d&&d[k])||cv||'';};
  var h='<h1>'+(CID?'My profile':'Create my profile')+'</h1>'+(last?'<p>Latest request: '+badge(last.status)+' '+esc(fmt(last.created_at))+(last.review_note?'<br><b>MADIVA note:</b> '+esc(last.review_note):'')+'</p>':'');
  if(open){out.innerHTML=h+'<p>Your request is awaiting review. You can edit it again only if MADIVA asks for corrections.</p>'+(CID?'':'<pre class="ppre">'+esc(JSON.stringify(last.data,null,1))+'</pre>');return;}
  h+='<form id="pf" novalidate>'+fld('f_name','Individual or business name *',v('name',c.legal_name||c.name))+fld('f_trade','Trade name',v('trade_name',c.trade_name))+
  '<label for="f_ent">Entity type *</label><select id="f_ent">'+ENT.map(function(e){return '<option'+((v('entity_type',c.constitution)===e)?' selected':'')+'>'+e+'</option>';}).join('')+'</select>'+
  fld('f_pan','PAN',v('pan',rg.PAN),'ABCDE1234F')+fld('f_tan','TAN',v('tan',rg.TAN),'ABCD12345E')+fld('f_gst','GSTIN',v('gstin',rg.GSTIN),'15 characters')+fld('f_gt','GST registration type',v('gst_reg_type',x.gst_reg_type),'Regular, Composition, etc.')+
  fld('f_cin','CIN (companies)',v('cin',rg.CIN))+fld('f_llp','LLPIN (LLPs)',v('llpin',rg.LLPIN),'AAA-1234')+fld('f_addr','Address',v('address',x.address_line1))+fld('f_city','City',v('city',x.city))+fld('f_state','State',v('state',c.state))+fld('f_pin','PIN code',v('pin_code',x.pin_code))+
  fld('f_cp','Contact person',v('contact_person',c.contact_person))+fld('f_fy','Financial year end (DD-MM)',v('financial_year_end',x.fy_end),'31-03')+fld('f_oth','Other registrations (Udyam, FSSAI, IEC, etc.)',v('other_registrations',x.other_registrations))+
  '<button type="submit" class="pbtn">'+(CID?'Submit changes for review':'Submit profile for review')+'</button></form><div id="pm" class="pmsg"></div><p class="muted">Submitting sends your details to MADIVA for review. Changes do not take effect until approved. Never enter passwords or OTPs here.</p>';
  out.innerHTML=h;
  $('pf').addEventListener('submit',function(ev){ev.preventDefault();var g=function(i){return $(i).value.trim();};
   var data={name:g('f_name'),trade_name:g('f_trade'),entity_type:$('f_ent').value,pan:g('f_pan').toUpperCase(),tan:g('f_tan').toUpperCase(),gstin:g('f_gst').toUpperCase(),gst_reg_type:g('f_gt'),cin:g('f_cin').toUpperCase(),llpin:g('f_llp').toUpperCase(),address:g('f_addr'),city:g('f_city'),state:g('f_state'),pin_code:g('f_pin'),contact_person:g('f_cp'),financial_year_end:g('f_fy'),other_registrations:g('f_oth')};
   A.rpc('cp_submit',{p_kind:CID?'change':'new',p_data:data},TOK).then(function(r){if(r.ok){say('pm','Submitted for review.','ok');setTimeout(show,900);}else say('pm',errText(r),'err');});});});}
 function vRegs(){R('client_registrations?select=reg_type,reg_number,state,note').then(function(r){out.innerHTML='<h1>My registrations</h1>'+(CID?tbl([['Type',function(x){return esc(x.reg_type);}],['Number',function(x){return esc(x.reg_number);}],['State',function(x){return esc(x.state||'');}],['Note',function(x){return esc(x.note||'');}]],r):'<p class="muted">Registrations appear here after MADIVA approves your profile.</p>');});}
 function vServices(){R('service_request?select=services,note,status,review_note,created_at&order=created_at.desc').then(function(r){var h='<h1>Service requests</h1><p class="muted">A request is not an engagement. MADIVA will confirm scope and terms with you separately.</p><form id="sf2">'+SV.map(function(s){return '<label class="pck"><input type="checkbox" value="'+s[0]+'"> '+esc(s[1])+'</label>';}).join('')+'<label for="sn2">Note (optional)</label><input id="sn2" maxlength="500"><button class="pbtn" type="submit">Submit service request</button></form><div id="sm2" class="pmsg"></div><h3>My requests</h3>';
  h+=tbl([['Date',function(x){return esc(fmt(x.created_at));}],['Services',function(x){return esc(x.services.join(', '));}],['Status',function(x){return badge(x.status);}],['MADIVA note',function(x){return esc(x.review_note||'');}]],r);out.innerHTML=h;
  $('sf2').addEventListener('submit',function(ev){ev.preventDefault();var sel=[].slice.call(out.querySelectorAll('.pck input:checked')).map(function(i){return i.value;});A.rpc('sr_submit',{p_services:sel,p_note:$('sn2').value},TOK).then(function(q){if(q.ok){say('sm2','Request submitted.','ok');setTimeout(show,700);}else say('sm2',errText(q),'err');});});});}
 function vCal(){R('compliance_calendar?select=id,period,financial_year,statutory_due,extended_due,due_verified,status,remarks,compliance_master(code,name,category)&order=statutory_due.asc').then(function(r){
 var G=[['GST','GST compliance'],['IT','Income Tax'],['TDS','TDS / TCS'],['MCA','MCA / ROC'],['LLP','LLP compliance'],['PT','Professional Tax'],['OTH','Other statutory compliances']];
 function grp(x){var m=x.compliance_master||{},c=String(m.category||'').toLowerCase(),k=String(m.code||'').toUpperCase();if(k==='PT'||c.indexOf('professional')>-1)return 'PT';if(c.indexOf('gst')>-1)return 'GST';if(c.indexOf('income')>-1)return 'IT';if(c.indexOf('tds')>-1||c.indexOf('tcs')>-1)return 'TDS';if(c.indexOf('mca')>-1||c.indexOf('roc')>-1)return 'MCA';if(c.indexOf('llp')>-1)return 'LLP';return 'OTH';}
 var today=new Date();today.setHours(0,0,0,0);
 function eff(x){return x.extended_due||x.statutory_due;}
 function done(x){return /filed|complete|closed/i.test(x.status||'');}
 function days(x){if(!x.due_verified||!eff(x))return null;return Math.round((new Date(eff(x)+'T00:00:00')-today)/864e5);}
 function badge(x){if(done(x))return '<span class="muted">Completed</span>';var d=days(x);if(d===null)return 'Pending verification';if(d<0)return '<b style="color:#a11">Overdue by '+(-d)+' day(s)</b>';if(d===0)return '<b style="color:#a11">Due today</b>';if(d<=7)return '<b style="color:#b36b00">Due in '+d+' day(s)</b>';return 'Due in '+d+' day(s)';}
 var n=r.length,ov=0,t0=0,up=0,cp=0;r.forEach(function(x){if(done(x)){cp++;return;}var d=days(x);if(d===null)return;if(d<0)ov++;else if(d===0)t0++;else if(d<=30)up++;});
 var h='<h1>My compliance calendar</h1><div class="ptiles"><div><b>'+n+'</b><span>Assigned compliances</span></div><div><b>'+up+'</b><span>Due in next 30 days</span></div><div><b>'+t0+'</b><span>Due today</span></div><div><b>'+ov+'</b><span>Overdue</span></div><div><b>'+cp+'</b><span>Completed</span></div></div>';
 if(!n)h+='<p class="muted">No compliances have been assigned to your profile yet. Once MADIVA verifies and assigns your applicable compliances, they will appear here, grouped by category.</p>';
 G.forEach(function(g){var rows=r.filter(function(x){return grp(x)===g[0];});if(!rows.length)return;var pend=rows.filter(function(x){return !done(x);}).length;
 h+='<details class="ccat" open><summary><b>'+g[1]+'</b> <span class="muted">('+rows.length+' item(s), '+pend+' pending)</span></summary>'+tbl([['Compliance',function(x){var m=x.compliance_master||{};return esc(m.name||m.code||'');}],['Period',function(x){return esc(x.period||'');}],['Financial year',function(x){return esc(x.financial_year||'');}],['Due date',function(x){return x.due_verified?esc(eff(x)||''):'Pending verification';}],['Next action',function(x){return badge(x);}],['Status',function(x){return esc(x.status||'');}]],rows)+'</details>';});
 h+='<p class="muted">Only compliances verified and assigned by MADIVA are shown. A date that has passed is not confirmation of non-filing. Reminders are service notifications about your statutory deadlines.</p>';
 out.innerHTML=h;});}
 function vDocs(){R('documents?select=name,category,created_at&client_visible=eq.true&order=created_at.desc').then(function(r){out.innerHTML='<h1>My documents</h1>'+tbl([['Document',function(x){return esc(x.name);}],['Category',function(x){return esc(x.category||'');}],['Added',function(x){return esc(fmt(x.created_at));}]],r)+'<p class="muted">Documents shared with you by MADIVA appear here. Upload rules: PDF, JPG or PNG only, up to 2 MB per file and a maximum of 3 documents. Secure document upload is being introduced; until then please send documents only through channels MADIVA confirms to you.</p>';});}
 function vSupport(){R('tickets?select=ticket_no,subject,status,created_at&order=created_at.desc').then(function(r){out.innerHTML='<h1>Support tickets</h1>'+(CID?'<form id="tf"><label for="ts">Describe your question</label><input id="ts" maxlength="300"><button class="pbtn" type="submit">Raise ticket</button></form><div id="tm" class="pmsg"></div>':'<p class="muted">Tickets are available after your profile is approved.</p>')+tbl([['Ticket',function(x){return esc(x.ticket_no);}],['Subject',function(x){return esc(x.subject);}],['Status',function(x){return badge(x.status);}],['Raised',function(x){return esc(fmt(x.created_at));}]],r);var tf=$('tf');if(tf)tf.addEventListener('submit',function(ev){ev.preventDefault();A.rpc('ticket_raise',{p_subject:$('ts').value},TOK).then(function(q){if(q.ok){say('tm','Ticket '+q.body.ticket_no+' raised.','ok');setTimeout(show,700);}else say('tm',errText(q),'err');});});});}
 function vNotes(){R('notifications?select=id,title,body,read,created_at&order=created_at.desc&limit=50').then(function(r){out.innerHTML='<h1>Notifications</h1>'+tbl([['Date',function(x){return esc(fmt(x.created_at));}],['Title',function(x){return (x.read?'':'<b>')+esc(x.title)+(x.read?'':'</b>');}],['Message',function(x){return esc(x.body||'');}]],r);r.filter(function(x){return !x.read;}).forEach(function(x){A.patch('notifications?id=eq.'+x.id,{read:true},TOK);});});}
 function vPrivacy(){R('data_request?select=kind,detail,status,review_note,created_at&order=created_at.desc').then(function(r){out.innerHTML='<h1>Privacy and data requests</h1><p>Ask MADIVA to correct your data or to erase it. Erasure is subject to legal record-retention obligations (for example tax and company-law record keeping) and is handled manually; some records cannot be erased.</p><form id="df"><label for="dk">Request type</label><select id="dk"><option value="correction">Data correction</option><option value="erasure">Account or data erasure</option></select><label for="dd">Details</label><input id="dd" maxlength="500"><button class="pbtn" type="submit">Submit request</button></form><div id="dm" class="pmsg"></div><h3>My requests</h3>'+tbl([['Date',function(x){return esc(fmt(x.created_at));}],['Type',function(x){return esc(x.kind);}],['Status',function(x){return badge(x.status);}],['Note',function(x){return esc(x.review_note||'');}]],r)+'<p class="muted">Authorised MADIVA personnel may access your data for legitimate professional and administrative purposes. See the <a href="privacy.html">Privacy notice</a>.</p>';
  $('df').addEventListener('submit',function(ev){ev.preventDefault();A.rpc('dr_submit',{p_kind:$('dk').value,p_detail:$('dd').value},TOK).then(function(q){if(q.ok){say('dm','Request recorded.','ok');setTimeout(show,700);}else say('dm',errText(q),'err');});});});}
 $('dlo').addEventListener('click',function(){A.signOut().then(function(){location.replace('client-login.html');});});
 A.token().then(function(t){if(!t){location.replace('client-login.html');return;}TOK=t;
  A.user(t).then(function(u){if(!u.ok){A.clear();location.replace('client-login.html');return;}var md=u.body.user_metadata||{};
   A.rest('profiles?select=role,client_id,active&id=eq.'+u.body.id,t).then(function(p){var me=(p.body||[])[0];if(!me||!me.active){out.innerHTML='<h1>Account inactive</h1><p>Please contact MADIVA.</p>';return;}
    if(me.role!=='client'){out.innerHTML='<h1>Staff account</h1><p>This sign-in is for clients. Staff please use the <a href="admin/login.html">Staff and Admin Login</a>.</p>';return;}
    CID=me.client_id;
    A.rest('client_account?select=*&id=eq.'+u.body.id,t).then(function(a){ACC=(a.body||[])[0];
     var go=function(){$('dwho').textContent='Signed in as '+(ACC.full_name||ACC.email||u.body.email)+' (role: client)';menu();show();};
     if(ACC)return go();
     A.rpc('ca_register_profile',{p_name:md.full_name||'',p_mobile:md.mobile||'',p_consent:md.consent===true},t).then(function(r){if(!r.ok){out.innerHTML='<h1>Registration incomplete</h1><p>'+esc(errText(r))+'. Please sign up again or contact MADIVA.</p>';return;}
      if(r.body&&r.body.ok===false){out.innerHTML='<h1>Verify your email</h1><p>Your email address is not verified yet. Open the verification link we sent you, then sign in again.</p>';return;}
      A.rest('client_account?select=*&id=eq.'+u.body.id,t).then(function(a2){ACC=(a2.body||[])[0];go();});});});});});});}

/* ---------- official portals and forms (public) ---------- */
if(P==='links'){var ALL=[],TOK2=null;var SC=[['ALL','All'],['GST','GST'],['IT','Income Tax'],['TDS','TDS/TCS'],['MCA','MCA/ROC'],['LLP','LLP'],['EPF','EPF'],['ESIC','ESIC'],['PT','Professional Tax'],['OTH','Other']];
 var SLAB={unchecked:'Not yet checked',verified:'Verified',redirected:'Redirected',unavailable:'Unavailable',login_required:'Login required'};
 var EXI='<svg class="exi" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>';
 function lk(u,l,c){return '<a class="pbtn '+(c||'')+'" href="'+esc(u)+'" target="_blank" rel="noopener noreferrer nofollow">'+l+' '+EXI+'</a>';}
 function stat(x){return '<span class="pb pl-'+esc(x.status)+'">'+esc(SLAB[x.status]||x.status)+'</span> <span class="muted">'+(x.last_checked?'Last checked '+esc(fmt(x.last_checked)):'Not yet checked by MADIVA')+(x.official_confirmed?' · Official source confirmed':'')+'</span>';}
 function render(){var sc=$('lsc').value,q=$('lq').value.toLowerCase();var rows=ALL.filter(function(x){return (sc==='ALL'||x.scope===sc)&&(!q||JSON.stringify(x).toLowerCase().indexOf(q)>-1);});
  var portals={};ALL.forEach(function(x){if(x.kind==='portal'&&!portals[x.scope])portals[x.scope]=x;});
  $('lc').textContent=rows.length+' item(s)';
  $('lout').innerHTML=rows.map(function(x){var por=x.kind==='portal'?x:portals[x.scope];var notif=ALL.filter(function(n){return n.scope===x.scope&&n.kind==='notification';})[0];var ins=x.nav_steps;
   return '<article class="lcard"><div class="lh"><span class="ltag">'+esc(x.scope)+'</span><span class="ltag k">'+esc({portal:'Portal',login:'Portal login',form:'Form',notification:'Notification',instructions:'Instructions'}[x.kind])+'</span></div><h3>'+(x.form_no?esc(x.form_no)+' — ':'')+esc(x.title)+'</h3>'+(x.purpose?'<p>'+esc(x.purpose)+'</p>':'')+'<p class="lurl">'+esc(x.url)+'</p><p>'+stat(x)+(x.login_required?' <span class="pb pl-login_required">Login on the official site</span>':'')+'</p><div class="lbtn">'+
   (por?lk(por.url,'Open Official Portal'):'')+(x.kind==='form'||x.kind==='login'?lk(x.url,x.kind==='form'?'Open Relevant Form':'Open Login Page','gold'):'')+(notif?lk(notif.url,'View Notification'):'<span class="pbtn dis" aria-disabled="true">View Notification: none verified yet</span>')+
   (ins?'<button type="button" class="pbtn" data-i="'+x.id+'">View Instructions</button>':'')+(TOK2?'<button type="button" class="pbtn" data-r="'+x.id+'">Report broken link</button>':'')+'</div>'+(ins?'<div class="lins" id="ins'+x.id+'" hidden><b>How to reach it</b><p>'+esc(ins)+'</p><p class="muted">Enter your own credentials, CAPTCHA, OTP or DSC PIN directly on the official site. MADIVA never asks for or stores them.</p></div>':'')+'</article>';}).join('')||'<p>No matching items.</p>';}
 $('lsc').innerHTML=SC.map(function(s){return '<option value="'+s[0]+'">'+s[1]+'</option>';}).join('');
 $('lsc').addEventListener('change',render);$('lq').addEventListener('input',render);
 $('lout').addEventListener('click',function(ev){var t=ev.target,i=t.getAttribute&&t.getAttribute('data-i'),r=t.getAttribute&&t.getAttribute('data-r');if(i){var el=$('ins'+i);el.hidden=!el.hidden;}
  if(r){var why=prompt('What is wrong with this link?');if(why){A.rpc('link_report_submit',{p_link:Number(r),p_reason:why},TOK2).then(function(q){alert(q.ok?'Thank you. Reported to MADIVA.':errText(q));});}}});
 A.token().then(function(t){TOK2=t;});
 A.rest('official_link?select=*&active=eq.true&order=scope.asc,kind.asc,title.asc',null).then(function(r){ALL=r.ok&&Array.isArray(r.body)?r.body:[];render();});}
})();
