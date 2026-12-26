# Stage 5: author, dates, applicable law, official sources, illustration and service links for the 8 Insights articles.
# Facts only. Illustrations use hypothetical figures and are labelled as such. No rates, thresholds or due dates are stated here.
AUTHOR_NAME = 'Sumit Kumar Jha'
AUTHOR_LABEL = 'Sumit Kumar Jha, Founder – MADIVA'
UPDATED = '2026-12-24'
MONTHS = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
def fmt(d):
    y, m, dd = d.split('-'); return '%d %s %s' % (int(dd), MONTHS[int(m) - 1], y)
GST_LAW = 'Central Goods and Services Tax Act, 2017 and the CGST Rules, 2017, read with the State GST Acts and the notifications in force for the tax period concerned.'
IT_LAW = 'FY 2025-26 (AY 2026-27) is governed by the Income-tax Act, 1961. From 1 April 2026 (tax year 2026-27) the Income-tax Act, 2025 applies. Use the Act that applies to the year in question.'
ROC_LAW = 'Companies Act, 2013 and Limited Liability Partnership Act, 2008, with the rules and forms in force for the financial year concerned.'
GSTP = ('GST Portal', 'https://www.gst.gov.in/')
CBIC = ('CGST Act and Rules, CBIC Tax Information Portal', 'https://taxinformation.cbic.gov.in/')
R14A = ('Rule 14A, CGST Rules, 2017 (CBIC)', 'https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/rules/cgst_rules/active/chapter3/rule_14A.html')
ITP = ('Income Tax e-Filing portal', 'https://www.incometax.gov.in/')
ITD = ('Income Tax Department', 'https://incometaxindia.gov.in/')
MCA = ('Ministry of Corporate Affairs', 'https://www.mca.gov.in/')
TRC = ('TRACES (TDS)', 'https://www.tdscpc.gov.in/')
EXTRAS = {
 'itc-reconciliation': dict(law=GST_LAW, sources=[GSTP, CBIC],
  ex='Illustration (hypothetical figures): the purchase register shows Rs 1,00,000 of tax credit for the month but GSTR-2B shows Rs 88,000. List the Rs 12,000 gap supplier by supplier. Some invoices may not yet be reported by the supplier, some may belong to another month, and some may carry a different GSTIN. Each item needs its own action before the return is filed.',
  svc=[('gst-reconciliation-services.html','GST reconciliation services'),('gst-return-filing.html','GST return filing')]),
 'gst-registration-documents': dict(law=GST_LAW, sources=[GSTP, CBIC, R14A],
  ex='Illustration: a proprietor working from rented premises keeps the rent agreement, the owner\'s consent letter and a recent utility bill ready, and checks that the address is written the same way on every document. Some applicants may qualify for the optional electronic route under Rule 14A, which has its own conditions, including Aadhaar authentication; see the rule on the CBIC portal.',
  svc=[('gst-registration.html','GST registration services'),('gst-consultancy.html','GST consultancy')]),
 'ais-26as-before-filing': dict(law=IT_LAW, sources=[ITP, ITD],
  ex='Illustration (hypothetical): the AIS shows savings bank interest from two banks, but your records list only one. Check the passbook. If the entry is correct, include it in income. If it is wrong, record your feedback on the portal before filing.',
  svc=[('ais-tis-26as-reconciliation.html','AIS, TIS and Form 26AS reconciliation'),('income-tax-return-filing.html','Income tax return filing')]),
 'tax-regime-factors': dict(law=IT_LAW, sources=[ITP, ITD],
  ex='Illustration: two people with the same salary can get different answers because one pays a home loan and invests under deductions and the other claims none. Only a computation under each regime with actual figures for the year gives a reliable comparison.',
  svc=[('income-tax-return-filing.html','Income tax return filing'),('tax-consultant-kolkata.html','Tax consultant in Kolkata')]),
 'annual-roc-filings': dict(law=ROC_LAW, sources=[MCA],
  ex='Illustration: a private company with a 31 March year-end lists the annual general meeting, the financial statements filing, the annual return and director KYC as separate calendar items, each with its own owner, instead of one item called "ROC".',
  svc=[('llp-company-incorporation.html','LLP registration and compliance'),('corporate-governance-compliance.html','Corporate governance and ROC compliance')]),
 'compliance-calendar': dict(law='General business practice. Each obligation follows the law and the due date notified for it; confirm dates on the official portals.', sources=[GSTP, ITP, MCA, TRC],
  ex='Illustration: one calendar row reads "TDS deposit | owner: accounts | status: challan number recorded". The status changes only when proof of payment is attached.',
  svc=[('master-compliance-calendar.html','Master compliance calendar'),('tax-consultant-kolkata.html','Tax consultant in Kolkata')]),
 'month-end-close': dict(law='Accounting practice guidance, not a statutory provision. Statutory dues follow the laws that apply to them.', sources=[GSTP, TRC],
  ex='Illustration: the bank reconciliation on the last working day shows a cheque issued in March that cleared in April. It is listed as an unpresented cheque with its date and party, not left as an unexplained difference.',
  svc=[('accounting-bookkeeping.html','Accounting and bookkeeping'),('audit-financial-reporting.html','Financial statements and audit support')]),
 'bank-loan-financials': dict(law='General guidance. Lender requirements differ; follow the lender\'s checklist. Tax and GST records follow the laws that apply to them.', sources=[GSTP, ITP],
  ex='Illustration: if turnover in the financial statements, the GST returns and the bank statements differ, prepare a short reconciliation note before submitting the papers to the lender.',
  svc=[('audit-financial-reporting.html','Financial statements and audit support'),('accounting-bookkeeping.html','Accounting and bookkeeping')]),
}
def block(sid, e):
    x = EXTRAS[sid]
    src = ''.join('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (u, e(l)) for l, u in x['sources'])
    svc = ''.join('<li><a href="%s">%s</a></li>' % (h, e(l)) for h, l in x['svc'])
    return ('<h2>Applicable law and period</h2><p>%s</p><h2>Example</h2><p>%s</p>'
            '<h2>Official sources</h2><ul>%s</ul><p class="muted">Links open the official websites. Check the current text there before acting.</p>'
            '<h2>Related services</h2><ul>%s</ul>') % (e(x['law']), e(x['ex']), src, svc)
