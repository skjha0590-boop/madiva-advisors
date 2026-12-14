# Homepage "MADIVA Professional Expertise" showcase: 8 categories mapped to EXISTING service pages only.
import html
e=html.escape
IC={
'tax':'<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h4"/>',
'gst':'<path d="M4 5h16v14H4z"/><path d="M8 15l8-6"/><circle cx="9" cy="9" r="1"/><circle cx="15" cy="15" r="1"/>',
'law':'<path d="M12 3v18M5 7h14"/><path d="M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0z"/><path d="M8 21h8"/>',
'acc':'<path d="M5 4h14v16H5z"/><path d="M8 8h8M8 12h3M13 12h3M8 16h3M13 16h3"/>',
'aud':'<circle cx="10" cy="10" r="6"/><path d="M15 15l6 6"/><path d="M7.5 10l2 2 3.5-4"/>',
'pf':'<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><path d="M17 11a3 3 0 1 0 0-6M21 20a5 5 0 0 0-4-5"/>',
'wb':'<path d="M12 21s7-6 7-12a7 7 0 0 0-14 0c0 6 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>',
'biz':'<path d="M3 8h18v12H3z"/><path d="M9 8V5h6v3M3 13h18"/>'}
# (key, title, description, page, [(service, url)])
CATS=[
('tax','Income Tax & Direct Taxation','Returns, computations, TDS/TCS and notice support.','income-tax.html',[
 ('Income Tax Return Filing','income-tax.html'),('Tax Computation and Planning','income-tax.html'),('Advance Tax Compliance','income-tax.html'),
 ('TDS and TCS Returns','tds.html'),('PAN and TAN Application and Correction','tds.html#div-F'),('Tax Notices and Assessment Support','income-tax.html'),
 ('Tax Audit Assistance','audit-support.html'),('AIS, TIS and Form 26AS Reconciliation','income-tax.html'),('TRACES Compliance','tds.html')]),
('gst','GST & Indirect Taxation','Registration, returns, reconciliation, ITC and notices.','gst-consultancy.html',[
 (s,'gst-consultancy.html') for s in ['GST Registration and Amendments','GSTR-1 and GSTR-3B','GSTR-9 and GSTR-9C','GST Reconciliation','Input Tax Credit Management','E-Invoicing and E-Way Bills','LUT Filing','GST Notices and Replies','GST Refund Assistance']]),
('law','Corporate Law, ROC & MCA','Company and LLP formation, annual filings and governance.','corporate-governance-compliance.html',[
 ('Company Incorporation','llp-company-incorporation.html'),('LLP Formation','llp-company-incorporation.html')]+
 [(s,'corporate-governance-compliance.html') for s in ['Annual ROC Compliance','MCA Filings','Director KYC and DIN','Board Resolutions and Minutes','MOA and AOA Amendments','Share Capital Alterations','Corporate Governance','Statutory Registers','LLP Form 8 and Form 11']]),
('acc','Accounting & Financial Reporting','Books, financial statements, reconciliations and MIS.','accounting-bookkeeping.html',[
 ('Bookkeeping and Accounting','accounting-bookkeeping.html'),('Financial Statements','audit-financial-reporting.html'),('Balance Sheet and Profit & Loss','audit-financial-reporting.html'),
 ('Accounts Finalisation','audit-financial-reporting.html'),('Bank Reconciliation','accounting-bookkeeping.html'),('Ledger Scrutiny','accounting-bookkeeping.html'),
 ('MIS Reporting','management-reporting.html'),('TallyPrime Accounting','accounting-bookkeeping.html'),('Payroll Accounting','payroll-professional-tax.html')]),
('aud','Audit & Assurance','Coordination and documentation support for audits and reviews.','audit-support.html',[
 (s,'audit-support.html') for s in ['Internal Audit Support','Statutory Audit Coordination','Tax Audit Assistance','Financial Statement Review','Internal Financial Control Documentation','Compliance Audit','Financial Due Diligence Support']]),
('pf','PF, ESI & Labour Compliance','EPFO and ESIC registration, monthly filings and records.','payroll-professional-tax.html#social-security',[
 (s,'payroll-professional-tax.html#social-security') for s in ['EPFO Registration','Monthly ECR Filing','PF Contribution Compliance','ESIC Registration','Monthly ESIC Contributions','Employee Compliance','Applicable Labour Law Documentation']]),
('wb','West Bengal State Tax & Regulatory Compliance','Professional Tax, state resources and GRIPS payment links.','west-bengal-taxation.html',[
 (s,'west-bengal-taxation.html') for s in ['West Bengal Professional Tax','Professional Tax Enrolment','Employer Registration','Applicable Professional Tax Payments','Professional Tax Returns','West Bengal GST Resources','State Tax Notifications','GRIPS Government Payment Resources']]),
('biz','Business Formation & Regulatory Advisory','Registrations, structuring and corporate health checks.','business-advisory.html',[
 ('Business Registration','llp-company-incorporation.html'),('MSME/Udyam Registration','msme-udyam-registration.html'),('Import Export Code Assistance','icegate-import-export-services.html'),
 ('Business Structuring','business-advisory.html'),('Regulatory Documentation','business-advisory.html'),('Financial Advisory','business-advisory.html'),
 ('Corporate Compliance Health Checks','corporate-governance-compliance.html')]),
]
def panel():
    h=['<aside class="sx" aria-labelledby="sx-h"><div class="sx-top"><img src="assets/logo.png" alt="MADIVA ARTHNITI ADVISORS LLP" width="64" height="64"><div><h2 id="sx-h">MADIVA PROFESSIONAL EXPERTISE</h2><p>Integrated Taxation, Corporate Governance, Accounting &amp; Regulatory Solutions.</p></div></div>',
       '<div class="sx-s"><label class="sr" for="sx-q">Search professional services</label><input id="sx-q" type="search" placeholder="Search services, e.g. GSTR-9, Form 8, PF" autocomplete="off"><span class="sx-n" id="sx-n" role="status" aria-live="polite"></span></div>',
       '<div class="sx-body" id="sx-body">']
    for i,(k,t,d,page,items) in enumerate(CATS,1):
        h.append('<section class="sx-c" data-c="%d"><h3><button type="button" class="sx-b" aria-expanded="false" aria-controls="sx-p%d" id="sx-t%d"><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">%s</svg><span class="sx-tt"><b><i>%02d</i> %s</b><small>%s</small></span><em class="sx-ct">%d</em><svg class="sx-ch" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 9l6 6 6-6"/></svg></button></h3>'
          '<div class="sx-p" id="sx-p%d" role="region" aria-labelledby="sx-t%d" hidden><ul>%s</ul><a class="sx-go" href="%s">Open %s page &rarr;</a></div></section>'%(
          i,i,i,IC[k],i,e(t).replace('&amp;','&amp;'),e(d),len(items),i,i,''.join('<li><a href="%s">%s</a></li>'%(u,e(s)) for s,u in items),page,e(t)))
    h.append('<p class="sx-none" id="sx-none" hidden>No matching service. Try another word or <a href="contact.html#enquiry">send us an enquiry</a>.</p></div>')
    h.append('<a class="sx-all" href="services.html">View All Professional Services &rarr;</a></aside>')
    return ''.join(h)
