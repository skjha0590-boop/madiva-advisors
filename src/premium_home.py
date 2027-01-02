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
 '#pu .pu-dl{display:grid;grid-template-columns:2fr 1fr;gap:16px;margin:0 0 8px}#pu .pu-q{background:#0E1F3D;color:#fff;border-radius:6px;padding:18px;border-left:4px solid #B8892B}#pu .pu-q .pu-t{color:#DDB760}#pu .pu-q p{margin:8px 0 0;font-size:1.05rem;line-height:1.45}@media(max-width:800px){#pu .pu-dl{grid-template-columns:1fr}}'
 '@media(max-width:1000px){#pu .pu-g{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:600px){#pu{padding:40px 0}#pu .pu-g{grid-template-columns:1fr}}'
 '@media(prefers-reduced-motion:reduce){#pu .pu-c{transition:none}#pu .pu-c:hover{transform:none}}</style>')
JS = ('<script>(function(){var box=document.getElementById("pu-off");if(!box)return;var M=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];'
 'function esc(s){return String(s==null?"":s).replace(/[&<>"\']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",\'"\':"&quot;","\'":"&#39;"}[c]})}'
 'function dt(i){var s=i.published||i.first_seen;if(!s)return"";var d=new Date(s);if(isNaN(d))return"";var z=new Date(d.getTime()+19800000);return z.getUTCDate()+" "+M[z.getUTCMonth()]+" "+z.getUTCFullYear()}'
 'function rk(i){if(i.source_id==="sebi"||/sebi|securities and exchange/i.test(i.authority||""))return 2;return /^(GST|Income Tax|TDS \\/ TCS|MCA \\/ ROC|LLP|Labour)$/.test(i.category)?0:(i.category==="Other regulatory"?2:1)}'
 'function ok(i){return i&&i.status==="Official source"&&/^https:\\/\\//.test(i.link||"")}'
 'fetch("assets/news-data.json?v="+Date.now()).then(function(r){return r.json()}).then(function(a){var x=(a||[]).filter(ok).sort(function(p,q){var rp=rk(p),rq=rk(q);if(rp!==rq)return rp-rq;return String(q.published||q.first_seen).localeCompare(String(p.published||p.first_seen))}).slice(0,6);'
 'if(!x.length){return}box.innerHTML=x.map(function(i){return \'<a class="pu-c" href="\'+esc(i.link)+\'" target="_blank" rel="noopener noreferrer"><span class="pu-t">\'+esc(i.category)+\'</span><h4>\'+esc(i.headline)+\'</h4><span class="pu-m">\'+esc(i.authority)+(dt(i)?\' &middot; \'+esc(dt(i)):\'\')+\'</span><br><span class="pu-tag">Official source</span></a>\'}).join("")}).catch(function(){})})();</script>')
MSGS=["Small steps, taken every day, build a firm foundation.", "A well-kept record today saves hours of searching tomorrow.", "Clarity in your numbers brings confidence to your decisions.", "Plan the month early and the deadlines stay calm.", "Good habits in the books create good days at the bank.", "Steady progress beats a last-minute rush.", "Organised documents are the quiet strength of any business.", "Review what went well, improve what did not, and begin again.", "Every reconciled entry is one less worry.", "A clear plan turns a crowded week into a manageable one.", "Patience and preparation make a strong year-end.", "Measure what matters and the business shows you where to grow.", "Start the day with one priority and finish it well.", "A tidy process today is a smoother filing tomorrow."]
def html_section(articles, ins_href='insights.html'):
    import json
    cards = ''.join('<a class="pu-c" href="insight-%s.html"><span class="pu-t">%s</span><h4>%s</h4><span class="pu-m">Reviewed 8 Dec 2026 &middot; MADIVA</span></a>' % (_e(a[0]), _e(a[1]), _e(a[2])) for a in articles)
    daily = ('<div class="pu-dl"><a class="pu-c" id="pu-fa" href="insight-%s.html"><span class="pu-t">Featured insight</span><h4>%s</h4><span class="pu-m">From MADIVA Insights, reviewed 8 Dec 2026</span></a>'
             '<div class="pu-q" id="pu-mq"><span class="pu-t">Thought for the day</span><p>%s</p></div></div>') % (_e(articles[0][0]), _e(articles[0][2]), _e(MSGS[0]))
    rot = ('<script>(function(){var d=Math.floor(Date.now()/864e5),M=%s,A=%s,q=document.querySelector("#pu-mq p"),a=document.getElementById("pu-fa");'
           'if(q)q.textContent=M[d%%M.length];if(a){var x=A[d%%A.length];a.href=x[0];a.querySelector("h4").textContent=x[1]}})();</script>') % (
           json.dumps(MSGS), json.dumps([['insight-%s.html' % a[0], a[2]] for a in articles]))
    return (CSS + '<section class="sec" id="pu" aria-labelledby="pu-h"><div class="wrap"><p class="pu-eb">Regulatory intelligence</p><h2 id="pu-h">Latest Updates &amp; Insights</h2><span class="pu-dv" aria-hidden="true"></span>'
      '<div class="pu-bar"><span>Official notifications are read from government and regulator websites and shown with their official link.</span><a href="news.html">Open the full News centre &rarr;</a></div>'
      + daily +
      '<h3 class="pu-h">Latest official updates</h3><div class="pu-g" id="pu-off"><div class="pu-empty">Official updates are loading. If nothing appears, open the <a href="news.html">News centre</a>.</div></div>'
      '<p class="pu-note">Items from news reports and items pending verification are not shown here; they stay in the News centre with their verification status.</p>'
      '<h3 class="pu-h">MADIVA Insights</h3><div class="pu-g">' + cards + '</div>'
      '<p class="pu-note"><a href="%s"><b>View all insights</b></a> &middot; <a href="knowledge.html"><b>Knowledge Centre</b></a> &middot; <a href="schedule-consultation.html"><b>Schedule a consultation</b></a> &middot; <a href="careers.html"><b>Careers</b></a></p>' % ins_href +
      '</div></section>' + JS + rot)


SERVICES = [
 ('GST Advisory &amp; Compliance','Registration, return filing, reconciliation, notices and annual returns.','gst-consultancy.html'),
 ('Income Tax','Return filing, computation, tax planning and notice support.','income-tax.html'),
 ('TDS &amp; TCS','Deduction, deposit, return preparation and reconciliation.','tds.html'),
 ('Accounting &amp; Bookkeeping','Structured books, month-end close and management reporting.','accounting-bookkeeping.html'),
 ('Audit &amp; Assurance Support','Audit support, documentation and coordination with appointed auditors.','audit-support.html'),
 ('ROC &amp; MCA Compliance','Annual filings, director compliance and corporate governance.','roc-mca-compliance.html'),
 ('LLP Compliance','LLP incorporation, annual filings and changes in partners.','llp-company-incorporation.html'),
 ('Corporate Advisory','Business advisory, project reports and bank-loan financials.','business-advisory.html'),
 ('Financial Reporting','Financial statements, notes and management information.','audit-financial-reporting.html'),
 ('Business Registration','GST, MSME / Udyam, Startup India, DSC, LEI and more.','company-incorporation.html'),
]
SVC_CSS = ('<style>#ps{background:#fff;padding:56px 0}#ps h2{margin:0 0 12px;color:#0E1F3D}#ps .pu-dv{display:block;width:64px;height:3px;border-radius:3px;background:#B8892B;margin:0 0 8px}'
 '#ps .ps-s{color:#4a5468;margin:0 0 22px}#ps .ps-g{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px}'
 '#ps .ps-c{display:block;background:#fff;border:1px solid #E8E1CF;border-top:3px solid #B8892B;border-radius:6px;padding:16px;color:inherit;text-decoration:none;transition:transform .2s,box-shadow .2s}'
 '#ps .ps-c:hover,#ps .ps-c:focus-visible{transform:translateY(-3px);box-shadow:0 12px 26px rgba(16,31,60,.12)}#ps .ps-n{font-size:11.5px;letter-spacing:1.4px;color:#8A6A26;font-weight:700}'
 '#ps .ps-c h3{margin:6px 0;font-size:1.02rem;line-height:1.3;color:#0E1F3D}#ps .ps-c p{margin:0 0 8px;font-size:.88rem;color:#4a5468}#ps .ps-l{font-size:.85rem;font-weight:700;color:#0E1F3D}'
 '@media(max-width:1100px){#ps .ps-g{grid-template-columns:repeat(3,minmax(0,1fr))}}@media(max-width:700px){#ps .ps-g{grid-template-columns:1fr 1fr}}@media(max-width:480px){#ps .ps-g{grid-template-columns:1fr}}'
 '@media(prefers-reduced-motion:reduce){#ps .ps-c{transition:none}#ps .ps-c:hover{transform:none}}</style>')
def services_section():
    cards = ''.join('<a class="ps-c" href="%s"><span class="ps-n">%02d</span><h3>%s</h3><p>%s</p><span class="ps-l">Learn more &rarr;</span></a>' % (h, i + 1, t, d) for i, (t, d, h) in enumerate(SERVICES))
    return SVC_CSS + '<section class="sec" id="ps" aria-labelledby="ps-h"><div class="wrap"><h2 id="ps-h">Our Professional Services</h2><span class="pu-dv" aria-hidden="true"></span><p class="ps-s">Dedicated advisory across tax, accounting, audit support and corporate compliance.</p><div class="ps-g">' + cards + '</div></div></section>'


# ---- Premium hero (approved by Sumit, 29 Dec 2026). ADDITIVE: inserted above the existing tagline strip; nothing is removed.
HERO_CSS = ('<style>.phx{background:linear-gradient(135deg,#0A1830,#0E1F3D);border-top:3px solid #C6A15B;padding:clamp(36px,6vw,72px) clamp(16px,4vw,48px)}'
 '.phx-in{max-width:1160px;margin:0 auto;display:grid;grid-template-columns:1.35fr .65fr;gap:32px;align-items:center}'
 '.phx-k{color:#E3CB92;font:600 12px/1.4 Arial,sans-serif;letter-spacing:.3em;margin:0 0 16px}'
 '.phx-h{margin:0;color:#fff;font:700 clamp(30px,4.6vw,52px)/1.12 "Playfair Display",Georgia,serif}.phx-h em{display:block;font-style:normal;color:#E3CB92}'
 '.phx-s{margin:18px 0 0;max-width:560px;color:#D8E0EC;font:clamp(15px,1.6vw,18px)/1.65 Arial,sans-serif}'
 '.phx-b{display:flex;flex-wrap:wrap;gap:14px;margin-top:26px}.phx-b a{padding:13px 26px;border-radius:4px;font:700 14px Arial,sans-serif;text-decoration:none;text-align:center}'
 '.phx-b .p{background:linear-gradient(135deg,#C6A15B,#E3CB92);color:#0A1830}.phx-b .g{border:1px solid #E3CB92;color:#E3CB92}'
 '.phx-l{text-align:center}.phx-l img{display:block;margin:0 auto;width:min(240px,60%);aspect-ratio:1;border-radius:50%;box-shadow:0 0 0 6px rgba(198,161,91,.35)}.phx-l p{margin:16px 0 0;color:#E3CB92;font:600 12px Arial,sans-serif;letter-spacing:.25em}'
 '@media(max-width:760px){.phx-in{grid-template-columns:1fr;text-align:center}.phx-s{margin-left:auto;margin-right:auto}.phx-b{justify-content:center}.phx-b a{width:100%;max-width:300px}.phx-l{order:-1}.phx-l img{width:130px}}</style>')
def hero_section():
    return (HERO_CSS + '<section class="phx" id="phx" aria-label="MADIVA introduction"><div class="phx-in"><div>'
      '<p class="phx-k">TAX &middot; ACCOUNTS &middot; COMPLIANCE</p>'
      '<p class="phx-h">Strategic Tax, Financial &amp; <em>Corporate Advisory</em></p>'
      '<p class="phx-s">Empowering Businesses Through Professional Excellence, Regulatory Intelligence and Financial Clarity.</p>'
      '<div class="phx-b"><a class="p" href="#ps">Explore Our Services</a><a class="g" href="schedule-consultation.html">Schedule a Consultation</a></div></div>'
      '<div class="phx-l"><img src="assets/logo.png" alt="MADIVA logo" width="240" height="240"><p>KOLKATA &middot; BENGALURU &middot; RANCHI</p></div></div></section>')
