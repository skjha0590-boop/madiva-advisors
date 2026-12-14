# -*- coding: utf-8 -*-
"""Single source of truth for the unified Corporate Governance service module.
Stored database keys (service 'MCA_ROC' / 'LLP', category 'MCA/ROC' / 'LLP') are NOT changed; only display labels are."""
NAME = 'Corporate Governance, Entity Formation & Regulatory Compliance'
SHORT = 'Corporate Governance & Regulatory Compliance'
SUB = 'Company Incorporation | LLP Formation | Corporate Secretarial Compliance | ROC Filings | MCA Regulatory Administration'
FILE = 'corporate-governance-compliance.html'
NAV = 'Corporate Governance & Compliance'
TITLE = NAME + ' | MADIVA ARTHNITI ADVISORS LLP'
DESC = 'Company and LLP incorporation, corporate law and governance, ROC and MCA filings, corporate secretarial support and verified official MCA resources, from Kolkata.'
SVC_BLURB = 'Company and LLP formation, corporate law and governance, ROC and MCA filings and corporate secretarial compliance in one module.'
OLD_FILES = ['roc-mca-compliance.html', 'llp-incorporation.html', 'corporate-law.html']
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
 ('A', 'Corporate Structuring and Entity Formation', 'build', 'Choice of entity, incorporation and name reservation, conversions and restructuring.', [
  ('Private Limited Company Incorporation', 'inc'), ('Public Limited Company Incorporation', 'inc'), ('One Person Company (OPC)', 'inc'),
  ('Section 8 Company Incorporation', 'inc'), ('Producer Company Incorporation', 'inc'), ('Company Name Reservation', 'name'),
  ('LLP Incorporation and Name Reservation', 'llp'), ('Partnership Firm to LLP Conversion', 'llp'), ('Company to LLP Conversion', None), ('Corporate Restructuring', None)]),
 ('B', 'Corporate Law and Governance', 'scale', 'Documents, resolutions and governance records under the Companies Act, 2013 and the LLP Act, 2008.', [
  ('Companies Act, 2013 Compliance', 'acts'), ('Limited Liability Partnership Act, 2008', 'acts'), ('Memorandum and Articles of Association', None),
  ('LLP Agreement Drafting and Amendments', None), ('Board Meetings and Board Resolutions', None), ('Annual General Meetings and Extraordinary General Meetings', None),
  ('Share Capital Alteration', None), ('Director and Designated Partner Changes', 'din'), ('Registered Office Changes', 'inc'), ('Corporate Governance Documentation', None)]),
 ('C', 'ROC and MCA Statutory Filings', 'file', 'Annual and event-based filings on the MCA21 portal for companies and LLPs.', [
  ('Annual ROC Filings', 'annual'), ('Financial Statement Filing', 'annual'), ('Annual Return Filing', 'annual'), ('Director KYC and DIN Compliance', 'din'),
  ('Event-Based ROC Filings', 'co'), ('Charge Creation, Modification and Satisfaction', 'charge'), ('XBRL Filing', 'xbrl'), ('MSME and Deposit Reporting', 'msme'),
  ('Beneficial Ownership Reporting', None), ('Company Name Change', 'inc'), ('Registered Office Shifting', 'inc'), ('Striking Off and Company Closure', 'co'),
  ('LLP Annual Return and Statement of Account and Solvency', 'llp'), ('LLP Event-Based Filings', 'llp')]),
 ('D', 'Corporate Secretarial and Regulatory Administration', 'book', 'Statutory records, calendar and monitoring of notifications and filing status.', [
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
TDS_TITLE = TDS_NAME + ' | MADIVA ARTHNITI ADVISORS LLP'
TDS_DESC = 'TDS and TCS return compliance, challan and Form 26AS reconciliation, correction management and verified official TRACES, e-Filing, Protean and OLTAS resources, from Kolkata.'
TDS_BLURB = 'TDS and TCS returns, tax credit reconciliation, TRACES administration, correction management and regulatory resources.'
# stored service key TDS_TCS and category 'TDS/TCS' are unchanged; display labels only
PORTAL_SERVICE_LABELS['TDS_TCS'] = TDS_NAME
IT = 'https://www.incometaxindia.gov.in/'
TL = dict(
 traces='https://traces.tdscpc.gov.in/', efile='https://www.incometax.gov.in/iec/foportal/', tin='https://tinpan.proteantech.in/',
 oltas='https://tin.tin.proteantech.in/oltas/index.html', rpu='https://tinpan.proteantech.in/services/etds-etcs', tan='https://tinpan.proteantech.in/services/tan/tan-downloads',
 act=IT+'income-tax-act-202511', act61=IT+'income-tax-act', rules=IT+'income-tax-rule-2026', rules61=IT+'income-tax-rules',
 notif=IT+'notifications', circ=IT+'circulars', cal=IT+'tax-calendar', info=IT+'tax-information-services', help='https://www.incometax.gov.in/iec/foportal/help')
TL_LABEL = dict(traces='TRACES', efile='Income Tax e-Filing', tin='Protean TIN', oltas='OLTAS challan status', rpu='e-TDS/TCS RPU (Protean)', tan='TAN downloads (Protean)',
 act='Income-tax Act, 2025', act61='Income-tax Act, 1961', rules='Income-tax Rules, 2026', rules61='Income-tax Rules, 1962', notif='CBDT notifications', circ='CBDT circulars',
 cal='Tax calendar', info='Tax information services', help='e-Filing help', cc='MADIVA Compliance Centre', ct='Contact us')
TL_URL = dict(TL); TL_URL['cc'] = 'services.html#compliance-centre'; TL_URL['ct'] = 'contact.html#enquiry'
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
]

# ---------------- Income Tax module (income-tax.html; URL unchanged) ----------------
IT_NAME = 'Income Tax & Direct Tax Regulatory Intelligence'
IT_SUB = 'Tax Administration | Return Filing | Assessment | Regulatory Compliance'
IT_FILE = 'income-tax.html'
IT_TITLE = IT_NAME + ' | MADIVA ARTHNITI ADVISORS LLP'
IT_BLURB = 'Income tax return filing, tax computation and assessment, appeals, direct tax administration and verified official resources.'
PORTAL_SERVICE_LABELS['ITR'] = IT_NAME
