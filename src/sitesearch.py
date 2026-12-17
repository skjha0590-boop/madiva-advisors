# MADIVA public site search: builds the search index from the generated public pages and adds the search bar to the home page.
# Runs at the end of build.py (after the brand post-pass). Only public, indexable pages are included.
import os, re, json, html as _h

PRIVATE_NAMES = {'404.html','offline.html','account.html','resource-workspace.html','qr.html'}
PRIVATE_PAT = re.compile(r'(^|[-_])(login|signup|dashboard|portal|admin|register)([-_.]|$)')

def _txt(s):
    s = re.sub(r'(?is)<(script|style|noscript|svg|template)[^>]*>.*?</\1>', ' ', s)
    s = re.sub(r'(?s)<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', _h.unescape(s)).strip()

def _meta(s, name):
    m = re.search(r'<meta[^>]+name="%s"[^>]+content="([^"]*)"' % name, s) or re.search(r'<meta[^>]+content="([^"]*)"[^>]+name="%s"' % name, s)
    return _h.unescape(m.group(1)).strip() if m else ''

def build_index(out):
    pages = []
    for fn in sorted(os.listdir(out)):
        if not fn.endswith('.html') or fn in PRIVATE_NAMES or PRIVATE_PAT.search(fn): continue
        s = open(os.path.join(out, fn), encoding='utf8').read()
        rb = _meta(s, 'robots').lower()
        if 'noindex' in rb: continue
        mt = re.search(r'(?is)<title>(.*?)</title>', s)
        title = _txt(mt.group(1)) if mt else fn
        title = re.sub(r'\s*\|\s*MADIVA.*$', '', title).strip() or title
        desc = _meta(s, 'description')
        a = s.find('<main'); b = s.find('</main>')
        main = s[a:b] if a >= 0 and b > a else s
        secs = []
        for m in re.finditer(r'(?is)<(h[1-4]|summary)\b([^>]*)>(.*?)</\1>', main):
            t = _txt(m.group(3))
            if len(t) < 3 or len(t) > 140: continue
            idm = re.search(r'\bid="([^"]+)"', m.group(2))
            if not idm:  # nearest preceding element with an id
                pre = main[:m.start()]
                ids = re.findall(r'<(?:section|div|article)[^>]*\bid="([^"]+)"', pre[-1500:])
                sid = ids[-1] if ids else ''
            else:
                sid = idm.group(1)
            secs.append([t, sid])
        seen = set(); sec2 = []
        for t, i in secs:
            if t.lower() in seen: continue
            seen.add(t.lower()); sec2.append([t, i])
        body = _txt(main)[:1800]
        pages.append({'u': fn, 't': title, 'd': desc[:220], 's': sec2[:40], 'b': body})
    # news / updates headlines (public regulatory updates shown on news.html)
    try:
        nd = json.load(open(os.path.join(out, 'assets', 'news-data.json'), encoding='utf8'))
        for n in nd[:60]:
            pages.append({'u': 'news.html', 't': n.get('headline', '')[:140], 'd': (n.get('summary', '') or '')[:220], 's': [], 'b': '%s %s' % (n.get('authority', ''), n.get('category', '')), 'n': 1})
    except Exception:
        pass
    return pages

CSS = r'''
.msb{background:#F6F2E8;padding:14px 0 12px;border-bottom:1px solid #E4D9BF;position:relative;z-index:30}
.msb .msb-w{max-width:1100px;margin:0 auto;padding:0 16px}
.msb-card{position:relative;background:linear-gradient(160deg,#0E1F3D,#0A1830);border:1px solid #B8892B;border-radius:16px;padding:14px 16px 12px;box-shadow:0 8px 24px rgba(10,24,48,.18)}
.msb-form{display:flex;gap:10px;align-items:center}
.msb-field{position:relative;flex:1;min-width:0;display:flex;align-items:center;background:#fff;border:1px solid #DDB760;border-radius:999px;height:50px;padding:0 8px 0 16px}
.msb-field:focus-within{box-shadow:0 0 0 3px rgba(198,161,91,.45);border-color:#B8892B}
.msb-ic{flex:0 0 auto;width:20px;height:20px;color:#0E1F3D;margin-right:10px}
.msb-in{flex:1;min-width:0;border:0;outline:0;background:transparent;font:500 15px/1.2 inherit;font-family:inherit;color:#0E1F3D;height:100%;-webkit-appearance:none}
.msb-in::placeholder{color:#6b7280}
.msb-in::-webkit-search-cancel-button{display:none}
.msb-clr{flex:0 0 auto;border:0;background:#EEF0F4;color:#0E1F3D;width:30px;height:30px;border-radius:50%;cursor:pointer;font-size:18px;line-height:1;display:none}
.msb-clr:hover{background:#E4D9BF}
.msb-btn{flex:0 0 auto;border:0;cursor:pointer;height:50px;padding:0 26px;border-radius:999px;background:linear-gradient(180deg,#DDB760,#B8892B);color:#0A1830;font:700 15px/1 inherit;font-family:inherit;letter-spacing:.02em}
.msb-btn:hover{filter:brightness(1.06)}
.msb-btn:focus-visible,.msb-clr:focus-visible{outline:3px solid #fff;outline-offset:2px}
.msb-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px;align-items:center}
.msb-chips span{color:#C6A15B;font-size:12px;letter-spacing:.08em;text-transform:uppercase;margin-right:2px}
.msb-chip{border:1px solid rgba(221,183,96,.6);background:transparent;color:#F6F2E8;border-radius:999px;padding:5px 12px;font-size:13px;cursor:pointer;font-family:inherit}
.msb-chip:hover{background:rgba(221,183,96,.18)}
.msb-res{display:none;margin-top:12px;background:#fff;border-radius:12px;max-height:min(60vh,460px);overflow:auto;border:1px solid #E4D9BF}
.msb-res.on{display:block}
.msb-cnt{padding:9px 16px;font-size:12px;color:#6b7280;border-bottom:1px solid #EEE;background:#FBF8F0;position:sticky;top:0}
.msb-it{display:block;padding:12px 16px;text-decoration:none;color:#0E1F3D;border-bottom:1px solid #F0EBDD}
.msb-it:last-child{border-bottom:0}
.msb-it:hover,.msb-it.act{background:#FBF4E0}
.msb-it b{display:block;font-size:15px;line-height:1.3}
.msb-it em{display:block;font-style:normal;font-size:13px;color:#4b5563;line-height:1.45;margin-top:3px}
.msb-it small{display:block;font-size:12px;color:#8a6a1f;margin-top:3px}
.msb-it mark{background:#F6E3A8;color:inherit;border-radius:2px;padding:0 1px}
.msb-no{padding:18px 16px;color:#0E1F3D;font-size:14px;line-height:1.6}
.msb-no a{color:#8a6a1f;font-weight:600}
@media(max-width:640px){.msb{padding:10px 0}.msb-card{padding:12px 12px 10px;border-radius:14px}.msb-form{flex-wrap:wrap}.msb-field{height:46px;flex:1 1 100%}.msb-btn{flex:1 1 100%;height:44px}.msb-in{font-size:14px}.msb-chips span{display:none}}
'''

JS = r'''(function(){
var root=document.getElementById('msb');if(!root)return;
var inp=root.querySelector('.msb-in'),res=root.querySelector('.msb-res'),clr=root.querySelector('.msb-clr'),form=root.querySelector('form');
var DATA=null,loading=null,act=-1;
var SYN={gst:['goods and services tax','gstr','gstin'],itr:['income tax return','income tax'],'income':['itr'],tax:['taxation'],roc:['registrar of companies','mca','companies act'],mca:['roc','registrar of companies'],llp:['limited liability partnership'],tds:['tax deducted at source'],tcs:['tax collected at source'],audit:['auditing','assurance'],accounts:['accounting','bookkeeping'],accounting:['bookkeeping','accounts'],incorporation:['company registration','company formation','register company'],register:['registration'],registration:['incorporation'],dsc:['digital signature'],faq:['frequently asked','faqs'],faqs:['faq','frequently asked'],notification:['notifications','updates','news'],update:['updates','news'],updates:['news','notification'],article:['insights','articles'],articles:['insights'],contact:['phone','email','address','reach'],pf:['provident fund'],esi:['employees state insurance'],msme:['udyam'],tally:['accounting'],reconciliation:['reconcile']};
function norm(s){return (s||'').toLowerCase().replace(/&amp;/g,'&').replace(/[^a-z0-9&\s\-\/]/g,' ').replace(/\s+/g,' ').trim();}
function load(){if(DATA)return Promise.resolve(DATA);if(loading)return loading;
 loading=fetch('assets/site-search-index.json?v='+(root.getAttribute('data-v')||'1'),{credentials:'omit'}).then(function(r){return r.json()}).then(function(j){j.forEach(function(p){p._t=norm(p.t);p._d=norm(p.d);p._b=norm(p.b);p._s=p.s.map(function(x){return norm(x[0])});});DATA=j;return j;}).catch(function(){DATA=[];return DATA;});return loading;}
function tokens(q){var t=norm(q).split(' ').filter(function(x){return x.length>0});return t;}
function has(h,w){return (' '+h).indexOf(' '+w)>-1;}
function scoreTok(p,w){var sc=0,alts=[w].concat(SYN[w]||[]);
 for(var i=0;i<alts.length;i++){var a=alts[i],k=i===0?1:.6;
  if(has(p._t,a))sc=Math.max(sc,10*k);
  var best=0;for(var j=0;j<p._s.length;j++){if(has(p._s[j],a)){best=5;break;}}if(best)sc=Math.max(sc,best*k);
  if(has(p._d,a))sc=Math.max(sc,3*k);
  if(has(p._b,a))sc=Math.max(sc,1.2*k);}
 return sc;}
function search(q){var t=tokens(q);if(!t.length)return[];var out=[];
 DATA.forEach(function(p){var tot=0,hit=0;t.forEach(function(w){var s=scoreTok(p,w);if(s>0)hit++;tot+=s;});
  if(hit===t.length){var phrase=norm(q);if(has(p._t,phrase))tot+=8;if(p.n||/^calc-/.test(p.u))tot-=2;if(/^(services|about|contact|income-tax|gst|tds|tcs|roc|llp|accounting|audit|company|insights|news|resources|faq)/.test(p.u))tot+=3;out.push({p:p,s:tot});}});
 if(!out.length&&t.length>1){DATA.forEach(function(p){var tot=0,hit=0;t.forEach(function(w){var s=scoreTok(p,w);if(s>0)hit++;tot+=s;});if(hit>=Math.ceil(t.length/2)&&hit>0)out.push({p:p,s:tot*.5});});}
 out.sort(function(a,b){return b.s-a.s});
 var seen={},fin=[];out.forEach(function(o){var k=o.p.u+'|'+o.p.t;if(seen[k])return;seen[k]=1;fin.push(o);});return fin.slice(0,12);}
function esc(s){return s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');}
function hl(el,text,t){var parts=[text],i;var re=new RegExp('('+t.map(esc).join('|')+')','ig');
 var frag=document.createDocumentFragment(),last=0,m;while((m=re.exec(text))){if(m.index>last)frag.appendChild(document.createTextNode(text.slice(last,m.index)));var mk=document.createElement('mark');mk.textContent=m[0];frag.appendChild(mk);last=m.index+m[0].length;if(m[0].length===0)re.lastIndex++;}
 if(last<text.length)frag.appendChild(document.createTextNode(text.slice(last)));el.appendChild(frag);}
function bestSec(p,t){for(var j=0;j<p.s.length;j++){var n=norm(p.s[j][0]);for(var i=0;i<t.length;i++){if(n.indexOf(t[i])>-1&&p.s[j][1])return p.s[j];}}return null;}
function render(q){res.innerHTML='';act=-1;var t=tokens(q);
 if(!t.length){res.classList.remove('on');return;}
 var r=search(q);res.classList.add('on');
 var c=document.createElement('div');c.className='msb-cnt';c.setAttribute('role','status');c.setAttribute('aria-live','polite');
 if(!r.length){c.textContent='No results found';res.appendChild(c);var n=document.createElement('div');n.className='msb-no';n.innerHTML='No results found for <b></b>. Try a shorter or different keyword such as <b>GST</b>, <b>Income Tax</b>, <b>TDS</b>, <b>ROC</b> or <b>LLP</b>, or <a href="contact.html">contact our team</a> and we will help you directly.';n.querySelector('b').textContent=q;res.appendChild(n);return;}
 c.textContent=r.length+(r.length===1?' result':' results')+' for "'+q+'"';res.appendChild(c);
 r.forEach(function(o,idx){var p=o.p,sec=bestSec(p,t);var a=document.createElement('a');a.className='msb-it';a.href=p.u+(sec?'#'+sec[1]:'');a.setAttribute('data-i',idx);
  var b=document.createElement('b');hl(b,p.t,t);a.appendChild(b);
  var d=(p.d||'').trim();if(d){var e=document.createElement('em');hl(e,d.length>150?d.slice(0,147)+'...':d,t);a.appendChild(e);}
  if(sec){var s=document.createElement('small');s.textContent='Section: '+sec[0];a.appendChild(s);}else if(p.n){var s2=document.createElement('small');s2.textContent='Tax updates and notifications';a.appendChild(s2);}
  res.appendChild(a);});}
function run(){var q=inp.value;clr.style.display=q?'block':'none';if(!q.trim()){res.classList.remove('on');res.innerHTML='';return;}load().then(function(){render(inp.value);});}
function items(){return res.querySelectorAll('.msb-it');}
function setAct(n){var it=items();if(!it.length)return;if(n<0)n=it.length-1;if(n>=it.length)n=0;it.forEach(function(x){x.classList.remove('act')});act=n;it[n].classList.add('act');it[n].scrollIntoView({block:'nearest'});}
var tm;inp.addEventListener('input',function(){clr.style.display=inp.value?'block':'none';clearTimeout(tm);tm=setTimeout(run,120);});
inp.addEventListener('focus',function(){load();});
form.addEventListener('submit',function(e){e.preventDefault();clearTimeout(tm);run();});
inp.addEventListener('keydown',function(e){if(e.key==='ArrowDown'){e.preventDefault();setAct(act+1);}else if(e.key==='ArrowUp'){e.preventDefault();setAct(act-1);}else if(e.key==='Enter'&&act>-1){var it=items()[act];if(it){e.preventDefault();location.href=it.getAttribute('href');}}else if(e.key==='Escape'){clear();}});
function clear(){inp.value='';clr.style.display='none';res.classList.remove('on');res.innerHTML='';inp.focus();}
clr.addEventListener('click',clear);
root.querySelectorAll('.msb-chip').forEach(function(b){b.addEventListener('click',function(){inp.value=b.getAttribute('data-q');run();inp.focus();});});
document.addEventListener('click',function(e){if(!root.contains(e.target)){res.classList.remove('on');}});
inp.addEventListener('focus',function(){if(inp.value.trim())run();});
})();'''

BAR = ('<section class="msb" id="msb" aria-label="Search MADIVA" data-v="%s"><div class="msb-w"><div class="msb-card">'
 '<form role="search" class="msb-form" action="#" novalidate><div class="msb-field">'
 '<svg class="msb-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true" focusable="false"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>'
 '<input class="msb-in" type="search" id="msb-q" name="q" autocomplete="off" aria-label="Search MADIVA website" placeholder="Search services, GST, Income Tax, ROC, Compliance and more...">'
 '<button type="button" class="msb-clr" aria-label="Clear search">&times;</button></div>'
 '<button type="submit" class="msb-btn">Search</button></form>'
 '<div class="msb-chips"><span>Popular</span>%s</div>'
 '<div class="msb-res" role="region" aria-label="Search results"></div></div></div></section>')

def run(out, ver):
    pages = build_index(out)
    json.dump(pages, open(os.path.join(out, 'assets', 'site-search-index.json'), 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    open(os.path.join(out, 'assets', 'site-search.css'), 'w', encoding='utf8').write(CSS.strip())
    open(os.path.join(out, 'assets', 'site-search.js'), 'w', encoding='utf8').write(JS)
    chips = ''.join('<button type="button" class="msb-chip" data-q="%s">%s</button>' % (q, q) for q in ['GST', 'Income Tax', 'TDS', 'ROC', 'LLP', 'Audit', 'Incorporation', 'FAQs'])
    f = os.path.join(out, 'index.html')
    s = open(f, encoding='utf8').read()
    if 'id="msb"' in s: return len(pages)
    i = s.find('</header>')
    assert i > 0
    i += len('</header>')
    s = s[:i] + BAR % (ver, chips) + s[i:]
    s = s.replace('</head>', '<link rel="stylesheet" href="assets/site-search.css?v=%s"></head>' % ver, 1)
    s = s.replace('</body>', '<script src="assets/site-search.js?v=%s" defer></script></body>' % ver, 1)
    open(f, 'w', encoding='utf8').write(s)
    return len(pages)
