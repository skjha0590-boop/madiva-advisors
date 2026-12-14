# -*- coding: utf-8 -*-
CSS = """<style>
.gx{--g1:#0E1F3D;--g2:#B8892B}
.gx-sec{padding:clamp(36px,6vw,64px) 0}.gx-sec.alt{background:#f5f6f9}
.gx-eye{color:#B8892B;font-weight:700;letter-spacing:.14em;text-transform:uppercase;font-size:.74rem;margin:0 0 6px}
.gx h2{font-size:clamp(1.4rem,3vw,2rem);margin:0 0 .35em}.gx-lead{color:#5c667a;max-width:760px;margin:0 0 22px}
.gx-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px}
.gx-card{background:#fff;border:1px solid #e3e6ec;border-radius:14px;padding:20px;box-shadow:0 6px 18px rgba(14,31,61,.06);transition:transform .15s,box-shadow .15s}
.gx-card:hover{transform:translateY(-3px);box-shadow:0 12px 28px rgba(14,31,61,.12)}
.gx-card h3{font-size:1.02rem;margin:0 0 6px}.gx-card p{margin:0;color:#4a5468;font-size:.92rem;line-height:1.55}
.gx-ico{display:inline-flex;width:38px;height:38px;border-radius:10px;background:linear-gradient(135deg,#D4A94A,#B8892B);color:#1a1405;font-weight:800;align-items:center;justify-content:center;margin-bottom:10px;font-size:.85rem}
.gx-flow{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;counter-reset:s}
.gx-flow div{background:#0E1F3D;color:#fff;border-radius:12px;padding:16px 14px;position:relative}
.gx-flow div:before{counter-increment:s;content:counter(s);display:block;color:#D4A94A;font-weight:800;font-size:1.3rem;font-family:Georgia,serif}
.gx-flow b{display:block;margin:2px 0 4px}.gx-flow small{color:#c7d0e2;line-height:1.45;display:block}
.gx-tw{overflow-x:auto;border:1px solid #e3e6ec;border-radius:14px;background:#fff}
.gx table{border-collapse:collapse;width:100%;min-width:640px;font-size:.9rem}
.gx th{background:#0E1F3D;color:#fff;text-align:left;padding:11px 14px;font-weight:600}
.gx td{padding:11px 14px;border-top:1px solid #e3e6ec;vertical-align:top;color:#2a3347}
.gx tr:nth-child(even) td{background:#fafbfd}
.gx-tag{display:inline-block;background:#fff4dc;color:#7a5410;border-radius:999px;padding:2px 10px;font-size:.78rem;font-weight:600}
.gx-note{font-size:.84rem;color:#5c667a;margin:12px 0 0;line-height:1.55}
.gx-two{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:18px}
.gx-list{list-style:none;margin:0;padding:0}.gx-list li{padding:11px 0;border-bottom:1px solid #e3e6ec;display:flex;gap:12px;align-items:flex-start;font-size:.93rem}
.gx-list li:last-child{border-bottom:0}.gx-list time{flex:0 0 92px;color:#B8892B;font-weight:700;font-size:.82rem;padding-top:2px}
.gx-list a{color:#14284B;font-weight:600;text-decoration:none}.gx-list a:hover{text-decoration:underline}
.gx-links{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px}
.gx-links a{display:block;background:#fff;border:1px solid #e3e6ec;border-radius:12px;padding:13px 15px;text-decoration:none;color:#14284B}
.gx-links a:hover{border-color:#B8892B}.gx-links b{display:block;font-size:.93rem}.gx-links small{color:#5c667a;font-size:.78rem}
.gx-cta{background:linear-gradient(120deg,#0E1F3D,#14284B);color:#fff;border-radius:16px;padding:26px;display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between}
.gx-cta h3{color:#fff;margin:0 0 4px}.gx-cta p{margin:0;color:#c7d0e2}
</style>"""

SERVICES = [
 ('RG','GST registration','Regular, composition, casual and non-resident taxable persons, SEZ units, ISD, TDS/TCS deductors and e-commerce operators. Application, query replies and Aadhaar authentication support.'),
 ('AM','Amendment of registration','Core and non-core field amendments, addition of places of business, change of authorised signatory and PPoB changes, as the portal permits.'),
 ('CN','Cancellation and revocation','Application for cancellation, final return, reply to show cause notice and revocation of cancelled registration within the time allowed.'),
 ('R1','GSTR-1 and IFF','Outward supply details, B2B/B2C/exports/credit notes/amendments, HSN summary, monthly or quarterly with the Invoice Furnishing Facility.'),
 ('3B','GSTR-3B and tax payment','Summary return, tax liability, interest, challan (PMT-06), electronic cash and credit ledger management.'),
 ('QR','QRMP scheme','Opt-in or opt-out, monthly payment through PMT-06 and quarterly returns, with the 35 per cent or fixed sum method where applicable.'),
 ('ITC','Input tax credit review','Purchase register against GSTR-2B, blocked credit under Section 17(5), reversals, Rule 42 and 43 workings and supplier follow-up.'),
 ('CM','Composition scheme','CMP-02 opt-in, quarterly CMP-08 statement, annual GSTR-4 and checks on eligibility conditions.'),
 ('EI','E-invoicing and e-way bill','Applicability check, IRN, QR code, e-way bill generation, Part-B update, consolidated e-way bill and monthly reconciliation.'),
 ('RC','Reverse charge and import of services','RCM liability working, self-invoice, payment and ITC claim, with RCMDOM and RCMIMP e-invoice reporting where applicable.'),
 ('AR','Annual return and reconciliation','GSTR-9 and GSTR-9A, reconciliation with books and audited accounts, and GSTR-9C where the Act requires certification by a practising professional.'),
 ('RF','Refunds','Exports, inverted duty structure, excess cash balance and others through RFD-01, with statements, documents and follow-up on RFD-03 and RFD-06 communications.'),
 ('NT','Notices and replies','ASMT-10 scrutiny, DRC-01 and DRC-01A, show cause notices, REG-17 and demand orders. We study the notice, collect records and draft the reply for your approval.'),
 ('AP','Appeals and litigation support','Appeal in APL-01 to the Appellate Authority, pre-deposit working and drafting support. Representation before a Tribunal or Court is through a practising advocate.'),
 ('AU','GST health check and audit support','Review of past returns, ITC, RCM, HSN, place of supply and rate classification, to find and correct errors before the department does.'),
 ('AD','Advisory','Registration strategy, rate and HSN classification, place of supply, contracts, e-commerce and multi-state structures, with a written note on request.'),
]

FLOW = [('Register','Get the right registration, in the right states.'),('Record','Invoices, credit notes and purchases captured accurately.'),('Reconcile','Books against GSTR-1, GSTR-2B and GSTR-3B.'),('File','Returns filed with proof and tax paid on time.'),('Review','Annual return, ITC and health check.'),('Respond','Notices, refunds and appeals handled with records.')]

RETURNS = [
 ('GSTR-1','Outward supplies','Monthly filers. Quarterly filers under QRMP','11th of next month; 13th after the quarter (QRMP)'),
 ('IFF','Invoice Furnishing Facility, B2B invoices of first two months of quarter','QRMP taxpayers, optional','13th of next month'),
 ('GSTR-3B','Summary return and payment of tax','Regular taxpayers','20th of next month; 22nd or 24th after the quarter (QRMP, state-wise)'),
 ('GSTR-2B','Auto-drafted ITC statement','Generated for every regular taxpayer','Generated on the 14th of next month, no filing required'),
 ('CMP-08','Statement and challan of composition taxpayer','Composition taxpayers','18th after the quarter'),
 ('GSTR-4','Annual return of composition taxpayer','Composition taxpayers','30 April after the financial year'),
 ('GSTR-5 and 5A','Non-resident taxable person; OIDAR service provider','Non-resident and OIDAR','13th and 20th of next month'),
 ('GSTR-6','Input Service Distributor','ISD registrations','13th of next month'),
 ('GSTR-7','TDS return','Persons deducting tax at source','10th of next month'),
 ('GSTR-8','TCS return','E-commerce operators','10th of next month'),
 ('GSTR-9 and 9C','Annual return and reconciliation statement','Regular taxpayers, subject to turnover thresholds','31 December after the financial year'),
 ('RFD-01','Refund application','Where a refund is due','Within two years from the relevant date'),
]

ADV = [
 ('01 Dec 2026','Advisory on amendment of Principal Place of Business for taxpayers registered under Rule 14A, 2026'),
 ('01 Dec 2026','Advisory on application for cancellation of registration, 2026'),
 ('01 Dec 2026','Gross and net GST revenue collections for November 2026 (monthly data PDF published by the GST portal)'),
 ('26 Nov 2026','Advisory on RFD-01 enhancements, Notification 05/2026-Central Tax, effective 1 Dec 2026'),
 ('20 Nov 2026','Metro Rail option added for e-way bill, effective 1 Nov 2026'),
 ('17 Nov 2026','Advisory on e-invoicing for RCMDOM and RCMIMP from 1 Jan 2027, Notification 04/2026-Central Tax'),
 ('04 Nov 2026','E-way bill numbering to be 14 and 11 digits from 1 Jan 2027'),
 ('01 Nov 2026','Registration amendment, key changes; composition levy enhancements, Section 10(2A)'),
]

PORTAL = [
 ('GST Portal','https://www.gst.gov.in/','Home, login, search taxpayer'),
 ('News and Advisories','https://services.gst.gov.in/services/advisory/advisoryandreleases','Advisories and releases'),
 ('New Registration','https://reg.gst.gov.in/registration/','Apply for GST registration'),
 ('Track Application Status','https://services.gst.gov.in/services/arnstatus','Track by ARN'),
 ('Create Challan','https://payment.gst.gov.in/payment/','Payment of tax'),
 ('Track Payment Status','https://payment.gst.gov.in/payment/trackpayment','Check a payment'),
 ('GST Law','https://services.gst.gov.in/services/gstlaw/gstlawlist','Acts, rules, notifications'),
 ('Offline Tools','https://www.gst.gov.in/download/returns','Returns offline utilities'),
 ('GST Portal Sitemap','https://services.gst.gov.in/services/sitemap','All portal services'),
]

def build(e):
    a = lambda u: ' href="%s" target="_blank" rel="noopener noreferrer"' % u
    svc = ''.join('<div class="gx-card"><span class="gx-ico">%s</span><h3>%s</h3><p>%s</p></div>' % (i, e(t), e(d)) for i, t, d in SERVICES)
    flow = ''.join('<div><b>%s</b><small>%s</small></div>' % (e(t), e(d)) for t, d in FLOW)
    rows = ''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td><span class="gx-tag">%s</span></td></tr>' % tuple(e(x) for x in r) for r in RETURNS)
    adv = ''.join('<li><time>%s</time><span>%s</span></li>' % (e(d), e(t)) for d, t in ADV)
    por = ''.join('<a%s><b>%s</b><small>%s</small></a>' % (a(u), e(n), e(s)) for n, u, s in PORTAL)
    return CSS + (('<div class="gx">'
     '<section class="gx-sec"><div class="wrap"><p class="gx-eye">GST services</p><h2>Everything GST, under one roof</h2>'
     '<p class="gx-lead">From registration to appeal, we handle the complete GST cycle for proprietors, firms, LLPs and companies, in West Bengal and across states where you hold a registration.</p>'
     '<div class="gx-grid">%s</div></div></section>'
     '<section class="gx-sec alt"><div class="wrap"><p class="gx-eye">How we work</p><h2>Six steps, every month</h2><div class="gx-flow">%s</div></div></section>'
     '<section class="gx-sec"><div class="wrap"><p class="gx-eye">Returns guide</p><h2>GST returns and forms at a glance</h2>'
     '<p class="gx-lead">The standard statutory schedule. Extensions, waivers and state-wise dates are announced by notification, so we confirm the date on the GST portal before every filing.</p>'
     '<div class="gx-tw"><table><thead><tr><th>Form</th><th>What it is</th><th>Who files</th><th>Standard due date</th></tr></thead><tbody>%s</tbody></table></div>'
     '<p class="gx-note">Live due dates for the current period are on the <a href="services.html#compliance-centre">Compliance Centre</a>. Always verify on the official GST portal.</p></div></section>'
     '<section class="gx-sec alt"><div class="wrap"><div class="gx-two"><div><p class="gx-eye">From the official portal</p><h2>Recent GST advisories</h2>'
     '<ul class="gx-list">%s</ul><p class="gx-note">Read on the GST portal news section. See the <a href="news.html">News page</a> for source links, and always rely on the official text.</p></div>'
     '<div><p class="gx-eye">Official links</p><h2>GST portal shortcuts</h2><div class="gx-links">%s</div></div></div></div></section>'
     '<section class="gx-sec"><div class="wrap"><div class="gx-cta"><div><h3>Need GST help this month?</h3><p>Send your question or notice. We will tell you what is needed and the time available.</p></div>'
     '<a class="btn gold" href="contact.html#enquiry">Send an enquiry</a></div></div></section></div>') % (svc, flow, rows, adv, por))
