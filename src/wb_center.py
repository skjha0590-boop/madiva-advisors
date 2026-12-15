# -*- coding: utf-8 -*-
"""West Bengal Taxation & State Revenue Compliance (west-bengal-taxation.html)."""
import gst_center as G, it_center as I, corporate_center as CC
import service_config as S
VERIFIED = '14 December 2026'
AR = CC.AR

def _lnk(k, e):
    ext = k not in S.WL_INT
    u = S.WL[k]
    return '<a href="%s"%s>%s</a>' % (u, ' target="_blank" rel="noopener noreferrer"' if ext else '', e(S.WL_LABEL[k]))

JS = """<script>(function(){var tabs=document.querySelectorAll('.wb-tab'),panes=document.querySelectorAll('.wb-pane'),chips=document.querySelectorAll('.cg-tabs .gc-chip'),q=document.getElementById('wb-q'),none=document.getElementById('wb-none'),cur='all',pane='svc';
function f(){var t=(q.value||'').toLowerCase().trim(),vis=0;
[].forEach.call(document.querySelectorAll('#wb-p-svc .cg-div'),function(x){var s=0;[].forEach.call(x.querySelectorAll('li'),function(li){var ok=!t||li.textContent.toLowerCase().indexOf(t)>-1;li.style.display=ok?'':'none';if(ok)s++});var ok=(cur==='all'||x.getAttribute('data-d')===cur)&&s>0;x.style.display=ok?'':'none';if(pane==='svc'&&ok)vis++});
[].forEach.call(document.querySelectorAll('#wb-p-off [data-s]'),function(x){var ok=!t||x.textContent.toLowerCase().indexOf(t)>-1;x.style.display=ok?'':'none';if(pane==='off'&&ok)vis++});
none.style.display=vis?'none':'block'}
[].forEach.call(tabs,function(b){b.addEventListener('click',function(){pane=b.getAttribute('data-p');[].forEach.call(tabs,function(y){y.setAttribute('aria-selected',y===b?'true':'false')});[].forEach.call(panes,function(p){p.hidden=p.id!=='wb-p-'+pane});f()})});
[].forEach.call(chips,function(x){x.addEventListener('click',function(){cur=x.getAttribute('data-k');[].forEach.call(chips,function(y){y.setAttribute('aria-pressed',y===x?'true':'false')});f()})});
q.addEventListener('input',f);[].forEach.call(document.querySelectorAll('a[href="#official"]'),function(a){a.addEventListener('click',function(ev){ev.preventDefault();document.getElementById('official').click();document.getElementById('services').scrollIntoView()})});if(location.hash==='#official')document.getElementById('official').click()})();</script>"""
EXTRA = """<style>
.wb-tabs{display:flex;gap:6px;border-bottom:2px solid #E4D9BC;margin:0 0 18px}
.wb-tab{background:none;border:0;padding:12px 22px;font:inherit;font-weight:700;color:#4A5568;cursor:pointer;border-bottom:3px solid transparent;margin-bottom:-2px}
.wb-tab[aria-selected=true]{color:#0A1830;border-bottom-color:#B8892B}
.cg-items li{flex-wrap:wrap}.wb-tab{padding:12px 16px}.wb-leg{display:inline-block;background:#FFF4D6;color:#7A5A12;border:1px solid #E7CF8E;border-radius:999px;padding:1px 8px;font-size:.7rem;font-weight:700;margin-left:6px;white-space:nowrap}
.wb-dir{list-style:none;margin:0 0 26px;padding:0;background:#fff;border:1px solid #E4D9BC;border-radius:16px}
.wb-dir li{padding:13px 20px;border-top:1px solid #EFE7D1;display:flex;justify-content:space-between;gap:14px;align-items:baseline;flex-wrap:wrap}
.wb-dir li:first-child{border-top:0}.wb-dir small{display:block;color:#4A5568;font-size:.82rem}
.wb-dir a{font-size:.78rem;color:#8A6720;white-space:nowrap;text-decoration:none;border:1px solid #E4D9BC;border-radius:999px;padding:3px 11px}.wb-dir a:hover{background:#0A1830;color:#DDB760}
</style>"""

def build(e):
    ic = lambda k: '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % G.IC[k]
    tiles = ''.join('<a href="#div-%s"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><b>%s</b><span>%s</span></a>' % (k, G.IC[i], e(t), e(s)) for k, t, i, s in [
        ('A', 'Professional Tax', 'scale', 'Enrolment, deduction, payment and return'), ('B', 'State GST', 'ret', 'SGST compliance and State notifications'),
        ('C', 'Legacy Commercial Taxes', 'book', 'VAT, CST and related legacy matters'), ('D', 'Government Revenue', 'pay', 'GRIPS payments and challans')])
    card = ('<div class="cg-card"><div class="hd"><small>MADIVA ARTHNITI ADVISORS LLP</small><h3>%s</h3><p>Professional Tax &middot; State GST &middot; Commercial Taxes &middot; Government Revenue</p><span class="cg-pill">State Tax Professional Services</span></div>'
            '<div class="cg-tiles">%s</div><div class="cg-ft"><b>Official West Bengal Government Resources</b><br>Quick access to State tax and revenue portals.<br>Official source: <a href="#official">View Official Resources %s</a></div></div>') % (e('West Bengal State Tax Regulatory Intelligence'), tiles, '&#8595;')
    n = sum(len(d[4]) for d in S.WB_DIVISIONS)
    hero = ('<section class="gc-hero"><div class="wrap cg-hero2"><div><p class="gc-crumb"><a href="index.html">Home</a> / <a href="services.html">Services</a> / West Bengal Taxation</p>'
            '<span class="gc-eye">State taxation</span><h1>%s</h1><p class="gc-sub">%s.</p>'
            '<div class="gc-stats"><div class="gc-stat"><b>4</b><span>SERVICE DIVISIONS</span></div><div class="gc-stat"><b>%d</b><span>SERVICE AREAS</span></div><div class="gc-stat"><b>%s</b><span>LINKS LAST CHECKED</span></div></div></div><div>%s</div></div></section>') % (
            e(S.WB_NAME.upper().replace('&', '&')) if False else e(S.WB_NAME), e(S.WB_SUB), n, VERIFIED, card)
    chips = '<button type="button" class="gc-chip" data-k="all" aria-pressed="true">All divisions</button>' + ''.join(
        '<button type="button" class="gc-chip" data-k="%s" aria-pressed="false">%s. %s</button>' % (d[0], d[0], e(d[1])) for d in S.WB_DIVISIONS)
    divs = ''
    for k, t, icn, intro, items in S.WB_DIVISIONS:
        lis = ''.join('<li><span>%s%s</span>%s</li>' % (e(nm), '<span class="wb-leg">Legacy / limited applicability</span>' if lg else '', _lnk(l, e) if l else '') for nm, l, lg in items)
        divs += '<article class="cg-div" id="div-%s" data-d="%s"><h3><span class="lt">%s</span>%s</h3><p>%s</p><ul class="cg-items">%s</ul></article>' % (k, k, k, e(t), e(intro), lis)
    law = ''.join('<li data-s><span>%s<small>%s</small></span><a href="%s" target="_blank" rel="noopener noreferrer">Open official site</a></li>' % (e(t), e(d), S.WL[k]) for t, k, d in S.WB_LAW)
    host = lambda u: u.split('/')[2].replace('www.', '')
    off = ''.join('<a data-s class="gc-card" href="%s" target="_blank" rel="noopener noreferrer" aria-label="%s (opens the official website in a new tab)"><span class="gc-ic">%s</span><h3>%s</h3><p>%s</p><span class="gc-foot"><span class="gc-host">%s</span><span class="gc-go">Official site %s</span></span></a>' % (
        S.WL[k], e(t), ic(i), e(t), e(d), e(host(S.WL[k])), AR) for t, k, i, d in S.WB_OFFICIAL)
    html = ('<div class="gc">' + hero +
      '<section class="gc-sec" id="services"><div class="wrap"><div class="wb-tabs" role="tablist" aria-label="West Bengal section"><button class="wb-tab" role="tab" data-p="svc" aria-selected="true">Tax Services</button><button class="wb-tab" role="tab" data-p="off" aria-selected="false" id="official">Official Resources</button></div>'
      '<div class="gc-bar"><input id="wb-q" class="gc-q" type="search" placeholder="Search services, Acts, notifications and portals" aria-label="Search" autocomplete="off"></div>'
      '<div class="wb-pane" id="wb-p-svc"><p class="gc-lead">State-level taxes are kept separate from Central taxes. Where an official page exists, a link opens it in a new tab.</p><div class="cg-tabs" role="group" aria-label="Filter divisions">%s</div>%s</div>'
      '<div class="wb-pane" id="wb-p-off" hidden><h2 class="gc-h">Acts, Rules, Notifications and Circulars</h2><p class="gc-lead">Links go to official West Bengal Government websites. Where a law has no direct page that we could confirm, the link opens the department website, where you can look it up.</p><ul class="wb-dir">%s</ul>'
      '<h2 class="gc-h">Official West Bengal Government Resources</h2><p class="gc-lead">Government sites, separate from MADIVA. Links last checked on %s.</p>'
      '<div class="gc-legend"><span><span class="gc-badge off">Official source</span> West Bengal Government, not controlled by MADIVA</span></div><div class="gc-grid">%s</div></div>'
      '<p id="wb-none" class="gc-none">No result matches your search.</p></div></section>'
      '<section class="gc-sec alt"><div class="wrap"><div class="gc-two"><div><h2 class="gc-h">How MADIVA helps</h2><div class="gc-disc"><span class="gc-badge mad">MADIVA service</span><br><br>We help with professional tax enrolment and returns, State GST work, review of legacy commercial tax matters and GRIPS payment records. Central GST work is on our <a href="gst-consultancy.html">GST page</a>. Track dates in the <a href="services.html#compliance-centre">Compliance Centre</a> or <a href="contact.html#enquiry">send an enquiry</a>.</div></div>'
      '<div><h2 class="gc-h">Current and legacy laws</h2><div class="gc-disc">West Bengal GST and the State professional tax are current levies. VAT, CST and entry tax are shown as legacy, because they apply only to particular periods, goods or pending matters. We confirm which law applies to your facts and period, and rates, thresholds and due dates are checked at source for each filing. They are not repeated here.</div></div></div></div></section>'
      '<section class="gc-sec"><div class="wrap"><div class="gc-disc"><b>Disclaimer.</b> MADIVA ARTHNITI ADVISORS LLP is a private professional firm and is not part of, or endorsed by, the Government of West Bengal or any of its departments. This page is for general information and is not tax advice. Links were checked on %s and lead to sites we do not control; a site may be slow or unavailable at times. Never share passwords, OTPs or digital signature PINs with anyone, including this website.</div></div></section></div>') % (
      chips, divs, law, VERIFIED, off, VERIFIED)
    return G.CSS + I.EXTRA_CSS + CC.EXTRA + EXTRA + html + JS
