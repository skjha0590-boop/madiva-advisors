# -*- coding: utf-8 -*-
"""MADIVA TDS & TCS Suite. Runs in the browser. Statutory master: Income-tax Act, 2025 (print 25/08/2026) and Income-tax Rules, 2026 (print 22/09/2026)."""
import os, shutil
from gstcentre import F, shell, HEAD

def p_suite():
    f = lambda i, l, k='text', h='': F(i, l, k, '', h)
    n = lambda i, l, h='': F(i, l, 'number', '', h)
    d = lambda i, l, h='': F(i, l, 'date', '', h)
    sel = lambda i, l, o, h='': F(i, l, 'select', '', h, o)
    row = lambda *a: '<div class="gx-row">' + ''.join(a) + '</div>'
    btn = lambda i, t, ghost=False: '<button class="gx-b' + (' ghost' if ghost else '') + '" id="' + i + '" type="button">' + t + '</button>'
    chk = lambda i, t: '<label style="display:block;margin:4px 0"><input type="checkbox" id="' + i + '"> ' + t + '</label>'
    panmode = lambda p: sel(p + '-panmode', 'PAN status', [('auto', 'Auto (from PAN format)'), ('valid', 'Valid and operative (verified)'), ('missing', 'Not furnished'), ('invalid', 'Invalid / inoperative')], 'The format check does not prove the PAN is operative: verify on the portal.')
    tabs = [('t-master', '1. Section master'), ('t-tds', '2. TDS computation'), ('t-tcs', '3. TCS computation'), ('t-due', '4. Due dates & returns'), ('t-decl', '5. Declarations'), ('t-cert', '6. Certificates'), ('t-chal', '7. Challans & reconciliation'), ('t-ded', '8. Entity & deductees'), ('t-upd', '9. Statutory updates'), ('t-exp', '10. Excel & PDF'), ('t-stat', '11. Status')]
    inner = ('<div class="gx-wrap"><div class="gx-card"><h2>TDS &amp; TCS Compliance Suite</h2>'
      '<p class="gx-n ok">Applies to payments and receipts with a trigger date on or after 1 April 2026 (Income-tax Act, 2025: s.392 salary, s.393 other TDS, s.394 TCS; Income-tax Rules, 2026). Everything is calculated in this browser; data is stored only in this browser. <b>Release status: staging for review. Not approved for reliance.</b> Provisions are extracted from the supplied statute and await cross-check against the official PDF.</p>'
      '<div id="ma-tabs" class="gw-tabs">' + ''.join('<button type="button" data-t="' + i + '">' + t + '</button>' for i, t in tabs) + '</div>'
      # master
      '<div id="t-master"><div class="gw-box"><h3>TDS and TCS section master</h3>' + row(f('ms-q', 'Search', 'search', 'Type a word: rent, contractor, scrap, 393(1), 8(v)...'), sel('ms-kind', 'Show', [('', 'TDS and TCS'), ('TDS', 'TDS only'), ('TCS', 'TCS only')])) + '<p id="ms-count" class="gx-n"></p><div id="ms-out"></div>'
      '<p class="gx-n err">Old-Act (1961) section references and the old-to-new mapping are PENDING VERIFICATION: the Income-tax Act, 1961 provisions are not in the supplied source set. Transactions with a trigger date up to 31 March 2026 fall under the 1961 Act (sections 192 to 194T / 206C) and are not computed here.</p>'
      '<h3>Cases where no deduction is required (s.393(4) to (10))</h3><div id="ms-nd"></div></div></div>'
      # tds
      '<div id="t-tds" hidden><div class="gw-box"><h3>TDS computation</h3>' + row(f('td-ded', 'Deductor name'), f('td-name', 'Deductee name'), f('td-pan', 'Deductee PAN'), panmode('td'), sel('td-kind', 'Deductee residential status / type', [('resident', 'Resident'), ('nr_noncompany', 'Non-resident, non-company'), ('nr_company', 'Non-resident / foreign company')])) +
      '<div class="gx-f"><label for="td-item">Nature of payment (provision)</label><select id="td-item"></select></div><div id="td-vbox" hidden>' + sel('td-variant', 'Sub-category / rate variant', [('', '')]) + '</div>' +
      row(f('td-inv', 'Invoice no.'), d('td-invd', 'Invoice date'), d('td-credit', 'Date of credit to account'), d('td-pay', 'Date of payment'), n('td-amount', 'Amount credited / paid Rs.')) +
      row(n('td-prior', 'Earlier amounts this year to same payee Rs.', 'For aggregate thresholds.'), n('td-priortds', 'Tax already deducted on those Rs.'), n('td-consid', 'Property: consideration Rs.'), n('td-sdv', 'Property: stamp duty value Rs.'), n('td-inc', 'Income component Rs. (if applicable)')) +
      '<div id="td-inforce">' + row(n('td-rate', 'Rate % (rate in force / treaty rate)', 'Required where the table says "rates in force".'), n('td-rif', 'Rate in force % (for higher-rate comparison)'), n('td-lmr', 'Last month rent Rs. (s.397 cap case)')) + '</div>' +
      row(sel('td-exc', 'No-deduction case claimed', [('', 'None')]), sel('td-taxon', 'Base where threshold is exceeded', [('', 'Default per master'), ('entire', 'Entire amount')]), d('td-dded', 'Date tax deducted'), d('td-dep', 'Date tax deposited'), d('td-filed', 'Statement filed on'), n('td-actual', 'TDS actually deducted Rs.')) +
      chk('td-f121', 'Valid Form 121 declaration (s.393(6)) held for this payee') + chk('td-senior', 'Payee is a senior citizen') + chk('td-coop', 'Recipient is a co-operative society (cash-withdrawal case)') +
      '<div class="gx-btns">' + btn('td-run', 'Compute') + btn('td-add', 'Add to register') + btn('td-test', 'Load TEST DATA', True) + '</div><div id="td-msg"></div><div id="td-out"></div><h3>TDS register (this browser)</h3><div id="td-reg"></div></div></div>'
      # tcs
      '<div id="t-tcs" hidden><div class="gw-box"><h3>TCS computation</h3>' + row(f('tc-name', 'Buyer name'), f('tc-pan', 'Buyer PAN'), panmode('tc'), f('tc-inv', 'Invoice no.')) +
      '<div class="gx-f"><label for="tc-item">Nature of goods / receipt</label><select id="tc-item"></select></div><div id="tc-vbox" hidden>' + sel('tc-variant', 'Sub-category', [('', '')]) + '</div><div id="tc-inforce" hidden></div>' +
      row(d('tc-date', 'Date of debit to buyer / receipt'), d('tc-cdate', 'Date tax collected'), d('tc-dep', 'Date tax deposited'), d('tc-filed', 'Form 143 filed on'), n('tc-amount', 'Sale consideration / receipt Rs.'), n('tc-prior', 'Earlier amounts this year Rs.'), n('tc-actual', 'TCS actually collected Rs.'), sel('tc-taxon', 'Base', [('', 'Default per master'), ('entire', 'Entire amount')])) +
      chk('tc-nrpe', 'Buyer is a non-resident without permanent establishment (s.397(2)(d))') + chk('tc-decl', 'Buyer declaration under s.394(2) held (Form 127)') + chk('tc-loan', 'Remittance financed by education loan from a financial institution') + chk('tc-bd', 'Buyer has deducted tax on the same payment under another provision') +
      '<div class="gx-btns">' + btn('tc-run', 'Compute') + btn('tc-add', 'Add to register') + btn('tc-test', 'Load TEST DATA', True) + '</div><div id="tc-msg"></div><div id="tc-out"></div><h3>TCS register (this browser)</h3><div id="tc-reg"></div></div></div>'
      # due
      '<div id="t-due" hidden><div class="gw-box"><h3>Due-date finder (Income-tax Rules, 2026, r.218 and r.219)</h3>' + row(d('du-date', 'Trigger date'), sel('du-type', 'Deposit type', [('std', 'Standard: 7th of next month (30 April for March)'), ('cs141', 'Form 141 cases: 30 days from end of month')])) + '<div class="gx-btns">' + btn('du-run', 'Find dates') + '</div><div id="du-out"></div><h3>Return forms and certificates</h3><div id="du-forms"></div></div></div>'
      # decl
      '<div id="t-decl" hidden><div class="gw-box"><h3>Declaration register</h3><p class="gx-n">Form 121 (Income-tax Rules, 2026, r.211) from 1 April 2026; Forms 15G / 15H for periods up to 31 March 2026 (Income-tax Act, 1961). Form 127 is the buyer declaration for TCS (r.212). Forms 15G / 15H are not TCS forms. The official Form 121 field layout is pending verification: this register records the fields the Rules require to be tracked.</p>' +
      row(sel('dc-kind', 'Declaration', [('Form 121', 'Form 121'), ('Form 15G', 'Form 15G (historic)'), ('Form 15H', 'Form 15H (historic)'), ('Form 127', 'Form 127 (TCS buyer)')]), f('dc-party', 'Payee / buyer name'), f('dc-pan', 'PAN'), f('dc-payer', 'Payer TAN / name'), f('dc-section', 'Provision', 'text', 'e.g. 393(1) Sl 1(ii)')) +
      row(f('dc-ty', 'Tax year / FY'), sel('dc-quarter', 'Quarter', [('Q1', 'Q1'), ('Q2', 'Q2'), ('Q3', 'Q3'), ('Q4', 'Q4')]), f('dc-uin', 'UIN allotted'), d('dc-recv', 'Received on'), d('dc-valid', 'Valid until'), n('dc-amount', 'Amount covered Rs.'), f('dc-ack', 'Acknowledgement no.'), sel('dc-status', 'Status', [('Received', 'Received'), ('Verified', 'Verified'), ('Reported in statement', 'Reported in statement'), ('Rejected', 'Rejected'), ('Expired', 'Expired')])) +
      '<div class="gx-btns">' + btn('dc-add', 'Save declaration') + '</div><div id="dc-msg"></div><div id="dc-list"></div></div></div>'
      # cert
      '<div id="t-cert" hidden><div class="gw-box"><h3>Certificate register</h3><p class="gx-n">Forms 130 (salary), 131 (other deductions), 132 (Form 141 cases) and 133 (TCS) are the Income-tax Rules, 2026 certificates; Forms 16, 16A and 27D belong to the 1961-Act period. Certificates are issued from TRACES: this register tracks status and never issues one.</p>' +
      row(sel('ce-form', 'Form', [('Form 130', 'Form 130'), ('Form 131', 'Form 131'), ('Form 132', 'Form 132'), ('Form 133', 'Form 133'), ('Form 16', 'Form 16 (historic)'), ('Form 16A', 'Form 16A (historic)'), ('Form 27D', 'Form 27D (historic)')]), f('ce-party', 'Employee / deductee / buyer'), f('ce-pan', 'PAN'), f('ce-fy', 'FY start year', 'text', 'e.g. 2026'), sel('ce-quarter', 'Quarter', [('Q1', 'Q1'), ('Q2', 'Q2'), ('Q3', 'Q3'), ('Q4', 'Q4'), ('Annual', 'Annual')])) +
      row(sel('ce-status', 'Status', [('Pending', 'Pending'), ('Downloaded from TRACES', 'Downloaded from TRACES'), ('Issued to party', 'Issued to party'), ('Not applicable', 'Not applicable')]), f('ce-certno', 'Certificate no.'), d('ce-date', 'Date'), sel('ce-source', 'Working or official', [('Official (TRACES)', 'Official (TRACES)'), ('Working paper', 'Working paper')])) +
      '<div class="gx-btns">' + btn('ce-add', 'Add entry') + '</div><div id="ce-msg"></div><div id="ce-list"></div></div></div>'
      # chal
      '<div id="t-chal" hidden><div class="gw-box"><h3>Challan register and reconciliation</h3>' + row(sel('ch-type', 'Type', [('TDS', 'TDS'), ('TCS', 'TCS')]), f('ch-month', 'Month of deduction', 'month'), f('ch-bsr', 'BSR code'), f('ch-serial', 'Challan serial no.'), d('ch-date', 'Deposit date'), n('ch-amount', 'Amount Rs.'), f('ch-note', 'Note')) + '<div class="gx-btns">' + btn('ch-add', 'Save challan') + '</div><div id="ch-msg"></div><div id="ch-list"></div>' +
      '<h3>Reconcile deducted / collected vs challans</h3>' + row(sel('ch-rt', 'Reconcile', [('TDS', 'TDS'), ('TCS', 'TCS')])) + '<div class="gx-btns">' + btn('ch-rec-run', 'Reconcile') + '</div><div id="ch-rec"></div></div></div>'
      # entity & deductees
      '<div id="t-ded" hidden><div class="gw-box"><h3>Entity (deductor)</h3>' + row(f('en-name', 'Deductor name'), f('en-tan', 'TAN'), f('en-pan', 'PAN'), f('en-fy', 'Tax year / FY', 'text', 'e.g. 2026-27')) + '<div class="gx-btns">' + btn('en-save', 'Save') + '</div><div id="en-msg"></div>' +
      '<h3>Deductee / buyer master</h3>' + row(f('dm-name', 'Name'), f('dm-pan', 'PAN'), sel('dm-kind', 'Category', [('Individual', 'Individual'), ('HUF', 'HUF'), ('Company', 'Company'), ('Firm / LLP', 'Firm / LLP'), ('AOP / BOI', 'AOP / BOI'), ('Trust', 'Trust'), ('Government', 'Government'), ('Other', 'Other')]), sel('dm-res', 'Residential status', [('Resident', 'Resident'), ('Non-resident', 'Non-resident'), ('RNOR', 'RNOR')]), f('dm-email', 'E-mail')) + '<div class="gx-btns">' + btn('dm-add', 'Save deductee') + '</div><div id="dm-msg"></div><div id="dm-list"></div>' +
      '<p class="gx-n">Salary TDS (s.392) is computed in <a href="payroll-compliance-tools.html#t-tds">Payroll Compliance Tools</a>; rates, slabs and PF/ESI values are in <a href="accounting-tools.html">Accounting Tools</a> settings.</p></div></div>'
      # updates
      '<div id="t-upd" hidden><div class="gw-box"><h3>Statutory update log (controlled)</h3><p class="gx-n err">This page cannot watch government websites by itself. Changes are entered here by a professional from an official notification, then Tested and Approved before they affect any computation. Proposed and Rejected changes never affect results. Never enter a rate, threshold or date that is not in an official notification.</p>' +
      row(f('up-title', 'Change'), f('up-notif', 'Notification / Act no.'), d('up-notifdate', 'Notification date'), d('up-eff', 'Effective date')) +
      row(f('up-oldp', 'Old provision'), f('up-newp', 'New provision'), '<div class="gx-f"><label for="up-itemId">Provision in master</label><select id="up-itemId"></select></div>', n('up-pct', 'New rate % (if changed)'), n('up-thr', 'New threshold Rs. (if changed)')) +
      row(f('up-ty', 'Tax year'), f('up-src', 'Official source (URL / gazette ref.)'), f('up-by', 'Tested / approved by (name)'), f('up-note', 'Note')) + '<div class="gx-btns">' + btn('up-add', 'Record change') + '</div><div id="up-msg"></div><div id="up-list"></div>' +
      '<p class="gx-n">Official sources: <a href="https://incometaxindia.gov.in/" target="_blank" rel="noopener noreferrer">incometaxindia.gov.in</a>, <a href="https://www.incometax.gov.in/" target="_blank" rel="noopener noreferrer">incometax.gov.in</a>, <a href="https://www.tdscpc.gov.in/" target="_blank" rel="noopener noreferrer">TRACES</a>, <a href="https://egazette.gov.in/" target="_blank" rel="noopener noreferrer">e-Gazette</a>.</p></div></div>'
      # exports
      '<div id="t-exp" hidden><div class="gw-box"><h3>Excel working papers</h3><p class="gx-n">16 sheets with formulas, dropdown validations and conditional formatting, filled from the registers in this browser.</p><div class="gx-btns">' + btn('ex-xl', 'Download Excel (16 sheets)') + '</div>' +
      '<h3>A4 PDF reports</h3><div class="gx-btns">' + btn('ex-p1', 'TDS computation working', True) + btn('ex-p2', 'TCS working', True) + btn('ex-p3', 'Deductee-wise statement', True) + btn('ex-p4', 'Challan reconciliation', True) + btn('ex-p5', 'Quarterly summary', True) + btn('ex-p6', 'Annual summary', True) + btn('ex-p7', 'Declaration register', True) + btn('ex-p8', 'Audit checklist', True) + '</div><div id="ex-msg"></div></div></div>'
      # status
      '<div id="t-stat" hidden><div class="gw-box"><h3>Module status and pending items</h3><div id="st-out"></div></div></div>'
      '</div></div>')
    js = '(function(){var s=["master.js","engine.js","ui.js","exp.js"],i=0;function n(){if(i>=s.length)return;var e=document.createElement("script");e.src="assets/tdswork/"+s[i++]+"?v=20261217";e.onload=n;document.body.appendChild(e)}n()})();'
    basis = ['Income-tax Act, 2025 (as amended by the Finance Act, 2026): s.392 (salary), s.393 (TDS), s.394 (TCS), s.395 (certificates), s.397 (TAN and PAN higher rate), s.398 (interest), s.427 (late fee). Income-tax Rules, 2026: r.211 (Form 121), r.212 (Form 127), r.215 (certificates), r.218 (deposit), r.219 (statements).',
             'Income-tax Act, 1961 (sections 192 to 194T, 206C; Forms 15G, 15H, 16, 16A, 27D, 24Q, 26Q, 27Q, 27EQ) governs trigger dates up to 31 March 2026. That master is NOT loaded in this release; it is marked PENDING. Old and new provisions are never mixed in one return period.',
             'Rows are extracted from the supplied statute print and are marked EXTRACTED: they need cross-check with the official PDF and professional approval before reliance. Where the table says "rates in force", you enter the rate. Rates and thresholds are data in the master, not hard-coded in calculations.',
             'Working papers only. Returns are filed through the official utilities / TRACES; certificates are issued from TRACES; nothing here files, pays or certifies. Data stays in your browser.']
    return ('tds-tcs-suite.html', 'TDS & TCS Compliance Suite (Income-tax Act 2025) | MADIVA ARTHNITI ADVISORS LLP',
            'Section 392, 393 and 394 master, TDS and TCS computation, Form 121 register, certificate and challan registers, Excel working papers and A4 PDF reports. Runs in your browser.',
            'TDS &amp; TCS Compliance Suite', 'Section master, TDS and TCS computation, due dates, declarations, certificates, challan reconciliation, Excel and PDF working papers.', 'TDS &amp; TCS Suite', inner, js, basis)

PAGES = [p_suite]

def build_pages(page, hero, cta, OUT):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tdswork')
    os.makedirs(os.path.join(OUT, 'assets', 'tdswork'), exist_ok=True)
    for f in ('master.js', 'engine.js', 'ui.js', 'exp.js'):
        shutil.copy(os.path.join(here, f), os.path.join(OUT, 'assets', 'tdswork', f))
    for fn in PAGES:
        f, title, desc, h1, intro, crumb, inner, js, basis = fn()
        page(f, title, desc, f, shell(hero, cta, h1, intro, crumb, inner, js, basis), HEAD)
