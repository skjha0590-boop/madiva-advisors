/* MADIVA i18n engine. One set of pages, separate per-language dictionaries (assets/i18n/<code>.js), no duplicate URLs.
   English is the default and is the source text in the HTML. Only languages whose dictionary is complete are offered. */
(function(){'use strict';
var KEY='mdv_lang',V='20261223';
/* ready:true only after the dictionary exists AND coverage has been verified (see i18n test report). */
var LANGS=[
 {c:'en',n:'English',ready:true},
 {c:'hi',n:'हिन्दी',en:'Hindi',ready:true,font:'Noto Sans Devanagari'},
 {c:'bn',n:'বাংলা',en:'Bengali',ready:true,font:'Noto Sans Bengali'},
 {c:'mai',n:'मैथिली',en:'Maithili',ready:false,font:'Noto Sans Devanagari'},
 {c:'gu',n:'ગુજરાતી',en:'Gujarati',ready:false,font:'Noto Sans Gujarati'},
 {c:'mr',n:'मराठी',en:'Marathi',ready:false,font:'Noto Sans Devanagari'},
 {c:'as',n:'অসমীয়া',en:'Assamese',ready:false,font:'Noto Sans Bengali'},
 {c:'pa',n:'ਪੰਜਾਬੀ',en:'Punjabi',ready:false,font:'Noto Sans Gurmukhi'}];
var MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
/* Pattern data for dynamic (generated) sentences. Numbers/dates only; statutory names are never altered. */
var LD={
 hi:{mon:['जनवरी','फ़रवरी','मार्च','अप्रैल','मई','जून','जुलाई','अगस्त','सितंबर','अक्टूबर','नवंबर','दिसंबर'],dg:null,
  dueIn:function(n){return n+' दिन में देय।';},dueToday:'आज देय।',pub:function(d){return 'प्रकाशित: '+d;},valid:function(d){return 'मान्य: '+d+' तक';},
  title:function(a,d){return a+' — देय तिथि '+d;},due:function(d,z){return 'देय: '+d+(z?' (IST)':'');},src:function(x){return 'स्रोत: '+x+'।';},
  passed:function(n){return 'तिथि बीते '+n+' दिन हो चुके हैं।';},unk:'फ़ाइलिंग की स्थिति अज्ञात: अपने अभिलेखों में पुष्टि करें।',
  ext:'बढ़ाई गई तिथि।',inN:function(n){return n+' दिन में';},rem:function(n){return n+' दिन का अनुस्मारक';},
  show:function(a,b){return b+' में से '+a+' वर्तमान अलर्ट दिखाए जा रहे हैं। अगला देखने के लिए एक को खारिज करें।';},
  hid:function(n){return 'छिपे हुए अलर्ट दिखाएँ ('+n+')';},unread:function(n){return 'सूचनाएँ, '+n+' अपठित';},
  next:function(nm,d,n){return 'अगली सत्यापित देय तिथि: '+nm+', '+d+' को'+(n===0?', आज देय।':', '+n+' दिन में।');},
  tab:function(x){return x+' (आधिकारिक वेबसाइट नई टैब में खुलती है)';},
  match:function(n,m){return m+' श्रेणी(यों) में '+n+' मेल खाती सेवा(एँ)';}},
 bn:{mon:['জানুয়ারি','ফেব্রুয়ারি','মার্চ','এপ্রিল','মে','জুন','জুলাই','আগস্ট','সেপ্টেম্বর','অক্টোবর','নভেম্বর','ডিসেম্বর'],dg:'০১২৩৪৫৬৭৮৯',
  dueIn:function(n){return n+' দিনের মধ্যে নির্ধারিত।';},dueToday:'আজ নির্ধারিত।',pub:function(d){return 'প্রকাশিত: '+d;},valid:function(d){return d+' পর্যন্ত বৈধ';},
  title:function(a,d){return a+' — নির্ধারিত তারিখ '+d;},due:function(d,z){return 'নির্ধারিত: '+d+(z?' (IST)':'');},src:function(x){return 'সূত্র: '+x+'।';},
  passed:function(n){return 'তারিখ পেরিয়ে গেছে '+n+' দিন আগে।';},unk:'ফাইলিংয়ের অবস্থা অজানা: আপনার নথিতে নিশ্চিত করুন।',
  ext:'বর্ধিত তারিখ।',inN:function(n){return n+' দিন পরে';},rem:function(n){return n+' দিনের অনুস্মারক';},
  show:function(a,b){return b+'টির মধ্যে '+a+'টি বর্তমান সতর্কবার্তা দেখানো হচ্ছে। পরেরটি দেখতে একটি বন্ধ করুন।';},
  hid:function(n){return 'লুকানো সতর্কবার্তা দেখান ('+n+')';},unread:function(n){return 'বিজ্ঞপ্তি, '+n+'টি অপঠিত';},
  next:function(nm,d,n){return 'পরবর্তী যাচাইকৃত নির্ধারিত তারিখ: '+nm+', '+d+(n===0?', আজ নির্ধারিত।':', '+n+' দিনের মধ্যে।');},
  tab:function(x){return x+' (সরকারি ওয়েবসাইট নতুন ট্যাবে খোলে)';},
  match:function(n,m){return m+'টি বিভাগে '+n+'টি মিলে যাওয়া পরিষেবা';}}};
var cur='en',DICT={},ORIG=new WeakMap(),LIST=[],ATTR=['placeholder','aria-label','title','alt'],obs=null,busy=false,tm=null;
function norm(s){return s.replace(/\s+/g,' ').trim();}
function ld(){return LD[cur];}
function digits(s){var L=ld();if(!L||!L.dg)return s;return String(s).replace(/[0-9]/g,function(d){return L.dg.charAt(+d);});}
function D(s){var L=ld();return String(s).replace(/\b(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (\d{4})\b/g,function(m,d,mo,y){return digits(d)+' '+L.mon[MON.indexOf(mo)]+' '+digits(y);});}
function N(n){return digits(n);}
function tr1(s){var L=ld(),d=DICT[cur],m;
 if(d&&Object.prototype.hasOwnProperty.call(d,s))return d[s];
 if(m=/^Due in (\d+) days?\.$/.exec(s))return L.dueIn(N(m[1]));
 if(s==='Due today.')return L.dueToday;
 if(m=/^Published (\d{1,2} \w{3} \d{4})$/.exec(s))return L.pub(D(m[1]));
 if(m=/^Valid until (\d{1,2} \w{3} \d{4})$/.exec(s))return L.valid(D(m[1]));
 if(m=/^Due (\d{1,2} \w{3} \d{4})( \(IST\))?\.?$/.exec(s))return L.due(D(m[1]),!!m[2])+(/\.$/.test(s)?'':'');
 if(m=/^Source: (.*?)\.?$/.exec(s))return L.src(m[1]);
 if(m=/^Date passed (\d+) days? ago\.$/.exec(s))return L.passed(N(m[1]));
 if(s==='Filing status unknown: confirm in your records.')return L.unk;
 if(s==='Extended date.')return L.ext;
 if(m=/^In (\d+) days?$/.exec(s))return L.inN(N(m[1]));
 if(m=/^(\d+)-day reminder$/.exec(s))return L.rem(N(m[1]));
 if(m=/^Showing (\d+) of (\d+) current alerts\. Dismiss one to see the next\.$/.exec(s))return L.show(N(m[1]),N(m[2]));
 if(m=/^Show hidden alerts \((\d+)\)$/.exec(s))return L.hid(N(m[1]));
 if(m=/^Notifications, (\d+) unread$/.exec(s))return L.unread(N(m[1]));
 if(m=/^Next verified due date: (.*) on (\d{1,2} \w{3} \d{4})(?:, in (\d+) days?\.|, due today\.)$/.exec(s))return L.next(m[1],D(m[2]),m[3]?+m[3]:0);
 if(m=/^(.*) \(opens the official website in a new tab\)$/.exec(s))return L.tab(m[1]);
 if(m=/^(\d+) matching services? in (\d+) categor(?:y|ies)$/.exec(s))return L.match(N(m[1]),N(m[2]));
 if(m=/^(.*[^.]) due (\d{1,2} \w{3} \d{4})$/.exec(s))return L.title(m[1],D(m[2]));
 return null;}
function trText(s){var L=ld();if(!L)return null;var k=norm(s);if(k.length<2||!/[A-Za-z]{2}/.test(k))return null;
 var r=tr1(k);if(r!=null)return r;
 var pm=/^([\/·.,;:]+\s+)(.+)$/.exec(k);if(pm&&pm[2]!==k){var pt=trText(pm[2]);if(pt!=null)return pm[1]+pt;}
 if(k.indexOf(' · ')>0){var ps=k.split(' · '),ch=false,o=ps.map(function(p){var t=trText(p);if(t!=null){ch=true;return t;}return p;});if(ch)return o.join(' · ');}
 var ss=k.split(/(?<=[.!?])\s+/);if(ss.length>1){var c2=false,o2=ss.map(function(p){var t=tr1(p);if(t!=null){c2=true;return t;}return p;});if(c2)return o2.join(' ');}
 return null;}
function skip(e){for(;e&&e!==document.body;e=e.parentElement){var t=e.tagName;if(t==='SCRIPT'||t==='STYLE'||t==='NOSCRIPT'||t==='TEXTAREA'||t==='CODE'||e.hasAttribute('translate')&&e.getAttribute('translate')==='no'||e.classList.contains('notranslate'))return true;}return false;}
function doText(n){var rec=ORIG.get(n),v=n.nodeValue;
 if(rec&&v===rec.t)return;            // already translated by us
 var src=v;if(rec&&v!==rec.o)src=v;   // changed by page script: treat as new source
 var t=trText(src);if(t==null){if(rec)ORIG.delete(n);return;}
 var lead=/^\s*/.exec(src)[0],trail=/\s*$/.exec(src)[0],out=lead+t+trail;
 ORIG.set(n,{o:src,t:out});n.nodeValue=out;LIST.push(n);}
function doAttrs(e){ATTR.forEach(function(a){var v=e.getAttribute(a);if(!v)return;var k='data-i18n-o-'+a,o=e.getAttribute(k),tt=e.getAttribute('data-i18n-t-'+a);
  if(o!=null&&v===tt)return;var t=trText(v);if(t==null)return;e.setAttribute(k,v);e.setAttribute('data-i18n-t-'+a,t);e.setAttribute(a,t);});}
function walk(root){if(!root||skip(root.nodeType===1?root:root.parentElement))return;
 if(root.nodeType===3){doText(root);return;}
 var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null),n,arr=[];while(n=w.nextNode())arr.push(n);
 arr.forEach(function(x){if(!skip(x.parentElement))doText(x);});
 var els=root.querySelectorAll?root.querySelectorAll('[placeholder],[aria-label],[title],[alt]'):[];
 for(var i=0;i<els.length;i++)if(!skip(els[i]))doAttrs(els[i]);if(root.nodeType===1)doAttrs(root);}
function restore(){LIST.forEach(function(n){var r=ORIG.get(n);if(r&&n.nodeValue===r.t)n.nodeValue=r.o;ORIG.delete(n);});LIST=[];
 document.querySelectorAll('[data-i18n-t-placeholder],[data-i18n-t-aria-label],[data-i18n-t-title],[data-i18n-t-alt]').forEach(function(e){ATTR.forEach(function(a){var o=e.getAttribute('data-i18n-o-'+a);if(o!=null){e.setAttribute(a,o);e.removeAttribute('data-i18n-o-'+a);e.removeAttribute('data-i18n-t-'+a);}});});}
function run(){busy=true;if(obs)obs.disconnect();try{if(cur==='en'){restore();}else walk(document.body);}finally{busy=false;if(obs&&cur!=='en')obs.observe(document.body,{childList:true,characterData:true,subtree:true,attributes:true,attributeFilter:ATTR});}}
function later(){if(busy)return;clearTimeout(tm);tm=setTimeout(run,120);}
function font(code){var l=LANGS.filter(function(x){return x.c===code;})[0];if(!l||!l.font||document.getElementById('i18n-f-'+l.font.replace(/ /g,'')))return;
 var k=document.createElement('link');k.id='i18n-f-'+l.font.replace(/ /g,'');k.rel='stylesheet';k.href='https://fonts.googleapis.com/css2?family='+l.font.replace(/ /g,'+')+':wght@400;600;700&display=swap';document.head.appendChild(k);}
function setSel(){var s=document.getElementById('hdlang');if(!s)return;s.setAttribute('aria-label',cur==='en'?'Language':(trText('Language')||'Language'));}
function load(code,cb){if(code==='en'||DICT[code]){cb();return;}var s=document.createElement('script');s.src='assets/i18n/'+code+'.js?v='+V;s.onload=function(){cb();};s.onerror=function(){cb(true);};document.head.appendChild(s);}
function apply(code,persist){var l=LANGS.filter(function(x){return x.c===code&&x.ready;})[0];if(!l)code='en';
 load(code,function(err){if(err){code='en';}
  if(cur!=='en'){busy=true;restore();busy=false;}cur=code;var R=document.documentElement;R.setAttribute('lang',code==='mai'?'mai':code);R.classList.remove('lang-hi','lang-bn');if(code!=='en'){R.classList.add('lang-'+code);font(code);}
  if(persist){try{localStorage.setItem(KEY,code);}catch(e){}}
  var s=document.getElementById('hdlang');if(s&&s.value!==code)s.value=code;
  run();setSel();try{document.dispatchEvent(new CustomEvent('mdv-lang',{detail:{lang:code}}));}catch(e){}});}
function buildSel(){var s=document.getElementById('hdlang');if(!s)return;
 s.innerHTML='';LANGS.filter(function(l){return l.ready;}).forEach(function(l){var o=document.createElement('option');o.value=l.c;o.textContent=l.n;o.setAttribute('lang',l.c);o.setAttribute('translate','no');s.appendChild(o);});
 s.setAttribute('translate','no');s.addEventListener('change',function(){apply(s.value,true);});}
function init(){buildSel();var st=document.createElement('style');st.textContent='html.lang-hi body,html.lang-hi button,html.lang-hi input,html.lang-hi select,html.lang-hi textarea{font-family:"Noto Sans Devanagari","Mangal","Nirmala UI",sans-serif}html.lang-bn body,html.lang-bn button,html.lang-bn input,html.lang-bn select,html.lang-bn textarea{font-family:"Noto Sans Bengali","Vrinda","Nirmala UI",sans-serif}html.lang-hi h1,html.lang-hi h2,html.lang-hi h3,html.lang-bn h1,html.lang-bn h2,html.lang-bn h3{line-height:1.35}';document.head.appendChild(st);
 obs=new MutationObserver(function(m){if(busy||cur==='en')return;later();});
 var q=null;try{q=new URLSearchParams(location.search).get('lang');}catch(e){}
 var saved=null;try{saved=localStorage.getItem(KEY);}catch(e){}
 var want=(q&&LANGS.some(function(l){return l.c===q&&l.ready;}))?q:saved;
 if(want&&want!=='en'&&LANGS.some(function(l){return l.c===want&&l.ready;}))apply(want,!!q);
 else{var s=document.getElementById('hdlang');if(s)s.value='en';}
 /* page scripts (ticker, bell, showcase, alerts) build DOM after load: translate again once they have run */
 [600,1600,3500].forEach(function(t){setTimeout(function(){if(cur!=='en')run();},t);});}
window.MDV_I18N={langs:LANGS,add:function(c,d){DICT[c]=d;},set:function(c){apply(c,true);},get:function(){return cur;},t:function(s){return trText(s);},refresh:run};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
