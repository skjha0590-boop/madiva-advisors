# -*- coding: utf-8 -*-
"""GST Regulatory Intelligence & Official Resources Centre (gst-consultancy.html only)."""
VERIFIED = '14 December 2026'
IC = {
 'portal':'<path d="M3 21h18M5 21V9l7-5 7 5v12M9 21v-6h6v6"/>',
 'inv':'<path d="M6 3h9l4 4v14H6zM14 3v5h5M9 13h7M9 17h5"/>',
 'truck':'<path d="M2 6h11v10H2zM13 10h5l3 3v3h-8M6 19a1.8 1.8 0 100-.01M17 19a1.8 1.8 0 100-.01"/>',
 'bell':'<path d="M6 16V11a6 6 0 1112 0v5l2 2H4zM10 21h4"/>',
 'doc':'<path d="M7 3h10v18H7zM10 8h4M10 12h4M10 16h3"/>',
 'book':'<path d="M4 5a2 2 0 012-2h13v16H6a2 2 0 00-2 2zM4 19V5M9 7h6"/>',
 'ret':'<path d="M4 4h16v16H4zM4 9h16M9 9v11M14 14h4"/>',
 'help':'<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 114 2c-1 .7-1.5 1.1-1.5 2.2M12 17v.01"/>',
 'scale':'<path d="M12 3v18M5 7h14M5 7l-3 7a3 3 0 006 0zM19 7l-3 7a3 3 0 006 0z"/>',
 'user':'<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0116 0"/>',
 'pay':'<path d="M3 6h18v12H3zM3 10h18M7 15h4"/>',
 'track':'<circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5"/>',
}
# (category, icon, title, description, url, host)
RES = [
 ('portal','portal','GST Common Portal','The official portal of the Goods and Services Tax Network for registration, returns, payments, refunds, notices and taxpayer services.','https://www.gst.gov.in/','gst.gov.in'),
 ('einv','inv','GST E-Invoice System','The Invoice Registration Portal for generating the Invoice Reference Number (IRN) and QR code, with the e-invoice user guides.','https://einvoice1.gst.gov.in/','einvoice1.gst.gov.in'),
 ('einv','truck','E-Way Bill Portal','The national portal for generating and managing e-way bills, consolidated e-way bills and Part-B updates.','https://ewaybillgst.gov.in/','ewaybillgst.gov.in'),
 ('adv','bell','GSTN Advisory and Updates','Advisories and releases issued by GSTN on portal functionality, return filing and statutory changes.','https://services.gst.gov.in/services/advisory/advisoryandreleases','services.gst.gov.in'),
 ('law','doc','GST Notifications and Circulars','The CBIC Tax Information Portal for GST notifications, circulars, orders and instructions issued by the Central Board of Indirect Taxes and Customs.','https://taxinformation.cbic.gov.in/','taxinformation.cbic.gov.in'),
 ('law','book','GST Acts, Rules and Notifications','The GST Law section of the common portal: Acts, Rules, amendments and notifications issued by the Centre and the States.','https://services.gst.gov.in/services/gstlaw/gstlawlist','services.gst.gov.in'),
 ('ret','ret','GST Returns and Compliance Resources','Offline tools and utilities for preparing returns, with the GST user guides and tutorials published by GSTN.','https://www.gst.gov.in/download/returns','gst.gov.in'),
 ('help','help','GST Helpdesk and Grievance Redressal','The GST Self-Service Portal to log and track an issue, and the helpdesk and taxpayer facilities page of the GST portal.','https://selfservice.gstsystem.in/','selfservice.gstsystem.in'),
 ('law','scale','GST Council','Official website of the Goods and Services Tax Council: meetings, decisions and press releases.','https://gstcouncil.gov.in/','gstcouncil.gov.in'),
 ('law','scale','CBIC','Central Board of Indirect Taxes and Customs, the administering authority for central GST, with the GST rates page of its GST site.','https://www.cbic.gov.in/','cbic.gov.in'),
 ('ret','user','New GST Registration','Apply for a new GST registration directly on the official registration module.','https://reg.gst.gov.in/registration/','reg.gst.gov.in'),
 ('ret','track','Track Application Status','Track a registration or other application using its Application Reference Number (ARN).','https://services.gst.gov.in/services/arnstatus','services.gst.gov.in'),
 ('ret','pay','Create Challan and Track Payment','Generate a payment challan and check the status of a GST payment on the official payment module.','https://payment.gst.gov.in/payment/','payment.gst.gov.in'),
 ('help','help','GST Help and User Guides','Help topics, manuals, FAQs and video tutorials for taxpayers, on the GST portal.','https://www.gst.gov.in/help','gst.gov.in'),
]
CATS = [('all','All resources'),('portal','Core portal'),('einv','E-invoicing and e-way bill'),('law','Legislation and notifications'),('adv','Advisories'),('ret','Returns and compliance'),('help','Helpdesk')]

FRAME = [
 ('GST Regulatory Framework','GST is governed by the Central Goods and Services Tax Act, 2017, the Integrated Goods and Services Tax Act, 2017, the State and Union Territory GST Acts and the rules made under them. Rates, thresholds and procedures are changed by notification, so the applicable text depends on the period concerned.'),
 ('Input Tax Credit Regulatory Framework','Eligibility and conditions for input tax credit are set out in Chapter V of the CGST Act, 2017 with Rules 36 to 45. Credit is matched against the auto-drafted GSTR-2B, and blocked credits and reversals follow Section 17 and the related rules.'),
 ('Return Filing and Compliance Infrastructure','Returns are filed on the common portal. Outward supplies are reported in GSTR-1, the summary return and payment in GSTR-3B, and the annual return in GSTR-9. The portal publishes the form, utility and due date for each period.'),
 ('E-Invoicing and E-Way Bill Compliance','Notified taxpayers report B2B invoices to the Invoice Registration Portal to obtain an IRN, and goods movement above the prescribed value is covered by an e-way bill. Applicability thresholds are notified and change over time.'),
]

ADV = [
 ('01 Dec 2026','Advisory on amendment of Principal Place of Business for taxpayers registered under Rule 14A, 2026'),
 ('01 Dec 2026','Advisory on application for cancellation of registration, 2026'),
 ('26 Nov 2026','Advisory on RFD-01 enhancements, Notification 05/2026-Central Tax, effective 1 Dec 2026'),
 ('20 Nov 2026','Metro Rail option added in e-way bill, effective 1 Nov 2026'),
 ('17 Nov 2026','Advisory on e-invoicing for RCMDOM and RCMIMP from 1 Jan 2027, Notification 04/2026-Central Tax'),
 ('04 Nov 2026','E-way bill numbering to be 14 and 11 digits from 1 Jan 2027'),
]

RETURNS = [
 ('GSTR-1','Outward supplies','11th of next month; 13th after the quarter (QRMP)'),
 ('GSTR-3B','Summary return and payment of tax','20th of next month; 22nd or 24th after the quarter (QRMP, state-wise)'),
 ('GSTR-2B','Auto-drafted ITC statement','Generated on the 14th of next month'),
 ('CMP-08 / GSTR-4','Composition statement / annual return','18th after the quarter / 30 April'),
 ('GSTR-7 / GSTR-8','TDS return / TCS return','10th of next month'),
 ('GSTR-9 / 9C','Annual return / reconciliation statement','31 December after the financial year'),
]

CSS = """<style>
.gc{--navy:#0A1830;--navy2:#12284D;--gold:#B8892B;--gold2:#DDB760;--ivory:#FAF6EC;--ivory2:#F3ECD9;--ink:#1c2433;background:var(--ivory);color:var(--ink)}
.gc *{box-sizing:border-box}
.gc-hero{background:radial-gradient(1200px 400px at 85% -10%,rgba(221,183,96,.22),transparent 60%),linear-gradient(135deg,#071122,#0E1F3D 60%,#12284D);color:#fff;padding:clamp(48px,8vw,96px) 0 clamp(40px,6vw,64px);position:relative;overflow:hidden}
.gc-hero:after{content:"";position:absolute;left:0;right:0;bottom:0;height:3px;background:linear-gradient(90deg,transparent,var(--gold2),var(--gold),var(--gold2),transparent)}
.gc-crumb{font-size:.82rem;color:#b9c4da;margin:0 0 18px}.gc-crumb a{color:var(--gold2);text-decoration:none}
.gc-eye{display:inline-block;color:var(--gold2);font-weight:700;letter-spacing:.2em;text-transform:uppercase;font-size:.72rem;margin:0 0 12px}
.gc-hero h1{color:#fff;font-size:clamp(1.9rem,4.6vw,3.2rem);max-width:880px;margin:0 0 14px;letter-spacing:-.01em}
.gc-hero h1 em{font-style:normal;background:linear-gradient(90deg,var(--gold2),var(--gold));-webkit-background-clip:text;background-clip:text;color:transparent}
.gc-sub{color:#cdd6e8;max-width:760px;font-size:1.05rem;line-height:1.65;margin:0 0 26px}
.gc-stats{display:flex;flex-wrap:wrap;gap:12px}.gc-stat{border:1px solid rgba(221,183,96,.35);border-radius:12px;padding:12px 18px;background:rgba(255,255,255,.04)}
.gc-stat b{display:block;font-family:Georgia,serif;font-size:1.5rem;color:var(--gold2)}.gc-stat span{font-size:.78rem;color:#b9c4da;letter-spacing:.04em}
.gc-sec{padding:clamp(34px,5vw,60px) 0}.gc-sec.alt{background:var(--ivory2)}
.gc-h{font-size:clamp(1.35rem,2.8vw,1.9rem);margin:0 0 6px;color:var(--navy)}.gc-h:after{content:"";display:block;width:54px;height:3px;background:linear-gradient(90deg,var(--gold2),var(--gold));margin-top:10px;border-radius:3px}
.gc-lead{color:#55607a;max-width:780px;margin:14px 0 24px;line-height:1.6}
.gc-bar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:0 0 22px}
.gc-chips{display:flex;gap:8px;flex-wrap:wrap}
.gc-chip{border:1px solid #d9c9a0;background:#fff;color:var(--navy);border-radius:999px;padding:8px 16px;font-size:.86rem;font-weight:600;cursor:pointer;transition:all .2s;font-family:inherit}
.gc-chip:hover{border-color:var(--gold);transform:translateY(-1px)}
.gc .gc-chip[aria-pressed=true],.gc .gc-chip[aria-pressed=true]:hover{background:linear-gradient(135deg,#0A1830,#12284D)!important;color:#DDB760!important;border-color:#0A1830!important}.gc .gc-chip[aria-pressed=false]{color:#0A1830!important;background:#fff}
.gc-q{flex:1 1 220px;min-width:200px;max-width:340px;margin-left:auto;border:1px solid #d9c9a0;border-radius:999px;padding:9px 16px;font:inherit;background:#fff}
.gc-q:focus,.gc-chip:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
.gc-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:18px}
.gc-card{display:flex;flex-direction:column;background:#fff;border:1px solid #e8dfc6;border-radius:16px;padding:22px;text-decoration:none;color:inherit;position:relative;transition:transform .25s cubic-bezier(.2,.7,.2,1),box-shadow .25s,border-color .25s;box-shadow:0 4px 14px rgba(10,24,48,.05)}
.gc-card:before{content:"";position:absolute;left:0;top:18px;bottom:18px;width:3px;border-radius:3px;background:linear-gradient(var(--gold2),var(--gold));opacity:0;transition:opacity .25s}
.gc-card:hover,.gc-card:focus-visible{transform:translateY(-4px);box-shadow:0 18px 36px rgba(10,24,48,.14);border-color:var(--gold);outline:0}.gc-card:hover:before,.gc-card:focus-visible:before{opacity:1}
.gc-ic{width:46px;height:46px;border-radius:12px;background:linear-gradient(135deg,var(--navy),var(--navy2));display:flex;align-items:center;justify-content:center;margin-bottom:14px;box-shadow:inset 0 0 0 1px rgba(221,183,96,.5)}
.gc-ic svg{width:24px;height:24px;stroke:var(--gold2);fill:none;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.gc-card h3{font-size:1.05rem;margin:0 0 8px;color:var(--navy)}.gc-card p{margin:0 0 16px;font-size:.9rem;line-height:1.6;color:#4a5468;flex:1}
.gc-foot{display:flex;justify-content:space-between;align-items:center;gap:8px;font-size:.78rem;border-top:1px solid #efe7d1;padding-top:12px}
.gc-host{color:#7a6a3c;font-weight:600;letter-spacing:.02em}.gc-go{color:var(--navy);font-weight:700;display:inline-flex;gap:6px;align-items:center}.gc-go svg{width:14px;height:14px;stroke:currentColor;fill:none;stroke-width:2;transition:transform .2s}.gc-card:hover .gc-go svg{transform:translate(3px,-3px)}
.gc-none{display:none;padding:26px;text-align:center;color:#55607a;background:#fff;border:1px dashed #d9c9a0;border-radius:14px}
.gc-frame{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}
.gc-fr{background:#fff;border:1px solid #e8dfc6;border-radius:16px;padding:22px;border-top:3px solid var(--gold)}.gc-fr h3{font-size:1rem;color:var(--navy);margin:0 0 8px}.gc-fr p{margin:0;font-size:.9rem;line-height:1.65;color:#4a5468}
.gc-two{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:24px}
.gc-list{list-style:none;margin:0;padding:0;background:#fff;border:1px solid #e8dfc6;border-radius:16px;overflow:hidden}
.gc-list li{display:flex;gap:14px;padding:14px 18px;border-bottom:1px solid #f0e8d2;font-size:.92rem;line-height:1.5}.gc-list li:last-child{border:0}
.gc-list time{flex:0 0 88px;color:var(--gold);font-weight:700;font-size:.8rem;padding-top:2px}
.gc-tw{overflow-x:auto;background:#fff;border:1px solid #e8dfc6;border-radius:16px}.gc table{border-collapse:collapse;width:100%;min-width:520px;font-size:.88rem}
.gc th{background:var(--navy);color:var(--gold2);text-align:left;padding:12px 14px;font-weight:600}.gc td{padding:12px 14px;border-top:1px solid #f0e8d2;vertical-align:top}.gc tr:nth-child(even) td{background:#fdfaf2}
.gc-note{font-size:.82rem;color:#6a7288;line-height:1.6;margin:14px 0 0}.gc-note a{color:var(--navy2)}
.gc-disc{background:#fff;border:1px solid #e8dfc6;border-left:4px solid var(--gold);border-radius:12px;padding:18px 20px;font-size:.86rem;line-height:1.65;color:#4a5468}
.gc-disc b{color:var(--navy)}
@media(max-width:600px){.gc-q{max-width:none;margin-left:0}.gc-list time{flex-basis:76px}}
@media(prefers-reduced-motion:reduce){.gc *{transition:none!important}}
</style>"""

JS = """<script>(function(){var b=document.querySelectorAll('.gc-chip'),c=document.querySelectorAll('.gc-card'),q=document.getElementById('gc-q'),n=document.getElementById('gc-none'),cur='all';function f(){var t=(q.value||'').toLowerCase().trim(),k=0;[].forEach.call(c,function(x){var ok=(cur==='all'||x.getAttribute('data-c')===cur)&&(!t||x.textContent.toLowerCase().indexOf(t)>-1);x.style.display=ok?'':'none';if(ok)k++});n.style.display=k?'none':'block'}
[].forEach.call(b,function(x){x.addEventListener('click',function(){cur=x.getAttribute('data-k');[].forEach.call(b,function(y){y.setAttribute('aria-pressed',y===x?'true':'false')});f()})});q.addEventListener('input',f)})();</script>"""

PANEL_CSS = """<style>
.gp{background:#FAF6EC;padding:0 0 8px}.gp .wrap{max-width:1160px;margin:0 auto;padding:0 16px}
.gp-box{margin-top:-28px;position:relative;z-index:2;background:#fff;border:1px solid #E4D9BC;border-radius:18px;box-shadow:0 16px 40px rgba(10,24,48,.14);padding:22px}
.gp-g{display:grid;grid-template-columns:1fr 1fr;gap:16px}@media(max-width:760px){.gp-g{grid-template-columns:1fr}}
.gp-t{display:flex;align-items:center;gap:14px;text-decoration:none;color:#0A1830;border:1px solid #EFE7D1;border-radius:14px;padding:14px 16px;background:linear-gradient(135deg,#fff,#FBF6E9);transition:transform .15s,box-shadow .15s,border-color .15s}
.gp-t:hover{transform:translateY(-2px);box-shadow:0 10px 22px rgba(10,24,48,.12);border-color:#B8892B}
.gp-i{flex:0 0 52px;height:52px;border-radius:12px;background:#F3ECD9;display:flex;align-items:center;justify-content:center}.gp-i svg{width:28px;height:28px;stroke:#8A6720;fill:none;stroke-width:1.6}
.gp-t b{display:block;font-size:1.02rem}.gp-t small{color:#5B6472;font-size:.84rem}.gp-t .ch{margin-left:auto;color:#8A6720;border:1px solid #DDB760;border-radius:50%;width:28px;height:28px;display:flex;align-items:center;justify-content:center;flex:0 0 28px}
.gp-o{margin-top:18px;border-top:1px solid #E4D9BC;padding-top:18px;display:flex;gap:18px;align-items:center;flex-wrap:wrap}
.gp-m{width:84px;height:84px;border-radius:50%;background:#0A1830;border:3px solid #B8892B;color:#DDB760;font-weight:800;font-size:1.25rem;display:flex;align-items:center;justify-content:center;flex:0 0 84px}
.gp-o h3{margin:0 0 4px;font-size:1.2rem;color:#0A1830}.gp-o p{margin:0 0 10px;color:#4A5568}.gp-x{flex:1;min-width:240px}
.gp-pill{margin-left:auto;background:#DFF3E5;color:#1E6B3A;font-weight:700;font-size:.82rem;border-radius:999px;padding:6px 14px;align-self:flex-start}
.gp-b{display:inline-block;background:#0A1830;color:#fff;text-decoration:none;font-weight:700;padding:11px 20px;border-radius:10px;border:1px solid #B8892B;box-shadow:0 3px 0 #B8892B}.gp-b:hover{background:#12284D}
.gp-n{font-size:.8rem;color:#6B7280;margin:12px 0 0}
.gc-art{position:absolute;right:4%;top:50%;transform:translateY(-50%);width:min(380px,30vw);opacity:.9;pointer-events:none}@media(max-width:900px){.gc-art{display:none}}
</style>"""
ART = '<svg class="gc-art" viewBox="0 0 380 260" aria-hidden="true"><defs><linearGradient id="gg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F8E7B5"/><stop offset="1" stop-color="#C6A15B"/></linearGradient></defs><rect x="196" y="22" width="150" height="196" rx="10" fill="#12284D" stroke="#DDB760" stroke-width="2" transform="rotate(7 271 120)"/><g transform="rotate(7 271 120)" fill="none" stroke="#DDB760" stroke-width="1.5"><path d="M214 56h112M214 76h112M214 96h112M214 116h112M214 136h112M214 156h112"/><path d="M250 46v120M290 46v120" stroke-opacity=".5"/></g><rect x="46" y="30" width="170" height="214" rx="10" fill="#FAF6EC" stroke="#B8892B" stroke-width="3"/><rect x="46" y="30" width="170" height="38" rx="10" fill="#0A1830"/><text x="62" y="55" font-family="Georgia,serif" font-weight="700" font-size="16" fill="#DDB760">GST TAX INVOICE</text><g stroke="#8A6720" stroke-width="1.6" fill="none"><path d="M62 92h66M62 108h100M62 124h82"/><path d="M62 148h138M62 164h138M62 180h138" stroke="#C9B78A"/></g><g font-family="Georgia,serif" font-size="12" fill="#0A1830"><text x="62" y="205">CGST</text><text x="106" y="205">SGST</text><text x="150" y="205">IGST</text></g><rect x="62" y="214" width="138" height="20" rx="4" fill="#0A1830"/><text x="131" y="229" text-anchor="middle" font-family="Georgia,serif" font-size="10" fill="#DDB760">GSTIN &#183; HSN &#183; E-INVOICE</text><circle cx="298" cy="196" r="34" fill="url(#gg)" stroke="#8A6720" stroke-width="2"/><text x="298" y="208" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="34" fill="#0A1830">&#8377;</text><ellipse cx="338" cy="226" rx="26" ry="8" fill="url(#gg)" stroke="#8A6720"/><ellipse cx="338" cy="217" rx="26" ry="8" fill="url(#gg)" stroke="#8A6720"/><ellipse cx="338" cy="208" rx="26" ry="8" fill="url(#gg)" stroke="#8A6720"/><g transform="translate(228 28)"><rect width="46" height="14" rx="3" fill="#DDB760"/><text x="23" y="11" text-anchor="middle" font-family="Georgia,serif" font-size="10" font-weight="700" fill="#0A1830">GSTR-3B</text></g></svg>'
TILES = [('GST Registration & Amendments','New registration, amendments and portal access','user','#resources'),
 ('GST Return Filing & Reconciliation','GSTR forms, schedule and reconciliation resources','ret','#updates'),
 ('GST Assessment, Notices & Appeals','Official notices, refunds, appeals and helpdesk','scale','#resources'),
 ('E-Invoicing, E-Way Bill & GST Administration','Systems, Acts, Rules, notifications and circulars','truck','#framework')]
def panel(e):
    t = ''.join('<a class="gp-t" href="%s"><span class="gp-i"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg></span><span><b>%s</b><small>%s</small></span><span class="ch" aria-hidden="true">&#8250;</span></a>' % (h, IC[i], e(a), e(b)) for a, b, i, h in TILES)
    return PANEL_CSS + ('<section class="gp"><div class="wrap"><div class="gp-box"><div class="gp-g">%s</div><div class="gp-o"><span class="gp-m" aria-hidden="true">GST</span><div class="gp-x"><h3>Official GST Government Resource: GST Common Portal</h3><p>Centralised access to registration, returns, payments, notices and e-services on the Government of India GST portal.</p><a class="gp-b" href="https://www.gst.gov.in/" target="_blank" rel="noopener noreferrer">Access Official GST Portal &#8599;</a></div><span class="gp-pill">Government Resource</span></div><p class="gp-n">External link to the official Government of India website. MADIVA is not part of or endorsed by the GST Council, GSTN or the Government. We never ask for your portal password or OTP.</p></div></div></section>') % t

def build(e):
    arrow = '<svg viewBox="0 0 24 24"><path d="M7 17L17 7M8 7h9v9"/></svg>'
    cards = ''.join(
        '<a class="gc-card" data-c="%s" href="%s" target="_blank" rel="noopener noreferrer" aria-label="%s (opens the official website in a new tab)">'
        '<span class="gc-ic"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg></span><h3>%s</h3><p>%s</p>'
        '<span class="gc-foot"><span class="gc-host">%s</span><span class="gc-go">Official site %s</span></span></a>'
        % (c, u, e(t), IC[i], e(t), e(d), e(h), arrow) for c, i, t, d, u, h in RES)
    chips = ''.join('<button type="button" class="gc-chip" data-k="%s" aria-pressed="%s">%s</button>' % (k, 'true' if k == 'all' else 'false', e(l)) for k, l in CATS)
    frame = ''.join('<div class="gc-fr"><h3>%s</h3><p>%s</p></div>' % (e(t), e(d)) for t, d in FRAME)
    adv = ''.join('<li><time>%s</time><span>%s</span></li>' % (e(d), e(t)) for d, t in ADV)
    rows = ''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % tuple(e(x) for x in r) for r in RETURNS)
    out = CSS + ('<div class="gc">'
      '<section class="gc-hero">@@ART@@<div class="wrap"><p class="gc-crumb"><a href="index.html">Home</a> / <a href="services.html">Services</a> / GST</p>'
      '<span class="gc-eye">Indirect Tax Intelligence</span><h1>GST Regulatory Intelligence <em>&amp; Official Resources</em></h1>'
      '<p class="gc-sub">A curated centre of statutory compliance resources: every link goes to an official Government of India website. Use it to reach the GST common portal, e-invoicing and e-way bill systems, legislative updates, notifications and circulars, and the official helpdesk.</p>'
      '<div class="gc-stats"><div class="gc-stat"><b>%d</b><span>OFFICIAL RESOURCES</span></div><div class="gc-stat"><b>6</b><span>RESOURCE CATEGORIES</span></div><div class="gc-stat"><b>%s</b><span>LINKS LAST VERIFIED</span></div></div></div></section>@@PANEL@@'
      '<section class="gc-sec" id="resources"><div class="wrap"><h2 class="gc-h">GST Resource Dashboard</h2>'
      '<p class="gc-lead">Statutory Compliance Resources organised by purpose. Each card opens the official website in a new tab.</p>'
      '<div class="gc-bar"><div class="gc-chips" role="group" aria-label="Filter resources">%s</div><input id="gc-q" class="gc-q" type="search" placeholder="Search resources" aria-label="Search GST resources" autocomplete="off"></div>'
      '<div class="gc-grid">%s</div><p id="gc-none" class="gc-none">No resource matches your search.</p></div></section>'
      '<section class="gc-sec alt" id="framework"><div class="wrap"><h2 class="gc-h">GST Regulatory Framework</h2><p class="gc-lead">A concise orientation to the legal and procedural structure. For the operative text, always refer to the official Act, Rules and notifications.</p><div class="gc-frame">%s</div></div></section>'
      '<section class="gc-sec" id="updates"><div class="wrap"><div class="gc-two"><div><h2 class="gc-h">GST Legislative Updates</h2><p class="gc-lead">Recent advisories read on the GST portal news section.</p><ul class="gc-list">%s</ul>'
      '<p class="gc-note">Read on the official portal. See the <a href="news.html">News page</a> for source links. The official text prevails.</p></div>'
      '<div><h2 class="gc-h">Return Filing Schedule</h2><p class="gc-lead">The standard statutory schedule at a glance.</p><div class="gc-tw"><table><thead><tr><th>Form</th><th>Purpose</th><th>Standard due date</th></tr></thead><tbody>%s</tbody></table></div>'
      '<p class="gc-note">Extensions and state-wise dates are announced by notification. Check the GST portal before filing. Current dates are in the <a href="services.html#compliance-centre">Compliance Centre</a>.</p></div></div></div></section>'
      '<section class="gc-sec alt"><div class="wrap"><div class="gc-disc"><b>Disclaimer.</b> This page is an index of official resources for general information and is not legal or tax advice. Links were checked on %s and open third-party Government websites that we do not control. Website addresses, content and due dates can change; verify on the official source before relying on them. Never share your GST portal password, OTP or other credentials with anyone, including this website. For advice on your facts, <a href="contact.html#enquiry">send us an enquiry</a>.</div></div></section></div>') % (len(RES), VERIFIED, chips, cards, frame, adv, rows, VERIFIED) + JS
    import corporate_center as CC, it_center as I
    tl = [('#resources','GST Registration and Amendments','user','New registration, amendments and portal access'),('#updates','GST Return Filing and Reconciliation','ret','GSTR forms, schedule and reconciliation resources'),
          ('#resources','Assessment, Notices and Appeals','scale','Official notices, refunds, appeals and helpdesk'),('#framework','E-Invoicing, E-Way Bill and Administration','truck','Systems, Acts, Rules, notifications and circulars')]
    tiles = ''.join('<a href="%s"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><b>%s</b><span>%s</span></a>' % (h, IC[i], e(t), e(sb)) for h, t, i, sb in tl)
    card = ('<div class="cg-card"><div class="hd"><small>MADIVA ARTHNITI ADVISORS LLP</small><h3>GST Regulatory Intelligence &amp; Official Resources</h3><p>Registration &middot; Return Filing &middot; Assessment &middot; E-Invoicing &amp; E-Way Bill</p><span class="cg-pill">GST Professional Services</span></div>'
            '<div class="cg-tiles">%s</div><div class="cg-ft"><b>Official GST Common Portal</b><br>Centralised access to registration, returns, payments, notices and e-services on the Government of India GST portal.<br>Official source: <a href="https://www.gst.gov.in/" target="_blank" rel="noopener noreferrer">Access Official GST Portal &#8599;</a></div></div>') % tiles
    out = out.replace('<section class="gc-hero">@@ART@@<div class="wrap"><p class="gc-crumb">', '<section class="gc-hero"><div class="wrap cg-hero2"><div><p class="gc-crumb">', 1)
    out = out.replace('</div></div></div></section>@@PANEL@@', '</div></div></div><div>' + card + '</div></div></section>', 1)
    out = out.replace('@@ART@@', '').replace('@@PANEL@@', '')
    out = CC.EXTRA + out
    return out
# card style aligned with corporate hero card
