# Four original, search-focused service pages (facts only; no ratings, reviews or ranking claims)
import json
PAGES={
'tax-consultant-kolkata.html':dict(
 title='Tax Consultant in Kolkata | Income Tax, GST and TDS | MADIVA ARTHNITI ADVISORS',
 desc='Tax consultant in Kolkata for Income Tax returns, GST compliance, TDS returns, accounting and ROC/MCA filings for businesses and individuals.',
 h1='Tax Consultant in Kolkata',nav='Tax Consultant in Kolkata',
 intro='Income Tax, GST, TDS, accounting and company-law compliance handled in one place for businesses and individuals in Kolkata and across West Bengal.',
 sections=[
 ('Who we work with','MADIVA ARTHNITI ADVISORS LLP is a Kolkata-based advisory firm. We work with proprietors, partnership firms, LLPs, private limited companies and individuals who need their tax and statutory filings prepared accurately and on time. Our work is based on the client\'s books of accounts and on the records available on the official portals.'),
 ('Tax and compliance services','Income Tax computation and return preparation; GST registration, return preparation and reconciliation; TDS and TCS return preparation and reconciliation; accounting and bookkeeping; audit support and financial reporting; ROC, MCA and LLP compliance; and XBRL filing support where applicable.'),
 ('How we work','We first collect the books and portal data for the period, reconcile them, list the differences with their causes, and then prepare the return or reply. Each deliverable is reviewed before it is shared. Filing, payment and signing happen only with the client\'s approval and, where the law requires, the signature of the responsible professional.'),
 ('Applicable law','Work for years up to FY 2025-26 (AY 2026-27) is governed by the Income-tax Act, 1961. From 1 April 2026 the Income-tax Act, 2025 applies to the tax year. We apply the Act, rules and forms that apply to the period in question.')],
 faq=[('Do you serve clients outside Kolkata?','Yes. Most filings and reconciliations are done online using the documents you share, so we can support clients elsewhere in West Bengal and India.'),
 ('How can I start?','Send us a message on WhatsApp or call the number on the Contact page, and tell us the entity type and the period you need help with.')],
 links=[('income-tax.html','Income Tax services'),('gst-consultancy.html','GST consultancy'),('gst-notice-reply-services.html','GST notice reply support'),('tds.html','TDS compliance'),('accounting-bookkeeping.html','Accounting and bookkeeping')]),
'gst-annual-return-gstr-9-9c.html':dict(
 title='GSTR-9 and GSTR-9C Reconciliation Services | MADIVA, Kolkata',
 desc='GST annual return GSTR-9 and GSTR-9C support: applicability, reconciliation with books, GSTR-1, 3B and 2B, ITC and common errors. MADIVA, Kolkata.',
 h1='GSTR-9 and GSTR-9C Reconciliation Services',nav='GSTR-9 and GSTR-9C',
 intro='GST annual return preparation and reconciliation support. This is preparation and reconciliation support, not an audit report or a statutory certificate. Points of law below were checked against the sources listed on 28 December 2026; confirm the current position before filing.',
 sections=[
 ('GSTR-9 overview','GSTR-9 is the annual return under section 44 of the CGST Act, filed by regular taxpayers for each financial year. The GST portal states the due date as 31 December of the following financial year, unless extended by notification. For FY 2025-26 that date is 31 December 2026 unless extended.'),
 ('Who must file GSTR-9','A registered person whose aggregate turnover in a financial year is up to Rs 2 crore is exempt from filing the annual return, for FY 2024-25 onwards (Notification No. 15/2025-Central Tax, 17 September 2025). Above Rs 2 crore, filing is required.'),
 ('GSTR-9C overview','GSTR-9C is the reconciliation statement between the annual return and the audited annual financial statements. Under rule 80(3), taxpayers with aggregate turnover above Rs 5 crore furnish a self-certified reconciliation statement. This applies from 1 August 2021, as described in CBIC Circular No. 246/03/2025-GST. For earlier years a certified statement was required.'),
 ('What we reconcile','Financial statements to the annual return (turnover and tax liability); GSTR-1 to GSTR-3B; GSTR-2B to purchase books for input tax credit; ITC availed, reversed and ineligible, with workings; the HSN summary of outward supplies; and a schedule of differences with reasons and proposed corrections.'),
 ('Common errors we look for','Turnover in books differing from GSTR-1 or GSTR-3B; ITC claimed in books but absent in GSTR-2B; credit notes and amendments reported in a different period; missing or wrong HSN codes; and reverse charge entries not reflected consistently.'),
 ('Late fee','Section 47 late fee applies for delay. Under Notification No. 07/2023-Central Tax the late fee is waived above Rs 25 per day (turnover up to Rs 5 crore) or Rs 50 per day (Rs 5 crore to Rs 20 crore) under the Central Tax Act, with a cap of 0.02 per cent of turnover in the State or Union territory. The same applies under the State Act. For higher turnover refer to the current notification.'),
 ('What MADIVA does and does not do','We prepare working papers, reconcile figures and prepare the return data for your review and filing. We do not issue audit reports or certificates that must be issued by a practising Chartered Accountant or Cost Accountant. Where one is required in your case, we coordinate with an independent practising professional.'),
 ('Sources','Notification No. 15/2025-Central Tax, 17 September 2025 (e-Gazette); CBIC Circular No. 246/03/2025-GST, 30 January 2025; Notification No. 07/2023-Central Tax, 31 March 2023; GST portal GSTR-9 FAQs (due date).')],
 faq=[('Is GSTR-9 required if my turnover is below Rs 2 crore?','Exempt for FY 2024-25 onwards if aggregate turnover is up to Rs 2 crore, as per Notification 15/2025-Central Tax. Please confirm your aggregate turnover across the PAN.'),
 ('What details do I need to share?','Your GSTIN, financial year, turnover range, sales and purchase registers, and the GSTR-1, GSTR-3B and GSTR-2B downloads for the year.')],
 links=[('gst-reconciliation-services.html','GST reconciliation'),('gst-return-filing.html','GST return filing'),('gst-consultancy.html','GST consultancy'),('founder-sumit-kumar-jha.html','Our Founder')]),
'gst-reconciliation-services.html':dict(
 title='GST Reconciliation Services in Kolkata | MADIVA ARTHNITI ADVISORS',
 desc='GST reconciliation services: GSTR-1 and GSTR-3B against books, GSTR-2B against purchase register, ITC mismatch identification and return preparation support.',
 h1='GST Reconciliation Services',nav='GST Reconciliation',
 intro='Match your books of accounts with the returns and statements on the GST portal, identify differences early, and correct them before they become notices.',
 sections=[
 ('What we reconcile','GSTR-1 against the sales register and books; GSTR-3B against books and GSTR-1; GSTR-2B against the purchase register; input tax credit claimed against input tax credit available; and credit notes, debit notes and amendments across periods.'),
 ('ITC reconciliation and mismatch identification','We compare supplier-wise invoices in GSTR-2B with your purchase register and list items that are missing, duplicated, in a different period, or different in value or tax. Whether a credit is eligible depends on Section 16 of the CGST Act and the related rules, and on facts such as receipt of goods or services and payment of the supplier; we flag such items for review rather than assume eligibility.'),
 ('Return preparation and compliance support','Using the reconciled data we prepare GSTR-1 and GSTR-3B for review, track filing status and due dates, and prepare the annual return working where applicable. If a notice or a reminder is received, we compare it with the reconciliation before preparing a reply.'),
 ('What you receive','A summary by tax period, an invoice-level reconciliation, an exceptions list with the likely cause and the document needed for each item, and a short note of items that need a decision from you or your professional adviser.')],
 faq=[('Which documents are needed?','Sales and purchase registers, credit and debit notes, the GST portal downloads for the period (GSTR-1, GSTR-3B and GSTR-2B), and the ledgers or Tally data for the same period.'),
 ('Does a mismatch always mean a demand?','No. Many differences arise from timing, rate or classification and can be explained or corrected. A review shows which items need action.')],
 links=[('gst-annual-return-gstr-9-9c.html','GSTR-9 and GSTR-9C annual return'),('gst-notice-reply-services.html','GST notice reply support'),('gst-consultancy.html','GST consultancy'),('insight-itc-reconciliation.html','ITC reconciliation guide'),('ais-tis-26as-reconciliation.html','AIS, TIS and Form 26AS reconciliation'),('tds-reconciliation-services.html','TDS reconciliation')]),
'ais-tis-26as-reconciliation.html':dict(
 title='AIS, TIS and Form 26AS Reconciliation | Income Tax | MADIVA ARTHNITI ADVISORS',
 desc='AIS, TIS and Form 26AS reconciliation with books of accounts, TDS credit matching and Income Tax computation before filing the return.',
 h1='AIS, TIS and Form 26AS Reconciliation',nav='AIS, TIS and 26AS Reconciliation',
 intro='Compare the Annual Information Statement, Taxpayer Information Summary and Form 26AS with your books before the Income Tax return is filed.',
 sections=[
 ('Why reconcile before filing','The Annual Information Statement (AIS) and the Taxpayer Information Summary (TIS) show information reported about you by banks, deductors, registrars and other sources. Form 26AS shows tax deducted, collected and paid. If the return differs from this information without a reason, a mismatch can follow. Reconciliation lets you explain or correct each difference before filing.'),
 ('What we check','Income and receipts in AIS against books of accounts; TDS and TCS credits in Form 26AS against the ledgers and Form 16 or Form 16A; advance tax and self-assessment tax against challans; interest, dividend and other income reported by third parties; and high-value transactions that need an explanation.'),
 ('Books of accounts against Income Tax records','We bridge profit as per books to the income in the return and match TDS credits claimed with the credits available. Differences are listed with their cause, such as timing, a different head of income, a wrong PAN reported by the deductor, or an item that is not income. Where AIS information is incorrect, the feedback facility on the portal can be used after review.'),
 ('Computation and return preparation','After the reconciliation we prepare the computation of income and the return for review. The applicable Act depends on the year: the Income-tax Act, 1961 for years up to FY 2025-26, and the Income-tax Act, 2025 for tax years from 1 April 2026.')],
 faq=[('Is AIS the same as Form 26AS?','No. Form 26AS mainly shows tax credits and tax paid. AIS is wider and also shows other reported information such as interest, dividend and specified transactions.'),
 ('Can I file without checking AIS?','You can, but a difference between the return and the reported information may lead to a communication from the department. Checking before filing is safer.')],
 links=[('income-tax.html','Income Tax services'),('insight-ais-26as-before-filing.html','AIS and 26AS before filing'),('tds-reconciliation-services.html','TDS reconciliation'),('tax-consultant-kolkata.html','Tax consultant in Kolkata')]),
'gst-consultancy-kolkata.html':dict(
 title='GST Consultant in Kolkata | GST Compliance Services | MADIVA ARTHNITI ADVISORS',
 desc='GST consultancy in Kolkata: registration, return preparation, reconciliation, annual return GSTR-9 and 9C, and notice reply support. MADIVA, Kolkata.',
 h1='GST Consultancy and Compliance Services in Kolkata',nav='GST Consultancy Kolkata',
 intro='GST registration, return preparation, reconciliation and notice support for businesses in Kolkata and across West Bengal, led by Sumit Kumar Jha, Founder of MADIVA. We prepare the work from your books and portal data, and filings are made only with your approval.',
 sections=[
 ('Who we work with','MADIVA ARTHNITI ADVISORS LLP is a Kolkata-based advisory firm. We support proprietors, partnership firms, LLPs and companies that are registered under GST or need to register, and that want their returns and records kept accurate and on time.'),
 ('GST services','GST registration and amendments; preparation of GSTR-1 and GSTR-3B for review; reconciliation of books with GSTR-1, GSTR-3B and GSTR-2B; input tax credit mismatch review; annual return GSTR-9 and reconciliation statement GSTR-9C support; and preparation of replies to GST notices from your records.'),
 ('How we work','We collect the books and the GST portal downloads for the period, reconcile them, list the differences with their likely causes, and then prepare the return or reply. Each deliverable is reviewed before it is shared with you. Filing, payment and signing happen only with your approval.'),
 ('Who leads the work','The work is led by Sumit Kumar Jha, Founder and Designated Partner of MADIVA, a tax professional with about fifteen years in taxation, GST and compliance. Read his profile on the Founder page. MADIVA does not issue audit reports or certificates that the law reserves for practising Chartered Accountants or Cost Accountants.'),
 ('Applicable law and checks','GST matters are governed by the CGST Act, 2017, the State GST Act and the rules, notifications and circulars in force for the tax period. Rates, due dates and forms change, so we confirm the position for your period on the GST portal before preparing any return or reply.')],
 faq=[('Which GST services do you provide in Kolkata?','Registration and amendments, return preparation, reconciliation of books with portal data, annual return and GSTR-9C support, and notice reply preparation.'),
 ('Do you serve clients outside Kolkata?','Yes. Most GST work is done online from the documents and portal downloads you share, so we can support clients elsewhere in West Bengal and India.'),
 ('How can I start?','Send us a message on WhatsApp or call the number on the Contact page, with your GSTIN or entity type and the period you need help with.')],
 links=[('gst-registration.html','GST registration'),('gst-return-filing.html','GST return filing'),('gst-reconciliation-services.html','GST reconciliation'),('gst-annual-return-gstr-9-9c.html','GSTR-9 and GSTR-9C annual return'),('gst-notice-reply-services.html','GST notice reply support'),('founder-sumit-kumar-jha.html','Sumit Kumar Jha, Founder'),('contact.html','Contact MADIVA')]),
'gst-notice-reply-services.html':dict(
 title='GST Notice Reply Support in Kolkata | MADIVA ARTHNITI ADVISORS',
 desc='GST notice reply support in Kolkata: reading the notice, reconciling books with returns, listing evidence and preparing a draft reply for your review.',
 h1='GST Notice Reply Support',nav='GST Notice Reply',
 intro='A GST notice has a limited reply period and the right reply depends on the section, the tax period and the records. We read the notice in full, reconcile it with your books and returns, and prepare a draft reply for your review. This page is general information, not legal advice. Confirm the current position on the GST portal before acting.',
 sections=[
 ('Types of GST communication','Not every GST communication is a demand. A scrutiny notice for return discrepancies (Form ASMT-10), an intimation of tax ascertained as payable (Form DRC-01A), a show cause notice (Form DRC-01), a show cause notice for cancellation of registration (Form REG-17) and an adjudication order (Form DRC-07) are different documents with different reply routes and time limits. The first step is to identify which one you have received, its reference number, the section quoted and the date of issue.'),
 ('Provisions that usually apply','Notices for tax not paid, short paid, erroneously refunded or wrongly availed input tax credit are issued under section 73 or section 74 of the CGST Act for periods up to FY 2023-24, and under section 74A for FY 2024-25 onwards (Finance Act, 2024). The State GST Act carries matching provisions. Appeals against an order lie under section 107, within the period stated there. The section and period that apply to your notice must be confirmed from the notice itself and the current law.'),
 ('How we work on a notice','We collect the notice with its annexures and any earlier correspondence; list each allegation separately; reconcile the books, GSTR-1, GSTR-3B and GSTR-2B for the period; identify the documents that support each point; and prepare a draft reply with an index of enclosures. Where a point is accepted, we show the working for payment and interest. Where a point is disputed, we state the facts and the supporting records. A reply is filed only after you approve it.'),
 ('Documents usually needed','The notice and annexures; the GSTIN and period; sales and purchase registers; GSTR-1, GSTR-3B and GSTR-2B for the period; ledgers; invoices, credit notes and e-way bills or e-invoice records relevant to the allegation; payment challans; and any earlier reply or order.'),
 ('Time limits','A notice states the date by which a reply or appearance is due. If that date is missed, an order may be passed on the records available. Share the notice with us as soon as it is received so that the time is used for reconciliation and not for searching documents.'),
 ('What MADIVA does and does not do','We prepare reconciliations, working papers and draft replies from your records. We do not guarantee any outcome. Where a matter needs representation before an adjudicating or appellate authority by an authorised representative, we coordinate with the appropriate independent professional.')],
 faq=[('Does every GST notice mean tax is payable?','No. Many notices ask for an explanation of a difference between returns and records. A reconciliation shows which items need payment, which can be explained, and which are errors in the notice.'),
 ('What should I do first when a GST notice arrives?','Note the date of issue and the reply date, keep the full notice and annexures, do not ignore it, and send it to us with your GSTIN and the period concerned.'),
 ('Can I pay the tax and interest to close a notice?','In some cases tax can be paid with interest using Form DRC-03 before an order is passed, but whether this closes the proceeding depends on the section and the facts. Take advice on your notice before paying.')],
 links=[('gst-reconciliation-services.html','GST reconciliation'),('gst-annual-return-gstr-9-9c.html','GSTR-9 and GSTR-9C annual return'),('gst-return-filing.html','GST return filing'),('gst-consultancy.html','GST consultancy')]),
'tds-reconciliation-services.html':dict(
 title='TDS Return Filing and Reconciliation | MADIVA ARTHNITI ADVISORS',
 desc='TDS and TCS return preparation and reconciliation: Forms 24Q, 26Q and 27Q, ledger and challan matching, Form 16 and 16A support and correction statements.',
 h1='TDS Return Filing and Reconciliation',nav='TDS Reconciliation',
 intro='Prepare quarterly TDS and TCS returns from reconciled data, match challans to deductions, and correct defaults before they lead to notices.',
 sections=[
 ('Returns we prepare','Quarterly TDS returns for salary (Form 24Q), non-salary payments to residents (Form 26Q) and payments to non-residents (Form 27Q), and TCS returns where applicable. A separate return is prepared for each deductor or collector by TAN. Under the Income-tax Act, 2025 the returns carry new form numbers, and we use the form that applies to the period.'),
 ('Reconciliation','TDS ledger and expense ledgers against the deduction made; deduction against the rate and threshold for the section and the period; challans against payments, so that each challan is matched with its full amount; and the return against the TRACES statement and Form 26AS of the deductees.'),
 ('Form 16 and Form 16A support','After the return is processed, we help generate and check Form 16 and Form 16A and reconcile them with the credits shown to deductees, so that deductees do not face a credit mismatch.'),
 ('Correction support','If a default shows on TRACES, such as a short deduction, a late deposit or a PAN error, we identify the cause and prepare the correction statement, with interest or fee worked out for your review. Filing is done only with your approval.')],
 faq=[('Which details are needed?','TAN, the deductee list with PAN, the amount and date of payment or credit, the section, the date and amount of deduction, and the challan details for each deposit.'),
 ('Can you fix an old return?','Often yes, by a correction statement, depending on the nature of the error and what TRACES allows. We review the default report first.')],
 links=[('tds.html','TDS compliance centre'),('gst-reconciliation-services.html','GST reconciliation'),('ais-tis-26as-reconciliation.html','AIS, TIS and Form 26AS'),('income-tax.html','Income Tax services')])
,'gst-registration.html':dict(
 title='GST Registration Services in Kolkata | MADIVA Advisors',
 desc='GST registration support in Kolkata: eligibility check, document list, application filing and follow-up for businesses and professionals.',
 h1='GST Registration Services in Kolkata',nav='GST Registration',
 intro='MADIVA ARTHNITI ADVISORS LLP helps proprietors, partnership firms, LLPs and companies in Kolkata and across West Bengal check whether GST registration is needed, prepare the documents, file the application and respond to any query raised.',
 sections=[
 ('Who needs GST registration','Registration is required where aggregate turnover crosses the limit prescribed in the CGST Act for the State and the type of supply, and for certain categories of persons irrespective of turnover, such as inter-State suppliers of goods, casual and non-resident taxable persons, persons liable to pay tax under reverse charge and e-commerce operators. Whether you need to register depends on your facts, so we confirm the position in a short review. Some businesses also register voluntarily, for example to claim input tax credit or to meet customer requirements.'),
 ('Simplified registration under Rule 14A','Rule 14A of the CGST Rules, 2017 (inserted by Notification No. 18/2025-Central Tax dated 31 October 2025, effective 1 November 2025) gives an option of electronic registration to an applicant whose total output tax liability on supplies to registered persons does not exceed Rs 2.5 lakh per month. Under the rule, Aadhaar authentication is required, and after successful authentication registration is to be granted electronically within three working days of submitting the application. A person registered under this rule cannot take another registration under the same rule in the same State or Union territory against the same PAN. We check whether you qualify before applying.'),
 ('What we do','We check eligibility and the registration category; prepare the document list for your constitution (proprietorship, partnership, LLP or company); file the application on the GST portal; track it and respond to any query; and guide you on invoicing and the first returns after registration.'),
 ('Documents usually required','PAN and Aadhaar of the proprietor, partners or directors; proof of the principal place of business such as an ownership document or rent agreement with a utility bill; bank account details; photographs; constitution documents; and an authorisation letter for the authorised signatory. The exact list depends on the applicant.'),
 ('How the process works','We start with a short call and eligibility check. You share the documents and we prepare the application. We file it, complete Aadhaar authentication where it applies, and follow it until the certificate is issued. You then receive a short note of what to do in the first month.')],
 faq=[('Is GST registration compulsory for every business?','No. It depends on turnover, the type of supply and certain categories that must register regardless of turnover. Share your facts and we will confirm the position.'),
 ('How long does registration take?','Timelines depend on the route and on verification. Under Rule 14A, registration is to be granted within three working days of submission after successful Aadhaar authentication. Under the normal route the timeline depends on the department\'s verification and any query raised. We do not promise a date.'),
 ('Can you file for a business outside Kolkata?','Yes. The application is online, and we work with clients across West Bengal and other States.')],
 links=[('gst-consultancy.html','GST consultancy'),('gst-return-filing.html','GST return filing'),('gst-reconciliation-services.html','GST reconciliation'),('tax-consultant-kolkata.html','Tax consultant in Kolkata')]),
'gst-return-filing.html':dict(
 title='GST Return Filing Services in Kolkata | MADIVA Advisors',
 desc='Monthly and quarterly GST return filing support in Kolkata: GSTR-1, GSTR-3B, ITC reconciliation, notices and annual return coordination.',
 h1='GST Return Filing Services in Kolkata',nav='GST Return Filing',
 intro='We prepare GST returns for businesses in Kolkata, reconcile sales and purchases with the data on the GST portal, and flag mismatches before they become notices.',
 sections=[
 ('Returns we handle','GSTR-1 and GSTR-3B, monthly or under the quarterly scheme where it applies to you; reconciliation of books with GSTR-2B for input tax credit; coordination of the annual return and reconciliation statement; and replies to routine intimations and notices with an evidence file.'),
 ('How we work','You share sales and purchase data, such as a Tally export or an Excel file. We reconcile it, list the exceptions and agree the figures with you. A return is filed only after you approve it, and tax is paid by you through your own challan. After each period you receive a filing summary and a list of mismatches.'),
 ('Why reconciliation matters','Credit claimed that does not match supplier filings can lead to notices, interest and reversal. A regular monthly check reduces that risk. Eligibility of any credit depends on the CGST Act and rules, so doubtful items are flagged for review.'),
 ('Due dates and late fees','Due dates and late fees are set by the law and by notifications and change from time to time. We track the current dates for each client and tell you well before each filing. Please check the GST portal for the date applicable to your return.')],
 faq=[('Do you file returns without my approval?','No. We file only after you approve the figures.'),
 ('Which software do you work with?','We work with TallyPrime exports and Excel data.'),
 ('Can you help if I have missed returns?','Yes. We review the pending periods, work out the position and advise the steps. The outcome depends on the facts and the law for that period.')],
 links=[('gst-registration.html','GST registration'),('gst-annual-return-gstr-9-9c.html','GSTR-9 and GSTR-9C annual return'),('gst-consultancy.html','GST consultancy'),('gst-reconciliation-services.html','GST reconciliation'),('tax-consultant-kolkata.html','Tax consultant in Kolkata')]),
'income-tax-return-filing.html':dict(
 title='Income Tax Return (ITR) Filing in Kolkata | MADIVA',
 desc='ITR filing in Kolkata for individuals, firms, LLPs and companies: computation, AIS/26AS matching, tax audit coordination and notice replies.',
 h1='Income Tax Return (ITR) Filing Services in Kolkata',nav='Income Tax Return Filing',
 intro='MADIVA prepares and files income tax returns for salaried individuals, professionals, traders, partnership firms, LLPs and companies, with computation, AIS and Form 26AS matching and supporting documentation.',
 sections=[
 ('Who we help','Salaried individuals with other income, capital gains or more than one employer; proprietors and professionals, including those with books of account; and partnership firms, LLPs and companies, including coordination where a tax audit applies.'),
 ('What is included','Choice of tax regime and computation for the applicable year; matching of income and TDS with AIS, TIS and Form 26AS; preparation and filing of the correct return form with e-verification guidance; and replies to defective return, mismatch and routine communications.'),
 ('Which law applies','Returns for FY 2025-26 (AY 2026-27) are governed by the Income-tax Act, 1961. The Income-tax Act, 2025 applies from 1 April 2026, that is from tax year 2026-27. We apply the law that applies to the year of your return.'),
 ('Documents usually required','PAN and Aadhaar, bank statements, Form 16 or TDS certificates, investment and deduction proofs, and books of account or financial statements for business income.'),
 ('Due dates and rates','Due dates, tax rates and slabs are set by law and change from time to time, so they are not quoted on this page. Please check the income tax portal for the date and rate applicable to you. We keep track of them for every client.')],
 faq=[('Which ITR form applies to me?','It depends on your sources of income and status. We identify the correct form from your documents.'),
 ('Can you handle an income tax notice?','Yes. We read the notice, check the records and prepare a reply for your approval.'),
 ('Do you sign tax audit reports?','No. Where a tax audit applies, we prepare the data and coordinate with your appointed auditor.')],
 links=[('income-tax.html','Income Tax services'),('ais-tis-26as-reconciliation.html','AIS, TIS and Form 26AS reconciliation'),('tds-reconciliation-services.html','TDS reconciliation'),('tax-consultant-kolkata.html','Tax consultant in Kolkata')])}
SITE=''
def build(fn,p,hero,cta,e):
    sec=''.join('<h2>%s</h2><p>%s</p>'%(h,t) for h,t in p['sections'])
    faq=''.join('<details><summary>%s</summary><p>%s</p></details>'%(q,a) for q,a in p['faq'])
    lk=''.join('<li><a href="%s">%s</a></li>'%l for l in p['links'])
    ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faq']]})
    if SITE:
        u=SITE+'/'+fn
        ld2=json.dumps({"@context":"https://schema.org","@graph":[
         {"@type":"Service","@id":u+"#service","name":p['h1'],"description":p['desc'],"serviceType":p['nav'],"areaServed":{"@type":"City","name":"Kolkata"},"url":u,"provider":{"@type":"ProfessionalService","name":"MADIVA ARTHNITI ADVISORS","url":SITE+"/"}}]})
        extra_ld='<script type="application/ld+json">%s</script>'%ld2
    else: extra_ld=''
    body=hero(p['h1'],p['intro'],'<a href="services.html">Services</a> / '+p['nav'],'services')+('<main id="main"><section class="sec"><div class="wrap narrow">%s<h2>Common questions</h2>%s<h2>Related services</h2><ul>%s</ul></div></section>'%(sec,faq,lk))+cta('Talk to us about your requirement','Share your question on WhatsApp or call us. We reply during office hours.')+'</main><script type="application/ld+json">%s</script>'%ld+extra_ld
    return body
