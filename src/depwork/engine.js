/* MADIVA Fixed Asset & Depreciation engine. Pure functions, no DOM. Companies Act (Schedule II) book depreciation and Income-tax block depreciation are kept in separate rule tables. */
(function(root){'use strict';
var D={};
/* ---------- date + number helpers ---------- */
function pd(s){if(!s)return null;var m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s));if(!m)return null;var t=Date.UTC(+m[1],+m[2]-1,+m[3]);var d=new Date(t);return d.getUTCMonth()===+m[2]-1?t:null}
function fd(t){if(t==null)return '';var d=new Date(t);return d.getUTCFullYear()+'-'+('0'+(d.getUTCMonth()+1)).slice(-2)+'-'+('0'+d.getUTCDate()).slice(-2)}
var DAY=86400000;function r2(x){return Math.round((x+Number.EPSILON)*100)/100}function n0(x){x=parseFloat(String(x).replace(/,/g,''));return isFinite(x)?x:0}
function fyStart(fy){return Date.UTC(+fy.slice(0,4),3,1)}function fyEnd(fy){return Date.UTC(+fy.slice(0,4)+1,2,31)}
function fyOf(t){var d=new Date(t),y=d.getUTCFullYear(),m=d.getUTCMonth();var a=m>=3?y:y-1;return a+'-'+('0'+((a+1)%100)).slice(-2)}
function fyNext(fy){var a=+fy.slice(0,4)+1;return a+'-'+('0'+((a+1)%100)).slice(-2)}
function fyList(a,b){var o=[];for(var y=a;y<=b;y++)o.push(y+'-'+('0'+((y+1)%100)).slice(-2));return o}
function days(a,b){return Math.round((b-a)/DAY)+1}
D.pd=pd;D.fd=fd;D.r2=r2;D.fyOf=fyOf;D.fyStart=fyStart;D.fyEnd=fyEnd;D.fyList=fyList;D.fyNext=fyNext;
D.CO_FYS=fyList(2015,2026);D.TAX_FYS=fyList(2022,2026);

/* ---------- Companies Act, 2013 - Schedule II Part C (useful life, years) ---------- */
var CO_SRC='Companies Act, 2013, Schedule II, Part C (effective 01-04-2014). Figures taken from the ICAI Navi Mumbai Branch summary and AdvocateKhoj reproduction of the Schedule; the MCA gazette text was not fetched - verify against the official notification before reliance.';
D.CO_SRC=CO_SRC;
function C(c,g,n,life,tax,x){x=x||{};return {c:c,g:g,n:n,life:life,tax:tax||'',nesd:!!x.nesd,shift:!!x.shift,note:x.note||''}}
D.CLASSES=[
C('BLD_RCC','Buildings','Building (other than factory) - RCC frame structure',60,'BLD_OTH',{nesd:1}),
C('BLD_OTH','Buildings','Building (other than factory) - other than RCC frame',30,'BLD_OTH',{nesd:1}),
C('BLD_FACT','Buildings','Factory building',30,'BLD_OTH',{nesd:1}),
C('BLD_FENCE','Buildings','Fences, wells, tube wells',5,'BLD_OTH',{nesd:1}),
C('BLD_TEMP','Buildings','Others including temporary structures',3,'BLD_TEMP',{nesd:1,note:'Schedule II treats temporary structures within Buildings; confirm the tax block (purely temporary erections).'}),
C('BRIDGE','Roads and bridges','Bridges, culverts, bunders',30,'',{nesd:1}),
C('ROAD_RCC','Roads and bridges','Roads - carpeted, RCC',10,'',{nesd:1}),
C('ROAD_OTH','Roads and bridges','Roads - carpeted, other than RCC',5,'',{nesd:1}),
C('ROAD_NC','Roads and bridges','Roads - non-carpeted',3,'',{nesd:1}),
C('PM_GEN','Plant and machinery','Plant and machinery - general (other than continuous process plant)',15,'PM_GEN',{shift:1}),
C('PM_CONT','Plant and machinery','Continuous process plant (no special rate) - designed to operate 24 hours',25,'PM_GEN',{nesd:1,note:'ICAI note: life amended from 8 to 25 years on 31-03-2014; AdvocateKhoj still shows 8 - verify.'}),
C('PM_TOWER','Plant and machinery','Telecommunication towers',18,'PM_GEN',{nesd:1}),
C('PM_TELE','Plant and machinery','Telecom transceivers, switching centres and related equipment',13,'PM_GEN',{nesd:1}),
C('PM_CABLE','Plant and machinery','Telecom ducts, cables, optic fibre network',18,'PM_GEN',{nesd:1}),
C('PM_WIND','Plant and machinery','Wind power generation plant',22,'RENEW',{nesd:1,note:'Confirm the item against Appendix I renewable-energy list.'}),
C('PM_DIST','Plant and machinery','Electricity distribution - other than transformers/cables',35,'PM_GEN',{nesd:1}),
C('PM_MEDE','Plant and machinery','Medical equipment - electrical, X-ray, CT scan, ultrasound',13,'MED',{nesd:1,note:'Confirm against the life-saving equipment list in Appendix I before using the 40% block.'}),
C('PM_MEDO','Plant and machinery','Medical equipment - other',15,'PM_GEN',{nesd:1}),
C('PM_PHARM','Plant and machinery','Pharmaceuticals/chemicals - reactors, distillation, drying plant, vessels',20,'PM_GEN',{nesd:1}),
C('PM_CIVIL','Plant and machinery','Civil construction - concreting, piling and similar plant',12,'PM_GEN',{nesd:1}),
C('PM_CR100','Plant and machinery','Civil construction - cranes above 100 tonnes',20,'PM_GEN',{nesd:1}),
C('PM_CRLT','Plant and machinery','Civil construction - cranes up to 100 tonnes',15,'PM_GEN',{nesd:1}),
C('PM_EARTH','Plant and machinery','Civil construction - earth moving equipment',9,'PM_GEN',{nesd:1}),
C('PM_SALT','Plant and machinery','Salt works',15,'PM_GEN',{nesd:1}),
C('ELEC','Electrical','Electrical installations and equipment',10,'FURN',{nesd:1,note:'Tax: electrical fittings fall in Furniture and fittings; other electrical equipment may be Plant and machinery - confirm.'}),
C('HYDR','Plant and machinery','Hydraulic works, pipelines, sluices',15,'PM_GEN',{nesd:1}),
C('LAB','Laboratory','Laboratory equipment (general)',10,'PM_GEN',{nesd:1}),
C('LAB_EDU','Laboratory','Laboratory equipment - educational institutions',5,'PM_GEN',{nesd:1}),
C('OFFEQ','Office equipment','Office equipment',5,'PM_GEN',{nesd:1,note:'Tax block for office equipment is a matter of facts - confirm.'}),
C('FURN','Furniture and fittings','Furniture and fittings - general',10,'FURN',{nesd:1}),
C('FURN_HOT','Furniture and fittings','Furniture and fittings - hotels, restaurants, boarding houses, schools, hospitals and similar',8,'FURN',{nesd:1}),
C('COMP_SRV','Computers','Computers - servers and networks',6,'COMP',{nesd:1}),
C('COMP_END','Computers','Computers - end-user devices (desktops, laptops etc.)',3,'COMP',{nesd:1}),
C('VEH_MC','Motor vehicles','Motor cycles, scooters and other mopeds',10,'',{nesd:1,note:'Choose the tax block yourself: motor cars/other vehicle treatment depends on the facts.'}),
C('VEH_HIRE','Motor vehicles','Buses, lorries, cars and taxis used in a business of running them on hire',6,'VEH_HIRE',{nesd:1}),
C('VEH_CAR','Motor vehicles','Buses, lorries and cars other than those used on hire',8,'VEH_CAR',{nesd:1,note:'Buses/lorries not on hire may fall in Plant and machinery for tax - confirm the block.'}),
C('VEH_HV','Motor vehicles','Tractors, harvesting combines and heavy vehicles',8,'',{nesd:1}),
C('VEH_EV','Motor vehicles','Electric vehicles',8,'',{nesd:1,note:'Tax block for electric vehicles is not mapped; choose after checking the Appendix.'}),
C('SHIP_OC','Ships','Ships - ocean-going bulk carriers',25,'SHIP',{nesd:1,note:'Schedule II lists many ship types with different lives (20/25/30); enter the exact life with reason if the type differs.'}),
C('AIR','Aircraft','Aircraft and helicopters',20,'AIR',{nesd:1}),
C('RAIL','Others','Railway sidings, locomotives, wagons',15,'PM_GEN',{nesd:1}),
C('ROPE','Others','Ropeway, cable ways, aerial transport',15,'PM_GEN',{nesd:1}),
C('INTANG','Intangible assets','Intangible assets (software, licences, patents, trade marks, know-how)',0,'INTANG',{nesd:1,note:'Schedule II Part B: lives are fixed under the applicable accounting standard, not Schedule II. Enter your assessed life and the basis.'}),
C('OTHER','Others','Other asset not listed above (user-specified life)',0,'',{nesd:1,note:'Not in the list loaded here. Enter the Schedule II life from the official text with the basis; this entry is an override.'})
];
D.cls=function(c){for(var i=0;i<D.CLASSES.length;i++)if(D.CLASSES[i].c===c)return D.CLASSES[i];return null};

/* ---------- Income-tax block rates (separate table per tax year) ---------- */
function B(id,n,rate,x){x=x||{};return {id:id,n:n,rate:rate,addl:!!x.addl,from:x.from||null,to:x.to||null,useBefore:x.useBefore||null,note:x.note||''}}
D.BLOCKS=[
B('BLD_RES','Building - residential (other than hotels and boarding houses)',5),
B('BLD_OTH','Building - other than residential',10),
B('BLD_TEMP','Building - purely temporary erections (wooden structures)',40),
B('FURN','Furniture and fittings (including electrical fittings)',10),
B('PM_GEN','Plant and machinery - general',15,{addl:1}),
B('COMP','Computers including computer software',40,{note:'Additional depreciation is not offered for this block (office-appliance exclusion to be verified).'}),
B('VEH_CAR','Motor cars not used on hire - acquired on or after 01-04-1990',15,{note:'Rate 15% as listed in Appendix I.'}),
B('VEH_HIRE','Motor buses, lorries and taxis used on hire',30),
B('VEH_CAR19','Motor cars (not on hire) acquired 23-08-2019 to 31-03-2020 and put to use before 01-04-2020',30,{from:'2019-08-23',to:'2020-03-31',useBefore:'2020-04-01'}),
B('VEH_HIRE19','Motor buses, lorries and taxis on hire acquired 23-08-2019 to 31-03-2020 and put to use before 01-04-2020',45,{from:'2019-08-23',to:'2020-03-31',useBefore:'2020-04-01'}),
B('AIR','Aeroplanes and aero engines',40),
B('SHIP','Ships - ocean-going, inland vessels, speed boats',20),
B('MED','Life-saving medical equipment (listed items)',40,{addl:1}),
B('POLL','Pollution-control equipment (air, water, solid waste)',40,{addl:1}),
B('RENEW','Renewable energy devices (listed items)',40,{addl:1}),
B('ENERGY','Energy-saving devices (listed items)',40,{addl:1}),
B('MOULD','Moulds used in rubber and plastic goods factories',30,{addl:1}),
B('BOOKS','Books (annual publications / professional and lending libraries)',40),
B('INTANG','Intangible assets - know-how, patents, copyrights, trade marks, licences, franchises, similar rights (Part B)',25)
];
D.block=function(id){for(var i=0;i<D.BLOCKS.length;i++)if(D.BLOCKS[i].id===id)return D.BLOCKS[i];return null};
D.TAXRULE=function(fy){
 if(fy==='2026-27')return {fy:fy,label:'Tax Year 2026-27',act:'Income-tax Act, 2025',effective:'01-04-2026',verified:true,
  src:'Income-tax Act, 2025, section 33 (depreciation); Income-tax Rules, 2026, Rule 25 and Appendix I (block rates); in force from 01-04-2026. Verified against the supplied statute text.',
  addlSrc:'Income-tax Act, 2025, section 33(8)-(9): additional depreciation 20% of actual cost (10% if put to use for less than 180 days, balance 10% in the next tax year). Verified against the supplied statute text.',
  halfSrc:'Income-tax Act, 2025, section 33(4): 50% of the prescribed rate where acquired in the tax year and put to use for less than 180 days.',cap40:true};
 if(D.TAX_FYS.indexOf(fy)>=0)return {fy:fy,label:'FY '+fy+' / AY '+fyNext(fy),act:'Income-tax Act, 1961',effective:'01-04-'+fy.slice(0,4),verified:false,
  src:'Income-tax Act, 1961, section 32; Income-tax Rules, 1962, Rule 5 and Appendix I. NOT VERIFIED: the 1961 Act and Rules text was not in the supplied sources; rates are carried from the same Appendix structure and must be checked against the official rules for this year.',
  addlSrc:'Income-tax Act, 1961, section 32(1)(iia) - NOT VERIFIED against official text.',halfSrc:'Income-tax Act, 1961, section 32(1) second proviso (put to use for less than 180 days) - NOT VERIFIED.',cap40:false};
 return null};
D.coRule=function(fy){if(D.CO_FYS.indexOf(fy)<0)return null;return {fy:fy,effective:'01-04-2014',src:CO_SRC,verified:false}};

/* ---------- asset normalisation (validation + overrides) ---------- */
D.normalize=function(a){
 var e=[],w=[],ov=[],o={id:String(a.id||'').trim(),name:a.name||'',cat:a.cat||'',desc:a.desc||'',inv:a.inv||'',loc:a.loc||'',method:a.method==='WDV'?'WDV':'SLM',itc:a.itc==='INELIGIBLE'?'INELIGIBLE':'ELIGIBLE',taxBlock:a.taxBlock||'',addl:!!a.addl,reason:String(a.reason||'').trim(),shift:String(a.shift||'1')};
 var K=D.cls(o.cat);if(!o.id)e.push('Asset ID is required.');if(!K)e.push('Select the asset category (Schedule II class).');
 o.purchase=pd(a.purchase);o.use=pd(a.use);o.disp=a.disp?pd(a.disp):null;
 if(o.purchase==null)e.push('Purchase date is invalid.');if(o.use==null)e.push('Date put to use is invalid.');if(a.disp&&o.disp==null)e.push('Disposal date is invalid.');
 if(o.purchase!=null&&o.use!=null&&o.use<o.purchase)e.push('Date put to use cannot be before the purchase date.');
 if(o.disp!=null&&o.use!=null&&o.disp<o.use)e.push('Disposal date cannot be before the date put to use.');
 o.orig=n0(a.orig);o.gst=n0(a.gst);if(!(o.orig>0))e.push('Original asset cost must be greater than zero.');if(o.gst<0)e.push('GST amount cannot be negative.');
 var cap=o.orig+(o.itc==='INELIGIBLE'?o.gst:0);o.capDefault=r2(cap);o.cost=o.capDefault;
 if(a.cap!==''&&a.cap!=null&&n0(a.cap)>0&&r2(n0(a.cap))!==o.capDefault){o.cost=r2(n0(a.cap));ov.push({field:'Capitalised cost',from:o.capDefault,to:o.cost})}
 var lifeDef=K?K.life:0;o.lifeDef=lifeDef;o.life=lifeDef;
 if(a.life!==''&&a.life!=null&&n0(a.life)>0){var L=n0(a.life);if(L!==lifeDef){o.life=L;ov.push({field:'Useful life (years)',from:lifeDef||'(none in Schedule II)',to:L})}}
 if(!(o.life>0))e.push('Useful life is required for this category (enter life with the basis in the reason box).');
 var rd=r2(o.cost*0.05);o.resDef=rd;o.res=rd;o.resAssumed=true;
 if(a.res!==''&&a.res!=null){var R=n0(a.res);o.res=r2(R);o.resAssumed=false;if(R<0)e.push('Residual value cannot be negative.');if(R>o.cost*0.05+0.005)ov.push({field:'Residual value above 5% of cost',from:rd,to:r2(R)})}
 else w.push('Residual value not entered: assumed at 5% of cost (the ceiling in Schedule II). Confirm or enter the actual value.');
 if(o.res>=o.cost)e.push('Residual value must be less than the capitalised cost.');
 if(o.method==='WDV'&&!(o.res>0))e.push('The WDV rate formula needs a residual value above zero.');
 o.openWDV=(a.openWDV===''||a.openWDV==null)?null:n0(a.openWDV);if(o.openWDV!=null&&(o.openWDV<o.res-0.005||o.openWDV>o.cost+0.005))e.push('Opening WDV must lie between residual value and capitalised cost.');
 o.saleAmt=n0(a.saleAmt);if(o.disp!=null&&a.saleAmt===''){w.push('Disposal entered without sale consideration: taken as nil.')}
 if(o.shift!=='1'&&K&&!K.shift){w.push('Extra-shift depreciation is not applied: this class is not eligible (or not verified) under Schedule II notes. Shift setting ignored.');o.shift='1'}
 if(!o.taxBlock&&K&&K.tax)o.taxBlock=K.tax;
 var tb=o.taxBlock?D.block(o.taxBlock):null;if(!tb)e.push('Select the Income-tax block for this asset (no automatic mapping for this category).');
 if(tb&&tb.from&&o.purchase!=null){if(o.purchase<pd(tb.from)||o.purchase>pd(tb.to))e.push('Block '+tb.id+' applies only to assets acquired between '+tb.from+' and '+tb.to+'.');if(o.use!=null&&o.use>=pd(tb.useBefore))e.push('Block '+tb.id+' requires the asset to be put to use before '+tb.useBefore+'.')}
 if(o.addl&&tb&&!tb.addl)e.push('Additional depreciation is not available for block '+tb.id+' in this tool.');
 if(ov.length&&!o.reason)e.push('Override entered ('+ov.map(function(x){return x.field}).join(', ')+'): a written reason is mandatory.');
 o.overrides=ov;o.errors=e;o.warnings=w;o.K=K;o.tb=tb;return o};

/* ---------- Companies Act book depreciation ---------- */
function bookRate(o){return o.method==='WDV'?1-Math.pow(o.res/o.cost,1/o.life):0}
D.bookRate=bookRate;
function shiftF(o){return o.shift==='3'?2:o.shift==='2'?1.5:1}
D.bookYears=function(o,fyTo){
 if(o.errors.length)return null;var rows=[],use=o.use,fy0=fyOf(use),toIdx=D.CO_FYS.indexOf(fyTo);
 if(use>fyEnd(fyTo))return [];var fy=fy0,start=fy0;
 var open=0,accum=0,sh=shiftF(o),rate=bookRate(o),ann=(o.cost-o.res)/o.life;
 if(o.openWDV!=null&&D.CO_FYS.indexOf(fy0)<D.CO_FYS.indexOf(fyTo)){start=fyTo;fy=fyTo;open=o.openWDV;accum=r2(o.cost-o.openWDV)}
 else if(D.CO_FYS.indexOf(fy0)<0){return null}
 var guard=0;
 while(guard++<80){
  var s=fyStart(fy),en=fyEnd(fy),dfy=days(s,en);var from=Math.max(s,use),to=Math.min(en,o.disp!=null?o.disp:en);var dd=to>=from?days(from,to):0;
  var add=(fy===fy0&&start===fy0)?o.cost:0,base=open+add,carry=base;var dep=0;
  if(dd>0&&carry>o.res+0.0001){
   if(o.method==='SLM')dep=ann*sh*dd/dfy;else dep=carry*rate*dd/dfy;
   dep=r2(Math.min(dep,carry-o.res))}
  var close=r2(carry-dep),acc=r2(accum+dep),rm=0,gain=null,rem=0;
  var yrs=Math.max(0,(Math.min(en,o.disp!=null?o.disp:en)-use+DAY)/(365.25*DAY));rm=Math.max(0,r2(o.life-yrs));
  var disposed=o.disp!=null&&o.disp>=s&&o.disp<=en;
  if(disposed){rem=close;gain=r2(o.saleAmt-close);close=0}
  rows.push({fy:fy,open:r2(open),add:add,base:r2(base),dep:dep,disposal:rem,gain:gain,close:close,accum:disposed?acc:acc,remLife:disposed?0:rm,days:dd,dfy:dfy,status:disposed?'Disposed':(close<=o.res+0.005&&close>0?'Fully depreciated':'In use')});
  if(disposed||fy===fyTo)break;open=close;accum=acc;fy=fyNext(fy)}
 return rows};
D.monthly=function(o,fy){var rows=D.bookYears(o,fy);if(!rows||!rows.length)return [];var r=rows[rows.length-1];if(r.fy!==fy)return [];
 var s=fyStart(fy),out=[],tot=0,left=r.dep,from=Math.max(s,o.use),to=Math.min(fyEnd(fy),o.disp!=null?o.disp:fyEnd(fy));
 var dm=[];for(var m=0;m<12;m++){var d0=new Date(Date.UTC(+fy.slice(0,4),3+m,1)),ms=d0.getTime(),me=Date.UTC(d0.getUTCFullYear(),d0.getUTCMonth()+1,0);var f=Math.max(ms,from),t=Math.min(me,to);var n=t>=f?days(f,t):0;dm.push({ms:ms,n:n});tot+=n}
 var run=0;dm.forEach(function(x,i){var v=0;if(tot>0){v=(i===dm.length-1||false)?0:r2(r.dep*x.n/tot)}run+=v;out.push({month:x.ms,days:x.n,dep:v})});
 /* last month with days takes the rounding balance */
 var li=-1;out.forEach(function(x,i){if(x.days>0)li=i});if(li>=0){var s2=0;out.forEach(function(x,i){if(i!==li)s2+=x.dep});out[li].dep=r2(r.dep-s2)}
 return out};

/* ---------- Income-tax block depreciation ---------- */
D.taxChain=function(assets,fyTo,opt){
 opt=opt||{};var rule=D.TAXRULE(fyTo);if(!rule)return {error:'Income-tax rules for '+fyTo+' are not loaded (loaded: '+D.TAX_FYS[0]+' to '+D.TAX_FYS[D.TAX_FYS.length-1]+'). No rate is guessed.'};
 var blocks={},errs=[];
 assets.forEach(function(o){if(o.errors.length||!o.tb)return;if(o.use>fyEnd(fyTo))return;(blocks[o.tb.id]=blocks[o.tb.id]||{b:o.tb,assets:[]}).assets.push(o)});
 var res=[];
 Object.keys(blocks).forEach(function(id){
  var B0=blocks[id],list=B0.assets,ovr=opt.openOverride&&opt.openOverride[id];var hasOv=!!(ovr&&ovr.val!=null);
  var yr=function(f){return +f.slice(0,4)};var first=null;
  list.forEach(function(o){var f=fyOf(o.use);if(first==null||yr(f)<yr(first))first=f});
  var startFY=first;if(hasOv&&yr(startFY)<yr(fyTo))startFY=fyTo;
  if(yr(startFY)<2022){errs.push('Block '+id+': assets acquired before FY 2022-23 - tax rule tables before 2022-23 are not loaded. Enter the brought-forward WDV for the block (override with reason).');return}
  var open=hasOv?ovr.val:0,rows=[],fy=startFY,g=0;
  while(g++<40){
   var ru=D.TAXRULE(fy),rate=D.block(id).rate/100,s=fyStart(fy),en=fyEnd(fy);
   var addF=0,addH=0,sales=0,addlNow=0,addlPrev=0,adds=[];
   list.forEach(function(o){
    var f=fyOf(o.use);
    if(f===fy){var dd=days(o.use,en),half=dd<180;if(half)addH+=o.cost;else addF+=o.cost;adds.push({id:o.id,cost:o.cost,days:dd,half:half});
      if(o.addl&&o.tb.addl)addlNow+=r2(o.cost*(half?0.10:0.20))}
    if(o.addl&&o.tb.addl&&D.fyNext(f)===fy&&days(o.use,fyEnd(f))<180&&!(o.disp!=null&&o.disp<s))addlPrev+=r2(o.cost*0.10);
    if(o.disp!=null&&fyOf(o.disp)===fy)sales+=o.saleAmt});
   var bf=open+addF,s1=Math.min(sales,Math.max(0,bf)),baseF=bf-s1,rem=sales-s1,baseH=Math.max(0,addH-rem),excess=Math.max(0,rem-addH);
   var pool=open+addF+addH-sales,stcg=0;
   if(pool<0){stcg=r2(-pool);baseF=0;baseH=0}
   var norm=r2(rate*Math.max(0,baseF)+rate/2*baseH),addl=r2(addlNow+addlPrev);
   if(pool<0){norm=0;addl=0}
   var capped=false;if(opt.cap40&&ru.cap40&&pool>0){var lim=r2(0.4*pool);if(norm+addl>lim){var tot=norm+addl;norm=r2(norm*lim/tot);addl=r2(lim-norm);capped=true}}
   if(norm+addl>Math.max(0,pool)){addl=Math.max(0,r2(Math.max(0,pool)-norm))}
   var close=pool<0?0:r2(Math.max(0,pool-norm-addl));
   rows.push({fy:fy,rate:D.block(id).rate,rule:ru,open:r2(open),addF:r2(addF),addH:r2(addH),sales:r2(sales),pool:r2(pool),baseF:r2(Math.max(0,baseF)),baseH:r2(baseH),normal:norm,addlNow:r2(addlNow),addlPrev:r2(addlPrev),addl:addl,dep:r2(norm+addl),stcg:stcg,close:close,capped:capped,adds:adds});
   if(fy===fyTo)break;open=close;fy=D.fyNext(fy)}
  if(rows.length)res.push({block:D.block(id),rows:rows,cur:rows[rows.length-1],override:ovr&&ovr.val!=null?ovr:null})});
 return {rule:rule,blocks:res,errors:errs}};

/* ---------- reconciliation ---------- */
D.reconcile=function(assets,fy,taxRes,dtRate){
 var map={};
 assets.forEach(function(o){if(o.errors.length||!o.tb)return;var rows=D.bookYears(o,fy);if(!rows||!rows.length)return;var r=rows[rows.length-1];if(r.fy!==fy)return;
  var m=map[o.tb.id]=map[o.tb.id]||{id:o.tb.id,name:o.tb.n,bookDep:0,bookCarry:0};m.bookDep+=r.dep;m.bookCarry+=r.close});
 var out=[],ids={};Object.keys(map).forEach(function(k){ids[k]=1});(taxRes.blocks||[]).forEach(function(b){ids[b.block.id]=1});
 Object.keys(ids).forEach(function(k){var m=map[k]||{id:k,name:D.block(k).n,bookDep:0,bookCarry:0};var tb=null;(taxRes.blocks||[]).forEach(function(b){if(b.block.id===k)tb=b});
  var td=tb?tb.cur.dep:0,tw=tb?tb.cur.close:0,diff=r2(m.bookDep-td),tdiff=r2(m.bookCarry-tw);
  var dt=(dtRate!=null&&dtRate!==''&&isFinite(dtRate))?r2(tdiff*dtRate/100):null;
  out.push({id:k,name:m.name,bookDep:r2(m.bookDep),taxDep:r2(td),diff:diff,bookCarry:r2(m.bookCarry),taxWDV:r2(tw),tdiff:tdiff,dt:dt,kind:tdiff>0?'Deferred tax liability':tdiff<0?'Deferred tax asset':'Nil'})});
 return out};
root.MDEP=D;if(typeof module!=='undefined')module.exports=D;
})(typeof window!=='undefined'?window:globalThis);
