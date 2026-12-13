/* MADIVA admin area client. Talks to Supabase Auth and the database over HTTPS with the PUBLIC key only.
   Roles are decided on the server (database trigger and row-level security). Nothing here assigns or trusts a role. */
(function(){'use strict';
var URL_='https://mysdjdkgpwudrrrwdgag.supabase.co',KEY='sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5';
var SITE='https://madiva.in';
function hdr(tok,json){var h={apikey:KEY};if(tok)h.Authorization='Bearer '+tok;if(json)h['Content-Type']='application/json';return h;}
function jget(r){return r.text().then(function(t){var j;try{j=t?JSON.parse(t):{};}catch(e){j={};}return {ok:r.ok,status:r.status,body:j,retry:r.headers&&r.headers.get?r.headers.get('retry-after'):null};});}
function store(){try{return window.sessionStorage;}catch(e){return null;}}
var A={
 isOpen:function(){return fetch(URL_+'/rest/v1/rpc/admin_bootstrap_open',{method:'POST',headers:hdr(null,true),body:'{}'}).then(jget).then(function(r){return r.ok&&r.body===true;}).catch(function(){return false;});},
 signUp:function(email,password,name){return fetch(URL_+'/auth/v1/signup?redirect_to='+encodeURIComponent(SITE+'/admin/login.html'),{method:'POST',headers:hdr(null,true),body:JSON.stringify({email:email,password:password,data:{full_name:name}})}).then(jget);},
 signUpTo:function(email,password,name,redirect,mobile){return fetch(URL_+'/auth/v1/signup?redirect_to='+encodeURIComponent(SITE+redirect),{method:'POST',headers:hdr(null,true),body:JSON.stringify({email:email,password:password,data:{full_name:name,mobile:mobile||'',consent:true}})}).then(jget);},
 rpc:function(name,body,tok){return fetch(URL_+'/rest/v1/rpc/'+name,{method:'POST',headers:hdr(tok,true),body:JSON.stringify(body||{})}).then(jget);},
 post:function(path,body,tok){return fetch(URL_+'/rest/v1/'+path,{method:'POST',headers:Object.assign(hdr(tok,true),{Prefer:'return=representation'}),body:JSON.stringify(body)}).then(jget);},
 patch:function(path,body,tok){return fetch(URL_+'/rest/v1/'+path,{method:'PATCH',headers:Object.assign(hdr(tok,true),{Prefer:'return=representation'}),body:JSON.stringify(body)}).then(jget);},
 resend:function(email,redirect){return fetch(URL_+'/auth/v1/resend',{method:'POST',headers:hdr(null,true),body:JSON.stringify({type:'signup',email:email,options:{emailRedirectTo:SITE+redirect}})}).then(jget);},
 recover:function(email,redirect){return fetch(URL_+'/auth/v1/recover?redirect_to='+encodeURIComponent(SITE+redirect),{method:'POST',headers:hdr(null,true),body:JSON.stringify({email:email})}).then(jget);},
 signIn:function(email,password){return fetch(URL_+'/auth/v1/token?grant_type=password',{method:'POST',headers:hdr(null,true),body:JSON.stringify({email:email,password:password})}).then(jget).then(function(r){if(r.ok&&r.body.access_token){A.save(r.body);A.log('login',null,r.body.access_token);}return r;});},
 save:function(b){var s=store();if(!s)return;s.setItem('madiva_sess',JSON.stringify({a:b.access_token,r:b.refresh_token,e:Date.now()+((b.expires_in||3600)-60)*1000}));},
 load:function(){var s=store();if(!s)return null;try{return JSON.parse(s.getItem('madiva_sess')||'null');}catch(e){return null;}},
 token:function(){var s=A.load();if(!s)return Promise.resolve(null);if(Date.now()<s.e)return Promise.resolve(s.a);
  return fetch(URL_+'/auth/v1/token?grant_type=refresh_token',{method:'POST',headers:hdr(null,true),body:JSON.stringify({refresh_token:s.r})}).then(jget).then(function(r){if(r.ok&&r.body.access_token){A.save(r.body);return r.body.access_token;}A.clear();return null;}).catch(function(){return null;});},
 clear:function(){var s=store();if(s)s.removeItem('madiva_sess');},
 signOut:function(){var s=A.load();A.clear();if(!s)return Promise.resolve();A.log('logout',null,s.a);return fetch(URL_+'/auth/v1/logout?scope=local',{method:'POST',headers:hdr(s.a)}).catch(function(){});},
 log:function(ev,mod,tok){try{if(!tok)return;fetch(URL_+'/rest/v1/rpc/log_activity',{method:'POST',headers:hdr(tok,true),body:JSON.stringify({p_event:ev,p_module:mod||null}),keepalive:true}).catch(function(){});}catch(e){}},
 user:function(tok){return fetch(URL_+'/auth/v1/user',{headers:hdr(tok)}).then(jget);},
 rest:function(path,tok){return fetch(URL_+'/rest/v1/'+path,{headers:hdr(tok)}).then(jget);},
 count:function(table,tok){return fetch(URL_+'/rest/v1/'+table+'?select=id',{headers:Object.assign(hdr(tok),{Prefer:'count=exact',Range:'0-0'})}).then(function(r){var c=r.headers.get('content-range');return r.ok&&c?(c.split('/')[1]||'?'):'no access';}).catch(function(){return 'error';});}
};
window.MADIVA_ADMIN=A;})();
