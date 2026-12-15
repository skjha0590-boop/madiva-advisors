# -*- coding: utf-8 -*-
"""TDS Compliance, Reconciliation & TRACES Intelligence Centre (tds.html)."""
import gst_center as G, it_center as I, corporate_center as CC
import service_config as S
VERIFIED = '14 December 2026'
AR = CC.AR

PT_CSS = '<style>.cg-div.pt{border-left:4px solid #B8892B;transition:transform .2s,box-shadow .2s}.cg-div.pt:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(10,24,48,.14)}.cg-div .pt-ic{width:22px;height:22px;stroke:#B8892B;fill:none;stroke-width:1.6;vertical-align:-4px;margin-right:8px}.cg-items li{flex-wrap:wrap}@media(prefers-reduced-motion:reduce){.cg-div.pt{transition:none}.cg-div.pt:hover{transform:none}}</style>'
def _lnk(k, e):
    ext = k not in S.TL_INTERNAL
    return '<a href="%s"%s>%s</a>' % (S.TL_URL[k], ' target="_blank" rel="noopener noreferrer"' if ext else '', e(S.TL_LABEL[k]))

def build(e):
    ic = lambda k: '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % G.IC[k]
    tiles = ''.join('<a href="#div-%s"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><b>%s</b><span>%s</span></a>' % (k, G.IC[i], e(t), e(s)) for k, t, i, s in [
        ('A', 'TDS Return Compliance', 'doc', 'Quarterly statements and statutory filing'), ('C', 'Tax Credit Reconciliation', 'ret', 'Challan, 26AS and ledger reconciliation'),
        ('C', 'Correction and Default Resolution', 'track', 'Justification reports and correction statements'), ('B', 'TRACES Administration', 'scale', 'Deductor and taxpayer portal resources')])
    card = ('<div class="cg-card"><div class="hd"><small>MADIVA ARTHNITI ADVISORS LLP</small><h3>%s</h3><p>TRACES Administration &middot; Tax Credit Reconciliation &middot; Return Compliance &middot; Correction Management</p><span class="cg-pill">TDS &amp; TCS Professional Services</span></div>'
            '<div class="cg-tiles">%s</div><div class="cg-ft"><b>Official TRACES Portal</b><br>Centralised access to TDS/TCS administration and tax credit resources.<br>Official source: <a href="%s" target="_blank" rel="noopener noreferrer">Access Official TRACES Portal %s</a></div></div>') % (
            e('TDS Compliance & Regulatory Intelligence'), tiles, S.TL['traces'], '&#8599;')
    n = sum(len(d[4]) for d in S.TDS_DIVISIONS)
    hero = ('<section class="gc-hero"><div class="wrap cg-hero2"><div><p class="gc-crumb"><a href="index.html">Home</a> / <a href="services.html">Services</a> / TDS and TRACES</p>'
            '<span class="gc-eye">TDS and TCS</span><h1>%s</h1><p class="gc-sub">%s</p>'
            '<div class="gc-stats"><div class="gc-stat"><b>%d</b><span>SERVICE DIVISIONS</span></div><div class="gc-stat"><b>%d</b><span>SERVICE AREAS</span></div><div class="gc-stat"><b>%s</b><span>LINKS LAST VERIFIED</span></div></div></div><div>%s</div></div></section>') % (
            e(S.TDS_NAME), e(S.TDS_SUB), len(S.TDS_DIVISIONS), n, VERIFIED, card)
    chips = '<button type="button" class="gc-chip" data-k="all" aria-pressed="true">All divisions</button>' + ''.join(
        '<button type="button" class="gc-chip" data-k="%s" aria-pressed="false">%s. %s</button>' % (d[0], d[0], e(d[1])) for d in S.TDS_DIVISIONS)
    divs = ''
    for k, t, icn, intro, items in S.TDS_DIVISIONS:
        lis = ''.join('<li><span>%s</span>%s</li>' % (e(nm), _lnk(l, e) if l else '') for nm, l in items)
        pt = k in ('F', 'G')
        divs += '<article class="cg-div%s" id="div-%s" data-d="%s"><h3><span class="lt">%s</span>%s%s</h3><p>%s</p><ul class="cg-items">%s</ul></article>' % (' pt' if pt else '', k, k, k, ('<svg class="pt-ic" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % G.IC[icn]) if pt else '', e(t), e(intro), lis)
    host = lambda u: u.split('/')[2].replace('www.', '')
    off = ''.join('<a class="gc-card" href="%s" target="_blank" rel="noopener noreferrer" aria-label="%s (opens the official website in a new tab)"><span class="gc-ic">%s</span><h3>%s</h3><p>%s</p><span class="gc-foot"><span class="gc-host">%s</span><span class="gc-go">Official site %s</span></span></a>' % (
        S.TL[k], e(t), ic(i), e(t), e(d), e(host(S.TL[k])), AR) for t, k, i, d in S.TDS_OFFICIAL)
    html = ('<div class="gc">' + hero +
      '<section class="gc-sec" id="services"><div class="wrap"><h2 class="gc-h">Service Divisions</h2><p class="gc-lead">Seven divisions covering return compliance, TRACES administration, reconciliation and correction, regulatory references, grievance resolution, and PAN and TAN management. Where an official page exists, a link opens it in a new tab.</p>'
      '<div class="gc-bar"><div class="cg-tabs" role="group" aria-label="Filter divisions">%s</div><input id="cg-q" class="gc-q" type="search" placeholder="Search services and resources" aria-label="Search services" autocomplete="off"></div>%s<p id="cg-none" class="gc-none">No service matches your search.</p></div></section>'
      '<section class="gc-sec alt" id="official"><div class="wrap"><h2 class="gc-h">Official Government Portals</h2><p class="gc-lead">Government and Government-appointed portals, separate from MADIVA. Links last checked on %s. TRACES, e-Filing and Protean services need your own sign-in where applicable.</p>'
      '<div class="gc-legend"><span><span class="gc-badge off">Official source</span> Income Tax Department, TRACES or Protean, not controlled by MADIVA</span><span><span class="gc-badge mad">MADIVA service</span> Work done by our team</span></div><div class="gc-grid">%s</div></div></section>'
      '<section class="gc-sec"><div class="wrap"><div class="gc-two"><div><h2 class="gc-h">How MADIVA helps</h2><div class="gc-disc"><span class="gc-badge mad">MADIVA service</span><br><br>We prepare and reconcile TDS and TCS statements, check challans, review Form 26AS and AIS data, prepare correction statements and help with defaults. We never ask for TRACES passwords, OTPs or DSC PINs. For PAN and TAN, we prepare and track applications and corrections; the number is issued only by the Income Tax Department through its service providers, and we do not take PAN, Aadhaar or identity documents through this website. Contact us first and we will tell you how to share documents safely. See our <a href="services.html#compliance-centre">Compliance Centre</a> calendar or <a href="contact.html#enquiry">send an enquiry</a>.</div></div>'
      '<div><h2 class="gc-h">Which law applies</h2><div class="gc-disc">The Income-tax Act, 2025 applies from 1 April 2026; the Income-tax Act, 1961 and its Rules govern earlier periods. We identify the correct Act, section, rate and due date for the period concerned and confirm them at source before every filing. Rates, thresholds and due dates are not repeated here.</div></div></div></div></section>'
      '<section class="gc-sec alt"><div class="wrap"><div class="gc-disc"><b>Disclaimer.</b> MADIVA ARTHNITI ADVISORS LLP is a private professional firm and is not part of, or endorsed by, the Income Tax Department, TDS CPC, Protean or UTIITSL. Protean and UTIITSL are private companies that provide PAN and TAN application services, and are not government departments. This page lists services and official resources for general information and is not tax advice. Links were checked on %s and lead to sites we do not control. We do not guarantee credit, refunds or the outcome of any correction request. Never share passwords, OTPs or digital signature PINs with anyone, including this website.</div></div></section></div>') % (
      chips, divs, VERIFIED, off, VERIFIED)
    return G.CSS + I.EXTRA_CSS + CC.EXTRA + PT_CSS + html + CC.JS
