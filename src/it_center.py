# -*- coding: utf-8 -*-
"""Income Tax Regulatory Intelligence & Compliance Centre (income-tax.html only)."""
import gst_center as G, service_config as S
VERIFIED = '14 December 2026'
IT_E = 'https://www.incometax.gov.in/iec/foportal/'
EP = 'https://eportal.incometax.gov.in/iec/foservices/#/'
CB = 'https://www.incometaxindia.gov.in/'
L = lambda n,u: (n,u)
# (title, icon, description, [(label,url)])
CATS = [
 ('Direct Tax Regulatory Framework','scale','Direct taxes are administered by the Central Board of Direct Taxes. Per the official portals, the Income-tax Act, 2025 applies from Tax Year 2026-27 and the Income-tax Act, 1961 continues for earlier years.',[('CBDT, Income Tax Department',CB),('Tax Information and Services',CB+'tax-information-services')]),
 ('Income Tax Act and Legislative Provisions','book','The statute text of the Income-tax Act, 2025 and the Income-tax Act, 1961 as published by the Department.',[('Income-tax Act, 2025',CB+'income-tax-act-202511'),('Income-tax Act, 1961',CB+'income-tax-act')]),
 ('Income Tax Rules and Regulatory Amendments','doc','Rules made under the Acts: the Income-tax Rules, 2026 and the Income-tax Rules, 1962, with the Department\'s amendment listings.',[('Income-tax Rules, 2026',CB+'income-tax-rule-2026'),('Income-tax Rules, 1962',CB+'income-tax-rules')]),
 ('CBDT Notifications, Circulars and Instructions','bell','Official notifications, circulars and press releases issued by the CBDT, published with number and date at the source.',[('Notifications',CB+'notifications'),('Circulars',CB+'circulars'),('Press releases',CB+'press-release')]),
 ('Income Tax Return Filing and Assessment','ret','Return forms, utilities and e-filing services on the e-Filing portal, including the Income Tax Calculator.',[('e-Filing Portal',IT_E),('Income tax return downloads',IT_E+'downloads/income-tax-returns'),('Income Tax Calculator',EP+'TaxCalc/calculator')]),
 ('TDS and TCS Regulatory Framework','user','Deduction and collection of tax at source are administered through TRACES, with TAN details available on the e-Filing portal.',[('TRACES',  'https://traces.tdscpc.gov.in/'),('Know TAN details',EP+'pre-login/knowYourTAN')]),
 ('Advance Tax and Self-Assessment Tax','pay','Direct payment of income tax through the integrated e-Pay Tax module, which the Department states supports both Acts.',[('e-Pay Tax',EP+'tin/pre-login/e-pay-tax-prelogin/user-details')]),
 ('Tax Audit and Statutory Reporting','inv','Audit reports and statutory forms are submitted on the e-Filing portal. Forms and utilities are published in the Downloads section.',[('e-Filing Downloads',IT_E+'downloads/income-tax-returns'),('e-Filing Help',IT_E+'help')]),
 ('Tax Deduction and Exemption Provisions','book','Deductions and exemptions are statutory. Read the relevant provisions of the applicable Act and the Department\'s FAQs for the year concerned.',[('Income-tax Act, 2025',CB+'income-tax-act-202511'),('Income-tax Act, 1961',CB+'income-tax-act'),('Department FAQs',CB+'frequently-asked-questions')]),
 ('Capital Gains and Taxation','scale','Capital gains provisions sit in the Acts and are changed by the Finance Acts. Apply the law in force for the date of transfer.',[('Income-tax Act, 2025',CB+'income-tax-act-202511'),('Income-tax Act, 1961',CB+'income-tax-act')]),
 ('Assessment, Reassessment and Appeals','doc','Procedures for assessment and appeals follow the Act and the notices issued. Use the e-Filing portal to view and respond to proceedings.',[('e-Filing Portal',IT_E),('CBDT circulars',CB+'circulars')]),
 ('Tax Litigation and Grievance Redressal','help','Official channels to raise a query or grievance with the Department, including contact details of the e-Filing helpdesk.',[('Contact the Department (e-Filing)',IT_E+'contact-us'),('e-Filing Help',IT_E+'help')]),
 ('PAN and TAN Administration','user','Verify a PAN, obtain an instant e-PAN, check TAN details, and apply through the authorised PAN service providers.',[('Verify PAN status',EP+'pre-login/verifyYourPAN'),('Instant e-PAN',EP+'pre-login/instant-e-pan'),('Know TAN details',EP+'pre-login/knowYourTAN'),('PAN services, Protean','https://tinpan.proteantech.in/'),('PAN services, UTIITSL','https://www.pan.utiitsl.com/')]),
 ('Annual Information Statement (AIS) and TIS','track','AIS and the Taxpayer Information Summary are viewed by the taxpayer after login on the e-Filing portal. They are never shown on this website.',[('Tax Information and Services',CB+'tax-information-services'),('e-Filing Portal',IT_E)]),
 ('Income Tax Compliance Calendar','ret','The Department\'s own calendar of due dates, with MADIVA\'s Compliance Centre for filtering by taxpayer type.',[('Income Tax Calendar',CB+'tax-calendar'),('e-Filing Tax Calendar',EP+'TaxCalc/calender')]),
 ('Latest Direct Tax Updates and Regulatory Intelligence','bell','The most recent releases from the CBDT and the e-Filing portal. See the structured update listing below.',[('Notifications',CB+'notifications'),('Press releases',CB+'press-release')]),
]
OFFICIAL8 = [
 ('Income Tax e-Filing Portal',IT_E,'incometax.gov.in','portal'),
 ('CBDT and Income Tax Department',CB,'incometaxindia.gov.in','scale'),
 ('Tax Information and Services',CB+'tax-information-services','incometaxindia.gov.in','book'),
 ('TRACES Portal','https://traces.tdscpc.gov.in/','traces.tdscpc.gov.in','user'),
 ('PAN Services',IT_E+'help','incometax.gov.in','user'),
 ('Tax Information Network (Protean)','https://tinpan.proteantech.in/','tinpan.proteantech.in','doc'),
 ('e-Pay Tax',EP+'tin/pre-login/e-pay-tax-prelogin/user-details','eportal.incometax.gov.in','pay'),
 ('Income-tax Act and Rules',CB+'income-tax-act-202511','incometaxindia.gov.in','book'),
]
OFFICIAL8[4] = ('PAN Verification and Instant e-PAN',EP+'pre-login/verifyYourPAN','eportal.incometax.gov.in','user')
UPD = [
 ('Income-tax Act, 2025 comes into force from 1 April 2026','Headline on the CBDT home page.',CB+'income-tax-act-202511','CBDT'),
 ('New Integrated Payment Module live on the e-Filing portal','Payments under the Income-tax Act, 1961 for dues up to FY 2025-26 and under the Income-tax Act, 2025 for Tax Year 2026-27 onwards, from a single interface.',IT_E,'e-Filing portal'),
 ('Rollout of the Foreign Assets of Small Taxpayers Disclosure Scheme, 2026 (FADS 2026)','Declaration in Form 1 of FADS 2026 under e-File, Income Tax Forms, File Income Tax Forms, Under Other Acts.',IT_E,'e-Filing portal'),
 ('CBDT extends due date for furnishing Return of Income for AY 2026-27','Read the source document for the revised date and conditions.',CB+'documents/d/guest/cbdt-extends-due-date-for-furnishing-return-of-income-for-ay-2026-27','CBDT'),
]

EXTRA_CSS = """<style>
.gc-badge{display:inline-block;font-size:.68rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;border-radius:999px;padding:3px 10px}
.gc-badge.off{background:#e9f1e7;color:#235a2c}.gc-badge.mad{background:#fff1d1;color:#7a5410}
.gc-legend{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin:0 0 18px;font-size:.85rem;color:#55607a}
.gc-num{font-family:Georgia,serif;color:#B8892B;font-weight:700;font-size.9rem}
.gc-cat{background:#fff;border:1px solid #e8dfc6;border-radius:16px;padding:22px;box-shadow:0 4px 14px rgba(10,24,48,.05);transition:transform .25s,box-shadow .25s,border-color .25s;display:flex;flex-direction:column;scroll-margin-top:90px}
.gc-cat:hover{transform:translateY(-3px);box-shadow:0 16px 32px rgba(10,24,48,.12);border-color:#B8892B}
.gc-cat .gc-top{display:flex;gap:14px;align-items:center;margin-bottom:12px}.gc-cat .gc-ic{margin:0;flex:0 0 46px}
.gc-cat h3{font-size:1rem;margin:0;color:#0A1830;line-height:1.3}.gc-cat .n{display:block;color:#B8892B;font-weight:700;font-size:.74rem;letter-spacing:.1em;margin-bottom:2px}
.gc-cat p{margin:0 0 14px;font-size:.88rem;line-height:1.6;color:#4a5468;flex:1}
.gc-lk{display:flex;flex-direction:column;gap:6px;border-top:1px solid #efe7d1;padding-top:12px}
.gc-lk a{display:flex;justify-content:space-between;gap:8px;align-items:center;text-decoration:none;color:#12284D;font-size:.85rem;font-weight:600;padding:7px 10px;border-radius:8px;background:#faf6ec;transition:background .2s,color .2s}
.gc-lk a:hover,.gc-lk a:focus-visible{background:#0A1830;color:#DDB760;outline:0}.gc-lk svg{width:13px;height:13px;stroke:currentColor;fill:none;stroke-width:2;flex:0 0 13px}
.gc-ju{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 20px}.gc-ju a{font-size:.78rem;border:1px solid #d9c9a0;background:#fff;color:#0A1830;border-radius:999px;padding:5px 12px;text-decoration:none;font-weight:600}.gc-ju a:hover{border-color:#B8892B;background:#0A1830;color:#DDB760}
.gc-up{display:grid;gap:14px}.gc-u{background:#fff;border:1px solid #e8dfc6;border-left:4px solid #B8892B;border-radius:12px;padding:16px 18px}
.gc-u h3{font-size:1rem;margin:0 0 6px;color:#0A1830}.gc-u p{margin:0 0 8px;font-size:.88rem;color:#4a5468;line-height:1.55}.gc-u .m{font-size:.78rem;color:#6a7288;display:flex;gap:12px;flex-wrap:wrap}.gc-u a{color:#12284D;font-weight:600}
</style>"""

JS = """<script>(function(){var q=document.getElementById('it-q'),c=document.querySelectorAll('.gc-cat'),n=document.getElementById('it-none');q.addEventListener('input',function(){var t=q.value.toLowerCase().trim(),k=0;[].forEach.call(c,function(x){var ok=!t||x.textContent.toLowerCase().indexOf(t)>-1;x.style.display=ok?'':'none';if(ok)k++});n.style.display=k?'none':'block'})})();</script>"""

def build(e):
    import corporate_center as CC, service_config as S
    tl = [('c5','Income Tax Return Filing','doc','ITR preparation and statutory filing'),('c5','Tax Computation and Assessment','ret','Tax liability and financial assessment'),
          ('c11','Assessment and Appeals','scale','Notices, proceedings and litigation'),('c13','Direct Tax Administration','book','PAN, AIS, TIS and regulatory resources')]
    tiles = ''.join('<a href="#%s"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><b>%s</b><span>%s</span></a>' % (h, G.IC[i], e(t), e(s)) for h, t, i, s in tl)
    card = ('<div class="cg-card"><div class="hd"><small>MADIVA ARTHNITI ADVISORS LLP</small><h3>%s</h3><p>Tax Administration &middot; Return Filing &middot; Assessment &middot; Regulatory Compliance</p><span class="cg-pill">Direct Tax Professional Services</span></div>'
            '<div class="cg-tiles">%s</div><div class="cg-ft"><b>Official Income Tax Department Portal</b><br>Centralised access to official direct tax services, e-filing and statutory resources.<br>Official source: <a href="%s" target="_blank" rel="noopener noreferrer">Access Official Income Tax Portal &#8599;</a></div></div>') % (e(S.IT_NAME), tiles, 'https://www.incometax.gov.in/iec/foportal/')
    ar = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M8 7h9v9"/></svg>'
    top = ''.join('<a class="gc-card" href="%s" target="_blank" rel="noopener noreferrer" aria-label="%s (opens the official website in a new tab)"><span class="gc-ic"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg></span><h3>%s</h3><span class="gc-foot"><span class="gc-host">%s</span><span class="gc-go">Official site %s</span></span></a>' % (u, e(t), G.IC[i], e(t), e(h), ar) for t,u,h,i in OFFICIAL8)
    ju = ''.join('<a href="#c%d">%d. %s</a>' % (i+1, i+1, e(c[0].split(' and ')[0] if len(c[0])>34 else c[0])) for i,c in enumerate(CATS))
    cats = ''
    for i,(t,ic,d,lk) in enumerate(CATS):
        links = ''.join('<a href="%s" target="_blank" rel="noopener noreferrer"><span>%s</span>%s</a>' % (u, e(n), ar) for n,u in lk)
        cats += '<article class="gc-cat" id="c%d"><div class="gc-top"><span class="gc-ic"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg></span><div><span class="n">%02d</span><h3>%s</h3></div></div><p>%s</p><div class="gc-lk">%s</div></article>' % (i+1, G.IC[ic], i+1, e(t), e(d), links)
    ups = ''.join('<div class="gc-u"><h3>%s</h3><p>%s</p><div class="m"><span><span class="gc-badge off">Official source</span> %s</span><a href="%s" target="_blank" rel="noopener noreferrer">Read at source</a></div></div>' % (e(t), e(d), e(s), u) for t,d,u,s in UPD)
    html = ('<div class="gc">'
      '<section class="gc-hero"><div class="wrap cg-hero2"><div><p class="gc-crumb"><a href="index.html">Home</a> / <a href="services.html">Services</a> / Income Tax</p>'
      '<span class="gc-eye">Direct Tax Intelligence</span><h1>%s</h1>'
      '<p class="gc-sub">%s</p>'
      '<div class="gc-stats"><div class="gc-stat"><b>16</b><span>REGULATORY CATEGORIES</span></div><div class="gc-stat"><b>%d</b><span>OFFICIAL LINKS</span></div><div class="gc-stat"><b>%s</b><span>LINKS LAST VERIFIED</span></div></div></div><div>%s</div></div></section>'
      '<section class="gc-sec"><div class="wrap"><h2 class="gc-h">Official Government Portals</h2><p class="gc-lead">Primary resources on authentic Government of India domains. Each opens in a new tab.</p>'
      '<div class="gc-legend"><span><span class="gc-badge off">Official source</span> Government of India website, linked and not controlled by MADIVA</span><span><span class="gc-badge mad">MADIVA information</span> Our own summary, not an official publication</span></div>'
      '<div class="gc-grid">%s</div></div></section>'
      '<section class="gc-sec alt" id="directory"><div class="wrap"><h2 class="gc-h">Regulatory Resource Directory</h2><p class="gc-lead">Sixteen categories of direct tax regulation, each with its official sources. Search to narrow the directory.</p>'
      '<div class="gc-ju" aria-label="Jump to category">%s</div><div class="gc-bar"><input id="it-q" class="gc-q" style="margin-left:0;max-width:420px" type="search" placeholder="Search the directory" aria-label="Search income tax resources" autocomplete="off"></div>'
      '<div class="gc-grid">%s</div><p id="it-none" class="gc-none">No category matches your search.</p></div></section>'
      '<section class="gc-sec" id="updates"><div class="wrap"><div class="gc-two"><div><h2 class="gc-h">Latest Direct Tax Updates</h2><p class="gc-lead">Items read on the official Income Tax Department sites on %s. Only what the source displays is shown; dates and conditions are at the source.</p><div class="gc-up">%s</div></div>'
      '<div><h2 class="gc-h">MADIVA Compliance Centre</h2><p class="gc-lead"><span class="gc-badge mad">MADIVA information</span></p><div class="gc-disc">Due dates for income tax, TDS and TCS, advance tax and more are on our <a href="services.html#compliance-centre">Compliance Centre</a>, where each entry shows whether it was read on an official source or is a standard statutory date. Always confirm on the official portal before filing.<br><br>Looking for help with your own return, notice or computation? <a href="contact.html#enquiry">Send us an enquiry</a>. We prepare the work for your review and approval.</div></div></div></div></section>'
      '<section class="gc-sec alt"><div class="wrap"><div class="gc-disc"><b>Disclaimer.</b> This page indexes official resources for general information. It is not tax or legal advice. Links were checked on %s and lead to third-party Government and authorised service-provider websites that we do not control; addresses and content can change. The Income-tax Act, 2025 and the Income-tax Act, 1961 apply to different periods, so confirm the law for your year on the official source. AIS, TIS and returns are viewed only after login on the official portal. Never share your portal password, OTP or other credentials with anyone, including this website.</div></div></section></div>') % (e(S.IT_NAME), e(S.IT_SUB), sum(len(c[3]) for c in CATS)+len(OFFICIAL8), VERIFIED, card, top, ju, cats, VERIFIED, ups, VERIFIED)
    return G.CSS + EXTRA_CSS + CC.EXTRA + html + JS
