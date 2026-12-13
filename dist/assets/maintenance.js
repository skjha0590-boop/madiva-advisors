/* MADIVA maintenance gate. Reads the public maintenance flag from the database (no sensitive data).
   Fails open: if the status cannot be read, the website is shown normally. */
(function(){
 var p=location.pathname;
 if(/\/admin\//.test(p)||/client-(login|portal|dashboard|signup)/.test(p)||/health/.test(p))return;
 var URL_='https://mysdjdkgpwudrrrwdgag.supabase.co/rest/v1/rpc/site_status',KEY='sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5';
 function show(){
  if(document.getElementById('mnt'))return;
  var m=document.createElement('meta');m.name='robots';m.content='noindex';document.head.appendChild(m);
  var d=document.createElement('div');d.id='mnt';d.setAttribute('role','alert');
  d.style.cssText='position:fixed;inset:0;z-index:2147483647;background:#0E1D36;color:#fff;display:flex;align-items:center;justify-content:center;text-align:center;padding:24px;font-family:Georgia,serif';
  d.innerHTML='<div style="max-width:620px"><img src="assets/logo.png" alt="MADIVA ARTHNITI ADVISORS LLP" style="max-width:220px;height:auto;margin-bottom:24px;background:#fff;padding:10px;border-radius:8px"><h1 style="color:#B8892B;font-size:20px;letter-spacing:2px;margin:0 0 8px">MADIVA ARTHNITI ADVISORS LLP</h1><h2 style="font-size:30px;margin:0 0 18px">WEBSITE UNDER MAINTENANCE</h2><div style="width:70px;height:3px;background:#B8892B;margin:0 auto 18px"></div><p style="font-size:18px;line-height:1.6;margin:0 0 16px">We are currently upgrading our website to provide you with a better and more reliable experience. We will be back shortly.</p><p style="color:#B8892B;font-size:16px;margin:0">Thank you for your patience.</p></div>';
  document.documentElement.style.overflow='hidden';document.body?document.body.appendChild(d):document.addEventListener('DOMContentLoaded',function(){document.body.appendChild(d);});
 }
 var c=null;try{c=JSON.parse(sessionStorage.getItem('mnt_c')||'null');}catch(e){}
 if(c&&Date.now()-c.t<30000){if(c.m)show();return;}
 try{var x=new XMLHttpRequest();x.open('POST',URL_,true);x.timeout=4000;x.setRequestHeader('apikey',KEY);x.setRequestHeader('Content-Type','application/json');
  x.onload=function(){try{var r=JSON.parse(x.responseText);try{sessionStorage.setItem('mnt_c',JSON.stringify({t:Date.now(),m:!!r.maintenance}));}catch(e){}if(r.maintenance)show();}catch(e){}};
  x.send('{}');}catch(e){}
})();
