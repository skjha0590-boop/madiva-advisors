/* MADIVA maintenance gate. Reads the public maintenance flag from the database (no sensitive data).
   Fails open: if the status cannot be read, the website is shown normally. */
(function(){
 var p=location.pathname;
 if(/\/admin\//.test(p)||/client-(login|portal|dashboard|signup)/.test(p)||/health/.test(p))return;
 var URL_='https://mysdjdkgpwudrrrwdgag.supabase.co/rest/v1/rpc/site_status',KEY='sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5';
 function show(info){
  if(document.getElementById('mnt'))return;
  var m=document.createElement('meta');m.name='robots';m.content='noindex';document.head.appendChild(m);
  var d=document.createElement('div');d.id='mnt';d.setAttribute('role','alert');
  d.style.cssText='position:fixed;inset:0;z-index:2147483647;background:#0E1D36;color:#fff;display:flex;align-items:center;justify-content:center;text-align:center;padding:24px;font-family:Georgia,serif';
  d.innerHTML='<div style="max-width:620px"><img src="assets/logo.png" alt="MADIVA ARTHNITI ADVISORS LLP" style="max-width:220px;height:auto;margin-bottom:24px;background:#fff;padding:10px;border-radius:8px"><h1 style="color:#B8892B;font-size:20px;letter-spacing:2px;margin:0 0 8px">MADIVA ARTHNITI ADVISORS LLP</h1><h2 style="color:#fff !important;font-size:30px;margin:0 0 18px">WEBSITE UNDER MAINTENANCE</h2><div style="width:70px;height:3px;background:#B8892B;margin:0 auto 18px"></div><p style="font-size:18px;line-height:1.6;margin:0 0 16px">We are currently upgrading our website to provide you with a better and more reliable experience. We will be back shortly.</p><p style="color:#B8892B;font-size:16px;margin:0 0 18px">Thank you for your patience.</p><div style="border-top:1px solid rgba(184,137,43,.5);padding-top:14px;font-size:15px;line-height:1.8;color:#fff"><div id="mnt-now"></div><div id="mnt-since"></div><div id="mnt-until"></div></div></div>';
  var Z={timeZone:"Asia/Kolkata",day:"2-digit",month:"short",year:"numeric",hour:"2-digit",minute:"2-digit",hour12:true};
  function f(t){try{return new Date(t).toLocaleString("en-IN",Z).replace(/,/g," at")+" IST";}catch(e){return "";}}
  function tick(){var e=document.getElementById("mnt-now");if(e)e.textContent="Current date and time: "+new Date().toLocaleString("en-IN",{timeZone:"Asia/Kolkata",weekday:"short",day:"2-digit",month:"short",year:"numeric",hour:"2-digit",minute:"2-digit",second:"2-digit",hour12:true}).replace(/,/g," ")+" IST";}
  tick();setInterval(tick,1000);
  info=info||{};var a=d.querySelector("#mnt-since"),b=d.querySelector("#mnt-until");
  if(info.since&&a)a.textContent="Maintenance started: "+f(info.since);
  if(info.until&&b)b.textContent="Expected back by: "+f(info.until);
  document.documentElement.style.overflow='hidden';document.body?document.body.appendChild(d):document.addEventListener('DOMContentLoaded',function(){document.body.appendChild(d);});
 }
 var c=null;try{c=JSON.parse(sessionStorage.getItem('mnt_c')||'null');}catch(e){}
 if(c&&Date.now()-c.t<30000){if(c.m)show(c.i);return;}
 try{var x=new XMLHttpRequest();x.open('POST',URL_,true);x.timeout=4000;x.setRequestHeader('apikey',KEY);x.setRequestHeader('Content-Type','application/json');
  x.onload=function(){try{var r=JSON.parse(x.responseText);try{sessionStorage.setItem('mnt_c',JSON.stringify({t:Date.now(),m:!!r.maintenance,i:{since:r.since,until:r.until}}));}catch(e){}if(r.maintenance)show({since:r.since,until:r.until});}catch(e){}};
  x.send('{}');}catch(e){}
})();
