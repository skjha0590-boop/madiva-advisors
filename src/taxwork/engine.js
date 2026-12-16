/* MADIVA Normal & Advance Tax engine. UMD -> window.MTAX. Year-specific rule sets; nothing outside the loaded years is computed. */
(function(root,f){if(typeof module==='object'&&module.exports)module.exports=f();else root.MTAX=f()})(this,function(){
var SRC_ACT='Income-tax Act, 2025 (print of 25/08/2026, as amended by Act No. 4 of 2026) - supplied statute';
var SRC_SEC='Secondary source (commentary on Finance Act 2026) - OFFICIAL CHECK PENDING';
/* ---- year-specific rule sets ---- */
var RULES={
'2026-27':{label:'Tax Year 2026-27 (FY 2026-27)',act:'ACT2025',effective:'2026-04-01',ay:'n/a (Tax Year term)',
 refs:{newSlab:'s.202(1)',rebate:'s.156',advance:'ss.403-410',intAdv:'s.424',intDef:'s.425',intRet:'s.423',feeRet:'s.428',ltcg:'s.197 / s.198',stcg:'s.196',pres:'s.58(2)',exemptSr:'s.403(3)',min:'s.404',inst:'s.408'},
 newSlabs:[[400000,0],[800000,.05],[1200000,.10],[1600000,.15],[2000000,.20],[2400000,.25],[Infinity,.30]],
 oldSlabs:{u60:[[250000,0],[500000,.05],[1000000,.20],[Infinity,.30]],s60:[[300000,0],[500000,.05],[1000000,.20],[Infinity,.30]],s80:[[500000,0],[1000000,.20],[Infinity,.30]]},
 exemptLimit:{new:400000,old:{u60:250000,s60:300000,s80:500000}},
 rebate:{newLimit:1200000,newMax:60000,oldLimit:500000,oldMax:12500},
 std:{new:75000,old:50000},
 sr:{ltcg:.125,ltcgEquityExempt:125000,stcgEquity:.20,win:.30,vda:.30},
 surInd:[[5000000,.10],[10000000,.15],[20000000,.25],[50000000,'X']],/* X: 37% old regime, 25% new */
 surCapSpecial:.15,cess:.04,firmRate:.30,firmSur:[[10000000,.12]],
 comp:{N25:{rate:.25,sur:[[10000000,.07],[100000000,.12]]},N30:{rate:.30,sur:[[10000000,.07],[100000000,.12]]},C22:{rate:.22,flat:.10},C15:{rate:.15,flat:.10}},
 adv:{min:10000,pct:[.15,.45,.75,1],due:['06-15','09-15','12-15','03-15'],rate:[.03,.03,.03,.01],safe:{i1:.12,i2:.36},ninety:.90,fee:{small:1000,other:5000,limit:500000}},
 status:{statute:'Procedure, rebate, special-rate and interest sections: VERIFIED from supplied Act 2025 text.',rates:'Old-regime slabs, surcharge, cess, company/firm rates: '+SRC_SEC+'. s.202 slabs and s.156 rebate are in the supplied Act.'}},
'2025-26':{label:'FY 2025-26 / AY 2026-27 (Income-tax Act, 1961)',act:'ACT1961',effective:'2025-04-01',ay:'2026-27',
 refs:{newSlab:'s.115BAC(1A)',rebate:'s.87A',advance:'ss.207-211',intAdv:'s.234B',intDef:'s.234C',intRet:'s.234A',feeRet:'s.234F',ltcg:'s.112 / s.112A',stcg:'s.111A',pres:'ss.44AD / 44ADA',exemptSr:'s.207',min:'s.208',inst:'s.211'},
 newSlabs:[[400000,0],[800000,.05],[1200000,.10],[1600000,.15],[2000000,.20],[2400000,.25],[Infinity,.30]],
 oldSlabs:{u60:[[250000,0],[500000,.05],[1000000,.20],[Infinity,.30]],s60:[[300000,0],[500000,.05],[1000000,.20],[Infinity,.30]],s80:[[500000,0],[1000000,.20],[Infinity,.30]]},
 exemptLimit:{new:400000,old:{u60:250000,s60:300000,s80:500000}},
 rebate:{newLimit:1200000,newMax:60000,oldLimit:500000,oldMax:12500},std:{new:75000,old:50000},
 sr:{ltcg:.125,ltcgEquityExempt:125000,stcgEquity:.20,win:.30,vda:.30},
 surInd:[[5000000,.10],[10000000,.15],[20000000,.25],[50000000,'X']],surCapSpecial:.15,cess:.04,firmRate:.30,firmSur:[[10000000,.12]],
 comp:{N25:{rate:.25,sur:[[10000000,.07],[100000000,.12]]},N30:{rate:.30,sur:[[10000000,.07],[100000000,.12]]},C22:{rate:.22,flat:.10},C15:{rate:.15,flat:.10}},
 adv:{min:10000,pct:[.15,.45,.75,1],due:['06-15','09-15','12-15','03-15'],rate:[.03,.03,.03,.01],safe:{i1:.12,i2:.36},ninety:.90,fee:{small:1000,other:5000,limit:500000}},
 status:{statute:'1961-Act section numbers shown; the supplied statute print covers the 2025 Act only, so 1961-Act provisions are NOT verified from the supplied source.',rates:'Slabs/rebate as published on the Income Tax Department slab page (already used in the MADIVA calculator); surcharge/cess/company rates: '+SRC_SEC+'.'}}
};
function R(ty){var r=RULES[ty];if(!r)throw new Error('Tax year '+ty+' rules are not loaded. Only '+Object.keys(RULES).join(', ')+' are available.');return r}
function n(x){x=Number(x);return isFinite(x)?x:0}
function r10(x){return Math.round(x/10)*10}
function slabTax(inc,slabs){var t=0,prev=0;for(var i=0;i<slabs.length;i++){var ub=slabs[i][0],r=slabs[i][1];if(inc>prev)t+=(Math.min(inc,ub)-prev)*r;prev=ub;if(inc<=ub)break}return t}
function slabsFor(ru,i){if(i.cat==='COMP'||i.cat==='FIRM'||i.cat==='LLP')return null;if(i.regime==='new')return ru.newSlabs;
 var ok=i.cat==='IND'&&i.res==='RES';return ok&&i.age==='s80'?ru.oldSlabs.s80:ok&&i.age==='s60'?ru.oldSlabs.s60:ru.oldSlabs.u60}
function exemptOf(ru,i){if(i.regime==='new')return ru.exemptLimit.new;var ok=i.cat==='IND'&&i.res==='RES';return ok?ru.exemptLimit.old[i.age||'u60']:ru.exemptLimit.old.u60}
/* ---- income heads ---- */
function heads(i,ru){var o={},nr=i.regime==='new',ind=(i.cat==='IND');
 var s=i.salary||{};o.salGross=n(s.gross);var stdMax=nr?ru.std.new:ru.std.old;o.std=o.salGross>0&&ind?Math.min(o.salGross,stdMax):0;
 o.salExempt=nr?0:Math.min(n(s.exempt),o.salGross);o.ptax=nr?0:Math.min(n(s.ptax),Math.max(0,o.salGross-o.salExempt-o.std));
 o.salary=Math.max(0,o.salGross-o.salExempt-o.std-o.ptax);
 var h=i.hp||{};var nav=Math.max(0,n(h.rent)-n(h.muni));
 if(h.selfOcc){o.hp=nr?0:-Math.min(n(h.interest),200000)}else{var sd=nav*.30;o.hp=nav-sd-n(h.interest)}
 o.hpLoss=o.hp<0;o.business=n(i.business);var c=i.cg||{};
 o.stcg111a=n(c.stcgEquity);o.stcgOther=n(c.stcgOther);o.ltcgEq=n(c.ltcgEquity);o.ltcgOther=n(c.ltcgOther);
 var ot=i.other||{};o.interest=n(ot.interest);o.dividend=n(ot.dividend);o.other=n(ot.other);o.win=n(ot.winnings);o.vda=n(ot.vda);return o}
/* tax on a given normal TI + specials, returning components BEFORE surcharge cap logic */
function core(i,ru,normTI,sp,hd,totalTI){var slabs=slabsFor(ru,i),k={};var div=Math.min(hd.dividend,normTI);
 if(slabs){k.tNormExDiv=slabTax(normTI-div,slabs);k.tDiv=slabTax(normTI,slabs)-k.tNormExDiv}
 else{var rate=i.cat==='COMP'?ru.comp[i.compType||'N25'].rate:ru.firmRate;k.tNormExDiv=normTI*rate;k.tDiv=0}
 var eqEx=ru.sr.ltcgEquityExempt;k.tStcg=sp.stcg111a*ru.sr.stcgEquity;
 k.tLtcgEq=Math.max(0,sp.ltcgEq-eqEx)*ru.sr.ltcg;k.tLtcgOt=sp.ltcgOther*ru.sr.ltcg;k.tWin=sp.win*ru.sr.win;k.tVda=sp.vda*ru.sr.vda;return k}
function surRateFor(i,ru,TI){var reg=i.regime;
 if(i.cat==='IND'||i.cat==='HUF'){var cur=0,T=0,prev=0,idx=-1;for(var z=0;z<ru.surInd.length;z++){var th=ru.surInd[z][0],rt=ru.surInd[z][1];if(rt==='X')rt=reg==='new'?.25:.37;if(TI>th){idx=z;T=th;prev=cur;cur=rt}}return {r:cur,T:T,prevR:prev}}
 if(i.cat==='FIRM'||i.cat==='LLP'){return TI>ru.firmSur[0][0]?{r:ru.firmSur[0][1],T:ru.firmSur[0][0],prevR:0}:{r:0,T:0,prevR:0}}
 var c=ru.comp[i.compType||'N25'];if(c.flat!==undefined)return {r:c.flat,T:0,prevR:0,flat:true};
 var cur2=0,T2=0,p2=0;for(var q=0;q<c.sur.length;q++){if(TI>c.sur[q][0]){T2=c.sur[q][0];p2=cur2;cur2=c.sur[q][1]}}return {r:cur2,T:T2,prevR:p2}}
function surOn(i,ru,k,r,capSpecial){var capR=capSpecial?Math.min(r,ru.surCapSpecial):r;
 return r*(k.tNormExDiv+k.tWin+k.tVda)+capR*(k.tDiv+k.tStcg+k.tLtcgEq+k.tLtcgOt)}
/* main: normal tax computation */
function compute(i,opt){opt=opt||{};var ru=R(i.ty),hd=heads(i,ru),nr=i.regime==='new',out={ty:i.ty,regime:i.regime,cat:i.cat,notes:[],refs:ru.refs,heads:hd,act:ru.act};
 var indLike=(i.cat==='IND'||i.cat==='HUF'||i.cat==='AOP');
 if(i.cat==='COMP'&&nr)out.notes.push('Regime selection is not applicable to companies; company rate option is used.');
 var normalBase=hd.salary+hd.hp+hd.business+hd.interest+hd.dividend+hd.other+hd.stcgOther;
 /* special-rate pools */
 var sp={stcg111a:hd.stcg111a,ltcgEq:hd.ltcgEq,ltcgOther:hd.ltcgOther,win:hd.win,vda:hd.vda};
 out.sourceGti=normalBase+sp.stcg111a+sp.ltcgEq+sp.ltcgOther+sp.win+sp.vda;
 /* loss set-off: negative normal pool (business/HP) is set off within normal heads; HP loss not set off in new regime (s.202(2)(b)(ii)) */
 if(nr&&hd.hp<0){normalBase-=hd.hp;out.notes.push('House property loss is not set off against other heads under the new regime (s.202(2)(b)(ii)).')}
 if(!nr&&hd.hp<-200000){normalBase+=-200000-hd.hp}
 if(normalBase<0){out.notes.push('Net loss under normal heads: set off against special-rate incomes is not modelled; carry-forward not computed.');normalBase=0}
 /* Chapter VI-A */
 var d=i.ded||{},dd={};
 if(nr){dd.c80ccd2=Math.min(n(d.c80ccd2),normalBase);dd.total=dd.c80ccd2;if(n(d.c80c)+n(d.c80d)+n(d.c80e)+n(d.c80g)+n(d.c80tta)+n(d.c80ccd1b)>0)out.notes.push('Chapter VI-A deductions other than employer NPS contribution are not allowed under the new regime (s.202(2)); ignored.')}
 else if(i.cat==='IND'||i.cat==='HUF'){dd.c80c=Math.min(n(d.c80c),150000);dd.c80ccd1b=Math.min(n(d.c80ccd1b),50000);dd.c80ccd2=n(d.c80ccd2);dd.c80d=n(d.c80d);dd.c80e=n(d.c80e);dd.c80g=n(d.c80g);
  var capT=(i.age!=='u60'&&i.cat==='IND'&&i.res==='RES')?50000:10000;dd.c80tta=Math.min(n(d.c80tta),capT,hd.interest);dd.other=n(d.other);
  dd.total=Math.min(dd.c80c+dd.c80ccd1b+dd.c80ccd2+dd.c80d+dd.c80e+dd.c80g+dd.c80tta+dd.other,normalBase);out.notes.push('80C/80CCD(1B)/80TTA caps applied; 80D/80E/80G/other taken as entered (limits to be confirmed by user).')}
 else{dd.total=Math.min(n(d.other),normalBase)}
 out.ded=dd;var normTI=normalBase-dd.total;
 /* basic exemption set-off against special CG for resident ind/HUF */
 var spAdj=0;if((i.cat==='IND'||i.cat==='HUF')&&i.res==='RES'){var ex=exemptOf(ru,i);if(normTI<ex){var sh=ex-normTI;var sOrder=['stcg111a','ltcgEq','ltcgOther'];for(var z=0;z<sOrder.length&&sh>0;z++){var u=Math.min(sp[sOrder[z]],sh);sp[sOrder[z]]-=u;sh-=u;spAdj+=u}}}
 if(spAdj)out.notes.push('Special-rate capital gains reduced by '+spAdj+' (shortfall of normal income below basic exemption: '+ru.refs.ltcg+' / '+ru.refs.stcg+').');
 var TI=r10(normTI+sp.stcg111a+sp.ltcgEq+sp.ltcgOther+sp.win+sp.vda+spAdj*0);
 /* spAdj reduces taxable CG but income remains; total income includes full CG */
 var TIfull=r10(normTI+hd.stcg111a+hd.ltcgEq+hd.ltcgOther+hd.win+hd.vda);TI=TIfull;
 out.normTI=normTI;out.specials=sp;out.totalIncome=TIfull;
 var k=core(i,ru,r10(normTI),sp,hd,TIfull);out.comp=k;
 var taxNormalPart=k.tNormExDiv+k.tDiv,specialTax=k.tStcg+k.tLtcgEq+k.tLtcgOt+k.tWin+k.tVda;out.taxBeforeRebate=taxNormalPart+specialTax;
 /* rebate: resident individual, normal-rate tax only (s.156; s.198(7)) */
 var rebate=0,rn='';if(i.cat==='IND'&&i.res==='RES'){var rb=ru.rebate;
  if(nr){if(TIfull<=rb.newLimit)rebate=Math.min(taxNormalPart,rb.newMax);else if(taxNormalPart>TIfull-rb.newLimit){rebate=taxNormalPart-(TIfull-rb.newLimit);rn='Marginal relief on rebate ('+ru.refs.rebate+'(2)(b))'}}
  else if(TIfull<=rb.oldLimit)rebate=Math.min(taxNormalPart,rb.oldMax)}
 out.rebate=rebate;out.rebateNote=rn;if(rebate&&specialTax>0)out.notes.push('Rebate applied against normal-rate tax only; confirm treatment for special-rate incomes.');
 var kk=JSON.parse(JSON.stringify(k));var red=rebate;var a=Math.min(red,kk.tNormExDiv);kk.tNormExDiv-=a;red-=a;var b=Math.min(red,kk.tDiv);kk.tDiv-=b;
 var after=kk.tNormExDiv+kk.tDiv+specialTax;out.taxAfterRebate=after;
 /* surcharge with marginal relief */
 var sr=surRateFor(i,ru,TIfull),capSp=(i.cat==='IND'||i.cat==='HUF'),sur=0,mr=0;
 if(sr.r>0){sur=surOn(i,ru,kk,sr.r,capSp);
  if(!sr.flat&&sr.T>0&&TIfull>sr.T){/* tax at threshold T with prevR */
   var shift=TIfull-sr.T;var nTI2=Math.max(0,r10(normTI)-shift);var sp2=JSON.parse(JSON.stringify(sp));var k2=core(i,ru,nTI2,sp2,{dividend:Math.min(hd.dividend,nTI2)},sr.T);
   var rb2=0;if(i.cat==='IND'&&i.res==='RES'){var rr=ru.rebate;var tn2=k2.tNormExDiv+k2.tDiv;if(nr){if(sr.T<=rr.newLimit)rb2=Math.min(tn2,rr.newMax)}else if(sr.T<=rr.oldLimit)rb2=Math.min(tn2,rr.oldMax)}
   var t2=k2.tNormExDiv+k2.tDiv+k2.tStcg+k2.tLtcgEq+k2.tLtcgOt+k2.tWin+k2.tVda-rb2;var s2=sr.prevR>0?surOn(i,ru,k2,sr.prevR,capSp):0;var lim=t2+s2+shift;
   if(after+sur>lim){mr=after+sur-lim;sur=lim-after}}}
 out.surRate=sr.r;out.surcharge=sur;out.surMR=mr;var cess=(after+sur)*ru.cess;out.cess=cess;
 out.taxLiability=r10(after+sur+cess);out.surcharge=Math.round(out.surcharge);out.cess=Math.round(cess);
 /* credits */
 var cr=i.credits||{};out.tds=n(cr.tds);out.tcs=n(cr.tcs);out.relief=n(cr.relief);out.advance=sum(cr.advance);out.sat=sum(cr.sat);
 out.taxPaidPre=out.tds+out.tcs+out.relief;out.assessed=Math.max(0,out.taxLiability-out.taxPaidPre);
 /* interest and fee on actual */
 out.interest=interestNormal(i,ru,out);
 out.totalCredits=out.tds+out.tcs+out.relief+out.advance+out.sat;
 var gross=out.taxLiability+out.interest.total+out.interest.fee;out.balance=gross-out.totalCredits;out.refund=out.balance<0;
 out.status=ru.status;return out}
function sum(a){if(!a)return 0;if(typeof a==='number')return a;var t=0;for(var z=0;z<a.length;z++)t+=n(a[z].amount!==undefined?a[z].amount:a[z]);return t}
/* ---- dates and months ---- */
function pd(s){var p=String(s).split('-');return new Date(Date.UTC(+p[0],+p[1]-1,+p[2]))}
function monthsPart(from,to){if(!from||!to)return 0;var a=pd(from),b=pd(to);if(b<=a)return 0;var m=(b.getUTCFullYear()-a.getUTCFullYear())*12+(b.getUTCMonth()-a.getUTCMonth());if(b.getUTCDate()>a.getUTCDate())m++;return Math.max(m,1)}
function dueDates(ty){var y=+ty.slice(0,4),r=R(ty);return r.adv.due.map(function(x,z){return (z===3?y+1:y)+'-'+x})}
function advPaidBy(pays,date){var t=0;(pays||[]).forEach(function(p){if(p.date&&p.date<=date)t+=n(p.amount)});return t}
function interestNormal(i,ru,o){var res={i424:0,i425:0,i423:0,fee:0,total:0,detail:[],refs:[ru.refs.intAdv,ru.refs.intDef,ru.refs.intRet,ru.refs.feeRet]};
 var advRows=i.credits&&i.credits.advance&&i.credits.advance.length?i.credits.advance:[];var ty=i.ty,y=+ty.slice(0,4);var base=o.assessed;
 var liable=advLiable(i,ru,base);
 if(liable.liable){var p31=advPaidBy(advRows,(y+1)+'-03-31');
  if(p31<base*ru.adv.ninety&&i.payDate){var short=Math.max(0,base-p31);var m=monthsPart((y+1)+'-03-31',i.payDate);res.i424=Math.round(short*.01*m);res.detail.push(ru.refs.intAdv+': shortfall '+Math.round(short)+' x 1% x '+m+' month(s) from 1 April to '+i.payDate)}
  var dd=dueDates(ty),paid=[0,1,2,3].map(function(z){return advPaidBy(advRows,dd[z])}),
  pres=!!i.presumptive;
  for(var z=0;z<4;z++){if(pres&&z<3)continue;var need=base*(pres?1:ru.adv.pct[z]);var sh=Math.max(0,need-paid[z]);if(!pres){if(z===0&&paid[0]>=base*ru.adv.safe.i1)sh=0;if(z===1&&paid[1]>=base*ru.adv.safe.i2)sh=0}
   var rr=pres?.01:ru.adv.rate[z];var im=Math.round(sh*rr);res.i425+=im;res.detail.push(ru.refs.intDef+' instalment '+(z+1)+': shortfall '+Math.round(sh)+' x '+(rr*100)+'% = '+im)}}
 /* return interest/fee */
 if(i.returnDue&&i.returnDate&&i.returnDate>i.returnDue){var ar=Math.max(0,o.taxLiability-o.taxPaidPre-sumPaidTo(advRows,i.returnDue));var m2=monthsPart(i.returnDue,i.returnDate);res.i423=Math.round(ar*.01*m2);res.detail.push(ru.refs.intRet+': unpaid tax '+Math.round(ar)+' x 1% x '+m2+' month(s) [part of month treated as full month - confirm]');
  res.fee=o.totalIncome>ru.adv.fee.limit?ru.adv.fee.other:ru.adv.fee.small}
 res.total=res.i424+res.i425+res.i423;return res}
function sumPaidTo(rows,date){var t=0;rows.forEach(function(p){if(p.date&&p.date<=date)t+=n(p.amount)});return t}
function advLiable(i,ru,tax){var r={liable:true,why:''};
 if(i.cat==='IND'&&i.res==='RES'&&i.age!=='u60'&&!n(i.business)&&!i.hasBusiness){r={liable:false,why:'Resident individual aged 60+ with no business/profession income is outside advance tax ('+ru.refs.exemptSr+').'}}
 else if(tax<ru.adv.min){r={liable:false,why:'Tax payable after TDS/TCS is below Rs '+ru.adv.min+' ('+ru.refs.min+').'}}return r}
/* ---- ADVANCE TAX ---- */
function advance(i){var ru=R(i.ty),o=compute(JSON.parse(JSON.stringify(Object.assign({},i,{credits:{tds:i.credits&&i.credits.tds,tcs:i.credits&&i.credits.tcs,relief:i.credits&&i.credits.relief,advance:[],sat:[]},payDate:null,returnDue:null,returnDate:null}))));
 var est=o.taxLiability,cr=n(i.credits&&i.credits.tds)+n(i.credits&&i.credits.tcs)+n(i.credits&&i.credits.relief),liab=Math.max(0,est-cr);
 var lc=advLiable(i,ru,liab);var due=dueDates(i.ty),pays=(i.credits&&i.credits.advance)||[];var pres=!!i.presumptive;var rows=[],cumNeed,cumPaid=0,tInt=0;
 var y=+i.ty.slice(0,4),p31=advPaidBy(pays,(y+1)+'-03-31');
 for(var z=0;z<4;z++){var pct=pres?(z===3?1:0):ru.adv.pct[z];var need=lc.liable?liab*pct:0;var paid=advPaidBy(pays,due[z]);
  var inst=z===0?paid:paid-advPaidBy(pays,due[z-1]);var sh=Math.max(0,need-paid);
  var ex=false;if(!pres){if(z===0&&paid>=liab*ru.adv.safe.i1&&lc.liable){sh=0;ex=true}if(z===1&&paid>=liab*ru.adv.safe.i2&&lc.liable){sh=0;ex=true}}
  var rt=pres?.01:ru.adv.rate[z];var im=lc.liable?Math.round(sh*rt):0;if(pres&&z<3)im=0;tInt+=im;
  rows.push({n:z+1,due:due[z],pct:pres&&z<3?0:pct,cumRequired:Math.round(need),cumPaid:Math.round(paid),paidInInstalment:Math.round(inst),shortfall:Math.round(sh),rate:pres&&z<3?0:rt,interest:im,safeHarbour:ex,instalmentDue:Math.round(z===0?need:Math.max(0,need-(rows[z-1]?rows[z-1].cumRequired:0)))})}
 var remaining=Math.max(0,liab-p31);
 return {ty:i.ty,act:ru.act,refs:ru.refs,presumptive:pres,estimatedTax:est,credits:cr,netAdvanceLiability:liab,liable:lc.liable,whyNot:lc.why,rows:rows,intDeferment:tInt,paidTo31Mar:Math.round(p31),remaining:Math.round(remaining),
  ninetyTest:{required:Math.round(liab*ru.adv.ninety),paid:Math.round(p31),pass:p31>=liab*ru.adv.ninety},compute:o,status:ru.status}}
return {RULES:RULES,compute:compute,advance:advance,slabTax:slabTax,monthsPart:monthsPart,dueDates:dueDates,r10:r10,R:R,advLiable:advLiable}});
