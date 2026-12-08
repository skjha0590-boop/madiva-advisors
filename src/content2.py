# -*- coding: utf-8 -*-
# Data for the premium redesign. No client names, awards, memberships or testimonials are claimed anywhere.
# Photographs: free-licence images from Unsplash (hot-linked, Unsplash License). Keys below are Unsplash photo ids.
U='https://images.unsplash.com/%s?auto=format&fit=crop&w=%d&q=70'
PH={
 'hero':'photo-1431540015161-0bf868a2d407','about':'photo-1571624436279-b272aff752b5','story':'photo-1497366811353-6870744d04b2',
 'why':'photo-1559136555-9303baea8ebd','method':'photo-1519389950473-47ba0277781c','cta':'photo-1497366754035-f200968a6e72',
 'contact':'photo-1542744173-8e7e53415bb0','resources':'photo-1505664194779-8beaceb93744','insights':'photo-1486406146926-c627a92ad1ab',
 'services':'photo-1454165804606-c3d57bc86b40','industries':'photo-1565793298595-6a879b1d9492','tech':'photo-1644088379091-d574269d422f',
 'gst':'photo-1556740714-a8395b3bf30f','tax':'photo-1628348068343-c6a848d2b6dd','tds':'photo-1551288049-bebda4e38f71',
 'acc':'photo-1454165804606-c3d57bc86b40','fs':'photo-1526628953301-3e589a6a8b74','aud':'photo-1450101499163-c8848c66ca85',
 'inc':'photo-1522071820081-009f0129c71c','llp':'photo-1521791136064-7986c2920216','roc':'photo-1505664194779-8beaceb93744',
 'law':'photo-1603796846097-bee99e4a601f','adv':'photo-1517048676732-d65bc937f952','mis':'photo-1590283603385-17ffb3a7f29f',
 'manufacturing':'photo-1717386255773-1e3037c81788','trading':'photo-1565793298595-6a879b1d9492','healthcare':'photo-1631549916768-4119b2e5f926',
 'infra':'photo-1541888946425-d81bb19240f5','realestate':'photo-1580587771525-78b9dba3b914','garments':'photo-1489987707025-afc232f7ea0f',
 'logistics':'photo-1601584115197-04ecc0da31d7','retail':'photo-1481437156560-3205f6a55735','prof':'photo-1542744173-8e7e53415bb0',
 'startup':'photo-1557804506-669a67965ba0',
 'a1':'photo-1758691737543-09a1b2b715fa','a2':'photo-1606836591695-4d58a73eba1e','a3':'photo-1556740758-90de374c12ad','a4':'photo-1582407947304-fd86f028f716',
 'a5':'photo-1479839672679-a46483c0e7c8','a6':'photo-1568952433726-3896e3881c65','a7':'photo-1638262052640-82e94d64664a','a8':'photo-1521737852567-6949f3f9f2b5',
}
# ---------------- Navigation ----------------
SERVICE_LIST=[ # (file, menu label, image key, short text)
 ('gst-consultancy.html','GST Advisory and Compliance','gst','Registration, returns, reconciliations, notices and annual return support.'),
 ('income-tax.html','Income Tax Advisory and Return Filing','tax','Return filing, computation, advance tax planning and notice support.'),
 ('tds.html','TDS and TCS Compliance','tds','Quarterly statements, challan matching, certificates and correction support.'),
 ('accounting-bookkeeping.html','Accounting and Bookkeeping','acc','Day-to-day books, reconciliations and month-end discipline in TallyPrime.'),
 ('audit-financial-reporting.html','Financial Statements and Reporting','fs','Financial statements, notes and schedules prepared for review and filing.'),
 ('audit-support.html','Audit Support and Assurance Coordination','aud','Working papers, queries and coordination with your independent auditors.'),
 ('company-incorporation.html','Company Incorporation','inc','Planning and documentation for a new private limited company.'),
 ('llp-incorporation.html','LLP Incorporation','llp','Structuring, agreement and registration of a new LLP.'),
 ('roc-mca-compliance.html','ROC and MCA Compliance','roc','Annual filings, event-based forms and director and KMP matters.'),
 ('corporate-law.html','Corporate Law and Regulatory Compliance','law','Resolutions, registers, minutes and statutory records for companies and LLPs.'),
 ('business-advisory.html','Business Advisory','adv','Structuring, compliance planning and decision support for owners.'),
 ('management-reporting.html','Management Reporting','mis','MIS packs, cost and ratio analysis, and cash and funding views.'),
]
INDUSTRY_LIST=[
 ('manufacturing','Manufacturing','manufacturing'),('trading','Trading and Distribution','trading'),('healthcare','Healthcare and Pharmaceuticals','healthcare'),
 ('infrastructure','Infrastructure and Construction','infra'),('real-estate','Real Estate','realestate'),('garments-textiles','Garments and Textiles','garments'),
 ('transport-logistics','Transport and Logistics','logistics'),('retail-wholesale','Retail and Wholesale','retail'),
 ('professional-services','Professional Services','prof'),('startups','Startups and Emerging Businesses','startup'),
]
INSIGHT_CATS=['GST Updates','Income Tax Updates','MCA and ROC Updates','Regulatory Developments','Accounting and Audit Insights','Business and Finance Articles']
ABOUT_MENU=[('about.html#who','Who We Are'),('about.html#approach','Our Approach'),('about.html#values','Our Values'),('about.html#team','Leadership and Team'),('about.html#why','Why Choose MADIVA')]
RESOURCE_MENU=[('resources.html#calendar','Compliance Calendar'),('resources.html#gst','GST Resources'),('resources.html#income-tax','Income Tax Resources'),('resources.html#mca','MCA Resources'),('tools.html','Tools and Quick Guides'),('state-tax-guide.html','State-wise Tax Guide'),('resources.html#portals','Useful Government Portals'),('resources.html#faq','Frequently Asked Questions')]
CONTACT_MENU=[('contact.html#address','Office Address'),('contact.html#phone','Phone'),('contact.html#whatsapp','WhatsApp'),('contact.html#email','Email'),('contact.html#map','Google Maps'),('contact.html#enquiry','Enquiry Form')]

# ---------------- New service pages (same structure as PAGES in content.py) ----------------
NEWPAGES={
'audit-support.html':dict(nav='Audit Support',title='Audit Support and Assurance Coordination, Kolkata | MADIVA ARTHNITI ADVISORS LLP',desc='Working papers, schedules and query responses prepared for your independent auditors. Audit support and coordination in Kolkata.',h1='Audit Support and Assurance Coordination',img='aud',
 intro='We prepare the records, schedules and explanations your independent auditors ask for, and coordinate the process so that the audit closes on time and without surprises.',
 handles=[('Audit-ready records','Ledgers, schedules, confirmations and supporting files organised before the auditors arrive.'),('Working paper support','Reconciliations, ageing, fixed asset and loan schedules prepared with control checks.'),('Query management','A single list of auditor queries tracked, answered and documented.'),('Tax audit data','Information compiled for tax audit forms as required, for the audit to be carried out by your independent practising auditor.'),('Management representation inputs','Facts and figures assembled for representations the management is asked to give.'),('Post-audit follow-up','Closing of observations and incorporation of agreed adjustments in the books.')],
 docs=['Trial balance and ledgers for the period','Bank statements and loan statements','Sales, purchase and expense registers','GST, TDS and income tax reconciliations','Fixed asset register and prior year audited accounts'],
 faq=[('Do you conduct the audit?','No. We support you in preparing for audit. Work reserved for practising Chartered Accountants or Company Secretaries is carried out by independent practising professionals.'),('Can you coordinate with my auditor?','Yes. With your consent we respond to queries and share schedules directly with your auditor.'),('Will this reduce audit observations?','Good records reduce avoidable queries. The audit opinion remains the independent auditor\'s decision.')]),
'company-incorporation.html':dict(nav='Company Incorporation',title='Company Incorporation in Kolkata | MADIVA ARTHNITI ADVISORS LLP',desc='Planning, documentation and filing support for incorporating a private limited company. Kolkata.',h1='Company Incorporation',img='inc',
 intro='A company is a long-term structure. We help you decide whether it is the right one, prepare the documents correctly, and set up the compliance that follows incorporation.',
 handles=[('Structure selection','A discussion of companies, LLPs and other structures against your goals, liability and tax position.'),('Name and documents','Proposed names, objects, Memorandum and Articles and director details prepared for filing.'),('Incorporation filing','Preparation and filing of the incorporation application with digital signatures as required.'),('Post-incorporation set-up','PAN, TAN, bank account support, registers, auditor appointment and first board matters.'),('Registrations','GST, Udyam and other registrations as applicable to your business.'),('Compliance onboarding','A calendar of annual and event-based filings from day one.')],
 docs=['PAN and address proof of each proposed director and shareholder','Recent photograph and specimen details as required','Proof of the registered office address with consent of the owner','Proposed company names and business objects','Digital signature certificates of directors'],
 faq=[('How long does incorporation take?','The time depends on the name approval, documents and processing by the authorities. We cannot guarantee a timeline.'),('How many directors are needed?','The minimum number depends on the type of company. We confirm this against current law when we take up the work.'),('Do you guarantee approval?','No. Approval is the decision of the authorities. We prepare and file complete, accurate applications.')]),
'llp-incorporation.html':dict(nav='LLP Incorporation',title='LLP Incorporation in Kolkata | MADIVA ARTHNITI ADVISORS LLP',desc='Structuring, LLP agreement and registration support for a new Limited Liability Partnership in Kolkata.',h1='LLP Incorporation',img='llp',
 intro='A Limited Liability Partnership combines a partnership\'s flexibility with limited liability. We help you structure, document and register it, and keep it compliant afterwards.',
 handles=[('Structuring','Partners, contributions, profit sharing and the roles of designated partners.'),('LLP agreement','A written agreement covering rights, duties, admission, retirement and exit.'),('Registration filing','Name reservation, incorporation filing and the agreement filing as required.'),('Post-registration set-up','PAN, TAN, bank account support and GST or other registrations as applicable.'),('Changes in LLP','Change of name, partners, registered office and contribution.'),('Annual compliance','Annual return and statement of accounts and solvency, with reminders.')],
 docs=['PAN and address proof of each partner','Digital signature certificates of designated partners','Proof of the registered office and owner\'s consent','Proposed LLP names and business objects','Agreed capital contribution and profit-sharing details'],
 faq=[('Who should consider an LLP?','Owner-managed and professional businesses often consider it. We compare it with other structures before you decide.'),('Does an LLP need an audit?','That depends on turnover and contribution limits in current law. We confirm the position for your case.'),('Can a partnership convert to an LLP?','Conversion is possible under the law. We assess the requirements and tax aspects with you.')]),
'corporate-law.html':dict(nav='Corporate Law',title='Corporate Law and Regulatory Compliance, Kolkata | MADIVA ARTHNITI ADVISORS LLP',desc='Resolutions, registers, minutes and statutory records for companies and LLPs. Corporate law compliance support in Kolkata.',h1='Corporate Law and Regulatory Compliance',img='law',
 intro='Companies and LLPs must be able to show that decisions were taken properly and records kept correctly. We prepare the documents and registers that prove it.',
 handles=[('Board and member resolutions','Drafting of notices, resolutions and minutes for routine and special matters.'),('Statutory registers','Preparation and updating of registers and records required by law.'),('Appointment and cessation','Director, auditor and key managerial personnel appointments and changes.'),('Share capital matters','Allotment, transfer and related documentation, subject to review by qualified professionals where required.'),('Related-party and loan records','Documentation and disclosures supported with the data you provide.'),('Compliance review','A periodic review of what is due and what has been done.')],
 docs=['Constitutional documents and latest filings','Existing registers and minute books','Details of directors, partners and shareholders','Prior year financial statements','Specific facts of the matter requiring documentation'],
 faq=[('Can you draft board resolutions?','Yes. We prepare drafts. Work reserved for practising Chartered Accountants or Company Secretaries is carried out by independent practising professionals.'),('Do you give legal opinions?','No. We provide compliance and documentation support. For legal opinions we recommend a qualified legal professional.'),('Can you maintain statutory registers for us?','Yes, we can prepare and keep them updated from the information you provide.')]),
'business-advisory.html':dict(nav='Business Advisory',title='Business Advisory, Kolkata | MADIVA ARTHNITI ADVISORS LLP',desc='Structuring, compliance planning and decision support for business owners in Kolkata.',h1='Business Advisory',img='adv',
 intro='Owners make better decisions when numbers and compliance are in order. We give practical, written advice on structure, compliance and finances, based on your actual records.',
 handles=[('Structure and entity choice','Proprietorship, partnership, LLP or company: a reasoned comparison for your situation.'),('Compliance planning','A year-ahead calendar of filings, payments and reviews for each entity.'),('Registrations and licences','Identifying the registrations your business needs and arranging them.'),('Bank finance support','Financial statements, projections and documentation prepared for loan proposals.'),('Cost and margin review','Simple analysis of where margin is earned and lost.'),('Succession and restructuring support','Documentation support for changes in constitution, merger of entities and similar events.')],
 docs=['Latest financial statements and returns','Details of existing entities and registrations','A short note of your goals and concerns','Bank and loan statements where relevant','Major contracts or agreements relevant to the question'],
 faq=[('Is this a one-time engagement?','Both are possible: a defined piece of advice, or an ongoing annual arrangement.'),('Do you guarantee tax savings?','No. We explain options and their consequences. The decision and the outcome remain with you and the authorities.'),('Do you give investment advice?','No. We do not provide investment or financial product advice.')]),
'management-reporting.html':dict(nav='Management Reporting',title='Management Reporting and MIS, Kolkata | MADIVA ARTHNITI ADVISORS LLP',desc='MIS packs, ratio analysis and cash flow views for owners and managers. Management reporting in Kolkata.',h1='Management Reporting',img='mis',
 intro='Year-end accounts tell you what happened. Monthly management reports tell you what is happening. We turn your books into short reports an owner can act on.',
 handles=[('Monthly MIS pack','Profit and loss, balance sheet and key schedules, with comparison to prior periods.'),('Ratio and trend analysis','Margins, working capital days and other measures that matter for your business.'),('Receivables and payables ageing','Who owes you, whom you owe, and what is overdue.'),('Cash flow views','Short-term cash position and simple projections from your own data.'),('Budget versus actual','Budgets and variance explanations where you maintain them.'),('Dashboards in Excel','Clear, formula-driven workbooks with control checks.')],
 docs=['Accounting data (Tally or Excel) for the period','Bank statements','Debtor and creditor details','Budgets or targets if any','The measures you want to track'],
 faq=[('How often are reports prepared?','Monthly or quarterly, as you prefer.'),('Do you need access to my software?','We work from exports or backups that you share. We do not alter your data without your instruction.'),('Can reports be used for bank review?','They can support discussions, but statutory financial statements remain the formal document for lenders.')]),
}
# ---------------- Industry pages ----------------
IND={
'manufacturing':('Manufacturing','Factories carry heavy compliance: inventory, input credit, job work and power or fuel costs. We keep the numbers and filings reliable.',['Inventory valuation and stock records','GST input credit on goods, packing and services','Job work and branch or unit-wise accounts','TDS on contractors, rent and professional fees','Fixed asset schedules and depreciation','Statutory and bank-ready financial statements'],['Item-wise stock and cost review','GST reconciliation across units and states','Monthly MIS: margin, wastage and working capital']),
'trading':('Trading and Distribution','Trading firms live on margins and credit cycles. Clean books and timely GST are central to their cash and their reputation.',['Purchase and sales reconciliation with GSTR-2B','Debtor and creditor ageing and credit control','Stock records and valuation','E-invoicing and e-way bill requirements where applicable','Multi-state registrations','Quarterly TDS and annual accounts'],['Monthly reconciliation of books, GST and bank','Ageing reports for collection follow-up','Margin analysis by product and customer']),
'healthcare':('Healthcare and Pharmaceuticals','Pharmacies, clinics and distributors deal with fast-moving stock, licences and mixed tax treatment. We help keep records orderly.',['Tax treatment of different supplies','Batch and expiry-linked stock records','Purchase and sales reconciliation','Professional fee and rent TDS','Licence-related documentation support','Annual accounts and bank finance papers'],['GST classification review for your product mix','Stock and margin reports','Compliance calendar for your entities']),
'infrastructure':('Infrastructure and Construction','Contracts run for long periods with retention, running bills and subcontractors. We keep billing, tax and accounts aligned.',['Contract-wise accounting and revenue recognition support','GST and TDS on works contracts and subcontractors','Retention money and running bill tracking','Equipment and fixed asset records','Joint venture and consortium documentation support','Financial statements for tenders and bank limits'],['Project-wise profitability reports','Subcontractor TDS and GST tracking','Statements prepared for tender and bank requirements']),
'real-estate':('Real Estate','Property businesses involve large values, long cycles and special tax rules. Careful documentation matters more than speed.',['Rental income, GST and TDS on rent','Development projects: cost and revenue records','Property-related registrations and renewals','Loan and interest accounting','Partnership, LLP and company structures for holding property','Financial statements and tax returns'],['Rent roll and receivables tracking','Property-wise income and cost reports','Structure review with your professional advisers']),
'garments-textiles':('Garments and Textiles','Seasonal sales, stock-heavy operations and job work make timing and reconciliations important.',['Stock and job work records','GST on fabrics, garments and services','Sales returns and credit notes','Debtor ageing for wholesale customers','TDS on fees and rent','Annual accounts and bank documents'],['Season-wise sales and stock reports','Reconciliation of purchases and returns','Working capital and ageing review']),
'transport-logistics':('Transport and Logistics','Freight businesses face vehicle costs, driver and fuel expenses and special GST provisions. We keep trip-wise and party-wise records tidy.',['GST on goods transport services and applicable treatment','TDS on freight, hire and contractors','Vehicle, loan and insurance records','Party-wise freight and advance tracking','Branch accounts across states','Annual accounts and audit support'],['Trip and vehicle-wise cost review','Freight receivable ageing','Compliance calendar for TDS, GST and returns']),
'retail-wholesale':('Retail and Wholesale','High transaction volumes and thin margins need disciplined daily records and reconciliations.',['Daily sales and cash reconciliation','Billing software and tax invoice requirements','Stock valuation and shrinkage review','Payment gateway and bank reconciliation','GST returns and input credit','Annual accounts and returns'],['Store or branch-wise reports','Reconciliation of sales, payment gateways and bank','Seasonal working capital planning']),
'professional-services':('Professional Services','Consultants and firms need correct invoicing, TDS handling and clean partner accounts.',['GST and TDS on professional fees','Partner capital and current accounts','LLP or partnership agreement compliance','Receivables and advance handling','Tax planning discussion for partners and owners','Annual accounts and returns'],['Invoice and receipt tracking','Partner account statements','Annual compliance calendar']),
'startups':('Startups and Emerging Businesses','Early-stage businesses need the right structure, registrations and habits from the start, without heavy cost.',['Choosing a structure and incorporating it','Registrations: GST, Udyam and others as applicable','Bookkeeping set-up that scales','TDS, payroll-related and GST compliance','Founder and shareholder documentation support','Financial statements and MIS for investors and lenders'],['A starter compliance calendar','Simple monthly MIS','Documentation support for share and funding events']),
}
# ---------------- Insights: evergreen guides (no news, no notifications, no fabricated legal provisions) ----------------
ARTICLES=[
('itc-reconciliation','GST Updates','Why your books, GSTR-2B and GSTR-3B should agree','a1','2026-12-08','A short guide to input tax credit reconciliation and the habits that prevent mismatches.',
 ['Input tax credit is claimed in your return, but it depends on what your suppliers have reported. A regular comparison of your purchase books with the auto-generated statement on the GST portal shows where your claim and your suppliers\' filings differ.','The useful habit is monthly, not annual. Differences found within weeks are easy to resolve with the supplier. Differences found after a year are slow, uncertain and sometimes expensive.','Keep a simple reconciliation sheet: invoices in books but not on the portal, invoices on the portal but not in books, and value or tax differences. Follow up each category with the supplier and keep the correspondence on file.','Rules on credit eligibility, reversal and time limits change from time to time. Check the current provisions or ask us before relying on a general guide.']),
('gst-registration-documents','GST Updates','GST registration: documents to keep ready','a2','2026-12-08','A practical checklist of what the registration process usually asks for.',
 ['Whether registration is required depends on the nature of supply, the turnover and the state. We confirm this against current law for your case.','For most applicants the process asks for the PAN of the business or proprietor, proof of constitution, identity and photographs of the promoters or partners, proof of the principal place of business, and bank account details.','The address proof, and the owner\'s consent if the premises are not owned, are the documents most often queried. Keep them consistent with the name and address in other records.','After registration, set up a monthly routine for invoices, returns and payments. A registration without a routine becomes a notice later.']),
('ais-26as-before-filing','Income Tax Updates','Check AIS and Form 26AS before you file','a3','2026-12-08','Why comparing your records with the tax department\'s statements comes first.',
 ['The Annual Information Statement and Form 26AS show what the department has recorded about your income, tax deducted and certain transactions. Filing without looking at them risks a mismatch notice.','Compare each entry with your own records: salary, interest, dividends, professional receipts, securities and property transactions. If an entry is wrong, respond on the portal through the feedback facility before filing.','Terminology, forms and sections are changing as the Income-tax Act, 2025 comes into use. We apply the law relevant to the year for which the return is filed.','Keep supporting documents for every entry you rely on, including bank statements and contract notes.']),
('tax-regime-factors','Income Tax Updates','Choosing between tax regimes: factors to compare','a7','2026-12-08','What to compute before deciding, instead of following a rule of thumb.',
 ['The right regime depends on your income, deductions, exemptions and investments for the year. A rule of thumb is not a substitute for a computation.','Compute tax under each available regime using your actual numbers, including deductions you would claim under one and not the other. Compare the total outflow, then consider your commitments for the next year.','Businesses and professionals may face different conditions from salaried individuals. Where a choice, once exercised, is hard to reverse, we advise caution.','Rates, slabs and conditions change. Always check the current rules or ask us for a computation for the specific year.']),
('annual-roc-filings','MCA and ROC Updates','Annual ROC filings: companies and LLPs at a glance','a4','2026-12-08','An overview of the main yearly filings and what each one needs.',
 ['A company usually files its financial statements and its annual return with the Registrar each year, after the annual general meeting. A Limited Liability Partnership files an annual return and a statement of accounts and solvency.','Directors must also keep their KYC current and the company must maintain registers, minutes and a valid registered office address. Event-based forms are filed when directors, auditors, address or capital change.','Filing late attracts additional fees for each day of delay, and prolonged default can have serious consequences for the entity and its officers. A calendar and a checklist avoid this.','Due dates and forms change. We confirm the current position before every filing.']),
('compliance-calendar','Regulatory Developments','Why a compliance calendar protects your business','a5','2026-12-08','One page that shows what is due, who is doing it and when it is done.',
 ['Most penalties are not for dishonesty but for forgetting. A compliance calendar lists every recurring obligation, its due date, the person responsible and the status.','Group items by frequency: monthly for GST and TDS payments, quarterly for TDS statements and advance tax, and yearly for returns, audits and ROC filings. Add event-based items such as renewals of licences.','Review the calendar monthly. Move completed items to a record that shows the date and proof of filing.','Due dates can be extended or changed by the authorities. The official portals and notifications are the final authority.']),
('month-end-close','Accounting and Audit Insights','Month-end close habits that make audits easier','a6','2026-12-08','Six routines that turn year-end work into a review of work already done.',
 ['Reconcile bank accounts every month. Match receipts and payments to ledgers, and clear old items instead of carrying them forward.','Review debtors and creditors for the month. Identify disputed, advance and old balances and decide what needs action.','Update fixed asset purchases and disposals. Book accruals and prepayments. Record provisions with a basis you can explain.','Reconcile GST, TDS and statutory dues to ledgers. Keep a list of open items and a person responsible for each.','At the year-end, the audit is then a review of a well-kept record.']),
('bank-loan-financials','Business and Finance Articles','Preparing financial statements for a bank loan','a8','2026-12-08','What lenders look for and how to present your numbers clearly.',
 ['Lenders look for consistent profits, healthy cash flow, manageable existing debt and reliable records. They compare your statements with your bank statements and tax filings.','Present clear financial statements with schedules and notes, a projection with sensible assumptions, a list of existing loans, and proof of ownership of assets you offer as security.','Make sure what you report to the bank, the tax authorities and the GST portal tells the same story. Differences invite questions.','We prepare documents from your records. We do not guarantee that a loan will be sanctioned. That decision rests with the lender.']),
]
# ---------------- Resources ----------------
CALENDAR=[
('Monthly','TDS deposit','Tax deducted in a month is generally deposited by the 7th of the next month. Check the exceptions for March and for government deductors.'),
('Monthly','GST return, outward supplies','Monthly filers generally file the outward supplies return by the 11th of the next month.'),
('Monthly','GST return, summary and payment','Generally by the 20th of the next month. Quarterly filers and some states have different dates.'),
('Quarterly','TDS statements','Quarterly statements are filed after each quarter, within the dates prescribed for each quarter.'),
('Quarterly','Advance tax','Advance tax instalments fall on prescribed dates in the year. Check the applicable schedule.'),
('Yearly','Income tax return','Due dates depend on the category of taxpayer and whether audit applies. Check the current notification.'),
('Yearly','Company annual filings','Financial statements and the annual return are filed after the annual general meeting, within the time prescribed.'),
('Yearly','LLP annual filings','The statement of accounts and solvency and the annual return are filed within the time prescribed.'),
]
PORTALS=[('GST Portal','https://www.gst.gov.in/','Registration, returns, payments and notices'),('Income Tax e-Filing','https://www.incometax.gov.in/','Returns, e-proceedings and statements'),('Ministry of Corporate Affairs','https://www.mca.gov.in/','Company and LLP filings'),('TRACES (TDS)','https://www.tdscpc.gov.in/','TDS statements, certificates and corrections'),('Udyam Registration','https://udyamregistration.gov.in/','MSME registration'),('EPFO','https://www.epfindia.gov.in/','Provident fund'),('ESIC','https://www.esic.gov.in/','Employees\' State Insurance'),('DGFT','https://www.dgft.gov.in/','Import-export code and foreign trade')]
FAQS=[('Who can use your services?','Individuals, owner-managed businesses, firms, LLPs and companies, mainly in Kolkata and West Bengal. We also work with clients in other states, especially for GST.'),
('Do you guarantee tax savings or approvals?','No. We explain options and prepare accurate filings. Outcomes depend on the facts and on decisions of the authorities.'),
('Who signs audit reports and certificates?','Work reserved for practising Chartered Accountants or Company Secretaries is carried out by independent practising professionals.'),
('How do I send documents?','Please do not email PAN, Aadhaar, passwords or bank credentials casually. Contact us first and we will tell you how to share what is needed.'),
('How are fees decided?','Fees depend on the scope, volume and deadlines. We agree them in writing before starting.'),
('How can I contact you?','Call or WhatsApp 8961381535, email skjha0590@gmail.com, or use the enquiry form on the Contact page.')]

# ---- State-wise tax guide (GST code is the Census-based code on the GST portal; PT status from secondary sources, verify) ----
_L='Levied'; _N='Not levied per secondary sources - verify'; _V='Verify with state notification'
STATE_TABLE=[
('Andhra Pradesh','37','State',_L,'Old code 28 appears on legacy GSTINs issued before Telangana was formed.'),
('Arunachal Pradesh','12','State',_N,''),
('Assam','18','State',_V,''),
('Bihar','10','State',_V,''),
('Chhattisgarh','22','State',_V,''),
('Goa','30','State',_N,''),
('Gujarat','24','State',_L,'Professional tax under the Gujarat State Tax on Professions, Trades, Callings and Employments Act, 1976.'),
('Haryana','06','State',_N,''),
('Himachal Pradesh','02','State',_N,''),
('Jharkhand','20','State',_V,''),
('Karnataka','29','State',_L,'Professional tax under the Karnataka Tax on Professions, Trades, Callings and Employments Act, 1976.'),
('Kerala','32','State',_L,'Collected half-yearly through local bodies; check slabs.'),
('Madhya Pradesh','23','State',_V,''),
('Maharashtra','27','State',_L,'Professional tax under the Maharashtra State Tax on Professions, Trades, Callings and Employments Act, 1975.'),
('Manipur','14','State',_V,''),
('Meghalaya','17','State',_V,''),
('Mizoram','15','State',_V,''),
('Nagaland','13','State',_V,''),
('Odisha','21','State',_V,''),
('Punjab','03','State',_L,'Levied as the Punjab State Development Tax Act, 2018, administered by the Excise and Taxation Department.'),
('Rajasthan','08','State',_N,''),
('Sikkim','11','State',_V,''),
('Tamil Nadu','33','State',_L,'Collected by urban local bodies (for example Greater Chennai Corporation), not by a state tax department.'),
('Telangana','36','State',_L,''),
('Tripura','16','State',_V,''),
('Uttar Pradesh','09','State',_N,''),
('Uttarakhand','05','State',_N,''),
('West Bengal','19','State',_L,'Professional tax under the West Bengal State Tax on Professions, Trades, Callings and Employments Act, 1979. Our home state.'),
('Andaman and Nicobar Islands','35','Union Territory',_N,''),
('Chandigarh','04','Union Territory',_N,''),
('Dadra and Nagar Haveli and Daman and Diu','26','Union Territory',_N,'Two UTs merged in 2020. Code 25 (Daman and Diu) is the older code and may appear on legacy GSTINs.'),
('Delhi','07','Union Territory',_N,'No professional tax Act found on the Delhi trade and taxes list; confirm in writing.'),
('Jammu and Kashmir','01','Union Territory',_V,''),
('Ladakh','38','Union Territory',_N,''),
('Lakshadweep','31','Union Territory',_N,''),
('Puducherry','34','Union Territory',_V,''),
]
STATE_POINTS=[
('GST registration state-wise','GST registration is state-specific. A business with places of business in more than one state needs a separate registration in each (the state code is the first two digits of the GSTIN). Supplies between states attract IGST; within a state, CGST and SGST or UTGST.'),
('Place of supply and ITC','The state of the recipient and the place of supply decide IGST or CGST and SGST. Input tax credit is claimed in the state of the registration; cross-state credit is moved only through valid invoices or an ISD mechanism.'),
('Professional tax','A state levy on salaried employees and professionals. The Constitution caps it at Rs 2,500 per person per year, but slabs, due dates, registration (PTRC for the employer, PTEC for the person) and forms differ by state.'),
('Labour welfare fund','Several states require employer and employee contributions at state-set rates and periods. Check the state Labour Welfare Fund Act and notification.'),
('Shops and establishment','Registration and renewal, working hours and holiday rules are governed by each state\'s Shops and Establishments law.'),
('Stamp duty and registration','Stamp duty on agreements, share transfers, property transfers, LLP agreements and company incorporation documents is a state subject and the rates differ by state.'),
('State levies outside GST','Petroleum products, alcohol for human consumption and electricity duty remain with the states. State VAT or excise rules apply.'),
('E-way bill (intra-state)','The Centre sets the rules, but states may notify their own thresholds and conditions for movement within the state. Confirm the position for each state before moving goods.'),
('Trade licence and local taxes','Municipal trade licence and property tax are set by the local body. Fees and renewal dates vary by city.'),
('Income tax is central','Income tax, TDS and TCS follow central law and do not change by state. A state affects only residence and place-based claims, for example HRA city category, which is by city.'),
]
