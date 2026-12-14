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
