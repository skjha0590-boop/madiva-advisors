# -*- coding: utf-8 -*-
# Central brand configuration (single source for brand names used in titles, header, legal notices)
BRAND = dict(brand='MADIVA ARTHNITI ADVISORS\u2122', short='MADIVA', legal='MADIVA ARTHNITI ADVISORS LLP',
             tm_class='35', tm_status='Not yet registered. Application for registration in Class 35 is being pursued.',
             tm_appno='', tm_regno='')
# All public copy. Anything marked [CONFIRM] in CONFIRM_LIST must be approved by the firm before going live.
CFG = dict(
    name='MADIVA ARTHNITI ADVISORS LLP', short='MADIVA', former='',
    tag='Tax, compliance and accounting advisors, Kolkata',
    llpin='ACE-8422', gstin='19AAUFJ0829Q1ZE',
    phone='9051234504', phone_disp='+91 90512 34504', wa='919051234504',
    email='info@madiva.in',

    addr1='3rd Floor, Flat No. 3D, Block 1, BSA Nagar Housing Complex Phase 1, Holding No. 366, Malipara, Santanu Bastralay, Boral',
    city='Kolkata', pin='700154', state='West Bengal',
    hours='Monday to Saturday, 9:00 AM - 6:00 PM',
    partner='Sumit Kumar Jha',
)
CFG['addr'] = '%s, %s - %s, %s' % (CFG['addr1'], CFG['city'], CFG['pin'], CFG['state'])

ICONS = {
 'gst':'<path d="M5 19L19 5"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/>',
 'tax':'<path d="M7 3h8l4 4v14H7z"/><path d="M15 3v4h4"/><path d="M10 12h6M10 16h6"/>',
 'acc':'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M12 12h2M16 12h0M8 16h2M12 16h2"/>',
 'aud':'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 'roc':'<path d="M4 21V8l8-5 8 5v13"/><path d="M9 21v-6h6v6"/>',
 'inc':'<circle cx="12" cy="12" r="9"/><path d="M12 7v10M7 12h10"/>',
 'dsc':'<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="9" cy="12" r="2"/><path d="M13 11h5M13 14h3"/>',
 'reg':'<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 'fs':'<path d="M4 4h16v16H4z"/><path d="M4 9h16M9 9v11"/>',
 'tds':'<path d="M12 3v18M17 7H9.5a3 3 0 0 0 0 6h5a3 3 0 0 1 0 6H6"/>',
}
SERVICES = [  # (title, short, icon, page)
 ('GST Registration and Returns','New registration, amendments, monthly and quarterly returns, reconciliations and notice replies.','gst','gst-consultancy.html'),
 ('Income Tax & Direct Tax Regulatory Intelligence','Return filing, tax computation and assessment, appeals and direct tax administration.','tax','income-tax.html'),
 ('TDS Compliance, Reconciliation & TRACES Intelligence Centre','TDS and TCS returns, tax credit reconciliation, TRACES administration and correction management.','tds','tds.html'),
 ('Accounting and Bookkeeping','Day-to-day books, reconciliations, accounts reports and organised records kept ready for GST, tax and audit.','acc','accounting-bookkeeping.html'),
 ('Financial Statements','Balance sheet, profit and loss and notes prepared in the format that suits your entity.','fs','audit-financial-reporting.html'),
 ('Statutory and Tax Audit Support','Schedules, reconciliations and working papers prepared for the auditor.','aud','audit-financial-reporting.html'),
 ('Company and LLP Incorporation','Name approval, incorporation filings, agreements and post-incorporation registrations.','inc','llp-company-incorporation.html'),
 ('Corporate Governance, Entity Formation & Regulatory Compliance','Corporate governance and advisory, LLP formation, ROC and MCA filings, director and DIN compliance and corporate secretarial support.','roc','corporate-governance-compliance.html'),
 ('Digital Signature Certificates','Class 3 DSC for individuals and organisations, for filings and e-tendering.','dsc','digital-signature-certificate.html'),
 ('Business Registration and Advisory','Udyam, trade licence, FSSAI, import-export code and other registrations, with practical advice.','reg','llp-company-incorporation.html'),
]
PAGES = {
'gst-consultancy.html': dict(
 nav='GST Consultancy', title='GST Consultancy in Kolkata | MADIVA ARTHNITI ADVISORS LLP',
 desc='GST registration, GSTR-1 and GSTR-3B returns, annual return support, ITC reconciliation, refunds and notice replies from MADIVA ARTHNITI ADVISORS LLP, Kolkata.',
 h1='GST Consultancy', icon='gst',
 intro='From the first registration to the annual return, we keep your GST records consistent with your books and your filings on time. We prepare the returns and reconciliations; you keep a clear record of what was filed and why.',
 handles=[('GST registration','New registration, amendment of registration details, and cancellation or revocation where needed.'),
  ('Periodic returns','Preparation and filing of GSTR-1 and GSTR-3B, including the quarterly (QRMP) option where you have opted for it.'),
  ('Input tax credit','Matching of purchase records with GSTR-2B and follow-up on mismatches before the return is filed.'),
  ('Annual return support','Preparation of GSTR-9 and the reconciliation statement. Where GSTR-9C certification applies, it is issued by a practising Chartered Accountant or Cost Accountant.'),
  ('Refunds','Preparation of refund applications with supporting statements and documents.'),
  ('Notices and replies','Study of the notice, collection of records and drafting of the reply for your review.')],
 docs=['PAN of the business or proprietor and proof of constitution','Address proof of the principal place of business and owner or rent documents','Bank account details and cancelled cheque','Sales and purchase records for the period','Previous GST returns, if already registered'],
 faq=[('Who needs GST registration?','Registration becomes mandatory when aggregate turnover crosses the prescribed threshold, and in certain cases such as specified inter-state supplies or e-commerce operators, whatever the turnover. The threshold depends on the kind of supply and the state, so we check your facts before advising.'),
  ('Which returns does a regular taxpayer file?','Most regular taxpayers file GSTR-1 for outward supplies and GSTR-3B as the summary return and tax payment. Some taxpayers can opt for the quarterly scheme. We confirm which applies to you.'),
  ('Can you help if I received a GST notice?','Yes. Send us the notice and the related records. We will explain what is being asked, the time available to respond, and prepare a draft reply for your approval.')]),
'income-tax.html': dict(
 nav='Income Tax', title='Income Tax Return Filing, Kolkata | MADIVA ARTHNITI ADVISORS LLP',
 desc='Income tax return filing, advance tax, computation, AIS/26AS reconciliation and notice support for individuals, firms, LLPs and companies in Kolkata.',
 h1='Income Tax', icon='tax',
 intro='We prepare and file income tax returns for individuals, proprietors, firms, LLPs and companies, under the Income-tax Act, 1961 for earlier years and the Income-tax Act, 2025 where it applies.',
 handles=[('Income tax returns','Computation and filing, with reconciliation to AIS and Form 26AS.'),
  ('Advance tax','Estimate of tax payable during the year so instalments are planned and paid on time.'),
  ('Tax regime advice','Comparison of the old and new regimes for individuals, on your actual numbers.'),
  ('Business and professional income','Computation from books, including presumptive taxation where it is available to you.'),
  ('Tax audit support','Data and schedules for the tax audit report. The report itself is signed only by a practising Chartered Accountant.'),
  ('Notices and intimations','Review of intimations and notices, and a draft response with supporting working.')],
 docs=['PAN and Aadhaar details; portal login is used only with your consent and is never published','Form 16 or income details, bank statements and investment proofs','Books of account or profit and loss summary for business income','Previous return and any notices received'],
 faq=[('Which return form applies to me?','It depends on who you are and the kind of income you earn. We select the correct form after seeing your income details, because a wrong form can make a return defective.'),
  ('Do you file returns for companies and LLPs?','Yes. We prepare the computation and return, and coordinate with your auditor where an audit report is required.'),
  ('Can you help with an income tax notice?','Yes. Send the notice and related records. We explain what is asked, the time to respond, and prepare a draft reply for your approval.')]),
'tds.html': dict(
 nav='TDS & TCS', title='TDS and TCS Compliance, Kolkata | MADIVA ARTHNITI ADVISORS LLP',
 desc='TDS and TCS return preparation, TAN registration, challan matching, TDS certificates and default correction for businesses in Kolkata.',
 h1='TDS and TCS', icon='tds',
 intro='We prepare deduction and collection statements, match challans and help you correct defaults, so that deductees get their credit and you avoid notices and late fees.',
 handles=[('TDS statements','Preparation and filing of quarterly TDS statements (Forms 24Q, 26Q, 27Q and their equivalents under the Income-tax Act, 2025).'),
  ('TCS statements','Preparation of Form 27EQ and the equivalent statements for collectors.'),
  ('TAN','Application for TAN and corrections to TAN details.'),
  ('Challan and rate checks','Matching of challans with deductions, and checks on rates and sections applied.'),
  ('Certificates','Issue of TDS certificates after the statement is processed.'),
  ('Default correction','Review of demand and default notices, and correction statements where needed.')],
 docs=['TAN and TRACES details','Deductee list with PAN, amounts paid and tax deducted, section-wise','Challan details for each deposit','Previous statements filed and any default notices'],
 faq=[('What do you need for a TDS return?','Deductee details with PAN, amounts paid and deducted, section-wise details and the challans used to deposit the tax. Challan amounts must match exactly.'),
  ('What happens if TDS is deposited or filed late?','Interest and late filing fees apply as per the Act. We track due dates and help you correct earlier defaults.'),
  ('Do you handle quarterly filing for us?','Yes, on a regular engagement we prepare each quarter and remind you of due dates.')]),
'accounting-bookkeeping.html': dict(
 nav='Accounting & Bookkeeping', title='Accounting and Bookkeeping Services, Kolkata | MADIVA ARTHNITI ADVISORS LLP',
 desc='Accounting and bookkeeping in Tally, bank and ledger reconciliations, accounts reports and organised record keeping for businesses in Kolkata, from MADIVA ARTHNITI ADVISORS LLP.',
 h1='Accounting and Bookkeeping', icon='acc',
 intro='Clean books make every other compliance easier. We write up your accounts in TallyPrime or Excel, reconcile them regularly, keep your records in order and give you reports you can read.',
 handles=[('Regular bookkeeping','Entry of sales, purchases, receipts, payments and journals from your documents.'),
  ('Reconciliations','Bank, debtor, creditor and GST reconciliations so differences are found early.'),
  ('Year-end closing','Adjustments, provisions and schedules so that the books are ready for audit and financial statements.'),
  ('Accounts reports and MIS','Trial balance, ledger, bank and outstanding statements, ageing, and monthly management reports, prepared on an agreed schedule.'),
  ('Record management','Vouchers, bills, bank statements and returns filed and indexed by period and party, so that any document can be found quickly for GST, tax or audit. We advise on how long each kind of record should be kept under the law that applies to you.'),
  ('Clean-up of old books','Review and correction of books that were not kept up to date.')],
 docs=['Sales and purchase invoices','Bank statements and cash vouchers','Existing records and files, if any, for us to index','Opening balances or last year financial statements','GST and TDS returns, if filed','Details of loans, fixed assets and other balances'],
 faq=[('Do you work in Tally?','Yes. We work in TallyPrime and can also maintain books in Excel when that suits the business.'),
  ('Do you keep our records?','We organise and index the records you give us and tell you what to keep and for how long. Original documents stay with you unless we agree otherwise in writing.'),
  ('How often are the books updated?','As agreed with you, usually monthly, so that GST and TDS filings use up-to-date books.'),
  ('Can you fix books that are months behind?','Yes. We first review what is missing, agree a plan and timeline with you, and then post and reconcile.')]),
'audit-financial-reporting.html': dict(
 nav='Audit & Financial Reporting', title='Audit Support and Financial Statements | MADIVA ARTHNITI ADVISORS LLP',
 desc='Preparation of financial statements and notes, and statutory and tax audit support schedules for companies, LLPs, firms and proprietors, from MADIVA ARTHNITI ADVISORS LLP.',
 h1='Audit and Financial Reporting', icon='aud',
 intro='We prepare financial statements in the format that suits your entity, and we prepare the schedules and reconciliations your auditor asks for. Audit and attestation reports are signed only by a practising Chartered Accountant.',
 handles=[('Financial statements','Balance sheet, profit and loss account and notes, prepared as required for companies, LLPs, partnership firms, proprietors and individuals.'),
  ('Supporting schedules','Fixed asset schedule, ageing of debtors and creditors, loan and related-party schedules, and reconciliations with returns and statements.'),
  ('Audit support','Collection of documents, replies to audit queries and coordination with the auditor during statutory and tax audits.'),
  ('Cash flow and ratios','Cash flow statement and key ratios where required.'),
  ('XBRL support','Preparation of data for XBRL filing with the Ministry of Corporate Affairs, where applicable.')],
 docs=['Trial balance or Tally data for the year','Bank statements and bank confirmations','Fixed asset, loan and investment records','Return copies for GST, TDS and income tax','Previous year audited financial statements'],
 faq=[('Do you issue the audit report?','No. The audit report and any attestation are issued only by a practising Chartered Accountant appointed for the purpose. We prepare the financial statements and supporting data and assist during the audit.'),
  ('Which format do you follow?','Companies follow the format required by the Companies Act, 2013. Other entities follow the applicable ICAI guidance and the needs of the user of the statements, such as a bank.'),
  ('How long does it take?','It depends on the state of your books. We confirm the timeline after reviewing the trial balance and records.')]),
'roc-mca-compliance.html': dict(
 nav='ROC & MCA Compliance', title='ROC and MCA Compliance, Kolkata | MADIVA ARTHNITI ADVISORS LLP',
 desc='Annual ROC filings (AOC-4, MGT-7), LLP Form 11 and Form 8, director KYC, auditor appointment, event-based forms and Digital Signature Certificates, from MADIVA ARTHNITI ADVISORS LLP.',
 h1='ROC and MCA Compliance', icon='roc',
 intro='We keep companies and LLPs compliant with the Registrar of Companies, prepare the forms, and flag due dates ahead of time so that late fees are avoided.',
 handles=[('Companies: annual filings','Financial statements (AOC-4) and annual return (MGT-7 or MGT-7A), with board resolutions and the directors report.'),
  ('LLPs: annual filings','Statement of Account and Solvency (Form 8) and Annual Return (Form 11).'),
  ('Event-based filings','Appointment or cessation of directors and auditors, change of registered office, change of name, and other event-based forms.'),
  ('Director KYC and returns','DIR-3 KYC, deposit returns and similar periodic filings where applicable.'),
  ('Statutory records','Minutes, resolutions and registers prepared for review and signature.'),
  ('Digital Signature Certificates','Class 3 Digital Signature Certificates for individuals and organisations, needed for MCA, GST, income tax and tender filings.')],
 docs=['Certificate of incorporation, PAN and current registered office proof','Latest financial statements and, for companies, the auditor details','Director and partner details with PAN and identity proof','Board or partner resolutions, where already passed','Mobile number and email linked to each DSC holder'],
 faq=[('What happens if an annual filing is late?','Late filing attracts additional fees for each day of delay, and directors may face other consequences. We track due dates and prepare early so you can avoid this.'),
  ('Who signs the forms?','Forms are signed digitally by the directors or partners with their DSC. Where law requires certification by a practising Chartered Accountant or Company Secretary, that professional signs it.'),
  ('How long does a DSC take?','It depends on verification by the certifying authority. We guide you through the application and the video or document verification steps.')]),
'llp-company-incorporation.html': dict(
 nav='LLP & Company Incorporation', title='LLP Registration and Compliance in Kolkata | MADIVA ARTHNITI ADVISORS LLP',
 desc='LLP registration, LLP agreement, annual LLP filings, partner changes and private limited company incorporation in Kolkata, from MADIVA ARTHNITI ADVISORS LLP.',
 h1='LLP Registration and Compliance', icon='inc',
 intro='We help you choose the right structure, register an LLP or a private limited company, and then keep the LLP compliant with the Registrar every year. LLP registration and LLP compliance are handled on this one page.',
 handles=[('Choosing the structure','Plain comparison of proprietorship, partnership, LLP and private limited company for your situation.'),
  ('Private limited company','Name application, digital signatures, incorporation filing through SPICe+, memorandum and articles, and PAN and TAN.'),
  ('LLP','Name reservation, incorporation through FiLLiP, LLP agreement and its filing with the Registrar.'),
  ('LLP annual compliance','Statement of Account and Solvency (Form 8) and Annual Return (Form 11), with due dates tracked for each year. Due dates are set by the Ministry of Corporate Affairs and are confirmed from the official source before we advise you.'),
  ('LLP changes during the year','Filings for change of partners or designated partners, changes in the LLP agreement, change of registered office or name, and KYC of designated partners where applicable.'),
  ('LLP tax and audit linkage','Income tax return of the LLP and coordination with the appointed auditor where an audit applies, using financial statements prepared by us.'),
  ('Partnership firm and proprietorship','Preparation of the partnership deed and registrations for a proprietorship.'),
  ('Post-incorporation steps','GST registration, bank account support, statutory registers and first-year compliance calendar.'),
  ('Other registrations','Udyam, trade licence, FSSAI, import-export code and similar registrations, as the business requires.')],
 docs=['PAN, identity and address proof of each director or partner','Passport-size photographs and a signature specimen','Proof of the registered office with a no-objection letter from the owner','Proposed names and the business activity','Capital contribution and shareholding or profit-sharing details'],
 faq=[('Do you handle LLP compliance after registration?','Yes. We prepare the annual LLP filings, the filings for changes in partners, agreement, office or name, and track the due dates. Forms that need a practising professional\'s certificate are certified by that professional.'),
  ('LLP or private limited company?','It depends on funding plans, the number of owners, compliance appetite and how you intend to grow. We explain the trade-offs and the ongoing compliance of each before you decide.'),
  ('What is needed for the registered office?','Proof of address such as a recent utility bill and, if the premises are not owned, a rent agreement and a no-objection letter from the owner.'),
  ('Do you also handle registrations after incorporation?','Yes. We can arrange GST registration, Udyam and other registrations, and set up a compliance calendar for the first year.')]),
}
DISCLAIMER = ('For general information only; not professional advice. Work reserved for practising Chartered Accountants or Company Secretaries is carried out by independent practising professionals. Portfolio figures are approximate.')
CONFIRM_LIST = [
 'Domain name (madiva.in provisional) and whether it is available and bought',
 'Office hours (placeholder shown)',
 
 
 'All service descriptions, including audit support, XBRL, refunds and notice replies',
 'WhatsApp number (9051234504 is used for both call and WhatsApp)',
 'Google Maps pin: confirm the map location is correct for the office',
 'Google Search Console and Analytics IDs (not added)']

TEAM = [
 dict(name='Sumit Kumar Jha', role='Founder | Designated Partner', exp='Accounts, taxation and financial compliance, about fifteen years',
  bio="Leads the firm's taxation, GST, accounting, audit-support and corporate compliance practice and is the principal point of contact for most engagements. His career spans audit practice, corporate finance and independent advisory work."),
 dict(name='Khushbu Jha', role='Co-Founder | Designated Partner', exp='Compliance and documentation support, about six years',
  bio='Oversees the compliance and documentation side of the practice: complete records for every engagement, every obligation tracked, and timely reminders and follow-up for clients.'),
]
STATS=[('1000+','Income tax clients','Individuals, firms, companies, HUFs'),('150','GST registrations','Across eleven states'),('100+','TDS & TCS deductors','Quarterly compliance'),
 ('50+','Companies & LLPs','Corporate law compliance'),('21+','Years combined','Partner experience'),('6','Practice areas','Under one roof')]
VALUES=[('Integrity','Honest advice, even when it is not what a client wants to hear.'),('Confidentiality','Client information is used only for the client\'s work and never shared without consent.'),
 ('Accuracy','Every figure traced to reconciled records; every working documented.'),('Timeliness','Obligations tracked in advance; clients reminded early; work finished on time.'),
 ('Transparency','We explain what we are doing, why, what it costs and what we need.'),('Continuity','Long-term relationships built on knowing each client\'s history, people and systems.')]
APART=['Partner-led delivery: clients work directly with the people doing and reviewing their work.','Validation before filing: mismatches are resolved first, not after a notice arrives.','The right law for the right period: every matter is checked against the provisions in force for that period.','Audit-ready records: workings an auditor or tax officer can rely on without rework.','Clear professional limits: work reserved for practising Chartered Accountants or Company Secretaries is done by independent practising professionals.']
SERVE=['Owner-managed businesses','Private companies','LLPs & firms','Growing enterprises','Professionals','Individuals & HUFs','Institutions & trusts','Multi-state businesses']
INDUSTRIES=['Transport & logistics','Pharma & healthcare','Trading & distribution','Manufacturing','Garments & textiles','Real estate & leasing','Tea, oil & allied','Export & import','Food & beverages','Fuel retail','Technology & services','Education']
STATES=['West Bengal','Jharkhand','Assam','Karnataka','Maharashtra','Bihar','Meghalaya','Punjab','Tamil Nadu','Haryana','Andhra Pradesh']
MODELS=[('Annual retainer','All recurring compliance for the year: accounts, GST, TDS, income tax and corporate filings, with periodic reviews.'),('Assignment','A defined deliverable: a registration, an annual filing, a set of accounts or a notice reply.'),('Event support','Incorporation, name change, partner or director changes, office shift, bank finance.'),('Periodic review','Review of books, GST credit, TDS and records, with a written list of corrections.')]
PROMISES=[('Partner-led','Handled and reviewed by a partner'),('Law-accurate','Right law, right period'),('Validation first','Errors resolved before filing'),('Confidential','Your data stays yours'),('On time','Tracked early, finished early'),('One team','Tax, GST, accounts, corporate law')]
ARTHNITI=('Arthniti is a Sanskrit and Hindi word formed from Artha, meaning wealth, economy and well-being, and Niti, meaning policy, principle and sound judgement. Together, Arthniti signifies the principled and well-planned management of wealth. Advisors describes our role: to guide, explain and support, so that clients can take informed decisions with confidence.')
TAGLINE='Intelligence in Finance. Excellence in Business.'

CONFIRM_LIST+=['Whether Udyam number, trade licence number, PAN and DPINs (printed in the PDF profile) may appear on the website: currently NOT shown','Website statistics are taken from the firm\'s Corporate Profile PDF (round figures)']
# role titles shown on About page: revision 2
