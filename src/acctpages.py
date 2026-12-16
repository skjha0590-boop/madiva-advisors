# -*- coding: utf-8 -*-
"""MADIVA Accounting Tools (payroll & HR calculators). Runs in the browser; statutory values are user-entered."""
import os, shutil
from gstcentre import F, shell, HEAD

def p_accounting():
    f = lambda i, l, k='text', h='': F(i, l, k, '', h)
    n = lambda i, l, h='': F(i, l, 'number', '', h)
    row = lambda *a: '<div class="gx-row">' + ''.join(a) + '</div>'
    btn = lambda i, t, ghost=False: '<button class="gx-b' + (' ghost' if ghost else '') + '" id="' + i + '" type="button">' + t + '</button>'
    tabs = [('t-set', 'Settings'), ('t-slip', 'Salary slip'), ('t-rent', 'Rent receipt & HRA'), ('t-grat', 'Gratuity'), ('t-leave', 'Leave encashment'), ('t-ff', 'Full & final'), ('t-arr', 'Arrears'), ('t-ctc', 'CTC')]
    inner = ('<div class="gx-wrap"><div class="gx-card"><h2>Accounting Tools: Payroll &amp; HR calculators</h2>'
      '<p class="gx-n ok">Everything is calculated in this browser. Nothing is uploaded or stored on our server. Statutory rates, ceilings and divisors are NOT built in: enter them on the Settings tab from the current notification, with its reference and the date you verified it.</p>'
      '<div id="ma-tabs" class="gw-tabs">' + ''.join('<button type="button" data-t="' + i + '">' + t + '</button>' for i, t in tabs) + '</div>'
      # settings
      '<div id="t-set"><div class="gw-box"><h3>Statutory values (user-entered)</h3>' +
      row(n('st-pfRate', 'Employee PF rate %'), n('st-erPfRate', 'Employer PF rate %'), n('st-pfWageCeiling', 'PF wage ceiling Rs. (blank = none)')) +
      row(n('st-esiRate', 'Employee ESI rate %'), n('st-erEsiRate', 'Employer ESI rate %'), n('st-esiLimit', 'ESI wage limit Rs. (monthly gross)')) +
      '<label><input type="checkbox" id="st-esiRound"> Round ESI up to the next rupee (salary slip)</label> <label><input type="checkbox" id="st-roundRupee"> Round PF/ESI working to whole rupees</label>' + row(n('st-epsRate', 'Employer EPS share % of wage'), n('st-edliRate', 'EDLI rate %'), n('st-adminRate', 'EPF admin charge %')) +
      row(n('st-hraMetroPct', 'HRA: metro % of salary'), n('st-hraNonMetroPct', 'HRA: non-metro % of salary'), n('st-hraRentLessPct', 'HRA: rent less % of salary')) +
      row(n('st-gratDays', 'Gratuity days per year'), n('st-gratDivisor', 'Gratuity divisor'), n('st-gratCap', 'Gratuity ceiling Rs. (blank = none)'), n('st-gratMinYears', 'Qualifying service (years)')) +
      row(n('st-leaveDivisor', 'Leave encashment divisor'), f('st-src', 'Notification / source reference'), f('st-verified', 'Verified on (date)', 'date')) +
      '<div class="gx-btns">' + btn('st-save', 'Save settings in this browser') + '</div><div id="st-msg"></div>'
      '<p class="gx-n">Income-tax Act, 2025 applies from 1 April 2026 and the Labour Codes came into force on 21 November 2025: wage definitions, PF/ESI and gratuity rules may differ from earlier practice. Verify each figure on the official source for the period concerned.</p></div></div>'
      # slip
      '<div id="t-slip" hidden><div class="gw-box"><h3>Employer and employee</h3>' + row(f('ss-co', 'Employer name'), f('ss-month', 'Month / period', 'text', 'e.g. November 2026'), f('ss-name', 'Employee name'), f('ss-id', 'Employee ID')) +
      row(f('ss-desig', 'Designation'), f('ss-dept', 'Department'), f('ss-pan', 'PAN'), f('ss-uan', 'UAN / PF no.'), f('ss-bank', 'Bank account', 'text', 'Only the last 4 digits are printed.'), f('ss-doj', 'Date of joining', 'date')) +
      '<h3>Monthly salary (full month) and attendance</h3>' + row(n('ss-basic', 'Basic'), n('ss-hra', 'HRA'), n('ss-conv', 'Conveyance'), n('ss-special', 'Special allowance'), n('ss-medical', 'Medical'), n('ss-other', 'Other allowance')) +
      row(n('ss-bonus', 'Bonus / incentive (this month)'), n('ss-arrears', 'Arrears (this month)'), n('ss-working', 'Working days in month'), n('ss-paid', 'Paid days')) +
      '<h3>Other deductions</h3>' + row(n('ss-pt', 'Professional tax'), n('ss-tds', 'TDS on salary'), n('ss-loan', 'Loan / advance'), n('ss-dother', 'Other deductions')) +
      '<div class="gx-btns">' + btn('ss-run', 'Calculate') + btn('ss-pdf', 'Download A4 PDF') + btn('ss-test', 'Load TEST DATA', True) + '</div><div id="ss-out"></div></div></div>'
      # rent
      '<div id="t-rent" hidden><div class="gw-box"><h3>Receipts</h3>' + row(f('rr-tenant', 'Tenant (employee) name'), f('rr-landlord', 'Landlord name'), f('rr-lpan', 'Landlord PAN'), f('rr-addr', 'Rented premises address')) +
      row(F('rr-from', 'First month', 'month'), n('rr-months', 'Number of months'), F('rr-freq', 'Receipt frequency', 'select', '', '', [('monthly', 'Monthly'), ('quarterly', 'Quarterly'), ('annual', 'Annual')]), n('rr-rent', 'Monthly rent Rs.')) +
      row(f('rr-prefix', 'Receipt prefix'), n('rr-start', 'Starting number'), f('rr-mode', 'Mode of payment'), F('rr-date', 'Date', 'date')) +
      '<h3>HRA exemption working (optional)</h3>' + row(n('rr-sal', 'Salary for the period: basic + DA Rs.'), n('rr-hra', 'HRA received for the period Rs.'), F('rr-metro', 'City', 'select', '', '', [('y', 'Metro (as per your Settings)'), ('n', 'Non-metro')])) +
      '<div class="gx-btns">' + btn('rr-run', 'Calculate') + btn('rr-pdf', 'Download receipts PDF') + '</div><div id="rr-out"></div></div></div>'
      # gratuity
      '<div id="t-grat" hidden><div class="gw-box"><h3>Gratuity</h3>' + row(n('gr-wages', 'Last drawn monthly wages Rs.'), F('gr-doj', 'Date of joining', 'date'), F('gr-dol', 'Date of leaving', 'date'), n('gr-years', 'Or years of service')) +
      '<label><input type="checkbox" id="gr-round"> Count a part year of more than 6 months as a full year</label><p id="gr-svc" class="gx-n"></p><div class="gx-btns">' + btn('gr-run', 'Calculate') + '</div><div id="gr-out"></div></div></div>'
      # leave
      '<div id="t-leave" hidden><div class="gw-box"><h3>Leave encashment</h3>' + row(n('le-basic', 'Monthly basic + DA Rs.'), n('le-days', 'Days to encash')) + '<div class="gx-btns">' + btn('le-run', 'Calculate') + '</div><div id="le-out"></div></div></div>'
      # ff
      '<div id="t-ff" hidden><div class="gw-box"><h3>Full and final settlement</h3>' + row(f('ff-co', 'Employer'), f('ff-name', 'Employee'), F('ff-doj', 'Date of joining', 'date'), F('ff-lwd', 'Last working day', 'date')) +
      row(n('ff-salary', 'Salary payable'), n('ff-leave', 'Leave encashment'), n('ff-grat', 'Gratuity'), n('ff-bonus', 'Bonus / incentive'), n('ff-odue', 'Other dues')) +
      row(n('ff-notice', 'Notice-period recovery'), n('ff-loan', 'Loan / advance recovery'), n('ff-tds', 'TDS on settlement'), n('ff-orec', 'Other recoveries')) +
      '<div class="gx-btns">' + btn('ff-run', 'Calculate') + btn('ff-pdf', 'Download PDF') + '</div><div id="ff-out"></div></div></div>'
      # arrears
      '<div id="t-arr" hidden><div class="gw-box"><h3>Salary arrears</h3>' + row(n('ar-months', 'Months of arrears'), n('ar-old', 'Old monthly salary'), n('ar-new', 'New monthly salary'), n('ar-ob', 'Old monthly basic'), n('ar-nb', 'New monthly basic')) + '<div class="gx-btns">' + btn('ar-run', 'Calculate') + '</div><div id="ar-out"></div></div></div>'
      # ctc
      '<div id="t-ctc" hidden><div class="gw-box"><h3>CTC breakup</h3>' + row(n('ct-ctc', 'Annual CTC Rs.'), n('ct-basic', 'Basic % of CTC'), n('ct-hra', 'HRA % of basic'), n('ct-pf', 'Employer PF per month Rs.'), n('ct-oth', 'Other fixed (annual)'), n('ct-grat', 'Gratuity (annual)'), n('ct-bonus', 'Bonus (annual)')) + '<div class="gx-btns">' + btn('ct-run', 'Calculate') + '</div><div id="ct-out"></div></div></div>'
      '</div></div>')
    js = '(function(){var s=["payroll.js","ui.js"],i=0;function n(){if(i>=s.length)return;var e=document.createElement("script");e.src="assets/acctwork/"+s[i++]+"?v=20261217";e.onload=n;document.body.appendChild(e)}n()})();'
    basis = ['Reference law: Income-tax Act, 2025 (tax year 2026-27 onwards) and Income-tax Act, 1961 for earlier years; Employees\' Provident Funds Act, 1952; Employees\' State Insurance Act, 1948; Payment of Gratuity Act, 1972; and the Labour Codes in force from 21 November 2025: verify applicability for the period.',
             'No statutory rate, ceiling, divisor or percentage is built in. You enter each on the Settings tab with the notification reference and verification date; results that depend on a missing value are flagged.',
             'Salary slips, receipts and settlements are computer-generated working papers. Form 16 / 16A must be downloaded from TRACES; this tool does not issue them. Professional review is needed before reliance.',
             'Data stays in your browser. Bank account numbers are masked on printed slips.']
    return ('accounting-tools.html', 'Accounting Tools: Salary Slip, Rent Receipt, HRA, Gratuity | MADIVA ARTHNITI ADVISORS LLP',
            'Salary slip with A4 PDF, rent receipts with HRA working, gratuity, leave encashment, full and final settlement, arrears and CTC calculators. Runs in your browser.',
            'Accounting Tools', 'Payroll and HR calculators: salary slip, rent receipts and HRA, gratuity, leave encashment, full and final, arrears and CTC.', 'Accounting Tools', inner, js, basis)


def p_comp():
    f = lambda i, l, k='text', h='': F(i, l, k, '', h)
    n = lambda i, l, h='': F(i, l, 'number', '', h)
    row = lambda *a: '<div class="gx-row">' + ''.join(a) + '</div>'
    btn = lambda i, t, ghost=False: '<button class="gx-b' + (' ghost' if ghost else '') + '" id="' + i + '" type="button">' + t + '</button>'
    tabs = [('t-emp', 'Employee master'), ('t-reg', 'Payroll register'), ('t-pe', 'PF / ESI working'), ('t-tds', 'Salary TDS working'), ('t-rec', 'TDS reconciliation'), ('t-f16', 'Form 16 / 16A tracker')]
    inner = ('<div class="gx-wrap"><div class="gx-card"><h2>Payroll Compliance Tools</h2>'
      '<p class="gx-n ok">Calculated in this browser; data is stored only in this browser. PAN is masked on screen, bank account keeps the last 4 digits only, and Aadhaar is not collected. Statutory rates come from the Settings tab of <a href="accounting-tools.html">Accounting Tools</a> and are not built in.</p>'
      '<div id="ma-tabs">' + ''.join('<button type="button" data-t="' + i + '">' + t + '</button>' for i, t in tabs) + '</div>'
      '<div id="t-emp"><div class="gw-box"><h3>Add employee</h3>' + row(f('em-id', 'Employee ID'), f('em-name', 'Name'), f('em-pan', 'PAN'), f('em-uan', 'UAN (12 digits)'), f('em-esic', 'ESIC no.')) + row(f('em-bank4', 'Bank account: last 4 digits only'), f('em-ifsc', 'IFSC'), F('em-doj', 'Date of joining', 'date'), f('em-desig', 'Designation'), f('em-dept', 'Department')) +
      row(n('em-basic', 'Basic (monthly)'), n('em-hra', 'HRA'), n('em-conv', 'Conveyance'), n('em-special', 'Special allowance'), n('em-medical', 'Medical'), n('em-other', 'Other')) +
      '<div class="gx-btns">' + btn('em-add', 'Save employee') + btn('em-exp', 'Export CSV', True) + '<label class="gx-b ghost" style="cursor:pointer">Import CSV<input id="em-file" type="file" accept=".csv" hidden></label></div><div id="em-msg"></div><div id="em-list"></div></div></div>'
      '<div id="t-reg" hidden><div class="gw-box"><h3>Monthly payroll register</h3>' + row(f('rg-month', 'Month', 'text', 'e.g. November 2026'), n('rg-wd', 'Working days'), n('rg-pt', 'Professional tax per employee (flat)')) + '<div class="gx-btns">' + btn('rg-run', 'Calculate') + btn('rg-x', 'Download Excel') + '</div><div id="rg-warn"></div><div id="rg-out"></div></div></div>'
      '<div id="t-pe" hidden><div class="gw-box"><h3>PF and ESI contribution working</h3>' + row(n('pe-wd', 'Working days')) + '<div class="gx-btns">' + btn('pe-run', 'Calculate') + btn('pe-x', 'Download Excel') + '</div><div id="pe-warn"></div><div id="pe-out"></div></div></div>'
      '<div id="t-tds" hidden><div class="gw-box"><h3>TDS on salary: annual working</h3><p class="gx-n">Enter the slab table, rebate and cess for the tax year and regime from the Finance Act / CBDT notification. None is built in.</p>' + row(F('td-emp', 'Employee (optional)', 'select', '', '', [('', '(manual entry)')]), n('td-inc', 'Annual taxable salary income'), n('td-std', 'Standard deduction'), n('td-od', 'Other deductions allowed')) +
      '<div class="gx-f"><label for="td-slabs">Slabs: one per line as "upper limit, rate %" (write none for the top slab)</label><textarea id="td-slabs" rows="6" placeholder="300000, 0&#10;700000, 5&#10;none, 10"></textarea></div>' + row(n('td-rl', 'Rebate: income limit'), n('td-rm', 'Rebate: maximum'), n('td-cess', 'Cess %'), n('td-done', 'TDS already deducted'), n('td-ml', 'Months remaining')) + '<label><input type="checkbox" id="td-mr"> Apply marginal relief on the rebate limit (verify the provision)</label><div class="gx-btns">' + btn('td-run', 'Calculate') + '</div><div id="td-out"></div></div></div>'
      '<div id="t-rec" hidden><div class="gw-box"><h3>TDS reconciliation: books, return, challan</h3><div class="gx-f"><label for="rc-in">Paste CSV lines: key, books TDS, return TDS, challan TDS</label><textarea id="rc-in" rows="8" placeholder="Deductee A - 194C, 1000, 1000, 1000"></textarea></div>' + row(n('rc-tol', 'Tolerance Rs. (0 = exact)')) + '<div class="gx-btns">' + btn('rc-run', 'Reconcile') + btn('rc-x', 'Download Excel') + '</div><div id="rc-out"></div></div></div>'
      '<div id="t-f16" hidden><div class="gw-box"><h3>Form 16 / 16A tracker</h3><p class="gx-n">Certificates must be downloaded from TRACES and issued by the deductor. This register only tracks status; it does not generate Form 16 or 16A.</p>' + row(f('f6-party', 'Employee / deductee'), f('f6-pan', 'PAN'), F('f6-form', 'Form', 'select', '', '', [('Form 16', 'Form 16'), ('Form 16A', 'Form 16A')]), f('f6-year', 'Tax year / FY'), F('f6-quarter', 'Quarter', 'select', '', '', [('Q1', 'Q1'), ('Q2', 'Q2'), ('Q3', 'Q3'), ('Q4', 'Q4'), ('Annual', 'Annual')])) +
      row(F('f6-status', 'Status', 'select', '', '', [('Pending', 'Pending'), ('Downloaded from TRACES', 'Downloaded from TRACES'), ('Issued to party', 'Issued to party'), ('Not applicable', 'Not applicable')]), f('f6-certno', 'Certificate no.'), F('f6-date', 'Date', 'date')) + '<div class="gx-btns">' + btn('f6-add', 'Add entry') + btn('f6-x', 'Download Excel', True) + '</div><div id="f6-list"></div></div></div>'
      '</div></div>')
    js = '(function(){var s=["payroll.js","payroll2.js","ui2.js"],i=0;function n(){if(i>=s.length)return;var e=document.createElement("script");e.src="assets/acctwork/"+s[i++]+"?v=20261217";e.onload=n;document.body.appendChild(e)}n()})();'
    basis = ['Reference: Income-tax Act, 2025 / Income-tax Act, 1961 as applicable to the tax year; EPF and ESI statutes and schemes. Slabs, rebate, cess, PF/ESI rates and heads are entered by you and are not built in.',
             'Working papers only. Form 16 / 16A are issued from TRACES. Returns (Form 24Q / 26Q) are prepared and filed separately in the official utilities.',
             'Employee data is held only in this browser: it is not a substitute for a secured, access-controlled server database. Do not enter full bank account or Aadhaar numbers.']
    return ('payroll-compliance-tools.html', 'Payroll Compliance Tools: Employee Master, PF/ESI, Salary TDS | MADIVA ARTHNITI ADVISORS LLP',
            'Employee master, payroll register, PF and ESI working, salary TDS working, TDS reconciliation and Form 16/16A tracker. Runs in your browser.',
            'Payroll Compliance Tools', 'Employee master, payroll register, PF and ESI working, salary TDS working, TDS reconciliation and Form 16 / 16A tracker.', 'Payroll Compliance Tools', inner, js, basis)

PAGES = [p_accounting, p_comp]

def build_pages(page, hero, cta, OUT):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'acctwork')
    os.makedirs(os.path.join(OUT, 'assets', 'acctwork'), exist_ok=True)
    for f in ('payroll.js', 'payroll2.js', 'ui.js', 'ui2.js'):
        shutil.copy(os.path.join(here, f), os.path.join(OUT, 'assets', 'acctwork', f))
    for fn in PAGES:
        f, title, desc, h1, intro, crumb, inner, js, basis = fn()
        page(f, title, desc, f, shell(hero, cta, h1, intro, crumb, inner, js, basis), HEAD)
