"""MADIVA Knowledge Centre: category cards, listing page and static article pages (built from PUBLISHED articles in the database)."""
import json,os,re,html,urllib.request,urllib.parse
SB='https://mysdjdkgpwudrrrwdgag.supabase.co'
KEY='sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5'
KC_CATS=[
 ('gst','GST UPDATES','GST compliance, returns and ITC','gst',['GST notifications and circulars','GSTR-1, GSTR-3B and GSTR-2B reconciliation','Input Tax Credit and GST compliance','E-invoicing and E-way Bills']),
 ('income-tax','INCOME TAX UPDATES','Income tax law, returns and planning','tax',['Income Tax Act and Rules','ITR filing and tax planning','AIS, TIS and Form 26AS','CBDT notifications and circulars']),
 ('tds-tcs','TDS & TCS UPDATES','TDS and TCS provisions and returns','tds',['TDS/TCS provisions and amendments','Quarterly TDS return filing','TRACES and Form 16/16A','TDS reconciliation and compliance']),
 ('mca-roc','MCA, ROC & CORPORATE COMPLIANCE','Companies, LLPs and ROC filings','roc',['Companies Act, 2013','LLP Act and Rules','MCA notifications and ROC filings','Annual returns, board meetings and statutory compliance']),
]
def nice(l): return l.title().replace('Gst','GST').replace('Tds','TDS').replace('Tcs','TCS').replace('Mca','MCA').replace('Roc','ROC')
def e(s): return html.escape(str(s if s is not None else ''),quote=True)
def fetch_articles():
    fx=os.environ.get('KC_FIXTURE')
    try:
        if fx: return json.load(open(fx))
        q='select=id,category,kind,title,slug,description,content,thumbnail_url,publication_date,official_ref,official_date,source_name,source_url,seo_title,seo_description,image_alt,updated_at&status=eq.published&order=publication_date.desc&limit=500'
        r=urllib.request.Request(SB+'/rest/v1/knowledge_article?'+q,headers={'apikey':KEY})
        rows=json.load(urllib.request.urlopen(r,timeout=20))
        today=__import__('datetime').date.today().isoformat()
        return [a for a in rows if a['publication_date']<=today]
    except Exception as ex:
        print('knowledge: could not read articles (%s); no article pages generated'%type(ex).__name__); return []
MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
def fd(s):
    m=re.match(r'(\d{4})-(\d{2})-(\d{2})',s or '')
    return '%d %s %s'%(int(m.group(3)),MON[int(m.group(2))-1],m.group(1)) if m else ''
def body_html(t):
    out=[]
    for b in re.split(r'\n{2,}',str(t or '').replace('\r','')):
        b=b.strip()
        if not b: continue
        if b.startswith('## '): out.append('<h2>%s</h2>'%e(b[3:])); continue
        L=b.split('\n')
        if all(l.startswith('- ') for l in L): out.append('<ul>%s</ul>'%''.join('<li>%s</li>'%e(l[2:]) for l in L)); continue
        out.append('<p>%s</p>'%'<br>'.join(e(l) for l in L))
    return ''.join(out)
def cfg_script(U,PH):
    cats={k:{'label':lab} for k,lab,_,_,_ in KC_CATS}
    imgs={k:(U%(PH[ik],900)) for k,_,_,ik,_ in KC_CATS}
    return '<script>window.KC_CFG=%s;</script>'%json.dumps({'cats':cats,'img':imgs})
def home_section(img,ARR,raw,U,PH):
    cards=''
    for k,lab,h3,ik,bl in KC_CATS:
        cards+=('<li class="kc-c" data-kc-cat="%s"><div class="kc-ph">%s</div><div class="kc-cb"><span class="kc-lab">%s</span><h3>%s</h3><ul>%s</ul><div class="kc-latest"><span class="kc-none">No update published yet.</span></div><a class="kc-go" href="knowledge.html?cat=%s">View updates</a></div></li>'
          %(k,img(ik,640,400,nice(lab)+' knowledge centre'),e(lab),e(h3),''.join('<li>%s</li>'%e(x) for x in bl),k))
    return '<link rel="stylesheet" href="assets/knowledge.css?v=1">'+cfg_script(U,PH)+(
     '<section class="sec" id="kc-home"><div class="wrap"><div class="sh"><div><p class="eyebrow dk">Knowledge Centre</p><h2>Latest from our knowledge centre</h2></div><a class="btn navy" href="knowledge.html">All updates</a></div><ul class="kc-g">%s</ul></div></section><script src="assets/knowledge.js?v=1" defer></script>')%cards
def listing_body(hero,cta,U,PH):
    chips='<button type="button" class="kc-chip on" data-cat="" aria-pressed="true">All</button>'+''.join('<button type="button" class="kc-chip" data-cat="%s" aria-pressed="false">%s</button>'%(k,e(nice(lab))) for k,lab,_,_,_ in KC_CATS)
    return hero+'<link rel="stylesheet" href="assets/knowledge.css?v=1">'+cfg_script(U,PH)+(
     '<main id="main"><section class="sec"><div class="wrap" id="kc-app"><div class="kc-tools"><input id="kc-q" type="search" placeholder="Search updates and articles" aria-label="Search updates and articles"><div class="kc-chips" role="group" aria-label="Filter by category">%s</div></div><div class="kc-list" id="kc-grid" aria-live="polite"></div><p id="kc-none" class="muted" hidden></p>'
     '<p class="muted">Items marked <b>Official update</b> carry the notification or circular number, date and a link to the official source. Items marked <b>MADIVA explainer</b> are our own explanatory articles for general information, not official notifications and not professional advice for any particular case. Every item is approved by an administrator before it appears here.</p></div></section>%s</main><script src="assets/knowledge.js?v=1" defer></script>')%(chips,cta)
def article_page(a,SITE_URL,U,PH):
    k=a['category']; lab=[c for c in KC_CATS if c[0]==k][0]
    catlabel=nice(lab[1])
    th=a.get('thumbnail_url') or U%(PH[lab[3]],1200)
    if th.startswith('assets/'): th=SITE_URL+'/'+th
    url='%s/knowledge/%s.html'%(SITE_URL,a['slug'])
    badge='<span class="kc-b kc-off">Official update</span>' if a['kind']=='official' else '<span class="kc-b kc-exp">MADIVA explainer</span>'
    if a['kind']=='official':
        src=('<aside class="kc-src"><b>Official source</b><p>%s &middot; %s%s%s</p><p class="kc-n">This is a summary for information. The text of the notification or circular on the official source prevails.</p></aside>'
         %(e(a.get('source_name')),e(a.get('official_ref')),(' dated '+fd(a['official_date'])) if a.get('official_date') else '','<br><a href="%s" target="_blank" rel="noopener noreferrer">Open the official source</a>'%e(a['source_url']) if str(a.get('source_url','')).startswith('https://') else ''))
    else:
        src='<aside class="kc-src kc-ex"><b>MADIVA explanatory article</b><p>This is MADIVA\'s professional explanation for general information. It is not an official notification, and it is not advice for any particular case. Please verify against the official source before acting.</p></aside>'
    main=('<link rel="stylesheet" href="assets/knowledge.css?v=1"><main id="main"><section class="sec"><div class="wrap kc-art"><nav class="kc-bc" aria-label="Breadcrumb"><a href="index.html">Home</a> &rsaquo; <a href="knowledge.html">Knowledge Centre</a> &rsaquo; <a href="knowledge.html?cat=%s">%s</a></nav><p class="kc-lab">%s</p>%s<h1>%s</h1><p class="kc-dt">Published <time datetime="%s">%s</time></p><img class="kc-hero" src="%s" alt="%s" width="960" height="540" decoding="async"><div class="kc-body">%s</div>%s<p><a class="btn navy" href="knowledge.html">All knowledge updates</a></p></div></section></main>'
      %(k,e(catlabel),e(lab[1]),badge,e(a['title']),e(a['publication_date']),fd(a['publication_date']),e(th),e(a.get('image_alt') or a['title']),body_html(a['content']),src))
    ld=[{"@context":"https://schema.org","@type":"Article","headline":a['title'],"description":a['description'],"image":[th],"datePublished":a['publication_date'],"dateModified":(a.get('updated_at') or a['publication_date'])[:10],
         "author":{"@type":"Organization","name":"MADIVA ARTHNITI ADVISORS LLP","url":SITE_URL+"/"},"publisher":{"@type":"Organization","name":"MADIVA ARTHNITI ADVISORS LLP","logo":{"@type":"ImageObject","url":SITE_URL+"/assets/logo.png"}},"mainEntityOfPage":url},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":SITE_URL+"/"},{"@type":"ListItem","position":2,"name":"Knowledge Centre","item":SITE_URL+"/knowledge.html"},{"@type":"ListItem","position":3,"name":catlabel,"item":SITE_URL+"/knowledge.html?cat="+k},{"@type":"ListItem","position":4,"name":a['title'],"item":url}]}]
    return main,''.join('<script type="application/ld+json">%s</script>'%json.dumps(x).replace('</','<\\/') for x in ld)
