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
 upload:function(path,file,tok){return fetch(URL_+'/storage/v1/object/client-documents/'+path.split('/').map(encodeURIComponent).join('/'),{method:'POST',headers:{apikey:KEY,Authorization:'Bearer '+tok,'Content-Type':file.type||'application/octet-stream','x-upsert':'false'},body:file}).then(jget);},
 sign:function(path,tok){return fetch(URL_+'/storage/v1/object/sign/client-documents/'+path.split('/').map(encodeURIComponent).join('/'),{method:'POST',headers:hdr(tok,true),body:JSON.stringify({expiresIn:300})}).then(jget).then(function(r){return r.ok&&r.body&&r.body.signedURL?URL_+'/storage/v1'+r.body.signedURL:null;});},
 rest:function(path,tok){return fetch(URL_+'/rest/v1/'+path,{headers:hdr(tok)}).then(jget);},
 count:function(table,tok){return fetch(URL_+'/rest/v1/'+table+'?select=id',{headers:Object.assign(hdr(tok),{Prefer:'count=exact',Range:'0-0'})}).then(function(r){var c=r.headers.get('content-range');return r.ok&&c?(c.split('/')[1]||'?'):'no access';}).catch(function(){return 'error';});}
};

 /* Automatic sign-out after 40 minutes without activity (default). Timestamp kept in sessionStorage so it survives page changes. */
 (function(){var LIM=40*60*1000,K='madiva_last',st=store();if(!st)return;
  function now(){return Date.now();}
  function mark(){try{if(A.load())st.setItem(K,String(now()));}catch(e){}}
  function idle(){try{var t=parseInt(st.getItem(K)||'0',10);return t&&now()-t>LIM;}catch(e){return false;}}
  function out(){if(!A.load())return;var cl=/client-/.test(location.pathname);try{st.setItem('madiva_idle','1');}catch(e){}
   A.signOut().then(function(){try{st.removeItem(K);}catch(e){}location.replace((/\/admin\//.test(location.pathname)?'login.html':'client-login.html')+'?idle=1');});}
  function check(){if(A.load()&&idle())out();}
  if(A.load()){if(idle())out();else if(!st.getItem(K))mark();}
  var last=0;['mousemove','mousedown','keydown','touchstart','scroll','click'].forEach(function(ev){window.addEventListener(ev,function(){var n=now();if(n-last>5000){last=n;mark();}},{passive:true,capture:true});});
  setInterval(check,30000);document.addEventListener('visibilitychange',function(){if(!document.hidden)check();});
 })();

 if(/[?&]idle=1/.test(location.search)){document.addEventListener('DOMContentLoaded',function(){var f=document.querySelector('form')||document.querySelector('main')||document.body;var n=document.createElement('div');n.setAttribute('role','status');n.style.cssText='background:#FFF7E0;border:1px solid #B8892B;color:#0E1D36;padding:10px 14px;border-radius:6px;margin:0 0 14px;font-size:15px';n.textContent='You were signed out automatically after 40 minutes of inactivity. Please sign in again.';f.parentNode.insertBefore(n,f);});}
window.MADIVA_ADMIN=A;})();
