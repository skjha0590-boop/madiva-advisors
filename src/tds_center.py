# -*- coding: utf-8 -*-
"""TDS Compliance, Reconciliation & TRACES Intelligence Centre (tds.html)."""
import gst_center as G, it_center as I, corporate_center as CC
import service_config as S
VERIFIED = '14 December 2026'
AR = CC.AR

def _lnk(k, e):
    ext = k not in ('cc', 'ct')
    return '<a href="%s"%s>%s</a>' % (S.TL_URL[k], ' target="_blank" rel="noopener noreferrer"' if ext else '', e(S.TL_LABEL[k]))

def build(e):
    ic = lambda k: '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % G.IC[k]
    tiles = ''.join('<a href="#div-%s"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><b>%s</b><span>%s</span></a>' % (k, G.IC[i], e(t), e(s)) for k, t, i, s in [
        ('A', 'TDS Return Compliance', 'doc', 'Quarterly statements and statutory filing'), ('C', 'Tax Credit Reconciliation', 'ret', 'Challan, 26AS and ledger reconciliation'),
        ('C', 'Correction and Default Resolution', 'track', 'Justification reports and correction statements'), ('B', 'TRACES Administration', 'scale', 'Deductor and taxpayer portal resources')])
    card = ('<div class="cg-card"><div class="hd"><small>MADIVA ARTHNITI ADVISORS LLP</small><h3>%s</h3><p>TRACES Administration &middot; Tax Credit Reconciliation &middot; Return Compliance &middot; Correction Management</p></div>'
            '<div class="cg-tiles">%s</div><div class="cg-ft"><b>Official TRACES Portal</b> <span class="cg-pill" style="float:right">Government Resource</span><br>Centralised access to TDS/TCS administration and tax credit resources.<br><a href="%s" target="_blank" rel="noopener noreferrer">Access Official TRACES Portal %s</a></div></div>') % (
            e('TDS Compliance & Regulatory Intelligence'), tiles, S.TL['traces'], '&#8599;')
    n = sum(len(d[4]) for d in S.TDS_DIVISIONS)
    hero = ('<section class="gc-hero"><div class="wrap cg-hero2"><div><p class="gc-crumb"><a href="index.html">Home</a> / <a href="services.html">Services</a> / TDS and TRACES</p>'
            '<span class="gc-eye">TDS and TCS</span><h1>%s</h1><p class="gc-sub">%s</p>'
            '<div class="gc-stats"><div class="gc-stat"><b>5</b><span>SERVICE DIVISIONS</span></div><div class="gc-stat"><b>%d</b><span>SERVICE AREAS</span></div><div class="gc-stat"><b>%s</b><span>LINKS LAST VERIFIED</span></div></div></div><div>%s</div></div></section>') % (
            e(S.TDS_NAME), e(S.TDS_SUB), n, VERIFIED, card)
    chips = '<button type="button" class="gc-chip" data-k="all" aria-pressed="true">All divisions</button>' + ''.join(
        '<button type="button" class="gc-chip" data-k="%s" aria-pressed="false">%s. %s</button>' % (d[0], d[0], e(d[1])) for d in S.TDS_DIVISIONS)
    divs = ''
    for k, t, icn, intro, items in S.TDS_DIVISIONS:
        lis = ''.join('<li><span>%s</span>%s</li>' % (e(nm), _lnk(l, e) if l else '') for nm, l in items)
        divs += '<article class="cg-div" id="div-%s" data-d="%s"><h3><span class="lt">%s</span>%s</h3><p>%s</p><ul class="cg-items">%s</ul></article>' % (k, k, k, e(t), e(intro), lis)
    host = lambda u: u.split('/')[2].replace('www.', '')
    off = ''.join('<a class="gc-card" href="%s" target="_blank" rel="noopener noreferrer" aria-label="%s (opens the official website in a new tab)"><span class="gc-ic">%s</span><h3>%s</h3><p>%s</p><span class="gc-foot"><span class="gc-host">%s</span><span class="gc-go">Official site %s</span></span></a>' % (
        S.TL[k], e(t), ic(i), e(t), e(d), e(host(S.TL[k])), AR) for t, k, i, d in S.TDS_OFFICIAL)
    html = ('<div class="gc">' + hero +
      '<section class="gc-sec" id="services"><div class="wrap"><h2 class="gc-h">Service Divisions</h2><p class="gc-lead">Five divisions covering return compliance, TRACES administration, reconciliation and correction, regulatory references and grievance resolution. Where an official page exists, a link opens it in a new tab.</p>'
      '<div class="gc-bar"><div class="cg-tabs" role="group" aria-label="Filter divisions">%s</div><input id="cg-q" class="gc-q" type="search" placeholder="Search services and resources" aria-label="Search services" autocomplete="off"></div>%s<p id="cg-none" class="gc-none">No service matches your search.</p></div></section>'
      '<section class="gc-sec alt" id="official"><div class="wrap"><h2 class="gc-h">Official Government Portals</h2><p class="gc-lead">Government and Government-appointed portals, separate from MADIVA. Links last checked on %s. TRACES, e-Filing and Protean services need your own sign-in where applicable.</p>'
      '<div class="gc-legend"><span><span class="gc-badge off">Official source</span> Income Tax Department, TRACES or Protean, not controlled by MADIVA</span><span><span class="gc-badge mad">MADIVA service</span> Work done by our team</span></div><div class="gc-grid">%s</div></div></section>'
      '<section class="gc-sec"><div class="wrap"><div class="gc-two"><div><h2 class="gc-h">How MADIVA helps</h2><div class="gc-disc"><span class="gc-badge mad">MADIVA service</span><br><br>We prepare and reconcile TDS and TCS statements, check challans, review Form 26AS and AIS data, prepare correction statements and help with defaults. We never ask for TRACES passwords, OTPs or DSC PINs. See our <a href="services.html#compliance-centre">Compliance Centre</a> calendar or <a href="contact.html#enquiry">send an enquiry</a>.</div></div>'
      '<div><h2 class="gc-h">Which law applies</h2><div class="gc-disc">The Income-tax Act, 2025 applies from 1 April 2026; the Income-tax Act, 1961 and its Rules govern earlier periods. We identify the correct Act, section, rate and due date for the period concerned and confirm them at source before every filing. Rates, thresholds and due dates are not repeated here.</div></div></div></div></section>'
      '<section class="gc-sec alt"><div class="wrap"><div class="gc-disc"><b>Disclaimer.</b> MADIVA ARTHNITI ADVISORS LLP is a private professional firm and is not part of, or endorsed by, the Income Tax Department, TDS CPC or Protean. This page lists services and official resources for general information and is not tax advice. Links were checked on %s and lead to sites we do not control. We do not guarantee credit, refunds or the outcome of any correction request. Never share passwords, OTPs or digital signature PINs with anyone, including this website.</div></div></section></div>') % (
      chips, divs, VERIFIED, off, VERIFIED)
    return G.CSS + I.EXTRA_CSS + CC.EXTRA + html + CC.JS
