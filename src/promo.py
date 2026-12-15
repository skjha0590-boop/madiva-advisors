# Premium promotional popup (homepage only). Generates HTML + assets/promo.css + assets/promo.js
def _i(p):
    return '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>'%p
IC={
 'tax':_i('<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h6M9 16h4"/>'),
 'bell':_i('<path d="M6 17V11a6 6 0 0112 0v6l1.5 2h-15z"/><path d="M10 21h4"/>'),
 'track':_i('<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 12l3 3 5-6"/>'),
 'corp':_i('<path d="M4 21V9l8-5 8 5v12"/><path d="M9 21v-6h6v6M8 11h.01M12 11h.01M16 11h.01"/>'),
 'gst':_i('<path d="M4 19V5M4 19h16"/><path d="M8 15l3-4 3 2 5-6"/>'),
 'it':_i('<circle cx="12" cy="12" r="8"/><path d="M9 9.5h5a1.5 1.5 0 010 3H10a1.5 1.5 0 000 3h5M12 7v2M12 15.5V17"/>'),
 'tds':_i('<path d="M5 4h14v16H5z"/><path d="M9 9h6M9 13h6M9 17h3"/>'),
}
TOP=[('tax','TAX &amp; GST SERVICES','Income Tax, GST returns, tax planning, reconciliation and advisory.'),
('bell','ASSESSEE COMPLIANCE REMINDERS','Timely reminders for statutory due dates, return filing and tax compliance.'),
('track','EASY COMPLIANCE MANAGEMENT','Simplified compliance tracking, document management and professional assistance.'),
('corp','CORPORATE &amp; BUSINESS SOLUTIONS','ROC, MCA, LLP, company compliance, accounting, audit coordination and business support.')]
REC=[('gst','GST RECONCILIATION &amp; COMPLIANCE',['GSTR-1 vs Books of Accounts','GSTR-3B reconciliation','GSTR-2B vs Purchase Register','ITC reconciliation and mismatch identification','GST return preparation and compliance support']),
('it','INCOME TAX RECONCILIATION',['AIS and TIS reconciliation','Form 26AS verification','TDS credit reconciliation','Books of Accounts vs Income Tax records','Income Tax computation and ITR preparation']),
('tds','TDS/TCS RETURN &amp; RECONCILIATION',['Form 24Q, 26Q and 27Q','TDS/TCS ledger reconciliation','Challan and payment matching','Form 16 and Form 16A support','TDS return preparation and correction support'])]
def html():
    top=''.join('<li class="mp-c">%s<div><h3>%s</h3><p>%s</p></div></li>'%(IC[k],t,d) for k,t,d in TOP)
    rec=''.join('<li class="mp-c mp-r">%s<div><h3>%s</h3><ul>%s</ul></div></li>'%(IC[k],t,''.join('<li>%s</li>'%x for x in L)) for k,t,L in REC)
    return ('<div class="mp" id="mdv-promo" role="dialog" aria-modal="true" aria-labelledby="mp-h" aria-describedby="mp-d" hidden>'
    '<div class="mp-box" tabindex="-1"><button type="button" class="mp-x" aria-label="Close promotional pop-up">&times;</button>'
    '<div class="mp-hd"><img src="assets/logo.png" alt="MADIVA ARTHNITI ADVISORS LLP official logo" width="84" height="84">'
    '<div><p class="mp-br">MADIVA ARTHNITI ADVISORS LLP</p><h2 id="mp-h">ONE PLATFORM. COMPLETE TAX &amp; COMPLIANCE SOLUTIONS.</h2>'
    '<p class="mp-k">YOUR COMPLIANCE. SIMPLIFIED.</p>'
    '<p class="mp-d" id="mp-d">Your professional partner for Income Tax, GST, accounting, statutory compliance and corporate advisory services.</p></div></div>'
    '<div class="mp-bd"><ul class="mp-g4">%s</ul><ul class="mp-g3">%s</ul></div>'
    '<div class="mp-ft"><p>MADIVA &ndash; Your Trusted Partner for Tax, Accounting &amp; Corporate Compliance.</p>'
    '<a class="mp-cta" href="services.html">Explore MADIVA Services</a></div></div></div>'
    '<link rel="stylesheet" href="assets/promo.css?v=20261228"><script src="assets/promo.js?v=20261228" defer></script>')%(top,rec)
CSS=r"""
.mp{position:fixed;inset:0;z-index:99995;display:flex;align-items:center;justify-content:center;padding:18px;box-sizing:border-box;background:rgba(3,8,18,.82);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}
.mp[hidden]{display:none}
.mp-box{position:relative;width:100%;max-width:1040px;max-height:calc(100vh - 36px);max-height:calc(100dvh - 36px);overflow:auto;background:linear-gradient(160deg,#0A1830,#0E1F3D 60%,#12284D);color:#FFFDF8;border:1.5px solid #B8892B;border-radius:14px;box-shadow:0 0 0 4px rgba(184,137,43,.18),0 30px 80px rgba(0,0,0,.6);outline:0;animation:mpin .5s cubic-bezier(.2,.8,.2,1) both}
@keyframes mpin{from{opacity:0;transform:translateY(16px) scale(.97)}to{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){.mp-box{animation:none}}
.mp-x{position:absolute;top:10px;right:10px;z-index:3;width:40px;height:40px;border-radius:50%;border:1.5px solid #B8892B;background:#0A1830;color:#E3CB92;font-size:26px;line-height:1;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0}
.mp-x:hover,.mp-x:focus-visible{background:#B8892B;color:#0A1830}
.mp-x:focus-visible,.mp-cta:focus-visible{outline:3px solid #F1DEA6;outline-offset:2px}
.mp-hd{display:flex;gap:20px;align-items:center;padding:26px 64px 20px 28px;border-bottom:1px solid rgba(198,161,91,.45)}
.mp-hd img{flex:none;border-radius:50%;border:2px solid #C6A15B;background:#fff}
.mp-br{margin:0 0 6px;color:#C6A15B;font-size:12.5px;letter-spacing:.2em;font-weight:700}
.mp-hd h2{margin:0;font-family:Georgia,"Times New Roman",serif;font-size:clamp(20px,2.7vw,30px);line-height:1.2;color:#FFFDF8;letter-spacing:.01em}
.mp-k{margin:8px 0 0;color:#E3CB92;font-size:13px;letter-spacing:.16em;font-weight:700}
.mp-d{margin:6px 0 0;color:#d9dfec;font-size:14.5px;line-height:1.5;max-width:640px}
.mp-bd{padding:20px 28px 6px}
.mp ul{list-style:none;margin:0;padding:0}
.mp-g4,.mp-g3{display:grid;gap:14px}
.mp .mp-g4{grid-template-columns:repeat(4,1fr);margin-bottom:14px}
.mp-g3{grid-template-columns:repeat(3,1fr)}
.mp-c{display:flex;gap:12px;align-items:flex-start;padding:14px;background:rgba(255,253,248,.05);border:1px solid rgba(198,161,91,.5);border-radius:10px}
.mp-c>svg{flex:none;color:#C6A15B;margin-top:2px}
.mp-c h3{margin:0 0 5px;font-size:12.5px;letter-spacing:.07em;color:#E3CB92;line-height:1.3;font-family:inherit}
.mp-c p{margin:0;font-size:13px;line-height:1.45;color:#e6eaf3}
.mp-r ul li{position:relative;padding-left:14px;margin:0 0 3px;font-size:13px;line-height:1.4;color:#e6eaf3}
.mp-r ul li:before{content:"";position:absolute;left:0;top:.55em;width:5px;height:5px;background:#C6A15B;transform:rotate(45deg)}
.mp-ft{display:flex;gap:16px;align-items:center;justify-content:space-between;flex-wrap:wrap;margin-top:14px;padding:16px 28px 20px;border-top:1px solid rgba(198,161,91,.45)}
.mp-ft p{margin:0;color:#E3CB92;font-size:14px;font-weight:600;flex:1 1 320px}
.mp-cta{display:inline-block;background:linear-gradient(180deg,#D4AE62,#B8892B);color:#0A1830;font-weight:700;font-size:14.5px;text-decoration:none;padding:11px 22px;border-radius:8px;white-space:nowrap}
.mp-cta:hover{background:#E3CB92}
html.mp-lock,html.mp-lock body{overflow:hidden}
@media(max-width:900px){.mp-g4{grid-template-columns:repeat(2,1fr)}.mp-g3{grid-template-columns:1fr}}
@media(max-width:560px){.mp{padding:10px}.mp-box{max-height:calc(100dvh - 20px)}.mp-hd{flex-direction:column;align-items:flex-start;gap:12px;padding:18px 56px 14px 16px}.mp-hd img{width:60px;height:60px}.mp-bd{padding:14px 16px 4px}.mp-g4{grid-template-columns:1fr}.mp-ft{padding:14px 16px 18px}.mp-cta{width:100%;text-align:center;box-sizing:border-box}}
@media print{.mp{display:none}}
"""
JS=r"""(function(){'use strict';var P=document.getElementById('mdv-promo');if(!P)return;var X=P.querySelector('.mp-x'),B=P.querySelector('.mp-box'),KEY='mdv_promo_seen',DAYS=7,last=null;
function ls(v){try{if(v===undefined)return localStorage.getItem(KEY);localStorage.setItem(KEY,v);}catch(e){return null;}}
function ss(v){try{if(v===undefined)return sessionStorage.getItem(KEY);sessionStorage.setItem(KEY,v);}catch(e){return null;}}
function due(){if(/[?&]promo=1/.test(location.search))return true;if(/[?&]nopop=1/.test(location.search)||location.hash)return false;if(ss())return false;var t=parseInt(ls(),10);return !(t&&Date.now()-t<DAYS*864e5);}
function foc(){return [].slice.call(P.querySelectorAll('a[href],button')).filter(function(n){return !n.disabled&&n.offsetParent!==null;});}
function open(){if(!P.hidden)return;last=document.activeElement;P.hidden=false;P.classList.add('open');document.documentElement.classList.add('mp-lock');ls(String(Date.now()));ss('1');setTimeout(function(){X.focus({preventScroll:true});},40);}
function close(){if(P.hidden)return;P.hidden=true;P.classList.remove('open');document.documentElement.classList.remove('mp-lock');try{document.dispatchEvent(new Event('mdv-promo-closed'));}catch(e){}if(last&&last.focus&&document.body.contains(last)){try{last.focus({preventScroll:true});}catch(e){}}}
X.addEventListener('click',close);
P.addEventListener('mousedown',function(e){if(e.target===P)close();});
P.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(a)close();});
document.addEventListener('keydown',function(e){if(P.hidden)return;if(e.key==='Escape'){e.preventDefault();close();return;}
 if(e.key==='Tab'){var f=foc();if(!f.length)return;var a=f[0],z=f[f.length-1];if(e.shiftKey&&(document.activeElement===a||!P.contains(document.activeElement))){e.preventDefault();z.focus();}else if(!e.shiftKey&&(document.activeElement===z||!P.contains(document.activeElement))){e.preventDefault();a.focus();}}});
if(due()){setTimeout(function(){if(!document.querySelector('.pwa-dlg.show'))open();},700);}
})();"""
