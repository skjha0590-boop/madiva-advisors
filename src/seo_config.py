"""Central SEO configuration for madiva.in.

One place decides, for every generated HTML page, whether it is
  PUBLIC   - indexable, self-canonical, listed in sitemap.xml
  PRIVATE  - must carry noindex (login, client, admin, account pages)
  UTILITY  - noindex by design (offline page, in-app workspace)
  REDIRECT - legacy URL that only forwards visitors (meta refresh); never listed
robots.txt and sitemap.xml are generated from this file as the LAST build step,
so every page written anywhere in the build is seen. New pages are PUBLIC by
default: they are indexable, must be self-canonical and are added to the sitemap
automatically. A page becomes private only by being listed here.
"""
import os, re, sys, html, json, collections, urllib.request

PRIVATE_FILES = {'account.html', 'client-portal.html', 'client-login.html', 'client-signup.html', 'client-dashboard.html'}
PRIVATE_PREFIXES = ('admin/',)
UTILITY_NOINDEX = {'offline.html', 'resource-workspace.html'}
SITEMAP_EXCLUDE = {'404.html', 'qr.html'}
SITEMAP_EXCLUDE_PREFIXES = ('google',)          # Search Console verification files
ROBOTS_DISALLOW = ['/admin/', '/downloads/']                   # client pages stay crawlable so their noindex is read

_ROB = re.compile(r'<meta name="robots" content="([^"]*)"', re.I)
_CAN = re.compile(r'<link rel="canonical" href="([^"]*)"', re.I)
_REF = re.compile(r'<meta http-equiv="refresh"', re.I)
_TIT = re.compile(r'<title>(.*?)</title>', re.S | re.I)
_DES = re.compile(r'<meta name="description" content="([^"]*)"', re.I)


def kind(fn, s):
    if _REF.search(s):
        return 'REDIRECT'
    if fn in PRIVATE_FILES or fn.startswith(PRIVATE_PREFIXES):
        return 'PRIVATE'
    if fn in UTILITY_NOINDEX:
        return 'UTILITY'
    return 'PUBLIC'


def scan(out):
    rows = []
    for r, _, fs in os.walk(out):
        for f in fs:
            if not f.endswith('.html'):
                continue
            fn = os.path.relpath(os.path.join(r, f), out).replace(os.sep, '/')
            s = open(os.path.join(r, f), encoding='utf-8', errors='ignore').read()
            rob = ','.join(_ROB.findall(s)).lower()
            can = (_CAN.findall(s) or [''])[0]
            t = _TIT.search(s)
            d = _DES.search(s)
            rows.append(dict(fn=fn, kind=kind(fn, s), robots=rob, canonical=can,
                             title=html.unescape(t.group(1).strip()) if t else '',
                             desc=html.unescape(d.group(1)) if d else ''))
    return sorted(rows, key=lambda x: x['fn'])


def url_of(site, fn):
    return '%s/%s' % (site, '' if fn == 'index.html' else fn)


def eligible(row, site=''):
    fn = row['fn']
    if site and row['canonical'] and row['canonical'] != url_of(site, fn):
        return False                                  # canonical points elsewhere: not listed in the sitemap
    if row['kind'] != 'PUBLIC' or 'noindex' in row['robots']:
        return False
    if fn in SITEMAP_EXCLUDE or fn.startswith(SITEMAP_EXCLUDE_PREFIXES):
        return False
    return True


SUPABASE_URL = 'https://mysdjdkgpwudrrrwdgag.supabase.co'
SUPABASE_PUBLISHABLE_KEY = 'sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5'   # public client key, same as the website uses
PAGE_RX = re.compile(r'^[a-z0-9][a-z0-9-]{0,80}\.html$')
CANON_RX = re.compile(r'^https://madiva\.in/([a-z0-9-]+\.html)?$')
HERE = os.path.dirname(os.path.abspath(__file__))


# Real last-change dates only (set when a page's content was actually changed). Pages not listed carry no lastmod.
LASTMOD = {fn: '2026-12-24' for fn in (
    'gst-registration.html', 'gst-return-filing.html', 'income-tax-return-filing.html', 'llp-company-incorporation.html',
    'services.html', 'tds.html', 'corporate-governance-compliance.html', 'gst-reconciliation-services.html',
    'tds-reconciliation-services.html', 'accounting-tools.html', 'payroll-compliance-tools.html', 'gem-registration.html',
    'insights.html', 'insight-itc-reconciliation.html', 'insight-gst-registration-documents.html', 'insight-ais-26as-before-filing.html',
    'insight-tax-regime-factors.html', 'insight-annual-roc-filings.html', 'insight-compliance-calendar.html', 'insight-month-end-close.html',
    'insight-bank-loan-financials.html')}
LASTMOD.update({fn: '2026-12-30' for fn in (
    'about.html', 'gst-consultancy.html', 'income-tax.html', 'master-compliance-calendar.html', 'schedule-consultation.html',
    'tax-consultant-kolkata.html', 'gst-notice-reply-services.html', 'gst-consultancy-kolkata.html')})


def load_overrides(root=None):
    """Admin SEO settings: {page: {index_mode,title,description,canonical}}.
    Source 1: Supabase RPC seo_public_overrides (public data only, read-only, 8 s timeout).
    Source 2 (fallback, also the offline default): data/seo-overrides.json committed in the repository."""
    src, rows = 'none', []
    if os.environ.get('SEO_REMOTE', '1') == '1':
        try:
            req = urllib.request.Request(SUPABASE_URL + '/rest/v1/rpc/seo_public_overrides', data=b'{}', method='POST',
                headers={'apikey': SUPABASE_PUBLISHABLE_KEY, 'Content-Type': 'application/json'})
            with urllib.request.urlopen(req, timeout=8) as r:
                data = json.loads(r.read().decode('utf-8'))
            if isinstance(data, list):
                rows, src = data, 'database'
        except Exception as ex:
            print('seo: database overrides not read (%s); using data/seo-overrides.json' % type(ex).__name__)
    if src == 'none':
        p = os.path.join(root or os.path.join(HERE, '..', 'data'), 'seo-overrides.json')
        try:
            rows = json.load(open(p, encoding='utf-8')).get('pages', [])
            src = 'file'
        except Exception:
            rows, src = [], 'none'
    ov = {}
    for x in rows:
        pg = (x or {}).get('page', '')
        if not PAGE_RX.match(pg):
            continue
        d = {}
        if x.get('index_mode') in ('index', 'noindex'):
            d['index_mode'] = x['index_mode']
        t = (x.get('title') or '').strip()
        if 10 <= len(t) <= 70:
            d['title'] = t
        de = (x.get('description') or '').strip()
        if 50 <= len(de) <= 170:
            d['description'] = de
        c = (x.get('canonical') or '').strip()
        if CANON_RX.match(c):
            d['canonical'] = c
        if d:
            ov[pg] = d
    return ov, src


def _set_robots(s, content):
    s = re.sub(r'<meta name="robots" content="[^"]*">', '', s, flags=re.I)
    m = re.search(r'<meta charset="[^"]*">', s, re.I)
    tag = '<meta name="robots" content="%s">' % content
    return s[:m.end()] + tag + s[m.end():] if m else s.replace('<head>', '<head>' + tag, 1)


def apply_overrides(out, rows, ov, site):
    """Apply admin settings to PUBLIC pages only. Private, utility and redirect pages can never be changed here."""
    kinds = {r['fn']: r['kind'] for r in rows}
    applied, skipped = [], []
    for pg, d in sorted(ov.items()):
        if kinds.get(pg) != 'PUBLIC':
            skipped.append(pg)
            continue
        p = os.path.join(out, pg)
        s = open(p, encoding='utf-8').read()
        if d.get('index_mode') == 'noindex':
            s = _set_robots(s, 'noindex,follow')
        if 'title' in d:
            e = html.escape(d['title'], quote=True)
            s = re.sub(r'<title>.*?</title>', lambda m: '<title>%s</title>' % e, s, count=1, flags=re.S)
            s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), s, count=1)
        if 'description' in d:
            e = html.escape(d['description'], quote=True)
            s = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), s, count=1)
            s = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), s, count=1)
        if 'canonical' in d and site:
            s = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + d['canonical'] + m.group(2), s, count=1)
        open(p, 'w', encoding='utf-8').write(s)
        applied.append(pg)
    return applied, skipped


def sync_social(out, rows, site):
    """Add og:url (= canonical) and Twitter Card tags to PUBLIC pages that have Open Graph tags. Never overwrites existing tags."""
    done = []
    for r in rows:
        if r['kind'] != 'PUBLIC' or not site or not r['canonical']:
            continue
        p = os.path.join(out, r['fn'])
        s = open(p, encoding='utf-8').read()
        if 'property="og:title"' not in s:
            continue
        add = ''
        if 'property="og:url"' not in s:
            add += '<meta property="og:url" content="%s">' % r['canonical']
        g = lambda k: (re.search(r'<meta property="og:%s" content="([^"]*)"' % k, s) or [None, ''])[1]
        for nm, k in (('twitter:card', None), ('twitter:title', 'title'), ('twitter:description', 'description'), ('twitter:image', 'image')):
            if 'name="%s"' % nm in s:
                continue
            if k is None:
                add += '<meta name="twitter:card" content="summary_large_image">'
            elif g(k):
                add += '<meta name="%s" content="%s">' % (nm, g(k))
        if add:
            s = re.sub(r'(<meta property="og:title" content="[^"]*">)', lambda m: m.group(1) + add, s, count=1)
            open(p, 'w', encoding='utf-8').write(s)
            done.append(r['fn'])
    return done


def finalize(out, site):
    """Write robots.txt and sitemap.xml; return (problems, warnings)."""
    rows = scan(out)
    ov, ov_src = load_overrides()
    applied, skipped = apply_overrides(out, rows, ov, site)
    if applied or skipped:
        rows = scan(out)
    sync_social(out, rows, site)
    problems, warns = [], []
    for pg in skipped:
        warns.append('admin setting for %s ignored: page is private, utility, redirect or unknown' % pg)
    titles, descs = collections.defaultdict(list), collections.defaultdict(list)
    urls = []
    for r in rows:
        fn, k = r['fn'], r['kind']
        noidx = 'noindex' in r['robots']
        if k in ('PRIVATE', 'UTILITY') and not noidx:
            problems.append('%s is %s but has no noindex' % (fn, k))
        if k == 'PUBLIC' and noidx and fn not in applied and not fn.startswith(SITEMAP_EXCLUDE_PREFIXES) and fn != '404.html':
            problems.append('%s is PUBLIC but carries noindex (%s). List it in seo_config if intended' % (fn, r['robots']))
        if k == 'REDIRECT' and noidx:
            problems.append('%s is a redirect stub and must not carry noindex' % fn)
        if r['kind'] == 'PUBLIC' and not noidx and site and r['canonical'] and r['canonical'] != url_of(site, fn) \
                and fn not in ov and not fn.startswith(SITEMAP_EXCLUDE_PREFIXES) and fn not in SITEMAP_EXCLUDE:
            problems.append('%s canonical %s is not self-referencing' % (fn, r['canonical']))
        if eligible(r, site):
            u = url_of(site, fn)
            if site and not r['canonical']:
                problems.append('%s has no canonical' % fn)
            if not r['title']:
                warns.append('%s has no title' % fn)
            if not r['desc']:
                warns.append('%s has no meta description' % fn)
            titles[r['title']].append(fn)
            descs[r['desc']].append(fn)
            urls.append(u)
    for t, v in titles.items():
        if t and len(v) > 1:
            warns.append('duplicate title %r on %s' % (t[:60], v))
    for d, v in descs.items():
        if d and len(v) > 1:
            warns.append('duplicate description %r on %s' % (d[:50], v))
    robots = 'User-agent: *\nAllow: /\n' + ''.join('Disallow: %s\n' % p for p in ROBOTS_DISALLOW)
    if site:
        robots += 'Sitemap: %s/sitemap.xml\n' % site
    open(os.path.join(out, 'robots.txt'), 'w').write(robots)
    if site:
        def _lm(u):
            fn = u[len(site) + 1:] or 'index.html'
            d = LASTMOD.get(fn)
            return '<lastmod>%s</lastmod>' % d if d else ''
        body = ''.join('<url><loc>%s</loc>%s</url>' % (html.escape(u), _lm(u)) for u in sorted(set(urls), key=lambda x: (x != site + '/', x)))
        open(os.path.join(out, 'sitemap.xml'), 'w').write(
            '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>' % body)
    pub = [dict(page=r['fn'], title=r['title'], description=r['desc'], canonical=r['canonical'],
                robots=r['robots'] or 'index,follow', in_sitemap=bool(site) and url_of(site, r['fn']) in set(urls),
                admin_override=r['fn'] in applied) for r in rows if r['kind'] == 'PUBLIC' and not r['fn'].startswith(SITEMAP_EXCLUDE_PREFIXES) and r['fn'] not in SITEMAP_EXCLUDE]
    os.makedirs(os.path.join(out, 'assets'), exist_ok=True)
    import datetime
    json.dump({'pages': pub}, open(os.path.join(out, 'assets', 'seo-pages.json'), 'w'), ensure_ascii=False)
    json.dump({'built_utc': datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%MZ'), 'sitemap_urls': len(set(urls)),
               'overrides_source': ov_src, 'overrides_applied': applied, 'overrides_ignored': skipped,
               'robots_disallow': ROBOTS_DISALLOW}, open(os.path.join(out, 'assets', 'seo-status.json'), 'w'))
    print('seo: %d pages scanned, %d in sitemap, %d problems, %d warnings' % (len(rows), len(set(urls)), len(problems), len(warns)))
    for w in warns[:40]:
        print('  seo warn:', w)
    for p in problems:
        print('  SEO PROBLEM:', p)
    return problems, warns
