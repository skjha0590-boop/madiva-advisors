(function(){
var b=document.querySelector('.burger'),n=document.getElementById('nav');
if(b){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''});}
document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&n&&n.classList.contains('open')){n.classList.remove('open');if(b){b.setAttribute('aria-expanded','false');b.focus()}document.body.style.overflow=''}});
document.querySelectorAll('.has-mega .tg').forEach(function(t){t.addEventListener('click',function(){var li=t.parentNode,o=!li.classList.contains('open');document.querySelectorAll('.has-mega.open').forEach(function(x){x.classList.remove('open');x.querySelector('.tg').setAttribute('aria-expanded','false')});if(o){li.classList.add('open');t.setAttribute('aria-expanded','true')}})});
document.querySelectorAll('#nav a').forEach(function(a){a.addEventListener('click',function(){if(n&&n.classList.contains('open')&&a.getAttribute('href')&&a.getAttribute('href').indexOf('#')>-1){n.classList.remove('open');document.body.style.overflow=''}})});
var arts=document.getElementById('arts');
if(arts){var q=document.getElementById('q'),chips=[].slice.call(document.querySelectorAll('.chip')),none=document.getElementById('none'),cat='';
 function run(){var s=(q.value||'').toLowerCase().trim(),c=0;[].slice.call(arts.children).forEach(function(a){var ok=(!cat||a.dataset.cat===cat)&&(!s||a.dataset.t.indexOf(s)>-1);a.style.display=ok?'':'none';if(ok)c++});none.hidden=c>0}
 chips.forEach(function(ch){ch.addEventListener('click',function(){cat=ch.dataset.cat;chips.forEach(function(x){x.classList.toggle('on',x===ch)});run()})});q.addEventListener('input',run);
 var p=new URLSearchParams(location.search).get('cat');if(p){chips.forEach(function(ch){if(ch.dataset.cat===p){ch.click()}})}}
var y=document.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
var f=document.getElementById('enq');if(!f)return;
var m=document.getElementById('fmsg');
function say(t,ok){m.textContent=t;m.className='fmsg '+(ok?'ok':'err');}
f.addEventListener('submit',function(ev){
 ev.preventDefault();
 var d=new FormData(f);if(d.get('botcheck'))return;
 var name=(d.get('name')||'').trim(),ph=(d.get('phone')||'').replace(/[\s-]/g,'').replace(/^(\+91|91|0)(?=\d{10}$)/,''),em=(d.get('email')||'').trim(),msg=(d.get('message')||'').trim();
 if(name.length<2)return say('Please enter your name.');
 if(!/^[6-9]\d{9}$/.test(ph))return say('Please enter a valid 10-digit Indian mobile number.');
 if(em&&!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em))return say('Please enter a valid email address.');
 if(msg.length<5)return say('Please enter your message.');
 if(/[A-Z]{5}\d{4}[A-Z]/i.test(msg)||/\b\d{12}\b/.test(msg))return say('Please remove PAN or Aadhaar numbers from the message.');
 var cfg=window.SITE_CONFIG||{},svc=d.get('service');
 var btn=f.querySelector('button');
 if(cfg.WEB3FORMS_KEY){
  btn.disabled=true;say('Sending...',true);
  fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},
   body:JSON.stringify({access_key:cfg.WEB3FORMS_KEY,subject:'Website enquiry: '+svc,from_name:"MADIVA ARTHNITI ADVISORS LLP website",name:name,phone:ph,email:em||undefined,service:svc,message:msg})})
  .then(function(r){return r.json()}).then(function(j){btn.disabled=false;if(j.success){f.reset();say('Thank you. Your enquiry has been sent. We will contact you shortly.',true)}else say('Could not send. Please use WhatsApp or call us.')})
  .catch(function(){btn.disabled=false;say('Could not send. Please use WhatsApp or call us.')});
 }else{
  var t='Enquiry from website%0AName: '+encodeURIComponent(name)+'%0AMobile: '+ph+(em?'%0AEmail: '+encodeURIComponent(em):'')+'%0AService: '+encodeURIComponent(svc)+'%0AMessage: '+encodeURIComponent(msg);
  say('Opening WhatsApp with your enquiry. Press Send there to deliver it.',true);
  window.open('https://wa.me/'+(cfg.WHATSAPP||'918961381535')+'?text='+t,'_blank','noopener');
 }
});
})();

;(function(){var s=document.createElement('script');s.src='/assets/stats.js';s.defer=true;document.head.appendChild(s)})();
