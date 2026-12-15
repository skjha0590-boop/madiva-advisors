# Four original, search-focused service pages (facts only; no ratings, reviews or ranking claims)
import json
PAGES={
'tax-consultant-kolkata.html':dict(
 title='Tax Consultant in Kolkata | Income Tax, GST and TDS | MADIVA ARTHNITI ADVISORS',
 desc='Tax consultant in Kolkata for Income Tax returns, GST compliance, TDS returns and reconciliations, accounting and ROC/MCA filings for businesses and individuals.',
 h1='Tax Consultant in Kolkata',nav='Tax Consultant in Kolkata',
 intro='Income Tax, GST, TDS, accounting and company-law compliance handled in one place for businesses and individuals in Kolkata and across West Bengal.',
 sections=[
 ('Who we work with','MADIVA ARTHNITI ADVISORS LLP is a Kolkata-based advisory firm. We work with proprietors, partnership firms, LLPs, private limited companies and individuals who need their tax and statutory filings prepared accurately and on time. Our work is based on the client\'s books of accounts and on the records available on the official portals.'),
 ('Tax and compliance services','Income Tax computation and return preparation; GST registration, return preparation and reconciliation; TDS and TCS return preparation and reconciliation; accounting and bookkeeping; audit support and financial reporting; ROC, MCA and LLP compliance; and XBRL filing support where applicable.'),
 ('How we work','We first collect the books and portal data for the period, reconcile them, list the differences with their causes, and then prepare the return or reply. Each deliverable is reviewed before it is shared. Filing, payment and signing happen only with the client\'s approval and, where the law requires, the signature of the responsible professional.'),
 ('Applicable law','Work for years up to FY 2025-26 (AY 2026-27) is governed by the Income-tax Act, 1961. From 1 April 2026 the Income-tax Act, 2025 applies to the tax year. We apply the Act, rules and forms that apply to the period in question.')],
 faq=[('Do you serve clients outside Kolkata?','Yes. Most filings and reconciliations are done online using the documents you share, so we can support clients elsewhere in West Bengal and India.'),
 ('How can I start?','Send us a message on WhatsApp or call the number on the Contact page, and tell us the entity type and the period you need help with.')],
 links=[('income-tax.html','Income Tax services'),('gst-consultancy.html','GST consultancy'),('tds.html','TDS compliance'),('accounting-bookkeeping.html','Accounting and bookkeeping')]),
'gst-reconciliation-services.html':dict(
 title='GST Reconciliation Services | GSTR-1, GSTR-3B and GSTR-2B | MADIVA ARTHNITI ADVISORS',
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
 links=[('gst-consultancy.html','GST consultancy'),('insight-itc-reconciliation.html','ITC reconciliation guide'),('ais-tis-26as-reconciliation.html','AIS, TIS and Form 26AS reconciliation'),('tds-reconciliation-services.html','TDS reconciliation')]),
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
'tds-reconciliation-services.html':dict(
 title='TDS Return Filing and Reconciliation | Form 24Q, 26Q, 27Q | MADIVA ARTHNITI ADVISORS',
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
 links=[('tds.html','TDS compliance centre'),('gst-reconciliation-services.html','GST reconciliation'),('ais-tis-26as-reconciliation.html','AIS, TIS and Form 26AS'),('income-tax.html','Income Tax services')])}
def build(fn,p,hero,cta,e):
    sec=''.join('<h2>%s</h2><p>%s</p>'%(h,t) for h,t in p['sections'])
    faq=''.join('<details><summary>%s</summary><p>%s</p></details>'%(q,a) for q,a in p['faq'])
    lk=''.join('<li><a href="%s">%s</a></li>'%l for l in p['links'])
    ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faq']]})
    body=hero(p['h1'],p['intro'],'<a href="services.html">Services</a> / '+p['nav'],'services')+('<main id="main"><section class="sec"><div class="wrap narrow">%s<h2>Common questions</h2>%s<h2>Related services</h2><ul>%s</ul></div></section>'%(sec,faq,lk))+cta('Talk to us about your requirement','Share your question on WhatsApp or call us. We reply during office hours.')+'</main><script type="application/ld+json">%s</script>'%ld
    return body
