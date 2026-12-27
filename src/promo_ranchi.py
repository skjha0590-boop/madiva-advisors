# Announcement popup: proposed Ranchi Regional Office (2027). Homepage only. Same visual style as promo.py.
PIN='<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 21s7-6.2 7-11.5A7 7 0 005 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
def _i(p):
    return '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>'%p
SV=[(_i('<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h6M9 16h4"/>'),'Income Tax &amp; Tax Advisory'),
(_i('<path d="M4 19V5M4 19h16"/><path d="M8 15l3-4 3 2 5-6"/>'),'GST Registration, Returns &amp; Reconciliation'),
(_i('<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/>'),'Accounting &amp; Bookkeeping'),
(_i('<path d="M5 4h14v16H5z"/><path d="M9 9h6M9 13h6M9 17h3"/>'),'TDS/TCS Compliance'),
(_i('<path d="M4 21V9l8-5 8 5v12"/><path d="M9 21v-6h6v6"/>'),'ROC &amp; MCA Compliance'),
(_i('<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 12l3 3 5-6"/>'),'LLP and Company Compliance'),
(_i('<circle cx="12" cy="12" r="8"/><path d="M8.5 12.5l2.5 2.5 4.5-5"/>'),'Audit Coordination &amp; Corporate Advisory')]
def html():
    sv=''.join('<li class="mr-s">%s<span>%s</span></li>'%(i,t) for i,t in SV)
    return ('<div class="mr" id="mdv-ranchi" role="dialog" aria-modal="true" aria-labelledby="mr-h" aria-describedby="mr-d" hidden>'
    '<div class="mr-box" tabindex="-1"><button type="button" class="mr-x" aria-label="Close announcement">&times;</button>'
    '<div class="mr-hd"><img src="assets/logo.png" alt="MADIVA ARTHNITI ADVISORS LLP official logo" width="84" height="84">'
    '<div><p class="mr-br">MADIVA</p><p class="mr-ex">EXPANDING OUR PRESENCE</p>'
    '<h2 id="mr-h">NEW REGIONAL OFFICE &ndash; RANCHI</h2>'
    '<p class="mr-soon"><span>COMING SOON</span><b>|</b><span>2027</span></p></div></div>'
    '<div class="mr-bd"><p class="mr-d" id="mr-d">MADIVA is expanding its professional presence to Ranchi, Jharkhand, to strengthen client support and deliver accessible tax, finance, accounting and corporate compliance services.</p>'
    '<div class="mr-ad">%s<div><h3>PROPOSED REGIONAL OFFICE ADDRESS</h3><address>Saraswati Sishu Mandir Chowk, Near Axis Bank,<br>Lower Chutia, Ranchi &ndash; 834001, Jharkhand.</address></div></div>'
    '<h3 class="mr-sh">SERVICES WE WILL OFFER</h3><ul class="mr-g">%s</ul></div>'
    '<div class="mr-ft"><p>MADIVA &ndash; Your Trusted Partner for Tax, Accounting &amp; Corporate Compliance.</p>'
    '<a class="mr-cta" href="services.html">Explore MADIVA Services</a><a class="mr-cta" href="ranchi-regional-office.html">Meet Our Ranchi Founder</a></div></div></div>'
    '<link rel="stylesheet" href="assets/promo-ranchi.css?v=20261226"><script src="assets/promo-ranchi.js?v=20261226" defer></script>')%(PIN,sv)
CSS=r"""
#mdv-ranchi{position:fixed;inset:0;z-index:99996;display:flex;align-items:center;justify-content:center;padding:18px;box-sizing:border-box;background:rgba(3,8,18,.82);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px);transition:opacity .28s ease}
#mdv-ranchi[hidden]{display:none}
#mdv-ranchi.closing{opacity:0}
.mr-box{position:relative;width:100%;max-width:760px;max-height:calc(100vh - 36px);max-height:calc(100dvh - 36px);overflow:auto;color:#FFFDF8;border:1.5px solid #B8892B;border-radius:14px;outline:0;background:radial-gradient(120% 80% at 100% 0%,rgba(198,161,91,.16),transparent 55%),radial-gradient(90% 70% at 0% 100%,rgba(198,161,91,.10),transparent 60%),linear-gradient(160deg,#0A1830,#0E1F3D 60%,#12284D);box-shadow:0 30px 80px rgba(0,0,0,.55),inset 0 0 0 1px rgba(227,203,146,.18);animation:mrin .5s cubic-bezier(.2,.8,.2,1) both}
@keyframes mrin{from{opacity:0;transform:translateY(16px) scale(.97)}to{opacity:1;transform:none}}
#mdv-ranchi.closing .mr-box{animation:mrout .28s ease forwards}
@keyframes mrout{to{opacity:0;transform:translateY(12px) scale(.97)}}
.mr-x{position:absolute;top:10px;right:10px;z-index:3;width:40px;height:40px;border-radius:50%;border:1.5px solid #F1DEA6;background:linear-gradient(180deg,#E3CB92,#B8892B);color:#0A1830;font-size:26px;line-height:1;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0;box-shadow:0 2px 10px rgba(0,0,0,.4)}
.mr-x:hover,.mr-x:focus-visible{background:#fff}
.mr-x:focus-visible,.mr-cta:focus-visible{outline:3px solid #F1DEA6;outline-offset:2px}
.mr-hd{display:flex;gap:20px;align-items:center;padding:26px 64px 20px 28px;border-bottom:1px solid rgba(198,161,91,.45)}
.mr-hd img{flex:none;border-radius:50%;border:2px solid #C6A15B;background:#fff;box-shadow:0 0 0 4px rgba(198,161,91,.25),0 6px 18px rgba(0,0,0,.4)}
.mr-br{margin:0;color:#C6A15B;font-size:13px;letter-spacing:.3em;font-weight:700}
.mr-ex{margin:6px 0 0;color:#E3CB92;font-size:12.5px;letter-spacing:.2em;font-weight:700}
.mr-hd h2{margin:6px 0 0;font-family:Georgia,"Times New Roman",serif;font-size:25px;line-height:1.2;font-weight:600;color:#FFFDF8;letter-spacing:.06em;text-shadow:0 2px 12px rgba(0,0,0,.35)}
.mr-soon{margin:10px 0 0;display:inline-flex;gap:10px;align-items:center;padding:6px 16px;border-radius:999px;border:1px solid #D4AE62;background:rgba(198,161,91,.14);color:#F1DEA6;font-size:13.5px;font-weight:800;letter-spacing:.18em}
.mr-soon b{color:#C6A15B}
.mr-bd{padding:20px 28px 8px}
.mr-d{margin:0 0 16px;color:#e6eaf3;font-size:15px;line-height:1.6}
.mr-ad{display:flex;gap:14px;align-items:flex-start;padding:14px 16px;background:rgba(255,253,248,.05);border:1px solid rgba(198,161,91,.55);border-radius:10px}
.mr-ad>svg{flex:none;width:26px;height:26px;color:#C6A15B;margin-top:2px}
.mr-ad h3,.mr-sh{margin:0 0 6px;font-size:12px;letter-spacing:.12em;color:#F1DEA6;font-family:inherit}
.mr-sh{margin:18px 0 10px}
.mr-ad address{font-style:normal;color:#fff;font-size:15px;line-height:1.55;font-weight:600}
#mdv-ranchi ul{list-style:none;margin:0;padding:0}
.mr-g{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}
.mr-s{display:flex;gap:10px;align-items:center;padding:10px 12px;background:rgba(255,253,248,.05);border:1px solid rgba(198,161,91,.4);border-radius:8px;font-size:13.5px;line-height:1.35;color:#e6eaf3}
.mr-s svg{flex:none;color:#C6A15B}
.mr-ft{display:flex;gap:16px;align-items:center;justify-content:space-between;flex-wrap:wrap;margin-top:12px;padding:16px 28px 20px;border-top:1px solid rgba(198,161,91,.45)}
.mr-ft p{margin:0;color:#E3CB92;font-size:14px;font-weight:600;flex:1 1 300px}
.mr-cta{display:inline-block;background:linear-gradient(180deg,#D4AE62,#B8892B);color:#0A1830;font-weight:700;font-size:14.5px;text-decoration:none;padding:11px 22px;border-radius:8px;white-space:nowrap}
.mr-cta:hover{background:#E3CB92}
@media(max-width:640px){#mdv-ranchi{padding:10px}.mr-box{max-height:calc(100dvh - 20px)}.mr-hd{flex-direction:column;align-items:flex-start;gap:12px;padding:18px 56px 14px 16px}.mr-hd img{width:60px;height:60px}.mr-hd h2{font-size:20px}.mr-bd{padding:14px 16px 4px}.mr-g{grid-template-columns:1fr}.mr-ft{padding:14px 16px 18px}.mr-cta{width:100%;text-align:center;box-sizing:border-box}}
@media(prefers-reduced-motion:reduce){#mdv-ranchi{transition:none}.mr-box,#mdv-ranchi.closing .mr-box{animation:none}}
@media print{#mdv-ranchi{display:none}}
"""
JS=r"""(function(){'use strict';var P=document.getElementById('mdv-ranchi');if(!P)return;var X=P.querySelector('.mr-x'),last=null,busy=false,K='mdvRanchiSeen2027';
function seen(){try{return sessionStorage.getItem(K)==='1';}catch(e){return false;}}
function mark(){try{sessionStorage.setItem(K,'1');}catch(e){}}
function due(){if(/[?&]ranchi=1/.test(location.search))return true;if(/[?&]nopop=1/.test(location.search)||/type=recovery/.test(location.hash))return false;return !seen();}
function foc(){return [].slice.call(P.querySelectorAll('a[href],button')).filter(function(n){return !n.disabled&&n.offsetParent!==null;});}
function open(){if(!P.hidden)return;mark();last=document.activeElement;P.classList.remove('closing');P.hidden=false;document.documentElement.classList.add('mp-lock');setTimeout(function(){X.focus({preventScroll:true});},60);}
function fin(){P.hidden=true;P.classList.remove('closing');busy=false;document.documentElement.classList.remove('mp-lock');if(last&&last.focus&&document.body.contains(last)){try{last.focus({preventScroll:true});}catch(e){}}}
function close(now){if(P.hidden||busy)return;busy=true;if(now||window.matchMedia('(prefers-reduced-motion: reduce)').matches){fin();return;}P.classList.add('closing');setTimeout(fin,280);}
X.addEventListener('click',function(){close();});
P.addEventListener('mousedown',function(e){if(e.target===P)close();});
P.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(a)close(true);});
document.addEventListener('keydown',function(e){if(P.hidden)return;if(e.key==='Escape'){e.preventDefault();close();return;}
 if(e.key==='Tab'){var f=foc();if(!f.length)return;var a=f[0],z=f[f.length-1];if(e.shiftKey&&(document.activeElement===a||!P.contains(document.activeElement))){e.preventDefault();z.focus();}else if(!e.shiftKey&&(document.activeElement===z||!P.contains(document.activeElement))){e.preventDefault();a.focus();}}});
if(!due())return;
var M=document.getElementById('mdv-promo');
function go(){setTimeout(function(){if(!document.querySelector('.pwa-dlg.show'))open();},350);}
if(M&&!M.hidden){document.addEventListener('mdv-promo-closed',go,{once:true});}else if(M){setTimeout(function(){if(M.hidden)go();else document.addEventListener('mdv-promo-closed',go,{once:true});},900);}else{setTimeout(go,500);}
})();"""
