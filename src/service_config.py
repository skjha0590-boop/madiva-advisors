# -*- coding: utf-8 -*-
"""Single source of truth for the unified Corporate Governance service module.
Stored database keys (service 'MCA_ROC' / 'LLP', category 'MCA/ROC' / 'LLP') are NOT changed; only display labels are."""
NAME = 'Corporate Governance, Entity Formation & Regulatory Compliance'
SHORT = 'Corporate Governance & Regulatory Compliance'
SUB = 'Corporate Governance & Advisory | LLP Formation | Corporate Secretarial Compliance | ROC & MCA Filings | MCA Regulatory Administration'
FILE = 'corporate-governance-compliance.html'
NAV = 'Corporate Governance & Compliance'
TITLE = 'Corporate Governance and ROC Compliance | MADIVA ARTHNITI ADVISORS LLP'
DESC = 'Corporate governance and advisory, LLP formation, corporate secretarial compliance, ROC and MCA filings, director and DIN compliance and verified official MCA resources, from Kolkata.'
SVC_BLURB = 'Corporate governance and advisory, LLP formation, ROC and MCA filings, director and DIN compliance and corporate secretarial support.'
OLD_FILES = ['roc-mca-compliance.html', 'llp-incorporation.html', 'corporate-law.html', 'company-incorporation.html', 'pan-tan-services.html']
REDIRECT_TO = {'pan-tan-services.html': ('tds.html#div-F', 'TDS Compliance, Reconciliation & TRACES Intelligence Centre'), 'llp-incorporation.html': ('llp-company-incorporation.html', 'LLP Registration and Compliance')}
OLD_NAMES = ['Corporate Law and Regulatory Compliance', 'LLP Incorporation', 'ROC and MCA Compliance']
MCA_PROSE = 'MCA and ROC'   # prose
MCA_SHORT = 'MCA / ROC'     # compact chips and tags
# client portal: display labels for stored service keys
PORTAL_SERVICE_LABELS = {'MCA_ROC': NAME, 'LLP': NAME + ' (LLP matters)'}
PORTAL_CATEGORY_LABELS = {'MCA/ROC': MCA_SHORT, 'LLP': 'LLP'}

B = 'https://www.mca.gov.in/content/mca/global/en/'
M = B + 'mca/'
EB = B + 'acts-rules/ebooks/'
FO = B + 'foportal/fologin.html'
L = dict(
 home='https://www.mca.gov.in/', co=M+'e-filing.html', llp=M+'llp-e-filling.html', inc=M+'e-filing/incorporation-change-services.html',
 acts=EB+'acts.html', rules=EB+'rules.html', notif=EB+'notifications.html', circ=EB+'circulars.html',
 master=M+'master-data.html', pub=M+'document-related-services/view-public-documents-v3.html', help=B+'help-faq.html',
 din=M+'e-filing/din-related-forms.html', dsc=M+'dsc-services-v3.html', annual=M+'e-filing/annual-filings.html',
 charge=M+'e-filing/charge-management.html', xbrl=B+'xbrl.html', name=M+'fo-llp-services/company-llp-name-search.html',
 msme=M+'e-filing/complianceServices/MSME.html', fee=M+'fee-and-payment-services.html', status=M+'fo-llp-services/check-annual-filing-status.html', fo=FO)

# divisions: (key, letter, title, icon, intro, [(item, official-link-key or None)])
DIVISIONS = [
 ('A', 'LLP Formation and Corporate Restructuring', 'build', 'LLP incorporation, conversions and restructuring.', [
  ('LLP Incorporation and Name Reservation', 'llp'), ('Partnership Firm to LLP Conversion', 'llp'), ('Company to LLP Conversion', None), ('Corporate Restructuring', None)]),
 ('B', 'Corporate Governance and Advisory', 'scale', 'Documents, resolutions and governance records under the Companies Act, 2013 and the LLP Act, 2008.', [
  ('Companies Act, 2013 Compliance', 'acts'), ('Limited Liability Partnership Act, 2008', 'acts'), ('Memorandum and Articles of Association', None),
  ('LLP Agreement Drafting and Amendments', None), ('Board Meetings and Board Resolutions', None), ('Annual General Meetings and Extraordinary General Meetings', None),
  ('Share Capital Alteration', None), ('Director and Designated Partner Changes', 'din'), ('Corporate Governance Documentation', None)]),
 ('C', 'ROC and MCA Statutory and Event-Based Filings', 'file', 'Annual and event-based filings on the MCA21 portal for companies and LLPs.', [
  ('Annual ROC Filings', 'annual'), ('Financial Statement Filing', 'annual'), ('Annual Return Filing', 'annual'), ('Director KYC and DIN Compliance', 'din'),
  ('Event-Based ROC Filings', 'co'), ('Charge Creation, Modification and Satisfaction', 'charge'), ('XBRL Filing', 'xbrl'), ('MSME and Deposit Reporting', 'msme'),
  ('Beneficial Ownership Reporting', None), ('Company Name Change', 'inc'), ('Registered Office Shifting', 'inc'), ('Striking Off and Company Closure', 'co'),
  ('LLP Annual Return and Statement of Account and Solvency', 'llp'), ('LLP Event-Based Filings', 'llp')]),
 ('D', 'Corporate Secretarial and MCA Regulatory Administration', 'book', 'Statutory records, calendar and monitoring of notifications and filing status.', [
  ('Statutory Registers and Records', None), ('Statutory Documentation', None), ('Corporate Compliance Calendar', 'cc'), ('Secretarial Compliance Support', None),
  ('Regulatory Notifications and Circulars', 'notif'), ('MCA Master Data and Public Document Resources', 'master'), ('Statutory Filing Status Monitoring', 'status')]),
]
LINK_LABEL = dict(inc='Incorporation and change services', name='Check company or LLP name', llp='LLP e-Filing', acts='Acts (MCA e-book)', din='DIN related forms',
 annual='Annual filings', co='Company e-Filing', charge='Charge management', xbrl='XBRL on MCA', msme='MSME return (sign-in)', notif='MCA notifications',
 master='Master data (sign-in)', status='Annual filing status (sign-in)', cc='MADIVA Compliance Centre')
LINK_URL = dict(L); LINK_URL['cc'] = 'services.html#compliance-centre'
OFFICIAL = [
 ('Ministry of Corporate Affairs', 'home', 'portal', 'The official MCA website'),
 ('Company e-Filing', 'co', 'inv', 'MCA21 company forms and services'),
 ('LLP e-Filing', 'llp', 'inv', 'MCA21 LLP forms and services'),
 ('Incorporation and Change Services', 'inc', 'doc', 'Incorporation and change services'),
 ('Companies Act and Rules', 'acts', 'book', 'MCA Acts e-book. Check the Act you need in the list.'),
 ('LLP Act and Rules', 'rules', 'book', 'MCA Rules e-book. Check the LLP Rules in the list.'),
 ('MCA Notifications and Circulars', 'notif', 'bell', 'Notifications; circulars on the next page'),
 ('Company and LLP Master Data', 'master', 'doc', 'Sign-in required'),
 ('Public Documents', 'pub', 'doc', 'Sign-in required'),
 ('MCA Helpdesk', 'help', 'help', 'Help and FAQs'),
]

# ---------------- TDS / TRACES module (tds.html; URL unchanged) ----------------
TDS_NAME = 'TDS Compliance, Reconciliation & TRACES Intelligence Centre'
TDS_SHORT = 'TDS Compliance & Regulatory Intelligence'
TDS_SUB = 'TDS Administration | Tax Credit Reconciliation | Return Compliance | Correction Management | Regulatory Resources'
TDS_FILE = 'tds.html'
TDS_NAV = 'TDS & TRACES'
TDS_TITLE = 'TDS Compliance and TRACES Reconciliation | MADIVA ARTHNITI ADVISORS LLP'
TDS_DESC = 'TDS and TCS return compliance, challan and Form 26AS reconciliation, correction management and verified official TRACES, e-Filing, Protean and OLTAS resources, from Kolkata.'
TDS_BLURB = 'TDS and TCS returns, tax credit reconciliation, TRACES administration, correction management and regulatory resources.'
# stored service key TDS_TCS and category 'TDS/TCS' are unchanged; display labels only
PORTAL_SERVICE_LABELS['TDS_TCS'] = TDS_NAME
IT = 'https://www.incometaxindia.gov.in/'
TL = dict(
 traces='https://traces.tdscpc.gov.in/', efile='https://www.incometax.gov.in/iec/foportal/', tin='https://tinpan.proteantech.in/',
 oltas='https://tin.tin.proteantech.in/oltas/index.html', rpu='https://tinpan.proteantech.in/services/etds-etcs', tan='https://tinpan.proteantech.in/services/tan/tan-downloads',
 act=IT+'income-tax-act-202511', act61=IT+'income-tax-act', rules=IT+'income-tax-rule-2026', rules61=IT+'income-tax-rules',
 notif=IT+'notifications', circ=IT+'circulars', cal=IT+'tax-calendar', info=IT+'tax-information-services', help='https://www.incometax.gov.in/iec/foportal/help', utiitsl='https://www.pan.utiitsl.com/', pantan='https://tinpan.proteantech.in/')
TL_LABEL = dict(traces='TRACES', efile='Income Tax e-Filing', tin='Protean TIN', oltas='OLTAS challan status', rpu='e-TDS/TCS RPU (Protean)', tan='TAN downloads (Protean)',
 act='Income-tax Act, 2025', act61='Income-tax Act, 1961', rules='Income-tax Rules, 2026', rules61='Income-tax Rules, 1962', notif='CBDT notifications', circ='CBDT circulars',
 cal='Tax calendar', info='Tax information services', help='e-Filing help', cc='MADIVA Compliance Centre', ct='Contact us', utiitsl='UTIITSL PAN portal', pantan='Protean PAN and TAN portal')
TL_URL = dict(TL); TL_URL['cc'] = 'services.html#compliance-centre'; TL_URL['ct'] = 'contact.html#enquiry'
TL_INTERNAL = ('cc', 'ct')
TDS_DIVISIONS = [
 ('A', 'TDS and TCS Compliance Administration', 'scale', 'Preparation and filing of deduction and collection statements, with challan and TAN checks.', [
  ('TDS Return Preparation and Filing', 'rpu'), ('TCS Return Preparation and Filing', 'rpu'), ('Quarterly Return Compliance', 'cal'), ('Challan Identification and Verification', 'oltas'),
  ('TDS/TCS Payment Reconciliation', None), ('TAN Administration', 'tan'), ('Deductor Compliance Monitoring', 'cc')]),
 ('B', 'TRACES Portal Administration', 'portal', 'Services on the TRACES portal for deductors and taxpayers. Sign-in on TRACES is with your own credentials.', [
  ('Deductor Portal Services', 'traces'), ('Taxpayer Portal Services', 'traces'), ('Form 16 and Form 16A Downloads', 'traces'), ('Form 16B, 16C and 16D Resources', 'traces'),
  ('Form 26AS Verification', 'efile'), ('TDS Certificate Management', 'traces'), ('Justification Report Downloads', 'traces'), ('Conso File Downloads', 'traces'),
  ('Challan Status Verification', 'oltas'), ('Online Correction Facilities', 'traces')]),
 ('C', 'TDS Reconciliation and Correction Management', 'ret', 'Matching books, challans and credit data, and preparing corrections.', [
  ('TDS Ledger Reconciliation', None), ('Challan and OLTAS Reconciliation', 'oltas'), ('Form 26AS Reconciliation', 'efile'), ('AIS and TIS Information Review', 'efile'),
  ('Short Deduction Identification', None), ('Interest and Late Fee Analysis', None), ('PAN and TAN Mismatch Identification', None), ('Challan Mismatch Identification', None),
  ('TDS Return Error Analysis', None), ('Correction Statement Preparation', 'traces'), ('Default Resolution and Compliance Review', 'traces')]),
 ('D', 'TDS Regulatory and Statutory Intelligence', 'book', 'Law, rules and notifications from the Income Tax Department. Rates, thresholds and dates depend on the period and are confirmed at source.', [
  ('Income-tax Act and TDS Provisions', 'act'), ('TDS and TCS Rules', 'rules'), ('CBDT Notifications and Circulars', 'notif'), ('Applicable TDS Rate Reference', 'info'),
  ('Deduction and Collection Thresholds', 'info'), ('TDS Deposit Due Dates', 'cal'), ('Quarterly Return Due Dates', 'cal'), ('TDS Certificate Issuance Timelines', 'cal'), ('Regulatory Amendments and Updates', 'notif')]),
 ('E', 'Grievance and Compliance Resolution', 'help', 'Help with grievances, notices and demands arising from TDS and TCS filings.', [
  ('TRACES Grievance Management', 'traces'), ('TDS CPC Communication', 'traces'), ('Default and Demand Resolution', 'traces'), ('Deductor Account Assistance', 'traces'),
  ('Taxpayer Credit-Related Assistance', 'efile'), ('Compliance Status Monitoring', 'cc')]),

 ('F', 'PAN & TAN Compliance Management: PAN Services', 'user', 'End-to-End Assistance for PAN and TAN Applications, Modifications, Corrections and Regulatory Documentation. MADIVA prepares and tracks the application; the PAN is issued only by the Income Tax Department through its service providers.', [('New PAN Application – Individual', 'pantan'), ('PAN Application – Company, LLP, Firm and Other Entities', 'pantan'), ('PAN Application for Non-Individual Applicants', 'pantan'), ('PAN Correction and Modification', 'pantan'), ('PAN Name, Date of Birth and Address Correction', 'pantan'), ('PAN Reprint and Replacement', 'pantan'), ('PAN Status Tracking', 'pantan'), ('PAN-Aadhaar Linking Assistance, where applicable', 'pantan'), ('PAN Data Verification and Validation', 'pantan')]),
 ('G', 'PAN & TAN Compliance Management: TAN Services', 'doc', 'TAN applications and changes for deductors and collectors, linked to TDS and TCS return compliance.', [('New TAN Application', 'pantan'), ('TAN Application for Companies, LLPs, Firms and Other Deductors', 'pantan'), ('TAN Correction and Modification', 'pantan'), ('TAN Details Update', 'pantan'), ('TAN Status Tracking', 'pantan'), ('TAN Verification and Validation', 'tin'), ('TAN-related Documentation Assistance', 'pantan')]),
]
TDS_OFFICIAL = [
 ('TRACES', 'traces', 'portal', 'TDS Reconciliation Analysis and Correction Enabling System'),
 ('Income Tax e-Filing', 'efile', 'portal', 'Income Tax Department e-Filing portal'),
 ('Protean TIN Services', 'tin', 'doc', 'TIN, TAN and e-TDS/TCS services'),
 ('OLTAS Challan Status', 'oltas', 'track', 'Challan status inquiry'),
 ('CBDT Notifications', 'notif', 'bell', 'Income Tax Department notifications'),
 ('CBDT Circulars', 'circ', 'bell', 'Income Tax Department circulars'),
 ('Income-tax Act, 2025', 'act', 'book', 'In force from 1 April 2026'),
 ('Income-tax Act, 1961 and Rules', 'act61', 'book', 'For periods before 1 April 2026'),
 ('UTIITSL PAN Services', 'utiitsl', 'user', 'PAN application service provider (private company)'),
]

# ---------------- Income Tax module (income-tax.html; URL unchanged) ----------------
IT_NAME = 'Income Tax & Direct Tax Regulatory Intelligence'
IT_SUB = 'Tax Administration | Return Filing | Assessment | Regulatory Compliance'
IT_FILE = 'income-tax.html'
IT_TITLE = IT_NAME + ' | MADIVA ARTHNITI ADVISORS LLP'
IT_BLURB = 'Income tax return filing, tax computation and assessment, appeals, direct tax administration and verified official resources.'
PORTAL_SERVICE_LABELS['ITR'] = IT_NAME

# ---------------- West Bengal taxation module (west-bengal-taxation.html) ----------------
WB_NAME = 'West Bengal Taxation & State Revenue Compliance'
WB_SUB = 'Comprehensive State-Level Taxation, Professional Tax Administration and Regulatory Compliance Solutions'
WB_FILE = 'west-bengal-taxation.html'
WB_TITLE = WB_NAME + ' | MADIVA ARTHNITI ADVISORS LLP'
WB_DESC = 'West Bengal professional tax, State GST, legacy commercial tax matters, GRIPS payments and verified official West Bengal Government tax resources, from Kolkata.'
WB_BLURB = 'West Bengal professional tax, State GST compliance, legacy commercial tax matters, GRIPS payments and official State resources.'
CT = 'https://comtax.wb.gov.in/'
WL = dict(
 home='https://wb.gov.in/', ctd=CT, pt='https://professiontax.wb.gov.in/', fin='https://finance.wb.gov.in/', grips='https://wbifms.gov.in/GRIPS/', silpa='https://silpasathi.wb.gov.in/',
 gacts=CT+'GST/GST_Acts_Rules/gst_acts_rules.html', gnot=CT+'GST/GST_Notifications/gst_notification_type.html', gtc=CT+'GST/GST_Trade_Circulars/gst_trade_circulars.html',
 ggoi=CT+'GST/GST_GOI_Circulars/gst_goi_circulars.html', gcct=CT+'GST/GST_CCT_Order/gst_cct_order.html', gfaq=CT+'GST/GST_FAQ/gst_faq.html',
 gst='https://www.gst.gov.in/', cc='services.html#compliance-centre', ct='contact.html#enquiry', gstp='gst-consultancy.html')
WL_LABEL = dict(home='West Bengal Government', ctd='Directorate of Commercial Taxes', pt='Professional Tax portal', fin='Finance Department', grips='GRIPS', silpa='Silpasathi',
 gacts='WBGST Acts and Rules', gnot='WB GST notifications', gtc='WB trade circulars', ggoi='Government of India circulars (via WB CTD)', gcct="Commissioner's orders", gfaq='GST FAQs (WB CTD)',
 gst='GST Portal', cc='Compliance Centre', ct='Contact us', gstp='MADIVA GST page')
WL_INT = ('cc', 'ct', 'gstp')
WB_DIVISIONS = [
 ('A', 'West Bengal Professional Tax', 'scale', 'State tax on professions, trades, callings and employments. Registration, deduction, payment and return on the State Professional Tax portal.', [
  ('New Enrolment and Registration', 'pt', 0), ('Employer Registration', 'pt', 0), ('Professional Tax Payment', 'grips', 0), ('Employee-wise Professional Tax Deduction', None, 0),
  ('Monthly Tax Deposit Compliance', 'pt', 0), ('Annual Professional Tax Return', 'pt', 0), ('Enrolment and Registration Certificate', 'pt', 0), ('Amendment and Cancellation', 'pt', 0),
  ('Professional Tax Reconciliation', None, 0), ('Outstanding Demand and Notice Assistance', 'ctd', 0)]),
 ('B', 'West Bengal GST and State Tax', 'ret', 'West Bengal State GST (SGST) work and State-level GST references. General GST services are on our GST page and are not repeated here.', [
  ('West Bengal SGST Compliance', 'gstp', 0), ('WBGST Act and Rules', 'gacts', 0), ('State GST Notifications and Circulars', 'gnot', 0), ('GST Registration and Amendments', 'gst', 0),
  ('GST Returns and Reconciliation', 'gstp', 0), ('State GST Notices and Replies', 'gstp', 0), ('Intra-State E-Way Bill Regulations', 'gnot', 0), ('GST Refund and Grievance Support', 'gst', 0),
  ('State GST Rate Notifications', 'gnot', 0)]),
 ('C', 'West Bengal Commercial Taxes (Legacy)', 'book', 'Legacy and limited-applicability services. These laws apply, if at all, only to particular periods, goods or pending matters, and are not current taxes for most businesses. Applicability is confirmed case by case.', [
  ('Legacy VAT Compliance', 'ctd', 1), ('CST Registration and Returns', 'ctd', 1), ('WBST Compliance', 'ctd', 1), ('Legacy Entry Tax Records and Compliance', 'ctd', 1),
  ('Commercial Tax E-Payments', 'grips', 1), ('Tax Refund and Grievance Services', 'ctd', 1), ('Historical Tax Records and Forms', 'ctd', 1), ('Applicable State Tax Laws and Notifications', 'gnot', 1)]),
 ('D', 'West Bengal Government Revenue and Payments', 'pay', 'Payments to the State Government through GRIPS, with challan checks and record keeping.', [
  ('GRIPS Online Tax Payments', 'grips', 0), ('Government Revenue Challans', 'grips', 0), ('State Government Fees and Deposits', 'grips', 0), ('Commercial Tax Payments', 'grips', 0),
  ('Professional Tax Payment Resources', 'pt', 0), ('Payment Challan Verification and Record Keeping', None, 0)]),
]
# (title, link key, description). Deep links only where listed on the official Directorate home page; other laws point to the department site.
WB_LAW = [
 ('West Bengal State Tax on Professions, Trades, Callings and Employments Act, 1979', 'pt', 'Professional tax law. Check the Act and Rules on the Professional Tax portal.'),
 ('West Bengal Goods and Services Tax Act and Rules', 'gacts', 'Acts and Rules page of the Directorate of Commercial Taxes'),
 ('West Bengal GST Notifications', 'gnot', 'State GST notifications'),
 ('West Bengal GST Trade Circulars', 'gtc', 'Circulars for trade'),
 ('Circulars from Government of India', 'ggoi', 'Listed by the Directorate of Commercial Taxes'),
 ("Commissioner's Orders", 'gcct', 'Orders of the Commissioner of Commercial Taxes'),
 ('West Bengal VAT Act and legacy provisions', 'ctd', 'Legacy law. Find it on the Directorate website.'),
 ('Central Sales Tax Act, where applicable', 'ctd', 'Legacy law. Find it on the Directorate website.'),
 ('West Bengal Finance Acts', 'fin', 'Finance Department of the State Government'),
 ('State Tax Rules, Notifications and Government Orders', 'fin', 'Finance Department and Directorate websites'),
]
WB_OFFICIAL = [
 ('West Bengal Government', 'home', 'portal', 'Official State Government website'),
 ('Directorate of Commercial Taxes', 'ctd', 'scale', 'State tax administration, GST and legacy taxes'),
 ('Professional Tax Portal', 'pt', 'doc', 'Enrolment, return and payment'),
 ('Finance Department', 'fin', 'book', 'Finance Acts, orders and notifications'),
 ('GRIPS', 'grips', 'pay', 'Government Receipt Portal System'),
 ('Silpasathi', 'silpa', 'track', 'State online single window services'),
]
PORTAL_SERVICE_LABELS['WB_TAX'] = WB_NAME
