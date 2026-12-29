"""STAGING ADDITION: 'Latest Updates & Insights' homepage section (additive; no existing block is changed).
- Official regulatory updates: loaded in the browser from assets/news-data.json (only items with status 'Official source').
- MADIVA Insights: the reviewed articles already published on insights.html, rendered at build time.
Nothing is hidden or replaced; the empty-state message appears only when nothing eligible exists."""
import html
def _e(s): return html.escape(str(s if s is not None else ''), quote=True)
CSS = ('<style>#pu{background:#FBF8F1;padding:64px 0}#pu .pu-eb{margin:0 0 10px;font:700 12px/1 system-ui,Segoe UI,Arial,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:#8A6A26}'
 '#pu h2{margin:0 0 12px;color:#0E1F3D}#pu .pu-dv{display:block;width:64px;height:3px;border-radius:3px;background:#B8892B;margin:0 0 22px}'
 '#pu .pu-bar{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;background:#0E1F3D;color:#fff;padding:16px 22px;border-radius:6px;margin:0 0 22px}'
 '#pu .pu-bar a{color:#DDB760;font-weight:600}#pu h3.pu-h{margin:26px 0 12px;color:#0E1F3D;font-size:1.15rem}'
 '#pu .pu-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}'
 '#pu .pu-c{display:block;background:#fff;border:1px solid #E8E1CF;border-left:4px solid #B8892B;border-radius:6px;padding:18px;color:inherit;text-decoration:none;transition:transform .2s,box-shadow .2s}'
 '#pu .pu-c:hover,#pu .pu-c:focus-visible{transform:translateY(-3px);box-shadow:0 12px 26px rgba(16,31,60,.12)}'
 '#pu .pu-t{font-size:11.5px;letter-spacing:1.4px;text-transform:uppercase;color:#8A6A26;font-weight:700}#pu .pu-c h4{margin:6px 0 8px;font-size:1.02rem;line-height:1.3;color:#0E1F3D}'
 '#pu .pu-m{font-size:.84rem;color:#4a5468}#pu .pu-tag{display:inline-block;margin-top:8px;font-size:.74rem;font-weight:700;padding:2px 8px;border-radius:999px;background:#E7F1EA;color:#1a6b3a}'
 '#pu .pu-note{color:#4a5468;font-size:.9rem;margin:14px 0 0}#pu .pu-empty{padding:18px;border:1px dashed #C6A15B;border-radius:6px;background:#fff;color:#4a5468}'
 '@media(max-width:1000px){#pu .pu-g{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:600px){#pu{padding:40px 0}#pu .pu-g{grid-template-columns:1fr}}'
 '@media(prefers-reduced-motion:reduce){#pu .pu-c{transition:none}#pu .pu-c:hover{transform:none}}</style>')
JS = ('<script>(function(){var box=document.getElementById("pu-off");if(!box)return;var M=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];'
 'function esc(s){return String(s==null?"":s).replace(/[&<>"\']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",\'"\':"&quot;","\'":"&#39;"}[c]})}'
 'function dt(i){var s=i.published||i.first_seen;if(!s)return"";var d=new Date(s);if(isNaN(d))return"";var z=new Date(d.getTime()+19800000);return z.getUTCDate()+" "+M[z.getUTCMonth()]+" "+z.getUTCFullYear()}'
 'function ok(i){return i&&i.status==="Official source"&&/^https:\\/\\//.test(i.link||"")}'
 'fetch("assets/news-data.json?v="+Date.now()).then(function(r){return r.json()}).then(function(a){var x=(a||[]).filter(ok).sort(function(p,q){return String(q.published||q.first_seen).localeCompare(String(p.published||p.first_seen))}).slice(0,6);'
 'if(!x.length){return}box.innerHTML=x.map(function(i){return \'<a class="pu-c" href="\'+esc(i.link)+\'" target="_blank" rel="noopener noreferrer"><span class="pu-t">\'+esc(i.category)+\'</span><h4>\'+esc(i.headline)+\'</h4><span class="pu-m">\'+esc(i.authority)+(dt(i)?\' &middot; \'+esc(dt(i)):\'\')+\'</span><br><span class="pu-tag">Official source</span></a>\'}).join("")}).catch(function(){})})();</script>')
def html_section(articles, ins_href='insights.html'):
    cards = ''.join('<a class="pu-c" href="insight-%s.html"><span class="pu-t">%s</span><h4>%s</h4><span class="pu-m">Reviewed 8 Dec 2026 &middot; MADIVA</span></a>' % (_e(a[0]), _e(a[1]), _e(a[2])) for a in articles)
    return (CSS + '<section class="sec" id="pu" aria-labelledby="pu-h"><div class="wrap"><p class="pu-eb">Regulatory intelligence</p><h2 id="pu-h">Latest Updates &amp; Insights</h2><span class="pu-dv" aria-hidden="true"></span>'
      '<div class="pu-bar"><span>Official notifications are read from government and regulator websites and shown with their official link.</span><a href="news.html">Open the full News centre &rarr;</a></div>'
      '<h3 class="pu-h">Latest official updates</h3><div class="pu-g" id="pu-off"><div class="pu-empty">Official updates are loading. If nothing appears, open the <a href="news.html">News centre</a>.</div></div>'
      '<p class="pu-note">Items from news reports and items pending verification are not shown here; they stay in the News centre with their verification status.</p>'
      '<h3 class="pu-h">MADIVA Insights</h3><div class="pu-g">' + cards + '</div>'
      '<p class="pu-note"><a href="%s"><b>View all insights</b></a> &middot; <a href="knowledge.html"><b>Knowledge Centre</b></a> &middot; <a href="schedule-consultation.html"><b>Schedule a consultation</b></a></p>' % ins_href +
      '</div></section>' + JS)
