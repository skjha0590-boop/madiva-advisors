# -*- coding: utf-8 -*-
"""Unified Corporate Governance, Entity Formation & Regulatory Compliance module page."""
import gst_center as G, it_center as I
import service_config as S
VERIFIED = '14 December 2026'
AR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M8 7h9v9"/></svg>'
EXTRA = """<style>
.cg-card{background:#fff;border:1px solid #E4D9BC;border-radius:16px;overflow:hidden;box-shadow:0 18px 40px rgba(10,24,48,.25);color:#0A1830}
.cg-card .hd{background:#0A1830;padding:20px 22px 18px}.cg-card .hd small{color:#DDB760;font-weight:700;letter-spacing:.06em;font-size:.72rem;text-transform:uppercase}
.cg-card .hd h3{color:#fff;font-size:1.25rem;margin:8px 0 6px;line-height:1.25}.cg-card .hd p{color:#D8DEE9;font-size:.85rem;margin:0 0 10px}
.cg-pill{display:inline-block;background:rgba(40,160,90,.18);color:#47C27F;border-radius:999px;padding:3px 12px;font-size:.75rem;font-weight:700}
.cg-tiles{display:grid;grid-template-columns:1fr 1fr;gap:14px 18px;padding:18px 22px;background:#F6F2E8}
.cg-tiles a{display:block;text-decoration:none;color:#0A1830;padding:6px 0}.cg-tiles svg{width:22px;height:22px;stroke:#B8892B;fill:none;stroke-width:1.6;display:block;margin-bottom:6px}
.cg-tiles b{display:block;font-size:.95rem}.cg-tiles span{font-size:.8rem;color:#4A5568}
.cg-ft{padding:14px 22px 18px;background:#F6F2E8;border-top:1px solid #E4D9BC;font-size:.8rem;color:#4A5568}.cg-ft b{color:#0A1830;font-size:.95rem}
.cg-ft a{color:#0A1830;text-decoration:underline}
.cg-hero2{display:grid;grid-template-columns:1.2fr .9fr;gap:32px;align-items:center}
@media(max-width:860px){.cg-hero2{grid-template-columns:1fr}}
.cg-div{background:#fff;border:1px solid #E4D9BC;border-radius:16px;padding:22px;margin-bottom:18px}
.cg-div h3{margin:0 0 4px;font-size:1.15rem;color:#0A1830}.cg-div .lt{display:inline-block;background:#0A1830;color:#DDB760;border-radius:8px;padding:2px 10px;font-size:.8rem;font-weight:700;margin-right:8px}
.cg-div>p{color:#4A5568;margin:4px 0 14px}
.cg-items{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:8px 18px;list-style:none;margin:0;padding:0}
.cg-items li{border-top:1px solid #EFE7D1;padding:9px 0;display:flex;justify-content:space-between;gap:10px;align-items:baseline;font-size:.94rem}
.cg-items a{font-size:.76rem;color:#8A6720;white-space:nowrap;text-decoration:none;border:1px solid #E4D9BC;border-radius:999px;padding:2px 9px}.cg-items a:hover{background:#0A1830;color:#DDB760;border-color:#0A1830}
.cg-tabs{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}
</style>"""
JS = """<script>(function(){var b=document.querySelectorAll('.cg-tabs .gc-chip'),d=document.querySelectorAll('.cg-div'),q=document.getElementById('cg-q'),n=document.getElementById('cg-none'),cur='all';
function f(){var t=(q.value||'').toLowerCase().trim(),vis=0;[].forEach.call(d,function(x){var shown=0;[].forEach.call(x.querySelectorAll('li'),function(li){var ok=!t||li.textContent.toLowerCase().indexOf(t)>-1;li.style.display=ok?'':'none';if(ok)shown++});var ok=(cur==='all'||x.getAttribute('data-d')===cur)&&shown>0;x.style.display=ok?'':'none';if(ok)vis++});n.style.display=vis?'none':'block'}
[].forEach.call(b,function(x){x.addEventListener('click',function(){cur=x.getAttribute('data-k');[].forEach.call(b,function(y){y.setAttribute('aria-pressed',y===x?'true':'false')});f()})});q.addEventListener('input',f)})();</script>"""

def _lnk(k, e):
    u = S.LINK_URL[k]; ext = k != 'cc'
    return '<a href="%s"%s>%s</a>' % (u, ' target="_blank" rel="noopener noreferrer"' if ext else '', e(S.LINK_LABEL[k]))

def build(e):
    ic = lambda k: '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % G.IC[k]
    tiles = ''.join('<a href="#div-%s"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><b>%s</b><span>%s</span></a>' % (k, G.IC[i], e(t), e(s)) for k, t, i, s in [
        ('A', 'Corporate Structuring', 'scale', 'Company incorporation and restructuring'), ('A', 'LLP Formation', 'user', 'LLP incorporation and governance'),
        ('C', 'ROC and MCA Filings', 'doc', 'Annual and event-based compliance'), ('B', 'Corporate Governance', 'book', 'Company law and statutory records')])
    card = ('<div class="cg-card"><div class="hd"><small>MADIVA ARTHNITI ADVISORS LLP</small><h3>%s</h3><p>Entity Formation &bull; Corporate Law &bull; Statutory Filings &bull; Regulatory Administration</p><span class="cg-pill">Unified Professional Services</span></div>'
            '<div class="cg-tiles">%s</div><div class="cg-ft"><b>Official MCA Resources</b><br>Verified access to company and LLP e-filing, statutory legislation and regulatory resources.<br>Official source: <a href="%s" target="_blank" rel="noopener noreferrer">Ministry of Corporate Affairs</a> &middot; <a href="%s" target="_blank" rel="noopener noreferrer">Company e-Filing</a> &middot; <a href="%s" target="_blank" rel="noopener noreferrer">LLP e-Filing</a></div></div>') % (e(S.SHORT), tiles, S.L['home'], S.L['co'], S.L['llp'])
    hero = ('<section class="gc-hero"><div class="wrap cg-hero2"><div><p class="gc-crumb"><a href="index.html">Home</a> / <a href="services.html">Services</a> / %s</p>'
            '<span class="gc-eye">Unified professional service</span><h1>%s</h1><p class="gc-sub">%s</p>'
            '<div class="gc-stats"><div class="gc-stat"><b>4</b><span>SERVICE DIVISIONS</span></div><div class="gc-stat"><b>%d</b><span>SERVICE AREAS</span></div><div class="gc-stat"><b>%s</b><span>LINKS LAST VERIFIED</span></div></div></div><div>%s</div></div></section>') % (
            e(S.SHORT), e(S.NAME), e(S.SUB), sum(len(d[4]) for d in S.DIVISIONS), VERIFIED, card)
    chips = '<button type="button" class="gc-chip" data-k="all" aria-pressed="true">All divisions</button>' + ''.join(
        '<button type="button" class="gc-chip" data-k="%s" aria-pressed="false">%s. %s</button>' % (d[0], d[0], e(d[1])) for d in S.DIVISIONS)
    divs = ''
    for k, t, icn, intro, items in S.DIVISIONS:
        lis = ''.join('<li><span>%s</span>%s</li>' % (e(n), _lnk(l, e) if l else '') for n, l in items)
        divs += '<article class="cg-div" id="div-%s" data-d="%s"><h3><span class="lt">%s</span>%s</h3><p>%s</p><ul class="cg-items">%s</ul></article>' % (k, k, k, e(t), e(intro), lis)
    off = ''.join('<a class="gc-card" href="%s" target="_blank" rel="noopener noreferrer" aria-label="%s (opens the official website in a new tab)"><span class="gc-ic">%s</span><h3>%s</h3><p>%s</p><span class="gc-foot"><span class="gc-host">mca.gov.in</span><span class="gc-go">Official site %s</span></span></a>' % (
        S.L[k], e(t), ic(i), e(t), e(d), AR) for t, k, i, d in S.OFFICIAL)
    html = ('<div class="gc">' + hero +
      '<section class="gc-sec" id="services"><div class="wrap"><h2 class="gc-h">Service Divisions</h2><p class="gc-lead">One module covering formation, governance, statutory filings and corporate secretarial administration for companies and LLPs. Where an official MCA page exists, a link opens it in a new tab.</p>'
      '<div class="gc-bar"><div class="cg-tabs" role="group" aria-label="Filter divisions">%s</div><input id="cg-q" class="gc-q" type="search" placeholder="Search services" aria-label="Search services" autocomplete="off"></div>%s<p id="cg-none" class="gc-none">No service matches your search.</p></div></section>'
      '<section class="gc-sec alt" id="official"><div class="wrap"><h2 class="gc-h">Official Government Resources</h2><p class="gc-lead">Primary services on the Ministry of Corporate Affairs website. Links last checked on %s. Services marked sign-in need your own MCA21 login.</p>'
      '<div class="gc-legend"><span><span class="gc-badge off">Official source</span> mca.gov.in, not controlled by MADIVA</span><span><span class="gc-badge mad">MADIVA information</span> Our own summary</span></div><div class="gc-grid">%s</div></div></section>'
      '<section class="gc-sec"><div class="wrap"><div class="gc-two"><div><h2 class="gc-h">Related MADIVA services</h2><div class="gc-disc"><span class="gc-badge mad">MADIVA information</span><br><br><a href="company-incorporation.html">Company incorporation</a>, <a href="llp-company-incorporation.html">Company and LLP incorporation</a>, <a href="digital-signature-certificate.html">Digital Signature Certificate</a>, <a href="xbrl-filing.html">XBRL filing</a> and our <a href="services.html#compliance-centre">Compliance Centre</a> calendar, which marks whether each date was read from an official source. Confirm on the MCA portal before filing.</div></div>'
      '<div><h2 class="gc-h">Earlier page addresses</h2><div class="gc-disc">This module replaces the separate pages for %s. Those addresses redirect here.</div></div></div></div></section>'
      '<section class="gc-sec alt"><div class="wrap"><div class="gc-disc"><b>Disclaimer.</b> MADIVA ARTHNITI ADVISORS LLP is a private professional firm and is not part of, or endorsed by, the Ministry of Corporate Affairs. This page lists services and official resources for general information and is not legal advice. Law, forms and due dates change; we confirm current requirements before every filing. Links were checked on %s and lead to Government of India websites we do not control. We do not guarantee approvals, which rest with the authorities. Never share digital signatures, passwords or OTPs with anyone, including this website.</div></div></section></div>') % (
      chips, divs, VERIFIED, off, e(', '.join(S.OLD_NAMES)), VERIFIED)
    return G.CSS + I.EXTRA_CSS + EXTRA + html + JS
