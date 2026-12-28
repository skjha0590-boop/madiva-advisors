# Services ticker shown directly below the homepage hero (homepage only).
CSS = """
.svt{position:relative;overflow:hidden;height:44px;display:flex;align-items:center;background:var(--svt-bg,#0E1F3D);color:#E3CB92;transition:background-color 2.5s ease,color 2.5s ease;border:0;font-family:inherit}
.svt-track{display:flex;flex:none;width:max-content;animation:svt-move 112s linear infinite;will-change:transform}
.svt-grp{display:flex;flex:none;align-items:center}
.svt-i{flex:none;padding:0 26px;font-size:13px;font-weight:600;letter-spacing:.38em;background:linear-gradient(100deg,#C9A24A,#F3E1AA 45%,#D4AE57);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;text-shadow:0 0 14px rgba(221,183,96,.18);text-transform:uppercase;white-space:nowrap;line-height:44px}
.svt-d{flex:none;color:var(--svt-ac,#DDB760);font-size:16px;font-weight:300;opacity:.9;line-height:44px;transition:color 2.5s ease}
.svt:before,.svt:after{content:"";position:absolute;top:0;bottom:0;width:48px;z-index:2;pointer-events:none}
.svt:before{left:0;background:linear-gradient(90deg,var(--svt-bg,#0E1F3D),transparent)}
.svt:after{right:0;background:linear-gradient(270deg,var(--svt-bg,#0E1F3D),transparent)}
@keyframes svt-move{from{transform:translate3d(0,0,0)}to{transform:translate3d(-50%,0,0)}}
@media(max-width:820px){.svt{height:40px}.svt-i{font-size:12px;letter-spacing:.16em;padding:0 18px;line-height:40px;letter-spacing:.28em}.svt-d{line-height:40px}.svt-track{animation-duration:88s}}
@media(max-width:480px){.svt-i{font-size:11px;letter-spacing:.22em;padding:0 12px}.svt-track{animation-duration:72s}}
@media(prefers-reduced-motion:reduce){.svt{height:auto;min-height:40px;padding:8px 14px;justify-content:center}.svt-track{animation:none;width:auto;flex-wrap:wrap;justify-content:center}.svt-grp[aria-hidden=true]{display:none}.svt-grp{flex-wrap:wrap;justify-content:center}.svt-i{line-height:1.8;padding:0 10px}.svt-d{line-height:1.8}.svt:before,.svt:after{display:none}.svt,.svt-d{transition:none}}
"""
ITEMS = ["TAXATION", "FINANCIAL STRATEGY", "REGULATORY AFFAIRS", "CORPORATE GOVERNANCE", "ASSURANCE", "KOLKATA OFFICE", "RANCHI OFFICE", "BENGALURU OFFICE"]
def _grp(hidden):
    one = ''.join('<span class="svt-i">%s</span><span class="svt-d" aria-hidden="true">&bull;</span>' % t for t in ITEMS)
    return '<div class="svt-grp"%s>%s</div>' % (' aria-hidden="true"' if hidden else '', one * 3)
JS = """(function(){var el=document.getElementById('svt');if(!el)return;
function hsl(h,s,l){return 'hsl('+h.toFixed(1)+','+s+'%,'+l+'%)'}
function dayNo(d){var a=new Date(d.getFullYear(),0,0);return Math.floor((d-a)/864e5)}
function apply(){var d=new Date(),n=dayNo(d),h=(n*137.508)%360,s=el.style;
s.setProperty('--svt-bg',hsl(h,42,14));s.setProperty('--svt-ac',hsl(h,62,68));el.setAttribute('data-day',n);}
apply();
function dir(){var c=window.MDV_TICKER,t=el.querySelector('.svt-track');if(t)t.style.animationDirection=(c&&c.dir==='ltr')?'reverse':'normal';}
dir();document.addEventListener('DOMContentLoaded',dir);window.addEventListener('load',dir);
function sched(){var n=new Date(),t=new Date(n.getFullYear(),n.getMonth(),n.getDate()+1,0,0,2)-n;setTimeout(function(){apply();sched()},Math.min(t,2147483000))}
sched();document.addEventListener('visibilitychange',function(){if(!document.hidden)apply()});})();"""
def build():
    return ('<div class="svt" id="svt" role="region" aria-label="MADIVA services"><div class="svt-track">%s%s</div></div><style>%s</style><script>%s</script>' % (_grp(False), _grp(True), CSS, JS))
