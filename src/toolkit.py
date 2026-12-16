# Professional tools: homepage multi-dropdown navigation + calculator / guide pages.
# No %-formatting is used in this module (CSS/JS contain literal % signs).
import os

VER = '20261216'

CSS = r"""
.tk-sec{background:#F6F2E8}
.tk-grid{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:24px;align-items:start}
.tk-card{background:#FFFDF8;border:1px solid #E3CB92;border-radius:14px;padding:22px;box-shadow:0 6px 22px rgba(10,24,48,.08);box-sizing:border-box}
.tk-card h2{margin:0 0 12px;font-family:Georgia,"Times New Roman",serif;color:#0A1830;font-size:21px}
.tk-f{display:flex;flex-direction:column;gap:4px;margin:0 0 14px}
.tk-f label,.tk-f .l{font-weight:700;font-size:14px;color:#0A1830}
.tk-f input[type=text],.tk-f input[type=date],.tk-f select{width:100%;box-sizing:border-box;padding:10px 12px;border:1px solid #C6A15B;border-radius:8px;font:inherit;font-size:15px;background:#fff;color:#0A1830}
.tk-f input:focus,.tk-f select:focus{outline:2px solid #B8892B;outline-offset:1px}
.tk-f small{color:#5b6472;font-size:12.5px;line-height:1.4}
.tk-f.ck{flex-direction:row;align-items:flex-start;gap:8px}.tk-f.ck input{margin-top:4px}.tk-f.ck label{font-weight:600}
.tk-2{display:grid;grid-template-columns:1fr 1fr;gap:0 14px}
.tk-h{font:700 12px/1 Arial,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#8a6a1f;margin:10px 0 12px;padding-top:10px;border-top:1px solid #E3CB92}
.tk-btns{display:flex;gap:10px;margin-top:6px;flex-wrap:wrap}
.tk-b{background:linear-gradient(145deg,#E3CB92,#B8892B);color:#0A1830;border:0;border-radius:8px;padding:11px 20px;font-weight:700;font-size:15px;cursor:pointer}
.tk-b.ghost{background:transparent;border:1px solid #B8892B;color:#0A1830}
.tk-b:focus-visible{outline:2px solid #0A1830;outline-offset:2px}
.tk-t{width:100%;border-collapse:collapse;font-size:15px}
.tk-t th,.tk-t td{padding:9px 6px;border-bottom:1px solid #eadfc2;text-align:left;vertical-align:top;color:#0A1830}
.tk-t td{text-align:right;white-space:nowrap}
.tk-t th{font-weight:600}
.tk-t tr.tot th,.tk-t tr.tot td{font-weight:800;font-size:16.5px;border-top:2px solid #B8892B;border-bottom:0;background:#F6F2E8}
.tk-t tr.sub th{padding-left:14px;font-weight:400;color:#475066}
.tk-t.wide td{white-space:normal}
.tk-tw{overflow-x:auto}
.tk-n{font-size:13px;color:#475066;line-height:1.5;margin:12px 0 0}
.tk-n.warn{background:#FFF6DD;border-left:3px solid #B8892B;padding:8px 10px}
.tk-basis{margin-top:24px;background:#0E1F3D;color:#FFFDF8;border:1px solid #B8892B;border-radius:14px;padding:20px 22px}
.tk-basis h2{color:#E3CB92;font-size:18px;margin:0 0 8px;font-family:Georgia,serif}
.tk-basis p,.tk-basis li{font-size:14px;line-height:1.55;color:#EFE6CF}
.tk-basis ul{margin:6px 0 0 18px;padding:0}
.tk-basis a{color:#E3CB92}
.tk-guide table{width:100%;border-collapse:collapse;font-size:14.5px;background:#FFFDF8}
.tk-guide th,.tk-guide td{border:1px solid #E3CB92;padding:10px;text-align:left;vertical-align:top;color:#0A1830}
.tk-guide th{background:#0E1F3D;color:#FFFDF8}
@media(max-width:860px){.tk-grid{grid-template-columns:1fr}.tk-2{grid-template-columns:1fr}.tk-card{padding:18px 16px}}
"""

LIB = r"""
window.TK=(function(){
 var $=function(i){return document.getElementById(i)};
 function num(id){var el=$(id);if(!el)return 0;var v=parseFloat(String(el.value).replace(/[,\s]/g,''));return isFinite(v)&&v>0?v:0}
 function inr(n,d){d=d||0;var f=Math.pow(10,d);return '₹ '+(Math.round(n*f)/f).toLocaleString('en-IN',{minimumFractionDigits:d,maximumFractionDigits:d})}
 function pct(n){return (Math.round(n*100)/100)+'%'}
 function rows(a){return '<div class="tk-tw"><table class="tk-t"><tbody>'+a.map(function(r){return '<tr'+(r[2]?' class="'+r[2]+'"':'')+'><th scope="row">'+r[0]+'</th><td>'+r[1]+'</td></tr>'}).join('')+'</tbody></table></div>'}
 function note(t,w){return '<p class="tk-n'+(w?' warn':'')+'">'+t+'</p>'}
 function out(h){$('tk-out').innerHTML=h}
 function dt(id){var el=$(id);var v=el&&el.value;if(!v)return null;var p=v.split('-');return Date.UTC(+p[0],+p[1]-1,+p[2])}
 function days(a,b){return Math.round((b-a)/86400000)}
 function init(run){var f=$('tk-form');var go=function(){try{run()}catch(e){out(note('Please check the values entered.',true))}};
  f.addEventListener('input',go);f.addEventListener('change',go);
  $('tk-calc').addEventListener('click',go);
  $('tk-reset').addEventListener('click',function(){f.reset();go()});
  go()}
 return {$:$,num:num,inr:inr,pct:pct,rows:rows,note:note,out:out,dt:dt,days:days,init:init}
})();
"""

DISC = ('This calculator is a guide based on the provisions named above. It is not professional advice and does not replace a '
        'review of your facts. Law, rates and limits change by amendment and notification; confirm the current position before '
        'relying on a figure. MADIVA ARTHNITI ADVISORS&trade; LLP accepts no liability for decisions taken on this output.')


def f_num(i, label, val='', hint=''):
    return ('<div class="tk-f"><label for="' + i + '">' + label + '</label><input type="text" inputmode="decimal" id="' + i +
            '" value="' + val + '" autocomplete="off">' + ('<small>' + hint + '</small>' if hint else '') + '</div>')


def f_date(i, label, val='', hint=''):
    return ('<div class="tk-f"><label for="' + i + '">' + label + '</label><input type="date" id="' + i + '" value="' + val + '">' +
            ('<small>' + hint + '</small>' if hint else '') + '</div>')


def f_sel(i, label, opts, hint=''):
    return ('<div class="tk-f"><label for="' + i + '">' + label + '</label><select id="' + i + '">' +
            ''.join('<option value="' + v + '">' + l + '</option>' for v, l in opts) + '</select>' +
            ('<small>' + hint + '</small>' if hint else '') + '</div>')


def f_chk(i, label, checked=False):
    return ('<div class="tk-f ck"><input type="checkbox" id="' + i + '"' + (' checked' if checked else '') + '><label for="' + i + '">' + label + '</label></div>')


def hd(t):
    return '<p class="tk-h">' + t + '</p>'


def basis(items, extra=''):
    return ('<div class="tk-basis"><h2>Legal basis and assumptions</h2><ul>' + ''.join('<li>' + x + '</li>' for x in items) + '</ul>' +
            extra + '<p style="margin-top:10px">' + DISC + '</p></div>')


def calc_body(hero, cta, h1, intro, crumb, form, basis_html, js, extra_head_js=''):
    return (hero(h1, intro, '<a href="tools.html">Tools</a> / ' + crumb, 'resources') +
            '<main id="main"><section class="sec tk-sec"><div class="wrap"><div class="tk-grid">'
            '<form class="tk-card" id="tk-form" onsubmit="return false" aria-label="' + h1 + '"><h2>Enter details</h2>' + form +
            '<div class="tk-btns"><button class="tk-b" type="button" id="tk-calc">Calculate</button>'
            '<button class="tk-b ghost" type="button" id="tk-reset">Reset</button></div></form>'
            '<div class="tk-card" aria-live="polite"><h2>Result</h2><div id="tk-out"></div></div></div>' + basis_html +
            '</div></section>' + cta() + '</main>' + extra_head_js +
            '<script src="assets/toolkit.js?v=' + VER + '"></script><script>' + js + '</script>')


HEAD = '<link rel="stylesheet" href="assets/toolkit.css?v=' + VER + '">'

# ------------------------------------------------------------------ calculators

def p_hra():
    form = (f_num('basic', 'Basic salary per month (&#8377;)') +
            f_num('da', 'Dearness allowance per month (&#8377;)', '', 'Counted as salary only if it is provided for under the terms of employment.') +
            f_chk('dain', 'Dearness allowance is provided for under the terms of employment') +
            f_num('hra', 'HRA received per month (&#8377;)') +
            f_num('rent', 'Rent actually paid per month (&#8377;)') +
            f_num('months', 'Months the accommodation was occupied in the year', '12', 'The "relevant period" is the period the accommodation was occupied during the tax year. Maximum 12.') +
            f_sel('city', 'Location of the residential accommodation',
                  [('m', 'Mumbai, Kolkata, Delhi, Chennai, Hyderabad, Pune, Ahmedabad or Bengaluru'), ('o', 'Any other place')]))
    js = r"""
TK.init(function(){var $=TK.$;
 var m=Math.min(12,TK.num('months')||12),basic=TK.num('basic'),da=$('dain').checked?TK.num('da'):0,hra=TK.num('hra'),rent=TK.num('rent'),metro=$('city').value==='m';
 var sal=(basic+da)*m,h=hra*m,r=rent*m;
 if(!h&&!r){TK.out(TK.note('Enter the salary, HRA and rent details to see the exemption.'));return}
 var a=h,b=Math.max(0,r-0.1*sal),c=(metro?0.5:0.4)*sal,ex=Math.min(a,b,c),least=ex===a?'actual HRA received':(ex===b?'rent paid less 10% of salary':(metro?'50% of salary':'40% of salary'));
 TK.out(TK.rows([['Salary for the relevant period',TK.inr(sal)],['(a) Actual HRA received',TK.inr(a)],['(b) Rent paid less 10% of salary',TK.inr(b)],['(c) '+(metro?'50%':'40%')+' of salary',TK.inr(c)],['Exempt HRA (least of a, b, c)',TK.inr(ex),'tot'],['Taxable HRA (received less exempt)',TK.inr(Math.max(0,h-ex))]])+
  TK.note('The least figure is '+least+'.')+(r>0&&h===0?TK.note('No HRA is received, so no exemption arises.',true):'')+
  TK.note('Salary here means basic pay plus dearness allowance only where the terms of employment provide for it. Other allowances and perquisites are excluded. Monthly figures are assumed constant through the period.'));
});"""
    b = basis(['Income-tax Act, 2025, Schedule III (Table Sl. No. 11), special allowance for house rent.',
               'Income-tax Rules, 2026, Rule 279: the exempt amount is the least of the actual allowance, rent paid in excess of one-tenth of salary, and 50% (Mumbai, Kolkata, Delhi, Chennai, Hyderabad, Pune, Ahmedabad, Bengaluru) or 40% (other places) of salary, for the period the accommodation was occupied.',
               'For earlier years the corresponding provisions are section 10(13A) of the Income-tax Act, 1961 and Rule 2A of the 1961 Rules; the computation has the same structure.',
               'Availability: the exemption is relevant where the old tax regime applies. Under the new regime allowances of this kind are generally not exempt; confirm against section 202 of the 2025 Act (section 115BAC of the 1961 Act) before claiming. Also check the rent receipts, and whether the landlord PAN is required for rent above the prescribed annual limit.'])
    return 'calc-hra.html', 'HRA Calculator (House Rent Allowance Exemption) | MADIVA ARTHNITI ADVISORS LLP', 'HRA exemption calculator based on Rule 279 of the Income-tax Rules, 2026 (Schedule III, Income-tax Act, 2025).', 'HRA Calculator', 'Work out the exempt and taxable part of your house rent allowance under Rule 279.', 'HRA Calculator', form, b, js


def p_cg():
    form = (hd('Gains on listed equity shares and equity-oriented funds (STT paid)') +
            f_num('stcg_e', 'Short-term capital gain (&#8377;)', '', 'Taxed at 20% (Act 2025, section on tax on short-term capital gains in certain cases).') +
            f_num('ltcg_e', 'Long-term capital gain (&#8377;)', '', 'Taxed at 12.5% on the amount above &#8377;1,25,000 (section 198).') +
            hd('Other long-term gains') +
            f_num('ltcg_o', 'Other long-term capital gain (&#8377;)', '', 'For example unlisted shares and other capital assets. Taxed at 12.5% (section 197).') +
            f_num('lb1', 'Land or building acquired before 23 July 2024: gain without indexation (&#8377;)', '', 'Resident individual or HUF only.') +
            f_num('lb2', 'Same asset: gain with indexed cost of acquisition and improvement (&#8377;)', '', 'Section 197(3): the lower of 12.5% on the first figure and 20% on the second is taken.') +
            hd('Other short-term gains') +
            f_num('stcg_o', 'Short-term gain on other assets (&#8377;)', '', 'Taxed at normal slab rates. Enter your marginal rate below.') +
            f_num('slab', 'Your marginal slab rate (%)', '30') +
            hd('Basic exemption adjustment (resident individual or HUF)') +
            f_sel('lim', 'Basic exemption limit that applies to you',
                  [('0', 'Not applicable / do not adjust'), ('400000', '&#8377;4,00,000 (new regime, Tax Year 2026-27)'), ('250000', '&#8377;2,50,000 (old regime, below 60)'), ('300000', '&#8377;3,00,000 (old regime, 60 to 79)'), ('500000', '&#8377;5,00,000 (old regime, 80 and above)')],
                  'Under sections 197(2) and 198(3), if your other income falls short of the exemption limit, the gains are reduced by the shortfall.') +
            f_num('oth', 'Your other taxable income, excluding these gains (&#8377;)'))
    js = r"""
TK.init(function(){var $=TK.$;
 var g={se:TK.num('stcg_e'),le:TK.num('ltcg_e'),lo:TK.num('ltcg_o'),lb1:TK.num('lb1'),lb2:TK.num('lb2'),so:TK.num('stcg_o')},slab=Math.min(100,TK.num('slab'))/100;
 var lim=parseFloat($('lim').value)||0,short=lim?Math.max(0,lim-TK.num('oth')):0,rem=short;
 if(!(g.se||g.le||g.lo||g.lb1||g.so)){TK.out(TK.note('Enter at least one gain to see the tax.'));return}
 var items=[['so',slab],['se',0.20],['le',0.125],['lo',0.125]].sort(function(a,b){return b[1]-a[1]});
 var adj={};items.forEach(function(it){var k=it[0],use=Math.min(g[k],rem);adj[k]=g[k]-use;rem-=use});
 var exempt=Math.min(adj.le,125000),leTax=(adj.le-exempt)*0.125;
 var seTax=adj.se*0.20,loTax=adj.lo*0.125,soTax=adj.so*slab;
 var lbA=g.lb1*0.125,lbB=g.lb2*0.20,lbTax=g.lb2?Math.min(lbA,lbB):lbA;
 var tot=seTax+leTax+loTax+soTax+lbTax,cess=tot*0.04;
 var r=[];
 if(short&&lim)r.push(['Shortfall in basic exemption absorbed by gains',TK.inr(short-rem)]);
 if(g.se)r.push(['Tax on short-term gain, equity (20%)',TK.inr(seTax)]);
 if(g.le){r.push(['Long-term gain, equity, after adjustment',TK.inr(adj.le)]);r.push(['Less: exemption limit (section 198)',TK.inr(exempt),'sub']);r.push(['Tax on long-term gain, equity (12.5%)',TK.inr(leTax)])}
 if(g.lo)r.push(['Tax on other long-term gain (12.5%)',TK.inr(loTax)]);
 if(g.lb1)r.push(['Tax on land or building'+(g.lb2?' (lower of 12.5% and 20% indexed)':' (12.5%)'),TK.inr(lbTax)]);
 if(g.so)r.push(['Tax on other short-term gain (slab rate)',TK.inr(soTax)]);
 r.push(['Tax on gains before surcharge and cess',TK.inr(tot),'tot']);r.push(['Health and education cess (4%)',TK.inr(cess)]);r.push(['Tax on gains with cess',TK.inr(tot+cess),'tot']);
 TK.out(TK.rows(r)+TK.note('Surcharge is not computed. It depends on your total income and the applicable cap on surcharge for these gains; check it separately. Tax on your other income is not included here; use the Income Tax Calculator on the home page for that.',true)+
  TK.note('Assumption: where there is a shortfall in the basic exemption, it is set against the gain with the highest rate first. The land or building adjustment is not combined with the shortfall adjustment.'));
});"""
    b = basis(['Income-tax Act, 2025, Part on special provisions relating to tax on capital gains: the section on tax on short-term capital gains in certain cases (20% on STT-paid listed equity shares and equity-oriented fund units), section 197 (long-term capital gains at 12.5%), section 198 (long-term gains on STT-paid listed equity shares and units: 12.5% on the amount above &#8377;1,25,000).',
               'Section 197(3): for a resident individual or HUF transferring land or building acquired before 23 July 2024, the excess of tax at 12.5% over tax at 20% on gains computed with indexation is ignored.',
               'Sections 197(2) and 198(3): for a resident individual or HUF, gains are reduced by any shortfall in the basic exemption limit.',
               'The equivalent provisions for earlier years are in sections 111A, 112 and 112A of the Income-tax Act, 1961. The computation of the gain itself (cost, improvement, holding period, deemed short-term assets, grandfathering) must be done separately.',
               'Indexation is not applied by this tool except in the land or building comparison, where you enter the indexed gain yourself.'])
    return 'calc-capital-gains.html', 'Capital Gains Tax Calculator | MADIVA ARTHNITI ADVISORS LLP', 'Capital gains tax calculator for listed equity, other long-term gains and land or building, based on sections 197 and 198 of the Income-tax Act, 2025.', 'Capital Gains Calculator', 'Estimate tax on short-term and long-term capital gains under the Income-tax Act, 2025.', 'Capital Gains Calculator', form, b, js


def p_adv():
    form = (f_sel('ty', 'Tax year',
                  [('n', 'Tax Year 2026-27 (Income-tax Act, 2025)'), ('o', 'Financial Year 2025-26, Assessment Year 2026-27 (Income-tax Act, 1961)')]) +
            f_sel('kind', 'Taxpayer',
                  [('g', 'General taxpayer (four instalments)'), ('p', 'Taxpayer declaring presumptive profits (one instalment by 15 March)'), ('s', 'Resident aged 60 or more with no business or professional income')]) +
            f_num('tax', 'Estimated total income tax for the year, including surcharge and cess (&#8377;)') +
            f_num('tds', 'Less: TDS and TCS expected on income included above (&#8377;)') +
            hd('Advance tax already paid (optional)') +
            f_num('p1', 'On or before 15 June (&#8377;)') +
            f_num('p2', 'After 15 June, on or before 15 September (&#8377;)') +
            f_num('p3', 'After 15 September, on or before 15 December (&#8377;)') +
            f_num('p4', 'After 15 December, on or before 15 March (&#8377;)') +
            f_num('mo', 'Months from 1 April after the year to payment of the balance tax', '4', 'Used only for the estimate of interest for default in payment (1% a month).'))
    js = r"""
TK.init(function(){var $=TK.$;
 var ty=$('ty').value,kind=$('kind').value,T=TK.num('tax'),D=TK.num('tds'),net=Math.max(0,T-D);
 var p=[TK.num('p1'),TK.num('p2'),TK.num('p3'),TK.num('p4')];
 if(!T){TK.out(TK.note('Enter the estimated tax for the year.'));return}
 var y=ty==='n'?'2026':'2025',y2=ty==='n'?'2027':'2026';
 var dts=['15 June '+y,'15 September '+y,'15 December '+y,'15 March '+y2];
 var secs=ty==='n'?'sections 404 to 408':'sections 207 to 211 (Income-tax Act, 1961)';
 if(kind==='s'){TK.out(TK.rows([['Advance tax payable','Nil','tot']])+TK.note('A resident individual aged 60 or more with no income from business or profession is not liable to pay advance tax. Any tax remaining is payable as self-assessment tax before filing the return.'));return}
 if(net<10000){TK.out(TK.rows([['Net tax after TDS and TCS',TK.inr(net)],['Advance tax payable','Nil','tot']])+TK.note('Advance tax is payable only where the tax payable for the year is &#8377;10,000 or more. The balance is paid as self-assessment tax before filing the return.'));return}
 var cum=kind==='p'?[0,0,0,1]:[0.15,0.45,0.75,1];
 var r=[['Net tax after TDS and TCS',TK.inr(net)]],paid=0,int2=0,rate=[0.03,0.03,0.03,0.01];
 var cp=[p[0],p[0]+p[1],p[0]+p[1]+p[2],p[0]+p[1]+p[2]+p[3]];
 var rows2='<div class="tk-tw"><table class="tk-t wide"><thead><tr><th>Due date</th><th>Cumulative due</th><th>Cumulative paid</th><th>Shortfall</th></tr></thead><tbody>';
 for(var i=0;i<4;i++){var due=net*cum[i];if(kind==='p'&&i<3){rows2+='<tr><th scope="row">'+dts[i]+'</th><td>Nil</td><td>'+TK.inr(cp[i])+'</td><td>-</td></tr>';continue}
  var sf=Math.max(0,due-cp[i]);var exempt=(i===0&&cp[0]>=0.12*net)||(i===1&&cp[1]>=0.36*net);
  var ii=exempt?0:sf*rate[i];if(kind==='p'){ii=sf*0.01}int2+=ii;
  rows2+='<tr><th scope="row">'+dts[i]+'</th><td>'+TK.inr(due)+'</td><td>'+TK.inr(cp[i])+'</td><td>'+TK.inr(sf)+'</td></tr>'}
 rows2+='</tbody></table></div>';
 var tot=cp[3],ass=net,b=0;
 var shortAll=Math.max(0,net-tot),m=TK.num('mo');
 if(kind!=='p'&&tot<0.9*net)b=shortAll*0.01*m;
 if(kind==='p'&&tot<net)b=shortAll*0.01*m;
 r.push(['Total advance tax required (before 15 March)',TK.inr(net),'tot']);r.push(['Advance tax paid so far',TK.inr(tot)]);
 TK.out(TK.rows(r)+rows2+TK.rows([['Interest for deferment of instalments (est.)',TK.inr(int2)],['Interest for default in payment of advance tax (est.)',TK.inr(b)],['Total estimated interest',TK.inr(int2+b),'tot']])+
  TK.note('Instalments for a general taxpayer are 15%, 45%, 75% and 100% of the tax, cumulative, on 15 June, 15 September, 15 December and 15 March ('+secs+'). A taxpayer declaring presumptive profits pays the whole advance tax by 15 March.')+
  TK.note('Interest estimate: 3% on the shortfall for each of the first three instalments (1% for the last), with no interest for the first two instalments if at least 12% and 36% were paid by 15 June and 15 September. Where less than 90% of the tax is paid in advance, a further 1% a month applies on the shortfall. Relief for shortfall caused by under-estimating capital gains, dividend or first-time business income is not applied here.',true));
});"""
    b = basis(['Income-tax Act, 2025: section 97 (liability; resident aged 60 or more without business income is excluded), section 404 (&#8377;10,000 threshold), section 405 (computation), section 408 (instalments of 15%, 45%, 75% and 100% on 15 June, 15 September, 15 December and 15 March; presumptive taxpayers by 15 March), section 424 (interest for default in payment, 1% a month where less than 90% is paid) and section 425 (interest for deferment: 3% for the first three instalments and 1% for the last, with the 12% and 36% relief).',
               'For Financial Year 2025-26 the corresponding provisions are sections 207 to 211, 234B and 234C of the Income-tax Act, 1961 on the same pattern.',
               'The net tax you enter should be your estimate of the full tax for the year including surcharge and cess, less TDS and TCS on income already included in the estimate.',
               'Interest under the Act is calculated up to the date of determination of income; the month count you enter is an estimate.'])
    return 'calc-advance-tax.html', 'Advance Tax Calculator | MADIVA ARTHNITI ADVISORS LLP', 'Advance tax instalment and interest calculator based on sections 404 to 408, 424 and 425 of the Income-tax Act, 2025.', 'Advance Tax Calculator', 'See the advance tax due on each instalment date and an estimate of interest on any shortfall.', 'Advance Tax Calculator', form, b, js


def p_late():
    form = (f_sel('ret', 'Return', [('3B', 'GSTR-3B'), ('1', 'GSTR-1')]) +
            f_sel('nil', 'Type of return', [('n', 'Return with tax liability or outward supplies'), ('y', 'Nil return')]) +
            f_sel('slab', 'Aggregate turnover in the preceding financial year',
                  [('1', 'Up to &#8377;1.5 crore'), ('2', 'More than &#8377;1.5 crore, up to &#8377;5 crore'), ('3', 'More than &#8377;5 crore')],
                  'The cap on late fee depends on turnover. Not used for a nil return.') +
            f_date('due', 'Due date of the return') +
            f_date('filed', 'Date of filing (or proposed filing)'))
    js = r"""
TK.init(function(){var $=TK.$;
 var d=TK.dt('due'),f=TK.dt('filed');
 if(d===null||f===null){TK.out(TK.note('Enter the due date and the filing date.'));return}
 var late=Math.max(0,TK.days(d,f));if(late===0){TK.out(TK.rows([['Days of delay','0'],['Late fee','Nil','tot']])+TK.note('The return is filed on or before the due date, so no late fee arises.'));return}
 var nil=$('nil').value==='y',per=nil?20:50,cap=nil?500:({1:2000,2:5000,3:10000})[$('slab').value];
 var raw=late*per,fee=Math.min(raw,cap);
 TK.out(TK.rows([['Days of delay',String(late)],['Rate per day (CGST + SGST)',TK.inr(per)],['Fee before cap',TK.inr(raw)],['Maximum for this return',TK.inr(cap)],['Total late fee',TK.inr(fee),'tot'],['CGST portion',TK.inr(fee/2),'sub'],['SGST / UTGST portion',TK.inr(fee/2),'sub']])+
  TK.note('Late fee is payable in cash and cannot be paid from the electronic credit ledger. Interest on late payment of tax is separate; use the GST Interest Calculator.')+
  TK.note('Late fee is counted from the day after the due date to the date of filing. Check whether any waiver or extension notification applies to your return period before paying.',true));
});"""
    b = basis(['CGST Act, 2017, section 47 (late fee for failure to furnish a return) read with the notifications that reduce and cap the fee for GSTR-3B and GSTR-1 (Notification No. 19/2021-Central Tax and No. 20/2021-Central Tax).',
               'Per day: &#8377;50 (&#8377;25 CGST + &#8377;25 SGST) for a return with liability; &#8377;20 (&#8377;10 + &#8377;10) for a nil return.',
               'Maximum per return: &#8377;500 for a nil return; &#8377;2,000 for turnover up to &#8377;1.5 crore; &#8377;5,000 for more than &#8377;1.5 crore and up to &#8377;5 crore; &#8377;10,000 for more than &#8377;5 crore.',
               'Verification status: these figures were checked against professional publications and have not been re-read from the CBIC notification texts in this session. Please confirm against the current notifications on cbic.gov.in or gst.gov.in. Late fee for GSTR-9, GSTR-4 and other returns is not covered.',
               'Where a waiver, amnesty or extension notification applies to your tax period, the fee may be lower or nil.'])
    return 'calc-gst-late-fee.html', 'GST Late Fee Calculator (GSTR-1, GSTR-3B) | MADIVA ARTHNITI ADVISORS LLP', 'GST late fee calculator for GSTR-1 and GSTR-3B under section 47 of the CGST Act with turnover-based caps.', 'GST Late Fee Calculator', 'Estimate the late fee for GSTR-1 or GSTR-3B filed after the due date.', 'GST Late Fee Calculator', form, b, js


def p_gint():
    form = (f_sel('kind', 'Reason for interest',
                  [('18', 'Late payment of tax (section 50(1)): 18% a year'), ('24', 'Excess or undue input tax credit claimed or output liability reduced (section 50(3)): 24% a year')]) +
            f_num('amt', 'Tax paid late, or credit wrongly availed and utilised (&#8377;)', '', 'For late payment, enter the tax payable in cash, that is, the liability net of input tax credit available in the ledger.') +
            f_date('due', 'Due date of payment', '', 'For wrongly availed credit, enter the date the credit was utilised.') +
            f_date('paid', 'Date of payment (or proposed payment)'))
    js = r"""
TK.init(function(){var $=TK.$;
 var a=TK.num('amt'),d=TK.dt('due'),p=TK.dt('paid'),r=parseFloat($('kind').value)/100;
 if(!a||d===null||p===null){TK.out(TK.note('Enter the amount and both dates.'));return}
 var n=Math.max(0,TK.days(d,p));var i=a*r*n/365;
 TK.out(TK.rows([['Tax amount',TK.inr(a)],['Days of delay',String(n)],['Rate per year',TK.pct(r*100)],['Interest',TK.inr(i,2),'tot'],['CGST portion',TK.inr(i/2,2),'sub'],['SGST / UTGST portion (IGST in case of inter-state)',TK.inr(i/2,2),'sub']])+
  TK.note('Interest = tax x rate x days / 365. Interest is payable in cash and is shown separately in the return. For an intra-state supply it is split equally between CGST and SGST; for an inter-state supply it is IGST.')+
  TK.note('Interest on delayed payment is charged on the tax paid through the electronic cash ledger, that is, the net liability after input tax credit. Check your ledger and Table 5.1 of GSTR-3B for the system-computed amount.',true));
});"""
    b = basis(['CGST Act, 2017, section 50(1): interest on tax not paid by the due date, from the day after the due date until payment; the interest is on the amount paid through the electronic cash ledger (the proviso introduced by the Finance Act, 2021, effective 1 July 2017).',
               'Rates are fixed by Notification No. 13/2017-Central Tax: 18% a year under section 50(1) and 24% a year under section 50(3) (undue or excess input tax credit, or excess reduction of output tax liability, including sections 42(10) and 43(10)). The notification text has not been re-read in this session; some publications quote different rates for section 50(3), so please confirm the rate on cbic.gov.in before relying on it.',
               'Computation: tax x rate x number of days / 365. The portal computes interest in the return; the figure there prevails.',
               'Interest on wrongly availed credit runs from the date the credit was utilised, not from the date it was availed.'])
    return 'calc-gst-interest.html', 'GST Interest Calculator | MADIVA ARTHNITI ADVISORS LLP', 'GST interest calculator for late payment of tax under section 50 of the CGST Act, 2017.', 'GST Interest Calculator', 'Estimate interest on delayed payment of GST or on excess input tax credit.', 'GST Interest Calculator', form, b, js


TDS_ITEMS = [
    # key, label, serial, rate, threshold, mode, note
    ('com', 'Commission or brokerage, other than insurance commission', '1(ii)', 2, 20000, 'year', 'Payer: specified person.'),
    ('ins', 'Insurance commission', '1(i)', None, 20000, 'year', 'Rate: rates in force under the Finance Act.'),
    ('rent1', 'Rent, payer other than a specified person', '2(i)', 2, 50000, 'month', 'Threshold: &#8377;50,000 for a month or part of a month.'),
    ('rent2a', 'Rent of machinery, plant or equipment, specified payer', '2(ii)(a)', 2, 50000, 'month', 'Threshold: &#8377;50,000 for a month or part of a month.'),
    ('rent2b', 'Rent of land, building, furniture or fittings, specified payer', '2(ii)(b)', 10, 50000, 'month', 'Threshold: &#8377;50,000 for a month or part of a month.'),
    ('prop', 'Transfer of immovable property (not agricultural land)', '3(i)', 1, 5000000, 'single', 'On the higher of consideration and stamp duty value, where either is &#8377;50 lakh or more.'),
    ('mf', 'Income from units of a Mutual Fund', '4(i)', 10, 10000, 'year', ''),
    ('con1', 'Contractor, individual or HUF (designated person)', '6(i)(a)', 1, 30000, 'con', 'Applies if a single sum exceeds &#8377;30,000 or the aggregate exceeds &#8377;1,00,000.'),
    ('con2', 'Contractor, other than individual or HUF (designated person)', '6(i)(b)', 2, 30000, 'con', 'Applies if a single sum exceeds &#8377;30,000 or the aggregate exceeds &#8377;1,00,000.'),
    ('ind', 'Contract, professional fees or commission paid by an individual or HUF (not otherwise liable)', '6(ii)', 2, 5000000, 'year', 'Applies on the whole sum once the aggregate exceeds &#8377;50 lakh.'),
    ('prof', 'Professional fees or royalty, specified payer', '6(iii)', 10, 50000, 'year', ''),
    ('dirfee', 'Director remuneration or fees (other than salary), specified payer', '6(iii)(c)', 10, 0, 'year', 'Nil threshold.'),
    ('tech', 'Technical services, call centre, film royalty, specified payer', '6(iii)(a)', 2, 50000, 'year', ''),
    ('div', 'Dividend by a domestic company', '7', 10, 0, 'year', 'Nil threshold as per the table.'),
    ('life', 'Life insurance policy payout (tax on the income component)', '8(i)', 2, 100000, 'year', 'Enter the income comprised in the sum.'),
    ('gds', 'Purchase of goods by a buyer (on the amount above &#8377;50 lakh)', '8(ii)', 0.1, 5000000, 'excess', 'Applies on the sum exceeding &#8377;50 lakh; not where another provision of the Act applies.'),
    ('ecom', 'Sale through an e-commerce operator', '8(v)', 0.1, 0, 'year', 'Tax on the gross amount; nil threshold.'),
    ('vda', 'Transfer of a virtual digital asset', '8(vi)', 1, 0, 'year', 'Nil threshold.'),
]


def p_tds():
    opts = [(k, l + ' (serial ' + s + ')') for k, l, s, r, t, m, n in TDS_ITEMS]
    form = (f_sel('item', 'Nature of payment', opts) +
            f_num('amt', 'Amount credited or paid now (&#8377;)') +
            f_num('prior', 'Amount already credited or paid earlier in the same tax year to the same payee (&#8377;)', '', 'Used for yearly threshold limits. For rent, enter the amount for this month or part of a month in the first field and ignore this field.') +
            f_chk('pan', 'The payee has furnished a valid PAN', True))
    data = '[' + ','.join('[' + ','.join([repr(k), repr(s), 'null' if r is None else str(r), str(t), repr(m)]) + ']' for k, l, s, r, t, m, n in TDS_ITEMS) + ']'
    notes = '{' + ','.join(repr(k) + ':' + repr(n) for k, l, s, r, t, m, n in TDS_ITEMS) + '}'
    js = ('var ITEMS=' + data + ',NOTES=' + notes + ';\n' + r"""
TK.init(function(){var $=TK.$;
 var it=ITEMS.filter(function(x){return x[0]===$('item').value})[0],amt=TK.num('amt'),prior=TK.num('prior');
 if(!amt){TK.out(TK.note('Enter the amount to see whether tax is deductible.'));return}
 var rate=it[2],thr=it[3],mode=it[4],tot=amt+prior,base=0,why='';
 if(rate===null){TK.out(TK.note('The rate for this payment is "rates in force" under the Finance Act and is not fixed in the Income-tax Act, 2025 table. Check the current rate on the Income Tax Department website.',true));return}
 if(mode==='year'){if(tot>thr||(thr===0)){base=amt;why='Aggregate '+TK.inr(tot)+' exceeds the threshold '+TK.inr(thr)+'.'}else why='Aggregate '+TK.inr(tot)+' does not exceed the threshold '+TK.inr(thr)+'.'}
 else if(mode==='month'){if(amt>thr){base=amt;why='Rent for the month exceeds '+TK.inr(thr)+'.'}else why='Rent for the month does not exceed '+TK.inr(thr)+'.'}
 else if(mode==='single'){if(amt>=thr){base=amt;why='Consideration is '+TK.inr(thr)+' or more.'}else why='Consideration is below '+TK.inr(thr)+'.'}
 else if(mode==='con'){if(amt>30000||tot>100000){base=amt;why='A single sum exceeds &#8377;30,000 or the aggregate exceeds &#8377;1,00,000.'}else why='Neither limit is crossed (single sum &#8377;30,000, aggregate &#8377;1,00,000).'}
 else if(mode==='excess'){if(tot>thr){base=Math.min(amt,tot-thr);why='Tax applies to the part of the aggregate above '+TK.inr(thr)+'.'}else why='Aggregate does not exceed '+TK.inr(thr)+'.'}
 var tax=base*rate/100;
 TK.out(TK.rows([['Amount now',TK.inr(amt)],['Amount on which tax is deductible',TK.inr(base)],['Rate',TK.pct(rate)],['TDS to deduct',TK.inr(tax,2),'tot']])+TK.note(why)+(NOTES[it[0]]?TK.note(NOTES[it[0]]):'')+
  (!$('pan').checked?TK.note('Where the payee has not furnished a PAN, tax is deductible at a higher rate. That higher rate is not computed here; check the Act and the Finance Act rate.',true):'')+
  TK.note('Round the tax as required by the Act and deposit it by the due date; late deduction or deposit attracts interest (see the TDS Interest Calculator). The payer category (specified or designated person) decides whether a row applies to you.'));
});""")
    b = basis(['Income-tax Act, 2025, section 393(1) and the table for payments to residents, which applies from Tax Year 2026-27 (1 April 2026). Serial numbers in the list are the serial numbers in that table.',
               'The earlier provisions are sections 193 to 194T of the Income-tax Act, 1961 (for example 194C, 194H, 194I, 194J and 194Q), whose thresholds and rates differ in places. Use the 1961 Act for payments in earlier years.',
               'Not covered here: salary (slab-based, use the Salary Calculator for an estimate), interest, payments to non-residents, lower or nil deduction certificates, and items where the rate is "rates in force". The definitions of specified and designated persons must be checked for the payer.',
               'Source: the Act text as published on incometaxindia.gov.in and supplied in the reference files. Please confirm against the latest amendment before deducting.'])
    return 'calc-tds.html', 'TDS Calculator (Income-tax Act 2025, Section 393) | MADIVA ARTHNITI ADVISORS LLP', 'TDS calculator for common resident payments with thresholds and rates from section 393 of the Income-tax Act, 2025.', 'TDS Calculator', 'Find out whether tax is deductible on a payment and how much, using the section 393 table.', 'TDS Calculator', form, b, js


def p_tdsint():
    form = (f_num('tds', 'Amount of tax (&#8377;)') +
            f_date('ded', 'Date on which tax was deductible') +
            f_date('act', 'Date on which tax was actually deducted', '', 'Leave blank if tax has not been deducted.') +
            f_date('dep', 'Date on which tax was deposited', '', 'Leave blank if not yet deposited; the interest is then taken up to the date below.') +
            f_date('asat', 'Date up to which interest is to be computed', '', 'Used when the tax is not yet deducted or deposited.'))
    js = r"""
function mths(a,b){if(b<=a)return 0;var A=new Date(a),B=new Date(b);var m=(B.getUTCFullYear()-A.getUTCFullYear())*12+(B.getUTCMonth()-A.getUTCMonth());if(B.getUTCDate()>A.getUTCDate())m+=1;return Math.max(m,1)}
TK.init(function(){var $=TK.$;
 var t=TK.num('tds'),dd=TK.dt('ded'),da=TK.dt('act'),dp=TK.dt('dep'),as=TK.dt('asat');
 if(!t||dd===null){TK.out(TK.note('Enter the tax amount and the date on which it was deductible.'));return}
 var end1=da!==null?da:(dp!==null?dp:as);if(end1===null){TK.out(TK.note('Enter the deduction date or the date up to which interest is to be computed.'));return}
 var m1=mths(dd,end1),i1=t*0.01*m1,m2=0,i2=0;
 if(da!==null){var end2=dp!==null?dp:as;if(end2!==null){m2=mths(da,end2);i2=t*0.015*m2}}
 TK.out(TK.rows([['Tax amount',TK.inr(t)],['Months for late deduction (1% a month)',String(m1)],['Interest for late deduction',TK.inr(i1)],['Months for late deposit (1.5% a month)',String(m2)],['Interest for late deposit',TK.inr(i2)],['Total interest',TK.inr(i1+i2),'tot']])+
  TK.note('Each month or part of a month counts as a full month. Interest is simple interest on the amount of tax, and is payable before the statement is filed.')+
  TK.note('The late filing fee for the TDS statement and any penalty are separate and are not included. Where tax has not been deducted at all, interest at 1% a month runs up to the date of deduction and the 1.5% period starts only from deduction.',true));
});"""
    b = basis(['Income-tax Act, 2025, section 398(3)(a): simple interest at 1% for every month or part of a month from the date on which tax was deductible to the date on which it is deducted, and at 1.5% for every month or part of a month from the date of deduction to the date of actual payment. Interest is to be paid before furnishing the statement (section 397(3)(b)).',
               'The corresponding provision for earlier years is section 201(1A) of the Income-tax Act, 1961 (1% and 1.5% a month on the same basis).',
               'Collection of tax at source (TCS) has its own provisions on interest; check the relevant section.',
               'The deposit due date for deducted tax depends on the month and the type of deductor; enter the actual dates from your records.'])
    return 'calc-tds-interest.html', 'TDS Interest Calculator | MADIVA ARTHNITI ADVISORS LLP', 'TDS interest calculator for late deduction (1% a month) and late deposit (1.5% a month) under section 398 of the Income-tax Act, 2025.', 'TDS Interest Calculator', 'Estimate interest on late deduction and late deposit of TDS.', 'TDS Interest Calculator', form, b, js


def p_grat():
    form = (f_sel('typ', 'Type of employee', [('r', 'Regular employee (5 years of continuous service)'), ('f', 'Fixed-term employee (1 year of service under the contract)'), ('d', 'Death or disablement (no minimum service)')]) +
            f_num('basic', 'Basic pay plus dearness allowance per month (&#8377;)', '', 'Last drawn.') +
            f_num('tot', 'Total monthly remuneration (&#8377;)', '', 'Optional. If the other components exceed 50% of total remuneration, the excess is added to wages (50% rule).') +
            f_num('yrs', 'Years of service', '', 'Completed years.') +
            f_num('mon', 'Additional months of service', '0', 'More than 6 months counts as a full year.') +
            hd('Income tax on the gratuity received (optional)') +
            f_sel('cov', 'Employee is covered by', [('a', 'Payment of Gratuity Act / the Code on Social Security'), ('n', 'Not covered by a gratuity statute')]) +
            f_num('act', 'Gratuity actually received (&#8377;)') +
            f_num('avg', 'Average monthly salary of the last ten months (&#8377;)', '', 'Used only for an employee not covered by a statute.') +
            f_num('lim', 'Limit notified by the Central Government (&#8377;)', '', 'Enter the current notified limit. Leave blank if you do not wish to apply a limit.'))
    js = r"""
TK.init(function(){var $=TK.$;
 var typ=$('typ').value,b=TK.num('basic'),t=TK.num('tot'),y=Math.floor(TK.num('yrs')),mo=TK.num('mon');
 if(!b){TK.out(TK.note('Enter the last drawn wages and the length of service.'));return}
 var wages=Math.max(b,0.5*t),yrs=y+(mo>6?1:0);
 var minyrs=typ==='r'?5:(typ==='f'?1:0),eligible=(typ==='d')||(y+mo/12>=minyrs);
 var g=wages*15/26*yrs,CAP=2000000,gc=Math.min(g,CAP);
 var r=[['Wages for gratuity (higher of basic + DA and 50% of remuneration)',TK.inr(wages)],['Years of service counted',String(yrs)],['Formula','wages x 15 / 26 x years'],['Gratuity before ceiling',TK.inr(g)],['Statutory ceiling (&#8377;20 lakh)',TK.inr(CAP),'sub'],['Gratuity payable',eligible?TK.inr(gc):'Not yet eligible','tot']];
 var h=TK.rows(r);
 if(!eligible)h+=TK.note('The minimum service for this type of employee is '+minyrs+' year(s). No gratuity is payable on the service entered unless the employee dies or is disabled.',true);
 var act=TK.num('act');
 if(act){var ex,note;
  if($('cov').value==='a'){ex=Math.min(act,gc);note='Exempt limited to the amount calculated under the statute (Schedule III, Sl. No. 5).'}
  else{var lim=TK.num('lim'),half=TK.num('avg')*0.5*y;ex=Math.min(act,half,lim||Infinity);note='Least of the amount received, the notified limit'+(lim?'':' (not entered)')+' and half a month\'s average salary x completed years (Schedule III, Sl. No. 6).'}
  h+=TK.rows([['Gratuity received',TK.inr(act)],['Exempt from tax (estimate)',TK.inr(ex)],['Taxable gratuity',TK.inr(Math.max(0,act-ex)),'tot']])+TK.note(note)}
 h+=TK.note('Wages, eligibility and the calculation follow the Code on Social Security, 2020 for employees leaving on or after 21 November 2025. Seasonal employees, piece-rated workers and establishments working less than six days a week have special rules not applied here.')
 TK.out(h);
});"""
    b = basis(['Code on Social Security, 2020 (in force from 21 November 2025): gratuity of 15 days of wages for every completed year of service, a month being taken as 26 days; part of a year above six months counts as a full year; wages include basic pay, dearness allowance and retaining allowance, and other components are added to the extent they exceed 50% of total remuneration. Regular employees need five years of continuous service (none on death or disablement); fixed-term employees qualify after one year. The statutory ceiling is &#8377;20 lakh as notified.',
               'The earlier law is the Payment of Gratuity Act, 1972, section 4 (15/26 x last drawn wages x years of service, ceiling &#8377;20 lakh), which applies to employees who left before 21 November 2025.',
               'Income tax: Income-tax Act, 2025, Schedule III, Sl. Nos. 5 and 6. Sl. No. 5 still refers to section 4(2) and (3) of the 1972 Act; confirm the position against any clarification by the CBDT. The limit for employees not covered by a statute is the amount notified by the Central Government; enter the current figure after checking it.',
               'Verification status: the Code provisions were checked against professional publications and the Ministry of Labour FAQs as reported by them, not against the Gazette text in this session. The seven-day rule for seasonal employees is reported by only one source and is not used.'])
    return 'calc-gratuity.html', 'Gratuity Calculator (Code on Social Security) | MADIVA ARTHNITI ADVISORS LLP', 'Gratuity calculator under the Code on Social Security, 2020 with the 15/26 formula, 50% wages rule and income-tax exemption estimate.', 'Gratuity Calculator', 'Work out gratuity payable and the likely tax-exempt part.', 'Gratuity Calculator', form, b, js


def p_dep():
    form = (f_sel('m', 'Method', [('s', 'Straight line method (SLM)'), ('w', 'Written down value method (WDV)')]) +
            f_num('cost', 'Cost of the asset (&#8377;)') +
            f_num('res', 'Residual value (&#8377;)', '0', 'Used for the straight line method.') +
            f_num('life', 'Useful life in years', '', 'Used for the straight line method.') +
            f_num('rate', 'Rate of depreciation for WDV (% a year)', '', 'Enter the rate applicable to your asset block or class; this tool does not suggest a rate.') +
            f_num('yrs', 'Number of years to show', '5'))
    js = r"""
TK.init(function(){var $=TK.$;
 var m=$('m').value,c=TK.num('cost'),rs=Math.min(TK.num('res'),c),life=TK.num('life'),rt=TK.num('rate')/100,n=Math.min(40,Math.max(1,Math.floor(TK.num('yrs'))||5));
 if(!c){TK.out(TK.note('Enter the cost of the asset.'));return}
 if(m==='s'&&!life){TK.out(TK.note('Enter the useful life in years.'));return}
 if(m==='w'&&!rt){TK.out(TK.note('Enter the rate of depreciation.'));return}
 var h='<div class="tk-tw"><table class="tk-t wide"><thead><tr><th>Year</th><th>Opening</th><th>Depreciation</th><th>Closing</th></tr></thead><tbody>',op=c,tot=0;
 for(var i=1;i<=n;i++){var d=m==='s'?Math.min((c-rs)/life,Math.max(0,op-rs)):op*rt;d=Math.min(d,op);tot+=d;h+='<tr><th scope="row">'+i+'</th><td>'+TK.inr(op)+'</td><td>'+TK.inr(d)+'</td><td>'+TK.inr(op-d)+'</td></tr>';op-=d}
 h+='</tbody></table></div>';
 TK.out(TK.rows([['Total depreciation for '+n+' year(s)',TK.inr(tot),'tot'],['Closing value',TK.inr(c-tot)]])+h+TK.note('Full-year depreciation is shown for every year. Part-year depreciation on additions, the half-rate rule for assets used for less than 180 days in the income tax law, and the days-based working under Schedule II of the Companies Act, 2013 are not applied. Enter the rate or useful life applicable to your asset from the relevant law.',true));
});"""
    b = basis(['Arithmetic: SLM depreciation = (cost less residual value) / useful life; WDV depreciation = opening written down value x rate.',
               'Companies Act, 2013, Schedule II prescribes useful lives for accounting depreciation. Income-tax law prescribes block-wise rates and a different method for tax depreciation (section 32 of the Income-tax Act, 1961 and the corresponding provisions of the Income-tax Act, 2025). This tool does not suggest a rate or life; enter the figure that applies to your asset and the law you are following.',
               'Book depreciation and tax depreciation will usually differ; reconcile them for deferred tax and for the tax computation.'])
    return 'calc-depreciation.html', 'Depreciation Calculator (SLM and WDV) | MADIVA ARTHNITI ADVISORS LLP', 'Depreciation calculator with straight line and written down value methods and a year-wise schedule.', 'Depreciation Calculator', 'Year-wise depreciation schedule by straight line or written down value method.', 'Depreciation Calculator', form, b, js


def p_emi():
    form = (f_num('p', 'Loan amount (&#8377;)') + f_num('r', 'Interest rate (% a year)') +
            f_num('n', 'Tenure') + f_sel('u', 'Tenure in', [('y', 'Years'), ('m', 'Months')]))
    js = r"""
TK.init(function(){var $=TK.$;
 var P=TK.num('p'),R=TK.num('r')/1200,N=TK.num('n')*($('u').value==='y'?12:1);N=Math.round(N);
 if(!P||!N){TK.out(TK.note('Enter the loan amount, rate and tenure.'));return}
 var emi=R?P*R*Math.pow(1+R,N)/(Math.pow(1+R,N)-1):P/N,tp=emi*N,ti=tp-P;
 var h='<div class="tk-tw"><table class="tk-t wide"><thead><tr><th>Month</th><th>Interest</th><th>Principal</th><th>Balance</th></tr></thead><tbody>',b=P;
 for(var i=1;i<=Math.min(N,12);i++){var it=b*R,pr=emi-it;b-=pr;h+='<tr><th scope="row">'+i+'</th><td>'+TK.inr(it)+'</td><td>'+TK.inr(pr)+'</td><td>'+TK.inr(Math.max(0,b))+'</td></tr>'}
 h+='</tbody></table></div>';
 TK.out(TK.rows([['Monthly EMI',TK.inr(emi),'tot'],['Total interest',TK.inr(ti)],['Total payment',TK.inr(tp)]])+TK.note('First 12 months of the schedule:')+h+TK.note('EMI = P x r x (1+r)^n / ((1+r)^n - 1), where r is the monthly rate. Processing fees, insurance and changes in a floating rate are not included. The lender statement prevails.'));
});"""
    b = basis(['Standard reducing-balance formula; no statute applies to the arithmetic.',
               'Tax treatment of interest (for example on a housing loan or a business loan) depends on the Act, the regime and the purpose of the loan and is not computed here.'])
    return 'calc-emi.html', 'EMI Calculator | MADIVA ARTHNITI ADVISORS LLP', 'EMI calculator with total interest and a month-wise principal and interest schedule.', 'EMI Calculator', 'Monthly instalment, total interest and the first year of the repayment schedule.', 'EMI Calculator', form, b, js


def p_sal():
    form = (f_num('basic', 'Basic pay per month (&#8377;)') + f_num('da', 'Dearness allowance per month (&#8377;)') +
            f_num('hra', 'House rent allowance per month (&#8377;)') + f_num('oth', 'Other allowances per month (&#8377;)') +
            hd('Deductions') +
            f_num('pfr', 'Employee provident fund rate (% of basic + DA)', '12') +
            f_chk('pfc', 'Restrict provident fund wages to &#8377;15,000 a month') +
            f_num('esir', 'Employee ESI rate (% of gross)', '0.75', 'Applies only while gross wages are within the ESI wage limit of &#8377;21,000 a month.') +
            f_num('pt', 'Professional tax per month (&#8377;)', '', 'Enter as per your state slab. West Bengal slabs are in the State-wise Tax Guide.') +
            f_chk('tax', 'Estimate monthly TDS under the new regime (Tax Year 2026-27, below 60, resident)', True))
    js = ENGINE_JS + r"""
TK.init(function(){var $=TK.$;
 var b=TK.num('basic'),da=TK.num('da'),hra=TK.num('hra'),ot=TK.num('oth'),g=b+da+hra+ot;
 if(!g){TK.out(TK.note('Enter the salary components.'));return}
 var pfw=$('pfc').checked?Math.min(15000,b+da):b+da,pf=pfw*TK.num('pfr')/100,esi=g<=21000?g*TK.num('esir')/100:0,pt=TK.num('pt');
 var tds=0;if($('tax').checked){var inc=Math.max(0,g*12-75000);tds=tcTax(inc,'new',{cat:'Individual',res:'RES',age:'u60'}).total/12}
 var ded=pf+esi+pt+tds,net=g-ded;
 TK.out(TK.rows([['Gross salary per month',TK.inr(g)],['Provident fund (employee)',TK.inr(pf),'sub'],['ESI (employee)',TK.inr(esi),'sub'],['Professional tax',TK.inr(pt),'sub'],['Income tax (estimated TDS)',TK.inr(tds),'sub'],['Total deductions',TK.inr(ded)],['Net take-home per month',TK.inr(net),'tot'],['Net take-home per year',TK.inr(net*12)]])+
  TK.note('The income tax figure is an estimate on the gross salary only, after the standard deduction of &#8377;75,000, with no other income or deductions, and uses the slabs and rebate of the Income Tax Calculator on the home page. Actual TDS on salary depends on the regime chosen and the declarations given to the employer.',true)+
  TK.note('Provident fund wage ceiling and ESI wage limit, and the PF and ESI rates, are editable and should be confirmed with the current rules. The employer contribution is not shown because it is not deducted from the employee.'));
});"""
    b = basis(['Income-tax Act, 2025, section 392 (TDS on salary) and the slab rates of the new regime used in the home page calculator for Tax Year 2026-27; standard deduction of &#8377;75,000 under the new regime.',
               'Provident fund: employee contribution at the rate entered, on basic pay plus dearness allowance, with an optional cap on wages. ESI: employee contribution on gross wages within the ESI wage limit.',
               'Professional tax is a state levy and is entered by you.',
               'This is a payroll estimate and not a payslip.'])
    return 'calc-salary.html', 'Salary Calculator (Gross to Net) | MADIVA ARTHNITI ADVISORS LLP', 'Gross to net salary calculator with provident fund, ESI, professional tax and estimated income tax.', 'Salary Calculator', 'Estimate monthly take-home pay from the salary components.', 'Salary Calculator', form, b, js


ENGINE_JS = ''  # filled in build_pages from taxcalc


# ------------------------------------------------------------------ director guide

def director_body(hero, cta):
    rows = [
        ('Director Identification Number (DIN)', 'Companies Act, 2013, sections 152(3), 153, 154, 155', 'Every director must hold a DIN, and a person cannot hold more than one. Quote the DIN in every return, form and filing.'),
        ('Consent to act and appointment', 'Section 152; Rule 8 and Rule 9, Companies (Appointment and Qualification of Directors) Rules, 2014 (Form DIR-2 consent; Form DIR-12 filing)', 'Written consent before appointment, and notice of appointment to the Registrar through Form DIR-12 within 30 days under section 170(2).'),
        ('Declaration of non-disqualification', 'Section 152(5); Form DIR-8', 'Director gives the declaration before appointment that he or she is not disqualified under section 164.'),
        ('Resident director', 'Section 149(3)', 'At least one director must have stayed in India for not less than 182 days in the financial year.'),
        ('Disclosure of interest', 'Section 184; Rule 9, Companies (Meetings of Board and its Powers) Rules, 2014; Form MBP-1', 'Disclosure at the first board meeting of each financial year and when the interest changes. Keep it in the register of contracts.'),
        ('Limit on directorships', 'Section 165', 'A person cannot be a director in more than twenty companies, and not more than ten of them public companies; the section also provides for a lower limit for certain cases.'),
        ('Disqualification', 'Section 164(2)', 'A director of a company that has not filed financial statements or annual returns for three continuous financial years, or has failed to repay deposits or interest, can be disqualified from being a director. Check the filing history of every company where you serve.'),
        ('Resignation', 'Section 168; Form DIR-11 (optional by the director); Form DIR-12 by the company', 'Notice of resignation to the company; the company files DIR-12 within 30 days. The resigning director may also file DIR-11.'),
        ('Director KYC', 'Rule 12A, Companies (Appointment and Qualification of Directors) Rules, 2014; Form DIR-3 KYC or DIR-3 KYC Web', 'A person holding a DIN must furnish KYC details to the MCA. Check the current frequency and last date on the official portal; DIN can be deactivated for default.'),
        ('Board meetings and attendance', 'Section 173', 'At least four board meetings a year, with a gap of not more than 120 days between two meetings. Keep the attendance and minutes.'),
        ('Director report and responsibility statement', 'Section 134', 'The board report includes a directors\' responsibility statement; directors sign the financial statements under section 134.'),
        ('Designated partners of an LLP', 'LLP Act, 2008, sections 7 and 8', 'An LLP needs at least two designated partners, at least one resident in India. Details of changes are filed in the LLP forms.')]
    t = ''.join('<tr><td>' + a + '</td><td>' + b + '</td><td>' + c + '</td></tr>' for a, b, c in rows)
    return (hero('Director Compliance Guide', 'Provisions that apply to a director of an Indian company or a designated partner of an LLP, with the forms involved.',
                 '<a href="tools.html">Tools</a> / Director Compliance Guide', 'about') +
            '<main id="main"><section class="sec tk-sec"><div class="wrap tk-guide"><p>This guide lists the main continuing obligations of a director. It states the provisions and the forms, not due dates, because dates, fees and form versions change by notification. Check the current position on the <a href="https://www.mca.gov.in/" target="_blank" rel="noopener noreferrer">MCA portal</a> and see our <a href="master-compliance-calendar.html#dept=MCA">Company Compliance Calendar</a> for dates marked as verified or pending verification.</p>'
            '<div class="tk-tw"><table><thead><tr><th>Obligation</th><th>Provision and form</th><th>What to do</th></tr></thead><tbody>' + t + '</tbody></table></div>'
            '<p class="tk-n">Related: <a href="insight-annual-roc-filings.html">Annual ROC filings</a>, <a href="corporate-governance-compliance.html">Corporate governance and compliance</a>. ' + DISC + '</p></div></section>' + cta() + '</main>')


# ------------------------------------------------------------------ navigation

def _ic(p):
    return '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">' + p + '</svg>'


IC = {
    'calc': '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M12 12h2M16 12h0M8 16h2M12 16h2M16 16h0"/>',
    'scale': '<path d="M12 3v18M5 21h14M5 7h14M7 7l-3 7a3 3 0 0 0 6 0zM17 7l-3 7a3 3 0 0 0 6 0z"/>',
    'home': '<path d="M3 11l9-8 9 8M5 10v10h14V10"/>',
    'chart': '<path d="M4 20V4M4 20h16M8 16l4-5 3 3 5-7"/>',
    'cal': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    'pct': '<path d="M19 5L5 19"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/>',
    'doc': '<path d="M6 3h9l4 4v14H6zM14 3v5h5M9 13h6M9 17h6"/>',
    'sync': '<path d="M20 11a8 8 0 0 0-14-4M4 4v4h4M4 13a8 8 0 0 0 14 4M20 20v-4h-4"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
    'book': '<path d="M4 5a2 2 0 0 1 2-2h12v16H6a2 2 0 0 0-2 2zM4 21V5M8 7h6"/>',
    'build': '<path d="M3 21h18M5 21V8l7-4 7 4v13M9 21v-6h6v6"/>',
    'down': '<path d="M12 3v14M6 11l6 6 6-6M4 21h16"/>',
    'cash': '<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="3"/>',
    'tool': '<path d="M14 7a4 4 0 0 0 5 5l-9 9a2 2 0 0 1-3-3zM14 7l3-3"/>',
}

GROUPS = [
    ('Income Tax', 'it', 'calc', 'Tax calculators', [
        ('Income Tax Calculator', '#tc-panel', 'calc', 'Slabs, rebate and cess, both regimes', 'tc'),
        ('Normal &amp; Advance Tax Suite', 'tax-suite.html', 'chart', 'Computation, advance tax, Excel, PDF', ''),
        ('Old vs New Tax Regime', '#tc-panel', 'scale', 'Compare both regimes side by side', 'tc'),
        ('HRA Calculator', 'calc-hra.html', 'home', 'Rule 279 exemption', ''),
        ('Capital Gains Calculator', 'calc-capital-gains.html', 'chart', 'Sections 197 and 198', ''),
        ('Advance Tax Calculator', 'calc-advance-tax.html', 'cal', 'Instalments and interest', '')]),
    ('GST Tools', 'gst', 'pct', 'GST Utility Centre', [
        ('HSN / SAC Search', 'gst-hsn-search.html', 'doc', 'Chapters, headings, official search', ''),
        ('GST Rate Finder', 'gst-rate-finder.html', 'pct', 'Rate by invoice date', ''),
        ('GSTIN Verification', 'gstin-verification.html', 'scale', 'Format, checksum, official status', ''),
        ('PAN-Based GSTIN Search', 'pan-gstin-search.html', 'tool', 'Find GSTINs for a PAN officially', ''),
        ('GST Invoice Generator', 'gst-invoice-generator.html', 'doc', 'Invoice, notes, challan', ''),
        ('GST Calculators', 'gst-calculators.html', 'calc', 'Rules 37, 42, 43 and more', ''),
        ('GST Reconciliation', 'gst-reconciliation-tools.html', 'sync', 'GSTR-1, 2B, ITC, HSN', ''),
        ('GST Return Workings', 'gst-return-workings.html', 'chart', 'GSTR-1, 3B workings, Excel and PDF', ''),
        ('GST Compliance Calendar', 'master-compliance-calendar.html#dept=GST', 'cal', 'Returns and due dates', ''),
        ('GST Acts &amp; Notifications', 'gst-acts-notifications.html', 'chart', 'Law, forms, sources', '')]),
    ('TDS &amp; TCS', 'tds', 'doc', 'TDS and TCS tools', [
        ('TDS &amp; TCS Suite', 'tds-tcs-suite.html', 'chart', 'Master, computation, registers, Excel, PDF', ''),
        ('TDS Calculator', 'calc-tds.html', 'calc', 'Section 393 table', ''),
        ('TDS Interest Calculator', 'calc-tds-interest.html', 'clock', 'Late deduction and deposit', ''),
        ('TDS Due Date Calendar', 'master-compliance-calendar.html#dept=TDS', 'cal', 'Returns and payments', ''),
        ('TDS Return Utilities', 'tds.html#official', 'down', 'TRACES and official utilities', '')]),
    ('MCA &amp; ROC', 'mca', 'build', 'MCA and ROC tools', [
        ('Company Compliance Calendar', 'master-compliance-calendar.html#dept=MCA', 'cal', 'ROC and MCA dates', ''),
        ('LLP Compliance Calendar', 'master-compliance-calendar.html#dept=LLP', 'cal', 'LLP forms and dates', ''),
        ('ROC Filing Guide', 'insight-annual-roc-filings.html', 'book', 'Annual filings at a glance', ''),
        ('Director Compliance Guide', 'director-compliance-guide.html', 'user', 'DIN, KYC, disclosures', '')]),
    ('Accounting Tools', 'acc', 'cash', 'Accounting tools', [
        ('Payroll &amp; HR Tools', 'accounting-tools.html', 'cash', 'Salary slip, rent receipt, F&amp;F, CTC', ''),
        ('Payroll Compliance', 'payroll-compliance-tools.html', 'user', 'Employees, PF/ESI, salary TDS, Form 16 tracker', ''),
        ('Gratuity Calculator', 'calc-gratuity.html', 'cash', 'Code on Social Security', ''),
        ('Depreciation Calculator', 'calc-depreciation.html', 'chart', 'SLM and WDV schedule', ''),
        ('EMI Calculator', 'calc-emi.html', 'calc', 'Instalment and schedule', ''),
        ('Salary Calculator', 'calc-salary.html', 'user', 'Gross to net', '')]),
]

NAV_CSS = r"""
.mt-wrap{margin:22px auto 0;max-width:1040px}
.mt-lab{margin:0 0 10px;text-align:center;color:#C6A15B;font:700 12px/1 Arial,sans-serif;letter-spacing:.22em;text-transform:uppercase}
.mt-bar{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;justify-content:center;gap:10px}
.mt-g{position:relative;margin:0;padding:0}
.mt-btn{display:flex;align-items:center;gap:9px;background:linear-gradient(145deg,#E8D49E,#B8892B);color:#0A1830;border:1px solid #DDB760;border-radius:12px;padding:12px 16px;font:700 15px/1.2 Arial,Helvetica,sans-serif;cursor:pointer;box-shadow:0 3px 10px rgba(0,0,0,.25);transition:filter .2s,transform .2s,box-shadow .2s}
.mt-btn:hover,.mt-g.open>.mt-btn{filter:brightness(1.07);box-shadow:0 6px 16px rgba(0,0,0,.35)}
.mt-btn:focus-visible{outline:2px solid #FFFDF8;outline-offset:2px}
.mt-btn svg{width:20px;height:20px;flex:0 0 auto}
.mt-btn .mt-ch{width:14px;height:14px;transition:transform .25s}
.mt-g.open .mt-ch{transform:rotate(180deg)}
.mt-menu{list-style:none;margin:0;padding:8px;position:absolute;top:calc(100% + 8px);left:0;width:300px;max-width:calc(100vw - 24px);box-sizing:border-box;background:#FFFDF8;border:1px solid #B8892B;border-radius:12px;box-shadow:0 18px 40px rgba(0,0,0,.4);z-index:60;opacity:0;visibility:hidden;transform:translateY(-6px);transition:opacity .22s ease,transform .22s ease,visibility 0s linear .22s}
.mt-g.open>.mt-menu{opacity:1;visibility:visible;transform:none;transition:opacity .22s ease,transform .22s ease,visibility 0s}
.mt-g.al-r>.mt-menu{left:auto;right:0}
.mt-menu li{margin:0}
.mt-menu a{display:flex;align-items:center;gap:11px;padding:10px 11px;border-radius:8px;text-decoration:none;color:#0A1830}
.mt-menu a:hover,.mt-menu a:focus-visible{background:#F3E6BF;outline:0}
.mt-ii{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(145deg,#E3CB92,#B8892B);color:#0A1830;flex:0 0 auto}
.mt-ii svg{width:17px;height:17px}
.mt-menu b{display:block;font:700 14.5px/1.25 Arial,Helvetica,sans-serif}
.mt-menu em{display:block;font-style:normal;font:12.5px/1.3 Arial,Helvetica,sans-serif;color:#5b6472}
.tc-bar[hidden]{display:none!important}
@media(max-width:760px){.mt-bar{flex-direction:column;gap:8px}.mt-g{width:100%}.mt-btn{width:100%;justify-content:flex-start}.mt-btn .mt-ch{margin-left:auto}
.mt-menu{position:static;width:100%;max-width:none;max-height:0;overflow:hidden;padding:0 8px;border-width:0;box-shadow:none;margin-top:0;transform:none;transition:max-height .3s ease,opacity .25s ease,padding .3s ease,visibility 0s linear .3s}
.mt-g.open>.mt-menu{max-height:560px;padding:8px;margin-top:6px;border-width:1px;transition:max-height .3s ease,opacity .25s ease,padding .3s ease,visibility 0s}}
@media(prefers-reduced-motion:reduce){.mt-btn,.mt-menu,.mt-ch{transition:none!important}}
"""

NAV_JS = r"""
(function(){var root=document.getElementById('mt-nav');if(!root)return;
var gs=[].slice.call(root.querySelectorAll('.mt-g')),hov=window.matchMedia('(hover:hover) and (min-width:761px)'),tm=null;
function btn(g){return g.querySelector('.mt-btn')}
function shut(g){g.classList.remove('open','al-r');g._pin=false;btn(g).setAttribute('aria-expanded','false')}
function shutAll(except){gs.forEach(function(g){if(g!==except)shut(g)})}
function place(g){g.classList.remove('al-r');var m=g.querySelector('.mt-menu'),r=m.getBoundingClientRect();if(window.innerWidth>760&&r.right>window.innerWidth-10)g.classList.add('al-r')}
function open(g,pin){shutAll(g);g.classList.add('open');g._pin=!!pin;btn(g).setAttribute('aria-expanded','true');place(g)}
gs.forEach(function(g){var b=btn(g),m=g.querySelector('.mt-menu'),links=function(){return [].slice.call(m.querySelectorAll('a'))};
 b.addEventListener('click',function(){if(g.classList.contains('open')&&(g._pin||!hov.matches)){shut(g)}else open(g,true)});
 b.addEventListener('keydown',function(e){if(e.key==='ArrowDown'){e.preventDefault();open(g,true);var l=links();if(l[0])l[0].focus()}});
 m.addEventListener('keydown',function(e){var l=links(),i=l.indexOf(document.activeElement);
  if(e.key==='ArrowDown'){e.preventDefault();l[(i+1)%l.length].focus()}
  else if(e.key==='ArrowUp'){e.preventDefault();(i<=0?l[l.length-1]:l[i-1]).focus()}
  else if(e.key==='Home'){e.preventDefault();l[0].focus()}
  else if(e.key==='End'){e.preventDefault();l[l.length-1].focus()}});
 g.addEventListener('mouseenter',function(){if(!hov.matches)return;clearTimeout(tm);if(!g.classList.contains('open'))open(g,false)});
 g.addEventListener('mouseleave',function(){if(!hov.matches||g._pin)return;tm=setTimeout(function(){if(!g._pin)shut(g)},180)});
});
document.addEventListener('keydown',function(e){if(e.key!=='Escape')return;var o=gs.filter(function(g){return g.classList.contains('open')})[0];if(!o)return;var f=root.contains(document.activeElement);shutAll();if(f)btn(o).focus()});
document.addEventListener('click',function(e){if(!root.contains(e.target))shutAll()});
root.addEventListener('focusout',function(){setTimeout(function(){if(!root.contains(document.activeElement)&&!gs.some(function(g){return g._pin}))shutAll()},0)});
window.addEventListener('resize',function(){gs.forEach(function(g){if(g.classList.contains('open'))place(g)})});
root.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-tc]');if(!a)return;e.preventDefault();shutAll();
 var p=document.getElementById('tc-panel'),o=document.getElementById('tc-open');if(!p||!o)return;if(p.hidden)o.click();
 setTimeout(function(){p.scrollIntoView({behavior:window.matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'});var f=p.querySelector('input,select,button');if(f)try{f.focus({preventScroll:true})}catch(x){}},60)});
})();
"""


def nav_html():
    out = ['<div class="mt-wrap" id="mt-nav"><p class="mt-lab">Professional Tools</p><ul class="mt-bar">']
    for gi, (label, key, icon, aria, items) in enumerate(GROUPS):
        mid = 'mt-m-' + key
        out.append('<li class="mt-g"><button type="button" class="mt-btn" id="mt-b-' + key + '" aria-expanded="false" aria-haspopup="true" aria-controls="' + mid + '">' +
                   _ic(IC[icon]) + '<span>' + label + '</span>' + '<svg class="mt-ch" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg></button>')
        out.append('<ul class="mt-menu" id="' + mid + '" aria-label="' + aria + '">')
        for (t, href, ic, desc, act) in items:
            out.append('<li><a href="' + href + '"' + (' data-tc="1"' if act else '') + '><span class="mt-ii">' + _ic(IC[ic]) + '</span><span><b>' + t + '</b><em>' + desc + '</em></span></a></li>')
        out.append('</ul></li>')
    out.append('</ul></div><style>' + NAV_CSS + '</style><script>' + NAV_JS + '</script>')
    return ''.join(out)


# ------------------------------------------------------------------ build

def build_pages(page, hero, cta, OUT):
    global ENGINE_JS
    import taxcalc
    ENGINE_JS = taxcalc.JS_ENGINE + '\n'
    os.makedirs(os.path.join(OUT, 'assets'), exist_ok=True)
    open(os.path.join(OUT, 'assets', 'toolkit.css'), 'w', encoding='utf-8').write(CSS)
    open(os.path.join(OUT, 'assets', 'toolkit.js'), 'w', encoding='utf-8').write(LIB)
    for fn in (p_hra, p_cg, p_adv, p_late, p_gint, p_tds, p_tdsint, p_grat, p_dep, p_emi, p_sal):
        f, title, desc, h1, intro, crumb, form, b, js = fn()
        body = calc_body(hero, cta, h1, intro, crumb, form, b, js)
        page(f, title, desc, f, body, HEAD)
    page('director-compliance-guide.html', 'Director Compliance Guide | MADIVA ARTHNITI ADVISORS LLP',
         'Continuing compliance obligations of a company director or LLP designated partner in India, with the provisions and forms involved.',
         'director-compliance-guide.html', director_body(hero, cta), HEAD)
