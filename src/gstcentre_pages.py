# Page builders for the MADIVA GST Utility Centre (plain concatenation, no %-formatting).
import os
import gstcentre as G
from gstcentre import F, shell, official_btns, PORTAL_HSN, PORTAL_TXP, SOURCES, OFFICIAL_LINKS, HEAD, DISC

YES_NO = [('no', 'No'), ('yes', 'Yes')]


def tabs_html(items):
    return ('<div class="gx-tabs" role="tablist">' + ''.join(
        '<button type="button" role="tab" data-t="' + i + '" aria-selected="false">' + l + '</button>' for i, l in items) + '</div>')


# =========================================================================== HSN / SAC
def p_hsn():
    inner = ('<div class="gx-wrap"><div class="gx-card"><h2>HSN / SAC code search</h2>'
             '<p class="gx-n">This page lists the 2-digit HSN chapters (Customs Tariff / GST Tariff) and the 4-digit SAC service headings used in GST. '
             'Full 4, 6 and 8-digit code descriptions, the GST rate, cess, effective date and notification number change by notification, so they are '
             'not reproduced here from memory. For any code, rate or description, use the official HSN/SAC search on the GST Portal, which is the source of record.</p>'
             + official_btns() +
             '<div class="gx-row">' + F('hs-q', 'Search by code or words', 'text', '', 'Example: 8517, 9983, software, transport, cotton', ph='Code or description') +
             F('hs-t', 'Type', 'select', '', '', [('all', 'Goods and Services'), ('g', 'Goods (HSN)'), ('s', 'Services (SAC)')]) + '</div>'
             '<div id="hs-hint" class="gx-n ok" hidden></div>'
             '<div class="gx-btns"><button class="gx-b" id="hs-csv" type="button">Download results (CSV, opens in Excel)</button>'
             '<button class="gx-b ghost" id="hs-print" type="button">Print / Save as PDF</button></div>'
             '<div class="gx-tw"><table class="gx-t" id="hs-tab"><thead><tr><th>Code</th><th>Type</th><th>Digits</th><th>Heading / chapter description</th>'
             '<th>GST rate (CGST / SGST / IGST / Cess)</th><th>Effective date / notification</th><th>Status</th></tr></thead><tbody></tbody></table></div>'
             '<p class="gx-n warn">Rates are shown as &ldquo;Verification Required&rdquo; because the rate for a given 4, 6 or 8-digit code, its effective date and its source notification '
             'must be confirmed from the GST Portal or the CBIC notification before use. If you note a verified rate, record it in the <a href="gst-rate-finder.html">GST Rate Finder</a> '
             'with its notification number and date.</p></div></div>')
    js = r"""
(function(){var $=GX.$,rows=[];
GX.CHAP.forEach(function(c){rows.push({code:c[0],type:'g',digits:2,desc:c[1]})});
GX.SAC.forEach(function(c){rows.push({code:c[0],type:'s',digits:4,desc:c[1]})});
var cur=[];
function render(){var q=$('hs-q').value.trim().toLowerCase(),t=$('hs-t').value,hint=$('hs-hint');
 var qd=q.replace(/\D/g,'');var out=rows.filter(function(r){if(t!=='all'&&r.type!==t)return false;if(!q)return true;
  if(/^\d+$/.test(q)){return q.indexOf(r.code)===0||r.code.indexOf(q)===0}
  return r.desc.toLowerCase().indexOf(q)>-1||r.code.indexOf(q)>-1});
 hint.hidden=true;
 if(/^\d{4,8}$/.test(q)){var ch=q.slice(0,2);var chap=GX.CHAP.filter(function(c){return c[0]===ch})[0];var sac=GX.SAC.filter(function(c){return c[0]===q.slice(0,4)})[0];
  if(q[0]==='9'&&q[1]==='9'&&sac){hint.hidden=false;hint.innerHTML='Code '+GX.esc(q)+' falls under SAC heading '+sac[0]+': '+GX.esc(sac[1])+'. Confirm the full code, description and rate on the official portal.'}
  else if(chap){hint.hidden=false;hint.innerHTML='Code '+GX.esc(q)+' falls under HSN chapter '+chap[0]+': '+GX.esc(chap[1])+'. The '+q.length+'-digit description and rate must be confirmed on the official portal.'}}
 cur=out;var b=document.querySelector('#hs-tab tbody');
 b.innerHTML=out.map(function(r){return '<tr><td><b>'+r.code+'</b></td><td>'+(r.type==='g'?'Goods':'Services')+'</td><td>'+r.digits+'</td><td>'+GX.esc(r.desc)+'</td><td><span class="gx-pill warn">Verification Required</span></td><td>Verification Required</td><td>Not verified. Use official portal</td></tr>'}).join('')||'<tr><td colspan="7">No chapter or heading matched. Use the official HSN/SAC search for detailed codes.</td></tr>'}
$('hs-q').addEventListener('input',render);$('hs-t').addEventListener('change',render);
$('hs-csv').addEventListener('click',function(){var d=[['Code','Type','Digits','Description','GST rate','Effective date / notification','Status']];
 cur.forEach(function(r){d.push([r.code,r.type==='g'?'Goods':'Services',r.digits,r.desc,'Verification Required','Verification Required','Not verified. Use official portal'])});GX.download('hsn-sac-headings.csv',GX.csv(d))});
$('hs-print').addEventListener('click',function(){window.print()});render();})();
"""
    basis = ['HSN: Customs Tariff based Harmonised System; GST rates are notified by the Central Government on the recommendation of the GST Council (section 9 CGST Act, 2017; section 5 IGST Act, 2017). SAC: Services Accounting Codes (heading 99).',
             'Rate, cess, effective date and notification for any 4, 6 or 8-digit code: <a href="' + PORTAL_HSN + '" target="_blank" rel="noopener noreferrer">official HSN/SAC search</a> and CBIC notifications.',
             'No bulk code-wise rate table is bundled on this page because no officially verified bulk data feed was available to this site. Nothing is estimated or invented. Historical rates and invoice-date lookup can be recorded in the Rate Finder.']
    return ('gst-hsn-search.html', 'HSN and SAC Code Search | GST Utility Centre | MADIVA ARTHNITI ADVISORS LLP',
            'Search HSN chapters and SAC headings, with direct access to the official GST Portal HSN/SAC search for codes, rates and notifications.',
            'HSN / SAC Code Search', 'Search HSN chapters and SAC headings. Detailed codes and rates are confirmed on the official GST Portal.',
            'HSN / SAC Search', inner, js, basis)


# =========================================================================== Rate finder
def p_rate():
    inner = ('<div class="gx-wrap"><div class="gx-two"><div class="gx-card"><h2>Record a rate</h2>'
             '<p class="gx-n warn">Enter only rates you have confirmed from the GST Portal or a CBIC notification. Records are kept in this browser only and are labelled &ldquo;user-entered, not verified by MADIVA&rdquo;.</p>'
             '<div class="gx-row">' + F('rt-code', 'HSN / SAC code', 'text', '', '', ph='e.g. 9983') + F('rt-desc', 'Description', 'text', '', '', ph='Goods or service') +
             F('rt-rate', 'Total GST rate (%)', 'number', '', 'CGST + SGST, or IGST') + F('rt-cess', 'Cess (%)', 'number', '0') +
             F('rt-from', 'Effective from', 'date') + F('rt-to', 'Effective to (blank if continuing)', 'date') +
             F('rt-not', 'Notification number', 'text', '', '', ph='e.g. Notification No. __/20__-Central Tax (Rate)') + F('rt-nd', 'Notification date', 'date') +
             F('rt-url', 'Source URL', 'text', '', 'Official portal or CBIC page', ph='https://') + '</div>'
             '<div class="gx-btns"><button class="gx-b" id="rt-add" type="button">Add record</button></div><div id="rt-msg" class="gx-n"></div></div>'
             '<div class="gx-card"><h2>Find rate for an invoice date</h2><div class="gx-row">' + F('rf-q', 'HSN / SAC code or words', 'text', '', '', ph='Code or description') +
             F('rf-date', 'Invoice / supply date', 'date') + F('rf-amt', 'Taxable value (optional)', 'number', '') +
             F('rf-sup', 'Supply type', 'select', '', '', [('intra', 'Within the state (CGST + SGST)'), ('inter', 'Between states (IGST)')]) + '</div>'
             '<div class="gx-btns"><button class="gx-b" id="rf-go" type="button">Find rate</button></div><div id="rf-out"></div></div></div>'
             '<div class="gx-card"><h2>Rate history (your records)</h2><div class="gx-btns"><button class="gx-b ghost sm" id="rt-csv" type="button">Download CSV</button>'
             '<button class="gx-b ghost sm" id="rt-clear" type="button">Clear all records</button></div>'
             '<div class="gx-tw"><table class="gx-t" id="rt-tab"><thead><tr><th>Code</th><th>Description</th><th class="n">GST %</th><th class="n">Cess %</th><th>From</th><th>To</th><th>Notification</th><th>Source</th><th>Status</th><th></th></tr></thead><tbody></tbody></table></div>'
             '<p class="gx-n">The rate applicable to a supply is generally the rate in force on the time of supply (section 12 / 13 CGST Act, 2017), not the invoice date alone. This tool matches on the date you give. '
             'If no record covers that date, it says so and does not assume a rate.</p></div></div>')
    js = r"""
(function(){var $=GX.$,K='gx_rates';
function get(){return GX.store(K)||[]}
function put(a){GX.store(K,a)}
function fmt(d){return d?d.split('-').reverse().join('-'):''}
function draw(){var a=get();document.querySelector('#rt-tab tbody').innerHTML=a.map(function(r,i){return '<tr><td>'+GX.esc(r.code)+'</td><td>'+GX.esc(r.desc)+'</td><td class="n">'+r.rate+'</td><td class="n">'+r.cess+'</td><td>'+fmt(r.from)+'</td><td>'+(fmt(r.to)||'Continuing')+'</td><td>'+GX.esc(r.not)+(r.nd?' dt. '+fmt(r.nd):'')+'</td><td>'+(r.url?'<a href="'+GX.esc(r.url)+'" target="_blank" rel="noopener noreferrer">link</a>':'')+'</td><td><span class="gx-pill warn">User-entered, not verified</span></td><td><button class="gx-b ghost sm" data-d="'+i+'">Remove</button></td></tr>'}).join('')||'<tr><td colspan="10">No records yet.</td></tr>'}
document.querySelector('#rt-tab').addEventListener('click',function(e){var d=e.target.getAttribute('data-d');if(d!==null){var a=get();a.splice(+d,1);put(a);draw()}});
$('rt-add').addEventListener('click',function(){var m=$('rt-msg'),r={code:$('rt-code').value.trim(),desc:$('rt-desc').value.trim(),rate:$('rt-rate').value,cess:$('rt-cess').value||'0',from:$('rt-from').value,to:$('rt-to').value,not:$('rt-not').value.trim(),nd:$('rt-nd').value,url:$('rt-url').value.trim()};
 if(!r.code||r.rate===''||!r.from){m.className='gx-n bad';m.textContent='Code, rate and effective-from date are required.';return}
 if(r.to&&r.to<r.from){m.className='gx-n bad';m.textContent='Effective-to date cannot be before effective-from date.';return}
 if(+r.rate<0||+r.rate>100){m.className='gx-n bad';m.textContent='Rate must be between 0 and 100.';return}
 if(r.url&&!/^https:\/\//i.test(r.url)){m.className='gx-n bad';m.textContent='Source URL must start with https://';return}
 var a=get();var overlap=a.some(function(x){return x.code===r.code&&!((x.to&&x.to<r.from)||(r.to&&r.to<x.from))});
 a.push(r);put(a);draw();m.className='gx-n '+(overlap?'warn':'ok');m.textContent=overlap?'Saved, but this period overlaps an earlier record for the same code. Please check.':'Record saved in this browser.'});
$('rf-go').addEventListener('click',function(){var q=$('rf-q').value.trim().toLowerCase(),d=$('rf-date').value,amt=GX.n($('rf-amt').value),o=$('rf-out');
 if(!q||!d){o.innerHTML='<p class="gx-n bad">Enter a code or words and a date.</p>';return}
 var a=get().filter(function(r){return (r.code.toLowerCase().indexOf(q)===0||r.desc.toLowerCase().indexOf(q)>-1)});
 var hit=a.filter(function(r){return r.from<=d&&(!r.to||d<=r.to)});
 if(!a.length){o.innerHTML='<p class="gx-n warn"><b>Verification Required.</b> No record of yours matches. Check the rate on the <a href="'+'""" + PORTAL_HSN + r"""'+'" target="_blank" rel="noopener noreferrer">official HSN/SAC search</a> and add it above.</p>';return}
 if(!hit.length){o.innerHTML='<p class="gx-n warn"><b>Verification Required.</b> Your records for this code do not cover '+fmt(d)+'. Nothing is assumed. Records found: '+a.map(function(r){return fmt(r.from)+' to '+(fmt(r.to)||'continuing')+' at '+r.rate+'%'}).join('; ')+'.</p>';return}
 var h=hit[hit.length-1],rate=+h.rate,cess=+h.cess,intra=$('rf-sup').value==='intra';
 var s='<div class="gx-n ok"><b>'+GX.esc(h.code)+'</b> '+GX.esc(h.desc)+' on '+fmt(d)+': <b>'+rate+'%</b>'+(cess?' + cess '+cess+'%':'')+(intra?' (CGST '+rate/2+'% + SGST '+rate/2+'%)':' (IGST '+rate+'%)')+'. Source: '+GX.esc(h.not||'not recorded')+'. <span class="gx-pill warn">User-entered, not verified</span></div>';
 if(amt>0){var t=GX.r2(amt*rate/100),c=GX.r2(amt*cess/100);s+='<div class="gx-tw"><table class="gx-t"><tbody><tr><td>Taxable value</td><td class="n">'+GX.inr(amt)+'</td></tr>'+(intra?'<tr><td>CGST</td><td class="n">'+GX.inr(t/2)+'</td></tr><tr><td>SGST / UTGST</td><td class="n">'+GX.inr(t/2)+'</td></tr>':'<tr><td>IGST</td><td class="n">'+GX.inr(t)+'</td></tr>')+(cess?'<tr><td>Cess</td><td class="n">'+GX.inr(c)+'</td></tr>':'')+'<tr><td><b>Total</b></td><td class="n"><b>'+GX.inr(amt+t+c)+'</b></td></tr></tbody></table></div>'}
 if(hit.length>1)s+='<p class="gx-n warn">More than one of your records covers this date. The latest entered is shown. Please remove the wrong one.</p>';
 o.innerHTML=s});
$('rt-csv').addEventListener('click',function(){var d=[['Code','Description','GST %','Cess %','From','To','Notification','Notification date','Source URL','Status']];get().forEach(function(r){d.push([r.code,r.desc,r.rate,r.cess,r.from,r.to,r.not,r.nd,r.url,'User-entered, not verified'])});GX.download('gst-rate-records.csv',GX.csv(d))});
$('rt-clear').addEventListener('click',function(){if(get().length&&confirm('Remove all rate records saved in this browser?')){put([]);draw()}});
draw();})();
"""
    basis = ['Rate applicable follows the time of supply: section 12 (goods) and section 13 (services) CGST Act, 2017; rates and cess are notified under section 9 CGST Act and the GST (Compensation to States) Act where applicable.',
             'This finder does not hold a rate database. It stores only rates you enter, with their notification number, effective dates and source link, so that invoice-date lookup and history comparison are possible without guessing.',
             'Any rate not backed by a record shows &ldquo;Verification Required&rdquo;. Confirm every rate on the <a href="' + PORTAL_HSN + '" target="_blank" rel="noopener noreferrer">official portal</a> before using it on an invoice.']
    return ('gst-rate-finder.html', 'GST Rate Finder | GST Utility Centre | MADIVA ARTHNITI ADVISORS LLP',
            'Record notified GST rates with effective dates and notifications, and find the rate for an invoice date without assuming unverified rates.',
            'GST Rate Finder', 'Find the rate that applied on an invoice date from rates you have confirmed, with CGST, SGST and IGST break-up.',
            'GST Rate Finder', inner, js, basis)


# =========================================================================== GSTIN verification
def p_gstin():
    inner = ('<div class="gx-wrap"><div class="gx-card"><h2>GSTIN format and checksum check</h2>'
             '<p class="gx-n">This check runs in your browser. It tests the structure, state code, PAN component and check character of a GSTIN. '
             'It does <b>not</b> tell you whether the GSTIN is Active, Suspended or Cancelled. That status can only come from the official GST Portal.</p>'
             '<div class="gx-row">' + F('gs-in', 'GSTIN', 'text', '', '15 characters', ph='15-character GSTIN') + '</div>'
             '<div class="gx-btns"><button class="gx-b" id="gs-go" type="button">Check format</button></div><div id="gs-out"></div>'
             '<h3>Check the registration status on the official portal</h3>'
             '<p class="gx-n">The official search shows the legal name, trade name, registration date, constitution, status and filing details. It needs a CAPTCHA that you enter yourself. This site does not bypass it and does not store the result.</p>'
             + official_btns() + '</div>'
             '<div class="gx-card"><h2>Check several GSTINs</h2><div class="gx-f"><label for="gs-many">One GSTIN per line</label><textarea id="gs-many" rows="6" placeholder="Paste GSTINs here"></textarea></div>'
             '<div class="gx-btns"><button class="gx-b" id="gs-mgo" type="button">Check all</button><button class="gx-b ghost" id="gs-mcsv" type="button">Download result (CSV)</button></div>'
             '<div class="gx-tw"><table class="gx-t" id="gs-mt"><thead><tr><th>GSTIN</th><th>State</th><th>PAN</th><th>Entity type</th><th>Format / checksum</th><th>Portal status</th></tr></thead><tbody></tbody></table></div></div></div>')
    js = r"""
(function(){var $=GX.$,last=[];
function one(g){var r=GX.gstinCheck(g);return r}
$('gs-go').addEventListener('click',function(){var r=one($('gs-in').value),o=$('gs-out');
 var s='<div class="gx-tw"><table class="gx-t"><tbody><tr><td>GSTIN</td><td>'+GX.esc(r.gstin)+'</td></tr>';
 if(r.state)s+='<tr><td>State code</td><td>'+r.state+' - '+GX.esc(GX.stName(r.state)||'not recognised')+'</td></tr><tr><td>PAN component</td><td>'+GX.esc(r.pan)+(r.panInfo&&r.panInfo.ok?' ('+r.panInfo.type+')':'')+'</td></tr><tr><td>Entity number (13th character)</td><td>'+GX.esc(r.entity)+'</td></tr><tr><td>Check character</td><td>'+GX.esc(r.check)+(r.expected?' (expected '+r.expected+')':'')+'</td></tr>';
 s+='<tr><td>Result</td><td>'+(r.ok?'<span class="gx-pill ok">Format and checksum valid</span>':'<span class="gx-pill bad">Not valid</span>')+'</td></tr><tr><td>Registration status</td><td><span class="gx-pill warn">Not verified. Use the official portal</span></td></tr></tbody></table></div>';
 if(!r.ok)s+='<div class="gx-n bad">'+r.errors.map(GX.esc).join('<br>')+'</div>';else s+='<p class="gx-n">A valid format does not prove that the GSTIN was issued or is active. Confirm on the official portal.</p>';
 o.innerHTML=s});
$('gs-mgo').addEventListener('click',function(){var l=$('gs-many').value.split(/\r?\n/).map(function(x){return x.trim()}).filter(Boolean);last=l.map(one);
 document.querySelector('#gs-mt tbody').innerHTML=last.map(function(r){return '<tr><td>'+GX.esc(r.gstin)+'</td><td>'+(r.state?r.state+' '+GX.esc(GX.stName(r.state)):'')+'</td><td>'+GX.esc(r.pan||'')+'</td><td>'+(r.panInfo&&r.panInfo.ok?r.panInfo.type:'')+'</td><td>'+(r.ok?'<span class="gx-pill ok">Valid</span>':'<span class="gx-pill bad">'+GX.esc(r.errors[0])+'</span>')+'</td><td>Not verified</td></tr>'}).join('')||'<tr><td colspan="6">Nothing to check.</td></tr>'});
$('gs-mcsv').addEventListener('click',function(){var d=[['GSTIN','State','PAN','Entity type','Format and checksum','Portal status']];last.forEach(function(r){d.push([r.gstin,r.state?r.state+' '+GX.stName(r.state):'',r.pan||'',r.panInfo&&r.panInfo.ok?r.panInfo.type:'',r.ok?'Valid':r.errors.join('; '),'Not verified. Use official portal'])});GX.download('gstin-format-check.csv',GX.csv(d))});
})();
"""
    basis = ['GSTIN structure: 2-digit state code + 10-character PAN + entity number + letter Z + check character. The check character is computed on the first 14 characters (modulus 36).',
             'Registration status (Active / Suspended / Cancelled), legal and trade name come only from the official portal: <a href="' + PORTAL_TXP + '" target="_blank" rel="noopener noreferrer">Search Taxpayer</a>. No status is shown here and none is guessed.',
             'The official search requires a CAPTCHA. This site never bypasses, automates or scrapes it and never asks for GST Portal credentials or OTP.']
    return ('gstin-verification.html', 'GSTIN Verification | GST Utility Centre | MADIVA ARTHNITI ADVISORS LLP',
            'Check GSTIN format, state code, PAN component and check character, with a direct link to the official GST Portal taxpayer search.',
            'GSTIN Verification', 'Check the format and checksum of a GSTIN and open the official taxpayer search for its status.',
            'GSTIN Verification', inner, js, basis)


# =========================================================================== PAN based search
def p_pan():
    inner = ('<div class="gx-wrap"><div class="gx-card"><h2>PAN-based GSTIN search</h2>'
             '<p class="gx-n warn">A GSTIN cannot be worked out from a PAN. One PAN can hold registrations in several states, and each GSTIN has its own entity number and check character. '
             'This page therefore never builds or guesses a GSTIN from a PAN. The list of GSTINs against a PAN is available only from the official GST Portal.</p>'
             '<div class="gx-row">' + F('pn-in', 'PAN', 'text', '', '10 characters', ph='e.g. ABCDE1234F') + '</div>'
             '<div class="gx-btns"><button class="gx-b" id="pn-go" type="button">Check PAN format</button></div><div id="pn-out"></div>'
             '<h3>How to find GSTINs for a PAN</h3><ol class="gx-n"><li>Open the official Search Taxpayer page below.</li><li>Choose the option to search by PAN, if offered on the page, and enter the PAN.</li>'
             '<li>Enter the CAPTCHA yourself and read the list of registrations shown by the portal.</li></ol>'
             '<p class="gx-n">The options on the portal can change. If a search by PAN is not available to you, the portal will say so. Check on the portal itself.</p>'
             + official_btns() + '</div></div>')
    js = r"""
(function(){var $=GX.$;
$('pn-go').addEventListener('click',function(){var v=$('pn-in').value.trim().toUpperCase(),r=GX.panCheck(v),o=$('pn-out');
 o.innerHTML=r.ok?'<div class="gx-n ok"><b>'+GX.esc(v)+'</b>: '+GX.esc(r.msg)+'. 4th character '+v[3]+' indicates the taxpayer type only. PAN holder name, status and linked GSTINs are not shown here. Use the official portal.</div>':'<div class="gx-n bad">'+GX.esc(r.msg)+'</div>'});})();
"""
    basis = ['The PAN forms characters 3 to 12 of every GSTIN of that taxpayer, but a PAN alone does not identify the state, entity number or check character of any registration.',
             'Official method: <a href="' + PORTAL_TXP + '" target="_blank" rel="noopener noreferrer">GST Portal Search Taxpayer</a>. CAPTCHA is entered manually by you.',
             'This tool does not scrape the portal, does not use unofficial APIs and does not store PAN. Authorised GST Suvidha Provider (GSP) API access can be added later only with proper authorisation.']
    return ('pan-gstin-search.html', 'PAN-based GSTIN Search | GST Utility Centre | MADIVA ARTHNITI ADVISORS LLP',
            'Validate a PAN and find the GSTINs registered against it through the official GST Portal. GSTINs are never generated from a PAN.',
            'PAN-Based GSTIN Search', 'Validate a PAN and open the official portal to see the GSTINs registered against it.',
            'PAN-Based GSTIN Search', inner, js, basis)


# =========================================================================== Invoice generator
def p_invoice():
    typ = [('inv', 'Tax Invoice'), ('cn', 'Credit Note'), ('dn', 'Debit Note'), ('dc', 'Delivery Challan'), ('bos', 'Bill of Supply (no tax charged)')]
    its = [('b2b', 'B2B: registered recipient'), ('b2c', 'B2C: unregistered person (URP)'), ('exp_pay', 'Export with payment of IGST'),
           ('exp_lut', 'Export under LUT without payment of tax'), ('sez_pay', 'SEZ supply with payment of IGST'), ('sez_lut', 'SEZ supply under LUT without payment of tax')]
    inner = ('<div class="gx-wrap"><div class="gx-card"><h2>Invoice details</h2><div class="gx-row">'
             + F('iv-doc', 'Document', 'select', '', '', typ) + F('iv-type', 'Supply type', 'select', '', '', its) +
             F('iv-no', 'Document number', 'text', '', 'Unique per financial year. Maximum 16 characters, letters, digits, / and -', ph='e.g. MA/26-27/001') +
             F('iv-date', 'Date', 'date') + F('iv-rcm', 'Tax payable on reverse charge', 'select', '', '', YES_NO) +
             F('iv-ref', 'Original invoice number (credit / debit note)', 'text') + F('iv-refd', 'Original invoice date', 'date') + F('iv-due', 'Due date (optional)', 'date') + F('iv-irn', 'E-invoice IRN (if generated on the IRP)', 'text', '', 'Enter only the IRN issued by the e-invoice portal. This tool does not generate IRN.') + F('iv-ack', 'Ack. number and date (optional)', 'text') + '<div class="gx-f"><label for="iv-lay">Print layout</label><select id="iv-lay"><option value="l4" selected>Layout 4: Premium navy, gold and ivory (A4)</option><option value="l1">Layout 1: Navy classic</option><option value="l2">Layout 2: Gold ledger</option><option value="l3">Layout 3: Minimal ivory</option></select></div>' + '</div><div id="iv-fy" class="gx-n"></div></div>'
             '<div class="gx-two"><div class="gx-card"><h2>Supplier</h2><div class="gx-btns"><select id="su-pick" aria-label="Saved suppliers" style="padding:8px;border:1px solid #C6A15B;border-radius:8px"></select>'
             '<button class="gx-b ghost sm" id="su-save" type="button">Save supplier</button></div><div class="gx-row">'
             + F('su-name', 'Legal / trade name', 'text') + F('su-label', 'Branch / profile label (optional)', 'text', '', 'Lets you save different signatories for different businesses or branches.') + F('su-gstin', 'GSTIN', 'text') + F('su-pan', 'PAN (optional)', 'text') + '</div>' + '<div class="gx-btns"><button class="gx-b ghost sm" id="su-ver" type="button">Verify GSTIN</button><span id="su-vs" class="gx-pill" aria-live="polite"></span></div><div id="su-vd" class="gx-n" hidden></div>'
             + F('su-addr', 'Address', 'area') + '<div class="gx-row"><div class="gx-f"><label for="su-st">State</label><select id="su-st"></select></div>' + F('su-ph', 'Phone / email (optional)', 'text') + '</div>'
             '<div class="gx-row">' + F('su-bank', 'Bank details for payment (optional)', 'area', '', 'Account details are printed on the invoice only. They are not stored.') + '</div></div>'
             '<div class="gx-card"><h2>Customer</h2><div class="gx-btns"><select id="cu-pick" aria-label="Saved customers" style="padding:8px;border:1px solid #C6A15B;border-radius:8px"></select>'
             '<button class="gx-b ghost sm" id="cu-save" type="button">Save customer</button></div><div class="gx-row">'
             + F('cu-name', 'Name', 'text') + F('cu-gstin', 'GSTIN (not needed for B2C / export)', 'text') + '</div>' + '<div class="gx-btns"><button class="gx-b ghost sm" id="cu-ver" type="button">Verify GSTIN</button><span id="cu-vs" class="gx-pill" aria-live="polite"></span></div><div id="cu-vd" class="gx-n" hidden></div>'
             + F('cu-addr', 'Billing address', 'area') + '<div class="gx-row"><div class="gx-f"><label for="cu-st">Customer state</label><select id="cu-st"></select></div>'
             '<div class="gx-f"><label for="iv-pos">Place of supply</label><select id="iv-pos"></select><small>Decides CGST + SGST or IGST</small></div></div></div></div>'
             '<div class="gx-card" id="sg-card"><h2>Authorised signatory, signature, seal and logo</h2>'
             '<p class="gx-n">An uploaded signature is an <b>image signature</b>. It is not a digital signature or DSC and has no legal validity as one. A DSC must be applied with your own token on the final document.</p>'
             '<label class="gx-f" style="flex-direction:row;gap:8px;align-items:center"><input type="checkbox" id="sg-show" checked> Show signatory block on this document</label><div class="gx-row">'
             + F('sg-name', 'Authorised signatory name', 'text') + F('sg-desig', 'Designation', 'text') + F('sg-date', 'Signature date (optional)', 'date') + '</div><div class="gx-row">'
             '<div class="gx-f"><label for="sg-sig">Signature image (PNG / JPG)</label><input id="sg-sig" type="file" accept="image/png,image/jpeg"></div>'
             '<div class="gx-f"><label for="sg-seal">Company seal / stamp (PNG / JPG, optional)</label><input id="sg-seal" type="file" accept="image/png,image/jpeg"></div>'
             '<div class="gx-f"><label for="sg-logo">Company logo (PNG / JPG, optional)</label><input id="sg-logo" type="file" accept="image/png,image/jpeg"></div>'
             '<div class="gx-f"><label for="sg-qr">E-invoice QR image from the IRP (optional)</label><input id="sg-qr" type="file" accept="image/png,image/jpeg"><small>Use only the QR issued by the e-invoice portal. This tool does not generate IRN or QR.</small></div></div>'
             '<div class="gx-btns"><button class="gx-b ghost sm" id="sg-use" type="button">Use invoice date</button><button class="gx-b ghost sm" id="sg-clr" type="button">Remove images</button></div><div id="sg-msg" class="gx-n"></div>'
             '<h3>Signature preview</h3><div id="sg-prev" class="sg-prev"></div><p class="gx-n">Click Save supplier above to keep this signatory with the supplier / branch profile in this browser.</p></div>'
             '<div class="gx-card"><h2>Ship to / delivery</h2><label class="gx-f" style="flex-direction:row;gap:8px;align-items:center"><input type="checkbox" id="sh-same" checked> Same as billing address</label><div id="sh-box" hidden><div class="gx-row">'
             + F('sh-name', 'Shipping name', 'text') + F('sh-gstin', 'Shipping GSTIN (optional)', 'text') + '</div>' + F('sh-addr', 'Delivery address', 'area') + '<div class="gx-row"><div class="gx-f"><label for="sh-st">Delivery state</label><select id="sh-st"></select></div></div></div></div>'
             '<div class="gx-card"><h2>Items</h2><div class="gx-btns"><button class="gx-b ghost sm" id="it-add" type="button">Add item</button>'
             '<label class="gx-b ghost sm" style="cursor:pointer">Import items (CSV)<input id="it-file" type="file" accept=".csv,text/csv" hidden></label>'
             '<button class="gx-b ghost sm" id="it-tpl" type="button">Download CSV format</button></div>'
             '<div class="gx-tw"><table class="gx-t gx-it" id="it-tab"><thead><tr><th>Description</th><th>HSN / SAC</th><th>Qty</th><th>Unit</th><th>Rate (excl. tax)</th><th>Discount</th><th>GST %</th><th>Cess %</th><th class="n">Taxable</th><th></th></tr></thead><tbody></tbody></table></div>'
             '<p class="gx-n">CSV columns: description, hsn, qty, unit, rate, discount, gst, cess. Excel files can be saved as CSV before import.</p></div>'
             '<div class="gx-card"><h2>Terms and notes</h2>' + F('iv-note', 'Terms and conditions / notes (optional)', 'area') + '</div>'
             '<div id="iv-err"></div><div class="gx-btns"><button class="gx-b" id="iv-print" type="button">Print / Save as PDF (A4)</button>'
             '<button class="gx-b ghost" id="iv-reg" type="button">Save to invoice register</button><button class="gx-b ghost" id="iv-regcsv" type="button">Download register (CSV)</button></div>'
             '<div id="iv-regmsg" class="gx-n"></div>'
             '<div class="gx-card"><h2>Preview</h2><div id="inv-sheet"></div></div></div>')
    js = r"""
(function(){var $=GX.$,SUP='gx_sup',CUS='gx_cus',REG='gx_invreg';
var DN={inv:'TAX INVOICE',cn:'CREDIT NOTE',dn:'DEBIT NOTE',dc:'DELIVERY CHALLAN',bos:'BILL OF SUPPLY'};
$('su-st').innerHTML=GX.stOpts('19');$('cu-st').innerHTML=GX.stOpts('');$('sh-st').innerHTML=GX.stOpts('');$('sh-same').addEventListener('change',function(){$('sh-box').hidden=this.checked;refresh()});
$('iv-pos').innerHTML=GX.stOpts('')+'<option value="96">96 - Outside India (export)</option>';
$('iv-date').value=new Date().toISOString().slice(0,10);
function items(){return [].slice.call(document.querySelectorAll('#it-tab tbody tr')).map(function(tr){var g=function(c){return tr.querySelector('.'+c).value};return {d:g('d'),h:g('h'),q:GX.n(g('q')),u:g('u'),r:GX.n(g('r')),dis:GX.n(g('dis')),gst:GX.n(g('gst')),cess:GX.n(g('cess')),tr:tr}})}
function addRow(v){v=v||{};var tr=document.createElement('tr');
 tr.innerHTML='<td class="dcell"><input class="d" value="'+GX.esc(v.d||'')+'"></td><td><input class="h" value="'+GX.esc(v.h||'')+'" style="min-width:80px"></td><td><input class="q" type="number" min="0" step="any" value="'+(v.q==null?1:v.q)+'"></td><td><input class="u" value="'+GX.esc(v.u||'NOS')+'" style="min-width:60px"></td><td><input class="r" type="number" min="0" step="any" value="'+(v.r==null?'':v.r)+'"></td><td><input class="dis" type="number" min="0" step="any" value="'+(v.dis||0)+'"></td><td><input class="gst" type="number" min="0" max="100" step="any" value="'+(v.gst==null?'':v.gst)+'"></td><td><input class="cess" type="number" min="0" step="any" value="'+(v.cess||0)+'"></td><td class="n tx">0.00</td><td><button type="button" class="gx-b ghost sm rm">x</button></td>';
 document.querySelector('#it-tab tbody').appendChild(tr)}
function fy(){return GX.fy($('iv-date').value)}
function calc(){var doc=$('iv-doc').value,ty=$('iv-type').value,sst=$('su-st').value,pos=ty.indexOf('exp')===0?'96':$('iv-pos').value,rcm=$('iv-rcm').value==='yes';
 var zero=(ty==='exp_lut'||ty==='sez_lut'),inter=(ty.indexOf('exp')===0||ty.indexOf('sez')===0)||(sst&&pos&&sst!==pos);
 var L=[],T={tx:0,c:0,s:0,i:0,cs:0},hasTax=(doc!=='dc'&&doc!=='bos');
 items().forEach(function(it){var tx=GX.r2(Math.max(0,it.q*it.r-it.dis)),c=0,s=0,i=0,cs=0;
  if(hasTax&&!zero){var g=GX.r2(tx*it.gst/100);if(inter)i=g;else{c=GX.r2(g/2);s=GX.r2(g/2)}cs=GX.r2(tx*it.cess/100)}
  it.tr.querySelector('.tx').textContent=GX.num2(tx);
  L.push({d:it.d,h:it.h,q:it.q,u:it.u,r:it.r,dis:it.dis,gst:it.gst,cess:it.cess,tx:tx,c:c,s:s,i:i,cs:cs});T.tx+=tx;T.c+=c;T.s+=s;T.i+=i;T.cs+=cs});
 Object.keys(T).forEach(function(k){T[k]=GX.r2(T[k])});
 var tax=T.c+T.s+T.i+T.cs,gross=GX.r2(T.tx+(rcm?0:tax)),tot=Math.round(gross),rnd=GX.r2(tot-gross);
 return {doc:doc,ty:ty,inter:inter,zero:zero,rcm:rcm,L:L,T:T,tax:tax,gross:gross,tot:tot,rnd:rnd,pos:pos,hasTax:hasTax}}
function validate(c){var e=[],ty=c.ty,g=function(i){return $(i).value.trim()};
 if(!g('su-name'))e.push('Supplier name is required.');
 var sg=GX.gstinCheck(g('su-gstin'));if(!g('su-gstin'))e.push('Supplier GSTIN is required.');else if(!sg.ok)e.push('Supplier GSTIN: '+sg.errors[0]);
 else if(sg.state!==$('su-st').value&&$('su-st').value)e.push('Supplier GSTIN state code '+sg.state+' does not match the supplier state selected.');
 if(!g('cu-name'))e.push('Customer name is required.');
 if(ty==='b2b'||ty.indexOf('sez')===0){var cg=GX.gstinCheck(g('cu-gstin'));if(!g('cu-gstin'))e.push('Customer GSTIN is mandatory for B2B and SEZ supplies.');else if(!cg.ok)e.push('Customer GSTIN: '+cg.errors[0])}
 else if(g('cu-gstin'))e.push('A GSTIN is not required for B2C (URP) or export supplies. Clear it, or choose B2B.');
 if(ty==='b2c'&&c.doc!=='dc'&&!$('iv-pos').value)e.push('Place of supply is required.');
 if(ty!=='b2c'&&ty.indexOf('exp')!==0&&!$('iv-pos').value)e.push('Place of supply is required.');
 if(!$('su-st').value)e.push('Supplier state is required.');
 if(!g('iv-no'))e.push('Document number is required.');else{if(g('iv-no').length>16)e.push('Document number cannot exceed 16 characters (rule 46).');if(!/^[A-Za-z0-9\/-]+$/.test(g('iv-no')))e.push('Document number may contain only letters, digits, / and -.')}
 if(!$('iv-date').value)e.push('Date is required.');
 if(!$('sh-same').checked){if(!g('sh-name'))e.push('Shipping name is required, or tick Same as billing address.');if(!g('sh-addr'))e.push('Delivery address is required.');if(g('sh-gstin')){var xg=GX.gstinCheck(g('sh-gstin'));if(!xg.ok)e.push('Shipping GSTIN: '+xg.errors[0])}}
 if($('iv-due').value&&$('iv-date').value&&$('iv-due').value<$('iv-date').value)e.push('Due date cannot be earlier than the invoice date.');
 if(g('iv-irn')&&!/^[0-9a-fA-F]{64}$/.test(g('iv-irn')))e.push('IRN must be 64 hexadecimal characters as issued by the e-invoice portal.');
 if((c.doc==='cn'||c.doc==='dn')&&(!g('iv-ref')||!$('iv-refd').value))e.push('Credit and debit notes must refer to the original invoice number and date.');
 if(!c.L.length)e.push('Add at least one item.');
 c.L.forEach(function(l,n){var p='Item '+(n+1)+': ';if(!l.d)e.push(p+'description is required.');if(!l.h)e.push(p+'HSN / SAC is required.');else if(!/^\d{4,8}$/.test(l.h))e.push(p+'HSN / SAC should be 4 to 8 digits.');if(!(l.q>0))e.push(p+'quantity must be above zero.');if(!(l.r>=0))e.push(p+'rate is invalid.');if(l.dis>l.q*l.r)e.push(p+'discount exceeds item value.');if(c.hasTax&&!(c.zero)&&(l.gst<0||l.gst>100))e.push(p+'GST rate is invalid.')});
 return e}
function key(){return [$('iv-doc').value,($('su-gstin').value||'').trim().toUpperCase(),fy(),($('iv-no').value||'').trim().toUpperCase()].join('|')}
function reg(){return GX.store(REG)||[]}
function dup(){return reg().some(function(r){return r.k===key()})}
var IMG={sig:'',seal:'',logo:'',qr:''};
function fmtD(x){return x?x.split('-').reverse().join('-'):''}
function SIGB(c){var on=$('sg-show').checked,nm=GX.esc($('sg-name').value.trim()),ds=GX.esc($('sg-desig').value.trim()),dt=fmtD($('sg-date').value),co=GX.esc($('su-name').value.trim()||'Supplier');
 return '<div class="sigb"><div class="forco">For '+co+'</div><div class="sigarea">'+(on&&IMG.sig?'<img class="sigimg" alt="Signature image" src="'+IMG.sig+'">':'')+(on&&IMG.seal?'<img class="sealimg" alt="Company seal" src="'+IMG.seal+'">':'')+'</div><div class="siglab">Authorised Signatory</div>'+(on&&nm?'<div class="signm">'+nm+(ds?', '+ds:'')+'</div>':'')+(on&&dt?'<div class="sigdt">Date: '+dt+'</div>':'')+(on&&IMG.sig?'<div class="signote">Image signature - not a digital signature (DSC)</div>':'')+'</div>'}
function LOGO(){return IMG.logo?'<img class="lg" alt="Company logo" src="'+IMG.logo+'">':''}
function QR(){return IMG.qr?'<img class="qr" alt="E-invoice QR (as issued by IRP)" src="'+IMG.qr+'">':''}
function readImg(f,max,cb){var m=$('sg-msg');if(!/^image\/(png|jpeg)$/.test(f.type)){m.className='gx-n bad';m.textContent='Only PNG or JPG images are accepted.';return}if(f.size>2000000){m.className='gx-n bad';m.textContent='Image is larger than 2 MB. Use a smaller image.';return}
 var fr=new FileReader();fr.onload=function(){var im=new Image();im.onload=function(){var sc=Math.min(1,max/im.width),cv=document.createElement('canvas');cv.width=Math.max(1,Math.round(im.width*sc));cv.height=Math.max(1,Math.round(im.height*sc));var x=cv.getContext('2d');if(f.type==='image/jpeg'){x.fillStyle='#fff';x.fillRect(0,0,cv.width,cv.height)}x.drawImage(im,0,0,cv.width,cv.height);m.className='gx-n ok';m.textContent='Image loaded. Check the preview, then save the supplier profile.';cb(cv.toDataURL(f.type==='image/png'?'image/png':'image/jpeg',.9))};im.onerror=function(){m.className='gx-n bad';m.textContent='The file could not be read as an image.'};im.src=fr.result};fr.readAsDataURL(f)}
[['sg-sig','sig',500],['sg-seal','seal',360],['sg-logo','logo',500],['sg-qr','qr',400]].forEach(function(a){$(a[0]).addEventListener('change',function(){var f=this.files[0];if(!f)return;readImg(f,a[2],function(u){IMG[a[1]]=u;refresh()});this.value=''})});
$('sg-clr').addEventListener('click',function(){IMG.sig=IMG.seal=IMG.logo=IMG.qr='';refresh()});$('sg-use').addEventListener('click',function(){$('sg-date').value=$('iv-date').value;refresh()});
function sheet(c){var d=$('iv-date').value.split('-').reverse().join('-'),rd=$('iv-refd').value.split('-').reverse().join('-'),ty=c.ty,v=function(i){return GX.esc($(i).value.trim())};
 var posN=$('iv-pos').value==='96'?'Outside India (export)':($('iv-pos').value?$('iv-pos').value+' - '+GX.esc(GX.stName($('iv-pos').value)):'');
 var h='<div class="ih"><div>'+LOGO()+'<h1>'+(v('su-name')||'Supplier name')+'</h1><div>'+v('su-addr').replace(/\n/g,'<br>')+'</div><div>GSTIN: <b>'+v('su-gstin').toUpperCase()+'</b>'+($('su-pan').value?' &nbsp; PAN: '+v('su-pan').toUpperCase():'')+'</div><div>State: '+GX.esc($('su-st').value+' - '+GX.stName($('su-st').value))+'</div>'+($('su-ph').value?'<div>'+v('su-ph')+'</div>':'')+'</div><div style="text-align:right">'+QR()+'<div><b>No.:</b> '+v('iv-no')+'</div><div><b>Date:</b> '+d+'</div><div><b>FY:</b> '+fy()+'</div>'+($('iv-due').value?'<div><b>Due date:</b> '+$('iv-due').value.split('-').reverse().join('-')+'</div>':'')+((c.doc==='cn'||c.doc==='dn')?'<div><b>Against invoice:</b> '+v('iv-ref')+' dt. '+rd+'</div>':'')+'</div></div>';
 h+='<div class="it-title">'+DN[c.doc]+'</div>';
 var tl={b2b:'B2B supply',b2c:'B2C supply to unregistered person',exp_pay:'Export with payment of IGST',exp_lut:'Export under LUT without payment of tax',sez_pay:'Supply to SEZ with payment of IGST',sez_lut:'Supply to SEZ under LUT without payment of tax'}[ty];
 h+='<div style="margin-bottom:6px"><b>Supply type:</b> '+tl+' &nbsp; | &nbsp; <b>Reverse charge:</b> '+(c.rcm?'Yes':'No')+' &nbsp; | &nbsp; <b>Place of supply:</b> '+posN+'</div>';
 h+='<div class="two"><div class="box"><h4>Bill to</h4><b>'+(v('cu-name')||'Customer')+'</b><br>'+v('cu-addr').replace(/\n/g,'<br>')+'<br>'+(ty==='b2c'?'Unregistered person':'GSTIN: '+v('cu-gstin').toUpperCase())+'<br>State: '+GX.esc($('cu-st').value?$('cu-st').value+' - '+GX.stName($('cu-st').value):'')+'</div><div class="box"><h4>Ship to / delivery</h4>'+($('sh-same').checked?'Same as billing address':'<b>'+v('sh-name')+'</b><br>'+v('sh-addr').replace(/\n/g,'<br>')+(v('sh-gstin')?'<br>GSTIN: '+v('sh-gstin').toUpperCase():'')+($('sh-st').value?'<br>State: '+GX.esc($('sh-st').value+' - '+GX.stName($('sh-st').value)):''))+'</div></div>';
 if($('iv-irn').value.trim())h+='<div style="margin-bottom:6px"><b>IRN:</b> <span style="word-break:break-all">'+v('iv-irn')+'</span>'+($('iv-ack').value.trim()?' &nbsp; <b>Ack:</b> '+v('iv-ack'):'')+'</div>';
 var cols=c.hasTax?(c.inter?'IGST':'CGST'):'';
 h+='<table><thead><tr><th>#</th><th>Description</th><th>HSN/SAC</th><th>Qty</th><th>Unit</th><th>Rate</th><th>Disc.</th><th>Taxable</th>'+(c.hasTax?(c.inter?'<th>IGST %</th><th>IGST</th>':'<th>CGST %</th><th>CGST</th><th>SGST %</th><th>SGST</th>'):'')+(c.hasTax&&c.T.cs>0?'<th>Cess</th>':'')+'</tr></thead><tbody>';
 c.L.forEach(function(l,n){var p=c.zero?0:l.gst;h+='<tr><td>'+(n+1)+'</td><td>'+GX.esc(l.d)+'</td><td>'+GX.esc(l.h)+'</td><td class="n">'+l.q+'</td><td>'+GX.esc(l.u)+'</td><td class="n">'+GX.num2(l.r)+'</td><td class="n">'+GX.num2(l.dis)+'</td><td class="n">'+GX.num2(l.tx)+'</td>'+(c.hasTax?(c.inter?'<td class="n">'+p+'</td><td class="n">'+GX.num2(l.i)+'</td>':'<td class="n">'+p/2+'</td><td class="n">'+GX.num2(l.c)+'</td><td class="n">'+p/2+'</td><td class="n">'+GX.num2(l.s)+'</td>'):'')+(c.hasTax&&c.T.cs>0?'<td class="n">'+GX.num2(l.cs)+'</td>':'')+'</tr>'});
 h+='</tbody></table>';
 h+='<table style="margin-top:8px;width:55%;margin-left:45%"><tbody><tr><td>Taxable value</td><td class="n">'+GX.num2(c.T.tx)+'</td></tr>';
 if(c.hasTax){if(c.inter)h+='<tr><td>IGST</td><td class="n">'+GX.num2(c.T.i)+'</td></tr>';else h+='<tr><td>CGST</td><td class="n">'+GX.num2(c.T.c)+'</td></tr><tr><td>SGST / UTGST</td><td class="n">'+GX.num2(c.T.s)+'</td></tr>';if(c.T.cs>0)h+='<tr><td>Cess</td><td class="n">'+GX.num2(c.T.cs)+'</td></tr>';
  if(c.rcm)h+='<tr><td colspan="2">Tax payable on reverse charge: '+GX.inr(c.tax)+' (not included in total)</td></tr>'}
 h+='<tr><td>Round off</td><td class="n">'+(c.rnd>=0?'':'-')+GX.num2(Math.abs(c.rnd))+'</td></tr><tr><th>'+((c.doc==='dc'||c.doc==='bos')?'Total value':'Total')+'</th><th class="n">'+GX.num2(c.tot)+'</th></tr></tbody></table>';
 h+='<div style="margin-top:6px"><b>Amount in words:</b> '+GX.esc(GX.words(c.tot))+'</div>';
 if(c.zero)h+='<div style="margin-top:4px">Supply under Letter of Undertaking (LUT) without payment of integrated tax.</div>';
 if(c.doc==='bos')h+='<div style="margin-top:4px">Bill of supply: no tax is charged or collected on this document. Use only where the supplier is a composition taxpayer or the supply is wholly exempt.</div>';
 if(c.doc==='dc')h+='<div style="margin-top:4px">Delivery challan for movement of goods. This is not a tax invoice.</div>';
 if($('su-bank').value.trim())h+='<div style="margin-top:6px"><b>Bank details:</b><br>'+v('su-bank').replace(/\n/g,'<br>')+'</div>';
 if($('iv-note').value.trim())h+='<div style="margin-top:6px"><b>Notes:</b><br>'+v('iv-note').replace(/\n/g,'<br>')+'</div>';
 h+='<div class="ifoot"><div class="ftl">This is a computer generated document. Check e-invoice (IRN) applicability before issue.</div>'+SIGB(c)+'</div><div class="pfoot">'+(v('su-name')||'Supplier')+' | GSTIN '+v('su-gstin').toUpperCase()+' | '+DN[c.doc]+' '+v('iv-no')+' | Computer generated document</div>';
 return h}
function refresh(){var c=calc(),e=validate(c);$('inv-sheet').innerHTML=sheet(c);$('sg-prev').innerHTML=SIGB(c);$('inv-sheet').className=$('iv-lay').value;
 var w=[];if(c.ty==='b2c'&&c.doc==='inv'&&c.tot>0&&false)w.push('');
 $('iv-fy').innerHTML='Financial year of this document: <b>'+(fy()||'-')+'</b>'+(dup()?' <span class="gx-pill bad">This number is already in your register for this FY</span>':'');
 $('iv-err').innerHTML=e.length?'<div class="gx-n bad"><b>Please correct before printing or saving:</b><br>'+e.map(GX.esc).join('<br>')+'</div>':'<div class="gx-n ok">All required checks passed.</div>';
 return {c:c,e:e}}
function lists(){var s=GX.store(SUP)||[],c=GX.store(CUS)||[];$('su-pick').innerHTML='<option value="">Saved suppliers</option>'+s.map(function(x,i){return '<option value="'+i+'">'+GX.esc(x.name+(x.label?' - '+x.label:''))+'</option>'}).join('');$('cu-pick').innerHTML='<option value="">Saved customers</option>'+c.map(function(x,i){return '<option value="'+i+'">'+GX.esc(x.name)+'</option>'}).join('')}
function saveM(k,p){var o={name:$(p+'-name').value.trim(),gstin:$(p+'-gstin').value.trim(),addr:$(p+'-addr').value,st:$(p+'-st').value};if(!o.name)return;if(p==='su'){o.label=$('su-label').value.trim();o.sg={show:$('sg-show').checked,name:$('sg-name').value,desig:$('sg-desig').value,sig:IMG.sig,seal:IMG.seal,logo:IMG.logo}}var a=GX.store(k)||[];a=a.filter(function(x){return !(x.name===o.name&&(x.label||'')===(o.label||''))});a.push(o);GX.store(k,a);lists()}
function loadM(k,p,i){var a=GX.store(k)||[],o=a[+i];if(!o)return;$(p+'-name').value=o.name;$(p+'-gstin').value=o.gstin;$(p+'-addr').value=o.addr;$(p+'-st').value=o.st;if(p==='su'){$('su-label').value=o.label||'';var g=o.sg||{};$('sg-show').checked=g.show!==false;$('sg-name').value=g.name||'';$('sg-desig').value=g.desig||'';IMG.sig=g.sig||'';IMG.seal=g.seal||'';IMG.logo=g.logo||''}if(p==='cu'&&!$('iv-pos').value)$('iv-pos').value=o.st;refresh()}
$('su-save').addEventListener('click',function(){saveM(SUP,'su')});$('cu-save').addEventListener('click',function(){saveM(CUS,'cu')});
$('su-pick').addEventListener('change',function(){loadM(SUP,'su',this.value)});$('cu-pick').addEventListener('change',function(){loadM(CUS,'cu',this.value)});
$('it-add').addEventListener('click',function(){addRow();refresh()});
document.querySelector('#it-tab').addEventListener('click',function(e){if(e.target.classList.contains('rm')){e.target.closest('tr').remove();refresh()}});

var GAPI='https://mysdjdkgpwudrrrwdgag.supabase.co/functions/v1/gstin-lookup',VL={su:null,cu:null};
var VLAB={verified_active:['Verified - Active','ok'],verified_cancelled:['Verified - Cancelled','bad'],verified_suspended:['Verified - Suspended','bad'],api_unavailable:['API Unavailable - not verified','bad'],not_found:['GSTIN Not Found','bad'],verification_pending:['Verification Pending','bad'],invalid_format:['Invalid GSTIN format','bad']};
function setSel(id,code){var e=$(id);if(e&&code){e.value=code}}
function addrLine(a){if(!a)return '';if(a.full&&!a.street&&!a.building)return a.full;return [a.building,a.floor,a.building_name,a.street,a.locality,a.city,a.district,a.state,a.pincode].filter(Boolean).join(', ')}
function showVD(p,r){var d=r.data||{},rows=[['Legal name',d.legal_name],['Trade name',d.trade_name],['Constitution',d.constitution],['Registration date',d.registration_date],['Taxpayer type',d.taxpayer_type],['Status',d.reg_status_raw||d.reg_status],['Cancellation date',d.cancellation_date],['Jurisdiction',d.jurisdiction],['Principal place of business',addrLine(d.principal_address)],['PIN code',d.principal_address&&d.principal_address.pincode],['State',d.state_code?d.state_code+' - '+d.state:''],['Additional places',(d.additional_places||[]).map(addrLine).join(' | ')]].filter(function(x){return x[1]});
 var b=$(p+'-vd');if(!rows.length){b.hidden=true;b.innerHTML='';return}
 b.hidden=false;b.innerHTML='<b>Details returned by the GST data provider</b><br>'+rows.map(function(x){return GX.esc(x[0])+': '+GX.esc(x[1])}).join('<br>')+'<br><small>Fetched '+GX.esc(r.fetched_at||'')+'. Source: '+GX.esc(r.source||'')+'.</small>'}
function verify(p){var g=($(p+'-gstin').value||'').trim().toUpperCase(),st=$(p+'-vs'),btn=$(p+'-ver');VL[p]=null;$(p+'-vd').hidden=true;
 var f=GX.gstinCheck(g);if(!f.ok){st.className='gx-pill bad';st.textContent=(VLAB.invalid_format||[])[0]+': '+f.errors[0];return}
 btn.disabled=true;st.className='gx-pill';st.textContent='Checking...';
 fetch(GAPI,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({gstin:g})}).then(function(r){return r.json()}).then(function(r){
  var l=VLAB[r.status]||['Verification Pending','bad'];st.className='gx-pill '+l[1];st.textContent=l[0]+(r.message&&r.status!=='verified_active'?' - '+r.message:'');
  if(r.status.indexOf('verified_')===0&&r.gstin===g&&r.data&&r.data.gstin===g){VL[p]=r;var d=r.data,pa=d.principal_address;
   $(p+'-name').value=d.trade_name||d.legal_name||$(p+'-name').value;if(pa){$(p+'-addr').value=addrLine(pa)}setSel(p+'-st',d.state_code);if(p==='su'&&d.pan)$('su-pan').value=d.pan;
   if(p==='cu'&&$('iv-type').value!=='b2c'){$('iv-pos').value=d.state_code;$('iv-pos').dataset.auto='1'}
   showVD(p,r);if(r.status!=='verified_active')st.textContent+=' - do not raise a tax invoice without checking this status.'}
  refresh()}).catch(function(){st.className='gx-pill bad';st.textContent='API Unavailable - not verified. The GSTIN format is valid only.';refresh()}).then(function(){btn.disabled=false})}
$('su-ver').addEventListener('click',function(){verify('su')});$('cu-ver').addEventListener('click',function(){verify('cu')});
['su','cu'].forEach(function(p){$(p+'-gstin').addEventListener('input',function(){VL[p]=null;$(p+'-vs').textContent='';$(p+'-vs').className='gx-pill';$(p+'-vd').hidden=true})});
var __ph=null,__pw=null;window.addEventListener('beforeprint',function(){var el=$('inv-sheet');if(!el)return;__ph=document.createComment('inv');el.parentNode.insertBefore(__ph,el);__pw=document.createElement('div');__pw.id='gx-prt';document.body.appendChild(__pw);__pw.appendChild(el);document.documentElement.classList.add('gx-printing')});
window.addEventListener('afterprint',function(){var el=$('inv-sheet');if(__ph&&el){__ph.parentNode.insertBefore(el,__ph);__ph.remove()}if(__pw)__pw.remove();__ph=__pw=null;document.documentElement.classList.remove('gx-printing')});
document.addEventListener('input',function(e){if(e.target.closest&&e.target.closest('.gx-wrap'))refresh()});document.addEventListener('change',function(e){if(e.target.closest&&e.target.closest('.gx-wrap'))refresh()});
$('cu-st').addEventListener('change',function(){if(!$('iv-pos').value||$('iv-pos').dataset.auto!=='0'){$('iv-pos').value=this.value;$('iv-pos').dataset.auto='1'}refresh()});
$('iv-pos').addEventListener('change',function(){this.dataset.auto='0'});
$('it-tpl').addEventListener('click',function(){GX.download('invoice-items-format.csv',GX.csv([['description','hsn','qty','unit','rate','discount','gst','cess'],['Sample item (delete this row)','998313','1','NOS','1000','0','18','0']]))});
$('it-file').addEventListener('change',function(){var f=this.files[0];if(!f)return;var r=new FileReader();r.onload=function(){var t=GX.parseCSV(r.result);if(t.length<2){$('iv-err').innerHTML='<div class="gx-n bad">The file has no item rows.</div>';return}
 var h=t[0].map(function(x){return x.trim().toLowerCase()}),ix=function(n){return h.indexOf(n)};if(ix('description')<0||ix('rate')<0){$('iv-err').innerHTML='<div class="gx-n bad">CSV must have the columns: description, hsn, qty, unit, rate, discount, gst, cess.</div>';return}
 document.querySelector('#it-tab tbody').innerHTML='';t.slice(1).forEach(function(x){var g=function(n){return ix(n)<0?'':x[ix(n)]};addRow({d:g('description'),h:g('hsn'),q:GX.n(g('qty'))||1,u:g('unit')||'NOS',r:GX.n(g('rate')),dis:GX.n(g('discount')),gst:g('gst')===''?'':GX.n(g('gst')),cess:GX.n(g('cess'))})});refresh()};r.readAsText(f);this.value=''});
$('iv-print').addEventListener('click',function(){var x=refresh();if(x.e.length){window.scrollTo({top:$('iv-err').offsetTop-80,behavior:'smooth'});return}window.print()});
$('iv-reg').addEventListener('click',function(){var x=refresh(),m=$('iv-regmsg');if(x.e.length){m.className='gx-n bad';m.textContent='Correct the errors above first.';return}
 if(dup()){m.className='gx-n bad';m.textContent='Duplicate: this document number already exists in the register for the same supplier, document type and financial year. Use a new number.';return}
 var a=reg();a.push({k:key(),doc:$('iv-doc').value,no:$('iv-no').value.trim(),date:$('iv-date').value,fy:fy(),sg:$('su-gstin').value.trim().toUpperCase(),cust:$('cu-name').value.trim(),cg:$('cu-gstin').value.trim().toUpperCase(),tx:x.c.T.tx,c:x.c.T.c,s:x.c.T.s,i:x.c.T.i,cs:x.c.T.cs,tot:x.c.tot});GX.store(REG,a);m.className='gx-n ok';m.textContent='Saved to the register in this browser ('+a.length+' documents). Duplicate numbers will now be blocked for this FY.';refresh()});
$('iv-regcsv').addEventListener('click',function(){var d=[['Doc','Number','Date','FY','Supplier GSTIN','Customer','Customer GSTIN','Taxable','CGST','SGST','IGST','Cess','Total']];reg().forEach(function(r){d.push([r.doc,r.no,r.date,r.fy,r.sg,r.cust,r.cg,r.tx,r.c,r.s,r.i,r.cs,r.tot])});GX.download('invoice-register.csv',GX.csv(d))});
addRow({d:'',h:'',q:1,u:'NOS',r:'',gst:18});lists();refresh();window.__invcalc=calc;})();
"""
    basis = ['Particulars of a tax invoice: section 31 CGST Act, 2017 and rule 46 CGST Rules, 2017 (serial number up to 16 characters, unique for a financial year). Credit and debit notes: section 34. Delivery challan: rule 55. Invoice for export and SEZ supplies: section 16 IGST Act, 2017, rule 96A (LUT).',
             'Place of supply decides CGST + SGST (intra-State) or IGST (inter-State, export, SEZ): sections 7 to 12 IGST Act, 2017. Round-off is shown as a separate line and the grand total is rounded to the nearest rupee.',
             'Duplicate-number checks use the register kept in this browser for the same supplier GSTIN, document type and financial year. It does not know about invoices issued from other systems. Master data and the register stay in your browser. No GST Portal credential is requested or stored.',
             'This tool does not generate an IRN, QR code or e-way bill. If e-invoicing applies to you, report the invoice on the IRP first. See the e-invoice test in the <a href="gst-calculators.html#einv">GST Calculators</a>.']
    return ('gst-invoice-generator.html', 'GST Invoice Generator | GST Utility Centre | MADIVA ARTHNITI ADVISORS LLP',
            'Create GST tax invoices, credit notes, debit notes and delivery challans for B2B, B2C, export and SEZ supplies with validation and A4 print.',
            'GST Invoice Generator', 'Prepare a GST invoice, credit note, debit note or delivery challan with validation, duplicate-number control and A4 printing.',
            'GST Invoice Generator', inner, js, basis)


# =========================================================================== Calculators
def p_calc():
    def pane(i, body):
        return '<div class="gx-pane" id="' + i + '" role="tabpanel">' + body + '</div>'

    def out(i):
        return '<div id="' + i + '" class="gx-tw" style="margin-top:8px"></div>'
    T = [('inex', 'Inclusive / exclusive'), ('rev', 'Reverse'), ('split', 'CGST / SGST / IGST'), ('itc37', 'ITC reversal: rule 37'), ('r42', 'Rule 42'), ('r43', 'Rule 43'),
         ('comp', 'Composition'), ('aato', 'Turnover'), ('einv', 'E-invoice'), ('ewb', 'E-way bill'), ('more', 'Interest, late fee')]
    inner = ('<div class="gx-wrap"><div class="gx-card"><h2>GST calculators</h2>' + tabs_html(T) +
             pane('inex', '<div class="gx-row">' + F('a-amt', 'Amount', 'number') + F('a-rate', 'GST rate (%)', 'number', '18') +
                  F('a-mode', 'The amount is', 'select', '', '', [('ex', 'Excluding GST (add GST)'), ('in', 'Including GST (extract GST)')]) +
                  F('a-sup', 'Supply', 'select', '', '', [('intra', 'Within the state'), ('inter', 'Between states')]) + '</div>' + out('a-out') +
                  '<p class="gx-n">Basis: tax = taxable value &times; rate. If the price includes tax, taxable value = price &times; 100 &divide; (100 + rate). Rate depends on the HSN/SAC and notification in force.</p>') +
             pane('rev', '<div class="gx-row">' + F('b-known', 'You know', 'select', '', '', [('tot', 'Total invoice value'), ('tax', 'Total GST amount'), ('base', 'Taxable value and total')]) +
                  F('b-v', 'Amount', 'number') + F('b-v2', 'Second amount (taxable value, for last option)', 'number') + F('b-rate', 'GST rate (%) (not needed for last option)', 'number', '18') + '</div>' + out('b-out') +
                  '<p class="gx-n">Reverse calculation: from total value or GST amount to taxable value, or from taxable value and total to the implied rate.</p>') +
             pane('split', '<div class="gx-row">' + F('c-tx', 'Taxable value', 'number') + F('c-rate', 'GST rate (%)', 'number', '18') + F('c-cess', 'Cess (%)', 'number', '0') +
                  F('c-s1', 'Supplier state', 'select', '', '', [('', 'Select')]) + F('c-s2', 'Place of supply', 'select', '', '', [('', 'Select')]) + '</div>' + out('c-out') +
                  '<p class="gx-n">Same State: CGST + SGST (or UTGST) in equal halves. Different State, export or SEZ: IGST (sections 8 to 10 IGST Act, 2017; sections 9 and 8 CGST Act).</p>') +
             pane('itc37', '<div class="gx-row">' + F('d-itc', 'ITC availed (tax amount)', 'number') + F('d-inv', 'Supplier invoice date', 'date') + F('d-av', 'Date ITC was availed', 'date') + F('d-paid', 'Date supplier was paid (blank if unpaid)', 'date') + F('d-rev', 'Date of reversal / payment', 'date') + F('d-ir', 'Interest rate (% p.a.)', 'number', '18') + '</div>' + out('d-out') +
                  '<p class="gx-n">Second proviso to section 16(2) CGST Act and rule 37: if the supplier is not paid within 180 days from the date of the invoice, the ITC is added to output tax liability with interest under section 50. Re-availment is allowed on payment. Interest here: ITC &times; rate &times; days &divide; 365, from the date the ITC was availed to the date of reversal. Confirm the interest start date and rate for your period.</p>') +
             pane('r42', '<div class="gx-row">' + F('e-T', 'T: total ITC for the tax period', 'number') + F('e-T1', 'T1: ITC on supplies used exclusively for non-business purposes', 'number', '0') + F('e-T2', 'T2: ITC on supplies used exclusively for exempt supplies', 'number', '0') +
                  F('e-T3', 'T3: ITC blocked under section 17(5)', 'number', '0') + F('e-T4', 'T4: ITC on supplies used exclusively for taxable / zero-rated supplies', 'number', '0') +
                  F('e-E', 'E: aggregate value of exempt supplies in the tax period', 'number') + F('e-F', 'F: total turnover in the State in the tax period', 'number') + '</div>' + out('e-out') +
                  '<p class="gx-n">Rule 42 CGST Rules, 2017: C1 = T &minus; (T1 + T2 + T3). C2 = C1 &minus; T4. D1 = (E &divide; F) &times; C2. D2 = 5% of C2 (non-business use of common credit). Amount to be reversed = D1 + D2, separately for CGST, SGST/UTGST, IGST and cess. Annual adjustment is made in the return for September following the financial year end. This tool does the monthly computation only, on figures you enter for one tax head. Special rules for real estate under sub-rules (3) to (6) are not covered.</p>') +
             pane('r43', '<div class="gx-row">' + F('f-tc', 'Tc: ITC on common capital goods', 'number') + F('f-E', 'E: exempt supplies in the tax period', 'number') + F('f-F', 'F: total turnover in the tax period', 'number') + F('f-mo', 'Months elapsed from invoice date (1 to 60)', 'number', '1') + '</div>' + out('f-out') +
                  '<p class="gx-n">Rule 43 CGST Rules, 2017 (capital goods used for both taxable and exempt supplies): useful life is taken as 5 years (60 months) from the invoice date. Monthly credit attributable to exempt supplies Te = (Tc &divide; 60) &times; (E &divide; F). Please verify against the current text of rule 43 for treatment of zero-rated supplies, the monthly versus annual computation and the add-back to output tax before relying on this.</p>') +
             pane('comp', '<div class="gx-row">' + F('g-t', 'Turnover in the State in the quarter (eligible supplies)', 'number') + F('g-cat', 'Category', 'select', '', '', [('mfr', 'Manufacturer (other than notified goods)'), ('res', 'Restaurant (no alcohol)'), ('trd', 'Trader / other eligible supplier'), ('svc', 'Service provider (section 10(2A))')]) +
                  F('g-p', 'Tax rate used (%)', 'number', '1', 'Edit if the rate has changed') + F('g-l', 'Annual turnover (previous FY)', 'number') + F('g-lim', 'Eligibility limit (rupees)', 'number', '15000000', 'Edit if the limit has changed (special category States have a lower limit)') + '</div>' + out('g-out') +
                  '<p class="gx-n warn">Composition levy: section 10 CGST Act, 2017 and rule 3 to 7. Limit and rates shown are defaults from the GST Council reference for the composition scheme (goods: &#8377;1.5 crore; &#8377;75 lakh in Uttarakhand and the north-eastern States; services under section 10(2A): &#8377;50 lakh; manufacturer 1%, restaurant 5%, other suppliers 1%, services 6%). Rates and limits change by notification. Verify on the official portal before use. A composition taxpayer cannot collect tax from customers or claim ITC.</p>') +
             pane('aato', '<div class="gx-row">' + F('h-1', 'Taxable supplies (outward)', 'number', '0') + F('h-2', 'Exempt supplies', 'number', '0') + F('h-3', 'Exports of goods / services', 'number', '0') + F('h-4', 'Inter-State supplies of same PAN (if included above, enter 0)', 'number', '0') +
                  F('h-5', 'Tax included above: CGST + SGST + IGST + cess', 'number', '0') + F('h-6', 'Inward supplies on reverse charge included above', 'number', '0') + F('h-th', 'Registration limit to compare (rupees)', 'number', '4000000', 'Goods &#8377;40 lakh, services &#8377;20 lakh, lower in special category States. Verify and edit.') + '</div>' + out('h-out') +
                  '<p class="gx-n">Aggregate turnover: section 2(6) CGST Act, 2017. It includes taxable, exempt and zero-rated supplies and exports of all registrations of the same PAN in India, and excludes CGST, SGST, IGST, cess and inward supplies on reverse charge. It also excludes value of inward supplies on which tax is payable by recipient. Check for other adjustments that apply to your case.</p>') +
             pane('einv', '<div class="gx-row">' + F('i-t', 'Highest aggregate turnover in any FY from 2017-18 (rupees)', 'number') + F('i-th', 'E-invoice threshold (rupees)', 'number', '50000000', 'Edit if the notified threshold has changed') +
                  F('i-ex', 'Entity category', 'select', '', '', [('', 'None of the below'), ('ins', 'Insurer, bank, financial institution or NBFC'), ('gta', 'Goods transport agency'), ('pass', 'Passenger transport service'), ('mul', 'Admission to multiplex cinema'), ('sez', 'SEZ unit'), ('gov', 'Government department or local authority')]) + '</div>' + out('i-out') +
                  '<p class="gx-n warn">Rule 48(4) CGST Rules, 2017: e-invoicing applies to registered persons whose aggregate turnover exceeds the notified limit in any preceding financial year from 2017-18 (the limit stood at &#8377;5 crore in the latest reference seen by us). Exempted categories and the 30-day reporting window for higher turnover levels are set by notification. Confirm the current notification on the official e-invoice portal. The result here is indicative.</p>') +
             pane('ewb', '<div class="gx-row">' + F('j-v', 'Consignment value (rupees)', 'number') + F('j-th', 'Threshold (rupees)', 'number', '50000', 'Edit if changed') + F('j-mv', 'Movement', 'select', '', '', [('inter', 'Inter-State'), ('intra', 'Within the State')]) +
                  F('j-g', 'Goods', 'select', '', '', [('tax', 'Taxable goods'), ('ex', 'Goods on the exempted list for e-way bill (Annexure to rule 138)'), ('nil', 'Not goods (services only)')]) + F('j-ty', 'Reason for movement', 'select', '', '', [('sup', 'Supply'), ('job', 'Job work'), ('ret', 'Sales return / other')]) + '</div>' + out('j-out') +
                  '<p class="gx-n warn">Rule 138 CGST Rules, 2017: an e-way bill is generally required where the consignment value exceeds &#8377;50,000. Inter-State job work movement of handicraft goods and some other cases are treated separately. Individual States set their own limits and exemptions for movement within the State. Confirm on the e-way bill portal and with the State notification.</p>') +
             pane('more', '<p class="gx-n">These calculators are separate pages:</p><div class="gx-hub"><a href="calc-gst-interest.html"><b>GST interest calculator</b><span>Section 50 interest on late payment and wrong ITC</span></a>'
                  '<a href="calc-gst-late-fee.html"><b>GST late fee calculator</b><span>GSTR-1 and GSTR-3B late fee</span></a><a href="tools.html#g-amt"><b>Quick GST amount calculator</b><span>Tax on or inside an amount</span></a></div>') +
             '</div></div>')
    js = r"""
(function(){var $=GX.$,inr=GX.inr,tab=function(rows){return '<table class="gx-t"><tbody>'+rows.map(function(r){return '<tr><td>'+r[0]+'</td><td class="n">'+r[1]+'</td></tr>'}).join('')+'</tbody></table>'},num=GX.n,r2=GX.r2;
GX.tabs(document.querySelector('.gx-card'));
['c-s1','c-s2'].forEach(function(i){$(i).innerHTML=GX.stOpts('')});
function bind(ids,fn){ids.forEach(function(i){$(i).addEventListener('input',fn);$(i).addEventListener('change',fn)});fn()}
bind(['a-amt','a-rate','a-mode','a-sup'],function(){var a=num($('a-amt').value),r=num($('a-rate').value),inc=$('a-mode').value==='in';if(!(a>0)){$('a-out').innerHTML='';return}
 var b=inc?r2(a*100/(100+r)):a,t=r2(inc?a-b:b*r/100),rows=[['Taxable value',inr(b)]];if($('a-sup').value==='intra'){rows.push(['CGST ('+r/2+'%)',inr(t/2)],['SGST / UTGST ('+r/2+'%)',inr(t/2)])}else rows.push(['IGST ('+r+'%)',inr(t)]);rows.push(['Total GST',inr(t)],['<b>Invoice total</b>','<b>'+inr(b+t)+'</b>']);$('a-out').innerHTML=tab(rows)});
bind(['b-known','b-v','b-v2','b-rate'],function(){var k=$('b-known').value,v=num($('b-v').value),v2=num($('b-v2').value),r=num($('b-rate').value),o=$('b-out');if(!(v>0)){o.innerHTML='';return}
 if(k==='tot'){var b=r2(v*100/(100+r));o.innerHTML=tab([['Taxable value',inr(b)],['GST',inr(v-b)],['Total',inr(v)]])}
 else if(k==='tax'){if(!(r>0)){o.innerHTML='<p class="gx-n bad">Enter the rate.</p>';return}var b2=r2(v*100/r);o.innerHTML=tab([['Taxable value',inr(b2)],['GST',inr(v)],['Total',inr(b2+v)]])}
 else{if(!(v2>0)||v2>=v&&v2!==v){if(v2>v){o.innerHTML='<p class="gx-n bad">Taxable value cannot exceed the total.</p>';return}}if(!(v2>0)){o.innerHTML='<p class="gx-n bad">Enter the taxable value in the second box.</p>';return}o.innerHTML=tab([['Taxable value',inr(v2)],['GST',inr(v-v2)],['Implied rate',r2((v-v2)*100/v2)+'%']])+'<p class="gx-n">Check that the implied rate is a notified rate. A different result may mean discounts, cess, round-off or mixed rates.</p>'}});
bind(['c-tx','c-rate','c-cess','c-s1','c-s2'],function(){var t=num($('c-tx').value),r=num($('c-rate').value),cs=num($('c-cess').value),s1=$('c-s1').value,s2=$('c-s2').value,o=$('c-out');if(!(t>0)||!s1||!s2){o.innerHTML='';return}
 var g=r2(t*r/100),rows=[['Taxable value',inr(t)]];if(s1===s2)rows.push(['CGST ('+r/2+'%)',inr(g/2)],['SGST / UTGST ('+r/2+'%)',inr(g/2)]);else rows.push(['IGST ('+r+'%)',inr(g)]);var c=r2(t*cs/100);if(cs>0)rows.push(['Cess ('+cs+'%)',inr(c)]);rows.push(['<b>Total</b>','<b>'+inr(t+g+c)+'</b>']);o.innerHTML=tab(rows)});
function dd(a,b){return Math.round((new Date(b)-new Date(a))/86400000)}
bind(['d-itc','d-inv','d-av','d-paid','d-rev','d-ir'],function(){var itc=num($('d-itc').value),inv=$('d-inv').value,av=$('d-av').value,pd=$('d-paid').value,rv=$('d-rev').value,ir=num($('d-ir').value),o=$('d-out');if(!(itc>0)||!inv){o.innerHTML='';return}
 var d=new Date(inv);d.setDate(d.getDate()+180);var last=d.toISOString().slice(0,10),paidIn=pd&&dd(inv,pd)<=180,rows=[['180th day from invoice date',last.split('-').reverse().join('-')],['Payment to supplier',pd?(paidIn?'Made within 180 days':'Made after 180 days ('+dd(inv,pd)+' days)'):'Not paid']];
 if(paidIn){rows.push(['Reversal required','No']);o.innerHTML=tab(rows);return}
 rows.push(['Reversal required','Yes, ITC of '+inr(itc)+' with interest']);if(av&&rv){var days=dd(av,rv);if(days>=0){rows.push(['Days from availing ITC to reversal',days],['Interest at '+ir+'% p.a.',inr(itc*ir/100*days/365)])}}else rows.push(['Interest','Enter the dates of availing and reversal']);o.innerHTML=tab(rows)});
bind(['e-T','e-T1','e-T2','e-T3','e-T4','e-E','e-F'],function(){var T=num($('e-T').value),T1=num($('e-T1').value),T2=num($('e-T2').value),T3=num($('e-T3').value),T4=num($('e-T4').value),E=num($('e-E').value),F=num($('e-F').value),o=$('e-out');if(!(T>0)){o.innerHTML='';return}
 var C1=T-(T1+T2+T3);if(C1<0||F<=0||E<0||E>F){o.innerHTML='<p class="gx-n bad">Check the inputs: T1+T2+T3 cannot exceed T, F must be above zero and E cannot exceed F.</p>';return}var C2=C1-T4;if(C2<0){o.innerHTML='<p class="gx-n bad">T4 cannot exceed C1.</p>';return}
 var D1=r2(E/F*C2),D2=r2(C2*0.05);o.innerHTML=tab([['C1 = T &minus; (T1+T2+T3)',inr(C1)],['C2 = C1 &minus; T4 (common credit)',inr(C2)],['E &divide; F',(E/F*100).toFixed(4)+'%'],['D1 = (E&divide;F) &times; C2',inr(D1)],['D2 = 5% of C2',inr(D2)],['<b>Reversal D1 + D2</b>','<b>'+inr(D1+D2)+'</b>'],['C3 = C2 &minus; (D1+D2): eligible common credit',inr(C2-D1-D2)]])});
bind(['f-tc','f-E','f-F','f-mo'],function(){var tc=num($('f-tc').value),E=num($('f-E').value),F=num($('f-F').value),m=num($('f-mo').value),o=$('f-out');if(!(tc>0)){o.innerHTML='';return}
 if(F<=0||E<0||E>F||m<1||m>60){o.innerHTML='<p class="gx-n bad">F must be above zero, E cannot exceed F and months must be 1 to 60.</p>';return}var mc=tc/60,te=r2(mc*E/F);o.innerHTML=tab([['Monthly credit Tc &divide; 60',inr(mc)],['E &divide; F',(E/F*100).toFixed(4)+'%'],['<b>Credit attributable to exempt supplies for the month</b>','<b>'+inr(te)+'</b>'],['Months of useful life remaining after this month',60-m]])});
bind(['g-t','g-cat','g-p','g-l','g-lim'],function(){var t=num($('g-t').value),p=num($('g-p').value),l=num($('g-l').value),lim=num($('g-lim').value),o=$('g-out');if(!(t>0)){o.innerHTML='';return}
 var tax=r2(t*p/100),rows=[['Tax payable at '+p+'% (half CGST, half SGST)',inr(tax)],['CGST',inr(tax/2)],['SGST / UTGST',inr(tax/2)]];if(l>0)rows.push(['Annual turnover against limit',l<=lim?'Within limit':'Above the limit. Not eligible']);o.innerHTML=tab(rows)});
bind(['h-1','h-2','h-3','h-4','h-5','h-6','h-th'],function(){var a=num($('h-1').value)+num($('h-2').value)+num($('h-3').value)+num($('h-4').value)-num($('h-5').value)-num($('h-6').value),th=num($('h-th').value);$('h-out').innerHTML=tab([['Aggregate turnover',inr(a)],['Limit compared',inr(th)],['<b>Result</b>','<b>'+(a>th?'Above the limit: registration is required, subject to other conditions':'Not above the limit')+'</b>']])});
bind(['i-t','i-th','i-ex'],function(){var t=num($('i-t').value),th=num($('i-th').value),ex=$('i-ex').value,o=$('i-out');if(!(t>0)){o.innerHTML='';return}
 var r=ex?'E-invoicing is not required for the category chosen, if the exemption notification applies to you':(t>th?'E-invoicing applies: report each B2B, export and notified invoice on the IRP':'Not applicable on turnover');o.innerHTML=tab([['Turnover compared',inr(t)],['Threshold',inr(th)],['<b>Indicative result</b>','<b>'+r+'</b>']])});
bind(['j-v','j-th','j-mv','j-g','j-ty'],function(){var v=num($('j-v').value),th=num($('j-th').value),o=$('j-out');if(!(v>0)){o.innerHTML='';return}var r;
 if($('j-g').value==='nil')r='Not applicable: e-way bill is for movement of goods';else if($('j-g').value==='ex')r='Not required for goods on the exempted list';else if(v>th)r='Required: consignment value is above the threshold';else if($('j-mv').value==='inter'&&$('j-ty').value==='job')r='Check: inter-State job work may need an e-way bill even below the threshold';else r='Not required on value. Check State rules and special cases';o.innerHTML=tab([['Consignment value',inr(v)],['Threshold',inr(th)],['<b>Indicative result</b>','<b>'+r+'</b>']])});
})();
"""
    basis = ['Sections: 2(6) aggregate turnover, 9 levy, 10 composition, 16(2) and rule 37 ITC conditions, 17(5) blocked credit, 50 interest; rules 42 and 43 (common credit and capital goods), 48(4) e-invoice, 138 e-way bill; IGST Act sections 7 to 12 for place of supply.',
             'Each calculator states its assumptions on its own tab. Thresholds and rates that change by notification are editable inputs, not fixed values, and are marked for verification.',
             'Results are indicative. They do not decide legal eligibility. Nothing here is filed or reported to the GST Portal.']
    return ('gst-calculators.html', 'GST Calculators | GST Utility Centre | MADIVA ARTHNITI ADVISORS LLP',
            'GST calculators for inclusive and exclusive amounts, tax split, rule 37, rule 42, rule 43, composition, turnover, e-invoice and e-way bill checks.',
            'GST Calculators', 'Working GST calculators with the assumptions and legal provision stated for each.',
            'GST Calculators', inner, js, basis)


# =========================================================================== Reconciliation
def p_recon():
    T = [('m1', 'Invoice-level match'), ('m2', 'Return vs books summary'), ('m3', 'HSN-wise summary'), ('m4', 'Vendor GSTIN check')]
    kinds = [('GSTR-1 vs sales register', 'Sales register (books)', 'GSTR-1 (portal / JSON export)'),
             ('GSTR-3B ITC vs purchase register', 'Purchase register (books)', 'GSTR-2B / 2A (portal export)'),
             ('Credit and debit notes', 'Notes register (books)', 'Notes in GSTR-1 / 2B'),
             ('ITC mismatch', 'Purchase register (books)', 'GSTR-2B (portal export)')]
    inner = ('<div class="gx-wrap"><div class="gx-card"><h2>GST reconciliation tools</h2>'
             '<p class="gx-n ok">Your files are read in your browser and are not uploaded. Nothing is filed and nothing is changed on the GST Portal. Use your own downloads from the portal or books.</p>' + tabs_html(T) +
             '<div class="gx-pane" id="m1"><div class="gx-row">' + F('r-kind', 'Reconciliation', 'select', '', '', [(str(i), k[0]) for i, k in enumerate(kinds)]) + F('r-tol', 'Tolerance (rupees)', 'number', '1', 'Differences up to this amount are treated as matched. State it in your working papers.') + '</div>'
             '<div class="gx-row"><div class="gx-f"><label for="r-fa" id="r-la">Books file (CSV)</label><input id="r-fa" type="file" accept=".csv,text/csv"></div><div class="gx-f"><label for="r-fb" id="r-lb">Portal file (CSV)</label><input id="r-fb" type="file" accept=".csv,text/csv"></div></div>'
             '<p class="gx-n">Columns (any order, header names as below or similar): <b>gstin, invoice_no, invoice_date, taxable, igst, cgst, sgst, cess</b>. Excel files should be saved as CSV first. Matching key: GSTIN + invoice number (spaces, case and leading zeros ignored).</p>'
             '<div class="gx-btns"><button class="gx-b" id="r-go" type="button">Reconcile</button><button class="gx-b ghost" id="r-tpl" type="button">Download CSV format</button><button class="gx-b ghost" id="r-dl" type="button">Download mismatch report (CSV)</button></div>'
             '<div id="r-sum"></div><div class="gx-tw"><table class="gx-t" id="r-tab"><thead><tr><th>Status</th><th>GSTIN</th><th>Invoice no.</th><th>Date</th><th class="n">Taxable (books)</th><th class="n">Taxable (portal)</th><th class="n">Tax (books)</th><th class="n">Tax (portal)</th><th class="n">Difference</th><th>Remark</th></tr></thead><tbody></tbody></table></div></div>'
             '<div class="gx-pane" id="m2"><p class="gx-n">Enter figures from your books and from the return (for example GSTR-3B). The table shows differences. This is a summary check, not a substitute for invoice-level reconciliation.</p>'
             '<div class="gx-tw"><table class="gx-t" id="s-tab"><thead><tr><th>Item</th><th>Books</th><th>Return</th><th class="n">Difference</th></tr></thead><tbody>' +
             ''.join('<tr data-r="1"><td>' + l + '</td><td><input class="sb" type="number" step="any" style="width:100%;padding:6px;border:1px solid #C6A15B;border-radius:6px"></td><td><input class="sr" type="number" step="any" style="width:100%;padding:6px;border:1px solid #C6A15B;border-radius:6px"></td><td class="n sd">-</td></tr>' for l in
                     ['Outward taxable value', 'Outward IGST', 'Outward CGST', 'Outward SGST / UTGST', 'Outward cess', 'Tax on reverse charge', 'ITC IGST', 'ITC CGST', 'ITC SGST / UTGST', 'ITC cess', 'ITC reversed', 'Tax paid in cash']) +
             '</tbody></table></div><div id="s-note" class="gx-n"></div><div class="gx-btns"><button class="gx-b ghost" id="s-csv" type="button">Download (CSV)</button></div></div>'
             '<div class="gx-pane" id="m3"><div class="gx-f"><label for="h-file">Sales file (CSV)</label><input id="h-file" type="file" accept=".csv,text/csv"><small>Columns: hsn, description, uqc, qty, taxable, igst, cgst, sgst, cess, rate</small></div>'
             '<div class="gx-btns"><button class="gx-b" id="h-go" type="button">Prepare HSN summary</button><button class="gx-b ghost" id="h-dl" type="button">Download (CSV)</button></div>'
             '<div class="gx-tw"><table class="gx-t" id="h-tab"><thead><tr><th>HSN</th><th>Description</th><th>UQC</th><th class="n">Qty</th><th class="n">Taxable</th><th class="n">Rate %</th><th class="n">IGST</th><th class="n">CGST</th><th class="n">SGST</th><th class="n">Cess</th></tr></thead><tbody></tbody></table></div>'
             '<p class="gx-n">Grouped by HSN, UQC and rate, for comparison with the HSN summary table of GSTR-1. The number of digits required depends on turnover. Check rule 46 and the current notification.</p></div>'
             '<div class="gx-pane" id="m4"><div class="gx-f"><label for="v-file">Vendor file (CSV)</label><input id="v-file" type="file" accept=".csv,text/csv"><small>A column named gstin, or one GSTIN per line</small></div>'
             '<div class="gx-btns"><button class="gx-b" id="v-go" type="button">Check vendors</button><button class="gx-b ghost" id="v-dl" type="button">Download (CSV)</button>'
             '<a class="gx-b ghost" href="' + PORTAL_TXP + '" target="_blank" rel="noopener noreferrer">Official status search</a></div>'
             '<div class="gx-tw"><table class="gx-t" id="v-tab"><thead><tr><th>GSTIN</th><th>State</th><th>Format / checksum</th><th>Portal status</th></tr></thead><tbody></tbody></table></div>'
             '<p class="gx-n">Format and checksum only. Whether a vendor is Active, Suspended or Cancelled, and whether it filed returns, must be seen on the official portal.</p></div>'
             '</div></div>')
    kjs = str([list(k) for k in kinds]).replace("'", '"')
    js = r"""
(function(){var $=GX.$,K=""" + kjs + r""",res=[];
GX.tabs(document.querySelector('.gx-card'));
function lab(){var k=K[+$('r-kind').value];$('r-la').textContent=k[1]+' (CSV)';$('r-lb').textContent=k[2]+' (CSV)'}$('r-kind').addEventListener('change',lab);lab();
function read(f,cb){var r=new FileReader();r.onload=function(){cb(GX.parseCSV(r.result))};r.readAsText(f)}
var AL={gstin:['gstin','gstin/uin','supplier gstin','gstin of supplier','ctin','party gstin','recipient gstin'],invoice_no:['invoice_no','invoice no','invoice number','inum','invoice no.','document number','doc no','note no','nt_num'],invoice_date:['invoice_date','invoice date','idt','date','document date','note date'],taxable:['taxable','taxable value','txval','taxable amount'],igst:['igst','integrated tax','iamt','igst amount'],cgst:['cgst','central tax','camt','cgst amount'],sgst:['sgst','state/ut tax','samt','sgst amount','sgst/utgst'],cess:['cess','csamt','cess amount']};
function map(t){var h=t[0].map(function(x){return x.trim().toLowerCase()}),m={};Object.keys(AL).forEach(function(k){for(var i=0;i<AL[k].length;i++){var ix=h.indexOf(AL[k][i]);if(ix>-1){m[k]=ix;break}}});return m}
function rows(t){var m=map(t),miss=['gstin','invoice_no','taxable'].filter(function(k){return m[k]==null});if(miss.length)return {err:'Missing column(s): '+miss.join(', ')};
 return {list:t.slice(1).map(function(r,i){var g=function(k){return m[k]==null?'':r[m[k]]};return {n:i+2,gstin:g('gstin').trim().toUpperCase(),inv:g('invoice_no').trim(),date:g('invoice_date').trim(),tx:GX.n(g('taxable')),i:GX.n(g('igst')),c:GX.n(g('cgst')),s:GX.n(g('sgst')),cs:GX.n(g('cess'))}})}}
function nk(r){return r.gstin+'|'+r.inv.toUpperCase().replace(/[\s\-\/\\.]/g,'').replace(/^0+/,'')}
function tx(r){return GX.r2(r.i+r.c+r.s+r.cs)}
$('r-go').addEventListener('click',function(){var fa=$('r-fa').files[0],fb=$('r-fb').files[0];if(!fa||!fb){$('r-sum').innerHTML='<p class="gx-n bad">Choose both files.</p>';return}
 read(fa,function(ta){read(fb,function(tb){var A=rows(ta),B=rows(tb);if(A.err||B.err){$('r-sum').innerHTML='<p class="gx-n bad">'+GX.esc(A.err?'Books file: '+A.err:'Portal file: '+B.err)+'</p>';return}
  var tol=GX.n($('r-tol').value),ma={},mb={},dupA=[],dupB=[];res=[];
  A.list.forEach(function(r){var k=nk(r);if(ma[k]){dupA.push(r);return}ma[k]=r});B.list.forEach(function(r){var k=nk(r);if(mb[k]){dupB.push(r);return}mb[k]=r});
  Object.keys(ma).forEach(function(k){var a=ma[k],b=mb[k],g=GX.gstinCheck(a.gstin),rm=g.ok?'':'GSTIN invalid: '+g.errors[0];
   if(!b){res.push({st:'Missing in portal',a:a,b:null,d:tx(a),rm:rm});return}
   var dt=Math.abs(a.tx-b.tx)>tol,dx=Math.abs(tx(a)-tx(b))>tol;
   if(!dt&&!dx)res.push({st:'Matched',a:a,b:b,d:0,rm:rm});else res.push({st:dt&&dx?'Taxable and tax difference':dt?'Taxable value difference':'Tax difference',a:a,b:b,d:GX.r2(tx(a)-tx(b)),rm:rm})});
  Object.keys(mb).forEach(function(k){if(!ma[k])res.push({st:'Missing in books',a:null,b:mb[k],d:-tx(mb[k]),rm:''})});
  dupA.forEach(function(r){res.push({st:'Duplicate in books',a:r,b:null,d:tx(r),rm:'Row '+r.n})});dupB.forEach(function(r){res.push({st:'Duplicate in portal file',a:null,b:r,d:-tx(r),rm:'Row '+r.n})});
  var cnt={};res.forEach(function(r){cnt[r.st]=(cnt[r.st]||0)+1});
  $('r-sum').innerHTML='<div class="gx-n ok">'+Object.keys(cnt).map(function(k){return '<b>'+GX.esc(k)+':</b> '+cnt[k]}).join(' &nbsp; ')+' &nbsp; (books '+A.list.length+' rows, portal '+B.list.length+' rows)</div>';
  document.querySelector('#r-tab tbody').innerHTML=res.map(function(r){var a=r.a,b=r.b,p=a||b;return '<tr><td><span class="gx-pill '+(r.st==='Matched'?'ok':'bad')+'">'+GX.esc(r.st)+'</span></td><td>'+GX.esc(p.gstin)+'</td><td>'+GX.esc(p.inv)+'</td><td>'+GX.esc(p.date)+'</td><td class="n">'+(a?GX.num2(a.tx):'')+'</td><td class="n">'+(b?GX.num2(b.tx):'')+'</td><td class="n">'+(a?GX.num2(tx(a)):'')+'</td><td class="n">'+(b?GX.num2(tx(b)):'')+'</td><td class="n">'+GX.num2(r.d)+'</td><td>'+GX.esc(r.rm)+'</td></tr>'}).join('')})})});
$('r-dl').addEventListener('click',function(){if(!res.length)return;var d=[['Status','GSTIN','Invoice no','Date','Taxable books','Taxable portal','Tax books','Tax portal','Difference','Remark']];res.forEach(function(r){var p=r.a||r.b;d.push([r.st,p.gstin,p.inv,p.date,r.a?r.a.tx:'',r.b?r.b.tx:'',r.a?tx(r.a):'',r.b?tx(r.b):'',r.d,r.rm])});GX.download('gst-reconciliation-report.csv',GX.csv(d))});
$('r-tpl').addEventListener('click',function(){GX.download('reconciliation-format.csv',GX.csv([['gstin','invoice_no','invoice_date','taxable','igst','cgst','sgst','cess'],['29ABCDE1234F1Z5','INV/001','2026-04-05','10000','0','900','900','0']]))});
// summary
var SN=document.querySelectorAll('#s-tab tbody tr');
function sum(){var bad=0;SN.forEach(function(tr){var b=tr.querySelector('.sb').value,r=tr.querySelector('.sr').value,c=tr.querySelector('.sd');if(b===''&&r===''){c.textContent='-';return}var d=GX.r2(GX.n(b)-GX.n(r));c.textContent=GX.num2(d);c.style.color=d?'#8E1B14':'';if(d)bad++});$('s-note').className='gx-n '+(bad?'warn':'ok');$('s-note').textContent=bad?bad+' line(s) differ. Check timing differences, amendments, credit notes and ITC reversals.':'No differences in the lines entered.'}
document.querySelector('#s-tab').addEventListener('input',sum);
$('s-csv').addEventListener('click',function(){var d=[['Item','Books','Return','Difference']];SN.forEach(function(tr){d.push([tr.cells[0].textContent,tr.querySelector('.sb').value,tr.querySelector('.sr').value,tr.querySelector('.sd').textContent])});GX.download('books-vs-return.csv',GX.csv(d))});
// hsn
var hs=[];
$('h-go').addEventListener('click',function(){var f=$('h-file').files[0];if(!f)return;read(f,function(t){var h=t[0].map(function(x){return x.trim().toLowerCase()}),ix=function(n){return h.indexOf(n)};if(ix('hsn')<0||ix('taxable')<0){document.querySelector('#h-tab tbody').innerHTML='<tr><td colspan="10">Columns hsn and taxable are required.</td></tr>';return}
 var g={};t.slice(1).forEach(function(r){var v=function(n){return ix(n)<0?'':r[ix(n)]},key=v('hsn').trim()+'|'+v('uqc').trim().toUpperCase()+'|'+v('rate').trim(),o=g[key]||(g[key]={h:v('hsn').trim(),d:v('description'),u:v('uqc').trim().toUpperCase(),q:0,tx:0,r:v('rate'),i:0,c:0,s:0,cs:0});o.q+=GX.n(v('qty'));o.tx+=GX.n(v('taxable'));o.i+=GX.n(v('igst'));o.c+=GX.n(v('cgst'));o.s+=GX.n(v('sgst'));o.cs+=GX.n(v('cess'))});
 hs=Object.keys(g).sort().map(function(k){return g[k]});document.querySelector('#h-tab tbody').innerHTML=hs.map(function(o){return '<tr><td>'+GX.esc(o.h)+'</td><td>'+GX.esc(o.d)+'</td><td>'+GX.esc(o.u)+'</td><td class="n">'+o.q+'</td><td class="n">'+GX.num2(o.tx)+'</td><td class="n">'+GX.esc(o.r)+'</td><td class="n">'+GX.num2(o.i)+'</td><td class="n">'+GX.num2(o.c)+'</td><td class="n">'+GX.num2(o.s)+'</td><td class="n">'+GX.num2(o.cs)+'</td></tr>'}).join('')})});
$('h-dl').addEventListener('click',function(){var d=[['HSN','Description','UQC','Qty','Taxable','Rate','IGST','CGST','SGST','Cess']];hs.forEach(function(o){d.push([o.h,o.d,o.u,o.q,GX.r2(o.tx),o.r,GX.r2(o.i),GX.r2(o.c),GX.r2(o.s),GX.r2(o.cs)])});GX.download('hsn-summary.csv',GX.csv(d))});
// vendors
var vs=[];
$('v-go').addEventListener('click',function(){var f=$('v-file').files[0];if(!f)return;read(f,function(t){var ci=t[0].map(function(x){return x.trim().toLowerCase()}).indexOf('gstin'),l=ci>-1?t.slice(1).map(function(r){return r[ci]}):t.map(function(r){return r[0]});
 vs=l.map(function(x){return GX.gstinCheck(x)}).filter(function(r){return r.gstin});document.querySelector('#v-tab tbody').innerHTML=vs.map(function(r){return '<tr><td>'+GX.esc(r.gstin)+'</td><td>'+(r.state?r.state+' '+GX.esc(GX.stName(r.state)):'')+'</td><td>'+(r.ok?'<span class="gx-pill ok">Valid</span>':'<span class="gx-pill bad">'+GX.esc(r.errors[0])+'</span>')+'</td><td>Not verified</td></tr>'}).join('')})});
$('v-dl').addEventListener('click',function(){var d=[['GSTIN','State','Format and checksum','Portal status']];vs.forEach(function(r){d.push([r.gstin,r.state||'',r.ok?'Valid':r.errors.join('; '),'Not verified. Use official portal'])});GX.download('vendor-gstin-check.csv',GX.csv(d))});
})();
"""
    basis = ['Legal basis for the comparisons: GSTR-1 (section 37, rule 59), GSTR-3B (section 39, rule 61), GSTR-2B (rule 60(7)), credit and debit notes (section 34), ITC conditions (section 16, rule 36).',
             'Matching is on GSTIN and invoice number with a tolerance that you set and that is shown in the report. A match on the books side is not a decision on ITC eligibility. Blocked credit (section 17(5)), time limit (section 16(4)), supplier default and rule 37 / 42 / 43 points need separate review.',
             'Files are read inside your browser and are not uploaded. This tool never logs in to the GST Portal, never files a return and never changes portal data. Excel (.xlsx) reading is not built in. Save as CSV first.']
    return ('gst-reconciliation-tools.html', 'GST Reconciliation Tools | GST Utility Centre | MADIVA ARTHNITI ADVISORS LLP',
            'Compare GSTR-1 with sales, GSTR-2B with purchases, credit notes and ITC, prepare HSN summaries and check vendor GSTINs, with downloadable mismatch reports.',
            'GST Reconciliation Tools', 'Upload CSV files from your books and the portal and get a mismatch report. Nothing is filed or changed on the portal.',
            'GST Reconciliation', inner, js, basis)


# =========================================================================== Acts and notifications + data control
RETURNS = [
    ('GSTR-1', 'Outward supplies', '11th of next month (monthly); 13th of month after quarter (QRMP)', 'Section 37; rule 59'),
    ('IFF (GSTR-1 optional)', 'Invoice furnishing, QRMP', '13th of month, first two months of a quarter', 'Rule 59(2)'),
    ('GSTR-3B', 'Summary return and payment', '20th of next month (monthly); 22nd / 24th of month after quarter (QRMP, by State group)', 'Section 39; rule 61'),
    ('CMP-08', 'Composition statement', '18th of month after quarter', 'Rule 62'),
    ('GSTR-4', 'Composition annual return', '30th April after the financial year', 'Rule 62'),
    ('GSTR-5 / 5A', 'Non-resident taxable person / OIDAR', '13th of next month', 'Rules 63, 64'),
    ('GSTR-6', 'Input service distributor', '13th of next month', 'Rule 65'),
    ('GSTR-7', 'TDS under GST', '10th of next month', 'Section 51; rule 66'),
    ('GSTR-8', 'TCS by e-commerce operators', '10th of next month', 'Section 52; rule 67'),
    ('GSTR-9', 'Annual return', '31st December after the financial year', 'Section 44; rule 80'),
    ('GSTR-9C', 'Reconciliation statement', '31st December after the financial year (where applicable)', 'Rule 80(3)'),
]
TOPICS = [
    ('Registration', 'Section 22 to 25; rules 8 to 15', 'FORM GST REG-01. Threshold, voluntary and compulsory registration, aadhaar authentication and physical verification.'),
    ('Amendment of registration', 'Section 28; rule 19', 'FORM GST REG-14. Core and non-core fields.'),
    ('Cancellation', 'Section 29; rules 20 to 22', 'FORM GST REG-16 (application), REG-17 (show cause), REG-19 (order). Final return GSTR-10.'),
    ('Revocation of cancellation', 'Section 30; rule 23', 'FORM GST REG-21. Time limit and extension depend on the section and notifications.'),
    ('Letter of Undertaking (LUT)', 'Section 16 IGST Act; rule 96A', 'FORM GST RFD-11. Export without payment of IGST. Filed each financial year.'),
    ('E-invoicing', 'Rule 48(4); notifications', 'Invoice Reference Number from the Invoice Registration Portal, QR code. Applicability by turnover and category.'),
    ('E-way bill', 'Section 68; rules 138 to 138E', 'FORM GST EWB-01 through the e-way bill portal. Consignment limit and State rules.'),
    ('Refunds', 'Section 54; rules 89 to 97A', 'FORM GST RFD-01. Time limit two years from the relevant date.'),
    ('Notices and adjudication', 'Sections 73, 74, 74A; rule 142', 'FORM GST DRC-01 and linked forms. Time limits depend on the financial year and section.'),
    ('Appeals', 'Sections 107, 112; rule 108', 'FORM GST APL-01 to Appellate Authority; APL-05 to Tribunal.'),
]


def p_acts():
    inner = ('<div class="gx-wrap"><div class="gx-card"><h2>Acts, Rules and official sources</h2><p class="gx-n">Read the law only from official sources. Links open in a new tab.</p><div class="gx-hub">'
             + ''.join('<a href="' + u + '" target="_blank" rel="noopener noreferrer"><b>' + t + '</b><span>' + c + '</span></a>' for t, u, c in OFFICIAL_LINKS) + '</div></div>'
             '<div class="gx-card"><h2>Return due dates (general)</h2><p class="gx-n warn">These are the general due dates under the rules. The Government extends or changes dates by notification, and dates differ for some States and for QRMP. '
             'Before relying on a date, check the notification for the tax period. The <a href="master-compliance-calendar.html#dept=GST">compliance calendar</a> carries tracked dates.</p>'
             '<div class="gx-tw"><table class="gx-t"><thead><tr><th>Return</th><th>Purpose</th><th>General due date</th><th>Legal basis</th><th>Status</th></tr></thead><tbody>'
             + ''.join('<tr><td><b>' + a + '</b></td><td>' + b + '</td><td>' + c + '</td><td>' + d + '</td><td><span class="gx-pill warn">Verify for the period</span></td></tr>' for a, b, c, d in RETURNS) + '</tbody></table></div></div>'
             '<div class="gx-card"><h2>Procedures and forms</h2><div class="gx-tw"><table class="gx-t"><thead><tr><th>Subject</th><th>Provision</th><th>Form and note</th></tr></thead><tbody>'
             + ''.join('<tr><td><b>' + a + '</b></td><td>' + b + '</td><td>' + c + '</td></tr>' for a, b, c in TOPICS) + '</tbody></table></div>'
             '<p class="gx-n">Effective dates and the financial year to which a provision applies change with amendments (for example by the Finance Acts) and notifications. For a specific matter, we confirm the provision in force for the relevant period before advising.</p></div>'
             '<div class="gx-card" id="sources"><h2>Data sources and update control</h2>'
             '<p class="gx-n">Every rate, threshold or legal update that is recorded for publication should carry the fields below. Until a record is verified and approved, it must show &ldquo;Verification Required&rdquo;.</p>'
             '<div class="gx-tw"><table class="gx-t"><thead><tr><th>Priority source</th><th>Address</th><th>Used for</th></tr></thead><tbody>'
             + ''.join('<tr><td><b>' + a + '</b></td><td><a href="' + b + '" target="_blank" rel="noopener noreferrer">' + b + '</a></td><td>' + c + '</td></tr>' for a, b, c in SOURCES) + '</tbody></table></div>'
             '<h3>Verification register (working copy in this browser)</h3><div class="gx-row">'
             + F('v-subject', 'Subject (rate / rule / notification)', 'text') + F('v-url', 'Source URL', 'text', '', '', ph='https://') + F('v-not', 'Notification / circular number', 'text') + F('v-nd', 'Notification date', 'date') +
             F('v-eff', 'Effective date', 'date') + F('v-last', 'Last verified on', 'date') + F('v-st', 'Status', 'select', '', '', [('Verification Required', 'Verification Required'), ('Verified', 'Verified from source'), ('Superseded', 'Superseded')]) + '</div>'
             '<div class="gx-btns"><button class="gx-b" id="v-add" type="button">Add to register</button><button class="gx-b ghost" id="v-csv" type="button">Download (CSV)</button></div><div id="v-msg" class="gx-n"></div>'
             '<div class="gx-tw"><table class="gx-t" id="v-reg"><thead><tr><th>Subject</th><th>Source</th><th>Notification</th><th>Effective</th><th>Last verified</th><th>Status</th><th></th></tr></thead><tbody></tbody></table></div>'
             '<p class="gx-n warn"><b>Pending:</b> an administrator approval workflow and a permanent audit log for published rate and legal updates need a database table and admin screen on the MADIVA portal. They are not live yet. This register is a personal working copy kept in your browser and does not publish anything.</p></div></div>')
    js = r"""
(function(){var $=GX.$,K='gx_vreg';function g(){return GX.store(K)||[]}
function fmt(d){return d?d.split('-').reverse().join('-'):''}
function draw(){document.querySelector('#v-reg tbody').innerHTML=g().map(function(r,i){return '<tr><td>'+GX.esc(r.s)+'</td><td>'+(r.u?'<a href="'+GX.esc(r.u)+'" target="_blank" rel="noopener noreferrer">link</a>':'')+'</td><td>'+GX.esc(r.n)+(r.nd?' dt. '+fmt(r.nd):'')+'</td><td>'+fmt(r.e)+'</td><td>'+fmt(r.l)+'</td><td><span class="gx-pill '+(r.st==='Verified'?'ok':'warn')+'">'+GX.esc(r.st)+'</span></td><td><button class="gx-b ghost sm" data-d="'+i+'">Remove</button></td></tr>'}).join('')||'<tr><td colspan="7">No entries.</td></tr>'}
$('v-reg').addEventListener('click',function(e){var d=e.target.getAttribute('data-d');if(d!==null){var a=g();a.splice(+d,1);GX.store(K,a);draw()}});
$('v-add').addEventListener('click',function(){var m=$('v-msg'),r={s:$('v-subject').value.trim(),u:$('v-url').value.trim(),n:$('v-not').value.trim(),nd:$('v-nd').value,e:$('v-eff').value,l:$('v-last').value,st:$('v-st').value};
 if(!r.s){m.className='gx-n bad';m.textContent='Subject is required.';return}
 if(r.st==='Verified'&&(!r.u||!r.n||!r.e||!r.l)){m.className='gx-n bad';m.textContent='A record can be marked Verified only with source URL, notification number, effective date and last verified date.';return}
 if(r.u&&!/^https:\/\//i.test(r.u)){m.className='gx-n bad';m.textContent='Source URL must start with https://';return}
 var a=g();a.push(r);GX.store(K,a);draw();m.className='gx-n ok';m.textContent='Added to the working register.'});
$('v-csv').addEventListener('click',function(){var d=[['Subject','Source URL','Notification','Notification date','Effective date','Last verified','Status']];g().forEach(function(r){d.push([r.s,r.u,r.n,r.nd,r.e,r.l,r.st])});GX.download('gst-verification-register.csv',GX.csv(d))});draw();})();
"""
    basis = ['Statutes: Central Goods and Services Tax Act, 2017; Integrated Goods and Services Tax Act, 2017; Union Territory GST Act, 2017; GST (Compensation to States) Act, 2017; CGST Rules, 2017. State GST Acts apply for State levy.',
             'Priority sources: gst.gov.in, tutorial.gst.gov.in, cbic.gov.in, taxinformation.cbic.gov.in. If a live source cannot be read, this site shows &ldquo;Verification Required&rdquo; and does not fill in a value.']
    return ('gst-acts-notifications.html', 'GST Acts, Rules and Notifications | GST Utility Centre | MADIVA ARTHNITI ADVISORS LLP',
            'GST Acts and Rules, return due dates, forms and procedures with links to official sources and a verification register for rates and notifications.',
            'GST Acts, Rules and Notifications', 'Official sources, return due dates, forms and procedures, and a verification register for rates and notifications.',
            'GST Acts and Notifications', inner, js, basis)


# =========================================================================== GST return workings (GSTR-1 / GSTR-3B / reconciliation / reports)
WORK_CSS = """
#gw-tabs,#ma-tabs{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 16px}#gw-tabs button,#ma-tabs button{background:#fff;border:1px solid #C6A15B;color:#0A1830;border-radius:999px;padding:8px 14px;font-size:13.5px;font-weight:600;cursor:pointer}#gw-tabs button.on,#ma-tabs button.on{background:#0E1F3D;color:#E3CB92;border-color:#0E1F3D}
.gw-mf{display:block;font-size:12px;font-weight:600;color:#0A1830}.gw-mf select{display:block;width:100%;margin-top:3px;padding:6px;border:1px solid #C6A15B;border-radius:6px;font-size:13px}
#i-map{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:10px;margin:10px 0}.g3,.gw-in{width:100%;padding:6px;border:1px solid #C6A15B;border-radius:6px;font-size:13px;box-sizing:border-box}
tr.tot td{font-weight:700;background:#F5EFD9}.gx-t td.n,.gx-t th.n{text-align:right}.ok{color:#17653a;font-weight:600}.err{color:#a1202e;font-weight:600}.gw-box{border:1px dashed #C6A15B;border-radius:10px;padding:12px;margin:12px 0}.gw-box h3{margin:0 0 8px}
"""


def p_workings():
    fpsel = '<div class="gx-f"><label for="s-fp">Return period</label><select id="s-fp"></select></div>'
    inp = lambda i, l, t='number', h='': '<div class="gx-f"><label for="' + i + '">' + l + '</label><input id="' + i + '" type="' + t + '" step="any" class="s-cfg" autocomplete="off">' + ('<small>' + h + '</small>' if h else '') + '</div>'
    inner = (
        '<div class="gx-wrap"><div class="gx-card"><h2>GST Return Workings</h2>'
        '<p class="gx-n ok">Working papers only. Your files are read and computed in this browser and are stored only in this browser, separately for each client. Nothing is uploaded, nothing is filed and nothing is sent to the GST Portal: filing, signing and payment are always done by you on the official portal.</p>'
        '<div id="gw-msg" class="gx-n"></div><div id="gw-lock" class="gx-n"></div>'
        '<div id="gw-tabs"><button type="button" data-t="t-setup">1 Setup</button><button type="button" data-t="t-import">2 Import</button><button type="button" data-t="t-g1">3 GSTR-1</button><button type="button" data-t="t-3b">4 GSTR-3B</button><button type="button" data-t="t-rec">5 Reconciliation</button><button type="button" data-t="t-rep">6 Reports &amp; approval</button></div>'
        # ---- setup
        '<div id="t-setup"><div class="gw-box"><h3>Client</h3><div class="gx-row"><div class="gx-f"><label for="c-sel">Client</label><select id="c-sel"></select></div>' + fpsel + '</div>'
        '<div class="gx-row"><div class="gx-f"><label for="c-name">New client name</label><input id="c-name" autocomplete="off"></div><div class="gx-f"><label for="c-gstin">GSTIN</label><input id="c-gstin" maxlength="15" autocomplete="off" placeholder="15 characters"></div></div>'
        '<div class="gx-btns"><button class="gx-b" id="c-add" type="button">Add client</button><button class="gx-b ghost gw-need" id="c-del" type="button" hidden>Remove client data from this browser</button></div></div>'
        '<div class="gw-box gw-need" hidden><h3>Settings for this client and period</h3><div class="gx-row">' + inp('s-preparer', 'Prepared by (name)', 'text') + inp('s-b2cl', 'B2C Large threshold (&#8377;)', 'number', 'Enter as per the current notification. Default 1,00,000: verify.') + inp('s-hsnDigits', 'HSN digits required', 'number', 'As per your turnover and rule 46 / notification.') + inp('s-tol', 'Match tolerance (&#8377;)', 'number', 'Differences up to this amount are treated as within tolerance and disclosed.') + '</div>'
        '<div class="gx-row">' + inp('s-perDayC', 'Late fee per day: CGST (&#8377;)', 'number', 'Enter from the current notification: not built in.') + inp('s-perDayS', 'Late fee per day: SGST (&#8377;)') + inp('s-nilC', 'Nil-return late fee per day: CGST') + inp('s-nilS', 'Nil-return late fee per day: SGST') + inp('s-capC', 'Cap CGST (&#8377;, optional)') + inp('s-capS', 'Cap SGST (&#8377;, optional)') + inp('s-intRate', 'Interest rate % p.a.', 'number', 'Enter from s.50 / current rules: verify.') + '</div></div>'
        '<div class="gw-box gw-need" hidden><h3>Rate master (effective-dated, user-maintained)</h3><p class="gx-n">No GST rate is built into this tool. Enter each rate you rely on with its effective-from date, the notification number and the date you verified it on the official source. GSTR-1 flags any line whose rate is not in this master for the invoice date.</p>'
        '<div class="gx-row"><div class="gx-f"><label for="m-rate">Rate %</label><input id="m-rate" type="number" step="any"></div><div class="gx-f"><label for="m-from">Effective from</label><input id="m-from" type="date"></div><div class="gx-f"><label for="m-to">Effective to (blank = open)</label><input id="m-to" type="date"></div><div class="gx-f"><label for="m-hsn">HSN/SAC prefix (blank = all)</label><input id="m-hsn"></div><div class="gx-f"><label for="m-not">Notification no.</label><input id="m-not"></div><div class="gx-f"><label for="m-ver">Verified on</label><input id="m-ver" type="date"></div></div>'
        '<div class="gx-btns"><button class="gx-b" id="m-add" type="button">Add rate</button></div><div class="gx-tw"><table class="gx-t"><thead><tr><th>Rate</th><th>From</th><th>To</th><th>HSN</th><th>Notification</th><th>Verified on</th><th></th></tr></thead><tbody id="m-body"></tbody></table></div></div></div>'
        # ---- import
        '<div id="t-import" hidden><div class="gw-need" hidden><div class="gx-row"><div class="gx-f"><label for="i-kind">What are you importing?</label><select id="i-kind"></select></div><div class="gx-f"><label for="i-file">File (CSV, XLSX, XLS, JSON, PDF)</label><input id="i-file" type="file" accept=".csv,.xlsx,.xls,.json,.pdf"></div></div>'
        '<p class="gx-n">Excel/CSV: choose the sheet and header row, then check the column mapping. GSTR-2B / GSTR-1 portal JSON needs no mapping. PDF: text-based PDFs only; extraction is best-effort and always shown for your confirmation. Rows with problems are kept and flagged, never dropped.</p>'
        '<div id="i-pv" hidden><div class="gw-box"><div class="gx-row"><div class="gx-f"><label for="i-sheet">Sheet</label><select id="i-sheet"></select></div><div class="gx-f"><label for="i-hdr">Header row number</label><input id="i-hdr" type="number" min="1" class="gw-in"></div></div><div id="i-mapbox"><b>Column mapping</b><div id="i-map"></div></div><p id="i-sum" class="gx-n"></p><div class="gx-tw"><table class="gx-t" id="i-prev"></table></div><div class="gx-btns"><button class="gx-b" id="i-conf" type="button">Confirm import</button><button class="gx-b ghost" id="i-cancel" type="button">Cancel</button></div></div></div>'
        '<div class="gx-btns"><button class="gx-b ghost" id="i-sample" type="button">Load built-in TEST DATA</button></div>'
        '<h3>Imported for this client and period</h3><div class="gx-tw"><table class="gx-t"><thead><tr><th>Dataset</th><th>File</th><th class="n">Rows</th><th>Imported</th><th></th></tr></thead><tbody id="i-done"></tbody></table></div><h3>Filed returns read (tie-out)</h3><div id="i-filed"></div></div></div>'
        # ---- GSTR-1
        '<div id="t-g1" hidden><div class="gw-need" hidden><div class="gx-btns"><button class="gx-b" id="g1-json" type="button">Download GSTR-1 JSON (working file)</button></div><div id="g1-out"></div><h3>Exceptions</h3><div class="gx-f" style="max-width:220px"><label for="g1-flt">Show</label><select id="g1-flt"><option value="all">All</option><option value="error">Errors</option><option value="warn">Warnings</option></select></div><div class="gx-tw"><table class="gx-t"><thead><tr><th>Source row</th><th>Doc no.</th><th>Severity</th><th>Code</th><th>Issue</th></tr></thead><tbody id="g1-ex"></tbody></table></div><p class="gx-n" id="g1-more"></p></div></div>'
        # ---- 3B
        '<div id="t-3b" hidden><div class="gw-need" hidden><p class="gx-n">Outward tax comes from GSTR-1 workings; ITC defaults to the purchase register (rows marked ITC = N excluded). Override any figure below. All amounts in rupees.</p><div class="gw-box"><h3>Inputs</h3><div class="gx-tw"><table class="gx-t" id="b-grid"></table></div>'
        '<h4>Reverse charge (inward) supplies: tax is payable in cash only</h4><div class="gx-row"><div class="gx-f"><label for="b-rrate">Rate %</label><input id="b-rrate" type="number" step="any" class="gw-in"></div><div class="gx-f"><label for="b-rtx">Taxable value</label><input id="b-rtx" type="number" step="any" class="gw-in"></div><div class="gx-f"><label for="b-rint">Supply</label><select id="b-rint"><option value="0">Intra-state (CGST+SGST)</option><option value="1">Inter-state (IGST)</option></select></div><div class="gx-f"><label for="b-ritc">ITC on it</label><select id="b-ritc"><option value="1">Eligible</option><option value="0">Not eligible</option></select></div></div><div class="gx-btns"><button class="gx-b ghost" id="b-addrcm" type="button">Add RCM entry</button></div><div class="gx-tw"><table class="gx-t"><thead><tr><th>Rate</th><th class="n">Taxable</th><th class="n">IGST</th><th class="n">CGST</th><th class="n">SGST</th><th>ITC</th><th></th></tr></thead><tbody id="b-rcm"></tbody></table></div>'
        '<h4>Late fee and interest</h4><div class="gx-row"><div class="gx-f"><label for="b-due">Due date</label><input id="b-due" type="date" class="gw-in"></div><div class="gx-f"><label for="b-filed">Filing date</label><input id="b-filed" type="date" class="gw-in"></div><div class="gx-f"><label for="b-payDate">Tax payment date</label><input id="b-payDate" type="date" class="gw-in"></div><div class="gx-f"><label><input id="b-nil" type="checkbox"> Nil return</label></div></div><div class="gx-btns"><button class="gx-b ghost" id="b-lf" type="button">Compute late fee</button><button class="gx-b ghost" id="b-int" type="button">Compute interest</button><button class="gx-b" id="b-recalc" type="button">Recompute working</button></div></div>'
        '<div class="gw-box"><h3>Rule 42 (common credit reversal) calculator</h3><div class="gx-tw"><table class="gx-t"><thead><tr><th></th><th>IGST</th><th>CGST</th><th>SGST</th><th>Cess</th></tr></thead><tbody>' + ''.join('<tr><td>' + l + '</td>' + ''.join('<td><input class="gw-in" id="r42-' + k + '-' + h + '" type="number" step="any"></td>' for h in ('i', 'c', 's', 'cs')) + '</tr>' for k, l in (('t', 'T: total ITC'), ('1', 'T1: exclusively non-business'), ('2', 'T2: exclusively exempt'), ('3', 'T3: s.17(5) blocked'), ('4', 'T4: exclusively taxable/zero-rated'))) + '</tbody></table></div><div class="gx-row"><div class="gx-f"><label for="r42-e">E: exempt turnover</label><input id="r42-e" type="number" step="any" class="gw-in"></div><div class="gx-f"><label for="r42-f">F: total turnover</label><input id="r42-f" type="number" step="any" class="gw-in"></div></div><div class="gx-btns"><button class="gx-b ghost" id="r42-go" type="button">Calculate</button><button class="gx-b ghost" id="r42-apply" type="button">Use reversal in 4(B)</button></div><div id="r42-out" class="gx-n"></div></div>'
        '<div id="b-out"></div></div></div>'
        # ---- reconciliation
        '<div id="t-rec" hidden><div class="gw-need" hidden><div class="gx-f" style="max-width:260px"><label for="rc-flt">Show status</label><select id="rc-flt"><option value="all">All</option><option>Exact match</option><option>Partial match</option><option>Mismatch</option><option>Missing in Books</option><option>Missing in GST data</option><option>Duplicate record</option></select></div><div id="rc-out"></div></div></div>'
        # ---- reports
        '<div id="t-rep" hidden><div class="gw-need" hidden><div class="gw-box"><h3>Reports</h3><div class="gx-btns"><button class="gx-b" id="rp-xlsx" type="button">Excel working papers (13 sheets)</button><button class="gx-b" id="rp-pdf" type="button">PDF summary report</button><button class="gx-b ghost" id="rp-json" type="button">GSTR-1 JSON (working)</button></div><p class="gx-n">Reports are labelled DRAFT until approved. They are working papers, not returns.</p></div>'
        '<div class="gw-box"><h3>Review approval</h3><p id="rp-state"></p><div class="gx-row"><div class="gx-f"><label for="rp-name">Approver (type full name)</label><input id="rp-name" class="gw-in" autocomplete="off"></div><div class="gx-f"><label><input id="rp-tick" type="checkbox"> I have reviewed these workings. I understand that nothing has been filed and that filing is done separately on the GST Portal.</label></div></div><div class="gx-btns"><button class="gx-b" id="rp-approve" type="button">Approve and lock</button><button class="gx-b ghost" id="rp-unlock" type="button">Unlock (reason required)</button></div></div>'
        '<h3>Audit log (this client and period)</h3><div class="gx-tw"><table class="gx-t"><thead><tr><th>Time</th><th>User</th><th>Action</th><th>Detail</th></tr></thead><tbody id="rp-log"></tbody></table></div></div></div>'
        '</div></div>')
    js = ('(function(){var s=["engine.js","importers.js","reports.js","ui.js"],i=0;function n(){if(i>=s.length)return;var e=document.createElement("script");e.src="assets/gstwork/"+s[i++]+"?v=" + (document.currentScript?"":"") ;e.onload=n;document.body.appendChild(e)}n()})();')
    basis = ['Statutes and rules: CGST Act, 2017 (ss. 16, 17, 37, 39, 49, 50) and CGST Rules, 2017 (rules 42, 43, 59, 61, 88A). Return formats follow the GSTR-1 / GSTR-3B tables published on the GST Portal.',
             'Rates, thresholds, late-fee amounts and interest rates are NOT built in. Enter them from the current notification; the tool records the notification number and verification date and flags any line outside the rate master.',
             'Computations are working papers prepared from the data you import. They are not a filed return, are not accepted by the GST Portal until you validate and upload them yourself, and need professional review before reliance. Set-off order and rule 42/43 formulae should be verified against the current text.',
             'Data stays in this browser. Per-client separation, approval lock and audit log are browser-side controls: they are not a substitute for server-side access control, encryption or backup.']
    return ('gst-return-workings.html', 'GST Return Workings: GSTR-1, GSTR-3B, Reconciliation | MADIVA ARTHNITI ADVISORS LLP',
            'Import sales and purchase registers, prepare GSTR-1 and GSTR-3B workings, reconcile with GSTR-2B and download Excel and PDF working papers. Runs in your browser.',
            'GST Return Workings', 'Import registers, compute GSTR-1 and GSTR-3B workings, reconcile with GSTR-2B and download Excel and PDF working papers. Nothing is filed.', 'GST Return Workings', inner, js, basis)


# =========================================================================== hub
def p_hub():
    items = [('gst-hsn-search.html', 'HSN / SAC Search', 'Chapters, SAC headings and the official code search'), ('gst-rate-finder.html', 'GST Rate Finder', 'Rate by invoice date from verified records'),
             ('gstin-verification.html', 'GSTIN Verification', 'Format, state, PAN and checksum, with official status search'),
             ('pan-gstin-search.html', 'PAN-Based GSTIN Search', 'PAN check and the official route to linked GSTINs'),
             ('gst-invoice-generator.html', 'GST Invoice Generator', 'Invoice, credit note, debit note, delivery challan'),
             ('gst-calculators.html', 'GST Calculators', 'Inclusive, reverse, rules 37, 42, 43, composition and more'),
             ('gst-reconciliation-tools.html', 'GST Reconciliation', 'GSTR-1, 2B, ITC, HSN summary, vendor check'),
             ('gst-return-workings.html', 'GST Return Workings', 'Import registers, GSTR-1 / GSTR-3B workings, reconciliation, Excel and PDF reports'),
             ('master-compliance-calendar.html#dept=GST', 'GST Compliance Calendar', 'Tracked GST due dates'),
             ('gst-acts-notifications.html', 'GST Acts and Notifications', 'Acts, rules, forms, sources and verification register'),
             ('gst-reconciliation-services.html', 'ITC reconciliation service', 'Professional GSTR-2B and books reconciliation'),
             ('insight-gst-registration-documents.html', 'GST registration guide', 'Documents to keep ready')]
    inner = ('<div class="gx-wrap"><div class="gx-hub">' + ''.join('<a href="' + h + '"><b>' + t + '</b><span>' + s + '</span></a>' for h, t, s in items) + '</div>'
             '<div class="gx-card"><h2>How these tools treat data</h2><p class="gx-n">Everything runs in your browser. Uploaded files are not sent to our server. We never ask for GST Portal passwords or OTP. Where a fact has to come from the official portal (registration status, HSN rate), the tool says so and opens the official page. Rates that are not verified are shown as &ldquo;Verification Required&rdquo;.</p></div></div>')
    return ('gst-utility-centre.html', 'GST Utility Centre | MADIVA ARTHNITI ADVISORS LLP', 'GST tools: HSN and SAC search, rate finder, GSTIN check, invoice generator, calculators, reconciliation and compliance information.',
            'GST Utility Centre', 'GST search, calculation, invoicing and reconciliation tools, with official sources linked wherever a fact must be verified.', 'GST Utility Centre', inner, '', None)


PAGES = [p_hub, p_hsn, p_rate, p_gstin, p_pan, p_invoice, p_calc, p_recon, p_workings, p_acts]


def build_pages(page, hero, cta, OUT):
    os.makedirs(os.path.join(OUT, 'assets'), exist_ok=True)
    open(os.path.join(OUT, 'assets', 'gstcentre.css'), 'w', encoding='utf-8').write(G.CSS + WORK_CSS)
    import shutil
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gstwork')
    os.makedirs(os.path.join(OUT, 'assets', 'gstwork'), exist_ok=True); os.makedirs(os.path.join(OUT, 'assets', 'vendor'), exist_ok=True)
    for f in ('engine.js', 'importers.js', 'reports.js', 'ui.js'):
        shutil.copy(os.path.join(here, f), os.path.join(OUT, 'assets', 'gstwork', f))
    for f in os.listdir(os.path.join(here, 'vendor')):
        shutil.copy(os.path.join(here, 'vendor', f), os.path.join(OUT, 'assets', 'vendor', f))
    open(os.path.join(OUT, 'assets', 'gstcentre.js'), 'w', encoding='utf-8').write(G.lib_js())
    for fn in PAGES:
        f, title, desc, h1, intro, crumb, inner, js, basis = fn()
        body = shell(hero, cta, h1, intro, crumb, inner, js, basis)
        page(f, title, desc, f, body, HEAD)
